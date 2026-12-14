---
report_format: data-foundry-report-v2
unique_name: regensburg_pediatric_appendicitis
container_format: 2
checksum: v2:9c8080bfe7382618c8a2da9fec4e8596e1629a21f901472c325b5c45eb4959bd
build:
  uuid: 01a27285-7ff0-7380-a983-a33c127aa4af
  checksum: v2:9c8080bfe7382618c8a2da9fec4e8596e1629a21f901472c325b5c45eb4959bd
  built_at: '2026-12-14T03:08:01+00:00'
  path: regensburg_pediatric_appendicitis/01a27285-7ff0-7380-a983-a33c127aa4af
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
  n_rows: 763
  n_features: 47
  dtypes:
    category: 29
    float64: 16
    string: 3
  n_test_dataset_rows: null
task:
  target: Severity
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: iid
  stratify_on: Severity
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Tests stand for other

    children of the same hospital and years.

    The relation is measured stationary (StationaryRelation; Andrej, 2026-11-19):
    children are admitted over 2016-2021 and a deployed model scores

    later admissions, but the file has no dates. Only two periods can be told apart:
    ultrasound case numbers up to

    440 are 2016-2018 (every child also in the authors'' 2021 study of those years
    has a number up to 440), higher

    ones 2019-2021; within each period the numbers follow the children''s group, not
    the admission order (curation

    comments). Two periods give one test window, too few for a temporal split. The
    period matters: the complicated

    share rises from 12.0% to 18.8% (among operated children from 32% to 52%, with
    the share operated at 38% and

    36%), loss of appetite is recorded for 30% of the children in 2016-2018 and 77%
    later, and the features tell

    the two periods apart at ROC AUC 0.86. Against random splits of the same sizes,
    training on 2016-2018 and

    testing on 2019-2021 costs little in ranking and more in calibration: TabPFN 3.5
    ROC AUC 0.931 against 0.935

    and log loss 0.290 against 0.221; logistic regression 0.887 against 0.905 and
    0.377 against 0.265. The

    stationary-relation test on the two periods reads flat (Time basis line). Recover
    the admission dates if a later

    release has them.'
  n_train:
    min: 508
    max: 509
  n_test:
    min: 254
    max: 255
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions: []
---

# regensburg_pediatric_appendicitis

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `Severity`, scored with `roc_auc` on IID splits. 763 rows and 47 features. Source: Other (2023).

Built as `01a27285-7ff0-7380-a983-a33c127aa4af` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Does a child admitted with suspected appendicitis have a complicated appendicitis (gangrenous, perforated or abscessed)?

**Use case.** For example, a paediatric surgeon, at the admission of a child with suspected appendicitis and after the examination, blood tests and ultrasound, flags the children likely to have a complicated appendicitis, to operate on them urgently and plan their care.

**One row.** One child admitted with abdominal pain and suspected appendicitis to the Children's Hospital St. Hedwig in Regensburg, Germany, 2016-2021, who had an ultrasound (763 children).

**Predicted.** Whether the appendicitis was complicated (15.07%), as found in the tissue examination after surgery. Children treated without surgery count as uncomplicated (observed in hospital without antibiotics, they improved and did not come back), as do children without appendicitis.

**Known at prediction time.** Age, sex, height and weight, symptoms and examination signs, body temperature, blood tests, two clinical appendicitis scores, and the ultrasound findings (appendix diameter, free fluid, wall layers, perfusion, signs of perforation or abscess, and others).

**What the test data stands for.** Random children, so the test data stands for other children of the same hospital and years, not for later years: the file has no dates.

**Our changes to the source.** We keep the children who had an ultrasound; drop the diagnosis, the surgeon's management decision, the length of stay, the ultrasound case number, rebound tenderness on the right and the three urine tests; write age, BMI and the neutrophil share at the precision of the measured values; and write two free-text findings in one spelling.

