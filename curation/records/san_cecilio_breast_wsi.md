---
unique_name: san_cecilio_breast_wsi
name: Hospital Universitario Clinico San Cecilio cohort
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Not Available (from Paper))
- Image
tags:
- AI-Filled (Verify)
- Clinical Study
collections:
- https://arxiv.org/abs/2611.19630
original_source: Other
year: '2026'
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

**Screening (AI, 2026-12-01):** `No` (`Image`, SEL-12; `Not Available (from Paper))`): 118 H&E whole-slide images of a Granada hospital, each chosen to show one breast lesion subtype, used only as an external test cohort; slide images, and not released.
- Source: Hernandez et al., "Where slide-level foundation-model classifiers fail on atypical breast lesions", arXiv 2611.19630 (2026; the Zotero item 41): "An independent cohort of 118 WSIs from the Hospital Universitario Clínico San Cecilio (Granada, Spain) was digitised under routine conditions on Philips Ultra Fast Scanners" (IC 38, PB 31, DCIS 15, N 11, ADH 11, UDH 8, atypical 3, FEA 1); Data availability: "cannot be made publicly available because of patient privacy and institutional data-sharing restrictions; de-identified data may be made available from the corresponding author upon reasonable request, subject to approval by the institutional ethics committee and a formal data transfer agreement".
- Use case: slide subtyping by a pathologist, an image task; even on request the data would be slides.
- Siblings and duplicates: no other record; from the same paper `bracs_breast_wsi_subtyping`, `histai_breast_wsi`, `spider_breast_patches` (image data, proposed `No`).
- Metric: not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 41: "Where slide-level foundation-model classifiers fail on atypical breast lesions" (https://arxiv.org/abs/2611.19630).
- Hospital Universitario Clinico San Cecilio cohort: single-subtype slides; 118 WSIs; access: not released; the paper's use: external test; remarks: Private, image data.
