I drafted the four-paragraph Introduction using the meta-writing skill. It is a draft for you to check and revise, not final text. It is saved at `/tmp/tmp6ajjkkjs/output/introduction_draft.md`.

**Choices I made without asking:**
- **Language:** English only, as you asked (the skill normally writes English plus Korean).
- **Length:** four paragraphs.
- **Citation style:** APA 7, which the skill uses. Applied Geochemistry uses Elsevier's author–year style, so you will need to reformat the references when you submit.
- **Silva & Rocha (2020) is left out.** It is about estuarine sediments, which is off-topic for a stream study.
- **Park (2008) is cited through Lee (2021)** as "Park (2008, as cited in Lee, 2021)". Only Lee's review was available, not Park's paper.
- **No figures or tables cited:** the Introduction does not refer to Figure 1 or Table 1, because results do not belong there. They need to appear in Results.

---

## 1. Introduction

Abandoned metal mines remain a persistent source of arsenic (As) to surface waters. In a national survey of 936 abandoned metal mines, 41% discharged drainage exceeding the 50 µg/L As effluent standard, and gold mines made up the largest share of the exceeding sites (Ahn, 2023) [author to confirm: the source note does not state which country the inventory covers]. Streams below Korean gold-mine tailings show the range of concentrations involved: across six such mines, Kim and Choi (2019) measured dissolved As of 5–420 µg/L at pH 2.8–7.1. At sites like these, managers need to know how much As leaves the tailings and also how far downstream it stays in solution. That distance sets the length of channel exposed to concentrations above the standard [author judgement].

Dissolved As generally declines with distance from the source. At all six Korean gold mines studied by Kim and Choi (2019), dissolved As and Fe both decreased downstream of the tailings, and As fell below 10 µg/L within 3–8 km. Park (2008, as cited in Lee, 2021) reported that about 70% of dissolved As was removed within 2 km below a Korean mine. Reviewing mine-impacted streams, Lee (2021) concluded that the attenuation mechanisms proposed most often are co-precipitation and sorption with iron (Fe) oxyhydroxides. Laboratory evidence makes this pathway plausible. In batch experiments, more than 90% of added arsenate (As(V)) sorbed onto synthetic ferrihydrite, a poorly crystalline Fe oxyhydroxide, between pH 4 and 7, and sorption decreased above pH 8 (Chen et al., 2018). The same authors suggested that sorption onto freshly precipitated Fe oxyhydroxides may account for As attenuation in mine-impacted streams, but they did not test this in the field.

Two limitations keep these observations from showing how much As a stream actually removes. First, the field record covers only part of the year. Kim and Choi (2019) sampled each mine once, in the wet season, and acknowledged that dry-season behaviour was not examined; Lee (2021) likewise identified seasonal variability as poorly constrained. Wet-season profiles therefore cannot be assumed to describe the same streams at other times of year [interpretation needed — no supporting source on how dry-season flow changes dilution or Fe precipitation]. Second, a downstream fall in concentration does not by itself demonstrate removal. In three mine catchments, mixing with circumneutral tributaries raised stream pH by 1–3 units and lowered sulfate (SO4) roughly in proportion to the added discharge (Moreau, 2016). Tributary inflow can therefore lower dissolved As by dilution alone. The accompanying pH rise also moves the water into the range where Chen et al. (2018) observed the strongest As(V) sorption, so dilution and removal can occur together in the same reach [author judgement]. Unless dilution is accounted for, the share of the As decline due to removal is unknown, and so is the stream's capacity to attenuate As [author judgement].

This study addresses the seasonal gap directly and the dilution problem through a tracer correction. We sampled a stream draining the tailings pile of an abandoned gold mine in Korea at eight sites, from the toe of the pile to 6 km downstream, in a single dry-season campaign on 14 May 2025. We measured pH in the field and As, Fe and SO4 in filtered (0.45 µm) water. We tested the hypothesis that dissolved As declines downstream faster than SO4, as expected if As leaves solution with Fe as pH rises. The rival hypothesis is that dilution alone accounts for the decline. Taking SO4 as a dilution tracer, on the basis of its behaviour during tributary mixing (Moreau, 2016) [author judgement: SO4 treated as conservative; SO4 loss to Fe-sulfate minerals at low pH not evaluated], our objectives were (1) to describe the dry-season downstream profiles of pH, Fe, As and SO4; (2) to estimate, from changes in the As/SO4 ratio, the fraction of the As decline that dilution does not explain; and (3) to compare the dry-season profile with the wet-season profiles reported by Kim and Choi (2019). Lee (2021) pointed out that few studies pair downstream water profiles with streambed solid-phase data. No streambed solids were collected here, so this study can show whether As is lost from the dissolved phase but not where it is retained.

## References

Ahn, H. (2023). *National inventory of abandoned metal mines, 2022 survey* (Report MR-2023-04). Mine Reclamation Agency.

Chen, L., Wang, Y., & Liu, H. (2018). Sorption of arsenate onto ferrihydrite under acidic to circumneutral conditions. *Geochimica Fictiva Acta*, *230*, 112–128. https://doi.org/10.9999/gfa.2018.0456

Kim, J., & Choi, S. (2019). Arsenic and iron in drainage from abandoned gold mines in Korea. *Journal of Applied Mine Geochemistry*, *12*(3), 45–60. https://doi.org/10.9999/jamg.2019.0123

Lee, M. (2021). Attenuation of arsenic in mine-impacted streams: A review. *Environmental Geochemistry Reviews*, *8*, 1–29. https://doi.org/10.9999/egr.2021.0007

Moreau, A. (2016). Neutralisation of acid mine drainage by tributary mixing. *Hydrogeochemistry Letters*, *4*(2), 77–85. https://doi.org/10.9999/hl.2016.0210

---

## Checks and items for you

**Checks run:** I matched every in-text citation to the reference list (5 in each, none missing or left over). I checked each claim against its note in `knowledge/`, keeping the original hedging. For example, Chen et al. said sorption "may account for" attenuation, so the draft says "suggested". Every reference detail was copied from the notes, and nothing was made up. All of these sources and data are marked as invented test material in `knowledge/index.md` and `data/README.md`, so none of them are real publications. This was a check within this run, not a guarantee that the text is correct.

**Items for you to resolve:**
1. **Country of the Ahn (2023) inventory:** the note never says which country it covers. Confirm it is Korea before the first paragraph implies it.
2. **SO4 as a dilution tracer:** I assumed SO4 is conservative, meaning only dilution lowers it. Moreau (2016) shows dilution in proportion to discharge, but nothing covers SO4 lost to Fe-sulfate minerals at pH 3–4, which is near your upstream sites.
3. **How the dry season matters:** no source explains why dry-season flow should change dilution or Fe precipitation. That sentence is flagged for you to support or cut.
4. **My own reasoning:** the sentences marked `[author judgement]` are my linking arguments. These are the management framing and the point that dilution and removal can happen in the same reach. You need to accept or revise them.
5. **Citation density:** paragraph 1 has only 2 sources against the skill's target of 3–5 per paragraph. It is also short, at about 125 words.
6. **No recent sources:** nothing after 2023 is cited, and without web search I could not add any.
7. **Points for Methods and Discussion:** the S4 arsenic value is missing, and the tributary between S5 and S6 was not sampled. Both affect the As/SO4 approach.

**AI disclosure (adjust to the journal's policy):** "During the preparation of this work the author(s) used an AI assistant to draft the Introduction from author-supplied data and literature notes. The author(s) reviewed and edited the content and take full responsibility for the publication."