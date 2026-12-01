---
unique_name: ecosis_hyspiri_leaf_canopy_traits
name: UW-BNL NASA HyspIRI airborne campaign leaf and canopy spectra with traits, California (EcoSIS)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2018'
collection_period: 2013-2015
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ecosis.org/dataset/uw-bnl-nasa-hyspiri-airborne-campaign-leaf-and-canopy-spectra-and-trait-data
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 2,415 leaf and canopy spectra from 13 California sites of the NASA HyspIRI airborne campaign (2013-2015), but the measured traits sit on few rows (N 358, Jmax 188, Vcmax 102, LMA 97); the spectra-only rows outnumber the labelled ones, and Vcmax is pooled into a larger database.
- Source: Serbin, DuBois, Jablonski, Shiklomanov, Desai, Kruger and Townsend (UW-Madison and BNL), EcoSIS package 2018 (CC BY 4.0), with separate files for spectra, SLA/LMA, CHN and fitted gas exchange, and an R download example. As published (EcoSIS API): 2,415 spectra x 2,151 bands (350-2500 nm; ASD FS3 1,444, PSR-3500 804, ASD FS4 167): 2,259 leaf and 156 canopy, 2,057 reflectance and 358 transmittance, 16 ground, soil or litter rows; 65 sample dates in 2013-2015; 41 species codes; traits as above, Vcmax and Jmax fitted from A-Ci curves (gas exchange, not spectra).
- Use case: Serbin et al. 2015 (Remote Sensing of Environment, "Remotely estimating photosynthetic capacity, and its response to temperature, in vegetation canopies using imaging spectroscopy") map Vcmax from airborne spectra, calibrated on such leaf data; the actor is a remote-sensing team; fit approximate at leaf level. Collection: dated campaign visits to sites across ecosystems; type Survey.
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the site) because [SUR.meets] places outside what the campaign sampled and [PLACE.several] 13 sites; open: one target type (leaf reflectance) per task, and enough labelled rows per site.
- Siblings and duplicates: the 15 `ecosis_*` records of this run (none screened before this batch), `grapevine_leaf_traits_nir_wvapol` (AI `TBD -> Yes`, priority 4, Experimental Results, [L-EXP.kind] by cultivar), `open_soil_spectral_library` (`Yes`, the spectra-and-lab-reference precedent, grouped); `ecosis_ngee_tropics_panama_leaf_spectra` (same lab). No duplicate. External collections: the nirs4all catalogue behind arXiv 2611.31245; GSTI (folder `Serbin_et_al_2015`).
- Better data: for Vcmax and Jmax, Global Spectra-Trait Initiative (Lamour et al. 2026, ESSD 18:245-265; https://doi.org/10.15485/2530733, CC BY 4.0): 7,513 paired leaf reflectance and gas-exchange records, 397 species, 41 sites, Vcmax25 4,865, LMA 4,553, Narea 3,576; for LMA, Ji et al. 2024 (New Phytologist, doi 10.1111/nph.19807), data at https://github.com/UW-GCRL/PLSR_trait_models_evaluation: 47,393 leaf spectra pooled from 37 datasets (EcoSIS packages and papers), 45,417 with LMA, 3,581 EWT, 6,840 chlorophyll, 4,233 carotenoids, >700 species, 101 locations, resampled to 10 nm over 450-2400 nm; no licence file; it cites the 2014 Cedar Creek ESR 'Trait Predictions' package, so some of its LMA may be predicted from spectra.
- Papers and pages: Serbin et al. 2015; Serbin et al. 2019 (multibiome LMA).
- Metric: none deliberate: the papers report R2, RMSE and %RMSE or NRMSE side by side for PLSR, so the fallback `rmse` on one trait (MET-5, MET-11); inputs none.
- Risks for /add-dataset: few labelled rows per trait (97-358, TP-5); leaf, canopy, transmittance and soil rows mixed (filter to leaf reflectance); joins of four files; three instruments; a declared `Spectrum` (reflectance, `processed`: averaged and resampled by the instrument software, CLEAN-26, spectra.md).
- Priority: gap 0, use case + (Serbin et al. 2015 name the use), source + (EcoSIS, papers), shape 0 (at most 358 labelled leaves), risk - (better data: GSTI).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- UW-BNL NASA HyspIRI airborne campaign leaf and canopy spectra with traits, California (EcoSIS): targets: LMA, N mass, SLA (regression), species/target type (class); 2,415 spectra x 2151 bands; access: open (EcoSIS CC BY 4.0); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Leaf and canopy rows mixed: one target type per task.
