# Review — procedure and formats

Read before every run. §1 and §3 to §7 are the orchestrator's. §2 is given to the
reviewers. `argument_checks.md` and `sentence_checks.md` hold what is tested; this file
holds how. The argument review (§2.1 to §2.4, §3, §4) and the sentence pass (§2.5, §2.6,
§5) are separate: different reviewers, different findings lists, different parts of the
report.

---

## 1. Scope and intent

1. **Get the draft.** Inline text or a file. Number its paragraphs and sentences
   (`P2-S3`) for internal use.
2. **Fix the section.** Stated by the user, or read from a heading. Otherwise ask. A
   combined "Results and Discussion" is its own section type.
   Record `interpretation_context`: the chosen Results format and any supplied mapping
   handoff (paragraph role, purpose of its interpretation, supporting evidence, scope,
   and planned Discussion extensions). Use existing decisions without another approval
   step. If absent, record "not provided — assess function and support without assuming
   a results-only format". Include this concise context in all reviewer prompts.
3. **Find the logic files** in the order SKILL.md gives. Record which form each paper
   uses and which heading of its logic file covers the draft's section. A paper that
   fuses sections (for example "Results and discussion") is matched to that fused section.
   Label that match explicitly; a corpus R label alone does not show separate Results.
4. **Note what else is available.** If the rest of the manuscript or a counterpart
   section was given, the checks between sections (`argument_checks.md` §5) can run.
   Otherwise they are recorded as not run.
5. **Fix the passes.** Both run by default. "Argument only" skips the sentence pass
   (§2.5, §2.6, §5). "Sentences only" skips the argument review (items 3, 4, 6 and 7
   here, §2.1 to §2.4, §3, §4) and needs no logic files.
6. **Read the intent.** For each paragraph write one line: the claim you take it to be
   making. Read it from the draft; do not improve it.
7. **Confirm once.** Show the papers found and the intent lines, and ask whether to
   proceed or correct them. Skip this when the user already stated the intent or said
   not to ask. With no question tool, ask in plain text and wait. Corrected lines
   replace yours. The result is `confirmed_intent`. When the
   question was skipped, the lines are your reading: label them "as read, not confirmed"
   in `input.md` and in every reviewer prompt, and say so in the report. For a paragraph
   whose claim cannot be read, write "no claim readable".
8. **Create the output folder and write `input.md`** (format in §6). Name the folder from
   the current date and time; if the time is not available, use the date and a running
   number.

---

## 2. Independent review

Launch all reviewers in one response, each as a general-purpose agent: one reference
reviewer per paper, one outside reader, and one sentence reviewer. All of them read the
draft as the author wrote it. No reviewer sees another's output. Each
reviewer writes its own report file; read the files when all have returned. If a reviewer
returns its report as text instead, save that text unchanged. If no agent tool is
available, play the reviewers in turn and keep the reports separate.

### 2.1 Reference reviewer — procedure

**Step A. Map the draft before opening the reference.** For each paragraph, write:

- its function in the section's argument, named from the moves in `argument_checks.md` §4
- each claim it makes
- the evidence given for each claim, and whether the link from evidence to claim is
  stated
- the strength of each claim as written (shown, suggested, possible)
- for an interpretation, the finding it explains or evaluates and its relationship to
  the supplied mapping purpose; the mapping is intent, not verified support

Finish this map before reading the logic file. It is part of the report.

**Step B. Run the checks** in `argument_checks.md` §1 to §3 and the §4 block for the
section, against the map. Run §5 only if the counterpart section was provided. Note each
candidate finding.

**Step C. Read the reference paper's logic file**, only these parts, found by heading:

| Part | What to take from it |
|---|---|
| Structure map and structure deviations | Which paragraphs do the same job as the draft's |
| Inter-paragraph logic for the matching section | The order of moves and how one paragraph hands over to the next |
| Intra-paragraph logic (representative paragraphs, recurring chains) | How a claim is introduced, supported, qualified and closed |
| Recorded absences and notable observations | What the paper deliberately does not do |

