---
unique_name: grapevine_leaf_traits_nir_wvapol
name: Grapevine leaf ecophysiological traits from ASD, MicroNIR and NeoSpectra (Recherche Data Gouv WVAPOL)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2025'
collection_period: Jul 2021 - Jul 2022
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.57745/WVAPOL
- https://doi.org/10.1002/ppj2.70059
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: about 2,400 grapevine leaves of a 279-cultivar diversity panel (outdoor 2021, greenhouse 2022 under three water regimes), each with in-situ MicroNIR and NeoSpectra spectra and a lab ASD spectrum of the dried disk, and conventionally measured leaf mass per area (2,400 leaves), water content and water quantity (1,450), photosynthesis and water-use efficiency (117-120); an INRAE deposit with a 2026 paper on replacing slow phenotyping with spectra, raw and preprocessed spectra both shipped.
- Source: Coindre, Boulord, Chir, ..., Coupel-Ledru and Segura (INRAE, CIRAD, INRIA, IFV), "Robustness of high-throughput prediction of leaf ecophysiological traits using near infra-red spectroscopy and poro-fluorometry", Recherche Data Gouv doi 10.57745/WVAPOL (published 2025-02-07, v2.1 2026-01-20, Etalab 2.0); paper: The Plant Phenome Journal 9:e70059, 2026 (doi 10.1002/ppj2.70059; bioRxiv 10.1101/2025.02.07.636194). As published (file descriptions read, `01_Phenotyping_traits.csv` previewed): 15 files joined by `Leaf_ID`: traits (2,408 leaves: Outdoor HT 838, Greenhouse HT 1,450, Greenhouse LT 120; LMA, WCf, WQ, An, PSI, WUEintr, WUEinst), greenhouse design (cultivar `IDVar`, water treatment), MicroNIR (908-1676 nm, 125 bands), NeoSpectra (1350-2500 nm), ASD (400-2500 nm, 2,101 bands) each raw (files 12-15) and SNV plus Savitzky-Golay derivative (files 03-06), Li600 poro-fluorometry, greenhouse covariates (measurement date 1 June to 26 July 2022, time of day, climate), and the authors' calibration/validation partitions (files 09-11).
- Use case: a breeding or phenotyping programme predicts leaf traits of every plant of a large panel from fast spectra instead of slow conventional measurements, to screen cultivars for drought response; the paper states this aim ("high-throughput devices ... to predict ecophysiological traits"); fit direct for LMA and water content. Collection: a designed experiment over two campaigns, the date per leaf a design fact; the conventional traits are measured on the same leaf (LMA after oven-drying the disk) and exist with the spectra; cultivars recur over plants and leaves; type `Experimental Results`.
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the cultivar) because [EXP.meets] a breeding panel meets cultivars it has not measured, and [EXP.kind-key] the cultivar is in the design (279 groups, the authors' file 09 assigns cultivars to folds); open: whether the outdoor-to-greenhouse transfer the paper tests is the use case instead (Place step, two experiments only, [L-PLACE.random]).
- Siblings and duplicates: the nirs4all catalogue's private `LeafTraits` entry (2,079 rows, same targets) is this study, and several AOM panel tasks derive from it; other NIR records `mango_dmc_nir`, `beef_marbling_nir`, `milk_nir_composition`, `ecosis_bnl_crop_drought_leaf_spectra` (leaf spectra, another dataset); RamanBench records (PR 134) are Raman. No duplicate (grep for WVAPOL, grapevine). External collections: nirs4all catalogue (arXiv 2611.31245, entries `recherche_data_gouv_grapevine_leaf_wvapol`, `grapevine_leaftraits_multisensor_nir`).
- Better data: none found (quick look: EcoSIS leaf-trait spectra libraries are mixed species and the run's shortlist found most without a licence; no larger grapevine panel seen).
- Papers and pages: Coindre et al. 2026 (abstract and HAL record: spectroscopy predicts LMA and water content, R2 above 0.58 in the preprint); scripts on the authors' GitLab (not read).
- Metric: the paper reports R2 and RMSE of prediction for PLSR across repeated partitions, several side by side (abstract; full text not read): the fallback `rmse` per trait (MET-5, MET-8); inputs none.
- Risks for /add-dataset: three instruments and two states per instrument: ship the raw files (CLEAN-26), one instrument per definition or the combined file, the curator's choice; targets measured on different subsets (LMA 2,400, WCf and WQ 1,450, An and WUE about 120: the last are tiny); the covariates file and water treatment are features only where the use case has them (LEAK-10); the authors' partition columns are not features; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0 (biology and regression not thin), use case + (the paper names the phenotyping aim), source + (deposit and paper), shape + (about 2,400 leaves, cultivar groups, design covariates), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Grapevine leaf ecophysiological traits from ASD, MicroNIR and NeoSpectra (Recherche Data Gouv WVAPOL): targets: LMA, leaf water content, An (photosynthesis), water potential, WUE and more; regression; 2,427 leaves x up to 2,483 bands (three instruments); access: open (Etalab Open Licence 2.0 on Recherche Data Gouv; the catalogue had not cleared it); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: The catalogue's private 'LeafTraits' entry (2,079 rows, same targets) is the same study; several AOM panel tasks (An/LMA/WUE by cultivar) come from it. Greenhouse design with cultivars: group by cultivar or plant.