> **Use case fit: approximate (a stand-in with a known gap).** The features are known at admission, but a complicated appendicitis is only confirmed in the tissue after surgery. This hospital operates 37% of these children; the others count as uncomplicated on follow-up, which can miss a few complicated cases among mild-looking children (at most 9 of the 82 with appendicitis, by a Düsseldorf model). At Düsseldorf, which operates 81%, the authors' models reach ROC AUC 0.75 against 0.90 here.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/regensburg_pediatric_appendicitis.md`](../../../../curation/records/regensburg_pediatric_appendicitis.md)
- The original source: <https://doi.org/10.5281/zenodo.7711412>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/regensburg_pediatric_appendicitis/`. To get them:

```text
We get the newest version of the tabular data from Zenodo.


wget https://zenodo.org/records/7711412/files/app_data.xlsx?download=1
mkdir -p local-data-warehouse/regensburg_pediatric_appendicitis && mv app_data.xlsx?download=1 local-data-warehouse/regensburg_pediatric_appendicitis/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/regensburg_pediatric_appendicitis   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/regensburg_pediatric_appendicitis   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.7711412 |
| year | 2023 |
| domain | medical & healthcare |
| license | CC-BY-NC-4.0 |
| data_tags | IID, StationaryRelation |
| reference | marcinkevivcs2024interpretable |
| rows x columns | 763 x 48 |
| task.target | Severity |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | iid |
| task.stratify_on | Severity |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Marcinkevics et al. 2024 report AUROC and AUPR side by side per target; neither is named as the criterion. roc_auc is the binary fallback. |

<details>
<summary>Feature types: 23 categorical, 6 ordinal, 3 string, 0 datetime</summary>

- categorical (23): `Sex`, `Migratory_Pain`, `Lower_Right_Abd_Pain`, `Contralateral_Rebound_Tenderness`, `Coughing_Pain`, `Psoas_Sign`, `Nausea`, `Loss_of_Appetite`, `Dysuria`, `Stool`, `Neutrophilia`, `Appendix_on_US`, `Free_Fluids`, `Target_Sign`, `Surrounding_Tissue_Reaction`, `Pathological_Lymph_Nodes`, `Bowel_Wall_Thickening`, `Ileus`, `Coprostasis`, `Meteorism`, `Enteritis`, `Conglomerate_of_Bowel_Loops`, `Severity`
- ordinal (6): `Peritonitis (no < local < generalized)`, `Appendicolith (no < suspected < yes)`, `Perforation (no < not excluded < suspected < yes)`, `Appendicular_Abscess (no < suspected < yes)`, `Appendix_Wall_Layers (intact < partially raised < raised)`, `Perfusion (no < hypoperfused < present < hyperperfused)`
- string (3): `Lymph_Nodes_Location`, `Abscess_Location`, `Gynecological_Findings`
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{marcinkevivcs2024interpretable,
  title={Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis},
  author={Marcinkevi{\v{c}}s, Ri{\v{c}}ards and Wolfertstetter, Patricia Reis and Klimiene, Ugne and Chin-Cheong, Kieran and Paschke, Alyssia and Zerres, Julia and Denzinger, Markus and Niederberger, David and Wellmann, Sven and Ozkan, Ece and others},
  journal={Medical image analysis},
  volume={91},
  pages={103042},
  year={2024},
  publisher={Elsevier}
}
```

</details>

## Sample rows

The first 5 of 763 rows of the final frame (random rows: the frame is shuffled); 12 of 48 columns, the target first. Cells are cut at 40 characters.

| Severity | Age | BMI | Sex | Height | Weight | Alvarado_Score | Paedriatic_Appendicitis_Score | Appendix_on_US | Appendix_Diameter | Migratory_Pain | Lower_Right_Abd_Pain |
|---|---|---|---|---|---|---|---|---|---|---|---|
| uncomplicated | 12.8 | 15.6 | male | 152 | 35.8 | 5 | 6 | yes | 6 | no | yes |
| uncomplicated | 13.89 | 26.8 | female | 158 | 67 | 4 | 6 | yes | 8.3 | no | yes |
| uncomplicated | 11.33 | 19 | female | 151.5 | 43.7 | 3 | 3 | no | nan | no | yes |
| uncomplicated | 9.58 | 15.2 | male | 146 | 32.4 | 4 | 6 | yes | 4.6 | no | yes |
| uncomplicated | 11.21 | 13.3 | female | 138 | 25.4 | 8 | 5 | yes | 4 | no | yes |