The sentence-frame catalog and anchor lists are wording. They are not read, and no
finding may rest on them.

**Step D. Compare.** For each candidate finding from Step B, look for how the reference
paper handles the same situation and cite the address (`P32-S4`, or the heading). Then
record differences between draft and reference that no check flagged. Those are
observations, listed separately, and they are not findings.

**Step E. Decide each finding's severity and fix kind.**

- Severity: **Critical** when the claim does not follow, or the reader is left with a
  wrong understanding. **Major** when the reader must reconstruct a step to follow the
  argument. **Minor** when the argument holds and a choice of order or emphasis weakens
  it. The level a check names in `argument_checks.md` is its usual level; these three
  definitions decide.
- Fix kind: **Revise** if it can be fixed using only what the draft already contains.
  **Supply** if the argument needs something the draft lacks whatever the author
  answers: evidence, a citation, an analysis, a definition, or a link or implication
  that only the author can state. **Ask** if what should be done depends on the author's
  answer. One finding has one fix kind; split a finding that needs two.
- Confidence: High, Medium or Low. Low when the judgment turns on a field convention
  you cannot verify from the logic file.

### 2.2 Reference reviewer — prompt

```
You are a reference reviewer for an argument review. You judge whether the draft's
argument holds, and you use one reference paper's argument structure as evidence.
You do not review wording, sentence length, voice, tense, register or term choice.

Read first:
  {skill_path}/references/review_template.md   §2.1 and §2.4
  {skill_path}/references/argument_checks.md   §1-§3, the §4 block for {section},
                                               and §5 only if a counterpart is given

Section: {section}
Reference paper: {slug}
Results format and mapping handoff: {interpretation_context}
Logic file: {logic_file_path}   (matching part: {matching_heading})
Counterpart section: {counterpart_text or "not provided — report §5 checks as not run"}

Intent, one line per paragraph ({confirmed by the author | as read, not confirmed}):
{confirmed_intent}

Draft, paragraphs and sentences numbered:
{draft_text}

Follow §2.1 in order. Complete Step A, the map of the draft, before you open the logic
file. Write the report in the §2.4 format to {output_folder}/reviewer_{slug}.md, in
English. Open no other file. Return only the SUMMARY block and the number of findings.
```

### 2.3 Outside reader — prompt

The outside reader gets no reference files and does not read `argument_checks.md`.

```
You are an outside reader for an argument review: a PhD-level scientist from an
ADJACENT field. You are fluent in scientific reasoning and academic conventions and
have no specialist knowledge of this paper's subfield. This is not a lay-reader check.

Read the draft once, in order, as you would read a paper outside your own area. Test
whether the argument is portable:

- Where did you have to stop and reread? What were you missing at that point?
- Where is it left unsaid why the evidence supports the claim?
- Which claims rest on an assumption that only someone inside the subfield would grant?
- Which terms carry part of the argument without being explained enough to follow it?
- Does each claim hold up under ordinary scientific scrutiny: is the evidence of the
  right kind and amount for how strongly the claim is put?
- Does each paragraph do what its intent line says?

A Results heading does not prohibit explanation. Mechanisms, comparisons, alternative
accounts and local limitations can be needed to understand or evaluate a finding.
Judge their role, support and scope against the supplied format and mapping context.
Flag a missing explanatory link when it obstructs understanding, but do not demand
an interpretation in every paragraph. Moving a claim to Discussion does not fix
missing support. A mapping decision is not proof of the claim.

You do not review wording, sentence length, voice, tense, register or term choice. If a
sentence is clumsy and you still followed the argument, it is not a finding.

Confidence: High for a step you could not follow, an unstated assumption, or a missing
link. Low when the problem may be a standard convention inside the subfield, which you
cannot rule out.

Severity: Critical when the claim does not follow, or the reader is left with a wrong
understanding. Major when the reader must reconstruct a step to follow the argument.
Minor when the argument holds and a choice of order or emphasis weakens it.

Fix kind: Revise if the draft already contains what is needed to fix it. Supply if the
argument needs something the draft lacks whatever the author answers. Ask if what should
be done depends on the author's answer. One finding has one fix kind.

Section: {section}
Intent, one line per paragraph ({confirmed by the author | as read, not confirmed}):
{confirmed_intent}
Results format and mapping handoff: {interpretation_context}

Draft, paragraphs and sentences numbered:
{draft_text}

Write the report in the format below to {output_folder}/reviewer_outside.md, in English.
Open no other file. Return only the SUMMARY block and the number of findings.
{the §2.4 format, without the DRAFT MAP and REFERENCE OBSERVATIONS blocks and the
 `reference:` field, with the `check:` line reduced to "outside reading", followed by
 reviewer rules 1 to 4}
```

