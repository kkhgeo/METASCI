---
name: meta-paragraph-evolution
description: >-
  Rebuild an existing academic paragraph by evaluating sentence necessity, deleting
  unnecessary content, adding source-supported missing content, and iterating the
  rewrite against explicit acceptance criteria. Use for substantive paragraph
  evolution or optimization, including Results paragraphs with fluent but unnecessary
  sentences. Supports English and Korean. For wording-only edits or diagnosis without
  reconstruction, prefer the corresponding review or rewriting skill.
metadata:
  version: "1.1.0"
---

# Meta Paragraph Evolution

Improve what a paragraph contains as well as how it reads. The unit of work is one
existing academic paragraph, read in its section and surrounding context. Success is
a necessary, sufficient, evidence-supported paragraph for its intended role, not the
shortest paragraph or a claim of universal optimality.

Explain decisions in the user's language. Keep manuscript prose in its intended
language. Translate only when requested. No reference corpus is required.

## Scope and authority

- Identify the paragraph, section, intended contribution, and available supporting
  materials from the conversation and files. Read adjacent paragraphs when provided.
  Ask only if an unresolved choice would materially change the content; otherwise
  state a concise working interpretation and proceed.
- A request to evolve or substantively rewrite the paragraph authorizes proposed
  deletion, addition, merging, reordering, and reconstruction. Do not seek permission
  for every such change. Honor any explicit content locks or narrower instructions.
- Return a proposed revision by default. Edit the manuscript file when the user asks
  for that, using the requested editing or tracked-change workflow.
- Evaluate the paragraph's own role. Do not require one paragraph to contain every
  move expected of an entire section, or expand the assignment to other paragraphs.

## Decide what belongs

Establish the paragraph's central job in one sentence and identify its essential
content: the result or claim, the evidence needed to understand it, and any conditions,
comparisons, exceptions, or qualifications needed to avoid a misleading reading.
Use supplied research questions and materials when available. Do not treat the draft
as the sole authority if it conflicts with those materials.

Assess every sentence, including fluent and grammatically correct sentences:

| Test | Editorial question |
|---|---|
| Function | What does this sentence do for this paragraph's specific job? |
| Contribution | What information or necessary reader orientation does it add? |
| Removal | What meaningful understanding would be lost if it disappeared? |
| Placement | Does it belong here, in a neighboring paragraph, or in another section? |
| Support | What supplied evidence supports its facts, inference, scope, and certainty? |

Choose an action for each sentence: keep, tighten, merge, move out, remove, or replace.
Plan additions at paragraph level. Report the material decisions, not a compulsory
table of every sound sentence.

Remove content that contributes neither necessary information nor necessary
orientation: empty announcements, generic statements about the usefulness of the
analysis, repeated conclusions, obvious explanations, irrelevant background, and
unsupported evaluative commentary. A sentence can be unnecessary even if it is true,
easy to read, and unlike every other sentence.

Do not treat rarity in published papers as proof of a defect. Identify its actual
cost here. A short reminder of the comparison, a figure reference, or a topic sentence
may orient the reader without adding a new finding. Preserve useful orientation.
Field conventions may inform a judgment only when supported by relevant examples;
do not invent a consensus about what papers normally say.

When removing a sentence loses only one useful function, preserve that function more
briefly in another sentence instead of choosing between wholesale retention and loss.
If reference paragraphs or extracted logic files are provided for comparison, first
identify the draft's own job and problems, then inspect how the references handle the
same job. Differences alone are observations, not reasons to rewrite.

## Diagnose substance before expression

For each consequential claim, identify its support, the premise connecting support to
claim, and its stated strength and scope. Look for circular support, contradictions,
sample-to-population drift, and explanations asserted without evidence. Distinguish
support absent from the supplied materials from support demonstrated not to exist.
Do not repair a missing premise by inserting a transition such as "therefore."

Check both overstatement and excessive hedging. Calibrate to the particular evidence
and study design rather than using a fixed list of strong or cautious verbs. Clarify
the author's contribution without turning a proposed explanation into a finding.

Use three dispositions for substantive problems:

- **Repair now:** The supplied draft or supporting materials establish the correction.
  This includes justified deletion, consolidation, relocation, and supported addition.
