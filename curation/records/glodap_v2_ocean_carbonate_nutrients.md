---
unique_name: glodap_v2_ocean_carbonate_nutrients
name: 'GLODAPv2.2023 bottle data: ocean alkalinity, DIC and nutrients from hydrography'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Entities: Recur'
original_source: Other
year: '2023'
collection_period: 1972-2021
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://glodap.info/
- https://www.ncei.noaa.gov/data/oceans/ncei/ocads/data/0283442/
- https://doi.org/10.5194/essd-16-2047-2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 3: about 1.4 million quality-controlled bottle samples from 1,108 cruises (1972-2021), the training data of the published estimators (CANYON-B, ESPER) that give alkalinity, DIC and nutrients from temperature, salinity, oxygen, position and date for floats and cruises that do not measure them; unlike `calcofi_bottle_temperature_salinity` (`No`, depth as the only feature, a statistics illustration) the task has a named use. `Yes` holds for one target (TA or DIC); the multi-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent. A newer version (GLODAPv3) exists.
- Source: GLODAP, Lauvset et al., "The annual update GLODAPv2.2023: the global interior ocean biogeochemical data product", Earth System Science Data 16, 2047-2072 (2024, https://doi.org/10.5194/essd-16-2047-2024); files at NOAA NCEI OCADS accession 0283442 (GLODAPv2.2023_Merged_Master_File.csv, 853 MB, and per-ocean files, CSV and MAT, with cruise expocodes and DOIs). As published: "more than 1.4 million water samples" from 1,108 cruises, 1972-2021; per sample cruise, station, cast, date, position, pressure and depth, temperature, salinity, oxygen, nutrients, TA, DIC, pH, CFCs, each with a WOCE flag; cross-cruise adjustments applied in the merged product; missing as -9999. Terms: the site's content is CC BY 4.0; the product asks to be cited.
- Multi-target set: TA, DIC, nitrate, phosphate, silicate (pH secondary). The joint distribution matters: TA and DIC together fix the carbonate system (pH and pCO2 are computed from the pair), and nutrients follow Redfield ratios; CANYON-B fits one network per variable and its CONTENT step makes the carbonate outputs consistent, so per-target prediction is the field's practice with a joint check after.
- Use case: an oceanographer or a BGC-Argo data centre estimates carbonate variables and nutrients for profiles that measure only temperature, salinity and oxygen (Bittig et al. 2018, Frontiers in Marine Science 5:328, CANYON-B: "transfer functions between components of the ocean observing system (GO-SHIP repeat hydrography, BGC-Argo, underway observations)"; also used in argopy); fit direct. Collection: ship-based cruises over 50 years, each sample dated; stations and repeat sections recur; values adjusted per cruise in later product versions (`Target: Revised Later`); type `Survey` (hydrographic cruises; the merged product is the surveys' data release, SPLIT-34 rule 4; an annually updated compilation could also be read as a catalogue, for the curator).
- Split: walk [SUR.meets] the profiles of later cruises and floats → [ORDER.order] the cruise date records the order → [ORDER.windows] 50 years hold many windows → leaf [L-ORDER.windows] (Temporal · windows on the time key); open: grouping by cruise inside each window (samples of one cast share a profile), and whether the use case is filling in unsampled ocean at the same time (CANYON-B validated on held-out cruises and later GO-SHIP cruises, i.e. both).
- Siblings and duplicates: `calcofi_bottle_temperature_salinity` (`No`, SEL-3; a regional bottle database with depth only); no other record (grep GLODAP, alkalinity, CANYON, ESPER: only unrelated hits). External collections: none found.
- Better data: GLODAPv3, released 8 July 2026 (NCEI doi:10.25921/m6tp-mj50; ESSD preprint essd-2026-496): 1,181 cruises, 1972-2023, about 1.5 million samples, about 648,000 with carbon chemistry; a newer release of the same source (PROV-6), so a version, not a new record; the curator decides which one enters (the record's name says v2).
- Papers and pages: Lauvset et al. 2024; Bittig et al. 2018 (CANYON-B, https://doi.org/10.3389/fmars.2018.00328); Carter et al. 2021 (ESPER, Limnology and Oceanography: Methods, not read).
- Metric: none found as one criterion: CANYON-B reports RMSE per variable on held-out bottle data (not read in full); fallback `rmse` per target (MET-5 not met).
- Risks for /add-dataset: which columns are inputs (temperature, salinity, oxygen, position, depth, date as in CANYON-B) and which leave (pH, pCO2-related, CFCs, other targets: LEAK-10 when they restate the carbonate pair); WOCE flags (keep flag 2 only); -9999; rows without the target; samples of one cast are near copies (SPLIT-9); 1.4M rows need a row budget.
- Priority: gap 0 (environmental 10), use case + (named estimators and their users), source + (ESSD paper, NCEI archive), shape + (1.4M samples, 50 years, cruises), risk - (a newer version found).
