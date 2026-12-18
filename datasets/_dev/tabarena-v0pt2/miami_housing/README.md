---
report_format: data-foundry-report-v2
unique_name: miami_housing
container_format: 2
checksum: v2:2a9fb8bd053ab4c040ed3793935c76b43f002439072461155c949171ceb5b109
build:
  uuid: 01a27283-d36b-73ac-bf51-cdef02a0e30c
  checksum: v2:2a9fb8bd053ab4c040ed3793935c76b43f002439072461155c949171ceb5b109
  built_at: '2026-12-14T03:06:13+00:00'
  path: miami_housing/01a27283-d36b-73ac-bf51-cdef02a0e30c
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
  n_rows: 13932
  n_features: 16
  dtypes:
    category: 1
    datetime64[ns]: 1
    float64: 15
  n_test_dataset_rows: null
task:
  target: SALE_PRC
  problem_type: regression
  metric: rmsle
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: sale_month
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'A price model refit every month predicts the next month''s sales: five
    test windows of one calendar month,

    December back to August 2016, newest first, each trained on all earlier months
    (92%, 83%, 76%, 67% and 58%

    of the 13,932 sales; 1,057 to 1,275 test sales). No gap: sales are dated by month,
    longer than the delay from a

    sale to its record (SPLIT-10). The data hold one year, so training history is
    under a year. The earlier random

    split (3 x 3 folds) read the task as an appraiser valuing the year''s homes from
    the same year''s sales; it was

    replaced so that this dated house-sale table follows the regime of the others
    (2026-11-11, Andrej). At equal

    training size, training on earlier months only cost +0.001 RMSLE against sales
    from all other months

    (untuned LightGBM 0.147 against 0.146; ridge 0.268 against 0.267; 2026-11-06).
    Five of the nine windows an

    IID split of this size would get: sales are dated by month and the data hold one
    year, so July 2016 and

    earlier would train on under half the sales (49.2% for July; Andrej, 2026-11-19).'
  n_train:
    min: 8062
    max: 12771
  n_test:
    min: 1057
    max: 1275
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  accepted:
    meta_time_horizon_mismatch: '`sale_month` holds the first day of the sale month
      (the source gives no day), so each one-month test window holds a single date
      and its span reads as 1 day; the windows are calendar months (as perth_house_prices
      and zillow_prize).'
    splits_dimensions_off_protocol: 'Five of the nine windows an IID split of this
      size would get: sales are dated by month and the data hold one year, so July
      2016 and earlier would train on under half the sales (49.2% for July; Andrej,
      2026-11-19).'
decisions: []
---

# miami_housing

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `SALE_PRC`, scored with `rmsle` on temporal splits by `sale_month`. 13,932 rows and 16 features. Source: OpenML (2021).

Built as `01a27283-d36b-73ac-bf51-cdef02a0e30c` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What price will a single-family home in Miami sell for?

**Use case.** For example, a lender or a valuation site, refitting its model every month on all earlier sales, prices the homes sold in the next month from their property record and location.

**One row.** One sale of a single-family home in Miami in 2016 (13,932 sales; 152 homes sold more than once).

**Predicted.** The sale price in US dollars, on a log scale.

**Known at prediction time.** Latitude and longitude, land and living area, the value of special features such as pools, the age and structure quality, the month of sale, airplane noise above a threshold, and distances to the ocean, water, rail line, highway, the city centre and the nearest sub-centre.

**What the test data stands for.** By month of sale: five test months, August to December 2016, each trained on all earlier months (58% to 92% of the sales).

> **Use case fit: direct (the rows, features and split mirror the use case).** The features are property records and location facts known before a sale, and each test month is predicted from earlier sales only, as a model in use prices later sales. The data cover one year, so the training history is under a year. The source paper studies price drivers rather than prediction.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/miami_housing.md`](../../../../curation/records/miami_housing.md)
- The original source: <https://www.openml.org/d/43093>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/miami_housing/`. To get them:

