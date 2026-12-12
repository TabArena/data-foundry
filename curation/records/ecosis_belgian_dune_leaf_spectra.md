---
unique_name: ecosis_belgian_dune_leaf_spectra
name: Leaf spectra of 2,399 plants of 4 species from Belgian dune grasslands (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2021'
collection_period: 2018-2019
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.ecosis.org/dataset/leaf-spectra-of-4-plant-species-from-belgian-dune-grasslands---rosa-rugosa-from-the-northern-japan
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 2,399 individual plants of four dune-grassland species in 75 plots (Belgium 2018, Japan 2019), one averaged leaf spectrum each and lab LMA, LDMC and EWT on the same leaf; the largest single-campaign trait set of this batch, with a plot structure for a grouped split.
- Source: Helsen, Bassi, Feilhauer, Kattenborn, Matsushima, Van Cleemput, Somers and Honnay, EcoSIS package 2021 (ODbL), paper "Evaluating different methods for retrieving intraspecific leaf trait variation from hyperspectral leaf reflectance", Ecological Indicators 130:108111, 2021 (open access, read). As published: one CSV, 2,399 rows x 2,051 bands (400-2450 nm, SVC HR-1024 with plant probe; "each signature = average of 2 replicate measurements on the same leaf") plus LMA (mg/cm2), LDMC, EWT, species (4), plot code (75), country, coordinates. The paper: "For each plot x species combination we measured both traits for 15 individuals"; leaf area by flatbed scanner, fresh weight on a precision balance, dry weight "after minimum 48 h oven-drying at 70 C", EWT computed from them; lab-measured, not predicted.
- Use case: an ecologist estimates intraspecific trait variation from leaf spectra instead of weighing and drying; the paper: "spectroscopy has recently proven to be a powerful tool to collect such functional trait information across large scales" and EWT and LMA "are moreover important to monitor 'fuel moisture content' ... related to fire risk assessment"; fit direct. Collection: Belgium June 2018, Japan summer 2019, no date column; type Survey (vegetation plots chosen to represent the coast's grasslands).
- Split: leaf [L-FILL.whole] (Grouped · `RetrospectiveFillIn`, the plot) because [SUR.meets] individuals of plots not sampled, inside the coast the survey covered, [FILL.later] no, [FILL.scattered] whole plots, [FILL.key] the plot code; open: whether the Japanese plots (the native range) are another place ([SUR.meets] outside, Place step), and one model per species (the paper's best) or pooled.
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); EcoSIS also holds "Leaf spectra of 36 species growing in Rosa rugosa invaded coastal grassland communities in Belgium" (same group, empty licence field, no record). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245; pooled into Ji et al. 2024 (Helsen et al. 2020a,b).
- Better data: Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra; `ecosis_cabo_2018_2019_leaf_spectra` (existing record, 7,821 spectra with LMA, LDMC, EWT). Neither has this intraspecific design.
- Papers and pages: Helsen et al. 2021 (validation on an N/2 hold-out; PRESS-tuned PLSR per species, PROSPECT-D inversion, Serbin et al. 2019's multibiome LMA model).
- Metric: the paper reports R2, VEcv, RMSE and NRMSE per species and trait, side by side, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: one target per definition: LMA, LDMC and EWT are linked (EWT = LMA x (1/LDMC - 1)), so the other two are never features for it (SEL-5); duplicated columns (`LMA` and `Leaf mass per area`, `LDMC` and `Leaf dry matter content`, two genus/species pairs) to drop; species as a feature or a group; a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case + (the paper names the use), source + (paper and EcoSIS), shape + (2,399 plants, 75 plots), risk - (better data: Ji et al. pools it).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Leaf spectra of 2,399 plants of 4 species from Belgian dune grasslands (EcoSIS): targets: LMA, LDMC, EWT (regression), species (class); 2,399 spectra x 2151 bands; access: open (EcoSIS ODbL); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: 50 plots: group by plot.
