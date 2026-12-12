---
unique_name: bracs_breast_wsi_subtyping
name: BRACS (BReAst Carcinoma Subtyping)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Image
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
collections:
- https://arxiv.org/abs/2611.19630
original_source: Website
year: '2022'
collection_period: 2019-2020
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Other
source_links:
- https://www.bracs.icar.cnr.it/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Image`, SEL-12): 547 H&E whole-slide images and 4,539 regions of interest of 189 patients, labelled by three pathologists into seven breast lesion subtypes (normal to invasive carcinoma); the input is the slide image, where vision and pathology foundation models are the tool; no table ships.
- Source: Brancati, Anniciello, Pati et al., "BRACS: A Dataset for BReAst Carcinoma Subtyping in H&E Histology Images", Database 2022 (doi 10.1093/database/baac093; arXiv 2111.04740, Nov 2021); https://www.bracs.icar.cnr.it/: "A new dataset of hematoxylin and eosin histopathological images for automated detection/classification of breast tumors"; slides of patients treated 2019-2020 at IRCCS Fondazione G. Pascale, Naples; CC BY-NC 4.0, download after registration.
- Use case: a pathologist's slide subtyping (benign, atypical, malignant), an image task.
- Siblings and duplicates: no other record (grep on BRACS); from the same paper `histai_breast_wsi`, `san_cecilio_breast_wsi` and `spider_breast_patches` (all image data, proposed `No`). Precedent: `breast_w` (`No`, SEL-13: a pathologist's grades of a slide). External collections: none among the records.
- Papers and pages: Brancati et al. 2022; Hernandez et al., "Where slide-level foundation-model classifiers fail on atypical breast lesions", arXiv 2611.19630 (2026; the Zotero item 41: frozen-encoder slide features, patient-grouped CV, per-boundary AUC).
- Metric: not needed for a reject (the paper reports per-boundary AUC and F1).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 41: "Where slide-level foundation-model classifiers fail on atypical breast lesions" (https://arxiv.org/abs/2611.19630).
- BRACS (BReAst Carcinoma Subtyping): 7-class lesion subtype (benign, atypical, malignant) per whole-slide image; 547 WSIs; access: registration (unverified); the paper's use: patient-grouped CV (3 reps) and official split; four pathology foundation models + slide aggregators; per-boundary AUC, ADH F1 0.15-0.23; remarks: Image data (WSI) with frozen-encoder features; not tabular.
