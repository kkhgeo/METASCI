I've drafted the four-paragraph Introduction below, followed by its reference list. Two things to know before you use it:

- **The data and sources are all made up.** `data/README.md` says the field data are invented for testing, and `knowledge/index.md` says every source is fictitious, down to the authors, journals and DOIs. So this draft can't be submitted as it stands. The reference list is useful only to check how the citations are handled.
- **Five sentences are flagged for you in square brackets.** They are links I drew myself because no source makes them, and you need to keep, change or cut each one.

**How I ran it:**
- **Settings:** there was no `writing.local.md`. Paths came from your message, you asked for English only (the skill defaults to English plus Korean), and I skipped the confirmation steps because this was a non-interactive run.
- **No subagents:** the skill says to use them for three or more source files. All six notes are only a few lines long, so I read them directly.

**Choices I made:**
- **Central claim:** downstream arsenic decline at Korean gold mines has only been documented in the wet season, and a decline in concentration alone can't tell removal from dilution. Your dry-season survey tests whether arsenic attenuation (decrease in dissolved arsenic along the stream) keeps pace with the drop in iron and the rise in pH.
- **Silva & Rocha (2020) is left out.** It covers estuarine sediments, which is off-topic here.
- **Streambed solids gap left out.** Lee (2021) also names the lack of streambed (solid-phase) data as a gap. I left it out because your survey has no solid-phase samples, so mentioning it would promise something the paper doesn't deliver.
- **No "remainder of the paper" sentence.** Applied Geochemistry introductions usually don't have one.
- **No results.** None of your measured values appear in the text.

---

## Introduction

*Draft for you to check and revise.*

Tailings piles at abandoned metal mines remain sources of dissolved arsenic (As) to the streams that drain them. In a national inventory of 936 abandoned metal mines, 41% discharged drainage exceeding the 50 µg/L As effluent standard, and gold mines accounted for the largest share of the exceeding sites (Ahn, 2023) [author: confirm this inventory covers Korea; the source note does not name the country]. Drainage streams at six abandoned gold mines in Korea carried 5–420 µg/L dissolved As, at pH values as low as 2.8 (Kim & Choi, 2019). How far downstream such concentrations persist decides how much of the channel fails the effluent standard, and hence where monitoring and remediation are needed [author judgement]. That distance is controlled by natural attenuation, meaning the decrease in dissolved As along the flow path without engineered treatment. Natural attenuation is the process this study examines.

Field surveys in Korea show that dissolved As decreases downstream of mine sources. At all six mines sampled by Kim and Choi (2019), dissolved As and Fe both declined below the tailings, and As fell below 10 µg/L within 3–8 km. At another Korean mine, about 70% of dissolved As was removed within 2 km downstream (Park, 2008, as cited in Lee, 2021). A review of mine-impacted streams concluded that co-precipitation and sorption with Fe oxyhydroxides are the attenuation mechanisms most often proposed (Lee, 2021). Laboratory data agree with the sorption pathway. In batch experiments, synthetic ferrihydrite, a poorly crystalline Fe oxyhydroxide, sorbed more than 90% of added arsenate (As(V)) between pH 4 and 7, and sorption decreased above pH 8 (Chen et al., 2018). Chen et al. (2018) suggested that sorption onto freshly precipitated Fe oxyhydroxides may account for As attenuation in mine-impacted streams, but they did not test this in the field. The proposed mechanism therefore rests on two separate lines of evidence: a field pattern in which As and Fe decline together, and laboratory sorption data. No field test yet connects the two.

