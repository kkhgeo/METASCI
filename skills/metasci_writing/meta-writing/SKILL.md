---
name: meta-writing
description: >
  Draft a manuscript section that does not exist yet, from the user's own figures,
  tables, and data together with prior-literature sources. Use when the user asks
  for a section to be written ("글쓰기", "섹션 작성", "Results 써줘",
  "Discussion 작성", "Results and Discussion 작성", "선행연구 정리"), or for a figure or table to be turned into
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

## Project Settings Load

Before starting, search for `writing.local.md` in the current directory.

- **If found**: Load settings and present a summary to the user for confirmation.
- **If not found**: Guide the user to copy `writing.local.template.md` to create `writing.local.md`. If the user declines, ask for source paths directly.
- **If the user explicitly specifies paths**: These take priority over writing.local.md.

---

## Input Parsing (Phase 1)

Analyze the user request to determine the items below.
After parsing, confirm with the user before proceeding.

```xml
<task_spec>
Core topic: [topic]
Section: [Introduction/Methods/Results/Results and Discussion/Discussion]
Scope: [full section/specific part]
Focus: [perspective/objective]
Core message: [the single central claim this text must land — one sentence]
Mapping handoff: [available paragraph roles, interpretation purposes, supporting evidence,
  claim limits, and planned Discussion extensions; or "not provided"]
Target reader: [specialist / adjacent-field / general — default: adjacent-field]
Request type: [topic/figure/table]

My Data:
  figures: [file path list, section placement]
  tables: [file path list, section placement]
  data_files: [file path list]

Knowledge Sources:
  knowledge_folder: [path or "none"]
  pdf_folder: [path or "none"]
  web_search: [allowed/not allowed]

Settings:
  min_citations: [distinct sources across the whole section, default 5; not applied to Results or combined Results and Discussion]
  paragraphs: [1-3, default 2]
  words_per_paragraph: [150-250]
  citation_style: APA 7
  language: [bilingual/english]
  results_style: [data-only / with-comparison / with-interpretation, default with-interpretation; for separate Results only]
</task_spec>
```

> `Core message` is the organizing constraint for the whole draft: every paragraph must
> advance it, and anything that does not is cut in Phase 3.5. If the user did not supply
> one, derive a candidate from the sources and confirm it before writing.
> `Target reader` sets how much jargon is unpacked. Respect an existing mapping handoff
> and the user's chosen Results format without reconfirming settled decisions.
> `data-only` reports findings and necessary orientation; `with-comparison` also allows
> factual comparisons with prior work; `with-interpretation` additionally allows
> evidence-supported explanation needed to understand or evaluate the findings.
> None requires a fixed number of interpretive sentences or a closing interpretation.
> Combined Results and Discussion is a separate section type, not a results_style option.
> `min_citations` counts **distinct sources across the section**. Citations *per paragraph*
> vary by section and are set in one place only — `section_guides/common.md` §인용 밀도.
> Use that table, not a single global number. Results and combined Results and Discussion
> have no citation quota or cap: cite the support each comparison or explanation needs,
> without adding citations or commentary merely to reach a count.

### Section Reference

| Section | Content | My Data Role | Knowledge Role |
|---------|---------|-------------|----------------|
| Introduction | Background, prior research, gap, objectives | Minimal | Primary (synthesis of prior research) |
| Methods | Methods, techniques, samples | Sample/instrument information | Methodology references/citations |
| Results | Findings and their supported interpretation, within the chosen format | **Primary** (subject of description and interpretation) | Comparison and explanatory support when needed |
| Results and Discussion | Findings connected to interpretation, synthesis and implications | **Primary** (evidence for the argument) | Support for explanation, comparison and wider context |
| Discussion | Interpretation, implications, limitations | **Primary** (subject of interpretation) | Basis for interpretation |

---

## Knowledge Exploration and Analysis (Phase 2)

Explore and analyze sources using the 5-Loop process.

