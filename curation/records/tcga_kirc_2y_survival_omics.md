---
unique_name: tcga_kirc_2y_survival_omics
name: 'TCGA-KIRC (kidney renal clear cell carcinoma): 2-year OS and PFI from mRNA, miRNA or methylation'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Unknown'
- 'Target: Fixed Delay'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.10464
original_source: GOV Website
year: '2013'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://portal.gdc.cancer.gov/projects/TCGA-KIRC
- https://github.com/ai4pm/DA-ICL-Continuum
- https://arxiv.org/abs/2611.10464
- https://doi.org/10.1038/nature12222
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the open TCGA-KIRC tumour omics of clear-cell renal cell carcinoma (KIRC) patients with a 2-year survival label, a prognosis task of the kind clinicians know, but a re-labelling of a known cohort that a pan-cancer sibling already covers; only about 400 patients and 20 percent positives, near `Too Small` for a grouped fold.
- Source: the TCGA programme (NCI/NHGRI), first publication of the cohort 2013 (https://doi.org/10.1038/nature12222); the task is Li and Cui, "Beyond Discrete Ancestry Groups: Distribution-Aware In-Context Learning for Cancer Outcome Prediction Across the Genetic Ancestry Continuum", arXiv 2611.10464 (Nov 2026): overall survival (OS) and progression-free interval (PFI) under 2 years (patients censored before 730 days dropped), from mRNA, miRNA or methylation; as used there (per the extraction notes, PDF read by the extraction agent, not re-read here): OS 82/405 positives per total for mRNA, 78/377 miRNA, 81/404 methylation; PFI PFI 102/377, 96/349, 100/376. Omics are open on the GDC; the ancestry axis needs the controlled TCGA germline genotypes (dbGaP phs000178).
- Use case: an oncologist weighing treatment intensity at diagnosis from the tumour profile (prognosis at the primary diagnosis); the paper states no actor or decision (its aim is ancestry-continuum modelling), so fit approximate; collection: patients enrolled over years with the tumour profiled at surgery and follow-up to the event (`Samples: Unknown`, no per-patient date in the omics files; the GDC clinical table carries a year of diagnosis, not checked here), target known 2 years after diagnosis for the kept rows (`Target: Fixed Delay`), one row per patient; type `Clinical Study`.
- Split: leaf CLI.meets, then the Order and windows step (time key: an order rebuilt from case numbers or the diagnosis year, if the clinical table carries one) or the Place step for another site; open: whether the use case is later patients or another site or ancestry group (the paper scores AFR patients of a random 3-fold patient split, not a place or time split), whether the raw GDC clinical rows record a date per patient (then `Dated Event Log`), and the sample-collection site as a grouping key.
- Siblings and duplicates: `tcga_multiomics_pfi_survival` (PanCanAtlas, 11,160 patients, 33 types, a proposal for PFI survival: the pan-cancer version of this task), `tcga_brca_tumor_vs_normal_rnaseq` (`No`), `tcga_pancancer_tumor_type`; none holds the 2-year binarised OS or PFI of one cancer; `tcga_kidney_cancers` (`TBD -> 2nd Tier`) and `tcga_rcc_histology_reviewed`, other targets of the kidney cohorts. Two sibling records of this batch hold the same task for the other two cancers (`tcga_brca_2y_survival_omics`, `tcga_kirc_2y_survival_omics`, `tcga_ucec_2y_survival_omics`): the curator may prefer one pan-cancer record with the cancer type as a column. External collections: none (the paper's repository ai4pm/DA-ICL-Continuum holds code).
- Better data: none found (PanCanAtlas/TCGA-CDR, Liu et al. 2018, doi 10.1016/j.cell.2018.02.052, is the same cohort, harmonised endpoints, already `tcga_multiomics_pfi_survival`; METABRIC and other cohorts are older and not the same patients).
- Papers and pages: arXiv 2611.10464 (DA-ICL, TabPFN-based, best mean AUROC on 10 of 18 tasks, per the extraction); TCGA-CDR (Liu et al. 2018, Cell 173:400) for the endpoint definitions and the advice to use PFI over OS for some cancers.
- Metric: AUROC, the one metric of the paper (arXiv 2611.10464, results); one reported, not a ranked criterion; inputs none beyond the label, but the paper scores on the AFR patients of each fold, which needs the controlled ancestry PCs (MET-1, MET-5, MET-6).
- Risks for /add-dataset: rows censored before 730 days are dropped, which selects on the outcome and makes the positive rate depend on follow-up (SEL-6, SEL-7 style; the horizon label is a fixed delay); the paper fits PCA on the whole cohort (transductive, LEAK); omics are 20k-plus features, one block per task (mRNA, miRNA, methylation: three feature sets with different patient subsets); a PFI and an OS target on the same patients (SPLIT-33 group, one source cohort; do not ship both as independent tasks); the ancestry labels are controlled access; TCGA tumour-sample batches and tissue-source sites can leak into omics (batch effects).
- Priority: gap -, use case -, source +, shape - (about 400 patients) (risk -1: sibling pan-cancer record, censor-dropped label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 18: "Beyond Discrete Ancestry Groups: Distribution-Aware In-Context Learning for Cancer Outcome Prediction Across the Genetic Ancestry Continuum" (https://arxiv.org/abs/2611.10464).
- TCGA-KIRC (kidney renal clear cell carcinoma): 2-year OS and PFI from mRNA, miRNA or methylation: OS < 2 y and PFI < 2 y (censored-before-730-days dropped); binary; 6 tasks (2 endpoints x 3 omics); positives/total (mRNA, miRNA, meth): OS 82/405, 78/377, 81/404; PFI 102/377, 96/349, 100/376; access: open for omics and clinical (GDC); genotype data for the ancestry axis restricted (TCGA germline via dbGaP phs000178); the paper's use: 30 seeds of random 3-fold patient split, scored on AFR patients in the held-out fold; AUROC; omics PCA100 inputs, genotype PCA30 for ancestry; DA-ICL (TabPFN 2.6) best mean AUROC on 10 of 18 tasks; related records: `tcga_rcc_histology_reviewed`, `tcga_kidney_cancers` (TBD -> 2nd Tier); remarks: Records only cover other TCGA targets for this type (related, not same). Binarized survival with censored rows dropped; PCA fitted on the whole cohort (transductive). Ancestry PCs need controlled genotypes.
