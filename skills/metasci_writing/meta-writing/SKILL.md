---
name: meta-writing
description: >
  Draft a manuscript section that does not exist yet, from the user's own figures,
  tables, and data together with prior-literature sources. Use when the user asks
  for a section to be written ("글쓰기", "섹션 작성", "Results 써줘",
  "Discussion 작성", "Results and Discussion 작성", "선행연구 정리"), for a structure map or
  outline.md to be written up ("맵핑 결과로 써줘", "이 구성대로 써줘"), or for a figure or table to be turned into
  prose ("이 그림 기반으로 써줘", "Figure 해석해줘").
  Not for text that already exists — rewriting a paragraph goes to meta-rewriting,
  argument review against reference papers and a sentence check to meta-review,
  section order and outline to meta-writing-mapping, style to meta-styling. A section to be written in
  Korean goes to meta-writing-korean.
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, Agent, WebSearch, WebFetch, AskUserQuestion]
---

# Meta Writing Skill

## Overview

Combines original research data (My Data) with prior literature knowledge (Knowledge Sources)
to write academic paper sections.

**Two types of information are clearly distinguished:**

| Category | My Data (Original Research) | Knowledge Sources (Prior Literature) |
|----------|---------------------------|--------------------------------------|
| Identity | Data produced by the researcher | Knowledge drawn from prior studies |
| Examples | Figure, Table, CSV | Knowledge MD, PDF, Web |
| Role in text | Subject of description/interpretation | Basis for comparison/evidence |
| Results | "This study showed ~ (Figure 1)" | "Similar to (Chen et al., 2024)" |
| Discussion | "The observed pattern suggests ~" | "Explained by Chen (2024)'s model" |

**Knowledge Sources Priority:**
1. Knowledge folder (markdown) — Already structured knowledge, always first priority
2. PDF folder — Supplements papers not covered by Knowledge
3. Web search — Latest information or gap filling

---

## Starting Point

Take what the run needs from these places, in this order. What the user says in the request wins.

1. **A structure map** from `meta-writing-mapping`: in the conversation, a file the user names, or
   `outline.md` in the working folder. When one covers the requested
   section, start from it (next section).
2. **`writing.local.md`** in the working folder, if it exists: paths and writing settings.
3. **The working folder itself:** look for the figures, tables, data, Knowledge files, and PDFs.

`writing.local.md` is optional. When it is missing, use the defaults in the task spec. Do not ask
for it or suggest making one. Ask for a path only when a source the section needs is in none of
these places.

### Starting from a structure map

The map holds a table of paragraphs (단락, 맡은 일, 말하는 바), a description of each paragraph,
and the questions left for the author. Read it into the task spec:

| In the map | Use it as |
|---|---|
| Title and opening lines | Section, scope, and the material the map was based on |
| Rows of the table and their order | The paragraphs to write, their number, and their order |
| 맡은 일, 말하는 바 | The role and the claim of each paragraph |
| First part of a description (written in -다) | What the paragraph must convey, its scope, and its certainty |
| Second part (written in -습니다) | The evidence it rests on, what is missing, and which points are only proposals. These are notes to the author; keep them out of the manuscript |
| Effects outside this scope | What to leave for another section |

- **Do not redesign the map.** Its paragraph count replaces the `paragraphs` setting. If the map
  gives sections only, plan the paragraphs of the requested section within the role it assigns. If
  it gives sentences, keep their order within that paragraph.
- **Find the files yourself.** The map names its sources but seldom gives paths. Look for them in
  the conversation, next to the map file, and in the working folder.
- **`Core message`:** the map has no such field. Use the one agreed in the conversation, or derive
  it from the map's claims.
- **Open questions:** use the answers given in the conversation. Ask only about one whose answer
  would change the section's main claim. For the others, write no more than the evidence supports
  and list the question in output block A.
- **The map is a plan, not evidence.** Check its numbers and claims against the sources, and write
  the paragraph from the sources instead of translating the description. Where a source does not
  support the map, narrow the claim and say so in block A.
- **If the map compares itself with a draft** (초고와 견주면), read the draft too. Keep a paragraph
  marked 그대로 as it is, and write the others.

If the map covers several sections and the request does not say which to write, ask which one.

---

## Order of Work

