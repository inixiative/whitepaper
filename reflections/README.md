# Reflections

Timestamped margin notes on talks, podcasts, books, and essays that collide with the Inixiative whitepaper and proposals. Each file records what the source argued, where it hits the design, what changed in our thinking, and which knots remain open.

`inixiative.com/moving-forward/reflections/` reads this directory directly at build time. Keep all reflection content here rather than duplicating prose into the website repository.

## File format

Create one markdown file per source under `reflections/<slug>.md` with YAML frontmatter:

```yaml
---
title: "Episode or talk title"
show: "Podcast, channel, or venue"
speakers: ["Speaker A", "Speaker B"]
youtubeId: "VIDEO_ID" # optional; omit for audio-only or text sources
sourceUrl: "https://..." # optional override when youtubeId is omitted
duration: "1:03:00" # optional
date: "2026-12-09"
summary: "Two sentences on what they argued."
delta: "Two sentences on what this changed, sharpened, or opened in Inixiative."
whitepaperSections:
  - "02_specification §3.1"
  - "03_mechanisms §6.17"
whitepaperCommit: "" # commit hash in inixiative/whitepaper once changes fold into docs/
references:
  - title: "Related talk, book, paper, or tool"
    kind: "book" # episode | video | book | paper | tool | proposal
    url: "https://..." # optional
    note: "Why it connects."
---
```

## Writing rules

- Start every timestamped gloss entry with one plain sentence stating what the speakers said, so a reader who has not watched the talk can follow the collision.
- Record the delta honestly: agreements, disagreements, revisions, and open knots. Skip generic episode recaps.
- Flag claims that still need primary-source verification before entering `docs/`.
- Follow the repository's `CLAUDE.md` prose standards and `communication-craft` / `no-slop-writing` hygiene (no em dashes, no bold-stacked filler, no hype).
