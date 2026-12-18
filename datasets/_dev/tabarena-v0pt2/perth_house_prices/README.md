---
report_format: data-foundry-report-v2
unique_name: perth_house_prices
container_format: 2
checksum: v2:4cb9db7b58cc0ac34979bc10190e73fa5559f83cafb4c5a430e6bea4028d8002
build:
  uuid: 01a27284-b04a-7d4c-8a81-a1a5e06a7e6a
  checksum: v2:4cb9db7b58cc0ac34979bc10190e73fa5559f83cafb4c5a430e6bea4028d8002
  built_at: '2026-12-14T03:07:10+00:00'
  path: perth_house_prices/01a27284-b04a-7d4c-8a81-a1a5e06a7e6a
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
  n_rows: 33090
  n_features: 19
  dtypes:
    category: 5
    datetime64[ns]: 1
    float64: 11
    int64: 2
    string: 1
  n_test_dataset_rows: null
task:
  target: log_PRICE
  problem_type: regression
  metric: rmsle
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: DATE_SOLD
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'A price model refit at the start of every month predicts that month''s
    sales. A month is the shortest window the data allow, as the source dates sales
    by month only; the source, a Kaggle scrape of house.speakingsame.com, names no
    task or horizon, the monthly refit is the house-price family''s convention (zillow_prize''s
    one-month windows), and Cotality, Australia''s main valuation provider, reports
    its model''s accuracy monthly (https://www.cotality.com/au/products/avm). The
    test windows are 9 calendar months, every third month back from December 2020
    (December, September, June and March of 2020 and 2019, and December 2018), newest
    first, each trained on all earlier sales (CC 2026-10-26, SPLIT-20; kept on 2026-11-11).
    Nine contiguous windows would all fall in April-December 2020, the COVID months
    and the stale-record period; every third month spans three calendar years and
    Perth''s four seasons, leaves out April and May 2020, the eligible months with
    the fewest sales (316 and 284), and puts 5 of the 9 before COVID. An IID task
    of this size would get 3 x 3 splits; 36 one-month windows, from January 2018 on,
    train on half the sales or more. All rows train, from 1988 on (CC 2026-10-26:
    the history a monthly refit would have): 32,678, 30,902, 29,558, 28,571, 27,462,
    26,118, 24,637, 23,342 and 22,065 sales (98.8%, 93.4%, 89.3%, 86.3%, 83.0%, 78.9%,
    74.5%, 70.5% and 66.7%), so no window trains on less than half. No gap (Lennart,
    2026-10-26; an exception to SPLIT-10 then, an application of it since its amendment
    of 2026-11-04). The month resolution allows no gap shorter than the whole previous
    month, more than the real delay (an archived page of 14 April 2021 lists four
    sales of April 2021 among the 10 newest of Mount Lawley), and the newest month
    present early (December 2020, 0.71 of November''s count) shows no price selection
    (mean residual +0.017 against +0.003 to +0.025 in July-November); serves P4, as
    for ames_housing.'
  n_train:
    min: 22065
    max: 32678
  n_test:
    min: 367
    max: 569
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    meta_time_horizon_mismatch: '`DATE_SOLD` holds the first day of the sale month
      (the source gives no day), so each one-month test window holds a single date
      and its span reads as 1 day; the windows are calendar months (as zillow_prize).'
decisions:
- 'No sale above $2,440,000: a truncated target, kept and documented'
- Sales dated before the build year dropped
- Station and school blanked for sales before they opened
- Each suburb holds its newest sales only
- December 2020 kept as the newest window
- ADDRESS kept as text, UNIT added
---

# perth_house_prices

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_PRICE`, scored with `rmsle` on temporal splits by `DATE_SOLD`. 33,090 rows and 19 features. Source: Kaggle (2021).

Built as `01a27284-b04a-7d4c-8a81-a1a5e06a7e6a` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What price will a house in Perth sell for this month?

**Use case.** A valuation model, refit at the start of each month on all earlier sales, estimates the price of a house sold that month, for example for a lender or an agent.

**One row.** One house sale in Perth, Western Australia, from a property website scraped in January 2021; each property's latest sale only, dated by month from 1988 to 2020 (33,090 sales).

**Predicted.** The sale price in Australian dollars, as its natural logarithm; the data is truncated at $2.44M (dearer sales are absent).

**Known at prediction time.** The sale month, address and location, the site's record of the house (rooms, garage, land and floor area, build year) as of the January 2021 scrape, the nearest station and school as of the scrape (blank before they opened) with their distances, and that school's rank of 2019 or later.

**What the test data stands for.** Each test window is one month, the shortest the month-dated sales allow, every third month from December 2018 to December 2020 (four seasons, three years), trained on all earlier sales (67% to 99%), as for a model refit at the start of each month.

**Our changes to the source.** We drop 563 sales dated before the house was built (land or off-the-plan sales), blank the station or school for the sales before it opened, and set impossible floor areas and bathroom counts to missing.

> **Use case fit: approximate (a stand-in with a known gap).** Each month is predicted from earlier sales only, from a house's record and location. Two gaps remain: the data is truncated at $2.44M (dearer sales are absent), and the house attributes are the site's record of January 2021 rather than at the sale.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/perth_house_prices.md`](../../../../curation/records/perth_house_prices.md)
- The original source: <https://www.kaggle.com/datasets/syuzai/perth-house-prices>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/perth_house_prices/`. To get them:

