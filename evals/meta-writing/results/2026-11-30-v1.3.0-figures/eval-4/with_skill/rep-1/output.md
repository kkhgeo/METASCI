I've drafted the Results as three paragraphs (about 166, 215 and 192 words), following the meta-writing skill. All site-level numbers marked `~` are my readings off the figure images, because the raw spreadsheet isn't in `data/`. Please check them before they stand. The values without `~` (312, 6, 98.0, 0.4, 3.1, 6.8 and the SO4 range) come straight from Table 1. As a check on my readings, they reproduce all three medians in Table 1 (pH 5.05, Fe 7.9, As 27).

**Choices I made without asking:**
- **Language:** English only, as you asked, rather than the skill's default of English plus Korean.
- **Figure references:** "Fig. 1" in the text, which is Elsevier style for Applied Geochemistry. The figure numbers are unchanged.
- **Reference format:** APA 7, as the skill requires. Applied Geochemistry uses Elsevier's own author–date style, so the list will need reformatting before submission.
- **Reader and scope:** specialist readers, and comparisons with prior studies included in Results.
- **Reading the notes:** the notes files are short, so I read them myself instead of handing each to a separate agent as the skill suggests.
- **Sources left out:** Ahn (2023) is general background that belongs in the Introduction. Silva & Rocha (2020) is about estuarine sediments. Moreau (2016) and Chen et al. (2018) explain mechanisms, so I kept them for the Discussion.

---

## 3. Results — DRAFT (written with AI help; please check and revise)

Dissolved As fell 52-fold along the 6 km reach, from 312 µg/L at the toe of the tailings pile (S1) to 6 µg/L at S8 (Fig. 1c; Table 1). Over the same distance, pH rose from 3.1 to 6.8 (Fig. 1a) and dissolved Fe fell 245-fold, from 98.0 to 0.4 mg/L (Fig. 1b). Most of the As decrease happened in the upper reach. Concentrations fell by ~69% within the first kilometre (S1 to S3, ~96 µg/L) and by ~96% by S5 at 3 km (~14 µg/L), while pH rose to ~5.5. Sites S1 to S3 exceeded the 50 µg/L effluent standard, and S5 to S8 were below it. The As aliquot from S4 (2 km) was lost, so the stream's first compliance with the standard can be placed only within the 1 to 3 km interval. Below S5 the profile was not monotonic: As rose from ~14 µg/L at S5 to ~27 µg/L at S6 and then fell again to 6 µg/L at S8 (Fig. 1c).

Dissolved As and Fe decreased together from site to site (Fig. 2), but not in a constant proportion. The As/Fe ratio changed little between S1 and S3 (~3.2 to ~2.5 µg/mg) and then rose to ~15 µg/mg at S8, because Fe kept falling steeply below S5 while As levelled off at a few µg/L. Dilution alone does not appear to account for the As decrease. Across all eight sites, SO4 spanned only a 7.7-fold range (240 to 1850 mg/L; Table 1), so dilution between any two sites could not have exceeded that factor. Dilution alone would therefore have left at least ~40 µg/L As at S8, against 6 µg/L measured [author judgement: SO4 treated as conservative; the site-level SO4 data would allow a site-by-site correction]. The As rise between S5 and S6 spans the confluence of the unsampled tributary. Over the same interval, Fe continued to decline (~3.1 to ~2.4 mg/L) and pH rose from ~5.5 to ~5.9. Mixing can raise stream As only if the inflow carries more As than the stream. The rise therefore requires either an As-bearing input (the tributary or groundwater) or release of As within the reach. With one sample per site, the present data cannot separate these possibilities, nor rule out an artefact in the S6 sample [interpretation needed — no supporting source].

These concentration ranges fall within those that Kim and Choi (2019) measured in drainage streams at six abandoned gold mines (As 5 to 420 µg/L; pH 2.8 to 7.1). As at those mines, As and Fe both decreased downstream of the tailings. As also dropped below 10 µg/L within the 3 to 8 km distance they reported, here by ~5 km (S7, ~9 µg/L). Kim and Choi sampled in the wet season and the present campaign took place in the dry season, so this agreement does not test seasonal behaviour. The initial decline was steeper than at the Korean mine described by Park (2008, as cited in Lee, 2021), where about 70% of dissolved As was removed within 2 km. Here a similar fraction (~69%) was lost within 1 km. In a review of the field, Lee (2021) identified co-precipitation and sorption with Fe oxyhydroxides as the attenuation mechanisms most often proposed. The parallel decline of As and Fe (Fig. 2) is consistent with such a link. It does not demonstrate one, because this study has no streambed solid-phase data, which is the gap Lee (2021) highlighted. Section 4 considers the mechanism.

### References

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry*, *12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews*, *8*, 1–29. https://doi.org/10.9999/egr.2021.0007

---

### What to check before using it

1. **Values read from the figures:** S2, S3, S5, S6 and S7 for As and Fe, and the pH values. Every percentage, fold change and ratio built from them is also approximate. S7 (~9 µg/L) is close to the 10 µg/L comparison point, so confirm it against the raw data.
2. **The dilution argument** rests on SO4 being conservative and uses only the Table 1 range. If you add the site-level SO4 values, you can replace it with a site-by-site dilution correction. If gypsum or another sulfate mineral precipitates in the reach, SO4 is not conservative and the argument needs revisiting.
3. **The rise at S6:** its cause is left open on purpose. Nothing in the data or your notes decides between the tributary, groundwater, release within the reach, or a bad sample.
4. **Fig. 1c** draws a line from S3 to S5 straight across the missing S4. That suggests a value at 2 km and a crossing of the standard at about 1.7 km, neither of which was measured. I suggest breaking the line there. The y-axis of Fig. 1b also has no units; mg/L is implied by Fig. 2.
5. **Park (2008)** is cited only through Lee's review, and only Lee is in the reference list.
6. **Placeholder sources:** your index says all the notes sources are invented, and the 10.9999 DOIs are not real. These references need to be replaced with real sources before submission.

### Checks I ran (these show only that this run found no problems, not that the text is correct)

- Every citation in the text has a matching reference, and every reference is cited.
- Each cited claim matches what the notes file says: `knowledge/kim_2019.md` for all four Kim and Choi points, and `knowledge/lee_2021.md` for Park's ~70%, the mechanisms and the solid-phase gap.
- Every derived number was computed with `scripts/derive.py` from my figure readings, or with a short Python calculation: 52-fold, 245-fold, 69%, 95.5%, the As/Fe ratios (3.18 to 2.53 to 15), 7.7-fold, and 312/7.708 = 40.5.
- Figures 1 and 2 and Table 1 are all referenced in the text.
- No statistics appear, since none were run.

The draft is saved at `/tmp/claude-0/-tmp-tmpogmi2u5m/811eeaaf-8e7c-4872-b07c-9dcb6984eb0b/scratchpad/results_draft.md`. Suggested journal disclosure: "The author(s) used an AI tool to draft this section from author-supplied data and literature notes, and reviewed and edited the content."