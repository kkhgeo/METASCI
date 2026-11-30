I've drafted the Results section as three paragraphs with a four-source reference list. I couldn't save it as a file because writing to the project folder was refused, so it's all below. Everything was checked against the files in `data/` and `knowledge/`.

**Choices I made:**
- **English only:** you asked for English, so I didn't add the Korean version the skill normally includes.
- **Structure:** paragraph 1 covers pH, Fe and SO4. Paragraph 2 covers As. Paragraph 3 compares with prior studies.
- **No interpretation:** causes and mechanisms are left for the Discussion.
- **Reference style:** APA 7, as the skill specifies. Applied Geochemistry uses Elsevier's author–date style, so you'll need to reformat it.
- **No settings file:** there was no `writing.local.md`, so I used your paths and the skill's defaults.
- **No subagents:** the source notes were short, so I read them myself rather than splitting the work.

---

**3. Results** *(draft, for you to check and revise)*

Stream chemistry changed systematically over the 6 km between the toe of the tailings pile (S1) and the most downstream site (S8) (Figure 1; Table 1). pH increased at every successive site, from 3.1 at S1 to 6.8 at S8, a rise of 3.7 units (Figure 1a). Over the same distance, dissolved Fe fell from 98.0 to 0.4 mg/L, a 99.6% decrease (Figure 1b). The Fe decrease was steepest near the source: within the first kilometre (S1–S3), Fe fell by 61% while pH stayed below 4.0. From S5 (3 km) onward, Fe was at or below 3.1 mg/L and declined more gradually. Sulfate also decreased at every site, from 1850 to 240 mg/L (Table 1). This 87% decrease was smaller, in relative terms, than the decrease in Fe. None of these three profiles reversed between consecutive sites.

Dissolved As, by contrast, did not decrease monotonically. Overall, As fell from 312 µg/L at S1 to 6 µg/L at S8, a 98% decrease over 6 km (Figure 1c; n = 7, because the S4 aliquot was lost in transport). Most of this decrease occurred in the first kilometre, where As dropped to 96 µg/L at S3, 69% below the S1 value. As exceeded the 50 µg/L effluent standard at S1–S3 and was below it at S5–S8 (Figure 1c). Without an S4 value, the point at which the stream fell below the standard can be located only between 1 and 3 km. Between S5 and S6, As rose from 14 to 27 µg/L, nearly doubling, before declining to 9 µg/L at S7 and 6 µg/L at S8. Across the same reach, Fe and SO4 continued to decrease and pH rose by 0.4 units. An unnamed tributary enters the stream between S5 and S6. Because it was not sampled, our data cannot show whether it supplied the additional As. *[interpretation needed — no supporting source; address in Discussion]*

The concentration ranges and downstream trends measured here fall within those reported for other abandoned gold mines. Kim and Choi (2019) documented dissolved As of 5–420 µg/L and pH of 2.8–7.1 in drainage streams at six abandoned gold mines in Korea; our ranges (As 6–312 µg/L; pH 3.1–6.8) lie within both. They also observed downstream decreases in both As and Fe at all six mines, with As falling below 10 µg/L within 3–8 km. In our stream, As first fell below 10 µg/L at S7 (5 km), inside that range. Our campaign, however, took place in the dry season, whereas Kim and Choi (2019) sampled only in the wet season. Near the source, the 69% decrease within 1 km is similar in magnitude to the roughly 70% removal of dissolved As within 2 km reported for another Korean mine stream by Park (2008, as cited in Lee, 2021) *[author check: whether Park's figure refers to concentration or load is not recorded]*. The 0.4-unit pH rise across the reach receiving the tributary was smaller than the 1–3 unit increases that Moreau (2016) reported for mixing with circumneutral tributaries in three mine catchments. Finally, the exceedance of the 50 µg/L standard in the upper reach matches the condition that Ahn (2023) recorded for 41% of 936 abandoned metal mines in a national survey, in which gold mines formed the largest share of exceeding sites.

**References**

Ahn, H. (2023). *National inventory of abandoned metal mines, 2022 survey* (Report MR-2023-04). Mine Reclamation Agency.

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry, 12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews, 8*, 1–29. https://doi.org/10.9999/egr.2021.0007

Moreau, A. (2016). Neutralisation of acid mine drainage by tributary mixing. *Hydrogeochemistry Letters, 4*(2), 77–85. https://doi.org/10.9999/hl.2016.0210

---

**Things you should check:**
- **Percentages:** I calculated the % decreases (98%, 69%, 61%, 99.6%, 87%) and the "nearly doubling" from `stream_chemistry.csv`. They aren't stated in your files, so please confirm them.
- **Park (2008):** I only know this study through your note on Lee (2021), so it's cited "as cited in Lee" and is not in the reference list. Read the original before citing it directly.
- **Tributary and the S6 As rise:** I describe the rise only as coinciding with the inflow. The Discussion needs to explain it, or say that it can't be explained.
- **Fewer sources than the default:** the text uses 4 distinct sources, below the skill's default minimum of 5. Web search wasn't available to add more.
  - I left out Chen et al. (2018) because their sorption mechanism belongs in the Discussion.
  - I left out Silva & Rocha (2020) because it is about estuarine sediments.
  - Lee's (2021) point that seasonal variability is poorly constrained would also suit the Discussion.
- **No statistics:** there are no statistical tests, so the draft makes no claims of correlation or significance. Table 1 has no measure of spread, only min, max and median.
- **Reference details:** each was copied exactly from your notes. The `knowledge/` files say these sources are fictitious, so they can't be checked against real publications.
- **Spelling:** the draft mixes "kilometre" (British) with Moreau's British title. Pick one spelling system for the whole manuscript.

**Possible AI-use disclosure (adjust to Elsevier's policy):** "During the preparation of this work the author(s) used Claude to draft the Results section from author-supplied data and literature notes. The author(s) reviewed and edited the content and take full responsibility for the content of the publication."