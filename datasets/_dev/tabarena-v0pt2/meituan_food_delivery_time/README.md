---
report_format: data-foundry-report-v2
unique_name: meituan_food_delivery_time
container_format: 2
checksum: v2:7fa799e39ddabc77032c88824cb47b144a6ab3eb344bdcc9768a226f4d73f7e5
build:
  uuid: 01a1c240-670c-7619-accd-dcfb6e721d9c
  checksum: v2:1c8113474925271ced300ea5c8142a758859f26f0fc76c69aa8306cf3a03c594
  built_at: '2026-11-09T21:39:28+00:00'
  path: meituan_food_delivery_time/01a1c240-670c-7619-accd-dcfb6e721d9c
  data_foundry_version: 0.0.5
  git_sha: 3762163ad5c46702e89e5c9e4b7d51badc5395bb
  libraries:
    python: 3.12.3
    pandas: 3.1.0
    numpy: 2.5.4
    pyarrow: 26.0.0
    scikit-learn: 1.7.2
    polars: 2.0.0
build_stale: true
data:
  n_rows: 568545
  n_features: 15
  dtypes:
    category: 5
    datetime64[ns]: 1
    float64: 4
    int64: 6
  n_test_dataset_rows: null
task:
  target: remaining_minutes
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: accepted_at
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: days
  time_gap: 3
  time_gap_unit: hours
  reason: 'Leaf: L-ORDER.windows (dated event log, cases after the data: windows on
    the acceptance time, the gap by the

    gap rules). The source is silent on the horizon, the refit cadence and any deployment
    delay: a nightly refit

    that predicts the next local acceptance day is assumed. Gap: 3 hours, signed off
    by the curator (2026-11-24,

    Andrej): a refit cannot serve at the moment its data ends, since the data must
    be extracted and the model

    trained with per-split tuning and rolled out, so each training side is the data
    snapshot at 21:00 before the

    window''s midnight, after the evening peak. Training keeps the orders accepted
    and delivered before the

    snapshot; arrival is verified as the latest of all six actual event clocks, so
    every training event precedes

    the snapshot, and the test windows stay whole local days. The orders accepted
    in the gap (5,827 / 5,768 /

    5,179 for October 22 / 23 / 24) and the ones still undelivered at the snapshot
    (1,556 / 1,326 / 1,301) are

    left out. The label delay (p99 55-58 minutes, at most 652) still selects the last
    training hour before the

    snapshot: the kept orders are 1.8-2.2 minutes faster in remaining time than all
    orders of that hour, as at

    midnight, where training on the filtered side scored within 0.02 RMSE of every
    true label (2026-11-21). Cost

    of the gap against a midnight snapshot: +0.02 to +0.09 LightGBM RMSE minutes;
    1 hour -0.03 to +0.01, 6 or 12

    hours +0.24 to +0.69 (2026-11-23). The half-the-rows floor fixed the windows:
    only the three newest days

    train on at least half the labeled rows (October 21 would train on about 48.7%
    even without a gap), which

    meets SPLIT-33''s target of 3. The newest window runs to the end of the data,
    so the 62 acceptances after

    midnight on October 25 (to 00:23) are scored. Protocol (LEAK-9): each test order
    is predicted from the

    training rows and its own features only; no feature or model step may use other
    test rows (the same courier''s

    next acceptances in the test day were worth 0.65-0.70 RMSE), and a method that
    reads other test rows is called

    out and not benchmarked.'
  n_train:
    min: 338395
    max: 494654
  n_test:
    min: 67411
    max: 77719
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  accepted:
    meta_time_horizon_mismatch: 'Andrej (2026-11-24, issue 5 B): the newest test window
      keeps the 62 acceptances up to 00:23 on 25 October (issue 2 C), so it runs 24
      hours 23 minutes (67,411 rows); the check counts its span as 2 days against
      the 1-day horizon. The other two windows are whole local days.'
decisions:
- One labeled accepted waybill per order
- Future-day windows and operational baselines
---