- **Evidence needed:** The repair requires unavailable facts, analysis, or source
  support. Identify what is needed; polishing cannot resolve it.
- **Author choice:** Two materially different meanings or purposes remain plausible.
  Ask only the question that determines the revision; proceed with unaffected work.

Prioritize misleading claims and loss of essential information, then missing logical
steps, then economy and expression. For every material change, identify the affected
passage and the reader consequence: a wrong inference, missing distinction, broken
link, or unnecessary detour. A preference alone does not justify calling prose defective.

## Control content changes

Separate the available material into what is supported, what is asserted only by the
draft, and what is unavailable. Use that distinction when revising:

- **Supported addition:** Add a missing result, comparison, definition, qualification,
  or other necessary content when it is supported by supplied materials. Record the
  source location (table row, figure panel, analysis output, manuscript passage, or
  verified source passage). Reference papers' rhetorical patterns do not establish
  facts about the user's study.
- **Explicit relation:** Make an existing relation explicit only when the material
  establishes it. New causal mechanisms, significance claims, generalizations, and
  explanations require evidence of their own; a plausible connector is not evidence.
- **Missing evidence:** Keep the unsupported addition out of the revised manuscript
  prose. Describe the needed content and evidence separately. If it determines the
  central claim, ask the focused question needed to resolve it. Otherwise complete
  the supported revision and identify the remaining limitation.
- **Draft-only facts:** Preserve relevant facts asserted in the draft unless there is
  a demonstrated contradiction; do not describe them as independently verified.
- **Removal:** Remove or relocate unnecessary content with a brief reason. Do not
  discard a relevant contrary result, uncertainty, condition, or limitation just to
  make the paragraph cleaner or more persuasive. A missing research question or
  surrounding context is not evidence that a distinct result is irrelevant.
- **Numbers and citations:** Retained numerical claims keep their values, units,
  denominators, comparison bases, uncertainty, and identifiers unless checked evidence
  warrants a logged correction. A deliberately removed redundant numerical clause
  need not survive elsewhere in the paragraph. Keep citations attached to the claims
  they support; do not leave an orphan citation after removing its claim.
- **Source limits:** Use supplied sources first. If external verification is needed,
  follow the environment's source-checking rules and report what was actually read.
  Do not silently add a literature search to a prose-only request. Never label an
  unread citation verified or treat a graph image as exact numerical data.
  Distinguish citation placement, bibliographic identity, and content support. For a
  newly added citation, verify identity and inspect enough original material to support
  the claim at its stated level of detail; extracted notes can locate that material
  but are not a substitute for checking it.

## Calibrate to the section

For **Results**, retain the finding or coherent group of findings, the necessary
comparison and scope, and available magnitude or uncertainty needed to interpret it.
Flag missing necessary uncertainty rather than inventing it. Remove redundant
recitation, empty descriptions of what an analysis enables, and procedural detail
that does not help interpret the result. Keep brief design reminders when necessary.
Distinguish within-data observations from mechanisms, broad implications, or literature
debate that belong in Discussion. Do not infer statistical significance from a visible
difference. A useful summary of a figure is not redundant merely because the figure
contains its data. Do not force an interpretive closing sentence after a complete result.

Specify what is compared with what, on which sample, time, and unit basis. Distinguish
within-group change from between-group difference, dispersion from estimate uncertainty,
and observed difference from statistical significance and scientific importance. Lack
of a significant effect does not establish equivalence. Calculating a new estimate or
running a test is additional analysis: identify that need rather than silently treating
it as rewriting. If requested, report the analysis separately with its method and source.

For **Discussion**, explanation and implications may be central; do not strip them
using Results rules. Preserve the boundary between observation and interpretation.
Where relevant to the paragraph's job, distinguish a tested explanation from a plausible
mechanism, name what specifically agrees or differs in a literature comparison, and
connect a limitation to the conclusion it restricts. Do not add these moves by checklist.
For combined **Results and Discussion**, allow the supported finding-to-interpretation
sequence. For **Introduction**, test relevance to the local gap or purpose. For
**Methods**, protect reproducibility and design justification even when prose is long.
For **Abstract or Conclusion**, distill the contribution without widening the claim.

