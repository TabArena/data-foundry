---
unique_name: ecosis_ngee_tropics_panama_leaf_spectra
name: NGEE Tropics leaf spectra measured in Panama, 2016 ENSO campaign and February 2017 (EcoSIS)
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
original_source: Website
year: '2019'
collection_period: Feb 2016 - Feb 2017
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ecosis.org/dataset/ngee-tropics-leaf-spectral-reflectance-measured-in-panama-collected-february-to-april-2016
- https://data.ecosis.org/dataset/ngee-tropics-february-2017-leaf-spectral-reflectance-measured-in-panama-at-the-pa-slz-canopy-crane
- https://doi.org/10.15486/ngt/1478523
- https://doi.org/10.15486/ngt/1475180
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: about 1,100 tropical canopy leaves from two NGEE Tropics campaigns in Panama (26 species, 2016 ENSO months and a February 2017 leaf-age study) with lab LMA, water, C and N, and fitted Vcmax and Jmax on a few dozen leaves; a well documented source, but small per trait and pooled into two larger compilations.
- Source: Serbin, Ely, Rogers, Wu and others (Brookhaven National Laboratory, NGEE Tropics), EcoSIS packages 2019 (2016 campaign; NGEE Tropics archive doi 10.15486/ngt/1478523) and 2021 (Feb 2017; doi 10.15486/ngt/1475180), ODC-By; related archive files for LMA, CHN, leaf water potential and A-Ci gas exchange joined by sample barcode. As published (EcoSIS API): 2016, 855 spectra of 854 leaves x 2,151 bands (350-2500 nm, SVC HR-1024i 709 and SE PSR+ 146), PA-SLZ crane and PA-PNM, 12 dates Feb-Apr 2016, 26 species; LMA and SLA 705, water 704, C and N 220, leaf water potential 644 (63 distinct values, a branch-level reading); 2017, 249 leaves of 6 species at PA-SLZ on 5 days, LMA 132, N and C 133, Vcmax and Rd 61, Jmax 50, leaf age class (young, mature, old).
- Use case: Wu et al. 2019 (New Phytologist, "Leaf reflectance spectroscopy captures variation in carboxylation capacity across species, canopy environment and leaf age in lowland moist tropical forests") estimate Vcmax from spectra to parameterise vegetation models; Serbin et al. 2019 (New Phytologist, multibiome LMA) uses the LMA; the actor is a modelling or field team replacing gas exchange and lab work with a scan; fit approximate. Collection: dated campaigns, traits measured on the scanned leaf; type Experimental Results (selected crane trees measured by protocol).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the tree) because [EXP.meets] a new leaf of the kinds held and [EXP.repeated] trees were sampled monthly; open: the tree key (in the 2016 sample-detail file, not in the spectra metadata), the two instruments, two sites ([EXP.meets] another site, Place step), and the two packages kept as one record.
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); `ecosis_ngee_tropics_puerto_rico_leaf_spectra` (same group, other site); `ecosis_hyspiri_leaf_canopy_traits` (same lab). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245; pooled into Ji et al. 2024 and GSTI (folder `Wu_et_al_2019`).
- Better data: for Vcmax, Global Spectra-Trait Initiative (Lamour et al. 2026, ESSD 18:245-265; https://doi.org/10.15485/2530733, CC BY 4.0): 7,513 paired leaf reflectance and gas-exchange records, 397 species, 41 sites, Vcmax25 4,865, LMA 4,553, Narea 3,576; for LMA and water, Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra.
- Papers and pages: Wu et al. 2019; Serbin et al. 2019; NGEE Tropics data archive.
- Metric: none deliberate: the papers report R2, RMSE and %RMSE or NRMSE side by side for PLSR, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: joins of the spectra with LMA, CHN and A-Ci files by barcode (PROV-13: the EcoSIS copy pre-joins); -9999 codes; two instruments (a group to test, SPLIT-30); leaf water potential is a branch reading at a time of day (no leaf trait); per-trait units 61-705; a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case + (Wu et al. name the use), source + (NGEE archive DOIs, protocols, papers), shape 0 (at most about 840 leaves per trait), risk - (better data: GSTI and Ji et al.).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- NGEE Tropics leaf spectra measured in Panama, 2016 ENSO campaign and February 2017 (EcoSIS): targets: LMA, water %, SLA, Narea (2016); Vcmax, Jmax, LMA, C, N (2017); regression; 855 + 249 spectra x 2151 bands; access: open (EcoSIS ODC-By); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Two packages from one project and site (PA-SLZ); the source links them as related. Kept as one candidate; split if the curator prefers.
