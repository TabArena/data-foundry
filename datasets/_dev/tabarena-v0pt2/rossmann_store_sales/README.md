---
report_format: data-foundry-report-v2
unique_name: rossmann_store_sales
container_format: 2
checksum: v2:54f5cc7f58d1b0c58874a8882f7306ce633f906691b9c5cf73117f1916f12a28
build:
  uuid: 01a27285-9bf2-7dd2-97ea-bbdef805a01f
  checksum: v2:54f5cc7f58d1b0c58874a8882f7306ce633f906691b9c5cf73117f1916f12a28
  built_at: '2026-12-14T03:08:21+00:00'
  path: rossmann_store_sales/01a27285-9bf2-7dd2-97ea-bbdef805a01f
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
  n_rows: 844392
  n_features: 47
  dtypes:
    category: 12
    datetime64[ns]: 1
    float64: 33
    int64: 2
  n_test_dataset_rows: null
task:
  target: Sales
  problem_type: regression
  metric: rmspe
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: Date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 42
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: days
  reason: 'The description says ''Rossmann store managers are tasked with predicting
    their daily sales for up to six weeks in advance'', to plan staff schedules, and
    the competition''s own test period (1 August to 17 September 2015, 48 days) is
    about as long, so each test window is six weeks (42 days; the horizon checked,
    CC 2026-11-11). We add one day between train and test as a planning gap: a day''s
    turnover is known when the store closes, so no label arrives late, and the gap
    only drops the last day before each window from training. The three windows, newest
    first (CC 2026-11-11), evenly spaced over the 11 windows that keep half the store-days
    for training (the 1st, 6th and 11th): 2015-06-20 to 07-31, the newest; 2014-11-22
    to 2015-01-02, the Christmas weeks, when sales are highest (8,478 per open store-day
    against 6,837 on the train side, 24% more) and staffing matters most; and 2014-04-26
    to 06-06, late spring of the other year. So the test spans two years and three
    seasons. Test 40,282, 31,203 and 38,107 store-days; train 802,996, 617,355 and
    443,771 (95.1%, 73.1% and 52.6% of the 844,392 open store-days); the 1,114 store-days
    of 19 June 2015, the newest window''s gap day, lie in no split. 180 stores have
    no rows from 1 July to 31 December 2014, so the Christmas window tests 935 stores
    until 31 December and all 1,115 only on 2 January 2015; the other two windows
    test every store.'
  n_train:
    min: 443771
    max: 802996
  n_test:
    min: 31203
    max: 40282
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# rossmann_store_sales

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `Sales`, scored with `rmspe` on temporal splits by `Date`. 844,392 rows and 47 features. Source: Kaggle (2015).

Built as `01a27285-9bf2-7dd2-97ea-bbdef805a01f` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How much will a Rossmann store sell on each day of the next six weeks?

