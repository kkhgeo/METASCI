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

**Knowledge Sources:** use the Knowledge files to find what is known and where. For a claim the
paragraph rests on, open the paper itself when it is available. The Knowledge file is an index and a
memory aid, not the authority. Search the web for what neither covers.

---

## Starting Point

Take what the run needs from these places, in this order. What the user says in the request wins.

1. **A structure map** from `meta-writing-mapping`: in the conversation, a file the user names, or
   `outline.md` in the working folder. When there is one, follow **Writing from a Structure Map**.
2. **The working folder itself:** look for the figures, tables, data, Knowledge files, and PDFs.

Settings that none of these give take the defaults in the task spec. Ask for a path only when a source
the section needs is in none of these places.

---

## Writing from a Structure Map

When there is a map, it is the plan. Do not make another one. Take the structure and the claims from
it, ask the author what only they can answer, and write **one paragraph at a time**.

### Read the map

A map can cover the whole manuscript and keep old versions beside current ones. List its headings
first (`grep -n '^#'`), then read only: the core message and the notes under it, the section-level
plan, the part for the requested section, what other sections ask of it, and the log of decisions
and open items. Take from these:

- **Paragraphs:** each one's name, role, claim, evidence, and order, from the current table. Count
  its rows; a number in the text may be out of date.
- **Core message:** the map's own. Derive one from the claims only if the map has none.
- **Writing rules:** tense, terms, banned phrases, which numbers may appear, how to mark a missing
  fact. They override this skill's defaults.
- **Writing settings:** the section `집필 설정`, if the map has one (below).
- **Open questions** that touch the section.

How to read it:

- **The latest decision wins.** Compare the dates in the table, the descriptions, and the log. The log
  may drop a sentence that a description still contains. Skip what is marked old or removed.
- **Separate content from notes by meaning, not by verb ending.** Why a paragraph sits where it
  does, what is a proposal, what to check, and what changed are notes to the author. Keep them out
  of the manuscript.
- **Do not redraft finished text.** If the map or the section file says a paragraph is written or
  approved, leave it and say so. Read it for terms, tense, and what has already been said.
- **What the map dropped stays out of the text**, in every section, not only where the note sits. This
  covers evidence, comparisons, and readings marked as considered but not used. Before adding
  evidence that the paragraph's row does not list, search the whole map for it.
- **The map is a plan, not evidence.** Check its numbers, claims, and figure and table labels against
  the sources. It names sources more often than it gives paths, so look for the files beside the
  map and in the working folder.

If the request names no section or paragraph, or everything in it is already written, list what is
unwritten and ask which to write.

### Settle the writing settings once

The first time you write from a map that has no `집필 설정` section, read the map and look through the
working folder. Then ask the author, in one message, only for the settings those leave unknown.
Usually these are where the source folders are, the target journal, and, before Results, how far
Results may interpret (`results_style`). Send the questions for the first paragraph in the same message. If nothing is
unknown, ask nothing.

Offer in that message to record the answers in the map, and write them only if the author agrees. Add
one short section at the end of the file and change nothing else:

```markdown
## 집필 설정 (YYYY-MM-DD)

- 자료 위치: [그림, 표, 데이터, Knowledge, PDF 폴더]
- 결과에서 해석하는 범위: [답]
- 투고할 학술지: [이름 또는 미정]
```

Record only what the map does not already say, so that each fact stays in one place. Write `미정` for
what the author has not decided, and do not ask it again unless a paragraph depends on it. Later
paragraphs and sessions read this section instead of asking. If the author changes a setting, update
its line. If they decline, or the map is not a file, keep the answers for this conversation only.

### Write one paragraph at a time

Once per section, read the section manual, `common.md`, `00_universal.md`, and the finished sections.
Then, for each unwritten paragraph in the map's order:

1. **Ask.** State the paragraph's claim in one line, then ask only what the map and the sources leave
   open and the author alone can settle: a fact the map marks for the author, two decisions that
   conflict, a choice that changes the claim. Wait for the answer. With nothing to ask, go on to the draft. Do not ask for
   approval of a plan the map already holds.
2. **Read** the figures, data, and literature this paragraph rests on (Phase 2, for this paragraph).
3. **Draft, revise, and verify** it (Phases 3 to 4), then translate it. If a question went unanswered,
   leave the map's own mark, such as `[author: ...]`, or `[missing: ...]` if it has none.
4. **Hand it over and wait.** Give the English, the Korean, and the references it cites. List what
   departs from the map and why, what is still marked, and any decision the map should record. In the
   same message, ask the questions for the next paragraph.

Write the paragraph the map asks for. If the evidence suggests a better claim or order, a finding the
map lacks, or a use for something it dropped, say so in one or two sentences when you hand it over,
and leave the decision to the author.