| Step | Do | Read at this point |
|---|---|---|
| 1 | Read the structure map or settings if there are any, fill in the task spec, ask only for what is missing (Phase 1) | The section manual and `section_guides/common.md` |
| 2 | Scan, read, and analyse the sources (Phase 2) | `writing_template.md` for formats; `figures_tables.md` for figures and tables; `data_analysis.md` for derived analysis |
| 3 | Write the skeleton, check its key citations (Phase 3) | `00_universal.md`, just before the skeleton |
| 4 | Draft in English (Phase 3) | |
| 5 | Revise (Phase 3.5) | |
| 6 | Verify, correct, recheck what changed (Phase 4) | `citation-and-verification.md` |
| 7 | Translate into Korean if bilingual, then assemble the output | `writing_template.md` §출력 형식 상세 |

The rules under **Constraints** hold from the first step to the last.

---

## Input Parsing (Phase 1)

Fill in the task spec from the request, the map, and the settings, then read the section manual (below). Ask
only for what is missing and cannot be found in the files, in one message. Otherwise go on without
stopping.

```xml
<task_spec>
Core topic: [topic]
Section: [Introduction/Methods/Results/Results and Discussion/Discussion/Conclusion/Abstract]
Scope: [full section/specific part]
Focus: [perspective/objective]
Core message: [the single central claim this text must land — one sentence; "to be derived" if not supplied]
Structure map: [where it is; per paragraph: name, role, claim, evidence, claim limits, what Discussion
  will add; open questions; or "not provided"]
Target reader: [specialist / adjacent-field / general — default: adjacent-field]
Target journal: [name, with its word limit and format rules if known; or "not decided"]
Request type: [topic/figure/table]
Finished sections: [paths of sections already written — Results for a Discussion, the paper for a Conclusion or Abstract; or "none"]

My Data:
  figures: [file path list, section placement]
  tables: [file path list, section placement]
  data_files: [file path list]

Knowledge Sources:
  knowledge_folder: [path or "none"]
  pdf_folder: [path or "none"]
  web_search: [allowed/not allowed, default allowed]

Settings:
  min_citations: [distinct sources across the whole section, default 5; not applied to Results, combined Results and Discussion, Conclusion, or Abstract]
  paragraphs: [as in the structure map; without one 1-3, default 2; an Abstract is one paragraph within the journal's limit]
  words_per_paragraph: [default 150-250]
  citation_style: APA 7
  language: [bilingual/english, default bilingual]
  results_style: [data-only / with-comparison / with-interpretation, default with-interpretation; for separate Results only]
</task_spec>
```

> `Core message` is the organizing constraint for the whole draft: every paragraph must
> advance it, and anything that does not is cut in Phase 3.5. If the user did not supply
> one, derive a candidate from the sources in Phase 2 and mark it as derived in the output.
> `Target reader` sets how much jargon is unpacked. Keep the decisions settled in the
> structure map and the user's chosen Results format without reconfirming them.
> `data-only` reports findings and necessary orientation; `with-comparison` also allows
> factual comparisons with prior work; `with-interpretation` additionally allows
> evidence-supported explanation needed to understand or evaluate the findings.
> Combined Results and Discussion is a separate section type, not a results_style option.
> `min_citations` counts **distinct sources across the section**. Citations *per paragraph*
> vary by section and are set in one place only — `section_guides/common.md` §인용 밀도.
> Use that table, not a single global number.

### Read the section manual now

The manual says what the section must contain, so read it before the sources: it tells you what
to look for and what to ask the author.

| Section | File in `references/claude_writing_manual/` |
|---|---|
| Introduction | `02_introduction.md` |
| Methods | `03_methods.md` |
| Results | `04_results.md` |
| Discussion | `05_discussion.md` |
| Combined Results and Discussion | `04_results.md` and `05_discussion.md` (part 7) |
| Conclusion | `06_conclusion.md` |
| Abstract, title, keywords | `01_title_abstract.md` |

Open only the file for the section being written, not the folder. Read
`references/section_guides/common.md` with it: citation density, tense, voice, reporting verbs,
abbreviations. Then add to the task spec what the section needs and the inputs lack.

---

## Exploration and Analysis (Phase 2)

Follow the five loops below. `references/writing_template.md` §Loop 1-5 adds the extraction
format, the My Data procedure, the gap-report template, and per-source handling. Open it when a
step needs a format or a rule the summary does not supply.

