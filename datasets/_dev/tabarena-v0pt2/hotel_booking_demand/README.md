---
report_format: data-foundry-report-v2
unique_name: hotel_booking_demand
container_format: 2
checksum: v2:df1b6121610bd34bb016333e9f6dd0b459b9bdee0c770ca378a4e304d829d83c
build:
  uuid: 01a27280-4c64-723c-8bf9-ba0b5baa839f
  checksum: v2:df1b6121610bd34bb016333e9f6dd0b459b9bdee0c770ca378a4e304d829d83c
  built_at: '2026-12-14T03:02:22+00:00'
  path: hotel_booking_demand/01a27280-4c64-723c-8bf9-ba0b5baa839f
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
  n_rows: 81418
  n_features: 27
  dtypes:
    category: 12
    datetime64[ns]: 2
    float64: 2
    int64: 12
  n_test_dataset_rows: null
task:
  target: IsCanceled
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: IsCanceled
  time_on: arrival_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 3
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: "To define train/test splits, we define 9 points in time, the first of each\
    \ month from 1 October 2016 to 1 June 2017 (Lennart, 2026-11-11; Andrej, 2026-11-19:\
    \ nine, the target count; 1 September 2016 dropped). Using the available time\
    \ stamps we separate bookings that lie in the future, arrive within three months\
    \ and were not canceled yet as the test data. \\\n    The horizon, three months\
    \ of arrivals at monthly dates, is ours (checked by Lennart on 2026-11-11): the\
    \ source's system trains daily on all bookings on the books and predicts every\
    \ future arrival, showing demand a year ahead (Antonio, de Almeida and Nunes 2019,\
    \ Data Science Journal 18, 32), so no source sets three months; the length and\
    \ the dates come from the use case's revenue manager. Three months hold 38% to\
    \ 69% of the bookings open at a date (measured at 1 September 2016 to 1 January\
    \ 2017), where one month holds 15% to 36%, and they let the newest complete date\
    \ reach June 2017, where six months would stop at March. No gap is needed: a booking's\
    \ outcome is known by its arrival date, and training holds only bookings that\
    \ arrived before the date. \\\n    To account for the fact that, the available\
    \ bookings suddenly stop at the latest month (arrivals to 31 August 2017), the\
    \ latest prediction point is 1 June 2017, the newest date whose three months of\
    \ arrivals lie in the recorded period. This is necessary to avoid an unrealistic\
    \ distribution shift in the test data, as the later prediction points don't include\
    \ bookings  for later time points that would typically be available. \\\n    Newest\
    \ first, the nine dates test 6,511, 6,390, 6,015, 5,768, 4,578, 2,500, 2,474,\
    \ 3,228 and 4,314 bookings and train on 64,524, 60,693, 57,112, 53,850, 50,982,\
    \ 48,617, 45,946, 42,942 and 39,297 (79.3%, 74.5%, 70.1%, 66.1%, 62.6%, 59.7%,\
    \ 56.4%, 52.7% and 48.3% of the 81,418 bookings). One date trains on less than\
    \ half the bookings: 1 October 2016 (48.3%), the curator's exception (Lennart,\
    \ 2026-11-11; Andrej, 2026-11-19), beside the eight on 52.7% to 79.3%; no first-of-month\
    \ date before 1 November 2016 trains on half (the first date on half is 14 October\
    \ 2016, 50.1%). It adds the autumn arrivals of 2016, and 1 June 2017 the summer\
    \ peak of 2017. The test windows overlap in arrival months by design: each date\
    \ tests the next three months with the bookings known then. \\\n    To make sure\
    \ that the training data reflects the forecasting horizon, we remove all historical\
    \ bookings that were canceled more than three months in advance. Tested 2026-11-06:\
    \ training only on the arrived bookings that were open on one of the three monthly\
    \ prediction dates before their arrival, the condition of the test rows, ranks\
    \ the same (LightGBM, the nine dates of then, September 2016 to May 2017, ROC\
    \ AUC 0.810) and lowers the mean prediction from 0.216 to 0.176 against 0.149\
    \ cancelled in test (log loss 0.364 to 0.349), but leaves 30% to 50% of the bookings\
    \ for training; the 90-day rule stays (Andrej, 2026-11-11). \\\n    Training data\
    \ holds only bookings that arrive before the prediction point. Bookings with a\
    \ future arrival that were already cancelled at the prediction point are left\
    \ out: the future bookings known at that point are only the cancelled ones, so\
    \ they taught \"arrival in the test window = cancelled\" (100% of 867 such rows\
    \ on the split of 1 May 2017, against 12.5% cancelled in its test set; leak audit\
    \ 2026-09-24 and an independent probe, 2026-08-20). \\\n    We drop BookingChanges,\
    \ AssignedRoomType and RequiredCarParkingSpaces (and DepositType, see the curation\
    \ notes): per the data paper (Antonio et al. 2019, Table 1) they are recorded\
    \ until check-in or cancellation, and no cancelled booking has a parking space.\
    \ Note that the data paper takes every variable as of \"the day prior to each\
    \ booking's arrival\", later than our prediction point (up to three months before\
    \ arrival), so small post-prediction changes may remain in other columns."
  n_train:
    min: 39297
    max: 64524
  n_test:
    min: 2474
    max: 6511
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    dataset_duplicate_rows: Rows identical after dropping the post-outcome columns
      are separate bookings with the same attributes (e.g. several rooms of one group);
      exact source duplicates were already removed.
    splits_train_under_half: 'The curator''s exception (Lennart, 2026-11-11; Andrej,
      2026-11-19): 1 October 2016 trains on 48.3% of the bookings, beside eight dates
      on 52.7% to 79.3%; 1 September 2016 (44.0%) was dropped to reach the nine windows
      of the target, and no first-of-month date before 1 November 2016 trains on half.'
