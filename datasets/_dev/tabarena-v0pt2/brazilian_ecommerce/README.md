---
report_format: data-foundry-report-v2
unique_name: brazilian_ecommerce
container_format: 2
checksum: v2:865b58e639e1cc8c5c8d987d75cb7380b82902802f3a5a17c3a65b2f335d3773
build:
  uuid: 01a2727d-cce9-7793-b4e1-4b83220d1153
  checksum: v2:865b58e639e1cc8c5c8d987d75cb7380b82902802f3a5a17c3a65b2f335d3773
  built_at: '2026-12-14T02:59:39+00:00'
  path: brazilian_ecommerce/01a2727d-cce9-7793-b4e1-4b83220d1153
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
  n_rows: 88721
  n_features: 24
  dtypes:
    category: 7
    datetime64[ns]: 1
    float64: 13
    int64: 4
  n_test_dataset_rows: null
task:
  target: log_delivery_days
  problem_type: regression
  metric: rmsle
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: order_purchase_timestamp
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
  time_gap: 1
  time_gap_unit: months
  reason: 'A model refit at the start of each month predicts the delivery time of
    the orders placed during that month. The month just before the refit is a gap:
    many of its orders are still in transit at the refit, and the delivered ones are
    the fast ones, so a model that sees the purchase time as a number (AutoGluon keeps
    the epoch value next to the date parts) would learn that new orders are fast (see
    the decisions and curation_comments). The few older orders still in transit at
    the refit are left out of that window''s training rows, as in hotel_booking_demand.
    The test windows are calendar months walking back from July 2018, the newest month
    the review sample covers in full (see curation_comments), until the training side
    would fall below 50% of the rows: 5 windows, March to July 2018, newest first.
    The convention''s 9 windows for a dataset of this size do not fit above the 50%
    floor with monthly windows.'
  n_train:
    min: 49981
    max: 76876
  n_test:
    min: 5828
    max: 6913
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  - splits_rows_unused
  accepted:
    splits_dimensions_off_protocol: 'Five windows against the nine an IID split of
      88,721 orders would get (SPLIT-33): with monthly windows and the one-month gap,
      a sixth window would train on less than half the orders. The splits comment
      names the target, the count reached and what stops more (SPLIT-15; Lennart,
      2026-11-26).'
decisions:
- 'Orders placed from August 2018 on are cut: the last survey was sent on 2018-08-31'
- Training rows are orders placed a month or more before the window and delivered
  before it starts
---

