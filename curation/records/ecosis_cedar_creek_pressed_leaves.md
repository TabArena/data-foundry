---
unique_name: ecosis_cedar_creek_pressed_leaves
name: Cedar Creek pressed leaves 2018 with LMA, LDMC and EWT (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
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
year: '2022'
collection_period: '2018'
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/2018-cedar-creek-pressed-leaves
- https://doi.org/10.21232/b5uXd859
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 332 pressed-leaf samples of 28 Cedar Creek species with lab LMA, LDMC, EWT and C/N; every sample appears twice (two averaging files), and the larger CABO herbarium pressed-leaf set of the same paper has its own record.
- Source: Kothari, Erding and Cavender-Bares, EcoSIS package "2018 Cedar Creek pressed leaves", 2022 (doi 10.21232/b5uXd859, CC BY-SA); paper Kothari et al., "Reflectance spectroscopy allows rapid, accurate and non-destructive estimates of functional traits from pressed leaves", Methods in Ecology and Evolution 2023 (bioRxiv 10.1101/2021.04.21.440856). As published (EcoSIS API): 664 spectra x 2,001 bands (400-2400 nm, PSR+ 3500, jump-corrected) = 332 sample IDs x two files (`pressed_spec_MN_RWC_avg.csv`, the leaves with a fresh mass; `pressed_spec_MN_all_avg.csv`, all spectra of the sample); LMA and EWT on 303 rows, LDMC 329, C and N 327; keys plot (72), species (28), functional group (3); "collected haphazardly from Cedar Creek LTER in summer and fall 2018".
- Use case: a herbarium or field ecologist estimates traits from a scan of a pressed specimen instead of destructive measurement (the paper's title); fit approximate (these are fresh-collected leaves pressed for the study, not herbarium sheets). Collection: traits measured on the same leaves, no time dimension published; type Experimental Results.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the sample) because [EXP.meets] a new specimen and [EXP.repeated] each sample is in both files; open: which averaging file ships, and whether the use case meets new species ([L-EXP.kind], the paper's herbarium framing).
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); `ecosis_cabo_herbarium_leaf_spectra` (the same paper's Montreal CABO samples, about 610 per tissue state, more traits) is the larger set of the same task; `ecosis_cedar_creek_leaf_litter` (same lab, litter). No duplicate of rows. External collections: the nirs4all catalogue behind arXiv 2611.31245.
- Better data: `ecosis_cabo_herbarium_leaf_spectra` (existing record, about 610 pressed-leaf samples with LMA, LDMC, EWT and chemistry); Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra; it lists this package.
- Papers and pages: Kothari et al. 2023; GitHub ShanKothari/pressed-leaf-models.
- Metric: none deliberate: the papers report R2, RMSE and %RMSE or NRMSE side by side for PLSR, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: the two files repeat each sample (keep one, LEAK-19); LMA and EWT only on the RWC rows; about 330 units (`Tiny Data`, TP-5 per trait); a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case + (the paper names the use), source + (EcoSIS DOI, paper), shape 0 (332 samples), risk - (better data: the CABO pressed set and Ji et al.).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Cedar Creek pressed leaves 2018 with LMA, LDMC and EWT (EcoSIS): targets: LMA, LDMC, EWT (regression), species/functional group (class); 664 spectra x 2151 bands; access: open (EcoSIS CC BY-SA 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported.