The Loop Summary below is the step sequence — follow it directly. Loops 1-4 of
`references/writing_template.md` add what the summary leaves out: the Claim+Citation
extraction format, the My Data analysis procedure, the gap-report template, web-search
rules, and per-source handling for Knowledge markdown, PDFs, and web results. Open it
when a step needs a format or a rule the summary does not supply.

### Loop Summary

```
Loop 1: Source Scan and Planning
  - Load writing.local.md (if available)
  - Check My Data folder (list figures/tables/data)
  - Check Knowledge folder (index.md, select relevant files)
  - Check PDF folder
  - Establish exploration plan

Loop 2: Knowledge Reading
  - Read selected Knowledge markdown files (up to 5)
  - Extract Claim + Citation pairs
  - Intermediate Result A

Loop 3: My Data Analysis + Additional Sources
  - Analyze My Data figures/tables (extract patterns, values)
  - Derived analysis: name the competing explanations, compute the quantities
    that separate them (writing_template §3-2, references/data_analysis.md)
  - Generate comparison pairs between My Data and Knowledge
  - Read additional Knowledge/PDF files
  - Intermediate Result B

Loop 4: Gap Check + Web Search
  - Verify citation count, topic coverage, recent research, comparison data
  - If insufficient, supplement with Web search (if allowed)
  - Intermediate Result C + Gap Report
```

Loop 1 counts the sources. At 3 or more Knowledge files, 2 or more PDFs, or figures and
tables both present, read `references/parallel-processing.md` and run Loops 2-4 as
subagents — it carries the thresholds and the subagent prompts. One or two sources run
sequentially.

### Gap Check Criteria

| Gap Type | Judgment Criteria | Response |
|----------|------------------|----------|
| Insufficient citations | Below minimum citation count (not checked for Results or combined Results and Discussion) | Additional PDF/Web search |
| Insufficient comparison data | No prior studies matching My Data patterns | Web search |
| Insufficient recent research | No studies after 2023 | Web search |
| Insufficient interpretation basis | A planned explanation in Results, combined Results and Discussion, or Discussion lacks necessary support | Identify the missing support; consult sources or narrow/defer the explanation |

---

## Writing (Phase 3)

Read four things before drafting each section, in this order:

| Read | For |
|---|---|
| `references/writing_template.md` §Loop 5 | The drafting procedure — settle the skeleton, then write prose |
| `references/section_guides/<section>.md` | **How** to write this section — structure, transitions, worked phrasing, section rules |
| `references/section_guides/common.md` | What applies to every section — citation density, tense, voice, reporting verbs, abbreviations, expressions to avoid |
| `claude_writing_manual/00_universal.md` + the matching section file | **What must be in it** — required elements, anti-patterns, and the source behind each |

`<section>` is `introduction`, `methods`, `results`, `discussion`, `abstract`, or `conclusion`.
Open only the file for the section being written. When the section describes a figure or
table, also read `section_guides/figures_tables.md`.

The manual sits at `references/claude_writing_manual/`, inside this skill. Read those two
files, not the folder. It holds 327 principles indexed by section, each carrying a verbatim source
quote, its supporting sources, and its verification status; 131 of them appear in no other
reference here. Open `INDEX.md` when unsure which file covers a topic. When the user asks
why a rule holds, or needs a source to give a supervisor or reviewer, quote the principle's
own citation.

For combined Results and Discussion, read both `section_guides/results.md` and
`section_guides/discussion.md` (its last block covers the combined format), and the
relevant Results and Discussion manual blocks. For
interpretation placement and evidence-calibrated claim strength, the current
`section_guides/results.md` §해석의 배치와 범위 takes precedence over older blanket separation or fixed-strength
advice in the source manual and its diagnostic notes. Preserve source quotations as
historical guidance; do not apply them as universal prohibitions.

Three questions the corpus leaves open — **abstract length, title length, abstract voice** —
are settled by the target journal rather than by evidence. On reaching one, read
`claude_writing_manual/DECISIONS.md`, put both positions to the user with their sources,
and ask which applies. Record the answer in the draft.

