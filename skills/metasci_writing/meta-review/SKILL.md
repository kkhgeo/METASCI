---
name: meta-review
description: >-
  Review of an English academic draft (paragraph or section) in two separate passes. First
  the argument, against how reference papers build the same kind of argument: whether each
  claim is supported, whether its strength and scope match the evidence, whether the line
  of argument holds. Then the sentences, on principle and without a corpus: clarity,
  concision, grammar, connectors, term consistency, register. Triggers: "초고 점검",
  "논증 리뷰", "논증 점검", "문장 점검", "리뷰해줘", "참조 논문 기준으로 논리 봐줘",
  "draft review", "argument review". The argument pass requires reference logic files (an
  extraction-style corpus with papers/{slug}/logic.md, or extraction-logic _logic.md);
  without them use meta-rewriting, or ask for the sentence pass alone. Not for matching
  wording to a corpus (meta-styling), section order and outline (meta-writing-mapping),
  phrase attestation (meta-review-evidence), AI-trace removal (meta-rewriting-antiai), or
  Korean prose (meta-rewriting-korean).
allowed-tools: [Read, Write, Glob, Grep, Agent, AskUserQuestion]
metadata:
  version: "3.1.0"
---

# Meta-Review — argument review, then a sentence check

Two passes that stay apart.

**The argument review** asks whether the draft's argument holds, using the argument
structure of reference papers as evidence. A finding is about a claim, its support, its
strength, or its place in the line of argument. Two kinds of reviewer read the draft
independently. A **reference reviewer** per paper compares the draft with how that paper
builds the same kind of argument. One **outside reader**, a scientist from an adjacent
field with no reference files, tests whether the argument can be followed without the
subfield's unstated assumptions. The orchestrator ranks what they find and gives each
finding one action.

**The sentence check** asks whether each sentence says what it says clearly, briefly and
correctly. One **sentence reviewer** tests the draft against principles of academic
English, with no corpus, and proposes edits that leave the meaning untouched.

The two are judged by different reviewers and reported in different parts of the report.

## What to read, and when

| File | Read it when |
|---|---|
| `references/review_template.md` | Before every run. It is the procedure and the output formats. |
| `references/argument_checks.md` | Before a run with the argument review: §1 to §3 always, the one §4 block for the draft's section, §5 when another section of the manuscript is available. Reference reviewers read the same parts. The outside reader does not read it. |
| `references/sentence_checks.md` | Before a run with the sentence check. The sentence reviewer reads all of it. |

## Division of labor

| Job | Skill |
|---|---|
| **Does the argument hold, judged against reference papers?** | **meta-review (this skill), first pass** |
| **Are the sentences clear, concise, correct and consistent, judged on principle?** | **meta-review (this skill), second pass** |
| Does the draft's wording and structure match the reference papers? Content locked. | `meta-styling` |
| Diagnose and rewrite one paragraph at a time, argument and expression together, no reference files | `meta-rewriting` |
| Section order, paragraph roles, outline | `meta-writing-mapping` |
| Is this phrase attested in published papers? | `meta-review-evidence` |
| Korean manuscript prose | `meta-rewriting-korean`, `meta-proofreading-korean` |

When both are wanted, run this skill first and style the accepted text with `meta-styling`.
The argument review may propose changing what a claim says or how strongly it says it.
The sentence check and `meta-styling` never do. The sentence check rests on principle
(a pronoun with two possible referents is a defect in any field); `meta-styling` rests
on evidence from the corpus (which term and which phrasing these papers use).

## Inputs

1. **Draft and its section** (Abstract, Introduction, Methods, Results, Results and
   Discussion, Discussion, Conclusion). Inline text or a file path. If the section is not
   stated and cannot be read from a heading, ask.
2. **Reference logic files**, one per paper:

   | Form | Logic file |
   |---|---|
   | extraction-style corpus (preferred) | `papers/<slug>/logic.md` |
   | extraction-logic output | `{paper}_logic.md` |

   Resolve in this order: the path the user gave, then `./extractions/`, then a folder
   matching `*style*corpus*` or `Style_*` at or under the working directory, then ask. If
   none exists, say that `extraction-style` or `extraction-logic` produces them and that
   `meta-rewriting` reviews a paragraph without them. Do not start an extraction.
