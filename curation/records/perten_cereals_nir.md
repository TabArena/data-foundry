---
unique_name: perten_cereals_nir
name: Wheat, corn and barley, protein and moisture on Perten NIR instruments (Zenodo, sensAIfood)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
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
collection_period: 2002-2017
problem_type: Regression
source_links:
- https://zenodo.org/records/15838136
- https://zenodo.org/api/records/15838136/files/sensAIfood_Perten.zip/content
- https://doi.org/10.5281/zenodo.15838136
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 450 whole-grain samples (150 each of wheat, corn and barley) on Perten diode-array instruments (950-1495 nm in 5 nm steps, 110 bands) with Kjeldahl protein and oven moisture, over 2002-2017 and several countries; a real grain-intake task, but three small tables, and the same sensAIfood series holds far larger sets of the task (CRA-W: 5,046 wheat protein spectra, 1992-2018).
- Source: sensAIfood (COST action), "1) sensAIfood cereal NIR data (wheat, corn, barley) and reference protein and moisture (Perten set)", Zenodo 10.5281/zenodo.15838136, 2025-07-08, CC BY 4.0, data shared by Perten (PerkinElmer) applications. As published (zip previewed): `Barley_`, `Corn_` and `Wheat_sensAIfood_Perten.csv`, 150 rows each: `ID`, `Spectrometer` (DA7200 mostly; DA72xx, DA7440, DA7250, DA7300), `Cereal`, `Variety` (wheat: Durum, Wheat, Canadian Hard R; others Unknown), `Country` (wheat: Spain 57, UK 36, Canada 29, ...; corn: US 53, 51 coded 0), `Year` (wheat 2002-2014, barley 2004-2016, corn 2006-2017; 0 = missing, 48 barley rows), `Moisture`, `Protein`, then the spectrum; metadata xlsx per cereal: Kjeldahl protein (N x 6.25, dry basis), oven moisture, 100 scans per spectrum, "No duplicated in provided data", and "The name of the country might correspond to the country where the grain was grown or where the spectral data was acquired".
- Use case: a grain elevator or mill measures protein and moisture of each delivered load with an NIR analyser to grade and price it; the deposit names no actor; fit approximate. Collection: one spectrum per sample, a harvest or measurement year per row; references by lab methods on the same sample (with the features); type `Experimental Results` (a manufacturer's application-lab collection of specimens).
- Split: [EXP.meets] later samples, harvest after harvest → Order and windows step on `Year` (the harvest-year study of the CRA-W set below finds a spectrum's nearest neighbour in the same harvest year 67% of the time, against 6% by chance); open: whether 150 rows per cereal over 5-6 years hold three windows ([L-ORDER.windows]); if not, the Forced step ([L-FORCED.periods]); a new instrument or country leads to the Place step ([L-PLACE.groups]).
- Siblings and duplicates: no record of any sensAIfood set (grep for sensAIfood, 15838136, 16108496, 16759587, 15838272, CRA-W, Grainit); other NIR records `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition`, `tecator` (`No`); RamanBench records (PR 134) are Raman. External collections: nirs4all catalogue (arXiv 2611.31245, entry `perten_cereals_nir`).
- Better data: https://doi.org/10.5281/zenodo.16108496 (sensAIfood set 3, CRA-W Belgium, CC BY 4.0, 2025-07-18: wheat protein 5,046 spectra on a FOSS NIRSystem 5000, 1100-2500 nm, harvests 1992-2018 per the study in Zenodo 24101518; barley protein 2,096, maize protein 549, moisture sets up to 3,305 wheat spectra; against this record's 150 per cereal over 2002-2017): the same target and features of the same kind, from another contributor (its own record, PROV-4). Also smaller sets of the series: Grainit (https://doi.org/10.5281/zenodo.15838272, 683 samples) and University of Cordoba (https://doi.org/10.5281/zenodo.16759587, 489 samples).
- Papers and pages: the Zenodo deposit and its metadata; no data paper; the harvest-year-blocked validation study on the CRA-W set (Zenodo 24101518, Food Analytical Methods, 2026) uses RMSE with year-blocked splits.
- Metric: none defined by the deposit: the fallback `rmse` per target (MET-8); inputs none.
- Risks for /add-dataset: three cereals of 150 rows each (one task per cereal, or one table with `Cereal` as a feature); `Year` and `Country` coded 0 when missing (CLEAN sentinels); instruments differ (a place key); moisture on a dry basis; better data found (above); `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0 (no actor named), source + (the deposit documents instruments, reference methods and units), shape 0 (150 rows per cereal), risk - (better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Wheat, corn and barley, protein and moisture on Perten NIR instruments (Zenodo, sensAIfood): targets: protein, moisture; regression; 450 samples x 141 bands; access: open (CC BY 4.0 on Zenodo 15838136; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Several instruments, years and countries: a natural instrument/year grouping.
