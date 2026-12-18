---
report_format: data-foundry-report-v2
unique_name: rain_in_australia
container_format: 2
checksum: v2:cda18ffa06d011e4b7207c4327ee1189d6730316189fb7955710ef586e5a9a99
build:
  uuid: 01a27285-62b3-7d93-8c88-cce343630053
  checksum: v2:cda18ffa06d011e4b7207c4327ee1189d6730316189fb7955710ef586e5a9a99
  built_at: '2026-12-14T03:08:26+00:00'
  path: rain_in_australia/01a27285-62b3-7d93-8c88-cce343630053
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
  n_rows: 264562
  n_features: 165
  dtypes:
    category: 6
    datetime64[ns]: 1
    float64: 159
  n_test_dataset_rows: null
task:
  target: RainTomorrow
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: RainTomorrow
  time_on: Date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 26
  n_folds: 1
  random_state: 4267
  time_horizon: 14
  time_horizon_unit: days
  time_gap: null
  time_gap_unit: null
  reason: 'Weather models are refit often (one to two weeks, the horizon the curators
    set for

    climate_model_weather_forecasting), so a model is refit and then used every morning
    for 14 days. No source names

    a refit cadence (rattle''s weatherAUS is a sample dataset and defines no task),
    so the length is the one set for

    weather (the horizon checked, CC 2026-11-11). 26 test windows of 14 days, one
    every 16 weeks (112 days) from

    2018-05-19 to 2026-01-30, newest first (CC 2026-11-11): the fortnights that keep
    half the rows for training

    start from 10 February 2018, and the windows are spread evenly over those eight
    years, so the score meets the

    dry and the wet years as well as the last one. The share of rain days in a twelve-month
    block (February to

    January) runs from 17.8% in 2019-20 (the Bureau''s warmest and driest year on
    record, 2019) to 27.2% in 2022-23

    (the La Niña years 2020-2023 hold the most), against 21.5% in the last year. A
    step of 16 weeks moves the

    season by about 3.7 months each time, so the windows start in every calendar month
    two or three times. Each window

    holds 606-669 location-days with 55-202 rain days, 16,484 test rows in all. Why
    26 windows and not the nine

    folds a random split of this size gets: a 14-day window (the rule on short weather
    windows) holds only about

    630 location-days, so 26 windows keep the test rows (16,484, as many as the 16,457
    of the 26 back-to-back

    fortnights of the last year shipped from 2026-10-26 to 2026-11-11). On those back-to-back
    fortnights the

    window AUCs varied as much as the earlier 9 windows'' (standard deviation 0.04-0.05),
    so the count of windows

    sets how steady the mean is: its standard error was 0.008 against 0.016 for 9
    windows spaced six weeks apart

    (LightGBM; the correlation of neighbouring windows, 0.24, made it about 0.010)
    (CC 2026-10-26). No gap: the

    label of the last training day is read at 9 am on the first test day, before the
    first prediction. The history

    has a break (no rows from 2016-01-27 to 2017-02-28), before every window, and
    Sunshine and Evaporation are

    missing far more often after it; training from 2017-03 gives ROC AUC 0.842 against
    0.847 with the full history

    (on the 9 windows shipped until 2026-10-26), so the old years do no harm.

    Protocol: a station''s next-day row, which carries the label, is in the same test
    window for 92.1% of the test

    rows; each test row is predicted from the training rows and its own features only,
    and no feature or model

    step may use other test rows (CC 2026-11-27).'
  n_train:
    min: 137157
    max: 263940
  n_test:
    min: 606
    max: 669
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_feature_missing_in_test: 'Decided (Lennart, 2026-11-11): 12 station readings
      missing in a test fortnight while a station''s instrument is offline (curation_comments).
      Three whole stations also stop reporting (Andrej, 2026-11-27): Katherine on
      2019-03-22, Adelaide on 2020-07-30 and Newcastle on 2021-04-15.'
decisions:
- Ten columns of day D are recorded inside the label's window and replaced by their
  values of D-1
- Rows labelled from a reading weeks or months later are dropped
- Rows whose own 9 am rain reading is missing are dropped
- 26 two-week test windows, one every 16 weeks over eight years
- The other locations' 9 am readings a row reads
---

# rain_in_australia

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `RainTomorrow`, scored with `roc_auc` on temporal splits by `Date`. 264,562 rows and 165 features. Source: GOV Website (2026).

Built as `01a27285-62b3-7d93-8c88-cce343630053` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will it rain more than 1 mm at this Australian weather location in the next 24 hours?

**Use case.** For example, each morning at 9 am a farmer or local forecaster estimates from a location's observations whether more than 1 mm of rain will fall there by 9 am the next day.

**One row.** One day at one of 49 Australian locations of the Bureau of Meteorology (its Daily Weather Observations pages, some combining several stations), November 2007 to January 2026 (264,562 location-days).

**Predicted.** Whether more than 1 mm of rain falls in the 24 hours from 9 am that day (22% of days).

**Known at prediction time.** The 9 am observations (temperature, humidity, pressure, cloud, wind), the minimum temperature, rain and evaporation of the 24 hours to 9 am, the previous day's maximum temperature, sunshine, strongest gust and 3 pm observations, the location and the date, and the rain, pressure and humidity read at 9 am that day at the other locations whose 9 am comes no later.

**What the test data stands for.** 26 test windows of 14 days, one every 16 weeks from May 2018 to January 2026, so that dry and wet years are tested, newest first; each trains on every earlier day, as for a model refit every two weeks.

**Our changes to the source.** We replace the ten values recorded after 9 am by the previous day's, drop the rain amount behind the label, drop rows whose next record is more than a day later or that lack a label (8,076) or their own 9 am rain reading (2,571), and add the other locations' 9 am rain, pressure and humidity of the day.

> **Use case fit: approximate (a stand-in with a known gap).** A forecast from the location's own observations, standing in for the forecast-informed decision: a forecaster would also have weather-model output, which the data lack. Every input is read by 9 am, the label covers the next 24 hours, and each window follows its training days, as in daily use.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/rain_in_australia.md`](../../../../curation/records/rain_in_australia.md)
- The original source: <https://www.bom.gov.au/climate/dwo/>
- A copy (weatherAUS of the R package rattle): <https://rattle.togaware.com/weatherAUS.csv>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/rain_in_australia/`. To get them:

```text
We download weatherAUS.csv of the R package rattle (Graham Williams, Togaware), a compilation of the Bureau of
Meteorology's Daily Weather Observations (https://www.bom.gov.au/climate/dwo/) and the source of the Kaggle dataset
"Rain in Australia" (https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package, a snapshot that ends
on 2017-06-25). The live file https://rattle.togaware.com/weatherAUS.csv grows with the Bureau of Meteorology's
daily weather observations, so we pin the Internet Archive capture of 2026-10-05. It is byte-identical to our
download of the live file on 2026-10-06 (last modified 2026-02-07, observations to 2026-01-30).

mkdir -p local-data-warehouse/rain_in_australia
wget -O local-data-warehouse/rain_in_australia/weatherAUS_20260207.csv \
  "https://web.archive.org/web/20261005005127id_/https://rattle.togaware.com/weatherAUS.csv"
sha256sum local-data-warehouse/rain_in_australia/weatherAUS_20260207.csv
# 6598e6857fb13aa46b3b41fec849f94e6884d30a7f8696455c433b9378b549fc

A second permanent copy: the CRAN package rattle 5.6.2 (published 2026-02-08;
https://cran.r-project.org/src/contrib/rattle_5.6.2.tar.gz, later under src/contrib/Archive/rattle/; sha256
8b226e45f9438d5402214a0fb8374a15bc9fbefb3c2dffa2744eddbba7cd22fd). Its data/weatherAUS.RData holds the same
275,410 x 24 values as the CSV (compared cell by cell with pyreadr); export it in R with
write.csv(weatherAUS, "weatherAUS_20260207.csv", row.names = FALSE).
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/rain_in_australia   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/rain_in_australia   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://www.bom.gov.au/climate/dwo/ |
| year | 2026 |
| domain | environmental science & climate |
| license | Copyright Commonwealth of Australia, Bureau of Meteorology; used with the Bureau's permission (rattle documentation of weatherAUS) |
| data_tags | Non-IID, Temporal, Spatial |
| reference | williams2011rattle,williams2026weatheraus |
| copy: weatherAUS of the R package rattle | Other: https://rattle.togaware.com/weatherAUS.csv; license: GPL (>= 2) |
| rows x columns | 264,562 x 166 |
| task.target | RainTomorrow |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | RainTomorrow |
| task.time_on | Date |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | The data is a Kaggle dataset / rattle example file built from BoM observations with no task description or metric; no paper defines one. Binary fallback roc_auc. |

<details>
<summary>Feature types: 3 categorical, 3 ordinal, 0 string, 1 datetime</summary>

- categorical (3): `Location`, `RainToday`, `RainTomorrow`
- ordinal (3): `WindDir3pm_prev_day (N < NNE < NE < ENE < E < ESE < SE < SSE < S < SSW < SW < WSW < W < WNW < NW < NNW)`, `WindDir9am (N < NNE < NE < ENE < E < ESE < SE < SSE < S < SSW < SW < WSW < W < WNW < NW < NNW)`, `WindGustDir_prev_day (N < NNE < NE < ENE < E < ESE < SE < SSE < S < SSW < SW < WSW < W < WNW < NW < NNW)`
- string (0): none
- datetime (1): `Date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@book{williams2011rattle,
  title = {Data Mining with {Rattle} and {R}: The Art of Excavating Data for Knowledge Discovery},
  author = {Williams, Graham J.},
  publisher = {Springer},
  series = {Use R!},
  year = {2011},
  doi = {10.1007/978-1-4419-9890-3}
}
@misc{williams2026weatheraus,
  author = {Williams, Graham J.},
  title = {weatherAUS: Daily Weather Observations from Multiple Australian Weather Stations},
  year = {2026},
  howpublished = {\url{https://rattle.togaware.com/weatherAUS.csv}},
  note = {Dataset of the R package rattle (version of 2026-02-07, as in rattle 5.6.2); observations from the
    Australian Bureau of Meteorology}
}
```

</details>

## Sample rows

The first 5 of 264,562 rows of the final frame (the oldest rows: the frame is sorted by `Date`); 12 of 166 columns, the target first. Cells are cut at 40 characters.

| RainTomorrow | Date | Location | MinTemp | Rainfall | Evaporation | WindDir9am | WindSpeed9am | Humidity9am | Pressure9am | Cloud9am | Temp9am |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yes | 2007-11-01 00:00:00 | Canberra | 8 | 0 | 3.4 | SW | 6 | 68 | 1019.7 | 7 | 14.4 |
| Yes | 2007-11-02 00:00:00 | Canberra | 14 | 3.6 | 4.4 | E | 4 | 80 | 1012.4 | 5 | 17.5 |
| Yes | 2007-11-03 00:00:00 | Canberra | 13.7 | 3.6 | 5.8 | N | 6 | 82 | 1009.5 | 8 | 15.4 |
| Yes | 2007-11-04 00:00:00 | Canberra | 13.3 | 39.8 | 7.2 | WNW | 30 | 62 | 1005.5 | 2 | 13.5 |
| No | 2007-11-05 00:00:00 | Canberra | 7.6 | 2.8 | 5.6 | SSE | 20 | 68 | 1018.3 | 7 | 11.1 |

## Curation notes

We start with weatherAUS.csv of the R package rattle: daily observations of 49 Australian locations (BoM Daily
Weather Observations pages, some combining several stations) from the Bureau of Meteorology (BoM), 2007-11-01
to 2026-01-30, with the target RainTomorrow.

- Prediction point: the 9 am observation at a location on day D. The model predicts whether more than 1 mm of
  rain falls by 9 am on D+1 (RainTomorrow), from the observations up to 9 am on D and those recorded on D-1.
- BoM records rainfall "in the 24 hours to 9am" (BoM notes), so the label's window starts at 9 am on D, and ten
  columns of day D are recorded inside it: MaxTemp (the label's own 24 hours), Sunshine and the wind gust (to
  midnight) and the six 3 pm observations. Five of them are tied more closely to the label than to the rain
  read at 9 am on D (Sunshine ROC AUC 0.805 against 0.733; decision table). We replace the ten columns by their
  values of D-1 at the same location (`<column>_prev_day`, missing when the location has no row for D-1).
- We drop RISK_MM, the label's rain amount: RainTomorrow is RISK_MM > 1 mm in every labelled row.
- rattle takes RainTomorrow from the location's next row in the file, which before the periods missing from the
  file is 29-401 days later. We drop every row whose next row is more than one day later (decision table).
  The last row of each location keeps its label; it matches BoM's reading of the next day at the 7 locations
  checked.
- We drop the rows without a label and the rows whose own 9 am rain reading is missing, since BoM's next value
  can then be "accumulated over several days rather than the normal one day" (decision table). Both kinds of
  dropped rows carry a label over 48 hours or more (42.6% rain days against 21.8%), another quantity than the
  24-hour call of the task (USE-5; CC 2026-10-26).
- Rainfall and RainToday (Rainfall > 1 mm in every row) are the location's 9 am gauge reading on D, i.e. the
  label of D-1, known at the prediction point. They add 0.0027 ROC AUC on the 9 windows shipped until 2026-10-26 (LightGBM,
  0.8495 with them, 0.8467 without; log loss 0.3516 against 0.3549), and the features without the location's
  rain series beat persistence and the location-by-month climatology in 9 of 9 windows, so the skill does not
  come from the lagged target. A forecast of the rain amount from the location's own rain series with a > 1 mm
  rule reaches ROC AUC 0.75 against 0.849 (9 of 9 windows). We keep both: the reading is the last observation,
  known at 9 am, and an input the forecaster has (TP-10 as amended 2026-10-26).
- CLEAN-19 as amended (Lennart, 2026-10-26): each row also reads the other locations' 9 am Rainfall, Pressure9am
  and Humidity9am of the same day (`<reading>_at_<Location>`, 143 columns: four locations record no pressure), as a forecaster reads the weather
  upwind. A location counts only when its 9 am comes no later than the row's own, under both clock and standard
  time (`_known_locations`): Perth's 9 am is 11:00-11:30 in the east, so an eastern row cannot read it. A row
  reads 32 other locations on average (decision table); the rest are missing by construction. On the 9 windows
  shipped before (LightGBM, 400 trees) this lifts ROC AUC from 0.850 to 0.870 (paired SE 0.0045, better in 8 of 9).
- The wind direction is blank in every row with a wind speed of 0; we set it to "Calm" there (WindDir9am,
  WindDir3pm before the lag; 15,003 and 1,609 rows of the cleaned data).
- A relative humidity of 0% is impossible; we set it to missing (5 cells, all at Woomera).
- `Location`, the wind directions and RainToday are categorical, `Date` a date.
- Location stays a feature, and the split is temporal, not grouped by location: a model is used at the same
  locations on later days (splits comment).
- Anomaly: the file has no rows for any location in 2011-04, 2012-12 and 2013-02, and from 2016-01-27 to
  2017-02-28.
- Anomaly: Evaporation is a multi-day total after days without a reading, and Cloud9am and Cloud3pm hold 9 (sky
  obscured) in 3 rows: the cloud amount cannot be estimated, so they are missing (CLEAN-10; the curator's marks
  of 2026-10-31, as a calm wind has no direction).
- Anomaly: missing Sunshine and Evaporation grow from 34-46% of the rows in 2009-2013 to 66-79% in 2017-2025.
- Anomaly: a blank Cloud9am is mostly a clear or near-clear sky at the time of the observation, mixed with
  true gaps. Among the locations that record cloud, rain follows 11.7% of blank mornings against 24.7% of
  mornings with a reading, and the gap holds within RainToday x humidity strata. Days with a blank Cloud3pm have
  8.5 h of sunshine, against 10.5-11.2 h at 0-1 oktas and 4.8 h at 7 oktas, and the locations with the most
  blanks record almost no 0 oktas (Uluru 76% blank, 0.1% zeros). The blank is set at 9 am, so we keep it
  (effect 0.003 ROC AUC); a recode to 0 is not safe because true gaps are mixed in. Revisit if BoM states
  otherwise. rattle's cloud values also differ from current BoM pages at Melbourne and Hobart (a revision
  between versions).
- Anomaly: paired locations (Perth and PerthAirport, Sydney and SydneyAirport, Melbourne and MelbourneAirport)
  share Sunshine on 100% of their shared days. The split is unaffected, since a date is never on both sides.
- Anomaly: in 2,648 kept rows the location's previous reading or row is missing, so Rainfall and RainToday may
  be a total over several days (RainToday 40.6% against 21.8%). We keep them, as known at 9 am.
- Note: BoM's terms allow personal and in-house use; the rattle documentation records the Bureau's permission to
  use the data with BoM acknowledged as the source.
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 3 columns are ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`); 3 are calendar or compass cycles, in
  their usual order (the wrap is not shown); codes that mean unknown are missing (CLEAN-10).
- Columns recorded on one side of a window only (Lennart, 2026-11-11): 12 station readings are missing in a test fortnight and recorded on its train side, as a station's instrument goes offline: Newcastle's rainfall and 9 am humidity (recorded on half the days or more only up to 2020), Sale's 9 am pressure (up to 2017), Launceston's 9 am pressure (up to 2013), and gaps of weeks at Coffs Harbour, Badgerys Creek, Mount Ginini, Nhil and Wagga Wagga. Kept: a deployed model meets the same outages. Three whole stations also stop reporting inside the evaluation period: Katherine on 2019-03-22, Adelaide on 2020-07-30 and Newcastle on 2021-04-15, so the stations reporting each year fall from 49 to 46, and their neighbour columns go empty in the later windows.
- Potential leak, kept on purpose (an evaluation channel, Andrej, 2026-11-27): the label is whether the station's next-day row records more than 1 mm of rainfall (all 261,914 rows), and for 92.1% of the 16,484 test rows that next-day row is in the same test window. A model that reads each row on its own gains nothing, so the score is honest; a method that looks a station up on the next date, or a nearest-neighbour method over the test rows, reads about 92% of the labels. Protocol: each test row is predicted from the training rows and its own features only; no feature or model step may use other test rows, and a method that reads another test row of the same station is called out and not benchmarked.

## Splits

Expanding-window temporal splits: 26 test window(s) of 14 days, starting at 2026-01-17, 2025-09-27, 2025-06-07, 2025-02-15, 2024-10-26, 2024-07-06, 2024-03-16, 2023-11-25, 2023-08-05, 2023-04-15, 2022-12-24, 2022-09-03, 2022-05-14, 2022-01-22, 2021-10-02, 2021-06-12, 2021-02-20, 2020-10-31, 2020-07-11, 2020-03-21, 2019-11-30, 2019-08-10, 2019-04-20, 2018-12-29, 2018-09-08, 2018-05-19, newest first; train is all earlier data. The test windows by `Date`, as listed: 2026-01-17 to 2026-01-30 (622 test, 263,940 train rows); 2025-09-27 to 2025-10-10 (640 test, 258,901 train rows); 2025-06-07 to 2025-06-20 (633 test, 253,817 train rows); 2025-02-15 to 2025-02-28 (625 test, 248,740 train rows); 2024-10-26 to 2024-11-08 (623 test, 243,747 train rows); 2024-07-06 to 2024-07-19 (641 test, 238,730 train rows); 2024-03-16 to 2024-03-29 (625 test, 233,729 train rows); 2023-11-25 to 2023-12-08 (641 test, 228,777 train rows); 2023-08-05 to 2023-08-18 (628 test, 223,729 train rows); 2023-04-15 to 2023-04-28 (612 test, 218,696 train rows); 2022-12-24 to 2023-01-06 (609 test, 213,746 train rows); 2022-09-03 to 2022-09-16 (615 test, 208,721 train rows); 2022-05-14 to 2022-05-27 (617 test, 203,707 train rows); 2022-01-22 to 2022-02-04 (606 test, 198,800 train rows); 2021-10-02 to 2021-10-15 (617 test, 193,990 train rows); 2021-06-12 to 2021-06-25 (606 test, 189,053 train rows); 2021-02-20 to 2021-03-05 (635 test, 184,058 train rows); 2020-10-31 to 2020-11-13 (627 test, 179,005 train rows); 2020-07-11 to 2020-07-24 (664 test, 173,861 train rows); 2020-03-21 to 2020-04-03 (656 test, 168,710 train rows); 2019-11-30 to 2019-12-13 (663 test, 163,429 train rows); 2019-08-10 to 2019-08-23 (660 test, 158,199 train rows); 2019-04-20 to 2019-05-03 (652 test, 152,958 train rows); 2018-12-29 to 2019-01-11 (655 test, 147,681 train rows); 2018-09-08 to 2018-09-21 (669 test, 142,432 train rows); 2018-05-19 to 2018-06-01 (643 test, 137,157 train rows).

Weather models are refit often (one to two weeks, the horizon the curators set for
climate_model_weather_forecasting), so a model is refit and then used every morning for 14 days. No source names
a refit cadence (rattle's weatherAUS is a sample dataset and defines no task), so the length is the one set for
weather (the horizon checked, CC 2026-11-11). 26 test windows of 14 days, one every 16 weeks (112 days) from
2018-05-19 to 2026-01-30, newest first (CC 2026-11-11): the fortnights that keep half the rows for training
start from 10 February 2018, and the windows are spread evenly over those eight years, so the score meets the
dry and the wet years as well as the last one. The share of rain days in a twelve-month block (February to
January) runs from 17.8% in 2019-20 (the Bureau's warmest and driest year on record, 2019) to 27.2% in 2022-23
(the La Niña years 2020-2023 hold the most), against 21.5% in the last year. A step of 16 weeks moves the
season by about 3.7 months each time, so the windows start in every calendar month two or three times. Each window
holds 606-669 location-days with 55-202 rain days, 16,484 test rows in all. Why 26 windows and not the nine
folds a random split of this size gets: a 14-day window (the rule on short weather windows) holds only about
630 location-days, so 26 windows keep the test rows (16,484, as many as the 16,457 of the 26 back-to-back
fortnights of the last year shipped from 2026-10-26 to 2026-11-11). On those back-to-back fortnights the
window AUCs varied as much as the earlier 9 windows' (standard deviation 0.04-0.05), so the count of windows
sets how steady the mean is: its standard error was 0.008 against 0.016 for 9 windows spaced six weeks apart
(LightGBM; the correlation of neighbouring windows, 0.24, made it about 0.010) (CC 2026-10-26). No gap: the
label of the last training day is read at 9 am on the first test day, before the first prediction. The history
has a break (no rows from 2016-01-27 to 2017-02-28), before every window, and Sunshine and Evaporation are
missing far more often after it; training from 2017-03 gives ROC AUC 0.842 against 0.847 with the full history
(on the 9 windows shipped until 2026-10-26), so the old years do no harm.
Protocol: a station's next-day row, which carries the label, is in the same test window for 92.1% of the test
rows; each test row is predicted from the training rows and its own features only, and no feature or model
step may use other test rows (CC 2026-11-27).

26 repeat(s) x 1 fold(s) with seed 4267; train 137,157 to 263,940 rows, test 606 to 669 rows. Prediction horizon: 14 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 26 splits</summary>

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 263940 | 622 | 2007-11-01 00:00:00 | 2026-01-16 00:00:00 | 2026-01-17 00:00:00 | 2026-01-30 00:00:00 |
| 1 | 0 | 258901 | 640 | 2007-11-01 00:00:00 | 2025-09-26 00:00:00 | 2025-09-27 00:00:00 | 2025-10-10 00:00:00 |
| 2 | 0 | 253817 | 633 | 2007-11-01 00:00:00 | 2025-06-06 00:00:00 | 2025-06-07 00:00:00 | 2025-06-20 00:00:00 |
| 3 | 0 | 248740 | 625 | 2007-11-01 00:00:00 | 2025-02-14 00:00:00 | 2025-02-15 00:00:00 | 2025-02-28 00:00:00 |
| 4 | 0 | 243747 | 623 | 2007-11-01 00:00:00 | 2024-10-25 00:00:00 | 2024-10-26 00:00:00 | 2024-11-08 00:00:00 |
| 5 | 0 | 238730 | 641 | 2007-11-01 00:00:00 | 2024-07-05 00:00:00 | 2024-07-06 00:00:00 | 2024-07-19 00:00:00 |
| 6 | 0 | 233729 | 625 | 2007-11-01 00:00:00 | 2024-03-15 00:00:00 | 2024-03-16 00:00:00 | 2024-03-29 00:00:00 |
| 7 | 0 | 228777 | 641 | 2007-11-01 00:00:00 | 2023-11-24 00:00:00 | 2023-11-25 00:00:00 | 2023-12-08 00:00:00 |
| 8 | 0 | 223729 | 628 | 2007-11-01 00:00:00 | 2023-08-04 00:00:00 | 2023-08-05 00:00:00 | 2023-08-18 00:00:00 |
| 9 | 0 | 218696 | 612 | 2007-11-01 00:00:00 | 2023-04-14 00:00:00 | 2023-04-15 00:00:00 | 2023-04-28 00:00:00 |
| 10 | 0 | 213746 | 609 | 2007-11-01 00:00:00 | 2022-12-23 00:00:00 | 2022-12-24 00:00:00 | 2023-01-06 00:00:00 |
| 11 | 0 | 208721 | 615 | 2007-11-01 00:00:00 | 2022-09-02 00:00:00 | 2022-09-03 00:00:00 | 2022-09-16 00:00:00 |
| 12 | 0 | 203707 | 617 | 2007-11-01 00:00:00 | 2022-05-13 00:00:00 | 2022-05-14 00:00:00 | 2022-05-27 00:00:00 |
| 13 | 0 | 198800 | 606 | 2007-11-01 00:00:00 | 2022-01-21 00:00:00 | 2022-01-22 00:00:00 | 2022-02-04 00:00:00 |
| 14 | 0 | 193990 | 617 | 2007-11-01 00:00:00 | 2021-10-01 00:00:00 | 2021-10-02 00:00:00 | 2021-10-15 00:00:00 |
| 15 | 0 | 189053 | 606 | 2007-11-01 00:00:00 | 2021-06-11 00:00:00 | 2021-06-12 00:00:00 | 2021-06-25 00:00:00 |
| 16 | 0 | 184058 | 635 | 2007-11-01 00:00:00 | 2021-02-19 00:00:00 | 2021-02-20 00:00:00 | 2021-03-05 00:00:00 |
| 17 | 0 | 179005 | 627 | 2007-11-01 00:00:00 | 2020-10-30 00:00:00 | 2020-10-31 00:00:00 | 2020-11-13 00:00:00 |
| 18 | 0 | 173861 | 664 | 2007-11-01 00:00:00 | 2020-07-10 00:00:00 | 2020-07-11 00:00:00 | 2020-07-24 00:00:00 |
| 19 | 0 | 168710 | 656 | 2007-11-01 00:00:00 | 2020-03-20 00:00:00 | 2020-03-21 00:00:00 | 2020-04-03 00:00:00 |
| 20 | 0 | 163429 | 663 | 2007-11-01 00:00:00 | 2019-11-29 00:00:00 | 2019-11-30 00:00:00 | 2019-12-13 00:00:00 |
| 21 | 0 | 158199 | 660 | 2007-11-01 00:00:00 | 2019-08-09 00:00:00 | 2019-08-10 00:00:00 | 2019-08-23 00:00:00 |
| 22 | 0 | 152958 | 652 | 2007-11-01 00:00:00 | 2019-04-19 00:00:00 | 2019-04-20 00:00:00 | 2019-05-03 00:00:00 |
| 23 | 0 | 147681 | 655 | 2007-11-01 00:00:00 | 2018-12-28 00:00:00 | 2018-12-29 00:00:00 | 2019-01-11 00:00:00 |
| 24 | 0 | 142432 | 669 | 2007-11-01 00:00:00 | 2018-09-07 00:00:00 | 2018-09-08 00:00:00 | 2018-09-21 00:00:00 |
| 25 | 0 | 137157 | 643 | 2007-11-01 00:00:00 | 2018-05-18 00:00:00 | 2018-05-19 00:00:00 | 2018-06-01 00:00:00 |

</details>


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows rain_in_australia`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2026 | 622 | 0.998 | Yes 13.3% (about 83) | Yes 22.0% (about 57,961) | 7.101 | Humidity9am_at_Albury (7.10), Pressure9am_at_NorfolkIsland (6.83), Humidity9am_… |  | 0 |
| 1 | Sep 2025 - Oct 2025 | 640 | 0.979 | Yes 18.0% (about 115) | Yes 21.3% (about 55,159) | 5.933 | Rainfall_at_Newcastle (5.93), Humidity9am_at_Penrith (4.70), Humidity9am_at_New… |  | 0 |
| 2 | Jun 2025 | 633 | 0.959 | Yes 20.7% (about 131) | Yes 21.8% (about 55,218) | 8.818 | Humidity9am_at_CoffsHarbour (8.82), Rainfall_at_Newcastle (6.09), Humidity9am_a… |  | 0 |
| 3 | Feb 2025 | 625 | 0.94 | Yes 10.1% (about 63) | Yes 22.0% (about 54,723) | 6.178 | Rainfall_at_Newcastle (6.18), Humidity9am_at_Newcastle (4.85), Humidity9am_at_B… |  | 0 |
| 4 | Oct 2024 - Nov 2024 | 623 | 0.921 | Yes 12.7% (about 79) | Yes 22.1% (about 53,941) | 6.385 | Rainfall_at_Newcastle (6.38), Humidity9am_at_Newcastle (4.98), Rainfall_at_Rich… |  | 0 |
| 5 | Jul 2024 | 641 | 0.902 | Yes 30.6% (about 196) | Yes 22.2% (about 52,891) | 6.892 | Humidity9am_at_Moree (6.89), Rainfall_at_Newcastle (6.51), Humidity9am_at_Watso… | 1: Rainfall_at_AliceSprings | 0 |
| 6 | Mar 2024 | 625 | 0.883 | Yes 17.0% (about 106) | Yes 21.8% (about 51,011) | 6.756 | Rainfall_at_Newcastle (6.76), Humidity9am_at_Newcastle (5.32), Humidity9am_at_W… |  | 0 |
| 7 | Nov 2023 - Dec 2023 | 641 | 0.865 | Yes 24.6% (about 158) | Yes 22.5% (about 51,532) | 6.939 | Rainfall_at_Newcastle (6.94), Humidity9am_at_Newcastle (5.45), Pressure9am_at_N… |  | 0 |
| 8 | Aug 2023 | 628 | 0.846 | Yes 21.2% (about 133) | Yes 21.7% (about 48,449) | 7.169 | Rainfall_at_Newcastle (7.17), Humidity9am_at_Newcastle (5.63), Pressure9am_at_C… | 1: Rainfall_at_Uluru | 0 |
| 9 | Apr 2023 | 612 | 0.827 | Yes 26.1% (about 160) | Yes 21.6% (about 47,271) | 8.07 | Humidity9am_at_NorahHead (8.07), Rainfall_at_Newcastle (7.47), Humidity9am_at_N… |  | 0 |
| 10 | Dec 2022 - Jan 2023 | 609 | 0.808 | Yes 18.9% (about 115) | Yes 22.1% (about 47,184) | 9.837 | Rainfall_at_BadgerysCreek (9.84), Rainfall_at_Newcastle (7.69), Humidity9am_at_… | 1: Rainfall_at_AliceSprings | 0 |
| 11 | Sep 2022 | 615 | 0.789 | Yes 32.8% (about 202) | Yes 21.9% (about 45,783) | 7.889 | Rainfall_at_Newcastle (7.89), Humidity9am_at_MountGinini (7.05), Humidity9am_at… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 12 | May 2022 | 617 | 0.77 | Yes 27.6% (about 170) | Yes 21.6% (about 43,970) | 8.23 | Rainfall_at_Newcastle (8.23), Humidity9am_at_MountGinini (7.25), Humidity9am_at… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 13 | Jan 2022 - Feb 2022 | 606 | 0.751 | Yes 28.4% (about 172) | Yes 21.4% (about 42,613) | 8.551 | Rainfall_at_Newcastle (8.55), Humidity9am_at_Newcastle (6.78), Pressure9am_at_N… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 14 | Oct 2021 | 617 | 0.733 | Yes 30.1% (about 186) | Yes 21.6% (about 41,970) | 9.01 | Rainfall_at_Newcastle (9.01), Rainfall_at_MountGinini (8.78), Humidity9am_at_Sa… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 15 | Jun 2021 | 606 | 0.715 | Yes 29.9% (about 181) | Yes 21.6% (about 40,807) | 9.382 | Rainfall_at_Newcastle (9.38), Rainfall_at_MountGinini (9.25), Humidity9am_at_Ne… | 1: Rainfall_at_AliceSprings | 0 |
| 16 | Feb 2021 - Mar 2021 | 635 | 0.696 | Yes 18.3% (about 116) | Yes 21.4% (about 39,444) | 6.428 | Pressure9am_at_Moree (6.43), Pressure9am_at_Sale (4.66), Pressure9am_at_Mildura… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 17 | Oct 2020 - Nov 2020 | 627 | 0.677 | Yes 22.8% (about 143) | Yes 21.0% (about 37,636) | 4.927 | Pressure9am_at_Sale (4.93), Humidity9am_at_Moree (4.20), Humidity9am_at_Hobart … | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 18 | Jul 2020 | 664 | 0.657 | Yes 19.4% (about 129) | Yes 21.5% (about 37,389) | 6.716 | Humidity9am_at_WaggaWagga (6.72), Humidity9am_at_Dartmoor (6.18), Humidity9am_a… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 19 | Mar 2020 - Apr 2020 | 656 | 0.638 | Yes 27.0% (about 177) | Yes 21.2% (about 35,767) | 5.406 | Pressure9am_at_Sale (5.41), Humidity9am_at_Penrith (4.90), Humidity9am_at_Launc… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 20 | Nov 2019 - Dec 2019 | 663 | 0.618 | Yes 8.3% (about 55) | Yes 21.1% (about 34,524) | 5.591 | Pressure9am_at_Sale (5.59), Humidity9am_at_Canberra (5.14), Humidity9am_at_More… | 1: Rainfall_at_Uluru | 0 |
| 21 | Aug 2019 | 660 | 0.598 | Yes 19.2% (about 127) | Yes 21.1% (about 33,396) | 5.789 | Pressure9am_at_Sale (5.79), Humidity9am_at_BadgerysCreek (5.02), Humidity9am_at… | 2: Rainfall_at_AliceSprings, Rainfall_at_Uluru | 0 |
| 22 | Apr 2019 - May 2019 | 652 | 0.578 | Yes 18.3% (about 119) | Yes 21.6% (about 33,039) | 10.031 | Rainfall_at_WaggaWagga (10.03), Pressure9am_at_Sale (6.20), Pressure9am_at_More… | 1: Rainfall_at_AliceSprings | 0 |
| 23 | Dec 2018 - Jan 2019 | 655 | 0.558 | Yes 13.6% (about 89) | Yes 21.7% (about 31,988) | 9.852 | Rainfall_at_BadgerysCreek (9.85), Humidity9am_at_BadgerysCreek (8.82), Pressure… |  | 0 |
| 24 | Sep 2018 | 669 | 0.538 | Yes 12.9% (about 86) | Yes 21.5% (about 30,680) | 7.244 | Humidity9am_at_Launceston (7.24), Pressure9am_at_Sale (6.95), Humidity9am_at_Co… |  | 0 |
| 25 | May 2018 - Jun 2018 | 643 | 0.518 | Yes 17.1% (about 110) | Yes 21.7% (about 29,736) | 7.383 | Pressure9am_at_Sale (7.38), Pressure9am_at_Mildura (4.88), Pressure9am_at_Moree… | 1: Rainfall_at_Uluru | 0 |

## Decisions

### 1. Ten columns of day D are recorded inside the label's window and replaced by their values of D-1

BoM reads the rain gauge at 9 am, so RainTomorrow covers 9 am on D to 9 am on D+1. Sunshine, the wind gust and the 3 pm humidity, cloud and pressure are tied more closely to that window than to the rain read at 9 am on D, and MaxTemp covers the same 24 hours as the label. At the prediction point (9 am on D) only their values of D-1 are known.

| index | recorded | ROC AUC for rain to 9 am on D (RainToday) | ROC AUC for rain to 9 am on D+1 (label) | replaced by D-1 |
|---|---|---|---|---|
| MinTemp | 24 h to 9 am on D | 0.537 | 0.556 | False |
| MaxTemp | 24 h from 9 am on D | 0.661 | 0.611 | True |
| Evaporation | 24 h to 9 am on D | 0.662 | 0.593 | False |
| Sunshine | 24 h to midnight on D | 0.733 | 0.805 | True |
| WindGustSpeed | 24 h to midnight on D | 0.597 | 0.65 | True |
| WindSpeed9am | 9 am on D | 0.56 | 0.557 | False |
| WindSpeed3pm | 3 pm on D | 0.548 | 0.552 | True |
| Humidity9am | 9 am on D | 0.757 | 0.685 | False |
| Humidity3pm | 3 pm on D | 0.767 | 0.802 | True |
| Pressure9am | 9 am on D | 0.615 | 0.659 | False |
| Pressure3pm | 3 pm on D | 0.558 | 0.642 | True |
| Cloud9am | 9 am on D | 0.689 | 0.696 | False |
| Cloud3pm | 3 pm on D | 0.67 | 0.746 | True |
| Temp9am | 9 am on D | 0.571 | 0.52 | False |
| Temp3pm | 3 pm on D | 0.665 | 0.635 | True |

### 2. Rows labelled from a reading weeks or months later are dropped

rattle takes RainTomorrow and RISK_MM from the station's next row in the file. Before the periods missing from the file that row is 29-401 days later, and RISK_MM equals its rainfall.

| Date | stations | days_to_next_row | RISK_MM_equals_next_row_rainfall |
|---|---|---|---|
| 2011-03-31 | 46 | 31-31 | 46 of 46 |
| 2012-11-30 | 45 | 32-32 | 45 of 45 |
| 2013-01-31 | 44 | 29-29 | 44 of 44 |
| 2016-01-25 | 9 | 401-401 | 9 of 9 |
| 2016-01-26 | 40 | 400-400 | 40 of 40 |

### 3. Rows whose own 9 am rain reading is missing are dropped

BoM: after a missing reading the next value can be accumulated over several days, so the label of these rows can cover more than 24 hours.

| Rainfall | rows | rain_days | next_reading_median_mm | next_reading_p75_mm |
|---|---|---|---|---|
| 9 am reading on D missing | 2575 | 42.6% | 0.4 | 5.2 |
| 9 am reading on D present | 264742 | 21.8% | 0 | 0.6 |

### 4. 26 two-week test windows, one every 16 weeks over eight years

The source gives no refit cadence; for weather the curators set one to two weeks (climate_model_weather_forecasting). 26 two-week windows hold three times the test rows of 9 windows spaced six weeks apart, which halves the standard error of the mean score (CC 2026-10-26); one every 16 weeks over the eight years that keep half the rows for training, they meet the dry and the wet years and start in every calendar month two or three times (CC 2026-11-11).

| index | windows | first test day | test rows | rain days |
|---|---|---|---|---|
| 14 days, every 16 weeks, 26 windows (shipped) | 26 | 2018-05-19 | 606-669 | 55-202 |
| 14 days, contiguous, 26 windows (2026-10-26 to 2026-11-11) | 26 | 2025-02-01 | 619-642 | 63-222 |
| 14 days, every 6 weeks, 9 windows | 9 | 2025-02-15 | 622-642 | 63-205 |
| 14 days, every 3 weeks, 18 windows | 18 | 2025-01-25 | 622-642 | 63-205 |
| 7 days, every 6 weeks | 9 | 2025-02-22 | 309-322 | 27-100 |
| 1 month, contiguous | 9 | 2025-05-01 | 1,333-1,417 | 192-400 |
| 12 months (train >= 50%) | 7 | 2019-02-01 | 16,044-17,134 | 3,050-4,422 |

### 5. The other locations' 9 am readings a row reads

Rainfall, Pressure9am and Humidity9am of the same day at every other location whose 9 am comes no later than the row's own, under both clock and standard time; a later location is missing. A western row reads every other location, an eastern one only those east of it or in its own zone. Rows by the time zone of their location, and the mean number of other locations with a 9 am rain reading they read.

| time zone of the row | rows | mean_other_locations_read |
|---|---|---|
| Australia/Adelaide | 20593 | 34.8 |
| Australia/Brisbane | 22539 | 31.4 |
| Australia/Darwin | 17442 | 38.2 |
| Australia/Hobart | 11632 | 29.3 |
| Australia/Melbourne | 54656 | 29.7 |
| Australia/Perth | 38736 | 44.9 |
| Australia/Sydney | 93375 | 29.5 |
| Pacific/Norfolk | 5589 | 0 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_feature_missing_in_test`: Decided (Lennart, 2026-11-11): 12 station readings missing in a test fortnight while a station's instrument is offline (curation_comments). Three whole stations also stop reporting (Andrej, 2026-11-27): Katherine on 2019-03-22, Adelaide on 2020-07-30 and Newcastle on 2021-04-15.

## Data checks

### Feature summary

<details>
<summary>Show the table (166 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| WindDir9am | category | 19760 | 7.47 | 16 | N, E, SSE, SE, S, SW, NW, W, NNE, ESE |
| WindGustDir_prev_day | category | 18074 | 6.83 | 16 | W, SE, S, SSW, E, SSE, SW, WSW, N, ENE |
| WindDir3pm_prev_day | category | 11472 | 4.34 | 16 | SE, W, S, WSW, SW, SSE, WNW, SSW, N, ESE |
| Location | category | 0 | 0 | 49 | Canberra, Sydney, Darwin, Hobart, Perth, Brisbane, PerthAirport, Launceston, Me… |
| RainToday | category | 0 | 0 | 2 | No, Yes |
| RainTomorrow | category | 0 | 0 | 2 | No, Yes |
| Date | datetime64\[ns\] | 0 | 0 | 6174 | 2014-08-20 00:00:00, 2014-08-18 00:00:00, 2014-08-31 00:00:00, 2014-12-02 00:00… |
| Humidity9am_at_Katherine | float64 | 246794 | 93.28 | 86 | 70.0, 71.0, 66.0, 69.0, 65.0, 64.0, 72.0, 67.0, 73.0, 74.0 |
| Rainfall_at_Katherine | float64 | 245338 | 92.73 | 152 | 0.0, 0.8, 0.6, 0.2, 0.4, 1.0, 1.2, 6.0, 9.2, 8.0 |
| Humidity9am_at_Witchcliffe | float64 | 233987 | 88.44 | 78 | 99.0, 100.0, 63.0, 64.0, 68.0, 69.0, 65.0, 66.0, 56.0, 70.0 |
| Rainfall_at_Witchcliffe | float64 | 233693 | 88.33 | 202 | 0.0, 0.2, 0.4, 0.6, 1.0, 0.8, 1.2, 1.4, 1.8, 2.0 |
| Pressure9am_at_Witchcliffe | float64 | 233433 | 88.23 | 393 | 1018.0, 1020.2, 1018.1, 1015.8, 1020.1, 1021.0, 1017.8, 1016.9, 1020.5, 1015.9 |
| Rainfall_at_PearceRAAF | float64 | 233351 | 88.2 | 179 | 0.0, 0.2, 0.4, 0.8, 0.6, 1.0, 1.4, 1.2, 1.8, 2.0 |
| Rainfall_at_Walpole | float64 | 233163 | 88.13 | 190 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 1.2, 1.6, 1.8 |
| Humidity9am_at_Albany | float64 | 232781 | 87.99 | 79 | 81.0, 80.0, 84.0, 74.0, 72.0, 73.0, 82.0, 68.0, 87.0, 76.0 |
| Rainfall_at_SalmonGums | float64 | 232365 | 87.83 | 118 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.8, 1.0, 1.2, 1.4, 1.6 |
| Humidity9am_at_SalmonGums | float64 | 232159 | 87.75 | 91 | 59.0, 61.0, 49.0, 56.0, 62.0, 55.0, 66.0, 53.0, 51.0, 52.0 |
| Rainfall_at_Albany | float64 | 232060 | 87.71 | 208 | 0.0, 0.2, 0.4, 0.8, 0.6, 1.2, 1.0, 1.4, 2.0, 2.2 |
| Humidity9am_at_Walpole | float64 | 232013 | 87.7 | 77 | 100.0, 99.0, 69.0, 65.0, 70.0, 71.0, 72.0, 66.0, 67.0, 68.0 |
| Rainfall_at_Perth | float64 | 231878 | 87.65 | 176 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 2.2 |
| Pressure9am_at_Albany | float64 | 231828 | 87.63 | 416 | 1021.7, 1022.3, 1019.5, 1020.5, 1021.0, 1017.2, 1019.8, 1017.8, 1019.1, 1015.6 |
| Pressure9am_at_PerthAirport | float64 | 231798 | 87.62 | 352 | 1016.0, 1013.8, 1017.8, 1016.7, 1013.6, 1015.9, 1017.6, 1014.7, 1014.6, 1018.6 |
| Humidity9am_at_PerthAirport | float64 | 231804 | 87.62 | 92 | 54.0, 45.0, 44.0, 53.0, 52.0, 46.0, 47.0, 48.0, 51.0, 57.0 |
| Rainfall_at_PerthAirport | float64 | 231787 | 87.61 | 171 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 1.2, 1.8, 1.6 |
| Pressure9am_at_Perth | float64 | 231726 | 87.59 | 355 | 1016.8, 1017.3, 1013.7, 1019.2, 1015.7, 1016.1, 1015.0, 1022.0, 1015.4, 1018.1 |
| Humidity9am_at_Perth | float64 | 231741 | 87.59 | 88 | 59.0, 51.0, 50.0, 48.0, 55.0, 58.0, 52.0, 56.0, 57.0, 53.0 |
| Pressure9am_at_Walpole | float64 | 231579 | 87.53 | 412 | 1017.5, 1019.0, 1013.9, 1018.7, 1018.0, 1016.0, 1018.5, 1020.4, 1019.3, 1020.3 |
| Humidity9am_at_PearceRAAF | float64 | 231438 | 87.48 | 90 | 44.0, 48.0, 57.0, 60.0, 45.0, 62.0, 43.0, 49.0, 61.0, 40.0 |
| Pressure9am_at_PearceRAAF | float64 | 231414 | 87.47 | 346 | 1017.3, 1019.5, 1014.4, 1017.5, 1017.4, 1018.6, 1017.0, 1014.5, 1012.8, 1014.0 |
| Pressure9am_at_Katherine | float64 | 220097 | 83.19 | 208 | 1014.4, 1016.2, 1015.5, 1016.5, 1015.9, 1015.3, 1014.8, 1016.9, 1015.7, 1015.6 |
| Rainfall_at_Uluru | float64 | 218806 | 82.7 | 97 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.6, 1.2, 1.0, 1.4, 2.0 |
| Humidity9am_at_Uluru | float64 | 218126 | 82.45 | 96 | 34.0, 29.0, 27.0, 31.0, 24.0, 23.0, 33.0, 35.0, 36.0, 28.0 |
| Pressure9am_at_Uluru | float64 | 218067 | 82.43 | 314 | 1020.3, 1015.2, 1016.4, 1019.6, 1022.4, 1017.7, 1018.5, 1022.0, 1015.8, 1023.9 |
| Rainfall_at_Adelaide | float64 | 217921 | 82.37 | 122 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 1.6, 1.2, 2.0 |
| Pressure9am_at_Adelaide | float64 | 216789 | 81.94 | 368 | 1016.0, 1019.9, 1018.8, 1017.6, 1021.8, 1016.3, 1021.4, 1016.4, 1018.1, 1018.9 |
| Humidity9am_at_Adelaide | float64 | 216761 | 81.93 | 96 | 57.0, 51.0, 55.0, 52.0, 61.0, 64.0, 54.0, 47.0, 56.0, 48.0 |
| Rainfall_at_AliceSprings | float64 | 204532 | 77.31 | 149 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 2.2, 1.2, 1.6 |
| Humidity9am_at_AliceSprings | float64 | 204148 | 77.16 | 100 | 25.0, 29.0, 24.0, 22.0, 23.0, 20.0, 28.0, 27.0, 34.0, 31.0 |
| Pressure9am_at_AliceSprings | float64 | 204116 | 77.15 | 313 | 1021.0, 1019.8, 1022.1, 1022.4, 1016.8, 1019.9, 1023.6, 1020.7, 1021.7, 1022.5 |
| Rainfall_at_Darwin | float64 | 203971 | 77.1 | 334 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.6, 1.2, 1.4, 1.0, 2.6 |
| Pressure9am_at_Darwin | float64 | 203985 | 77.1 | 194 | 1014.6, 1014.1, 1014.7, 1014.3, 1013.1, 1013.9, 1014.8, 1013.3, 1014.5, 1014.9 |
| Humidity9am_at_Darwin | float64 | 203983 | 77.1 | 89 | 73.0, 70.0, 71.0, 67.0, 76.0, 69.0, 77.0, 75.0, 68.0, 74.0 |
| Rainfall_at_Nuriootpa | float64 | 195140 | 73.76 | 162 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.6, 1.2, 2.0, 1.4 |
| Rainfall_at_Woomera | float64 | 194760 | 73.62 | 97 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.2, 1.0, 1.4, 1.8, 1.6 |
| Rainfall_at_MountGambier | float64 | 194666 | 73.58 | 143 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 1.2, 1.6, 1.8 |
| Humidity9am_at_Nuriootpa | float64 | 194502 | 73.52 | 96 | 100.0, 68.0, 97.0, 93.0, 81.0, 63.0, 91.0, 87.0, 69.0, 77.0 |
| Humidity9am_at_Woomera | float64 | 194282 | 73.44 | 99 | 56.0, 58.0, 55.0, 61.0, 50.0, 60.0, 54.0, 57.0, 52.0, 47.0 |
| Pressure9am_at_Woomera | float64 | 194235 | 73.42 | 353 | 1016.5, 1020.2, 1016.9, 1013.1, 1014.8, 1017.6, 1015.1, 1019.6, 1013.7, 1014.6 |
| Pressure9am_at_Nuriootpa | float64 | 194122 | 73.37 | 379 | 1015.7, 1021.2, 1016.3, 1016.2, 1018.6, 1021.4, 1017.5, 1022.6, 1016.5, 1018.2 |
| Pressure9am_at_MountGambier | float64 | 194060 | 73.35 | 435 | 1017.6, 1018.2, 1017.9, 1017.1, 1015.4, 1021.7, 1020.1, 1024.4, 1021.4, 1015.1 |
| Humidity9am_at_MountGambier | float64 | 194060 | 73.35 | 89 | 97.0, 96.0, 93.0, 92.0, 94.0, 89.0, 98.0, 91.0, 95.0, 88.0 |
| Pressure9am_at_Launceston | float64 | 183573 | 69.39 | 421 | 1019.0, 1014.5, 1014.1, 1016.5, 1011.5, 1016.7, 1020.8, 1017.8, 1018.9, 1016.2 |
| Sunshine_prev_day | float64 | 162591 | 61.46 | 146 | 0.0, 11.0, 10.8, 10.7, 10.5, 10.9, 10.0, 10.6, 10.4, 11.1 |
| Evaporation | float64 | 151354 | 57.21 | 392 | 4.0, 8.0, 2.2, 2.0, 2.8, 3.4, 2.4, 2.6, 3.2, 3.0 |
| Pressure9am_at_Sale | float64 | 147675 | 55.82 | 391 | 1015.5, 1017.7, 1021.6, 1019.4, 1021.1, 1018.8, 1022.1, 1017.6, 1016.5, 1016.0 |
| Cloud3pm_prev_day | float64 | 124929 | 47.22 | 9 | 7.0, 8.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 0.0 |
| Cloud9am | float64 | 118428 | 44.76 | 9 | 7.0, 8.0, 1.0, 6.0, 0.0, 2.0, 3.0, 5.0, 4.0 |
| Rainfall_at_Cairns | float64 | 107540 | 40.65 | 361 | 0.0, 0.2, 0.4, 0.6, 1.0, 0.8, 1.2, 1.4, 2.2, 3.2 |
| Rainfall_at_GoldCoast | float64 | 104553 | 39.52 | 282 | 0.0, 0.2, 0.4, 0.6, 0.8, 1.2, 1.0, 2.0, 1.6, 2.2 |
| Humidity9am_at_Newcastle | float64 | 103298 | 39.04 | 81 | 74.0, 73.0, 75.0, 71.0, 81.0, 69.0, 78.0, 65.0, 77.0, 97.0 |

(106 more rows not shown)

</details>

### Target distribution

| RainTomorrow | count | pct |
|---|---|---|
| No | 206778 | 78.16 |
| Yes | 57784 | 21.84 |

### Numeric features

<details>
<summary>Show the table (159 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| MinTemp | 263556 | 12.0856 | 6.43004 | -8.7 | 33.9 |
| Rainfall | 264562 | 2.32935 | 8.55522 | 0 | 474 |
| Evaporation | 113208 | 5.49294 | 4.10891 | 0 | 138.7 |
| WindSpeed9am | 259859 | 14.0328 | 8.82517 | 0 | 87 |
| Humidity9am | 262080 | 69.0177 | 19.3956 | 1 | 100 |
| Pressure9am | 236146 | 1017.72 | 7.10757 | 978.6 | 1042.5 |
| Cloud9am | 146134 | 4.76388 | 2.89701 | 0 | 8 |
| Temp9am | 263620 | 16.9334 | 6.53046 | -6.2 | 41 |
| MaxTemp_prev_day | 263426 | 23.2672 | 7.11929 | -4.1 | 48.9 |
| Sunshine_prev_day | 101971 | 7.63747 | 3.77268 | 0 | 14.5 |
| WindGustSpeed_prev_day | 246671 | 39.9439 | 13.4982 | 2 | 154 |
| WindSpeed3pm_prev_day | 254749 | 18.5424 | 8.68475 | 0 | 87 |
| Humidity3pm_prev_day | 256536 | 51.3703 | 21.0051 | 1 | 100 |
| Pressure3pm_prev_day | 235905 | 1015.3 | 7.04819 | 972 | 1040.3 |
| Cloud3pm_prev_day | 139633 | 4.72627 | 2.77167 | 0 | 8 |
| Temp3pm_prev_day | 257983 | 21.7546 | 6.98799 | -5.1 | 48.2 |
| Rainfall_at_Adelaide | 46641 | 1.40234 | 4.0704 | 0 | 75.2 |
| Rainfall_at_Albany | 32502 | 2.3192 | 5.67823 | 0 | 126.4 |
| Rainfall_at_Albury | 249699 | 1.86818 | 6.25405 | 0 | 132 |
| Rainfall_at_AliceSprings | 60030 | 0.712415 | 4.23674 | 0 | 100.2 |
| Rainfall_at_BadgerysCreek | 241882 | 2.28042 | 8.17818 | 0 | 200 |
| Rainfall_at_Ballarat | 249765 | 1.69342 | 4.74443 | 0 | 95 |
| Rainfall_at_Bendigo | 249422 | 1.49507 | 5.0368 | 0 | 91.8 |
| Rainfall_at_Brisbane | 161573 | 2.30134 | 9.76074 | 0 | 275.2 |
| Rainfall_at_Cairns | 157022 | 4.03577 | 15.8908 | 0 | 474 |
| Rainfall_at_Canberra | 251967 | 1.74064 | 5.60228 | 0 | 87 |
| Rainfall_at_Cobar | 249959 | 1.05832 | 4.32962 | 0 | 68 |
| Rainfall_at_CoffsHarbour | 247462 | 5.12963 | 16.2725 | 0 | 371 |
| Rainfall_at_Dartmoor | 245092 | 2.02003 | 4.54042 | 0 | 73.6 |
| Rainfall_at_Darwin | 60591 | 4.19953 | 13.9127 | 0 | 367.6 |
| Rainfall_at_GoldCoast | 160009 | 3.00549 | 11.0395 | 0 | 307.2 |
| Rainfall_at_Hobart | 251731 | 1.55976 | 4.80264 | 0 | 129.2 |
| Rainfall_at_Katherine | 19224 | 2.73422 | 10.7459 | 0 | 167 |
| Rainfall_at_Launceston | 250740 | 1.8475 | 4.83626 | 0 | 60 |
| Rainfall_at_Melbourne | 223488 | 1.75428 | 4.97454 | 0 | 82.2 |
| Rainfall_at_MelbourneAirport | 250769 | 1.44905 | 4.56473 | 0 | 75.8 |
| Rainfall_at_Mildura | 248205 | 0.801298 | 4.21344 | 0 | 155 |
| Rainfall_at_Moree | 242357 | 1.59248 | 6.63163 | 0 | 150 |
| Rainfall_at_MountGambier | 69896 | 2.00514 | 4.62744 | 0 | 84.6 |
| Rainfall_at_MountGinini | 237400 | 3.25496 | 8.57085 | 0 | 107.6 |
| Rainfall_at_Newcastle | 170703 | 3.11298 | 10.9651 | 0 | 240 |
| Rainfall_at_Nhil | 184839 | 0.99496 | 3.36981 | 0 | 65.6 |
| Rainfall_at_NorahHead | 245451 | 3.608 | 10.3144 | 0 | 129 |
| Rainfall_at_NorfolkIsland | 252469 | 3.185 | 10.294 | 0 | 168.4 |
| Rainfall_at_Nuriootpa | 69422 | 1.22669 | 3.78842 | 0 | 76.6 |
| Rainfall_at_PearceRAAF | 31211 | 1.6524 | 5.09517 | 0 | 66.8 |
| Rainfall_at_Penrith | 247413 | 2.27901 | 8.34538 | 0 | 167 |
| Rainfall_at_Perth | 32684 | 1.86994 | 5.60469 | 0 | 96.2 |
| Rainfall_at_PerthAirport | 32775 | 1.7696 | 5.3901 | 0 | 90.2 |
| Rainfall_at_Portland | 247959 | 2.39161 | 5.08369 | 0 | 72 |
| Rainfall_at_Richmond | 245184 | 2.24699 | 8.16734 | 0 | 181.4 |
| Rainfall_at_Sale | 249393 | 1.53279 | 4.81763 | 0 | 99.2 |
| Rainfall_at_SalmonGums | 32197 | 0.891878 | 3.16046 | 0 | 55.4 |
| Rainfall_at_Sydney | 251896 | 3.52866 | 10.7158 | 0 | 164.8 |
| Rainfall_at_SydneyAirport | 250109 | 3.14866 | 9.97526 | 0 | 161 |
| Rainfall_at_Townsville | 161821 | 2.15058 | 12.4363 | 0 | 301.4 |
| Rainfall_at_Tuggeranong | 249237 | 1.99941 | 6.92297 | 0 | 93 |
| Rainfall_at_Uluru | 45756 | 0.522139 | 3.05239 | 0 | 65 |
| Rainfall_at_WaggaWagga | 238317 | 1.67114 | 5.60406 | 0 | 110.8 |
| Rainfall_at_Walpole | 31399 | 2.93155 | 6.46767 | 0 | 93.2 |

(99 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (29 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Date | 1 | 2014-08-20 00:00:00 | 49 | 0.02 |
| Date | 2 | 2014-08-18 00:00:00 | 49 | 0.02 |
| Date | 3 | 2014-08-31 00:00:00 | 49 | 0.02 |
| Date | 4 | 2014-12-02 00:00:00 | 49 | 0.02 |
| Date | 5 | 2014-12-01 00:00:00 | 49 | 0.02 |
| Location | 1 | Canberra | 6136 | 2.32 |
| Location | 2 | Sydney | 6042 | 2.28 |
| Location | 3 | Darwin | 5929 | 2.24 |
| Location | 4 | Hobart | 5889 | 2.23 |
| Location | 5 | Perth | 5883 | 2.22 |
| RainToday | 1 | No | 206360 | 78 |
| RainToday | 2 | Yes | 58202 | 22 |
| RainTomorrow | 1 | No | 206778 | 78.16 |
| RainTomorrow | 2 | Yes | 57784 | 21.84 |
| WindDir3pm_prev_day | 1 | SE | 18864 | 7.13 |
| WindDir3pm_prev_day | 2 | W | 17971 | 6.79 |
| WindDir3pm_prev_day | 3 | S | 17768 | 6.72 |
| WindDir3pm_prev_day | 4 | WSW | 16983 | 6.42 |
| WindDir3pm_prev_day | 5 | SW | 16463 | 6.22 |
| WindDir9am | 1 | N | 20449 | 7.73 |
| WindDir9am | 2 | &lt;NA> | 19760 | 7.47 |
| WindDir9am | 3 | E | 17135 | 6.48 |
| WindDir9am | 4 | SSE | 16972 | 6.42 |
| WindDir9am | 5 | SE | 16967 | 6.41 |
| WindGustDir_prev_day | 1 | &lt;NA> | 18074 | 6.83 |
| WindGustDir_prev_day | 2 | W | 17907 | 6.77 |
| WindGustDir_prev_day | 3 | SE | 17196 | 6.5 |
| WindGustDir_prev_day | 4 | S | 17074 | 6.45 |
| WindGustDir_prev_day | 5 | SSW | 16915 | 6.39 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27285-62b3-7d93-8c88-cce343630053 |
| checksum | v2:cda18ffa06d011e4b7207c4327ee1189d6730316189fb7955710ef586e5a9a99 |
| built_at | 2026-12-14T03:08:26+00:00 |
| path | rain_in_australia/01a27285-62b3-7d93-8c88-cce343630053 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
