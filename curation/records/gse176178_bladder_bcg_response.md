---
unique_name: gse176178_bladder_bcg_response
name: 'GSE176178: durable vs non-durable BCG response in early bladder cancer'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE176178
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE176nnn/GSE176178/suppl/GSE176178_RNA.featurecounts.txt.gz
- https://pubmed.ncbi.nlm.nih.gov/34430403/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: tumour RNA-seq of 40 high-grade T1 bladder cancers before induction BCG, labelled durable responder (17) or not (23), with age and sex; a real treatment-selection question on a handful of patients per fold.
- Source: Sanders, Frasier, ..., Clark (Atrium Health Levine Cancer Institute), "Genomic analysis of response to bacillus Calmette-Guérin (BCG) treatment in high-grade stage 1 bladder cancer patients", Translational Andrology and Urology 2021 (PMID 34430403, PMC8350238); GEO GSE176178, public 2021-06-05. As published: "Among 42 patients, the median follow-up was 51.7 months and 40.5% (n=17) were durable BCG responders" (abstract); 40 samples on GEO, one featureCounts table; characteristics: BCG response (Yes 17, No 23), age, gender.
- Use case: the urologist after transurethral resection who chooses BCG or early cystectomy: "no reliable predictive biomarkers currently exist to refine patient selection" (abstract); fit approximate (one centre, research RNA-seq; how "durable" is timed not read). Collection: patients treated over years, no date per row (Time: Lost); response read over a follow-up of varying length (Target: Varying Delay); type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`, one place) because a test meets other hospitals ([CLI.meets] another site), the data holds one centre and one tumour per patient ([PLACE.several] no, [PLACE.units] no); open: none.
- Siblings and duplicates: `gse294705_nmibc_bcg_recurrence` (GeneICL, recurrence index after BCG, 60 patients, another series), `gse154261_nmibc_recurrence` (24-month NMIBC recurrence); no other record holds GSE176178 (grep). External collections: GeneICL (task GSE176178, n = 40).
- Better data: none open found (a quick look: Robertson et al.'s pre-BCG cohorts of 132 and 151 tumours report RNA-seq, but no public accession was found; GSE185264 is NanoString).
- Papers and pages: Sanders et al. 2021; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` (17 durable responders, 3-4 per test fold of five; TP-5); the response definition and follow-up per patient are in the paper only (USE-5); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (approximate), source + (peer-reviewed paper, GEO), shape 0 (40 patients), risk - (few responders per fold, TP-5).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE176178: durable vs non-durable BCG response in early bladder cancer: durable vs non-durable BCG response in early bladder cancer; binary; n=40 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