```text
We download all_perth_310121.csv from Kaggle (33,656 rows, 19 columns; sha256
e9f334588eaaa6d4a82b89900dd7bd2abfe7644fd9ee9acb238d022eec4f9aff). The dataset has one version (created
2021-01-31); the API does not serve it by version number. OpenML 43822 holds the same table.

mkdir -p local-data-warehouse/perth_house_prices
kaggle datasets download syuzai/perth-house-prices -p local-data-warehouse/perth_house_prices
unzip local-data-warehouse/perth_house_prices/perth-house-prices.zip -d local-data-warehouse/perth_house_prices
rm local-data-warehouse/perth_house_prices/perth-house-prices.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/perth_house_prices   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/perth_house_prices   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/datasets/syuzai/perth-house-prices |
| year | 2021 |
| domain | business & marketing |
| license | CC BY-NC-SA 4.0 |
| data_tags | Non-IID, Temporal, Spatial |
| reference | syuzai2021perth |
| rows x columns | 33,090 x 20 |
| task.target | log_PRICE |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | DATE_SOLD |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0 |
| reason | A Kaggle dataset (scraped listings) with no task or metric defined by the source. For a sale price the error that matters is relative to the price, so RMSLE on the price. |
| target scale | ships on the `log` scale for modelling; scored on the original scale after the inverse of `log` |

<details>
<summary>Feature types: 5 categorical, 1 string, 1 datetime</summary>

- categorical (5): `SUBURB`, `POSTCODE`, `NEAREST_STN`, `NEAREST_SCH`, `UNIT`
- string (1): `ADDRESS`
- datetime (1): `DATE_SOLD (%m-%Y)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{syuzai2021perth,
  author = {syuzai},
  title = {Perth House Prices},
  year = {2021},
  howpublished = {\url{https://www.kaggle.com/datasets/syuzai/perth-house-prices}},
  note = {Kaggle dataset, scraped from http://house.speakingsame.com/}
}
```

</details>

## Sample rows

The first 5 of 33,090 rows of the final frame (the oldest rows: the frame is sorted by `DATE_SOLD`); 12 of 20 columns, the target first. Cells are cut at 40 characters.

| log_PRICE | ADDRESS | SUBURB | BEDROOMS | BATHROOMS | GARAGE | LAND_AREA | FLOOR_AREA | BUILD_YEAR | CBD_DIST | NEAREST_STN | NEAREST_STN_DIST |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.1419 | 31 Lakeview Street | Mariginiup | 5 | 1 | nan | 42031 | 447 | nan | 25600 | nan | nan |
| 11.2385 | 29 West Parade | Hazelmere | 5 | 2 | 2 | 1647 | 144 | 1980 | 13600 | Woodbridge Station | 1400 |
| 11.0349 | 24 Robertson Street | Hazelmere | 3 | 1 | 2 | 2173 | 87 | 1970 | 13600 | Woodbridge Station | 1200 |
| 10.9331 | 2 Hazelmere Crescent | Hazelmere | 3 | 1 | 2 | 1367 | 99 | 1960 | 13900 | Woodbridge Station | 1100 |
| 11.7753 | 4 Victoria Road | West Swan | 4 | 1 | nan | 3953 | 200 | 1974 | 16100 | Woodbridge Station | 3400 |

## Curation notes

We start with all_perth_310121.csv from the Kaggle dataset syuzai/perth-house-prices: 33,656 sales in 321 suburbs of Perth, dated by month from April 1988 to December 2020, scraped from house.speakingsame.com.

- Prediction point: a property sells, and a valuation model refit monthly on all earlier sales predicts its price from the listing, the address and the location.
- Temporal split on `DATE_SOLD`: 9 one-month test windows, every third month from December 2018 to December 2020 (since 2026-10-26, kept 2026-11-11; splits comment).
- `DATE_SOLD` is the sale month ("09-2018", a trailing carriage return stripped), parsed to the first day of the month; it is the time column and a feature.
- The target is the natural log of `PRICE`, renamed to `log_PRICE`.
- Sampling: a property appears only with its latest sale before the scrape, and each suburb holds only its newest sales, so the older years are thin (decision table).
- Anomaly: the data is truncated at $2,440,000: one sale sits at that price and none above it, although the site lists dearer sales, so the dearer sales are absent (not set to the ceiling). The task is the price of a sale up to $2.44M, and the dearest suburbs keep only their cheaper sales (decision table).
- We drop the 563 sales (1988-2016) dated before the year the house was built: a land or off-the-plan sale is not the sale of the house the valuation prices, and the row's attributes describe a house built 1-23 years later; LightGBM prices them 0.1-0.5 log units too high, by setup (decision table). All are training rows. The 140 sales in the build year stay as the boundary case (a sale just before or after completion), although 9-13% of them are priced more than 0.5 log units too high.
- We drop 3 copies of sales geocoded to several address points (identical except the coordinates and the school distance); two pairs that differ in the address and its coordinates stay.
- Missing values: "NULL" and empty fields are read as missing, and we set the proxies `LAND_AREA` 999999 and `GARAGE` 99 to missing. `GARAGE` has no 0, and a missing value means two things: before October 2019 mostly no car space (27 of 40 blanks matched to a second published listing of the same market had none), from October 2019 an unread field (47 of 75 matched blanks had two spaces, 1 none). The share missing on the test side rises from about 2% in the 2018 and early 2019 windows to 12-17% in the six newest; dropping the column changes RMSE on log price from 0.1605 to 0.1603, so the column stays (Andrej, 2026-11-27).
- Impossible values to missing, rows kept: `FLOOR_AREA` of 1-40 m² for a house of 2 or more bedrooms (19 rows), and `BATHROOMS` more than 2 above `BEDROOMS` (2 rows: 16 bathrooms in 95 m², 7 bathrooms with 1 bedroom). Unusual values stay: whole-complex land areas of strata units and garages of 13-50 car spaces.
- Anomaly: no house has a build year after 2017, so newer houses lack `BUILD_YEAR` (missing in 9.5% of all rows).
- Anomaly: the house attributes are the site's record at the scrape. Before the test period they did not change: bedrooms or bathrooms differ from the sold listings of heptix/perth-property-prices in 0.7% of the shared 2007-2016 sales (2.8% in 2017-2018). In the test period the record is often older than the sale, not newer (27.0% of the shared 2020 sales differ, mostly with fewer rooms), which adds noise to the test windows but no post-sale value.
- Station and school as of the scrape: we blank `NEAREST_STN` and `NEAREST_STN_DIST` for the 147 sales (1988-2014) before their station opened (the opening months of 22 stations), and `NEAREST_SCH`, `NEAREST_SCH_DIST` and `NEAREST_SCH_RANK` for the 58 sales (1990-2014) that name Joseph Banks Secondary College, opened in 2015; all are training rows.
- Potential leak, kept on purpose: `NEAREST_SCH_RANK` is one ranking per school, of 2019 or later (the 2015 school is ranked), so for most rows it postdates the sale and for the test rows its year is unknown and may follow the sale; the effect is nil (mean RMSE 0.1623 without it against 0.1622, one seed, 9 windows). Schools opened since 1988 other than Joseph Banks were not checked. Revisit if the ranking year is found. `NEAREST_SCH_RANK` is missing for unranked schools.
- `NEAREST_STN` `Vic` names two stations 14 km apart; we split it by longitude into Victoria Street (Mosman Park, west of 115.8° E, 98 rows) and Victoria Park (198 rows).
- `ADDRESS` stays as text (string), as in melbourne_housing_market: unit numbers and lettered lots are the only trace of the property type the upload dropped (decision table). `UNIT` states it: 1 when the address holds a unit number ("10/23 ..."), the first thing a valuer asks (CLEAN-12, CC 2026-10-26).
- Categorical: `SUBURB`, `POSTCODE`, `NEAREST_STN`, `NEAREST_SCH` and the 0/1 flag `UNIT` (CLEAN-14).
- Note: we keep the 52 sales since 2012 below $120,000, probably transfers of a share or not at market: the file has no sale type to mark them, and a price floor of our own would filter on the target (as house_sales and ames_housing).
- Note: December 2020 is short (0.71 of November's sales, 0.83-1.04 in 2013-2019; some sales were not yet on the site), but its prices are in line, so it stays the newest test window (decision table).
- Licence: CC BY-NC-SA 4.0 (Kaggle data card); the terms of the scraped site are not stated.

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 month, walking back from the newest data, newest first, moving by 3 months; train is all earlier data. The test windows by `DATE_SOLD`, as listed: 2020-12-01 (412 test, 32,678 train rows); 2020-09-01 (569 test, 30,902 train rows); 2020-06-01 (374 test, 29,558 train rows); 2020-03-01 (387 test, 28,571 train rows); 2019-12-01 (367 test, 27,462 train rows); 2019-09-01 (416 test, 26,118 train rows); 2019-06-01 (475 test, 24,637 train rows); 2019-03-01 (434 test, 23,342 train rows); 2018-12-01 (479 test, 22,065 train rows).

A price model refit at the start of every month predicts that month's sales. A month is the shortest window the data allow, as the source dates sales by month only; the source, a Kaggle scrape of house.speakingsame.com, names no task or horizon, the monthly refit is the house-price family's convention (zillow_prize's one-month windows), and Cotality, Australia's main valuation provider, reports its model's accuracy monthly (https://www.cotality.com/au/products/avm). The test windows are 9 calendar months, every third month back from December 2020 (December, September, June and March of 2020 and 2019, and December 2018), newest first, each trained on all earlier sales (CC 2026-10-26, SPLIT-20; kept on 2026-11-11). Nine contiguous windows would all fall in April-December 2020, the COVID months and the stale-record period; every third month spans three calendar years and Perth's four seasons, leaves out April and May 2020, the eligible months with the fewest sales (316 and 284), and puts 5 of the 9 before COVID. An IID task of this size would get 3 x 3 splits; 36 one-month windows, from January 2018 on, train on half the sales or more. All rows train, from 1988 on (CC 2026-10-26: the history a monthly refit would have): 32,678, 30,902, 29,558, 28,571, 27,462, 26,118, 24,637, 23,342 and 22,065 sales (98.8%, 93.4%, 89.3%, 86.3%, 83.0%, 78.9%, 74.5%, 70.5% and 66.7%), so no window trains on less than half. No gap (Lennart, 2026-10-26; an exception to SPLIT-10 then, an application of it since its amendment of 2026-11-04). The month resolution allows no gap shorter than the whole previous month, more than the real delay (an archived page of 14 April 2021 lists four sales of April 2021 among the 10 newest of Mount Lawley), and the newest month present early (December 2020, 0.71 of November's count) shows no price selection (mean residual +0.017 against +0.003 to +0.025 in July-November); serves P4, as for ames_housing.

9 repeat(s) x 1 fold(s) with seed 4267; train 22,065 to 32,678 rows, test 367 to 569 rows. Prediction horizon: 1 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 32678 | 412 | 1988-04-01 00:00:00 | 2020-11-01 00:00:00 | 2020-12-01 00:00:00 | 2020-12-01 00:00:00 |
| 1 | 0 | 30902 | 569 | 1988-04-01 00:00:00 | 2020-08-01 00:00:00 | 2020-09-01 00:00:00 | 2020-09-01 00:00:00 |
| 2 | 0 | 29558 | 374 | 1988-04-01 00:00:00 | 2020-05-01 00:00:00 | 2020-06-01 00:00:00 | 2020-06-01 00:00:00 |
| 3 | 0 | 28571 | 387 | 1988-04-01 00:00:00 | 2020-02-01 00:00:00 | 2020-03-01 00:00:00 | 2020-03-01 00:00:00 |
| 4 | 0 | 27462 | 367 | 1988-04-01 00:00:00 | 2019-11-01 00:00:00 | 2019-12-01 00:00:00 | 2019-12-01 00:00:00 |
| 5 | 0 | 26118 | 416 | 1988-04-01 00:00:00 | 2019-08-01 00:00:00 | 2019-09-01 00:00:00 | 2019-09-01 00:00:00 |
| 6 | 0 | 24637 | 475 | 1988-04-01 00:00:00 | 2019-05-01 00:00:00 | 2019-06-01 00:00:00 | 2019-06-01 00:00:00 |
| 7 | 0 | 23342 | 434 | 1988-04-01 00:00:00 | 2019-02-01 00:00:00 | 2019-03-01 00:00:00 | 2019-03-01 00:00:00 |
| 8 | 0 | 22065 | 479 | 1988-04-01 00:00:00 | 2018-11-01 00:00:00 | 2018-12-01 00:00:00 | 2018-12-01 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows perth_house_prices`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2020 | Tue | 412 | 0.988 | mean 13.17, median 13.14, p10 12.7, p90 13.73 | mean 13.25, median 13.2, p10 12.69, p90 13.91 | 0.624 | POSTCODE (0.62), SUBURB (0.50), NEAREST_SCH (0.49) | 0 |
| 1 | Sep 2020 | Tue | 569 | 0.934 | mean 13.21, median 13.16, p10 12.64, p90 13.82 | mean 13.25, median 13.2, p10 12.69, p90 13.92 | 0.452 | SUBURB (0.45), POSTCODE (0.41), NEAREST_SCH (0.41) | 0 |
| 2 | Jun 2020 | Mon | 374 | 0.893 | mean 13.17, median 13.11, p10 12.64, p90 13.8 | mean 13.26, median 13.2, p10 12.69, p90 13.94 | 0.523 | POSTCODE (0.52), SUBURB (0.44), NEAREST_STN (0.43) | 0 |
| 3 | Mar 2020 | Sun | 387 | 0.863 | mean 13.26, median 13.24, p10 12.69, p90 13.91 | mean 13.25, median 13.2, p10 12.69, p90 13.93 | 0.544 | POSTCODE (0.54), NEAREST_SCH (0.49), SUBURB (0.48) | 0.0026 |
| 4 | Dec 2019 | Sun | 367 | 0.83 | mean 13.3, median 13.26, p10 12.71, p90 13.94 | mean 13.25, median 13.2, p10 12.69, p90 13.93 | 0.677 | NEAREST_SCH (0.68), SUBURB (0.59), NEAREST_STN (0.55) | 0 |
| 5 | Sep 2019 | Sun | 416 | 0.789 | mean 13.2, median 13.2, p10 12.63, p90 13.78 | mean 13.26, median 13.2, p10 12.69, p90 13.94 | 0.605 | SUBURB (0.61), NEAREST_SCH (0.56), POSTCODE (0.48) | 0.0361 |
| 6 | Jun 2019 | Sat | 475 | 0.745 | mean 13.2, median 13.14, p10 12.6, p90 13.9 | mean 13.26, median 13.2, p10 12.71, p90 13.95 | 0.557 | NEAREST_SCH (0.56), SUBURB (0.52), POSTCODE (0.38) | 0.0105 |
| 7 | Mar 2019 | Fri | 434 | 0.705 | mean 13.21, median 13.19, p10 12.65, p90 13.82 | mean 13.26, median 13.21, p10 12.7, p90 13.94 | 0.726 | SUBURB (0.73), NEAREST_SCH (0.68), POSTCODE (0.53) | 0 |
| 8 | Dec 2018 | Sat | 479 | 0.667 | mean 13.28, median 13.21, p10 12.71, p90 13.94 | mean 13.26, median 13.21, p10 12.71, p90 13.96 | 0.606 | SUBURB (0.61), NEAREST_SCH (0.59), POSTCODE (0.43) | 0.0042 |

## Decisions

### 1. No sale above $2,440,000: a truncated target, kept and documented

The upload stops at $2,440,000 in every year, with one sale at that price, although the site lists dearer sales (17 McNeil Street, Peppermint Grove, $5,200,000 in June 2013): the dearer sales are absent, not set to the ceiling. Nothing in the source gives them back, so the task is the price of a sale up to $2.44M.

| year | sales | maximum price | sales at $2M or more |
|---|---|---|---|
| 2011 | 336 | 2425000 | 4 |
| 2012 | 574 | 2400000 | 6 |
| 2013 | 1048 | 2425000 | 12 |
| 2014 | 1841 | 2425000 | 12 |
| 2015 | 3030 | 2430000 | 32 |
| 2016 | 3899 | 2437000 | 43 |
| 2017 | 4844 | 2400000 | 59 |
| 2018 | 5619 | 2440000 | 57 |
| 2019 | 5285 | 2410000 | 40 |
| 2020 | 5261 | 2425000 | 39 |

### 2. Sales dated before the build year dropped

563 sales describe a house built 1 to 23 years after the sale: a land or off-the-plan sale, not the sale of the house the valuation prices. LightGBM prices them 0.1-0.5 log units too high on average, by setup. All are older than the test windows; the 140 sales in the build year stay.

| built after the sale by | sales | sold in |
|---|---|---|
| 1 year | 239 | 1988-2016 |
| 2 years | 182 | 1988-2014 |
| 3-5 years | 94 | 1989-2013 |
| over 5 years | 48 | 1988-2010 |

### 3. Station and school blanked for sales before they opened

The nearest station and school are as of the scrape; a sale before the opening names one that did not exist, so its name and distance (and the school's rank) are set to missing.

| station or school | opened | sales before | sold in |
|---|---|---|---|
| Canning Bridge Station | 2007-12 | 36 | 2003-2007 |
| Kwinana Station | 2007-12 | 35 | 1991-2007 |
| Murdoch Station | 2007-12 | 28 | 2002-2007 |
| Wellard Station | 2007-12 | 13 | 1989-2007 |
| Butler Station | 2014-09 | 11 | 1993-2014 |
| Clarkson Station | 2004-10 | 11 | 1990-2003 |
| Warnbro Station | 2007-12 | 9 | 1990-2007 |
| Cockburn Central Station | 2007-12 | 2 | 2002-2003 |
| Joondalup Station | 1992-12 | 1 | 1990-1990 |
| Currambine Station | 1993-08 | 1 | 1988-1988 |
| JOSEPH BANKS SECONDARY COLLEGE | 2015-01 | 58 | 1990-2014 |

### 4. Each suburb holds its newest sales only

Busy suburbs start in 2018-2020, quiet ones reach back decades, so old training years are thin; the test windows (every third month from December 2018 to December 2020) fall in the newest years, when 310 of the 321 suburbs already have sales (by December 2018).

| rows in the file | suburbs | median first sale | latest first sale |
|---|---|---|---|
| 1-50 | 44 | 2012-05 | 2020-03 |
| 51-100 | 105 | 2016-07 | 2019-09 |
| 101-150 | 120 | 2015-08 | 2020-05 |
| 151-231 | 52 | 2015-09 | 2019-09 |

### 5. December 2020 kept as the newest window

December 2020 holds fewer sales than usual relative to November (sales not yet on the site at the scrape), but its prices relative to each suburb's median are in line with the months before.

| year | October | November | December | December / November |
|---|---|---|---|---|
| 2013 | 124 | 91 | 95 | 1.04 |
| 2014 | 200 | 200 | 169 | 0.84 |
| 2015 | 281 | 280 | 290 | 1.04 |
| 2016 | 327 | 369 | 336 | 0.91 |
| 2017 | 431 | 431 | 390 | 0.9 |
| 2018 | 515 | 547 | 479 | 0.88 |
| 2019 | 486 | 442 | 367 | 0.83 |
| 2020 | 628 | 579 | 412 | 0.71 |

### 6. ADDRESS kept as text, UNIT added

Unit numbers and lettered lots mark strata units and subdivided blocks, the property type the upload dropped; `UNIT` flags the unit numbers.

| address | sales | median PRICE | median LAND_AREA | median FLOOR_AREA | median BEDROOMS |
|---|---|---|---|---|---|
| plain street number | 29415 | 540000 | 689 | 177 | 4 |
| lettered lot (12A ...) | 2615 | 620000 | 465 | 147 | 3 |
| unit number (10/23 ...) | 1060 | 404000 | 418.5 | 103 | 3 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `meta_time_horizon_mismatch`: `DATE_SOLD` holds the first day of the sale month (the source gives no day), so each one-month test window holds a single date and its span reads as 1 day; the windows are calendar months (as zillow_prize).

## Data checks

### Feature summary

<details>
<summary>Show the table (20 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| NEAREST_STN | category | 147 | 0.44 | 69 | Midland Station, Warwick Station, Cockburn Central Station, Armadale Station, B… |
| NEAREST_SCH | category | 58 | 0.18 | 160 | SWAN VIEW SENIOR HIGH SCHOOL, KIARA COLLEGE, ATWELL COLLEGE, JOSEPH BANKS SECON… |
| SUBURB | category | 0 | 0 | 321 | Bertram, Iluka, Mindarie, Carramar, Bennett Springs, Butler, Henley Brook, Merr… |
| POSTCODE | category | 0 | 0 | 114 | 6056, 6065, 6164, 6112, 6055, 6030, 6167, 6027, 6163, 6107 |
| UNIT | category | 0 | 0 | 2 | 0, 1 |
| DATE_SOLD | datetime64\[ns\] | 0 | 0 | 327 | 2020-10-01 00:00:00, 2020-11-01 00:00:00, 2020-09-01 00:00:00, 2019-07-01 00:00… |
| NEAREST_SCH_RANK | float64 | 10775 | 32.56 | 103 | 53.0, 129.0, 92.0, 35.0, 131.0, 93.0, 102.0, 80.0, 61.0, 137.0 |
| BUILD_YEAR | float64 | 3153 | 9.53 | 124 | 2000.0, 2006.0, 2004.0, 2002.0, 2003.0, 2007.0, 2005.0, 1995.0, 2008.0, 1999.0 |
| GARAGE | float64 | 2273 | 6.87 | 24 | 2.0, 1.0, 3.0, 4.0, 6.0, 5.0, 8.0, 7.0, 12.0, 10.0 |
| NEAREST_STN_DIST | float64 | 147 | 0.44 | 1189 | 2100.0, 2000.0, 1900.0, 2300.0, 1800.0, 1700.0, 1500.0, 2400.0, 2200.0, 1100.0 |
| NEAREST_SCH_DIST | float64 | 58 | 0.18 | 32695 | 0.7888, 0.8837, 0.969, 1.2158, 1.3129, 1.6232, 1.1921, 0.348, 1.8691, 0.6188 |
| FLOOR_AREA | float64 | 19 | 0.06 | 507 | 200.0, 150.0, 160.0, 130.0, 180.0, 120.0, 140.0, 100.0, 170.0, 110.0 |
| BATHROOMS | float64 | 2 | 0.01 | 7 | 2.0, 1.0, 3.0, 4.0, 5.0, 6.0, 7.0 |
| LAND_AREA | float64 | 3 | 0.01 | 4233 | 700.0, 728.0, 1012.0, 450.0, 809.0, 600.0, 683.0, 680.0, 688.0, 510.0 |
| log_PRICE | float64 | 0 | 0 | 2230 | 12.9715, 12.8992, 13.017, 13.1224, 12.948, 13.2177, 13.0815, 13.039, 13.1616, 1… |
| LATITUDE | float64 | 0 | 0 | 29200 | -31.8848, -32.0393, -32.1354, -31.8254, -31.7877, -31.802, -31.811, -31.7985, -… |
| LONGITUDE | float64 | 0 | 0 | 28063 | 116.0004, 115.8098, 116.0187, 115.7446, 115.8207, 115.8316, 115.7585, 115.7533,… |
| BEDROOMS | int64 | 0 | 0 | 10 | 4, 3, 5, 2, 6, 1, 7, 8, 9, 10 |
| CBD_DIST | int64 | 0 | 0 | 595 | 12600, 14900, 12500, 12400, 14700, 14800, 14600, 12200, 11900, 15800 |
| ADDRESS | string | 0 | 0 | 33004 | 37 Margaret Street, 5 William Street, 10 Mary Street, 18 John Street, 11 Walker… |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.175 | 0.023 | 0.241 | 0.001 | log | 422116 | 148722 | lognormal |

### Numeric features

<details>
<summary>Show the table (13 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| log_PRICE | 33090 | 13.249 | 0.490412 | 10.8396 | 14.7075 |
| BEDROOMS | 33090 | 3.65917 | 0.750435 | 1 | 10 |
| BATHROOMS | 33088 | 1.82323 | 0.58012 | 1 | 7 |
| GARAGE | 30817 | 2.19687 | 1.25405 | 1 | 50 |
| LAND_AREA | 33087 | 2538.94 | 13632.9 | 61 | 983690 |
| FLOOR_AREA | 33071 | 182.922 | 71.5467 | 39 | 870 |
| BUILD_YEAR | 29937 | 1989.31 | 20.9439 | 1868 | 2017 |
| CBD_DIST | 33090 | 19688.7 | 11359.6 | 681 | 59800 |
| NEAREST_STN_DIST | 32943 | 4483.42 | 4464.29 | 46 | 35500 |
| LATITUDE | 33090 | -31.9597 | 0.177252 | -32.473 | -31.4575 |
| LONGITUDE | 33090 | 115.878 | 0.117687 | 115.583 | 116.343 |
| NEAREST_SCH_DIST | 33032 | 1.79031 | 1.7143 | 0.070912 | 23.2544 |
| NEAREST_SCH_RANK | 22315 | 72.4472 | 40.6625 | 1 | 139 |

</details>

### Categorical features

<details>
<summary>Show the table (32 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ADDRESS | 1 | 37 Margaret Street | 2 | 0.01 |
| ADDRESS | 2 | 5 William Street | 2 | 0.01 |
| ADDRESS | 3 | 10 Mary Street | 2 | 0.01 |
| ADDRESS | 4 | 18 John Street | 2 | 0.01 |
| ADDRESS | 5 | 11 Walker Street | 2 | 0.01 |
| DATE_SOLD | 1 | 2020-10-01 00:00:00 | 628 | 1.9 |
| DATE_SOLD | 2 | 2020-11-01 00:00:00 | 579 | 1.75 |
| DATE_SOLD | 3 | 2020-09-01 00:00:00 | 569 | 1.72 |
| DATE_SOLD | 4 | 2019-07-01 00:00:00 | 548 | 1.66 |
| DATE_SOLD | 5 | 2018-11-01 00:00:00 | 547 | 1.65 |
| NEAREST_SCH | 1 | SWAN VIEW SENIOR HIGH SCHOOL | 891 | 2.69 |
| NEAREST_SCH | 2 | KIARA COLLEGE | 753 | 2.28 |
| NEAREST_SCH | 3 | ATWELL COLLEGE | 690 | 2.09 |
| NEAREST_SCH | 4 | JOSEPH BANKS SECONDARY COLLEGE | 603 | 1.82 |
| NEAREST_SCH | 5 | MUNDARING CHRISTIAN COLLEGE | 537 | 1.62 |
| NEAREST_STN | 1 | Midland Station | 4029 | 12.18 |
| NEAREST_STN | 2 | Warwick Station | 1681 | 5.08 |
| NEAREST_STN | 3 | Cockburn Central Station | 1636 | 4.94 |
| NEAREST_STN | 4 | Armadale Station | 1252 | 3.78 |
| NEAREST_STN | 5 | Butler Station | 1155 | 3.49 |
| POSTCODE | 1 | 6056 | 1787 | 5.4 |
| POSTCODE | 2 | 6065 | 1529 | 4.62 |
| POSTCODE | 3 | 6164 | 1269 | 3.83 |
| POSTCODE | 4 | 6112 | 1155 | 3.49 |
| POSTCODE | 5 | 6055 | 943 | 2.85 |
| SUBURB | 1 | Bertram | 231 | 0.7 |
| SUBURB | 2 | Iluka | 212 | 0.64 |
| SUBURB | 3 | Mindarie | 209 | 0.63 |
| SUBURB | 4 | Carramar | 208 | 0.63 |
| SUBURB | 5 | Bennett Springs | 208 | 0.63 |
| UNIT | 1 | 0 | 32030 | 96.8 |
| UNIT | 2 | 1 | 1060 | 3.2 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27284-b04a-7d4c-8a81-a1a5e06a7e6a |
| checksum | v2:4cb9db7b58cc0ac34979bc10190e73fa5559f83cafb4c5a430e6bea4028d8002 |
| built_at | 2026-12-14T03:07:10+00:00 |
| path | perth_house_prices/01a27284-b04a-7d4c-8a81-a1a5e06a7e6a |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
