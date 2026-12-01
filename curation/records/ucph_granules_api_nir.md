---
unique_name: ucph_granules_api_nir
name: Pharmaceutical granules in glass vials, API content by NIR (Univ. Copenhagen chemometrics)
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
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://sid.erda.dk/share_redirect/ea3PYMcBzm/Granules.zip
- https://ucphchemometrics.com/granulesnir/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 216 designed granule samples (6 API levels x 3 particle sizes x 4 humidities, in triplicate) measured three times each by FT-NIR; the target is the design's nominal API level (six values), so it is a small designed calibration rather than a measured reference.
- Source: Chemometrics Research group, University of Copenhagen, "Granules in glass vials analysed by NIR" (ucphchemometrics.com/granulesnir), from an MSc thesis (author and year not on the page); open download, "all downloadable material listed on these pages ... is available for public use", no formal licence. As published (zip previewed, 9 MB): two PLS_Toolbox `.mat` spectra files (ambient moisture, moisture controlled, Bruker MPA II, 11,550-3,950 cm-1, 8 cm-1) and two reference files of 648 values each (216 samples x 3 spectra) holding only the levels 2 to 15 % w/w (6 unique values); `Granules NIR dataset explained.docx`: "Model API concentration (Bovine Serum Albumin, BSA) Six levels ranging from 2% to 15% w/w", "Triplicates were produced of each attribute combination. Each sample was measured three times".
- Use case: process analytical control of a dry granulation line, checking the API content of granules by NIR; the page names no actor, fit approximate; collection: a designed experiment, no dates (`Samples: No Time Dimension`), three spectra per sample and three replicate samples per design point (`Entities: Recur`); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`) because the model meets new samples of the known kinds [EXP.meets] and each sample has three spectra [EXP.repeated]; open: whether the item is the sample or the design point (replicate samples of one combination share every factor), and the two conditions (one task, or the moisture-controlled set as a second domain).
- Siblings and duplicates: `ucph_tablets_nir` and `ucph_wheat_kernel_nit` (same group's page, other data); `raman_pharmaceutical_ingredients` (draft PR 134, Raman of pure ingredients, another task); no duplicate (grep granules, ucphchemometrics, erda). External collections: the nirs4all catalogue (two entries, one per condition).
- Better data: none found (UCPH dataset list, Eigenvector's data page).
- Papers and pages: the dataset page and its docx; the MSc thesis linked there (not read).
- Metric: none found (page, docx), so the fallback `rmse` on % w/w; inputs none.
- Risks for /add-dataset: the target is the weighed-in design level with six values, close to a six-class task and arguably not a measured reference (SEL-3, PROV-3: check the thesis); the batch id (`RH11p0_API02p00_RW1p0`) encodes the target and the design factors (LEAK-1); the design factors themselves are known to the experimenter only; 216 samples (TP-5).
- Priority: gap 0, use case 0 (actor not named), source + (the institution's page and docx), shape - (216 samples, a design grid), risk - (nominal target encoded in the batch id).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Pharmaceutical granules in glass vials, API content by NIR (Univ. Copenhagen chemometrics): target: API reference % w/w; regression; 216 samples x 1899 bands (ambient and moisture-controlled sets); access: open download; the source page says all material 'is available for public use' (no formal licence); the catalogue had not cleared it; the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Two catalogue entries are two conditions in one zip; merge or pick one.
