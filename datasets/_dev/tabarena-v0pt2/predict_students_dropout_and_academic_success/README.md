---
report_format: data-foundry-report-v2
unique_name: predict_students_dropout_and_academic_success
container_format: 2
checksum: v2:4a38aa2ac0bc248838942e900058af8406a3ae916a1f0ed5af60f9d8da63f1f6
build:
  uuid: 01a27284-cd53-7d59-961a-d46334f5a7ce
  checksum: v2:4a38aa2ac0bc248838942e900058af8406a3ae916a1f0ed5af60f9d8da63f1f6
  built_at: '2026-12-14T03:07:16+00:00'
  path: predict_students_dropout_and_academic_success/01a27284-cd53-7d59-961a-d46334f5a7ce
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
  n_rows: 4424
  n_features: 35
  dtypes:
    category: 16
    float64: 7
    int64: 13
  n_test_dataset_rows: null
task:
  target: AcademicOutcome
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: AcademicOutcome
  time_on: enrolment_year
  time_unit: years
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 4
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: 1
  time_gap_unit: years
  reason: 'A window''s model is fitted when its cohort ends its first year. The label
    is the status at the end of the

    course''s normal length (three years, four for Nursing; Realinho et al. 2022,
    Sec. 3.1), so training holds only

    the students whose normal end came before that: for a three-year course the cohorts
    up to two years older

    (a gap of one cohort), for Nursing up to three years older (a gap of two). Measured
    2026-11-11 (untuned LightGBM, log loss): 0.740 (2017), 0.791, 0.694, 0.706

    (2014), +0.02 to +0.14 above training on as many students drawn from all cohorts;
    the random split this

    replaces flattered log loss by that much. Four of the nine windows an IID split
    of this size would get: one

    window is one cohort, and with the gap the label needs, the 2013 cohort would
    train on 43.9% of the students

    (Andrej, 2026-11-19).'
  n_train:
    min: 2379
    max: 3560
  n_test:
    min: 368
    max: 445
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Four of the nine windows an IID split of this
      size would get: one window is one cohort, and with the gap the label needs,
      the 2013 cohort would train on 43.9% of the students (Andrej, 2026-11-19).'
decisions: []
---

# predict_students_dropout_and_academic_success

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `AcademicOutcome`, scored with `log_loss` on temporal splits by `enrolment_year` (one step is a year). 4,424 rows and 35 features. Source: UCI (2021).

Built as `01a27284-cd53-7d59-961a-d46334f5a7ce` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a student drop out, still be enrolled, or graduate by the end of the normal length of the course?

