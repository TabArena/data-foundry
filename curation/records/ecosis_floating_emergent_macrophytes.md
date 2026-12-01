---
unique_name: ecosis_floating_emergent_macrophytes
name: Leaf reflectance and traits of floating and emergent macrophytes (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Tiny Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2021'
collection_period: 2016-2018
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ecosis.org/dataset/leaf-reflectance-and-tratis-of-floating-and-emergent-macrophytes
- https://doi.org/10.21232/uq4HsfSY
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 325 leaves of six floating and emergent macrophyte species from three European lakes over 2016-2018, with field photophysiology (Fv/Fm, ETRmax, 324 leaves) and lab pigments, LMA and DMC (about 150); an aquatic niche the terrestrial sets lack, but small and non-commercial.
- Source: Villa, Bolpagni, Pinardi and Toth, EcoSIS package 2021 (doi 10.21232/uq4HsfSY, CC BY-NC; the clause is noted only, EV-4); paper "Leaf reflectance can surrogate foliar economics better than physiological traits across macrophyte species", Plant Methods 17, 2021 (doi 10.1186/s13007-021-00816-4, abstract read). As published (EcoSIS API): `leaf_spectra.csv` and `leaf_traits.csv` joined by ID, 325 spectra x 1,000 bands (345-2503 nm, SR-3500, not averaged), year (2016 47, 2017 133, 2018 145), lake (3), species (6); traits Fv/Fm, ETRmax, alpha, Ik, qP, qN (324), chlorophyll a and b, carotenoids and ratios (150-151), LMA (152), DMC (153).
- Use case: the abstract: remote sensing can characterise macrophyte traits "provided that reliable spectroscopy models are calibrated with congruous empirical data", and the authors show "how airborne hyperspectral data could capture spatial-temporal macrophyte variability"; the actor is a lake-monitoring or remote-sensing team; fit approximate at leaf level. Collection: dated field sampling across lakes and seasons; type Survey.
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the lake) because [SUR.meets] lakes outside those sampled and [PLACE.several] three lakes; open: three groups may fail the enough-groups check (then [L-PLACE.units] or random), and the season.
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); EcoSIS "Leaf reflectance and traits of plants sampled along a water affinity gradient (AQGRAD)" (same group, 190 spectra, no record). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245; pooled into Ji et al. 2024 (Villa et al. 2021a,b).
- Better data: Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra; no larger aquatic-plant set found (EcoSIS search "macrophyte": this package only).
- Papers and pages: Villa et al. 2021 (Plant Methods).
- Metric: the abstract reports normalised error per trait, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: about 150 leaves for the pigment and structure traits (TP-5); photophysiology measured in the field under varying light (the paper: weaker links); a join of two files; species names missing on 53 rows (the USDA symbol has them); a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md), not averaged.
- Priority: gap 0, use case + (the paper names the use), source + (EcoSIS DOI, paper), shape 0 (325 leaves), risk - (better data: Ji et al.).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Leaf reflectance and traits of floating and emergent macrophytes (EcoSIS): targets: chlorophyll/carotenoid contents, LMA, DMC, photosynthesis parameters (Fv/Fm, ETRmax); regression; 325 samples x 1024 bands; access: open download, EcoSIS CC BY-NC; non-commercial clause noted only (EV-4); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Six species over seasons; sibling AQGRAD package (190, same group) left out as smaller.