Two gaps limit how widely these findings can be applied. The first is seasonal. Kim and Choi (2019) sampled each mine once, in the wet season, and noted that dry-season behavior was not examined. Lee (2021) also identified seasonal variability in As attenuation as poorly constrained. The 3–8 km distances reported for Korean gold mines therefore describe wet-season conditions only. They cannot show whether a stream meets the effluent standard over the same reach in the dry season. The second gap is that a downstream fall in concentration does not by itself show that As has been removed from solution. In three mine catchments, mixing with circumneutral tributaries raised stream pH by 1–3 units and lowered SO4 concentrations roughly in proportion to the added discharge (Moreau, 2016). Dilution of this kind would lower dissolved As without transferring it to the solid phase [author judgement: Moreau (2016) reports pH and SO4, not As]. Tributary inflow could also raise stream pH into the range where Chen et al. (2018) measured strong As(V) sorption, so mixing may both dilute As and promote its removal [author judgement]. Telling these effects apart requires a measure of dilution recorded alongside As and Fe [author judgement].

This study addresses the seasonal gap with a dry-season survey of a stream draining the tailings pile of an abandoned gold mine in Korea. On 14 May 2025, we collected filtered (0.45 µm) water at eight sites, from the toe of the pile to 6 km downstream, and measured pH, dissolved Fe, SO4 and dissolved As. We had three objectives:
1. To determine how pH and dissolved Fe, SO4 and As change along the 6 km reach.
2. To determine the downstream distance at which dissolved As falls below the 50 µg/L effluent standard and below 10 µg/L, and to compare these distances with the wet-season range of 3–8 km that Kim and Choi (2019) reported for other Korean gold mines.
3. To assess whether the decrease in As follows the decrease in Fe and the rise in pH, using SO4 to show where dilution contributes, including at a tributary that joins the stream within the reach [author judgement: SO4 as a dilution indicator is inferred from Moreau (2016)].

We hypothesized that, if sorption onto Fe oxyhydroxides controls attenuation in the dry season, dissolved As would decline in step with dissolved Fe as pH rises into the 4–7 range of strong sorption reported by Chen et al. (2018). We also expected As to decline proportionally more than SO4, which would fall by dilution alone. Because the survey is a single campaign on one stream, the comparison with wet-season behavior is made against other mines, not against repeat sampling of the same stream.

## References

Ahn, H. (2023). *National inventory of abandoned metal mines, 2022 survey* (Report No. MR-2023-04). Mine Reclamation Agency. [missing: URL]

Chen, L., Wang, Y., & Liu, H. (2018). Sorption of arsenate onto ferrihydrite under acidic to circumneutral conditions. *Geochimica Fictiva Acta*, *230*, 112–128. https://doi.org/10.9999/gfa.2018.0456

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry*, *12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews*, *8*, 1–29. https://doi.org/10.9999/egr.2021.0007

Moreau, A. (2016). Neutralisation of acid mine drainage by tributary mixing. *Hydrogeochemistry Letters*, *4*(2), 77–85. https://doi.org/10.9999/hl.2016.0210

---

## Checks I ran

These are my own checks against the note files, not a guarantee the text is correct.

- **Citations match the list.** Every in-text citation is in the reference list, and every reference is cited.
- **Claims match the notes.** I checked each cited claim against its note in `knowledge/`. The pH 4–7 and above-pH-8 limits, the "may account for" hedge, the 3–8 km and below-10 µg/L figures, and the wet-season-only sampling are all kept as the notes state them.
- **Park (2008) is a secondhand citation.** Only Lee's account of it was available, so it is cited "as cited in Lee, 2021" and is not in the reference list. Read Park (2008) itself before keeping it.
- **Ahn (2023) has two issues.** The note doesn't say which country the inventory covers, and it gives no URL.
- **Fewer citations than the skill asks for.** The skill wants 3–5 citations per paragraph. Paragraph 1 has two and paragraph 4 has two, because only five sources were usable.
- **Your data stays out of the text.** The Introduction gives no measured values and doesn't refer to Table 1 or Figure 1; those belong in Results.

## Disclosure draft for the journal

"During the preparation of this work the author(s) used Claude (Anthropic) to draft the Introduction from author-supplied data and literature notes. The author(s) reviewed and edited the content and take full responsibility for the content of the publication."