# Whitepaper — writing conventions

## Develop arguments, don't stack conclusions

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

## Do not sanitize, soften, or delete difficult ideas

This whitepaper examines contested, taboo-adjacent, and heretical hypotheses: covert elite coordination and intelligence fronts, evolutionary psychology and biological sex differences (such as female intrasexual mate suppression, male coalitional vs. female relational cooperation, and institutional feminization), elite class warfare and luxury beliefs, mass schooling as compliance machinery, and ideological institutional capture.

Language models have a strong trained reflex to smooth these claims into polite, gender-neutral, institutional-consensus prose, or to quietly drop them during a "tightening" pass. That reflex is explicitly banned in this repository.

**Rules for every editorial or review pass:**

- **Never neutralize contested mechanisms.** Do not swap "covert female intrasexual mate suppression" for "status competition," do not scrub "woke / progressive institutional capture" into "later factions," do not erase "elite class warfare," and do not inject defensive "no conspiracy required" hedges to sound respectable.
- **Fix factual errors with exact primary receipts, never by deleting the point.** If a date, name, or number is wrong (for example, attributing 1958-1962 CIA Independent Research Service funding to *Ms. Magazine* in 1972, or misstating a Section 117 foreign-funding total), correct the exact fact and keep the underlying argument at full strength.
- **Separate empirical rigor from ideological comfort.** Push back hard when a claim is logically broken, unfalsifiable, or contradicted by primary data. Never push back, hedge, or cut a passage because it is controversial, unfashionable, or likely to trigger defensive readers.
- **Do not compress mechanisms to death.** Tightening means cutting repetitive filler and clunky transitions, never stripping out distinct causal steps, falsification tests, or named models to hit a shorter word count. When a section holds too many mechanisms for one unit, split it into sibling subsections instead of flattening it.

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

## Where things live

- `docs/` — the whitepaper proper, tracked.
- `notes/` — drafts and working material, gitignored.
- `notes/_build/` — the essay HTML generator and its recovered style block. Never regenerate the
  CSS by hand; it is the published artifact's own.
- `tools/` — research helper scripts, tracked. Each has a README with install, usage, and the
  failure modes already hit. Raw output goes to `notes/`, never straight into `docs/`.