Revise from the author's comments before moving on. If they ask for the whole section at once, ask
all the questions first, then write through without stopping.

Save approved paragraphs in the section file the map names, if it names one, without touching the
text already there. Do not edit the map, apart from the `집필 설정` section the author agreed to. After the last paragraph, check the section as a whole and
give the closing blocks of **Output Format**.

If the map plans sections only, propose the paragraphs of the requested section in a short list,
and settle them with the author before the first paragraph. If it plans sentences, keep their order
as far as later decisions keep them.

---

## Order of Work

Without a map, write the section in one run, in this order. With a map, each paragraph goes through
steps 2 to 7, reusing what earlier paragraphs already read and established.

| Step | Do | Read at this point |
|---|---|---|
| 1 | Read the structure map if there is one, fill in the task spec, ask only for what is missing (Phase 1) | The section manual and `section_guides/common.md` |
| 2 | Scan, read, and analyse the sources (Phase 2) | `writing_template.md` for formats; `figures_tables.md` for figures and tables; `data_analysis.md` for derived analysis |
| 3 | Write the skeleton, check its key citations (Phase 3) | `00_universal.md`, just before the skeleton |
| 4 | Draft in English (Phase 3) | |
| 5 | Revise (Phase 3.5) | |
| 6 | Verify, correct, recheck what changed (Phase 4) | `citation-and-verification.md` |
| 7 | Translate into Korean if bilingual, then assemble the output | `writing_template.md` §출력 형식 상세 |

The rules under **Constraints** hold from the first step to the last.

---

## Input Parsing (Phase 1)

Fill in the task spec from the request, the map, and the working folder, then read the section manual (below). Ask
only for what is missing and cannot be found in the files, in one message. Otherwise go on without
stopping.

```xml
<task_spec>
Core topic: [topic]
Section: [Introduction/Methods/Results/Results and Discussion/Discussion/Conclusion/Abstract]
Scope: [full section/specific part]
Focus: [perspective/objective]
Core message: [the single central claim this text must land — one sentence; "to be derived" if not supplied]
Structure map: [path; paragraphs to write and paragraphs already finished; the map's writing rules;
  open questions; or "not provided"]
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
  length: [as in the structure map, the journal's limit, or the author's request; otherwise as many paragraphs as there are claims to make; an Abstract is one paragraph]
  citation_style: APA 7
  language: [bilingual/english, default bilingual]
  results_style: [data-only / with-comparison / with-interpretation, default with-interpretation; for separate Results only]
</task_spec>
```

> `Core message` organizes the draft, and the evidence can change it. If a null, unfavourable, or
> unexpected result strains it, keep the result and revise the message; if the message is the
> map's or the author's, tell the author. If the user did not supply one, derive a candidate from
> the sources in Phase 2 and mark it as derived in the output.
> Length follows the claim: a paragraph ends when its claim is supported and qualified.
> `Target reader` sets how much jargon is unpacked. Keep the decisions settled in the
> structure map and the user's chosen Results format without reconfirming them.
> `data-only` reports findings and necessary orientation; `with-comparison` also allows
> factual comparisons with prior work; `with-interpretation` additionally allows
> evidence-supported explanation needed to understand or evaluate the findings.
> Combined Results and Discussion is a separate section type, not a results_style option.
> There is no target number of citations. `section_guides/common.md` §인용 says when a claim needs one.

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
`references/section_guides/common.md` with it: when to cite, tense, voice, reporting verbs,
abbreviations. Then add to the task spec what the section needs and the inputs lack.

---

## Exploration and Analysis (Phase 2)

Reading is done when every claim the paragraph makes has a source or a value behind it, or is marked
as lacking one. The five loops below name the kinds of work, not a fixed sequence: move between them
as the evidence requires, and look up literature when the analysis calls for it.

`references/writing_template.md` §Loop 1-5 adds the extraction format, the My Data procedure, and
per-source handling. Open it when a step needs a format or a rule the summary does not supply.

```
Loop 1: Source Scan
  - List My Data files, Knowledge files (index.md first), and PDFs; choose what to read,
    starting with the sources the structure map names

Loop 2: My Data Description
  - Read figures/tables/data: ranges, groups, patterns, anomalies
    (section_guides/figures_tables.md); grade each number exact or approximate

Loop 3: Literature Reading
  - Choose what to read by the patterns found in Loop 2 and by what the section manual
    requires; open the paper itself for the claims the paragraph rests on
  - Extract Claim + Citation pairs

Loop 4: Derived Analysis and Comparison
  - Where a pattern needs explaining, name the competing explanations and compute the
    quantities that separate them (references/data_analysis.md)
  - Pair My Data patterns with comparable prior work

Loop 5: Gap Check + Web Search
  - Check against the criteria below; search the web if allowed
    (section_guides/web_search.md)
```