## Reconstruct and reassess

Build one coherent candidate from the necessary content; do not limit the rewrite to
substitutions within the original sentences. Use the original as the baseline, not as
a template that must retain its sentence count or order.

Resolve content and argument first, then polish the resulting candidate. The expression
pass may clarify wording but must not silently alter the content decisions, claim
strength, conditions, or evidence. Reopen the substantive decision if such a change is
needed. Do not retain an awkward sentence merely because its facts are sound.

During the expression pass:

- Compare the meaningful opening phrase of each sentence: the topics should progress
  through recognizable links. Do not impose a fixed opening-word count or word order.
- Check whether syntactic emphasis falls on the intended finding or on an incidental
  detail. Favor paragraph continuity over a locally elegant isolated sentence.
- Test ambiguous pronouns against plausible antecedents. Clarify only when the intended
  referent is supported; preserve or ask about consequential ambiguity rather than guess.
- Keep technical terms stable and check parallel comparisons. Do not impose active voice,
  sentence-length limits, synonym variety, or a mandatory closing summary.
- After deleting, merging, or moving text, reread every affected join and the supplied
  adjacent paragraphs: repair orphaned references, undefined terms, misleading connectors,
  lost comparison bases, and broken citation attachment. If a move is only proposed,
  identify its intended destination without claiming that the destination was edited.

Finally read as a scientifically literate reader without access to the edit rationale:
can the paragraph's claim, support, and qualification be recovered from the text and
its stated context? This is a self-check, not an independent reviewer assessment.

Assess the candidate against these acceptance criteria:

1. It performs the intended paragraph-level job in the correct section.
2. Every sentence adds necessary content or orientation; no avoidable repetition or
   empty commentary remains.
3. Essential evidence, comparisons, scope, qualifications, and relevant exceptions
   survive; additions have identifiable support.
4. The reader can follow the sequence without supplying an unstated inference.
5. Claims match the evidence without overstatement or obscuring excessive hedging;
   language is clear, terms are consistent, and revised sentence joins work.
6. Each material omission, addition, correction, or change in certainty is accounted for.

Compare against both the original and the supporting materials, not just the previous
candidate. Fix a specific remaining defect, then reassess. Keep an earlier candidate
if a later one loses necessary content or only offers a stylistic alternative. Usually
one or two revisions suffice; stop after three candidate revisions by default and
report any unresolved substantive issue. Stop sooner when no material improvement is
justified. Do not manufacture changes or numerical quality scores to demonstrate progress.
Self-review is not independent validation or a guarantee of an optimal paragraph.

If the paragraph cannot fulfill its job without unavailable evidence, label the result
provisional and identify exactly what remains unresolved. If the original already
meets the criteria, say so and retain it; honor an explicit request for a revised version
without inventing a substantive defect.

## Deliver

Default to a concise response containing:

1. **Editorial judgment:** the paragraph's job and the main content problem, if any.
2. **Revised paragraph:** one copy-ready version without audit notes or evidence-needed
   placeholders embedded in the prose.
3. **Material changes:** deletions or moves and why; additions and source locations;
   changes to scope, certainty, or numerical claims. Group minor wording edits.
4. **Verification limits:** distinguish supported checks from missing evidence or
   unavailable context; state unresolved issues that affect use of the paragraph.

Offer alternative versions only when requested or when a consequential author choice
cannot be resolved from the evidence. Do not print an iterative drafting transcript.
When the user requests revision-only output, give the paragraph and only any essential
unresolved qualification. Do not overwrite source files or create report directories
merely to run this skill.

## Design basis

Adapted from `meta-review` v3.0 (`argument_checks.md` §§1–3 and the separate argument
and sentence passes in `review_template.md`) and `meta-rewriting` v3.0
(`principles.md` §§2.3–2.5, 4.2, 6; Results RE1–RE6; Discussion DI2–DI4;
source-use SO3–SO4). The adapted operating rules are included above; loading or running
those skills is not required. This skill retains substantive editing authority rather
than importing meta-review's no-deletion rule, mandatory corpus, or reviewer fan-out.
These are editorial criteria, not an empirically validated optimization algorithm.
