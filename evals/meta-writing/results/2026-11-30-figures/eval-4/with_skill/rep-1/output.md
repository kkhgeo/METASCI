I've drafted the three Results paragraphs and the reference list below. Only four prior studies support the comparisons, one fewer than the skill's minimum of five. Several numbers are approximate readings from the figure images, because the raw spreadsheet wasn't included.

**How I ran the skill (non-interactive):**
- There was no `writing.local.md`, so I used the paths you gave and the skill's defaults (Results with comparison to prior studies, written in the past tense).
- Your request overrode two defaults: English only (the skill defaults to English plus Korean) and three paragraphs.
- The skill says to hand each knowledge note to a separate subagent. I read them myself instead, because each is about 10 lines.
- Comparisons stop at what is similar or different. Explanations of mechanism (for example, arsenic binding to iron precipitates) are left for the Discussion.

---

## Results (draft for you to check and rewrite)

Over the 6 km sampled reach, pH increased and dissolved Fe and As decreased with distance from the tailings pile (Figure 1; Table 1). pH rose from 3.1 at S1 to 6.8 at S8 and did not drop between any two adjacent sites (Figure 1a). Dissolved Fe declined by more than two orders of magnitude, from 98.0 to 0.4 mg/L (Figure 1b). Most of this decline occurred in the upper half of the reach: Fe fell ~30-fold between S1 and S5 (0–3 km) and ~8-fold between S5 and S8 (3–6 km). Dissolved As decreased from 312 µg/L at S1 to 6 µg/L at S8, a 98% reduction (Figure 1c; n = 7, as the S4 aliquot was lost in transport). Sulfate ranged from 240 to 1850 mg/L, with a median of 850 mg/L (Table 1). [Author: add the downstream SO₄ pattern; values for each site were not available for this draft.] The As concentrations and pH values in this stream lie within the ranges Kim and Choi (2019) measured in drainage from six abandoned gold mines (5–420 µg/L and pH 2.8–7.1, respectively).

Dissolved As exceeded the 50 µg/L effluent standard at S1–S3 (0–1 km) and remained below it from S5 (3 km) to S8 (Figure 1c). Because As was not measured at S4, the point where concentrations fell below the standard can only be placed between 1 and 3 km. For context, a national inventory recorded drainage above this standard at 41% of 936 abandoned metal mines, with gold mines making up the largest share (Ahn, 2023). Within 1 km of the pile, As decreased by ~70%, from 312 to ~95 µg/L at S3. Park (2008, as cited in Lee, 2021) reported that about 70% of dissolved As was removed within 2 km of a Korean mine. A decrease of similar size was already present here at 1 km, but without an As value at 2 km the two profiles cannot be compared at the same distance. As fell below 10 µg/L at S7 (~9 µg/L, 5 km). Kim and Choi (2019) observed the same threshold being reached within 3–8 km, although their streams were sampled in the wet season and this stream in the dry season. Across sites, dissolved As decreased together with dissolved Fe (Figure 2). S1–S3 plot at Fe > 30 mg/L and As > 90 µg/L, and S5, S7 and S8 at Fe < 4 mg/L and As < 15 µg/L. We did not test this relation statistically.

Dissolved As departed from this downstream decrease once, between S5 and S6, where it rose from ~14 to ~27 µg/L (Figure 1c). Over the same reach, Fe continued to decline (~3.1 to ~2.4 mg/L) and pH continued to rise (~5.5 to ~5.9) (Figure 1a, b). The Fe decline in this reach (~1.3-fold) was smaller than in the reaches just upstream (~4-fold, S4–S5) and downstream (~2.7-fold, S6–S7). In Figure 2, S6 therefore plots above the trend of the other sites, with about twice the As of S5 at lower Fe. An unnamed tributary joins the stream between S5 and S6. It was not sampled, so its chemistry and discharge are unknown. The pH increase across this reach (~0.4 units) was similar to that in the neighbouring reaches (~0.9 and ~0.5 units). It was smaller than the 1–3 unit increases Moreau (2016) documented where circumneutral tributaries joined streams in three mine catchments. Downstream of S6, As decreased again, to 6 µg/L at S8. Because there was a single sampling campaign without replicates, these data cannot distinguish an As input at the tributary confluence from sampling or analytical variability at S6. [interpretation needed — no supporting source; address in Discussion]

## References

Ahn, H. (2023). *National inventory of abandoned metal mines, 2022 survey* (Report MR-2023-04). Mine Reclamation Agency.

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry, 12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews, 8*, 1–29. https://doi.org/10.9999/egr.2021.0007

Moreau, A. (2016). Neutralisation of acid mine drainage by tributary mixing. *Hydrogeochemistry Letters, 4*(2), 77–85. https://doi.org/10.9999/hl.2016.0210

The references are in APA 7, the skill's default. Applied Geochemistry uses a similar Elsevier author–year style, so check them against the journal's guide before you submit.

---

## Source summary and gaps
- **Your data:** Figure 1, Figure 2 and Table 1 are all cited in the text. The min, max and median values come straight from Table 1. My recalculated medians match the figure readings, which supports the site-by-site readings.
- **Cited:** Kim & Choi (2019), Ahn (2023), Lee (2021) and Moreau (2016).
- **Not cited:**
  - Chen et al. (2018), on arsenic binding to iron precipitates, is an explanation of mechanism, so I kept it for the Discussion.
  - Silva & Rocha (2020) is about estuarine sediments, which is off-topic here.
- **Gaps I couldn't fill:** without web search I couldn't add sources, so I didn't add irrelevant ones to reach five. The citation rate of 1–2 per paragraph is also below the skill's suggested 3–4 for Results. There is no study from 2023 or later except the Ahn inventory.

## Please check before using
1. **Approximate values:** every number marked "~" was read off the figure images: As at S3, S5, S6 and S7; Fe at S5 and S6; pH at S4–S7; and the fold-changes and the ~70% decrease. Please replace them with values from your spreadsheet.
2. **Missing unit in Figure 1b:** the Fe axis has no unit. I assumed mg/L, as in Table 1 and Figure 2. Please add it to the axis or the caption.
3. **Park (2008):** this is cited only as Lee reports it. You haven't read the original, so it is cited as "as cited in Lee, 2021", and Park is not in the reference list.
4. **Sulfate:** please add the downstream SO₄ trend (marked placeholder in paragraph 1).
5. **The S6 jump:** I reported it, the unsampled tributary, and a neutral comparison with Moreau (2016). I left the cause for you to argue in the Discussion.
6. **Fictitious sources:** `knowledge/index.md` and `data/README.md` state that all sources and data are invented. The DOIs were copied from your notes, and none of them can be checked.

## Verification (my own checks; a pass means no problems were found, not that the text is correct)
- Every in-text citation matches an entry in the reference list, and the list has no extra entries.
- I checked each claim against its note in `knowledge/`. Kim & Choi's ranges, the 3–8 km distance and the wet-season sampling match. Ahn's 41% of 936 mines and the gold-mine share match. The 70% within 2 km is attributed through Lee. Moreau's 1–3 pH units in three catchments matches.
- No evaluative words such as "notably" or "interestingly", and no sentences copied from the notes.

**AI disclosure (draft):** "During the preparation of this work the authors used Claude (Anthropic) to draft the Results section from author-supplied figures, tables and literature notes. The authors reviewed and edited the content and take full responsibility for the publication." Please adjust it to Elsevier's AI policy.