---
unique_name: ecosis_purdue_leaf_traits
name: Purdue leaf spectral and functional trait data (EcoSIS, v2)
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
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2025'
collection_period: 2018-2019
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.ecosis.org/dataset/purdue-leaf-spectral-and-functional-trait-data-used-in-plsr-modeling-v2
- https://doi.org/10.21232/bCRYo6R2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 987 leaf spectra of black walnut and red oak seedlings from four greenhouse stress experiments (2018-2019), each row with one measured trait group (CO2 assimilation 449, SLA and water 340, N, sugars and gallic acid 196-198); measured references, but few units per trait and repeated plants.
- Source: Park, Cotrozzi, Williams, Ginzel, Mickelbart, Jacobs and Couture (Purdue), EcoSIS "Purdue Leaf Spectral and Functional Trait Data used in PLSR modeling v2", 2025 (doi 10.21232/bCRYo6R2, "Other (Open)"); v1 of 2025-05-07 says "DO NOT USE. This dataset has been superseded by ... v2. The data resources in both versions are identical" (v2 adds R scripts and the 100 wavelength ranges). Paper: Park et al. 2025, Methods in Ecology and Evolution, "Spectral wavelength range influences the performance of chemometric models estimating various foliar functional traits" (not read). As published (EcoSIS API): one CSV, 987 rows x 2,151 bands (350-2500 nm, HR-1024i, resampled to 1 nm), experiment ID (4), date (15), site (2), species (2), plant ID, treatment columns (fungal infection, soil, drought, N deficit, salt), `Foliar_Trait_Code` (1-3) and the six traits, `noData` where not measured. The description names them as measured "foliar physiological, anatomical, and chemical traits" with "corresponding hyperspectral reflectance"; the title's "used in PLSR modeling" means references, not predictions.
- Use case: the source's is methodological (which wavelength range a chemometric model needs); monitoring seedling stress in a nursery from a scan is ours; fit approximate. Collection: dated measurements of the same plants in designed experiments; type Experimental Results; open whether rule 1 of SPLIT-34 (Panel Data) holds (plant IDs repeat across dates, but `p1` recurs across treatments, so the plant key is plant ID with treatment).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the plant) because [EXP.meets] a new seedling and [EXP.repeated] plants are measured on several dates; open: the plant key, and the authors' calibration/validation script (`Data_Splitting_Cal_Val_PLSR.R`, SPLIT-19).
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); the v1 package is the same data (one record, PROV-6, v2 linked). External collections: the nirs4all catalogue behind arXiv 2611.31245.
- Better data: none found for assimilation, sugars or gallic acid in seedlings (EcoSIS leaf-trait packages; Ji et al. 2024 pools LMA, water and pigments only; GSTI holds Vcmax, not net assimilation).
- Papers and pages: Park et al. 2025; CAFS project reports (University of Maine) on the same work.
- Metric: none deliberate: the papers report R2, RMSE and %RMSE or NRMSE side by side for PLSR, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: per-trait units 196-449 and treatment effects (the treatments are design columns: keep as features only if known at scan time, LEAK-10); `noData` strings (CLEAN); SLA and leaf water share rows; a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case 0 (methodological source), source + (EcoSIS DOI, paper, scripts), shape 0 (at most 449 rows per trait), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Purdue leaf spectral and functional trait data (EcoSIS, v2): targets: net CO2 assimilation, SLA, leaf water, N, sugars, gallic acid (measured; 'used in PLSR modeling'), stress treatments; 987 spectra x 2151 bands; access: open (EcoSIS 'Other (Open)'; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Traits are measured references for PLSR, not predictions (check per column); several experiments (fungal, drought, N, salt).