## Curation notes

We start with the tabular meta-data used in the paper. We create only one task out of the dataset using one of the three available classes. We note that the main use case of the paper was image-based modelling and comparing to tabular baselines with image-to-tabular-radiometric. The authors also published the tabular data, which we use here.

- The data first appeared on Zenodo (v1.0, 2023-02-23, five days before the paper's preprint), hence source
  Other; UCI 938 is a copy that names the Zenodo DOI as its source.
- Note, for this dataset is was hard to choose the label given the tabular data. We picked "Severity" in the end. "Diagnosis" is a noisy ground truth for all cases but the ones that had surgery. It was either deterministically determined by the AS score, or during surgery. "Management" reflects the decision and opinion of senior pediatric surgeon. Only "Severity" represents a ground truth as all cases that were server, were either clearly servery or did not even have appendicitis.
- How `Severity` is set: by the tissue examination after surgery for the 284 operated children (115
  complicated; 21 of them were operated after first being treated without surgery, 3 complicated). The 479
  children not operated were observed in hospital, with ultrasound and without antibiotics, and discharged once
  they improved (Marcinkevics et al. 2021, Front Pediatr 9:662183); they count as uncomplicated when they did
  not come back, as do children without appendicitis. We read this as an outcome, not as the surgeon's
  decision: a model of the decision to operate ranks the label at ROC AUC 0.904 because surgeons operate on
  the children who look severe. Follow-up was incomplete (61 of 86 such children with appendicitis reached in
  the 2021 study), so a few complicated cases may count as uncomplicated, all in one direction. A model
  trained on the Düsseldorf cohort of the same group (Marcinkevičs, Sokol et al. 2025, Front Pediatr
  13:1587488; every child with appendicitis but one operated, so nearly every label is a tissue examination)
  is calibrated there and on Regensburg's 2016-2018 operated children (46.7 complicated expected, 51 found),
  and expects 9.0 complicated among the 82 children with appendicitis not operated, 11.7 among the 183
  without appendicitis (TabPFN 3.5; logistic regression 8.1 and 8.7). Both are upper bounds: the model cannot
  see who improved under observation, and it overshoots for mild children (Düsseldorf's own rate among
  children without appendicitis, 2 of 71, gives about 5 of the 183).
- Leak check of the ultrasound signs closest to the label's definition (perforation, abscess and its location,
  conglomerate of bowel loops, ileus): TabPFN 3.5 reaches ROC AUC 0.935 without them and 0.939 with them
  (3-fold x 10), so they do not carry the score. This answers the earlier warning that some features might
  leak the severity.
- The data contains string data, but only for a very small number of patients and the text is often seemingly very useless. The features add most likely no value, but we keep them in for the pipeline/model to ignore if needed.
- We drop the few patients that did not have an ultrasound to avoid them being leaking due to missing features.
- Ordinal scales (2026-10-30, the curator's decisions of 2026-10-31 and 2026-11-01, CLEAN-14): 9 columns are ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`).
- `Appendix_Wall_Layers` (2026-10-31, CLEAN-14): the codebook's "regular / irregular" (Zenodo Data Summary); the
  labels translate the German record of the 2021 release (intact = intakt, raised = aufgehoben, the layering
  lost; partially raised = partly lost), so intact < partially raised < raised. `upset` (1 child) is irregular
  in the authors' code but of unknown degree: missing.
- `Perfusion` (2026-10-31, CLEAN-14): the codebook's scale is the amount of blood flow (unremarkable /
  hypoperfused / hyperperfused), but this file has no `unremarkable`: the 16 children linked to the 2021
  release with `unremarkable` are blank here, so a blank also means unremarkable. `no` (no flow, 3 children)
  and `present` (flow without a grade, 1) are not in the codebook; ordered by flow as no < hypoperfused <
  present < hyperperfused, `present`'s place is our reading (the authors' code groups `no` with hypoperfused
  and `present` with hyperperfused).
