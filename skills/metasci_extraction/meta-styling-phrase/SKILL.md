---
name: meta-styling-phrase
description: >-
  Rewrite the wording of an English academic draft with phrases from the built-in academic
  phrase bank (151 functions, about 1,600 phrases), adopting as many as fit while every
  value, citation, term and claim strength stays. Four workers sweep the whole bank against
  the draft and a script proves each replacement and reports the adoption rate. Triggers -
  "phrase 스타일링", "프레이즈 반영", "phrase로 바꿔줘", "표현 은행 반영", "phrasebank
  입혀줘", "meta-styling-phrase". Not for matching a draft to reference papers
  (meta-styling), argument or logic (meta-rewriting), AI-trace removal
  (meta-rewriting-antiai), checking published usage (meta-proofreading-evidence), or Korean
  prose (meta-rewriting-korean).
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep, Agent]
metadata:
  version: "0.1.0"
---

# Meta-Styling-Phrase

Replace the skeleton of an English academic draft with phrases from the phrase bank, in as
many places as a phrase fits. Explanations to the author are in Korean; phrases and the
revised text stay in English.

A sentence has content and a skeleton. Content is what the author found or claims: terms,
values, citations, the claim itself. The skeleton is the wording that carries it: the
opener, the reporting clause, the hedge, the connector, the way a comparison, a cause, a
quantity or a trend is put. A bank phrase is a skeleton with blanks (`X`, `Y`, `…`), so it
replaces skeleton only and the draft's own content fills the blanks.

This skill aims at adoption. When a bank phrase can do the job of a stretch of the draft's
skeleton, it replaces that stretch; keeping the draft's wording is the exception and needs
a reason written into the plan. Three things stop a replacement, and nothing else does:

1. **Claim strength would change.** `may` does not become `shows`, an unhedged statement
   does not gain a hedge, a negation is not added or lost. Scarcity counts as negation:
   `not many`, `few`, `little` and `scant` make the same claim and may stand for each other.
2. **Content would change.** A number, citation, name, technical term or part of the claim
   would be altered, dropped or added.
3. **The same wording would repeat** in one paragraph: the same phrase with the same
   words, or the same run of three or more bank words from any phrase.

## The bank

| | |
|---|---|
| `references/function_index.md` | the 151 functions with their IDs, one page |
| `references/bank/<CODE>.md` | the phrases of one part, each with an ID such as `CAU-03.06` |
| `data/bank.json` | the same, for the scripts |
| `data/source/` | the source the bank is built from |

`{a | b | c}` is a choice of one. `X`, `Y`, `Z` and `…` are blanks. Names such as
`Smith (2003)`, numbers and subject matter inside a phrase (`vitamin C`, `the war`) are
filler from the bank's examples and are never carried into a draft.

The bank is swept in four groups, which together are the whole bank:

| group | parts |
|---|---|
| G1 | INT introducing work, SRC referring to sources |
| G2 | MTH methods, RES results, DIS discussion, CCL conclusions |
| G3 | CAU caution, CRI criticism, CMP comparison, CAS causality |
| G4 | CLS classifying, DEF defining, TRD trends, QTY quantities, EXA examples, TRN transition, PST past |

Scripts are run from this skill's folder and use the standard library only:

```bash
python -I scripts/lookup.py CAU-03 DIS-06        # every phrase of those functions
python -I scripts/lookup.py --grep "attributed to"
python -I scripts/lookup.py --groups             # the files of each sweep group
python -I scripts/verify.py plan.json --draft draft.txt --out revised.txt --json report.json
```

## Procedure

Work files go in `_phrase/` next to the draft file, or in a temporary folder when the
draft was pasted. Never write inside the skill folder.

### 1. Take the draft

Save the text exactly as given to `draft.txt`. Up to about 1,200 words go through in one
run; a longer draft is run paragraph group by paragraph group, in order. If the text is not
English prose, stop and say which skill handles it.

### 2. Map the draft

Without opening the bank, write `map.md`:

- **Units.** Number every sentence, with its paragraph number.
- **Locked content.** List the technical terms that must survive. Numbers, citations and
  capitalised names are locked by the script without being listed.
- **Skeleton spans.** For each unit, quote every stretch of skeleton: opener, reporting
  clause (`we found that`, `the data show`), hedge, connector, and the wording of each
  comparison, cause, quantity, trend, reference to a figure or table, reference to earlier
  work, and transition. List all of them. This list is what the adoption rate is measured
  against, so a span left out makes the rate look better than it is.

### 3. Sweep the bank

Start four workers with the Agent tool, in one message so they run together, one per
group. Give each worker the text of `references/sweep-worker.md`, the absolute paths of its
group's bank files (from `lookup.py --groups`), and `map.md` in full. A worker reads every
phrase in its files and returns candidates.

