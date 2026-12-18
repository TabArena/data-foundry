---
report_format: data-foundry-report-v2
unique_name: bias_correction_r_bias_correction_r_2
container_format: 2
checksum: v2:3ab5e66669d6b21e83e62a958ee7ab85df07f0a228ae6022fe92aba6b021d572
build:
  uuid: 01a2727d-ba29-7fc5-b4e0-50f460dbc386
  checksum: v2:3ab5e66669d6b21e83e62a958ee7ab85df07f0a228ae6022fe92aba6b021d572
  built_at: '2026-12-14T02:59:36+00:00'
  path: bias_correction_r_bias_correction_r_2/01a2727d-ba29-7fc5-b4e0-50f460dbc386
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
  n_rows: 7648
  n_features: 23
  dtypes:
    category: 1
    datetime64[ns]: 1
    float64: 22
  n_test_dataset_rows: null
task:
  target: Next_Tmin
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: Date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 7
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: days
  reason: 'Weather models are refit often (one to two weeks at most, as the curators
    argue for

    climate_model_weather_forecasting), so a bias-correction model is refit and then
    used every evening for 7 days.

    9 test windows of 7 days walk back from 2017-08-30, newest first, and cover the
    whole last summer (2017-06-30 to

    2017-08-30; the oldest window holds 6 days). Train is every earlier station-day
    from 2013-06-30 up to a gap of 1

    day: the label of the day before a window is the minimum of the window''s first
    day, which is complete only at

    midnight, after the first prediction that evening. Each window holds 149-175 station-days
    (6-7 days of the 25

    stations), and the oldest trains on the four summers 2013-2016. The 9 windows
    are the 3 x 3 splits of the v2

    protocol for this size; the paper''s own hindcast refits every day (Cho et al.
    2020, Sec. 3.3).

    The windows stay in the newest summer rather than spread over 2016 and 2017, an
    exception to the preference

    for other years and seasons (Andrej, 2026-11-27): the newest weeks are the period
    an evening refit serves.

    Protocol: a station''s next-day row, whose `Present_Tmin` is within 0.42 degrees
    of the label, is in the same

    test window for six of the seven days of a window; each test row is predicted
    from the training rows and its

    own features only, and no feature or model step may use other test rows (CC 2026-11-27).'
  n_train:
    min: 6110
    max: 7452
  n_test:
    min: 149
    max: 175
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- 'Temporal split: the 25 stations of a day share its weather'
- Next_Tmin is the target; Next_Tmax is dropped
- The targets are AWS daily extremes, the present-day columns hourly extremes up to
  21 KST
- Nine one-week test windows over the last summer, with a one-day gap
---

# bias_correction_r_bias_correction_r_2

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `Next_Tmin`, scored with `rmse` on temporal splits by `Date`. 7,648 rows and 23 features. Source: UCI (2020).

Built as `01a2727d-ba29-7fc5-b4e0-50f460dbc386` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What will tomorrow's lowest air temperature be at a Seoul weather station?

**Use case.** Each evening, once the Korea Meteorological Administration's regional model run of 9 pm is out, a forecaster corrects the model's forecast of the next day's minimum temperature for each station's local bias (Cho et al. 2020).

**One row.** One station on one summer day: 25 automatic weather stations in Seoul, June 30 to August 30 of each year 2013-2017.

**Predicted.** The station's minimum air temperature on the next day, in degrees Celsius.

**Known at prediction time.** The station with its location, elevation and slope, the day's incoming solar radiation, the highest and lowest temperatures observed that day up to 9 pm, and the model's forecasts for the next day (temperature, humidity, wind, latent heat, cloud cover, rain).

**What the test data stands for.** Nine test weeks cover the last summer (2017-06-30 to 2017-08-30); each trains on every earlier station-day up to one day before the week, as for a correction refit weekly.

**Our changes to the source.** We keep one of the two targets, the next day's minimum, and drop the maximum, observed after the prediction point; we split by date instead of at random, as the stations of one day share its weather.