### 2.4 Reviewer report format

```
REVIEWER: {slug | outside}
SECTION: {section}

DRAFT MAP                      (reference reviewers only; written before the logic file was opened)
| Para | Function (move) | Claims | Evidence given | Link stated? | Strength as written |

FINDINGS
- id: {slug|outside}-{n}
  where: P{n}-S{m}, with the sentence quoted
  check: the check it rests on (argument_checks.md §x, short name) | "outside reading"
  problem: what is wrong with the claim, its support, its strength, or its place
  reader: what the reader cannot follow, or would wrongly conclude
  reference: how the reference paper handles this, with its address | "none"
  severity: Critical | Major | Minor
  confidence: High | Medium | Low
  fix_kind: Revise | Supply | Ask
  fix: the revision in one or two sentences | what is missing | the question to the author

REFERENCE OBSERVATIONS         (reference reviewers only; differences that are not findings)
- what the reference does, its address, and how the draft differs

NOT RUN
- each check that could not be run, and why

SUMMARY
One or two sentences: does the argument hold, and what matters most.
```

Rules for reviewers:

1. Do not over-flag. A finding must weaken the argument or mislead the reader.
2. Diagnose before prescribing: say why the reader is stopped before saying what to do.
3. Never draft missing evidence, citations, numbers, definitions or mechanisms into a fix.
4. A passage with no finding needs no comment. Do not rewrite it.
5. Do not fabricate a reference address. If the logic file does not show the situation,
   write "none".

### 2.5 Sentence reviewer — prompt

The sentence reviewer gets no reference files and does not read `argument_checks.md`.

```
You are the sentence reviewer in a manuscript review. Other reviewers judge the
argument; you do not. You check how each sentence says what it says: clarity,
concision, grammar and usage, connectors, consistency of terms, and register. You use
no reference corpus.

Read first:
  {skill_path}/references/sentence_checks.md   all of it

Section: {section}
Results format and mapping handoff: {interpretation_context}
This context does not authorize content changes: do not delete or relocate an
interpretation as sentence polish. Substantive concerns go to the argument review.

Draft, paragraphs and sentences numbered:
{draft_text}

Check every sentence against sentence_checks.md §1 to §6. A sentence that reads well
gets no finding. An edit keeps every number, unit, citation, technical term and hedge,
and adds or removes no content and no logical relation. Where the only repair would do
one of those, write a question to the author instead of an edit.

Write the report in the format below to {output_folder}/reviewer_sentences.md, in
English. Open no other file. Return only the SUMMARY block and the number of findings.
{the §2.6 format}
```

### 2.6 Sentence reviewer report format

```
REVIEWER: sentences
SECTION: {section}

TERMS                          the draft's key terms, and any thing that has two names
| Thing | Names used | Where |

FINDINGS
- id: sent-{n}
  where: P{n}-S{m}, with the sentence quoted
  check: sentence_checks.md §x.y, short name
  level: Misreading | Error | Friction
  problem: what the reader misreads, or where they stop
  fix_kind: Edit | Ask
  fix: the corrected sentence in full | the question to the author
  kept: the numbers, citations, terms and hedges the edit keeps      (Edit only)

NOTES FOR THE ARGUMENT REVIEW
- a problem of claim, support or strength noticed in passing, with its place. Not a
  finding of this report.

NO FINDING
- the ids of the sentences with none

SUMMARY
One or two sentences: how the prose reads, and what recurs.
```

