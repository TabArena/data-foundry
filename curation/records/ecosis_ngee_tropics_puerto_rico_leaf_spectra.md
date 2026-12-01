---
unique_name: ecosis_ngee_tropics_puerto_rico_leaf_spectra
name: NGEE Tropics GLiHT Puerto Rico campaign leaf reflectance and transmittance, 54 species (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Tiny Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2019'
collection_period: Mar 2017
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ecosis.org/dataset/ngee-tropics-gliht-puerto-rico-campaign-leaf-spectral-reflectance-and-transmittance-march-2017
- https://doi.org/10.15486/ngt/1495204
- https://doi.org/10.15486/ngt/1495202
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: about 300 leaves of 54 tropical tree species from one week of the 2017 G-LiHT campaign in Puerto Rico, reflectance (and transmittance for some) with lab LMA, water, C and N; small and pooled into a larger compilation.
- Source: Serbin, Meng, Wu and Ely (BNL, NGEE Tropics), EcoSIS package 2019 (ODC-By; NGEE Tropics archive doi 10.15486/ngt/1495204, traits doi 10.15486/ngt/1495202), separate files for spectra, LMA and water, CN, sample details and sites. As published (EcoSIS API): 580 spectra x 2,151 bands (350-2500 nm) = 357 reflectance (302 leaf IDs) + 223 transmittance; two instruments (PSR+ 3500 308, HR-1024i 272); 3-9 Mar 2017, 6 sites; on reflectance rows LMA, SLA and water 342, C, N and C:N 247; leaf age (young to senescent) and light (sunlit, shaded) classes.
- Use case: the source states none (it supports the NASA G-LiHT airborne campaign); the leaves feed Serbin et al. 2019's multibiome LMA model; an ecologist scanning a leaf instead of weighing it is ours; fit approximate. Collection: one week, traits measured on the scanned leaf; type Experimental Results.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the leaf) because [EXP.meets] a new leaf and [EXP.repeated] reflectance and transmittance of one leaf and repeat reflectance IDs; open: whether the use case meets new species ([L-EXP.kind], 54 species, few leaves each).
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); `ecosis_ngee_tropics_panama_leaf_spectra` (same group). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245 (two entries); pooled into Ji et al. 2024 (Serbin et al. 2019b).
- Better data: Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra.
- Papers and pages: Serbin et al. 2019 (New Phytologist, "From the Arctic to the tropics: multibiome prediction of leaf mass per area using leaf reflectance").
- Metric: none deliberate: the papers report R2, RMSE and %RMSE or NRMSE side by side for PLSR, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: about 300 leaves (TP-5 per trait); joins by sample ID; -9999 codes; two instruments; reflectance and transmittance one view per task; a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case 0 (no actor in the source), source + (NGEE archive DOIs, protocols), shape 0 (about 300 leaves), risk - (better data: Ji et al.).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- NGEE Tropics GLiHT Puerto Rico campaign leaf reflectance and transmittance, 54 species (EcoSIS): targets: LMA, water %, SLA, Cmass, Nmass, C:N (regression), leaf age/light (class); 580 spectra x 2151 bands; access: open (EcoSIS ODC-By); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Reflectance and transmittance of the same leaves: one package, two catalogue entries.
