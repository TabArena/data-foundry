---
unique_name: neurips2021_bmmc_modality_prediction
name: NeurIPS 2021 multimodal single-cell, bone marrow CITE-seq + multiome (GSE194122)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Multi-target
- Many features
original_source: Other
year: '2021'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194122
- '# returned 404 when read on 2026-12-01'
- https://openproblems.bio/datasets/openproblems_neurips2021/bmmc_multiome
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the NeurIPS 2021 Multimodal Single-Cell Integration Challenge data (bone marrow cells of 12 healthy donors at four sites), whose modality-prediction task (surface proteins from a cell's RNA, RNA from its chromatin) has a leaderboard metric and site and donor groups, but 134 targets per cell and a scientific rather than an operational use.
- Source: Luecken et al. 2021, "A sandbox for prediction and integration of DNA, RNA, and proteins in single cells", NeurIPS 2021 Datasets and Benchmarks; GEO GSE194122 (public 24 Jan 2022): "Single-cell multiomics data collected from bone marrow mononuclear cells of 12 healthy human donors. Half the samples were measured using the 10X Multiome ... and half ... with Feature Barcoding in combination with the BioLegend TotalSeq B Universal Human Panel", "generated to support Multimodal Single-Cell Data Integration Challenge at NeurIPS 2021", "prepared using a standard protocol at four sites". As published: two processed AnnData files (CITE-seq 587 MB, multiome 2.7 GB); the proposal's counts (66,175 CITE cells, 134 proteins; 69,249 multiome cells, 13,431 genes, 116,490 ATAC peaks) are not checked here.
- Use case: a lab that measured only RNA infers each cell's surface-protein levels (or RNA from ATAC) to annotate cells; the source names the task, not an actor's decision; fit approximate. Collection: a designed one-off experiment (no time dimension); cells recur within donors and sites; the target is measured with the features in the same cell; type Experimental Results.
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, sites or donors) because the model meets cells from another lab or donor ([EXP.meets] another site) and the data holds four sites ([PLACE.several] yes). Open: the challenge's own test split (held-out site and donors, as the competition paper describes; not read) and whether to ship one protein, a few, or all 134 as targets.
- Siblings and duplicates: none among `curation/records/` (searched GSE194122, openproblems, CITE-seq, multiome). External collections: Open Problems in Single-Cell Analysis (task `predict_modality`, 8 datasets, metrics MAE and mean Pearson per cell and per gene).
- Better data: none clearly better (quick look). Related: the Kaggle 2022 "Open Problems - Multimodal Single-Cell Integration" competition (https://www.kaggle.com/competitions/open-problems-multimodal, deadline 2022-11-15, 1,220 teams), the same two tasks on CD34+ cells measured over several days; not checked for size; no record.
- Papers and pages: Luecken et al. 2021; Lance et al. 2022, "Multimodal single cell data integration challenge: Results and lessons learned", PMLR 176:162-176 (280 competitors, over 2,600 submissions); follow-ups report GEX2ADT RMSE about 0.38-0.42.
- Metric: RMSE, the challenge's leaderboard metric for modality prediction (Lance et al. 2022 rank teams by RMSE for GEX2ADT and ATAC2GEX; MET-4), on the processed (log-normalised) scale; inputs: the site or donor for the grouped split (in the AnnData obs, not checked).
- Risks for /add-dataset: multi-output target (the benchmark ships one target; pick a protein panel summary or several definitions; USE-5); very wide sparse inputs (13k genes or 116k peaks); the processed files are normalised and batch-annotated over all cells (LEAK-30); cell-type labels from the same profiles must not be inputs (LEAK-27).
- Priority: gap 0, use case 0 (the source names a task, not a decision), source + (NeurIPS paper, GEO), shape + (tens of thousands of cells, site and donor groups), risk - (134 targets, single-cell processing).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- NeurIPS 2021 multimodal single-cell, bone marrow CITE-seq + multiome (GSE194122): Task SC1: 134 surface proteins from per-cell RNA (CITE-seq, 66,175 cells); RNA from ATAC (multiome, 69,249 cells, 13,431 genes, 116,490 ATAC features); multi-output regression; access: open (GEO, no explicit licence); the paper's use: Proposal only, no experiments: SC1, leave-one-donor/site-out, per-protein Pearson; remarks: Cell-level single-cell data, multi-output; 12 or fewer donors, 4 sites.