```
Loop 1: Source Scan
  - List My Data files, Knowledge files (index.md first), and PDFs; choose what to read,
    starting with the sources the structure map names

Loop 2: My Data Description
  - Read figures/tables/data: ranges, groups, patterns, anomalies
    (section_guides/figures_tables.md); grade each number exact or approximate

Loop 3: Literature Reading
  - Read up to 5 Knowledge files first, then more Knowledge/PDF as needed, chosen by the
    patterns found in Loop 2 and by what the section manual requires
  - Extract Claim + Citation pairs

Loop 4: Derived Analysis and Comparison
  - Name the competing explanations, compute the quantities that separate them
    (references/data_analysis.md)
  - Pair My Data patterns with comparable prior work

Loop 5: Gap Check + Web Search
  - Check against the criteria below; search the web if allowed
    (section_guides/web_search.md)
```

**The order of Loops 2 and 3 depends on the section.** Results, combined Results and Discussion,
and Discussion read My Data first, so that its patterns decide which literature to read.
Introduction reads the literature first. Methods starts from the facts the author supplies about
samples and instruments, then reads the method references. Conclusion and Abstract start from the
finished sections of the paper, and use Loops 2-5 only to fill a gap. Loop 4 applies wherever the
section reports or interprets My Data.

Loop 1 counts the sources. At 3 or more Knowledge files, 2 or more PDFs, or figures and
tables both present, read `references/parallel-processing.md` and use subagents within a loop.
Finish one loop before starting the next. One or two sources run sequentially.

### Gap Check Criteria

| Gap Type | Judgment Criteria | Response |
|----------|------------------|----------|
| Insufficient citations | Below minimum citation count (where `min_citations` applies) | Additional PDF/Web search |
| Insufficient comparison data | No prior studies matching My Data patterns | Web search |
| Insufficient recent research | No studies from the last three years | Web search |
| Insufficient interpretation basis | A planned explanation in Results, combined Results and Discussion, or Discussion lacks necessary support | Identify the missing support; consult sources or narrow/defer the explanation |

---

## Writing (Phase 3)

### Step 1. Skeleton

Read `references/claude_writing_manual/00_universal.md`, the principles that hold in every
section. Then write the skeleton: the `Core message`, and for each paragraph one line of claim and
its evidence, in the table of `references/writing_template.md` §골격 확정. With a
structure map, its rows are the skeleton: add the evidence and citations found in Phase 2. Without
one, follow the section manual for order.

Before drafting, check the claims the skeleton rests on against their sources. A claim taken
from a Knowledge file is secondhand (Constraints, Secondary citations). Drop or narrow what the
source does not support.

Do not stop for confirmation. Go straight on to the draft, and give the skeleton table in output
block A so that the author can check the argument afterwards. Mark there a `Core message` you
derived yourself, any interpretation the sources do not settle, any missing facts, and any place
where the text departs from the structure map.

### Step 2. Draft

Turn the skeleton into English prose, following the universal principles, the section
manual, and `common.md`. If they are no longer in context, read them again. Do not translate yet.

Files `00` to `06` of the manual state the rules in force and carry no sources. When the user asks
why a rule holds, or needs a source to give a supervisor or reviewer, look in
`../meta-rewriting/references/source-records/`, which keeps the original entries with their quotes.
If `meta-rewriting` is not installed, say that the source record is not available here.

### Core Rules

**My Data vs Knowledge Distinction Principle:**
- My Data is described directly without citations. Reference as "(Figure 1)", "(Table 2)".
- Knowledge Sources must always be cited in (Author, Year) format.
- When mixing My Data and Knowledge in a single sentence, clearly indicate which is original research and which is prior literature.

**Derived Analysis Rule (Results, combined Results and Discussion, Discussion, figure/table requests):**
- Description is not enough. In Loop 4, list the explanations the data must choose between and
  compute the quantities that separate them, following `references/data_analysis.md`.
- Compute with `scripts/derive.py` or Bash when a data file exists. Never do the
  arithmetic in your head. Values derived from figure readings are approximate (`~`).
- State each derived result's assumption inline, for example
  `[author judgement: SO4 treated as conservative]`. Where the data cannot separate two
  explanations, say so. That is a result.
- Where derived results and their explanation go is set in `04_results.md` part 3. Do not invent
  a mechanism merely to give a derived result an interpretation.

**Source Language Discipline** — guards against plagiarism and against distorting what a
source said:
- Restate everything you borrow in your own wording. The Claim strings collected in Loop 3
  are *notes*, not draft text. A sentence from a Knowledge markdown, PDF, or web page
  reaches the manuscript only as a marked quotation.
- Where exact wording genuinely carries the point, quote it — quotation marks, the source,
  and kept short.