- Dropped (2026-11-16, Lennart): rebound tenderness on the right (`Ipsilateral_Rebound_Tenderness`) and the
  three urine tests (ketones, red and white cells). They are missing for none (rebound) and 18% (urine) of the
  children not operated, but for 50-59% and 30-41% of the operated ones, likely not charted when a child went
  to surgery quickly, so their gaps mark the operation. Their values add nothing: gradient boosting reaches
  ROC AUC 0.908 with them and 0.905 without (3-fold x 10). Missing values alone go from 0.804 to 0.720 on the
  label.
- Kept: the psoas sign and dysuria (pain on urinating) follow the same pattern, smaller (missing for none of
  the children not operated, 7-12% of the operated), but dropping them changes nothing: missing values alone
  tell operated from not operated uncomplicated children at 0.748 with or without them, and gradient boosting
  reaches 0.905 without them against 0.906 with them.
- Class-dependent recording (record marker `Class-dependent Recording`), harmonised. BMI was computed from
  weight and height (8 decimals) for most children of 2016-2018 and typed by hand later. From 2019 on it was
  typed with two decimals for 108 of 136 operated children but for 6 of 234 children treated without surgery
  (mostly one decimal), so the format marked surgery, and through it the label: BMI alone gives ROC AUC 0.56,
  with its format 0.76. The neutrophil share (neutrophils as % of white blood cells) is a whole number for 30%
  of the measured complicated cases and 15% of the others. Ages computed from the birth date (8 decimals)
  mark 2016-2018, when 12% of the children were complicated against 18% later, and the format alone gives
  0.56 on the label. All three are written at the precision every row has (`MEASURED_PRECISION`: age two
  decimals, BMI one, the neutrophil share whole percent). The number format of the float columns alone then
  gives ROC AUC 0.58 (0.77 before); the models score the same.
- Kept: appendix diameters in half millimetres are more common in children not operated, but they come with
  smaller diameters (the diameter alone gives 0.66, with its format 0.66).
- Kept: findings missing more often for one class. After the drops above, missing values alone give ROC AUC
  0.72 on the label and 0.75 on operated against not operated uncomplicated children. The second comes from
  the ultrasound findings (perforation, abscess, ileus, wall layers and others; the other columns alone give
  0.48), which are filled in mostly when the report describes them. The two appendicitis scores are missing
  for 12% of complicated cases against 4% of the others. Both are on the record at admission, so a model may
  use them.
- Kept, data-entry errors in single cells: an age of 0 at 164 cm, a body temperature of 26.9 °C, a red cell
  count of 14, a haemoglobin of 36 g/dL, three RDW values of 79-87% (red cell size spread, usually 11-15%),
  and 23.7 kg at 174 cm (BMI 7.8).
- Dropped: `US_Number`, the ultrasound case number. It runs from 1 to 440 for 2016-2018 and above for
  2019-2021, but within each period it was assigned in blocks by the children's group (of the children
  numbered 739-992, 1 of 124 was operated), so it would give the label away.
- Free-text findings, harmonised (2026-11-16, Andrej). The lymph-node location was abbreviated ("re UB",
  "reUB", "re MB": 47 children) only for children not operated and spelled out ("rechter Unterbauch", right
  lower abdomen: 22) only for operated ones; the gynaecological finding "nothing found" ("keine",
  "unauffällig", a gynaecological cause excluded: 13 children) was written out only for operated children
  and left blank for the others. Abbreviations are written out and the spellings of ileocaecal unified, in the
  abscess location too (`LOCATION_SPELLINGS`), and "nothing found" is missing like the others' blanks
  (`NOTHING_FOUND`). The three text columns alone told operated from not operated uncomplicated children at
  ROC AUC 0.572, 0.527 after (on the label 0.552, then 0.531); the full model scores the same with or without
  them (gradient boosting 0.905 and 0.906), so no model had used the route.
