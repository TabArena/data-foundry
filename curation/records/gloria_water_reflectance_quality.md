---
unique_name: gloria_water_reflectance_quality
name: 'GLORIA: inland and coastal water remote-sensing reflectance with chlorophyll-a, TSS, Secchi depth, CDOM (PANGAEA)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2022'
domain: environmental science & climate
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1594/PANGAEA.948492
- https://doi.org/10.1038/s41597-023-01973-y
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 3: 7,572 in situ hyperspectral reflectance spectra of lakes, rivers and coasts with co-located chlorophyll-a, suspended solids, CDOM absorption and Secchi depth, published for developing and validating water-quality retrieval algorithms; `Yes` holds for one constituent (chlorophyll-a), the multi-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: Lehmann, Gurlin, Pahlevan et al., GLORIA, PANGAEA doi:10.1594/PANGAEA.948492 (2022-09-19, CC BY 4.0) and "GLORIA - A globally representative hyperspectral in situ dataset for optical sensing of water quality", Scientific Data 10:100 (2023, https://doi.org/10.1038/s41597-023-01973-y, read on PMC9935528). As published: 7,572 remote-sensing reflectance spectra, 350-900 nm at 1 nm (551 bands), from 59 institutions and 450 water bodies (60% lakes, 32% coastal, 4% estuaries); `GLORIA_meta_and_lab.csv` holds GLORIA_ID, contributor, geocoordinates, date and time, water-body type, measurement method (1-17), lab methods per constituent, and each spectrum has "at least one" of Chl-a, TSS, aCDOM(440) and Secchi depth; quality flags on 1,779 spectra (kept, "inspect the flags"). Earliest samples 1990, collated from 2018.
- Multi-target set: Chl-a, TSS, aCDOM(440), Secchi depth, each missing for part of the rows. The joint distribution matters: the constituents act on one spectrum together (a high TSS hides chlorophyll's signal), Secchi depth is set by all three, and retrieval models in the field estimate them together; per-target prediction is still what most operational products use.
- Use case: a remote-sensing agency or lake manager retrieves water quality from a reflectance spectrum where no water sample is taken ("essential for the development and validation of bio-optical algorithms", toward "operational regional and global RSWQ monitoring", Background); fit approximate: in situ radiometer spectra, not satellite pixels with atmospheric correction. Collection: field campaigns from 1990 on, each spectrum dated; water bodies are sampled repeatedly; type `Survey` (a one-off compilation of field surveys, not a growing catalogue, SPLIT-34 rule 4).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`) because [SUR.meets] the algorithm is applied to water bodies it was not built on and [PLACE.several] 450 water bodies; open: whether the metadata carry a water-body key or only coordinates (blocks), and whether the contributor dataset should group instead (protocols differ by contributor).
- Spectral Data: tagged because the rows are measured reflectance spectra from field spectroradiometers (records.md), not the few bands of a satellite image; the curator may read "remote-sensing bands are not tagged" to cover it. In scope as a reading of the water (SEL-15, weighed factor "A spectrum"), not an image descriptor (SEL-13), since no imaging sensor is involved.
- Siblings and duplicates: none (grep GLORIA, Rrs, reflectance, Secchi, chlorophyll: only unrelated hits; `basque_offshore_ctd_chlorophyll` is fluorometer chlorophyll from a CTD cast, another task). External collections: none found.
- Better data: none found (PANGAEA, the data paper; GLORIA absorbs SeaBASS and LIMNADES entries, about 1,100 from SeaBASS, so those are its sources, not better data).
- Papers and pages: the data paper; the mixture-density-network Chl-a algorithm it cites (Smith et al. 2021, not read).
- Metric: none found as one criterion in the data paper; the field reports median symmetric accuracy and log-space errors (not read for these data), so the fallback `rmse`, on log10 Chl-a if the target ships in log (MET-3).
- Risks for /add-dataset: missing targets per row (pick one target with enough rows); flagged spectra (keep or drop, a decision); measurement method and contributor as features may carry protocol differences that track the target (LEAK-13); unit and method harmonisation of TSS and aCDOM across contributors (PROV-13); 551 correlated bands (CLEAN-26 spectrum declaration).
- Priority: gap 0 (environmental 10), use case + (the source names algorithm development for operational monitoring), source + (Sci Data paper, PANGAEA, full method metadata), shape + (7,572 spectra, 450 water bodies), risk - (sparse targets and mixed protocols).
