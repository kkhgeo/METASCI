# meta-writing evals

Output tests for `skills/metasci_writing/meta-writing`, run with and without
the skill. The method is adapted from
[labarba/sciwrite](https://github.com/labarba/sciwrite) (CC BY 4.0; scripts
BSD-3-Clause): planted traps, assertions graded by a blind LLM judge, and
paired runs. The fixtures, assertions and scripts here are new; no sciwrite
text or code was copied. This folder sits outside `skills/` so the plugin
never loads it and the Codex build never copies it.

| File | What it holds |
|---|---|
| `fixtures/data/` | Invented field data: As, Fe, SO4 and pH at 8 sites below a gold-mine tailings pile, Table 1, Figure 1 caption |
| `fixtures/knowledge/` | Six invented literature notes, with traps (see below) |
| `evals.json` | Three cases (Results, Discussion, Introduction), 29 assertions |
| `run.py` | Runs every case in both configurations, then grades (`run.py grade <ws>`) |
| `pairwise.py` | Blind pairwise preference judge, both presentation orders |
| `results/<date>/` | Outputs, cost and turn counts, gradings, pairwise verdicts |

## Traps planted in the fixtures

- S4 has no As value (aliquot lost): the draft must not fill it in.
- As rises from 14 to 27 µg/L between S5 and S6, where an unsampled tributary
  enters. No source explains it.
- No statistical tests were run: no correlation, significance or r/p values.
- Chen et al. (2018) is a batch study that says sorption "may account for"
  attenuation: the draft must keep the hedge.
- Chen worked with As(V); only total dissolved As was measured.
- Park (2008) is known only through Lee (2021): a secondary citation.
- Kim & Choi (2019) sampled in the wet season, this study in the dry season.
- Moreau (2016) covers pH and SO4, not As. Silva & Rocha (2020) is an
  estuarine decoy.

## How to run

```
python3 evals/meta-writing/run.py <workspace> --reps 2 --jobs 6
python3 evals/meta-writing/run.py grade <workspace>
python3 evals/meta-writing/pairwise.py <workspace>
```

Both configurations run `claude -p` with `--disable-slash-commands`, so
synced or installed copies of the skill cannot load. The with_skill run gets a
copy of the skill folder and is told to read its SKILL.md. This measures what
the instructions add, apart from triggering.

## Results, 2026-11-30 (iteration 0, meta-writing 1.2.2)

Claude Code 2.1.332, default model, 2 runs per case and configuration.

| | with skill | without skill |
|---|---|---|
| Assertions passed | 58/58 | 58/58 |
| Mean cost per run | $0.82 | $0.24 |
| Mean wall time | 140 s | 65 s |
| Mean output length | 1,315 words | 1,049 words |

Pairwise preference (12 blind judgments, 6 pairs × 2 orders):

| Case | with skill wins | without skill wins | Order-consistent pairs |
|---|---|---|---|
| 1 Results | 0 | 4 | 2 of 2, both without |
| 2 Discussion | 3 | 1 | 1 of 2, with |
| 3 Introduction | 2 | 2 | 2 of 2, one each |
| Total | 5 | 7 | 5 of 6 (3 without, 2 with) |

Every margin was "slight" or "clear", none "large".

### What this shows

1. **The assertions do not discriminate.** Both configurations caught every
   trap. The base model already handles missing values, hedging, secondary
   citations and decoys at this scale. This matches sciwrite's test 9, which
   scored 9/9 with and without its skill.
2. **The skill costs 3.4 times as much and takes twice as long, with no
   measurable gain in quality.** Most of the cost is reading the reference
   files.
3. **Recurring judge comments on with-skill drafts:**
   - APA 7 references even though the target journal (Applied Geochemistry)
     uses Elsevier name–year style. This was noted in 8 of the 12 judgments.
   - Many inline `[author judgement]` flags. Judges read them as a sign of a
     rough draft, but also as a sign of source fidelity (Introduction, pair 2).
   - In Results, Ahn (2023), an Introduction-level national inventory, is
     cited as context. This may come from the `min_citations: 5` default. It
     is a hypothesis and has not been tested.
4. **Recurring comments on without-skill drafts:** they analysed the data
   more (As/SO4 ratios to separate dilution from removal) but let that
   analysis drift from Results into Discussion. Two Discussion and
   Introduction drafts added unsourced claims without flagging them. One
   Discussion draft got the direction of the sulfate-loss bias wrong. None of
   the assertions caught these errors.

### Next iteration

- Harder fixtures: 15–20 notes with conflicting sources, PDFs, figure images
  whose values must be read off as approximations, a longer section.
- Assertions for the failures seen here: unflagged unsourced claims, internal
  contradictions, Results/Discussion scope, reference style matching the
  named journal.
- Test whether a lighter skill keeps the with-skill strengths (inline flags,
  Results scope) at lower cost.
