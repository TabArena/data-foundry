---
unique_name: cbis_ddsm
name: CBIS-DDSM
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Selection Bias
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Revised Later'
- Clinical Study
collections:
- MulTaBench
original_source: Other
year: '2016'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://doi.org/10.1038/sdata.2017.177
- https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset
- https://arxiv.org/abs/2605.10616
- https://doi.org/10.7937/K9/TCIA.2016.7O02S9CY
- https://huggingface.co/datasets/multabench/core-img-cls-cbis-ddsm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> 2nd Tier`, priority 1: re-screened on the curator's ask as a decision-correction task, malignancy from pathology with the radiologist's BI-RADS assessment and the per-lesion descriptors as inputs, `BENIGN_WITHOUT_CALLBACK` lesions dropped; it carries what `breast_cancer_prediction` lacked (the descriptors, and models that rank inside a category), but the source warns that the assessments were likely updated after more information, which may put the outcome into the main input.
- Source: CBIS-DDSM on TCIA (doi 10.7937/K9/TCIA.2016.7O02S9CY; CC BY 3.0, open download), Lee et al., Sci Data 4:170177, 2017: a curated subset of DDSM, "a collection of mammograms from the following sources: Massachusetts General Hospital, Wake Forest University School of Medicine, Sacred Heart Hospital, and Washington University of St Louis School of Medicine"; "It contains normal, benign, and malignant cases with verified pathology information". As published: case-description CSVs, mass and calcification apart, each split train/test; one row per image (the CC and MLO views of a lesion are two rows): 3,568 rows, 2,050 lesions, 1,566 patients; columns patient id, breast density, side, view, abnormality id, mass shape and margin or calcification type and distribution, BI-RADS assessment, pathology (`MALIGNANT`, `BENIGN`, `BENIGN_WITHOUT_CALLBACK`), subtlety, image paths. No site, scanner or date column.
- Task as tested (one-off test, 2026-11-30): 682 rows are `BENIGN_WITHOUT_CALLBACK`, 593 of them BI-RADS 2 and none BI-RADS 0; their label is the read itself (no work-up was ordered), so they leave. Kept: 2,886 rows, 1,457 malignant.
- Use case: after the screening read, a model refines the radiologist's BI-RADS category with the lesion descriptors, to decide between biopsy and short-interval follow-up (BI-RADS 3 and 4 above all); USE-6: the read is the radiologist's own estimate made before the pathology. Published post-read models of BI-RADS descriptors do this (Ayer et al. 2010, cited on `breast_cancer_prediction`), and the retirement of that dataset named the per-finding descriptors as what it lacked. Fit approximate: DDSM cases were picked as normal, benign or malignant (malignant rows are half of those kept; at BI-RADS 3, 47% of calcifications and 13% of masses are malignant, far above a screening population), so `Selection Bias` applies; and the assessment may not be the one made before the pathology (below). The descriptors are a radiologist's readings of the image, in scope as readings tabular models take (SEL-14, as on `breast_cancer_prediction`). Collection: film mammograms of patients who arrived over time at four sites, no date per row (`Time: Lost`); the pathology after a work-up of varying delay; patients recur (several lesions, two views each); type `Clinical Study`.
- Split: leaf L-PLACE.units (Grouped, `UnseenGroup` on the patient, the other site untested) because the use case meets another hospital's patients (CLI.meets), the CSVs name no site (PLACE.several: no) and a patient has several rows and the use case meets new patients (PLACE.units); open: whether the use case is instead the same clinics' later patients (CLI.dated: no date, then ORDER.order: no order, then the forced step, grouped by patient), and the source's own split, 20% of cases for testing "based on the BI-RADS category", to test first.
- Siblings and duplicates: `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30): the read matched the models on log loss, the label was found through the read, and only nine coarse risk factors remained inside a category; `bcsc_risk_estimation` (`Yes`; the risk before the read); `cmmd_mammography` (`No`; no BI-RADS reading ships); `mammography`, `breast_w` (`No`, image features). No duplicate. External collections: MulTaBench (density target, image-tabular).
- Better data: `embed_breast_imaging` (EMBED Open Data, Emory, Radiology: AI 2023; open 20% sample of 22,382 patients and 76,373 exams, 2013-2020, digital, one row per finding with BI-RADS, density and the mass and calcification lexicon): larger and newer, but pathology only for findings that were biopsied, the same selection as here; data use agreement. Every lesion verified, but ultrasound and small: `bus_bra_breast_ultrasound` (BUS-BRA, Zenodo 7730709, 2024; 1,064 patients, BI-RADS 2-5, all biopsy-proven, descriptors unconfirmed) and `breast_lesions_usg` (BrEaST-Lesions_USG, Sci Data 2024; 256 patients, BI-RADS lexicon, biopsy or follow-up). Found by the data scout of 2026-11-30.
- Papers and pages: Lee et al. 2017 (PMC5735920, read 2026-11-30): no benign-versus-malignant baseline, no statement of how each benign or malignant label was verified ("The details of data collection may be found at the primary DDSM website"; that site did not respond); the TCIA collection page.
- Metric: none for a tabular task (Lee et al. report segmentation Dice only), so the fallback `roc_auc` (MET-1, MET-5); log loss also reported, as the test of whether models beat the read's category rates (TP-4); inputs: the patient id, which ships, as the group.
- Evidence (one-off test, 2026-11-30): a baseline that predicts each BI-RADS category's training-fold malignancy rate against logistic regression, LightGBM and a random forest, 3 folds x 10 repeats, paired per fold, on the 2,886 rows: log loss 9-10% below the category rates (ahead on 29-30 of 30 folds); ROC AUC 0.84-0.85 against 0.75; ROC AUC within category 0.69-0.88 in BI-RADS 0, 3 and 4. Unlike `breast_cancer_prediction`, the models gain on log loss and rank inside the categories the follow-up leaves open. How much of the gain is the lesion type (calcification against mass) was not ablated.
- Risks for /add-dataset: Lee et al., Methods ("Standardized train/test splits"): "Note that many of the BI-RADS assessments likely were updated after additional information was gathered by the physician, as it is unconventional to subscribe BI-RADS 4 and 5 to screening images": if the work-up or pathology updated them, the main input carries the outcome (LEAK-10, USE-3; `Features: Revised Later`), and the source cannot say which rows; ablate the assessment (descriptors only against the read's rates) and look at BI-RADS 4-5 against 0-3; label verification undocumented (biopsy or follow-up; USE-5); one row per lesion, not per view (the two views share descriptors and label); mass and calcification columns differ (one table with blanks, or two tasks); case selection (`Selection Bias`); 1990s film era (`Outdated` as a note, SEL-18).
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case 0 (the source's use is image CAD; the decision-correction framing is the curation's), source + (TCIA and a Sci Data paper), shape + (2,050 lesions in 1,566 patients, mixed categorical and ordinal columns, grouped), risk - (assessments likely updated after more information, label verification undocumented), better data found - (EMBED).

**Screening (AI, 2026-10-31):** `TBD -> 2nd Tier`, priority 2: MulTaBench's target, breast density from the mass descriptors, is a reading no decision rests on; the source's own diagnosis label, biopsy-verified pathology from the BI-RADS descriptors, may be a tabular task under SEL-14 (`breast_cancer_prediction`), with the image dropped.
- Source: CBIS-DDSM on The Cancer Imaging Archive (https://doi.org/10.7937/K9/TCIA.2016.7O02S9CY, 2016): "an updated and standardized version of the Digital Database for Screening Mammography (DDSM)", "a subset of the DDSM data selected and curated by a trained mammographer"; paper Lee et al., "A curated mammography data set for use in computer-aided detection and diagnosis research", Sci Data 4:170177, 2017 (https://pmc.ncbi.nlm.nih.gov/articles/PMC5735920/): 753 calcification and 891 mass cases (Table 3: 970 mass and 1,045 calcification abnormalities); CSV columns patient id, breast density, side, view (CC or MLO), abnormality number, mass shape and margin, calcification type and distribution, BI-RADS assessment, pathology ("Benign, Benign without call-back, or Malignant"), subtlety ("Radiologists' rating of difficulty in viewing the abnormality in the image"), image paths; a 20% test split balanced by BI-RADS category. Mass and calcification cases are separate tables with different descriptor columns. As used by MulTaBench (core image-tabular; https://huggingface.co/datasets/multabench/core-img-cls-cbis-ddsm): 1,696 mass rows, one per image, so the CC and MLO views of one lesion are two rows with the same descriptors; target `breast_density` (4 classes); features side, view, abnormality id, mass shape, margins, assessment, pathology, subtlety and the crop.
- Use case: MulTaBench's density target has none: the radiologist reads density from the same mammogram at the same time as the mass descriptors. The source's diagnosis label fits a radiologist deciding on biopsy from the BI-RADS reading, as decision-support models on BI-RADS descriptors do; fit approximate (DDSM cases were selected as normal, benign and malignant, and the descriptors are readings of the image). Regime grouped by woman (1,566 participants per the TCIA page, several abnormalities each, two views per lesion).
- Siblings and duplicates: no duplicate (grep over the records for cbis, ddsm). Siblings: `breast_cancer_prediction` (`Yes`; CC 2026-10-15, Lennart: "The BI-RADS readings are valid tabular inputs: screening programmes run tabular risk models on them"), `bcsc_risk_estimation` (this run), `breast_w` (`No`, a pathologist's grades of a slide, SEL-13), `mammography` (`No`, `Image`), `cmmd_mammography` (this run, an image task). External collections: MulTaBench (core image-tabular).
- Better data: a candidate of the benchmark MulTaBench; no further search for this run's finds.
- Papers and pages: Lee et al. 2017 (above, read through PMC); the TCIA collection page; MulTaBench (https://arxiv.org/abs/2605.10616), Table 3, Table 11 (AUROC 0.858 frozen, 0.893 task-aware, for the density target).
- Metric: none found for a tabular task (Lee et al. release the data for the evaluation of image CADe and CADx systems; their baselines were not read; MulTaBench's AUROC is benchmark-wide and for density), so the fallback `roc_auc` for pathology (MET-1, MET-5); inputs none, the patient id ships as the group.
- Risks for /add-dataset: the target moves from MulTaBench's density to the source's pathology (USE-5, TP-7); the descriptors are a radiologist's reading of the image and stay in scope only under SEL-14, the open point as for `breast_w` (SEL-13); the BI-RADS assessment nearly decides the biopsy and so the label (TP-4: check the assessment alone); "Benign without call-back" as a class; one row per lesion rather than per view; the mass and calcification tables have different columns; DDSM's case selection (`Selection Bias`).
- Priority: gap 0 (medical & healthcare has 44 accepted datasets, binary is not thin), use case 0 (the source's use is image CAD), source + (a TCIA collection and a Sci Data paper), shape + (about 2,000 abnormalities in 1,566 women, mixed categorical and ordinal columns, grouped), risk - (the SEL-13 boundary, a re-framed target, the assessment as a near-label).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the benchmark MulTaBench (https://arxiv.org/abs/2605.10616).
- as published: 1,696 rows; 8 structured, 0 text, 1 image features (MulTaBench Table 3); target: BI-RADS breast density (4 classes).
- Why: Classify breast density of a cropped mammography mass from the crop and the lesion annotations
- Notes: Image-tabular: one image column per row (released as image files); out of scope for a tabular-only container unless the image is dropped or embedded. Lee et al. 2017 (TCIA doi 10.7937/K9/TCIA.2016.7O02S9CY). Structured features are radiologist annotations (shape, margins, assessment, pathology, subtlety).
