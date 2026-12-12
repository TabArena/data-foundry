---
unique_name: ecosis_cedar_creek_leaf_litter
name: Intact and ground leaf litter spectra with litter chemistry, Cedar Creek and Minneapolis (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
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
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
source_links:
- https://data.ecosis.org/dataset/intact--and-ground-leaf-litter-spectra-from-cedar-creek-and-minneapolis
- https://doi.org/10.5061/dryad.hdr7sqvrk
- https://doi.org/10.1101/2023.11.27.568939
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: about 320 senesced-leaf litter samples of 11 temperate tree species, each scanned intact and ground (two rows per sample), with lab litter chemistry (solubles, hemicellulose, recalcitrant fraction, C, N) and LMA; a distinct task (litter chemistry for decomposition and resorption studies), but small.
- Source: Kothari, Hobbie and Cavender-Bares (Cavender-Bares Lab, University of Minnesota), EcoSIS package 2024 with Dryad DOI 10.5061/dryad.hdr7sqvrk (CC BY 4.0); preprint "Rapid estimates of leaf litter chemistry using reflectance spectroscopy" (bioRxiv 10.1101/2023.11.27.568939). As published (EcoSIS metadata read through its API, no spectra kept): 643 spectra x 2,001 bands (400-2400 nm, PSR+ 3500, averaged and resampled by the instrument software) = 322 sample IDs x two states (`ground_spec.csv`, `intact_spec.csv`); targets solubles, hemicellulose, recalcitrant (631 rows), Cmass, Nmass (643), LMA, Carea, Narea (637); keys plot (31), individual, species (11); two sites (Cedar Creek FAB1 experiment, a Minneapolis residential property).
- Use case: a researcher estimates litter chemistry from a scan instead of wet chemistry; the preprint: intact-leaf models allow "non-destructive trait estimation in a matter of seconds" and "could enable researchers to measure the same leaves over time in studies of nutrient resorption"; fit direct for the intact state. Collection: the traits are measured on the same litter, no time dimension published; type Experimental Results (a closed set of specimens from one experiment).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the sample or tree) because [EXP.meets] a new litter sample of the species held and [EXP.repeated] each sample has an intact and a ground row and trees give several samples; open: one state per task (intact or ground, not both as rows), and whether the use case meets new species ([L-EXP.kind]).
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); `ecosis_cedar_creek_pressed_leaves` is the same lab and site, other samples (green pressed leaves, not litter). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245 (entry `ecosis_intact_and_ground_leaf_litter_spectra_from_cedar_creek_reflectance_nirs`).
- Better data: none found for litter chemistry (EcoSIS search "litter": this is the only litter-trait package; Ji et al. 2024 pools green-leaf LMA, not litter fractions).
- Papers and pages: the preprint; GitHub ShanKothari/senesced-trait-models (linked from EcoSIS); arXiv 2611.31245 re-analysed the catalogue without naming entries.
- Metric: the preprint reports validation R2 and %RMSE per trait for PLSR; none deliberate: the papers report R2, RMSE and %RMSE or NRMSE side by side for PLSR, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: the two states are two views of one sample (LEAK-19, SPLIT-23: one state per definition); about 320 units, `Tiny Data`; check that the fibre fractions sum to 100 (a deterministic trio, SEL-5); a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case + (the preprint names the researchers and the use), source + (EcoSIS and Dryad, preprint), shape 0 (about 320 samples), risk - (two rows per sample).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Intact and ground leaf litter spectra with litter chemistry, Cedar Creek and Minneapolis (EcoSIS): targets: solubles, hemicellulose, recalcitrant fraction, Cmass, Nmass, LMA (regression), species; 643 spectra x 2151 bands; access: open (EcoSIS CC BY 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Same litter intact and ground: two views of one sample.
