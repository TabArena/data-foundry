---
unique_name: bus_bra_breast_ultrasound
name: BUS-BRA breast ultrasound
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Image
tags:
- AI-Filled (Verify)
source_links:
- https://zenodo.org/records/7730709
- https://doi.org/10.1002/mp.16812
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `No` (`Image`, SEL-12, SEL-13: an image database whose task is diagnosis on the image; geometric descriptors of the image stay image-derived): BUS-BRA is a breast ultrasound image set "for Assessing Computer-aided Diagnosis Systems"; without the image only the radiologist's BI-RADS category remains, so the image is the task.
- Source: Gómez-Flores et al., "BUS-BRA: A Breast Ultrasound Dataset for Assessing Computer-aided Diagnosis Systems", Medical Physics 2024 (https://doi.org/10.1002/mp.16812); data on Zenodo (https://zenodo.org/records/7730709, CC BY 4.0): "The BUS dataset contains biopsy-proven tumor cases and BI-RADS annotations in categories 2, 3, 4, and 5. In addition, the dataset also contains ground truth delineations that divide the BUS images into tumoral and normal regions." As published: 1,875 images of 1,064 patients; `bus_data.csv` has 16 columns: ID, Case, Histology, Pathology, BIRADS, Device, Width, Height, Side, HOB, K5B, K10B, HOP, K5P, K10P, BBOX (read inside the Zenodo archive, 2026-11-30).
- Why out: the source's task is diagnosis and segmentation on the images (SEL-8, SEL-12). The only reading is BIRADS (a valid input under SEL-14); Width, Height and BBOX describe the image file and the delineation box in pixels, with no pixel spacing across several devices (SEL-13); HOB to K10P are cross-validation fold assignments; Histology spells out the label. No lexicon descriptors, no age. BI-RADS against pathology (benign/malignant): 2: 552/10, 3: 432/31, 4: 280/413, 5: 4/153; what remains is the BI-RADS-only task retired today on `breast_cancer_prediction` (`Trivial`).
- Siblings and duplicates: found as better data for `cbis_ddsm` by the data scout of 2026-11-30 (a clinical decision correction task). Siblings: `breast_lesions_usg` (`TBD -> 2nd Tier`; ultrasound with the full BI-RADS lexicon, age and symptoms, every lesion verified: the better data for this use case), `cbis_ddsm`, `cmmd_mammography` (`No`, `Image`), `mammography` (`No`, `Image`), `breast_cancer_prediction` (`No (Retired)`, `Trivial`).
- Reject check (2026-11-30): upheld; `Image` follows from the source's own words, as on `cmmd_mammography`; `Trivial` would need a measured result and the curator's call.

Found as better data for `cbis_ddsm` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's assessment as an input, an outcome checked independently of it). Not screened yet.
