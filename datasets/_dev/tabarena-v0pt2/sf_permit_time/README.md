---
report_format: data-foundry-report-v2
unique_name: sf_permit_time
container_format: 2
checksum: v2:092052048c445a134bcfdda4adf8e5342bffe053a9786ff7233424e4b98e9edb
build:
  uuid: 01a27286-6578-79ce-9296-53a5a1dd55b9
  checksum: v2:092052048c445a134bcfdda4adf8e5342bffe053a9786ff7233424e4b98e9edb
  built_at: '2026-12-14T03:09:04+00:00'
  path: sf_permit_time/01a27286-6578-79ce-9296-53a5a1dd55b9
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
  n_rows: 99847
  n_features: 37
  dtypes:
    category: 14
    datetime64[ns]: 1
    float64: 9
    string: 14
  n_test_dataset_rows: null
task:
  target: DaysToIssue
  problem_type: regression
  metric: rmsle
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: Filed Date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 8
  n_folds: 1
  random_state: 4267
  time_horizon: 6
  time_horizon_unit: months
  time_gap: 6
  time_gap_unit: months
  reason: 'A model refit at the start of each half-year predicts the days to issue
    of the permits filed in the next six months. The days to issue are known only
    once a permit is issued and have a long tail (p90 315 days), so many recent permits
    are still open at a refit and the issued ones are the fast ones. The gap leaves
    out the newest filings, and older permits still open at the refit are left out
    of that window''s training rows (decision table). The test windows walk back from
    the second half of 2023, the newest filings kept (see curation_comments), while
    the training side keeps at least 50% of the rows: 8 windows, 2020-H1 to 2023-H2,
    newest first, with 52,851 to 89,314 training rows. The convention''s 9 windows
    for a dataset of this size do not fit above the 50% floor with the gap.'
  n_train:
    min: 52851
    max: 89314
  n_test:
    min: 3758
    max: 6878
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Eight windows against the nine an IID split of
      99,847 permits would get (SPLIT-33): with half-year windows and the six-month
      gap, a ninth window would train on less than half the permits. The splits comment
      names the target, the count reached and what stops more (SPLIT-15; Lennart,
      2026-11-26).'
    dataset_constant_column: 'The flagged columns are Y-or-missing flags (e.g. Fire
      Only Permit: Y in 12,204 rows); missing means the flag is not set, so they are
      not constant.'
decisions:
- Training rows are permits filed six months or more before the window and issued
  before it starts
---

# sf_permit_time

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `DaysToIssue`, scored with `rmsle` on temporal splits by `Filed Date`. 99,847 rows and 37 features. Source: GOV Website (2026).

Built as `01a27286-6578-79ce-9296-53a5a1dd55b9` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How many days will San Francisco take to issue a building permit that has just been filed?

**Use case.** For example, at filing the city's permit office or the applicant estimates how long the permit will take, to plan staff or the construction schedule.

**One row.** One building permit filed in San Francisco from 2015 to 2023 and issued by the download in February 2026, without the quick miscellaneous permits (99,847 permits).

**Predicted.** The days from filing to issue, on a log scale; one permit in ten takes more than 315 days.

**Known at prediction time.** The permit type and description, the address and location, the existing and proposed use, occupancy and construction type, stories and units, the estimated cost, the plan sets, how it was submitted, and flags such as site permit or fire-only.

**What the test data stands for.** Each test window is a half-year of filings, 2020 to 2023; training is the permits filed at least six months earlier and issued before the window starts, as for a model refit every six months.

**Our changes to the source.** We keep filings before 2024, as later ones still miss their slow permits, drop dates and fields recorded after filing, and leave a six-month gap before each test window.

> **Use case fit: direct (the rows, features and split mirror the use case).** Everything the model sees is known at filing, and the windows mirror a refit with the permits issued by then. Permits never issued are not in the data, so the task is the wait of a permit that gets issued.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/sf_permit_time.md`](../../../../curation/records/sf_permit_time.md)
- The original source: <https://data.sf.gov/Housing-and-Buildings/Building-Permits/i98e-djp9>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/sf_permit_time/`. To get them:

```text
We re-collected the data similar to how the data from Kaggle was created.

We download the Building Permits table from the San Francisco open data portal
(https://data.sf.gov/Housing-and-Buildings/Building-Permits/i98e-djp9; formerly data.sfgov.org), filtered to
permits filed from 1st of January 2015 until 31st of December 2025 (`filed_date`), as a CSV file. Due to API
limits, this must be done manually in the portal's query editor. Our copy was downloaded on 2026-02-05 (the
latest issued date in it is 2026-02-04); the table changes daily, so a new download gives different data.

We save the file in the root dir as Building_Permits_20260205.csv
mkdir -p local-data-warehouse/sf_permit_time && mv Building_Permits_20260205.csv local-data-warehouse/sf_permit_time
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/sf_permit_time   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/sf_permit_time   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://data.sf.gov/Housing-and-Buildings/Building-Permits/i98e-djp9 |
| year | 2026 |
| domain | business & marketing |
| license | Open Data Commons Public Domain Dedication and License |
| data_tags | Non-IID, Temporal |
| reference | SanFrancisco2026BuildingPermits |
| rows x columns | 99,847 x 38 |
| task.target | DaysToIssue |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | Filed Date |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0 |
| reason | The source is the City of San Francisco's open-data Building Permits table (DataSF), with no prediction task or metric; the task (time to issue at filing) is ours. For a waiting time of days to years the error that matters is relative to the time, so RMSLE on the days. |
| target scale | ships on the `log` scale for modelling; scored on the original scale after the inverse of `log` |

<details>
<summary>Feature types: 12 categorical, 2 ordinal, 14 string, 1 datetime</summary>

- categorical (12): `Permit Type Definition`, `DescriptionIsStandardPhrase`, `Structural Notification`, `Voluntary Soft-Story Retrofit`, `Fire Only Permit`, `TIDF Compliance`, `Site Permit`, `Application Submission Method`, `supervisor_district`, `neighborhoods_analysis_boundaries`, `point_source`, `reroof`
- ordinal (2): `Existing Construction Type Description (constr type 1 < constr type 2 < constr type 3 < constr type 4 < wood frame (5))`, `Proposed Construction Type Description (constr type 1 < constr type 2 < constr type 3 < constr type 4 < wood frame (5))`
- string (14): `Block`, `Lot`, `Street Number`, `Street Number Suffix`, `Street Name`, `Street Suffix`, `Unit`, `Unit Suffix`, `Description`, `Existing Use`, `Proposed Use`, `Existing Occupancy`, `Proposed Occupancy`, `Zipcode`
- datetime (1): `Filed Date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{SanFrancisco2026BuildingPermits,
  author = {{City and County of San Francisco}},
  title  = {Building Permits},
  year   = {2026},
  howpublished = {\url{https://data.sf.gov/Housing-and-Buildings/Building-Permits/i98e-djp9/about_data}},
  note   = {DataSF Open Data Portal dataset, Accessed: 2026-02-05}
}
```

</details>

## Sample rows

The first 5 of 99,847 rows of the final frame (the oldest rows: the frame is sorted by `Filed Date`); 12 of 38 columns, the target first. Cells are cut at 40 characters.

| DaysToIssue | Permit Type Definition | Block | Lot | Street Number | Street Number Suffix | Street Name | Street Suffix | Unit | Unit Suffix | Description | Filed Date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.15106 | additions alterations or repairs | 2192 | 032 | 1625 |  | Quintara | St |  |  | remove (e) 160 sq.ft. attached green ho… | 2015-01-02 09:19:47 |
| 5.54478 | additions alterations or repairs | 1014 | 073 | 3974 |  | Sacramento | St |  |  | configuration of lower unit & associate… | 2015-01-02 11:04:27 |
| 3.29542 | otc alterations permit | 3731 | 119 | 47 |  | Moss | St |  |  | install 52 sprinklers per nfpa #13-r & … | 2015-01-02 14:04:57 |
| 3.46629 | otc alterations permit | 3583 | 007 | 532 |  | Noe | St |  |  | partial foundation replacement, grade b… | 2015-01-02 14:22:22 |
| 2.4773 | otc alterations permit | 3721 | 050 | 143 |  | 02nd | St |  |  | tenant improvement, 4th flr: new partit… | 2015-01-02 14:32:49 |

## Curation notes

We start with the Building Permits table of the San Francisco open data portal (permits filed 2015 to 2025, downloaded 2026-02-05).

- Prediction point: at filing. Target: the log of the days from Filed Date to Issued Date, for permits issued at least one day after filing; waiting a day is no burden, and same-day permits hold unresolvable data errors.
- Cohort: permits filed before 2024. The download holds only permits issued by then, so recent filings miss their slowest permits: 1.8-5.3% are still open for 2015-2021, 10.2% for 2023 and 21.5% for 2025. In October 2026 the 2023 tail had settled (p90 216 -> 222 days), the 2025 one had not (97 -> 160).
- Cohort: no miscellaneous permits (numbers starting with "M"); they are approved automatically or very fast and shift the distribution.
- Cohort: issued or complete permits (Current Status), one per primary address (Primary Address Flag, as in the portal's deduplicated table) and with a location; a permit without one is a data error.
- We drop the dates recorded after filing (Issued, Completed, First Construction Document, approved_date, Current Status and Last Permit Activity dates), Current Status, Revised Cost (most likely set at plan review), the ordinal codes of Permit Type and the construction types, Permit Creation Date (a system log date), ADU (deprecated from 2025), Record ID, Permit Number and the portal's load metadata.
- Location (WKT "POINT (lon lat)") becomes longitude and latitude. DescriptionIsStandardPhrase marks descriptions filed more than 100 times before 2020, the start of the oldest test window, so it counts no filing of a test window (until 2026-10-19 it counted the whole table). Nearly empty columns (some with 20 values) stay for the pipeline to handle.
- Split: training holds only the permits issued before the window starts, after a six-month gap (splits_comment, decision table). At a window start 3.0-6.7% of the earlier permits are still open (median 310-520 days to issue); with their labels and the filing time as a number, LightGBM learned the 2020 slowdown from permits issued during the test window (RMSE 1.19 instead of 1.52 on 2020-H2). A one-month gap, as in brazilian_ecommerce, is too short: 21-34% of the permits filed 1-6 months before a window are still open, and LightGBM trained on the rest predicts 0.58 log days too fast.
- Anomaly: Current Status is read at the download, so the status filter also drops 4,316 permits that were issued and later expired (2,764), cancelled (1,093), reinstated, suspended or revoked (4.1% of the cohort). We keep the filter.
- Permits per filing year in the cleaned data (from the v1 exploration, counted 2026-10-22): 11,958 (2015), 11,840 (2016), 12,006 (2017), 12,786 (2018), 12,194 (2019), 10,636 (2020), 9,915 (2021), 9,449 (2022), 9,063 (2023).
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 2 columns are ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`).
- Fields rewritten after filing (checked 2026-11-06): the table rewrites rows (each carries the time of its
  last change), but comparing the February 2026 download with a read of November 2026 for the 18,420 permits
  filed in 2022-2023, the kept fields stayed put after the issue (one description changed; costs, uses, units,
  stories, types and flags none), while the revised cost differs from the estimated cost for 28.5%: the
  review's changes go to Revised Cost, which we drop.
- Re-read due around 2027-02-06 (Andrej, 2026-11-10): the read of 6 November 2026 of the 4,106 permits filed
  since 2025 and still open is saved; three months on, read the same permits by permit number from the API
  and count the changes in the kept fields among those issued since, to see whether the review rewrites them
  before the issue. Reopen the split question if any field changes for more than a few permits.

## Splits

Expanding-window temporal splits: 8 test window(s) of 6 months, walking back from the newest data, newest first; train is all earlier data up to a gap of 6 months. Each train side keeps only the rows whose label was known (by `_issued`) before its window starts. The test windows by `Filed Date`, as listed: 2023-07-03 to 2023-12-29 (4,356 test, 89,314 train rows); 2023-01-03 to 2023-06-30 (4,707 test, 84,641 train rows); 2022-07-01 to 2022-12-30 (4,704 test, 79,799 train rows); 2022-01-03 to 2022-06-30 (4,745 test, 75,046 train rows); 2021-07-01 to 2021-12-31 (4,572 test, 69,535 train rows); 2021-01-04 to 2021-06-30 (5,343 test, 62,660 train rows); 2020-07-01 to 2020-12-31 (6,878 test, 58,717 train rows); 2020-01-02 to 2020-06-30 (3,758 test, 52,851 train rows).

A model refit at the start of each half-year predicts the days to issue of the permits filed in the next six months. The days to issue are known only once a permit is issued and have a long tail (p90 315 days), so many recent permits are still open at a refit and the issued ones are the fast ones. The gap leaves out the newest filings, and older permits still open at the refit are left out of that window's training rows (decision table). The test windows walk back from the second half of 2023, the newest filings kept (see curation_comments), while the training side keeps at least 50% of the rows: 8 windows, 2020-H1 to 2023-H2, newest first, with 52,851 to 89,314 training rows. The convention's 9 windows for a dataset of this size do not fit above the 50% floor with the gap.

8 repeat(s) x 1 fold(s) with seed 4267; train 52,851 to 89,314 rows, test 3,758 to 6,878 rows. Prediction horizon: 6 months. Gap between train and test: 6 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 89314 | 4356 | 2015-01-02 09:19:47 | 2022-12-30 15:53:43 | 2023-07-03 07:45:23 | 2023-12-29 14:27:45 |
| 1 | 0 | 84641 | 4707 | 2015-01-02 09:19:47 | 2022-06-30 15:21:53 | 2023-01-03 08:13:55 | 2023-06-30 15:29:38 |
| 2 | 0 | 79799 | 4704 | 2015-01-02 09:19:47 | 2021-12-31 12:20:09 | 2022-07-01 08:23:59 | 2022-12-30 15:53:43 |
| 3 | 0 | 75046 | 4745 | 2015-01-02 09:19:47 | 2021-06-30 15:40:27 | 2022-01-03 11:00:47 | 2022-06-30 15:52:13 |
| 4 | 0 | 69535 | 4572 | 2015-01-02 09:19:47 | 2020-12-31 14:26:47 | 2021-07-01 07:52:44 | 2021-12-31 12:20:09 |
| 5 | 0 | 62660 | 5343 | 2015-01-02 09:19:47 | 2020-06-30 16:08:58 | 2021-01-04 07:15:43 | 2021-06-30 15:40:27 |
| 6 | 0 | 58717 | 6878 | 2015-01-02 09:19:47 | 2019-12-31 15:10:21 | 2020-07-01 06:48:36 | 2020-12-31 15:09:15 |
| 7 | 0 | 52851 | 3758 | 2015-01-02 09:19:47 | 2019-06-28 15:56:37 | 2020-01-02 08:16:17 | 2020-06-30 16:21:12 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows sf_permit_time`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jul 2023 - Dec 2023 | 4356 | 0.895 | mean 3.065, median 3.04, p10 0.7834, p90 5.4 | mean 3.305, median 3.293, p10 1.084, p90 5.653 | 0.1 | Existing Units (0.10), Proposed Units (0.10), neighborhoods_analysis_boundaries… | 1: Plansets | 0 |
| 1 | Jan 2023 - Jun 2023 | 4707 | 0.848 | mean 2.984, median 2.839, p10 0.7483, p90 5.313 | mean 3.277, median 3.251, p10 1.068, p90 5.66 | 0.088 | Existing Units (0.09), neighborhoods_analysis_boundaries (0.08), Proposed Units… | 1: Plansets | 0.0011 |
| 2 | Jul 2022 - Dec 2022 | 4704 | 0.799 | mean 3.395, median 3.333, p10 1.095, p90 5.758 | mean 3.293, median 3.292, p10 1.077, p90 5.652 | 0.047 | neighborhoods_analysis_boundaries (0.05), Existing Units (0.04), Proposed Units… | 1: Plansets | 0 |
| 3 | Jan 2022 - Jun 2022 | 4745 | 0.752 | mean 3.259, median 3.176, p10 1.073, p90 5.676 | mean 3.281, median 3.257, p10 1.079, p90 5.635 | 0.097 | Proposed Units (0.10), Existing Units (0.09), neighborhoods_analysis_boundaries… | 1: Plansets | 0.0002 |
| 4 | Jul 2021 - Dec 2021 | 4572 | 0.696 | mean 3.328, median 3.334, p10 1.104, p90 5.604 | mean 3.206, median 3.098, p10 1.039, p90 5.614 | 0.12 | Proposed Units (0.12), Existing Units (0.11), neighborhoods_analysis_boundaries… | 1: Plansets | 0 |
| 5 | Jan 2021 - Jun 2021 | 5343 | 0.628 | mean 3.927, median 3.911, p10 2.083, p90 5.802 | mean 3.156, median 3.045, p10 1.014, p90 5.602 | 0.265 | Fire Only Permit (0.26), Estimated Cost (0.06), Proposed Construction Type Desc… | 1: Plansets | 0 |
| 6 | Jul 2020 - Dec 2020 | 6878 | 0.588 | mean 3.811, median 3.871, p10 1.751, p90 5.605 | mean 3.14, median 3.039, p10 1.021, p90 5.579 | 0.222 | Fire Only Permit (0.22), reroof (0.06), Estimated Cost (0.05) | 1: Plansets | 0 |
| 7 | Jan 2020 - Jun 2020 | 3758 | 0.529 | mean 3.235, median 2.996, p10 0.6971, p90 5.842 | mean 3.139, median 3.009, p10 1.013, p90 5.595 | 0.161 | reroof (0.16), Proposed Units (0.08), Estimated Cost (0.08) | 1: Plansets | 0 |

## Decisions

### 1. Training rows are permits filed six months or more before the window and issued before it starts

The days to issue are known only once a permit is issued, and many permits filed shortly before a window are still open when it starts; the issued ones are the fast ones. The six-month gap leaves out the newest filings, and the older permits still open at the start are left out of that window's training rows.

| window start | test rows | train rows | train rows left out (issued after the start) | still open at the start: filed 1-6 months before | filed 6-12 months before |
|---|---|---|---|---|---|
| 2023-07 | 4356 | 89314 | 1470 | 21% | 13% |
| 2023-01 | 4707 | 84641 | 1439 | 27% | 11% |
| 2022-07 | 4704 | 79799 | 1536 | 24% | 10% |
| 2022-01 | 4745 | 75046 | 1717 | 25% | 11% |
| 2021-07 | 4572 | 69535 | 1885 | 29% | 11% |
| 2021-01 | 5343 | 62660 | 1882 | 33% | 12% |
| 2020-07 | 6878 | 58717 | 2067 | 34% | 15% |
| 2020-01 | 3758 | 52851 | 1604 | 22% | 9% |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 18 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_rows_unused`: 193 row(s) (0.2%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `Plansets` (r0f0 9.80% of the train rows other than 2.0, 16.21% of the test rows); `DescriptionIsStandardPhrase` (r0f0 0.63% of the train rows other than False, 1.17% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Eight windows against the nine an IID split of 99,847 permits would get (SPLIT-33): with half-year windows and the six-month gap, a ninth window would train on less than half the permits. The splits comment names the target, the count reached and what stops more (SPLIT-15; Lennart, 2026-11-26).
- `dataset_constant_column`: The flagged columns are Y-or-missing flags (e.g. Fire Only Permit: Y in 12,204 rows); missing means the flag is not set, so they are not constant.

## Data checks

### Feature summary

<details>
<summary>Show the table (38 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| TIDF Compliance | category | 99846 | 100 | 1 | P |
| Voluntary Soft-Story Retrofit | category | 99836 | 99.99 | 1 | Y |
| reroof | category | 98690 | 98.84 | 1 | Y |
| Site Permit | category | 96296 | 96.44 | 1 | Y |
| Structural Notification | category | 93203 | 93.35 | 1 | Y |
| Fire Only Permit | category | 87643 | 87.78 | 1 | Y |
| Proposed Construction Type Description | category | 4783 | 4.79 | 5 | wood frame (5), constr type 1, constr type 3, constr type 2, constr type 4 |
| Existing Construction Type Description | category | 4374 | 4.38 | 5 | wood frame (5), constr type 1, constr type 3, constr type 2, constr type 4 |
| Permit Type Definition | category | 0 | 0 | 8 | otc alterations permit, additions alterations or repairs, sign - erect, demolit… |
| Application Submission Method | category | 0 | 0 | 3 | in-house, epr website, website |
| supervisor_district | category | 0 | 0 | 11 | 3.0, 6.0, 8.0, 2.0, 9.0, 7.0, 5.0, 1.0, 10.0, 4.0 |
| neighborhoods_analysis_boundaries | category | 0 | 0 | 41 | Financial District/South Beach, Mission, Sunset/Parkside, West of Twin Peaks, S… |
| point_source | category | 0 | 0 | 2 | eas_address_point, parcel_centroid |
| DescriptionIsStandardPhrase | category | 0 | 0 | 2 | False, True |
| Filed Date | datetime64\[ns\] | 0 | 0 | 97993 | 2015-11-03 11:55:38, 2020-06-12 19:52:07, 2015-06-09 08:59:11, 2020-06-12 19:52… |
| Existing Units | float64 | 18002 | 18.03 | 360 | 1.0, 0.0, 2.0, 6.0, 3.0, 4.0, 12.0, 5.0, 8.0, 9.0 |
| Proposed Units | float64 | 17375 | 17.4 | 377 | 1.0, 0.0, 2.0, 3.0, 6.0, 4.0, 12.0, 5.0, 8.0, 7.0 |
| Number of Proposed Stories | float64 | 4481 | 4.49 | 66 | 2.0, 3.0, 4.0, 1.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0 |
| Number of Existing Stories | float64 | 3953 | 3.96 | 65 | 2.0, 3.0, 4.0, 1.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0 |
| Estimated Cost | float64 | 161 | 0.16 | 9494 | 1.0, 10000.0, 5000.0, 20000.0, 50000.0, 30000.0, 15000.0, 25000.0, 40000.0, 100… |
| Plansets | float64 | 0 | 0 | 7 | 2.0, 0.0, 1.0, 3.0, 4.0, 9.0, 7.0 |
| DaysToIssue | float64 | 0 | 0 | 97742 | 0.0119, 5.5706, 0.0451, 0.0108, 0.6973, 5.5706, 0.0324, 0.0429, 0.0142, 0.0392 |
| Location_Longitude | float64 | 0 | 0 | 39869 | -122.395, -122.3971, -122.4768, -122.4018, -122.398, -122.4035, -122.3996, -122… |
| Location_Latitude | float64 | 0 | 0 | 39863 | 37.794, 37.7899, 37.7285, 37.7898, 37.793, 37.7926, 37.7946, 37.7766, 37.7896, … |
| Unit Suffix | string | 98874 | 99.03 | 117 | A, PARCEL A, B, C, BLDG 1, D, E, COMML, C102, PARCEL B |
| Street Number Suffix | string | 98590 | 98.74 | 12 | A, B, V, C, D, E, K, P, L, G |
| Unit | string | 86871 | 87 | 452 | 0, 1, 101, 2, 3, 4, 201, 534, 5, 401 |
| Proposed Use | string | 5713 | 5.72 | 93 | 1 family dwelling, apartments, office, 2 family dwelling, retail sales, food/be… |
| Proposed Occupancy | string | 4315 | 4.32 | 1768 | R-3, R-2, B, B,M, B,M,S-2, R-2,B, B,R-2, M, R-2,M, M,B |
| Existing Use | string | 4002 | 4.01 | 90 | 1 family dwelling, apartments, office, 2 family dwelling, retail sales, food/be… |
| Existing Occupancy | string | 3588 | 3.59 | 1585 | R-3, R-2, B, B,M, M, B,M,S-2, R-2,B, B,R-2, M,B, R-2,M |
| Street Suffix | string | 1844 | 1.85 | 17 | St, Av, Bl, Dr, Wy, Tr, Ct, Pl, Ln, Rd |
| Description | string | 9 | 0.01 | 96828 | reroofing, soft story retrofit per sfebc chapter 4d engineering criteria 2016 c… |
| Zipcode | string | 7 | 0.01 | 27 | 94110, 94105, 94103, 94109, 94114, 94117, 94107, 94118, 94115, 94123 |
| Block | string | 0 | 0 | 4813 | 3708, 3710, 3721, 3713, 3707, 3709, 3717, 3735, 0289, 3720 |
| Lot | string | 0 | 0 | 881 | 001, 007, 008, 009, 003, 004, 006, 002, 005, 012 |
| Street Number | string | 0 | 0 | 4612 | 1, 101, 100, 50, 201, 555, 300, 2, 350, 333 |
| Street Name | string | 0 | 0 | 1599 | Market, California, Mission, Montgomery, Geary, 03rd, Folsom, Howard, Bush, 02nd |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.13 | -3.085 | 3.05 | 1.08 | log | 439266 | 9.37985e+07 | exponential |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Number of Existing Stories | 95894 | 6.93586 | 10.3074 | 0 | 67 |
| Number of Proposed Stories | 95366 | 6.99868 | 10.3146 | 0 | 118 |
| Estimated Cost | 99686 | 260783 | 4.12564e+06 | 0 | 5.37959e+08 |
| Existing Units | 81845 | 19.393 | 84.588 | 0 | 1907 |
| Proposed Units | 82472 | 20.5758 | 84.7109 | 0 | 1907 |
| Plansets | 99847 | 1.79736 | 0.604394 | 0 | 9 |
| DaysToIssue | 99847 | 3.31907 | 1.74629 | 2.31479e-05 | 8.13968 |
| Location_Longitude | 99847 | -122.429 | 0.0295533 | -122.511 | -122.363 |
| Location_Latitude | 99847 | 37.7698 | 0.0239429 | 37.7082 | 37.8298 |

### Categorical features

<details>
<summary>Show the table (119 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Application Submission Method | 1 | in-house | 99840 | 99.99 |
| Application Submission Method | 2 | epr website | 5 | 0.01 |
| Application Submission Method | 3 | website | 2 | 0 |
| Block | 1 | 3708 | 941 | 0.94 |
| Block | 2 | 3710 | 480 | 0.48 |
| Block | 3 | 3721 | 450 | 0.45 |
| Block | 4 | 3713 | 448 | 0.45 |
| Block | 5 | 3707 | 431 | 0.43 |
| Description | 1 | reroofing | 483 | 0.48 |
| Description | 2 | soft story retrofit per sfebc chapter 4d engineering criteria 20... | 178 | 0.18 |
| Description | 3 | re-roofing | 104 | 0.1 |
| Description | 4 | reroofing. | 95 | 0.1 |
| Description | 5 | soft story retrofit per sfebc chapter 4d: 2016 cebc appendix a-4 | 74 | 0.07 |
| DescriptionIsStandardPhrase | 1 | False | 99186 | 99.34 |
| DescriptionIsStandardPhrase | 2 | True | 661 | 0.66 |
| Existing Construction Type Description | 1 | wood frame (5) | 62303 | 62.4 |
| Existing Construction Type Description | 2 | constr type 1 | 22366 | 22.4 |
| Existing Construction Type Description | 3 | constr type 3 | 7427 | 7.44 |
| Existing Construction Type Description | 4 | &lt;NA> | 4374 | 4.38 |
| Existing Construction Type Description | 5 | constr type 2 | 3092 | 3.1 |
| Existing Occupancy | 1 | R-3 | 34470 | 34.52 |
| Existing Occupancy | 2 | R-2 | 19321 | 19.35 |
| Existing Occupancy | 3 | B | 14096 | 14.12 |
| Existing Occupancy | 4 | &lt;NA> | 3588 | 3.59 |
| Existing Occupancy | 5 | B,M | 2686 | 2.69 |
| Existing Use | 1 | 1 family dwelling | 26603 | 26.64 |
| Existing Use | 2 | apartments | 21751 | 21.78 |
| Existing Use | 3 | office | 19296 | 19.33 |
| Existing Use | 4 | 2 family dwelling | 8289 | 8.3 |
| Existing Use | 5 | retail sales | 5622 | 5.63 |
| Filed Date | 1 | 2015-11-03 11:55:38 | 7 | 0.01 |
| Filed Date | 2 | 2020-06-12 19:52:07 | 7 | 0.01 |
| Filed Date | 3 | 2015-06-09 08:59:11 | 7 | 0.01 |
| Filed Date | 4 | 2020-06-12 19:52:08 | 6 | 0.01 |
| Filed Date | 5 | 2017-12-11 09:07:51 | 6 | 0.01 |
| Fire Only Permit | 1 | &lt;NA> | 87643 | 87.78 |
| Fire Only Permit | 2 | Y | 12204 | 12.22 |
| Lot | 1 | 001 | 5956 | 5.97 |
| Lot | 2 | 007 | 2766 | 2.77 |
| Lot | 3 | 008 | 2616 | 2.62 |
| Lot | 4 | 009 | 2553 | 2.56 |
| Lot | 5 | 003 | 2547 | 2.55 |
| Permit Type Definition | 1 | otc alterations permit | 82029 | 82.15 |
| Permit Type Definition | 2 | additions alterations or repairs | 13072 | 13.09 |
| Permit Type Definition | 3 | sign - erect | 2800 | 2.8 |
| Permit Type Definition | 4 | demolitions | 614 | 0.61 |
| Permit Type Definition | 5 | new construction wood frame | 577 | 0.58 |
| Proposed Construction Type Description | 1 | wood frame (5) | 62456 | 62.55 |
| Proposed Construction Type Description | 2 | constr type 1 | 22321 | 22.36 |
| Proposed Construction Type Description | 3 | constr type 3 | 7243 | 7.25 |
| Proposed Construction Type Description | 4 | &lt;NA> | 4783 | 4.79 |
| Proposed Construction Type Description | 5 | constr type 2 | 2793 | 2.8 |
| Proposed Occupancy | 1 | R-3 | 34735 | 34.79 |
| Proposed Occupancy | 2 | R-2 | 20115 | 20.15 |
| Proposed Occupancy | 3 | B | 13316 | 13.34 |
| Proposed Occupancy | 4 | &lt;NA> | 4315 | 4.32 |
| Proposed Occupancy | 5 | B,M | 2541 | 2.54 |
| Proposed Use | 1 | 1 family dwelling | 25726 | 25.77 |
| Proposed Use | 2 | apartments | 23574 | 23.61 |
| Proposed Use | 3 | office | 18823 | 18.85 |

(59 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-6578-79ce-9296-53a5a1dd55b9 |
| checksum | v2:092052048c445a134bcfdda4adf8e5342bffe053a9786ff7233424e4b98e9edb |
| built_at | 2026-12-14T03:09:04+00:00 |
| path | sf_permit_time/01a27286-6578-79ce-9296-53a5a1dd55b9 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
