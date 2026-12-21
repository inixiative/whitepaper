#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "youtube-transcript-api>=1.2",
#     "yt-dlp[default,curl-cffi]>=2026.12",
# ]
# ///
"""Fetch a YouTube video's transcript as plain text.

Usage:
    uv run tools/youtube-transcript/fetch_transcript.py URL_OR_ID [--out PATH] [--stdout] [--timestamps] [--lang en] [--cookies-from-browser BROWSER]

Two backends, tried in order:

1. youtube-transcript-api -- clean, fast, works from residential IPs.
2. yt-dlp (`web_embedded` player client + `--dump-single-json`) -- works from
   cloud/datacenter IPs where YouTube blocks the first backend with
   RequestBlocked / "Sign in to confirm you're not a bot". Picks the best
   json3 track directly: manual captions -> `<lang>-orig` -> non-translated
   `<lang>` -> auto-translated fallback. This avoids HTTP 429 errors caused by
   YouTube's multi-language auto-dubbing exposing 20+ `tlang=` tracks under
   bare `en`.

Output is one paragraph of text with a metadata header (title, channel, URL,
duration, backend, caption source, word count). By default it is written to
notes/transcripts/<video-id>.txt at the repo root, which is gitignored.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request

ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
USER_AGENT = "Mozilla/5.0"


def video_id(s: str) -> str:
    """Accept a bare id or any of the usual YouTube URL shapes."""
    if ID_RE.match(s):
        return s
    u = urllib.parse.urlparse(s)
    if u.netloc.endswith("youtu.be"):
        return u.path.strip("/").split("/")[0]
    q = urllib.parse.parse_qs(u.query)
    if "v" in q:
        return q["v"][0]
    m = re.search(r"/(shorts|embed|live)/([A-Za-z0-9_-]{11})", u.path)
    if m:
        return m.group(2)
    sys.exit(f"could not find a video id in: {s}")


def oembed(vid: str) -> dict:
    """Title and channel. oEmbed is not bot-gated, so this works anywhere."""
    url = (
        "https://www.youtube.com/oembed?format=json&url="
        + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="")
    )
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            return json.load(r)
    except Exception:
        return {}


def is_lang_match(code: str, lang: str) -> bool:
    return code == lang or code.startswith(f"{lang}-")


def via_transcript_api(vid: str, lang: str):
    """Returns (segs, is_generated, track_lang, extra_meta) or raises."""
    from youtube_transcript_api import YouTubeTranscriptApi  # noqa: WPS433

    tlist = YouTubeTranscriptApi().list(vid)
    candidates = sorted(
        (t for t in tlist if is_lang_match(t.language_code, lang)),
        key=lambda t: (t.is_generated, t.language_code != lang),
    )
    if not candidates:
        raise RuntimeError(f"no transcript matching {lang!r}")
    chosen = candidates[0]
    fetched = chosen.fetch()
    return [(s.start, s.text) for s in fetched], chosen.is_generated, chosen.language_code, {}


def _has_tlang(url: str) -> bool:
    qs = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    return "tlang" in qs


def _json3_entries(mapping: dict, key: str, allow_translated: bool):
    entries = mapping.get(key) or []
    return [
        e for e in entries
        if e.get("ext") == "json3" and e.get("url")
        and (allow_translated or not _has_tlang(e["url"]))
    ]


def pick_caption_track(info: dict, lang: str):
    """Return (url, is_generated, track_lang) for the cleanest json3 track, or None.

    Priority:
      1. Manual subtitles in `lang` (exact, then regional `lang-*`), direct (no `tlang=`).
      2. Auto-captions in `<lang>-orig` (original ASR on multi-dubbed videos), direct.
      3. Auto-captions in `lang` (exact, then regional `lang-*`), direct (no `tlang=`).
      4. Auto-captions in `lang` with `tlang=` (last resort for explicit translation requests).
    """
    subs = info.get("subtitles") or {}
    manual_keys = sorted(
        (k for k in subs if is_lang_match(k, lang)),
        key=lambda k: (k != lang, k),
    )
    for k in manual_keys:
        entries = _json3_entries(subs, k, allow_translated=False)
        if entries:
            return entries[0]["url"], False, k

    auto = info.get("automatic_captions") or {}
    orig_key = lang if lang.endswith("-orig") else f"{lang}-orig"
    if orig_key in auto:
        entries = _json3_entries(auto, orig_key, allow_translated=False)
        if entries:
            return entries[0]["url"], True, orig_key

    auto_keys = sorted(
        (k for k in auto if is_lang_match(k, lang) and k != orig_key),
        key=lambda k: (k != lang, k),
    )
    for allow_translated in (False, True):
        for k in auto_keys:
            entries = _json3_entries(auto, k, allow_translated=allow_translated)
            if entries:
                return entries[0]["url"], True, k
    return None


def parse_json3(data: dict):
    out = []
    for ev in data.get("events", []):
        segs = ev.get("segs") or []
        text = "".join(" " if s.get("utf8") == "\n" else s.get("utf8", "") for s in segs)
        text = " ".join(text.split())
        if text:
            out.append((ev.get("tStartMs", 0) / 1000.0, text))
    return out


def fetch_json3(url: str) -> dict:
    last_err = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            last_err = e
            if attempt < 2:
                time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"timedtext fetch failed after 3 tries: {last_err}")


def summarize_stderr(stderr: str, stdout: str) -> str:
    lines = [ln.strip() for ln in (stderr or stdout).splitlines() if ln.strip()]
    errors = [ln for ln in lines if ln.startswith("ERROR:")]
    chosen = errors[-2:] if errors else lines[-3:]
    return " | ".join(chosen)


def via_ytdlp(vid: str, lang: str, cookies_from_browser: str | None = None):
    """yt-dlp metadata dump + direct json3 track fetch."""
    if not shutil.which("yt-dlp"):
        raise RuntimeError("yt-dlp not on PATH")
    cmd = [
        "yt-dlp",
        "--skip-download",
        "--ignore-no-formats-error",
        "--no-warnings",
        "--dump-single-json",
    ]
    if cookies_from_browser:
        cmd += ["--cookies-from-browser", cookies_from_browser]
    else:
        cmd += ["--extractor-args", "youtube:player_client=web_embedded"]
    cmd.append(f"https://www.youtube.com/watch?v={vid}")

    # YouTube intermittently omits caption tracks on a first request; retry with backoff.
    info, track, last_err = None, None, ""
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            try:
                info = json.loads(p.stdout)
            except json.JSONDecodeError as e:
                last_err = f"invalid yt-dlp JSON: {e}"
            else:
                track = pick_caption_track(info, lang)
                if track:
                    break
                last_err = f"no json3 captions matching {lang!r}"
        else:
            last_err = summarize_stderr(p.stderr, p.stdout) or f"exit {p.returncode}"
        if attempt < 2:
            time.sleep(4 * (attempt + 1))

    if not track:
        raise RuntimeError(f"yt-dlp produced no captions after 3 tries: {last_err}")

    track_url, is_generated, track_lang = track
    segs = parse_json3(fetch_json3(track_url))
    if not segs:
        raise RuntimeError(f"caption track {track_lang!r} contained no text")
    extra_meta = {
        "title": info.get("title"),
        "author_name": info.get("channel") or info.get("uploader"),
    }
    return segs, is_generated, track_lang, extra_meta


def hms(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600:d}:{(s % 3600) // 60:02d}:{s % 60:02d}"


def render(segs, timestamps: bool) -> str:
    if timestamps:
        return "\n".join(f"[{hms(t)}] {txt}" for t, txt in segs)
    return " ".join(" ".join(txt.split()) for _, txt in segs)


def repo_root() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return os.getcwd()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("video", help="YouTube URL or 11-character video id")
    ap.add_argument("--out", help="output path (default notes/transcripts/<id>.txt)")
    ap.add_argument("--stdout", action="store_true", help="print instead of writing")
    ap.add_argument(
        "--timestamps",
        action="store_true",
        help="one caption per line with [h:mm:ss] prefix",
    )
    ap.add_argument("--lang", default="en")
    ap.add_argument(
        "--cookies-from-browser",
        metavar="BROWSER",
        help="last-resort auth for yt-dlp (e.g. chrome, firefox, safari); skips web_embedded",
    )
    args = ap.parse_args()

    vid = video_id(args.video)
    meta = oembed(vid)

    if args.cookies_from_browser:
        backends = [
            (
                f"yt-dlp/cookies:{args.cookies_from_browser}",
                lambda v, l: via_ytdlp(v, l, cookies_from_browser=args.cookies_from_browser),
            )
        ]
    else:
        backends = [
            ("youtube-transcript-api", via_transcript_api),
            ("yt-dlp/web_embedded", via_ytdlp),
        ]

    segs, is_generated, track_lang, backend, errors = None, True, args.lang, None, []
    for name, fn in backends:
        try:
            segs, is_generated, track_lang, extra_meta = fn(vid, args.lang)
            for k, val in extra_meta.items():
                if val and not meta.get(k):
                    meta[k] = val
            backend = name
            break
        except Exception as e:  # noqa: BLE001
            errors.append(f"{name}: {type(e).__name__}: {str(e).splitlines()[0][:300]}")

    if not segs:
        hint = (
            "\ntip: run via `uv run tools/youtube-transcript/fetch_transcript.py ...` "
            "to use current yt-dlp + curl_cffi automatically."
        )
        sys.exit("all backends failed:\n  " + "\n  ".join(errors) + hint)

    caption_kind = "auto-generated" if is_generated else "manual"
    word_count = sum(len(t.split()) for _, t in segs)
    header_lines = [
        f"title: {meta.get('title', '?')}",
        f"channel: {meta.get('author_name', '?')}",
        f"url: https://www.youtube.com/watch?v={vid}",
        f"duration: ~{hms(segs[-1][0])}",
        f"backend: {backend}",
        f"captions: {caption_kind} ({track_lang})",
        f"words: {word_count}",
    ]
    if is_generated:
        header_lines.append("note: auto-generated captions; proper nouns are often mangled")
    header = "\n".join(header_lines)
    doc = header + "\n\n" + render(segs, args.timestamps) + "\n"

    if args.stdout:
        sys.stdout.write(doc)
        return
    out = args.out or os.path.join(repo_root(), "notes", "transcripts", f"{vid}.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"{out}  ({backend}, {caption_kind} {track_lang}, words: {word_count})")


if __name__ == "__main__":
    main()
