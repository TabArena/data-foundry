---
unique_name: dutch_breast_cancer_gene_expression_dbcd
name: DBCD
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://people.cs.vt.edu/~reddy/
- https://github.com/ErikinBC/SurvSet
- https://dmkd.cs.vt.edu/projects/survival/data/
- https://doi.org/10.1056/NEJMoa021967
- https://doi.org/10.1002/sim.2353
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the 295 breast cancer patients of the Netherlands Cancer Institute's 70-gene signature cohort with 4,919 expression values and survival, as preprocessed by van Houwelingen et al. (2006); the full NKI-295 cohort, of which two records of this run are cuts, but gene columns without names in this copy, about 80 events, and much larger breast cancer cohorts with expression and survival exist.
- Source: van de Vijver, He, van't Veer et al., "A gene-expression signature as a predictor of survival in breast cancer", NEJM 347(25):1999-2009 (2002) (not read: 295 patients with primary breast cancer treated at the NKI); the preprocessed "Dutch Breast Cancer Data" of van Houwelingen, Bruinsma, Hart, van't Veer and Wessels, "Cross-validated Cox regression on microarray gene expression data", Stat Med 25(18):3201-3216 (2006) (not read), 4,919 genes. The copy SurvSet loads is `DBCD.csv` in Chandan Reddy's survival datasets (https://dmkd.cs.vt.edu/projects/survival/data/, `Gene_expression_data.zip` of 15 Jul 2017): preview 295 rows x 4,922 columns (time, event, a third column, then `A1` ... `A4919` without gene identifiers). Dening et al. count 73% censored (about 80 events).
- Use case: after surgery the oncologist estimates the patient's risk from the tumour's expression profile to decide on adjuvant chemotherapy, the decision the 70-gene signature (MammaPrint) serves in care; the source paper proposes the signature for that choice; fit approximate (overall survival here, distant metastasis for the signature). Collection `Samples: Over Time` (patients diagnosed over about a decade), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (no dates or order in the copy) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's call; the agent answers no) → FORCED.risk no → FORCED.groups no (one row per patient, no periods) → L-FORCED.random; open: FORCED.reason, and the events per test fold at a fixed horizon (TP-5).
- Siblings and duplicates: `nki_70_gene_breast_cancer` (penalized::nki70, 144 lymph-node-positive patients of the NKI cohort with 70 genes and clinical columns) and `vant_veer_breast_cancer_gene_expression` (Reddy's vdv.csv, 78 rows x 4,707 columns with gene accessions; van't Veer et al. 2002, whose patients partly re-enter the 295) are cuts of the same NKI cohorts: one of them should enter (PROV-6); DBCD holds the most patients, nki70 the gene names and clinical columns. Both are screened in later batches of this run. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), Reddy's datasets; the Bioconductor package breastCancerNKI to check as an origin with gene names.
- Better data: SCAN-B, GEO GSE96058 (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96058; Brueffer et al., JCO Precision Oncology 2018): RNA-seq of about 3,273 primary breast cancers of the Sweden Cancerome Analysis Network - Breast (2010-2013) with clinical data and overall survival; the same task with about 11 times the patients and gene names; no record of its own (grep GSE96058: only mentioned in `gse81538_breast_ki67`). Existing records of the task: `tcga_brca_2y_survival_omics` (`TBD -> 2nd Tier`, 2) and the METABRIC expression inside `survboard_expression_survival`.
- Papers and pages: van de Vijver et al. 2002; van Houwelingen et al. 2006; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none deliberate (van Houwelingen et al. tune and compare by the cross-validated partial likelihood, a methods criterion); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback `roc_auc` on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: anonymous gene columns, so rebuild from the origin with gene names (PROV-8, PROV-13); the NKI family of cuts (PROV-6); about 80 events (TP-5); part of the patients received adjuvant therapy, which changes the outcome (a note); p >> n (CLEAN-22).
- Priority: gap 0 (medical, binary are not thin), use case + (the adjuvant-therapy decision the source proposes the signature for), source + (an NEJM paper and a methods paper), shape - (295 patients), risk - (anonymous columns, a family of cuts; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- DBCD: survival (right-censored time-to-event); paper N=295, P=4912 after one-hot/filters, 73% censored; domain Omics; original: Dutch Breast Cancer Data, van Houwelingen et al. 2006 (the NKI 295 van de Vijver 2002 cohort), via C. Reddy; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n. Same patient pool as nki70 and vdv (NKI cohorts): duplicates across this suite.
