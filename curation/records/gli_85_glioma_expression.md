---
unique_name: gli_85_glioma_expression
name: GLI_85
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
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.15329
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '? (2004)'
collection_period: 1996-2003
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Binary Classification
source_links:
- https://jundongl.github.io/scikit-feature/datasets.html
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4412
- https://doi.org/10.1158/0008-5472.CAN-04-0452
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 85 UCLA gliomas (74 patients) on HG-U133A, labelled by WHO grade III (26) or IV (59); a pathologist's grade is a real label, but predicting it from expression is far from how grading is done, the precedent `glioma_grading_clinical_and_mutation_features` was not shipped on that ground, and CGGA holds the task on about 1,000 gliomas.
- Source: Freije et al., "Gene expression profiling of gliomas strongly predicts survival", Cancer Res 64:6503-6510 (2004); GEO GSE4412 (submitted 2006-03-08), GEO DataSet GDS1975. GEO: "Transcriptional profiling has been applied to 85 gliomas from 74 patients"; "All patients undergoing surgical treatment at the University of California, Los Angeles for primary brain cancers between 1996 and 2003 were invited ... if their initial tumor was diagnosed as a grade III (n=24) or IV (n=50) glioma". As published: 85 tumours on HG-U133A (GPL96, 22,283 probes) and U133B (GPL97); GDS1975 subsets "grade III glioma" (26 samples) and "grade IV glioma" (59), and four histologies. scikit-feature's GLI_85 (85 x 22,283, 2 classes) is the U133A block with that grade label (26/59 match).
- Use case: the source's own aim is survival prediction and a "histology-independent classification" of high-grade gliomas; the grade itself is set by the neuropathologist on the slide (today with IDH and 1p/19q status). An expression grade predictor is a use case the curation wrote, fit approximate. Collection: patients operated 1996-2003, no date per sample (`Samples: Over Time`, `Time: Lost`); 85 tumours of 74 patients (`Entities: Recur`, recurrences); type Clinical Study.
- Split: Clinical study, [CLI.meets] later patients at the same clinic, [CLI.dated] no, [ORDER.order] no (no order in the release), Forced step: nothing measurable, no person's reason, so leaf L-FORCED.groups (Grouped · `ForcedGroupedFromTemporal`, whole patients held out); open: whether the GEO sample records name the patient of each recurrence (the scikit-feature cut has no patient id).
- Siblings and duplicates: `glioma_histology_expression` (this run, Nutt 2003, another glioma set, 50 x 4,434); `glioma_grading_clinical_and_mutation_features` (`No`, Lennart 2026-10-26: the grading use case "seems too far-fetched"); `glioblastoma`, `lgg_low_grade_glioma` (`No`, TCGA cuts). No other record of GSE4412. External collections: scikit-feature; TabOmics (arXiv 2611.15329); TabBioMed (arXiv 2611.23779, task #14, ROC AUC).
- Better data: the Chinese Glioma Genome Atlas (CGGA; Zhao et al., Genomics Proteomics Bioinformatics 2021, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8498921/): 1,018 glioma RNA-seq profiles (batches of 693 and 325) with WHO grade II-IV, histology, IDH and 1p/19q status and survival, against 85 tumours of 2004 here; same target (WHO grade) from the same kind of features.
- Papers and pages: the Cancer Res paper; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4412; scikit-feature (Li et al., ACM CSUR 2017).
- Metric: Freije et al. score survival groups, not a grade classifier; no grade metric found (paper abstract, GEO pages), so the fallback `roc_auc` (MET-8); TabBioMed uses ROC AUC too. Inputs: none.
- Risks for /add-dataset: the use case (the `glioma_grading_clinical_and_mutation_features` precedent, USE-2); `Too Small` (26 grade III tumours, TP-5); recurrences of one patient on both sides of a split (LEAK-17) without a patient id in the scikit-feature cut, so rebuild from GEO (PROV-2); the histologies (oligodendroglioma vs astrocytoma) nearly determine the grade groups; `Outdated` WHO 2000-era grading (SEL-18, a note).
- Priority: gap 0 (binary, medical), use case 0 (written by the curation; precedent against it), source + (Cancer Res paper, GEO), shape 0 (85 rows), risk - (better data found, `Too Small`).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329); item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- GLI_85: glioma tumour class; binary; 85 x 22,283; access: open; the paper's use: HDLSS (TabPFN-Wide selection of scikit-feature): stratified 3-fold CV x10, AUROC; TabOmics v2.5 x8 mean AUROC 0.943 over all 46 tasks (HDLSS: 6 wins / 5 losses vs TabPFN-3.5 x8); remarks: Tiny microarray.
- GLI_85: binary; 85 x 22283; domain transcriptomics. Gene expression dataset from scikit-feature (source: GLI_85.mat); access: open; the paper's use: TabBioMed task #14: 5-fold outer CV (paper default for n <= 500); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Freije et al. 2004 glioma (GSE4412), 85 x 22,283; tiny n.
