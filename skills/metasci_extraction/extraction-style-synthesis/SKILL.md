---
name: extraction-style-synthesis
description: >-
  Synthesize an existing style corpus (extraction-style output, three or more papers) into
  a corpus-level layer that meta-styling can use directly: tables counted by script that
  say in how many papers each phrase, word, function word and sentence-frame type occurs,
  by section and venue, plus a per-section profile and the papers chosen for close
  reading. Nothing is averaged and the per-paper folders stay untouched. Triggers: "코퍼스
  종합", "스타일 종합", "종합 프로필 만들어줘", "코퍼스 종합 다시 해줘", "corpus synthesis",
  "synthesize the corpus", "extraction-style-synthesis". Not for building the corpus from
  PDFs (extraction-style), applying it to a draft (meta-styling), merging two corpora into
  one, or a corpus of fewer than three papers.
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep, Agent, AskUserQuestion]
metadata:
  version: "1.0.0"
---

# Style corpus synthesis

`extraction-style` builds one folder per paper. With three or four papers a reviser can
read them side by side. With ten or twenty nobody reads them all, so each styling run
picks a few and the rest go unused. This skill adds the layer that makes the whole corpus
usable on every run: **what the papers share, counted, and where they differ, named.**

It has two stages. The first is a script and is exact. The second is reading and is
judgment, and every sentence it writes carries a count or an address so that it can be
checked.

```
Stage 1  synthesize.py   papers/*/  →  synthesis/*.tsv + synthesis.json     (deterministic)
Stage 2  profile         tables + cards + logic  →  synthesis/profile/<S>.md, style_profile.md
```

## What to read, and when

| File | Read it when |
|---|---|
| `references/profile_guide.md` | Before Stage 2. Worker brief, the profile's fixed layout, the rules for counts. |
| `scripts/synthesize.py` | Execute it. Read its header only to interpret a column. |
| `scripts/check_profile.py` | Execute it on the profile files before accepting them. |
| `scripts/test_synthesize.py` | Run after changing the script. |

## Division of labor

| Job | Skill |
|---|---|
| PDF → one paper's folder | `extraction-style` |
| **Many paper folders → the corpus-level layer** | **extraction-style-synthesis (this skill)** |
| Apply the corpus to a draft | `meta-styling` (reads this layer first when it is fresh) |

This skill never opens a PDF, never edits anything under `papers/`, and never rewrites a
draft.

## Input

A corpus root built by `extraction-style` 3.1 (`<root>/papers/<slug>/` with
`manifest.json`, `sections/`, `logic.md`, `style-vocab.md`, `card.md`, `wordlist.tsv`,
`phrases.tsv`). Resolve it as `meta-styling` does: the path the user gave, then a folder
matching `*style*corpus*` or `Style_*` at or under the working directory, then ask.

- Fewer than three papers: stop and say so. Every row would read `2/2`.
- Papers extracted under different `extraction-style` versions: the script warns. Their
  counts are not comparable; ask whether to upgrade them first or synthesize the subset.
- A paper without the 3.1 count layers: its words and function labels are missing from
  the tables. Name it in the report.
- Korean and English papers are never synthesized together.

## Stage 1 — count

```bash
py -3.10 "<skill-dir>/scripts/synthesize.py" "<corpus-root>"
```

Writes `<corpus-root>/synthesis/`:

| File | One row is | Use it for |
|---|---|---|
| `papers.tsv` | a paper: venue, year, scheme, fused R, tokens and frames per section | choosing comparison papers |
| `phrases.tsv` | a 2–4-word sequence found in ≥ 2 papers | "this wording is in k of N papers", by section and venue; corpus bundles |
| `words.tsv` | a content word | general words shared across papers (`general = academic` or `phrasal`); a word with empty `general` is unclassified and usually topic vocabulary |
| `function-words.tsv` | a stop-list word (*however, may, we, thus*) | connective and modal inventory; measured absences (`zero_papers`) |
| `frames.tsv` | a catalogued sentence frame | every template of one code in one section, across papers |
| `frame-summary.tsv` | a frame family in a section | how many papers use it and the spread of its share |
| `reporting-verbs.tsv` | a reporting verb in a paper | what each paper reserves the verb for |
| `measured.tsv` | a paper × section | sentence length, hedges, passives as recorded; never a target |
| `notes.tsv` | a red flag, distinctive move or vocabulary note from a manifest | Stage 2 reading |
| `synthesis.json` | provenance | papers, versions, fingerprints, checks, warnings |

