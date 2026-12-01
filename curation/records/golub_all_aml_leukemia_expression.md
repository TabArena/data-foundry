---
unique_name: golub_all_aml_leukemia_expression
name: ALLAML (Golub leukaemia) / ALLAML / leukemia (discretized ALLAML)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Too Small
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.15329
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '1999'
collection_period: Unknown
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Binary Classification
source_links:
- https://jundongl.github.io/scikit-feature/datasets.html
- https://doi.org/10.1126/science.286.5439.531
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: Golub's 72 acute leukaemias (47 ALL, 25 AML) on Hu6800 arrays, the textbook microarray demonstration; the diagnosis is real but almost certainly `Trivial` and `Too Small` (as `srbct_prediction`), and the MILE study holds leukaemia diagnosis from expression on 2,096 samples in 18 classes.
- Source: Golub et al., "Molecular classification of cancer: class discovery and class prediction by gene expression monitoring", Science 286:531-537 (1999) (https://doi.org/10.1126/science.286.5439.531). As published: 38 training and 34 independent bone-marrow and blood samples, 7,129 probes; scikit-feature's ALLAML (72 x 7,129, binary) is the joined set (its link points at a mirror, not the Broad's release). The `leukemia` set this record's name also lists (72 x 7,070, discretised, from the mRMR page) is the same patients: a processed copy, not a second dataset (PROV-5).
- Use case: a haematologist assigns an acute leukaemia to ALL or AML at diagnosis; the abstract presents a "generic approach to cancer classification" "applied to human acute leukemias as a test case". In practice the call is made by morphology and flow-cytometric immunophenotyping, so an expression classifier is a method demonstration; fit approximate. Collection: banked specimens measured once, no dates (`Samples: No Time Dimension`); type Experimental Results.
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] is a new patient and [EXP.repeated] is no; open: the source's independent set comes from other centres and includes blood samples and childhood AML, so whether the Place step applies (the 38/34 split).
- Siblings and duplicates: no other record of the Golub data (grep over curation/records/ by Golub, ALLAML, leukemia); `srbct_prediction` (`No`, `Trivial`, `Too Small`, Khan 2001) and `gcm_multiclass_cancer` (2nd Tier) are the small-microarray precedents. External collections: scikit-feature; TabOmics (arXiv 2611.15329); TabBioMed (arXiv 2611.23779, task #15, ROC AUC); many R packages.
- Better data: the MILE study stage 1 (GEO GSE13159, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE13159; Haferlach et al., J Clin Oncol 2010): "n=2,096 samples" from "11 participating centers in three continents", HG-U133 Plus 2.0, 18 leukaemia classes including ALL and AML subclasses, against 72 samples of 1999 here; the same diagnosis from the same kind of features.
- Papers and pages: the Science paper; scikit-feature (Li et al., ACM CSUR 2017).
- Metric: Golub et al. count correct calls with a prediction-strength cut-off (29 of 34 independent samples called strongly, all correct), a habit with no cost fixed (MET-6), so the fallback `roc_auc` (MET-8). Inputs: none.
- Risks for /add-dataset: `Trivial` (a handful of genes separate the classes; TP-4) and `Too Small` (25 AML, TP-5); the two published halves differ in tissue and centre (LEAK-30); the scikit-feature copy's preprocessing is not stated (PROV-2); `Outdated` 1999 arrays (SEL-18, a note).
- Priority: gap 0 (binary, medical), use case 0 (a method demonstration), source + (Science paper), shape 0 (72 rows), risk - (better data found, `Trivial` likely).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329); item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- ALLAML (Golub leukaemia): ALL vs AML; binary; 72 x 7,129; access: open; the paper's use: HDLSS (TabPFN-Wide selection of scikit-feature): stratified 3-fold CV x10, AUROC; TabOmics v2.5 x8 mean AUROC 0.943 over all 46 tasks (HDLSS: 6 wins / 5 losses vs TabPFN-3.5 x8); remarks: Classic tiny microarray set; same 72 patients as 'leukemia'.
- ALLAML: binary; 72 x 7129; domain transcriptomics. Gene expression dataset from scikit-feature (source: ALLAML.mat); access: open; the paper's use: TabBioMed task #15: 5-fold outer CV (paper default for n <= 500); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Golub et al. 1999 ALL vs AML microarray, 72 x 7,129; classic, tiny n.
- leukemia (discretized ALLAML): ALL vs AML; binary; 72 x 7,070; access: open; the paper's use: HDLSS (TabPFN-Wide selection of scikit-feature): stratified 3-fold CV x10, AUROC; TabOmics v2.5 x8 mean AUROC 0.943 over all 46 tasks (HDLSS: 6 wins / 5 losses vs TabPFN-3.5 x8); remarks: Same samples as ALLAML, discretized values: a duplicate.
