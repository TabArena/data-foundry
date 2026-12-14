---
report_format: data-foundry-report-v2
unique_name: slf_avalanche_danger_level
container_format: 2
checksum: v2:268a7e1ab571d235b7e74177101cc71dc68ddbfb95fb8b648ad9c72f786d7059
build: null
build_stale: false
raw_files:
  data_rf1_forecast.csv: 9adbb58d1a4722189476ff4f458f0d99c7e8e5c37b912d6cf93b11e47a15f7e5
data:
  n_rows: 292837
  n_features: 69
  dtypes:
    category: 6
    datetime64[ns]: 1
    float64: 63
  n_test_dataset_rows: null
task:
  target: dangerLevel
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: dangerLevel
  time_on: datum
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 12
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'One winter per window (1 September to 31 August), each trained on every
    earlier winter. A model is refit

    between winters, when no bulletin is issued, and used for the next winter''s daily
    levels; the source tested on

    its two newest winters (2018/19 and 2019/20) after training on 21, and tuned on
    blocks of consecutive winters

    (Sec. 3.4, 4.1). Nine windows is the target an IID split of 292,837 rows would
    get; the oldest window, 2011/12,

    trains on 52.3% of the rows, and one more (2010/11) would train on 47.6%. No gap:
    the label is published with

    the day it describes, and the summer between winters holds no rows. Each test
    row is predicted from the

    training rows and its own features only: the date''s station make-up is counted
    from the other test rows of

    the date and is out of the protocol (+0.053 macro-F1 when read). A window is a
    12-month season from 1

    September whose rows span 136 to 186 days (October/November to April/May); the
    check''s

    `meta_time_horizon_mismatch` warning (first window 176 days) follows from this.'
  n_train:
    min: 153090
    max: 275390
  n_test:
    min: 12902
    max: 17447
bundle_checks:
  ok: true
  errors: []
  warnings:
  - meta_time_horizon_mismatch
  infos:
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# slf_avalanche_danger_level

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `dangerLevel`, scored with `log_loss` on temporal splits by `datum`. 292,837 rows and 69 features. Source: Other (2022).

Not built yet. The current definition gives checksum `v2:268a7e1ab571d235b7e74177101cc71dc68ddbfb95fb8b648ad9c72f786d7059`.

## In brief

**Question.** Which dry-snow avalanche danger level (1 Low to 4 High) does the Swiss bulletin give at an automatic weather station's location, given yesterday's level there and the station's weather and simulated snowpack up to the bulletin's issue?

**Use case.** An avalanche forecaster at SLF, issuing the bulletin at 17:00, checks the danger level of each warning region against a model's probabilities of each level at each station, from yesterday's published level there, the weather measured over the past 24 hours and the snowpack simulated from it; the source ran such a nowcast, without yesterday's level, in real time in winter 2020/21.

**One row.** One station and one day of a winter, 1997/98 to 2019/20, at one of 130 IMIS stations in the Swiss Alps.

**Predicted.** The dry-snow danger level the published bulletin gave for the station's region and elevation.

**Known at prediction time.** The station, its elevation and the date; the level the previous day's bulletin gave at the station; the weather measured at the station over the 24 hours that end at 18:00 on the day of issue and the snowpack the SNOWPACK model simulates from it at noon that day (new snow, drift, weak layers), all known at the 17:00 issue but the last hour of the weather.

**What the test data stands for.** Each of the nine newest winters is tested on a model trained on all earlier winters, so the test data stands for the next winter of the same station network.

**Our changes to the source.** Weather and snowpack come from the station's row of the day before, so they exist at the 17:00 issue, not the 24 hours after it as in the source's file; yesterday's published level is added as a feature; log loss replaces the source's macro-F1; rows the source dropped for missing values are kept; each winter is tested on its own; level 5 is merged into 4 as the source did.

> **Use case fit: approximate (a stand-in with a known gap).** The label is the forecasters' published level, the decision itself. The inputs are yesterday's level, the past 24 hours' measurements and the simulated snowpack, as the forecaster holds them at the issue; the forecaster also holds weather forecasts for the coming day, which the task does not give.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/slf_avalanche_danger_level.md`](../../../../curation/records/slf_avalanche_danger_level.md)
- The original source: <https://doi.org/10.16904/envidat.330>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/slf_avalanche_danger_level/`. To get them:

