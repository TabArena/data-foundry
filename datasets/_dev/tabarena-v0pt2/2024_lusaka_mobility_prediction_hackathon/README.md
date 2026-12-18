---
report_format: data-foundry-report-v2
unique_name: 2024_lusaka_mobility_prediction_hackathon
container_format: 2
checksum: v2:4f08b364284c02431bbbec34ef46208f022ccad737df35417323bf324d20c3e8
build:
  uuid: 01a2727d-93da-748b-b46b-b21595e5d368
  checksum: v2:4f08b364284c02431bbbec34ef46208f022ccad737df35417323bf324d20c3e8
  built_at: '2026-12-14T02:59:24+00:00'
  path: 2024_lusaka_mobility_prediction_hackathon/01a2727d-93da-748b-b46b-b21595e5d368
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
  n_rows: 110336
  n_features: 9
  dtypes:
    category: 1
    datetime64[ns]: 1
    float64: 8
  n_test_dataset_rows: null
task:
  target: Target
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: trip_start
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: days
  reason: 'A model is refit every day, a cadence an operator can run; the source names
    none.

    The days run from 03:00 because the file ends at 02:09 on 1 February: a midnight
    boundary would leave the

    newest 70 trips outside every window, and the newest window must hold the newest
    rows. The newest window covers

    23 hours for the same reason; the missing hour is the end of the file, not a censored
    label. Each training

    side uses all earlier trips starting at least one day before its test start; every
    kept trip lasts at most 3

    hours (the longest 175 minutes), so training trips finish before each test-start/refit
    time. Subsequent label

    reporting delay and original cohort extraction/follow-up timing are undocumented.
    The test windows hold 3,223

    to 4,444 trips and the training sides 73,465 to 103,313 (a training share of 0.666
    to 0.936, far above the

    half-data floor), so the check has no count warning. No performance was used to
    choose windows. Each weekday is

    tested at least once (Monday and Tuesday twice); trips are shorter on all five
    Sundays (11.1 to 12.1 minutes on

    average, against 13.7 to 14.7 on other days), a weekly pattern, not drift. Earlier
    figures of this dataset on

    three four-day windows (RMSE, tail shares) were measured on those windows and
    not repeated on these.

    Missing starts, trips ending within 100 m of their start, trips over 3 hours and
    trips faster than 120 km/h in

    a straight line are excluded; other rows, target units and dates are preserved.'
  n_train:
    min: 73465
    max: 103313
  n_test:
    min: 3223
    max: 4444
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted: {}
decisions:
- Rows dropped before the split
- Source dates, weather 3 hours before the start hour, and the duration-label gap
---

# 2024_lusaka_mobility_prediction_hackathon

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `Target`, scored with `rmse` on temporal splits by `trip_start`. 110,336 rows and 9 features. Source: Zindi (2024).

Built as `01a2727d-93da-748b-b46b-b21595e5d368` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How many minutes will an individual Yango trip in Lusaka take?

**Use case.** At pickup, when the driver starts the ride, a ride-hailing app estimates the minutes to the destination to show the passenger an arrival time. A model is refit every day using completed earlier trips.

**One row.** One labeled trip from the 2024 Lusaka challenge's participant mirror: 110,336 trips with start times that end at least 100 m from their start, last at most 3 hours and imply at most 120 km/h in a straight line. The files record January 2023 and early February, despite the source description saying January 2024.

**Predicted.** The actual trip duration in minutes, unchanged from the source target.

**Known at prediction time.** Retained inputs are start time, masked endpoints, original-point straight-line distance and the weather stamped 3 hours before the start hour, earlier than the start whether the weather clock is local or UTC. Endpoints stand in for requested locations; destination capture and weather publication timing are unverified, so departure-time availability is an assumption.

**What the test data stands for.** Nine one-day periods, each running from 03:00 to 03:00, from January 23 to January 31 on the recorded 2023 calendar. Training contains trips starting at least one day before each period.

**Our changes to the source.** Remove actual traveled distance, trip ID and duplicate date; exclude 21 trips without start times, 2,364 that end within 100 m of their start, 20 over 3 hours (not closed in the app) and 19 faster than 120 km/h in a straight line; replace random-row evaluation with daily chronological windows and lag the weather by 3 hours.