```text
wget https://www.openml.org/data/download/22047757/miami2016.arff && mkdir -p local-data-warehouse/miami_housing && mv miami2016.arff local-data-warehouse/miami_housing/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/miami_housing   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/miami_housing   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | OpenML: https://www.openml.org/d/43093 |
| year | 2021 |
| domain | business & marketing |
| license | CC BY-NC-SA |
| data_tags | Non-IID, Temporal, Spatial |
| reference | mayer2021structured,bourassa2021big |
| rows x columns | 13,932 x 17 |
| task.target | SALE_PRC |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | sale_month |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0 |
| reason | Mayer et al. 2021 (SSRN) could not be read; the abstract names only 'predictive performance'. For a sale price the error that matters is relative to the price, so RMSLE on the price. |
| target scale | ships on the `log` scale for modelling; scored on the original scale after the inverse of `log` |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime</summary>

- categorical (1): `avno60plus`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{mayer2021structured,
  title={Structured Additive Regression and Tree Boosting},
  author={Mayer, Michael and Bourassa, Steven C and Hoesli, Martin and Scognamiglio, Donato},
  year={2021},
  howpublished={SSRN preprint, \url{https://doi.org/10.2139/ssrn.3924412}},
  note={Cited by the data's first upload, OpenML 43093}
}
@article{bourassa2021big,
  title={Big data, accessibility and urban house prices},
  author={Bourassa, Steven C and Hoesli, Martin and Merlin, Louis and Renne, John},
  journal={Urban Studies},
  volume={58},
  number={15},
  pages={3176--3195},
  year={2021},
  publisher={SAGE Publications Sage UK: London, England}
}
```

</details>

## Sample rows

The first 5 of 13,932 rows of the final frame (the oldest rows: the frame is sorted by `sale_month`); 12 of 17 columns, the target first. Cells are cut at 40 characters.

| SALE_PRC | LATITUDE | LONGITUDE | LND_SQFOOT | TOT_LVG_AREA | SPEC_FEAT_VAL | RAIL_DIST | OCEAN_DIST | WATER_DIST | CNTR_DIST | SUBCNTR_DI | HWY_DIST |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.6729 | 25.7222 | -80.4424 | 4768 | 2105 | 2482 | 14656.5 | 59223.9 | 38009.7 | 84490.6 | 44154.6 | 19194.3 |
| 12.6916 | 25.8869 | -80.3096 | 7500 | 1822 | 9286 | 12970.5 | 61107.1 | 10102.7 | 55475.9 | 52611.5 | 4590.2 |
| 11.3504 | 25.8609 | -80.2446 | 7000 | 1011 | 1539 | 3970.6 | 41230.1 | 6252.7 | 35004 | 35004 | 11935.2 |
| 11.6742 | 25.4665 | -80.499 | 7576 | 1254 | 3055 | 3080.2 | 52220.9 | 20674.9 | 151259 | 101180 | 9312.9 |
| 12.3415 | 25.8281 | -80.2635 | 6480 | 1215 | 2545 | 1358.9 | 34940.8 | 5011.5 | 29808.9 | 28555.3 | 6782.4 |

## Curation notes

- We log scale the target.
- We keep the repeated sales of one home (156 sales of 152 homes; 2026-11-11, Andrej): under the split by
  month the earlier sale is history. There are no exact copies to drop. Six pairs repeat the price in another
  month (possibly one sale recorded twice); they stay. Nine homes sold two or three times within one month
  at different prices share every feature (the conflicting duplicates the checks report); they stay.
- We drop the ID column "PARCELNO".
- `sale_month` (2016-MM-01), built from `month_sold`, is the time column; `month_sold` stays a feature (`sale_month` is a feature too, as a date).
- Anomaly: while the original paper describes data with 57k samples, we only have 13k on OpenML or Kaggle.
- The file first appeared on OpenML (43093, uploaded 2021-09-24, creator Steven C. Bourassa, citing Mayer et
  al. 2021). Kaggle deepcontractor/miami-housing-dataset copies its description and names openml.org as its
  source, and OpenML 44983 (2022) copies Kaggle.
