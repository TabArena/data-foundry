---
report_format: data-foundry-report-v2
unique_name: infrared_thermography_temperature
container_format: 2
checksum: v2:b798fa5e7514253ad80eb3c48e9af79c8f3f8feff428a24697a684316d1ca73a
build:
  uuid: 01a27281-b402-73cf-8bc7-787fd24306a2
  checksum: v2:b798fa5e7514253ad80eb3c48e9af79c8f3f8feff428a24697a684316d1ca73a
  built_at: '2026-12-14T03:03:53+00:00'
  path: infrared_thermography_temperature/01a27281-b402-73cf-8bc7-787fd24306a2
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
  n_rows: 1001
  n_features: 35
  dtypes:
    category: 4
    datetime64[ns]: 1
    float64: 32
  n_test_dataset_rows: null
task:
  target: aveOralM
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: VisitDate
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'Target: the 30 splits an IID split of 1,001 subjects would get; three two-month
    windows fit above the floor. A table this small with only three windows also gets
    the stationary-relation test, which reads Nov-Dec 2017 not flat, so the windows
    ship. No gap: the oral reading that sets the label is taken minutes after the
    image, in the same visit. The visit date comes from the date part of `SubjectID`
    and is no input (`time_of="label"`): it orders and splits the subjects only. The
    windows start mid-month because the newest window must hold the newest visits;
    starting on the 1st (Mar, Jan, Nov) would need a newest window stretched into
    May and a 48% window under the floor. The set-up changed between the study years
    (two locations, the median distance from 0.80 to 0.60 m), a first-year calibration
    over-predicts by 0.06-0.09 °C, and the stationary-relation test reads Nov-Dec
    2017 not flat (Kumo-Tabular +0.010 ± 0.003 RMSE, floor 0.001). A screening camera
    calibrated once is used on later people, which these windows test (Andrej, 2026-11-23).
    Wang et al. (2022, Sec. 2.5) calibrated on a random 60% of the subjects and note
    that a random split of one pool may bias the estimate upwards (Sec. 4.5); the
    earlier random 10 x 3 folds (Lennart, 2026-10-21) are compared in the curation
    notes.'
  n_train:
    min: 527
    max: 893
  n_test:
    min: 75
    max: 291
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_dimensions_off_protocol: 'Three windows of the 30 splits an IID split of
      1,001 subjects would get: two-month windows on half the subjects or more leave
      room for three. A table this small with three windows gets the stationary-relation
      test, and it reads Nov-Dec 2017 not flat, so the windows ship (Andrej, 2026-11-23).'
decisions:
- Round 1 of the FLIR camera, not the mean of the four rounds (the UCI copy)
- Subjects without a complete round-1 image are dropped
- The measurement day is not a group to hold out
- 'One measurement under two subject codes: both rows dropped'
---

# infrared_thermography_temperature

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `aveOralM`, scored with `rmse` on temporal splits by `VisitDate`. 1,001 rows and 35 features. Source: Other (2023).

Built as `01a27281-b402-73cf-8bc7-787fd24306a2` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What is a person's oral temperature, estimated from one thermal image of the face?

**Use case.** At a clinic's triage station, after a person has rested 15 minutes in the room and answered a short intake, a thermal camera images the face once and estimates the oral temperature, to decide whether to measure by mouth; a maker of such cameras fits the same mapping to calibrate a device.

**One row.** One person imaged once and measured by mouth in an FDA study of infrared fever screening at the University of Maryland Health Center, College Park, from November 2016 to May 2018, mostly students (1,001 people).

**Predicted.** The oral temperature, the mean of two thermometer readings in monitor mode, in °C; the typical spread is about 0.5 °C.

**Known at prediction time.** The first image's temperatures at 26 places of the face and the camera's reference offset; the room temperature and humidity, the distance to the camera and the time of day, which the station records; and the sex, age group, ethnicity and whether cosmetics are worn, which the person states at intake.

**What the test data stands for.** Random people, so the test data stands for new people screened with the same set-up; people measured on the same day fall on both sides. The set-up changed between the two study years (two locations, the distance shortened from about 0.8 to 0.6 m), and a calibration fitted on the first year over-predicts the second by about 0.08 °C.