> **Use case fit: approximate (a stand-in with a known gap).** No routing-engine route or ETA ships, so the estimate rests on geometry, time and weather alone. Recorded destination and straight-line distance stand in for the planned route endpoints. Their capture time and weather publication latency are undocumented, and the weather clock is only inferred from the data. The sample year conflicts with its description, and only a participant copy was accessible.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/2024_lusaka_mobility_prediction_hackathon.md`](../../../../curation/records/2024_lusaka_mobility_prediction_hackathon.md)
- The original source: <https://zindi.world/competitions/2024-lusaka-mobility-prediction-hackathon>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/2024_lusaka_mobility_prediction_hackathon/`. To get them:

```text
The first publisher is Yango's 2024 Lusaka challenge on Zindi. Original downloads require access unavailable
to this session. We use the public participant copy Mwandamena/yango-hackathon, pinned at commit
2fa7817be0740ea1739143ea6e61a28d6cf1462d. Its training, test and weather file sizes match the organizer
listing's rounded sizes (15.6 MB, 6.4 MB, 49 KB); byte identity with the organizer files is unverified. Only Train.csv and Lusaka_weather.csv are read.

mkdir -p local-data-warehouse/2024_lusaka_mobility_prediction_hackathon/2fa7817be0740ea1739143ea6e61a28d6cf1462d
curl --fail --location https://raw.githubusercontent.com/Mwandamena/yango-hackathon/2fa7817be0740ea1739143ea6e61a28d6cf1462d/data/Train.csv -o local-data-warehouse/2024_lusaka_mobility_prediction_hackathon/2fa7817be0740ea1739143ea6e61a28d6cf1462d/Train.csv
curl --fail --location https://raw.githubusercontent.com/Mwandamena/yango-hackathon/2fa7817be0740ea1739143ea6e61a28d6cf1462d/data/Lusaka_weather.csv -o local-data-warehouse/2024_lusaka_mobility_prediction_hackathon/2fa7817be0740ea1739143ea6e61a28d6cf1462d/Lusaka_weather.csv

The original competition/reuse restrictions remain separate from this copy's technical accessibility.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/2024_lusaka_mobility_prediction_hackathon   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/2024_lusaka_mobility_prediction_hackathon   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Zindi: https://zindi.world/competitions/2024-lusaka-mobility-prediction-hackathon |
| year | 2024 |
| domain | industry & manufacturing |
| license | Zindi Competition Rules (Yango private property) |
| data_tags | Non-IID, Temporal, Spatial, Anonymized |
| reference | yango2024lusaka |
| rows x columns | 110,336 x 10 |
| task.target | Target |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | trip_start |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | Root Mean Squared Error |
| reference | https://zindi.world/competitions/2024-lusaka-mobility-prediction-hackathon#evaluation |
| definition | Square root of mean squared error on trip duration in minutes; identity target transform. |

<details>
<summary>Feature types: 1 categorical, 0 string, 1 datetime</summary>

- categorical (1): `precipitation_type`
- string (0): none
- datetime (1): `trip_start`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{yango2024lusaka,
  author = {{Yango} and {Zindi}},
  title = {2024 Lusaka Mobility Prediction Hackathon},
  year = {2024},
  howpublished = {\url{https://zindi.world/competitions/2024-lusaka-mobility-prediction-hackathon}},
  note = {Trip-duration competition; participant download copy pinned separately}
}
```

</details>

## Sample rows

The first 5 of 110,336 rows of the final frame (the oldest rows: the frame is sorted by `trip_start`). Cells are cut at 40 characters.

| Target | origin_lat | origin_lon | destination_lat | destination_lon | str_distance_km | trip_start | precipitation_type | prev_hour_precipitation_mm | temperature_C |
|---|---|---|---|---|---|---|---|---|---|
| 25.7 | -15.4568 | 28.3515 | -15.4431 | 28.305 | 5.189 | 2023-01-01 02:03:12 | nan | nan | nan |
| 10.2 | -15.4171 | 28.3141 | -15.4467 | 28.32 | 3.332 | 2023-01-01 02:03:38 | nan | nan | nan |
| 7.95 | -15.3796 | 28.3901 | -15.3691 | 28.3777 | 1.747 | 2023-01-01 02:04:41 | nan | nan | nan |
| 9.53 | -15.4604 | 28.289 | -15.4721 | 28.2821 | 1.553 | 2023-01-01 02:05:11 | nan | nan | nan |
| 22.2 | -15.3976 | 28.3092 | -15.4535 | 28.345 | 7.378 | 2023-01-01 02:05:58 | nan | nan | nan |

