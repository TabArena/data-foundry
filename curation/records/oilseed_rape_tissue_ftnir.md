---
unique_name: oilseed_rape_tissue_ftnir
name: Rapeseed ground organs, nitrogen and carbon by FT-NIR (Recherche Data Gouv)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Features: Read Later'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2024'
collection_period: 2014-2017
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.57745/6VYUQN
- https://doi.org/10.1016/j.dib.2024.111163
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 2,427 ground tissue samples (roots, leaves, stems, flowers, pods) of 62 winter oilseed rape genotypes over three seasons (2014-2017), field and tunnel, N and water regimes, each with an FT-NIR absorbance spectrum (12489.6-3594.9 cm-1, 1,154 points) and N and C content by Dumas combustion; an INRAE deposit with a Data in Brief paper, design factors as columns.
- Source: Rolland, Leprince, Guichard, Le Cahérec, Laperche and Nesi (IGEPP, INRAE), "Dataset of near-infrared spectroscopy measurements of rapeseed ground organs to predict nitrogen and carbon content", Recherche Data Gouv doi 10.57745/6VYUQN (deposited 2024-05-06, published 2024-11-15, Etalab 2.0); paper: "A comprehensive dataset of near infrared spectroscopy measurements to predict nitrogen and carbon contents in a wide range of tissues from Brassica napus plants grown under contrasted environments", Data in Brief 57:111163, 2024 (PMC11663971). As published (README, Metadata.csv and the header previewed): `Full_dataset.csv` (`;`-separated, decimal comma): `Sample_ID`, `Accession`, `Growth season`, `Growth condition`, `N regime`, `W regime`, `Tissue`, `BBCH dev. stage`, `N content (%DM)`, `N_model_set-type` (Cal, Val, Outliers), `C content (%DM)`, `C_model_set-type`, `Spectra_acquisition_year` ("All NIRS spectra were acquired in 2017"), `Cup_type`, then 1,154 absorbances; `WOSR_Accession_list.csv` (registration year, type).
- Use case: a plant-science or breeding laboratory measures the N and C content of large numbers of tissue samples by NIR instead of combustion analysis, to study nitrogen use efficiency; the paper offers the data "to test new calculation algorithms" and for training; no outside actor; fit approximate. Collection: samples from three crop seasons, the season per row, all spectra read in 2017 (features read later than the sample); the reference by Dumas on the same ground sample; genotypes recur across seasons, regimes and tissues, and sample IDs carry replicate suffixes (`_Res_1`, `_Res_2`); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the item) likely, because [EXP.meets] new samples of the kinds the data holds, and [EXP.repeated] replicates of one plant sample share an ID stem; open: what `_Res_1`/`_Res_2` are (replicate scans, cups or plants), and whether the use case meets a new genotype ([L-EXP.kind] on `Accession`, 62 groups) or a new season (Order and windows step, only three seasons).
- Siblings and duplicates: other NIR records `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition`, `tecator` (`No`); `grapevine_leaf_traits_nir_wvapol` (another plant-trait NIR set, INRAE); RamanBench records (PR 134) are Raman. No duplicate (grep for 6VYUQN, rapeseed, oilseed). External collections: nirs4all catalogue (arXiv 2611.31245, entry `recherche_data_gouv_oilseed_rape_tissue_ftnir_6vyuqn`).
- Better data: none found (quick look: Recherche Data Gouv and the paper's related work; no larger open plant-tissue N/C NIR set seen).
- Papers and pages: Rolland et al. 2024 (PMC11663971; per its abstract, PLSR with R2, RMSE and RPD, an RPD of 2.12 for one model); the trial papers Corlouer et al. 2024 and Bianchetti et al. 2024 for the design.
- Metric: the paper reports R2, RMSE of prediction and RPD side by side, no one ranked criterion: the fallback `rmse` per target (MET-5, MET-8); inputs none.
- Risks for /add-dataset: the authors' `*_model_set-type` columns are a split, not features, and mark outliers (keep them, CLEAN); replicate rows grouped (LEAK-17, SPLIT-23); the design columns (tissue, stage, regimes) are known when a sample is taken and may stay as features; decimal commas; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0 (the paper names no outside actor), source + (deposit, README, data paper), shape + (2,427 samples, design factors, genotype groups), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Rapeseed ground organs, nitrogen and carbon by FT-NIR (Recherche Data Gouv): targets: N %DM, C %DM (regression), tissue (class); count to confirm (catalogue says 2,427) x 1154 bands; access: open (Etalab Open Licence 2.0; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Elemental-analyser references; accessions and N/water regimes: group by accession.