> **Use case fit: direct (the rows, features and split mirror the use case).** Everything the model sees is out by the evening, and each test week follows its training days as in operation. The task is narrow: 25 stations of one city, summers only.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/bias_correction_r_bias_correction_r_2.md`](../../../../curation/records/bias_correction_r_bias_correction_r_2.md)
- The original source: <https://doi.org/10.24432/C59K76>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/bias_correction_r_bias_correction_r_2/`. To get them:

```text
We download the static zip of UCI dataset 514 (donated on 2020-02-17). It holds one file, Bias_correction_ucl.csv
(sha256 c60150c3e0c80b7bbb9e96eed7458404e1745327899d4b351462987109cbf5ea; the zip of 2026-10-07 has sha256
822659f0ed1e778c331a1f0b1db2bd21745ee476153fa93ef9c8e1b720938bb6).

mkdir -p local-data-warehouse/bias_correction_r_bias_correction_r_2
wget -O local-data-warehouse/bias_correction_r_bias_correction_r_2/bias_correction.zip "https://archive.ics.uci.edu/static/public/514/bias+correction+of+numerical+prediction+model+temperature+forecast.zip"
unzip local-data-warehouse/bias_correction_r_bias_correction_r_2/bias_correction.zip -d local-data-warehouse/bias_correction_r_bias_correction_r_2/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/bias_correction_r_bias_correction_r_2   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/bias_correction_r_bias_correction_r_2   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C59K76 |
| year | 2020 |
| domain | environmental science & climate |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal, Spatial |
| reference | cho2020comparative,uci2020biascorrection |
| rows x columns | 7,648 x 24 |
| task.target | Next_Tmin |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | Date |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | Cho et al. 2020 report R^2, bias and RMSE side by side (Sec. 3.3) without naming one as the criterion; rmse is the regression fallback (and one of the reported metrics). |

<details>
<summary>Feature types: 1 categorical, 0 string, 1 datetime</summary>

- categorical (1): `station`
- string (0): none
- datetime (1): `Date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{cho2020comparative,
  title = {Comparative Assessment of Various Machine Learning-Based Bias Correction Methods for Numerical Weather
    Prediction Model Forecasts of Extreme Air Temperatures in Urban Areas},
  author = {Cho, Dongjin and Yoo, Cheolhee and Im, Jungho and Cha, Dong-Hyun},
  journal = {Earth and Space Science},
  volume = {7},
  number = {4},
  pages = {e2019EA000740},
  year = {2020},
  doi = {10.1029/2019EA000740}
}
@misc{uci2020biascorrection,
  title = {Bias correction of numerical prediction model temperature forecast},
  year = {2020},
  howpublished = {UCI Machine Learning Repository},
  doi = {10.24432/C59K76}
}
```

</details>

## Sample rows

The first 5 of 7,648 rows of the final frame (the oldest rows: the frame is sorted by `Date`); 12 of 24 columns, the target first. Cells are cut at 40 characters.

| Next_Tmin | station | Date | Present_Tmax | Present_Tmin | LDAPS_RHmin | LDAPS_RHmax | LDAPS_Tmax_lapse | LDAPS_Tmin_lapse | LDAPS_WS | LDAPS_LH | LDAPS_CC1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 22.2 | 12 | 2013-06-30 00:00:00 | 31.6 | 22.2 | 51.2883 | 80.338 | 28.9363 | 24.3659 | 6.42399 | 28.7193 | 0.251017 |
| 22.8 | 15 | 2013-06-30 00:00:00 | 32.5 | 23.6 | 51.7734 | 72.9992 | 29.6401 | 25.1529 | 6.36055 | 32.2751 | 0.301713 |
| 23 | 20 | 2013-06-30 00:00:00 | 30.9 | 22.2 | 61.4938 | 95.2452 | 28.503 | 23.0315 | 6.81479 | 70.1669 | 0.199888 |
| 23.2 | 23 | 2013-06-30 00:00:00 | 32.7 | 24.4 | 54.7056 | 75.9198 | 28.858 | 24.7337 | 6.01962 | 90.8385 | 0.34609 |
| 23.7 | 22 | 2013-06-30 00:00:00 | 32.2 | 23.9 | 54.5125 | 88.5247 | 29.1889 | 23.8014 | 6.02039 | 88.0782 | 0.179406 |

## Curation notes

We start with Bias_correction_ucl.csv from UCI (dataset 514): 7,750 station-days of 25 automatic weather
stations (AWS) of the Korea Meteorological Administration (KMA) in Seoul, June 30 to August 30 of each year
2013-2017. Each row holds 14 next-day forecasts of KMA's LDAPS model, the day's observed extremes and two
targets, the next day's minimum (`Next_Tmin`) and maximum (`Next_Tmax`) air temperature.

- Prediction point: the evening of the present day (`Date`), once the LDAPS run of 21 KST is out; the
  present-day extremes cover 0-21 KST (Cho et al. 2020, Sec. 2.2-2.3). The model corrects the bias of the LDAPS
  forecast of the next day's minimum at the station.
- One target, `Next_Tmin`: the v2 task holds one target. For the minimum, the mean of untuned CatBoost, LightGBM
  and ridge beats the standard correction, model output statistics (MOS) fitted per station, on 7 of 9 windows;
  for the maximum, MOS beats every untuned model (decision table). We drop `Next_Tmax`: it is observed on the
  next day, after the prediction point.
- Temporal split, not random: the 25 stations of a day share its weather, and only 17.5% of the variance of
  `Next_Tmin` lies within a day: untuned LightGBM reaches RMSE 0.62 with random folds and 1.00 when each day's
  stations stay on one side (decision table). The paper also validates by hindcast on all earlier days (Sec.
  3.3).
- `station` stays a feature (category): the same 25 stations report every day, and the model serves them on
  later days. The paper's leave-one-station-out test (Sec. 4.3) asks a secondary question.
- We drop the last two rows of the file: they have no station and no date and hold the minimum and the maximum
  of every column.
- We drop the 27 rows without a target (both targets are missing together).
- We drop the 75 station-days without an LDAPS run (2013-08-10, 2016-07-31 and 2016-08-20, all in train): the
  task corrects the forecast, and without one there is nothing to correct. The observed extremes missing on 60
  other station-days stay missing: a station can fail on the evening of a prediction.
- Note: the targets are the AWS daily extremes, the present-day columns the extremes of hourly readings up to 21
  KST (Sec. 2.3). So a row's label is close to, and mostly below, the next day's `Present_Tmin` at the station,
  a value known only on the next day (decision table).
- Potential leak, kept on purpose (an evaluation channel, Andrej, 2026-11-27): the label of a station-day is
  within 0.42 degrees of the same station's next-day `Present_Tmin` (correlation 0.990), and for six of the
  seven days of each window that next-day row is in the same test window. A model that reads each row on its
  own gains nothing, so the score is honest; a method that joins the next-day row from the test frame, such as
  a lead feature built over the test rows or an in-context model, roughly halves its error (untuned LightGBM,
  the 9 windows: RMSE 0.809 on each row alone, 0.438 with the next-day minimum joined; the training mean
  2.071). Protocol: each test row is predicted from the training rows and its own features only; no feature
  or model step may use other test rows, and a method that reads another test row of the same station is
  called out and not benchmarked.
- Note: the task probes flag no_spread and unstable; we keep the task. Untuned LightGBM beats the training mean
  on 8 of 9 windows (skill 0.61-0.96); in the oldest, 2017-06-30 to 07-06, the training mean is already within
  RMSE 1.11 and LightGBM falls just below it (skill -0.07). The skill varies with the training mean's error
  between weeks, and a window of 6-7 days separates strong methods little. Once tuned results exist, check
  that tuned single models beat the per-station MOS.
- Anomaly: UCI and the paper's Table 1 give `LDAPS_CC1`-`LDAPS_CC4` (cloud cover) and `LDAPS_PPT1`-`LDAPS_PPT4`
  (precipitation) in "%", but the cloud covers lie between 0 and 0.98. We keep the values as published.

## Splits

Expanding-window temporal splits: 9 test window(s) of 7 days, walking back from the newest data, newest first; train is all earlier data up to a gap of 1 days. The test windows by `Date`, as listed: 2017-08-24 to 2017-08-30 (173 test, 7,452 train rows); 2017-08-17 to 2017-08-23 (172 test, 7,278 train rows); 2017-08-10 to 2017-08-16 (172 test, 7,106 train rows); 2017-08-03 to 2017-08-09 (175 test, 6,931 train rows); 2017-07-27 to 2017-08-02 (174 test, 6,757 train rows); 2017-07-20 to 2017-07-26 (175 test, 6,582 train rows); 2017-07-13 to 2017-07-19 (175 test, 6,407 train rows); 2017-07-06 to 2017-07-12 (173 test, 6,234 train rows); 2017-06-30 to 2017-07-05 (149 test, 6,110 train rows).

Weather models are refit often (one to two weeks at most, as the curators argue for
climate_model_weather_forecasting), so a bias-correction model is refit and then used every evening for 7 days.
9 test windows of 7 days walk back from 2017-08-30, newest first, and cover the whole last summer (2017-06-30 to
2017-08-30; the oldest window holds 6 days). Train is every earlier station-day from 2013-06-30 up to a gap of 1
day: the label of the day before a window is the minimum of the window's first day, which is complete only at
midnight, after the first prediction that evening. Each window holds 149-175 station-days (6-7 days of the 25
stations), and the oldest trains on the four summers 2013-2016. The 9 windows are the 3 x 3 splits of the v2
protocol for this size; the paper's own hindcast refits every day (Cho et al. 2020, Sec. 3.3).
The windows stay in the newest summer rather than spread over 2016 and 2017, an exception to the preference
for other years and seasons (Andrej, 2026-11-27): the newest weeks are the period an evening refit serves.
Protocol: a station's next-day row, whose `Present_Tmin` is within 0.42 degrees of the label, is in the same
test window for six of the seven days of a window; each test row is predicted from the training rows and its
own features only, and no feature or model step may use other test rows (CC 2026-11-27).

9 repeat(s) x 1 fold(s) with seed 4267; train 6,110 to 7,452 rows, test 149 to 175 rows. Prediction horizon: 7 days. Gap between train and test: 1 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 7452 | 173 | 2013-06-30 00:00:00 | 2017-08-22 00:00:00 | 2017-08-24 00:00:00 | 2017-08-30 00:00:00 |
| 1 | 0 | 7278 | 172 | 2013-06-30 00:00:00 | 2017-08-15 00:00:00 | 2017-08-17 00:00:00 | 2017-08-23 00:00:00 |
| 2 | 0 | 7106 | 172 | 2013-06-30 00:00:00 | 2017-08-08 00:00:00 | 2017-08-10 00:00:00 | 2017-08-16 00:00:00 |
| 3 | 0 | 6931 | 175 | 2013-06-30 00:00:00 | 2017-08-01 00:00:00 | 2017-08-03 00:00:00 | 2017-08-09 00:00:00 |
| 4 | 0 | 6757 | 174 | 2013-06-30 00:00:00 | 2017-07-25 00:00:00 | 2017-07-27 00:00:00 | 2017-08-02 00:00:00 |
| 5 | 0 | 6582 | 175 | 2013-06-30 00:00:00 | 2017-07-18 00:00:00 | 2017-07-20 00:00:00 | 2017-07-26 00:00:00 |
| 6 | 0 | 6407 | 175 | 2013-06-30 00:00:00 | 2017-07-11 00:00:00 | 2017-07-13 00:00:00 | 2017-07-19 00:00:00 |
| 7 | 0 | 6234 | 173 | 2013-06-30 00:00:00 | 2017-07-04 00:00:00 | 2017-07-06 00:00:00 | 2017-07-12 00:00:00 |
| 8 | 0 | 6110 | 149 | 2013-06-30 00:00:00 | 2016-08-30 00:00:00 | 2017-06-30 00:00:00 | 2017-07-05 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows bias_correction_r_bias_correction_r_2`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Aug 2017 |  | 173 | 0.974 | mean 18.23, median 17.9, p10 15.7, p90 21.48 | mean 23.02, median 23.2, p10 19.9, p90 26.2 | 7.489 | Solar radiation (7.49), LDAPS_Tmin_lapse (5.51), LDAPS_CC3 (3.88) | 0 |
| 1 | Aug 2017 |  | 172 | 0.952 | mean 22.96, median 23.1, p10 21.61, p90 24.1 | mean 23.03, median 23.2, p10 19.9, p90 26.2 | 6.722 | Solar radiation (6.72), LDAPS_CC1 (2.67), LDAPS_CC3 (2.13) | 0 |
| 2 | Aug 2017 |  | 172 | 0.929 | mean 22.21, median 21.95, p10 20.41, p90 24.3 | mean 23.04, median 23.2, p10 19.9, p90 26.2 | 6.594 | Solar radiation (6.59), LDAPS_CC4 (3.33), LDAPS_CC3 (1.70) | 0 |
| 3 | Aug 2017 |  | 175 | 0.906 | mean 25.12, median 25.2, p10 23.1, p90 27.2 | mean 22.98, median 23.1, p10 19.8, p90 26.1 | 6.498 | Solar radiation (6.50), LDAPS_CC1 (3.15), LDAPS_Tmin_lapse (3.03) | 0 |
| 4 | Jul 2017 - Aug 2017 |  | 174 | 0.883 | mean 24.62, median 24.35, p10 23.1, p90 26.7 | mean 22.94, median 23.1, p10 19.8, p90 26.1 | 6.219 | Solar radiation (6.22), LDAPS_CC2 (2.58), LDAPS_CC1 (2.44) | 0 |
| 5 | Jul 2017 |  | 175 | 0.861 | mean 25.21, median 25.1, p10 23.5, p90 27.36 | mean 22.88, median 23, p10 19.8, p90 26 | 6.355 | Solar radiation (6.35), LDAPS_CC3 (3.72), LDAPS_CC4 (2.61) | 0 |
| 6 | Jul 2017 |  | 175 | 0.838 | mean 23.89, median 23.6, p10 22.5, p90 25.9 | mean 22.86, median 23, p10 19.7, p90 26.1 | 5.43 | Solar radiation (5.43), LDAPS_CC2 (1.86), LDAPS_Tmin_lapse (1.86) | 0 |
| 7 | Jul 2017 |  | 173 | 0.815 | mean 23.32, median 23.3, p10 22, p90 24.8 | mean 22.84, median 23, p10 19.7, p90 26.1 | 5.9 | Solar radiation (5.90), Present_Tmin (1.88), LDAPS_Tmin_lapse (1.85) | 0 |
| 8 | Jun 2017 - Jul 2017 | Mon, Tue, Wed, Fri, Sat, Sun | 149 | 0.799 | mean 22.58, median 22.5, p10 21.2, p90 23.9 | mean 22.85, median 23, p10 19.7, p90 26.1 | 7.166 | Solar radiation (7.17), LDAPS_CC1 (3.27), Present_Tmin (2.71) | 0 |