3. **Optional:** the rest of the manuscript, or the counterpart section (the Introduction
   for a Discussion, the Methods for a Results). It enables the checks between sections.
   A subset of papers. "Findings only", which skips the revised text. "Argument only"
   ("논증만"), which skips the sentence check. "Sentences only" ("문장만"), which skips
   the argument review and needs no logic files.
4. **Optional mapping handoff:** the chosen Results format, paragraph role, why an
   interpretation belongs here, its supporting evidence and claim limits, and what
   Discussion will add. Use decisions already supplied; no mapping file is required.
   Treat this as intended structure, not as verification of the claims.

Vocabulary files (`style-vocab.md`, `glossary.md`, `wordlist.tsv`, `phrases.tsv`) are not
read in either pass. They belong to `meta-styling`.

## How a run works

1. **Scope and intent.** Find the logic files. Write one line per draft paragraph saying
   what you read as its intended claim. Show the papers found and those lines, and ask
   once whether to proceed or correct them (AskUserQuestion). The confirmed lines go to
   every reviewer as `confirmed_intent`. Skip the question when the user has already
   stated the intent or told you not to ask.
2. **Independent review.** Launch every reviewer in one response, one Agent call each:
   a reference reviewer per paper, one outside reader, and the sentence reviewer. They
   do not see each other's output. Procedure and prompts: `review_template.md` §2.
3. **Synthesis.** Pool the argument findings, rank them, resolve or expose conflicts, and
   give each finding one action: Revise, Supply, or Ask. `review_template.md` §3.
4. **Argument revisions**, unless the user asked for findings only. They apply the Revise
   actions and nothing else. `review_template.md` §4.
5. **Sentence pass.** Screen the sentence reviewer's findings, reconcile them with the
   argument review, and apply the edits on top of the argument revisions.
   `review_template.md` §5.
6. **Report** in the user's language, with the draft's sentences quoted in the original.
   `review_template.md` §6.

## Rules that do not bend

- **The two passes do not mix.** An argument finding names a claim, its evidence, its
  strength or scope, or its place in the sequence. A sentence finding names wording that
  a reader would misread or stumble on. Neither list borrows from the other, and the
  argument findings are never ranked against sentence edits.
- **A sentence edit changes how, never what.** It keeps every number, citation,
  technical term and hedge, and adds no content and no logical relation. Adding
  "Therefore" between two sentences is an argument change, not a sentence edit.
- **A defect, not a preference.** A sentence is edited only when a reader would misread
  it, when it is wrong, or when it costs effort the content does not require. Two
  wordings that read equally well are the author's choice.
- **No corpus in the sentence check.** Which term or phrasing the field prefers is
  `meta-styling`'s question. One thing under two names inside the draft is this skill's.
- **Map the draft first, then open the reference.** Each reference reviewer writes down
  the draft's claims, evidence and paragraph functions before reading the paper's logic
  file. Mapping a draft against a known target manufactures matches.
- **A reference habit is an observation, not a norm.** A difference from a reference
  paper becomes a finding only when it explains a weakness the checks found. With one or
  two papers, describe a habit as what those papers chose.
- **Every finding carries its evidence and its reader.** Cite the logic file address
  (paragraph and sentence, or section) or the check it rests on, and say what the reader
  cannot follow or would wrongly conclude.
- **Nothing is invented.** If a claim needs evidence, a citation, an analysis or a
  definition that the draft does not contain, say what is missing. Never write it into
  the revised draft.
- **The original stands unless a finding says otherwise.** A sentence with no finding
  against it, in either pass, is carried into the revised text unchanged. Rewording
  sound prose is a defect, not thoroughness.
- **Argument first.** A sentence that still carries an open argument question is marked
  pending in the sentence check: the author may rewrite it when they answer.
- **Claim strength is substance.** A change from `demonstrates` to `suggests`, or to the
  scope of a claim, is shown before and after and listed for the author to accept. It is
  never folded silently into the revised draft.
- **Severity before agreement.** Reviewers share one model, so their agreement shows
  that a problem is easy to see, not that it matters. One reviewer's Critical finding
  outranks a Minor finding that every reviewer raised.
