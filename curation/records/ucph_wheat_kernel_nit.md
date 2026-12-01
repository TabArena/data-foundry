---
unique_name: ucph_wheat_kernel_nit
name: Single wheat kernels, NIR transmittance with a reference value (Univ. Copenhagen chemometrics)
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
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
source_links:
- https://sid.erda.dk/share_redirect/dLQ6VHNshw/Wheat%20kernels%20.zip
- https://ucphchemometrics.com/datasets/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 523 single wheat kernels with NIR transmittance spectra (850-1048 nm, 100 bands) and one reference value, very likely kernel protein; small, around 2002, and the target is not named in the file.
- Source: Chemometrics Research group, University of Copenhagen, "Wheat kernels" (ucphchemometrics.com/datasets), citing Pedersen, Martens, Nielsen and Engelsen (Applied Spectroscopy, "submitted" in 2002, on EISC of single-seed NIT spectra) and Nielsen, Pedersen and Munck, "Development of Nondestructive Screening Methods for Single Kernel Characterization of Wheat", Cereal Chemistry 80(3):274-280 (2003; not read; its abstract covers single-kernel protein, vitreousness, density and hardness). As published (zip previewed, 196 KB): `NITSingleSeed.mat` with `Calibration_X` 415 x 100, `Calibration_Y` 415 (6.8-15.2), `Validation_X` 108 x 100, `Validation_Y` 108 (7.0-17.0), wavelengths 850-1048 nm; the ReadMe: "Wheat kernels (415) representing 43 different varieties or variety mixtures from two different locations in Denmark made up the calibration set, while wheat kernels (108) representing 11 different varieties from one location made up the test set ... stored for about 2 additional months before measurement in order to provide a check for temporal drift".
- Use case: a breeder or grain lab screens single kernels non-destructively for protein to sort or select seed; not stated on the page, fit approximate; collection: kernels drawn from bulk samples and measured in two sessions about two months apart, no dates (`Samples: No Time Dimension`), several kernels per variety without a variety id (`Entities: Recur`); type `Experimental Results`.
- Split: leaf [L-EXP.no-kind-key] (Random · `ForcedIIDFromGrouped`) because the source tests on other varieties and a later session [EXP.meets: a kind the data does not contain] and the files carry no variety id [EXP.kind-key]; open: whether the source's calibration/test split (different varieties, one location, two months later) is kept as the one shipped split.
- Siblings and duplicates: `perten_cereals_nir` (bulk grain protein and moisture, another dataset), `raman_wheat_lines` (draft PR 134, Raman, another task); `ucph_granules_api_nir`, `ucph_tablets_nir` (same page). No duplicate (grep wheat kernel, NITSingleSeed). External collections: the nirs4all catalogue.
- Better data: none found in a quick look (UCPH list; single-kernel NIR protein sets elsewhere are hyperspectral images).
- Papers and pages: the ReadMe and the two papers above (abstract level only).
- Metric: none found (ReadMe; the papers not read), so the fallback `rmse`; inputs none.
- Risks for /add-dataset: the target is unnamed in the file (protein in % by the papers' scope, to confirm, USE-5); 100 bands of one instrument and 523 kernels (TP-5); the test set's two-month storage confounds variety, location and drift.
- Priority: gap 0, use case 0, source + (the institution's page and papers), shape - (523 kernels, 100 bands), risk - (target unnamed in the release).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Single wheat kernels, NIR transmittance with a reference value (Univ. Copenhagen chemometrics): target: Y_reference (protein; confirm); regression; 523 kernels x 100 bands; access: open download; 'available for public use' on the source page (no formal licence); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Confirm what Y_reference measures.
