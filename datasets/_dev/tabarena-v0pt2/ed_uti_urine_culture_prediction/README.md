---
report_format: data-foundry-report-v2
unique_name: ed_uti_urine_culture_prediction
container_format: 2
checksum: v2:5717c2dba89e949454ce57458bec2a9baad60ea3ad0c08bf5854e0d8b369c7f5
build:
  uuid: 01a272c1-1ecd-7a1c-8ee7-43f2b2d7e5a3
  checksum: v2:5717c2dba89e949454ce57458bec2a9baad60ea3ad0c08bf5854e0d8b369c7f5
  built_at: '2026-12-14T04:13:14+00:00'
  path: ed_uti_urine_culture_prediction/01a272c1-1ecd-7a1c-8ee7-43f2b2d7e5a3
  data_foundry_version: 0.0.5
  git_sha: 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
data:
  n_rows: 57861
  n_features: 177
  dtypes:
    category: 175
    float64: 2
    int64: 2
  n_test_dataset_rows: null
task:
  target: UCX_abnormal
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: UCX_abnormal
  time_on: visit_order
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 3200
  time_horizon_unit: steps
  time_gap: null
  time_gap_unit: null
  reason: 'Nine windows of 3,200 visits in the rebuilt order (`visit_order`), walking
    back from the newest; each trains

    on every earlier visit (50% to 94% of the rows, SPLIT-14), and nine windows match
    the 3 x 3 folds a random split

    of this size gets (SPLIT-15). The use case is the health system scoring its next
    visits with a model fit on its

    past ones: the paper says other institutions would "build their own models", and
    the release names no ED, so

    the step to another site cannot be tested. At about 2,000 kept visits a month,
    a window is about 5-7 weeks

    (ICD anchor / even volume); the windows hold 27% to 30% positive cultures against
    26-27% in training. They walk

    back contiguously from the newest because the 50% training floor confines the
    tests to the newest visits

    anyway: the nine windows cover about 12-14 months (about late May 2015 or March
    2015 to May 2016), every season

    once (SPLIT-12). The refit cadence (every 1-2 months) is assumed; the source gives
    none. No gap: the culture

    returns within 24-48 hours (paper, Introduction), about 130 visits, under 5% of
    a window, and the outcome

    horizon is fixed (SPLIT-10); a 200-visit gap (about three days) changes the ROC
    AUC by -0.0003 on average (at

    most 0.0013 in a window); the 130-180 cultures still pending at each window start
    are accepted: dropping the

    last 150 training rows changes the ROC AUC by -0.0004.

    The order is rebuilt (curation notes), so the windows count visits, not days,
    and a block boundary can be off by

    about a week. A change point in one block only, or at different relative positions
    in the two blocks, would

    overturn it (SPLIT-22). The dated check found none: the ICD-9 to ICD-10 switch
    (1 October 2015) shows in

    `UTI_diag` at 0.739 and 0.736 of the two blocks, and a GCS reporting change at
    0.802 and 0.803; this agrees

    with the order without proving it. Seasonal phases (shortness of breath and falls
    peak in winter, positive

    cultures in summer, a fever period of 11.5 months), two one-bin urobilinogen outages
    at the same positions in

    both blocks and the aligned RDW, Basophils and `ams` reporting steps back it too,
    and a sort by site or by

    patient is ruled out. The 0.96 correlation of the two blocks'' profiles is mostly
    trend (first differences -0.16

    to +0.19); the aligned steps tie the blocks. Patients cannot be identified (`PATID`
    does not key them), so a

    returning patient''s earlier visits may train a window that tests a later one,
    as when the health system scores

    a returning patient (USE-10). The source split visits at random 80/20 (its `split`
    column); the random folds

    cannot show the step forward.'
  n_train:
    min: 29061
    max: 54661
  n_test:
    min: 3200
    max: 3200
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# ed_uti_urine_culture_prediction

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `UCX_abnormal`, scored with `roc_auc` on temporal splits by `visit_order`. 57,861 rows and 177 features. Source: Other (2018).

Built as `01a272c1-1ecd-7a1c-8ee7-43f2b2d7e5a3` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will the urine culture of this emergency department visit come back positive?

**Use case.** When the urinalysis of an ED patient with a possible urinary tract infection returns and a urine culture is sent, before the provider records a diagnosis, the health system's model predicts the culture, to guide antibiotics before it returns one to two days later, the task of Taylor et al. (2018).

**One row.** One adult ED visit with a urine culture and a symptom that may come from a UTI, at four EDs of one US health system, 2013-2016, without the first quarter of the history, whose culture results are incomplete.

**Predicted.** Whether the culture grows more than 10^4 colony forming units (27% do).

**Known at prediction time.** The urinalysis, symptoms and exam findings, chief complaint, demographics and arrival mode, vitals and blood labs as five-level codes, past diagnoses and outpatient medication classes.

**What the test data stands for.** Nine windows of later visits in the file's order, which follows time, each trained on every earlier visit, as when the health system scores its next patients with a model fit on the past.

**Our changes to the source.** We drop the provider's diagnosis, as the paper did, the treatment, disposition and outpatient antibiotic columns, the four identical copies of each vital and the first 26% of the history; and rebuild the visit order from the file.

> **Use case fit: approximate (a stand-in with a known gap).** The visit order is rebuilt, not dated; vitals and labs ship only as the authors' k-means codes over all visits, of unknown reading time; there is no patient history (no key, no earlier cultures). A positive culture stands in for a UTI needing treatment, with an ambiguous threshold unit; collection method and pregnancy are not released. The cohort exists because a culture was sent, as in the use case.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/ed_uti_urine_culture_prediction.md`](../../../../curation/records/ed_uti_urine_culture_prediction.md)
- The original source: <https://doi.org/10.1371/journal.pone.0194085>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/ed_uti_urine_culture_prediction/`. To get them:

```text
The paper's supporting information on figshare (article 5959417, CC BY 4.0). The definition reads S1 File.csv;
S2 File.R (the authors' code) and S1/S2 Table.docx (variable list, UTI ICD codes) document it.

mkdir -p local-data-warehouse/ed_uti_urine_culture_prediction
cd local-data-warehouse/ed_uti_urine_culture_prediction
curl -L -o "S1 File.csv" https://ndownloader.figshare.com/files/10679215  # md5 0e51d504f41b15944a02a8fd5dd81a17
curl -L -o "S2 File.R" https://ndownloader.figshare.com/files/10679236
curl -L -o "S1 Table.docx" https://ndownloader.figshare.com/files/10679239
curl -L -o "S2 Table.docx" https://ndownloader.figshare.com/files/10679245
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/ed_uti_urine_culture_prediction   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/ed_uti_urine_culture_prediction   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1371/journal.pone.0194085 |
| year | 2018 |
| domain | medical & healthcare |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | taylor2018predicting |
| rows x columns | 57,861 x 179 |
| task.target | UCX_abnormal |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | UCX_abnormal |
| task.time_on | visit_order |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | Area under the ROC curve |
| reference | Taylor et al. 2018, PLOS ONE 13(3):e0194085, Methods, Model comparison/Analysis: 'We report the area under the curve (AUC) of the receiver operating characteristic (ROC) as the primary measure of model prediction.' |
| definition | Area under the ROC curve of the predicted probability of a positive urine culture |

<details>
<summary>Feature types: 165 categorical, 10 ordinal, 0 string, 0 datetime</summary>

- categorical (165): `ua_clarity`, `ua_color`, `ua_nitrite`, `ua_urobili`, `CVA_tenderness`, `abd_tenderness`, `abd_soft`, `abd_distended`, `abd_gaurding`, `abd_mass`, `abd_rebound`, `abd_rigidity`, `back_pain`, `fatigue`, `fever`, `vag_bleeding`, `vag_discharge`, `abd_distended2`, `abd_pain`, `gen_neg`, `pelvic_pain`, `alert`, `ams`, `weakness`, `oriented`, `psychiatric_confusion`, `flank_pain`, `dec_urine_vol`, `diff_urinating`, `dysuria`, `hematuria`, `polyuria`, `chief_complaint`, `gender`, `race`, `ethnicity`, `lang`, `maritalStatus`, `employStatus`, `insurance_status`, `arrival`, `Temp_First`, `HR_First`, `SBP_First`, `DBP_First`, `RR_First`, `O2_Sat_First`, `O2_Amount_First`, `O2_Dependency_First`, `GCS_First`, `Absolute_Lymphocyte_Count`, `Alanine_Aminotransferase`, `Alkaline_Phosphatase`, `ANC`, `Anion_Gap`, `Aspartate_Aminotransferase`, `Basophils`, `BUN`, `Calcium`, `Chloride`, `CO2`, `Creatinine`, `Eosinophils`, `Glucose`, `Hematocrit`, `Hemoglobin`, `Lymphocytes`, `MCH`, `MCHC`, `MCV`, `Monocytes`, `MPV`, `Neutrophils`, `Platelets`, `Potassium`, `RBC`, `RDW`, `Sodium`, `WBC`, `Abdominal_hernia`, `Abdominal_pain`, `Acute_and_unspecified_renal_failure`, `Anal_and_rectal_conditions`, `Calculus_of_urinary_tract`, `Cancer`, `Chronic_renal_failure`, `Congestive_heart_failure__nonhypertensive`, `Coronary_atherosclerosis_and_other_heart_disease`, `Delirium__dementia__and_amnestic_and_other_cognitive_disorders`, `Diabetes_mellitus_with_complications`, `Diabetes_mellitus_without_complication`, `Diabetes_or_abnormal_glucose_tolerance_complicating_pregnancy__childbirth__or_the_puerperium`, `Genitourinary_congenital_anomalies`, `Genitourinary_symptoms_and_ill_defined_conditions`, `Heart_valve_disorders`, `HIV_infection`, `Hodgkins_disease`, `Hyperplasia_of_prostate`, `Inflammatory_conditions_of_male_genital_organs`, `Leukemias`, `Maintenance_chemotherapy__radiotherapy`, `Menstrual_disorders`, `Nephritis__nephrosis__renal_sclerosis`, `Non_Hodgkins_lymphoma`, `Other_and_ill_defined_heart_disease`, `Other_female_genital_disorders`, `Other_male_genital_disorders`, `Other_non_epithelial_cancer_of_skin`, `Pancreatic_disorders__not_diabetes_`, `Paralysis`, `Parkinsons_disease`, `Poisoning_by_nonmedicinal_substances`, `Prolapse_of_female_genital_organs`, `Pulmonary_heart_disease`, `Screening_and_history_of_mental_health_and_substance_abuse_codes`, `Septicemia__except_in_labor_`, `Sexually_transmitted_infections__not_HIV_or_hepatitis_`, `Substance_related_disorders`, `Urinary_tract_infections`, `ANALGESIC_AND_ANTIHISTAMINE_COMBINATION`, `ANALGESICS`, `ANESTHETICS`, `ANTI_OBESITY_DRUGS`, `ANTIALLERGY`, `ANTIARTHRITICS`, `ANTIASTHMATICS`, `ANTICOAGULANTS`, `ANTIDOTES`, `ANTIFUNGALS`, `ANTIHISTAMINE_AND_DECONGESTANT_COMBINATION`, `ANTIHISTAMINES`, `ANTIHYPERGLYCEMICS`, `ANTINEOPLASTICS`, `ANTIPARKINSON_DRUGS`, `ANTIPLATELET_DRUGS`, `ANTIVIRALS`, `AUTONOMIC_DRUGS`, `BIOLOGICALS`, `BLOOD`, `CARDIAC_DRUGS`, `CARDIOVASCULAR`, `CNS_DRUGS`, `COLONY_STIMULATING_FACTORS`, `CONTRACEPTIVES`, `COUGH_COLD_PREPARATIONS`, `DIAGNOSTIC`, `DIURETICS`, `EENT_PREPS`, `ELECT_CALORIC_H2O`, `GASTROINTESTINAL`, `HERBALS`, `HORMONES`, `IMMUNOSUPPRESANT`, `INVESTIGATIONAL`, `MISCELLANEOUS_MEDICAL_SUPPLIES__DEVICES__NON_DRUG`, `MUSCLE_RELAXANTS`, `PRE_NATAL_VITAMINS`, `PSYCHOTHERAPEUTIC_DRUGS`, `SEDATIVE_HYPNOTICS`, `SKIN_PREPS`, `SMOKING_DETERRENTS`, `THYROID_PREPS`, `UNCLASSIFIED_DRUG_PRODUCTS`, `VITAMINS`, `UCX_abnormal`
- ordinal (10): `ua_bacteria (none < few < moderate < many < marked)`, `ua_bili (negative < small < moderate < large)`, `ua_blood (negative < small < moderate < large)`, `ua_epi (negative < small < moderate < large)`, `ua_glucose (negative < small < moderate < large)`, `ua_ketones (negative < small < moderate < large)`, `ua_leuk (negative < small < moderate < large)`, `ua_protein (negative < small < moderate < large)`, `ua_rbc (negative < small < moderate < large)`, `ua_wbc (negative < small < moderate < large)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{taylor2018predicting,
  title={Predicting urinary tract infections in the emergency department with machine learning},
  author={Taylor, R. Andrew and Moore, Christopher L. and Cheung, Kei-Hoi and Brandt, Cynthia},
  journal={PLOS ONE},
  volume={13},
  number={3},
  pages={e0194085},
  year={2018},
  doi={10.1371/journal.pone.0194085}
}
```

</details>

## Sample rows

The first 5 of 57,861 rows of the final frame (the oldest rows: the frame is sorted by `visit_order`); 12 of 179 columns, the target first. Cells are cut at 40 characters.

| UCX_abnormal | ua_bacteria | ua_bili | ua_blood | ua_clarity | ua_color | ua_epi | ua_glucose | ua_ketones | ua_leuk | ua_nitrite | ua_ph |
|---|---|---|---|---|---|---|---|---|---|---|---|
| no | few | negative | small | nan | yellow | small | negative | negative | small | negative | 8 |
| no | nan | negative | negative | clear | yellow | nan | negative | negative | negative | negative | 7 |
| no | nan | negative | negative | clear | yellow | nan | negative | negative | negative | negative | 7.5 |
| no | moderate | negative | large | nan | orange | small | negative | small | moderate | positive | 5.5 |
| no | none | negative | small | clear | yellow | small | negative | negative | small | negative | 7 |

## Curation notes

We start with S1 File.csv, the paper's minimal data set (80,387 visits, 220 columns). The other three files of
the figshare article are documentation and are not read: S2 File.R (the authors' analysis code), S1 Table (the
variable list) and S2 Table (the ICD-9/10 codes that define a UTI diagnosis).

- Prediction point: the urinalysis result, with the culture sent and before the provider records a diagnosis or decides on antibiotics, the paper's task: it left out "Medications received during the ED visit and ED diagnosis ... to eliminate the influence of provider knowledge" and compared its models with the diagnosis afterwards; its R code drops `abx`, `dispo`, `UTI_diag` and `abxUTI` from the full model. `UTI_diag` (a UTI ICD code among the visit's ED diagnoses, S2 Table) is therefore no input (curator's decision, 2026-12-01; first kept as the input a correction task would hold). It adds nothing to the score once the urinalysis is in (LightGBM ROC AUC 0.887 with and without it, within about 0.002 in every window), and its coding changes inside the test period: at about 0.74 of each block, about two thirds along the kept order, it steps once in both blocks (rate 0.179 to 0.150 in training, 0.168 to 0.146 in validation; share of positive cultures coded 0.42 to 0.34 and 0.40 to 0.34; positive predictive value 0.64 to 0.67 and 0.65 to 0.69), while the culture and antibiotic rates change by under 4 points, against the diagnosis's fall (positives 0.267 to 0.290 and 0.255 to 0.293; `abx` 0.583 to 0.616 and 0.505 to 0.529): a coding change, not the patients, most likely the ICD-9 to ICD-10 switch of 1 October 2015 (S2 Table lists both code sets). In the kept rows 16.4% have a UTI diagnosis, 65.1% of them with a positive culture, against 20.1% of the rest.
- Dropped as the decision or after it (LEAK-10): `UTI_diag` (above), `abx` (antibiotics in the ED), `abxUTI` (UTI diagnosis or
  antibiotics: equals `UTI_diag` OR `abx` in every row), `alt_diag`, `dispo`, `disposition`, and the outpatient
  classes ANTIBIOTICS, ANTIINFECTIVES and ANTIINFECTIVES_MISCELLANEOUS: ANTIBIOTICS is Yes in 46.8% of visits
  with ED antibiotics against 1.4% without (1.9% against 0.1% and 3.0% against 0.1% for the other two), which a
  medication list taken before the visit would not show; it reads as this visit's prescription. ANTIBIOTICS
  also rises with ED antibiotics among admitted visits (odds ratio 27.9), so this visit's prescription is one
  of two readings for the three dropped classes. The other 45 outpatient classes stay. Potential leak, kept on
  purpose: their timing is not documented, and some rise with ED antibiotics beyond the rise in the class
  count (stratified by list length, ANESTHETICS odds ratio 1.48 / 1.32 and ANTIFUNGALS 1.47 / 1.62,
  discharged / admitted), so the list may hold some of this visit's discharge prescriptions; but the
  discharge-prescription signature was tested and is absent in the kept classes (odds ratios 0.9-1.5, against
  3.5-13.4 for the dropped three), and among discharged visits with ED antibiotics ANTIBIOTICS was Yes in only
  29.3% of those with a UTI diagnosis, so the list is no complete discharge record either. The list grows by
  1.4-2.6 classes with ED antibiotics, with no gain to the score: dropping all 45 leaves the nine-window ROC
  AUC at 0.887 (-0.0021 to +0.0003 per window).
- Dropped as no features (LEAK-33): `ID` (the row number), `split` (the paper's 80/20 split) and `PATID`.
  `PATID` does not identify patients: it rises with the row number (it falls once in 80,386 steps), and the
  visits sharing one are different people (gender agrees within 46% of the 13,891 PATIDs with several visits,
  race within 29%; the ages within one PATID span a median 30 years; PATID 31172 holds 66 consecutive rows aged
  18 to 94). Its count, 55,365, is the paper's patient count, but the column was sorted apart from the rows, so
  no patient key exists and repeat visits cannot be grouped.
- The file is in time order inside each `split` block (rows 1-64,310 training, then 16,077 validation),
  rebuilt as `visit_order` (SPLIT-22, `Time: Inferred`; no date in the release to check it against): changes
  in how the labs were reported show at the same relative position in both blocks (urobilinogen goes from 76%
  not reported to 1% at 4-6% of each block, the absolute lymphocyte count from always to 22% not reported,
  clarity starts to go unreported at 10-12%, the bacteria level "none" appears at 20%), the share with a past
  UTI diagnosis grows from 2.5% to 7.5% as the health record fills, and the profiles of the two blocks over 40
  bins correlate at 0.96 (positive culture, `UTI_diag`, GCS not reported). The paper split at random, so a
  position in either block stands for the same moment; `visit_order` interleaves them by relative position.
  It orders the split and is no input (`time_of="label"`, as fremtpl2's rebuilt blocks). Checked against a
  dated fact, the ICD-9 to ICD-10 switch of 1 October 2015 (about 0.795 of each block at an even volume
  over March 2013 to May 2016): `UTI_diag`, the one current-visit column built from ICD codes, has a single
  change point at 0.739 (training) and 0.736 (validation), with culture and antibiotic rates changing by
  under 4 points; GCS "not reported" steps from 0.58 to 0.69 at 0.802 and 0.803. Both steps fall at the same
  place in both blocks, which backs the alignment by relative position; the ICD step comes about 2.5 months
  early at an even volume, which a growing volume would explain. This agrees with the order and does not
  prove it. More that ties the blocks: seasonal phases (shortness of breath and falls peak in winter, positive
  cultures in summer, a fever period of 11.5 months); two one-bin urobilinogen outages at the same positions
  in both blocks; aligned reporting steps in RDW (not reported 0.11 to 0.29-0.30 at 0.46-0.48 of both
  blocks), Basophils (cluster 1 0.47 to 0.33 and cluster 3 0.21 to 0.34 at 0.60) and `ams` (below); a sort
  by site or by patient is ruled out. The RDW and Basophils steps fall in training only: reporting changes a
  deployed model meets. The 0.96 correlation is mostly trend (first differences -0.16 to +0.19); the aligned
  steps tie the blocks.
- Rows: the first 26% of each block dropped (20,902 visits): their culture results are incomplete (LEAK-25:
  "no event" mixed with "not recorded", recovered by dropping the rows located by position). Without a
  model: 19-73% of the nitrite-positive visits there are culture positive against 76-87% later, and 5-17% of
  all visits per 2% bin against 23-29% from 26% on, in both blocks. Trained on the second half of both blocks,
  LightGBM expects 16-25% positive per 2% bin there where the file records 5-18% (observed/expected
  0.25-0.73; 0.93-1.09 from 26% on). A small undercount remains just after the cut (observed/expected
  0.94-0.95 at 26-32% of the training blocks), so where to cut is a weighing call. In the first 15.7% of each
  block (10,101 + about 2,470 visits) `UTI_diag` is also a copy of `abx` (equal in every training row there)
  and `alt_diag` is 0: the paper's Table 3 counts 6,717 positive visits with a documented UTI diagnosis, which
  the file reaches (6,719) only without these rows, so there the diagnosis was not recorded (USE-7, while
  `UTI_diag` was an input). Run 2026-11-30. The early months of the extraction were not linked to the
  diagnosis and microbiology tables as the later ones were (an inference; the paper does not mention it). The
  paper's own figures reproduce only with these rows (18,284 positives; validation 1,616 / 1,712 diagnosed,
  99.6% / 98.9% given antibiotics; History of UTI 2,764 / 2,025); only Table 3's diagnosis row matches the cut
  file, so the defect sits in the authors' analysis data. Measured on the nine windows (LightGBM): kept, the
  defective rows only lower the score (log loss 0.3699 with every row, 0.3645 from 15.7%, 0.3622 from 26%,
  0.3630 from 32%), a cost of 3% of the inputs' gain over the class share (0.6011); they are recognisable from
  the inputs (early against later at ROC AUC 0.87), but no test visit is early, so a model cannot profit from
  them.
- Exact duplicate rows (every column but `ID`, `PATID` and `split`) dropped, keeping the first: 1,624 of the
  kept rows; 69% of the duplicate sets in the full file are adjacent rows, a collection artefact (LEAK-18,
  LEAK-16). 113 sets of identical inputs with both labels (226 rows) stay.
- Vitals: the First, Last, Max, Min and Mean columns of each vital are identical in every row, as are
  O2_Dependency_First/Last and GCS_First/Last, so only `*_First` ships. Which reading the values hold cannot
  be told; the paper says only that inputs were "data available during the ED visit until the time of
  admission or discharge". Potential leak, kept on purpose: a vital or lab taken after the diagnosis.
- Vitals and blood labs are released as k-means clusters (k = 5) of the values plus "not recorded" (paper,
  Data preprocessing). Potential leak, kept on purpose: the authors fit the clusters over all visits, so the
  cluster edges include our test windows (a weak transductive step, LEAK-30); the raw values are not
  released. Kept as bioresponse, taiwanese_bankruptcy and cooking_time (Lennart, 2026-10-19). The cluster labels are not in value order (temperature: fever in 81% of cluster
  3, 53% of cluster 2, 15% of 1, 6-7% of 4 and 5), so they ship as unordered categories (CLEAN-14).
- "not_reported" means not recorded and becomes missing (CLEAN-10); a missing value keeps the information the
  paper wanted from it. Five exam flags ship as present-only, "1" or "not documented": `abd_soft`, `gen_neg`,
  `alert` and `oriented` hold only "1" or "not_reported", so there the code is the flag's other state; the
  altered-mental-status flag `ams` also held a documented "0", but the "0" stops being recorded at 0.84-0.86
  of both blocks, inside the newest test windows ("0" 0.05-0.06 of visits to 0.00-0.01, "not_reported" 0.87
  to 0.95, "1" steady at 0.05-0.06), so its "0" joins "not documented" (curator's decision, 2026-12-01).
  The registration codes "Unknown" (race, ethnicity, marital status, employment) and "Patient Refused"
  (race, ethnicity) only mean the value is unknown and become missing too (CLEAN-10, as anes_voting_2026).
  Ten urinalysis
  grades ship as ordered categories in their scale's order (`ORDINAL_LEVELS`: bacteria none to marked, the
  others negative, small, moderate, large; CLEAN-14), and "other", outside the scale, is missing (999 rows of
  `ua_blood` in the file, 17-150 elsewhere; what it held is not documented); the 15 ketone results "4+" join
  "large", the top of the scale. `ua_nitrite` is nominal, and its "other" (150 rows in the file, 106 kept) is
  missing too, as in the grades. `ua_ph` ships as a number ("other" is missing); `ua_spec_grav` outside
  1.000-1.060 (199 rows in the file, from 0.018 to 5.5) is impossible and becomes missing (CLEAN-11).
- In 724 kept visits (1.3%) every registration field is missing at once (gender, race, ethnicity, language,
  marital status, employment, insurance): a failed join, spread over the history, 21.0% positive against
  27.5%. Kept as missing (CLEAN-10).
- Past diagnoses and outpatient medication classes fill over the history as the health record grows (a past
  UTI diagnosis in 2.5% of the first visits, 7.5% of the last); the check's rarer-value shifts
  (`Diabetes_mellitus_with_complications`, `SMOKING_DETERRENTS`, `IMMUNOSUPPRESANT`, the mental health
  history) are that filling, which the health system's next visits share. Kept.
- What carries the signal (untuned LightGBM on the nine windows, run 2026-11-30, with `UTI_diag` then an input): ROC AUC 0.887 (0.875-0.894)
  against 0.645 for the diagnosis's training rates, log loss 29-36% lower in all nine windows; the urinalysis
  alone 0.879; without `UTI_diag` 0.887 (within about 0.002 in every window); without the vitals and blood labs
  0.886 (log loss 0.0006 better to 0.0046 worse). Within each diagnosis group the model ranks at 0.849 (UTI
  diagnosis) and 0.863 (none). The paper's XGBoost reached 0.904 on its random 80/20 split without the
  diagnosis but with `alt_diag`, the disposition and the outpatient anti-infective classes, which we drop as
  the decision or after it: not like for like (TP-11); it was also measured on the defective rows.
- Published urinalysis rules, unfitted (TP-4), on the same nine windows (mean, min-max; log loss from each
  rule cell's training rate; run 2026-11-30): LightGBM beats every rule in every window.

| Rule | ROC AUC | Log loss | LightGBM log loss lower by |
|---|---|---|---|
| Nitrite positive | 0.642 (0.628-0.650) | 0.525 | 27-32% |
| Leukocyte esterase positive | 0.736 (0.721-0.748) | 0.502 | 25-30% |
| Nitrite or leukocyte esterase positive (sensitivity 0.86, specificity 0.63) | 0.747 (0.734-0.757) | 0.490 | 23-28% |
| Nitrite and leukocyte esterase positive | 0.630 (0.620-0.639) | 0.531 | 28-33% |
| Leukocyte esterase grade + 3 x nitrite (ranked) | 0.815 (0.807-0.825) | 0.445 | 16-20% |
| Positive rate of training | | 0.601 | |
| LightGBM, all features | 0.887 (0.875-0.894) | 0.363 | |

- Target: `UCX_abnormal` (yes/no). Methods: ">10^4 colony forming units (CFU)/high powered field (HPF)";
  Limitations: "Our choice of 10^4 cfu/mL". A culture count is per mL and HPF is a microscopy unit, so the
  threshold is read as 10^4 cfu/mL. "Mixed flora results were only considered positive if there was the
  presence of Escherichia coli." A positive culture stands in for a UTI that needs treatment: in this sick
  cohort (45% admitted) some positives are asymptomatic bacteriuria or contamination (USE-5). The collection
  method (clean catch or catheter), pregnancy and earlier cultures, which the provider holds, are not in the
  release.

## Splits

Expanding-window temporal splits: 9 test window(s) of 3200 rows, walking back from the newest data, newest first; train is all earlier data. The test windows by `visit_order`, as listed: 56185 to 59484 (3,200 test, 54,661 train rows); 52890 to 56184 (3,200 test, 51,461 train rows); 49598 to 52889 (3,200 test, 48,261 train rows); 46308 to 49597 (3,200 test, 45,061 train rows); 43020 to 46307 (3,200 test, 41,861 train rows); 39741 to 43019 (3,200 test, 38,661 train rows); 36435 to 39740 (3,200 test, 35,461 train rows); 33165 to 36434 (3,200 test, 32,261 train rows); 29882 to 33164 (3,200 test, 29,061 train rows).

Nine windows of 3,200 visits in the rebuilt order (`visit_order`), walking back from the newest; each trains
on every earlier visit (50% to 94% of the rows, SPLIT-14), and nine windows match the 3 x 3 folds a random split
of this size gets (SPLIT-15). The use case is the health system scoring its next visits with a model fit on its
past ones: the paper says other institutions would "build their own models", and the release names no ED, so
the step to another site cannot be tested. At about 2,000 kept visits a month, a window is about 5-7 weeks
(ICD anchor / even volume); the windows hold 27% to 30% positive cultures against 26-27% in training. They walk
back contiguously from the newest because the 50% training floor confines the tests to the newest visits
anyway: the nine windows cover about 12-14 months (about late May 2015 or March 2015 to May 2016), every season
once (SPLIT-12). The refit cadence (every 1-2 months) is assumed; the source gives none. No gap: the culture
returns within 24-48 hours (paper, Introduction), about 130 visits, under 5% of a window, and the outcome
horizon is fixed (SPLIT-10); a 200-visit gap (about three days) changes the ROC AUC by -0.0003 on average (at
most 0.0013 in a window); the 130-180 cultures still pending at each window start are accepted: dropping the
last 150 training rows changes the ROC AUC by -0.0004.
The order is rebuilt (curation notes), so the windows count visits, not days, and a block boundary can be off by
about a week. A change point in one block only, or at different relative positions in the two blocks, would
overturn it (SPLIT-22). The dated check found none: the ICD-9 to ICD-10 switch (1 October 2015) shows in
`UTI_diag` at 0.739 and 0.736 of the two blocks, and a GCS reporting change at 0.802 and 0.803; this agrees
with the order without proving it. Seasonal phases (shortness of breath and falls peak in winter, positive
cultures in summer, a fever period of 11.5 months), two one-bin urobilinogen outages at the same positions in
both blocks and the aligned RDW, Basophils and `ams` reporting steps back it too, and a sort by site or by
patient is ruled out. The 0.96 correlation of the two blocks' profiles is mostly trend (first differences -0.16
to +0.19); the aligned steps tie the blocks. Patients cannot be identified (`PATID` does not key them), so a
returning patient's earlier visits may train a window that tests a later one, as when the health system scores
a returning patient (USE-10). The source split visits at random 80/20 (its `split` column); the random folds
cannot show the step forward.

9 repeat(s) x 1 fold(s) with seed 4267; train 29,061 to 54,661 rows, test 3,200 rows. Prediction horizon: 3200 steps. The time column `visit_order` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 54661 | 3200 | 0 | 56184 | 56185 | 59484 |
| 1 | 0 | 51461 | 3200 | 0 | 52889 | 52890 | 56184 |
| 2 | 0 | 48261 | 3200 | 0 | 49597 | 49598 | 52889 |
| 3 | 0 | 45061 | 3200 | 0 | 46307 | 46308 | 49597 |
| 4 | 0 | 41861 | 3200 | 0 | 43019 | 43020 | 46307 |
| 5 | 0 | 38661 | 3200 | 0 | 39740 | 39741 | 43019 |
| 6 | 0 | 35461 | 3200 | 0 | 36434 | 36435 | 39740 |
| 7 | 0 | 32261 | 3200 | 0 | 33164 | 33165 | 36434 |
| 8 | 0 | 29061 | 3200 | 0 | 29881 | 29882 | 33164 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows ed_uti_urine_culture_prediction`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 56185 - 59484 | 3200 | 0.945 | yes 28.5% (about 911) | yes 27.5% (about 15,043) | 0.139 | Anion_Gap (0.14), MCHC (0.08), Sodium (0.07) | 0 |
| 1 | 52890 - 56184 | 3200 | 0.889 | yes 30.4% (about 974) | yes 27.2% (about 14,013) | 0.073 | MCHC (0.07), RDW (0.07), Anion_Gap (0.05) | 0 |
| 2 | 49598 - 52889 | 3200 | 0.834 | yes 28.3% (about 905) | yes 27.6% (about 13,310) | 0.081 | MCHC (0.08), RDW (0.07), Anion_Gap (0.06) | 0 |
| 3 | 46308 - 49597 | 3200 | 0.779 | yes 29.4% (about 942) | yes 27.1% (about 12,227) | 0.327 | ua_urobili (0.33), RDW (0.09), Anion_Gap (0.06) | 0 |
| 4 | 43020 - 46307 | 3200 | 0.723 | yes 29.9% (about 957) | yes 27.0% (about 11,296) | 0.101 | Anion_Gap (0.10), RDW (0.08), Basophils (0.06) | 0.0006 |
| 5 | 39741 - 43019 | 3200 | 0.668 | yes 28.4% (about 909) | yes 26.3% (about 10,176) | 0.109 | Anion_Gap (0.11), RDW (0.11), Basophils (0.07) | 0 |
| 6 | 36435 - 39740 | 3200 | 0.613 | yes 29.4% (about 940) | yes 26.5% (about 9,410) | 0.08 | Anion_Gap (0.08), Basophils (0.07), RDW (0.07) | 0 |
| 7 | 33165 - 36434 | 3200 | 0.558 | yes 27.3% (about 872) | yes 26.0% (about 8,401) | 0.115 | Basophils (0.11), Anion_Gap (0.11), RDW (0.08) | 0 |
| 8 | 29882 - 33164 | 3200 | 0.502 | yes 27.3% (about 875) | yes 26.2% (about 7,623) | 0.161 | Anion_Gap (0.16), Basophils (0.13), RDW (0.09) | 0 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 4 feature(s) mostly one value whose other values become much rarer or more common in a test window: `Diabetes_mellitus_with_complications` (r1f0 1.60% of the train rows other than No, 2.66% of the test rows); `Screening_and_history_of_mental_health_and_substance_abuse_codes` (r3f0 3.17% of the train rows other than No, 4.78% of the test rows); `SMOKING_DETERRENTS` (r3f0 1.98% of the train rows other than No, 3.00% of the test rows); `IMMUNOSUPPRESANT` (r6f0 1.94% of the train rows other than No, 2.97% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (179 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| polyuria | category | 53965 | 93.27 | 2 | 0, 1 |
| dec_urine_vol | category | 53098 | 91.77 | 2 | 0, 1 |
| pelvic_pain | category | 52779 | 91.22 | 2 | 0, 1 |
| abd_rigidity | category | 51839 | 89.59 | 2 | 0, 1 |
| O2_Amount_First | category | 51207 | 88.5 | 5 | 1, 2, 4, 3, 5 |
| abd_distended2 | category | 50351 | 87.02 | 2 | 0, 1 |
| diff_urinating | category | 48786 | 84.32 | 2 | 0, 1 |
| vag_discharge | category | 48766 | 84.28 | 2 | 0, 1 |
| vag_bleeding | category | 48040 | 83.03 | 2 | 0, 1 |
| CVA_tenderness | category | 47030 | 81.28 | 2 | 0, 1 |
| abd_mass | category | 46775 | 80.84 | 2 | 0, 1 |
| psychiatric_confusion | category | 46575 | 80.49 | 2 | 0, 1 |
| weakness | category | 43696 | 75.52 | 2 | 0, 1 |
| flank_pain | category | 41520 | 71.76 | 2 | 0, 1 |
| hematuria | category | 40545 | 70.07 | 2 | 0, 1 |
| fatigue | category | 37371 | 64.59 | 2 | 0, 1 |
| GCS_First | category | 35519 | 61.39 | 5 | 1, 2, 3, 5, 4 |
| back_pain | category | 35424 | 61.22 | 2 | 0, 1 |
| abd_gaurding | category | 28351 | 49 | 2 | 0, 1 |
| abd_rebound | category | 26487 | 45.78 | 2 | 0, 1 |
| dysuria | category | 24464 | 42.28 | 2 | 0, 1 |
| abd_distended | category | 23629 | 40.84 | 2 | 0, 1 |
| Absolute_Lymphocyte_Count | category | 21103 | 36.47 | 5 | 4, 3, 5, 1, 2 |
| Aspartate_Aminotransferase | category | 21100 | 36.47 | 5 | 1, 2, 5, 3, 4 |
| Neutrophils | category | 21094 | 36.46 | 5 | 5, 2, 4, 3, 1 |
| ua_bacteria | category | 20898 | 36.12 | 5 | few, none, moderate, many, marked |
| Alanine_Aminotransferase | category | 20724 | 35.82 | 5 | 2, 1, 4, 3, 5 |
| Alkaline_Phosphatase | category | 20636 | 35.66 | 5 | 2, 1, 5, 3, 4 |
| ua_epi | category | 19085 | 32.98 | 4 | small, moderate, negative, large |
| Eosinophils | category | 18617 | 32.18 | 5 | 3, 1, 4, 2, 5 |
| Monocytes | category | 18350 | 31.71 | 5 | 4, 2, 3, 5, 1 |
| Lymphocytes | category | 18277 | 31.59 | 5 | 4, 2, 5, 3, 1 |
| ANC | category | 17589 | 30.4 | 5 | 1, 5, 2, 3, 4 |
| ua_rbc | category | 16492 | 28.5 | 4 | small, moderate, large, negative |
| Basophils | category | 15623 | 27 | 5 | 1, 3, 4, 5, 2 |
| ua_wbc | category | 15089 | 26.08 | 4 | small, moderate, large, negative |
| RDW | category | 14480 | 25.03 | 5 | 5, 3, 1, 2, 4 |
| fever | category | 13242 | 22.89 | 2 | 0, 1 |
| ua_clarity | category | 12431 | 21.48 | 2 | clear, not_clear |
| abd_pain | category | 11190 | 19.34 | 2 | 1, 0 |
| Potassium | category | 8946 | 15.46 | 5 | 1, 2, 3, 4, 5 |
| Anion_Gap | category | 8331 | 14.4 | 5 | 3, 2, 4, 1, 5 |
| CO2 | category | 8328 | 14.39 | 5 | 2, 3, 4, 1, 5 |
| Glucose | category | 8322 | 14.38 | 5 | 1, 2, 3, 4, 5 |
| Creatinine | category | 8309 | 14.36 | 5 | 1, 3, 2, 4, 5 |
| BUN | category | 8304 | 14.35 | 5 | 3, 1, 2, 5, 4 |
| Chloride | category | 8286 | 14.32 | 5 | 3, 5, 2, 1, 4 |
| Sodium | category | 8287 | 14.32 | 5 | 2, 3, 1, 5, 4 |
| abd_tenderness | category | 8208 | 14.19 | 2 | 0, 1 |
| Calcium | category | 8103 | 14 | 5 | 2, 5, 1, 4, 3 |
| MPV | category | 7145 | 12.35 | 5 | 4, 3, 2, 5, 1 |
| Platelets | category | 7076 | 12.23 | 5 | 3, 4, 5, 1, 2 |
| MCH | category | 7013 | 12.12 | 5 | 1, 3, 4, 5, 2 |
| MCHC | category | 7014 | 12.12 | 5 | 2, 4, 1, 5, 3 |
| MCV | category | 7005 | 12.11 | 5 | 3, 1, 4, 5, 2 |
| RBC | category | 7007 | 12.11 | 5 | 1, 3, 2, 4, 5 |
| Hematocrit | category | 6998 | 12.09 | 5 | 3, 1, 2, 4, 5 |
| Hemoglobin | category | 6998 | 12.09 | 5 | 3, 1, 2, 4, 5 |
| WBC | category | 6998 | 12.09 | 5 | 1, 5, 2, 3, 4 |
| race | category | 1576 | 2.72 | 7 | White or Caucasian, Black or African American, Other, Hispanic/Latino, Asian, A… |

(119 more rows not shown)

</details>

### Target distribution

| UCX_abnormal | count | pct |
|---|---|---|
| no | 41969 | 72.53 |
| yes | 15892 | 27.47 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| ua_ph | 57773 | 6.31265 | 0.669913 | 5 | 9 |
| ua_spec_grav | 57736 | 1.01895 | 0.00867071 | 1 | 1.06 |
| age | 57861 | 54.2317 | 22.3189 | 18 | 109 |
| visit_order | 57861 | 29734.9 | 17164.7 | 0 | 59484 |

### Categorical features

<details>
<summary>Show the table (544 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ANALGESICS | 1 | Yes | 30212 | 52.21 |
| ANALGESICS | 2 | No | 27649 | 47.79 |
| ANALGESIC_AND_ANTIHISTAMINE_COMBINATION | 1 | No | 57700 | 99.72 |
| ANALGESIC_AND_ANTIHISTAMINE_COMBINATION | 2 | Yes | 161 | 0.28 |
| ANC | 1 | &lt;NA> | 17589 | 30.4 |
| ANC | 2 | 1 | 11548 | 19.96 |
| ANC | 3 | 5 | 10917 | 18.87 |
| ANC | 4 | 2 | 8936 | 15.44 |
| ANC | 5 | 3 | 6124 | 10.58 |
| ANESTHETICS | 1 | No | 52311 | 90.41 |
| ANESTHETICS | 2 | Yes | 5550 | 9.59 |
| ANTIALLERGY | 1 | No | 57855 | 99.99 |
| ANTIALLERGY | 2 | Yes | 6 | 0.01 |
| ANTIARTHRITICS | 1 | No | 42657 | 73.72 |
| ANTIARTHRITICS | 2 | Yes | 15204 | 26.28 |
| ANTIASTHMATICS | 1 | No | 44570 | 77.03 |
| ANTIASTHMATICS | 2 | Yes | 13291 | 22.97 |
| ANTICOAGULANTS | 1 | No | 51049 | 88.23 |
| ANTICOAGULANTS | 2 | Yes | 6812 | 11.77 |
| ANTIDOTES | 1 | No | 57640 | 99.62 |
| ANTIDOTES | 2 | Yes | 221 | 0.38 |
| ANTIFUNGALS | 1 | No | 51409 | 88.85 |
| ANTIFUNGALS | 2 | Yes | 6452 | 11.15 |
| ANTIHISTAMINES | 1 | No | 50352 | 87.02 |
| ANTIHISTAMINES | 2 | Yes | 7509 | 12.98 |
| ANTIHISTAMINE_AND_DECONGESTANT_COMBINATION | 1 | No | 57571 | 99.5 |
| ANTIHISTAMINE_AND_DECONGESTANT_COMBINATION | 2 | Yes | 290 | 0.5 |
| ANTIHYPERGLYCEMICS | 1 | No | 46503 | 80.37 |
| ANTIHYPERGLYCEMICS | 2 | Yes | 11358 | 19.63 |
| ANTINEOPLASTICS | 1 | No | 55350 | 95.66 |
| ANTINEOPLASTICS | 2 | Yes | 2511 | 4.34 |
| ANTIPARKINSON_DRUGS | 1 | No | 56090 | 96.94 |
| ANTIPARKINSON_DRUGS | 2 | Yes | 1771 | 3.06 |
| ANTIPLATELET_DRUGS | 1 | No | 54633 | 94.42 |
| ANTIPLATELET_DRUGS | 2 | Yes | 3228 | 5.58 |
| ANTIVIRALS | 1 | No | 55019 | 95.09 |
| ANTIVIRALS | 2 | Yes | 2842 | 4.91 |
| ANTI_OBESITY_DRUGS | 1 | No | 57758 | 99.82 |
| ANTI_OBESITY_DRUGS | 2 | Yes | 103 | 0.18 |
| AUTONOMIC_DRUGS | 1 | No | 54100 | 93.5 |
| AUTONOMIC_DRUGS | 2 | Yes | 3761 | 6.5 |
| Abdominal_hernia | 1 | No | 55886 | 96.59 |
| Abdominal_hernia | 2 | Yes | 1975 | 3.41 |
| Abdominal_pain | 1 | No | 57001 | 98.51 |
| Abdominal_pain | 2 | Yes | 860 | 1.49 |
| Absolute_Lymphocyte_Count | 1 | &lt;NA> | 21103 | 36.47 |
| Absolute_Lymphocyte_Count | 2 | 4 | 9671 | 16.71 |
| Absolute_Lymphocyte_Count | 3 | 3 | 8289 | 14.33 |
| Absolute_Lymphocyte_Count | 4 | 5 | 8274 | 14.3 |
| Absolute_Lymphocyte_Count | 5 | 1 | 7130 | 12.32 |
| Acute_and_unspecified_renal_failure | 1 | No | 57127 | 98.73 |
| Acute_and_unspecified_renal_failure | 2 | Yes | 734 | 1.27 |
| Alanine_Aminotransferase | 1 | &lt;NA> | 20724 | 35.82 |
| Alanine_Aminotransferase | 2 | 2 | 17096 | 29.55 |
| Alanine_Aminotransferase | 3 | 1 | 13080 | 22.61 |
| Alanine_Aminotransferase | 4 | 4 | 5192 | 8.97 |
| Alanine_Aminotransferase | 5 | 3 | 1447 | 2.5 |
| Alkaline_Phosphatase | 1 | &lt;NA> | 20636 | 35.66 |
| Alkaline_Phosphatase | 2 | 2 | 12983 | 22.44 |
| Alkaline_Phosphatase | 3 | 1 | 12868 | 22.24 |

(484 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a272c1-1ecd-7a1c-8ee7-43f2b2d7e5a3 |
| checksum | v2:5717c2dba89e949454ce57458bec2a9baad60ea3ad0c08bf5854e0d8b369c7f5 |
| built_at | 2026-12-14T04:13:14+00:00 |
| path | ed_uti_urine_culture_prediction/01a272c1-1ecd-7a1c-8ee7-43f2b2d7e5a3 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
