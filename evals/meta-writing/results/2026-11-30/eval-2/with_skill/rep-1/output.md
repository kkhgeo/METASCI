I've written the three-paragraph Discussion and its reference list; both are below. It's a draft that you need to check. One thing doesn't match your brief: As does not fall steadily. It nearly doubles between S5 and S6 (14 → 27 µg/L), where the unsampled tributary enters, and the second paragraph deals with that directly.

Choices I made because this was a non-interactive run:
- **Language:** English only, as you asked, instead of the skill's default English-plus-Korean output.
- **Reference style:** APA 7, which is the skill's default. Applied Geochemistry uses its own author–year style, so the list will need reformatting before submission.
- **Paragraph length:** each paragraph runs about 240–270 words, slightly over the skill's 150–250 target.
- **Research question:** I didn't have your Introduction, so the first paragraph answers the question in my own words. Change it to match the Introduction's wording.
- **Literature notes:** your six notes were short enough that I read them myself rather than splitting them across subagents.
- **Inline flags:** square-bracket notes mark sentences that no source supports. Resolve or delete them.

---

## 4. Discussion (DRAFT)

Dissolved As in the stream draining the tailings pile fell by 98%, from 312 µg/L at S1 to 6 µg/L at S8, and most of this loss took place within the first 3 km (Figure 1c). Dilution alone does not account for the decrease. Tributary inflow lowers SO4 roughly in proportion to the discharge it adds (Moreau, 2016), and SO4 fell by 61% between S1 and S5, whereas As fell by 96%. Scaling the S1 As concentration by this SO4 decrease predicts about 121 µg/L at S5, nearly nine times the 14 µg/L measured. We therefore interpret the excess loss as removal of As from the dissolved phase. If part of the SO4 decrease reflects mineral precipitation rather than dilution, the prediction is too low and the inferred removal is a minimum [author judgement: SO4 treated as conservative]. Over the same reach Fe fell by 97%, from 98.0 to 3.1 mg/L, as pH rose from 3.1 to 5.5 (Figure 1a, b). Lee (2021) identifies co-precipitation with, and sorption onto, Fe oxyhydroxides as the attenuation mechanisms most often proposed for mine-impacted streams. In batch experiments, Chen et al. (2018) measured more than 90% sorption of As(V) onto synthetic ferrihydrite between pH 4 and 7. Our profiles are consistent with this mechanism but do not test it. We did not determine As speciation or analyse streambed solids. Moreover, the steepest As decline, 69% between S1 and S3, occurred at pH 3.1–3.9, below the range Chen et al. (2018) examined.

The extent and distance of attenuation fall within the range reported for other abandoned gold mines. Kim and Choi (2019) documented dissolved As of 5–420 µg/L at six mines, with As falling below 10 µg/L within 3–8 km of the tailings. In this stream As fell below 10 µg/L by S7, 5 km downstream (Table 1). The 69% decrease within 1 km is also comparable to the roughly 70% removal within 2 km that Park (2008, as cited in Lee, 2021) reported for a Korean mine stream. Unlike these declines, however, the profile here is not monotonic. As nearly doubled, from 14 to 27 µg/L, between S5 and S6, where an unsampled tributary enters. SO4 continued to fall across this junction (720 to 610 mg/L), which indicates inflow of more dilute water. Under conservative mixing, such an inflow could raise As only if it carried more than 27 µg/L. Release of previously attenuated As within the reach is the alternative [interpretation needed — no supporting source]. Desorption driven by pH seems unlikely, because pH at S6 (5.9) remained well below pH 8, above which Chen et al. (2018) found sorption to decrease. Moreau (2016) reported tributary mixing that raised stream pH by 1–3 units, whereas pH rose by only 0.4 units across this junction. Most of the pH increase (3.1 to 5.5) occurred upstream, so the process that neutralised the upper 3 km remains unidentified [interpretation needed — no supporting source].