- **Interpretation is not a Results defect by itself.** Explanations, mechanisms,
  literature comparisons, alternative accounts and local limitations may serve the
  understanding or evaluation of a finding even with a separate Discussion. Apply
  `argument_checks.md` §4 against the agreed format, evidence, scope and reader need.
  Preserve the mapping's role division unless a concrete finding warrants changing it.
- **Ask when the mismatch could be deliberate.** If a different order or a missing move
  may be the author's choice, put it as a question.
- **Say what was not checked.** Without the counterpart section the checks between
  sections are reported as not run. Cited sources are not read, so a citation that may
  not support its claim is a candidate, not a verdict.

## Severity of argument findings

Sentence findings have their own three levels (Misreading, Error, Friction), defined in
`sentence_checks.md`.

| Level | Meaning | Examples |
|---|---|---|
| **Critical** | The claim does not follow, or the reader is left with a wrong understanding | Claim with no evidence; claim stronger or wider than its evidence; contradiction; a claim supported by its own restatement |
| **Major** | The reader must reconstruct a step to follow the argument | Unstated link between evidence and claim; an obligatory move missing; interpretation before its data; comparison with prior work that names nothing |
| **Minor** | The argument holds, and an order or emphasis choice weakens it | Contribution placed in a subordinate clause; a limitation listed without what the study can still conclude |

## Output

```
Review_{YYYYMMDD_HHMMSS}/
├── input.md                 draft, section, confirmed intent, papers used
├── reviewer_{slug}.md       one per reference paper
├── reviewer_outside.md      the outside reader
├── reviewer_sentences.md    the sentence reviewer
├── synthesis.md             ranked argument findings, conflicts, checks not run, sentence findings
└── revised_draft.md         before, after each pass, both change logs (absent for findings only)
```

## Error handling

| Situation | Response |
|---|---|
| No logic files found | Ask for the path; name `extraction-style` and `extraction-logic`; offer the sentence check alone, or `meta-rewriting`. Never start an extraction |
| Several corpora found | List them and ask |
| One reference paper | Proceed; say that reference habits come from a single paper |
| The corpus has no section matching the draft's | A documented fused section may inform comparable argument moves; label it as fused and do not use its placement alone as a norm for separate Results. Otherwise run the checks without a reference comparison |
| Section unclear | Ask |
| Draft shorter than two sentences | Say that a paragraph or more is needed for an argument review |
| Korean draft | Stop; point to `meta-rewriting-korean` |
| A reviewer fails | Synthesize from the rest and name the missing reviewer in the report |
| Agent tool unavailable | Play each reviewer in turn, keep each report separate, and record that isolation was by order |

## Usage examples

```
> "이 Discussion 초고를 SCI_kkh 코퍼스로 논증 리뷰해줘"
> "Introduction 점검해줘. kim-2015만 참조하고, 고친 글은 필요 없어"
> "이 Results 단락들, 문장만 점검해줘"
> "Review this Results paragraph against the extractions folder; the Methods section is attached"
```

---

**Version**: 3.1.0 (2026-12-12) — Results interpretation is reviewed by function,
evidence and scope, with the mapping handoff carried into reviewer prompts and synthesis.
Section labels alone do not justify moving or removing an explanation. Reference
corpus requirements and the existing revision permissions are unchanged.

**Previous**: 3.0.0 (2026-12-06) — split into an argument review and a separate,
corpus-free sentence check. Matching wording to reference papers is left for
`meta-styling`; the vocabulary files are no longer read. Taken over from the retired
`meta-proofreading`: the outside-reader persona, actions in place of rewrites for
problems a rewrite cannot fix, the rule against inventing the missing side, severity
ranked before reviewer agreement, intent confirmed before review, and the argument and
sentence checks distilled from its writing manual.
**Previous**: 2.0.0 — four-principle review (argument architecture, prose rhythm, cohesion,
academic register) with a holistic rewrite.
**Consumes**: `logic.md` from `extraction-style` v3.x, or `_logic.md` from `extraction-logic`.
**Status**: not yet evaluated on a real user draft.