---

## 3. Synthesis

1. **Pool** every finding. Merge findings that name the same problem at the same place,
   keeping each reviewer as a source. Where one reviewer lumps what another splits, keep
   the finer split.
   - Open each logic file at every address a finding cites and confirm that the paper
     does what the finding reports. Remove an address that does not hold. A finding left
     resting only on the sentence-frame catalog is about wording and is dropped.
   - Grade every pooled finding yourself from the three definitions in §2.1 Step E,
     whether the reviewers agreed or not. Record a difference between reviewers under
     Conflicts.
   - Grade from what the passage in front of you shows. When the missing support may
     sit in a section that was not provided, keep the level and say in the report that
     it falls if the support is there.
2. **Rank** by severity, then by agreement, then by position in the draft.
   - Agreement counts as "one reviewer" or "two or more". It does not grow beyond that:
     the reviewers are one model reading one text, so five agreeing tells you the problem
     is hard to miss, not that it is important.
   - A finding only the outside reader raised is not weaker for it. It is the finding the
     reference reviewers are least placed to see.
3. **Check each finding against the scope.** Drop any that is about wording, rhythm,
   voice, tense, register or term choice, and count the drops in `synthesis.md`. Wording
   is the sentence reviewer's; it does not enter this list.
   Also drop a placement finding based only on the presence of interpretation in
   Results, the number of explanatory sentences/citations, or a fused reference's
   section label. A real finding must identify a reader consequence, a format conflict,
   an evidence/scope problem or demonstrated duplication. Check proposed moves against
   the mapping rationale and preserve necessary explanatory links. Do not declare
   duplication with an unavailable Discussion. Record substantive changes to the
   agreed placement and their reasons in the argument change log.
4. **Settle conflicts.** When reviewers disagree on whether something is a problem, or
   propose opposite fixes or different fix kinds, record both positions and the reason
   they differ. For one problem with different fix kinds, choose one: Ask if the action
   depends on the author's answer, otherwise Supply. A Supply may say what follows if
   the missing thing does not exist. If the
   draft and the confirmed intent decide it, decide. If it turns on what the author
   means, it becomes an Ask.
5. **Give each finding one action.**

   | Action | When | What it contains |
   |---|---|---|
   | **Revise** | The draft already contains everything the fix needs | The revision, applied in the revised draft |
   | **Supply** | The argument needs something the draft lacks whatever the author answers: evidence, a citation, an analysis, a definition, or a link or implication only the author can state | What is missing and where it would go. Never the missing thing itself |
   | **Ask** | What should be done depends on the author's answer: their intent, a fact not in the draft, or whether to cut content | One complete question, and what changes with each answer |

   A Revise action may reorder sentences or paragraphs, state a link whose content is
   already in the draft, move a definition ahead of its first use, or bring a claim's
   strength or scope into line with the evidence the draft states. It may not remove a
   claim, a number or a citation; a proposal to cut is an Ask. A Revise that changes a
   claim's strength or scope is marked **claim changed**.
6. **Write `synthesis.md`** (format in §6).

---

## 4. Revised draft

Skip this section when the user asked for findings only.

1. Start from the original. Apply the Revise actions, in rank order.
2. Carry every sentence without a finding unchanged, word for word.
3. Where a Supply or Ask action stands, leave the passage as the author wrote it. The
   revised draft is manuscript prose only: no brackets, notes or placeholders.
4. **Fidelity check, sentence by sentence against the original:**
   - every number, unit, citation, figure and table reference is still present
   - no fact, number, citation, mechanism, condition or limitation has been added
   - every change to a claim's strength or scope appears in the change log, marked
     claim changed
   - no sentence changed that no finding names
   Restore anything that fails. Record that the check was done by reading, not by script.
5. Write `revised_draft.md` (format in §6).

---

## 5. Sentence pass

Skip this section when the user asked for the argument only. It starts when §3 and §4
are done, from `reviewer_sentences.md`.