- Restate at the original's scope, strength, and emphasis. A sample-level finding stays
  sample-level; a hedged finding stays hedged. This is the one place that rule lives —
  it governs Phase 3 drafting and Phase 4 Step 3 alike.

---

## Revision (Phase 3.5)

The draft from Phase 3 is a first pass, not the output. Run one revision pass before
verification. **Work global-first, local-last** — fixing commas in a paragraph that is
about to be deleted is wasted effort. Revise the English only.

### Global pass (logic and focus)

- [ ] **Core message test** — name in one clause what each paragraph adds to the `Core message`.
      Delete a paragraph with no answer, or one whose removal loses nothing. If it comes from
      the structure map, keep it and report the problem in block A.
- [ ] **Interpretation placement** — does it follow `04_results.md` part 3 and the structure map?
      Do not remove an explanation simply because the heading is Results.
- [ ] **Order** — do the paragraphs follow the skeleton (and the section manual, without a map)?
      Do Results and Discussion follow the same sequence as Methods?
- [ ] **Coverage** — is any claim in the section left unsupported, and is any collected
      source left unused for no reason?
- [ ] **Analysis depth** (Results, combined Results and Discussion, Discussion, figure/table requests) — does the draft
      use at least one derived quantity to separate competing explanations, or say
      that the data cannot? Is any Results citation there only to reach a count?

### Local pass (language)

- [ ] The draft holds up against `claude_writing_manual/00_universal.md`, the section file, and the
      settings in `section_guides/common.md`

Record what changed in this pass — it feeds A) Approach Checklist.

---

## Verification (Phase 4)

The five steps below are the sequence — follow them directly.
`references/citation-and-verification.md` supplies what each step needs: in-text citation
forms per source type, APA 7 required fields, the Step 3 fidelity procedure, the
post-verification correction rules, and the report template Step 5 fills in.

### Verification Summary

```
Step 1: Citation-Reference matching (in-text citations <-> References)
Step 2: APA 7 format verification (required fields, formatting)
Step 3: Claim-Source fidelity (does the cited work actually support the claim?)
Step 3b: Derived-number check (recompute every derived value in the text from the
         data with scripts/derive.py or Bash; check every summary sentence, such as
         "most of the decrease occurred between X and Y", against those numbers)
Step 4: Source-specific verification (Knowledge original cross-check, PDF metadata, Web URL)
Step 5: Generate verification report (PASS / ISSUES FOUND status + issue list)
```

**Step 3 is not optional.** Steps 1-2 only prove that a citation *exists* and is formatted
correctly. They cannot catch misattribution — citing a real paper for a claim it does not
make. For every claim-citation pair, go back to the source text and confirm the source
states it. Mark anything you cannot confirm as `[unverified claim]` and report it.

**Before the Step 5 report, recheck what verification changed.** Read each corrected or deleted sentence in its
paragraph: the paragraph must still hold together, and the correction must not contradict another
sentence. Repeat Step 3 or 3b for a sentence that now makes a different claim.

### Verification Checklist
- [ ] All in-text citations exist in References
- [ ] No orphan references
- [ ] APA 7 format compliance
- [ ] **Each claim is supported by the source cited for it** (not just that the source exists)
- [ ] **Citations inherited from a Knowledge file were traced to their original source**,
      or are flagged as unverified secondary citations
- [ ] My Data references (Figure/Table) match actual files
- [ ] **Every supplied figure/table is referenced somewhere in the text** (reverse check)
- [ ] Values read from figure images are marked approximate unless taken from raw data
- [ ] **Every derived value was recomputed and matches; no summary sentence contradicts
      the draft's own numbers**
- [ ] No r, R², slope or p value appears unless the data or a stated computation supplies it
- [ ] No fabrication of DOI/URL/year/author
- [ ] No verbatim sentences carried over from sources without quotation marks

---

## Korean Translation

For bilingual output, translate once the English is verified.

- Say what the English says, at the same strength and scope. If the translation shows a problem in
  the English, correct the English first.
- Keep academic terms consistent, and keep (Author, Year) citations in English.

---

## Output Format

The seven blocks below are the deliverable. `references/writing_template.md` §출력 형식 상세
holds the fill-in template for each, including the G) AI Assistance Log disclosure draft.

All output consists of the following 7 sections:

