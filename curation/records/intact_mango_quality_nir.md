---
unique_name: intact_mango_quality_nir
name: Intact mango, vitamin C, titratable acidity, SSC and cultivar, NIR (Mendeley)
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
year: '2019'
collection_period: Unknown
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/b9d6s7hr33/1
- https://data.mendeley.com/public-api/datasets/b9d6s7hr33/snapshot/1
- https://data.mendeley.com/public-api/datasets/b9d6s7hr33/files?folder_id=root&version=1&$start=0&$limit=1000
- https://doi.org/10.17632/b9d6s7hr33.1
- https://doi.org/10.1016/j.dib.2019.104789
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 186 intact mangoes of four cultivars, an FT-NIR absorbance spectrum (1000-2500 nm, 1,557 points) with vitamin C, titratable acidity and soluble solids measured on the same fruit; a documented quality task but tiny, and not the data of `mango_dmc_nir`.
- Source: Munawar, Kusumiyati and Wahyuni, "Near infrared spectroscopic data for rapid and simultaneous prediction of quality attributes in intact mango fruits", Data in Brief 27:104789, 2019; data on Mendeley 10.17632/b9d6s7hr33.1 (one version, 2019-10-01, CC BY 4.0). As published (xlsx previewed): sheet `RawData`, 186 rows: `No`, `Mango Cultivars` (Cengkir, Kweni, Kent, Palmer), `Vit C (mg/100g)`, `TA (mg/100g)`, `SSC (oBrix)`, absorbance at 999.9-2500.2 nm, `label` (the cultivar again). Benchtop Thermo Nicolet Antaris II at the University of Goettingen; fruit from unripe to senescent (per the indexed abstract).
- Use case: a packer or retailer grades intact mangoes for taste and nutritional quality before sale, without cutting them; the paper offers the data "to support prediction models" and names no actor; fit approximate. Collection: one spectrum per fruit, the references by titration and refractometer after scanning (the target exists with the features); when the fruits were measured is not on the pages read; type `Experimental Results`.
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new fruit of the cultivars the data holds, [EXP.repeated] one row per fruit; open: a use case that meets a new cultivar would reach [L-EXP.kind] on `Mango Cultivars`, but four cultivars likely fail the enough-groups check.
- Siblings and duplicates: `mango_dmc_nir` (`TBD -> Yes`, Anderson et al., about 11,000 mangoes, dry matter) is another dataset and another target; Mendeley ph57ynng46 (Hayati and Munawar 2020, "Enhanced spectra dataset of NIRS in intact mangos", 58 fruit, vitamin C and TA) is a smaller set of the same line, not recorded; `cucurbitaceae_fruit_visnir` (same group); other NIR records `beef_marbling_nir`, `milk_nir_composition`, `tecator` (`No`); RamanBench records (PR 134) are Raman. No duplicate (grep for b9d6s7hr33, mango). External collections: nirs4all catalogue (arXiv 2611.31245, entry `mendeley_intact_mango_raw_nir`).
- Better data: none found for vitamin C, TA or SSC of intact mango (quick look at Mendeley and the data paper's citations; `mango_dmc_nir` is larger but its target is dry matter, another quantity).
- Papers and pages: the Data in Brief paper (PMC6880090, abstract and tables read through search summaries).
- Metric: the paper recommends PLS regression after scatter correction and reports no single ranked criterion in what was read: the fallback `rmse` per target (MET-5, MET-8); inputs none.
- Risks for /add-dataset: 186 rows (a tiny-data task, TP-5); three targets with different units, one per definition or a choice; the `label` column duplicates the cultivar; `No` holds spreadsheet formulas (`=A2+1`), an index to drop; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0, use case 0 (no actor named), source + (a data paper and a deposit), shape 0 (186 fruits), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Intact mango, vitamin C, titratable acidity, SSC and cultivar, NIR (Mendeley): targets: vitamin C, TA, SSC (regression), cultivar (class); 186 samples x 1557 bands; access: open (CC BY 4.0, Mendeley b9d6s7hr33); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Not the data of mango_dmc_nir (Mendeley 46htwnp833, dry matter). Sibling Mendeley ph57ynng46 (58 fruit, TA and vit C) is too small.