First person may carry decisions, interpretations, and arguments. Match claim strength
to the particular evidence and study design; do not impose mid-range verbs on every
claim. `claude_writing_manual/DIAGNOSTIC-MAP.md` records the historical decisions and
the current precedence for Results interpretation.

### Core Rules

**My Data vs Knowledge Distinction Principle:**
- My Data is described directly without citations. Reference as "(Figure 1)", "(Table 2)".
- Knowledge Sources must always be cited in (Author, Year) format.
- When mixing My Data and Knowledge in a single sentence, clearly indicate which is original research and which is prior literature.

**Derived Analysis Rule (Results, combined Results and Discussion, Discussion, figure/table requests):**
- Description is not enough. Before drafting, run writing_template §3-2: list the
  explanations the data must choose between and compute the quantities that separate
  them, following `references/data_analysis.md`.
- Compute with `scripts/derive.py` or Bash when a data file exists. Never do the
  arithmetic in your head. Values derived from figure readings are approximate (`~`).
- State each derived result's assumption inline, for example
  `[author judgement: SO4 treated as conservative]`. Where the data cannot separate two
  explanations, say so. That is a result.
- What the derived quantities show about this data set belongs with the finding.
  Evidence-supported explanations, including literature-based mechanisms, may also
  belong in Results when needed to understand or evaluate that finding. Use
  `section_guides/results.md` §해석의 배치와 범위 for placement,
  evidence and scope; reserve broader synthesis
  and extensions for Discussion when separate. Do not invent a mechanism merely to
  give a derived result an interpretation.

**Paragraph Writing Rules:**
1. Topic sentence: Begin with the central claim
2. Evidence: Cite Knowledge Sources at the density set for this section in
   `section_guides/common.md` §인용 밀도
3. Transitions: Connect to the previous paragraph's last idea
4. Concluding sentence: Add an implication or transition only if it contributes needed
   meaning; do not force a closing interpretation or repeat a completed finding
5. Source diversity: Mix different source types when possible
6. One idea per sentence: Split sentences that carry two independent claims
7. Density: Every sentence must earn its place. Cut wording that adds no information
8. Reader level: Unpack terms an `adjacent-field` reader would not know, unless
   `Target reader: specialist` was set

**Source Language Discipline** — guards against plagiarism and against distorting what a
source said:
- Restate everything you borrow in your own wording. The Claim strings collected in Loop 2
  are *notes*, not draft text. A sentence from a Knowledge markdown, PDF, or web page
  reaches the manuscript only as a marked quotation.
- Where exact wording genuinely carries the point, quote it — quotation marks, the source,
  and kept short.
- Restate at the original's scope, strength, and emphasis. A sample-level finding stays
  sample-level; a hedged finding stays hedged. This is the one place that rule lives —
  it governs Phase 3 drafting and Phase 4 Step 3 alike.
- Choose each reporting verb to match what the cited author actually did, and a fresh verb
  for each consecutive citation. The verb-to-action table is in
  `section_guides/common.md` §Reporting verb 선택.

**Bilingual Output:**
- English first, followed by Korean translation
- Maintain consistency of academic terminology
- Keep (Author, Year) citations in English even in Korean text

---

## Revision (Phase 3.5)

The draft from Phase 3 is a first pass, not the output. Run one revision pass before
verification. **Work global-first, local-last** — fixing commas in a paragraph that is
about to be deleted is wasted effort.

### Global pass (logic and focus)

- [ ] **Core message test** — does every paragraph advance the `Core message`? Name the
      contribution of each paragraph in one clause. A paragraph with no answer gets cut.
- [ ] **Interpretation placement** — retain explanations needed to understand or
      evaluate a finding, consistent with the chosen format and mapping handoff. Check
      their evidence and scope; do not remove them simply because the heading is Results.
      Where Discussion repeats an explanation, identify what new synthesis it adds.
