---
unique_name: perovskite_solar_modules_literature
name: Perovskite solar modules literature dataset (PCE, Jsc, FF)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2026'
collection_period: 2015-2025
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.5281/zenodo.19021279
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_property/dataset_perovskite_modules_pce_jsc_ff
- https://zenodo.org/records/19021279
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: 332 perovskite solar modules compiled from the literature (114 papers, 2015-2025) with three regression targets (PCE, Jsc, FF); a multi-target table where the format ships one target (precedent `nantucket_sound_sea_duck_aerial_survey_counts`), small, with repeated feature rows and an efficiency that is nearly the product of the other targets.
- Source: Long Luo, "Machine learning-guided scalable manufacturing of high-efficiency perovskite solar modules (data and code)", Zenodo 19021279, published 2026-03-14, CC BY 4.0; no article linked and the page does not say how the rows were collected. As published (`original dataset.xlsx`, previewed): 332 rows x 40 columns: Publication time, Voc, Jsc, FF, Efficiency, Area, substrate and its work function, Cs/FA/MA/Br/I/Cl fractions, bandgap, two ETL and two HTL layers with band edges, electrode, two additives, passivator, structure, preparation process, a stability block (humidity, temperature, light intensity, test time, lifetime) and DOI; module area 0.03 to 2,123 cm2, median 19 cm2. The source's own models: XGBoost regression of PCE, Jsc and FF, and Voc as three classes.
- Use case: a module developer, before fabrication, predicts the efficiency of a planned module stack and size to choose the layers and process (the source "optimizes the device parameters" by a grid search over compositions); fit approximate (published champion devices, not a production line). Collection: devices from papers; `Publication time` filled on 129 of 332 rows (2015-2025, 22 in 2024 and 26 in 2025), DOI on part of the rows (114 distinct); 150 of 332 rows share their features with another row (ScoringBench note), several rows per paper (`Entities: Recur`); type Experimental Results (a one-off compilation of published devices, not a growing database, records.md).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the device or paper) because [EXP.meets] a new device of the kinds the data contains and [EXP.repeated] yes (rows repeat features, several devices per DOI); open: whether the use case is later devices ([EXP.meets] later samples, the publication year, dated on 129 rows only), and grouping by DOI where it is missing.
- Siblings and duplicates: `perovskite_database_solar_cells` (the Perovskite Database Project, about 42,000 cells from papers up to February 2020, `TBD -> Yes`, priority 2) and `perovskite_solar_cell_database` (ChemPile cut of it, `No`, Duplicate). Not compiled from it as far as the file shows: the columns differ (band edges per layer, module area, stability block, which the Database's schema does not use this way), and 98 of the 129 dated rows are from 2020 or later, past the Database's end; the 27 dated rows up to 2019 may overlap its entries (not matched). Another source, a sibling for the efficiency task (PROV-4, PROV-7). `perovskite_trpl_plqy_kinetics` is another perovskite task (film kinetics).
- Better data: for the efficiency target, `perovskite_database_solar_cells` is far larger (cells, with module entries among them, up to 2020); for modules after 2020 none found (quick look: Zenodo, the Perovskite Database site).
- Papers and pages: only the Zenodo record and its notebooks (XGBoost.ipynb, PCE Prediction.ipynb, Robustness Verification.ipynb).
- Metric: none stated on the page; the notebooks were not opened (MET-1); so the fallback `rmse`; inputs none.
- Risks for /add-dataset: PCE = Voc x Jsc x FF / 100 (within 0.1 on 91% of rows, ScoringBench note), so PCE is nearly determined by the other targets (SEL-5 if Voc ships; with Jsc and FF only, CV R2 0.85); 150 rows with repeated features (LEAK-19, SPLIT-24); 203 rows without a publication year; the stability block is a second, sparse outcome; layers as free-text names need harmonising (`Needs extensive data wrangling`); provenance of the rows undocumented (PROV-1).
- Priority: gap - (materials and regression not thin), use case + (device optimisation stated by the source), source - (a Zenodo upload without a paper or a collection method), shape - (332 rows), risk - (multi-target, near-identity of PCE, better data for the efficiency task).

Candidate from the `multitarget_datasets` collection (folder `dataset_perovskite_modules_pce_jsc_ff`, family `multi_property`, source `zenodo:19021279`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 332 rows, 29 features, 3 targets (Efficiency (%), Jsc (mA/cm2), FF (%)); licence: CC BY 4.0.