**Our changes to the source.** We keep only the first image, taken before the thermometer, and drop the 17 people without a complete first image, whose next image was taken after it. We drop the fast-mode oral reading, a second measurement of the target.

> **Use case fit: direct (the rows, features and split mirror the use case).** The station has the camera's readings, the room sensors and the intake answers when the image is taken, and the oral reading is its reference. Both papers call the conditions a best case (15 minutes of rest, key points partly placed by hand, blurred images excluded), and the task covers one university clinic's cameras, rooms and people (87% aged 18 to 25).

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/infrared_thermography_temperature.md`](../../../../curation/records/infrared_thermography_temperature.md)
- The original source: <https://doi.org/10.13026/3bhc-9065>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/infrared_thermography_temperature/`. To get them:

```text
We download the FLIR camera file of version 1.0.0 from PhysioNet and check it against the release's SHA256SUMS.txt.

mkdir -p local-data-warehouse/infrared_thermography_temperature && cd local-data-warehouse/infrared_thermography_temperature
wget https://physionet.org/files/face-oral-temp-data/1.0.0/FLIR_groups1and2.csv https://physionet.org/files/face-oral-temp-data/1.0.0/SHA256SUMS.txt
grep FLIR_groups1and2.csv SHA256SUMS.txt | sha256sum -c -
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/infrared_thermography_temperature   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/infrared_thermography_temperature   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.13026/3bhc-9065 |
| year | 2023 |
| domain | medical & healthcare |
| license | CC0 1.0 |
| data_tags | Non-IID, Temporal |
| reference | wang2023facial,wang2022infrared |
| rows x columns | 1,001 x 37 |
| task.target | aveOralM |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | VisitDate |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | root-mean-square difference A_rms (with clinical bias and its SD) |
| reference | Wang et al. 2022, Sensors 22(1):215, Sec. 2.5-2.6 (PMC8749858) |
| definition | A_rms = sqrt(mean((T_oral_estimated - T_ref)^2)) in degrees C; the paper reports it and the clinical bias per T_ref interval (<37, 37-38, >38 C). |

<details>
<summary>Feature types: 3 categorical, 1 ordinal, 0 string, 0 datetime</summary>

- categorical (3): `Gender`, `Ethnicity`, `Cosmetics`
- ordinal (1): `Age (18-20 < 21-25 < 21-30 < 26-30 < 31-40 < 41-50 < 51-60 < >60)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{wang2023facial,
  author = {Wang, Quanzeng and Zhou, Yangling and Ghassemi, Pejman and Chenna, Dwith and Chen, Michelle and Casamento, Jon and Pfefer, Joshua and Mcbride, David},
  title = {Facial and oral temperature data from a large set of human subject volunteers (version 1.0.0)},
  howpublished = {PhysioNet},
  year = {2023},
  doi = {10.13026/3bhc-9065},
  url = {https://doi.org/10.13026/3bhc-9065}
}
@article{wang2022infrared,
  author = {Wang, Quanzeng and Zhou, Yangling and Ghassemi, Pejman and McBride, David and Casamento, Jon P. and Pfefer, T. Joshua},
  title = {Infrared Thermography for Measuring Elevated Body Temperature: Clinical Accuracy, Calibration, and Evaluation},
  journal = {Sensors},
  volume = {22},
  number = {1},
  pages = {215},
  year = {2022},
  doi = {10.3390/s22010215}
}
```

</details>

## Sample rows

The first 5 of 1,001 rows of the final frame (the oldest rows: the frame is sorted by `VisitDate`); 12 of 37 columns, the target first. Cells are cut at 40 characters.

| aveOralM | T_offset1 | Max1R13_1 | Max1L13_1 | aveAllR13_1 | aveAllL13_1 | T_RC1 | T_RC_Dry1 | T_RC_Wet1 | T_RC_Max1 | T_LC1 | T_LC_Dry1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 37.04 | 1.08 | 35.33 | 35.55 | 34.31 | 35.14 | 35.5 | 35.3 | 35.5 | 35.52 | 35.53 | 35.53 |
| 37.19 | 0.83 | 34.71 | 34.51 | 34.46 | 34.24 | 34.68 | 34.68 | 34.44 | 34.71 | 34.65 | 34.56 |
| 36.59 | 0.58 | 34.98 | 35.36 | 34.44 | 34.85 | 34.91 | 34.91 | 34.6 | 34.98 | 35.31 | 35.31 |
| 36.99 | 0.86 | 34.95 | 35.1 | 34.3 | 34.59 | 34.97 | 34.97 | 34.85 | 34.98 | 35.09 | 35.09 |
| 37.09 | 0.9 | 35.17 | 35.5 | 34.25 | 35 | 35.14 | 35.14 | 35.08 | 35.17 | 35.5 | 35.5 |

## Curation notes

We start with FLIR_groups1and2.csv from PhysioNet (version 1.0.0): 1,020 subjects of an FDA fever-screening study, each with four rounds of facial temperatures, two oral readings, demographics and the room conditions.

- Prediction point: at a clinic's triage station, after 15 minutes of rest in the room, the camera images a person once and the oral temperature is estimated from that image (facial temperatures, blackbody offset), the room readings and distance the station records, the time of day and what the person states at intake.
- We keep round 1 (`T_offset1` and the 26 facial temperatures) and drop rounds 2-4, imaged after the first oral reading had put the thermometer under the tongue. Both papers analysed round 1 only (decision table). The UCI copy is not used: its `*_1` columns average each subject's rounds.
- We drop the 17 subjects without a complete round-1 image (5 of them at or above 37.5 °C, 4 at or above 38 °C; decision table): their next complete image (round 2 or 3) was taken after the first oral reading, so they lack the image the prediction acts on. Left missing, the gap would mark a group that is 29% febrile against 10.6% elsewhere.
- Target: `aveOralM`, the mean of two oral readings in monitor mode, the reference of both papers. We drop `aveOralF`, the same two readings in fast mode: a measurement of the target.
- We keep `T_atm`, `Humidity`, `Distance` and `T_offset1`, which the v1 notebook dropped: the screening station records all four when it takes the image.
- We convert `Time` to the decimal hour `TimeOfDay`, and drop `SubjectID` (the measurement date and a number) and `Date`.
- We drop subjects 170208-03 and 180228-01, one measurement under two codes a year apart: their images and oral readings agree, while the date, ethnicity and room readings differ (decision table).
- One `Distance` of 79.0, among 0.60-0.77 m that day, is in centimetres: we set 0.79 m.
- The measurement day is no group to hold out: each row is a new person, in the file once, and the day's conditions (`T_atm`, `Humidity`, `Distance`, `T_offset1`) are recorded for every new person, so they are features. The source calibrated on a random 60% of the subjects. The measurement day carries a small part of the target and more of the calibration offset (decision table); `hidden_groups.py` finds no hit.
- The split comparisons are evidence, not the reason (random forest, 10 x 3 folds unless stated): folds grouped by day score as random ones do (R^2 0.699 against 0.700). The set-up changed between the two study years (two locations; median distance 0.80 m in the first winter, 0.60 m in the second). In 6 expanding windows over the newest half of the days, training on all earlier subjects instead of a random set of the same size changes the RMSE by +0.5% to +6.7% across ridge, forest and LightGBM; the first window of the second year is 5-29% worse with a bias of +0.1 °C, and a first-year calibration over-predicts the second year by 0.06-0.09 °C.
- Not trivial: a one-feature segmented calibration of `T_Max1` in the source's style (our 4-knot linear spline; Wang 2022 gives no knots) reaches RMSE 0.276 °C, an additive model of every numeric feature 0.264 °C, better on 29 of 30 splits.
- Anomaly: `Age` has an overlapping bin 21-30 for 10 subjects, and `aveOralM` lies on a 0.05 °C grid shifted by -0.01 °C, which does not change the RMSE. Both kept.
- Scope (SEL-15, amended 2026-10-21, Lennart): each column is a blackbody-compensated temperature at a named facial site, the camera is used as a thermometer, the target is the same physical quantity measured by mouth, and the release holds no images, so the readings are measurements, not image descriptors (SEL-13). satimage and wilt, where an imaging sensor's values serve to recognise what the image shows, are the counter-cases.
- Split decision (2026-10-21, Lennart), replaced 2026-11-23: IID, not temporal. The task learns a calibration, a function of the inputs that should be the same on two different days when the other inputs are the same, so we expect no real signal across time. The year-to-year shift measured above (a first-year calibration over-predicts the second year by 0.06-0.09 °C; past-only training costs +0.5% to +6.7% RMSE) is recorded, and a temporal variant stays a candidate (SPLIT-31).
- Split decision (2026-11-23, Andrej): temporal, three two-month windows on the visit date from the 15th of March, January and November, each training on half the subjects or more (splits comment). The stationary-relation test over the newest three periods (2026-11-19, RMSE in °C, 5 seeds) reads Nov-Dec 2017 not flat for Kumo-Tabular (+0.010 ± 0.003, floor 0.001; Jan-Feb 2018 +0.001 ± 0.007 and Mar-Apr 2018 -0.002 ± 0.004 flat), at the change of set-up between the study years; the windows test what a camera calibrated once meets on later people.
- Ordinal scales (2026-10-30, the curator's decisions of 2026-10-31 and 2026-11-01, CLEAN-14): 1 column is ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`); 1 hold a state outside the scale, placed
  by the curator's rule (missing when the column has no other missing value, else the lowest level; a state that
  is simply not on the scale, such as Other, is missing).

