---
unique_name: spider_breast_patches
name: SPIDER breast patches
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
problem_type: Multiclass Classification
original_data_state: Other
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Image`, SEL-12): 92,892 annotated 224x224 H&E patches (with context, 984,924) from 921 breast whole-slide images in 18 tissue classes, for patch classifiers; image data, no table.
- Source: Nechaev, Pchelnikov and Ivanova, "SPIDER: A Comprehensive Multi-Organ Supervised Pathology Dataset and Baseline Models", arXiv 2503.02876 (March 2025); https://huggingface.co/datasets/histai/SPIDER-breast (gated, CC BY-NC 4.0, about 86 GB, slide-level train/test split).
- Use case: tissue-type recognition in a patch, an image task.
- Siblings and duplicates: no other record (grep on SPIDER); from the same paper `bracs_breast_wsi_subtyping`, `histai_breast_wsi`, `san_cecilio_breast_wsi` (image data, proposed `No`).
- Papers and pages: arXiv 2503.02876; Hernandez et al., arXiv 2611.19630 (2026; the Zotero item 41, auxiliary patch data).
- Metric: not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 41: "Where slide-level foundation-model classifiers fail on atypical breast lesions" (https://arxiv.org/abs/2611.19630).
- SPIDER breast patches: patch-level tissue classes; access: open under provider licence; the paper's use: auxiliary (patches); remarks: Image patches; not tabular.
