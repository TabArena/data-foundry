---
unique_name: ecosis_cabo_2018_2019_leaf_spectra
name: CABO 2018-2019 leaf-level spectra with traits (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Multi-target
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2022'
collection_period: 2018-2020
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/cabo-2018-2019-leaf-level-spectra-v2
- https://doi.org/10.5281/zenodo.10735410
- https://doi.org/10.21232/58kApoRy
- https://doi.org/10.1111/nph.18713
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 1,971 bulk leaf samples of 106 species from 47 sites and 11 projects of the Canadian Airborne Biodiversity Observatory (2018-2019), each with reflectance, transmittance and absorptance spectra and lab-measured traits (N and C mass on nearly all, LMA, LDMC, EWT, fibre, pigments, elements on subsets); the largest single open leaf-trait spectroscopy set of this batch.
- Source: Kothari, Beauchamp-Rioux, Blanchard, Crofts, Girard, Guilbeault-Mayers, Hacker, Pardo, Schweiger, Demers-Thibeault, Bruneau, Coops, Kalacska, Vellend and Laliberté, "CABO 2018-2019 Leaf-Level Spectra v2", EcoSIS (2022; uploaded 2023-04-04, CC BY), doi 10.21232/58kApoRy, superseding v1 (10.21232/44vxHorW: EWT now on field fresh mass, geolocations, taxonomy); papers: Kothari et al., "Predicting leaf traits across functional groups using reflectance spectroscopy", New Phytologist (2023), doi 10.1111/nph.18713 (models on Borealis 10.5683/SP3/NYABAG), and Kothari and Schweiger, "Plant spectra as integrative measures of phenotypes", Journal of Ecology (2022), doi 10.1111/1365-2745.13972 (neither read). The DOI 10.5281/zenodo.10735410 in the record is from the catalogue note, not opened. As published (metadata of the export streamed, spectra discarded): 7,821 rows x 2,001 bands (400-2400 nm) and 59 metadata columns; 1,971 `sample_id`s with 4 rows each (1,908) or 3 (63), one per measured quantity, so rows are spectra types of one sample, not repeat scans; 1,738 `plantid`s (89 plants with 2 samples, up to 22 for the `2019-Phragmites-temporal` project); `Measurement Date` 2018 (2,661 rows), 2019 (5,080), 2020 (80); traits on rows: `Nmass`, `Cmass` 7,791, LMA 7,712, LDMC and EWT about 7,660, fibre fractions about 7,700, pigments 7,703, elements about 2,650; area-based versions on about 3,800.
- Measured, not predicted: the same lab traits as the herbarium packages, where PLS on the fresh reflectance gives 5-fold CV R2 0.88 for LMA and 0.33 for N (`ecosis_cabo_herbarium_leaf_spectra`, whose 544 samples are in this set).
- Use case: an ecologist or the CABO airborne programme estimates leaf traits of sampled plants from spectra across functional groups, to calibrate trait maps; the papers' aim ("Predicting leaf traits across functional groups"), actor generic, fit approximate; collection: field sampling over two seasons with a date per sample (`Samples: Over Time`, `Time: Dated`), plants and sites recur (`Entities: Recur`); type `Survey`.
- Split: leaf [L-FILL.unit] (Grouped · `RetrospectiveFillIn`, the plant) because traits are filled in for plants like those sampled [SUR.meets: inside; FILL.scattered] and plants carry several samples [FILL.units]; open: the source's own question is transfer across functional groups and sites, which reads as [SUR.meets] outside → [L-PLACE.groups] (site or project); the Phragmites temporal series inside it.
- Siblings and duplicates: `ecosis_cabo_herbarium_leaf_spectra` (this batch; its fresh package is 544 of these samples plus 65 Dessain samples: measured by id); other `ecosis_*` records of this run (other campaigns); no record of the v1 package; draft PR 134 holds Raman records only. No duplicate on main (grep cabo, 58kApoRy, 44vxHorW).
- Better data: none larger as a single source; GreenHyperSpectra (https://huggingface.co/datasets/Avatarr05/GreenHyperSpectra , about 7,300 labelled spectra compiled from EcoSIS and others, CC BY-NC 4.0) is a re-compilation that likely contains this set, not better data for it.
- Papers and pages: Kothari et al. 2023 (New Phytologist), Kothari and Schweiger 2022 (Journal of Ecology), Kothari et al. 2023 (MEE, pressed leaves).
- Metric: the papers report R2, RMSE and %RMSE per trait (not read; the field's habit), one of several; so the fallback `rmse` on the chosen trait (MET-1, MET-5); inputs none.
- Risks for /add-dataset: pivot or choose the measured quantity (reflectance alone, or reflectance and transmittance as two spectra of one row; absorptance is 1 - R - T, LEAK-1 when all three ship); multi-target, choose one trait per task (USE-5); `*_area` traits are mass traits times LMA; the herbarium fresh package duplicates 544 samples (PROV-4); `project`, `site` and `stage` columns to read as possible proxies (LEAK-1).
- Priority: gap 0, use case 0 (approximate), source + (papers, EcoSIS v2 with DOI), shape + (1,971 samples, 106 species, 47 sites, three spectra types), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- CABO 2018-2019 leaf-level spectra with traits (EcoSIS): targets: LMA, LDMC, EWT, Cmass, Nmass, fibre fractions, pigments, elements (regression), species (class); 7,821 spectra (reflectance/transmittance/absorptance) x 2151 bands; access: open (EcoSIS CC BY 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Largest open leaf-trait set here; may share samples with the CABO herbarium project (check sample_id).
