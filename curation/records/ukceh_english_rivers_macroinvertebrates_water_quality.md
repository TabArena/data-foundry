---
unique_name: ukceh_english_rivers_macroinvertebrates_water_quality
name: English river macroinvertebrate abundances with water quality, flow and land cover (UKCEH EIDC, 1965-2018)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2025'
collection_period: 1965-2018
domain: environmental science & climate
problem_type: Regression
source_links:
- https://doi.org/10.5285/23f194b0-1e21-4f14-be9c-6eabdcc1feb7
- https://www.data.gov.uk/dataset/macroinvertebrate-taxonomic-abundance-water-quality-river-flow-air-temperature-and-environmenta1
- https://catalogue.ceh.ac.uk/documents/23f194b0-1e21-4f14-be9c-6eabdcc1feb7
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> Yes`, priority 3: UKCEH's integrated table of macroinvertebrate samples at 1,519 English river sites (1965-2018), each matched to water quality, flow, air temperature and site descriptors; a large, open, documented source for predicting invertebrate community response to water chemistry.
- Source: Bachiller-Jareno, Keller, Eastman, Edwards, Jürgens, Scarlett, Rizzo, Antoniou, Dean, Sadykova, Qu, Johnson, "Macroinvertebrate taxonomic abundance, water quality, river flow, air temperature and environmental site descriptors from English rivers, 1965-2018", version 2.0, NERC EDS EIDC, published 2025-03-24 (doi 10.5285/23f194b0-1e21-4f14-be9c-6eabdcc1feb7), Open Government Licence, ChemPop project (NE/S000100/1). As published: CSV; taxon abundances per sample, 41 water-quality determinands, flow exceedance statistics, modelled air temperature, site variables (sewage effluent exposure, habitat quality, upstream land cover, altitude, slope, distance from source, channel width and depth, substrate). The page: "Its time stamps correspond to the dates of macroinvertebrate sampling." File and column names are in the supporting-documents zip (not read).
- Use case: the Environment Agency or a water company estimates the invertebrate status (a biotic index such as WHPT ASPT, or a sensitive taxon's abundance) of a reach from its chemistry, flow and catchment, to rank pressures and target pollution control; fit approximate (the target is to be chosen). Collection: samples over time, dated by the sampling date; sites recur over years; chemistry and flow matched to the sampling date. Type `Panel Data` (sites revisited at dated occasions).
- Split: walk [PAN.when] fill in sites and occasions without biology (or new reaches) → Fill-in step → [FILL.scattered] whole sites → [FILL.key] the site id → leaf [L-FILL.whole] (Grouped · `RetrospectiveFillIn`, whole sites); open: whether the use case is a site's later years ([PAN.when] after → Temporal on the sampling date).
- Siblings and duplicates: none (grep macroinvertebrate, UKCEH, EIDC: only this record and `epa_nrsa_2018_2019_benthic_macroinvertebrates`, a separate US survey). External collections: none found. Related EIDC datasets: English river fish abundance 1975-2017 (same collection).
- Better data: found as better data for `wq_slovenian_river_bioindicators`.
- Papers and pages: the EIDC catalogue page and its supporting documents; ChemPop papers that used it not checked.
- Metric: none found (EIDC page; no paper read), so the fallback (`rmse`, on a log scale for abundances).
- Risks for /add-dataset: the target must be chosen (one index or taxon; the abundances are naturally multi-target, cf. `concrete_slump_test`): a biotic index computed from the taxa list leaks if taxa are features (LEAK-10); long-format chemistry and abundances to pivot and join by site and date; how many samples have the full chemistry match is unknown; old samples (1960s-80s) may differ in method. Data fetched by direct download (zip) after accepting the OGL terms, no form seen.
- Priority: gap 0 (environmental science well covered), use case + (pressure ranking), source + (UKCEH, DOI, OGL), shape + (1,519 sites, five decades), risk - (target to be chosen, joins).