## Decisions

### 1. Temporal split: the 25 stations of a day share its weather

Most of the target's variance lies between days, so a random split would train on the other stations of each test day. Untuned LightGBM on 3 folds: RMSE 0.62 with random folds, 1.00 with each day's stations on one side.

| statistic | Next_Tmin | Next_Tmax |
|---|---|---|
| standard deviation | 2.48 | 3.12 |
| mean within-day standard deviation (25 stations) | 1.02 | 0.93 |
| standard deviation of the daily means | 2.26 | 2.99 |
| share of the variance within days | 0.175 | 0.088 |

### 2. Next_Tmin is the target; Next_Tmax is dropped

The v2 task holds one target. For the minimum, the mean of untuned CatBoost, LightGBM and ridge (RMSE 0.785) beats the best per-station MOS (0.823) on 7 of the 9 windows; for the maximum, MOS on the forecast alone (1.575) beats every untuned model (1.587-1.676) and ties their mean (1.578). The maximum is observed on the next day, after the prediction point, so it cannot stay as a feature.

| LDAPS forecast | Next_Tmin | Next_Tmax |
|---|---|---|
| bias of the raw forecast, 2013-2017 | 0.6 | -0.62 |
| RMSE of the raw forecast, 2013-2017 | 1.3 | 1.85 |
| mean RMSE, 9 windows: raw forecast | 1.202 | 1.843 |
| mean RMSE, 9 windows: forecast minus the station's mean error | 0.87 | 1.618 |
| mean RMSE, 9 windows: per-station MOS on the forecast | 0.855 | 1.575 |
| mean RMSE, 9 windows: per-station MOS on forecast and present extreme | 0.823 | 1.625 |

