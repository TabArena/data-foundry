---
unique_name: gse294705_nmibc_bcg_recurrence
name: 'GSE294705: high-frequency recurrence index in NMIBC after BCG'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- Tiny Data
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2026'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294705
- https://doi.org/10.1186/s12916-026-04745-8
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294703
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: tumour RNA-seq of 94 BCG-treated non-muscle-invasive bladder cancers from one Korean hospital, labelled by two or more recurrences; a real treatment question, but 16 positives and no fixed follow-up window for the label.
- Source: Baek, Byun et al., "Transcriptome-based high-frequency recurrence index predicts frequent recurrence in non-muscle-invasive bladder cancer after Bacillus Calmette-Guérin therapy", BMC Med 2026 (doi 10.1186/s12916-026-04745-8, PMID 41749284); GEO GSE294705 (validation cohort, public 2026-02-07, raw counts) and GSE294703 (discovery cohort, 45 patients). As published (series matrix): 94 samples, Chungbuk National University Hospital; mislabelled fields (`tissue` holds the sex, `cell line` a number, likely age; `cell type` the stage T1 78, Ta 15, CIS 1), `grade`, `recurrence(2>=)` Yes 16, No 78, `eortc-recur score`. GeneICL n = 60; how it reached 60 of 94 is not documented.
- Use case: the urologist after TUR and BCG decides on surveillance intensity or early cystectomy, from the predicted risk of repeated recurrence: "to predict multiple recurrences in NMIBC patients and guide personalized treatment strategies" (GEO summary); fit approximate (no fixed horizon). Collection: patients over time, no date per sample (`Samples: Over Time`, `Time: Lost`); recurrences counted over each patient's follow-up (`Target: Varying Delay`). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no, [ORDER.order] no recorded order (library numbers are not checked as one), [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] answered no, [FORCED.groups] no repeated unit; open: whether the discovery cohort (GSE294703) joins as more rows or as a second group.
- Siblings and duplicates: no other GSE294705 record; `gse154261_nmibc_recurrence` and `gse176178_bladder_bcg_response` (GeneICL NMIBC siblings, other cohorts, not screened yet). External collections: GeneICL (n = 60).
- Better data: the same study's discovery cohort https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294703 (45 patients, same label) adds rows; UROMOL2021 (Lindskrog et al., Nat Commun 2021, 535 NMIBC with RNA-seq and recurrence; access not checked) is larger; the paper validates on six cohorts (n = 1,379), not identified here.
- Papers and pages: the BMC Med paper (abstract and GEO read); GeneICL 2026.
- Metric: the paper compares the index with the EORTC and EAU risk groups by "the area under the curve (AUC) and the concordance index" (abstract; HfRI AUC 0.736, EORTC 0.594), two side by side; GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `roc_auc`, which is the paper's AUC (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` (16 positives, about three per test fold, TP-5); the label counts recurrences without a fixed window, so short follow-up reads as No (USE-5); the EORTC recurrence score is a clinical score known at the decision (a feature, and a baseline to beat, TP-4); field names to repair; GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case + (the source names the decision), source + (BMC Med, GEO), shape 0 (94 patients), risk - (an open-window label) and - (few positives); never below 1.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE294705: high-frequency recurrence index in NMIBC after BCG: high-frequency recurrence index in NMIBC after BCG; binary; n=60 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