- `structure_quality` ("quality of the structure", OpenML 43093, codes 1-5 without labels) is an ordered
  category in the order of its codes (2026-10-31, CLEAN-14; the curator's marks: the order comes from the
  context and logic, not from the target, so the high prices of the 16 homes rated 3 do not move it).
- Cycle (2026-11-01, CLEAN-14, Lennart's rule): `month_sold` (1-12) stays a number. A weekday or a month is a
  position in a continuous cycle (weekday 1.5 is Monday noon), and the source ships it as a number; named
  weekdays and months are ordered categories instead.
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 1 scores with no words per level are
  numbers (`SCORES`): `structure_quality`.

## Splits

Expanding-window temporal splits: 5 test window(s) of 1 month, walking back from the newest data, newest first; train is all earlier data. The test windows by `sale_month`, as listed: 2016-12-01 (1,161 test, 12,771 train rows); 2016-11-01 (1,159 test, 11,612 train rows); 2016-10-01 (1,057 test, 10,555 train rows); 2016-09-01 (1,218 test, 9,337 train rows); 2016-08-01 (1,275 test, 8,062 train rows).

A price model refit every month predicts the next month's sales: five test windows of one calendar month,
December back to August 2016, newest first, each trained on all earlier months (92%, 83%, 76%, 67% and 58%
of the 13,932 sales; 1,057 to 1,275 test sales). No gap: sales are dated by month, longer than the delay from a
sale to its record (SPLIT-10). The data hold one year, so training history is under a year. The earlier random
split (3 x 3 folds) read the task as an appraiser valuing the year's homes from the same year's sales; it was
replaced so that this dated house-sale table follows the regime of the others (2026-11-11, Andrej). At equal
training size, training on earlier months only cost +0.001 RMSLE against sales from all other months
(untuned LightGBM 0.147 against 0.146; ridge 0.268 against 0.267; 2026-11-06). Five of the nine windows an
IID split of this size would get: sales are dated by month and the data hold one year, so July 2016 and
earlier would train on under half the sales (49.2% for July; Andrej, 2026-11-19).

5 repeat(s) x 1 fold(s) with seed 4267; train 8,062 to 12,771 rows, test 1,057 to 1,275 rows. Prediction horizon: 1 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 12771 | 1161 | 2016-01-01 00:00:00 | 2016-11-01 00:00:00 | 2016-12-01 00:00:00 | 2016-12-01 00:00:00 |
| 1 | 0 | 11612 | 1159 | 2016-01-01 00:00:00 | 2016-10-01 00:00:00 | 2016-11-01 00:00:00 | 2016-11-01 00:00:00 |
| 2 | 0 | 10555 | 1057 | 2016-01-01 00:00:00 | 2016-09-01 00:00:00 | 2016-10-01 00:00:00 | 2016-10-01 00:00:00 |
| 3 | 0 | 9337 | 1218 | 2016-01-01 00:00:00 | 2016-08-01 00:00:00 | 2016-09-01 00:00:00 | 2016-09-01 00:00:00 |
| 4 | 0 | 8062 | 1275 | 2016-01-01 00:00:00 | 2016-07-01 00:00:00 | 2016-08-01 00:00:00 | 2016-08-01 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows miami_housing`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2016 | Thu | 1161 | 0.917 | mean 12.71, median 12.66, p10 12.14, p90 13.38 | mean 12.71, median 12.64, p10 12.07, p90 13.47 | 7.089 | month_sold (7.09), SUBCNTR_DI (0.03), CNTR_DIST (0.02) | 0 |
| 1 | Nov 2016 | Tue | 1159 | 0.833 | mean 12.74, median 12.68, p10 12.14, p90 13.48 | mean 12.71, median 12.64, p10 12.07, p90 13.47 | 6.873 | month_sold (6.87), CNTR_DIST (0.03), age (0.02) | 0 |
| 2 | Oct 2016 | Sat | 1057 | 0.758 | mean 12.72, median 12.68, p10 12.12, p90 13.43 | mean 12.71, median 12.64, p10 12.07, p90 13.47 | 8.115 | month_sold (8.11), age (0.03), CNTR_DIST (0.02) | 0 |
| 3 | Sep 2016 | Thu | 1218 | 0.67 | mean 12.71, median 12.68, p10 12.09, p90 13.39 | mean 12.71, median 12.64, p10 12.07, p90 13.49 | 7.871 | month_sold (7.87), HWY_DIST (0.02), SUBCNTR_DI (0.02) | 0 |
| 4 | Aug 2016 | Mon | 1275 | 0.579 | mean 12.71, median 12.66, p10 12.07, p90 13.41 | mean 12.71, median 12.63, p10 12.07, p90 13.49 | 7.787 | month_sold (7.79), OCEAN_DIST (0.02), LND_SQFOOT (0.01) | 0 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 10 row(s) (0.1%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `meta_time_horizon_mismatch`: `sale_month` holds the first day of the sale month (the source gives no day), so each one-month test window holds a single date and its span reads as 1 day; the windows are calendar months (as perth_house_prices and zillow_prize).
- `splits_dimensions_off_protocol`: Five of the nine windows an IID split of this size would get: sales are dated by month and the data hold one year, so July 2016 and earlier would train on under half the sales (49.2% for July; Andrej, 2026-11-19).

## Data checks

### Feature summary

<details>
<summary>Show the table (17 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| avno60plus | category | 0 | 0 | 2 | 0.0, 1.0 |
| sale_month | datetime64\[ns\] | 0 | 0 | 12 | 2016-06-01 00:00:00, 2016-08-01 00:00:00, 2016-05-01 00:00:00, 2016-04-01 00:00… |
| LATITUDE | float64 | 0 | 0 | 13776 | 25.9081, 25.8375, 25.7496, 25.8166, 25.8532, 25.9374, 25.9395, 25.916, 25.6038,… |
| LONGITUDE | float64 | 0 | 0 | 13776 | -80.168, -80.2289, -80.4315, -80.1984, -80.2116, -80.2871, -80.2109, -80.1832, … |
| SALE_PRC | float64 | 0 | 0 | 2111 | 12.4292, 12.6115, 12.4684, 12.5062, 12.5425, 12.5776, 12.7657, 12.4875, 12.5602… |
| LND_SQFOOT | float64 | 0 | 0 | 4696 | 7500.0, 5000.0, 6000.0, 7875.0, 8250.0, 8000.0, 15000.0, 5500.0, 5250.0, 10000.0 |
| TOT_LVG_AREA | float64 | 0 | 0 | 2978 | 3079.0, 3199.0, 1440.0, 1701.0, 2176.0, 2091.0, 2193.0, 2578.0, 1913.0, 1664.0 |
| SPEC_FEAT_VAL | float64 | 0 | 0 | 7583 | 0.0, 550.0, 440.0, 4800.0, 1200.0, 3200.0, 2200.0, 2240.0, 2460.0, 1296.0 |
| RAIL_DIST | float64 | 0 | 0 | 13235 | 50.0, 49.9, 16135.4, 1802.3, 1675.8, 2966.8, 77.9, 699.9, 2973.7, 2539.6 |
| OCEAN_DIST | float64 | 0 | 0 | 13617 | 33545.3, 28968.2, 34891.0, 21012.0, 42047.0, 22211.5, 24820.4, 15183.3, 13858.2… |
| WATER_DIST | float64 | 0 | 0 | 13218 | 0.0, 7.2, 3713.1, 1958.6, 3424.0, 11.0, 10.5, 523.4, 1831.1, 31855.7 |
| CNTR_DIST | float64 | 0 | 0 | 13682 | 93953.7, 25074.0, 14557.6, 48378.1, 43025.9, 79187.6, 65275.1, 91755.8, 42437.5… |
| SUBCNTR_DI | float64 | 0 | 0 | 13642 | 60514.7, 14557.6, 44362.6, 25074.0, 37728.9, 45214.2, 44742.7, 55258.1, 45036.5… |
| HWY_DIST | float64 | 0 | 0 | 13213 | 2140.8, 3751.1, 11601.8, 6954.0, 2354.7, 6944.1, 4090.7, 997.3, 2971.6, 8165.7 |
| age | float64 | 0 | 0 | 96 | 0.0, 16.0, 26.0, 21.0, 11.0, 36.0, 12.0, 10.0, 23.0, 31.0 |
| month_sold | float64 | 0 | 0 | 12 | 6.0, 8.0, 5.0, 4.0, 3.0, 9.0, 7.0, 12.0, 11.0, 10.0 |
| structure_quality | float64 | 0 | 0 | 5 | 4.0, 2.0, 5.0, 1.0, 3.0 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.739 | 0.567 | 0.322 | 0.002 | log | 243800 | 940585 | exponential |

### Numeric features

<details>
<summary>Show the table (15 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| LATITUDE | 13932 | 25.7288 | 0.140633 | 25.4343 | 25.9744 |
| LONGITUDE | 13932 | -80.3275 | 0.0891991 | -80.5422 | -80.1197 |
| SALE_PRC | 13932 | 12.711 | 0.567812 | 11.1844 | 14.7901 |
| LND_SQFOOT | 13932 | 8620.88 | 6070.09 | 1248 | 57064 |
| TOT_LVG_AREA | 13932 | 2058.04 | 813.539 | 854 | 6287 |
| SPEC_FEAT_VAL | 13932 | 9562.49 | 13891 | 0 | 175020 |
| RAIL_DIST | 13932 | 8348.55 | 6178.03 | 10.5 | 29621.5 |
| OCEAN_DIST | 13932 | 31691 | 17595.1 | 236.1 | 75744.9 |
| WATER_DIST | 13932 | 11960.3 | 11933 | 0 | 50399.8 |
| CNTR_DIST | 13932 | 68490.3 | 32008.5 | 3825.6 | 159976 |
| SUBCNTR_DI | 13932 | 41115 | 22161.8 | 1462.8 | 110554 |
| HWY_DIST | 13932 | 7723.77 | 6068.94 | 90.2 | 48167.3 |
| age | 13932 | 30.6693 | 21.1531 | 0 | 96 |
| month_sold | 13932 | 6.65583 | 3.30152 | 1 | 12 |
| structure_quality | 13932 | 3.514 | 1.09744 | 1 | 5 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| avno60plus | 1 | 0.0 | 13724 | 98.51 |
| avno60plus | 2 | 1.0 | 208 | 1.49 |
| sale_month | 1 | 2016-06-01 00:00:00 | 1387 | 9.96 |
| sale_month | 2 | 2016-08-01 00:00:00 | 1275 | 9.15 |
| sale_month | 3 | 2016-05-01 00:00:00 | 1245 | 8.94 |
| sale_month | 4 | 2016-04-01 00:00:00 | 1234 | 8.86 |
| sale_month | 5 | 2016-03-01 00:00:00 | 1224 | 8.79 |

## Build

| field | value |
|---|---|
| uuid | 01a27283-d36b-73ac-bf51-cdef02a0e30c |
| checksum | v2:2a9fb8bd053ab4c040ed3793935c76b43f002439072461155c949171ceb5b109 |
| built_at | 2026-12-14T03:06:13+00:00 |
| path | miami_housing/01a27283-d36b-73ac-bf51-cdef02a0e30c |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
