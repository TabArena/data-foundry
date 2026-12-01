---
unique_name: manure_raw_nir_e1ji8u
name: Raw cattle, poultry and pig manure, chemistry and NIR (INRAE, Data in Brief 2021)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Lost'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2021'
collection_period: Mar 2018 - May 2019
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.15454/E1JI8U
- https://www.sciencedirect.com/science/article/pii/S2352340921007563
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 490 raw solid manure samples (cattle 276, poultry 171, pig 18, compost and other 25) from two campaigns in 2018-2019, an NIR absorbance spectrum (802-2502 nm) from one spiral-sampling analyser, and nine nutrients by AFNOR standards, with the sampling point's coordinates; a documented fertilising-value task, small but the larger of the two INRAE manure sets.
- Source: Morvan, Gogé, Fouad, Oboyet and Carel (INRAE, Institut Agro Rennes, Laboratoire Capinov), "A dataset of the chemical composition and near-infrared spectroscopy measurements of raw cattle, poultry and pig manure", Recherche Data Gouv doi 10.15454/E1JI8U (2021-06-17, Etalab 2.0); data paper in Data in Brief, December 2021. As published (chemistry previewed): `chemical_analysis.tab` (490 rows: `Idsample`, `LATWGS84`, `LONGWGS84`, `Manuretype`, `DM`, `OM`, `AN`, `TotalN`, `P2O5`, `K2O`, `CaO`, `MgO`) and `spectra.tab` (`Idsample`, then absorbance 802-2502 nm). The page: "collected in 2 campaigns conducted in 2018 and 2019 ... designed to capture the large diversity of animal species ... type of farming and storage modes"; "Samples were scanned using a Q-interline AgriQuant B8 equipped with a patented spiral sampler".
- Use case: a laboratory or farm advisor estimates the fertilising value of a manure lot by NIR for the fertilisation plan; the page names agronomists "in search of references on the fertilizing value"; actor approximate. Collection: samples over two campaigns (March 2018 to May 2019) with no date or campaign column (the order of `Idsample` may follow the campaigns, unchecked); the references on the same sample; type `Experimental Results` (a designed sampling of specimens measured by one laboratory).
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new manure sample, [EXP.repeated] one row per sample; open: whether several samples come from one farm (repeated coordinates: then [L-EXP.item] grouped by the sampling point, LEAK-17), and whether `Idsample` rebuilds the campaigns.
- Siblings and duplicates: `manure_fresh_dried_nir_jigo8r` (same group, 332 fresh and dried samples, 2020; sample overlap not checked, the instruments and campaigns differ); `madagascar_organic_resources_visnir`; other NIR records `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition`; RamanBench records (PR 134) are Raman. No duplicate (grep for E1JI8U, manure). External collections: nirs4all catalogue (arXiv 2611.31245, entry `recherche_data_gouv_raw_manure_nir_e1ji8u`).
- Better data: none found (quick look: Recherche Data Gouv for manure NIR, the data papers' citations); this record is found as better data for `manure_fresh_dried_nir_jigo8r`.
- Papers and pages: the Data in Brief data paper (indexed summary: a calibration database representative of raw solid animal manure).
- Metric: none read on the pages (the data paper's statistics not read): the fallback `rmse` per nutrient (MET-8); inputs none.
- Risks for /add-dataset: latitude and longitude are features or a group key (farms, LEAK-17), not both; manure type is known at sampling and may stay a feature; nine targets (one per definition or a choice); two files to join by `Idsample`; 490 rows; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0 (actor approximate), source + (deposit with methods, dates and a data paper), shape 0 (490 rows), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Raw cattle, poultry and pig manure, chemistry and NIR (INRAE, Data in Brief 2021): targets: DM, OM, ammonium N, total N, P2O5 and more (regression), manure type (class); 490 samples x 1003 bands; access: open (Etalab Open Licence 2.0; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Sibling of manure_fresh_dried_nir_jigo8r.
