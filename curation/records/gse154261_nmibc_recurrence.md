---
unique_name: gse154261_nmibc_recurrence
name: 'GSE154261: 24-month recurrence of early-stage NMIBC'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2020'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE154261
- https://pubmed.ncbi.nlm.nih.gov/32684305/
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of 73 high-grade T1 bladder cancers treated with BCG (Northwestern) with recurrence and its time (31 recurrences), GeneICL's 24-month recurrence; a real BCG-or-cystectomy question, but tiny, and a much larger NMIBC cohort (UROMOL, 535) exists under controlled access.
- Source: Robertson, Groeneveld, ..., Castro and Meeks, "Identification of Differential Tumor Subtypes of T1 Bladder Cancer", Eur Urol 78(4):533-537, 2020 (doi 10.1016/j.eururo.2020.06.048, PMID 32684305; Northwestern University); GEO GSE154261 (public 2020-07-13; read counts and FPKM files with clinical info). As published (series matrix, read 2026-12-01): 99 samples "T1 high-grade NMIBC", 73 discovery with `months_follow_up`, `recurrence` (1: 31, 0: 42), `months_to_recurrence`, `recurrence_time_mo`, progression (9), maintenance BCG, reTUR, concurrent CIS, the paper's `consensus.cluster` (1-5) and `core.noncore`, all treated with BCG; 26 validation samples without outcome. GeneICL Table 3: "GSE154261 73 cls 24-month recurrence of early stage non-muscle-invasive bladder cancer". GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: after TUR, the urologist decides between BCG and early cystectomy for a T1 tumour (summary: "Particularly aggressive tumors could be treated with early cystectomy"); fit approximate (the patients all received BCG; recurrence, not progression, is the label). Collection: `Samples: Over Time`, `Time: Lost`, `Target: Varying Delay` (recurrence during follow-up); type `Clinical Study`.
- Split: leaf [L-FORCED.random] because [CLI.meets] later patients at the same clinic, [CLI.dated] no date, [ORDER.order] no recorded order, [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] for a person, [FORCED.groups] one row per patient; open: the person's calls.
- Siblings and duplicates: `gse176178_bladder_bcg_response` and `gse294705_nmibc_bcg_recurrence` (this run, GeneICL; BCG response in NMIBC, other cohorts: same task family, PROV-4, no duplicate), `arsenic_male_bladder` (another task); no other record holds GSE154261. External collections: GeneICL.
- Better data: UROMOL2021 (Lindskrog et al., Nat Commun 2021, PMC8052448): RNA-seq of 535 NMIBC patients with recurrence and progression follow-up, EGA EGAS00001004693 (dataset EGAD00001006656), controlled access (https://ega-archive.org/studies/EGAS00001004693); seven times the patients, all NMIBC stages, not all BCG-treated; no record.
- Papers and pages: Robertson et al. 2020 (and its 2022 erratum); GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper compares recurrence-free survival between subtypes (log-rank); GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `roc_auc` (MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` risk (24-month recurrences are fewer than 31, about 5 per fold; TP-5); the 24-month label drops patients censored before 24 months (USE-5); `consensus.cluster` and `core.noncore` are fitted on all samples and leave (LEAK-27, SEL-4); recurrence and progression times are outcomes (LEAK-10); the selection on TabPFN-3's score.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (approximate fit), source + (Eur Urol with GEO), shape 0 (73 patients), risk - (tiny; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE154261: 24-month recurrence of early-stage NMIBC: 24-month recurrence of early-stage NMIBC; binary; n=73 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
