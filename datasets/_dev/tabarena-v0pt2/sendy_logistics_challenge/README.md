---
report_format: data-foundry-report-v2
unique_name: sendy_logistics_challenge
container_format: 2
checksum: v2:957977c05fca4e6d93543cb60a541ade439c47efbc1bfe76f3853d782124c989
build:
  uuid: 01a27286-0ce2-7363-b73a-0b3e844a4660
  checksum: v2:957977c05fca4e6d93543cb60a541ade439c47efbc1bfe76f3853d782124c989
  built_at: '2026-12-14T03:08:38+00:00'
  path: sendy_logistics_challenge/01a27286-0ce2-7363-b73a-0b3e844a4660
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
  n_rows: 20461
  n_features: 19
  dtypes:
    category: 4
    float64: 6
    int32: 4
    int64: 7
  n_test_dataset_rows: null
task:
  target: Time from Pickup to Arrival
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: month_class
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 7
    test_groups_per_fold:
      min: 2
      max: 3
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped 3-fold cross-validation over the seven month classes with 3 repeats:
    a class is the months that

    started on the same weekday, (placement weekday - placement day of month) mod
    7, as the release has the day of

    the month and the weekday but no month or year. Each test fold holds two or three
    whole classes, 3,775 to

    8,394 orders (18% to 41% of the 20,461), so the test orders come from calendar
    months the model has not seen

    (Andrej, 2026-11-19, decision B; random folds before):


    | repeat | test classes (orders)                  | test orders | train share
    |

    |--------|----------------------------------------|-------------|-------------|

    | 1      | 1, 3, 6 (2,666; 1,785; 1,109)          | 5,560       | 72.8%       |

    | 1      | 0, 2 (3,660; 3,300)                    | 6,960       | 66.0%       |

    | 1      | 4, 5 (4,632; 3,309)                    | 7,941       | 61.2%       |

    | 2      | 3, 4, 6                                | 7,526       | 63.2%       |

    | 2      | 0, 1                                   | 6,326       | 69.1%       |

    | 2      | 2, 5                                   | 6,609       | 67.7%       |

    | 3      | 2, 3, 5                                | 8,394       | 59.0%       |

    | 3      | 0, 4                                   | 8,292       | 59.5%       |

    | 3      | 1, 6                                   | 3,775       | 81.6%       |


    Why grouped: the stationary-relation test reads not flat (v3 pooled +4.6 ± 1.1
    s RMSE for LightGBM and

    +4.0 ± 0.8 s for Kumo-Tabular from training on other periods, against noise floors
    of 2.2-2.5 s), so orders of

    the same months on both sides would flatter the score. The classes are not in
    time order (a class mixes months

    from across the year), so no window can test later months: the split is forced
    from temporal (SPLIT-8) to

    grouped. Customers and riders recur across classes, as both are known at pickup.
    CC (2026-10-29, Myunghwan):

    a supported order sequence would permit a cutoff. Sorting by the number in `Order
    No` gives day/weekday

    adjacency of 0.669% against 0.693% at random over all 28,269 Train/Test orders
    (the 2026-10-29 audit; 0.627%

    against 0.731% on Train alone), so it holds no chronology. If a later release
    supplies full dates, build

    chronological windows.'
  n_train:
    min: 12067
    max: 16686
  n_test:
    min: 3775
    max: 8394
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    groups_test_groups_few: 'Decided (Andrej, 2026-11-23): the seven month classes
      are the finest period the release gives (no month or year), so no more groups
      exist; each test fold holds two or three whole month classes, all seven classes
      split three ways, and each fold still scores 3,775 to 8,394 orders.'
    groups_largest_share_high: 'Decided (Andrej, 2026-11-23): the largest class, 4,632
      of the 20,461 orders (22.6%), is a real class of months that started on the
      same weekday, not a catch-all value; with it in the test fold the model trains
      on 59.5% to 63.2% of the orders.'
decisions:
- Pickup legs of 60 s or less dropped
---

