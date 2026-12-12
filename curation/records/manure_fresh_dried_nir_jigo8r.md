---
unique_name: manure_fresh_dried_nir_jigo8r
name: Poultry and cattle manure, fresh and dried, chemistry and NIR (INRAE, Data in Brief 2020)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2020'
collection_period: Unknown
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.15454/JIGO8R
- https://www.sciencedirect.com/science/article/pii/S2352340920315274
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 332 poultry and cattle manure samples from farms in mainland France and Reunion Island, NIR spectra of each sample fresh and dried (1100-2498 nm, standardised across three laboratories' spectrometers by PDS) with seven lab-measured nutrients; a real fertilising-value task, but small, with spectra transferred to one instrument, and the same group's later set (`manure_raw_nir_e1ji8u`, 490 samples) holds the task with more samples.
- Source: Gogé, Thuriès, Fouad, Damay, Davrieux, Moussard, Le Roux, Trupin-Maudemain, Valé and Morvan (INRAE, CIRAD, Institut Agro, LDAR, ARVALIS, AUREA), "Dataset of chemical and Near-Infrared spectroscopy measurements of fresh and dried poultry and cattle manure", Recherche Data Gouv doi 10.15454/JIGO8R (deposited 2020-08-31, published 2020-12-11; CC0 with additional terms on the page); data paper in Data in Brief 34:106647, 2021. As published (chemistry previewed): `chemical_analysis.tab` (332 rows: `samplename`, `DM`, `NH4`, `N`, `CaO`, `K2O`, `MgO`, `P2O5` with gaps, `typemanure`, `spectrometer` (NIRFlex LDAR 156, XDS FOSS ARVALIS 96, XDS FOSS CIRAD 80), `township`, `country`), `spectra_FH_Abs_STD_1100_2498nm_STD.tab` (fresh homogenised) and `spectra_DG_Abs_STD_1100_2498nm_STD.tab` (dried ground), and the standard-cell spectra the PDS transfer used.
- Use case: a farm advisor or laboratory estimates the nutrient content of a manure lot by NIR to set the fertilisation plan, instead of waiting for wet chemistry; the data paper frames the fertilising value; actor not named; fit approximate. Collection: one sample per row, two spectra per sample (fresh and dried, two feature sets), the references on the same sample; when the samples were taken is not on the page; type `Experimental Results`.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new manure sample, [EXP.repeated] one row per sample once one spectrum type is chosen; open: whether the use case meets another laboratory (the Place step, [L-PLACE.groups] on `spectrometer`, three groups) or a farm seen before (`township`).
- Siblings and duplicates: `manure_raw_nir_e1ji8u` (same last author, raw manure, 2018-2019, another instrument and sample set: not a duplicate by the pages; sample overlap not checked), `madagascar_organic_resources_visnir` (CIRAD co-author Thuriès, Madagascar); other NIR records `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition`; RamanBench records (PR 134) are Raman. No duplicate (grep for JIGO8R, manure). External collections: nirs4all catalogue (arXiv 2611.31245, entry `recherche_data_gouv_fresh_dried_manure_nir_jigo8r`).
- Better data: https://doi.org/10.15454/E1JI8U (Morvan et al., INRAE, 2021: 490 raw solid manure samples of cattle, poultry and pigs from 2018-2019, the same nutrients by AFNOR methods, one instrument, against 332 here): the same target and spectra of the same kind; its record is `manure_raw_nir_e1ji8u`.
- Papers and pages: the Data in Brief paper (abstract only).
- Metric: the data paper's calibration statistics (R2, RMSE, RPD side by side, per its abstract; not read in full): the fallback `rmse` per nutrient (MET-5, MET-8); inputs none.
- Risks for /add-dataset: spectra standardised by PDS to one instrument (a transform the source fitted on standard cells, not on the samples; still `processed`, spectra.md); fresh or dried spectra (two tasks or a choice); missing nutrient values for some rows; 332 rows; better data found (above); `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0 (actor not named), source + (deposit and data paper), shape 0 (332 rows), risk - (better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Poultry and cattle manure, fresh and dried, chemistry and NIR (INRAE, Data in Brief 2020): targets: DM, NH4, N, CaO, K2O and more (regression), manure type (class); 332 samples x 1400 bands; access: open (CC0 with terms on the INRAE dataverse page; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Sibling of manure_raw_nir_e1ji8u from the same group; check whether samples overlap.