# meituan_food_delivery_time

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `remaining_minutes`, scored with `rmse` on temporal splits by `accepted_at`. 568,545 rows and 15 features. Source: GitHub (2024).

Built as `01a1c240-670c-7619-accd-dcfb6e721d9c` on 2026-11-09, but `dataset.py` has changed since: it now gives checksum `v2:7fa799e39ddabc77032c88824cb47b144a6ab3eb344bdcc9768a226f4d73f7e5`, so the build is stale. See [Build](#build).

## In brief

**Question.** How many minutes after courier acceptance will this food order reach the customer?

**Use case.** An independent delivery-time model updates the customer's ETA when a courier accepts the order, using courier and merchant information without the platform's existing forecasts.

**One row.** One accepted food order from the October 17-24, 2022 source cohorts in an anonymized Chinese city, including prebooked orders; acceptances run to 00:23 on October 25.

**Predicted.** Minutes from courier acceptance to delivery.

**Known at prediction time.** Acceptance time, elapsed order and dispatch times, merchant and accepting courier, business area of the accepted waybill, pickup and destination coordinates, courier location at acceptance, and the prebook flag. The platform's promise and meal-ready predictions are excluded.

**What the test data stands for.** Three future acceptance days, October 22-24; the newest window runs from October 24 to the end of the data (00:23 on October 25). Each nightly refit takes its data 3 hours before midnight, leaving time to train, tune and roll out, and trains on the orders accepted and delivered by then. Merchants and couriers can recur.

**Our changes to the source.** Select accepted waybills, omit one absent arrival label, predict the minutes remaining after acceptance rather than the total since placement, exclude both platform forecasts for independent prediction, and evaluate acceptance-time ETA updates on future days rather than broader assignment optimization.

> **Use case fit: direct (the rows, features and split mirror the use case).** The challenge names delivery timing prediction. Inputs describe the order by acceptance without the platform's blackbox forecasts. Only delivered orders have labels. Eight days in one city limit generalization; prebooked orders can have long known waits. The recorded promise is an external reference with unverified snapshot timing, not a predictor; prebooked orders therefore also lack the delivery slot the customer most likely booked.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/meituan_food_delivery_time.md`](../../../../curation/records/meituan_food_delivery_time.md)
- The original source: <https://github.com/meituan/Meituan-INFORMS-TSL-Research-Challenge>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/meituan_food_delivery_time/`. To get them:

```text
mkdir -p local-data-warehouse/meituan_food_delivery_time/raw
curl -L https://raw.githubusercontent.com/meituan/Meituan-INFORMS-TSL-Research-Challenge/1f9b4288cee5a78d1e5da007fc306bbaa662fc6d/all_waybill_info_meituan_0322.csv.zip -o local-data-warehouse/meituan_food_delivery_time/raw/all_waybill_info_meituan_0322.csv.zip
# ZIP SHA256: 38b51431a12dd7e73deb4fc750b1275067fbc29cfce2c4b4492339738c988ce2
unzip -n local-data-warehouse/meituan_food_delivery_time/raw/all_waybill_info_meituan_0322.csv.zip -d local-data-warehouse/meituan_food_delivery_time/raw
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/meituan_food_delivery_time   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/meituan_food_delivery_time   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GitHub: https://github.com/meituan/Meituan-INFORMS-TSL-Research-Challenge |
| year | 2024 |
| domain | business & marketing |
| license | CC BY-NC 4.0; source additionally requests permission before redistribution |
| data_tags | Non-IID, Temporal, Spatial |
| reference | meituan2024 |
| rows x columns | 568,545 x 16 |
| task.target | remaining_minutes |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | accepted_at |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | The 2024 challenge background Sample Question 4, October 2024 supplement and 2025 data paper describe timing prediction but prescribe no single predictive scoring metric; use regression RMSE. |

<details>
<summary>Feature types: 5 categorical, 0 string, 1 datetime</summary>

- categorical (5): `poi_id`, `courier_id`, `da_id`, `is_prebook`, `is_weekend`
- string (0): none
- datetime (1): `accepted_at`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{meituan2024,
  author = {Zhao, Lei and Wang, Hai and Liang, Yile and Li, Donghui and Zhao, Jiuxia and Ding, Xuetao and Hao, Jinghua and He, Renqing},
  title = {The First INFORMS TSL Data-Driven Research Challenge: Background and Data Description},
  year = {2024},
  howpublished = {\url{https://github.com/meituan/Meituan-INFORMS-TSL-Research-Challenge}}
}
```

</details>

## Sample rows

The first 5 of 568,545 rows of the final frame (the oldest rows: the frame is sorted by `accepted_at`); 12 of 16 columns, the target first. Cells are cut at 40 characters.

| remaining_minutes | poi_id | courier_id | da_id | is_prebook | sender_lng | sender_lat | recipient_lng | recipient_lat | grab_lng | grab_lat | accepted_at |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 47.7 | 2221 | 247 | 0 | 0 | 174551066 | 45850719 | 174527950 | 45815592 | 174556864 | 45867384 | 2022-10-17 00:01:00 |
| 22.2167 | 669 | 864 | 19 | 0 | 174553324 | 45898368 | 174565608 | 45890492 | 174561019 | 45895660 | 2022-10-17 00:01:01 |
| 33.2167 | 3305 | 1174 | 7 | 0 | 174568380 | 45860310 | 174558465 | 45860258 | 174562480 | 45865501 | 2022-10-17 00:01:51 |
| 40.4667 | 1812 | 1125 | 13 | 0 | 174581294 | 45887569 | 174568359 | 45859329 | 174570278 | 45907184 | 2022-10-17 00:01:58 |
| 24.95 | 2751 | 4557 | 6 | 0 | 174940194 | 46043601 | 174938747 | 46062099 | 174941695 | 46042451 | 2022-10-17 00:02:00 |

## Curation notes

- Prediction point: immediately after courier acceptance. This is an ETA update, not pre-assignment prediction.
  The target is the minutes from acceptance to arrival, the part still unknown; the minutes elapsed since
  placement are a known input, not part of the target (USE-3, USE-5, USE-6). The total since placement
  (the first target) made the score a test of adding back the known elapsed time on prebooked orders.
- The ZIP contains 654,343 attempts for 568,546 orders, exactly one accepted attempt each. Rejected attempts
  have structural zeros in grab, fetch and arrive times and the courier coordinates. Keep accepted attempts; omit one absent delivery label (arrive_time=0),
  leaving 568,545 labeled orders. Do not clip or log unusual durations or discard prebooked orders.
- Long durations (CLEAN-11): 42 orders have over 3 hours remaining after acceptance; 33 are prebooks, 9 are
  not (2 over 6 hours, at most 652 minutes). Kept: nothing marks them as errors, and dropping training rows
  over 180 minutes changes no score. The ETA family drops trips over 3 hours (Lusaka trips, NYC and Porto taxis).
- Source: 2024 background Tables 1-2; October 2024 supplement sections 2.4-2.5; Wang et al. 2025 section 3.1.
  The latter places grab_lat and grab_lng at acceptance, correcting the earlier assignment description;
  they match the dispatch snapshots' courier positions (median 35 m within 30 seconds).
  Coordinates stay in the source's shifted integer units; no external geocoding or spatial matching.
- Myunghwan (2026-11-09) chose independent ETA prediction without both platform outputs. Drop
  estimate_arrived_time and estimate_meal_prepare_time from model inputs, including derived durations.
  The recorded promise remains an external operational comparison, never a feature or split key.
  Forecast-assisted results are sensitivity evidence, not a second shipped version. This deliberately
  changes forecast refinement into independent prediction (USE-1, USE-6).
- The recorded promise baseline is evaluated from raw rows in the decisions evidence only. Issuance history
  is unverified, so it is not a certified prospective comparator. Meal-ready forecast revisions are irrelevant
  to the primary model because that field and its missingness are excluded entirely.
- Retain prebooked orders and their flag: their days before acceptance are in the elapsed input, not in the
  target. Compare with the promise and a training-mean baseline. No target-based duration filtering.
- Drop CSV index, order and waybill IDs, dt (the source's cohort date; it differs from the local creation
  date for 1,758 orders), acceptance indicator and future fetch time. Arrival
  time certifies the entire observed training interval ended before the test window, then leaves the model frame. Merchant,
  courier and business-area (da_id, the accepted waybill's: it follows the accepting courier in the 1,963 orders
  where it changes, not the order's district) IDs stay categorical. No full-wave membership, wave ends or future aggregates enter.
- Convert Unix timestamps to naive China local time (UTC+8). Recompute weekend from acceptance time, since
  the original flag describes order creation. Keep one acceptance datetime and elapsed durations.
- Three daily future windows with expanding history; every observed order event must precede the refit's
  data snapshot, 3 hours before each window's midnight (SPLIT-9, SPLIT-10). Verify creation, push, dispatch,
  acceptance, pickup and delivery clocks: arrival is the latest actual event in every labeled order, so the
  arrival-before-snapshot guard purges entire unfinished training intervals. Predicted meal-ready and promised times are forecasts, not observed events. Eight source days do not test unseen cities, seasons, couriers or merchants. The newest window holds every
  acceptance from October 24 00:00 to the end of the data, with the 62 acceptances up to 00:23 on October 25.
- Supporting dispatch snapshots cover only three noon checkpoints daily, not continuous workload. Completed
  waves contain future information and the supplement documents a wave-start indexing defect; no joins used.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): within a test day the accepting courier's
  next acceptances (time to the next one, accepts in the next 30/60 minutes, where the next pickup is)
  tell when this order was delivered. Read from other test rows they lowered LightGBM RMSE from
  7.72/8.29/7.45 to 7.07/7.61/6.76 minutes (22/23/24 October, measured 2026-11-21 on complete days; gain
  0.65-0.70 on 3 of 3 days); no column
  drop closes it without removing the courier's legitimate history. Each test order is predicted from the
  training rows and its own features only; a method that reads other test rows is called out and not
  benchmarked (as for loan_default_prediction_imperial_college).
- Metric (MET-8): RMSE in minutes scores the mean remaining time, not the padded ETA a customer is shown.
- Split walk (the split decision tree, SPLIT-36, from the record's collection type Dated Event Log): [LOG.meets] the model predicts orders after the data, cases after the data → Order and windows step → [ORDER.order] the acceptance time is recorded: yes → [ORDER.windows] three one-day test windows, the oldest training on 59.5% of the rows: yes → leaf L-ORDER.windows, Temporal · windows on the time key, the split the definition ships (`split_leaf`). The gap follows the gap rules: three hours, the time a nightly refit needs to extract its data, train with tuning and roll out (the source states none; the curator's sign-off of 2026-11-24, Andrej), and training keeps only orders delivered before that snapshot.

## Splits

Expanding-window temporal splits: 3 test window(s), each from its start to the next start, the newest to the end of the data (starts: 2022-10-24, 2022-10-23, 2022-10-22), newest first; train is all earlier data up to a gap of 3 hours. Each train side keeps only the rows whose label was known (by `delivered_at`) before the end of training (the window's start minus the gap). The test windows by `accepted_at`, as listed: 2022-10-24 to 2022-10-25 (67,411 test, 494,654 train rows); 2022-10-23 00:00:01 to 2022-10-23 23:59:57 (77,719 test, 416,321 train rows); 2022-10-22 00:00:02 to 2022-10-22 23:59:56 (77,637 test, 338,395 train rows).

Leaf: L-ORDER.windows (dated event log, cases after the data: windows on the acceptance time, the gap by the
gap rules). The source is silent on the horizon, the refit cadence and any deployment delay: a nightly refit
that predicts the next local acceptance day is assumed. Gap: 3 hours, signed off by the curator (2026-11-24,
Andrej): a refit cannot serve at the moment its data ends, since the data must be extracted and the model
trained with per-split tuning and rolled out, so each training side is the data snapshot at 21:00 before the
window's midnight, after the evening peak. Training keeps the orders accepted and delivered before the
snapshot; arrival is verified as the latest of all six actual event clocks, so every training event precedes
the snapshot, and the test windows stay whole local days. The orders accepted in the gap (5,827 / 5,768 /
5,179 for October 22 / 23 / 24) and the ones still undelivered at the snapshot (1,556 / 1,326 / 1,301) are
left out. The label delay (p99 55-58 minutes, at most 652) still selects the last training hour before the
snapshot: the kept orders are 1.8-2.2 minutes faster in remaining time than all orders of that hour, as at
midnight, where training on the filtered side scored within 0.02 RMSE of every true label (2026-11-21). Cost
of the gap against a midnight snapshot: +0.02 to +0.09 LightGBM RMSE minutes; 1 hour -0.03 to +0.01, 6 or 12
hours +0.24 to +0.69 (2026-11-23). The half-the-rows floor fixed the windows: only the three newest days
train on at least half the labeled rows (October 21 would train on about 48.7% even without a gap), which
meets SPLIT-33's target of 3. The newest window runs to the end of the data, so the 62 acceptances after
midnight on October 25 (to 00:23) are scored. Protocol (LEAK-9): each test order is predicted from the
training rows and its own features only; no feature or model step may use other test rows (the same courier's
next acceptances in the test day were worth 0.65-0.70 RMSE), and a method that reads other test rows is called
out and not benchmarked.

3 repeat(s) x 1 fold(s) with seed 4267; train 338,395 to 494,654 rows, test 67,411 to 77,719 rows. Prediction horizon: 1 days. Gap between train and test: 3 hours.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 494654 | 67411 | 2022-10-17 00:01:00 | 2022-10-23 20:51:58 | 2022-10-24 00:00:04 | 2022-10-25 00:23:29 |
| 1 | 0 | 416321 | 77719 | 2022-10-17 00:01:00 | 2022-10-22 20:52:00 | 2022-10-23 00:00:01 | 2022-10-23 23:59:57 |
| 2 | 0 | 338395 | 77637 | 2022-10-17 00:01:00 | 2022-10-21 20:52:43 | 2022-10-22 00:00:02 | 2022-10-22 23:59:56 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows meituan_food_delivery_time`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Oct 2022 | Mon, Tue | 67411 | 0.87 | mean 25.36, median 23.87, p10 13.15, p90 39.72 | mean 25.93, median 24.27, p10 13.52, p90 40.57 | 2.509 | is_weekend (2.51), courier_id (0.02), poi_id (0.01) | 0.0134 |
| 1 | Oct 2022 | Sun | 77719 | 0.732 | mean 26.48, median 24.88, p10 13.68, p90 41.28 | mean 25.61, median 24.15, p10 13.27, p90 39.79 | 8.995 | is_weekend (8.99), courier_id (0.02), poi_id (0.01) | 0.0084 |
| 2 | Oct 2022 | Sat | 77637 | 0.595 | mean 25.92, median 24.4, p10 13.63, p90 40.22 | mean 25.63, median 24.07, p10 13.22, p90 39.92 | 18.419 | is_weekend (18.42), poi_id (0.02), courier_id (0.02) | 1 |

## Decisions

### 1. One labeled accepted waybill per order

Rejected attempts are not zero-duration deliveries. Retain prebooked and unusual durations; omit only the absent accepted arrival label.

| index | rows or entities |
|---|---|
| raw attempts | 654343 |
| orders | 568546 |
| accepted attempts | 568546 |
| missing arrival | 1 |
| labeled orders | 568545 |
| merchants | 4962 |
| couriers | 4901 |
| prebooked | 22181 |

### 2. Future-day windows and operational baselines

Retain recurring merchants and couriers for future orders, using only labels known at the data snapshot 3 hours before midnight. The target is the time still to come after acceptance, so a prebook's known wait is an input, not error: compare minute errors against the platform promise and the training side's mean remaining time.

| test window | train | test | accepted in the 3-hour gap | undelivered at the snapshot, excluded | merchant seen fraction | courier seen fraction | pair seen fraction | recorded promise RMSE minutes (external reference) | train mean remaining RMSE minutes |
|---|---|---|---|---|---|---|---|---|---|
| 2022-10-24 to end of data | 494654 | 67411 | 5179 | 1301 | 0.9984 | 0.9871 | 0.5144 | 12.1377 | 10.6782 |
| 2022-10-23 | 416322 | 77719 | 5768 | 1325 | 0.9979 | 0.9905 | 0.4842 | 11.7875 | 11.491 |
| 2022-10-22 | 338395 | 77637 | 5827 | 1556 | 0.9981 | 0.9847 | 0.4434 | 11.7552 | 11.0131 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 2 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `meta_time_horizon_mismatch`: Andrej (2026-11-24, issue 5 B): the newest test window keeps the 62 acceptances up to 00:23 on 25 October (issue 2 C), so it runs 24 hours 23 minutes (67,411 rows); the check counts its span as 2 days against the 1-day horizon. The other two windows are whole local days.

## Data checks

### Feature summary

<details>
<summary>Show the table (16 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| poi_id | category | 0 | 0 | 4962 | 203, 15, 678, 56, 379, 234, 96, 353, 228, 318 |
| courier_id | category | 0 | 0 | 4901 | 82, 313, 151, 2060, 1033, 1087, 1757, 529, 1740, 12 |
| da_id | category | 0 | 0 | 23 | 0, 9, 5, 7, 6, 2, 1, 3, 18, 13 |
| is_prebook | category | 0 | 0 | 2 | 0, 1 |
| is_weekend | category | 0 | 0 | 2 | 0, 1 |
| accepted_at | datetime64\[ns\] | 0 | 0 | 273044 | 2022-10-18 11:15:53, 2022-10-20 11:23:00, 2022-10-19 11:27:26, 2022-10-18 11:05… |
| elapsed_minutes | float64 | 0 | 0 | 9871 | 0.65, 0.7, 0.6667, 0.7167, 0.6167, 0.6333, 0.6833, 0.7333, 0.75, 0.7667 |
| dispatch_to_accept_minutes | float64 | 1 | 0 | 1360 | 0.1, 0.1167, 0.1333, 0.15, 0.0833, 0.1667, 0.1833, 0.0667, 0.2, 0.2167 |
| push_to_accept_minutes | float64 | 0 | 0 | 8488 | 0.5667, 0.55, 0.5833, 0.5167, 0.4833, 0.6, 0.5333, 0.4333, 0.5, 0.4667 |
| remaining_minutes | float64 | 0 | 0 | 4660 | 20.25, 24.6333, 23.4833, 23.0333, 19.7, 20.7, 21.4333, 21.3667, 19.65, 21.2 |
| sender_lng | int64 | 0 | 0 | 4743 | 174545760, 174555690, 174550790, 174565946, 174554750, 174583985, 174573167, 17… |
| sender_lat | int64 | 0 | 0 | 4747 | 45876300, 45896150, 45887243, 45898786, 45894980, 45862946, 45895200, 45885886,… |
| recipient_lng | int64 | 0 | 0 | 119000 | 174556771, 174556765, 174556762, 174556767, 174556770, 174556764, 174556766, 17… |
| recipient_lat | int64 | 0 | 0 | 112058 | 45851112, 45851115, 45851111, 45851107, 45851109, 45851118, 45891515, 45891272,… |
| grab_lng | int64 | 0 | 0 | 117903 | 174555736, 174552897, 174555756, 174552937, 174552877, 174555727, 174552924, 17… |
| grab_lat | int64 | 0 | 0 | 111128 | 45905962, 45905965, 45905967, 45905946, 45905942, 45905940, 45905939, 45905981,… |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 3.188 | -0.417 | 122.846 | 0.19 | log | 4.83081e+06 | 5.14011e+06 | exponential |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| sender_lng | 568545 | 1.74595e+08 | 100932 | 1.74482e+08 | 1.74989e+08 |
| sender_lat | 568545 | 4.58869e+07 | 53613.9 | 4.57553e+07 | 4.60674e+07 |
| recipient_lng | 568545 | 1.74594e+08 | 102627 | 1.74387e+08 | 1.74995e+08 |
| recipient_lat | 568545 | 4.58874e+07 | 54745.2 | 4.57291e+07 | 4.6073e+07 |
| grab_lng | 568545 | 1.74594e+08 | 101103 | 1.74383e+08 | 1.75e+08 |
| grab_lat | 568545 | 4.58869e+07 | 53746 | 4.57421e+07 | 4.60799e+07 |
| elapsed_minutes | 568545 | 9.77593 | 77.7305 | 0.05 | 10293.5 |
| dispatch_to_accept_minutes | 568544 | 0.436491 | 1.33229 | 0 | 319.767 |
| push_to_accept_minutes | 568545 | 7.27762 | 56.5759 | 0.0166667 | 10293.1 |
| remaining_minutes | 568545 | 25.7165 | 11.0836 | 1.25 | 652.1 |

### Categorical features

<details>
<summary>Show the table (24 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| accepted_at | 1 | 2022-10-18 11:15:53 | 19 | 0 |
| accepted_at | 2 | 2022-10-20 11:23:00 | 18 | 0 |
| accepted_at | 3 | 2022-10-19 11:27:26 | 18 | 0 |
| accepted_at | 4 | 2022-10-18 11:05:58 | 18 | 0 |
| accepted_at | 5 | 2022-10-21 11:20:31 | 18 | 0 |
| courier_id | 1 | 82 | 535 | 0.09 |
| courier_id | 2 | 313 | 493 | 0.09 |
| courier_id | 3 | 151 | 472 | 0.08 |
| courier_id | 4 | 2060 | 465 | 0.08 |
| courier_id | 5 | 1033 | 463 | 0.08 |
| da_id | 1 | 0 | 115138 | 20.25 |
| da_id | 2 | 9 | 64311 | 11.31 |
| da_id | 3 | 5 | 61952 | 10.9 |
| da_id | 4 | 7 | 41514 | 7.3 |
| da_id | 5 | 6 | 40876 | 7.19 |
| is_prebook | 1 | 0 | 546364 | 96.1 |
| is_prebook | 2 | 1 | 22181 | 3.9 |
| is_weekend | 1 | 0 | 413189 | 72.67 |
| is_weekend | 2 | 1 | 155356 | 27.33 |
| poi_id | 1 | 203 | 2576 | 0.45 |
| poi_id | 2 | 15 | 2290 | 0.4 |
| poi_id | 3 | 678 | 2024 | 0.36 |
| poi_id | 4 | 56 | 1882 | 0.33 |
| poi_id | 5 | 379 | 1777 | 0.31 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a1c240-670c-7619-accd-dcfb6e721d9c |
| checksum | v2:1c8113474925271ced300ea5c8142a758859f26f0fc76c69aa8306cf3a03c594 |
| built_at | 2026-11-09T21:39:28+00:00 |
| path | meituan_food_delivery_time/01a1c240-670c-7619-accd-dcfb6e721d9c |
| data_foundry_version | 0.0.5 |
| git_sha | 3762163ad5c46702e89e5c9e4b7d51badc5395bb |
| libraries | {'python': '3.12.3', 'pandas': '3.1.0', 'numpy': '2.5.4', 'pyarrow': '26.0.0', 'scikit-learn': '1.7.2', 'polars': '2.0.0'} |
| stale | yes: the definition now gives checksum `v2:7fa799e39ddabc77032c88824cb47b144a6ab3eb344bdcc9768a226f4d73f7e5` |