- Time basis: StationaryRelation (Andrej, 2026-11-19): children are admitted over 2016-2021 and a deployed model scores later admissions, but the file has no dates; the ultrasound case numbers tell only two periods apart (2016-2018 and 2019-2021), too few for windows. The stationary-relation test (2026-11-19) on these two periods reads flat: tested on 2019-2021, training on 2016-2018 instead of as many 2019-2021 children costs LightGBM +0.016 ± 0.016 ROC AUC (floor 0.004) and Kumo-Tabular +0.004 ± 0.010 (floor 0.004); the complicated share moves 1.63-fold (p 0.006), under the twofold move that counts as a recording change. So children are split at random. Admission dates would allow a split by period.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `Severity`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 763 rows (SPLIT-33).

Tests stand for other
children of the same hospital and years.
The relation is measured stationary (StationaryRelation; Andrej, 2026-11-19): children are admitted over 2016-2021 and a deployed model scores
later admissions, but the file has no dates. Only two periods can be told apart: ultrasound case numbers up to
440 are 2016-2018 (every child also in the authors' 2021 study of those years has a number up to 440), higher
ones 2019-2021; within each period the numbers follow the children's group, not the admission order (curation
comments). Two periods give one test window, too few for a temporal split. The period matters: the complicated
share rises from 12.0% to 18.8% (among operated children from 32% to 52%, with the share operated at 38% and
36%), loss of appetite is recorded for 30% of the children in 2016-2018 and 77% later, and the features tell
the two periods apart at ROC AUC 0.86. Against random splits of the same sizes, training on 2016-2018 and
testing on 2019-2021 costs little in ranking and more in calibration: TabPFN 3.5 ROC AUC 0.931 against 0.935
and log loss 0.290 against 0.221; logistic regression 0.887 against 0.905 and 0.377 against 0.265. The
stationary-relation test on the two periods reads flat (Time basis line). Recover the admission dates if a later
release has them.

10 repeat(s) x 3 fold(s) with seed 4267; train 508 to 509 rows, test 254 to 255 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 508 | 255 |
| 0 | 1 | 509 | 254 |
| 0 | 2 | 509 | 254 |
| 1 | 0 | 508 | 255 |
| 1 | 1 | 509 | 254 |
| 1 | 2 | 509 | 254 |
| 2 | 0 | 508 | 255 |
| 2 | 1 | 509 | 254 |
| 2 | 2 | 509 | 254 |
| 3 | 0 | 508 | 255 |
| 3 | 1 | 509 | 254 |
| 3 | 2 | 509 | 254 |
| 4 | 0 | 508 | 255 |
| 4 | 1 | 509 | 254 |
| 4 | 2 | 509 | 254 |
| 5 | 0 | 508 | 255 |
| 5 | 1 | 509 | 254 |
| 5 | 2 | 509 | 254 |
| 6 | 0 | 508 | 255 |
| 6 | 1 | 509 | 254 |
| 6 | 2 | 509 | 254 |
| 7 | 0 | 508 | 255 |
| 7 | 1 | 509 | 254 |
| 7 | 2 | 509 | 254 |
| 8 | 0 | 508 | 255 |
| 8 | 1 | 509 | 254 |
| 8 | 2 | 509 | 254 |
| 9 | 0 | 508 | 255 |
| 9 | 1 | 509 | 254 |
| 9 | 2 | 509 | 254 |

</details>

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