decisions: []
---

# hotel_booking_demand

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `IsCanceled`, scored with `roc_auc` on temporal splits by `arrival_date`. 81,418 rows and 27 features. Source: Other (2018).

Built as `01a27280-4c64-723c-8bf9-ba0b5baa839f` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a booking that arrives in the next three months be cancelled?

**Use case.** For example, on the first of each month a hotel's revenue manager estimates which bookings arriving in the next three months will be cancelled, to set overbooking and forecast occupancy.

**One row.** One booking at a resort hotel or a city hotel in Portugal, arrivals from July 2015 to August 2017; repeated records and same-day bookings are removed.

**Predicted.** Whether the booking is cancelled (29% of all bookings, 10.9% of the test bookings of the newest split).

**Known at prediction time.** The booking: hotel, booking and arrival dates, nights, guests, meal plan, country, market segment, channel, agent or company, room type, customer type, daily rate, special requests, days on the waiting list, and the guest's earlier bookings and cancellations.

**What the test data stands for.** Nine prediction dates, the first of each month from October 2016 to June 2017, the newest date whose three months of arrivals the data holds. The test data is the bookings made by then that arrive within three months and are not yet cancelled; training is the bookings that arrived before the date.

**Our changes to the source.** Training holds only bookings that arrived before the prediction date (the future bookings known then are all cancelled) and none cancelled over three months ahead; we drop fields recorded up to check-in (booking changes, assigned room, parking) and the deposit type, computed from payments up to arrival or cancellation.

> **Use case fit: approximate (a stand-in with a known gap).** The values are a snapshot of the day before arrival, up to three months after the prediction date, so changes made in between may remain; the hotels often learn the country only at check-in.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/hotel_booking_demand.md`](../../../../curation/records/hotel_booking_demand.md)
- The original source: <https://www.sciencedirect.com/science/article/pii/S2352340918315191#s0005>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/hotel_booking_demand/`. To get them:

