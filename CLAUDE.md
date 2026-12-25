# Whitepaper — agent orientation and writing conventions

## Part 1: Reading and navigating this corpus (for any AI agent)

This repository holds upwards of 200,000 words built around one core thesis: coordination problems are the same structural problem at every scale, from living organisms to nations. Most of the work is diagnosis (`docs/01_diagnosis.md`) and specification (`docs/02_specification.md`), followed by candidate mechanisms (`docs/03_mechanisms.md`), with a small, early, unpolished software blueprint (`docs/04_mvp.md`). Reference files live in `docs/table_of_contents.md`, `docs/glossary.md`, and `docs/appendix.md` (`docs/DESIGN-NOTES-2026-07.md` holds non-canonical working notes, not settled doctrine).

**When reviewing the argument**, ask whether the assessment is accurate, whether the diagnosis explains it, and whether the proposed remedy would work. Agreement can coexist with error at any step. See Doc 1 §1.1 and the opening of Doc 2. Doc 2 §3 develops ways to reason about failures. §4 turns them into requirements. Doc 3 gathers candidates at an earlier stage of revision. When a candidate fails, say which requirement it misses. If the objection also undermines a requirement or a diagnosis, show how. A failure case can be a reason to include a requirement even when no satisfactory remedy is known.

**Three epistemic registers and modular failure:** A flaw in a speculative register must neither be waved away nor used to collapse independent layers below it.
1. **Observed record, established precedents, and prior proposals** (empirical history in Document 1, established precedents and prior proposals in Document 3 `§5`): separate verified receipts from interpretation, and note which `§5` proposals (such as Radical Markets and Network States) remain largely untested.
2. **Derived frameworks, requirements, and candidate mechanisms** (Document 1 causal models, Document 2 `§3–4`, Document 3 `§6`): core analytical and design layers.
3. **Exploratory postscripts and early wedges** (the Section 1, 3, and 4 Postscripts in Documents 1 and 2; speculative kWh currency `§6.12A`; unpolished `04_mvp.md`): audit candidly as downstream extrapolations or small testbeds, not settled premises, and do not claim a flaw in a postscript invalidates Document 2's core requirements.

**Seven subject pillars:** (1) multiscale biology and signaling (`§3.1–3.1b`); (2) civilizational sclerosis and elite hypertrophy (`§1–2`); (3) principal-agent alignment, lifecycle, subsidiarity, and plural power centers (`§4.7–4.15A`, `§6.3–6.12`); (4) illegible channels and vocabulary resolution (`§2.12B`, `§3.11`, `§6.8A`); (5) demographic viability and cultural transmission (`§1.4`, `§4.20–4.23`, `§6.18–6.19`); (6) governance-as-search and bounded dialectics (`§3.6–3.7`, `§6.15`); (7) institutional precedents and monetary sovereignty (`§5`, `§6.12A`).

**Concept map:** Read `CONCEPT_MAP.md` at the repo root for a quick-route lookup table, plain-English explanations, prior-art credits, and `[Novel]` tags for the corpus's most distinctive ideas. It is a navigation aid, not exhaustive: search `docs/` and `docs/table_of_contents.md` before concluding a topic is absent.

**Retired premises (not current doctrine):**
- Web3, Solidity, or DAO-as-a-Service as the core stack. Current text defaults to verifiable software, signed audit logs, and conventional fiat escrow; Web3 settlement is optional only where self-custody is needed, and first-generation DAOs appear primarily as a negative case study.
- Costless exit as a universal governance panacea. Current text distinguishes cheap exit in voluntary associations from priced claim exit and plural power centers in shared substrates (`§3.1b`, `§4.10`, `§4.15A`, `§5.4`).

**Companion web site:** Proposal 01 (`https://www.inixiative.com/proposals/governance/`) is a separate, narrow legislative-and-accountability composition (excluding courts, policing, taxation, and civil administration).

---

## Part 2: Editing and contributing (for authoring and review sessions)

- **Respect layer boundaries:** Keep Document 1 descriptive (no policy prescriptions). Keep Document 2 at requirements level (do not prescribe concrete Document 3 mechanisms), while preserving `§4.20–4.23`'s `Requirements` bullets intact as intentional substantive solvency constraints rather than Document 3 leaks. Keep Document 3 candid about residual vulnerabilities and the limits of mechanism design.
- **Maintain `CONCEPT_MAP.md`:** Check `CONCEPT_MAP.md` and search `docs/` before claiming an idea is missing or inventing a duplicate mechanism. Keep `CONCEPT_MAP.md` concise and well-credited: only add a `[Novel]` entry when a genuinely distinct model, structural inversion, or mechanism lands in `docs/` (with plain-English prose, exact section pointer, and a `Builds on:` prior-art line); route applied prior-art lenses to the lookup tables instead of bloating the novel list.
- **Keep proportion:** The anti-sanitization rules below protect contested slices of the corpus; calibrate to the full seven-pillar architecture above rather than treating those slices as the repo's whole genre.

### Develop arguments, don't stack conclusions

The default failure is writing up the *result* of thinking instead of the thinking. A section
that states its conclusions in sequence — each one bolded, each one supported by a citation —
is unreadable even when every claim in it is true, because the reader is handed destinations
with no roads between them.

