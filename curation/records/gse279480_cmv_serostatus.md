---
unique_name: gse279480_cmv_serostatus
name: 'GSE279480: CMV serostatus from whole blood'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Entities: Recur'
- Panel Data
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2025'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE279480
- https://doi.org/10.1126/scitranslmed.adt4605
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: whole-blood RNA-seq of 95 healthy adults seen up to ten times over two years, labelled by CMV serostatus; a serology test settles the label cheaply, so no decision is plain (a USE-2 doubt), and the 255 unstimulated samples come from only 95 donors.
- Source: Smithmyer, ..., Buckner, Speake, "Longitudinally stable T cell function and innate immune activation distinguish healthy adult immunotypes", Sci Transl Med 2025 (doi 10.1126/scitranslmed.adt4605, PMID 40465686), Benaroya Research Institute; GEO GSE279480 (SubSeries of GSE279553), public 2025-04-24, one gene-count file. As published (series matrix): 1,021 samples, whole blood under four ex vivo stimulations (Null 255, LPS 256, Poly I:C 252, SEB 258), 95 donors, nine visit labels (`Y1 Flu Day 0`, `Y1 Flu Day 7-9`, `Non-Flu Day 80-100`, ...), `age cohort` (BR1 25-35, BR2 55-65 years), sex, `cmv status` (Null samples: 113 positive, 142 negative; GeneICL n = 255). "a cohort of 100 healthy adults aged 25-35 and 55-65 years who were longitudinally followed for 10 visits over 2 years" (GEO design).
- Use case: weak. CMV serostatus is a covariate of the immunotype study, not a prediction it poses; a clinic decides on CMV (transplant matching, prophylaxis) from serology, and a study could impute missing serostatus in expression cohorts; fit none to approximate (USE-1, USE-2). Collection: donors over two years with visit labels only (`Samples: Over Time`, `Time: Within Entity`); the serostatus exists with the sample (no target tag); up to ten visits and four stimulations per donor (`Entities: Recur`). Type Panel Data (unit id, ordered visits, most donors seen several times).
- Split: leaf L-PAN.new-units (Grouped · `UnseenGroup`, the donor) because [PAN.when] is after the panel and [PAN.units] is only new people (serostatus is fixed per donor over the study); open: none for the split; the use case is the open question.
- Siblings and duplicates: no other GSE279480 or CMV record (grep accession, cytomegalovirus); GeneICL siblings as for `early_sepsis_mortality_transcriptome` (`TBD -> 2nd Tier`, 1). External collections: GeneICL (n = 255).
- Better data: none searched beyond a quick look (larger blood-expression cohorts with CMV serology exist in population studies, none found open).
- Papers and pages: the Sci Transl Med paper (GEO summary read); GeneICL 2026.
- Metric: none in the source (no CMV classifier); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs: the donor id for grouping ships.
- Risks for /add-dataset: a reviewer may find no decision fits (USE-2, `No Good Target / Scientific Discovery`); 95 donors behind 255 samples, so group by donor (SPLIT-24) and decide whether to keep one visit per donor; keep the unstimulated samples or declare the stimulation; GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case 0 (doubtful), source + (Sci Transl Med, GEO), shape 0 (95 donors), risk - (no clear decision).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE279480: CMV serostatus from whole blood: CMV serostatus from whole blood; binary; n=255 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
