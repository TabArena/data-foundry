---
unique_name: ucph_tablets_nir
name: Pharmaceutical tablets, active substance by NIR/NIT (and Raman) (Univ. Copenhagen chemometrics)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Website
year: '2002'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://ucphchemometrics.com/tablet/
- https://ucphchemometrics.com/datasets/
- https://doi.org/10.1366/0003702021955358
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: about 310 tablets of four dosages with NIR transmittance spectra (and NIR FT-Raman) and the active substance in % w/w by HPLC; a classic pharmaceutical QC calibration, small and from 2002, and the IDRC 2002 shootout has twice the tablets for the same task.
- Source: Dyrby, Engelsen, Nørgaard, Bruhn and Lundsberg-Nielsen, "Chemometric Quantitation of the Active Substance (Containing C≡N) in a Pharmaceutical Tablet Using Near-Infrared (NIR) Transmittance and NIR FT-Raman Spectra", Applied Spectroscopy 56(5):579-585 (2002), doi 10.1366/0003702021955358 (not read); data on the Chemometrics Research page of the University of Copenhagen ("NIR/NIT and Raman spectra (development data)", Matlab and Unscrambler; "available for public use"). As published (per the run's catalogue note, not previewed): 310 tablets x 404 NIT bands; four dosages, 5 mg (5.6 % w/w) and 10, 15, 20 mg (8.0 % w/w) (search summaries of the paper); tablets from laboratory, pilot and full-scale batches (catalogue note, to confirm).
- Use case: a pharmaceutical producer checks the content of intact tablets non-destructively at release or in process instead of HPLC; the paper names no actor in the summaries read, fit approximate; collection: production batches of four dosages, no dates (`Samples: No Time Dimension`), several tablets per batch (`Entities: Recur`, to confirm); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the batch) because the model meets new tablets of the known dosages [EXP.meets] and tablets share a batch [EXP.repeated]; open: whether the batch id ships, and whether the use case is a new production scale (lab and pilot to full scale) or a new dosage, which leads to [L-EXP.kind] (the scale or dosage).
- Siblings and duplicates: `ucph_granules_api_nir`, `ucph_wheat_kernel_nit` (same page, other data); `raman_pharmaceutical_ingredients` (draft PR 134, another dataset); no duplicate (grep tablet, Dyrby, ucphchemometrics). External collections: the nirs4all catalogue.
- Better data: the IDRC 2002 "Shootout" tablets, 654 tablets on two NIR spectrometers with calibration, validation and test sets (International Diffuse Reflectance Conference, 2002; Eigenvector's copy https://eigenvector.com/resources/data-sets/ , file nir_shootout_2002.mat), the same task (active ingredient in intact tablets), about twice the tablets; no record yet.
- Papers and pages: the Applied Spectroscopy paper; the UCPH tablet page.
- Metric: the paper reports RMSECV in % w/w (0.30 for NIT across the four dosages, from search summaries), the field's habit, the same as the fallback `rmse` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the dosage and type column must not be a feature where it fixes the % w/w (two concentrations only, LEAK-1); the target spread is narrow around two nominal values (85-115 % of nominal in added batches), so a dosage-mean model may come close (TP-4); the Raman spectra are a second view of the same tablets, not a second dataset.
- Priority: gap 0, use case 0, source + (a paper), shape - (310 tablets), risk - (better data: the IDRC 2002 shootout).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Pharmaceutical tablets, active substance by NIR/NIT (and Raman) (Univ. Copenhagen chemometrics): targets: active substance % w/w (regression), tablet type (class); 310 tablets x 404 bands; access: open download; 'available for public use' on the source page (no formal licence); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Same page also holds Raman spectra of the tablets; dosage strengths form groups.