## Splits

Expanding-window temporal splits: 3 test window(s) of 2 months, starting at 2018-03-15, 2018-01-15, 2017-11-15, newest first; train is all earlier data. The test windows by `VisitDate`, as listed: 2018-03-15 to 2018-05-14 (108 test, 893 train rows); 2018-01-24 to 2018-03-14 (291 test, 602 train rows); 2017-11-16 to 2017-12-15 (75 test, 527 train rows).

Target: the 30 splits an IID split of 1,001 subjects would get; three two-month windows fit above the floor. A table this small with only three windows also gets the stationary-relation test, which reads Nov-Dec 2017 not flat, so the windows ship. No gap: the oral reading that sets the label is taken minutes after the image, in the same visit. The visit date comes from the date part of `SubjectID` and is no input (`time_of="label"`): it orders and splits the subjects only. The windows start mid-month because the newest window must hold the newest visits; starting on the 1st (Mar, Jan, Nov) would need a newest window stretched into May and a 48% window under the floor. The set-up changed between the study years (two locations, the median distance from 0.80 to 0.60 m), a first-year calibration over-predicts by 0.06-0.09 °C, and the stationary-relation test reads Nov-Dec 2017 not flat (Kumo-Tabular +0.010 ± 0.003 RMSE, floor 0.001). A screening camera calibrated once is used on later people, which these windows test (Andrej, 2026-11-23). Wang et al. (2022, Sec. 2.5) calibrated on a random 60% of the subjects and note that a random split of one pool may bias the estimate upwards (Sec. 4.5); the earlier random 10 x 3 folds (Lennart, 2026-10-21) are compared in the curation notes.