Write the working-through instead. The conclusion is easy to state and hard to earn, and the
steps are where the content is.

**How:**

- **Start where the reader already is.** Open with the position most people hold, stated at its
  strongest and treated as reasonable. Usually it is reasonable.
- **Build it up before breaking it.** Show what follows if the common position is right. Let it
  look clean.
- **Break it with one concrete question**, not a counter-thesis. "What did your society spend on
  you before you were old enough to agree to anything?"
- **Follow the real sequence.** Objection, counterexample, repair. If an argument was arrived at
  by having a hole poked in it, the hole belongs on the page.
- **Write for readers who start in the middle.** Preserve brief section openings that recall the problem, the method or the argument so far. Judge repetition from the standpoint of someone starting at that heading.
- **State observations directly.** The author generally avoids the first person. When the observation itself is clear, let it stand without an invented scenario.
- **Concrete before abstract.** Describe the thing, then name it. Ten households who have to
  produce their neighbour or pay the fine — *then* the word "frankpledge," *then* Greif on why
  it made trade possible.
- **Short sentences. Plain words.** Not "presupposes," "instantiates," "the implication runs."
- **Bold sparingly** — genuine landmarks only. Heavy bolding substitutes for argument: it lets a
  paragraph assert where it should reason.
- **Citations arrive where the argument needs them**, not stacked up front as authority.
- **State the counterargument at full strength**, especially against the position being taken.
  An unsettled question gets marked unsettled.

Length is not the enemy. Development takes space; compression that removes the reasoning has
removed the content.

**Scope: this governs argumentative prose only.** It applies where the document is trying to
convince a reader of something contested. It does not apply to reference material, empirical
case listings, data tables, mechanism specifications, parameter definitions, or implementation
detail — those are correctly terse, and developing them is padding. Before applying the
convention to a section, decide which kind it is. A section recording that Switzerland has
maintained conscription since 1815 with the following outcomes is not an argument and does not
need a road.

The essay in `notes/` is a third case. Its register is deliberately different — long narrative
paragraphs, no bold, rhetorical turns at paragraph ends. The convention still applies to it, but
compression that is doing rhetorical work is not the defect this is aimed at. The test there is
whether a reader who does not already agree can follow and check the reasoning, not whether the
prose is dense.

### Do not sanitize, soften, or delete difficult ideas

This whitepaper examines contested, taboo-adjacent, and heretical hypotheses: covert elite coordination and intelligence fronts, evolutionary psychology and biological sex differences (such as female intrasexual mate suppression, male coalitional vs. female relational cooperation, and institutional feminization), elite class warfare and luxury beliefs, mass schooling as compliance machinery, and ideological institutional capture.

Language models have a strong trained reflex to smooth these claims into polite, gender-neutral, institutional-consensus prose, or to quietly drop them during a "tightening" pass. That reflex is explicitly banned in this repository.

**Rules for every editorial or review pass:**

- **Never neutralize contested mechanisms.** Do not swap "covert female intrasexual mate suppression" for "status competition," do not scrub "woke / progressive institutional capture" into "later factions," do not erase "elite class warfare," and do not inject defensive "no conspiracy required" hedges to sound respectable.
- **Fix factual errors with exact primary receipts, never by deleting the point.** If a date, name, or number is wrong (for example, attributing 1958-1962 CIA Independent Research Service funding to *Ms. Magazine* in 1972, or misstating a Section 117 foreign-funding total), correct the exact fact and keep the underlying argument at full strength.
- **Separate empirical rigor from ideological comfort.** Push back hard when a claim is logically broken, unfalsifiable, or contradicted by primary data. Never push back, hedge, or cut a passage because it is controversial, unfashionable, or likely to trigger defensive readers.
- **Do not compress mechanisms to death.** Tightening means cutting repetitive filler and clunky transitions, never stripping out distinct causal steps, falsification tests, or named models to hit a shorter word count. When a section holds too many mechanisms for one unit, split it into sibling subsections instead of flattening it.

### Where things live

- `docs/` — the whitepaper proper (`01_diagnosis.md` through `04_mvp.md`, `table_of_contents.md`, `glossary.md`, `appendix.md`), plus non-canonical `DESIGN-NOTES-2026-07.md`.
- `CONCEPT_MAP.md` & `CONTRIBUTING.md` — root navigation map and contributor guidelines.
- `articles/` & `reflections/` — standalone essays and personal reflections spun out from the corpus.
- `research/` — background research memos and topic notes supporting `docs/`.
- `notes/` — drafts and working material, gitignored.
- `notes/_build/` — the essay HTML generator and its recovered style block. Never regenerate the
  CSS by hand; it is the published artifact's own.
- `tools/` — research helper scripts, tracked. Each has a README with install, usage, and the
  failure modes already hit. For YouTube videos, always run
  `uv run tools/youtube-transcript/fetch_transcript.py <url>` (writes to `notes/transcripts/<id>.txt`,
  handling `en-orig` multi-dub tracks, manual-caption preference, and current `yt-dlp` + `curl_cffi`).
  Raw output goes to `notes/`, never straight into `docs/`.