```text
mkdir -p local-data-warehouse/hotel_booking_demand
wget -P local-data-warehouse/hotel_booking_demand/ https://ars.els-cdn.com/content/image/1-s2.0-S2352340918315191-mmc2.zip
unzip local-data-warehouse/hotel_booking_demand/1-s2.0-S2352340918315191-mmc2.zip -d local-data-warehouse/hotel_booking_demand/
rm local-data-warehouse/hotel_booking_demand/1-s2.0-S2352340918315191-mmc2.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/hotel_booking_demand   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/hotel_booking_demand   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.sciencedirect.com/science/article/pii/S2352340918315191#s0005 |
| year | 2018 |
| domain | business & marketing |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | antonio2019hotel |
| rows x columns | 81,418 x 28 |
| task.target | IsCanceled |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | IsCanceled |
| task.time_on | arrival_date |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | The data paper publishes the data without a prediction task or metric; the authors' earlier cancellation-prediction papers used other (non-public) data and reported several metrics (accuracy, precision, AUC), none set as the task's metric. |

<details>
<summary>Feature types: 10 categorical, 2 ordinal, 0 string, 2 datetime</summary>

- categorical (10): `Country`, `MarketSegment`, `DistributionChannel`, `ReservedRoomType`, `Agent`, `Company`, `CustomerType`, `hotel`, `IsRepeatedGuest`, `IsCanceled`
- ordinal (2): `Meal (SC        < BB        < HB        < FB       )`, `ArrivalDateMonth (January < February < March < April < May < June < July < August < September < October < November < December)`
- string (0): none
- datetime (2): `arrival_date`, `booking_date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{antonio2019hotel,
  title={Hotel booking demand datasets},
  author={Antonio, Nuno and de Almeida, Ana and Nunes, Luis},
  journal={Data in brief},
  volume={22},
  pages={41--49},
  year={2019},
  publisher={Elsevier}
}
```

</details>

## Sample rows

The first 5 of 81,418 rows of the final frame (the oldest rows: the frame is sorted by `arrival_date`); 12 of 28 columns, the target first. Cells are cut at 40 characters.

| IsCanceled | LeadTime | ArrivalDateYear | ArrivalDateMonth | ArrivalDateWeekNumber | ArrivalDateDayOfMonth | StaysInWeekendNights | StaysInWeekNights | Adults | Children | Babies | Meal |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 77 | 2015 | July | 27 | 1 | 2 | 5 | 2 | 0 | 0 | BB |
| No | 149 | 2015 | July | 27 | 1 | 2 | 5 | 2 | 0 | 0 | BB |
| No | 127 | 2015 | July | 27 | 1 | 2 | 5 | 2 | 0 | 0 | HB |
| No | 72 | 2015 | July | 27 | 1 | 2 | 4 | 2 | 0 | 0 | BB |
| No | 257 | 2015 | July | 27 | 1 | 0 | 2 | 2 | 0 | 0 | HB |

## Curation notes

- We concatenate the two datasets H1 (resort hotels) and H2 (city hotels). We add a column "hotel" to indicate the hotel type.
- Note: The paper shares several thoughts on data curation, looking at them can be insightful for understanding the data and its limitations.
- We remove 26.80% duplicates from the data. It is nearly impossible that so many bookings have are booked the same time (# days) in advance on the exact same date for the exact same date. As the paper mentioned that the data was joined from multiple databases, it can be assumed that many duplicates are a data collection artifact, rather than systematic. Therefore, although some duplicates might occur realistically, we remove all duplicates to avoid data leakage.
- We remove all bookings with a "LeadTime" of 0, assuming that bookings that are booked and canceled on the same day cannot be predicted.
- Note: The data would allow for a second target to predict no shows.
- We reconstruct the arrival date from the three columns "ArrivalDateYear", "ArrivalDateMonth", and "ArrivalDateDayOfMonth".
- We create a "booking_date" column by subtracting the "LeadTime" from the "arrival_date". This is necessary to further define the prediction point in time and to filter the data to avoid data leakage.
- To define train/test splits, we define 9 points in time each starting on the 1st of a month, 1 October 2016 to 1 June 2017 (Lennart, 2026-11-11; Andrej, 2026-11-19: nine, the target count). Using the available time stamps we separate bookings that lie in the future, and were not canceled yet as the test data.
- To account for the fact that, the available bookings suddenly stop at the latest month, the latest prediction point is 1 June 2017, the newest date whose three months of arrivals (2 June to 31 August 2017) lie in the recorded period. This is necessary to avoid an unrealistic distribution shift in the test data, as the later prediction points don't include bookings  for later time points that would typically be available.
- To make sure that the training data reflects the forecasting horizon, we remove all historical bookings that were canceled more than three months in advance. Tested 2026-11-06: training only on the arrived bookings that were open on one of the three monthly prediction dates before their arrival, the condition of the test rows, ranks the same (LightGBM, the nine dates of then, September 2016 to May 2017, ROC AUC 0.810) and lowers the mean prediction from 0.216 to 0.176 against 0.149 cancelled in test (log loss 0.364 to 0.349), but leaves 30% to 50% of the bookings for training; the 90-day rule stays (Andrej, 2026-11-11).
- Training holds only bookings that arrived before the prediction point. Future bookings already cancelled at that point are left out: the future bookings known then are all cancelled ones, so they would teach "future arrival = cancelled" (see the splits comment).
- We drop `DepositType` (Andrej, 2026-11-11): the data paper computes it from "the payments identified
  for the booking in the transaction (TR) table before the booking's arrival or cancellation date" (Antonio et
  al. 2019, Table 1), up to three months after the prediction date, and the release has no payment dates.
  "Non Refund" bookings were cancelled at 97.3% in the city hotel (843) and 84.6% in the resort (188), against
  30.2% and 25.0% without a deposit; LightGBM over the nine dates of 2026-11-06 (September 2016 to May 2017),
  three seeds: ROC AUC 0.811 without it, 0.810 with it (log loss 0.366 and 0.364).
- Snapshot and `ADR` (Andrej, 2026-11-12): one extract per hotel after September 2017 (check-outs run to 14 and
  7 September); booking fields rolled back to the day before arrival, `ADR` (lodging transactions over the
  nights) and `DaysInWaitingList` read at the extract. Kept: within cells of hotel, reserved room, arrival
  month, segment, guests and meal, cancelled and checked-out bookings have the same rate (median ratio 1.00);
  LightGBM over the seven dates of 2026-11-12 (November 2016 to May 2017), three seeds, ROC AUC 0.812 with it,
  0.810 without.
- After splitting, we remove "ReservationStatus" and "ReservationStatusDate" to avoid data leakage.
- Anomaly: The first recorded month for the city hotels shows an unusually high amount of cancellations.
- Cancellations rise over the period (from the v1 exploration, counted 2026-10-22 on the cleaned data, by arrival year): city 23.5% (2015, from July), 30.3% (2016), 35.1% (2017, to August); resort 20.7%, 23.7%, 30.3%, with a summer peak (resort 31-38% in July-August 2016 and 2017). The city anomaly above is July 2015 with 61% cancelled. LeadTime has a long tail: median 57 days, p90 209, max 737.
- ReservationStatus equals the target (Canceled or No-Show for every cancelled booking, Check-Out for every other one), and ReservationStatusDate tells it too: every booking whose last status change is after the arrival date was not cancelled (57,364), every one changed before arrival was (22,250; median 41 days before arrival, 28% more than 90 days before). Both are dropped after splitting (from the v1 exploration, counted 2026-10-22).
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 2 columns are ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`); 1 are calendar or compass cycles, in
  their usual order (the wrap is not shown); 1 hold a state outside the scale, placed by the curator's rule
  (missing when the column has no other missing value, else the lowest level; a state that is simply not on the
  scale, such as Other, is missing).
