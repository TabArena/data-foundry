---
unique_name: grape_berry_hyperspectral_quality
name: 'SummerBlack-HSI: grape berry Vis-NIR spectra vs soluble solids, pH, firmness, colour (Mendeley 2026)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- Spectral Data
original_source: Other
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/wbvby5727y/1
- https://doi.org/10.17632/wbvby5727y.1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2: 2,160 'Summer Black' grape berries, each a mean Vis-NIR reflectance spectrum (637 bands) from hyperspectral imaging with soluble solids, pH, firmness and colour difference measured on the berry; a real non-destructive quality task of good size, but a thin deposit without wavelengths, dates, bunches or a paper.
- Source: Yichen Liu, Yanjia Guo, Shuting Wei, Yue Li, Jianying Feng, "SummerBlack-HSI", Mendeley Data V1, 2026-06-22, doi 10.17632/wbvby5727y.1, CC BY 4.0 (funded by the China Agriculture Research System, CARS-29). "Each row corresponds to one individual 'Summer Black' grape berry"; 637 mean reflectance values "after black-white calibration, ROI-based averaging, and endpoint noise-band processing", then SSC (°Brix), pH, firmness (N) and colour difference. As published (xlsx previewed): 2,160 x 646: a row index, band columns numbered 1 to 641 (no wavelengths in the header; the page gives no range), `SSC(°Brix)`, `PH`, `color different`, `firmness(N)` (one and five values missing).
- Multi-target set: SSC, pH, firmness and colour difference, which co-move with ripeness (SSC-pH r 0.91, SSC-colour r -0.86, SSC-firmness r -0.77 in the preview); a joint distribution matters for a ripeness or harvest call that weighs them together; per-target prediction suffices for one index (SSC is the field's usual one).
- Use case: a grower or packer reads berry maturity non-destructively to time the harvest or grade fruit; the page states only "regression prediction of quality-related maturity indicators"; fit approximate. Collection: berries measured once each; dates, vineyards and bunches not stated (the targets' spread suggests sampling over ripening); type `Experimental Results` (a laboratory measurement of a closed set of berries).
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new berry of the kinds the data holds and [EXP.repeated] no (one row per berry); open: whether berries of one bunch or one sampling date must stay together (not documented, SPLIT-25), and whether later sampling dates are the use case.
- Siblings and duplicates: none for grape berries (grep grape, berry, SummerBlack); fruit-quality spectra records `intact_mango_quality_nir`, `cucurbitaceae_fruit_visnir`, `blueberry_phenomic_nir` (each `TBD -> 2nd Tier`, priority 2) and `mango_dmc_nir` are other fruits; `grapevine_leaf_traits_nir_wvapol` is leaves. External collections: none.
- Better data: none found (quick look: Ryckewaert et al., Mendeley gjwx64sgkp, 274 trays of 100 berries with sugar only; a 7-sample table-grape set on Recherche Data Gouv).
- Papers and pages: only the Mendeley record.
- Metric: none found (Mendeley page); fallback `rmse` on the chosen index (MET-1, MET-8); inputs none.
- Risks for /add-dataset: bands without wavelengths (ask the authors or infer from the camera; the `Spectrum` declaration needs them, CLEAN-26); unknown grouping by bunch or date (SPLIT-25); a spectrum model may beat a tabular one (SEL-15, spectra.md); colour difference against which reference is not stated.
- Priority: gap 0 (biology & life sciences 13), use case 0 (no actor named), source 0 (a deposit without a paper or method), shape + (2,160 berries, a full spectrum), risk 0.

## Reference

Liu Y., Guo Y., Wei S., Li Y., Feng J. (2026). SummerBlack-HSI. Mendeley Data, V1. doi:10.17632/wbvby5727y.1 (CC BY 4.0).
