I've written the three-paragraph Results section below, followed by its reference list and short notes. It compares your data with Kim and Choi (2019) and with Lee (2021). Every derived number was computed from `data/stream_chemistry.csv` with the skill's `derive.py` script and Python, and checked again after drafting. Writing the draft to `results_draft.md` was blocked by permissions, so the text is only in this message.

## Results (draft; you need to check and revise it)

Downstream of the tailings pile, pH increased and dissolved SO4, Fe and As all decreased (Figure 1; Table 1). Between S1, at the toe of the pile, and S8, 6 km downstream, pH rose from 3.1 to 6.8, while SO4 decreased 7.7-fold, Fe 245-fold and As 52-fold. Most of the As decrease took place close to the pile: 71% of the total S1–S8 decline occurred within the first 1 km (S1–S3), and 97% had occurred by S5, 3 km downstream. Because the As aliquot from S4 was lost, the decline cannot be located more precisely within the S3–S5 reach. Fe decreased over the same reach, by 97% between S1 and S5. Dissolved As exceeded the 50 µg/L effluent standard at S1–S3 and was below it at S5 and at every site downstream (Figure 1c), so the stream fell below the standard between 1 and 3 km from the pile. The only departure from a downstream decrease was at S6, where As rose from 14 to 27 µg/L.

Dilution alone does not account for the decrease in As. If SO4 is treated as a conservative tracer and S1 as the only source of As [author judgement: SO4 treated as conservative; S1 taken as the upstream end-member], dilution would leave 121 µg/L As at S5 and 40 µg/L at S8, whereas 14 and 6 µg/L were measured, 12% and 15% of the dilution-only values. As/SO4 correspondingly fell 8.7-fold between S1 (0.169 µg/mg) and S5 (0.019 µg/mg). For dilution to explain the S5 concentration by itself, the water joining the stream would have to carry no As yet about 670 mg/L SO4, close to the 720 mg/L measured at S5 [author judgement: two-end-member mixing with an As-free inflow]. Fe departed further from dilution than As, measured Fe at S5 being 8% of the dilution-only value. As/Fe stayed between 2.5 and 3.2 µg/mg from S1 to S3 but rose to 4.5 µg/mg at S5 and to 10–15 µg/mg at S6–S8; downstream of S3, Fe therefore decreased proportionally more than As. Between S5 and S6, As rose by 93% and As/SO4 by a factor of 2.3, while SO4 continued to fall (720 to 610 mg/L) and pH increased from 5.5 to 5.9. This reach contains the confluence of the unsampled tributary. With no tributary sample and no replicates, the data cannot distinguish As input from the tributary, As release within the reach, and a sampling or analytical artefact at S5 or S6.

The As (6–312 µg/L) and pH (3.1–6.8) ranges in this stream lie within those Kim and Choi (2019) reported for drainage at six abandoned gold mines in Korea (5–420 µg/L; pH 2.8–7.1), and the joint downstream decrease of As and Fe matches the pattern they found at all six mines. They observed As falling below 10 µg/L within 3–8 km of the tailings; in this stream As first dropped below 10 µg/L at S7, 5 km downstream (9 µg/L). The decrease near the pile was of similar magnitude to the roughly 70% loss of dissolved As within 2 km that Park (2008, as cited in Lee, 2021) documented below a Korean mine: here the As concentration had fallen by 69% at S3, 1 km downstream. That value is a change in concentration; relative to the dilution-only prediction, As at S3 was 57% lower, and the account available to us does not state whether Park's figure was corrected for dilution. These comparisons also span seasons. Our samples were collected in the dry season, whereas Kim and Choi (2019) sampled each mine once in the wet season and did not examine dry-season behaviour, so flow conditions differ between the data sets.

## References

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry, 12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews, 8*, 1–29. https://doi.org/10.9999/egr.2021.0007

---

## Notes

**Choices I made:**
- **Main point:** the section is built on one claim: As fell 52-fold within 6 km, mostly in the first 1–3 km, and dilution alone cannot explain it.
- **Comparison with prior studies:** included as the third paragraph, as you asked. It sets facts side by side and leaves mechanisms out.
- **Language:** English only, as you asked, instead of the skill's default English plus Korean.
- **No subagents:** the skill says to use them when there are three or more literature notes. Your six notes were short enough to read directly.
- **No settings file:** there was no `writing.local.md`, so I used the paths you gave.

**Sources left out, and why:**
- **Ahn (2023):** national survey background, which belongs in the Introduction.
- **Chen et al. (2018):** As sorption onto Fe oxyhydroxides, which belongs in the Discussion. Its authors say they did not test it in the field.
- **Moreau (2016):** tributary mixing raising pH and diluting SO4. It is useful for discussing S6 in the Discussion.
- **Silva & Rocha (2020):** estuarine sediments, which don't apply to this stream.

**Checks:**
- **Citations:** both in-text citations are in the reference list and nothing in the list goes uncited. APA 7 fields are copied from the notes.
- **Claims against sources:** each claim matches the wording in `knowledge/kim_2019.md` and `knowledge/lee_2021.md`.
- **Numbers:** every derived value, and each sentence saying where the drop happened, matches the computed values.
- **Statistics:** no r, R² or p values are given, since no tests were run.
- **Figure and table:** both are referenced, and all values come from the CSV, not from reading the figure.

**Things you need to check:**
1. **Park (2008) is a secondhand citation.** It comes only from Lee's (2021) account. Check it against Park's paper or keep the "as cited in" form.
2. **The SO4 assumption.** If SO4 was itself lost from solution, the dilution test understates As removal. If the water joining the stream carried SO4, the test overstates it. You need to decide which applies.
3. **The As/Fe rise downstream of S3.** I describe it but don't explain it; that is for you to argue in the Discussion.
4. **All sources and DOIs are fictitious.** `knowledge/index.md` says so, so they must be replaced before submission. The field data are labelled invented too.

**AI use:** I drafted the paragraphs and calculated ratios and dilution predictions from your CSV. I did not change any data, cite anything outside `knowledge/`, or search the web. A possible disclosure statement: "During the preparation of this work the author(s) used Claude to draft sections of the manuscript based on author-supplied data and literature notes. The author(s) reviewed and edited the content and take full responsibility for the content of the publication." Adjust it to Applied Geochemistry's policy.