1. **Screen each finding.**
   - An Edit that changes a number, unit, citation, hedge, or the strength or scope of
     a claim, or that adds or removes content or a logical relation, is not applied. If
     the problem is real it becomes a question to the author; otherwise it is dropped.
   - An Edit that replaces a term is applied only when the draft itself shows the two
     names are one thing (`sentence_checks.md` §5.1). Otherwise it becomes a question.
   - An Edit that bundles several changes is screened change by change. Apply the
     changes that pass.
   - A finding where the two wordings read equally well is a preference and is dropped.
   - Check each level against the three definitions in `sentence_checks.md`.
   - Count the dropped and the converted in `synthesis.md`.
2. **Reconcile with the argument review.**
   - A sentence that an argument Revise changed: test the finding against the revised
     sentence, and drop it if it no longer applies.
   - Where an argument Revise moved sentences or paragraphs: check reference (§1.4),
     known-before-new (§1.6) and connectors (§4) yourself for the sentences at the new
     joins.
   - A sentence that carries a standing Supply or Ask from the argument review, or an
     open question from this pass, is marked **pending**: the author may rewrite it when
     they answer, so its edit may not survive.
   - An edit you make yourself at a new join is held to the same limits and logged as a
     sentence finding raised by the orchestrator.
   - A note the sentence reviewer left for the argument review, which no argument
     finding covers, is listed in the report under what was not checked.
3. **Order** by level (Misreading, Error, Friction), then by position in the draft.
4. **Apply the Edits**, unless findings only: on top of the argument-revised draft, or on
   the original for a sentences-only run. A sentence with no finding stays word for word.
5. **Fidelity check, each edited sentence against its original:** the same numbers,
   units, citations, figure and table references, technical terms and hedges; nothing
   added, nothing removed. Restore the original where an edit fails, and move that
   finding to the questions. Then read each edited sentence with the one before and the
   one after. If the edit broke a reference or a link at the join, withdraw it.
6. Add the sentence findings to `synthesis.md` and the sentence layer to
   `revised_draft.md` (formats in §6).

---

## 6. Formats

`input.md` and the reviewer files are working records in English. `synthesis.md`, the
change log and the report are in the user's language. In a run with one pass, every
file leaves out the other pass's blocks.

### `input.md`

```markdown
# Review — input

- Date: {date}
- Section: {section}
- Reference papers: {slug (form, matching heading)}, …
- Counterpart section: {provided: which | not provided}
- Results format and mapping handoff: {interpretation_context}
- Passes: {argument and sentences | argument only | sentences only}
- Revised draft: {yes | findings only}

## Intent ({confirmed by the author | as read, not confirmed})
- P1: …
- P2: …

## Draft
{numbered draft}
```

### `reviewer_{slug}.md`, `reviewer_outside.md`, `reviewer_sentences.md`

The reviewer's report as the reviewer wrote it (§2.4, §2.6).

### `synthesis.md`

```markdown
# Synthesis

## Ranked findings
| Rank | Where | Problem | Severity | Raised by | Action |
|---|---|---|---|---|---|

## Conflicts
- {where}: {position A, reviewer} / {position B, reviewer}; why they differ; how settled

## Reference observations kept as observations
- {what the references do, address}; {how the draft differs}; why it is not a finding

## Reference addresses checked
- {count} opened; {any removed or corrected, and why}

## Checks not run
- {check}: {why}

## Dropped as out of scope
- {count} findings about wording, rhythm, voice, tense, register or terms

## Sentence findings
| # | Where | Level | Problem | Action (Edit or Ask) | Pending? |
|---|---|---|---|---|---|

## Sentence findings not applied
- {count} dropped as preference
- {count} that would have changed content or claim strength; what became of each

## Notes from the sentence reviewer for the argument review
- {note, place}: {covered by argument finding n | not reviewed}
```

### `revised_draft.md`

```markdown
# Revised draft

## Before
{original}

## After the argument revisions
{prose only}

## After the sentence edits
{prose only: the argument-revised text with the sentence edits applied}

## Change log — argument
| # | Where | Before | After | Finding | Claim changed? |
|---|---|---|---|---|---|

## Change log — sentences
| # | Where | Before | After | Check | Pending? |
|---|---|---|---|---|---|

## Fidelity check
Done by reading, sentence by sentence. {result for each layer; anything restored}
```