3 repeat(s) x 1 fold(s) with seed 4267; train 527 to 893 rows, test 75 to 291 rows. Prediction horizon: 2 months. The time column `VisitDate` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 893 | 108 | 2016-11-17 00:00:00 | 2018-03-14 00:00:00 | 2018-03-15 00:00:00 | 2018-05-14 00:00:00 |
| 1 | 0 | 602 | 291 | 2016-11-17 00:00:00 | 2017-12-15 00:00:00 | 2018-01-24 00:00:00 | 2018-03-14 00:00:00 |
| 2 | 0 | 527 | 75 | 2016-11-17 00:00:00 | 2017-11-10 00:00:00 | 2017-11-16 00:00:00 | 2017-12-15 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows infrared_thermography_temperature`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Mar 2018 - May 2018 | 108 | 0.892 | mean 36.99, median 36.99, p10 36.59, p90 37.29 | mean 37.03, median 36.94, p10 36.59, p90 37.54 | 1.848 | Distance (1.85), T_atm (0.67), Humidity (0.58) | 0 |
| 1 | Jan 2018 - Mar 2018 | 291 | 0.601 | mean 37.12, median 36.94, p10 36.59, p90 37.94 | mean 36.99, median 36.94, p10 36.54, p90 37.39 | 2.584 | Distance (2.58), T_atm (1.98), Humidity (0.54) | 0 |
| 2 | Nov 2017 - Dec 2017 | 75 | 0.526 | mean 36.91, median 36.89, p10 36.51, p90 37.22 | mean 37, median 36.94, p10 36.54, p90 37.39 | 3.313 | Distance (3.31), Humidity (2.92), T_atm (2.22) | 0 |

## Decisions

### 1. Round 1 of the FLIR camera, not the mean of the four rounds (the UCI copy)

Both papers analysed the first round only; Zhou et al. (2020) did so to approximate a realistic screening. The first oral reading follows the round-1 image, so rounds 2-4 were imaged after the thermometer had been under the tongue, and the mouth reads warmer from round 2 on. The mean over the rounds, which the UCI copy ships as `*_1`, correlates more with the target partly for that reason and because round 4 images the open mouth. Shipped subjects; differences over the subjects with both rounds.

| index | corr. round 1 | corr. round 2 | corr. round 3 | corr. round 4 (mouth open) | corr. mean of rounds (UCI copy) | round 2 minus round 1 (°C) | round 4 minus round 1 (°C) |
|---|---|---|---|---|---|---|---|
| canthiMax (extended canthi, max) | 0.763 | 0.764 | 0.773 | 0.774 | 0.78 | 0.062 | 0.121 |
| T_Max (whole face, max) | 0.791 | 0.797 | 0.801 | 0.757 | 0.846 | 0.151 | 0.749 |
| T_OR (mouth, mean of the 4 warmest pixels) | 0.639 | 0.675 | 0.703 | 0.703 | 0.762 | 0.411 | 1.219 |
| T_OR_Max (mouth, max) | 0.638 | 0.675 | 0.702 | 0.706 | 0.762 | 0.41 | 1.214 |
| T_FHC_Max (forehead centre, max) | 0.55 | 0.574 | 0.585 | 0.579 | 0.587 | 0.115 | 0.106 |

### 2. Subjects without a complete round-1 image are dropped

Their next complete image comes from round 2 or 3, after the first oral reading had put the thermometer under the tongue, so they lack the image the prediction acts on. Left missing, the missing image would mark a group with a higher share of fever. Subjects of the file without the double-coded pair.

| cohort | subjects | oral temperature >= 37.5 °C | oral temperature >= 38.0 °C | share >= 37.5 °C |
|---|---|---|---|---|
| complete round-1 image (kept) | 1001 | 106 | 45 | 0.106 |
| incomplete round-1 image (dropped) | 17 | 5 | 4 | 0.294 |

### 3. The measurement day is not a group to hold out

154 days with 1-15 subjects (median 6). For each quantity, the share of its variance between the day means, the same share with shuffled days, the permutation p-value and the intraclass correlation. The day carries a small part of the target and more of the offset between the oral temperature and the face maximum, and the room readings identify it. Folds grouped by day score the same as random ones (curation comments).

| index | share between days | same with shuffled days | permutation p | ICC |
|---|---|---|---|---|
| aveOralM (target) | 0.174 | 0.154 | 0.13 | 0.025 |
| aveOralM >= 37.5 °C | 0.169 | 0.154 | 0.193 | 0.019 |
| aveOralM minus T_Max1 (calibration offset) | 0.274 | 0.152 | 0.001 | 0.143 |
| T_atm | 0.838 | 0.154 | 0.001 | 0.81 |
| Humidity | 0.975 | 0.153 | 0.001 | 0.971 |
| Distance | 0.711 | 0.153 | 0.001 | 0.66 |
| T_offset1 | 0.469 | 0.154 | 0.001 | 0.375 |

### 4. One measurement under two subject codes: both rows dropped

The images of rounds 1-3 and the oral readings agree, while the date, the time, the ethnicity and the room readings differ, so neither code can be trusted with the measurement.

| index | 170208-03 | 180228-01 |
|---|---|---|
| Date | 17-02-08 | 18-02-28 |
| Time | 10:35:07 | 10:16:45 |
| Ethnicity | White | Hispanic/Latino |
| T_atm | 24.4 | 23.8 |
| Humidity | 37.8 | 23.8 |
| Gender | Female | Female |
| Age | 18-20 | 18-20 |
| Distance | 0.6 | 0.6 |
| Cosmetics | 1.0 | 1.0 |
| aveOralM | 37.09 | 37.09 |
| aveOralF | 36.95 | 36.95 |
| T_offset1 | 0.9 | 0.9 |
| T_Max1 | 35.42 | 35.42 |
| canthiMax1 | 35.39 | 35.39 |
| T_OR1 | 35.38 | 35.38 |
| largest difference of the 81 image values of rounds 1-3 (°C) | 0.01 | 0.01 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_dimensions_off_protocol`: Three windows of the 30 splits an IID split of 1,001 subjects would get: two-month windows on half the subjects or more leave room for three. A table this small with three windows gets the stationary-relation test, and it reads Nov-Dec 2017 not flat, so the windows ship (Andrej, 2026-11-23).

