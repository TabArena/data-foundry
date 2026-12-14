---
report_format: data-foundry-report-v2
unique_name: climate_model_weather_forecasting_1m
container_format: 2
checksum: v2:e0c05807955c13665bf31c9e1a598cb5af6e0e56e21856bb03ea56fc7ce00cef
build:
  uuid: 01a2727e-fbfb-7163-baff-33b7fecf01a6
  checksum: v2:e0c05807955c13665bf31c9e1a598cb5af6e0e56e21856bb03ea56fc7ce00cef
  built_at: '2026-12-14T03:04:09+00:00'
  path: climate_model_weather_forecasting_1m/01a2727e-fbfb-7163-baff-33b7fecf01a6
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
  n_rows: 16807722
  n_features: 99
  dtypes:
    category: 4
    datetime64[ns]: 1
    float32: 92
    float64: 2
    int64: 1
  n_test_dataset_rows: null
task:
  target: fact_temperature
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: fact_time
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 7
  time_horizon_unit: days
  time_gap: 3
  time_gap_unit: days
  reason: 'Each test window is one week (the horizon checked, CC 2026-11-11). TabReD
    tests one month (1-30 July 2023), which the curator judged long for weather, and
    states no refit cadence; post-processing models are re-estimated every day on
    the last 30-60 days (https://npg.copernicus.org/articles/27/23/2020/), so a weekly
    refit is conservative and a week still spans several weather situations. One day
    would test one weather situation per window and be shorter than a forecast''s
    lead of up to three days, and 14 days is the upper bound of the rule on weather
    windows. The windows, newest first (CC 2026-11-10 and 2026-11-11, the curator''s
    pick): 2023-07-24 to 07-30, the newest; 2023-05-01 to 05-07, in the warmest month
    (mean measured temperature 28.06 against 26.55 on its train side); and 2023-02-13
    to 02-19, in late winter, when the models'' upper-air temperature forecasts (`gfs_temperature_5000`,
    `gfs_temperature_7000`) differ most from training. TabReD''s year runs from 1
    July 2022 to 30 July 2023, so no other year can be tested, and the one-week windows
    that keep half the rows for training run from February to July 2023; the three
    are 11 and 12 weeks apart. The floor as amended on 2026-11-11 would also admit
    6-12 February (49.95% of the rows for training with the gap), the February week
    first proposed; 13-19 February is the curator''s pick. The gap of three days:
    a forecast is issued up to 74 hours before its measurement (`apply_time_rl`; median
    31.5 hours, 99.2% within 72 hours), so 19.7%, 21.8% and 21.3% of the windows''
    forecasts were issued before the window starts. Without the gap their train side
    would hold readings of their own station taken after the forecast was issued,
    and a station''s daily error carries over for days (the daily error minus the
    station''s mean correlates 0.34, 0.23 and 0.18 at lags of one, two and three days,
    0.14 at seven), so the model that corrects a forecast is trained only on what
    was measured by the time it was issued: train is every measurement taken at least
    three days before the window. The 144,106 rows of 21-23 July 2023, the newest
    window''s gap, lie in no split, so the frame leaves them out.'
  n_train:
    min: 8739284
    max: 16429730
  n_test:
    min: 270717
    max: 385508
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: null
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# climate_model_weather_forecasting_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `fact_temperature`, scored with `rmse` on temporal splits by `fact_time`. 16,807,722 rows and 99 features. Source: Kaggle (2024).

Built as `01a2727e-fbfb-7163-baff-33b7fecf01a6` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What temperature will a weather station measure at a given time, given the weather models' forecasts for that place and time?

**Use case.** For example, a weather service corrects the raw forecasts of global weather models at each station, to publish a more accurate local temperature forecast (Yandex station data, released with the TabReD benchmark).

**One row.** One forecast of the temperature at one of 1,948 weather stations, July 2022 to July 2023, as filtered and sub-sampled by TabReD; one measurement carries up to 16 forecasts issued at different times.

**Predicted.** The temperature measured at the station; the unit is not stated.

**Known at prediction time.** The station, its location and the time; the forecasts of two global weather models (CMC and GFS) for that place and time, with their lead times (temperature at several heights, wind, humidity, pressure, cloud, precipitation); and the station's climate averages of temperature and pressure.

**What the test data stands for.** Three one-week test windows of 2023, newest first: 24-30 July, 1-7 May (the warmest month) and 13-19 February (late winter), as for a model refit every week; training is every measurement taken at least three days before the window, since a forecast is issued up to three days ahead, of which a benchmark fits on a random million of the newest year (almost all of the history).

**Our changes to the source.** We test three one-week windows spread from February to July 2023 instead of TabReD's one month of July, which the curator judged long for weather, and leave the three days before each window out of training.

> **Use case fit: direct (the rows, features and split mirror the use case).** The features are forecasts and climate averages available before the measurement, and later weeks stand for the forecasts to come. The meaning of one time column of TabReD's release is unclear.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/climate_model_weather_forecasting.md`](../../../../curation/records/climate_model_weather_forecasting.md)
- The original source: <https://www.kaggle.com/datasets/pcovkrd84mejm/tabred-weather>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/climate_model_weather_forecasting/`. To get them:

```text
We get the TabRed data from Kaggle.

kaggle datasets download -d pcovkrd84mejm/tabred-weather -f weather.parquet && unzip weather.parquet.zip && rm weather.parquet.zip && mkdir -p local-data-warehouse/climate_model_weather_forecasting && mv weather.parquet local-data-warehouse/climate_model_weather_forecasting/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/climate_model_weather_forecasting_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/climate_model_weather_forecasting_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/datasets/pcovkrd84mejm/tabred-weather |
| year | 2024 |
| domain | environmental science & climate |
| license | CC-BY-NC-SA-4.0 |
| data_tags | Non-IID, Temporal |
| reference | rubachev2025tabred |
| rows x columns | 16,807,722 x 100 |
| task.target | fact_temperature |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | fact_time |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSE |
| reference | Rubachev et al. 2025, TabReD (ICLR), https://arxiv.org/abs/2406.19380; Shifts weather (Malinin et al. 2021) also uses RMSE |
| definition | Root mean squared error of fact_temperature. |

<details>
<summary>Feature types: 4 categorical, 0 string, 1 datetime</summary>

- categorical (4): `fact_station_id`, `cmc_available`, `gfs_available`, `gfs_soil_temperature_available`
- string (0): none
- datetime (1): `fact_time`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@inproceedings{rubachev2025tabred,
  title={TabReD: Analyzing Pitfalls and Filling the Gaps in Tabular Deep Learning Benchmarks},
  author={Rubachev, Ivan and Kartashev, Nikolay and Gorishniy, Yury and Babenko, Artem},
  booktitle={The Thirteenth International Conference on Learning Representations},
  year={2025},
}
```

</details>

## Sample rows

The first 5 of 16,807,722 rows of the final frame (the oldest rows: the frame is sorted by `fact_time`); 12 of 100 columns, the target first. Cells are cut at 40 characters.

| fact_temperature | apply_time_rl | climate_pressure | climate_temperature | cmc_0_0_0_1000 | cmc_0_0_0_2 | cmc_0_0_0_2_grad | cmc_0_0_0_2_interpolated | cmc_0_0_0_2_next | cmc_0_0_0_500 | cmc_0_0_0_700 | cmc_0_0_0_850 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 | 1656607817 | 752.855 | 27.1329 | 300.734 | 300.698 | -1.94925 | 300.698 | 298.749 | 267.242 | 283.367 | 293.744 |
| 27 | 1656452423 | 745.481 | 24.6336 | 298.216 | 298.253 | 3.25214 | 298.253 | 301.505 | 269.806 | 283.787 | 291.995 |
| 29 | 1656471021 | 754.567 | 26.8843 | 301.041 | 301.103 | 1.35217 | 301.103 | 302.455 | 269.256 | 283.787 | 291.145 |
| 27 | 1656594029 | 753.846 | 24.5636 | 298.109 | 298.948 | 3.05075 | 298.948 | 301.999 | 268.417 | 282.842 | 291.744 |
| 28 | 1656517219 | 750.428 | 28.0343 | 299.738 | 299.644 | 1.80658 | 299.644 | 301.451 | 271.562 | 285.128 | 293.378 |

## Curation notes

We start with data from TabRed, which already comes preprocessed.

- The data comes from TabReD (https://arxiv.org/abs/2406.19380), which calls it similar to the Shifts weather data (Malinin et al. 2021, https://arxiv.org/abs/2107.07455) but larger and with a time-based split; the Shifts appendix describes the features.
- Note: Neither paper explains `apply_time_rl`, which Shifts does not have. It holds epoch seconds between 3 minutes and 3.1 days before `fact_time` in every row; we keep it as a number.
- Note: TabReD states no unit for the target ("the true temperature"). Its values, mostly whole numbers with median 27, fit degrees Celsius, the unit of Shifts.
- We drop duplicated columns `cmc_0_1_66_0` , `cmc_0_1_67_0`, `cmc_0_1_68_0`, and `cmc_0_1_11_0`, which is like them 0.0 or missing in every row.
- We set -9999 to missing in `gfs_soil_temperature` (31% of rows), `cmc_0_0_0_2_grad` (1.9%) and `gfs_temperature_sea_grad` (0.3%): it is a fill value, as the other values of these columns lie between about -21 and 52, and every row with -9999 in `gfs_temperature_sea_grad` also has it in `gfs_soil_temperature`.
- Repeated measurements: a row is one forecast, and 95.7% of the rows share their station and measurement time with another row (5,141,583 measurements behind 16,951,828 rows, up to 16 forecasts each, one target value in all but 63 of the 4,412,203 repeated groups). The windows cut on the measurement time, so no measurement spans a train side and a window; the scored windows hold 98,285, 94,935 and 90,882 measurements. A benchmark cuts its inner validation folds by the time column, which keeps a measurement together.
- The row budget: Each test window keeps at most 500k of its rows (v2 split protocol; all of them here, 271k to 386k), and each train side holds every row up to three days before its window, so the container holds every row a split uses (the three days before the newest window lie in no split). The container records the 1M train budget, and a benchmark sub-samples each train side to 1M rows before a fit (`subsample_train`; by default a random 1M of the newest year before the window). The data start in July 2022, so the newest year leaves out only part of July 2022 and the default is close to the random sub-sampling of TabReD, which keeps data from all periods of the history.

## Splits

Expanding-window temporal splits: 3 test window(s) of 7 days, starting at 2023-07-24, 2023-05-01, 2023-02-13, newest first; train is all earlier data up to a gap of 3 days. The test windows by `fact_time`, as listed: 2023-07-24 to 2023-07-30 (377,992 test, 16,429,730 train rows); 2023-05-01 to 2023-05-07 (385,508 test, 11,733,079 train rows); 2023-02-13 to 2023-02-19 (270,717 test, 8,739,284 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

Each test window is one week (the horizon checked, CC 2026-11-11). TabReD tests one month (1-30 July 2023), which the curator judged long for weather, and states no refit cadence; post-processing models are re-estimated every day on the last 30-60 days (https://npg.copernicus.org/articles/27/23/2020/), so a weekly refit is conservative and a week still spans several weather situations. One day would test one weather situation per window and be shorter than a forecast's lead of up to three days, and 14 days is the upper bound of the rule on weather windows. The windows, newest first (CC 2026-11-10 and 2026-11-11, the curator's pick): 2023-07-24 to 07-30, the newest; 2023-05-01 to 05-07, in the warmest month (mean measured temperature 28.06 against 26.55 on its train side); and 2023-02-13 to 02-19, in late winter, when the models' upper-air temperature forecasts (`gfs_temperature_5000`, `gfs_temperature_7000`) differ most from training. TabReD's year runs from 1 July 2022 to 30 July 2023, so no other year can be tested, and the one-week windows that keep half the rows for training run from February to July 2023; the three are 11 and 12 weeks apart. The floor as amended on 2026-11-11 would also admit 6-12 February (49.95% of the rows for training with the gap), the February week first proposed; 13-19 February is the curator's pick. The gap of three days: a forecast is issued up to 74 hours before its measurement (`apply_time_rl`; median 31.5 hours, 99.2% within 72 hours), so 19.7%, 21.8% and 21.3% of the windows' forecasts were issued before the window starts. Without the gap their train side would hold readings of their own station taken after the forecast was issued, and a station's daily error carries over for days (the daily error minus the station's mean correlates 0.34, 0.23 and 0.18 at lags of one, two and three days, 0.14 at seven), so the model that corrects a forecast is trained only on what was measured by the time it was issued: train is every measurement taken at least three days before the window. The 144,106 rows of 21-23 July 2023, the newest window's gap, lie in no split, so the frame leaves them out.

3 repeat(s) x 1 fold(s) with seed 4267; train 8,739,284 to 16,429,730 rows, test 270,717 to 385,508 rows. Prediction horizon: 7 days. Gap between train and test: 3 days. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 16429730 | 377992 | 2022-07-01 00:00:00 | 2023-07-20 23:57:00 | 2023-07-24 00:00:00 | 2023-07-30 20:56:00 |
| 1 | 0 | 11733079 | 385508 | 2022-07-01 00:00:00 | 2023-04-27 23:59:00 | 2023-05-01 00:00:00 | 2023-05-07 23:59:00 |
| 2 | 0 | 8739284 | 270717 | 2022-07-01 00:00:00 | 2023-02-09 23:57:00 | 2023-02-13 00:00:00 | 2023-02-19 23:59:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows climate_model_weather_forecasting_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jul 2023 | 377992 | 0.978 | mean 27.26, median 27.5, p10 22, p90 32 | mean 26.86, median 27, p10 22, p90 32 | 8.282 | apply_time_rl (8.28), gfs_temperature_7000 (1.75), gfs_temperature_15000 (0.74) | 1: gfs_clouds_sea | 0 |
| 1 | May 2023 | 385508 | 0.698 | mean 28.05, median 28, p10 23, p90 33 | mean 26.53, median 27, p10 22, p90 31 | 8.283 | apply_time_rl (8.28), cmc_0_3_5_500 (0.73), gfs_temperature_7000 (0.69) | 1: gfs_clouds_sea | 0.001 |
| 2 | Feb 2023 | 270717 | 0.52 | mean 26.17, median 26, p10 21, p90 31 | mean 26.31, median 26, p10 22, p90 31 | 8.281 | apply_time_rl (8.28), gfs_temperature_5000 (2.63), gfs_temperature_7000 (2.62) | 1: gfs_clouds_sea | 0 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 1,680,772,200 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `cmc_available` (r0f0 2.02% of the train rows other than 1, 0.00% of the test rows); `gfs_available` (r0f0 0.31% of the train rows other than 1, 0.00% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (100 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cmc_available | category | 0 | 0 | 2 | 1, 0 |
| fact_station_id | category | 0 | 0 | 1948 | 37296, 35704, 26778, 34398, 23187, 35406, 23179, 33516, 36164, 35270 |
| gfs_available | category | 0 | 0 | 2 | 1, 0 |
| gfs_soil_temperature_available | category | 0 | 0 | 2 | 1, 0 |
| fact_time | datetime64\[ns\] | 0 | 0 | 233298 | 2023-05-21 12:00:00, 2023-06-19 12:00:00, 2023-07-10 12:00:00, 2023-05-23 12:00… |
| gfs_soil_temperature | float32 | 5.26866e+06 | 31.35 | 204737 | 25.65, 25.15, 26.15, 24.65, 26.65, 24.15, 27.15, 25.75, 25.55, 25.25 |
| cmc_0_0_0_1000 | float32 | 329334 | 1.96 | 720752 | 298.621, 300.8371, 300.0524, 299.6277, 299.9902, 300.0324, 300.0621, 300.6761, … |
| cmc_0_0_0_2 | float32 | 329334 | 1.96 | 769881 | 300.4527, 300.6435, 301.758, 301.649, 298.0192, 298.8351, 300.6523, 300.4654, 3… |
| cmc_0_0_0_2_grad | float32 | 329334 | 1.96 | 583581 | -0.153, -0.1542, -0.2477, 0.0731, -0.2238, -0.156, -0.2529, -0.1273, -0.2654, -… |
| cmc_0_0_0_2_interpolated | float32 | 329334 | 1.96 | 799909 | 300.0435, 298.9578, 301.2994, 300.6435, 301.7527, 298.0192, 300.5721, 299.7484,… |
| cmc_0_0_0_2_next | float32 | 329334 | 1.96 | 759285 | 298.8871, 300.6693, 300.1435, 299.508, 301.4811, 299.6778, 299.7326, 300.95, 30… |
| cmc_0_0_0_500 | float32 | 329334 | 1.96 | 419453 | 268.6537, 267.9334, 268.3918, 268.1185, 268.3546, 268.3434, 268.3262, 267.8527,… |
| cmc_0_0_0_700 | float32 | 329334 | 1.96 | 389153 | 283.2495, 282.8483, 283.3267, 283.2591, 283.5115, 283.5092, 283.4091, 283.8434,… |
| cmc_0_0_0_850 | float32 | 329334 | 1.96 | 589457 | 291.9594, 291.0206, 291.577, 291.0776, 292.077, 291.202, 291.3642, 291.3171, 29… |
| cmc_0_0_0_925 | float32 | 329334 | 1.96 | 674462 | 295.0855, 294.758, 295.3035, 295.3204, 295.7226, 295.5657, 295.3614, 294.7432, … |
| cmc_0_0_6_2 | float32 | 329334 | 1.96 | 607262 | 297.0221, 296.8905, 296.1066, 296.5833, 296.8333, 297.1066, 297.5833, 296.3905,… |
| cmc_0_0_7_1000 | float32 | 329334 | 1.96 | 241 | 3.625, 3.5, 3.875, 4.125, 3.375, 4.0, 3.75, 3.25, 4.25, 3.125 |
| cmc_0_0_7_2 | float32 | 329334 | 1.96 | 1048 | 0.25, 0.5, 3.5, 3.25, 0.75, 3.0, 0.375, 3.75, 1.0, 2.5 |
| cmc_0_0_7_500 | float32 | 329334 | 1.96 | 2.14861e+06 | 30.0, 4.25, 3.75, 4.125, 4.5, 3.875, 4.0, 3.25, 3.375, 3.5 |
| cmc_0_0_7_700 | float32 | 329334 | 1.96 | 241 | 30.0, 3.75, 3.625, 3.875, 4.125, 3.5, 4.25, 4.0, 4.5, 3.375 |
| cmc_0_0_7_850 | float32 | 329334 | 1.96 | 241 | 0.0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1.0, 1.125 |
| cmc_0_0_7_925 | float32 | 329334 | 1.96 | 241 | 0.0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 1.25, 0.875, 1.625 |
| cmc_0_1_0_0 | float32 | 329334 | 1.96 | 87536 | 0.0192, 0.0183, 0.0186, 0.0197, 0.0187, 0.0181, 0.0194, 0.0189, 0.02, 0.0198 |
| cmc_0_1_65_0 | float32 | 329334 | 1.96 | 1.59188e+06 | 0.0, 0.0, 0.0, 0.0001, 0.0002, 0.0003, 0.0002, 0.0001, 0.0003, 0.0003 |
| cmc_0_1_7_0 | float32 | 329334 | 1.96 | 1824 | 0.0, 0.0, 0.0, 0.0, 0.0001, 0.0, 0.0001, 0.0001, 0.0001, 0.0001 |
| cmc_0_2_2_10 | float32 | 329334 | 1.96 | 3.79382e+06 | -0.8, -0.94, 0.45, 0.34, -0.77, -0.06, -0.35, -0.49, -0.22, 0.95 |
| cmc_0_2_2_1000 | float32 | 329334 | 1.96 | 4.06136e+06 | 0.8451, -0.9565, -1.5859, 0.2056, -0.387, 0.1566, -0.1073, -0.2207, -0.7122, 0.… |
| cmc_0_2_2_500 | float32 | 329334 | 1.96 | 4.97014e+06 | -2.882, -4.5855, -2.4771, -4.76, -4.5416, -5.4111, -2.3533, 1.4324, -3.1162, -1… |
| cmc_0_2_2_700 | float32 | 329334 | 1.96 | 4.89793e+06 | -2.3713, -0.8052, -2.2805, -4.8276, -0.15, -1.2152, -2.847, -2.8352, -8.3896, 0… |
| cmc_0_2_2_850 | float32 | 329334 | 1.96 | 4.45815e+06 | -2.9809, -3.6813, -0.6234, 0.8123, -4.0829, -3.5999, -4.1127, -0.6437, -2.0079,… |
| cmc_0_2_2_925 | float32 | 329334 | 1.96 | 4.29763e+06 | -0.1809, -0.0242, 0.5727, -2.3551, -3.3596, -0.0422, -2.1675, -1.5791, -2.5804,… |
| cmc_0_2_3_10 | float32 | 329334 | 1.96 | 3.56204e+06 | -0.55, -0.17, -0.43, -0.3, -0.09, 0.02, -0.19, -0.62, -0.7, -0.22 |
| cmc_0_2_3_1000 | float32 | 329334 | 1.96 | 3.77237e+06 | -0.507, 0.3378, -0.3128, -0.9128, -0.6736, 0.093, 0.568, -0.1437, -0.107, -0.28… |
| cmc_0_2_3_500 | float32 | 329334 | 1.96 | 3.29736e+06 | -0.3754, 1.3024, -1.5653, 1.0439, 0.6259, 0.789, 1.9523, -2.2191, 0.6966, -0.82… |
| cmc_0_2_3_700 | float32 | 329334 | 1.96 | 3.36645e+06 | -0.7756, -0.1368, 0.4429, -0.3606, 1.0673, 0.7261, -1.6524, 0.2269, -0.4666, 2.… |
| cmc_0_2_3_850 | float32 | 329334 | 1.96 | 3.41445e+06 | 0.2058, 0.6111, 0.7032, -0.5758, 0.6779, -0.3554, 1.8025, 0.929, 0.2642, -0.6322 |
| cmc_0_2_3_925 | float32 | 329334 | 1.96 | 3.51708e+06 | 0.1297, -0.8388, -0.5693, 1.1129, -0.5325, -1.6426, 0.9675, -1.106, 1.2346, -0.… |
| cmc_0_3_0_0 | float32 | 329334 | 1.96 | 1.40976e+06 | 100692.7812, 100996.3281, 100836.4062, 100830.9219, 100757.3438, 100736.1562, 1… |
| cmc_0_3_0_0_next | float32 | 329334 | 1.96 | 1.41024e+06 | 100743.8594, 100834.9062, 100903.6406, 100892.7812, 100925.6094, 100876.2656, 1… |
| cmc_0_3_1_0 | float32 | 329334 | 1.96 | 358264 | 101032.5625, 101014.6797, 101062.6016, 101077.9297, 100997.9297, 100996.1406, 1… |
| cmc_0_3_5_1000 | float32 | 329334 | 1.96 | 3.20368e+06 | 90.8547, 74.3785, 98.9659, 91.0699, 79.5692, 121.0025, 72.2713, 101.2139, 102.5… |
| cmc_0_3_5_500 | float32 | 329334 | 1.96 | 361790 | 5879.1021, 5875.0752, 5871.6162, 5876.978, 5871.377, 5873.6992, 5869.1973, 5879… |
| cmc_0_3_5_700 | float32 | 329334 | 1.96 | 587611 | 3151.1997, 3149.4048, 3150.4221, 3152.4314, 3154.8601, 3156.9895, 3149.3647, 31… |
| cmc_0_3_5_850 | float32 | 329334 | 1.96 | 1.07356e+06 | 1512.4912, 1493.48, 1508.3508, 1510.5466, 1503.6936, 1501.8689, 1510.6018, 1515… |
| cmc_0_3_5_925 | float32 | 329334 | 1.96 | 2.00955e+06 | 778.0892, 776.3872, 772.538, 785.5717, 774.5488, 772.7806, 783.8329, 767.2145, … |
| cmc_0_6_1_0 | float32 | 329334 | 1.96 | 17 | 0.0, 92.0, 8.0, 12.0, 20.0, 24.0, 88.0, 32.0, 36.0, 80.0 |
| cmc_precipitations | float32 | 329334 | 1.96 | 1.22654e+06 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0001, 0.0 |
| cmc_timedelta_s | float32 | 329334 | 1.96 | 12 | 0.0, 7200.0, 3600.0, 10800.0, 21600.0, 18000.0, 14400.0, 32400.0, 28800.0, 2520… |
| gfs_2m_dewpoint | float32 | 52571 | 0.31 | 717972 | 22.65, 23.15, 22.85, 22.75, 22.15, 23.25, 23.35, 22.35, 23.65, 22.25 |
| gfs_a_vorticity | float32 | 52571 | 0.31 | 3.05868e+06 | 0.0001, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0001 |
| gfs_cloudness | float32 | 52571 | 0.31 | 5603 | 0.0, 1.0, 0.05, 0.017, 1.05, 0.033, 0.008, 0.001, 3.0, 0.002 |
| gfs_clouds_sea | float32 | 52571 | 0.31 | 6215 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| gfs_humidity | float32 | 52571 | 0.31 | 965 | 76.7, 76.4, 76.6, 76.3, 77.5, 75.8, 76.2, 77.8, 76.8, 75.7 |
| gfs_precipitable_water | float32 | 52571 | 0.31 | 8.07913e+06 | 53.7922, 57.0949, 56.3919, 55.5203, 39.7738, 59.0954, 57.0277, 60.1303, 53.7802… |
| gfs_precipitations | float32 | 52571 | 0.31 | 6407 | 0.0, 0.0208, 0.0417, 0.0625, 0.0833, 0.1042, 0.125, 0.1458, 0.1667, 0.1875 |
| gfs_pressure | float32 | 52571 | 0.31 | 1.63788e+06 | 756.0414, 756.313, 756.1236, 755.7023, 756.5904, 756.4363, 755.9577, 756.9868, … |
| gfs_r_velocity | float32 | 52571 | 0.31 | 2.66183e+06 | 0.0011, 0.0103, 0.0021, -0.0037, -0.0056, -0.0092, -0.0024, -0.0098, -0.0053, -… |
| gfs_temperature_10000 | float32 | 52571 | 0.31 | 1.04326e+06 | -77.9239, -78.48, -79.1775, -76.9939, -76.61, -77.7402, -76.9058, -79.2089, -80… |
| gfs_temperature_15000 | float32 | 52571 | 0.31 | 640620 | -68.09, -67.76, -68.15, -67.96, -67.62, -68.06, -67.81, -68.04, -67.94, -67.55 |
| gfs_temperature_20000 | float32 | 52571 | 0.31 | 631730 | -53.23, -53.24, -53.2, -53.03, -53.56, -53.49, -52.88, -53.14, -53.18, -53.02 |

(40 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | -0.286 | -1.195 | 15.245 | 0.022 | log1p | 1.44279e+07 | 8.2928e+19 | exponential |

### Numeric features

<details>
<summary>Show the table (95 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| apply_time_rl | 1.68077e+06 | 1.67482e+09 | 9.90483e+06 | 1.65638e+09 | 1.69074e+09 |
| climate_pressure | 1.68077e+06 | 743.716 | 25.8055 | 555.164 | 775.172 |
| climate_temperature | 1.68077e+06 | 25.8476 | 3.41156 | 8.29143 | 42.9964 |
| cmc_0_0_0_1000 | 1.64792e+06 | 299.598 | 3.46153 | 273.18 | 316.729 |
| cmc_0_0_0_2 | 1.64792e+06 | 299.262 | 3.86647 | 271.488 | 315.963 |
| cmc_0_0_0_2_grad | 1.64792e+06 | 0.10063 | 2.47271 | -20.7093 | 21.0255 |
| cmc_0_0_0_2_interpolated | 1.64792e+06 | 299.301 | 3.77198 | 271.98 | 315.963 |
| cmc_0_0_0_2_next | 1.64792e+06 | 299.362 | 3.80267 | 271.615 | 316.569 |
| cmc_0_0_0_500 | 1.64792e+06 | 267.877 | 1.80161 | 247.798 | 276.752 |
| cmc_0_0_0_700 | 1.64792e+06 | 283.007 | 1.70349 | 264.8 | 291.281 |
| cmc_0_0_0_850 | 1.64792e+06 | 291.097 | 2.63409 | 269.286 | 305.68 |
| cmc_0_0_0_925 | 1.64792e+06 | 295.111 | 3.13495 | 272.146 | 311.042 |
| cmc_0_0_6_2 | 1.64792e+06 | 294.335 | 3.93311 | 263.481 | 302.181 |
| cmc_0_0_7_1000 | 1.64792e+06 | 5.38197 | 4.27057 | 0 | 30 |
| cmc_0_0_7_2 | 1.64792e+06 | 4.75121 | 4.15905 | 0 | 31.125 |
| cmc_0_0_7_500 | 1.64792e+06 | 13.1481 | 9.55509 | 0 | 30.0002 |
| cmc_0_0_7_700 | 1.64792e+06 | 9.95507 | 8.4918 | 0 | 30 |
| cmc_0_0_7_850 | 1.64792e+06 | 4.64634 | 5.23594 | 0 | 30 |
| cmc_0_0_7_925 | 1.64792e+06 | 3.93352 | 4.53648 | 0 | 30 |
| cmc_0_1_0_0 | 1.64792e+06 | 0.0186997 | 0.00414536 | 0.0018 | 0.0433 |
| cmc_0_1_65_0 | 1.64792e+06 | 9.32482 | 19.3578 | 0 | 760.024 |
| cmc_0_1_7_0 | 1.64792e+06 | 6.00437e-05 | 0.000324349 | 0 | 0.0242625 |
| cmc_0_2_2_10 | 1.64792e+06 | -0.831678 | 3.03238 | -22.7122 | 21.7418 |
| cmc_0_2_2_1000 | 1.64792e+06 | -1.03179 | 3.56677 | -22.7808 | 22.0562 |
| cmc_0_2_2_500 | 1.64792e+06 | -0.0860536 | 7.5456 | -33.3385 | 60.5284 |
| cmc_0_2_2_700 | 1.64792e+06 | -0.758386 | 6.6086 | -36.7713 | 36.016 |
| cmc_0_2_2_850 | 1.64792e+06 | -1.11289 | 5.84331 | -39.0012 | 36.3052 |
| cmc_0_2_2_925 | 1.64792e+06 | -1.34723 | 5.34264 | -34.9614 | 31.3557 |
| cmc_0_2_3_10 | 1.64792e+06 | 0.185971 | 2.40446 | -21.5339 | 31.9503 |
| cmc_0_2_3_1000 | 1.64792e+06 | 0.215356 | 2.8675 | -23.091 | 31.918 |
| cmc_0_2_3_500 | 1.64792e+06 | -0.061474 | 3.91924 | -38.0903 | 51.4216 |
| cmc_0_2_3_700 | 1.64792e+06 | -0.193778 | 3.64773 | -30.8119 | 45.1803 |
| cmc_0_2_3_850 | 1.64792e+06 | 0.0264825 | 3.79469 | -35.3855 | 50.0859 |
| cmc_0_2_3_925 | 1.64792e+06 | 0.287175 | 3.9105 | -34.0205 | 45.2402 |
| cmc_0_3_0_0 | 1.64792e+06 | 99230.7 | 3288.75 | 74272.6 | 103467 |
| cmc_0_3_0_0_next | 1.64792e+06 | 99222.8 | 3291.58 | 74245.2 | 103481 |
| cmc_0_3_1_0 | 1.64792e+06 | 101098 | 408.505 | 97273.2 | 103621 |
| cmc_0_3_5_1000 | 1.64792e+06 | 95.4566 | 35.6072 | -247.716 | 301.724 |
| cmc_0_3_5_500 | 1.64792e+06 | 5871.51 | 25.0038 | 5454.48 | 5982.5 |
| cmc_0_3_5_700 | 1.64792e+06 | 3151.46 | 23.1027 | 2871.68 | 3274.86 |
| cmc_0_3_5_850 | 1.64792e+06 | 1511.25 | 26.6368 | 1191.38 | 1645.75 |
| cmc_0_3_5_925 | 1.64792e+06 | 780.197 | 30.7309 | 447.069 | 952.888 |
| cmc_0_6_1_0 | 1.64792e+06 | 35.683 | 34.1484 | 0 | 100 |
| cmc_horizon_h | 1.64792e+06 | 43.9764 | 21.1646 | 3 | 120 |
| cmc_precipitations | 1.64792e+06 | 0.215511 | 0.907063 | -3.56038e-05 | 46.1214 |
| cmc_timedelta_s | 1.64792e+06 | 2718.09 | 3836.01 | 0 | 39600 |
| fact_latitude | 1.68077e+06 | 6.04106 | 13.4338 | -27.6183 | 32.3669 |
| fact_longitude | 1.68077e+06 | 24.2598 | 91.8837 | -179.877 | 179.341 |
| fact_temperature | 1.68077e+06 | 26.8787 | 3.90443 | 0 | 59 |
| gfs_2m_dewpoint | 1.67553e+06 | 20.0472 | 4.37498 | -15.919 | 28.65 |
| gfs_a_vorticity | 1.67553e+06 | 1.83225e-05 | 9.62245e-05 | -0.00150154 | 0.00242179 |
| gfs_cloudness | 1.67553e+06 | 0.964884 | 0.728283 | 0 | 3 |
| gfs_clouds_sea | 1.67553e+06 | 4.72289e-08 | 1.51781e-06 | 0 | 0.000269344 |
| gfs_horizon_h | 1.67553e+06 | 41.4473 | 20.9242 | 3 | 90 |
| gfs_humidity | 1.67553e+06 | 72.4966 | 17.7526 | 3.8 | 100 |
| gfs_precipitable_water | 1.67553e+06 | 44.0914 | 13.1817 | 2.74671 | 81.6234 |
| gfs_precipitations | 1.67553e+06 | 0.225801 | 0.673709 | -0.354167 | 61.1875 |
| gfs_pressure | 1.67553e+06 | 743.793 | 25.3565 | 578.528 | 777.583 |
| gfs_r_velocity | 1.67553e+06 | -0.0122577 | 0.202078 | -9.03956 | 3.52772 |
| gfs_soil_temperature | 1.1545e+06 | 26.0803 | 3.99957 | 7.45001 | 51.9425 |

(35 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (16 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| cmc_available | 1 | 1 | 1647915 | 98.05 |
| cmc_available | 2 | 0 | 32857 | 1.95 |
| fact_station_id | 1 | 37296 | 3011 | 0.18 |
| fact_station_id | 2 | 35704 | 2999 | 0.18 |
| fact_station_id | 3 | 26778 | 2992 | 0.18 |
| fact_station_id | 4 | 34398 | 2965 | 0.18 |
| fact_station_id | 5 | 23187 | 2957 | 0.18 |
| fact_time | 1 | 2023-05-21 12:00:00 | 527 | 0.03 |
| fact_time | 2 | 2023-06-19 12:00:00 | 520 | 0.03 |
| fact_time | 3 | 2023-07-10 12:00:00 | 514 | 0.03 |
| fact_time | 4 | 2023-05-23 12:00:00 | 505 | 0.03 |
| fact_time | 5 | 2023-06-17 12:00:00 | 499 | 0.03 |
| gfs_available | 1 | 1 | 1675534 | 99.69 |
| gfs_available | 2 | 0 | 5238 | 0.31 |
| gfs_soil_temperature_available | 1 | 1 | 1154502 | 68.69 |
| gfs_soil_temperature_available | 2 | 0 | 526270 | 31.31 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727e-fbfb-7163-baff-33b7fecf01a6 |
| checksum | v2:e0c05807955c13665bf31c9e1a598cb5af6e0e56e21856bb03ea56fc7ce00cef |
| built_at | 2026-12-14T03:04:09+00:00 |
| path | climate_model_weather_forecasting_1m/01a2727e-fbfb-7163-baff-33b7fecf01a6 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