A run with one pass has only that pass's layer and change log.

### The report to the user

Written in the user's language. Sentences from the draft are quoted in the original
English. A place in the draft is named in words ("the second paragraph, where the
corrected share is reported"); the draft's internal ids (`P2-S3`) and finding ids
(`kim-2015-4`) stay in the files. An address in a reference paper is given as it stands
in the logic file, and the report says once what such an address is. Every finding is
written as full sentences.

The argument review and the sentence check are reported apart. A sentence edit never
appears among the argument findings.

1. **Verdict.** Two to four sentences: whether the argument holds, and the one or two
   things that matter most. Say how many papers were used. Then one sentence on the
   sentence check: how many edits and questions, and what recurs. In a sentences-only
   run the verdict is about the prose, and says that the argument was not reviewed.
2. **Findings, in rank order.** Each Critical and Major finding is the quoted sentence
   or passage followed by one paragraph of at most five sentences. The paragraph says:
   - what is wrong, and what the reader cannot follow or would wrongly conclude
   - how a reference paper handles the same situation, in one sentence with one address
     per paper, when a reference bears on it
   - the action: the revision, what must be supplied, or which question below it becomes
   The fuller reasoning stays in `synthesis.md` and the reviewer files. Minor findings
   follow as a short list, one sentence each.
3. **Questions for the author.** Each Ask from the argument review as one complete
   question, with what changes depending on the answer. Number them when there are two
   or more. Questions from the sentence check are in item 5.
4. **Argument revisions** (unless findings only). What the Revise actions changed, in
   words, and each change to claim strength or scope shown before and after, for the
   author to accept or reject one by one. The text itself comes in item 6.
5. **Sentence check.** One table, a row per edit, in the order Misreading, Error,
   Friction:

   | Original sentence | Corrected sentence | Why |
   |---|---|---|

   "Why" is one sentence in plain words saying what the reader would misread or stumble
   on. It ends with a note when the sentence is pending. The same small edit made many
   times is one row with its count. If there is nothing to correct, say so in one
   sentence and give no table.

   Below the table, the sentence questions: each quotes its sentence, says in a sentence
   or two what a reader could take it to mean, and asks one complete question with what
   changes on each answer. These are the places where the wording allows two meanings,
   so they come with the reason no edit was made.
6. **Revised text** (unless findings only). The text once, with the argument revisions
   and the sentence edits applied. `revised_draft.md` holds each layer separately. When
   Supply or Ask actions or sentence questions remain, say how many, so that the text is
   not taken for a finished one.
7. **What was not checked.** The checks between sections if the counterpart was absent;
   that cited sources were not read; that the reviewers are one model, so agreement is
   not independent confirmation; that reference habits come from N papers; that the
   intent lines were not confirmed, when the question was skipped; that the sentence
   check used no corpus, so it did not judge which terms or phrasings the field prefers.
8. **Next step.** Matching the text to the reference papers' wording is `meta-styling`'s
   work, on the accepted text.
9. **Files.** The output folder and one line on what each file holds.

A run with one pass leaves out the other pass's items.

---

## 7. Before sending

- [ ] Every finding names a claim, its support, its strength or scope, or its place in
      the sequence.
- [ ] Every finding says what the reader loses.
- [ ] Every reference address in the report exists in the logic file it cites.
- [ ] No Supply action contains the missing content.
- [ ] The revised text changes only what a Revise action or a sentence Edit names.
- [ ] No sentence Edit changes a number, citation, term, hedge or claim, or adds a
      logical relation.
- [ ] Argument findings and sentence edits are in separate parts of the report.
- [ ] No finding treats interpretation in Results as a defect by itself; proposed
      moves preserve necessary links and account for the supplied mapping rationale.
- [ ] Every claim-strength or scope change is listed for the author.
- [ ] Checks not run are named as not run.
- [ ] The report gives places in words, with no internal ids.