<details>
<summary>Show the table (48 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Conglomerate_of_Bowel_Loops | category | 720 | 94.36 | 2 | no, yes |
| Ileus | category | 703 | 92.14 | 2 | no, yes |
| Perfusion | category | 701 | 91.87 | 4 | hyperperfused, hypoperfused, no, present |
| Enteritis | category | 697 | 91.35 | 2 | yes, no |
| Appendicolith | category | 694 | 90.96 | 3 | no, yes, suspected |
| Coprostasis | category | 692 | 90.69 | 2 | yes, no |
| Perforation | category | 682 | 89.38 | 4 | no, yes, not excluded, suspected |
| Appendicular_Abscess | category | 679 | 88.99 | 3 | no, yes, suspected |
| Bowel_Wall_Thickening | category | 664 | 87.02 | 2 | yes, no |
| Target_Sign | category | 626 | 82.04 | 2 | yes, no |
| Meteorism | category | 623 | 81.65 | 2 | yes, no |
| Pathological_Lymph_Nodes | category | 560 | 73.39 | 2 | yes, no |
| Appendix_Wall_Layers | category | 547 | 71.69 | 3 | intact, raised, partially raised |
| Surrounding_Tissue_Reaction | category | 512 | 67.1 | 2 | yes, no |
| Free_Fluids | category | 45 | 5.9 | 2 | no, yes |
| Neutrophilia | category | 44 | 5.77 | 2 | no, yes |
| Psoas_Sign | category | 31 | 4.06 | 2 | no, yes |
| Dysuria | category | 22 | 2.88 | 2 | no, yes |
| Stool | category | 10 | 1.31 | 4 | normal, diarrhea, constipation, constipation, diarrhea |
| Contralateral_Rebound_Tenderness | category | 8 | 1.05 | 2 | no, yes |
| Coughing_Pain | category | 8 | 1.05 | 2 | no, yes |
| Peritonitis | category | 3 | 0.39 | 3 | no, local, generalized |
| Migratory_Pain | category | 2 | 0.26 | 2 | no, yes |
| Lower_Right_Abd_Pain | category | 2 | 0.26 | 2 | yes, no |
| Loss_of_Appetite | category | 2 | 0.26 | 2 | yes, no |
| Sex | category | 1 | 0.13 | 2 | male, female |
| Appendix_on_US | category | 1 | 0.13 | 2 | yes, no |
| Nausea | category | 1 | 0.13 | 2 | yes, no |
| Severity | category | 0 | 0 | 2 | uncomplicated, complicated |
| Segmented_Neutrophils | float64 | 710 | 93.05 | 39 | 63.0, 72.0, 82.0, 46.0, 74.0, 39.0, 83.0, 68.0, 62.0, 61.0 |
| Appendix_Diameter | float64 | 267 | 34.99 | 78 | 8.0, 9.0, 7.0, 6.0, 10.0, 5.0, 12.0, 11.0, 4.0, 7.5 |
| Neutrophil_Percentage | float64 | 96 | 12.58 | 63 | 84.0, 80.0, 86.0, 78.0, 81.0, 77.0, 88.0, 68.0, 83.0, 79.0 |
| Alvarado_Score | float64 | 43 | 5.64 | 11 | 5.0, 7.0, 8.0, 6.0, 4.0, 9.0, 3.0, 2.0, 10.0, 0.0 |
| Paedriatic_Appendicitis_Score | float64 | 43 | 5.64 | 11 | 6.0, 4.0, 5.0, 7.0, 3.0, 8.0, 2.0, 9.0, 10.0, 1.0 |
| BMI | float64 | 25 | 3.28 | 174 | 16.0, 15.4, 14.9, 16.9, 17.7, 18.8, 16.2, 16.8, 15.3, 15.7 |
| Height | float64 | 24 | 3.15 | 187 | 158.0, 140.0, 165.0, 160.0, 143.0, 164.0, 152.0, 146.0, 163.0, 161.0 |
| RDW | float64 | 23 | 3.01 | 53 | 12.6, 12.7, 12.9, 12.5, 12.8, 12.4, 12.2, 12.1, 12.3, 13.1 |
| RBC_Count | float64 | 15 | 1.97 | 171 | 4.93, 4.74, 4.54, 4.73, 4.56, 4.59, 4.61, 4.92, 4.75, 4.9 |
| Hemoglobin | float64 | 15 | 1.97 | 65 | 13.5, 12.9, 13.2, 13.1, 13.6, 14.0, 13.9, 12.8, 13.8, 13.3 |
| Thrombocyte_Count | float64 | 15 | 1.97 | 259 | 267.0, 221.0, 275.0, 245.0, 305.0, 233.0, 223.0, 234.0, 250.0, 277.0 |
| CRP | float64 | 8 | 1.05 | 148 | 0.0, 1.0, 2.0, 3.0, 4.0, 6.0, 5.0, 8.0, 15.0, 7.0 |
| WBC_Count | float64 | 4 | 0.52 | 209 | 8.7, 8.1, 6.9, 7.0, 8.6, 16.1, 10.9, 8.0, 11.0, 8.4 |
| Weight | float64 | 2 | 0.26 | 268 | 50.0, 33.0, 45.0, 40.0, 39.0, 53.0, 52.0, 56.0, 47.0, 25.0 |
| Body_Temperature | float64 | 2 | 0.26 | 46 | 37.0, 36.8, 37.2, 37.8, 37.4, 37.5, 36.9, 38.0, 37.3, 36.6 |
| Age | float64 | 0 | 0 | 570 | 11.05, 10.9, 13.83, 11.96, 14.2, 11.27, 11.38, 11.48, 11.37, 12.41 |
| Abscess_Location | string | 750 | 98.3 | 6 | Douglas, rechter Unterbauch, rechter Mittelbauch, an den M. psoas rechts, retro… |
| Gynecological_Findings | string | 750 | 98.3 | 8 | Ovarialzyste, Ovarialzysten, Zyste Uterus, V. a. Ovarialtorsion, ja, In beiden … |
| Lymph_Nodes_Location | string | 642 | 84.14 | 19 | rechter Unterbauch, mesenterial, ileozökal, rechter Mittelbauch, Mittelbauch, r… |

</details>

### Target distribution

| Severity | count | pct |
|---|---|---|
| uncomplicated | 648 | 84.93 |
| complicated | 115 | 15.07 |

### Numeric features

<details>
<summary>Show the table (16 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Age | 763 | 11.3131 | 3.5445 | 0 | 18.36 |
| BMI | 738 | 18.866 | 4.3833 | 7.8 | 38.2 |
| Height | 739 | 147.865 | 19.8044 | 53 | 192 |
| Weight | 761 | 43.0038 | 17.3933 | 3.96 | 103 |
| Alvarado_Score | 720 | 5.92222 | 2.15325 | 0 | 10 |
| Paedriatic_Appendicitis_Score | 720 | 5.25972 | 1.95798 | 0 | 10 |
| Appendix_Diameter | 496 | 7.75565 | 2.53918 | 2.7 | 17 |
| Body_Temperature | 761 | 37.4059 | 0.907442 | 26.9 | 40.2 |
| WBC_Count | 759 | 12.6803 | 5.3541 | 2.6 | 37.7 |
| Neutrophil_Percentage | 667 | 71.8441 | 14.4631 | 27 | 98 |
| Segmented_Neutrophils | 53 | 65.1358 | 15.1523 | 32 | 91 |
| RBC_Count | 748 | 4.79767 | 0.501884 | 3.62 | 14 |
| Hemoglobin | 748 | 13.3731 | 1.39947 | 8.2 | 36 |
| RDW | 740 | 13.1893 | 4.58635 | 11.2 | 86.9 |
| Thrombocyte_Count | 748 | 285.207 | 72.6921 | 91 | 708 |
| CRP | 755 | 31.3547 | 57.1979 | 0 | 365 |

</details>

### Categorical features

<details>
<summary>Show the table (111 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Abscess_Location | 1 | &lt;NA> | 750 | 98.3 |
| Abscess_Location | 2 | Douglas | 6 | 0.79 |
| Abscess_Location | 3 | rechter Unterbauch | 2 | 0.26 |
| Abscess_Location | 4 | rechter Mittelbauch | 2 | 0.26 |
| Abscess_Location | 5 | an den M. psoas rechts | 1 | 0.13 |
| Appendicolith | 1 | &lt;NA> | 694 | 90.96 |
| Appendicolith | 2 | no | 33 | 4.33 |
| Appendicolith | 3 | yes | 33 | 4.33 |
| Appendicolith | 4 | suspected | 3 | 0.39 |
| Appendicular_Abscess | 1 | &lt;NA> | 679 | 88.99 |
| Appendicular_Abscess | 2 | no | 65 | 8.52 |
| Appendicular_Abscess | 3 | yes | 18 | 2.36 |
| Appendicular_Abscess | 4 | suspected | 1 | 0.13 |
| Appendix_Wall_Layers | 1 | &lt;NA> | 547 | 71.69 |
| Appendix_Wall_Layers | 2 | intact | 132 | 17.3 |
| Appendix_Wall_Layers | 3 | raised | 75 | 9.83 |
| Appendix_Wall_Layers | 4 | partially raised | 9 | 1.18 |
| Appendix_on_US | 1 | yes | 500 | 65.53 |
| Appendix_on_US | 2 | no | 262 | 34.34 |
| Appendix_on_US | 3 | &lt;NA> | 1 | 0.13 |
| Bowel_Wall_Thickening | 1 | &lt;NA> | 664 | 87.02 |
| Bowel_Wall_Thickening | 2 | yes | 55 | 7.21 |
| Bowel_Wall_Thickening | 3 | no | 44 | 5.77 |
| Conglomerate_of_Bowel_Loops | 1 | &lt;NA> | 720 | 94.36 |
| Conglomerate_of_Bowel_Loops | 2 | no | 22 | 2.88 |
| Conglomerate_of_Bowel_Loops | 3 | yes | 21 | 2.75 |
| Contralateral_Rebound_Tenderness | 1 | no | 462 | 60.55 |
| Contralateral_Rebound_Tenderness | 2 | yes | 293 | 38.4 |
| Contralateral_Rebound_Tenderness | 3 | &lt;NA> | 8 | 1.05 |
| Coprostasis | 1 | &lt;NA> | 692 | 90.69 |
| Coprostasis | 2 | yes | 46 | 6.03 |
| Coprostasis | 3 | no | 25 | 3.28 |
| Coughing_Pain | 1 | no | 538 | 70.51 |
| Coughing_Pain | 2 | yes | 217 | 28.44 |
| Coughing_Pain | 3 | &lt;NA> | 8 | 1.05 |
| Dysuria | 1 | no | 697 | 91.35 |
| Dysuria | 2 | yes | 44 | 5.77 |
| Dysuria | 3 | &lt;NA> | 22 | 2.88 |
| Enteritis | 1 | &lt;NA> | 697 | 91.35 |
| Enteritis | 2 | yes | 51 | 6.68 |
| Enteritis | 3 | no | 15 | 1.97 |
| Free_Fluids | 1 | no | 409 | 53.6 |
| Free_Fluids | 2 | yes | 309 | 40.5 |
| Free_Fluids | 3 | &lt;NA> | 45 | 5.9 |
| Gynecological_Findings | 1 | &lt;NA> | 750 | 98.3 |
| Gynecological_Findings | 2 | Ovarialzyste | 5 | 0.66 |
| Gynecological_Findings | 3 | Ovarialzysten | 2 | 0.26 |
| Gynecological_Findings | 4 | Zyste Uterus | 1 | 0.13 |
| Gynecological_Findings | 5 | V. a. Ovarialtorsion | 1 | 0.13 |
| Ileus | 1 | &lt;NA> | 703 | 92.14 |
| Ileus | 2 | no | 37 | 4.85 |
| Ileus | 3 | yes | 23 | 3.01 |
| Loss_of_Appetite | 1 | yes | 389 | 50.98 |
| Loss_of_Appetite | 2 | no | 372 | 48.75 |
| Loss_of_Appetite | 3 | &lt;NA> | 2 | 0.26 |
| Lower_Right_Abd_Pain | 1 | yes | 721 | 94.5 |
| Lower_Right_Abd_Pain | 2 | no | 40 | 5.24 |
| Lower_Right_Abd_Pain | 3 | &lt;NA> | 2 | 0.26 |
| Lymph_Nodes_Location | 1 | &lt;NA> | 642 | 84.14 |
| Lymph_Nodes_Location | 2 | rechter Unterbauch | 57 | 7.47 |

(51 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27285-7ff0-7380-a983-a33c127aa4af |
| checksum | v2:9c8080bfe7382618c8a2da9fec4e8596e1629a21f901472c325b5c45eb4959bd |
| built_at | 2026-12-14T03:08:01+00:00 |
| path | regensburg_pediatric_appendicitis/01a27285-7ff0-7380-a983-a33c127aa4af |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