**Use case.** A higher-education institution identifies students at risk of dropping out or failing, early in their studies, to offer them support (the source's aim); as the data holds first-year results, the prediction point is the end of the first year.

**One row.** One student of 17 undergraduate degrees at one Portuguese higher-education institution (4,424 students); enrolment years 2008 to 2017, recovered from the national figures each student carries.

**Predicted.** The student's status at the end of the normal length of the course: graduated (49.93%), dropped out (32.12%) or still enrolled (17.95%).

**Known at prediction time.** Background at enrolment (course, day or evening classes, application route and choice rank, previous schooling and grades, age, nationality, parents' education and jobs, scholarship, special needs), national unemployment, inflation and GDP, and the units taken, passed and grades of the first two semesters.

**What the test data stands for.** Four enrolment cohorts, 2014 to 2017, each scored at the end of its first year; training is the students whose course had reached its normal end by then (three years, four for Nursing).

**Our changes to the source.** We drop the fee and debt status, which the source does not date and which look read at the file's extract, years after many students left, and recover each student's enrolment year from the national figures to split by cohort.

> **Use case fit: approximate (a stand-in with a known gap).** When the scholarship status was recorded is not stated, so it may be read after the first year.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/predict_students_dropout_and_academic_success.md`](../../../../curation/records/predict_students_dropout_and_academic_success.md)
- The original source: <https://doi.org/10.24432/C5MC89>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/predict_students_dropout_and_academic_success/`. To get them:

```text
We download the data from the UCI repository and uzip it to a predefined folder.

mkdir -p local-data-warehouse/predict_students_dropout_and_academic_success/ && wget -P local-data-warehouse/predict_students_dropout_and_academic_success/ https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip && unzip local-data-warehouse/predict_students_dropout_and_academic_success/predict+students+dropout+and+academic+success.zip -d local-data-warehouse/predict_students_dropout_and_academic_success/  && rm local-data-warehouse/predict_students_dropout_and_academic_success/predict+students+dropout+and+academic+success.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/predict_students_dropout_and_academic_success   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/predict_students_dropout_and_academic_success   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C5MC89 |
| year | 2021 |
| domain | education |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | martins2021early |
| rows x columns | 4,424 x 36 |
| task.target | AcademicOutcome |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | AcademicOutcome |
| task.time_on | enrolment_year |
| task.time_unit | years |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | UCI page and the data paper define no task metric; the first-publication case study compares classifiers on several scores (likely F1 given the class imbalance) without a declared task metric. Not verified in full text. |

<details>
<summary>Feature types: 16 categorical, 0 string, 0 datetime</summary>

- categorical (16): `Marital_status`, `Application_mode`, `Course`, `Daytimeevening_attendance`, `Previous_qualification`, `Nationality`, `Mothers_qualification`, `Fathers_qualification`, `Mothers_occupation`, `Fathers_occupation`, `Displaced`, `Educational_special_needs`, `Gender`, `Scholarship_holder`, `International`, `AcademicOutcome`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@inproceedings{martins2021early,
  title={Early prediction of student’s performance in higher education: A case study},
  author={Martins, M{\'o}nica V and Tolledo, Daniel and Machado, Jorge and Baptista, Lu{\'\i}s MT and Realinho, Valentim},
  booktitle={Trends and Applications in Information Systems and Technologies: Volume 1 9},
  pages={166--175},
  year={2021},
  organization={Springer}
}
```

</details>

## Sample rows

The first 5 of 4,424 rows of the final frame (the oldest rows: the frame is sorted by `enrolment_year`); 12 of 36 columns, the target first. Cells are cut at 40 characters.

| AcademicOutcome | Marital_status | Application_mode | Application_order | Course | Daytimeevening_attendance | Previous_qualification | Previous_qualification_grade | Nationality | Mothers_qualification | Fathers_qualification | Mothers_occupation |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Enrolled | single | 1st phase - general contingent | 1 | Basic Education | daytime | Secondary education | 110 | Portuguese | Basic education 1st cycle (4th/5th year… | Basic education 1st cycle | Unskilled Workers |
| Enrolled | single | 1st phase - general contingent | 1 | Social Service | daytime | Secondary education | 135 | Portuguese | Basic education 1st cycle (4th/5th year… | Basic Education 3rd Cycle | Personal Services, Security and Safety … |
| Graduate | married | 1st phase - general contingent | 1 | Social Service | daytime | Secondary education | 134 | Portuguese | Basic education 1st cycle (4th/5th year… | Basic education 1st cycle | Personal Services, Security and Safety … |
| Enrolled | single | 2nd phase - general contingent | 4 | Informatics Engineering | daytime | Secondary education | 139 | Portuguese | Basic education 1st cycle (4th/5th year… | Basic Education 3rd Cycle | Unskilled Workers |
| Dropout | single | Change of course | 1 | Management (evening attendance) | evening | Secondary education | 136 | Portuguese | Higher Education - Degree | Higher Education - Master's | Specialists in Intellectual/Scientific … |

## Curation notes

- We renamed the target variable and fixed some typos in the feature names.
- We reversed the ordinal encoding of all categorical features.
- We removed whitespaces and special characters from the feature names.
- Partial order, left unordered (2026-11-01, CLEAN-14): `Previous_qualification`, `Mothers_qualification` and
  `Fathers_qualification` lie on the Portuguese education ladder, but the pre- and post-Bologna degrees are ties
  and the old-system courses sit beside the year levels, so there is no single line.
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 1 scores with no words per level are
  numbers (`SCORES`): `Application_order`.
- Enrolment year (2026-11-12, Andrej): the file has no year column, but unemployment, inflation and GDP take
  ten value triples, each Portugal's published figures of one year (INE, via PORDATA, the source's macro
  data), so `enrolment_year` (2008 to 2017) is mapped from `Unemployment_rate` and checked against the other
  two. It is the time column of the splits; it adds no information the triple does not already give.
- We drop `Tuition_fees_up_to_date` and `Debtor` (2026-11-12, Andrej): the source gives no
  recording date (the data paper lists them as socioeconomic data from the student-records file), arrears
  cannot exist at enrolment, and the pattern fits one status read at the file's extract. 86.6% of the 528
  students behind on fees dropped out, against 24.7% of the others (debtors: 62.0% of 503, against 28.3%);
  students still enrolled are behind on fees at 0.8% in the 2008-2011 cohorts and 15% in 2015-2017 (debtors
  5% and 25%), while graduates are behind at about 1.2% in every era. A previous degree does not explain the
  debt: debtors are 10% to 11% among holders of another degree and 8% among first-time students. With both,
  log loss was 0.587 (untuned LightGBM, the random folds of 2026-11-06), without them 0.633.
- `Scholarship_holder` (2026-11-12, Andrej): no recording date, like the fee and debt status; kept, unlike
  them, as a scholarship can exist by the end of the first year and the data shows no sign of a later read
  (holders drop out at 12% against 39%; without it log loss rises by 0.004, untuned LightGBM, shipped random
  folds of 2026-11-06).

## Splits

Custom temporal splits (`_make_splits`): 4 test window(s), each with its own train side. The test windows by `enrolment_year`, as listed: 2017 (368 test, 3,560 train rows); 2016 (414 test, 3,113 train rows); 2015 (445 test, 2,739 train rows); 2014 (390 test, 2,379 train rows).

A window's model is fitted when its cohort ends its first year. The label is the status at the end of the
course's normal length (three years, four for Nursing; Realinho et al. 2022, Sec. 3.1), so training holds only
the students whose normal end came before that: for a three-year course the cohorts up to two years older
(a gap of one cohort), for Nursing up to three years older (a gap of two). Measured 2026-11-11 (untuned LightGBM, log loss): 0.740 (2017), 0.791, 0.694, 0.706
(2014), +0.02 to +0.14 above training on as many students drawn from all cohorts; the random split this
replaces flattered log loss by that much. Four of the nine windows an IID split of this size would get: one
window is one cohort, and with the gap the label needs, the 2013 cohort would train on 43.9% of the students
(Andrej, 2026-11-19).

4 repeat(s) x 1 fold(s) with seed 4267; train 2,379 to 3,560 rows, test 368 to 445 rows. Prediction horizon: 1 years. Gap between train and test: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 3560 | 368 | 2008 | 2015 | 2017 | 2017 |
| 1 | 0 | 3113 | 414 | 2008 | 2014 | 2016 | 2016 |
| 2 | 0 | 2739 | 445 | 2008 | 2013 | 2015 | 2015 |
| 3 | 0 | 2379 | 390 | 2008 | 2012 | 2014 | 2014 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows predict_students_dropout_and_academic_success`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2017 - 2017 (years) | 368 | 0.805 | Dropout 27.7%, Enrolled 20.9%, Graduate 51.4% | Dropout 33.4%, Enrolled 17.7%, Graduate 48.9% | 8.485 | GDP (8.49), Inflation_rate (7.70), Unemployment_rate (7.49) | 2: Curricular_units_1st_sem_without_evaluations, Curricular_units_2nd_sem_witho… | 0.1033 |
| 1 | 2016 - 2016 (years) | 414 | 0.704 | Dropout 28.3%, Enrolled 16.2%, Graduate 55.6% | Dropout 34.4%, Enrolled 17.6%, Graduate 47.9% | 8.362 | Inflation_rate (8.36), Unemployment_rate (7.51), GDP (7.51) | 2: Curricular_units_1st_sem_without_evaluations, Curricular_units_2nd_sem_witho… | 0.0193 |
| 2 | 2015 - 2015 (years) | 445 | 0.619 | Dropout 24.0%, Enrolled 20.2%, Graduate 55.7% | Dropout 34.9%, Enrolled 17.7%, Graduate 47.4% | 8.681 | Inflation_rate (8.68), Unemployment_rate (7.32), GDP (7.32) | 2: Curricular_units_1st_sem_without_evaluations, Curricular_units_2nd_sem_witho… | 0.0225 |
| 3 | 2014 - 2014 (years) | 390 | 0.538 | Dropout 30.3%, Enrolled 16.4%, Graduate 53.3% | Dropout 34.9%, Enrolled 18.7%, Graduate 46.4% | 7.73 | Unemployment_rate (7.73), Inflation_rate (7.05), GDP (6.83) | 1: Curricular_units_2nd_sem_without_evaluations | 0.0154 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `Curricular_units_1st_sem_without_evaluations` (r0f0 8.03% of the train rows other than 0.0, 1.90% of the test rows); `Curricular_units_2nd_sem_without_evaluations` (r0f0 7.58% of the train rows other than 0.0, 1.36% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Four of the nine windows an IID split of this size would get: one window is one cohort, and with the gap the label needs, the 2013 cohort would train on 43.9% of the students (Andrej, 2026-11-19).

## Data checks

### Feature summary

<details>
<summary>Show the table (36 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Marital_status | category | 0 | 0 | 6 | single, married, divorced, facto union, legally separated, widower |
| Application_mode | category | 0 | 0 | 18 | 1st phase - general contingent, 2nd phase - general contingent, Over 23 years o… |
| Course | category | 0 | 0 | 17 | Nursing, Management, Social Service, Veterinary Nursing, Journalism and Communi… |
| Daytimeevening_attendance | category | 0 | 0 | 2 | daytime, evening |
| Previous_qualification | category | 0 | 0 | 17 | Secondary education, Technological specialization course, Basic education 3rd c… |
| Nationality | category | 0 | 0 | 21 | Portuguese, Brazilian, Santomean, Cape Verdean, Spanish, Guinean, Ukrainian, Mo… |
| Mothers_qualification | category | 0 | 0 | 29 | Secondary Education - 12th Year of Schooling or Eq., Basic education 1st cycle … |
| Fathers_qualification | category | 0 | 0 | 34 | Basic education 1st cycle, Basic Education 3rd Cycle, Secondary Education - 12t… |
| Mothers_occupation | category | 0 | 0 | 32 | Unskilled Workers, Administrative staff, Personal Services, Security and Safety… |
| Fathers_occupation | category | 0 | 0 | 46 | Unskilled Workers, Skilled Workers in Industry/Construction/Craftsmen, Personal… |
| Displaced | category | 0 | 0 | 2 | yes, no |
| Educational_special_needs | category | 0 | 0 | 2 | no, yes |
| Gender | category | 0 | 0 | 2 | female, male |
| Scholarship_holder | category | 0 | 0 | 2 | no, yes |
| International | category | 0 | 0 | 2 | no, yes |
| AcademicOutcome | category | 0 | 0 | 3 | Graduate, Dropout, Enrolled |
| Previous_qualification_grade | float64 | 0 | 0 | 101 | 133.1, 130.0, 140.0, 120.0, 150.0, 125.0, 135.0, 110.0, 131.0, 160.0 |
| Admission_grade | float64 | 0 | 0 | 620 | 130.0, 140.0, 120.0, 100.0, 150.0, 110.0, 160.0, 128.2, 128.0, 123.0 |
| Curricular_units_1st_sem_grade | float64 | 0 | 0 | 805 | 0.0, 12.0, 13.0, 11.0, 11.5, 14.0, 12.5, 12.6667, 12.3333, 10.0 |
| Curricular_units_2nd_sem_grade | float64 | 0 | 0 | 786 | 0.0, 12.0, 11.0, 13.0, 11.5, 12.5, 14.0, 10.0, 13.5, 12.6667 |
| Unemployment_rate | float64 | 0 | 0 | 10 | 7.6, 9.4, 10.8, 12.4, 12.7, 11.1, 15.5, 13.9, 8.9, 16.2 |
| Inflation_rate | float64 | 0 | 0 | 9 | 1.4, 2.6, -0.8, 0.5, 3.7, 0.6, 2.8, -0.3, 0.3 |
| GDP | float64 | 0 | 0 | 10 | 0.32, -3.12, 1.74, 1.79, -1.7, 2.02, -4.06, 0.79, 3.51, -0.92 |
| Application_order | int64 | 0 | 0 | 8 | 1, 2, 3, 4, 5, 6, 9, 0 |
| Age_at_enrollment | int64 | 0 | 0 | 46 | 18, 19, 20, 21, 22, 24, 23, 26, 25, 27 |
| Curricular_units_1st_sem_credited | int64 | 0 | 0 | 21 | 0, 2, 1, 3, 6, 4, 7, 5, 8, 9 |
| Curricular_units_1st_sem_enrolled | int64 | 0 | 0 | 23 | 6, 5, 7, 8, 0, 12, 10, 11, 9, 15 |
| Curricular_units_1st_sem_evaluations | int64 | 0 | 0 | 35 | 8, 7, 6, 9, 0, 10, 11, 12, 5, 13 |
| Curricular_units_1st_sem_approved | int64 | 0 | 0 | 23 | 6, 5, 0, 7, 4, 3, 2, 1, 8, 11 |
| Curricular_units_1st_sem_without_evaluations | int64 | 0 | 0 | 11 | 0, 1, 2, 3, 4, 6, 7, 5, 8, 12 |
| Curricular_units_2nd_sem_credited | int64 | 0 | 0 | 19 | 0, 1, 2, 4, 5, 3, 6, 11, 7, 9 |
| Curricular_units_2nd_sem_enrolled | int64 | 0 | 0 | 22 | 6, 5, 8, 7, 0, 11, 9, 10, 12, 13 |
| Curricular_units_2nd_sem_evaluations | int64 | 0 | 0 | 30 | 8, 6, 7, 9, 0, 10, 5, 11, 12, 13 |
| Curricular_units_2nd_sem_approved | int64 | 0 | 0 | 20 | 6, 0, 5, 4, 7, 8, 3, 2, 1, 11 |
| Curricular_units_2nd_sem_without_evaluations | int64 | 0 | 0 | 10 | 0, 1, 2, 3, 4, 5, 6, 8, 7, 12 |
| enrolment_year | int64 | 0 | 0 | 10 | 2008, 2009, 2010, 2015, 2011, 2016, 2012, 2014, 2017, 2013 |

</details>

### Target distribution

| AcademicOutcome | count | pct |
|---|---|---|
| Graduate | 2209 | 49.93 |
| Dropout | 1421 | 32.12 |
| Enrolled | 794 | 17.95 |

### Numeric features

<details>
<summary>Show the table (20 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Application_order | 4424 | 1.72785 | 1.31379 | 0 | 9 |
| Previous_qualification_grade | 4424 | 132.613 | 13.1883 | 95 | 190 |
| Admission_grade | 4424 | 126.978 | 14.482 | 95 | 190 |
| Age_at_enrollment | 4424 | 23.2651 | 7.58782 | 17 | 70 |
| Curricular_units_1st_sem_credited | 4424 | 0.709991 | 2.36051 | 0 | 20 |
| Curricular_units_1st_sem_enrolled | 4424 | 6.27057 | 2.48018 | 0 | 26 |
| Curricular_units_1st_sem_evaluations | 4424 | 8.29905 | 4.17911 | 0 | 45 |
| Curricular_units_1st_sem_approved | 4424 | 4.7066 | 3.09424 | 0 | 26 |
| Curricular_units_1st_sem_grade | 4424 | 10.6408 | 4.84366 | 0 | 18.875 |
| Curricular_units_1st_sem_without_evaluations | 4424 | 0.137658 | 0.69088 | 0 | 12 |
| Curricular_units_2nd_sem_credited | 4424 | 0.541817 | 1.91855 | 0 | 19 |
| Curricular_units_2nd_sem_enrolled | 4424 | 6.23214 | 2.19595 | 0 | 23 |
| Curricular_units_2nd_sem_evaluations | 4424 | 8.06329 | 3.94795 | 0 | 33 |
| Curricular_units_2nd_sem_approved | 4424 | 4.4358 | 3.01476 | 0 | 20 |
| Curricular_units_2nd_sem_grade | 4424 | 10.2302 | 5.21081 | 0 | 18.5714 |
| Curricular_units_2nd_sem_without_evaluations | 4424 | 0.150316 | 0.753774 | 0 | 12 |
| Unemployment_rate | 4424 | 11.5661 | 2.66385 | 7.6 | 16.2 |
| Inflation_rate | 4424 | 1.22803 | 1.38271 | -0.8 | 3.7 |
| GDP | 4424 | 0.00196881 | 2.26994 | -4.06 | 3.51 |
| enrolment_year | 4424 | 2012.14 | 2.93558 | 2008 | 2017 |

</details>

### Categorical features

<details>
<summary>Show the table (60 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| AcademicOutcome | 1 | Graduate | 2209 | 49.93 |
| AcademicOutcome | 2 | Dropout | 1421 | 32.12 |
| AcademicOutcome | 3 | Enrolled | 794 | 17.95 |
| Application_mode | 1 | 1st phase - general contingent | 1708 | 38.61 |
| Application_mode | 2 | 2nd phase - general contingent | 872 | 19.71 |
| Application_mode | 3 | Over 23 years old | 785 | 17.74 |
| Application_mode | 4 | Change of course | 312 | 7.05 |
| Application_mode | 5 | Technological specialization diploma holders | 213 | 4.81 |
| Course | 1 | Nursing | 766 | 17.31 |
| Course | 2 | Management | 380 | 8.59 |
| Course | 3 | Social Service | 355 | 8.02 |
| Course | 4 | Veterinary Nursing | 337 | 7.62 |
| Course | 5 | Journalism and Communication | 331 | 7.48 |
| Daytimeevening_attendance | 1 | daytime | 3941 | 89.08 |
| Daytimeevening_attendance | 2 | evening | 483 | 10.92 |
| Displaced | 1 | yes | 2426 | 54.84 |
| Displaced | 2 | no | 1998 | 45.16 |
| Educational_special_needs | 1 | no | 4373 | 98.85 |
| Educational_special_needs | 2 | yes | 51 | 1.15 |
| Fathers_occupation | 1 | Unskilled Workers | 1010 | 22.83 |
| Fathers_occupation | 2 | Skilled Workers in Industry/Construction/Craftsmen | 666 | 15.05 |
| Fathers_occupation | 3 | Personal Services, Security and Safety Workers and Sellers | 516 | 11.66 |
| Fathers_occupation | 4 | Administrative staff | 386 | 8.73 |
| Fathers_occupation | 5 | Intermediate Level Technicians and Professions | 384 | 8.68 |
| Fathers_qualification | 1 | Basic education 1st cycle | 1209 | 27.33 |
| Fathers_qualification | 2 | Basic Education 3rd Cycle | 968 | 21.88 |
| Fathers_qualification | 3 | Secondary Education - 12th Year of Schooling or Eq. | 904 | 20.43 |
| Fathers_qualification | 4 | Basic Education 2nd Cycle | 702 | 15.87 |
| Fathers_qualification | 5 | Higher Education - Degree | 282 | 6.37 |
| Gender | 1 | female | 2868 | 64.83 |
| Gender | 2 | male | 1556 | 35.17 |
| International | 1 | no | 4314 | 97.51 |
| International | 2 | yes | 110 | 2.49 |
| Marital_status | 1 | single | 3919 | 88.58 |
| Marital_status | 2 | married | 379 | 8.57 |
| Marital_status | 3 | divorced | 91 | 2.06 |
| Marital_status | 4 | facto union | 25 | 0.57 |
| Marital_status | 5 | legally separated | 6 | 0.14 |
| Mothers_occupation | 1 | Unskilled Workers | 1577 | 35.65 |
| Mothers_occupation | 2 | Administrative staff | 817 | 18.47 |
| Mothers_occupation | 3 | Personal Services, Security and Safety Workers and Sellers | 530 | 11.98 |
| Mothers_occupation | 4 | Intermediate Level Technicians and Professions | 351 | 7.93 |
| Mothers_occupation | 5 | Specialists in Intellectual/Scientific Activities | 318 | 7.19 |
| Mothers_qualification | 1 | Secondary Education - 12th Year of Schooling or Eq. | 1069 | 24.16 |
| Mothers_qualification | 2 | Basic education 1st cycle (4th/5th year) or equiv. | 1009 | 22.81 |
| Mothers_qualification | 3 | Basic Education 3rd Cycle | 953 | 21.54 |
| Mothers_qualification | 4 | Basic Education 2nd Cycle | 562 | 12.7 |
| Mothers_qualification | 5 | Higher Education - Degree | 438 | 9.9 |
| Nationality | 1 | Portuguese | 4314 | 97.51 |
| Nationality | 2 | Brazilian | 38 | 0.86 |
| Nationality | 3 | Santomean | 14 | 0.32 |
| Nationality | 4 | Cape Verdean | 13 | 0.29 |
| Nationality | 5 | Spanish | 13 | 0.29 |
| Previous_qualification | 1 | Secondary education | 3717 | 84.02 |
| Previous_qualification | 2 | Technological specialization course | 219 | 4.95 |
| Previous_qualification | 3 | Basic education 3rd cycle (9th/10th/11th year) or equiv. | 162 | 3.66 |
| Previous_qualification | 4 | Higher education - degree | 126 | 2.85 |
| Previous_qualification | 5 | Other - 11th year of schooling | 45 | 1.02 |
| Scholarship_holder | 1 | no | 3325 | 75.16 |
| Scholarship_holder | 2 | yes | 1099 | 24.84 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27284-cd53-7d59-961a-d46334f5a7ce |
| checksum | v2:4a38aa2ac0bc248838942e900058af8406a3ae916a1f0ed5af60f9d8da63f1f6 |
| built_at | 2026-12-14T03:07:16+00:00 |
| path | predict_students_dropout_and_academic_success/01a27284-cd53-7d59-961a-d46334f5a7ce |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
