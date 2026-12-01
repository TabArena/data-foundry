---
unique_name: glioma_histology_expression
name: GLIOMA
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
- 'Samples: Unknown'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2003'
collection_period: Unknown
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://jundongl.github.io/scikit-feature/datasets.html
- https://doi.org/10.1158/0008-5472.CAN-02-1755
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: Nutt et al. (2003), 50 malignant gliomas in four classes (classic and non-classic glioblastoma, classic and non-classic anaplastic oligodendroglioma) on about 12,000 genes, filtered to 4,434 in scikit-feature; a pathologist's histology read from the same specimen, the paper's own point is that expression predicts survival better than it, and 50 rows leave 7 in the smallest class.
- Source: Nutt et al., "Gene expression-based classification of malignant gliomas correlates better with survival than histological classification", Cancer Res 63(7):1602-1607 (2003, https://doi.org/10.1158/0008-5472.CAN-02-1755); abstract: expression "of approximately 12,000 genes in a set of 50 gliomas, 28 glioblastomas and 22 anaplastic oligodendrogliomas", the authors concluding that expression-based class prediction "classif[ies] diagnostically challenging malignant gliomas in a manner that better correlates with clinical outcome than does standard pathology" (as quoted in the PubMed abstract; full text not read here). scikit-feature's GLIOMA (https://jundongl.github.io/scikit-feature/datasets.html: 50 samples, 4,434 features, 4 classes, continuous) is that set, the class sizes (14, 7, 14 and 15 in the feature-selection literature) were not checked here; the GEO accession is not given by the benchmark.
- Use case: a neuropathologist is unsure between classic and non-classic histology of a high-grade glioma and asks for an expression profile; the source's aim was the molecular class that tracks survival, not to reproduce the histology label, so the written use case (reproduce the slide read) is the curation's, fit approximate. Collection: surgical gliomas of one study, no dates given (`Samples: Unknown`); 50 tumours, one array each as far as the abstract says; type `Clinical Study`.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] later patients at the same clinic, [CLI.dated] no, [ORDER.order] no, nothing measurable, no reason, [FORCED.groups] no (one array per patient assumed); open: the patient count per array, and whether a repeated-CV tier of 20 repeats is enough with 7 in the smallest class (TP-5, TP-8).
- Siblings and duplicates: `gli_85_glioma_expression` (this run, Freije 2004, another UCLA glioma set, `TBD -> 2nd Tier`, priority 1, `Too Small`); `glioma_grading_clinical_and_mutation_features` (`No`: grading use case "seems too far-fetched", Lennart 2026-10-26); `lung_cancer` (`No (Retired)`, USE-1: a label read from the specimen the features measure fits no decision, the same objection as here); `glioblastoma` and `lgg_low_grade_glioma` (`No`). No other record of Nutt or GSE for this study.
- Better data: the Chinese Glioma Genome Atlas, 1,018 glioma RNA-seq profiles with WHO grade, histology, IDH and 1p/19q status and survival (Zhao et al., Genomics Proteomics Bioinformatics 2021, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8498921/), as found for `gli_85_glioma_expression`; the same kind of target (glioma class) at 20 times the rows, but not this four-class histology, so it is the better data for the glioma-from-expression task, not for this label; no record of its own is known to this screener.
- Papers and pages: the Cancer Res paper; Li et al., "Feature Selection: A Data Perspective" (ACM CSUR 2017, scikit-feature); TabBioMed (arXiv 2611.23779).
- Metric: Nutt et al. score the agreement of the classifier with histology and survival (Kaplan-Meier curves), no classification metric found in the abstract (full text not read); TabBioMed's primary metric is log loss; the fallback holds (MET-8); inputs none.
- Risks for /add-dataset: `Too Small` (TP-5), the USE-1 precedent (histology from the same specimen), the microarray platform and the pre-2007 WHO grading of 2003 (`Outdated`, SEL-18, a note), the 4,434-gene filter was set on all samples by the scikit-feature authors (CLEAN-7, rebuild from the raw arrays if kept).
- Priority: gap 0 (multiclass medical, thin class but tiny), use case 0 (the curation's), source + (Cancer Res), shape - (50 rows), risk - (`Too Small`, USE-1 precedent).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- GLIOMA: multiclass (4 classes); 50 x 4434; domain transcriptomics. Gene expression dataset from scikit-feature (source: GLIOMA.mat); access: open; the paper's use: TabBioMed task #13: 5-fold outer CV (paper default for n <= 500); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Nutt et al. 2003 glioma subclasses (4 classes), 50 x 4,434; tiny n. Original GEO accession not given by the benchmark.
