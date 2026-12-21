# YouTube transcript fetcher

Pulls a video's captions as plain text so a long talk or podcast can be read,
searched, and quoted instead of listened to.

## Use (recommended: zero-install via `uv`)

`fetch_transcript.py` declares PEP 723 inline dependencies (`youtube-transcript-api`,
current `yt-dlp`, and `curl-cffi`), so `uv run` works out of the box and avoids
stale system `yt-dlp` binaries:

```sh
# writes notes/transcripts/<video-id>.txt (gitignored) and prints the path
uv run tools/youtube-transcript/fetch_transcript.py "https://youtu.be/zqKvm3Ry8vs"

# print to the terminal instead
uv run tools/youtube-transcript/fetch_transcript.py zqKvm3Ry8vs --stdout | less

# one caption per line with [h:mm:ss] prefixes, for finding a passage to quote
uv run tools/youtube-transcript/fetch_transcript.py zqKvm3Ry8vs --timestamps --out /tmp/t.txt

# another language, if the video has it
uv run tools/youtube-transcript/fetch_transcript.py zqKvm3Ry8vs --lang de

# last resort if your IP is gated: pass browser cookies (see caveats below)
uv run tools/youtube-transcript/fetch_transcript.py zqKvm3Ry8vs --cookies-from-browser chrome
```

### Without `uv`

```sh
pip install -r tools/youtube-transcript/requirements.txt
python3 tools/youtube-transcript/fetch_transcript.py "https://youtu.be/zqKvm3Ry8vs"
```

Keep `yt-dlp` current (`yt-dlp -U` or `pip install -U "yt-dlp[default,curl-cffi]"`):
YouTube rotates player signatures frequently, and a months-old `yt-dlp` fails.

The output file opens with a short header: title, channel, URL, approximate
duration, which backend served the captions, whether the captions are manual or
auto-generated (with the exact track code), and the word count.

## How it works

1. **`youtube-transcript-api`** is tried first. It is fast and works from a
   normal home or office connection, preferring manual captions over
   auto-generated ones and exact language matches over regional variants (e.g.
   `en-US`).
2. **`yt-dlp` (`web_embedded` + `--dump-single-json`)** is the fallback. It
   pulls the video's caption metadata and downloads the single cleanest `json3`
   track directly in priority order:
   1. Manual captions (`subtitles`) matching `--lang` (exact, then regional),
      excluding machine-translated `tlang=` tracks.
   2. Original-language auto-captions (`automatic_captions["<lang>-orig"]`),
      excluding `tlang=` tracks.
   3. Non-translated auto-captions matching `--lang` (for videos without
      multi-language auto-dubs).
   4. Auto-translated `tlang=` captions only as a last resort (e.g. requesting
      `--lang de` on an English video).

The video's title and channel come from YouTube's oEmbed endpoint (not
bot-gated), falling back to `yt-dlp` metadata when available.

## Failure modes hit and what fixed them

- **2026-09 — `RequestBlocked` / "Sign in to confirm you're not a bot" from cloud
  and datacenter IPs:** `youtube-transcript-api` is blocked from cloud runners,
  VPSs, and sometimes residential IPs under rate pressure. Falling back to
  `yt-dlp` with `--extractor-args youtube:player_client=web_embedded` and
  `--ignore-no-formats-error` serves captions without a login because the
  embedded-player endpoint returns caption metadata even when video streams are
  withheld.
- **2026-12 — `HTTP Error 429: Too Many Requests` on `--sub-langs en` for
  multi-dubbed videos:** YouTube's AI auto-dubbing began exposing 20+
  machine-translated tracks under bare `automatic_captions["en"]` (for example
  `lang=ar&tlang=en`, translating the Arabic dub back into English), while the
  real English ASR track moved to `en-orig` (no `tlang=` parameter). Passing
  `--sub-langs en` to `yt-dlp` hit the rate-limited `tlang=` translation
  endpoint and failed with 429. Fixed by dumping JSON metadata and selecting
  manual `subtitles` → `<lang>-orig` → direct non-`tlang` `<lang>`, fetching
  that single `json3` track directly.
- **2026-12 — Stale system `yt-dlp` / missing `curl_cffi` impersonation:**
  A 5-month-old Homebrew `yt-dlp` (`2026.07.04`) failed with
  `no impersonate target is available` and `Requested format is not available`.
  Fixed by adding PEP 723 inline dependencies (`yt-dlp[default,curl-cffi]>=2026.12`)
  so `uv run` always runs current `yt-dlp` with `curl_cffi` TLS impersonation.

If both backends still fail, the script prints one line per backend saying why.
The usual fixes, in order: wait a minute and retry (429 rate limit), run via
`uv run` (or update `yt-dlp`), try from a different network, or pass
`--cookies-from-browser <browser>` as a last resort. Cookies risk the account
they came from, so treat that as the last resort.

## Caveats on the text

- When `captions:` reports `auto-generated`, proper nouns get mangled (Pareto
  becomes "paro", Mucha becomes "Musha", Canetti becomes "Ketti"). Check any
  name before citing it. Manual captions (`captions: manual`) are cleaner but
  still warrant verification on quotes.
- There is no speaker labelling. On two-person podcasts the captioner inserts
  `>>` at some speaker changes, but not reliably.
- Numbers, dates, and book titles in a transcript are the speaker's
  recollection. Verify them against a written source before they go into
  `docs/`.

## Where output goes

`notes/` is gitignored, so `notes/transcripts/` is the right home for raw
transcripts: working material, not part of the paper. If a transcript earns a
place in the record, summarise it into `research/` with the URL and a
verification note, rather than committing the raw text.
