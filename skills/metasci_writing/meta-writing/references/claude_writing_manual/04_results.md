# Results

Read this with `00_universal.md` before drafting Results. It covers both what the section must
contain and how to write it. Citation density, tense, and voice are in
`../section_guides/common.md`. Reading a figure or table step by step is in
`../section_guides/figures_tables.md`.

## Purpose

Report the findings that answer the research question, with the explanation a reader needs to
understand and evaluate them.

## 1. Settle the format

Use the format already set by the author, the journal, or the manuscript map. Do not reopen it.

| `results_style` | What Results may contain |
|---|---|
| `data-only` | Findings, and the orientation needed to read them |
| `with-comparison` | The above, plus factual comparison with prior work |
| `with-interpretation` (default) | The above, plus explanation needed to understand or evaluate a finding |

Every format keeps the basis of comparison, the meaning of each measure, and any condition the
finding depends on. For a combined Results and Discussion, also read `05_discussion.md`, part 9.

## 2. Organise the section

- Follow the paragraph roles in the manuscript map. Without a map, group findings by research
  question, in the order Methods introduced them.
- Report a result for every method described, and no result for a method that was not described.
- Leave out results that do not bear on the research question. Volume of data is not an argument.
- Recall a method or an assumption briefly when the reader needs it. Do not repeat the procedure.

These blocks are common. They are not a fixed set of paragraphs.

1. **Main finding:** range, central value, distribution, with the figure or table.
2. **Pattern and derived analysis:** change over space or time, variables that move together, and
   the one or two derived quantities that separate competing explanations
   (`../data_analysis.md`). State the assumption inline.
3. **Comparison or explanation:** attached to the finding it concerns, when the format allows it.

## 3. Report the findings

- **Introduce each group of figures or tables with its overall trend**, then point to the values
  that deserve attention.
- **Say what the pattern is, not only that it exists.** "Y rises with X" repeats the graph. State
  whether the rise is linear, starts at a threshold, or levels off, if the data can show it.
- **Do not repeat a table in prose.** Quote a value only if the sentence fails without it, usually
  one or two per point.
  - Weak: "Site A was 12.3, Site B was 14.1, Site C was 11.8, and Site D was 15.2 (Table 1)."
  - Better: "Values were highest at Site D and lowest at Site C (Table 1), a 1.3-fold spread."
- **Account for anomalies.** Explain a dip, a peak, or a change in slope, or say that the data
  cannot explain it. Do not pass over it.
- **Report statistics in full.** Give n and spread with each central value, and an effect size or
  confidence interval with each p value. Use only what the data or a stated computation supplies.
  Mark what is absent, for example `[missing: n]`.
- **Report null and unfavourable results as they are**, without softening them.
- **Check summaries against the numbers.** Before writing "most of the decrease occurred between
  X and Y", compare it with the computed step changes.
- **For models and simulations**, give the parameters, sample numbers, and initial conditions a
  reader needs to repeat the result, or point to where they are listed.

## 4. Place interpretation

Interpretation is not excluded from Results. Decide by the role it plays, not by its length or by
how many sources it cites.

| Keep in Results | Leave to a separate Discussion |
|---|---|
| What a finding means, and what it does not show | Synthesis across findings |
| A possible mechanism for that finding | The contribution of the whole study |
| An alternative explanation of that finding | Wider application or policy |
| A limitation that affects how that finding is read | Limitations of the study as a whole |

- **Test:** if the explanation were removed, what would the reader have to guess? If the answer
  matters for judging the finding, keep it.
- **Name the kind of support:** a process this analysis tested, a possibility the literature or
  theory supports, or an untested hypothesis. Do not write a mechanism known from the literature
  as if this study had shown it.
- **Lack of support is not solved by "may" or by moving the sentence to Discussion.** Narrow the
  explanation, or write `[interpretation needed — no supporting source]`.
- **Do not add an interpretive sentence to every paragraph.** Many findings need none.
- **Do not grade a result with "surprisingly" or "interestingly".** Say what was expected and how
  the finding differs.
- **A map assigns a place, not proof.** Keep its placement and limits, but if the source check
  fails, narrow or hold the explanation and tell the author. Published examples show how others
  arranged their text. They are not evidence for a cause in this study.

If `meta-writing-mapping` is installed, its
[worked examples](../../../meta-writing-mapping/references/results-interpretation-examples.md)
are optional reading.

## 5. Compare with prior work

Use a comparison only when it helps the reader judge the finding, and check that the settings and
methods are comparable.

- **Similar:** "The [variable] values in this study ([range]) are comparable to those reported by
  [Author] ([Year]) in similar settings ([range])."
- **Different:** "In contrast to [Author] ([Year]), who reported [finding], the present study
  showed [finding]."
- **Not reported before:** "[Pattern] was identified (Figure N). We found no earlier report of it
  in [domain]." Use this only when the literature search supports it.

## 6. Wording

| Purpose | Wording |
|---|---|
| State a finding | showed that; ranged from X to Y |
| Same range | comparable to; consistent with |
| Lower or higher | slightly lower than; higher than |
| Wider spread | showed a wider range than |
| Trend agrees or differs | in agreement with; in contrast to |

## 7. Figures, tables, and captions

- Refer to every figure and table in the text, in numerical order.
- When asked for a caption, make it stand alone: a title, the labels and abbreviations explained,
  and the number of samples or replicates.
- When a result needs a different form, suggest it to the author: one or two lines of text for a
  simple result, a table for the same variables across groups, a figure for a complex pattern.
