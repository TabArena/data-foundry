---
unique_name: cucurbitaceae_fruit_visnir
name: Cucurbitaceae fruits, water content and soluble solids, Vis-NIR (Mendeley)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2021'
collection_period: Unknown
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/k55b8mvs84/1
- https://data.mendeley.com/public-api/datasets/k55b8mvs84/snapshot/1
- https://data.mendeley.com/public-api/datasets/k55b8mvs84/files?folder_id=root&version=1&$start=0&$limit=1000
- https://doi.org/10.17632/k55b8mvs84
- https://doi.org/10.1016/j.dib.2021.107458
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 300 intact fruits of six Cucurbitaceae commodities (50 each), a handheld Vis-NIR absorbance spectrum (381-1065 nm, 229 bands) with the measured water content and soluble solids; a real non-destructive quality task from a Data in Brief deposit, but tiny and with no actor named.
- Source: Kusumiyati, Hadiwijaya, Putri and Munawar (Universitas Padjadjaran, Universitas Syiah Kuala), "Dataset of Vis-NIR spectra for intact cucurbitaceae fruits", Mendeley Data 10.17632/k55b8mvs84 (v1 2021-04-15, v4 2025-10-13, CC BY 4.0), with the data paper "Enhanced visible/near-infrared spectroscopic data for prediction of quality attributes in Cucurbitaceae commodities", Data in Brief 39:107458, 2021, and a Heliyon 2021 paper on a multi-product calibration (doi 10.1016/j.heliyon.2021.e07677). As published (v4 xlsx previewed): sheet `Calibration Set` 200 fruits and `Prediction Set` 100 fruits, columns sample name (`Zucchini 1`, ...; commodity in the name), `Water Content (%)`, `SSC (%)`, then absorbance at 381-1065 nm in 3 nm steps; the other sheets are the paper's figures (second-derivative spectra, predictions). Zucchini, bitter gourd, ridge gourd, melon, chayote, cucumber: 50 each.
- Use case: a grower, packer or retailer sorts fruit by water content and sweetness without cutting it; the deposit and paper frame "rapid and non-destructive" prediction for several commodities with one model, the actor not named; fit approximate. Collection: one spectrum per fruit, the reference measured on the same fruit after scanning (the target exists with the features); when the fruits were bought or measured is not on the pages read; type `Experimental Results` (a closed set of specimens measured by one laboratory).
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new fruit of the six commodities, [EXP.repeated] one row per fruit; open: whether the multi-product use case meets a commodity it was not calibrated on, which leads to [L-EXP.kind] on the commodity (six groups, from the sample name); the source's own calibration/prediction sheets are evidence only.
- Siblings and duplicates: NIR records `mango_dmc_nir` (`TBD -> Yes`), `intact_mango_quality_nir` (same last author, another dataset), `beef_marbling_nir`, `milk_nir_composition`, `tecator` (`No`); the RamanBench records of draft PR 134 are Raman and none is this data. No duplicate (grep for k55b8mvs84, cucurbit). External collections: the nirs4all catalogue behind arXiv 2611.31245 (entry `mendeley_cucurbitaceae_fruits_visnir`).
- Better data: none found (quick look at the publisher's other Mendeley deposits and the data paper's related work; no larger Vis-NIR set of these commodities seen).
- Papers and pages: the Data in Brief and Heliyon papers above (abstracts only); the Mendeley page.
- Metric: the data paper reports calibration statistics of principal component regression on raw and second-derivative spectra (R2 and errors side by side, per its indexed abstract; full text not read), so one of several: the fallback `rmse` per target (MET-5, MET-8); inputs none.
- Risks for /add-dataset: 300 rows with two targets on six commodities (TP-5 holds for a regression, but the commodity explains much of the water content); the commodity is in the sample name only (a column to derive, not a leak); v4 replaced the v1 xlsx (748 KB to 2 MB): check what changed (PROV-6); `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0 (regression and the domain are not thin), use case 0 (no actor named), source + (a data paper and a versioned deposit), shape 0 (300 fruits, one feature type), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Cucurbitaceae fruits, water content and soluble solids, Vis-NIR (Mendeley): targets: water content %, SSC %; regression; 300 samples x 229 bands; access: open (CC BY 4.0, Mendeley k55b8mvs84); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported.