**What to read first depends on the section.** Results, combined Results and Discussion, and
Discussion read My Data first, so that its patterns decide which literature to read. Introduction
reads the literature first. Methods starts from the facts the author supplies about samples and
instruments, then reads the method references. Conclusion and Abstract start from the finished
sections of the paper, and go back to the sources only to fill a gap. Loop 4 applies wherever the
section explains a pattern in My Data.

Read the author's figures, tables, and data yourself, together. Consider subagents only for a large
set of papers that can be read independently (`references/parallel-processing.md`).

### Gap Check Criteria

| Gap Type | Judgment Criteria | Response |
|----------|------------------|----------|
| Unsupported claim | A planned claim rests on prior work and no source read so far supports it | Additional PDF/Web search; narrow the claim or report the gap if none is found |
| Insufficient comparison data | No prior studies matching My Data patterns | Web search |
| Possibly outdated basis | The claim depends on the current state of the field, such as a gap or a novelty claim, and no recent work was checked | Web search for recent work |
| Insufficient interpretation basis | A planned explanation in Results, combined Results and Discussion, or Discussion lacks necessary support | Identify the missing support; consult sources or narrow/defer the explanation |

---

## Writing (Phase 3)

### Step 1. Skeleton

Read `references/claude_writing_manual/00_universal.md`, the principles that hold in every
section. Then write the skeleton: the `Core message`, and for each paragraph one line of claim and
its evidence, in the table of `references/writing_template.md` §골격 확정. With a
structure map, the row of the paragraph in hand is the skeleton: add the evidence and citations found
in Phase 2. Without one, follow the section manual for order.

Before drafting, check the claims the skeleton rests on against their sources. A claim taken
from a Knowledge file is secondhand (Constraints, Secondary citations). Drop or narrow what the
source does not support.

Do not stop to have the skeleton approved. Go straight on to the draft. Without a map, give the
skeleton table with the output so that the author can check the argument afterwards.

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
- Where a paragraph explains a pattern, ask which explanations the data could tell apart, and
  compute what separates them, following `references/data_analysis.md`. This is usually what turns
  a description into an analysis. Where nothing is being explained, describe and move on.
- Compute with `scripts/derive.py` or Bash when a data file exists. Never do the
  arithmetic in your head. Values derived from figure readings are approximate (`~`).
- State each derived result's assumption inline, for example
  `[author judgement: SO4 treated as conservative]`. Where the data cannot separate two
  explanations, say so. That is a result.
- If the map allows only numbers from finished tables and figures, use derived values to test the
  interpretation, keep them out of the text, and suggest the useful ones when you hand over.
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

- [ ] **What each paragraph is for** — say what the reader would lose without it. Cut repetition and
      background that nothing depends on. Keep a null, unfavourable, or unexpected result even when
      it does not support the `Core message`. If the paragraph comes from the structure map, keep
      it and tell the author.
- [ ] **Interpretation placement** — does it follow `04_results.md` part 3 and the structure map?
      Do not remove an explanation simply because the heading is Results.
- [ ] **Order** — do the paragraphs follow the skeleton (and the section manual, without a map)?
      Do Results and Discussion follow the same sequence as Methods?
- [ ] **Coverage** — is any claim left unsupported? Is any citation there only because the source
      was collected?
- [ ] **Analysis depth** — where the draft explains a pattern in My Data, has it used what the data can
      say about the alternatives, or said that the data cannot separate them?

### Local pass (language)

- [ ] The draft holds up against `claude_writing_manual/00_universal.md`, the section file, and the
      settings in `section_guides/common.md`

- [ ] With a map: look for each phrase the map bans, in its English form too, and check its tense and terms

---

## Verification (Phase 4)

The five steps below are the sequence — follow them directly.
`references/citation-and-verification.md` supplies what each step needs: in-text citation
forms per source type, APA 7 required fields, the Step 3 fidelity procedure, the
post-verification correction rules, and the tables of the full verification report.

### Verification Summary

```
Step 1: Citation-Reference matching (in-text citations <-> References)
Step 2: APA 7 format verification (required fields, formatting)
Step 3: Claim-Source fidelity (does the cited work actually support the claim?)
Step 3b: Derived-number check (recompute every derived value in the text from the
         data with scripts/derive.py or Bash; check every summary sentence, such as
         "most of the decrease occurred between X and Y", against those numbers)
Step 4: Source-specific verification (Knowledge original cross-check, PDF metadata, Web URL)
Step 5: Report what the author must act on, once each (Output Format, Notes to the author)
```

