---
unique_name: mlomics_gbm_subtype
name: MLOmics GBM (mRNA, CNV, methylation, miRNA, combined)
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
original_source: Github
year: '2024'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/chenzRG/Cancer-Multi-Omics-Benchmark
- https://arxiv.org/abs/2409.02143
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: TCGA GBM subtypes from MLOmics whose label scheme the source never names; a likely `No` under SEL-4 if it is the Verhaak/TCGA expression subtypes.
- Source: Yang et al., "MLOmics: Cancer multi-omics database for machine learning", Scientific Data 12 (2025), arXiv 2409.02143 (2024); data at https://github.com/chenzRG/Cancer-Multi-Omics-Benchmark and https://huggingface.co/datasets/AIBIC/MLOmics. As published: GS-GBM, 244 TCGA patients, four omics blocks (Original 17,539 mRNA / 308 miRNA / 19,031 methylation / 19,539 CNV features; Aligned; Top 5,000 / 200 / 5,000 / 5,000), one numeric label file with five unnamed classes of 74, 61, 46, 43 and 20 (read 2026-12-01). MLOmics: "Some subtypes have been well-studied in prior research and widely accepted as the golden standard. We re-label patient samples to support subtyping evaluation"; it does not name the scheme.
- Use case: none the source names beyond benchmarking subtype classifiers. Type Experimental Results (banked TCGA specimens).
- Split: leaf L-EXP.random (experimental results, no time); open: patient overlap with `glioblastoma`.
- Siblings and duplicates: `glioblastoma` (`No`, SEL-4: the TCGA 2013 expression subtype, the Rappoport-Shamir cut of largely the same patients); `lgg_low_grade_glioma` (`No`, the MLOmics GS-LGG release faulty); `coad_colon_adenocarcinoma` (`No`, the MLOmics z-scores); `mlomics_tcga_brca_subtype` (this run) also lists MultiOmics_GS-GBM, this record's data. External collections: TabOmics (arXiv 2611.15329), TabBioMed (arXiv 2611.23779, task #20).
- Papers and pages: the MLOmics paper.
- Fast reject refuted: a fast reject was proposed under `No Good Target / Scientific Discovery`, SEL-4, a likely No and refuted by the reject check, because: MLOmics never names the label scheme; the paper cites only 'a previous study' and calls its subtypes 'the true labels' (https://arxiv.org/html/2409.02143v3). Identifying the classes as a clustering scheme rests on class counts and a third-party mapping, a reading rather than the source's words.
- Metric: none found in the pages read, so the fallback.
- Risks for /add-dataset: name the label scheme from the cited previous study, the GitHub docs and the Hugging Face card; if it is the Verhaak/TCGA expression subtypes, `No` per SEL-4 as `glioblastoma`; check the all-patient z-scoring (PROV-13, as `coad_colon_adenocarcinoma`); check patient overlap with `glioblastoma`.
- Priority: gap 0, use case -, source 0, shape - (244 patients), risk - (likely SEL-4).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329).
- MLOmics GBM (mRNA, CNV, methylation, miRNA, combined): molecular subtype; multiclass (5); 244 patients x 308-56,417 features per omics; access: open; the paper's use: MLOmics: stratified 5-fold, AUROC per omics (mRNA, CNV, methylation, miRNA, combined); 16 wins / 7 losses vs TabPFN-3.5 x8; remarks: TCGA via MLOmics release; one task per omics block, same patients and labels. No MLOmics record for this type (brca_breast_cancer / glioblastoma records are the Shamir cuts).