| Section | Content |
|---------|---------|
| A) Approach Checklist | 3-8 step task summary (English + Korean) and the skeleton table |
| B) Source Summary | Summary by source type + gap report |
| C) Main Text | English paragraphs + Korean translation |
| D) References | APA 7, single alphabetical list (no source-type grouping/markers) |
| E) Self-Assessment | Quality checklist (self-reported — not quality assurance) |
| F) Verification Report | Reference verification report |
| G) AI Assistance Log | What this skill did and did not do + disclosure draft |

**C) Main Text is a draft, not a finished section.** Label it as such. The author decides
the argument, validates the interpretation, and owns the final wording. Where a sentence
rests on an interpretive judgement the sources do not settle, flag it inline for the author.

**E) and F) are self-reports.** A `✅ PASS` means the checks in this run found no issues,
not that the text is correct. State that alongside the verdict, and cite the file or item
that each check was verified against rather than asserting quality in the abstract.

---

## Constraints

### Citation Strictness
- Transcribe every DOI, URL, year, and author name from the source in front of you.
  A field you cannot see gets `[missing: field]`
- Web search results carry their source and access date
- **Secondary citations**: Claim-Citation pairs harvested from a Knowledge markdown are
  secondhand — the Knowledge file reports what some other paper said. Before citing that
  original author, confirm the claim against the original work. If the original is not
  available, either cite it as reported (`as reported in [Knowledge source]`) or mark the
  pair `[unverified secondary citation]`. Never present an unchecked secondhand citation
  as if the original had been read.

### Interpretation Boundary
- Map every causal or mechanistic statement to the study analysis, inspected literature,
  or explicit theoretical assumptions that support it. Distinguish a mechanism tested
  here from a literature-supported possibility and an untested author hypothesis.
  A literature citation alone does not establish the mechanism in this study.
- An untested hypothesis may be identified as such when needed for the argument and
  grounded in a stated rationale. A hedge alone does not supply that rationale.
- Where an interpretation is needed and no source covers it, write
  `[interpretation needed — no supporting source]` and identify the needed evidence.
  Moving an unsupported explanation to Discussion does not resolve the problem.

### My Data Handling

Citation form for My Data is set once, in Phase 3 Core Rules. What follows is about
the numbers themselves.

- Carry Figure/Table numbers through exactly as the source files number them
- Report each value as the data file states it
- Derive only from values the inputs hold: no site-level value for a variable that the
  inputs give only as summary statistics, and nothing interpolated across a missing value
- **Values read off a figure image are approximations.** If raw data (CSV/Excel) exists,
  take numbers from it. Numbers read only from an image are written with `~` and must be
  confirmed by the author before they stand as reported values. If axis labels, units, or
  the legend are unclear, ask — do not estimate.

---

## References File Guide

| File | Read when | What only this file has |
|------|-----------|-------------------------|
| `references/writing_template.md` | Phase 2, the skeleton, and the output | Extraction formats, My Data analysis procedure, gap-report template, skeleton table, per-source handling, output templates |
| `references/data_analysis.md` | Loop 4 — Results, Discussion, figure/table requests | Competing-explanation procedure, menu of derived quantities with the assumption each needs |
| `scripts/derive.py` | Loop 4 and Phase 4 Step 3b, when a CSV exists | Ratios, dilution-only predictions, step and cumulative change, first-order constants; missing values stay missing |
| `references/parallel-processing.md` | Loop 1 counts 3+ Knowledge files, 2+ PDFs, or figures and tables both | Dispatch thresholds, subagent prompts, merge rule |
| `references/section_guides/common.md` | Phase 1, before the sources — every section | Citation density, tense table, voice policy, reporting verbs, abbreviations, wording to replace |
| `references/section_guides/figures_tables.md` | Loop 2 — when reading a figure or table | Figure and table reading steps, description patterns by figure type, combined interpretation |
| `references/section_guides/web_search.md` | Loop 5 — when a web search is run | Query construction, trusted academic sources, source priority |
| `references/citation-and-verification.md` | Phase 4 | APA 7 required fields, in-text forms per source type, Step 3 fidelity procedure, report template, post-verification correction rules |
| `references/claude_writing_manual/` | Section file in Phase 1; `00_universal.md` before the skeleton | `00_universal.md`: the principles that hold in every section. Section files `01`–`06`: what the section must contain and how to write it; `04_results.md` sets interpretation placement and `05_discussion.md` part 7 covers combined Results and Discussion. `DECISIONS.md` only when the user asks for the sources behind a journal-bound question |

---

**Version**: 1.8.0 (2026-12-22) — a structure map from `meta-writing-mapping` is a direct starting
point, and `writing.local.md` is optional.