## Curation notes

We start with Train.csv and Lusaka_weather.csv from the participant mirror pinned in download_description.

- Prediction point: trip start, to estimate minutes to the destination. Actual traveled distance is removed because it is measured over the completed trip. The inspected participant-copy starter includes it; that is not evidence it exists at departure (USE-3, LEAK-10).
- Endpoint approximation: the source says endpoint coordinates are geomasked and straight-line distance uses the original points. It does not state when the destination was captured. Recorded destination and straight-line distance stand in for the requested destination, as in the NYC taxi precedent; direct prospective availability is not certified. The recorded end means two things: in some trips the realised drop-off (the round trips dropped below), in others a requested destination the rider did not reach (1,756 kept trips, 1.6%, drove under 0.9 times the straight line, 290 under 0.5 times). Where it is the drop-off, the destination and `str_distance_km` carry some post-trip location. These rows stay: a filter on the driven distance would select rows on the outcome (USE-3, LEAK-1). No routing-engine route or ETA ships (USE-8).
- Cohort and provenance: the source describes January 2024, while the pinned trip timestamps run from 2023-01-01 to early 2023-02-01 and the weather and inspected participant-copy starter notebook identify January 2023. We preserve the supplied dates and publication year 2024; no calendar shift or original-byte equality is asserted. Only labeled Train.csv is used; competition test labels are not available.
- Rows: drop the 21 missing start timestamps, which cannot be assigned honestly to chronological windows. The source already removed very short trips using an unspecified threshold; that selection cannot be undone.
- We drop the 2,364 trips (2.1% of the 112,739 with a start; 1.3 to 2.9% on every day) whose straight-line distance from start to end is under 0.1 km (Lennart, 2026-11-04: "drop them, this is not a relevant prediction goal here imo"; USE-7, the 100 m radius of nyc_taxi_trip_duration_1m and pkdd_15_taxi_trip_time_prediction_ii_1m): nobody books a ride to their own pickup point, so these rows lack the destination the ETA acts on. The cut is on the recorded endpoint, which for these rows is not a booked destination, not on the target, and exact although the coordinates are masked, because the source computes `str_distance_km` from the original points. These trips are not short: median 22.1 minutes against 10.8 for the others, 93% over 5 minutes, median travelled distance 4.5 km (round trips), and they held 16% of the target's squared spread. 110,375 trips remained after this cut, with complete positive targets.
- Features: drop trip_id and the duplicate day-only start column. Keep coordinates and straight-line kilometers numeric; no route-distance or speed feature is calculated. Durations are kept as published; the two cuts below drop rows, they change no value.
- CC (2026-11-05, Lennart): drop the 20 trips over 3 hours as not closed in the app (CLEAN-11, then CLEAN-15; as pkdd_15_taxi_trip_time_prediction_ii_1m's meter left running, `MAX_TRAVEL_TIME_S`, and nyc_taxi_trip_duration_1m's 3 h cap). The longest lasted 788 minutes for 20.2 km driven and 1.1 km in a straight line (1.5 km/h), and two ran at 0.3 km/h for 240 and 304 minutes. The source does not say how a trip is closed, so the impossibility rests on these values. The 20 held 11.8% of the target's squared spread, and 8 were test rows: the 788-minute trip alone held 21% of a constant prediction's squared error in the four-day window from 2023-01-25 (the windows are one day long since 2026-11-27). The longest kept trip lasts 175 minutes.
- CC (2026-11-05, Lennart): drop the 19 trips faster than 120 km/h in a straight line from start to end (CLEAN-11, then CLEAN-15; as pkdd's GPS jumps, `MAX_STRAIGHT_LINE_KMH`). The source computes the straight line from the unmasked points, so the speed is exact and the duration or the endpoint is wrong: 10 exceed 150 km/h, the fastest 416 km/h (8.9 km in 1.3 minutes). sendy_logistics_challenge treats its fast legs by their late pickup mark, which shows in the inputs (the wait at the pickup): since 2026-11-05 it drops its legs of 60 s or less, which takes 723 of its 803 legs over 120 km/h, and the 80 longer ones stay; here neither these trips nor the unclosed ones leave a mark in the inputs. They held under 0.1% of the squared spread; 4 were test rows. The two cuts share no trip: 110,336 trips remain.
- CC (2026-11-05, Lennart): a trip gets the exact hourly weather record stamped floor(trip_start) - 3 hours (LEAK-10, EV-2: a measurement on the data outranks the dictionary). The dictionary calls both clocks local, but the weather's own daily curve fits UTC stamps (Lusaka is UTC+2): mean temperature is flat at stamps 02 to 04, rises 1.09 °C at 05, about 50 minutes before the 05:50 sunrise, and peaks at 12 to 13, solar noon on a local clock but the usual 14 to 15 on a UTC one; the trip file also spans a calendar month in UTC (02:03 local on 1 January to 02:09 local on 1 February). With the 3-hour lag the row is that of the hour before the start hour on a UTC clock and of 3 hours before on a local one, so it precedes the start either way. The lag costs no measured skill: each weather column alone scores about 0, and hourly trip pace correlates with precipitation between -0.019 and 0.023 at every shift from -4 to +4 hours. It is not a verified publication delay. The 175 trips that start on 1 January before 03:00 have no weather row that early and keep missing weather; no future fill or date/year correction is used. The weather's row counter/date/time are join metadata, not predictors; precipitation type is categorical.
- Metric: source RMSE on actual minutes, with identity target transform (MET-4). No logarithm is introduced, and the only rows cut on the target are the impossible ones above. The score still leans on a few rows (MET-2): the largest 1% of an untuned LightGBM's errors hold 43 to 53% of its squared error, and trips over 120 minutes hold 7.9%, 6.3% and 12.0% of the squared deviation of the four-day windows from 2023-01-21, 2023-01-25 and 2023-01-29 (one fit per window, 3 windows); no single trip holds over 2% of a window's constant-prediction squared error. These figures were measured on the four-day windows used until 2026-11-27 and were not measured again on the one-day windows.
- CC (2026-11-05, Lennart): the declared metric (RMSE on minutes, the source's) is checked and stays as declared.
- Split: nine chronological one-day windows (a daily refit, from 03:00 to 03:00 on 23 to 31 January) with a one-day training gap (Andrej, 2026-11-27: "Nine one-day windows (23 to 31 January, days from 03:00), gap 1 day."). Until then the dataset shipped three four-day windows, a cadence the source does not name and that left the count of windows at three against a target of nine. Every kept trip lasts at most 3 hours (the longest 175 minutes), so the gap puts observed training trip ends before refit; reporting delay beyond trip completion is not known. The participant copy's train/test files interpolate throughout the same month; our evaluation instead tests later trips.
- Curator decision (2026-10-29, Myunghwan): "approximate version is fine." Accept the documented endpoint and earlier-hour weather stand-ins; capture/publication and reporting timing remain unverified rather than certified by acceptance.
- Source/calendar decision (2026-10-29, Myunghwan): "if timestamps between trips and weather algined, it's ok. this is the source we have to live with." The supplied trip/weather calendars align in 2023, with an exact preceding-hour match for 110,352 of the kept rides and 23 out-of-coverage rides retaining missing weather (superseded 2026-11-05: with the 3-hour lag and the two cuts, 110,161 of the 110,336 rides have a weather row; the 175 without one start on 1 January before 03:00). Preserve the supplied dates and identified participant copy; organizer-original equality, actual timezone and the reason for the 2024 narrative remain unverified.
- Scope: one released city/month, with masked locations and uncertain endpoint timing. The newest test window ends at the last recorded trip, 02:09 on 1 February, so it covers 23 hours of its day; the missing hour is the end of the file, not a censored label. This does not establish all-season, other-city or longer-horizon deployment performance, and each window is one day of 3,223 to 4,444 trips, so a single window's score is noisy.

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 day, starting at 2023-01-31 03:00:00, 2023-01-30 03:00:00, 2023-01-29 03:00:00, 2023-01-28 03:00:00, 2023-01-27 03:00:00, 2023-01-26 03:00:00, 2023-01-25 03:00:00, 2023-01-24 03:00:00, 2023-01-23 03:00:00, newest first; train is all earlier data up to a gap of 1 days. The test windows by `trip_start`, as listed: 2023-01-31 to 2023-02-01 (3,558 test, 103,313 train rows); 2023-01-30 to 2023-01-31 (3,465 test, 99,426 train rows); 2023-01-29 to 2023-01-30 (3,887 test, 95,144 train rows); 2023-01-28 to 2023-01-29 (4,282 test, 90,700 train rows); 2023-01-27 to 2023-01-28 (4,444 test, 87,074 train rows); 2023-01-26 to 2023-01-27 (3,626 test, 83,211 train rows); 2023-01-25 to 2023-01-26 (3,863 test, 79,954 train rows); 2023-01-24 to 2023-01-25 (3,257 test, 76,731 train rows); 2023-01-23 to 2023-01-24 (3,223 test, 73,465 train rows).

A model is refit every day, a cadence an operator can run; the source names none.
The days run from 03:00 because the file ends at 02:09 on 1 February: a midnight boundary would leave the
newest 70 trips outside every window, and the newest window must hold the newest rows. The newest window covers
23 hours for the same reason; the missing hour is the end of the file, not a censored label. Each training
side uses all earlier trips starting at least one day before its test start; every kept trip lasts at most 3
hours (the longest 175 minutes), so training trips finish before each test-start/refit time. Subsequent label
reporting delay and original cohort extraction/follow-up timing are undocumented. The test windows hold 3,223
to 4,444 trips and the training sides 73,465 to 103,313 (a training share of 0.666 to 0.936, far above the
half-data floor), so the check has no count warning. No performance was used to choose windows. Each weekday is
tested at least once (Monday and Tuesday twice); trips are shorter on all five Sundays (11.1 to 12.1 minutes on
average, against 13.7 to 14.7 on other days), a weekly pattern, not drift. Earlier figures of this dataset on
three four-day windows (RMSE, tail shares) were measured on those windows and not repeated on these.
Missing starts, trips ending within 100 m of their start, trips over 3 hours and trips faster than 120 km/h in
a straight line are excluded; other rows, target units and dates are preserved.

9 repeat(s) x 1 fold(s) with seed 4267; train 73,465 to 103,313 rows, test 3,223 to 4,444 rows. Prediction horizon: 1 days. Gap between train and test: 1 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 103313 | 3558 | 2023-01-01 02:03:12 | 2023-01-30 02:59:55 | 2023-01-31 03:00:21 | 2023-02-01 02:09:45 |
| 1 | 0 | 99426 | 3465 | 2023-01-01 02:03:12 | 2023-01-29 02:57:10 | 2023-01-30 03:01:13 | 2023-01-31 02:59:32 |
| 2 | 0 | 95144 | 3887 | 2023-01-01 02:03:12 | 2023-01-28 02:59:16 | 2023-01-29 03:00:33 | 2023-01-30 02:59:55 |
| 3 | 0 | 90700 | 4282 | 2023-01-01 02:03:12 | 2023-01-27 02:56:09 | 2023-01-28 03:00:18 | 2023-01-29 02:57:10 |
| 4 | 0 | 87074 | 4444 | 2023-01-01 02:03:12 | 2023-01-26 02:58:55 | 2023-01-27 03:01:28 | 2023-01-28 02:59:16 |
| 5 | 0 | 83211 | 3626 | 2023-01-01 02:03:12 | 2023-01-25 02:54:11 | 2023-01-26 03:00:50 | 2023-01-27 02:56:09 |
| 6 | 0 | 79954 | 3863 | 2023-01-01 02:03:12 | 2023-01-24 02:58:49 | 2023-01-25 03:11:57 | 2023-01-26 02:58:55 |
| 7 | 0 | 76731 | 3257 | 2023-01-01 02:03:12 | 2023-01-23 02:59:42 | 2023-01-24 03:04:00 | 2023-01-25 02:54:11 |
| 8 | 0 | 73465 | 3223 | 2023-01-01 02:03:12 | 2023-01-22 02:58:36 | 2023-01-23 03:01:36 | 2023-01-24 02:58:49 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows 2024_lusaka_mobility_prediction_hackathon`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2023 - Feb 2023 | Tue, Wed | 3558 | 0.936 | mean 14.25, median 11.12, p10 4.83, p90 27.07 | mean 13.83, median 10.78, p10 4.65, p90 25.9 | 1.446 | temperature_C (1.45), prev_hour_precipitation_mm (1.02), precipitation_type (0.… | 0 |
| 1 | Jan 2023 | Mon, Tue | 3465 | 0.901 | mean 15.11, median 11.48, p10 4.8, p90 29.33 | mean 13.79, median 10.87, p10 4.63, p90 26.07 | 2.604 | prev_hour_precipitation_mm (2.60), temperature_C (1.34), precipitation_type (1.… | 0 |
| 2 | Jan 2023 | Mon, Sun | 3887 | 0.862 | mean 11.22, median 9.2, p10 4.22, p90 20.08 | mean 13.71, median 10.8, p10 4.6, p90 25.73 | 4.446 | prev_hour_precipitation_mm (4.45), precipitation_type (1.68), temperature_C (1.… | 0 |
| 3 | Jan 2023 | Sat, Sun | 4282 | 0.822 | mean 14.09, median 10.81, p10 4.47, p90 27.2 | mean 13.73, median 10.85, p10 4.63, p90 25.68 | 1.975 | temperature_C (1.98), prev_hour_precipitation_mm (1.67), origin_lat (0.02) | 0 |
| 4 | Jan 2023 | Fri, Sat | 4444 | 0.789 | mean 14.33, median 11.35, p10 4.73, p90 26.38 | mean 13.72, median 10.65, p10 4.57, p90 25.92 | 3.187 | temperature_C (3.19), prev_hour_precipitation_mm (1.70), precipitation_type (0.… | 0 |
| 5 | Jan 2023 | Thu, Fri | 3626 | 0.754 | mean 14.48, median 10.98, p10 4.83, p90 27.7 | mean 13.7, median 10.74, p10 4.55, p90 25.78 | 4.093 | prev_hour_precipitation_mm (4.09), temperature_C (1.55), precipitation_type (0.… | 0 |
| 6 | Jan 2023 | Wed, Thu | 3863 | 0.725 | mean 14.44, median 11.27, p10 4.55, p90 27.53 | mean 13.7, median 10.78, p10 4.68, p90 25.73 | 2.544 | temperature_C (2.54), prev_hour_precipitation_mm (0.99), precipitation_type (0.… | 0 |
| 7 | Jan 2023 | Tue, Wed | 3257 | 0.695 | mean 14.07, median 10.98, p10 4.792, p90 27.19 | mean 13.71, median 10.73, p10 4.65, p90 25.87 | 1.17 | temperature_C (1.17), prev_hour_precipitation_mm (0.64), destination_lat (0.02) | 0 |
| 8 | Jan 2023 | Mon, Tue | 3223 | 0.666 | mean 14.55, median 11.17, p10 5, p90 26.67 | mean 13.58, median 10.68, p10 4.65, p90 25.25 | 2.186 | prev_hour_precipitation_mm (2.19), temperature_C (1.71), precipitation_type (0.… | 0 |

## Decisions

### 1. Rows dropped before the split

A trip without a start cannot be placed in a window; one ending within 100 m of its start has no destination a passenger would book; one over 3 hours was not closed in the app, and one faster than 120 km/h in a straight line has a wrong duration or endpoint (both as pkdd). The two last cuts share no trip.

| rows dropped | dropped | left |
|---|---|---|
| (labeled raw rows) | 0 | 112760 |
| no start time (no chronological window) | 21 | 112739 |
| straight line from start to end under 0.1 km (no destination a passenger would … | 2364 | 110375 |
| trip over 3 h (not closed in the app) | 20 | 110355 |
| straight line from start to end faster than 120 km/h (wrong duration or endpoin… | 19 | 110336 |

### 2. Source dates, weather 3 hours before the start hour, and the duration-label gap

Dates are preserved despite the description's 2024 claim. The weather row is stamped 3 hours before the start hour, earlier than the start on a local or a UTC clock; the one-day gap exceeds the longest kept trip.

| quantity | value |
|---|---|
| first kept start | 2023-01-01 02:03:12 |
| last kept start | 2023-02-01 02:09:45 |
| trips without a weather row 3 h before the start hour | 175 |
| maximum trip minutes | 175.32 |
| gap minutes | 1440 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `precipitation_type` (r1f0 8.73% of the train rows other than Rain, 51.46% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| precipitation_type | category | 175 | 0.16 | 2 | Rain, No precipitation |
| trip_start | datetime64\[ns\] | 0 | 0 | 107506 | 2023-01-09 12:02:57, 2023-01-10 12:05:36, 2023-01-03 19:16:06, 2023-01-27 17:36… |
| prev_hour_precipitation_mm | float64 | 175 | 0.16 | 530 | 0.0, 0.0005, 0.0553, 0.001, 0.0372, 0.0381, 0.0176, 0.0434, 0.1731, 0.0029 |
| temperature_C | float64 | 175 | 0.16 | 472 | 24.17, 23.49, 20.34, 21.59, 22.25, 24.71, 24.57, 20.48, 24.34, 25.0 |
| origin_lat | float64 | 0 | 0 | 110336 | -15.3739, -15.4479, -15.4164, -15.4216, -15.3906, -15.4081, -15.4086, -15.3829,… |
| origin_lon | float64 | 0 | 0 | 110336 | 28.3608, 28.3274, 28.2816, 28.2861, 28.3965, 28.3544, 28.3378, 28.2631, 28.3016… |
| destination_lat | float64 | 0 | 0 | 110336 | -15.3668, -15.4587, -15.422, -15.4195, -15.3924, -15.4032, -15.4038, -15.383, -… |
| destination_lon | float64 | 0 | 0 | 110336 | 28.3795, 28.3202, 28.2864, 28.2935, 28.3889, 28.3474, 28.3308, 28.2568, 28.3104… |
| str_distance_km | float64 | 0 | 0 | 9701 | 1.148, 1.271, 1.108, 1.247, 1.202, 1.088, 0.862, 0.973, 1.102, 1.241 |
| Target | float64 | 0 | 0 | 3998 | 6.95, 7.7, 7.08, 6.1, 8.63, 7.48, 6.45, 6.4, 8.43, 8.02 |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 3.362 | 0.103 | 122.143 | 0.455 | log | 799789 | 753792 | lognormal |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| origin_lat | 110336 | -15.4166 | 0.0302755 | -15.5152 | -15.3222 |
| origin_lon | 110336 | 28.3117 | 0.0352267 | 28.2172 | 28.4721 |
| destination_lat | 110336 | -15.4164 | 0.0321725 | -15.5175 | -15.3188 |
| destination_lon | 110336 | 28.3128 | 0.036395 | 28.2021 | 28.475 |
| str_distance_km | 110336 | 2.65842 | 2.03992 | 0.1 | 21.619 |
| Target | 110336 | 13.7533 | 11.0519 | 1.02 | 175.32 |
| prev_hour_precipitation_mm | 110161 | 0.744064 | 1.43257 | 0 | 11.7807 |
| temperature_C | 110161 | 22.312 | 2.51857 | 17.29 | 28.45 |

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| precipitation_type | 1 | Rain | 96628 | 87.58 |
| precipitation_type | 2 | No precipitation | 13533 | 12.27 |
| precipitation_type | 3 | &lt;NA> | 175 | 0.16 |
| trip_start | 1 | 2023-01-09 12:02:57 | 3 | 0 |
| trip_start | 2 | 2023-01-10 12:05:36 | 3 | 0 |
| trip_start | 3 | 2023-01-03 19:16:06 | 3 | 0 |
| trip_start | 4 | 2023-01-27 17:36:17 | 3 | 0 |
| trip_start | 5 | 2023-01-14 11:24:27 | 3 | 0 |

## Build

| field | value |
|---|---|
| uuid | 01a2727d-93da-748b-b46b-b21595e5d368 |
| checksum | v2:4f08b364284c02431bbbec34ef46208f022ccad737df35417323bf324d20c3e8 |
| built_at | 2026-12-14T02:59:24+00:00 |
| path | 2024_lusaka_mobility_prediction_hackathon/01a2727d-93da-748b-b46b-b21595e5d368 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