Where no worker can be started, do the four sweeps yourself, one group at a time, reading
each bank file in full and following `sweep-worker.md`.

### 4. Build the plan

For each unit, gather the candidates of all four workers and choose:

- Take every candidate that passes the three stops above and does the same job as the
  wording it replaces. A phrase that turns what was done into what was intended, or a
  result into an interpretation, does a different job. Where two candidates want the same
  words, take the one that brings more words from the bank; break a tie by the closer fit
  to what the sentence is doing. Workers in different groups often return the same wording
  under two IDs; either ID will do.
- Candidates on different spans of one unit are combined into one revised unit.
- A phrase may join two units into one or split one into two; the plan then holds them as
  one unit. Sentences are not reordered and nothing moves between paragraphs.
- Follow the draft's spelling (American or British) and tense, whatever the bank uses.
- For a skeleton span that no candidate covers, try `lookup.py` once with the function the
  span performs. If nothing fits, the span is kept with its reason.

Write `plan.json`:

```json
{"locked": ["nitrate", "denitrification"],
 "units": [
  {"n": 1, "paragraph": 1,
   "original": "Our results show that nitrate concentrations got higher in summer, and this may be because of fertilizer use.",
   "revised": "The observed increase in nitrate concentrations in summer could be attributed to fertilizer use.",
   "spans": [
    {"text": ["Our results show that", "got higher", "and this may be because of"],
     "phrase": "CAU-03.06",
     "chunks": ["The observed increase in", "could be attributed to"]}]},
  {"n": 2, "paragraph": 1,
   "original": "Mean values were 3.2 mg/L in 2021.",
   "revised": "Mean values were 3.2 mg/L in 2021.",
   "spans": [{"text": "Mean values were", "phrase": null, "reason": "no bank phrase reports a bare value more directly"}]}]}
```

- `text` is the draft wording the phrase replaces, quoted exactly; a list when the phrase
  replaces separate stretches.
- `chunks` are the runs of words copied from the bank phrase into the revised unit. A chunk
  stops at a blank, so a phrase with a blank in the middle gives two chunks.
- Every skeleton span of `map.md` appears in the plan, replaced or kept.

### 5. Verify

Run `verify.py`. It proves that every chunk is in the named bank phrase and in the revised
unit, that each new content word in the revised text came from a chunk, that no content
word left outside a replaced span, that locked terms, numbers, citations and names are
unchanged, that hedging, boosters and negation match per unit, and that no phrase repeats
in a paragraph. It prints the adoption figures.

On a FAIL, fix that span and run again. A span that fails twice goes back to the draft's
wording, kept, with the failure as its reason. Do not hand over a revision that has not
passed.

Read the script's last list, the words that left the draft. The script cannot tell a
lowercase term from skeleton, so any word there that carried content means the span was
drawn too wide: narrow it, restore the word, and verify again.

### 6. Report

```markdown
## 수정본
(revised text; changed wording in **bold**)

## 반영 결과
- 문장 N개 중 N개 수정
- 뼈대 구간 N곳 중 N곳 반영 (교체 N, 원래 일치 N, 유지 N)
- 표현 은행에서 온 단어 비중: 전 N% → 후 N%

## 교체 내역
| # | 원문 표현 | 바뀐 표현 | 출처 |
|---|---|---|---|
| 1 | Our results show that … got higher … may be because of | The observed increase in … could be attributed to | CAU-03.06 신중한 결과 설명 |

## 유지한 구간
| # | 표현 | 이유 |
|---|---|---|

검증: 통과 (경고 N건: …)
```

List the warnings in Korean. Say where `revised.txt`, `plan.json` and `report.json` are.

## Rules

- A replacement comes from the bank or it is not made. No phrase is invented, and no
  wording is improved outside the bank; that is another skill's work.
- Only chunks cross from the bank into the draft. Example subject matter, names and numbers
  in a phrase stay in the bank.
- Function words may be added or changed to make a phrase fit (articles, prepositions,
  auxiliaries, agreement, tense). Content words may not.
- A phrase from a section the draft is not in is still usable when it does the same job:
  a Discussion paragraph may restate a result with a RES phrase.
- Logic, order of ideas and missing evidence are not touched. If something of that kind
  stands out, say so in one line under the report.

## Rebuilding the bank

After editing `data/source/`, or to build from another folder of the same layout (one
markdown file per part, `# part title`, `## function`, one phrase per line):

```bash
python -I scripts/build_bank.py [--source <folder>]
python -I scripts/test_verify.py
```

The build fails if any phrase line of the source is missing from the bank. A new part title
has to be added to `PARTS` in `build_bank.py` with a code and a sweep group. Phrase IDs are
positional, so plans written before a rebuild no longer verify.