### 3. The targets are AWS daily extremes, the present-day columns hourly extremes up to 21 KST

A row's target is not the next row's present-day value: the daily minimum lies below the lowest hourly reading and the daily maximum above the highest one (Cho et al. 2020, Sec. 2.3).

| same station, next day | pairs | above | equal | below | mean (degrees C) |
|---|---|---|---|---|---|
| Next_Tmin - next day's Present_Tmin | 7564 | 0.0% | 17.7% | 82.3% | -0.25 |
| Next_Tmax - next day's Present_Tmax | 7564 | 94.1% | 5.7% | 0.2% | 0.55 |

### 4. Nine one-week test windows over the last summer, with a one-day gap

One- or two-week windows follow what the curators argue for weather (climate_model_weather_forecasting). Walking back from the newest data, fourteen-day windows stop after five, at the empty weeks before July 2017. Explicit cutoffs in the summers 2016 and 2017 give 9 fourteen-day windows with 118 test days, but they separate the methods no better: paired standard errors between untuned CatBoost, LightGBM and ridge of 0.023-0.047 RMSE, against 0.028-0.042 on the shipped windows.

| option | windows | first test day | test days | test rows | train share |
|---|---|---|---|---|---|
| 7 days x 9, gap 1 day (shipped) | 9 | 2017-06-30 | 62 | 149-175 | 80%-97% |
| 7 days x 9, no gap | 9 | 2017-06-30 | 62 | 149-175 | 80%-98% |
| 14 days x 9 walking back, gap 1 day | 5 | 2017-06-30 | 62 | 149-349 | 80%-95% |
| 14 days x 9, cutoffs in 2016 and 2017, gap 1 day | 9 | 2016-07-06 | 116 | 149-350 | 62%-95% |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