**Use case.** Rossmann store managers forecast their daily sales up to six weeks ahead, to plan staff schedules (the competition's description).

**One row.** One day of one open Rossmann drug store in Germany (1,115 stores, January 2013 to July 2015).

**Predicted.** The store's turnover that day; the currency is not stated.

**Known at prediction time.** The store, the date and weekday, whether a promotion runs, state and school holidays, the store type and assortment, the nearest competitor's distance and opening date once it has opened, the store's recurring promotion scheme, and day counters to the nearest holidays, closures and promotions.

**What the test data stands for.** Three windows of six weeks, newest first: 20 June to 31 July 2015, the Christmas weeks (22 November 2014 to 2 January 2015) and late spring 2014 (26 April to 6 June), each trained on all earlier days with a one-day gap.

**Our changes to the source.** We add 32 day counters from the stores' calendar of holidays, closures and promotions (no sales), then drop closed days, which all have zero sales, and the day's number of customers, known only afterwards. A competitor is shown only from its opening month.

> **Use case fit: direct (the rows, features and split mirror the use case).** Promotions, holidays and opening days are planned in advance, and six-week windows match the managers' horizon. Closed days are left out, so the model assumes the store's opening days are known.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/rossmann_store_sales.md`](../../../../curation/records/rossmann_store_sales.md)
- The original source: <https://www.kaggle.com/competitions/rossmann-store-sales/overview>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/rossmann_store_sales/`. To get them:

```text
kaggle competitions download -c rossmann-store-sales \
&& mkdir -p local-data-warehouse/rossmann_store_sales \
&& mv rossmann-store-sales.zip local-data-warehouse/rossmann_store_sales \
&& unzip local-data-warehouse/rossmann_store_sales/rossmann-store-sales.zip -d local-data-warehouse/rossmann_store_sales \
&& rm local-data-warehouse/rossmann_store_sales/rossmann-store-sales.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/rossmann_store_sales   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/rossmann_store_sales   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/competitions/rossmann-store-sales/overview |
| year | 2015 |
| domain | business & marketing |
| license | Kaggle License |
| data_tags | Non-IID, Temporal |
| reference | kaggle_rossmann_store_sales |
| rows x columns | 844,392 x 48 |
| task.target | Sales |
| task.problem_type | regression |
| task.metric | rmspe |
| task.split_regime | temporal_non_iid |
| task.time_on | Date |

**Metric**

| field | value |
|---|---|
| name | `rmspe` (custom; takes value; lower is better) |
| origin | source: the source's metric |
| original | Root Mean Square Percentage Error (RMSPE) |
| reference | https://www.kaggle.com/competitions/rossmann-store-sales/overview/evaluation (Kaggle API evaluationMetric: 'Root Mean Square Percentage Error') |
| definition | sqrt(mean(((y - p) / y)^2)) over the store-days with Sales != 0, on the raw sales |

<details>
<summary>Feature types: 12 categorical, 0 string, 1 datetime</summary>

- categorical (12): `Store`, `StateHoliday`, `StoreType`, `Assortment`, `PromoInterval`, `Promo`, `SchoolHoliday`, `Promo2`, `closed_yesterday`, `promo_yesterday`, `promo_tomorrow`, `p2_active_month`
- string (0): none
- datetime (1): `Date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{kaggle_rossmann_store_sales,
    title        = {Rossmann Store Sales},
    author       = {{Kaggle}},
    howpublished = {\url{https://www.kaggle.com/competitions/rossmann-store-sales/overview}},
    note         = {Kaggle competition page. Accessed: 2026-03-19},
    year         = {2015}
}
```

</details>

## Sample rows

The first 5 of 844,392 rows of the final frame (the oldest rows: the frame is sorted by `Date`); 12 of 48 columns, the target first. Cells are cut at 40 characters.

| Sales | Store | DayOfWeek | Date | Promo | StateHoliday | SchoolHoliday | StoreType | Assortment | CompetitionDistance | CompetitionOpenSinceMonth | CompetitionOpenSinceYear |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3113 | 494 | 2 | 2013-01-01 00:00:00 | 0 | a | 1 | b | a | 1260 | 6 | 2011 |
| 9643 | 423 | 2 | 2013-01-01 00:00:00 | 0 | a | 1 | b | a | nan | nan | nan |
| 2401 | 335 | 2 | 2013-01-01 00:00:00 | 0 | a | 1 | b | a | 90 | nan | nan |
| 2646 | 512 | 2 | 2013-01-01 00:00:00 | 0 | a | 1 | b | b | 590 | nan | nan |
| 3375 | 682 | 2 | 2013-01-01 00:00:00 | 0 | a | 1 | b | a | 150 | 9 | 2006 |

## Curation notes

- We merge the store data with the train data.
- The data is from a Kaggle competition with a temporal split, so the test data cannot be used for unsupervised approachs.
- The winning solution is public: https://storage.googleapis.com/kaggle-forum-message-attachments/102102/3454/Rossmann_nr1_doc.pdf.
- The competition used 48 days for testing. The description says "Rossmann store managers are tasked with predicting their daily sales for up to six weeks in advance". Therefore, we define the same horizon for defining our test splits and add one day between train/test as a planning gap.
- We transform the date column to datetime format.
- We exclude days when the store is closed since they all have zero sales and are trivial to predict. We drop the Open column.
- We assign categorical data type to the Store column.
- For the train data, the # of customers per day is given, which is not available at the prediction point for the test data. The 1st-place solution says that one model variation computed recent-history features on the number of customers instead of sales, and also used store-level aggregates such as average sales per customer. However this would mean that we have to define split-specific splits. Since many high performing solutions did not utilize customer information, we drop the column.
- The StateHoliday column has two encodings for the entry 0, one as number and one as object. We combine them into one category.
- The Kaggle test file covers 2015-08-01 to 2015-09-17 (48 days) for 856 of the 1,115 stores; the train file covers 2013-01-01 to 2015-07-31 (942 days) for all 1,115 (from the v1 exploration, counted 2026-10-22).
- Partial order, left unordered (2026-11-01, CLEAN-14): `Assortment`: a (basic) is the lowest, but whether b
  (extra) is below or above c (extended) is not stated.
- Cycle (2026-11-01, CLEAN-14, Lennart's rule): `DayOfWeek` (1-7, an unordered category before) and
  `CompetitionOpenSinceMonth` (1-12) are numbers. A weekday or a month is a position in a continuous cycle
  (weekday 1.5 is Monday noon), and the source ships it as a number; named weekdays and months are ordered
  categories instead.
- Day counters (Andrej, 2026-11-10): 32 columns that place each day in the store's calendar, the winner's
  "temporal information" (Rossmann_nr1_doc.pdf: "day counters to express how each record relates to certain
  events or cycles"). They are computed in `_clean` from each store's daily `Open`, `Promo`, `StateHoliday`
  and `SchoolHoliday` of train.csv and test.csv (the calendar of August and September 2015, no sales), before
  the closed days are dropped: days since and until a promotion day, a state holiday, a school holiday and the
  summer holidays (school-holiday runs of at least 28 days), and since and until the first day of each (caps
  30, 60, 60 and 120 days; missing when no such day exists on that side); `closed_yesterday`, days since the
  last closure on a day other than Sunday (cap 60), days since the reopening after a closure of at least four
  days (`refurb_since_reopen`, cap 365); `promo_yesterday`, `promo_tomorrow`; school and state holiday days in
  the row's ISO week, the week before and the week after (missing unless all seven days are known); Promo2
  running this month, days into its current cycle and weeks since it began; months since the competitor
  opened; days to the month's end. A store-day without a row (180 stores in July to December 2014, 259 stores
  after 2015-07-31) counts as no event. No counter reads sales or customers. What a counter reads after a
  window's planning date is only the calendar: promotions, holidays and opening days, which the definition
  already takes as planned (the test rows carry their own `Promo` and holidays, and closed days are left out).
  Three look-ahead closure counters (closed tomorrow, days to the next closure, days to a refurbishment) are
  left out: they add nothing and would rest on planned refurbishments.
- Forecasting test (TP-10; 2026-11-05 on the three newest six-week windows of 2015, re-run 2026-11-23 on the
  shipped windows): LightGBM on log sales with the 47 features (mean of three configurations, competitor
  blanked) against the best of 26 forecasts from each store's own sales, raw or scaled, picked on each window.
  RMSPE, newest window first: 0.111 against 0.130 (20 June to 31 July 2015) and, for late spring 2014, 0.096
  against 0.134, 22 and 21 standard errors ahead (200 draws of the stores); on the 15 features of before,
  0.142 and 0.183, behind in both. In the Christmas weeks one store-day (store 652 on 22 November 2014: sales
  46, against 8,137 to 11,587 on its next four open days) carries 93% of every forecast's squared percentage error: with it the store's
  own forecast is ahead (0.594 against 0.618, within one standard error), without it the model is (0.164
  against 0.197), and the 15 features of before score 0.147 there.
- Competitor as of each day (Andrej, 2026-11-10): the store table is one read of 2015 merged onto every day, so
  `CompetitionDistance`, `CompetitionOpenSinceMonth` and `CompetitionOpenSinceYear` are missing on the
  store-days before the competitor's opening month (70,108 open store-days, 8.3%; 191 stores), and so is
  `comp_months_open`. A store's log sales fall 0.044 in the 8 weeks after an opening against +0.010 at random
  dates, so a model could otherwise place a later opening's drop in a test window. The 354 stores without an
  opening date keep the distance as read. Promo2 stays as read: the scheme is the company's own plan, known
  ahead.

## Splits

Expanding-window temporal splits: 3 test window(s) of 42 days, starting at 2015-06-20, 2014-11-22, 2014-04-26, newest first; train is all earlier data up to a gap of 1 days. The test windows by `Date`, as listed: 2015-06-20 to 2015-07-31 (40,282 test, 802,996 train rows); 2014-11-22 to 2015-01-02 (31,203 test, 617,355 train rows); 2014-04-26 to 2014-06-06 (38,107 test, 443,771 train rows).

The description says 'Rossmann store managers are tasked with predicting their daily sales for up to six weeks in advance', to plan staff schedules, and the competition's own test period (1 August to 17 September 2015, 48 days) is about as long, so each test window is six weeks (42 days; the horizon checked, CC 2026-11-11). We add one day between train and test as a planning gap: a day's turnover is known when the store closes, so no label arrives late, and the gap only drops the last day before each window from training. The three windows, newest first (CC 2026-11-11), evenly spaced over the 11 windows that keep half the store-days for training (the 1st, 6th and 11th): 2015-06-20 to 07-31, the newest; 2014-11-22 to 2015-01-02, the Christmas weeks, when sales are highest (8,478 per open store-day against 6,837 on the train side, 24% more) and staffing matters most; and 2014-04-26 to 06-06, late spring of the other year. So the test spans two years and three seasons. Test 40,282, 31,203 and 38,107 store-days; train 802,996, 617,355 and 443,771 (95.1%, 73.1% and 52.6% of the 844,392 open store-days); the 1,114 store-days of 19 June 2015, the newest window's gap day, lie in no split. 180 stores have no rows from 1 July to 31 December 2014, so the Christmas window tests 935 stores until 31 December and all 1,115 only on 2 January 2015; the other two windows test every store.

3 repeat(s) x 1 fold(s) with seed 4267; train 443,771 to 802,996 rows, test 31,203 to 40,282 rows. Prediction horizon: 42 days. Gap between train and test: 1 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 802996 | 40282 | 2013-01-01 00:00:00 | 2015-06-18 00:00:00 | 2015-06-20 00:00:00 | 2015-07-31 00:00:00 |
| 1 | 0 | 617355 | 31203 | 2013-01-01 00:00:00 | 2014-11-20 00:00:00 | 2014-11-22 00:00:00 | 2015-01-02 00:00:00 |
| 2 | 0 | 443771 | 38107 | 2013-01-01 00:00:00 | 2014-04-24 00:00:00 | 2014-04-26 00:00:00 | 2014-06-06 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows rossmann_store_sales`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Jun 2015 - Jul 2015 | 40282 | 0.951 | mean 7009, median 6396, p10 3853, p90 1.081e+04 | mean 6958, median 6343, p10 3767, p90 1.076e+04 | 7.571 | stateh_until_start (7.57), stateh_until (7.57), stateh_since_start (2.87) | 0 |
| 1 | Nov 2014 - Jan 2015 | 31203 | 0.731 | mean 8489, median 7875, p10 4332, p90 1.326e+04 | mean 6872, median 6295, p10 3713, p90 1.065e+04 | 2.355 | stateh_until (2.35), stateh_until_start (2.35), schoolh_until (2.28) | 0 |
| 2 | Apr 2014 - Jun 2014 | 38107 | 0.526 | mean 7342, median 6804, p10 3988, p90 1.124e+04 | mean 6776, median 6209, p10 3614, p90 1.05e+04 | 4.441 | stateh_until (4.44), stateh_until_start (4.44), stateh_since (4.35) | 0 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `splits_rows_unused`: 1,114 row(s) (0.1%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `StateHoliday` (r0f0 0.11% of the train rows other than 0, 0.00% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (48 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| PromoInterval | category | 423307 | 50.13 | 3 | Jan,Apr,Jul,Oct, Feb,May,Aug,Nov, Mar,Jun,Sept,Dec |
| promo_tomorrow | category | 437 | 0.05 | 2 | 0.0, 1.0 |
| Store | category | 0 | 0 | 1115 | 1097, 423, 769, 682, 494, 562, 335, 85, 733, 262 |
| Promo | category | 0 | 0 | 2 | 0, 1 |
| StateHoliday | category | 0 | 0 | 4 | 0, a, b, c |
| SchoolHoliday | category | 0 | 0 | 2 | 0, 1 |
| StoreType | category | 0 | 0 | 4 | a, d, c, b |
| Assortment | category | 0 | 0 | 3 | a, c, b |
| Promo2 | category | 0 | 0 | 2 | 0, 1 |
| closed_yesterday | category | 19 | 0 | 2 | 0.0, 1.0 |
| promo_yesterday | category | 19 | 0 | 2 | 0.0, 1.0 |
| p2_active_month | category | 0 | 0 | 2 | 0.0, 1.0 |
| Date | datetime64\[ns\] | 0 | 0 | 942 | 2015-06-10 00:00:00, 2015-06-30 00:00:00, 2015-06-09 00:00:00, 2015-06-08 00:00… |
| refurb_since_reopen | float64 | 802574 | 95.05 | 366 | 365.0, 0.0, 7.0, 35.0, 77.0, 28.0, 14.0, 12.0, 5.0, 70.0 |
| summer_since | float64 | 759673 | 89.97 | 121 | 120.0, 0.0, 1.0, 6.0, 3.0, 7.0, 8.0, 12.0, 5.0, 24.0 |
| summer_since_start | float64 | 759673 | 89.97 | 121 | 120.0, 4.0, 0.0, 3.0, 2.0, 1.0, 5.0, 7.0, 6.0, 19.0 |
| summer_until_start | float64 | 739852 | 87.62 | 121 | 120.0, 98.0, 65.0, 24.0, 23.0, 21.0, 0.0, 2.0, 3.0, 7.0 |
| summer_until | float64 | 739249 | 87.55 | 121 | 120.0, 0.0, 98.0, 24.0, 65.0, 2.0, 7.0, 23.0, 28.0, 21.0 |
| p2_days_since_cycle | float64 | 480561 | 56.91 | 92 | 22.0, 1.0, 15.0, 29.0, 21.0, 7.0, 14.0, 9.0, 16.0, 23.0 |
| Promo2SinceWeek | float64 | 423307 | 50.13 | 24 | 14.0, 40.0, 31.0, 10.0, 5.0, 37.0, 1.0, 13.0, 45.0, 22.0 |
| Promo2SinceYear | float64 | 423307 | 50.13 | 7 | 2011.0, 2013.0, 2014.0, 2012.0, 2009.0, 2010.0, 2015.0 |
| p2_weeks_since_start | float64 | 423307 | 50.13 | 2863 | 97.5714, 99.1429, 99.2857, 97.7143, 96.7143, 98.7143, 98.1429, 97.2857, 96.2857… |
| CompetitionOpenSinceMonth | float64 | 338727 | 40.11 | 12 | 9.0, 11.0, 4.0, 3.0, 12.0, 10.0, 7.0, 6.0, 2.0, 5.0 |
| CompetitionOpenSinceYear | float64 | 338727 | 40.11 | 23 | 2012.0, 2013.0, 2005.0, 2010.0, 2011.0, 2009.0, 2008.0, 2007.0, 2006.0, 2014.0 |
| comp_months_open | float64 | 338727 | 40.11 | 336 | 7.0, 4.0, 6.0, 10.0, 8.0, 5.0, 9.0, 11.0, 12.0, 13.0 |
| CompetitionDistance | float64 | 72294 | 8.56 | 652 | 250.0, 350.0, 190.0, 1200.0, 330.0, 150.0, 50.0, 90.0, 180.0, 140.0 |
| stateh_until | float64 | 49191 | 5.83 | 61 | 60.0, 2.0, 7.0, 6.0, 3.0, 1.0, 9.0, 5.0, 8.0, 10.0 |
| stateh_until_start | float64 | 49191 | 5.83 | 61 | 60.0, 2.0, 7.0, 6.0, 3.0, 1.0, 9.0, 5.0, 8.0, 10.0 |
| schoolh_lastweek | float64 | 12384 | 1.47 | 8 | 0.0, 5.0, 1.0, 7.0, 2.0, 3.0, 4.0, 6.0 |
| stateh_lastweek | float64 | 12384 | 1.47 | 3 | 0.0, 1.0, 2.0 |
| closed_nonsun_since | float64 | 9874 | 1.17 | 60 | 60.0, 1.0, 5.0, 4.0, 7.0, 2.0, 8.0, 9.0, 6.0, 3.0 |
| schoolh_thisweek | float64 | 6298 | 0.75 | 8 | 0.0, 5.0, 1.0, 7.0, 2.0, 3.0, 4.0, 6.0 |
| stateh_thisweek | float64 | 6298 | 0.75 | 3 | 0.0, 1.0, 2.0 |
| promo_since | float64 | 4471 | 0.53 | 18 | 0.0, 1.0, 4.0, 8.0, 5.0, 7.0, 6.0, 3.0, 11.0, 10.0 |
| promo_since_start | float64 | 4471 | 0.53 | 22 | 0.0, 1.0, 5.0, 2.0, 3.0, 4.0, 8.0, 12.0, 9.0, 11.0 |
| schoolh_nextweek | float64 | 4093 | 0.48 | 8 | 0.0, 5.0, 1.0, 7.0, 2.0, 3.0, 4.0, 6.0 |
| stateh_nextweek | float64 | 4093 | 0.48 | 3 | 0.0, 1.0, 2.0 |
| schoolh_until_start | float64 | 1631 | 0.19 | 61 | 60.0, 2.0, 6.0, 0.0, 4.0, 3.0, 5.0, 7.0, 21.0, 13.0 |
| promo_until_start | float64 | 1028 | 0.12 | 21 | 0.0, 2.0, 5.0, 6.0, 3.0, 4.0, 9.0, 13.0, 12.0, 11.0 |
| stateh_since | float64 | 74 | 0.01 | 61 | 60.0, 1.0, 5.0, 4.0, 7.0, 2.0, 8.0, 9.0, 6.0, 3.0 |
| stateh_since_start | float64 | 74 | 0.01 | 61 | 60.0, 1.0, 5.0, 2.0, 7.0, 4.0, 8.0, 9.0, 6.0, 3.0 |
| promo_until | float64 | 0 | 0 | 17 | 0.0, 2.0, 3.0, 6.0, 9.0, 5.0, 4.0, 7.0, 16.0, 14.0 |
| schoolh_since | float64 | 0 | 0 | 61 | 0.0, 60.0, 1.0, 7.0, 8.0, 4.0, 3.0, 14.0, 15.0, 22.0 |
| schoolh_until | float64 | 0 | 0 | 61 | 0.0, 60.0, 2.0, 6.0, 7.0, 21.0, 13.0, 4.0, 14.0, 27.0 |
| schoolh_since_start | float64 | 0 | 0 | 61 | 60.0, 1.0, 2.0, 0.0, 3.0, 5.0, 4.0, 8.0, 11.0, 14.0 |
| days_to_month_end | float64 | 0 | 0 | 31 | 3.0, 10.0, 8.0, 15.0, 1.0, 24.0, 17.0, 22.0, 7.0, 14.0 |
| DayOfWeek | int64 | 0 | 0 | 7 | 6, 2, 3, 5, 1, 4, 7 |
| Sales | int64 | 0 | 0 | 21734 | 5674, 5558, 5483, 6214, 6049, 5723, 5449, 5489, 5140, 5041 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.01 | 1.594 | -0.638 | 9.63615e+06 | 0.186 | log1p | 1.6629e+07 | 1.58209e+07 | lognormal |

### Numeric features

<details>
<summary>Show the table (35 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| DayOfWeek | 844392 | 3.52036 | 1.72369 | 1 | 7 |
| Sales | 844392 | 6955.51 | 3104.21 | 0 | 41551 |
| CompetitionDistance | 772098 | 5452.57 | 7812.88 | 20 | 75860 |
| CompetitionOpenSinceMonth | 505665 | 7.27336 | 3.23969 | 1 | 12 |
| CompetitionOpenSinceYear | 505665 | 2007.94 | 5.98799 | 1900 | 2015 |
| Promo2SinceWeek | 421085 | 23.2534 | 14.1006 | 1 | 50 |
| Promo2SinceYear | 421085 | 2011.75 | 1.66096 | 2009 | 2015 |
| promo_since | 839921 | 2.73098 | 3.16192 | 0 | 30 |
| promo_until | 844392 | 2.8693 | 3.19372 | 0 | 16 |
| promo_since_start | 839921 | 5.81611 | 4.10004 | 0 | 30 |
| promo_until_start | 843364 | 6.64568 | 4.21193 | 0 | 20 |
| stateh_since | 844318 | 32.5017 | 21.8063 | 0 | 60 |
| stateh_until | 795201 | 32.7914 | 22.0207 | 0 | 60 |
| stateh_since_start | 844318 | 32.5134 | 21.7934 | 0 | 60 |
| stateh_until_start | 795201 | 32.7917 | 22.0203 | 0 | 60 |
| schoolh_since | 844392 | 22.3485 | 19.6577 | 0 | 60 |
| schoolh_until | 844392 | 22.627 | 19.6416 | 0 | 60 |
| schoolh_since_start | 844392 | 25.7789 | 19.764 | 0 | 60 |
| schoolh_until_start | 842761 | 26.4484 | 19.6115 | 0 | 60 |
| summer_since | 84719 | 87.0621 | 45.7798 | 0 | 120 |
| summer_until | 105143 | 86.3233 | 44.9435 | 0 | 120 |
| summer_since_start | 84719 | 99.4061 | 35.6392 | 0 | 120 |
| summer_until_start | 104540 | 96.8928 | 36.6965 | 0 | 120 |
| closed_nonsun_since | 834518 | 32.8124 | 21.8011 | 1 | 60 |
| refurb_since_reopen | 41818 | 250.701 | 123.275 | 0 | 365 |
| schoolh_thisweek | 838094 | 1.16473 | 2.10675 | 0 | 7 |
| schoolh_lastweek | 832008 | 1.1915 | 2.12054 | 0 | 7 |
| schoolh_nextweek | 840299 | 1.22467 | 2.14656 | 0 | 7 |
| stateh_thisweek | 838094 | 0.172613 | 0.403324 | 0 | 2 |
| stateh_lastweek | 832008 | 0.198603 | 0.428937 | 0 | 2 |
| stateh_nextweek | 840299 | 0.195633 | 0.432165 | 0 | 2 |
| p2_days_since_cycle | 363831 | 44.6396 | 26.31 | 0 | 91 |
| p2_weeks_since_start | 421085 | 108.639 | 93.2516 | -125.714 | 313.571 |
| comp_months_open | 505665 | 70.0567 | 71.6073 | 0 | 1386 |
| days_to_month_end | 844392 | 14.5618 | 8.69001 | 0 | 30 |

</details>

### Categorical features

<details>
<summary>Show the table (42 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Assortment | 1 | a | 444909 | 52.69 |
| Assortment | 2 | c | 391271 | 46.34 |
| Assortment | 3 | b | 8212 | 0.97 |
| Date | 1 | 2015-06-10 00:00:00 | 1115 | 0.13 |
| Date | 2 | 2015-06-30 00:00:00 | 1115 | 0.13 |
| Date | 3 | 2015-06-09 00:00:00 | 1115 | 0.13 |
| Date | 4 | 2015-06-08 00:00:00 | 1115 | 0.13 |
| Date | 5 | 2015-06-05 00:00:00 | 1115 | 0.13 |
| Promo | 1 | 0 | 467496 | 55.36 |
| Promo | 2 | 1 | 376896 | 44.64 |
| Promo2 | 1 | 0 | 423307 | 50.13 |
| Promo2 | 2 | 1 | 421085 | 49.87 |
| PromoInterval | 1 | &lt;NA> | 423307 | 50.13 |
| PromoInterval | 2 | Jan,Apr,Jul,Oct | 242411 | 28.71 |
| PromoInterval | 3 | Feb,May,Aug,Nov | 98005 | 11.61 |
| PromoInterval | 4 | Mar,Jun,Sept,Dec | 80669 | 9.55 |
| SchoolHoliday | 1 | 0 | 680935 | 80.64 |
| SchoolHoliday | 2 | 1 | 163457 | 19.36 |
| StateHoliday | 1 | 0 | 843482 | 99.89 |
| StateHoliday | 2 | a | 694 | 0.08 |
| StateHoliday | 3 | b | 145 | 0.02 |
| StateHoliday | 4 | c | 71 | 0.01 |
| Store | 1 | 1097 | 942 | 0.11 |
| Store | 2 | 423 | 942 | 0.11 |
| Store | 3 | 769 | 942 | 0.11 |
| Store | 4 | 682 | 942 | 0.11 |
| Store | 5 | 494 | 942 | 0.11 |
| StoreType | 1 | a | 457077 | 54.13 |
| StoreType | 2 | d | 258774 | 30.65 |
| StoreType | 3 | c | 112978 | 13.38 |
| StoreType | 4 | b | 15563 | 1.84 |
| closed_yesterday | 1 | 0.0 | 682742 | 80.86 |
| closed_yesterday | 2 | 1.0 | 161631 | 19.14 |
| closed_yesterday | 3 | &lt;NA> | 19 | 0 |
| p2_active_month | 1 | 0.0 | 718012 | 85.03 |
| p2_active_month | 2 | 1.0 | 126380 | 14.97 |
| promo_tomorrow | 1 | 0.0 | 537476 | 63.65 |
| promo_tomorrow | 2 | 1.0 | 306479 | 36.3 |
| promo_tomorrow | 3 | &lt;NA> | 437 | 0.05 |
| promo_yesterday | 1 | 0.0 | 468403 | 55.47 |
| promo_yesterday | 2 | 1.0 | 375970 | 44.53 |
| promo_yesterday | 3 | &lt;NA> | 19 | 0 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27285-9bf2-7dd2-97ea-bbdef805a01f |
| checksum | v2:54f5cc7f58d1b0c58874a8882f7306ce633f906691b9c5cf73117f1916f12a28 |
| built_at | 2026-12-14T03:08:21+00:00 |
| path | rossmann_store_sales/01a27285-9bf2-7dd2-97ea-bbdef805a01f |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
