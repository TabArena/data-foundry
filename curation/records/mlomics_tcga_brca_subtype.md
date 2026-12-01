---
unique_name: mlomics_tcga_brca_subtype
name: MLOmics BRCA (mRNA, CNV, methylation, miRNA, combined) / MultiOmics_GS-BRCA / MultiOmics_GS-GBM
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.15329
- https://arxiv.org/abs/2611.23779
original_source: Github
year: '2024'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/chenzRG/Cancer-Multi-Omics-Benchmark
- https://arxiv.org/abs/2409.02143
- https://huggingface.co/datasets/AIBIC/MLOmics
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: TCGA BRCA subtypes from MLOmics whose label scheme the source never names; a likely `No` under SEL-4 if it is PAM50.
- Source: Yang et al., "MLOmics: Cancer multi-omics database for machine learning", Scientific Data 12 (2025), arXiv 2409.02143 (2024); data at https://github.com/chenzRG/Cancer-Multi-Omics-Benchmark and https://huggingface.co/datasets/AIBIC/MLOmics. As published: GS-BRCA, 671 TCGA patients, four omics blocks (mRNA, miRNA, methylation, CNV) at three scales (Original 18,206 / 345 / 19,049 / 19,533 features; Aligned; Top 5,000 / 200 / 5,000 / 5,000), one numeric label file. MLOmics: "Some subtypes have been well-studied in prior research and widely accepted as the golden standard. We re-label patient samples to support subtyping evaluation". The label file holds five unnamed classes of 353, 132, 113, 42 and 31 (read 2026-12-01), the PAM50 shape; CMGL (arXiv 2604.24201, Table 5) maps them to Luminal A, Basal-like, Normal-like, Luminal B and one non-PAM50 class.
- Use case: none the source names beyond benchmarking subtype classifiers; the subtype is assigned from the same expression by a centroid rule (SEL-4, SEL-5). Type Experimental Results (banked TCGA specimens).
- Split: leaf L-EXP.random (experimental results, no time, one patient per row); open: patient overlap with `brca_breast_cancer`.
- Siblings and duplicates: `brca_breast_cancer` (`No`, SEL-4, the Rappoport-Shamir TCGA BRCA cut with PAM50 labels, largely the same patients); `gse10893_breast_cancer_subtype` (`No`, SEL-4, PAM50); `coad_colon_adenocarcinoma` and `lgg_low_grade_glioma` (`No`, MLOmics releases retired for the all-patient z-scores and for faulty files); `mlomics_gbm_subtype` (this run; this record's name also bundles MultiOmics_GS-GBM, which is that record's data). External collections: TabOmics (arXiv 2611.15329), TabBioMed (arXiv 2611.23779, task #19).
- Papers and pages: the MLOmics paper; CMGL (arXiv 2604.24201).
- Fast reject refuted: a fast reject was proposed under `No Good Target / Scientific Discovery`, SEL-4, a likely No and refuted by the reject check, because: MLOmics never names the label scheme; the paper cites only 'a previous study' and calls its subtypes 'the true labels' (https://arxiv.org/html/2409.02143v3). Identifying the classes as PAM50 rests on class counts and a third-party mapping, a reading rather than the source's words.
- Metric: none found in the pages read, so the fallback.
- Risks for /add-dataset: name the label scheme from the cited previous study, the GitHub docs (https://github.com/chenzRG/Cancer-Multi-Omics-Benchmark) and the Hugging Face card; if it is PAM50, `No` per SEL-4 as `brca_breast_cancer`; check the all-patient z-scoring (rebuild from the GDC if unavoidable, PROV-13, as `coad_colon_adenocarcinoma`); check patient overlap with `brca_breast_cancer`.
- Priority: gap 0, use case -, source 0, shape - (omics wide), risk - (likely SEL-4).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329); item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- MLOmics BRCA (mRNA, CNV, methylation, miRNA, combined): molecular subtype; multiclass (5); 671 patients x 345-57,133 features per omics; access: open; the paper's use: MLOmics: stratified 5-fold, AUROC per omics (mRNA, CNV, methylation, miRNA, combined); 16 wins / 7 losses vs TabPFN-3.5 x8; remarks: TCGA via MLOmics release; one task per omics block, same patients and labels. No MLOmics record for this type (brca_breast_cancer / glioblastoma records are the Shamir cuts).
- MultiOmics_GS-BRCA: multiclass (5 classes); 671 x 15200; domain systems biology. MultiOmics dataset: GS-BRCA (Top/ omics + labels); access: open (CC-BY-4.0); the paper's use: TabBioMed task #19: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `brca_breast_cancer` ('No'); remarks: TCGA multi-omics (CNV, mRNA, miRNA, methylation) via MLOmics, 671 x 15,200; molecular subtype labels (derived from expression, possible circularity).
- MultiOmics_GS-GBM: multiclass (5 classes); 244 x 14640; domain systems biology. MultiOmics dataset: GS-GBM (Top/ omics + labels); access: open (CC-BY-4.0); the paper's use: TabBioMed task #20: 5-fold outer CV (paper default for n <= 500); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `glioblastoma` ('No'); remarks: TCGA multi-omics via MLOmics, 244 x 14,640; tiny n.
