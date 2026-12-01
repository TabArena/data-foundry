---
unique_name: scan_b_breast_cancer_gse96058
name: SCAN-B breast cancer RNA-seq with survival (GSE96058)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Other
year: '2017'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96058
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: 3,273 prospectively collected primary breast cancers with RNA-seq, receptor and grade status, PAM50 subtype and overall survival, the largest public breast cohort of the records found for; several usable targets (ER, PgR, HER2, Ki67 status, grade, subtype, survival).
- Source: Brueffer et al. (Lund University, SCAN-B), "Clinical Value of RNA Sequencing-Based Classifiers for Prediction of the Five Conventional Breast Cancer Biomarkers: A Report From the Population-Based Multicenter Sweden Cancerome Analysis Network-Breast Initiative", JCO Precision Oncology 2020 (PMID 32913985; other PMIDs on the series: 32926574, 33937624, 35304506); GEO GSE96058 (submitted 2017-03-09, last update 2022-05-04; Illumina HiSeq 2000 and NextSeq 500). As published (GEO text and a sample read): 3,273 tumours with 136 technical replicates (3,409 samples), "a prospective population-based series" with a median follow-up of 52 months; per-sample `age at diagnosis`, `tumor size`, `lymph node status`, `er status`, `pgr status`, `her2 status`, `ki67 status`, `nhg`, `pam50 subtype`, `overall survival days` and `event`, `endocrine treated`, `chemo treated`, the classifiers' own predictions (`er prediction mgc` and others), `scan-b external id`; supplementary files: gene and transcript expression matrices (CSV). Raw reads are not public ("Due to the patient consent, Swedish law ...").
- Use case: for a new early breast cancer the clinician estimates a receptor or grade status (as a check on histopathology) or the survival risk from the tumour's RNA profile; fit direct for status checks (the paper's aim), approximate for survival. Collection: patients enrolled from 2010 in the Swedish SCAN-B initiative; no per-sample date in the series, but the accrual is sequential and the external id may follow it (`Samples: Over Time`, `Time: Lost`); survival after a varying delay (`Target: Varying Delay`); 136 samples are technical replicates of the same tumour (`Entities: Recur`). Type Clinical Study.
- Split: leaf L-FORCED.groups (Grouped · `ForcedGroupedFromTemporal`, the tumour with its replicates) because [CLI.meets] is later patients at the same clinics, [CLI.dated] no date, [ORDER.order] open, [FORCED.groups] yes (replicates); open: whether the external id gives a collection order (a rebuilt order, SPLIT-22), the hospital (multicentre, not in the fields).
- Siblings and duplicates: `gse81538_breast_ki67` (the same study's 405-patient training cohort, found for it; PROV-4: a part of the same programme, different samples), `gse1992_breast_cancer_gene_expression`, `gse3143_breast_cancer_gene_expression`, `gse4335_breast_cancer_gene_expression`, `dutch_breast_cancer_gene_expression_dbcd` (small older cohorts, found for them). No SCAN-B record before this one.
- Better data: found as better data for `gse1992_breast_cancer_gene_expression`, `gse3143_breast_cancer_gene_expression`, `gse4335_breast_cancer_gene_expression` and `dutch_breast_cancer_gene_expression_dbcd`.
- Papers and pages: Brueffer et al. 2020; the follow-up SCAN-B papers reduced the cohort to 3,217 after quality control (search result).
- Metric: none found on the GEO page; the paper evaluates agreement statistics (kappa, accuracy) and Kaplan-Meier and Cox survival analyses, several measures with no ranked one read, so the fallback `roc_auc` for a status (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the target choice; `er prediction mgc`-style columns are the paper's model outputs trained on the 405 cohort (not inputs, LEAK-10); `ki67 status` has missing values; the 136 replicates must stay with their tumour (LEAK-19); `endocrine treated` and `chemo treated` follow the diagnosis; the series' own expression is transformed per sample (no LEAK-30 on the matrix file, to check).
- Priority: gap 0, use case + (direct), source + (JCO Precision Oncology, SCAN-B), shape + (3,273 x 30k), risk - (target choice, replicates).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse1992_breast_cancer_gene_expression, gse3143_breast_cancer_gene_expression, gse4335_breast_cancer_gene_expression, dutch_breast_cancer_gene_expression_dbcd`: 3,273 patients (3,409 samples), Sweden 2010-2013, clinical status and overall survival (Brueffer et al. 2018); `gse81538_breast_ki67` is the same study's Ki67 cohort.
