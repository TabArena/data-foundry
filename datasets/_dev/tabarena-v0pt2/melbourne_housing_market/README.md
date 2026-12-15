---
report_format: data-foundry-report-v2
unique_name: melbourne_housing_market
container_format: 2
checksum: v2:11549215aa4a9e97047a508c660b2a813af8918f228c029fb435e8b4d019f027
build:
  uuid: 01a27283-a24d-70fa-a2ed-331c46fee700
  checksum: v2:11549215aa4a9e97047a508c660b2a813af8918f228c029fb435e8b4d019f027
  built_at: '2026-12-14T03:06:03+00:00'
  path: melbourne_housing_market/01a27283-a24d-70fa-a2ed-331c46fee700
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
  n_rows: 21266
  n_features: 19
  dtypes:
    category: 6
    datetime64[ns]: 1
    float64: 11
    int64: 1
    string: 1
  n_test_dataset_rows: null
task:
  target: log_price
  problem_type: regression
  metric: rmsle
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: Date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 3
  time_horizon_unit: weeks
  time_gap: null
  time_gap_unit: null
  reason: 'Before the auction, a price model fitted once per window on all earlier
    sales predicts the sales of the next three weekly result sheets: 9 test windows
    of 3 consecutive auction dates of the file (one weekly sheet each), from 3-17
    March 2018 back to 12-26 August 2017, newest first. Each window trains on all
    earlier sales (55-95% of the rows), without a gap: a price is published in the
    sheet of its week. Three sheets lie within a Melbourne auction campaign of about
    four weeks ("Before the auction takes place, there is a sales campaign that runs
    for approximately four weeks", Nelson Alexander, https://www.nelsonalexander.com.au/news/auction-private-sale-and-expressions-interest-explained),
    so a price estimated during the campaign looks one to four sheets ahead; the Kaggle
    upload names no task or horizon, and three sheets give nine windows that each
    train on at least 55.3% of the sales (CC 2026-11-11). The windows walk back from
    the newest for two reasons. Nine is the count of splits an IID task of this size
    gets (3 x 3). Further back, the train sides hold mostly the sales before 27 May
    2017, when the file holds only the inner suburbs (79.2% of the train side of the
    tenth window, 15-29 July 2017, and all of it from the window of 27 May 2017 on),
    and a window before 27 May 2017 tests the inner suburbs only. The nine cover winter,
    the spring auction season, the summer lull and early autumn. The horizon is three
    sheets, up to 7 calendar weeks: the file lacks the sheets of 10 June, 5 August
    and 2 December 2017 and 13 January 2018, so a window can span 4 calendar weeks,
    and the window of 20 January to 3 February 2018 trains on sales up to 16 December
    2017. Calendar windows do not fit the file: it has no sheet between 16 December
    2017 and 20 January 2018 and 18 sales on 20 and 27 January 2018, so a monthly
    window would test January 2018 on 18 sales and a four-week one on 9. Three sheets
    put them in a window of 93 sales (20 January to 3 February 2018); the other windows
    hold 868-1,550. Recording delay (SPLIT-10; measured 2026-10-21 as ames_housing
    did): the newest sheets are not short. Every weekly sheet of the full file from
    August 2017 to 17 March 2018 holds as many sales as the same sheet of the companion
    file, read up to October 2018 (558 of 558 on 17 March 2018), so no sale reached
    a sheet after it was first read. The three sheets of March 2018 hold 1,121 sales,
    against 1,174 in the same three sheets of 2017 (companion file, all suburbs),
    and the newest window''s mean residual log price is +0.009 (one LightGBM fit per
    window), inside the range of the other windows (-0.013 to +0.022). No gap.'
  n_train:
    min: 11753
    max: 20147
  n_test:
    min: 93
    max: 1550
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- 'Sale prices only: passed-in and vendor-bid results dropped'
- The results dated 6 January 2018 are the sheet of 16 December 2017
- Before 27 May 2017 the file holds the inner suburbs only
- One row per sale
- Test windows of three weekly sheets
---

# melbourne_housing_market

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_price`, scored with `rmsle` on temporal splits by `Date`. 21,266 rows and 19 features. Source: Kaggle (2017).

Built as `01a27283-a24d-70fa-a2ed-331c46fee700` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Before the auction, at what price will a Melbourne property sell, for a property that sells?

**Use case.** Before the auction of a Melbourne property, a price model fitted on all earlier sales estimates the price it sells for, for example for a buyer or an agent setting expectations. The task covers the properties that sell: a property passed in at auction has no sale price.

**One row.** One sale of a property listed for auction in Melbourne, January 2016 to March 2018, from the weekly result sheets of Domain.com.au (21,266 sales).

**Predicted.** The sale price, as the natural log of Australian dollars.

**Known at prediction time.** The address, suburb, postcode, council area, region, distance to the centre and the suburb's number of properties; the property type, rooms, agent and auction date; and, from a lookup on realestate.com.au made after the sale, the coordinates and six attributes (bedrooms, bathrooms, car spaces, land and building size, year built), blank for the sales before April 2017, looked up months later.

**What the test data stands for.** Nine test windows of three consecutive weekly sheets, from August 2017 to March 2018, within an auction campaign of about four weeks; each trains on all earlier sales (55% to 95%) and predicts up to 7 calendar weeks ahead.

**Our changes to the source.** We drop results without a sale price (passed in, vendor bid) and the auction outcome, known only after the auction, blank the attributes looked up months after the sale, and test on later weekly sheets instead of random sales.

> **Use case fit: direct (the rows, features and split mirror the use case).** The listing and the earlier sales are what a price model has before the auction, the rows are the properties that sell, as the use case names, and later sheets stand for the coming auctions. The scraped attributes were looked up days or weeks after the sale (the weekly runs); those of the earlier sales, looked up months later, are blanked.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/melbourne_housing_market.md`](../../../../curation/records/melbourne_housing_market.md)
- The original source: <https://www.kaggle.com/datasets/anthonypino/melbourne-housing-market>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/melbourne_housing_market/`. To get them:

