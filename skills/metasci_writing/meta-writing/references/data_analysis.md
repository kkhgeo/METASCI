# Derived Analysis of My Data

Read this in Loop 3, step 3-2, whenever the section is Results, combined Results and Discussion, or Discussion,
or the request is to turn a figure or table into prose. Step 3-1 describes the
data (ranges, medians, trends, outliers). This step asks what the data can
*show*: which explanations they can tell apart, and what quantities computed
from them do that.

The output is still a draft for the author. Every derived quantity carries its
assumptions inline, so the author can accept, change or drop it.

---

## 1. Start from competing explanations

Before computing anything, write down two to four explanations the data must
choose between. Take them from the `Core message`, the Knowledge claims
gathered in Loop 2, and what any reader of the figure would ask.

| Observation | Typical competing explanations |
|---|---|
| A concentration falls along a flow path | Dilution · removal (sorption, precipitation, uptake) · change in source |
| A concentration rises at one point | Local input (tributary, groundwater, point source) · release (desorption, dissolution) · sampling or analytical error |
| Two variables fall together | Shared control (one process acts on both) · shared dilution · coincidence of two trends |
| Values differ between groups | Real group effect · difference in sampling (season, depth, method) · sample size |

Then ask of each pair: *what could I compute from the data I have that would
come out differently if one explanation held rather than the other?* That
quantity is the derived analysis. If nothing in the data can separate two
explanations, say so in the text. That statement is itself a result.

## 2. Menu of derived quantities (geochemistry and environmental data)

Pick only what separates the explanations above. Each entry names the
assumption that has to be written inline.

| Quantity | What it separates | Needs | Inline assumption to flag |
|---|---|---|---|
| Ratio to a conservative tracer (X/Cl, X/SO4, X/Na) | Dilution vs removal or addition of X | Tracer measured at every point | `[author judgement: <tracer> treated as conservative]` |
| Dilution-only prediction: X₀ × (tracer / tracer₀) | Same, expressed as "expected if only dilution" vs measured | Same | Same; also that the upstream end-member is S1 |
| Fold change and percent change between points | Where along the path the change happens | Values at both points | None if exact; `~` if read from a figure |
| Change per unit distance or time; first-order constant k = ln(C₁/C₂)/Δx | Steep vs gradual reaches; comparison with literature rates | Distances or times | `[author judgement: first-order decline assumed]` |
| Two-end-member mixing fraction f = (C_mix − C_b)/(C_a − C_b) | How much of a sample is each source | Both end-members measured | End-member composition; conservative behaviour |
| Element ratios (As/Fe, Fe/Mn, Sr/Ca, …) along a path or between groups | Whether two elements are removed together or apart | Both elements at each point | Any interpretation of a rising or falling ratio is the author's |
| Enrichment factor EF = (X/Ref)sample / (X/Ref)background | Anthropogenic vs natural contribution | Background composition from a source or the data | Choice of reference element and background |
| Exceedance of a guideline (count, distance to compliance) | Practical significance | The guideline value from a source | Which guideline applies |
| Mass flux (C × Q) | Concentration change vs load change | Discharge | Without discharge, write that loads cannot be computed |

Quantities that need software or data the run does not have (saturation
indices, speciation, statistical tests) are named as something the author
could do, never estimated.

## 3. Rules

- **Compute, don't eyeball.** When a data file (CSV/Excel) exists, compute
  every derived value with `scripts/derive.py` or a short Bash command, and
  keep the command in the Approach Checklist. Arithmetic done in the head is
  the most common source of a derived number that contradicts the draft's own
  figures.
- **Grade each number.** Exact (from a data file), approximate (read off an
  image: write `~` and flag it for the author), or not available. A ratio of
  two approximate values is approximate.
- **No site-level value that the inputs do not hold.** If only summary
  statistics exist for a variable, derive only from those, and say what cannot
  be computed.
- **No statistics that were not run.** Do not report r, R², slopes or p values
  unless the user's data contain them, or the user asked for them and the run
  computed them with a stated method. "Fell together" is a description;
  "correlated (r = …)" is a test.
- **Check for internal contradiction.** After writing, compare every sentence
  that summarises where or when a change happened ("most of the removal
  occurred between …") against the derived numbers. They must agree.
- **One or two derived results per paragraph.** The aim is the analysis that
  separates explanations, not a table turned into prose.

## 4. Where derived results go

- **Results:** what the derived quantity shows about *this* data set
  ("As/SO4 fell from 0.17 to 0.02 µg/mg between S1 and S5, so dilution alone does
  not account for the As decrease [author judgement: SO4 treated as
  conservative]"). Brief interpretation of this kind belongs in Results.
- **Results interpretation:** an explanation of why it happens, including a literature-
  supported mechanism, can accompany the finding when needed for its understanding or
  evaluation and permitted by the chosen Results format. Distinguish a process tested
  by this analysis from a supported possibility. See `claude_writing_manual/04_results.md`
  part 4.
- **Discussion:** synthesize findings and develop broader explanations, implications
  and limits. The presence of a mechanism or citation alone does not determine placement.
- **Combined Results and Discussion:** connect derived evidence and interpretation
  within each finding group, with synthesis where needed; do not require a mechanism
  or closing interpretation for every computed quantity.
- A derived result that tells two explanations apart can also be the topic
  sentence of a Discussion paragraph, restated as the answer.