<details>
<summary>Show the table (24 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| station | category | 0 | 0 | 25 | 1, 2, 3, 4, 9, 14, 17, 13, 10, 23 |
| Date | datetime64\[ns\] | 0 | 0 | 307 | 2017-08-30 00:00:00, 2013-06-30 00:00:00, 2013-07-01 00:00:00, 2013-07-02 00:00… |
| Present_Tmax | float64 | 60 | 0.78 | 167 | 31.4, 29.4, 29.1, 30.6, 29.2, 31.9, 29.7, 30.3, 30.0, 32.2 |
| Present_Tmin | float64 | 60 | 0.78 | 155 | 24.0, 23.8, 23.5, 23.1, 23.3, 23.7, 23.6, 23.9, 23.0, 23.4 |
| LDAPS_RHmin | float64 | 0 | 0 | 7645 | 51.8106, 71.6581, 77.0303, 48.5949, 44.2931, 44.9316, 51.6498, 44.8055, 42.2436… |
| LDAPS_RHmax | float64 | 0 | 0 | 7637 | 91.8782, 91.2065, 85.8637, 96.0584, 91.7761, 92.531, 88.9382, 99.252, 88.8766, … |
| LDAPS_Tmax_lapse | float64 | 0 | 0 | 7648 | 22.7738, 22.2232, 22.9253, 22.1796, 21.9683, 21.4139, 23.655, 22.7078, 22.6979,… |
| LDAPS_Tmin_lapse | float64 | 0 | 0 | 7648 | 15.906, 15.955, 15.9721, 16.3967, 14.8925, 15.2561, 16.4708, 16.3501, 15.2971, … |
| LDAPS_WS | float64 | 0 | 0 | 7648 | 4.4977, 4.7645, 4.3398, 4.1573, 4.1508, 3.631, 4.4507, 4.5706, 4.3527, 6.894 |
| LDAPS_LH | float64 | 0 | 0 | 7648 | 13.2751, 37.7862, 33.3929, 58.3085, 53.2461, 73.2566, 7.9231, 64.0054, 38.5391,… |
| LDAPS_CC1 | float64 | 0 | 0 | 7543 | 0.0, 0.54, 0.3226, 0.3606, 0.3679, 0.2134, 0.3335, 0.3165, 0.3481, 0.3502 |
| LDAPS_CC2 | float64 | 0 | 0 | 7555 | 0.0, 0.0038, 0.0374, 0.0087, 0.0098, 0.0276, 0.0119, 0.022, 0.0212, 0.0063 |
| LDAPS_CC3 | float64 | 0 | 0 | 7572 | 0.0, 0.0009, 0.0, 0.2948, 0.3495, 0.3593, 0.2896, 0.1257, 0.038, 0.0601 |
| LDAPS_CC4 | float64 | 0 | 0 | 7497 | 0.0, 0.0026, 0.0017, 0.0052, 0.0, 0.0, 0.0001, 0.0001, 0.0043, 0.373 |
| LDAPS_PPT1 | float64 | 0 | 0 | 2798 | 0.0, 0.002, 0.0026, 0.0017, 0.0005, 0.0022, 0.0001, 0.0006, 0.0, 0.2404 |
| LDAPS_PPT2 | float64 | 0 | 0 | 2498 | 0.0, 0.002, 0.0, 0.0008, 0.0017, 0.0, 0.0014, 0.0026, 0.0005, 0.0001 |
| LDAPS_PPT3 | float64 | 0 | 0 | 2345 | 0.0, 0.002, 0.0009, 0.0026, 0.0003, 0.0002, 0.0017, 0.0, 0.0001, 0.0009 |
| LDAPS_PPT4 | float64 | 0 | 0 | 1912 | 0.0, 0.002, 0.0005, 0.0011, 0.0011, 0.0019, 0.0, 0.0007, 0.5004, 0.4046 |
| lat | float64 | 0 | 0 | 12 | 37.5776, 37.5507, 37.4967, 37.6046, 37.6181, 37.5237, 37.5372, 37.4697, 37.5102… |
| lon | float64 | 0 | 0 | 25 | 126.891, 127.04, 127.058, 127.022, 126.826, 126.955, 127.083, 126.927, 127.032,… |
| DEM | float64 | 0 | 0 | 25 | 15.5876, 26.298, 33.3068, 45.716, 50.9312, 208.507, 59.8324, 30.968, 44.7624, 2… |
| Slope | float64 | 0 | 0 | 25 | 0.1554, 0.5721, 0.2661, 2.5348, 0.4125, 5.1782, 2.6865, 0.618, 0.5141, 2.785 |
| Solar radiation | float64 | 0 | 0 | 1575 | 4438.3735, 4445.646, 4458.8247, 4448.519, 4451.3452, 4435.6118, 4463.7944, 4441… |
| Next_Tmin | float64 | 0 | 0 | 157 | 23.5, 23.4, 24.0, 23.2, 23.8, 23.9, 23.7, 22.1, 23.6, 23.1 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | -0.393 | -0.781 | 6.153 | 0.013 | log | 67689.4 | 7.47224e+15 | exponential |

### Numeric features

<details>
<summary>Show the table (22 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Present_Tmax | 7588 | 29.7484 | 2.9674 | 20 | 37.6 |
| Present_Tmin | 7588 | 23.1958 | 2.40088 | 11.3 | 29.9 |
| LDAPS_RHmin | 7648 | 56.7408 | 14.643 | 19.7947 | 98.5247 |
| LDAPS_RHmax | 7648 | 88.3715 | 7.1909 | 58.9363 | 100 |
| LDAPS_Tmax_lapse | 7648 | 29.6167 | 2.94203 | 17.625 | 38.5423 |
| LDAPS_Tmin_lapse | 7648 | 23.5122 | 2.34229 | 14.2726 | 29.6193 |
| LDAPS_WS | 7648 | 7.09536 | 2.17567 | 2.88258 | 21.8576 |
| LDAPS_LH | 7648 | 62.4588 | 33.6694 | -13.6032 | 213.414 |
| LDAPS_CC1 | 7648 | 0.368452 | 0.262239 | 0 | 0.967277 |
| LDAPS_CC2 | 7648 | 0.355763 | 0.257826 | 0 | 0.968353 |
| LDAPS_CC3 | 7648 | 0.318088 | 0.249988 | 0 | 0.983789 |
| LDAPS_CC4 | 7648 | 0.299043 | 0.254092 | 0 | 0.97471 |
| LDAPS_PPT1 | 7648 | 0.58874 | 1.92799 | 0 | 23.7015 |
| LDAPS_PPT2 | 7648 | 0.481598 | 1.74472 | 0 | 21.6217 |
| LDAPS_PPT3 | 7648 | 0.275122 | 1.14448 | 0 | 15.8412 |
| LDAPS_PPT4 | 7648 | 0.267333 | 1.19136 | 0 | 16.6555 |
| lat | 7648 | 37.5448 | 0.0503703 | 37.4562 | 37.645 |
| lon | 7648 | 126.991 | 0.0793172 | 126.826 | 127.135 |
| DEM | 7648 | 61.9144 | 54.3094 | 12.37 | 212.335 |
| Slope | 7648 | 1.25838 | 1.37073 | 0.0985 | 5.1782 |
| Solar radiation | 7648 | 5344.26 | 429.903 | 4329.52 | 5992.9 |
| Next_Tmin | 7648 | 22.9108 | 2.48048 | 11.3 | 29.8 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| Date | 1 | 2017-08-30 00:00:00 | 25 | 0.33 |
| Date | 2 | 2013-06-30 00:00:00 | 25 | 0.33 |
| Date | 3 | 2013-07-01 00:00:00 | 25 | 0.33 |
| Date | 4 | 2013-07-02 00:00:00 | 25 | 0.33 |
| Date | 5 | 2013-07-03 00:00:00 | 25 | 0.33 |
| station | 1 | 1 | 307 | 4.01 |
| station | 2 | 2 | 307 | 4.01 |
| station | 3 | 3 | 307 | 4.01 |
| station | 4 | 4 | 307 | 4.01 |
| station | 5 | 9 | 307 | 4.01 |

## Build

| field | value |
|---|---|
| uuid | 01a2727d-ba29-7fc5-b4e0-50f460dbc386 |
| checksum | v2:3ab5e66669d6b21e83e62a958ee7ab85df07f0a228ae6022fe92aba6b021d572 |
| built_at | 2026-12-14T02:59:36+00:00 |
| path | bias_correction_r_bias_correction_r_2/01a2727d-ba29-7fc5-b4e0-50f460dbc386 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