```text
We download version 27 of the Kaggle dataset anthonypino/melbourne-housing-market (2018-10-14, the current
one; the md5s below identify its files). It holds two
files: Melbourne_housing_FULL.csv (34,857 rows, 21 columns; md5 06cc531612b8261e0c594c5085e3dc30), which the
definition uses, and MELBOURNE_HOUSE_PRICES_LESS.csv (63,023 rows, 13 columns; md5
cc467c28044d01770d8784cf287d1b6e), read only for the evidence of two cleaning steps.

mkdir -p local-data-warehouse/melbourne_housing_market
kaggle datasets download anthonypino/melbourne-housing-market -p local-data-warehouse/melbourne_housing_market
unzip local-data-warehouse/melbourne_housing_market/melbourne-housing-market.zip -d local-data-warehouse/melbourne_housing_market
rm local-data-warehouse/melbourne_housing_market/melbourne-housing-market.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/melbourne_housing_market   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/melbourne_housing_market   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/datasets/anthonypino/melbourne-housing-market |
| year | 2017 |
| domain | business & marketing |
| license | CC BY-NC-SA 4.0 |
| data_tags | Non-IID, Temporal, Spatial |
| reference | pino2018melbourne |
| rows x columns | 21,266 x 20 |
| task.target | log_price |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | Date |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0 |
| reason | A Kaggle dataset without a task or metric. For a sale price the error that matters is relative to the price, so RMSLE on the price. |
| target scale | ships on the `log` scale for modelling; scored on the original scale after the inverse of `log` |

<details>
<summary>Feature types: 6 categorical, 1 string, 1 datetime</summary>

- categorical (6): `Suburb`, `Type`, `Agent`, `Postcode`, `CouncilArea`, `Regionname`
- string (1): `Address`
- datetime (1): `Date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{pino2018melbourne,
  author = {Tony Pino},
  title = {Melbourne Housing Market},
  year = {2018},
  howpublished = {\url{https://www.kaggle.com/datasets/anthonypino/melbourne-housing-market}},
  note = {Kaggle dataset; weekly auction results of Domain.com.au, January 2016 to October 2018}
}
```

</details>

## Sample rows

The first 5 of 21,266 rows of the final frame (the oldest rows: the frame is sorted by `Date`); 12 of 20 columns, the target first. Cells are cut at 40 characters.

| log_price | Suburb | Address | Rooms | Type | Agent | Date | Distance | Postcode | Bedroom2 | Bathroom | Car |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 14.002 | Surrey Hills | 999A Riversdale Rd | 3 | house | Fletchers | 2016-01-28 00:00:00 | 10.2 | 3127 | nan | nan | nan |
| 13.6085 | Surrey Hills | 1/10 Florence Rd | 2 | unit | Fletchers | 2016-01-28 00:00:00 | 10.2 | 3127 | nan | nan | nan |
| 13.699 | Yarraville | 29 Newcastle St | 2 | house | hockingstuart | 2016-02-04 00:00:00 | 6.3 | 3013 | nan | nan | nan |
| 13.6831 | Oakleigh South | 4 Montrose St | 4 | house | Buxton | 2016-02-04 00:00:00 | 15.5 | 3167 | nan | nan | nan |
| 13.377 | Fawkner | 220 McBryde St | 3 | house | YPA | 2016-02-04 00:00:00 | 13.1 | 3060 | nan | nan | nan |

## Curation notes

We start with Melbourne_housing_FULL.csv of the Kaggle dataset anthonypino/melbourne-housing-market: results of properties scheduled for auction in Melbourne (January 2016 to March 2018) from the weekly result sheets of Domain.com.au, with attributes scraped from realestate.com.au.

- Prediction point: before the auction, for a property that sells. A price model fitted on all earlier sales predicts the sale price from the listing and the auction date; a property passed in has no sale price and is not in the task.
- Version: the dataset's other file, MELBOURNE_HOUSE_PRICES_LESS.csv (read only for the decision tables), holds more results but not the scraped attributes. We use the full file for them: the RMSE in log price is 0.182 with them, 0.200 without them and 0.206 with the other file's columns only (LightGBM with fixed parameters on the shipped windows, 3 seeds; worse in 9 of 9 windows; measured before the blanking of the April 2017 lookup, which adds 0.001).
- Coverage: before 27 May 2017 the full file holds only the inner suburbs (decision table); all test windows lie later. We keep the earlier rows: training only on the sales from 27 May 2017 raises the RMSE from 0.182 to 0.185.
- We keep the results with a sale price (S, SP, SA) and drop the passed-in (PI) and vendor-bid (VB) results, whose price is the highest or the vendor's bid (data card; decision table). We then drop Method, as the result of the auction is known only after it.
- The 787 results dated 6 January 2018 are the sheet of 16 December 2017, read again in the holiday break (decision table); we date them 16 December 2017.
- Repeated reports within 60 days: a sale reported again at the same price keeps its first report, and an address reported at two prices loses both reports. Addresses sold twice 63-679 days apart stay, as the earlier sale is history under the temporal split.
- Attributes looked up after the sale (LEAK-7, LEAK-10; Lennart, 2026-10-21): the six attributes from realestate.com.au (Bedroom2, Bathroom, Car, Landsize, BuildingArea, YearBuilt) and the coordinates were looked up after the sale (forum thread 53664, step 4). The sales up to the sheet of 8 April 2017 were looked up at once, by 10 April 2017 (thread 30748: "It may be difficult" on 28 March, "I've added some more info to the dataset including landsize, bedroom, bathroom, carspace" on 10 April), up to 15 months after the sale; from the sheet of 22 April 2017 on, the uploader's weekly runs looked them up. We blank the six attributes of the 7,578 sales before 10 April 2017 (6,065 had them), so a missing value follows the date, not a change to the house. Bedroom2 equals Rooms in 84-88% of the sales of each month from April to September 2016, against 99.2-100% of each month from November 2016 on and 98.9-100% of each test window; the September 2017 snapshot holds the same values for the 2,728 test rows up to 23 September 2017. Blanking raises the RMSE by 0.0011 to 0.0016 over 3 seeds (mean 0.1813 to 0.1826, 6-7 of 9 windows worse; LightGBM with fixed parameters). A sale with a construction year after its sale year (a later building; six sales of 2016) also loses the six. The test rows keep the values of the weekly runs, recorded days or weeks after the sale; only Bedroom2 is checked against a value from the sale. The coordinates stay for every row, as a location does not change.
- Impossible values to missing: YearBuilt before 1835, the founding of Melbourne, and BuildingArea, Bathroom and Bedroom2 of 0. Landsize 0 stays, as most of these rows are units without land of their own.
- BuildingArea to missing where it cannot be (86 of 8,285 values): below 10 square metres (47), above 1,000 where it also exceeds the lot or 200 per room (7), and a house's area equal to its land size (32). Anomaly: 45 values of 10-29 may be in squares (9.29 square metres, an Australian unit); circumstantial, kept.
- One Distance per suburb: the uploader's suburb table changed with the sheet of 27 May 2017 (140 of the 142 suburbs in both periods get a new value, Airport West 13.5 to 10.4 km), so each suburb gets the later value, the one every test window uses. The two rows without a suburb lookup (the "Fawkner Lot" row and one Footscray row) get their suburb's postcode, council area, region and property count.
- Anomaly: 11 sheet dates (1,907 sales) are not a Saturday: nine lie 1-3 days after one, two are Thursdays (28 January and 4 February 2016); the other file has the same dates. Kept, as the windows count sheets, not days.
- Spelling variants of a suburb or agency get the file's most frequent spelling.
- Renamed: SellerG to Agent, Lattitude and Longtitude to Latitude and Longitude. The Type codes become the data card's words (house, unit, townhouse). Postcode is a category, Address text and Date a date. The target is log_price, the natural log of the price in Australian dollars.
- Note: melbourne_housing_snapshot is a September 2017 subset of this file.

## Splits

Expanding-window temporal splits: 9 test window(s) of 3 time values, walking back from the newest data, newest first; train is all earlier data. The test windows by `Date`, as listed: 2018-03-03 to 2018-03-17 (1,119 test, 20,147 train rows); 2018-02-10 to 2018-02-24 (1,069 test, 19,078 train rows); 2018-01-20 to 2018-02-03 (93 test, 18,985 train rows); 2017-11-25 to 2017-12-16 (1,526 test, 17,459 train rows); 2017-11-04 to 2017-11-18 (1,033 test, 16,426 train rows); 2017-10-14 to 2017-10-28 (1,550 test, 14,876 train rows); 2017-09-23 to 2017-10-07 (868 test, 14,008 train rows); 2017-09-03 to 2017-09-16 (1,140 test, 12,868 train rows); 2017-08-12 to 2017-08-26 (1,115 test, 11,753 train rows).

Before the auction, a price model fitted once per window on all earlier sales predicts the sales of the next three weekly result sheets: 9 test windows of 3 consecutive auction dates of the file (one weekly sheet each), from 3-17 March 2018 back to 12-26 August 2017, newest first. Each window trains on all earlier sales (55-95% of the rows), without a gap: a price is published in the sheet of its week. Three sheets lie within a Melbourne auction campaign of about four weeks ("Before the auction takes place, there is a sales campaign that runs for approximately four weeks", Nelson Alexander, https://www.nelsonalexander.com.au/news/auction-private-sale-and-expressions-interest-explained), so a price estimated during the campaign looks one to four sheets ahead; the Kaggle upload names no task or horizon, and three sheets give nine windows that each train on at least 55.3% of the sales (CC 2026-11-11). The windows walk back from the newest for two reasons. Nine is the count of splits an IID task of this size gets (3 x 3). Further back, the train sides hold mostly the sales before 27 May 2017, when the file holds only the inner suburbs (79.2% of the train side of the tenth window, 15-29 July 2017, and all of it from the window of 27 May 2017 on), and a window before 27 May 2017 tests the inner suburbs only. The nine cover winter, the spring auction season, the summer lull and early autumn. The horizon is three sheets, up to 7 calendar weeks: the file lacks the sheets of 10 June, 5 August and 2 December 2017 and 13 January 2018, so a window can span 4 calendar weeks, and the window of 20 January to 3 February 2018 trains on sales up to 16 December 2017. Calendar windows do not fit the file: it has no sheet between 16 December 2017 and 20 January 2018 and 18 sales on 20 and 27 January 2018, so a monthly window would test January 2018 on 18 sales and a four-week one on 9. Three sheets put them in a window of 93 sales (20 January to 3 February 2018); the other windows hold 868-1,550. Recording delay (SPLIT-10; measured 2026-10-21 as ames_housing did): the newest sheets are not short. Every weekly sheet of the full file from August 2017 to 17 March 2018 holds as many sales as the same sheet of the companion file, read up to October 2018 (558 of 558 on 17 March 2018), so no sale reached a sheet after it was first read. The three sheets of March 2018 hold 1,121 sales, against 1,174 in the same three sheets of 2017 (companion file, all suburbs), and the newest window's mean residual log price is +0.009 (one LightGBM fit per window), inside the range of the other windows (-0.013 to +0.022). No gap.

9 repeat(s) x 1 fold(s) with seed 4267; train 11,753 to 20,147 rows, test 93 to 1,550 rows. Prediction horizon: 3 weeks.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 20147 | 1119 | 2016-01-28 00:00:00 | 2018-02-24 00:00:00 | 2018-03-03 00:00:00 | 2018-03-17 00:00:00 |
| 1 | 0 | 19078 | 1069 | 2016-01-28 00:00:00 | 2018-02-03 00:00:00 | 2018-02-10 00:00:00 | 2018-02-24 00:00:00 |
| 2 | 0 | 18985 | 93 | 2016-01-28 00:00:00 | 2017-12-16 00:00:00 | 2018-01-20 00:00:00 | 2018-02-03 00:00:00 |
| 3 | 0 | 17459 | 1526 | 2016-01-28 00:00:00 | 2017-11-18 00:00:00 | 2017-11-25 00:00:00 | 2017-12-16 00:00:00 |
| 4 | 0 | 16426 | 1033 | 2016-01-28 00:00:00 | 2017-10-28 00:00:00 | 2017-11-04 00:00:00 | 2017-11-18 00:00:00 |
| 5 | 0 | 14876 | 1550 | 2016-01-28 00:00:00 | 2017-10-07 00:00:00 | 2017-10-14 00:00:00 | 2017-10-28 00:00:00 |
| 6 | 0 | 14008 | 868 | 2016-01-28 00:00:00 | 2017-09-16 00:00:00 | 2017-09-23 00:00:00 | 2017-10-07 00:00:00 |
| 7 | 0 | 12868 | 1140 | 2016-01-28 00:00:00 | 2017-08-26 00:00:00 | 2017-09-03 00:00:00 | 2017-09-16 00:00:00 |
| 8 | 0 | 11753 | 1115 | 2016-01-28 00:00:00 | 2017-07-29 00:00:00 | 2017-08-12 00:00:00 | 2017-08-26 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows melbourne_housing_market`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Mar 2018 | 1119 | 0.947 | mean 13.71, median 13.65, p10 13.16, p90 14.36 | mean 13.71, median 13.66, p10 13.1, p90 14.36 | 0.575 | Landsize (0.57), Bedroom2 (0.32), Bathroom (0.26) | 0.0045 |
| 1 | Feb 2018 | 1069 | 0.897 | mean 13.65, median 13.59, p10 13.13, p90 14.29 | mean 13.71, median 13.66, p10 13.1, p90 14.36 | 0.329 | Landsize (0.33), Bedroom2 (0.24), Latitude (0.20) | 0.0056 |
| 2 | Jan 2018 - Feb 2018 | 93 | 0.893 | mean 13.46, median 13.44, p10 13.02, p90 13.92 | mean 13.71, median 13.67, p10 13.1, p90 14.36 | 2.482 | Agent (2.48), Postcode (2.46), CouncilArea (2.19) | 0.0215 |
| 3 | Nov 2017 - Dec 2017 | 1526 | 0.821 | mean 13.64, median 13.57, p10 13.08, p90 14.27 | mean 13.72, median 13.68, p10 13.1, p90 14.37 | 0.311 | Latitude (0.31), Longitude (0.28), Distance (0.23) | 0.0066 |
| 4 | Nov 2017 | 1033 | 0.772 | mean 13.68, median 13.63, p10 13.13, p90 14.33 | mean 13.72, median 13.68, p10 13.1, p90 14.38 | 0.534 | Longitude (0.53), Latitude (0.50), Distance (0.29) | 0.0058 |
| 5 | Oct 2017 | 1550 | 0.7 | mean 13.74, median 13.69, p10 13.14, p90 14.39 | mean 13.72, median 13.68, p10 13.1, p90 14.37 | 0.546 | Bedroom2 (0.55), Bathroom (0.46), Car (0.39) | 0.0058 |
| 6 | Sep 2017 - Oct 2017 | 868 | 0.659 | mean 13.6, median 13.57, p10 13.09, p90 14.14 | mean 13.72, median 13.69, p10 13.1, p90 14.38 | 0.853 | Bedroom2 (0.85), Bathroom (0.84), Car (0.74) | 0.0092 |
| 7 | Sep 2017 | 1140 | 0.605 | mean 13.73, median 13.7, p10 13.14, p90 14.38 | mean 13.72, median 13.69, p10 13.1, p90 14.38 | 1.585 | Bedroom2 (1.58), Bathroom (1.58), Car (1.37) | 0.0105 |
| 8 | Aug 2017 | 1115 | 0.553 | mean 13.74, median 13.71, p10 13.12, p90 14.42 | mean 13.72, median 13.69, p10 13.1, p90 14.38 | 1.77 | Bedroom2 (1.77), Bathroom (1.77), Car (1.59) | 0.0072 |

## Decisions

### 1. Sale prices only: passed-in and vendor-bid results dropped

The price of a passed-in (PI) or vendor-bid (VB) result is the highest or the vendor's bid. A model of the sale price fitted on each window's training side (LightGBM) puts PI prices a median 4.3% and VB prices 6.6% below its prediction, the sales 0.1% above.

| Method | rows | with_price | kept |
|---|---|---|---|
| PI | 4850 | 3255 | False |
| PN | 308 | 0 | False |
| S | 19744 | 17515 | True |
| SA | 226 | 190 | True |
| SN | 1317 | 0 | False |
| SP | 5095 | 3603 | True |
| SS | 36 | 0 | False |
| VB | 3108 | 2684 | False |
| W | 173 | 0 | False |

### 2. The results dated 6 January 2018 are the sheet of 16 December 2017

The companion file holds the same 787 rows on 16, 23 and 30 December 2017 and on 6 and 8 January 2018: one sheet read again in each week of the holiday break. We date them 16 December.

| date | rows in the less file | of them rows of the 16 December sheet | rows in the full file |
|---|---|---|---|
| 9/12/2017 | 928 | 0 | 927 |
| 16/12/2017 | 787 | 787 | 0 |
| 23/12/2017 | 787 | 787 | 0 |
| 30/12/2017 | 787 | 787 | 0 |
| 6/01/2018 | 787 | 787 | 787 |
| 8/01/2018 | 787 | 787 | 0 |
| 20/01/2018 | 19 | 0 | 19 |

### 3. Before 27 May 2017 the file holds the inner suburbs only

Share of the companion file's results that the full file holds. All test windows lie after 27 May 2017, when the full file starts to hold every result of a sheet.

| km from the CBD | before 27 May 2017 | from 27 May 2017 |
|---|---|---|
| 0-5 | 1 | 1 |
| 5-10 | 0.997 | 1 |
| 10-15 | 0.658 | 1 |
| 15-20 | 0.019 | 1 |
| 20-25 | 0 | 1 |
| over 25 | 0 | 1 |

### 4. One row per sale

A sale reported again within 60 days keeps its first report; two reports of one address with different prices are both dropped; resales 63-679 days apart stay.

| index | rows |
|---|---|
| sales with a price | 21308 |
| later report of one sale (dropped) | 36 |
| reports of one address with two prices (dropped) | 6 |
| addresses sold twice 63 days or more apart (kept) | 45 |

### 5. Test windows of three weekly sheets

Three sheets lie within an auction campaign of about four weeks, and each of the nine windows trains on at least half of the rows. The file has no sheet between 16 December 2017 and 20 January 2018 and 18 sales in January 2018: calendar windows leave a window of 9-18 sales; four sheets per window leave 2 of 9 windows below half of the rows for training.

| index | windows | fewest test rows | most test rows | smallest training share |
|---|---|---|---|---|
| 3 weekly sheets (shipped) | 9 | 93 | 1550 | 0.553 |
| 4 weekly sheets | 9 | 620 | 1717 | 0.405 |
| 4 calendar weeks | 9 | 9 | 1930 | 0.512 |
| 1 calendar month | 8 | 18 | 1930 | 0.553 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

<details>
<summary>Show the table (20 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Suburb | category | 0 | 0 | 340 | Reservoir, Bentleigh East, Richmond, Preston, Glenroy, Brunswick, Essendon, Nor… |
| Type | category | 0 | 0 | 3 | house, unit, townhouse |
| Agent | category | 0 | 0 | 302 | Nelson, Barry, Jellis, hockingstuart, Ray, Buxton, Marshall, Biggin, Brad, Wood… |
| Postcode | category | 0 | 0 | 208 | 3073, 3046, 3020, 3121, 3165, 3040, 3058, 3163, 3012, 3204 |
| CouncilArea | category | 0 | 0 | 33 | Darebin City Council, Boroondara City Council, Moreland City Council, Glen Eira… |
| Regionname | category | 0 | 0 | 8 | Northern Metropolitan, Southern Metropolitan, Western Metropolitan, Eastern Met… |
| Date | datetime64\[ns\] | 0 | 0 | 78 | 2017-10-28 00:00:00, 2018-03-17 00:00:00, 2017-12-09 00:00:00, 2018-02-24 00:00… |
| BuildingArea | float64 | 16346 | 76.86 | 512 | 120.0, 140.0, 115.0, 110.0, 130.0, 150.0, 112.0, 100.0, 132.0, 160.0 |
| YearBuilt | float64 | 15661 | 73.64 | 129 | 1970.0, 1960.0, 1980.0, 1950.0, 2000.0, 1975.0, 1990.0, 2010.0, 1900.0, 1920.0 |
| Landsize | float64 | 13215 | 62.14 | 1250 | 0.0, 650.0, 697.0, 534.0, 585.0, 400.0, 530.0, 448.0, 700.0, 604.0 |
| Car | float64 | 11267 | 52.98 | 12 | 2.0, 1.0, 3.0, 4.0, 0.0, 5.0, 6.0, 8.0, 7.0, 10.0 |
| Bathroom | float64 | 11006 | 51.75 | 8 | 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 9.0, 8.0 |
| Bedroom2 | float64 | 10998 | 51.72 | 11 | 3.0, 4.0, 2.0, 5.0, 1.0, 6.0, 7.0, 8.0, 10.0, 16.0 |
| Latitude | float64 | 4774 | 22.45 | 9733 | -37.8361, -37.8424, -37.7969, -37.7844, -37.8573, -37.7956, -37.7818, -37.7968,… |
| Longitude | float64 | 4774 | 22.45 | 10407 | 144.9966, 144.991, 144.985, 145.0043, 144.9886, 144.9825, 145.0026, 144.9911, 1… |
| log_price | float64 | 0 | 0 | 2814 | 13.3047, 13.3847, 13.5924, 13.8155, 13.7102, 13.9978, 13.9108, 13.4588, 14.0779… |
| Distance | float64 | 0 | 0 | 168 | 10.5, 13.8, 12.0, 6.2, 8.4, 5.3, 11.2, 5.2, 2.4, 10.4 |
| Propertycount | float64 | 0 | 0 | 335 | 21650.0, 8870.0, 10969.0, 14949.0, 14577.0, 11918.0, 9264.0, 11364.0, 7485.0, 1… |
| Rooms | int64 | 0 | 0 | 12 | 3, 2, 4, 1, 5, 6, 7, 8, 10, 9 |
| Address | string | 0 | 0 | 21089 | 5 Charles St, 13 George St, 14 James St, 5 Margaret St, 53 William St, 7 Church… |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.395 | 0.287 | 0.244 | 0.001 | log | 311373 | 2.1654e+06 | exponential |

### Numeric features

<details>
<summary>Show the table (12 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Rooms | 21266 | 2.96788 | 0.921439 | 1 | 16 |
| log_price | 21266 | 13.7067 | 0.494303 | 11.6263 | 15.8502 |
| Distance | 21266 | 11.3113 | 7.13921 | 0 | 48.1 |
| Bedroom2 | 10268 | 3.17257 | 0.891842 | 1 | 16 |
| Bathroom | 10260 | 1.61365 | 0.672847 | 1 | 9 |
| Car | 9999 | 1.82138 | 1.00464 | 0 | 18 |
| Landsize | 8051 | 644.134 | 1928.95 | 0 | 89030 |
| BuildingArea | 4920 | 154.863 | 78.3529 | 11 | 999 |
| YearBuilt | 5605 | 1971.99 | 33.4559 | 1860 | 2018 |
| Latitude | 16492 | -37.8049 | 0.0948635 | -38.1904 | -37.3978 |
| Longitude | 16492 | 144.994 | 0.125682 | 144.424 | 145.526 |
| Propertycount | 21266 | 7559.07 | 4545.93 | 83 | 21650 |

</details>

### Categorical features

<details>
<summary>Show the table (38 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Address | 1 | 5 Charles St | 4 | 0.02 |
| Address | 2 | 13 George St | 3 | 0.01 |
| Address | 3 | 14 James St | 3 | 0.01 |
| Address | 4 | 5 Margaret St | 3 | 0.01 |
| Address | 5 | 53 William St | 3 | 0.01 |
| Agent | 1 | Nelson | 2055 | 9.66 |
| Agent | 2 | Barry | 1941 | 9.13 |
| Agent | 3 | Jellis | 1795 | 8.44 |
| Agent | 4 | hockingstuart | 1634 | 7.68 |
| Agent | 5 | Ray | 1357 | 6.38 |
| CouncilArea | 1 | Darebin City Council | 1834 | 8.62 |
| CouncilArea | 2 | Boroondara City Council | 1652 | 7.77 |
| CouncilArea | 3 | Moreland City Council | 1404 | 6.6 |
| CouncilArea | 4 | Glen Eira City Council | 1247 | 5.86 |
| CouncilArea | 5 | Moonee Valley City Council | 1195 | 5.62 |
| Date | 1 | 2017-10-28 00:00:00 | 684 | 3.22 |
| Date | 2 | 2018-03-17 00:00:00 | 558 | 2.62 |
| Date | 3 | 2017-12-09 00:00:00 | 535 | 2.52 |
| Date | 4 | 2018-02-24 00:00:00 | 533 | 2.51 |
| Date | 5 | 2017-11-18 00:00:00 | 530 | 2.49 |
| Postcode | 1 | 3073 | 591 | 2.78 |
| Postcode | 2 | 3046 | 458 | 2.15 |
| Postcode | 3 | 3020 | 449 | 2.11 |
| Postcode | 4 | 3121 | 392 | 1.84 |
| Postcode | 5 | 3165 | 379 | 1.78 |
| Regionname | 1 | Northern Metropolitan | 6402 | 30.1 |
| Regionname | 2 | Southern Metropolitan | 6100 | 28.68 |
| Regionname | 3 | Western Metropolitan | 4727 | 22.23 |
| Regionname | 4 | Eastern Metropolitan | 2521 | 11.85 |
| Regionname | 5 | South-Eastern Metropolitan | 1137 | 5.35 |
| Suburb | 1 | Reservoir | 591 | 2.78 |
| Suburb | 2 | Bentleigh East | 379 | 1.78 |
| Suburb | 3 | Richmond | 348 | 1.64 |
| Suburb | 4 | Preston | 315 | 1.48 |
| Suburb | 5 | Glenroy | 291 | 1.37 |
| Type | 1 | house | 14638 | 68.83 |
| Type | 2 | unit | 4528 | 21.29 |
| Type | 3 | townhouse | 2100 | 9.87 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27283-a24d-70fa-a2ed-331c46fee700 |
| checksum | v2:11549215aa4a9e97047a508c660b2a813af8918f228c029fb435e8b4d019f027 |
| built_at | 2026-12-14T03:06:03+00:00 |
| path | melbourne_housing_market/01a27283-a24d-70fa-a2ed-331c46fee700 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
