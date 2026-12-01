---
unique_name: tobacco_leaf_chemistry_nir
name: Tobacco leaf chemical composition, NIR (Mendeley)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2025'
collection_period: 2022-2024
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.mendeley.com/datasets/9z7dgdtggk/1
- https://doi.org/10.17632/9z7dgdtggk
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 347 tobacco leaf samples from six countries (2022-2024), a raw FT-NIR spectrum (4000-10000 cm-1, 1,557 points) with 13 chemical constituents by standard laboratory methods and the country of origin; a real raw-material QC task from a tobacco research institute, small, with no paper, and a tobacco task the curator may weigh under SEL-1.
- Source: Chen, Guo, Wang and Zhao (Zhengzhou Tobacco Research Institute), "A Near-Infrared Spectroscopy Dataset for Chemical Composition Prediction and Origin Identification of Tobacco Leaves", Mendeley Data 10.17632/9z7dgdtggk (v1 2025-11-07, v2 2025-12-08, CC BY 4.0). As published (page read, files not previewed: the public API lists none): `Raw-nir-spectra-data.xlsx` (347 samples: ID, cultivation year, country of origin, spectrum) and `13-Chemical-Components-data.xlsx` (the 13 constituents, one-to-one by ID), plus 99 pre-trained `.joblib` models. The page: samples "procured between 2022 and 2024 from six countries: the United States, Brazil, Zimbabwe, Argentina, Tanzania, and Zambia"; dried at 40 °C, ground, Antaris II FT-NIR, 64 scans; references "such as High-Performance Liquid Chromatography (HPLC)"; a 70/30 calibration/validation partition.
- Use case: a leaf buyer's or manufacturer's laboratory assays incoming leaf lots (alkaloids, sugars, nitrogen, potassium, chlorine) by NIR instead of wet chemistry, and checks the declared origin; implied by the deposit, actor not named; fit approximate. Collection: one row per sample, the cultivation year recorded per row; references measured on the ground sample (the target exists with the features); type `Experimental Results` (a closed set of specimens measured by one laboratory, its dated rows kept).
- Split: [EXP.meets] later lots, one crop year after another → Order and windows step on the cultivation year; three years likely give fewer than three test windows ([ORDER.windows] no, [ORDER.exception] answered no by the agent) → Forced step, likely [L-FORCED.periods] (whole crop years held out) once the stationary-relation test reads the three years; open: the reading, and whether the use case is a new origin instead (Place step, [L-PLACE.groups] on the six countries).
- Siblings and duplicates: other NIR records `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition`, `tecator` (`No`); RamanBench records (PR 134) are Raman. No duplicate (grep for 9z7dgdtggk, tobacco: only unrelated survey and health records). External collections: nirs4all catalogue (arXiv 2611.31245, entry `mendeley_tobacco_leaf_chemical_nir_manual`).
- Better data: none found (quick look: Mendeley and the web for open tobacco NIR sets with references; a 2026 Frontiers in Chemistry paper by Lin et al. on origin discrimination of tobacco from several countries shares an author and may use these samples, not checked).
- Papers and pages: the Mendeley page only; no data paper found.
- Metric: none stated on the page (it names the models, not the criterion): the fallback, `rmse` per constituent, or log loss for the origin (MET-5, MET-8); inputs none.
- Risks for /add-dataset: ethics (SEL-1): the task serves tobacco processing, for the curator to weigh, no rule names it; 13 targets (one definition per target, or a choice); two files to join by ID; the cultivation year and country are features or split keys, not both; 347 rows; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0 (actor not named), source + (an institute's documented deposit), shape 0 (347 rows), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Tobacco leaf chemical composition, NIR (Mendeley): targets: total alkaloids, reducing/total sugars, total N, K, Cl and others; regression; 347 samples x 1557 bands; access: open (CC BY 4.0, Mendeley 9z7dgdtggk); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Industrial QC use case; lab references.