# sendy_logistics_challenge

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `Time from Pickup to Arrival`, scored with `rmse` on grouped splits by `month_class`. 20,461 rows and 19 features. Source: Zindi (2019).

Built as `01a27286-0ce2-7363-b73a-0b3e844a4660` on 2026-12-14. See [Build](#build).

## In brief

**Question.** When a Sendy rider has picked up a parcel in Nairobi, how many seconds until the rider arrives at the destination?

**Use case.** Sendy tells the customer an arrival time once the rider has the parcel, and plans the rider's next orders from it.

**One row.** One completed express motorbike delivery order in Nairobi from the 2019 Sendy challenge (20,461 of the 21,201 orders of the labelled training file).

**Predicted.** The seconds from the pickup to the arrival at the destination, both as the rider marks them in the app, as the source gives it.

**Known at prediction time.** The customer, their platform and type, the rider, the day, weekday and time of the order's placement and of the rider's confirmation, the times of the rider's arrival at the pickup and of the pickup, the pickup and destination coordinates, the source's distance and the weather at placement.

**What the test data stands for.** Three repeats of three folds over whole month classes, the months that started on the same weekday: the test orders come from months the model has not seen. The release has the day of the month and the weekday but no month or year, so the classes cannot be put in time order and later periods cannot be held out; customers and riders recur.

**Our changes to the source.** The rider table the competition offered is left out, since its order counts, tenure and ratings were taken after these orders. The 740 legs of 60 seconds or less leave: the rider marked the pickup at the destination, so the customer already had the parcel and no one acts on that arrival time.

> **Use case fit: approximate (a stand-in with a known gap).** The source's own task at its moment. The label is the riders' marks; a few late pickup marks above 60 seconds may remain. Held-out month classes of one release stand in for future months. Kept: a weak leak across rows (features from the same rider's later orders that day) and the source distance, not measured between the rider's taps but possibly a GPS total recorded after delivery.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/sendy_logistics_challenge.md`](../../../../curation/records/sendy_logistics_challenge.md)
- The original source: <https://zindi.world/competitions/sendy-logistics-challenge/data>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/sendy_logistics_challenge/`. To get them:

```text
Sign in to Zindi, obtain the Sendy Logistics Challenge files from
https://zindi.world/competitions/sendy-logistics-challenge/data and extract the official archive into
local-data-warehouse/sendy_logistics_challenge/. This definition reads Train.csv.
Original Train.csv SHA256: df36319528b756bb015010eabc3eaf9179f75d6b2222402f7772f88e83017c3c.
Preserve Test.csv, Riders.csv, VariableDefinitions.csv and the archive manifest for source verification.
Contest test labels are not supplied, so Test.csv cannot serve as a scored test set here.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/sendy_logistics_challenge   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/sendy_logistics_challenge   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Zindi: https://zindi.world/competitions/sendy-logistics-challenge/data |
| year | 2019 |
| domain | business & marketing |
| license | Zindi competition terms; no standalone open-data licence specified |
| data_tags | Non-IID, Grouped, Anonymized, Spatial, ForcedGroupedFromTemporal |
| reference | sendy2019logistics |
| rows x columns | 20,461 x 21 |
| task.target | Time from Pickup to Arrival |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | grouped_non_iid |
| task.group_on | month_class |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | Root Mean Squared Error on Time from Pickup to Arrival, in seconds |
| reference | https://zindi.world/competitions/sendy-logistics-challenge |
| definition | sqrt(mean((y - p)^2)) |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `User Id`, `Rider Id`, `Platform Type`, `Personal or Business`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{sendy2019logistics,
  author = {{Sendy} and {insight2impact}},
  title = {Sendy Logistics Challenge},
  year = {2019},
  howpublished = {Zindi},
  url = {https://zindi.world/competitions/sendy-logistics-challenge}
}
```

</details>

## Sample rows

The first 5 of 20,461 rows of the final frame (random rows: the frame is shuffled); 12 of 21 columns, the target first. Cells are cut at 40 characters.

| Time from Pickup to Arrival | User Id | Rider Id | Platform Type | Personal or Business | Placement - Day of Month | Placement - Weekday (Mo = 1) | Confirmation - Day of Month | Confirmation - Weekday (Mo = 1) | Distance (KM) | Temperature | Precipitation in millimeters |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 523 | User_Id_633 | Rider_Id_206 | 3 | Business | 18 | 1 | 18 | 1 | 4 | 29.7 | nan |
| 3957 | User_Id_2701 | Rider_Id_434 | 3 | Business | 27 | 2 | 27 | 2 | 9 | 18.9 | 2.1 |
| 1074 | User_Id_909 | Rider_Id_125 | 3 | Business | 21 | 1 | 21 | 1 | 8 | 25.3 | nan |
| 630 | User_Id_1557 | Rider_Id_189 | 3 | Business | 17 | 1 | 17 | 1 | 7 | 24.8 | nan |
| 1054 | User_Id_3331 | Rider_Id_878 | 3 | Business | 5 | 3 | 5 | 3 | 10 | 25 | nan |

## Curation notes

We start with Train.csv of the Zindi Sendy Logistics Challenge (21,201 labelled orders).

- Prediction point: the rider has picked up the parcel, the source's task (Lennart, 2026-11-04: switch to
  the source task). It replaces our placement-to-arrival target, two thirds of whose variance came before
  the parcel moved, from the wait for a rider, which no input describes.
- Target: `Time from Pickup to Arrival` in seconds, as the source gives it; it equals the destination
  clock minus the pickup clock in every row.
- Inputs: the events up to pickup. Each clock (placement, confirmation, arrival at the pickup, pickup) is
  parsed to seconds after midnight; the day of month and weekday of placement and of confirmation stay.
- The two weekdays (1-7) are numbers, a cycle as rossmann's `DayOfWeek` (CLEAN-14; Lennart, 2026-11-04).
  Those of arrival at the pickup and of pickup equal the confirmation's in every row and are dropped as
  copies.
- `Rider Id` and `User Id` are categorical inputs: the rider and the customer are known at pickup (922
  riders; per the 2026-10-29 audit of Test.csv, 99.4% of its orders have a rider seen in training; 99.1-99.4%
  of the test folds' orders do).
- Dropped: the arrival-at-destination fields (they make the label), the unique `Order No` and the
  constant `Vehicle Type`.
- Riders.csv stays out: it is not as-of. Per the 2026-10-29 audit, every rider's `No_Of_Orders` is at least
  their orders in Train and Test, so the counts, tenure and ratings were taken after these orders.
- Anomaly: riders mark the pickup late, at the destination, so 547 legs are 10 s or less (2.6%) and 740 are
  60 s or less. Lennart kept them as the source's labels on 2026-11-04 (CLEAN-11) (superseded 2026-11-05:
  the 740 leave, CC below). With them, LightGBM on the first repeat put 4.6% of its squared error on the
  legs of 10 s or less, a model trained only on legs of 100 s or more lost 11.5 RMSE over the nine splits
  (744.2 to 755.7), and an explicit wait feature gained 8.5: the task partly scored spotting late marks.
- CC (2026-11-05, Lennart): the 740 pickup legs of 60 s or less leave (CLEAN-11's clause for a
  row whose target the source names as not the task's quantity; `MAX_LATE_MARK_SECONDS`, guarded at 740).
  The winners' page says the rider "forgot to mark that he took the order and did it just before it was
  delivered" (https://zindi.world/learn/meet-the-winners-of-the-sendy-logisitics-challenge). On these legs
  the customer already has the parcel and no one acts on the ETA, so a deployed team leaves them out of
  training and does not judge its model on them. The late tap shows in the inputs: the wait from arrival
  at the pickup to the pickup mark has a median of 1,505 s on legs of 10 s or less (1,337 s at 11-60 s)
  against 475 s on legs over 120 s. They are real deliveries (median 2.64 km in a straight line, none
  within 100 m), so this departs from the task Zindi scored. The 82 legs of 61-120 s stay, though their
  median wait of 1,358 s says some are late marks too. LightGBM, first repeat: RMSE 761.3 to 742.8 s; nine
  splits: the wait feature's gain 8.5 to 3.2 (0.0 to 7.8 per split), and training only on legs of 100 s or
  more now costs 0.2 (733.1 to 733.2). 20,461 orders remain; 2 of the 924 riders leave with them.
- Order_No_20080 and Order_No_7111 end 89-90 m from their pickup but stay (USE-7): the source distance is
  3 and 4 km and the coordinates are anonymised, so the destination exists. The 100 m radius of nyc, pkdd
  and Lusaka rests on exact coordinates.
- No other row is dropped. The two multi-day orders, Order_No_2800 and Order_No_3530, waited 22.7 and 49.1 h
  for confirmation; their pickup legs, 2,640 and 1,854 s at about 15 km/h, are ordinary. The longest leg
  is 7,883 s, and none passes 3 h.
- Anomaly: five confirmation clocks precede placement by 1-42 s; kept as recorded.
- `Distance (KM)`, tested: not measured between the rider's two taps; a GPS total recorded after delivery not
  excluded (Lennart, 2026-11-05; it replaces the `Potential leak, kept on purpose` label of
  2026-11-04; LEAK-38 names it among the kept fields). The dictionary reads "Distance covered (KM) - The
  distance from Pickup to Destination", which a trip records at arrival, while a distance Sendy computes
  when it prices the order is known at placement; the page does not say which. On Train.csv's 21,201 orders
  the data points to the second: 1,708 of the 2,094 repeated identical routes carry the same km, and 275 of
  the other 386 differ by 1 km; within a route, Distance does not track the label (correlation 0.013); the
  547 legs marked at the destination carry the full route distance (median 5 km). It tracks the straight
  line (correlation 0.952) and lowers RMSE from 766.6 to 742.8 s (first repeat; 789.6 to 761.5 before the
  drop above). The untested part stays a kept risk, named in `fit_reason` (USE-8). Revisit if a source shows
  it is the distance travelled.
- Potential leak, kept on purpose (weak, across rows): features a participant builds from the same rider's
  later orders that day (their clocks minus this pickup, the day's order count), which do not exist at
  pickup, gain 4.2 RMSE against a noise spread of 0.2, positive on all 9 splits (3.4, 0.3 and 8 of 9 before
  the drop above, on random folds). Our inputs hold no such feature. The month-class folds (2026-11-19) keep
  every calendar day, and so every rider-day, on one side.
- Weather is matched to placement by the source, "measured every three hours"; the anonymised values vary
  within an hour. Missing values stay missing. No recorded precipitation is 0 (541 values, 0.1-99.1 mm),
  so a blank where a temperature exists most likely means no rain; every row without a temperature also
  lacks precipitation.
- Metric: the source's RMSE in seconds, with no target transform.
- Test.csv's 7,068 orders (per the 2026-10-29 audit) have no labels and are not used.
- Time basis: ForcedGroupedFromTemporal (Andrej, 2026-11-19; decision B; `ForcedIIDFromTemporal` before): the use case predicts orders of later months from a model fit on earlier ones, but the release has the day of the month and the weekday and no month or year. The stationary-relation test reads not flat (v3 pooled +4.6 ± 1.1 s RMSE for LightGBM and +4.0 ± 0.8 s for Kumo-Tabular against floors of 2.2-2.5 s); whole month classes are held out; the classes are not in time order (a class mixes months from across the year). `month_class` = (placement weekday - placement day of month) mod 7, the weekday the month started on (0 = Monday), built in `_clean` as the group key only (no input): seven classes of 1,109 to 4,632 orders. The test classes are unseen months, not later ones: each fold also trains on months after its test months, and since the classes have no order, what that adds to the score cannot be measured.

## Splits

Repeated 3-fold cross-validation keeping each group of `month_class` whole (shuffled group k-fold, a new draw per repeat): 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 20,461 rows (SPLIT-33).

Grouped 3-fold cross-validation over the seven month classes with 3 repeats: a class is the months that
started on the same weekday, (placement weekday - placement day of month) mod 7, as the release has the day of
the month and the weekday but no month or year. Each test fold holds two or three whole classes, 3,775 to
8,394 orders (18% to 41% of the 20,461), so the test orders come from calendar months the model has not seen
(Andrej, 2026-11-19, decision B; random folds before):

| repeat | test classes (orders)                  | test orders | train share |
|--------|----------------------------------------|-------------|-------------|
| 1      | 1, 3, 6 (2,666; 1,785; 1,109)          | 5,560       | 72.8%       |
| 1      | 0, 2 (3,660; 3,300)                    | 6,960       | 66.0%       |
| 1      | 4, 5 (4,632; 3,309)                    | 7,941       | 61.2%       |
| 2      | 3, 4, 6                                | 7,526       | 63.2%       |
| 2      | 0, 1                                   | 6,326       | 69.1%       |
| 2      | 2, 5                                   | 6,609       | 67.7%       |
| 3      | 2, 3, 5                                | 8,394       | 59.0%       |
| 3      | 0, 4                                   | 8,292       | 59.5%       |
| 3      | 1, 6                                   | 3,775       | 81.6%       |

Why grouped: the stationary-relation test reads not flat (v3 pooled +4.6 ± 1.1 s RMSE for LightGBM and
+4.0 ± 0.8 s for Kumo-Tabular from training on other periods, against noise floors of 2.2-2.5 s), so orders of
the same months on both sides would flatter the score. The classes are not in time order (a class mixes months
from across the year), so no window can test later months: the split is forced from temporal (SPLIT-8) to
grouped. Customers and riders recur across classes, as both are known at pickup. CC (2026-10-29, Myunghwan):
a supported order sequence would permit a cutoff. Sorting by the number in `Order No` gives day/weekday
adjacency of 0.669% against 0.693% at random over all 28,269 Train/Test orders (the 2026-10-29 audit; 0.627%
against 0.731% on Train alone), so it holds no chronology. If a later release supplies full dates, build
chronological windows.

3 repeat(s) x 3 fold(s) with seed 4267; train 12,067 to 16,686 rows, test 3,775 to 8,394 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 14901 | 5560 |
| 0 | 1 | 13501 | 6960 |
| 0 | 2 | 12520 | 7941 |
| 1 | 0 | 12935 | 7526 |
| 1 | 1 | 14135 | 6326 |
| 1 | 2 | 13852 | 6609 |
| 2 | 0 | 12067 | 8394 |
| 2 | 1 | 12169 | 8292 |
| 2 | 2 | 16686 | 3775 |

## Group structure

One group is a month class: the orders placed in calendar months that started on the same weekday, (placement weekday - placement day of month) mod 7. The release has the day of the month and the weekday but no month or year, so the class is the finest period the data gives. Sendy predicts the arrival time of each order at pickup from a model trained on earlier months; whole month classes are held out so that the test orders come from months the model has not seen. Each order is one prediction, made from that order alone.

| field | value |
|---|---|
| group column | `month_class` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 7 |
| rows per group (min / median / max) | 1,109 / 3,300.0 / 4,632 |
| largest group | 22.6% of the rows |
| test groups per fold | 2 to 3 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 36.9% of the rows (chance: 16.3%) |
| label variance explained by the group | 0.00 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. Pickup legs of 60 s or less dropped

The rider marked the pickup at the destination (the winners' page), so the customer already has the parcel and no one acts on the ETA. The late tap shows in the long wait before the pickup mark; the legs are real deliveries, kilometres long. Lennart, 2026-11-05 (CLEAN-11).

| pickup leg | orders | median wait from arrival at the pickup to the pickup mark (s) | median straight line (km) | median Distance (KM) | rows |
|---|---|---|---|---|---|
| 1-10 s | 547 | 1505 | 2.64 | 5 | dropped |
| 11-60 s | 193 | 1337 | 2.48 | 4 | dropped |
| 61-120 s | 82 | 1357.5 | 2.7 | 5 | kept |
| over 120 s | 20379 | 475 | 5.55 | 8 | kept |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `groups_test_groups_few`: Decided (Andrej, 2026-11-23): the seven month classes are the finest period the release gives (no month or year), so no more groups exist; each test fold holds two or three whole month classes, all seven classes split three ways, and each fold still scores 3,775 to 8,394 orders.
- `groups_largest_share_high`: Decided (Andrej, 2026-11-23): the largest class, 4,632 of the 20,461 orders (22.6%), is a real class of months that started on the same weekday, not a catch-all value; with it in the test fold the model trains on 59.5% to 63.2% of the orders.

## Data checks

### Feature summary

<details>
<summary>Show the table (21 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| User Id | category | 0 | 0 | 3173 | User_Id_393, User_Id_2330, User_Id_3647, User_Id_635, User_Id_1500, User_Id_329… |
| Rider Id | category | 0 | 0 | 922 | Rider_Id_726, Rider_Id_576, Rider_Id_523, Rider_Id_101, Rider_Id_205, Rider_Id_… |
| Platform Type | category | 0 | 0 | 4 | 3, 1, 2, 4 |
| Personal or Business | category | 0 | 0 | 2 | Business, Personal |
| Precipitation in millimeters | float64 | 19920 | 97.36 | 54 | 2.0, 1.9, 1.1, 0.9, 3.1, 3.0, 2.1, 2.9, 1.0, 3.9 |
| Temperature | float64 | 4171 | 20.39 | 188 | 22.4, 24.7, 23.8, 23.7, 23.6, 24.6, 22.5, 25.2, 24.0, 24.8 |
| Pickup Lat | float64 | 0 | 0 | 3638 | -1.2552, -1.2571, -1.3009, -1.3004, -1.3167, -1.2584, -1.2726, -1.2909, -1.2794… |
| Pickup Long | float64 | 0 | 0 | 3627 | 36.7822, 36.7951, 36.8282, 36.8297, 36.8302, 36.8048, 36.7947, 36.823, 36.8254,… |
| Destination Lat | float64 | 0 | 0 | 5239 | -1.2552, -1.3004, -1.2657, -1.2601, -1.2628, -1.2571, -1.2638, -1.3064, -1.2584… |
| Destination Long | float64 | 0 | 0 | 5207 | 36.7822, 36.8297, 36.8089, 36.7818, 36.8238, 36.7951, 36.793, 36.752, 36.8048, … |
| Placement - Seconds after midnight | int32 | 0 | 0 | 15298 | 50779, 46263, 51851, 37903, 52243, 52013, 34863, 52794, 56159, 42352 |
| Confirmation - Seconds after midnight | int32 | 0 | 0 | 15329 | 35812, 33457, 40478, 43379, 55253, 56870, 52117, 56171, 38311, 41010 |
| Arrival at Pickup - Seconds after midnight | int32 | 0 | 0 | 15357 | 52961, 46973, 54161, 39632, 54300, 40512, 37360, 53564, 58526, 43227 |
| Pickup - Seconds after midnight | int32 | 0 | 0 | 15289 | 52090, 43460, 40768, 47500, 55354, 44207, 39200, 54072, 55393, 53274 |
| Placement - Day of Month | int64 | 0 | 0 | 31 | 8, 13, 7, 14, 6, 28, 4, 18, 15, 11 |
| Placement - Weekday (Mo = 1) | int64 | 0 | 0 | 7 | 4, 5, 2, 3, 1, 6, 7 |
| Confirmation - Day of Month | int64 | 0 | 0 | 31 | 8, 13, 7, 14, 6, 28, 4, 18, 15, 5 |
| Confirmation - Weekday (Mo = 1) | int64 | 0 | 0 | 7 | 4, 5, 2, 3, 1, 6, 7 |
| Distance (KM) | int64 | 0 | 0 | 45 | 8, 5, 6, 7, 4, 9, 10, 3, 11, 14 |
| Time from Pickup to Arrival | int64 | 0 | 0 | 4015 | 1424, 885, 1057, 1046, 943, 1097, 917, 705, 1169, 1142 |
| month_class | int64 | 0 | 0 | 7 | 4, 0, 5, 2, 1, 3, 6 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1.334 | -0.635 | 920259 | 0.397 | log | 343196 | 346330 | exponential |

### Numeric features

<details>
<summary>Show the table (17 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Placement - Day of Month | 20461 | 15.6428 | 8.79106 | 1 | 31 |
| Placement - Weekday (Mo = 1) | 20461 | 3.24109 | 1.56866 | 1 | 7 |
| Confirmation - Day of Month | 20461 | 15.643 | 8.79103 | 1 | 31 |
| Confirmation - Weekday (Mo = 1) | 20461 | 3.24124 | 1.56859 | 1 | 7 |
| Distance (KM) | 20461 | 9.61825 | 5.67248 | 1 | 49 |
| Temperature | 16290 | 23.216 | 3.61702 | 11.2 | 32.1 |
| Precipitation in millimeters | 541 | 8.00148 | 17.2456 | 0.1 | 99.1 |
| Pickup Lat | 20461 | -1.28128 | 0.0306 | -1.4383 | -1.14717 |
| Pickup Long | 20461 | 36.8111 | 0.037755 | 36.6536 | 36.991 |
| Destination Lat | 20461 | -1.28263 | 0.0351035 | -1.4303 | -1.03023 |
| Destination Long | 20461 | 36.8113 | 0.0450358 | 36.6066 | 37.0168 |
| Time from Pickup to Arrival | 20461 | 1612.87 | 959.301 | 62 | 7883 |
| Placement - Seconds after midnight | 20461 | 46154.9 | 9086.43 | 23742 | 82021 |
| Confirmation - Seconds after midnight | 20461 | 46591.9 | 9137.94 | 24497 | 82762 |
| Arrival at Pickup - Seconds after midnight | 20461 | 47379 | 9144.12 | 25542 | 83400 |
| Pickup - Seconds after midnight | 20461 | 48087.8 | 9129.63 | 26360 | 83621 |
| month_class | 20461 | 2.75392 | 1.89554 | 0 | 6 |

</details>

### Categorical features

<details>
<summary>Show the table (16 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Personal or Business | 1 | Business | 16661 | 81.43 |
| Personal or Business | 2 | Personal | 3800 | 18.57 |
| Platform Type | 1 | 3 | 17333 | 84.71 |
| Platform Type | 2 | 1 | 2133 | 10.42 |
| Platform Type | 3 | 2 | 975 | 4.77 |
| Platform Type | 4 | 4 | 20 | 0.1 |
| Rider Id | 1 | Rider_Id_726 | 245 | 1.2 |
| Rider Id | 2 | Rider_Id_576 | 219 | 1.07 |
| Rider Id | 3 | Rider_Id_523 | 192 | 0.94 |
| Rider Id | 4 | Rider_Id_101 | 182 | 0.89 |
| Rider Id | 5 | Rider_Id_205 | 181 | 0.88 |
| User Id | 1 | User_Id_393 | 517 | 2.53 |
| User Id | 2 | User_Id_2330 | 306 | 1.5 |
| User Id | 3 | User_Id_3647 | 299 | 1.46 |
| User Id | 4 | User_Id_635 | 280 | 1.37 |
| User Id | 5 | User_Id_1500 | 277 | 1.35 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-0ce2-7363-b73a-0b3e844a4660 |
| checksum | v2:957977c05fca4e6d93543cb60a541ade439c47efbc1bfe76f3853d782124c989 |
| built_at | 2026-12-14T03:08:38+00:00 |
| path | sendy_logistics_challenge/01a27286-0ce2-7363-b73a-0b3e844a4660 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
