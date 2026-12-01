---
unique_name: gse316750_prostate_bcr
name: 'GSE316750: biochemical recurrence after radical prostatectomy'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- Tiny Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2026'
collection_period: Nov 2013 - Oct 2015
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE316750
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE316nnn/GSE316750/suppl/GSE316750_Clinical_data.csv.gz
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of paired cancer and benign prostate tissue of 41 men (a Turku group) after radical prostatectomy, labelled by biochemical recurrence; the task is real, but 41 patients, five of the non-recurrent ones followed for under three years, and larger BCR cohorts exist.
- Source: Mathlin, ..., Elo, Poutanen (Turku), GEO GSE316750 "Individualized transcriptomic changes in malignant and benign prostate identify markers of disease recurrence", public 2026-05-26; no paper linked on GEO. As published: 82 samples (41 cancer, 41 benign) in an xlsx of raw data and `GSE316750_Clinical_data.csv.gz` (a preview, 2026-12-01): `id;bcr;Tissue;pN;GGG;Margin;PSA_original;PSA;RALP_date;bcr_date`; cancer samples: BCR 19, no BCR 22; surgery (`RALP_date`) 2013-11-13 to 2015-10-08; `bcr_date` is the recurrence or last follow-up date (non-recurrent follow-up 0.8 to 9.7 years, five under 2.5 years). GeneICL n = 41.
- Use case: after prostatectomy, the urologist decides on adjuvant or early salvage radiotherapy or the PSA follow-up schedule from the recurrence risk; the GEO summary aims at "early prediction of cancer aggressiveness"; fit approximate (open follow-up). Collection: patients operated over two years, the surgery date in the raw rows (`Samples: Over Time`, `Time: Dated`); BCR after a varying delay (`Target: Varying Delay`); two tissues per patient (`Entities: Recur`). Type Dated Event Log (a clinical set whose rows record a date, SPLIT-34 rule 3).
- Split: leaf L-FORCED.random likely: [LOG.meets] is later patients, [ORDER.order] yes (surgery date), [ORDER.windows] no (41 patients cannot hold three windows), [ORDER.exception] answered no, [FORCED.test] two years too short to read, [FORCED.reason], [FORCED.risk] no, [FORCED.groups] no repeated unit once only cancer tissue is kept; open: whether the curator retires it as too small for any honest split (L-FORCED.too-small).
- Siblings and duplicates: `gse54460_prostate_bcr` (the same task, another cohort, PROV-4: no duplicate); no other GSE316750 record. External collections: GeneICL (n = 41).
- Better data: TCGA-PRAD (TCGA Research Network, Cell 2015; GDC open expression; cBioPortal `prad_tcga`: BCR indicator for 431 patients, 58 recurrences), against 41 patients here; no record yet (grep PRAD).
- Papers and pages: GEO only; GeneICL 2026.
- Metric: none found (no paper; the GEO summary uses differential expression with ROTS); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` (19 recurrences, about four per test fold, TP-5); censoring: non-recurrent patients followed under a fixed horizon must be dropped (USE-5); `bcr_date` is the label's date and must not enter (LEAK-10); the benign samples make a second view of the same patient (keep cancer only or join as features); GGG, pN, margin and PSA are known after surgery and fine at this decision; GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case 0 (approximate), source 0 (GEO without a paper), shape 0 (41 patients), risk - (better data found, censoring).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE316750: biochemical recurrence after radical prostatectomy: biochemical recurrence after radical prostatectomy; binary; n=41 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