## Data checks

### Feature summary

<details>
<summary>Show the table (37 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Cosmetics | category | 28 | 2.8 | 2 | 0.0, 1.0 |
| Gender | category | 0 | 0 | 2 | Female, Male |
| Age | category | 0 | 0 | 8 | 18-20, 21-25, 26-30, 31-40, 51-60, 21-30, 41-50, >60 |
| Ethnicity | category | 0 | 0 | 6 | White, Asian, Black or African-American, Hispanic/Latino, Multiracial, American… |
| VisitDate | datetime64\[ns\] | 0 | 0 | 154 | 2017-02-08 00:00:00, 2017-03-29 00:00:00, 2017-04-05 00:00:00, 2017-12-06 00:00… |
| Distance | float64 | 2 | 0.2 | 32 | 0.6, 0.7, 0.65, 0.8, 0.75, 0.62, 0.64, 0.66, 0.63, 0.78 |
| T_offset1 | float64 | 0 | 0 | 196 | 0.78, 0.92, 0.97, 0.89, 0.91, 0.82, 0.79, 0.93, 1.03, 0.96 |
| Max1R13_1 | float64 | 0 | 0 | 257 | 35.39, 35.29, 35.59, 35.25, 35.52, 35.33, 35.05, 35.51, 35.64, 35.58 |
| Max1L13_1 | float64 | 0 | 0 | 249 | 35.53, 35.59, 35.29, 35.48, 35.52, 35.81, 35.36, 35.47, 35.28, 35.26 |
| aveAllR13_1 | float64 | 0 | 0 | 315 | 35.13, 34.68, 35.33, 35.01, 34.87, 34.92, 34.85, 35.49, 34.93, 34.78 |
| aveAllL13_1 | float64 | 0 | 0 | 294 | 35.01, 34.48, 35.03, 34.75, 35.25, 34.77, 35.09, 34.86, 35.53, 34.89 |
| T_RC1 | float64 | 0 | 0 | 244 | 35.39, 35.31, 35.66, 35.25, 35.58, 35.44, 35.49, 35.45, 35.5, 35.84 |
| T_RC_Dry1 | float64 | 0 | 0 | 249 | 35.49, 35.37, 35.32, 35.45, 35.66, 35.55, 35.31, 35.36, 35.33, 35.34 |
| T_RC_Wet1 | float64 | 0 | 0 | 260 | 35.23, 35.1, 35.38, 35.75, 35.39, 35.47, 35.51, 35.36, 35.67, 35.17 |
| T_RC_Max1 | float64 | 0 | 0 | 247 | 35.52, 35.39, 35.25, 35.59, 35.68, 35.33, 35.34, 35.23, 35.32, 35.66 |
| T_LC1 | float64 | 0 | 0 | 247 | 35.5, 35.82, 35.31, 35.16, 35.47, 35.54, 35.42, 35.92, 35.63, 35.52 |
| T_LC_Dry1 | float64 | 0 | 0 | 250 | 35.26, 35.47, 35.33, 35.16, 35.5, 35.54, 35.78, 35.31, 35.59, 35.92 |
| T_LC_Wet1 | float64 | 0 | 0 | 271 | 35.54, 35.24, 35.38, 35.35, 35.29, 35.04, 35.4, 35.17, 35.14, 34.77 |
| T_LC_Max1 | float64 | 0 | 0 | 246 | 35.53, 35.64, 35.47, 35.51, 35.67, 35.36, 35.33, 35.85, 35.7, 35.59 |
| RCC1 | float64 | 0 | 0 | 270 | 34.83, 35.03, 35.46, 34.9, 35.7, 35.27, 35.26, 35.42, 35.02, 35.23 |
| LCC1 | float64 | 0 | 0 | 279 | 34.96, 35.0, 34.9, 35.12, 35.48, 35.29, 35.17, 35.22, 35.27, 35.35 |
| canthiMax1 | float64 | 0 | 0 | 242 | 35.53, 35.47, 35.94, 35.68, 35.74, 35.54, 35.59, 35.67, 35.52, 35.88 |
| canthi4Max1 | float64 | 0 | 0 | 247 | 35.31, 35.49, 35.5, 35.45, 35.92, 35.77, 35.67, 35.44, 35.48, 35.75 |
| T_FHCC1 | float64 | 0 | 0 | 289 | 34.91, 34.48, 34.49, 34.93, 34.36, 34.26, 34.62, 34.74, 34.69, 34.47 |
| T_FHRC1 | float64 | 0 | 0 | 300 | 34.44, 34.87, 34.62, 34.75, 34.14, 34.65, 34.5, 34.27, 34.78, 34.39 |
| T_FHLC1 | float64 | 0 | 0 | 308 | 34.69, 34.56, 34.4, 34.72, 34.57, 34.75, 34.98, 34.35, 34.33, 34.12 |
| T_FHBC1 | float64 | 0 | 0 | 307 | 34.37, 34.48, 34.5, 34.69, 34.61, 35.1, 34.29, 34.88, 34.43, 34.35 |
| T_FHTC1 | float64 | 0 | 0 | 320 | 34.74, 34.77, 34.7, 34.29, 34.71, 34.88, 34.8, 34.86, 34.73, 34.38 |
| T_FH_Max1 | float64 | 0 | 0 | 244 | 35.2, 35.41, 35.26, 35.29, 35.18, 35.23, 35.19, 35.16, 35.43, 35.27 |
| T_FHC_Max1 | float64 | 0 | 0 | 275 | 35.08, 35.28, 34.98, 35.36, 35.11, 35.34, 34.72, 34.91, 35.07, 35.22 |
| T_Max1 | float64 | 0 | 0 | 229 | 35.81, 35.94, 35.41, 36.04, 35.71, 35.53, 35.84, 35.7, 35.67, 35.66 |
| T_OR1 | float64 | 0 | 0 | 287 | 35.15, 35.26, 35.53, 34.89, 35.36, 35.01, 35.67, 35.65, 35.07, 35.46 |
| T_OR_Max1 | float64 | 0 | 0 | 283 | 35.64, 35.31, 34.96, 35.37, 35.39, 35.78, 35.67, 35.4, 35.25, 35.57 |
| aveOralM | float64 | 0 | 0 | 69 | 36.89, 36.99, 36.94, 36.79, 37.04, 37.09, 36.84, 36.74, 37.14, 36.69 |
| T_atm | float64 | 0 | 0 | 78 | 24.0, 24.1, 24.2, 23.8, 23.4, 24.3, 23.5, 23.2, 23.9, 23.7 |
| Humidity | float64 | 0 | 0 | 349 | 30.0, 20.1, 13.5, 48.5, 15.1, 27.2, 14.0, 17.9, 15.5, 18.1 |
| TimeOfDay | float64 | 0 | 0 | 982 | 10.0608, 15.3489, 16.7353, 11.1256, 15.2389, 14.4136, 11.5386, 14.3522, 15.4842… |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 2.024 | 1.923 | 0.255 | 0 | log | 50666.7 | 170087 | exponential |

### Numeric features

<details>
<summary>Show the table (32 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| T_offset1 | 1001 | 0.96013 | 0.418634 | -0.76 | 3.58 |
| Max1R13_1 | 1001 | 35.5279 | 0.610207 | 33.35 | 38.52 |
| Max1L13_1 | 1001 | 35.5407 | 0.586615 | 33.55 | 38.16 |
| aveAllR13_1 | 1001 | 34.788 | 0.801672 | 29.95 | 37.74 |
| aveAllL13_1 | 1001 | 34.9047 | 0.720366 | 31.54 | 37.78 |
| T_RC1 | 1001 | 35.5924 | 0.583712 | 33.34 | 38.51 |
| T_RC_Dry1 | 1001 | 35.5145 | 0.60311 | 33.34 | 38.51 |
| T_RC_Wet1 | 1001 | 35.4788 | 0.605948 | 33.3 | 38.41 |
| T_RC_Max1 | 1001 | 35.6223 | 0.582944 | 33.35 | 38.52 |
| T_LC1 | 1001 | 35.5707 | 0.573993 | 33.78 | 38.16 |
| T_LC_Dry1 | 1001 | 35.5368 | 0.580138 | 33.67 | 38.16 |
| T_LC_Wet1 | 1001 | 35.3966 | 0.621006 | 33.12 | 37.93 |
| T_LC_Max1 | 1001 | 35.6022 | 0.573713 | 33.79 | 38.21 |
| RCC1 | 1001 | 35.182 | 0.653642 | 32.78 | 38.31 |
| LCC1 | 1001 | 35.1347 | 0.65289 | 32.57 | 37.91 |
| canthiMax1 | 1001 | 35.7175 | 0.560948 | 33.85 | 38.52 |
| canthi4Max1 | 1001 | 35.6877 | 0.560963 | 33.82 | 38.51 |
| T_FHCC1 | 1001 | 34.4393 | 0.772657 | 30.02 | 37.18 |
| T_FHRC1 | 1001 | 34.4352 | 0.788801 | 29.54 | 37.24 |
| T_FHLC1 | 1001 | 34.4466 | 0.774688 | 30.21 | 37.07 |
| T_FHBC1 | 1001 | 34.3445 | 0.772065 | 30.26 | 37.27 |
| T_FHTC1 | 1001 | 34.4301 | 0.91761 | 27.7 | 37.44 |
| T_FH_Max1 | 1001 | 35.3558 | 0.562935 | 33.08 | 38.02 |
| T_FHC_Max1 | 1001 | 34.9995 | 0.643021 | 31.63 | 37.58 |
| T_Max1 | 1001 | 35.8208 | 0.530714 | 33.85 | 38.52 |
| T_OR1 | 1001 | 35.2935 | 0.697821 | 32.18 | 37.75 |
| T_OR_Max1 | 1001 | 35.3278 | 0.697675 | 32.18 | 37.76 |
| aveOralM | 1001 | 37.0264 | 0.504699 | 35.54 | 40.34 |
| T_atm | 1001 | 24.1201 | 1.34557 | 20.2 | 29.1 |
| Humidity | 1001 | 28.7316 | 13.0793 | 9.9 | 61.2 |
| Distance | 999 | 0.652983 | 0.0679791 | 0.54 | 0.92 |
| TimeOfDay | 1001 | 13.4584 | 2.12498 | 8.52611 | 17.2958 |

</details>

### Categorical features

<details>
<summary>Show the table (20 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Age | 1 | 18-20 | 524 | 52.35 |
| Age | 2 | 21-25 | 347 | 34.67 |
| Age | 3 | 26-30 | 66 | 6.59 |
| Age | 4 | 31-40 | 31 | 3.1 |
| Age | 5 | 51-60 | 11 | 1.1 |
| Cosmetics | 1 | 0.0 | 665 | 66.43 |
| Cosmetics | 2 | 1.0 | 308 | 30.77 |
| Cosmetics | 3 | &lt;NA> | 28 | 2.8 |
| Ethnicity | 1 | White | 494 | 49.35 |
| Ethnicity | 2 | Asian | 255 | 25.47 |
| Ethnicity | 3 | Black or African-American | 143 | 14.29 |
| Ethnicity | 4 | Hispanic/Latino | 56 | 5.59 |
| Ethnicity | 5 | Multiracial | 49 | 4.9 |
| Gender | 1 | Female | 600 | 59.94 |
| Gender | 2 | Male | 401 | 40.06 |
| VisitDate | 1 | 2017-02-08 00:00:00 | 15 | 1.5 |
| VisitDate | 2 | 2017-03-29 00:00:00 | 15 | 1.5 |
| VisitDate | 3 | 2017-04-05 00:00:00 | 14 | 1.4 |
| VisitDate | 4 | 2017-12-06 00:00:00 | 13 | 1.3 |
| VisitDate | 5 | 2017-04-12 00:00:00 | 12 | 1.2 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27281-b402-73cf-8bc7-787fd24306a2 |
| checksum | v2:b798fa5e7514253ad80eb3c48e9af79c8f3f8feff428a24697a684316d1ca73a |
| built_at | 2026-12-14T03:03:53+00:00 |
| path | infrared_thermography_temperature/01a27281-b402-73cf-8bc7-787fd24306a2 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
