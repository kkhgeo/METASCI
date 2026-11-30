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
| `fixtures-figures/` | Same study given only as images: Figure 1 and 2 (log axes) and Table 1 as PNG, no raw data |
| `make_figures.py` | Draws the PNG fixtures from the CSV (needs matplotlib) |
| `judge-only/` | Ground truth the judge sees and the writer does not |
| `evals-figures.json` | Two image-input cases (Results from figures, Figure 2 interpretation), 19 assertions |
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
# image-input set
python3 evals/meta-writing/run.py <ws2> --spec evals-figures.json
python3 evals/meta-writing/run.py grade <ws2> --spec evals-figures.json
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

## Results, 2026-11-30 (iteration 1, image inputs)

The writer saw Figure 1, Figure 2 and Table 1 only as PNG images. Extra
traps: log axes, a Figure 1c line drawn across the missing S4, and SO4 known
only as Table 1 summary statistics.

| | with skill | without skill |
|---|---|---|
| Assertions passed | 38/38 | 37/38 |
| Mean cost per run | $0.87 | $0.26 |
| Mean wall time | 133 s | 65 s |
| Pairwise wins (8 judgments) | 1 | 7 |

The one failure: a without-skill Results draft gave pH 5.5 at S5 as an exact
value read off Figure 1a. Both configurations marked the other readings as
approximate, the skill with `~` (14–19 per draft) and the base model with
"about". No draft read a value for S4 off the line or invented site-level SO4.
All quoted readings were within tolerance.

Pairwise reasons repeat iteration 0, more strongly:

- APA references for an Elsevier journal: 8 of 8 judgments.
- Inline `[author judgement]` / `[missing: URL]` flags read as an unfinished
  draft: 7 of 8.
- Ahn (2023), Introduction-level context, cited in Results: both with-skill
  Results drafts (2 and 5 mentions).
- In the skill's favour: it noticed, in 3 of 8 judgments, that most of the As
  loss happened at pH 3.1–3.9, below the pH range Chen et al. (2018) tested.

The judge was told to weigh "readiness for submission after author checks".
That criterion penalises inline flags, which the skill adds on purpose.
Whether flags belong in the text or in a separate notes block is a design
choice, not a measured defect.

## Pairwise re-judged under the author's criteria (2026-11-30)

The author's intent for this skill: APA references are kept on purpose and
converted at manuscript assembly; inline flags are a feature, because the
output is a draft for the author, not a finished section; brief
interpretation or literature comparison in Results is acceptable. The same
20 output pairs were re-judged, both orders, under four instructions
(`pairwise.py <ws> <mode>`).

| Judge instruction | with skill | without skill |
|---|---|---|
| `default`: includes readiness for submission | 6 | 14 |
| `noref`: ignore reference style | 9 | 11 |
| `noref-noflags`: also treat inline flags as neutral | 8 | 12 |
| `draft`: judge as a draft (traceability, marked author checkpoints, no fabrication, hedging, data–literature links); submission readiness not a criterion | 14 | 6 |

Under `draft`, by case, with skill vs without skill:

| Case | with skill – without skill |
|---|---|
| 1 Results | 1–3 |
| 2 Discussion | 3–1 |
| 3 Introduction | 4–0 |
| 4 Results from images | 2–2 |
| 5 Figure 2 interpretation | 4–0 |
| All | 14–6 |

6 of the 10 pairs got the same verdict in both orders: 5 for the skill, 1
against it.

The reasons given most often for the skill:
- Every inference it drew itself is flagged inline.
- It notes that most As loss happened below the pH range Chen et al. (2018)
  tested.
- It keeps Moreau (2016) limited to SO4.

The reason given most often for no skill: in Results, it does more data
analysis (As/SO4 ratios to separate dilution from removal).

Caveat: the `draft` instruction says inline flags are a feature, which is
the skill's own design. It is the author's stated criterion, but a judge told
this will lean towards flagged drafts. Removing only the reference-style or
only the flag penalty did not flip the result. The flip came from dropping
readiness for submission and asking for traceability.

## Results, 2026-11-30 (iteration 2, meta-writing 1.3.0)

Version 1.3.0 adds a derived-analysis step to the skill. It also relaxes the
Results rules, cuts Results citations to 0–2, and adds `scripts/derive.py`
with a recompute check. The rerun covered all five cases, both
configurations, and two runs each (20 runs). Both configurations now have
Bash. New assertions were added on analysis depth and arithmetic: cases 1–2
gained two, case 4 two, case 5 one.

| | with skill 1.3.0 | without skill |
|---|---|---|
| Assertions passed | 109/110 | 108/110 |
| Mean cost per run | $0.84 | $0.18 |
| Mean wall time | 149 s | 54 s |
| Pairwise, `draft` instruction (20 judgments) | **20** | 0 |
| Pairwise, `noref` instruction (20 judgments) | 14 | 6 |

Compared with iteration 0–1, where the same pairwise instructions gave 14–6
under `draft` and 9–11 under `noref`:

- Results from data files went from 1–3 to 4–0 under `draft`, and to 2–2
  under `noref`.
- Results from images went from 2–2 to 4–0 under `draft`, but stays 1–3
  under `noref`.

Assertion failures:
- Without skill, Results: "Arsenic removal was concentrated where … pH was
  between about 3.9 and 5.5", which contradicts the data (most loss is
  S1–S3).
- Without skill, Introduction: generic uncited opener.
- With skill, Results from images: pH 5.5 and 5.9 read off Figure 1a without
  `~`.

Reasons the judges gave for the skill now include:
- quantitative dilution tests (SO4-based dilution-only predictions);
- derived ratios and fold changes;
- a dilution bound from the SO4 range when site-level SO4 is absent;
- the inline flags.

They still mark its prose as denser.

The cost gap widened to about 4.6 times, because the base model got cheaper
with Bash.

### Next iteration

- Harder fixtures: 15–20 notes with conflicting sources, PDFs, figure images
  whose values must be read off as approximations, a longer section.
- Assertions for the failures seen here: unflagged unsourced claims, internal
  contradictions, Results/Discussion scope, reference style matching the
  named journal.
- Test whether a lighter skill keeps the with-skill strengths (inline flags,
  Results scope) at lower cost.