```text
# EnviDat record 10.16904/envidat.330 (API: https://www.envidat.ch/api/action/package_show?id=weather-snowpack-danger_ratings-data)
mkdir -p local-data-warehouse/slf_avalanche_danger_level && cd local-data-warehouse/slf_avalanche_danger_level
wget -O data_rf1_forecast.csv https://www.envidat.ch/dataset/54d7dc19-e70c-4998-bfb6-caffe41c83e6/resource/11c8a22e-3e76-4f1f-8880-17ebf6525e9a/download/data_rf1_forecast.csv
wget -O data_rf2_tidy.csv https://www.envidat.ch/dataset/54d7dc19-e70c-4998-bfb6-caffe41c83e6/resource/7f6d8de7-194c-4ae6-9e0d-473a45342918/download/data_rf2_tidy.csv
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `data_rf1_forecast.csv` | Other publication | 185,690,485 |  | `9adbb58d1a472218` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.16904/envidat.330 |
| year | 2022 |
| domain | environmental science & climate |
| license | WSL Data Policy |
| data_tags | Non-IID, Temporal, Spatial |
| reference | perezguillen2022envidat |
| rows x columns | 292,837 x 70 |
| task.target | dangerLevel |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | dangerLevel |
| task.time_on | datum |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The source tuned and selected its random forests by cross-validation maximizing the macro-F1 score (Sec. 4.1) and reports it on the test winters (Sec. 5.1); that is the source's criterion and is not taken. Macro-F1 scores hard levels, and the source fixes no threshold or cost for turning the model's probabilities into a level; the forecaster sees the model's level and its expected danger value, computed from the class probabilities (Pérez-Guillén et al. 2025, NHESS 25:1331, Sect. 7.3), and sets the bulletin's level, so the probabilities are the model's output and log loss scores them. On these data macro-F1 also turns mostly on where a model puts the threshold of the rare 4-High class (2.1% of the rows, a quarter of the score), and 15.8% of the 4-High rows are low-snow rows the source filtered out. These grounds do not depend on the naive-forecast test, which is reported under both metrics. Log loss ignores the order of the levels; the ranked probability score ranks the model with yesterday's level, calibrated persistence and the model without the level the same way (0.0452 < 0.0515 < 0.0718, rows with a previous level). |

<details>
<summary>Feature types: 4 categorical, 2 ordinal, 0 string, 1 datetime</summary>

- categorical (4): `station_code`, `pwl_100`, `pwl_100_15`, `base_pwl`
- ordinal (2): `dangerLevel (1 Low < 2 Moderate < 3 Considerable < 4 High)`, `previous_level (1 Low < 2 Moderate < 3 Considerable < 4 High)`
- string (0): none
- datetime (1): `datum (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{perezguillen2022envidat,
  author = {P{\'e}rez-Guill{\'e}n, Cristina and Techel, Frank and Hendrick, Martin and Volpi, Michele
            and van Herwijnen, Alec and Olevski, Tasko and Obozinski, Guillaume and P{\'e}rez-Cruz,
            Fernando and Schweizer, J{\"u}rg},
  title = {Weather, snowpack and danger ratings data for automated avalanche danger level predictions},
  year = {2022},
  publisher = {EnviDat},
  doi = {10.16904/envidat.330},
  howpublished = {\url{https://doi.org/10.16904/envidat.330}},
  note = {Data of Nat. Hazards Earth Syst. Sci. 22, 2031--2056, doi:10.5194/nhess-22-2031-2022}
}
```

</details>

## Sample rows

The first 5 of 292,837 rows of the final frame (the oldest rows: the frame is sorted by `datum`); 12 of 70 columns, the target first. Cells are cut at 40 characters.

| dangerLevel | station_code | elevation_station | datum | previous_level | Qs | Ql | TSG | Qg0 | Qr | OLWR | ILWR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Low | NAR2 | 2100 | 1997-11-11 00:00:00 | nan | nan | nan | nan | nan | nan | nan | nan |
| 1 Low | OTT2 | 2000 | 1997-11-11 00:00:00 | nan | nan | nan | nan | nan | nan | nan | nan |
| 2 Moderate | SPN2 | 2600 | 1997-11-11 00:00:00 | nan | nan | nan | nan | nan | nan | nan | nan |
| 1 Low | SCH2 | 2300 | 1997-11-11 00:00:00 | nan | nan | nan | nan | nan | nan | nan | nan |
| 2 Moderate | PUZ2 | 2200 | 1997-11-11 00:00:00 | nan | nan | nan | nan | nan | nan | nan | nan |

## Curation notes

We start with `data_rf1_forecast.csv` (D_forecast, 292,837 station-days, winters 1997/98 to 2019/20) of the EnviDat record 10.16904/envidat.330, the data of Pérez-Guillén et al. (2022), NHESS 22:2031-2056.

- Prediction point: 17:00 on `datum`, when the bulletin is issued (valid to 17:00 the next day; the label is that bulletin's level, with its 08:00 morning update where one exists, Sec. 2.2, 3.1.1). In the source's file a row pairs the bulletin of `datum` with the weather "resampled to non-overlapping 24 h averages ... from 18:00 LT of a given day to the following day at 18:00 LT" (Sec. 3.2.1) and the snow profile at 12:00 the next day, all after the issue. So every weather and snowpack column is taken from the same station's row of the day before: the window 18:00 D-1 to 18:00 D and the profile at 12:00 D, which the forecaster holds at 17:00 except the last hour of the weather window (17:00 to 18:00). The source's operational nowcast used the same input, "features based on averaged measurements from the previous 24 h" (Pérez-Guillén et al. 2025, NHESS 25:1331, Sect. 3); it framed the task as a nowcast (Sec. 1) and in operation also ran it as a 24 h forecast driven by COSMO-1 (Sec. 6.5), whose inputs are not published. 21,146 rows (7.2%; 4.4% to 10.1% of a test window) have no row of the station the day before (the bulletin's band lay above the station then, or the winter's first row, or a day without any row in the file): their 65 weather and snowpack columns and `previous_level` are missing. Measured on the nine windows (LightGBM tuned per window for macro-F1, `datum` as day of season), the inputs of the 24 hours after the issue scored 0.630 and these issue-time inputs 0.562; nearly all of the difference is the coming day's weather. `datum` is the day the bulletin was issued (`forecast_initial_date` is `datum` 17:00 on every row).
- Files: `data_rf2_tidy.csv` (D_tidy, 29,296 rows of 2001/02 to 2019/20) is not read: a quality-controlled subset of the same station-days (28,625 of its rows match a D_forecast station-day, with identical weather and snowpack columns; D_forecast rounds `elevation_station` to 100 m (exact in D_tidy), `elevation_th` differs on 74% of matched rows, and D_tidy has 5 more columns), with labels checked against nowcasts, a second task on the same inputs.
- Target: `dangerLevel`, the bulletin's dry-snow level at the station, an ordered scale shipped as its level names (CLEAN-14, CLEAN-25). Level 5-Very High (226 rows, 0.08%; 28 in winter 2018/19, none in 2019/20) is merged into 4-High, as the source did ("Since danger level 5-Very High is rarely forecast (<0.1 %), we merged it with danger level 4-High", Sec. 3.1.1). Class shares: 1 Low 21.1%, 2 Moderate 41.2%, 3 Considerable 35.7%, 4 High 2.1%.
- Dropped, part of the label (LEAK-10): `elevation_th`, the elevation above which the bulletin's level applies, issued with the level itself (missing on 11.5% of rows, "normally the case at 1-Low", Sec. 3.3). The file already holds only stations at or above it (0 rows below), so which stations have a row on a day follows the level: stations at or below 1900 m have a row on 39% of a winter's bulletin days, those above 2500 m on 94%, and Low is 55.4% of the low stations' rows against 15.9% of the high ones'. Each test row is predicted from the training rows and its own features only; the date's station make-up (how many stations have a row, the lowest elevation among them) is counted from the other test rows of the date and is out of the protocol (it gains +0.053 macro-F1 when read, tuned LightGBM on the issue-time inputs, positive in 9 of 9 windows). A row's own columns carry only yesterday's part of it: a missing `previous_level`, with the 65 weather and snowpack columns, marks a station without a row the day before: the bulletin's band lay above it then, or it is the station's first row of the winter, or the file has no row for any station that day (no bulletin issued, 2,278 rows); each is public at 17:00. Masking that gap changed macro-F1 by -0.002; a feature for the days since the station's previous row, which separates these causes, changes log loss by +0.0001 ± 0.0007 (ahead in 3 of 9 windows), so the column stays as published. The scored rows are the station-days at or above the bulletin's band, so low stations are scored mostly on Low days, while a deployed model would also be asked on the days the band lies above them; the filtered station-days and their levels are not released, so that selection cannot be undone.
- Dropped, bookkeeping: `Unnamed: 0` (the file's row number), `set` (the source's train/test flag: test = winters 2018/19 and 2019/20), `forecast_initial_date` and `forecast_end_date` (`datum` 17:00 and a day later on every row), `warnreg` (the version of the warning-region map, 15 to 21, one per period of winters: a calendar code, 21 only in 2019/20) and `sector_id` (the warning region within that map version, renumbered between versions: a station has up to 3 ids). The station, which places the row, stays as `station_code`.
- Dropped, constant: `zS5` (one value). Dropped, a copy: `zS4`, equal to `zSs` on every row.
- Rows: all 292,837 kept. The source dropped rows with missing values (234,730 are complete) and 4-High rows with less than 30 cm of 3-day new snow or of snow depth (969 rows here); the paper's count after filtering, 256,398, matches neither, so its filtering is not rebuilt. Missing values stay missing: the 7.2% of rows without the station's previous day (above), and among the others `TS0` to `TS2` up to 10% and the weak-layer block 3.5% (217,536 rows are complete). The weak-layer block (`pwl_*` flags and indices, `Pen_depth`, `min_ccl_pen`) is missing for 31 stations all of 2018/19 (28% of rows) and 13 in 2019/20 (11%), at most 2.5% before (3.7% for `Pen_depth`, 3.3% for `min_ccl_pen`); a missing indicator alone reaches ROC AUC 0.52 at most (leak probe, the previous-day gaps included).
- Licence: EnviDat gives the WSL Data Policy (`wsl-data`, marked `isopen: false`); the policy page it links returned a 404, so whether the data may be redistributed in a benchmark is not confirmed.
- The snowpack variables are simulated by SNOWPACK from the measured weather at each station (the field's standard input); the rows and the label are real.
- Dtypes: `station_code` categorical (130 stations), `datum` a date, `previous_level` ordered like the target, the three weak-layer flags `pwl_100`, `pwl_100_15`, `base_pwl` categorical (0/1 only, CLEAN-14); every other column a number.
- Sentinels kept as published: `Sclass2` = -1 ("no class") is averaged into the daily mean, giving values such as -0.5 or 0.5; `DW` = 0 on 6,814 rows, 6,092 of them with `VW` close to 1, looks like a fill for missing wind; the weak-layer indices hold the data set's maximum where there is no weak layer (the source's rule).
- No duplicate station-days, no rows with identical features.
- Yesterday's level, `previous_level`: the station's level in the bulletin of the day before, which the forecaster holds at the 17:00 issue and starts from; the last observation of the series, which the naive-forecast rule allows as a feature. It is the same as the day's level on 82.5% of the rows that have one, and missing on the 7.2% without a row of the station the day before. The source tried it (RF1*) and left it out: the model "too strongly favours persistency" and "failed to predict the situations of increasing or decreasing avalanche hazard" (Sec. 6.4). Naive-forecast test on the nine windows (LightGBM, 4 configurations per window picked by log loss on the last training winter, then refit; `datum` as day of season) against calibrated persistence (the share of each level given yesterday's level, fitted on the training side): on the 92% of test rows with a previous level, log loss 0.464 against 0.545 (-0.081 ± 0.007, ahead in 9 of 9 windows), and 0.520 against 0.594 on all test rows (9 of 9). The gain sits on the change days, the 11.8% to 23.9% of those rows a winter whose level differs from the day before: 1.779 against 2.228 (9 of 9); on the other days it ties calibrated persistence (0.180 against 0.182). Against the best forecast built from the station's own level series (level two days back, run length, station, elevation; 0.539 on the paired rows), the model is ahead by 0.079 ± 0.008 log loss in 9 of 9 windows, on change days and on stable days (by 0.019 ± 0.002 there, 9 of 9). Without `previous_level` the model loses (0.673, 0 of 9 windows ahead) but its most likely level is right on 46.9% of the change days, against 16.0% with it. The model without the level departs from yesterday's level on 29.6% of station-days with precision 0.31; ranked by its probability of change, the model with the level detects change days better (ROC AUC 0.740 against 0.699; persistence 0.591), and its expected level has the right direction on 91% of change days. Its value lies in the probability of change, not in its most likely level, which repeats yesterday's on about 95% of station-days. On macro-F1, the source's criterion, the model with the level only ties persistence (0.687 against 0.704 for the model picked by log loss, +0.003 ± 0.010 for one tuned for macro-F1).
- For participants: an untuned LightGBM on the shipped features scores log loss 0.636 with `datum` as a raw date, 0.521 without it and 0.529 with day of season (nine windows; calibrated persistence 0.594 on all rows); it stays a feature because the date is known at the prediction point.
- Stations of one warning region on one day share one label (each of the 206,875 region-days has a single level; 1.4 stations per region-day): a random split would put copies of one bulletin decision on both sides, so the split is by winter.

## Splits

Expanding-window temporal splits: 9 test window(s) of 12 months, starting at 2019-09-01, 2018-09-01, 2017-09-01, 2016-09-01, 2015-09-01, 2014-09-01, 2013-09-01, 2012-09-01, 2011-09-01, newest first; train is all earlier data. The test windows by `datum`, as listed: 2019-11-11 to 2020-05-04 (17,447 test, 275,390 train rows); 2018-10-30 to 2019-05-20 (17,155 test, 258,235 train rows); 2017-11-11 to 2018-04-14 (13,908 test, 244,327 train rows); 2016-11-09 to 2017-05-08 (16,685 test, 227,642 train rows); 2015-11-20 to 2016-05-08 (15,820 test, 211,822 train rows); 2014-11-07 to 2015-05-03 (15,601 test, 196,221 train rows); 2013-11-28 to 2014-05-03 (16,155 test, 180,066 train rows); 2012-11-01 to 2013-05-05 (14,074 test, 165,992 train rows); 2011-12-07 to 2012-05-06 (12,902 test, 153,090 train rows).

One winter per window (1 September to 31 August), each trained on every earlier winter. A model is refit
between winters, when no bulletin is issued, and used for the next winter's daily levels; the source tested on
its two newest winters (2018/19 and 2019/20) after training on 21, and tuned on blocks of consecutive winters
(Sec. 3.4, 4.1). Nine windows is the target an IID split of 292,837 rows would get; the oldest window, 2011/12,
trains on 52.3% of the rows, and one more (2010/11) would train on 47.6%. No gap: the label is published with
the day it describes, and the summer between winters holds no rows. Each test row is predicted from the
training rows and its own features only: the date's station make-up is counted from the other test rows of
the date and is out of the protocol (+0.053 macro-F1 when read). A window is a 12-month season from 1
September whose rows span 136 to 186 days (October/November to April/May); the check's
`meta_time_horizon_mismatch` warning (first window 176 days) follows from this.

9 repeat(s) x 1 fold(s) with seed 4267; train 153,090 to 275,390 rows, test 12,902 to 17,447 rows. Prediction horizon: 12 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 275390 | 17447 | 1997-11-11 00:00:00 | 2019-05-20 00:00:00 | 2019-11-11 00:00:00 | 2020-05-04 00:00:00 |
| 1 | 0 | 258235 | 17155 | 1997-11-11 00:00:00 | 2018-04-14 00:00:00 | 2018-10-30 00:00:00 | 2019-05-20 00:00:00 |
| 2 | 0 | 244327 | 13908 | 1997-11-11 00:00:00 | 2017-05-08 00:00:00 | 2017-11-11 00:00:00 | 2018-04-14 00:00:00 |
| 3 | 0 | 227642 | 16685 | 1997-11-11 00:00:00 | 2016-05-08 00:00:00 | 2016-11-09 00:00:00 | 2017-05-08 00:00:00 |
| 4 | 0 | 211822 | 15820 | 1997-11-11 00:00:00 | 2015-05-03 00:00:00 | 2015-11-20 00:00:00 | 2016-05-08 00:00:00 |
| 5 | 0 | 196221 | 15601 | 1997-11-11 00:00:00 | 2014-05-03 00:00:00 | 2014-11-07 00:00:00 | 2015-05-03 00:00:00 |
| 6 | 0 | 180066 | 16155 | 1997-11-11 00:00:00 | 2013-05-05 00:00:00 | 2013-11-28 00:00:00 | 2014-05-03 00:00:00 |
| 7 | 0 | 165992 | 14074 | 1997-11-11 00:00:00 | 2012-05-06 00:00:00 | 2012-11-01 00:00:00 | 2013-05-05 00:00:00 |
| 8 | 0 | 153090 | 12902 | 1997-11-11 00:00:00 | 2011-05-01 00:00:00 | 2011-12-07 00:00:00 | 2012-05-06 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows slf_avalanche_danger_level`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Nov 2019 - May 2020 | 17447 | 0.94 | 1 Low 34.9%, 2 Moderate 33.6%, 3 Considerable 29.8%, 4 High 1.7% | 1 Low 20.2%, 2 Moderate 41.4%, 3 Considerable 36.2%, 4 High 2.2% | 0.297 | T_bottom (0.30), TSG (0.27), TA (0.24) | 3: Qr, MS_Rain, MS_SN_Runoff | 0.0257 |
| 1 | Oct 2018 - May 2019 | 17155 | 0.882 | 1 Low 24.0%, 2 Moderate 41.1%, 3 Considerable 30.8%, 4 High 4.1% | 1 Low 19.8%, 2 Moderate 41.8%, 3 Considerable 36.5%, 4 High 2.0% | 0.588 | base_pwl (0.59), sn38_pwl_100 (0.47), sn38_pwl (0.46) | 3: Qr, MS_Rain, MS_SN_Runoff | 0.0273 |
| 2 | Nov 2017 - Apr 2018 | 13908 | 0.834 | 1 Low 4.9%, 2 Moderate 46.5%, 3 Considerable 43.3%, 4 High 5.4% | 1 Low 20.8%, 2 Moderate 41.7%, 3 Considerable 35.7%, 4 High 1.7% | 0.354 | MS_Snow (0.35), Sn (0.34), previous_level (0.30) | 3: Qr, MS_Rain, MS_SN_Runoff | 0 |
| 3 | Nov 2016 - May 2017 | 16685 | 0.777 | 1 Low 35.3%, 2 Moderate 31.5%, 3 Considerable 32.4%, 4 High 0.8% | 1 Low 20.0%, 2 Moderate 41.6%, 3 Considerable 36.5%, 4 High 1.9% | 0.41 | HS_mod (0.41), HS_meas (0.41), zSs (0.38) | 3: Qr, MS_Rain, MS_SN_Runoff | 0 |
| 4 | Nov 2015 - May 2016 | 15820 | 0.723 | 1 Low 34.3%, 2 Moderate 31.9%, 3 Considerable 32.8%, 4 High 1.0% | 1 Low 18.9%, 2 Moderate 42.8%, 3 Considerable 36.4%, 4 High 1.9% | 0.304 | SWE (0.30), HS_mod (0.28), HS_meas (0.28) | 3: Qr, MS_Rain, MS_SN_Runoff | 0 |
| 5 | Nov 2014 - May 2015 | 15601 | 0.67 | 1 Low 25.1%, 2 Moderate 35.4%, 3 Considerable 38.2%, 4 High 1.3% | 1 Low 18.4%, 2 Moderate 43.1%, 3 Considerable 36.3%, 4 High 2.1% | 0.269 | T_bottom (0.27), TSG (0.23), TS0 (0.19) | 3: Qr, MS_Rain, MS_SN_Runoff | 0.0103 |
| 6 | Nov 2013 - May 2014 | 16155 | 0.615 | 1 Low 34.3%, 2 Moderate 30.9%, 3 Considerable 33.8%, 4 High 1.0% | 1 Low 16.9%, 2 Moderate 44.2%, 3 Considerable 36.6%, 4 High 2.2% | 0.36 | TA (0.36), ILWR (0.35), TSS_mod (0.23) | 3: Qr, MS_Rain, MS_SN_Runoff | 0.0083 |
| 7 | Nov 2012 - May 2013 | 14074 | 0.567 | 1 Low 6.4%, 2 Moderate 53.3%, 3 Considerable 38.5%, 4 High 1.8% | 1 Low 17.2%, 2 Moderate 44.2%, 3 Considerable 36.5%, 4 High 2.0% | 0.259 | T_bottom (0.26), TSG (0.23), TS0 (0.19) | 3: Qr, MS_Rain, MS_SN_Runoff | 0.0222 |
| 8 | Dec 2011 - May 2012 | 12902 | 0.523 | 1 Low 12.5%, 2 Moderate 44.5%, 3 Considerable 39.7%, 4 High 3.3% | 1 Low 17.9%, 2 Moderate 44.1%, 3 Considerable 35.9%, 4 High 2.0% | 0.394 | zSs (0.39), HS_meas (0.31), HS_mod (0.31) | 3: Qr, MS_Rain, MS_SN_Runoff | 0.0635 |

## Bundle checks

0 error(s), 1 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `meta_time_horizon_mismatch`: Declared horizon is 12 months (~365 days) but the first test window spans 176 days. (hint: Either the horizon does not describe the test windows, or the windows were built differently than documented.)
- **info** `splits_feature_rare_rate_shift`: 3 feature(s) mostly one value whose other values become much rarer or more common in a test window: `MS_SN_Runoff` (r0f0 8.23% of the train rows other than 0.0, 13.09% of the test rows); `MS_Rain` (r2f0 9.54% of the train rows other than 0.0, 4.40% of the test rows); `Qr` (r5f0 5.05% of the train rows other than 0.0, 8.95% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (70 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| pwl_100 | category | 30730 | 10.49 | 2 | 1.0, 0.0 |
| pwl_100_15 | category | 30730 | 10.49 | 2 | 1.0, 0.0 |
| base_pwl | category | 30730 | 10.49 | 2 | 0.0, 1.0 |
| previous_level | category | 21146 | 7.22 | 4 | 2 Moderate, 3 Considerable, 1 Low, 4 High |
| station_code | category | 0 | 0 | 130 | GAN2, ANV3, BEV2, ZER2, ANV2, KES2, DAV2, TRU2, ARO3, SAA2 |
| dangerLevel | category | 0 | 0 | 4 | 2 Moderate, 3 Considerable, 1 Low, 4 High |
| datum | datetime64\[ns\] | 0 | 0 | 3820 | 2020-01-28 00:00:00, 2020-01-09 00:00:00, 2020-01-13 00:00:00, 2020-01-15 00:00… |
| TS2 | float64 | 49530 | 16.91 | 7826 | 0.0, -0.1, -0.2, -2.4, -2.1, -2.5, -2.6, -2.7, -2.2, -3.0 |
| TS1 | float64 | 48285 | 16.49 | 6251 | 0.0, -0.1, -0.2, -1.4, -1.3, -1.5, -1.2, -1.6, -1.1, -1.7 |
| TS0 | float64 | 45364 | 15.49 | 5104 | 0.0, -0.7, -0.8, -0.2, -0.1, -0.9, -1.0, -0.6, -1.1, -0.5 |
| Sd | float64 | 35291 | 12.05 | 45163 | 0.1, 6.0, 0.1001, 0.1003, 0.1008, 0.1004, 4.525, 0.101, 0.1005, 0.1015 |
| Sn | float64 | 35291 | 12.05 | 61957 | 6.0, 1.0435, 1.0745, 1.116, 1.025, 1.088, 0.9575, 1.3115, 1.1267, 0.9042 |
| Ss | float64 | 34271 | 11.7 | 32660 | 6.0, 0.05, 0.1802, 0.126, 0.1661, 0.1442, 0.1644, 0.1325, 0.137, 0.1175 |
| S4 | float64 | 34271 | 11.7 | 43519 | 6.0, 1.05, 2.05, 2.0823, 2.1644, 2.1274, 2.1143, 2.1324, 2.1334, 2.1582 |
| Pen_depth | float64 | 31591 | 10.79 | 259248 | 8.85, 7.85, 7.99, 8.99, 8.89, 5.99, 10.0, 8.04, 10.24, 5.58 |
| min_ccl_pen | float64 | 31271 | 10.68 | 336 | 0.25, 0.24, 0.26, 0.23, 0.27, 0.28, 0.29, 0.22, 0.3, 0.21 |
| ccl_pwl | float64 | 30758 | 10.5 | 325 | 4.0, 3.0, 0.25, 0.22, 0.28, 0.24, 0.27, 0.26, 0.29, 0.21 |
| ccl_pwl_100 | float64 | 30758 | 10.5 | 323 | 4.0, 3.0, 0.25, 0.22, 0.24, 0.28, 0.27, 0.26, 0.29, 0.21 |
| ssi_pwl | float64 | 30730 | 10.49 | 492 | 6.0, 1.05, 2.05, 1.07, 1.06, 1.08, 1.11, 1.13, 1.09, 1.1 |
| sk38_pwl | float64 | 30730 | 10.49 | 357 | 6.0, 0.05, 0.06, 0.07, 0.08, 0.99, 0.87, 1.02, 1.1, 1.03 |
| sn38_pwl | float64 | 30730 | 10.49 | 577 | 6.0, 1.44, 1.46, 1.4, 1.45, 1.48, 1.64, 1.63, 1.49, 1.41 |
| ssi_pwl_100 | float64 | 30730 | 10.49 | 492 | 6.0, 1.05, 2.05, 1.13, 1.11, 1.07, 1.08, 1.06, 1.2, 1.18 |
| sk38_pwl_100 | float64 | 30730 | 10.49 | 356 | 6.0, 0.05, 0.06, 0.07, 0.08, 1.1, 1.11, 1.12, 0.09, 1.08 |
| sn38_pwl_100 | float64 | 30730 | 10.49 | 572 | 6.0, 1.48, 1.46, 1.44, 1.64, 1.45, 1.63, 1.56, 1.49, 1.54 |
| TSG | float64 | 26836 | 9.16 | 1978 | 0.0, -0.1, -0.2, -0.3, -0.4, -0.5, -0.6, -0.7, -0.8, -0.9 |
| Qg0 | float64 | 22714 | 7.76 | 66728 | 0.0, 0.001, 0.0001, 0.002, 0.0003, 0.0004, 0.0005, 0.003, 0.0011, 0.0006 |
| S5 | float64 | 22715 | 7.76 | 15793 | 0.0, 0.0001, 0.0003, 0.0004, 0.0005, 0.0006, 0.0008, 0.0009, 0.001, 0.0011 |
| TSS_meas | float64 | 21426 | 7.32 | 11443 | 0.0, -9.5875, -10.325, -9.575, -9.3, -9.175, -9.0125, -9.7375, -9.05, -9.825 |
| T_bottom | float64 | 21256 | 7.26 | 3062 | 0.0, -0.1, -0.2, -0.3, -0.4, -0.5, -0.6, -0.7, -0.8, -0.9 |
| HN72_24 | float64 | 21164 | 7.23 | 151228 | 0.0, 2.1503, 2.0571, 2.0444, 0.2592, 1.9945, 2.2702, 0.2507, 2.0728, 2.1179 |
| Qs | float64 | 21146 | 7.22 | 231585 | 13.853, 13.854, 13.852, 36.756, -216.398, -30.827, 30.3747, -24.899, 1.8674, 10… |
| Ql | float64 | 21146 | 7.22 | 187156 | -0.353, -20.725, 1.0522, 1.767, -0.9215, -0.1802, -2.2324, -1.5844, -2.357, 1.0… |
| Qr | float64 | 21146 | 7.22 | 6713 | 0.0, 0.256, 0.1164, 0.2444, 0.128, 0.3491, 0.1222, 0.2328, 0.1512, 0.1396 |
| OLWR | float64 | 21146 | 7.22 | 229646 | 309.352, 283.902, 309.2954, 309.1824, 308.2319, 308.1765, 308.2872, 307.9556, 3… |
| ILWR | float64 | 21146 | 7.22 | 233984 | 210.088, 218.116, 239.047, 228.573, 189.474, 193.251, 279.163, 190.2262, 205.44… |
| LWR_net | float64 | 21146 | 7.22 | 206783 | -78.011, -93.786, -64.792, -74.174, -89.7764, -115.137, -91.1945, -116.478, -92… |
| OSWR | float64 | 21146 | 7.22 | 7768 | 43.0, 0.0, 44.625, 45.625, 46.125, 41.875, 42.125, 43.375, 39.5, 43.5 |
| ISWR | float64 | 21146 | 7.22 | 218248 | 39.7223, 43.8889, 42.5, 41.3889, 34.8611, 36.1111, 41.25, 45.4166, 42.2223, 46.… |
| Qw | float64 | 21146 | 7.22 | 182698 | 3.9722, 4.25, 3.6111, 4.125, 4.625, 4.375, 4.2361, 3.75, 3.9861, 3.9028 |
| pAlbedo | float64 | 21146 | 7.22 | 7231 | 0.9, 0.8999, 0.8996, 0.8993, 0.8989, 0.899, 0.8998, 0.09, 0.8986, 0.8995 |
| ISWR_h | float64 | 21146 | 7.22 | 214291 | 0.0, 43.8889, 39.7223, 42.5, 41.3889, 34.8611, 36.1111, 45.4166, 41.25, 42.2223 |
| ISWR_diff | float64 | 21146 | 7.22 | 219500 | 0.0, 770.8081, 31.9114, 21.8401, 28.1064, 23.1631, 31.5506, 27.1845, 39.8877, 3… |
| ISWR_dir | float64 | 21146 | 7.22 | 244257 | 0.0, 0.0101, 0.0143, 0.0106, 0.0211, 0.0041, 0.0173, 0.0088, 0.0116, 0.0085 |
| TA | float64 | 21157 | 7.22 | 11728 | -4.025, -4.7125, -3.625, -4.15, -4.0875, -4.4, -4.9625, -5.4, -4.275, -4.2125 |
| TSS_mod | float64 | 21148 | 7.22 | 68436 | 0.0, -9.55, -9.5875, -9.5125, -9.3, -9.175, -10.05, -10.55, -9.825, -9.575 |
| RH | float64 | 21146 | 7.22 | 18925 | 100.0, 99.0, 99.875, 98.0, 99.625, 99.75, 97.0, 99.9875, 98.625, 97.875 |
| VW | float64 | 21146 | 7.22 | 3051 | 1.0, 1.2875, 1.15, 1.35, 1.225, 1.1625, 1.2125, 1.025, 1.475, 1.0375 |
| VW_drift | float64 | 21146 | 7.22 | 44284 | 0.0, 2.475, 1.8375, 1.27, 2.8875, 2.0125, 3.795, 2.31, 3.85, 2.97 |
| DW | float64 | 21146 | 7.22 | 4142 | 0.0, 220.375, 220.5, 221.125, 223.125, 224.25, 223.375, 221.75, 172.5, 225.5 |
| MS_Snow | float64 | 21146 | 7.22 | 22571 | 0.0, 0.0251, 0.0253, 0.0727, 0.074, 0.075, 0.0693, 0.0707, 0.0706, 0.0762 |
| HS_mod | float64 | 21146 | 7.22 | 258539 | 0.0, 103.0669, 64.3834, 119.9669, 60.8515, 135.2605, 188.5263, 77.2861, 60.1752… |
| HS_meas | float64 | 21146 | 7.22 | 156157 | 0.0, 3.0, 59.0, 111.5, 98.001, 113.1252, 64.875, 134.125, 168.0, 99.875 |
| hoar_size | float64 | 21146 | 7.22 | 28285 | 0.0, 0.0629, 0.0633, 0.063, 0.0626, 0.0631, 0.0636, 0.064, 0.0641, 0.065 |
| wind_trans24 | float64 | 21146 | 7.22 | 105845 | 0.0, 120.0, 0.0022, 0.0037, 0.003, 0.0015, 0.0053, 0.0045, 0.0008, 0.006 |
| wind_trans24_7d | float64 | 21146 | 7.22 | 25469 | 0.0, 0.01, 0.02, 0.05, 0.03, 0.04, 0.06, 0.07, 0.09, 0.1 |
| wind_trans24_3d | float64 | 21146 | 7.22 | 16472 | 0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09 |
| HN24 | float64 | 21153 | 7.22 | 102433 | 0.0, 0.2674, 0.2552, 0.2721, 0.2592, 0.2524, 0.2581, 0.2521, 0.2514, 0.261 |
| HN24_7d | float64 | 21146 | 7.22 | 19123 | 0.0, 2.23, 2.04, 2.15, 2.07, 2.09, 2.1, 2.06, 2.02, 2.01 |
| SWE | float64 | 21146 | 7.22 | 266864 | 0.0, 197.0941, 92.9338, 196.6766, 227.1436, 461.523, 463.105, 397.6376, 448.097… |
| MS_water | float64 | 21146 | 7.22 | 64825 | 0.0, 0.0001, 0.0003, 0.0004, 0.0005, 0.0006, 0.0011, 0.0008, 0.001, 0.0009 |

(10 more rows not shown)

</details>

### Target distribution

| dangerLevel | count | pct |
|---|---|---|
| 2 Moderate | 120549 | 41.17 |
| 3 Considerable | 104426 | 35.66 |
| 1 Low | 61725 | 21.08 |
| 4 High | 6137 | 2.1 |

### Numeric features

<details>
<summary>Show the table (63 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| elevation_station | 292837 | 2360.19 | 262.799 | 1500 | 3000 |
| Qs | 271691 | 24.802 | 24.5319 | -352.447 | 796.054 |
| Ql | 271691 | -3.56237 | 13.2855 | -1054.16 | 604.639 |
| TSG | 266001 | -0.322332 | 0.77787 | -5 | 4.99275 |
| Qg0 | 270123 | 2.07157 | 66.2954 | -103.721 | 28377.6 |
| Qr | 271691 | 0.0440418 | 1.85585 | -5.10575 | 871.681 |
| OLWR | 271691 | 267.77 | 23.1056 | 162.036 | 388.724 |
| ILWR | 271691 | 188.611 | 23.2794 | 113.213 | 446.565 |
| LWR_net | 271691 | -82.926 | 10.6471 | -187.601 | 204.501 |
| OSWR | 271691 | 107.762 | 66.9089 | 0 | 632.9 |
| ISWR | 271691 | 132.796 | 89.679 | 0 | 1133.33 |
| Qw | 271691 | 25.0337 | 31.9498 | 0 | 1031.33 |
| pAlbedo | 271691 | 0.855608 | 0.0819635 | 0.09 | 0.9 |
| ISWR_h | 271691 | 130.613 | 90.6994 | 0 | 1133.33 |
| ISWR_diff | 271691 | 43.7771 | 27.0281 | 0 | 770.808 |
| ISWR_dir | 271691 | 86.8363 | 80.187 | 0 | 715.259 |
| TA | 271680 | -4.6707 | 5.19148 | -27.7875 | 29.025 |
| TSS_mod | 271689 | -9.94414 | 5.78384 | -38.6677 | 0 |
| TSS_meas | 271411 | -9.98819 | 5.75065 | -35.525 | 0 |
| T_bottom | 271581 | -0.481685 | 1.53438 | -39.85 | 0 |
| RH | 271691 | 67.4879 | 24.2305 | 5 | 100 |
| VW | 271691 | 2.09161 | 1.45445 | 0.2 | 23.6 |
| VW_drift | 271691 | 4.03406 | 2.42151 | 0 | 27.8606 |
| DW | 271691 | 182.355 | 74.0724 | 0 | 357.25 |
| MS_Snow | 271691 | 0.225538 | 0.552345 | 0 | 40.1613 |
| HS_mod | 271691 | 138.623 | 84.2196 | 0 | 624.958 |
| HS_meas | 271691 | 138.104 | 84.3903 | 0 | 625.877 |
| hoar_size | 271691 | 0.316114 | 0.929889 | 0 | 31.161 |
| wind_trans24 | 271691 | 6.31405 | 14.352 | 0 | 120 |
| wind_trans24_7d | 271691 | 43.6116 | 61.568 | 0 | 760.75 |
| wind_trans24_3d | 271691 | 18.8457 | 33.9461 | 0 | 360 |
| HN24 | 271684 | 5.09049 | 9.77116 | 0 | 242.195 |
| HN72_24 | 271673 | 14.9945 | 23.1233 | 0 | 376.014 |
| HN24_7d | 271691 | 34.2439 | 41.9655 | 0 | 805.03 |
| SWE | 271691 | 474.059 | 335.863 | 0 | 2959.68 |
| MS_water | 271691 | 5.45296 | 14.6241 | 0 | 186.207 |
| MS_Wind | 271691 | -0.0228851 | 0.205389 | -11.3585 | 4.30687 |
| MS_Rain | 271691 | 0.0116968 | 0.634874 | 0 | 274.952 |
| MS_SN_Runoff | 271691 | 0.0260823 | 0.650657 | 0 | 277.625 |
| MS_Sublimation | 271691 | -0.000837026 | 0.00271699 | -0.091875 | 0.19175 |
| MS_Evap | 271691 | -0.000264741 | 0.0010425 | -0.051125 | 0.064375 |
| TS0 | 247473 | -1.77394 | 2.13716 | -39.9625 | 0 |
| TS1 | 244552 | -2.91379 | 2.91248 | -39 | 0 |
| TS2 | 243307 | -4.42304 | 3.73963 | -34.425 | 0 |
| Sclass2 | 271691 | 2.22681 | 1.6868 | -1 | 5 |
| zSd_mean | 271691 | 49.0942 | 61.6235 | 0 | 602.391 |
| Sd | 257546 | 0.845486 | 1.19776 | 0.1 | 6 |
| zSn | 271691 | 41.7862 | 29.598 | 0 | 469.645 |
| Sn | 257546 | 2.19451 | 1.49498 | 0.20625 | 6 |
| zSs | 271691 | 102.992 | 77.3453 | 0 | 594.883 |
| Ss | 258566 | 0.939538 | 1.21354 | 0.05 | 6 |
| S4 | 258566 | 1.93104 | 1.08056 | 0.05 | 6 |
| S5 | 270122 | 0.125469 | 0.307926 | 0 | 3.95012 |
| ssi_pwl | 262107 | 3.31258 | 2.21682 | 0.05 | 6 |
| sk38_pwl | 262107 | 2.79441 | 2.59558 | 0.05 | 6 |
| sn38_pwl | 262107 | 3.58148 | 2.0298 | 0.21 | 6 |
| ccl_pwl | 262079 | 1.65138 | 1.67398 | -2.11 | 4 |
| ssi_pwl_100 | 262107 | 3.49154 | 2.19305 | 0.05 | 6 |
| sk38_pwl_100 | 262107 | 2.94828 | 2.62119 | 0.05 | 6 |
| sn38_pwl_100 | 262107 | 3.75946 | 1.97357 | 0.24 | 6 |

(3 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (28 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| base_pwl | 1 | 0.0 | 211951 | 72.38 |
| base_pwl | 2 | 1.0 | 50156 | 17.13 |
| base_pwl | 3 | &lt;NA> | 30730 | 10.49 |
| dangerLevel | 1 | 2 Moderate | 120549 | 41.17 |
| dangerLevel | 2 | 3 Considerable | 104426 | 35.66 |
| dangerLevel | 3 | 1 Low | 61725 | 21.08 |
| dangerLevel | 4 | 4 High | 6137 | 2.1 |
| datum | 1 | 2020-01-28 00:00:00 | 121 | 0.04 |
| datum | 2 | 2020-01-09 00:00:00 | 121 | 0.04 |
| datum | 3 | 2020-01-13 00:00:00 | 121 | 0.04 |
| datum | 4 | 2020-01-15 00:00:00 | 121 | 0.04 |
| datum | 5 | 2020-01-14 00:00:00 | 121 | 0.04 |
| previous_level | 1 | 2 Moderate | 111162 | 37.96 |
| previous_level | 2 | 3 Considerable | 98521 | 33.64 |
| previous_level | 3 | 1 Low | 56100 | 19.16 |
| previous_level | 4 | &lt;NA> | 21146 | 7.22 |
| previous_level | 5 | 4 High | 5908 | 2.02 |
| pwl_100 | 1 | 1.0 | 174291 | 59.52 |
| pwl_100 | 2 | 0.0 | 87816 | 29.99 |
| pwl_100 | 3 | &lt;NA> | 30730 | 10.49 |
| pwl_100_15 | 1 | 1.0 | 153218 | 52.32 |
| pwl_100_15 | 2 | 0.0 | 108889 | 37.18 |
| pwl_100_15 | 3 | &lt;NA> | 30730 | 10.49 |
| station_code | 1 | GAN2 | 3717 | 1.27 |
| station_code | 2 | ANV3 | 3703 | 1.26 |
| station_code | 3 | BEV2 | 3608 | 1.23 |
| station_code | 4 | ZER2 | 3600 | 1.23 |
| station_code | 5 | ANV2 | 3598 | 1.23 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