- The target (2026-11-01, CLEAN-25): `IsCanceled` ships its classes as words (1 is the event). Binary: "Yes" is
  the event, the class that sorts second, so it is the metrics' positive class.

## Splits

Custom temporal splits (`_make_splits`): 9 test window(s), each with its own train side. The test windows by `arrival_date`, as listed: 2017-06-02 to 2017-08-31 (6,511 test, 64,524 train rows); 2017-05-02 to 2017-07-31 (6,390 test, 60,693 train rows); 2017-04-02 to 2017-06-30 (6,015 test, 57,112 train rows); 2017-03-02 to 2017-05-31 (5,768 test, 53,850 train rows); 2017-02-02 to 2017-04-30 (4,578 test, 50,982 train rows); 2017-01-02 to 2017-03-31 (2,500 test, 48,617 train rows); 2016-12-02 to 2017-02-28 (2,474 test, 45,946 train rows); 2016-11-02 to 2017-01-31 (3,228 test, 42,942 train rows); 2016-10-02 to 2016-12-31 (4,314 test, 39,297 train rows).

To define train/test splits, we define 9 points in time, the first of each month from 1 October 2016 to 1 June 2017 (Lennart, 2026-11-11; Andrej, 2026-11-19: nine, the target count; 1 September 2016 dropped). Using the available time stamps we separate bookings that lie in the future, arrive within three months and were not canceled yet as the test data. \
    The horizon, three months of arrivals at monthly dates, is ours (checked by Lennart on 2026-11-11): the source's system trains daily on all bookings on the books and predicts every future arrival, showing demand a year ahead (Antonio, de Almeida and Nunes 2019, Data Science Journal 18, 32), so no source sets three months; the length and the dates come from the use case's revenue manager. Three months hold 38% to 69% of the bookings open at a date (measured at 1 September 2016 to 1 January 2017), where one month holds 15% to 36%, and they let the newest complete date reach June 2017, where six months would stop at March. No gap is needed: a booking's outcome is known by its arrival date, and training holds only bookings that arrived before the date. \
    To account for the fact that, the available bookings suddenly stop at the latest month (arrivals to 31 August 2017), the latest prediction point is 1 June 2017, the newest date whose three months of arrivals lie in the recorded period. This is necessary to avoid an unrealistic distribution shift in the test data, as the later prediction points don't include bookings  for later time points that would typically be available. \
    Newest first, the nine dates test 6,511, 6,390, 6,015, 5,768, 4,578, 2,500, 2,474, 3,228 and 4,314 bookings and train on 64,524, 60,693, 57,112, 53,850, 50,982, 48,617, 45,946, 42,942 and 39,297 (79.3%, 74.5%, 70.1%, 66.1%, 62.6%, 59.7%, 56.4%, 52.7% and 48.3% of the 81,418 bookings). One date trains on less than half the bookings: 1 October 2016 (48.3%), the curator's exception (Lennart, 2026-11-11; Andrej, 2026-11-19), beside the eight on 52.7% to 79.3%; no first-of-month date before 1 November 2016 trains on half (the first date on half is 14 October 2016, 50.1%). It adds the autumn arrivals of 2016, and 1 June 2017 the summer peak of 2017. The test windows overlap in arrival months by design: each date tests the next three months with the bookings known then. \
    To make sure that the training data reflects the forecasting horizon, we remove all historical bookings that were canceled more than three months in advance. Tested 2026-11-06: training only on the arrived bookings that were open on one of the three monthly prediction dates before their arrival, the condition of the test rows, ranks the same (LightGBM, the nine dates of then, September 2016 to May 2017, ROC AUC 0.810) and lowers the mean prediction from 0.216 to 0.176 against 0.149 cancelled in test (log loss 0.364 to 0.349), but leaves 30% to 50% of the bookings for training; the 90-day rule stays (Andrej, 2026-11-11). \
    Training data holds only bookings that arrive before the prediction point. Bookings with a future arrival that were already cancelled at the prediction point are left out: the future bookings known at that point are only the cancelled ones, so they taught "arrival in the test window = cancelled" (100% of 867 such rows on the split of 1 May 2017, against 12.5% cancelled in its test set; leak audit 2026-09-24 and an independent probe, 2026-08-20). \
    We drop BookingChanges, AssignedRoomType and RequiredCarParkingSpaces (and DepositType, see the curation notes): per the data paper (Antonio et al. 2019, Table 1) they are recorded until check-in or cancellation, and no cancelled booking has a parking space. Note that the data paper takes every variable as of "the day prior to each booking's arrival", later than our prediction point (up to three months before arrival), so small post-prediction changes may remain in other columns.