Things to know about the counts:

- **Sections are `I M R RD D C`.** The abstract is never counted. `RD` is the `R` section
  of a paper that has no `D`: a fused Results-and-discussion. It is kept apart from `R`
  because the two are different objects. Never add an `R` column to an `RD` column.
- **Phrases are recounted from `sections/*.txt`**, with `extraction-style`'s own
  tokenizer, so a phrase used once in a paper counts toward its paper range. A per-paper
  `phrases.tsv` holds only Freq ≥ 2 and would hide dispersed, low-frequency wording.
  The script checks its recount against every per-paper `phrases.tsv` and prints the
  number of cells that disagree. Anything but 0 means the section text or the script
  versions changed since extraction; report it.
- **`corpus_bundle`** applies the published thresholds, which only mean something across
  texts: `hyland` (4 words, ≥ 20 per million, ≥ 10 % of papers), `biber` (3–4 words,
  ≥ 10 per million, ≥ 5 papers).
- **Topic vocabulary never travels.** A phrase with `topic = yes` is out. For single
  words, `general` names the frozen list that vouches for the word: `academic`, or
  `phrasal` (*likely, suggest, show, significant*). A word with empty `general` is
  unclassified. Most such words are topic vocabulary, and in a single-field corpus they
  reach a high paper count (`groundwater` 17/17) without becoming style. A few are
  ordinary stance or reporting words no list covers (*notably, robust, reveal*). Those
  may be reported, each marked "unclassified by list", when they would be at home in a
  paper on another subject.
- **`--lookup` names the papers.** The tables give the number of papers per section.
  `synthesize.py <corpus> --lookup "due to the" --lookup might` prints the paper × section
  counts, for naming the papers on each side of a split or the papers where a word is zero,
  and below them the papers per venue in each section. The `v:<venue>` columns of the
  tables are over the whole body; a venue count for one section comes from `--lookup`.
- **Frame rows are parsed from each `logic.md` §E** and checked against
  `manifest.frames.total`. A mismatch is printed and recorded. Caption blocks are left out.
- **Text-layer defects travel into the counts.** A superscript citation fused to a word
  (`activity57`) hides that word. Read the corpus `index.md` notes and repeat the ones
  that matter in the profile.

Stop if the script reports a warning you cannot explain. Do not write a profile on
tables you could not validate.

## Stage 2 — profile

Read `references/profile_guide.md`. In short:

1. From `synthesis.json`, list the sections that at least three papers have. Each gets a
   profile file. A section with fewer is described in `style_profile.md` in a paragraph
   and has no file.
2. Launch one worker per section, all in one response. Each reads the tables filtered to
   its section and, for every paper that has the section, the pointed parts of `card.md`,
   `logic.md` and `style-vocab.md`. It writes `synthesis/profile/<S>.md` in the fixed
   layout.
3. Check every profile file: run `scripts/check_profile.py <corpus-root>`, which reopens
   the rows behind every template, address, frame-code count and word count it can
   recognise, and read each `DIFF`. Then read the claims it cannot recognise (the
   architecture counts taken from `logic.md`) against the papers, by sample. Fix or
   strike what does not hold.
4. Write `<corpus-root>/style_profile.md`: provenance, the paper table, the corpus-wide
   convergences and absences, the venue splits, the comparison papers per section, and
   links to the section files. This file name is the one `meta-styling` already looks for.
5. Add one line to the corpus `index.md` pointing at the synthesis, if the corpus has one
   and the line is not there.

Without the Agent tool, write the section files one at a time in the same layout and
record that isolation was by order.

## Rules that do not bend

- **A count, never an average.** No mean rate anywhere. A numeric dimension is reported
  as the per-paper values, or as min, median and max with the papers at the two ends.
  A spread describes; it is not a band to edit a draft toward.
- **Every statement carries its denominator.** `12 of 17`, `7 of 8 Science Advances
  papers`, `in the 9 papers with a separate Discussion`. "Most papers" is not a finding.