# brazilian_ecommerce

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_delivery_days`, scored with `rmsle` on temporal splits by `order_purchase_timestamp`. 88,721 rows and 24 features. Source: Kaggle (2018).

Built as `01a2727d-cce9-7793-b4e1-4b83220d1153` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How many days will an online order in Brazil take to reach the customer?

**Use case.** At checkout, the Brazilian sales platform Olist estimates how long an order will take to arrive, for example to inform the customer or to flag orders likely to be late.

**One row.** One delivered order with a single seller, placed through Olist from 2016 to July 2018 (88,721 orders); the release is a random sample of the orders whose customer answered a review survey.

**Predicted.** The days from purchase to delivery at the customer, on a log scale (median 7.5 to 9 days in May-July 2018).

**Known at prediction time.** The purchase time, the customer's and the seller's location, the seller, the product's category, size, weight, photo count and text lengths, the item count, price and freight, the payment method and instalments, and the delivery date Olist promises at checkout.

**What the test data stands for.** Each test window is one month of orders, March to July 2018; training is the orders placed at least a month earlier and delivered before the window starts, as for a model refit every month.

**Our changes to the source.** We predict the delivery time instead of the review score the uploader's notebook predicts, keep orders placed before August 2018 (later ones lack their slow deliveries), and leave a one-month gap before each test month.

> **Use case fit: direct (the rows, features and split mirror the use case).** Everything the model sees is known at checkout, and the windows mirror a monthly refit with the deliveries known by then. Only orders with an answered review are in the release; if slow orders get more answers, the mix differs from all orders.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/brazilian_ecommerce.md`](../../../../curation/records/brazilian_ecommerce.md)
- The original source: <https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/brazilian_ecommerce/`. To get them:

```text
We download the Kaggle dataset published by Olist (version 2, the current one since 2021-10-01; DOI
10.34740/KAGGLE/DSV/195341). Pinned archive:
https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce?datasetVersionNumber=2
(42.6 MB; md5 in base64 8vNwTsCNVe+U/CiHvclkcg==, from Kaggle's Croissant metadata).

mkdir -p local-data-warehouse/brazilian_ecommerce
kaggle datasets download olistbr/brazilian-ecommerce -p local-data-warehouse/brazilian_ecommerce
unzip local-data-warehouse/brazilian_ecommerce/brazilian-ecommerce.zip -d local-data-warehouse/brazilian_ecommerce
rm local-data-warehouse/brazilian_ecommerce/brazilian-ecommerce.zip

The zip holds nine CSV files; the definition reads eight of them (not olist_geolocation_dataset.csv).
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/brazilian_ecommerce   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/brazilian_ecommerce   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce |
| year | 2018 |
| domain | business & marketing |
| license | CC BY-NC-SA 4.0 |
| data_tags | Non-IID, Temporal, Spatial |
| reference | Olist2018BrazilianEcommerce |
| rows x columns | 88,721 x 25 |
| task.target | log_delivery_days |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | order_purchase_timestamp |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0 |
| reason | A Kaggle dataset, not a competition: the data card suggests the delivery-time question but defines no metric; the task is our own. For a delivery time the error that matters is relative to the time (two days late on a three-day delivery is worse than on a thirty-day one), so RMSLE on the days. |
| target scale | ships on the `log` scale for modelling; scored on the original scale after the inverse of `log` |

<details>
<summary>Feature types: 7 categorical, 0 string, 1 datetime</summary>

- categorical (7): `customer_city`, `customer_state`, `seller_id`, `seller_city`, `seller_state`, `product_category_name`, `payment_type`
- string (0): none
- datetime (1): `order_purchase_timestamp`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{Olist2018BrazilianEcommerce,
  author = {{Olist} and Andr{\'e} Sionek},
  title = {Brazilian E-Commerce Public Dataset by Olist},
  year = {2018},
  howpublished = {\url{https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce}},
  doi = {10.34740/KAGGLE/DSV/195341},
  note = {Kaggle dataset}
}
```

</details>

## Sample rows

The first 5 of 88,721 rows of the final frame (the oldest rows: the frame is sorted by `order_purchase_timestamp`); 12 of 25 columns, the target first. Cells are cut at 40 characters.

| log_delivery_days | order_purchase_timestamp | customer_zip_code_prefix | customer_city | customer_state | n_items | n_products | price | freight_value | seller_id | product_category_name | product_name_length |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.00393 | 2016-09-15 12:16:38 | 14600 | sao joaquim da barra | SP | 3 | 1 | 134.97 | 8.49 | ecccfa2bb93b34a3bf033cc5d1dcdc69 | health_beauty | 34 |
| 3.14324 | 2016-10-03 09:44:50 | 4106 | sao paulo | SP | 1 | 1 | 29.9 | 15.56 | 522620dcb18a6b31cd7bdf73665113a9 | watches_gifts | 63 |
| 3.18045 | 2016-10-03 16:56:50 | 98280 | panambi | RS | 1 | 1 | 21.9 | 17.19 | f09b760d23495ac9a7e00d29b769007c | sports_leisure | 39 |
| 3.4201 | 2016-10-03 21:13:36 | 90040 | porto alegre | RS | 1 | 1 | 36.49 | 17.24 | 45d33f715e24d15a6ccf5c17b3a23e3c | sports_leisure | 39 |
| 3.31574 | 2016-10-03 22:06:03 | 13185 | hortolandia | SP | 1 | 1 | 119.9 | 13.56 | cca3071e3e9bb7d12640c9fbe2301306 | furniture_decor | 55 |

## Curation notes

We start with olist_orders_dataset.csv of the Kaggle release by Olist (version 2), joined on their keys with the customers, order items, products, sellers and payments files; one row per order.

- Prediction point: at checkout, from what is known when the customer places the order, including the delivery date Olist promises then.
- Task choice: the uploader's notebook predicts the review score, but a low score reaches ROC AUC 0.60 from the checkout features alone. We take the delivery time, which the data card suggests.
- Target: the log of the days from order_purchase_timestamp to order_delivered_customer_date, because the durations are right-skewed. The metric is RMSLE on the days, computed after the inverse (`target_transform="log"`; Lennart, 2026-10-21).
- Cohort: the review sample ends with the surveys sent on 2018-08-31, and a survey goes out at delivery or at the promised date. We keep orders placed before 2018-08-01 and promised by 2018-08-24, so every kept order would be in the sample whatever its delivery time (decision table).
- Cohort: delivered orders (status "delivered" with a delivery date) with one seller. The orders file has one delivery date per order, which mixes shipments when an order has several sellers.
- We drop order_approved_at, order_delivered_carrier_date and order_status (constant after the cohort filter), all recorded after checkout, and do not take shipping_limit_date from the items file, which is set at payment approval.
- We drop the identifiers order_id, customer_id, customer_unique_id and product_id. We keep seller_id as a category: sellers recur over time, the seller is known at checkout, and its handling speed is part of the task.
- Item and payment rows are aggregated per order (counts, sums, the payment methods joined as in "credit_card+voucher", the most installments). The product attributes are those of the first item; 98.0% of the kept orders hold one distinct product.
- The promised date becomes estimated_delivery_days (days after the purchase). It is Olist's own estimate at checkout, so we keep it.
- We translate the product categories with product_category_name_translation.csv (two without a translation keep their Portuguese name) and fix the misspelled product_name_lenght and product_description_lenght.
- A product weight of 0 g is set to missing.
- The zip code prefixes stay numeric: CEPs are assigned by region, so their order follows geography. The geolocation file (several coordinates per prefix) is not joined.
- Duplicates: orders that share every feature are one customer buying the same product from the same seller in the same second; we keep them as distinct orders.
- Split: monthly test windows with a one-month gap before each; training keeps only the orders delivered before the window starts (splits_comment, decision table). Without it the newest training orders are the fast ones, and untuned LightGBM with the purchase time as a number drops from mean R^2 0.353 to -0.054 on the log days. The gap costs a model without a numeric time axis 0.04 to 0.06 R^2.
- Anomaly: the sample holds only orders with an answered survey, which over-represents slow deliveries if their customers answer more often. We assume the effect is the same in every month; the release cannot show it.

## Splits

Expanding-window temporal splits: 5 test window(s) of 1 month, walking back from the newest data, newest first; train is all earlier data up to a gap of 1 months. Each train side keeps only the rows whose label was known (by `order_delivered_customer_date`) before its window starts. The test windows by `order_purchase_timestamp`, as listed: 2018-07-01 to 2018-07-31 (5,828 test, 76,876 train rows); 2018-06-01 to 2018-06-30 (5,985 test, 70,172 train rows); 2018-05-01 to 2018-05-31 (6,641 test, 63,372 train rows); 2018-04-01 to 2018-04-30 (6,670 test, 56,331 train rows); 2018-03-01 to 2018-03-31 (6,913 test, 49,981 train rows).

A model refit at the start of each month predicts the delivery time of the orders placed during that month. The month just before the refit is a gap: many of its orders are still in transit at the refit, and the delivered ones are the fast ones, so a model that sees the purchase time as a number (AutoGluon keeps the epoch value next to the date parts) would learn that new orders are fast (see the decisions and curation_comments). The few older orders still in transit at the refit are left out of that window's training rows, as in hotel_booking_demand. The test windows are calendar months walking back from July 2018, the newest month the review sample covers in full (see curation_comments), until the training side would fall below 50% of the rows: 5 windows, March to July 2018, newest first. The convention's 9 windows for a dataset of this size do not fit above the 50% floor with monthly windows.

5 repeat(s) x 1 fold(s) with seed 4267; train 49,981 to 76,876 rows, test 5,828 to 6,913 rows. Prediction horizon: 1 months. Gap between train and test: 1 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 76876 | 5828 | 2016-09-15 12:16:38 | 2018-05-31 23:51:24 | 2018-07-01 00:25:07 | 2018-07-31 23:54:20 |
| 1 | 0 | 70172 | 5985 | 2016-09-15 12:16:38 | 2018-04-30 23:47:26 | 2018-06-01 00:39:55 | 2018-06-30 23:59:49 |
| 2 | 0 | 63372 | 6641 | 2016-09-15 12:16:38 | 2018-03-31 23:54:10 | 2018-05-01 00:02:11 | 2018-05-31 23:51:24 |
| 3 | 0 | 56331 | 6670 | 2016-09-15 12:16:38 | 2018-02-28 23:57:55 | 2018-04-01 00:11:32 | 2018-04-30 23:47:26 |
| 4 | 0 | 49981 | 6913 | 2016-09-15 12:16:38 | 2018-01-31 23:58:22 | 2018-03-01 00:00:00 | 2018-03-31 23:54:10 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows brazilian_ecommerce`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jul 2018 | 5828 | 0.866 | mean 1.985, median 2.001, p10 1.14, p90 2.741 | mean 2.385, median 2.412, p10 1.538, p90 3.208 | 0.458 | estimated_delivery_days (0.46), seller_id (0.31), freight_value (0.29) | 2: n_items, n_products | 0.1259 |
| 1 | Jun 2018 | 5985 | 0.791 | mean 2.029, median 2.076, p10 1.161, p90 2.768 | mean 2.406, median 2.432, p10 1.577, p90 3.22 | 0.331 | freight_value (0.33), seller_id (0.27), estimated_delivery_days (0.26) | 2: n_items, n_products | 0.1387 |
| 2 | May 2018 | 6641 | 0.714 | mean 2.208, median 2.215, p10 1.264, p90 3.072 | mean 2.418, median 2.457, p10 1.603, p90 3.215 | 0.291 | freight_value (0.29), seller_id (0.28), seller_city (0.20) | 2: n_items, n_products | 0.1427 |
| 3 | Apr 2018 | 6670 | 0.635 | mean 2.221, median 2.234, p10 1.344, p90 3.069 | mean 2.398, median 2.424, p10 1.608, p90 3.171 | 0.29 | freight_value (0.29), seller_id (0.25), seller_city (0.14) | 2: n_items, n_products | 0.1124 |
| 4 | Mar 2018 | 6913 | 0.563 | mean 2.55, median 2.598, p10 1.568, p90 3.474 | mean 2.378, median 2.409, p10 1.592, p90 3.143 | 0.226 | seller_id (0.23), freight_value (0.19), estimated_delivery_days (0.18) | 2: n_items, n_products | 0.0767 |

## Decisions

### 1. Orders placed from August 2018 on are cut: the last survey was sent on 2018-08-31

The sample holds orders with an answered review, and the survey goes out at delivery or at the promised date. August orders are in it only when they arrived by the end of August, so their delivery times are cut short; June and July orders promised after 2018-08-24 are dropped too.

| purchase month | delivered_orders | p50_days | p90_days | max_days | promised_after_2018_08_24 |
|---|---|---|---|---|---|
| 2018-05 | 6749 | 9.1 | 21.4 | 143.4 | 0 |
| 2018-06 | 6096 | 8 | 15.9 | 136.8 | 4 |
| 2018-07 | 6156 | 7.5 | 16 | 77.7 | 239 |
| 2018-08 | 6351 | 7 | 13.1 | 50.8 | 3548 |

### 2. Training rows are orders placed a month or more before the window and delivered before it starts

At the start of a window many orders of the last month are still in transit, and the ones already delivered are the fast ones; a model that sees the purchase time as a number would learn that new orders are fast. So the last month before each window is a gap, and the few older orders still in transit are left out of that window's training rows.

| test month | test rows | last month: orders | last month: in transit | last month: median days, all | last month: median days, delivered | older: orders | older: in transit (left out) |
|---|---|---|---|---|---|---|---|
| 2018-07 | 5828 | 5985 | 27.5% | 8 | 7.1 | 76908 | 32 |
| 2018-06 | 5985 | 6641 | 34.7% | 9.2 | 7.1 | 70267 | 95 |
| 2018-05 | 6641 | 6670 | 38.0% | 9.3 | 7.6 | 63597 | 225 |
| 2018-04 | 6670 | 6913 | 50.1% | 13.4 | 9.1 | 56684 | 353 |
| 2018-03 | 6913 | 6505 | 53.1% | 14.3 | 10.6 | 50179 | 198 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 29 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_rows_unused`: 4 row(s) (0.0%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Five windows against the nine an IID split of 88,721 orders would get (SPLIT-33): with monthly windows and the one-month gap, a sixth window would train on less than half the orders. The splits comment names the target, the count reached and what stops more (SPLIT-15; Lennart, 2026-11-26).

## Data checks

### Feature summary

<details>
<summary>Show the table (25 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| product_category_name | category | 1314 | 1.48 | 73 | bed_bath_table, health_beauty, sports_leisure, computers_accessories, furniture… |
| customer_city | category | 0 | 0 | 4001 | sao paulo, rio de janeiro, belo horizonte, brasilia, curitiba, campinas, porto … |
| customer_state | category | 0 | 0 | 27 | SP, RJ, MG, RS, PR, SC, BA, DF, ES, GO |
| seller_id | category | 0 | 0 | 2794 | 4a3ca9315b744ce9f8e9374361493884, cc419e0650a3c5ba77189a1882b7556a, 6560211a19b… |
| seller_city | category | 0 | 0 | 577 | sao paulo, ibitinga, santo andre, curitiba, belo horizonte, rio de janeiro, rib… |
| seller_state | category | 0 | 0 | 22 | SP, MG, PR, RJ, SC, RS, DF, BA, GO, PE |
| payment_type | category | 1 | 0 | 6 | credit_card, boleto, credit_card+voucher, voucher, debit_card, credit_card+debi… |
| order_purchase_timestamp | datetime64\[ns\] | 0 | 0 | 88245 | 2018-06-01 13:39:44, 2018-07-28 13:11:22, 2018-03-31 15:08:21, 2017-11-20 10:59… |
| product_name_length | float64 | 1314 | 1.48 | 64 | 59.0, 60.0, 56.0, 58.0, 57.0, 55.0, 54.0, 53.0, 52.0, 48.0 |
| product_description_length | float64 | 1314 | 1.48 | 2872 | 1893.0, 492.0, 341.0, 903.0, 245.0, 348.0, 236.0, 366.0, 575.0, 523.0 |
| product_photos_qty | float64 | 1314 | 1.48 | 19 | 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0, 9.0 |
| product_weight_g | float64 | 17 | 0.02 | 2082 | 200.0, 150.0, 250.0, 300.0, 400.0, 100.0, 350.0, 500.0, 600.0, 700.0 |
| product_length_cm | float64 | 16 | 0.02 | 99 | 16.0, 20.0, 30.0, 17.0, 18.0, 25.0, 19.0, 40.0, 22.0, 50.0 |
| product_height_cm | float64 | 16 | 0.02 | 102 | 10.0, 20.0, 12.0, 15.0, 11.0, 2.0, 4.0, 8.0, 16.0, 5.0 |
| product_width_cm | float64 | 16 | 0.02 | 94 | 20.0, 11.0, 15.0, 16.0, 30.0, 12.0, 13.0, 14.0, 18.0, 40.0 |
| price | float64 | 0 | 0 | 6747 | 59.9, 69.9, 49.9, 89.9, 99.9, 79.9, 39.9, 29.9, 19.9, 29.99 |
| freight_value | float64 | 0 | 0 | 7277 | 15.1, 7.78, 14.1, 11.85, 18.23, 7.39, 16.11, 15.23, 8.72, 16.79 |
| payment_installments | float64 | 1 | 0 | 24 | 1.0, 2.0, 3.0, 4.0, 10.0, 5.0, 8.0, 6.0, 7.0, 9.0 |
| payment_value | float64 | 1 | 0 | 25798 | 77.57, 35.0, 73.34, 116.94, 107.78, 56.78, 65.0, 86.15, 99.9, 67.5 |
| estimated_delivery_days | float64 | 0 | 0 | 86422 | 28.4323, 40.4307, 20.0656, 15.5357, 28.2837, 25.4374, 37.2231, 32.4701, 22.3103… |
| log_delivery_days | float64 | 0 | 0 | 86533 | 1.9635, 1.6762, 2.4879, 1.8442, 2.6416, 2.0654, 2.1755, 3.0608, 2.5859, 1.9333 |
| customer_zip_code_prefix | int64 | 0 | 0 | 14635 | 22790, 24230, 24220, 22793, 22775, 29101, 35162, 35500, 13212, 22631 |
| n_items | int64 | 0 | 0 | 17 | 1, 2, 3, 4, 6, 5, 7, 8, 10, 12 |
| n_products | int64 | 0 | 0 | 7 | 1, 2, 3, 4, 6, 7, 5 |
| seller_zip_code_prefix | int64 | 0 | 0 | 2069 | 14940, 9015, 5849, 15025, 13405, 4782, 3426, 4160, 13232, 14840 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.01 | -0.225 | -1.084 | 0.46 | 0.05 | log1p | 328175 | 1.86861e+16 | exponential |

### Numeric features

<details>
<summary>Show the table (17 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| customer_zip_code_prefix | 88721 | 35473.4 | 29857 | 1003 | 99980 |
| n_items | 88721 | 1.12669 | 0.513523 | 1 | 21 |
| n_products | 88721 | 1.02357 | 0.177642 | 1 | 7 |
| price | 88721 | 136.304 | 209.344 | 0.85 | 13440 |
| freight_value | 88721 | 22.4103 | 21.1755 | 0 | 1794.96 |
| product_name_length | 87407 | 48.8523 | 9.9971 | 5 | 76 |
| product_description_length | 87407 | 790.092 | 652.193 | 4 | 3992 |
| product_photos_qty | 87407 | 2.2514 | 1.74549 | 1 | 20 |
| product_weight_g | 88704 | 2130.76 | 3801.42 | 2 | 40425 |
| product_length_cm | 88705 | 30.2188 | 16.1872 | 7 | 105 |
| product_height_cm | 88705 | 16.5209 | 13.3935 | 2 | 105 |
| product_width_cm | 88705 | 23.0806 | 11.778 | 6 | 118 |
| seller_zip_code_prefix | 88721 | 24605.1 | 27685.3 | 1001 | 99730 |
| payment_installments | 88720 | 2.91912 | 2.70348 | 0 | 24 |
| payment_value | 88720 | 158.744 | 218.819 | 10.07 | 13664.1 |
| estimated_delivery_days | 88721 | 24.2888 | 8.40725 | 2.01045 | 155.135 |
| log_delivery_days | 88721 | 2.33865 | 0.677939 | -0.628457 | 5.34534 |

</details>

### Categorical features

<details>
<summary>Show the table (40 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| customer_city | 1 | sao paulo | 13570 | 15.3 |
| customer_city | 2 | rio de janeiro | 6036 | 6.8 |
| customer_city | 3 | belo horizonte | 2468 | 2.78 |
| customer_city | 4 | brasilia | 1904 | 2.15 |
| customer_city | 5 | curitiba | 1361 | 1.53 |
| customer_state | 1 | SP | 36794 | 41.47 |
| customer_state | 2 | RJ | 11404 | 12.85 |
| customer_state | 3 | MG | 10486 | 11.82 |
| customer_state | 4 | RS | 4961 | 5.59 |
| customer_state | 5 | PR | 4536 | 5.11 |
| order_purchase_timestamp | 1 | 2018-06-01 13:39:44 | 3 | 0 |
| order_purchase_timestamp | 2 | 2018-07-28 13:11:22 | 3 | 0 |
| order_purchase_timestamp | 3 | 2018-03-31 15:08:21 | 3 | 0 |
| order_purchase_timestamp | 4 | 2017-11-20 10:59:08 | 3 | 0 |
| order_purchase_timestamp | 5 | 2018-04-11 10:48:14 | 3 | 0 |
| payment_type | 1 | credit_card | 66259 | 74.68 |
| payment_type | 2 | boleto | 17838 | 20.11 |
| payment_type | 3 | credit_card+voucher | 2036 | 2.29 |
| payment_type | 4 | voucher | 1400 | 1.58 |
| payment_type | 5 | debit_card | 1186 | 1.34 |
| product_category_name | 1 | bed_bath_table | 8367 | 9.43 |
| product_category_name | 2 | health_beauty | 7781 | 8.77 |
| product_category_name | 3 | sports_leisure | 6978 | 7.87 |
| product_category_name | 4 | computers_accessories | 6010 | 6.77 |
| product_category_name | 5 | furniture_decor | 5717 | 6.44 |
| seller_city | 1 | sao paulo | 21962 | 24.75 |
| seller_city | 2 | ibitinga | 5823 | 6.56 |
| seller_city | 3 | santo andre | 2447 | 2.76 |
| seller_city | 4 | curitiba | 2400 | 2.71 |
| seller_city | 5 | belo horizonte | 2167 | 2.44 |
| seller_id | 1 | 4a3ca9315b744ce9f8e9374361493884 | 1628 | 1.83 |
| seller_id | 2 | cc419e0650a3c5ba77189a1882b7556a | 1619 | 1.82 |
| seller_id | 3 | 6560211a19b47992c3666cc44a7e94c0 | 1601 | 1.8 |
| seller_id | 4 | 1f50f920176fa81dab994f9023523100 | 1335 | 1.5 |
| seller_id | 5 | da8622b14eb17ae2831f4ac5b9dab84a | 1214 | 1.37 |
| seller_state | 1 | SP | 62970 | 70.98 |
| seller_state | 2 | MG | 7135 | 8.04 |
| seller_state | 3 | PR | 6799 | 7.66 |
| seller_state | 4 | RJ | 3790 | 4.27 |
| seller_state | 5 | SC | 3277 | 3.69 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-cce9-7793-b4e1-4b83220d1153 |
| checksum | v2:865b58e639e1cc8c5c8d987d75cb7380b82902802f3a5a17c3a65b2f335d3773 |
| built_at | 2026-12-14T02:59:39+00:00 |
| path | brazilian_ecommerce/01a2727d-cce9-7793-b4e1-4b83220d1153 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