9 repeat(s) x 1 fold(s) with seed 4267; train 39,297 to 64,524 rows, test 2,474 to 6,511 rows. Prediction horizon: 3 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 64524 | 6511 | 2015-07-01 00:00:00 | 2017-05-31 00:00:00 | 2017-06-02 00:00:00 | 2017-08-31 00:00:00 |
| 1 | 0 | 60693 | 6390 | 2015-07-01 00:00:00 | 2017-04-30 00:00:00 | 2017-05-02 00:00:00 | 2017-07-31 00:00:00 |
| 2 | 0 | 57112 | 6015 | 2015-07-01 00:00:00 | 2017-03-31 00:00:00 | 2017-04-02 00:00:00 | 2017-06-30 00:00:00 |
| 3 | 0 | 53850 | 5768 | 2015-07-01 00:00:00 | 2017-02-28 00:00:00 | 2017-03-02 00:00:00 | 2017-05-31 00:00:00 |
| 4 | 0 | 50982 | 4578 | 2015-07-01 00:00:00 | 2017-01-31 00:00:00 | 2017-02-02 00:00:00 | 2017-04-30 00:00:00 |
| 5 | 0 | 48617 | 2500 | 2015-07-01 00:00:00 | 2016-12-31 00:00:00 | 2017-01-02 00:00:00 | 2017-03-31 00:00:00 |
| 6 | 0 | 45946 | 2474 | 2015-07-01 00:00:00 | 2016-11-30 00:00:00 | 2016-12-02 00:00:00 | 2017-02-28 00:00:00 |
| 7 | 0 | 42942 | 3228 | 2015-07-01 00:00:00 | 2016-10-31 00:00:00 | 2016-11-02 00:00:00 | 2017-01-31 00:00:00 |
| 8 | 0 | 39297 | 4314 | 2015-07-01 00:00:00 | 2016-09-30 00:00:00 | 2016-10-02 00:00:00 | 2016-12-31 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows hotel_booking_demand`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jun 2017 - Aug 2017 | 6511 | 0.793 | Yes 10.9% (about 708) | Yes 22.8% (about 14,731) | 7.363 | ArrivalDateYear (7.36), ArrivalDateMonth (6.60), ArrivalDateWeekNumber (5.69) | 5: Children, Babies, PreviousCancellations, ... | 0.0069 |
| 1 | May 2017 - Jul 2017 | 6390 | 0.745 | Yes 12.5% (about 800) | Yes 22.9% (about 13,926) | 8.027 | ArrivalDateYear (8.03), ArrivalDateMonth (6.90), ArrivalDateWeekNumber (5.77) | 5: Children, Babies, PreviousCancellations, ... | 0.0272 |
| 2 | Apr 2017 - Jun 2017 | 6015 | 0.701 | Yes 13.0% (about 779) | Yes 22.7% (about 12,964) | 8.836 | ArrivalDateYear (8.84), ArrivalDateMonth (7.08), ArrivalDateWeekNumber (5.94) | 5: Children, Babies, PreviousCancellations, ... | 0.0291 |
| 3 | Mar 2017 - May 2017 | 5768 | 0.661 | Yes 14.0% (about 806) | Yes 22.6% (about 12,159) | 6.9 | ArrivalDateMonth (6.90), ArrivalDateWeekNumber (5.65), ArrivalDateYear (1.72) | 5: Children, Babies, PreviousCancellations, ... | 0.0205 |
| 4 | Feb 2017 - Apr 2017 | 4578 | 0.626 | Yes 15.6% (about 712) | Yes 22.4% (about 11,420) | 7.001 | ArrivalDateMonth (7.00), ArrivalDateWeekNumber (5.80), ArrivalDateYear (1.87) | 5: Children, Babies, PreviousCancellations, ... | 0.0212 |
| 5 | Jan 2017 - Mar 2017 | 2500 | 0.597 | Yes 18.0% (about 450) | Yes 22.2% (about 10,817) | 7.523 | ArrivalDateMonth (7.52), ArrivalDateWeekNumber (7.19), ArrivalDateYear (1.91) | 5: Children, Babies, PreviousCancellations, ... | 0.0168 |
| 6 | Dec 2016 - Feb 2017 | 2474 | 0.564 | Yes 17.1% (about 423) | Yes 21.8% (about 10,023) | 8.137 | ArrivalDateMonth (8.14), ArrivalDateWeekNumber (6.69), ArrivalDateYear (2.02) | 5: Children, Babies, PreviousCancellations, ... | 0.0028 |
| 7 | Nov 2016 - Jan 2017 | 3228 | 0.527 | Yes 14.8% (about 478) | Yes 21.8% (about 9,344) | 8.422 | ArrivalDateMonth (8.42), ArrivalDateWeekNumber (7.23), ArrivalDateYear (2.20) | 5: Children, Babies, PreviousCancellations, ... | 0.0186 |
| 8 | Oct 2016 - Dec 2016 | 4314 | 0.483 | Yes 15.0% (about 647) | Yes 21.9% (about 8,586) | 7.711 | ArrivalDateMonth (7.71), ArrivalDateWeekNumber (6.55), ArrivalDateYear (2.47) | 5: Children, Babies, PreviousCancellations, ... | 0.0232 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 296 row(s) (0.4%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_rows_unused`: 9,906 row(s) (12.2%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 5 feature(s) mostly one value whose other values become much rarer or more common in a test window: `Children` (r0f0 8.70% of the train rows other than 0.0, 14.53% of the test rows); `PreviousCancellations` (r0f0 1.79% of the train rows other than 0.0, 0.29% of the test rows); `DaysInWaitingList` (r0f0 1.11% of the train rows other than 0.0, 0.05% of the test rows); `PreviousBookingsNotCanceled` (r1f0 3.66% of the train rows other than 0.0, 1.82% of the test rows); `IsRepeatedGuest` (r2f0 3.00% of the train rows other than 0, 1.33% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `dataset_duplicate_rows`: Rows identical after dropping the post-outcome columns are separate bookings with the same attributes (e.g. several rooms of one group); exact source duplicates were already removed.
- `splits_train_under_half`: The curator's exception (Lennart, 2026-11-11; Andrej, 2026-11-19): 1 October 2016 trains on 48.3% of the bookings, beside eight dates on 52.7% to 79.3%; 1 September 2016 (44.0%) was dropped to reach the nine windows of the target, and no first-of-month date before 1 November 2016 trains on half.

## Data checks

### Feature summary

<details>
<summary>Show the table (28 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Company | category | 76934 | 94.49 | 325 | 40, 223, 153, 45, 154, 219, 281, 174, 233, 51 |
| Agent | category | 8886 | 10.91 | 319 | 9, 240, 14, 7, 250, 241, 28, 8, 1, 6 |
| Country | category | 336 | 0.41 | 172 | PRT, GBR, FRA, ESP, DEU, IRL, ITA, BEL, BRA, NLD |
| IsCanceled | category | 0 | 0 | 2 | No, Yes |
| ArrivalDateMonth | category | 0 | 0 | 12 | August, July, May, April, June, March, October, September, February, December |
| Meal | category | 0 | 0 | 4 | BB , SC , HB , FB |
| MarketSegment | category | 0 | 0 | 8 | Online TA, Offline TA/TO, Direct, Groups, Corporate, Complementary, Aviation, U… |
| DistributionChannel | category | 0 | 0 | 5 | TA/TO, Direct, Corporate, GDS, Undefined |
| IsRepeatedGuest | category | 0 | 0 | 2 | 0, 1 |
| ReservedRoomType | category | 0 | 0 | 8 | A , D , E , F , G , B , C , H |
| CustomerType | category | 0 | 0 | 4 | Transient, Transient-Party, Contract, Group |
| hotel | category | 0 | 0 | 2 | city, resort |
| arrival_date | datetime64\[ns\] | 0 | 0 | 793 | 2017-04-29 00:00:00, 2017-05-25 00:00:00, 2016-06-26 00:00:00, 2017-07-15 00:00… |
| booking_date | datetime64\[ns\] | 0 | 0 | 977 | 2016-01-18 00:00:00, 2016-02-03 00:00:00, 2015-10-14 00:00:00, 2016-01-06 00:00… |
| Children | float64 | 4 | 0 | 5 | 0.0, 1.0, 2.0, 3.0, 10.0 |
| ADR | float64 | 0 | 0 | 8810 | 0.0, 75.0, 65.0, 85.0, 90.0, 95.0, 48.0, 99.0, 80.0, 126.0 |
| LeadTime | int64 | 0 | 0 | 478 | 1, 2, 3, 4, 5, 6, 7, 8, 12, 11 |
| ArrivalDateYear | int64 | 0 | 0 | 3 | 2016, 2017, 2015 |
| ArrivalDateWeekNumber | int64 | 0 | 0 | 53 | 33, 34, 32, 28, 30, 31, 29, 27, 18, 35 |
| ArrivalDateDayOfMonth | int64 | 0 | 0 | 31 | 17, 26, 2, 5, 19, 16, 12, 18, 11, 28 |
| StaysInWeekendNights | int64 | 0 | 0 | 17 | 0, 2, 1, 4, 3, 6, 5, 8, 7, 9 |
| StaysInWeekNights | int64 | 0 | 0 | 35 | 2, 1, 3, 5, 4, 0, 6, 10, 7, 8 |
| Adults | int64 | 0 | 0 | 14 | 2, 1, 3, 0, 4, 26, 20, 27, 5, 40 |
| Babies | int64 | 0 | 0 | 5 | 0, 1, 2, 9, 10 |
| PreviousCancellations | int64 | 0 | 0 | 15 | 0, 1, 2, 3, 11, 4, 5, 6, 13, 24 |
| PreviousBookingsNotCanceled | int64 | 0 | 0 | 70 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| DaysInWaitingList | int64 | 0 | 0 | 128 | 0, 63, 87, 44, 15, 122, 58, 48, 38, 77 |
| TotalOfSpecialRequests | int64 | 0 | 0 | 6 | 0, 1, 2, 3, 4, 5 |

</details>

### Target distribution

| IsCanceled | count | pct |
|---|---|---|
| No | 57746 | 70.93 |
| Yes | 23672 | 29.07 |

### Numeric features

<details>
<summary>Show the table (14 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| LeadTime | 81418 | 85.7573 | 86.2882 | 1 | 737 |
| ArrivalDateYear | 81418 | 2016.22 | 0.682707 | 2015 | 2017 |
| ArrivalDateWeekNumber | 81418 | 26.9564 | 13.4839 | 1 | 53 |
| ArrivalDateDayOfMonth | 81418 | 15.8263 | 8.8368 | 1 | 31 |
| StaysInWeekendNights | 81418 | 1.04979 | 1.04097 | 0 | 19 |
| StaysInWeekNights | 81418 | 2.73198 | 2.06532 | 0 | 50 |
| Adults | 81418 | 1.89394 | 0.627429 | 0 | 55 |
| Children | 81414 | 0.143305 | 0.462743 | 0 | 10 |
| Babies | 81418 | 0.0110418 | 0.115231 | 0 | 10 |
| PreviousCancellations | 81418 | 0.0296126 | 0.367328 | 0 | 26 |
| PreviousBookingsNotCanceled | 81418 | 0.155604 | 1.62128 | 0 | 71 |
| DaysInWaitingList | 81418 | 0.804601 | 10.3748 | 0 | 391 |
| ADR | 81418 | 107.977 | 54.7674 | -6.38 | 5400 |
| TotalOfSpecialRequests | 81418 | 0.723538 | 0.838231 | 0 | 5 |

</details>

### Categorical features

<details>
<summary>Show the table (59 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Agent | 1 | 9 | 27930 | 34.3 |
| Agent | 2 | 240 | 12369 | 15.19 |
| Agent | 3 | &lt;NA> | 8886 | 10.91 |
| Agent | 4 | 14 | 3220 | 3.95 |
| Agent | 5 | 7 | 3205 | 3.94 |
| ArrivalDateMonth | 1 | August | 10627 | 13.05 |
| ArrivalDateMonth | 2 | July | 9665 | 11.87 |
| ArrivalDateMonth | 3 | May | 7955 | 9.77 |
| ArrivalDateMonth | 4 | April | 7516 | 9.23 |
| ArrivalDateMonth | 5 | June | 7416 | 9.11 |
| Company | 1 | &lt;NA> | 76934 | 94.49 |
| Company | 2 | 40 | 745 | 0.92 |
| Company | 3 | 223 | 498 | 0.61 |
| Company | 4 | 153 | 169 | 0.21 |
| Company | 5 | 45 | 145 | 0.18 |
| Country | 1 | PRT | 24005 | 29.48 |
| Country | 2 | GBR | 10190 | 12.52 |
| Country | 3 | FRA | 8462 | 10.39 |
| Country | 4 | ESP | 6845 | 8.41 |
| Country | 5 | DEU | 5235 | 6.43 |
| CustomerType | 1 | Transient | 66572 | 81.77 |
| CustomerType | 2 | Transient-Party | 11366 | 13.96 |
| CustomerType | 3 | Contract | 3029 | 3.72 |
| CustomerType | 4 | Group | 451 | 0.55 |
| DistributionChannel | 1 | TA/TO | 66700 | 81.92 |
| DistributionChannel | 2 | Direct | 10189 | 12.51 |
| DistributionChannel | 3 | Corporate | 4356 | 5.35 |
| DistributionChannel | 4 | GDS | 168 | 0.21 |
| DistributionChannel | 5 | Undefined | 5 | 0.01 |
| IsCanceled | 1 | No | 57746 | 70.93 |
| IsCanceled | 2 | Yes | 23672 | 29.07 |
| IsRepeatedGuest | 1 | 0 | 79092 | 97.14 |
| IsRepeatedGuest | 2 | 1 | 2326 | 2.86 |
| MarketSegment | 1 | Online TA | 49614 | 60.94 |
| MarketSegment | 2 | Offline TA/TO | 13503 | 16.58 |
| MarketSegment | 3 | Direct | 9183 | 11.28 |
| MarketSegment | 4 | Groups | 4881 | 5.99 |
| MarketSegment | 5 | Corporate | 3546 | 4.36 |
| Meal | 1 | BB | 62812 | 77.15 |
| Meal | 2 | SC | 9322 | 11.45 |
| Meal | 3 | HB | 8936 | 10.98 |
| Meal | 4 | FB | 348 | 0.43 |
| ReservedRoomType | 1 | A | 52134 | 64.03 |
| ReservedRoomType | 2 | D | 16678 | 20.48 |
| ReservedRoomType | 3 | E | 5693 | 6.99 |
| ReservedRoomType | 4 | F | 2626 | 3.23 |
| ReservedRoomType | 5 | G | 1920 | 2.36 |
| arrival_date | 1 | 2017-04-29 00:00:00 | 233 | 0.29 |
| arrival_date | 2 | 2017-05-25 00:00:00 | 208 | 0.26 |
| arrival_date | 3 | 2016-06-26 00:00:00 | 207 | 0.25 |
| arrival_date | 4 | 2017-07-15 00:00:00 | 204 | 0.25 |
| arrival_date | 5 | 2017-04-13 00:00:00 | 201 | 0.25 |
| booking_date | 1 | 2016-01-18 00:00:00 | 309 | 0.38 |
| booking_date | 2 | 2016-02-03 00:00:00 | 308 | 0.38 |
| booking_date | 3 | 2015-10-14 00:00:00 | 289 | 0.35 |
| booking_date | 4 | 2016-01-06 00:00:00 | 275 | 0.34 |
| booking_date | 5 | 2017-01-16 00:00:00 | 272 | 0.33 |
| hotel | 1 | city | 50527 | 62.06 |
| hotel | 2 | resort | 30891 | 37.94 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27280-4c64-723c-8bf9-ba0b5baa839f |
| checksum | v2:df1b6121610bd34bb016333e9f6dd0b459b9bdee0c770ca378a4e304d829d83c |
| built_at | 2026-12-14T03:02:22+00:00 |
| path | hotel_booking_demand/01a27280-4c64-723c-8bf9-ba0b5baa839f |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