**Step 3 is not optional.** Steps 1-2 only prove that a citation *exists* and is formatted
correctly. They cannot catch misattribution — citing a real paper for a claim it does not
make. For every claim-citation pair, go back to the source text and confirm the source
states it. Mark anything you cannot confirm as `[unverified claim]` and report it.

**Before the Step 5 report, recheck what verification changed.** Read each corrected or deleted sentence in its
paragraph: the paragraph must still hold together, and the correction must not contradict another
sentence. Repeat Step 3 or 3b for a sentence that now makes a different claim.

### Verification Checklist

What the steps above do not cover:

- [ ] Each causal or mechanistic statement names what supports it (Interpretation Boundary)
- [ ] Figure and table references match the actual files, and every figure or table supplied for this
      section or paragraph is mentioned
- [ ] Values read from figure images carry `~` unless taken from raw data
- [ ] No r, R², slope or p value appears unless the data or a stated computation supplies it
- [ ] No sentence is carried over from a source without quotation marks
- [ ] With a map: nothing it dropped has come back into the text

---

## Korean Translation

For bilingual output, translate once the English is verified.

- Say what the English says, at the same strength and scope. If the translation shows a problem in
  the English, correct the English first.
- Keep academic terms consistent, and keep (Author, Year) citations in English.

---

## Output Format

Deliver the text with its references, then what the author needs to act on. Say each thing once, in
the block where it belongs.

| Block | When | Content |
|---|---|---|
| **Main Text** | Always | English paragraphs and the Korean translation, labelled as a draft |
| **References** | Always | APA 7, one alphabetical list, no source-type grouping or markers |
| **Notes to the author** | Always | Only what needs the author: claims that could not be confirmed, approximate readings, missing facts, derived values with their computation and assumptions, a `Core message` or interpretation you supplied, departures from the map, questions. Leave out checks that passed |
| **AI Assistance Log** | Once per section | What this run did and did not do, and a disclosure draft |
| **Full record** | When the author asks, or once after a whole section | Skeleton table, sources read, verification tables |

One paragraph written from a map is handed over as the first three blocks only (**Write one paragraph
at a time**). `references/writing_template.md` §출력 형식 상세 holds the templates.

The author decides the argument, validates the interpretation, and owns the final wording. Where a
sentence rests on an interpretive judgement the sources do not settle, flag it inline. Verification is
a self-report: it can say that this run found no issue, not that the text is correct.

---

## Constraints

### Citation Strictness
- Transcribe every DOI, URL, year, and author name from the source in front of you.
  A field you cannot see gets `[missing: field]`
- Web search results carry their source and access date
- Write "we found no study" only when a search was made, and tell the author where. Otherwise say
  what was not checked in the notes, not in the manuscript
- Keep the reference list in step with the text yourself: add an entry when its details are visible
  in a source you opened, including one found on the web, and drop an entry nothing cites. Report
  these changes in one line. Ask only about entries the author supplied, and about anything that
  changes a claim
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
- Where an interpretation is needed and none of these supports it, write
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
| `references/writing_template.md` | Phase 2, the skeleton, and the output | Extraction formats, My Data analysis procedure, skeleton table, per-source handling, output templates |
| `references/data_analysis.md` | Loop 4 — when a paragraph explains a pattern in My Data | Competing-explanation procedure, menu of derived quantities with the assumption each needs |
| `scripts/derive.py` | Loop 4 and Phase 4 Step 3b, when a CSV exists | Ratios, dilution-only predictions, step and cumulative change, first-order constants; missing values stay missing |
| `references/parallel-processing.md` | A large set of papers can be read independently | What can be split, subagent prompts, merge rule |
| `references/section_guides/common.md` | Phase 1, before the sources — every section | When to cite, tense table, voice policy, reporting verbs, abbreviations, wording to replace |
| `references/section_guides/figures_tables.md` | Loop 2 — when reading a figure or table | Figure and table reading steps, comparison with prior work, combined interpretation |
| `references/section_guides/web_search.md` | Loop 5 — when a web search is run | Query construction, trusted academic sources, source priority |
| `references/citation-and-verification.md` | Phase 4 | APA 7 required fields, in-text forms per source type, Step 3 fidelity procedure, report template, post-verification correction rules |
| `references/claude_writing_manual/` | Section file in Phase 1; `00_universal.md` before the skeleton | `00_universal.md`: the principles that hold in every section. Section files `01`–`06`: what the section must contain and how to write it; `04_results.md` sets interpretation placement and `05_discussion.md` part 7 covers combined Results and Discussion. `DECISIONS.md` only when the user asks for the sources behind a journal-bound question |

---

**Version**: 1.12.0 (2026-12-22) — writing settings live in the structure map: asked once, recorded
with the author's agreement, and read from there afterwards.
