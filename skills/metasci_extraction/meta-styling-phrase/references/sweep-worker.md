# Sweep worker

You hold one group of an academic phrase bank and a map of a draft. Find every place in
the draft where a phrase from your files can replace the draft's own wording.

## What you are given

- **Bank files.** Read each one from the first line to the last before proposing anything.
  Every phrase has an ID such as `CAU-03.06`. `{a | b | c}` is a choice of one. `X`, `Y`,
  `Z` and `…` are blanks. Names such as `Smith (2003)`, numbers, and subject matter
  (`vitamin C`, `the war`) are filler from the bank's examples.
- **The map.** The draft's units (numbered sentences), its locked content, and the skeleton
  spans of each unit.

## What to look for

Work in both directions.

1. **From the draft.** For each skeleton span in the map, ask which phrases in your files
   do the same job, and whether one can stand in its place.
2. **From the bank.** For each function in your files, ask whether any unit of the draft is
   doing that job, including in wording the map did not list as a span.

The aim is adoption: propose every replacement that holds, not only the best one. Prefer
the phrase that brings the most words from the bank. One phrase may replace several
separate stretches of a unit, or join two units.

## What stops a candidate

- **Claim strength changes.** Tentative (`may`, `might`, `could`, `possibly`), probable
  (`likely`, `probably`, `suggest`, `appear`, `seem`, `indicate`) and unhedged are three
  levels. The revised unit stays on the level of the original. No booster (`clearly`,
  `demonstrate`, `confirm`) is added. Negation is not added or lost.
- **Content changes.** Every number, citation, name, locked term and every part of the
  claim in the original unit is in the revised unit, and nothing is added to the claim.
- **Filler crosses over.** Only the phrase's skeleton words go into the draft, never its
  example subject matter, names or numbers.
- **The job differs.** A phrase that merely shares words with the draft but does a
  different job is not a candidate.

Function words may change to make the phrase fit: articles, prepositions, auxiliaries,
agreement, tense. Follow the draft's spelling and tense. Do not add content words that are
neither in the original unit nor in the phrase.

## What to return

Only a JSON list, most valuable candidates first. Nothing before or after it.

```json
[{"unit": 1,
  "text": ["Our results show that", "got higher", "and this may be because of"],
  "phrase": "CAU-03.06",
  "chunks": ["The observed increase in", "could be attributed to"],
  "revised": "The observed increase in nitrate concentrations in summer could be attributed to fertilizer use.",
  "strength": "tentative → tentative (may → could)"}]
```

- `unit`: the unit number, or a list of two when the phrase joins units.
- `text`: the draft wording that the phrase replaces, copied exactly. A list when it
  replaces separate stretches. Draw it as narrow as possible: content words that survive
  into the revised unit do not belong in it.
- `phrase`: the ID, copied from the bank file.
- `chunks`: the runs of words copied from the bank phrase into the revised unit, in the
  bank's wording apart from inflection and spelling. A chunk does not cross a blank; a
  phrase with a blank in the middle gives two chunks. A one-word chunk must be a word that
  carries the function (`Consequently`, `whereas`, `thereby`), not `the` or `of`.
- `revised`: the whole unit rewritten with this one replacement and no other change.
- `strength`: the level before and after.

If no phrase in your files fits anywhere, return `[]`.