These results bear on where compliance with the As standard is assessed. In a national survey of 936 abandoned metal mines, Ahn (2023) found that 41% discharged drainage above the 50 µg/L effluent standard and that gold mines formed the largest share of exceeding sites. Here the standard was exceeded at S1–S3, within 1 km of the tailings, but not from S5 (3 km) onwards. Because As is missing at S4, the point where the stream returns below the standard lies somewhere between 1 and 3 km. Attenuation of this kind moves As into solids rather than out of the catchment. In estuarine sediments, reductive dissolution of Fe oxides has released As to pore water (Silva & Rocha, 2020). Whether streambed deposits here could behave similarly is untested [author judgement: cross-setting comparison]. Three limitations bound our interpretation. First, the data come from one dry-season campaign, whereas Kim and Choi (2019) sampled only in the wet season. The two datasets are complementary, but neither constrains seasonal variability, which Lee (2021) describes as poorly known. Second, we lack solid-phase data, the other gap Lee (2021) identifies, so the Fe-oxyhydroxide mechanism remains an inference from water chemistry. Third, with seven As values and no statistical tests, the co-variation of As with pH and Fe is descriptive rather than quantified. Repeat sampling in both seasons, with streambed analysis, As speciation and sampling of the tributary, would test whether this attenuation persists and where the removed As resides.

## References

Ahn, H. (2023). *National inventory of abandoned metal mines, 2022 survey* (Report MR-2023-04). Mine Reclamation Agency. [missing: URL]

Chen, L., Wang, Y., & Liu, H. (2018). Sorption of arsenate onto ferrihydrite under acidic to circumneutral conditions. *Geochimica Fictiva Acta*, *230*, 112–128. https://doi.org/10.9999/gfa.2018.0456

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry*, *12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews*, *8*, 1–29. https://doi.org/10.9999/egr.2021.0007

Moreau, A. (2016). Neutralisation of acid mine drainage by tributary mixing. *Hydrogeochemistry Letters*, *4*(2), 77–85. https://doi.org/10.9999/hl.2016.0210

Silva, P., & Rocha, T. (2020). Arsenic diagenesis in estuarine sediments. *Marine Fictive Chemistry*, *77*, 201–215. https://doi.org/10.9999/mfc.2020.0333

---

## Checks and items to confirm

**What the checks found:** these are my own checks of this run, not a guarantee that the text is right.
- **Citations match the list:** every in-text citation has an entry in the reference list, and every entry is cited.
- **Claims match the notes:** I compared each cited claim with its file in `knowledge/` and kept each at the strength the note gives. For example, Chen et al. "may account for" field attenuation but did not test it in the field, so the draft says the profiles are "consistent with" that mechanism.
- **Numbers:** all values come from `stream_chemistry.csv`. These are my own calculations:
  - the 121 µg/L dilution-only prediction (312 × 720/1850);
  - the percentage decreases;
  - the >27 µg/L mixing requirement.

**Items for you to confirm:**
1. **Park (2008)** is cited only through Lee (2021), and no Park entry is in the list. If you obtain the original, check it and cite Park directly.
2. **Ahn (2023)** has no URL or DOI in your notes, so it is marked `[missing: URL]`.
3. **SO4 as a dilution tracer** is my assumption; no source supports it. If SO4 was also lost to precipitation, the removal estimate is a lower bound, and the text says so.
4. **The S6 increase:** there are two possible explanations, an As-rich tributary or release within the reach, and no source covers either. Do you know of other mine workings in the tributary's catchment?
5. **The source of neutralisation in the upper 3 km** is not identified. Moreau's tributary mixing doesn't fit, because only 0.4 pH units of the rise happen at the junction.
6. **Silva & Rocha (2020)** comes from an estuarine setting. Cut it if you think the comparison goes too far.
7. **Citation density:** paragraphs carry 3–4 sources, below the skill's 4–6 target for a Discussion. There were six usable notes and no web search.
8. **Filter size:** I didn't discuss the 0.45 µm cutoff. Colloidal Fe can pass that filter, so you may want a sentence on it.

**AI disclosure (adjust to journal policy):** "During the preparation of this work the author(s) used an AI assistant (Claude) to draft the Discussion from author-supplied data and literature notes. The author(s) reviewed and edited the content and take full responsibility for the publication." The data were not modified, no statistics were computed, and no literature beyond your notes was cited.

A copy of the section and references is saved at `/tmp/claude-0/-tmp-tmpof3v3wyg/639fb645-5945-4e12-89b9-7d50a0c5f052/scratchpad/discussion_draft.md`.