- **A norm needs dispersion, and says how much.** Call something a corpus habit only at
  two thirds of the papers that have the section, or more. Between one third and two
  thirds it is a split: name both sides and who holds each. Below one third it belongs to
  the papers that do it, and is listed under them.
- **A measured zero is stated with what was counted.** `might: 0 in 12 of 17 papers,
  body sections`. A word the tokenizer cannot see, or a file that is missing, is not a
  zero.
- **Venue splits stay split.** Where the venues differ, the profile gives each venue's
  count and does not report the pooled figure as the corpus habit.
- **Frame types travel; wording does not.** A template is quoted as evidence of a type
  with its paper and `P#-S#`. Never present an anchor phrase as something to copy.
- **Topic vocabulary is fenced.** No `topic = yes` phrase enters a profile's wording
  lists, whatever its paper count. A single word enters with `general = academic` or
  `phrasal`, or as an unclassified word the writer judged subject-independent and marked
  so.
- **The per-paper folders are the evidence and are never edited.** Every profile claim
  points at a table row or a `<paper> P#-S#`.
- **Provenance decides freshness.** `synthesize.py --check` compares the recorded
  fingerprints with the corpus as it is (exit 0 fresh, 1 stale, 2 absent). A profile
  written on tables that have since gone stale is rebuilt, not patched.
- **Corpora are not merged.** Two corpora may each be synthesized. Their tables may be
  laid side by side only when both were extracted under the same `extraction-style`
  version. One pooled table of two corpora is never written.

## Output

```
<corpus-root>/
├── style_profile.md            entry point: provenance, papers, corpus-wide findings, comparison papers
└── synthesis/
    ├── synthesis.json          provenance and checks
    ├── *.tsv                   the counted tables (Stage 1)
    └── profile/<S>.md          one per section with ≥ 3 papers (Stage 2)
```

Report to the user, in their language: N and venues, the sections profiled, the script's
self-check result and any warnings, three to five of the strongest corpus-wide findings
with their counts, the comparison papers chosen, and what could not be assessed.

## Rebuilding

Run `--check` first. After a paper is added, removed or re-extracted, rerun Stage 1 (it
takes seconds) and rebuild every profile file whose section the paper has. An existing
`style_profile.md` written by hand or by `extraction-style`'s older aggregate procedure is
moved to `style_profile.<date>.bak.md` before the new one is written. Ask before
overwriting a synthesis whose `synthesis.json` records a different paper subset.

## Error handling

| Situation | Response |
|---|---|
| Fewer than three papers | Stop; papers are compared side by side, not synthesized |
| Mixed extraction versions | Report the warning; ask whether to upgrade or use the subset |
| Phrase self-check mismatches | Report the number; do not write a profile until explained |
| Frame count differs from a manifest | Name the paper; its frame rows are marked unverified in the profile |
| `extraction-style` scripts not found | Pass `--extraction-style <dir>`; never copy the tokenizer by hand |
| A section present in fewer than three papers | No profile file; one paragraph in `style_profile.md` |
| Korean corpus | Stop. The word and phrase layers are English-only |

## Usage examples

```
> "SCI_high 코퍼스 종합해줘"
> "논문 두 편 추가했어. 코퍼스 종합 다시 해줘"
> "Synthesize the style corpus under Style_hydrology, Science Advances papers only"
```

---

**Version**: 1.0.0 (2026-12-08) — first release. Replaces the manual aggregate procedure
of `extraction-style` (`references/aggregate.md`), which compared cards by eye and was
written for three or four papers.
**Consumes**: an `extraction-style` 3.1 corpus (manifest schema 1.1.0) of three or more papers.
**Feeds**: `meta-styling` 5.2+, which reads `synthesis/` and `style_profile.md` when
`--check` reports them fresh.
**Status**: Stage 1 validated on the SCI_high corpus (17 papers: 74,379 phrase cells
recounted with 0 mismatches against the per-paper files; frame rows equal to
`manifest.frames.total` in all 17). Stage 2 has been run once, on that corpus: six section
profiles, 1,169 recognised claims checked against the tables with 0 differing after
correction of the checker. The architecture statements in those profiles rest on each
paper's `logic.md` and were checked by sample only. `meta-styling` has not yet been run
on a draft with this layer.
