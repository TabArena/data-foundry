---
unique_name: breast_lesions_usg
name: BrEaST-Lesions_USG breast ultrasound
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
original_source: Other
year: '2024'
collection_period: 2019-2022
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10830496/
- https://doi.org/10.7937/9WKK-Q141
- https://doi.org/10.1038/s41597-024-02984-z
- '# the labels file (xlsx, 256 cases)'
- https://www.cancerimagingarchive.net/wp-content/uploads/BrEaST-Lesions-USG-clinical-data-Dec-15-2023.xlsx
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> 2nd Tier`, priority 1: every lesion verified (biopsy or two-year follow-up) and the full ultrasound BI-RADS lexicon with age, signs and symptoms, but only 256 cases and 98 cancers, and the read nearly decides the label: no cancer below BI-RADS 4a, the radiologist's "Suspicion of malignancy" covers all 98 cancers.
- Source: Pawłowska et al., "Curated benchmark dataset for ultrasound based breast lesion analysis", Sci Data 11:148, 2024 (PMC10830496); data on TCIA, Breast-Lesions-USG, doi 10.7937/9WKK-Q141, version 1 (2024-01-08), CC BY 4.0, open download. As published (labels xlsx previewed, 2026-11-30): 256 rows x 21 columns, one per patient and image: CaseID, image and mask file names, Pixel_size, Age, Tissue_composition, Signs, Symptoms (incl. family and personal history, HRT), Shape, Margin, Echogenicity, Posterior_features, Halo, Calcifications, Skin_thickening, Interpretation (the radiologist's impression, multi-label), BIRADS (1, 2, 3, 4a, 4b, 4c, 5), Verification, Diagnosis (histology), Classification (154 benign, 98 malignant, 4 normal). Age missing for 42, symptoms for 98.
- Verification: "Inclusion criteria were defined as female patients with tumor type confirmed by pathological diagnosis or over 2-year follow-up care"; 197 biopsies (99 benign, 98 malignant), 55 by follow-up (all benign); "In case of suspicion of malignancy, a core needle biopsy was performed". Every case has a verified outcome, but cases without either were left out.
- Read against label (preview): BI-RADS 2: 30 benign; 3: 37 benign; 4a: 43 benign, 1 malignant; 4b: 30, 16; 4c: 8, 41; 5: 6, 40. Interpretation "Suspicion of malignancy": 51 benign, 98 malignant; otherwise 103 benign, 0 malignant. The room left for a model is BI-RADS 4b-5 (about 140 cases).
- Use case: after the ultrasound read, a model refines the chance of malignancy from the BI-RADS category, the lexicon and the patient's data, to decide between biopsy and follow-up (the paper: "data-driven decision systems should be developed to support radiologists' diagnoses"; its listed uses are image models); fit approximate (lesions selected for verification and image quality, two Polish centres). The descriptors are radiologist readings, in scope as on `breast_cancer_prediction` (SEL-14). Collection: patients scanned 2019-2022, no date per row (`Time: Lost`); outcome after a biopsy or two years; one row per patient; type `Clinical Study`.
- Split: leaf L-PLACE.random (one place, the transfer untested) or the forced step, because the use case meets another clinic's or later patients (CLI.meets), the release names no centre ("the radiologist-medical center-patient linkage is removed", PLACE.several: no) and has one row per patient (PLACE.units: no); open: which of the two the use case is (no date or order, so later patients reach the forced step).
- Siblings and duplicates: `bus_bra_breast_ultrasound` (this run; ultrasound, no lexicon), `cbis_ddsm` (`TBD -> 2nd Tier`), `breast_cancer_prediction` (`No (Retired)`, `Trivial`), `embed_breast_imaging` (this run); no duplicate. External collections: none found.
- Better data: none found (quick look: the paper's Table 1 of public ultrasound sets, none of which carries the BI-RADS lexicon; BUS-BRA lacks it too). Found as better data for `cbis_ddsm`.
- Papers and pages: the Sci Data paper (read 2026-11-30), the TCIA collection page, the labels xlsx.
- Metric: none (a data descriptor, no baseline; MET-1), so the fallback `roc_auc`; log loss too, as the test against the read's category rates (TP-4); inputs none.
- Risks for /add-dataset: drop Interpretation or test it as part of the read (it holds "Suspicion of malignancy", the radiologist's call that sends to biopsy; USE-6 keeps the read, but TP-4 must beat it); Diagnosis and Verification leave (LEAK-10; follow-up verification is only for benign cases); the 4 normal cases leave; `Too Small` to check (98 cancers, about 20 per test fold, most in 4c-5); multi-label cells joined by '&'.
- Priority: gap 0, use case 0 (the source's uses are image models), source + (Sci Data, TCIA, CC BY 4.0), shape 0 (256 rows), risk - (the read and the interpretation nearly decide the label; tiny).

Found as better data for `cbis_ddsm` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's assessment as an input, an outcome checked independently of it). Not screened yet.