- [ ] **Deletion test** — remove each paragraph in turn. If nothing downstream breaks and
      no information is lost, delete it permanently.
- [ ] **Order** — do the paragraphs follow the order set in `writing_template.md` §5-3?
      Do Results and Discussion follow the same sequence as Methods?
- [ ] **Coverage** — is any claim in the section left unsupported, and is any collected
      source left unused for no reason?
- [ ] **Analysis depth** (Results, combined Results and Discussion, Discussion, figure/table requests) — does the draft
      use at least one derived quantity to separate competing explanations, or say
      that the data cannot? Is any Results citation there only to reach a count?

### Local pass (language)

- [ ] Sentences carrying two claims are split (Rule 6)
- [ ] Wording that adds no information is cut (Rule 7)
- [ ] Reporting verbs are varied and match the cited author's stance
- [ ] Terms unfamiliar to the `Target reader` are unpacked at first use
- [ ] Tense and terminology are consistent across the whole section, and the English and
      Korean versions still say the same thing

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

## Output Format

The seven blocks below are the deliverable. `references/writing_template.md` §출력 형식 상세
holds the fill-in template for each, including the G) AI Assistance Log disclosure draft.

All output consists of the following 7 sections:

| Section | Content |
|---------|---------|
| A) Approach Checklist | 3-8 step task summary (English + Korean) |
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

### Quality Standards
- Spread the section's support across several sources rather than leaning on one
- Cite selectively — carry the claims the argument rests on. Statements the field treats
  as self-evident stand without a citation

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
| `references/writing_template.md` | Phase 2-3 | Extraction formats, My Data analysis procedure, gap-report template, web-search rules, per-source handling, output templates |
| `references/data_analysis.md` | Loop 3 §3-2 — Results, Discussion, figure/table requests | Competing-explanation procedure, menu of derived quantities with the assumption each needs, where derived results go |
| `scripts/derive.py` | Loop 3 §3-2 and Phase 4 Step 3b, when a CSV exists | Ratios, dilution-only predictions, step and cumulative change, first-order constants; missing values stay missing |
| `references/parallel-processing.md` | Loop 1 counts 3+ Knowledge files, 2+ PDFs, or figures and tables both | Dispatch thresholds, subagent prompts, merge rule |
| `references/section_guides/<section>.md` | Phase 3, 3.5 — only the section being written | **How** to write it: structure, transitions, worked phrasing, section rules. `results.md` also sets interpretation placement; `discussion.md` also covers combined Results and Discussion |
| `references/section_guides/common.md` | Phase 3, 3.5 — every section | Citation density, tense table, voice policy, reporting verbs, abbreviations, expressions to avoid |
| `references/section_guides/figures_tables.md` | Phase 3 — when describing a figure or table | Figure and table reading steps, description patterns by figure type, combined interpretation |
| `references/section_guides/web_search.md` | Loop 4 — when a web search is run | Query construction, trusted academic sources, source priority |
| `references/citation-and-verification.md` | Phase 4 | APA 7 required fields, in-text forms per source type, Step 3 fidelity procedure, report template, post-verification correction rules |
| `references/claude_writing_manual/` | Phase 3 — per section, `00_universal.md` + the section file | **What must be in it**: required elements, anti-patterns, and a verbatim source quote behind each. `DECISIONS.md` for the three journal-bound questions; `DIAGNOSTIC-MAP.md` when references appear to disagree |

The section guides and the manual do not substitute for each other. Writing Methods,
`methods.md` and `common.md` give the sentence patterns and the passive-voice policy; that the
section needs an ethics-approval statement, pre-specified subgroups, primary and secondary
endpoints, and supplier contacts for materials is in the manual alone. The Introduction
anti-patterns — opening with your own lab's development history, opening with praise for
the field, restating the abstract, chaining objectives together — are in the manual alone.

---

**Version**: 1.4.1 (2026-12-22) — `section_guides.md` is split into one file per section
under `references/section_guides/`; the guidance itself is unchanged.
