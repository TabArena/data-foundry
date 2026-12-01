---
unique_name: histai_breast_wsi
name: HISTAI breast collection
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Image
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2611.19630
original_source: Other
year: '2025'
collection_period: Unknown
domain: medical & healthcare
problem_type: Other
original_data_state: Other
source_links:
- https://huggingface.co/histai
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Image`, SEL-12): the breast collection of the HISTAI whole-slide image archive (541 GB of slides with each case's pathology report in English); the paper's 517 cases are labelled from the report text by a rule-based reader; slide images and report text, no table.
- Source: Nechaev, Pchelnikov and Ivanova, "HISTAI: An Open-Source, Large-Scale Whole Slide Image Dataset for Computational Pathology", arXiv 2505.12120 (May 2025); https://huggingface.co/datasets/histai/HISTAI-breast (gated, CC BY-NC 4.0, 541 GB), metadata in histai/HISTAI-metadata.
- Use case: slide-level diagnosis from the image; an image task (the labels come from the report text).
- Siblings and duplicates: no other record (grep on HISTAI); from the same paper `bracs_breast_wsi_subtyping`, `san_cecilio_breast_wsi`, `spider_breast_patches` (image data, proposed `No`).
- Papers and pages: arXiv 2505.12120; Hernandez et al., arXiv 2611.19630 (2026; the Zotero item 41: external test, 517 cases with 581 slides, labels derived from the reports).
- Metric: not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 41: "Where slide-level foundation-model classifiers fail on atypical breast lesions" (https://arxiv.org/abs/2611.19630).
- HISTAI breast collection: case-level labels from pathology reports; 517 cases; access: open under provider licence (unverified); the paper's use: external test; malignant vs rest AUC fell from 0.95 to lower, triage specificity 0.22; remarks: Image data. Link from memory.
