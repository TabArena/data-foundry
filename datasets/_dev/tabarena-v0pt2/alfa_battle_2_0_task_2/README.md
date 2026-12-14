---
report_format: data-foundry-report-v2
unique_name: alfa_battle_2_0_task_2
container_format: 2
checksum: v2:5b54eb7102e2255ab66c2947e99e204f655c2a60bfbfe235aca930a4b1b65e8d
build:
  uuid: 01a2727d-c950-7f90-938a-b436f5718240
  checksum: v2:5b54eb7102e2255ab66c2947e99e204f655c2a60bfbfe235aca930a4b1b65e8d
  built_at: '2026-12-14T03:00:50+00:00'
  path: alfa_battle_2_0_task_2/01a2727d-c950-7f90-938a-b436f5718240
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
  n_rows: 963811
  n_features: 510
  dtypes:
    category: 14
    float32: 496
    int64: 1
  n_test_dataset_rows: null
task:
  target: default
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: default
  time_on: issue_month
  time_unit: months
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'A scoring model is refit on all products issued so far and used for the
    next two months. No source gives a horizon or a refit cadence, so the two months
    are a convention (CC 2026-11-11): the competition trained on the issues of a period
    and tested on the issues of the following period (Alfa-Bank, habr.com/ru/companies/alfa/articles/551130)
    without naming either length. We use 3 test windows of two issue months each,
    walking back from the newest: months 22-23, 20-21 and 18-19 (Andrej, 2026-11-20;
    months 14-15 of 2026-11-11 trained on 41.1% of the rows). Reaching further back
    for diversity was tested and found nothing to gain: the adversarial ROC AUC between
    two months climbs steadily with the months between them, and neighbouring months
    differ about equally wherever they lie (0.65-0.72 without the payment-system features),
    so no period justifies an older window. From each training side we remove the
    products of clients that also have a product in the test window (curation_comments,
    "Repeat clients"): their default flags were most likely not known when the test
    products were issued. The windows hold 120,428, 107,844 and 121,390 products and
    train on 804,162, 702,678 and 581,221 after the filter removes 39,221, 32,861
    and 32,928 (83.4%, 72.9% and 60.3% of the 963,811 rows; 87.5%, 76.3% and 63.7%
    before it). The default rate is 3.02%, 3.36% and 3.12% in the windows (2.78%,
    2.67% and 2.58% on the train sides). The competition''s test labels are not public,
    so we split the 24 labelled months, and 3 windows of 7 months would leave 58%,
    27% and 6% of the data for training. The flag of any product issued in the 12
    months before a window may still change after the window starts, so the other
    training products of those months hold labels a deployed model would not have
    had yet; a 12-month gap would leave 13-27% of the rows for training, a 6-month
    gap 35-53% (before the filter). At equal training size, a 6-month gap lowers untuned
    LightGBM by 0.014-0.015 ROC AUC on the newest and the oldest window (months 22-23
    and 18-19, measured 2026-10-26), an upper bound on that optimism (it mixes in
    the cost of older training data).


    Exception to SPLIT-10 (2026-10-21, Lennart): the data has no label dates and a
    default can be flagged up to a year after the issue, so a gap of the label delay
    leaves 13-27% (12 months) or 35-53% (6 months) of the rows for training in the
    windows of 2026-11-20, below the floor. Serves SPLIT-14 (Must). SPLIT-9 is met
    by removing the measurable shortcut, the products of the test window''s clients;
    the diffuse rest of unmatured labels falls under SPLIT-10 (principles.md, Tensions).
    No gap (gap 0; Lennart, 2026-10-26).'
  n_train:
    min: 581221
    max: 804162
  n_test:
    min: 107844
    max: 121390
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted: {}
decisions:
- Issue month reconstructed from the week codes of the transactions
- Training sides without the products of the test window's clients
---

# alfa_battle_2_0_task_2

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `default`, scored with `roc_auc` on temporal splits by `issue_month` (one step is a month). 963,811 rows and 510 features. Source: Other (2020).

Built as `01a2727d-c950-7f90-938a-b436f5718240` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a client default on a credit product the bank has just issued?

**Use case.** When a bank issues a credit product to a card client, it adds a score from the client's card transactions to its existing scorecards (credit bureau, application form), to decide on the product and its terms.

**One row.** One issued credit product (issued products only, no rejected applications), with the client's card transactions of the year before.

**Predicted.** Whether the client defaulted on it (2.8% did); the source states no horizon.

**Known at prediction time.** The product type and 508 summaries of the year's card transactions (amounts, timing, merchants, money in and out, recent activity).

**What the test data stands for.** Each test window is two of the 24 issue months, walking back from the newest: months 22-23, 20-21 and 18-19; training is every earlier issue, without the products of clients who also have one in the test window.

**Our changes to the source.** We reconstruct the issue month from the transactions, as the data has no dates, and summarise the transactions like the competition's top solutions.

> **Use case fit: approximate (a stand-in with a known gap).** The issue months are reconstructed rather than given, and the default has no stated horizon, so the newest training products may not yet show a default that will come.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/alfa_battle_2_0_task_2.md`](../../../../curation/records/alfa_battle_2_0_task_2.md)
- The original source: <https://boosters.pro/championship/alfabattle2/overview>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/alfa_battle_2_0_task_2/`. To get them:

```text
The competition files were hosted on boosters.pro, whose download links (https://boosters.pro/api/ch/files/pub/<file>) now redirect to a 404 page (checked 2026-10-06). Alfa-Bank re-hosted them, without a login, for its 2022 ODS.ai competition on the same data (https://ods.ai/competitions/dl-fintech-card-transactions, data tab); the archive holds the organizer's files of November 2020. We download the labelled train files (the test labels were never released).

mkdir -p local-data-warehouse/alfa_battle_2_0_task_2 && cd local-data-warehouse/alfa_battle_2_0_task_2
wget https://storage.yandexcloud.net/ds-ods/files/materials/3634ff95/train_target.csv
wget https://storage.yandexcloud.net/ds-ods/files/materials/6e991b7f/train_transactions_contest.zip
unzip train_transactions_contest.zip -x '__MACOSX/*' && rm train_transactions_contest.zip

This gives train_target.csv (10,498,134 bytes, sha256 470ea19c...3d74) and the 50 files train_transactions_contest/part_*.parquet (4,242,459,450 bytes). Fallback: the Kaggle mirror mrmorj/alfabattle-20 (uploaded 2020-12-12) holds byte-identical files (sha256 compared 2026-10-07) as alfabattle2_train_target.csv and alfabattle2_train_transactions_contest/train_transactions_contest/part_*.parquet; rename them to the paths above. `_prepare_raw_files` aggregates the transactions once into train_features.parquet.
```

On first use, `_prepare_raw_files` writes `train_features.parquet`, `issue_calendar.csv` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/alfa_battle_2_0_task_2   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/alfa_battle_2_0_task_2   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://boosters.pro/championship/alfabattle2/overview |
| year | 2020 |
| domain | finance |
| license | Competition rules (Alfa Battle 2.0 Rules, Sec. 3.10 and 5.6): participants must not publish or pass on the data. Alfa-Bank later allowed its use in scientific publications and theses (habr.com/ru/companies/alfa/articles/551130) and re-hosted it for its 2022 ODS.ai competition; the Kaggle mirror mrmorj/alfabattle-20 labels it CC0-1.0 (the uploader's label) |
| data_tags | Non-IID, Temporal, Anonymized |
| reference | AlfaBank2020AlfaBattle2 |
| rows x columns | 963,811 x 511 |
| task.target | default |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | default |
| task.time_on | issue_month |
| task.time_unit | months |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | ROC AUC |
| reference | https://boosters.pro/championship/alfabattle2/overview (record's competition-page excerpt: 'ROC AUC'); habr.com/ru/companies/alfa/articles/551130 |
| definition | ROC AUC of the default flag per product (loan) |

<details>
<summary>Feature types: 14 categorical, 0 string, 0 datetime</summary>

- categorical (14): `product`, `last_mcc`, `last_mcc_category`, `last_card_type`, `last_operation_type`, `last_city`, `last_country`, `mode_mcc`, `mode_mcc_category`, `mode_card_type`, `mode_operation_type`, `mode_city`, `mode_country`, `default`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{AlfaBank2020AlfaBattle2,
  author = {{Alfa-Bank}},
  title  = {{AlfaBattle} 2.0, Task 2: Credit Scoring from Card Transactions},
  year   = {2020},
  howpublished = {\url{https://boosters.pro/championship/alfabattle2/overview}},
  note   = {Data science competition on Boosters.pro, 12 December 2020 to 18 January 2021, final on 29 January 2021}
}
```

</details>

## Sample rows

The first 5 of 963,811 rows of the final frame (the oldest rows: the frame is sorted by `issue_month`); 12 of 511 columns, the target first. Cells are cut at 40 characters.

| default | issue_month | product | n_transactions | share_no_amount | rub_sum | rub_mean | rub_median | rub_std | rub_min | rub_max | hour_diff_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 0 | 0 | 73 | 0 | 291979 | 3999.71 | 2838 | 4808.88 | 133 | 28755 | 96.875 |
| Yes | 0 | 2 | 154 | 0 | 80397 | 522.058 | 157 | 1020.08 | 5.03 | 6000 | 51.5752 |
| No | 0 | 1 | 44 | 0 | 269482 | 6124.6 | 4031.57 | 6583.28 | 155 | 32618 | 181.372 |
| No | 0 | 2 | 66 | 0 | 78557 | 1190.26 | 376.8 | 1747.15 | 25 | 7300 | 128.785 |
| Yes | 0 | 1 | 65 | 0 | 291294 | 4481.45 | 1089 | 9152.33 | 34.89 | 65000 | 125.266 |

## Curation notes

We start with train_target.csv and the 50 train transaction files of AlfaBattle 2.0, task 2 (Alfa-Bank on Boosters.pro, 2020), from the organizer's archive on ODS.ai.

- Prediction point: a credit product is issued. The bank knows the product type and the client's card transactions of the preceding year (Alfa-Bank on Habr, 2021). The target `default` is the source's flag "1 - факт ухода в дефолт" (1: the applicant defaulted), with no horizon stated.
- Features: the source is an event sequence per product; we aggregate it like the competition's top solutions (record), whose boosting reached 0.774-0.780 private ROC AUC against 0.737 public for the organizers' 127-feature baseline. Their label encodings, embeddings and sequence-model scores are modelling steps and stay out.
- We restore rubles (`exp(amnt * 17.8209) - 1`, as the 1st, 9th and 15th place did; about 70% come out whole within a kopeck, the rest are real kopeck prices, and that share peaks sharply at this scale) and aggregate: amount, gap and recency statistics; count share, amount share and mean amount per value of ten coded columns and of the 30 most frequent `mcc` and `card_type` codes; distinct values, mode and last values; money in (`income_flag` 2) against out and twelve 30-day blocks; daily activity; a running balance proxy; the last 30 and 90 days. Four features that copy another on every row are dropped (`COPY_COLUMNS`), leaving 508 aggregates. LightGBM with default settings: ROC AUC 0.779 / 0.763 / 0.761 on the windows of 2026-10-26 (months 22-23, 20-21 and 18-19), newest first (before the 4 copies were dropped).
- The coded values and the 30 most frequent codes are chosen over all transactions, test windows included: a pipeline choice that approximates the task (a deployed model would choose from its own history), not a value computed from test rows; kept (Lennart, 2026-10-19).
- Two codes of the source become missing values before aggregating: `amnt` 0.0, which "corresponds to missing values", and `hour_diff` -1, which marks the first transaction of the window. Counts include every transaction, and a statistic over no known amount stays missing.
- Time: the data has no dates, but later applications have a later `app_id`. The week code of each product's latest transaction splits `app_id` into 24 runs, one per issue month (`rolling_months`); `calendar_months` moves 292 products at the month edges to the month whose calendar fits them, and `issue_calendar` finds one issue date per month (first decision; `app_id` 0-4 stay in month 0). We keep `issue_month` (0-23) as the time column and drop `app_id` and the latest-transaction fields, which only date the issue.
- Repeat clients: there is no client id, but a client's products issued less than a year apart share identical transactions. We link two products by the `LINK_*` rules (at least 3 identical transactions, 80% of the smaller product's, in the 28 days before an issue date) and take connected products as one client (`client_keys`). In the newest window the test products whose client's earlier product defaulted default in 95.6% of cases, the other linked ones in 2.5% and the unlinked ones in 2.7% (second decision). That earlier flag was most likely set after the test product was issued, so it carries the test product's own outcome: over consecutive products of a client, the later one defaults in 95.1% of cases when the earlier one did, flat over lags of 1-10 months, but the earlier one has defaulted in only 45.5% of cases when the later one did (a bank does not issue new credit to a client already in default). `_make_splits` removes from each training side the products of clients with a product in the test window: an evaluation stand-in for an as-of filter on the label dates, which the data does not have.
- Note: the default rate rises from 2.0-2.6% (months 1-12) to 3.4% (month 21), then falls to 3.1% and 3.0% (months 22-23). The dip holds for products with an earlier product of the same client (5.2% in month 20 to 4.0% in month 23, about 4.6 standard errors) and a little for first products (2.85% to 2.6%). The flag has no stated horizon, so this is maybe right-censoring of the newest months (defaults not yet flagged when the data was extracted), or a cluster of clients around months 20-21; labels from a later extraction would settle it.
- No duplicate rows.

## Splits

Expanding-window temporal splits: 3 test window(s) of 2 time values, starting at 22, 20, 18, newest first; train is all earlier data. Each train side keeps no row of an entity of `client_key` that its window tests. The test windows by `issue_month`, as listed: 22 to 23 (120,428 test, 804,162 train rows); 20 to 21 (107,844 test, 702,678 train rows); 18 to 19 (121,390 test, 581,221 train rows).

A scoring model is refit on all products issued so far and used for the next two months. No source gives a horizon or a refit cadence, so the two months are a convention (CC 2026-11-11): the competition trained on the issues of a period and tested on the issues of the following period (Alfa-Bank, habr.com/ru/companies/alfa/articles/551130) without naming either length. We use 3 test windows of two issue months each, walking back from the newest: months 22-23, 20-21 and 18-19 (Andrej, 2026-11-20; months 14-15 of 2026-11-11 trained on 41.1% of the rows). Reaching further back for diversity was tested and found nothing to gain: the adversarial ROC AUC between two months climbs steadily with the months between them, and neighbouring months differ about equally wherever they lie (0.65-0.72 without the payment-system features), so no period justifies an older window. From each training side we remove the products of clients that also have a product in the test window (curation_comments, "Repeat clients"): their default flags were most likely not known when the test products were issued. The windows hold 120,428, 107,844 and 121,390 products and train on 804,162, 702,678 and 581,221 after the filter removes 39,221, 32,861 and 32,928 (83.4%, 72.9% and 60.3% of the 963,811 rows; 87.5%, 76.3% and 63.7% before it). The default rate is 3.02%, 3.36% and 3.12% in the windows (2.78%, 2.67% and 2.58% on the train sides). The competition's test labels are not public, so we split the 24 labelled months, and 3 windows of 7 months would leave 58%, 27% and 6% of the data for training. The flag of any product issued in the 12 months before a window may still change after the window starts, so the other training products of those months hold labels a deployed model would not have had yet; a 12-month gap would leave 13-27% of the rows for training, a 6-month gap 35-53% (before the filter). At equal training size, a 6-month gap lowers untuned LightGBM by 0.014-0.015 ROC AUC on the newest and the oldest window (months 22-23 and 18-19, measured 2026-10-26), an upper bound on that optimism (it mixes in the cost of older training data).

Exception to SPLIT-10 (2026-10-21, Lennart): the data has no label dates and a default can be flagged up to a year after the issue, so a gap of the label delay leaves 13-27% (12 months) or 35-53% (6 months) of the rows for training in the windows of 2026-11-20, below the floor. Serves SPLIT-14 (Must). SPLIT-9 is met by removing the measurable shortcut, the products of the test window's clients; the diffuse rest of unmatured labels falls under SPLIT-10 (principles.md, Tensions). No gap (gap 0; Lennart, 2026-10-26).

3 repeat(s) x 1 fold(s) with seed 4267; train 581,221 to 804,162 rows, test 107,844 to 121,390 rows. Prediction horizon: 2 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 804162 | 120428 | 0 | 21 | 22 | 23 |
| 1 | 0 | 702678 | 107844 | 0 | 19 | 20 | 21 |
| 2 | 0 | 581221 | 121390 | 0 | 17 | 18 | 19 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows alfa_battle_2_0_task_2`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 22 - 23 (months) | 120428 | 0.834 | Yes 2.8% (about 3,408) | Yes 2.9% (about 23,723) | 2.244 | share_payment_system_3 (2.24), amount_share_payment_system_3 (1.80), amount_sha… | 55: amount_share_operation_kind_6, share_operation_type_12, share_operation_typ… | 0.0001 |
| 1 | 20 - 21 (months) | 107844 | 0.729 | Yes 3.4% (about 3,710) | Yes 2.7% (about 18,972) | 1.795 | share_payment_system_3 (1.79), amount_share_payment_system_3 (1.42), amount_sha… | 56: amount_share_operation_kind_6, share_operation_type_12, share_operation_typ… | 0.0001 |
| 2 | 18 - 19 (months) | 121390 | 0.603 | Yes 3.2% (about 3,927) | Yes 2.6% (about 14,996) | 1.136 | share_payment_system_3 (1.14), amount_share_payment_system_3 (0.93), amount_sha… | 55: amount_share_operation_kind_6, share_operation_type_12, share_operation_typ… | 0.0031 |

## Decisions

### 1. Issue month reconstructed from the week codes of the transactions

Along app_id (the issue order) the week code of a product's latest transaction marks 24 runs, and 11 of the 12 codes recur in the second year: 24 monthly issue dates of two years. `share` is the share of products with the run's code among those whose latest transaction is at most 2 days before the issue (months 7 and 16, issued on a Tuesday, mix two codes). `issue_day` and `days_since_previous` come from the week-code calendars of all transactions (`issue_calendar`): `agreement` is the share of days-before values on which a month's calendar equals the previous month's at that gap, `second_best_agreement` the same at the next best gap, and `calendar_share` the smallest share of a month's dominant week code per days-before value. `calendar_months` moved 292 products to a neighbouring month.

| issue_month | first_app_id | last_app_id | products | default_rate | issue_day | agreement | second_best_agreement | calendar_share | days_since_previous | week_code | share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 16790 | 16184 | 0.0313 | 0 | nan | nan | 0.998655 | nan | 1 | 1 |
| 1 | 16791 | 33971 | 16537 | 0.023 | 31 | 1 | 0.859327 | 0.999256 | 31 | 48 | 1 |
| 2 | 33972 | 57852 | 22924 | 0.0261 | 59 | 1 | 0.857576 | 1 | 28 | 32 | 1 |
| 3 | 57853 | 82965 | 24200 | 0.0199 | 90 | 1 | 0.857143 | 0.999314 | 31 | 18 | 1 |
| 4 | 82966 | 110911 | 26750 | 0.0202 | 120 | 1 | 0.857576 | 1 | 30 | 2 | 1 |
| 5 | 110912 | 135630 | 23292 | 0.0235 | 151 | 1 | 0.859327 | 1 | 31 | 13 | 1 |
| 6 | 135631 | 169315 | 32375 | 0.0235 | 181 | 1 | 0.857576 | 0.99448 | 30 | 3 | 1 |
| 7 | 169316 | 200901 | 29570 | 0.0216 | 212 | 1 | 0.857143 | 1 | 31 | 37 | 0.782 |
| 8 | 200902 | 230855 | 27699 | 0.0219 | 243 | 1 | 0.857143 | 0.995735 | 31 | 12 | 1 |
| 9 | 230856 | 270097 | 37393 | 0.0251 | 273 | 1 | 0.857576 | 1 | 30 | 17 | 1 |
| 10 | 270098 | 313103 | 41026 | 0.0259 | 304 | 1 | 0.859327 | 1 | 31 | 45 | 1 |
| 11 | 313104 | 356867 | 41724 | 0.0229 | 334 | 1 | 0.857576 | 0.999589 | 30 | 38 | 1 |
| 12 | 356868 | 394834 | 36342 | 0.0243 | 365 | 1 | 0.857143 | 0.999588 | 31 | 1 | 1 |
| 13 | 394836 | 438260 | 41652 | 0.0269 | 396 | 1 | 0.859327 | 1 | 31 | 48 | 1 |
| 14 | 438261 | 485584 | 45562 | 0.0257 | 424 | 1 | 0.858434 | 1 | 28 | 32 | 1 |
| 15 | 485585 | 532449 | 45375 | 0.0284 | 455 | 1 | 0.857143 | 0.996261 | 31 | 18 | 1 |
| 16 | 532450 | 587558 | 53410 | 0.0288 | 485 | 1 | 0.857576 | 1 | 30 | 44 | 0.741 |
| 17 | 587559 | 641781 | 52134 | 0.0289 | 516 | 1 | 0.857143 | 0.997832 | 31 | 13 | 1 |
| 18 | 641782 | 706855 | 62256 | 0.0309 | 546 | 1 | 0.857576 | 0.999832 | 30 | 3 | 1 |
| 19 | 706857 | 767737 | 59134 | 0.0316 | 577 | 1 | 0.859327 | 1 | 31 | 37 | 1 |
| 20 | 767739 | 818366 | 49299 | 0.0336 | 608 | 1 | 0.857143 | 0.999937 | 31 | 12 | 1 |
| 21 | 818367 | 878805 | 58545 | 0.0336 | 638 | 1 | 0.857576 | 0.999912 | 30 | 17 | 1 |
| 22 | 878806 | 939297 | 58377 | 0.0307 | 669 | 1 | 0.859327 | 0.999903 | 31 | 45 | 1 |
| 23 | 939298 | 1003050 | 62051 | 0.0297 | 699 | 1 | 0.857576 | 1 | 30 | 38 | 1 |

### 2. Training sides without the products of the test window's clients

A product is linked to the client's other products by identical transactions: 301,657 products belong to a client with several products, 132,561 clients, of whom 4 have two products in one month. The earlier product's default flag was most likely not known when the test product was issued (a bank does not issue new credit to a client already in default), so the earlier product is removed from the training side.

| split | test months | test products | test products with an earlier product of the client | training products removed | training products kept | test products whose client's earlier product defaulted | their default rate | default rate when it did not | default rate of the other test products |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 22-23 | 120428 | 28450 | 39221 | 804162 | 502 | 0.956 | 0.0246 | 0.0269 |
| 1 | 20-21 | 107844 | 24573 | 32861 | 702678 | 540 | 0.963 | 0.0289 | 0.029 |
| 2 | 18-19 | 121390 | 25272 | 32928 | 581221 | 478 | 0.937 | 0.0254 | 0.0282 |

## Bundle checks

0 error(s), 0 warning(s), 4 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 492,507,421 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 492,507,421 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_rows_unused`: 219 row(s) (0.0%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 14 feature(s) mostly one value whose other values become much rarer or more common in a test window: `share_operation_type_12` (r0f0 1.01% of the train rows other than 0.0, 1.92% of the test rows); `amount_share_operation_type_12` (r0f0 0.94% of the train rows other than 0.0, 1.76% of the test rows); `amount_share_operation_type_group_3` (r0f0 0.05% of the train rows other than 0.0, 0.18% of the test rows); `share_payment_system_5` (r0f0 0.89% of the train rows other than 0.0, 2.03% of the test rows); `amount_share_payment_system_5` (r0f0 0.77% of the train rows other than 0.0, 1.78% of the test rows); and 9 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (511 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| product | category | 0 | 0 | 5 | 0, 1, 2, 3, 4 |
| last_mcc | category | 0 | 0 | 108 | 2, 1, 9, 4, 3, 11, 7, 8, 5, 10 |
| last_mcc_category | category | 0 | 0 | 28 | 2, 1, 3, 4, 8, 5, 6, 7, 11, 9 |
| last_card_type | category | 0 | 0 | 173 | 2, 5, 1, 3, 6, 67, 10, 11, 4, 14 |
| last_operation_type | category | 0 | 0 | 22 | 1, 2, 4, 3, 6, 5, 7, 10, 8, 11 |
| last_city | category | 0 | 0 | 163 | 1, 2, 3, 4, 5, 6, 7, 9, 163, 11 |
| last_country | category | 0 | 0 | 24 | 1, 2, 3, 24, 4, 13, 5, 8, 9, 6 |
| mode_mcc | category | 0 | 0 | 108 | 1, 2, 4, 3, 9, 6, 8, 7, 11, 5 |
| mode_mcc_category | category | 0 | 0 | 27 | 1, 2, 4, 3, 8, 5, 6, 12, 9, 11 |
| mode_card_type | category | 0 | 0 | 171 | 5, 1, 2, 6, 3, 10, 11, 67, 14, 175 |
| mode_operation_type | category | 0 | 0 | 21 | 1, 2, 4, 3, 6, 14, 10, 7, 8, 11 |
| mode_city | category | 0 | 0 | 163 | 1, 2, 3, 4, 5, 6, 7, 9, 11, 8 |
| mode_country | category | 0 | 0 | 24 | 1, 3, 24, 5, 6, 8, 7, 2, 4, 16 |
| default | category | 0 | 0 | 2 | No, Yes |
| mean_rub_operation_type_group_3 | float32 | 963295 | 99.95 | 407 | 5000.0024, 10000.0059, 1280.0005, 1500.0006, 500.0002, 4000.002, 6000.0029, 499… |
| mean_rub_country_16 | float32 | 955511 | 99.14 | 5677 | 1000.0004, 500.0002, 200.0001, 100.0, 300.0001, 150.0, 5000.0024, 2000.0009, 12… |
| mean_rub_payment_system_5 | float32 | 954715 | 99.06 | 8739 | 5000.0024, 3000.0015, 10000.0059, 500.0002, 4000.002, 8000.0044, 20000.0117, 35… |
| mean_rub_operation_type_12 | float32 | 953223 | 98.9 | 10155 | 500.0002, 200.0001, 105.0, 34.0, 300.0001, 601.0002, 210.0001, 251.7501, 93.0, … |
| mean_rub_card_type_34 | float32 | 952450 | 98.82 | 11130 | 500.0002, 1000.0004, 5000.0024, 3000.0015, 10000.0059, 7000.0039, 2500.0012, 10… |
| mean_rub_card_type_28 | float32 | 952289 | 98.8 | 11431 | 1000.0004, 100.0, 5000.0024, 500.0002, 2000.0009, 4000.002, 7500.0039, 1800.000… |
| mean_rub_card_type_13 | float32 | 951905 | 98.76 | 11789 | 5000.0024, 10000.0059, 15000.0088, 300.0001, 2000.0009, 500.0002, 100.0, 20000.… |
| mean_rub_card_type_19 | float32 | 951588 | 98.73 | 12099 | 10000.0059, 5000.0024, 500.0002, 1000.0004, 8000.0044, 35000.0234, 1500.0006, 5… |
| mean_rub_currency_4 | float32 | 950123 | 98.58 | 12856 | 15061.0283, 8175.6367, 12158.0674, 2113.2109, 1057.1205, 3874.9487, 6009.3608, … |
| mean_rub_card_type_17 | float32 | 949025 | 98.47 | 14589 | 500.0002, 1000.0004, 10000.0059, 1500.0006, 600.0002, 2000.0009, 1200.0005, 500… |
| mean_rub_card_type_22 | float32 | 947017 | 98.26 | 16531 | 10000.0059, 100.0, 1000.0004, 4500.0024, 1500.0006, 4000.002, 3000.0015, 5000.0… |
| mean_rub_card_type_37 | float32 | 946291 | 98.18 | 17150 | 1000.0004, 5000.0024, 100.0, 10000.0059, 500.0002, 3000.0015, 2000.0009, 200.00… |
| mean_rub_card_type_16 | float32 | 944651 | 98.01 | 18474 | 10000.0059, 1000.0004, 5000.0024, 100000.0703, 50000.0312, 15000.0088, 500.0002… |
| mean_rub_card_type_27 | float32 | 944195 | 97.96 | 19102 | 1000.0004, 10000.0059, 500.0002, 3000.0015, 30000.0176, 15000.0088, 50000.0312,… |
| mean_rub_card_type_7 | float32 | 942583 | 97.8 | 21002 | 2000.0009, 1000.0004, 10000.0059, 1200.0005, 1500.0006, 5000.0024, 500.0002, 15… |
| mean_rub_card_type_12 | float32 | 942492 | 97.79 | 20934 | 1000.0004, 5000.0024, 4000.002, 3000.0015, 10000.0059, 100.0, 2000.0009, 25000.… |
| mean_rub_card_type_4 | float32 | 941684 | 97.7 | 21930 | 2000.0009, 1000.0004, 5000.0024, 3000.0015, 25000.0156, 4000.002, 35000.0234, 5… |
| mean_rub_card_type_60 | float32 | 939664 | 97.49 | 23299 | 100.0, 3000.0015, 2000.0009, 500.0002, 5000.0024, 4000.002, 1000.0004, 7000.003… |
| mean_rub_card_type_54 | float32 | 939349 | 97.46 | 23646 | 100.0, 1000.0004, 10000.0059, 200.0001, 5000.0024, 500.0002, 2000.0009, 4000.00… |
| mean_rub_card_type_8 | float32 | 938738 | 97.4 | 24060 | 10000.0059, 1000.0004, 5000.0024, 500.0002, 2000.0009, 3000.0015, 100.0, 15000.… |
| mean_rub_country_6 | float32 | 938523 | 97.38 | 23653 | 990.0004, 490.0002, 250.0001, 300.0001, 3677.0234, 6121.9502, 838.6053, 699.990… |
| mean_rub_card_type_52 | float32 | 938220 | 97.34 | 24677 | 100.0, 10000.0059, 5000.0024, 1000.0004, 500.0002, 200.0001, 2000.0009, 25000.0… |
| mean_rub_card_type_9 | float32 | 937973 | 97.32 | 25007 | 1000.0004, 5000.0024, 3000.0015, 10000.0059, 2000.0009, 20000.0117, 1500.0006, … |
| mean_rub_card_type_46 | float32 | 936882 | 97.21 | 26621 | 1000.0004, 100.0, 500.0002, 200.0001, 5000.0024, 1200.0005, 800.0003, 2000.0009… |
| mean_rub_country_7 | float32 | 933178 | 96.82 | 28027 | 4950.0024, 6000.0029, 7000.0039, 7200.0039, 3900.002, 5250.0024, 9450.0049, 480… |
| mean_rub_card_type_21 | float32 | 933084 | 96.81 | 29460 | 1000.0004, 500.0002, 100.0, 5000.0024, 200.0001, 300.0001, 3000.0015, 2000.0009… |
| mean_rub_card_type_11 | float32 | 932318 | 96.73 | 31021 | 5000.0024, 10000.0059, 100.0, 200.0001, 3000.0015, 1000.0004, 300.0001, 4000.00… |
| mean_rub_country_10 | float32 | 930415 | 96.54 | 23198 | 549.0002, 799.0003, 999.0004, 1999.0009, 169.0, 499.0002, 299.0001, 599.0002, 1… |
| mean_rub_card_type_10 | float32 | 930203 | 96.51 | 32964 | 100.0, 5000.0024, 200.0001, 1000.0004, 10000.0059, 500.0002, 3000.0015, 3500.00… |
| mean_rub_card_type_26 | float32 | 930192 | 96.51 | 32884 | 5000.0024, 100.0, 2500.0012, 3000.0015, 2000.0009, 1000.0004, 4000.002, 500.000… |
| mean_rub_card_type_14 | float32 | 923170 | 95.78 | 39070 | 5000.0024, 500.0002, 10000.0059, 1000.0004, 100.0, 4000.002, 3000.0015, 200.000… |
| mean_rub_country_8 | float32 | 921345 | 95.59 | 29937 | 500.0002, 1000.0004, 300.0001, 100.0, 2000.0009, 5000.0024, 3000.0015, 200.0001… |
| mean_rub_card_type_23 | float32 | 917537 | 95.2 | 38964 | 1000.0004, 200.0001, 5000.0024, 10000.0059, 2000.0009, 500.0002, 3000.0015, 400… |
| mean_rub_mcc_27 | float32 | 908873 | 94.3 | 25893 | 100.0, 500.0002, 200.0001, 300.0001, 1000.0004, 400.0002, 150.0, 50.0, 60.0, 60… |
| mean_rub_card_type_6 | float32 | 903460 | 93.74 | 58723 | 5000.0024, 100.0, 10000.0059, 3000.0015, 1000.0004, 2000.0009, 4000.002, 500.00… |
| mean_rub_card_type_175 | float32 | 898910 | 93.27 | 48799 | 5000.0024, 3000.0015, 2000.0009, 4000.002, 1000.0004, 10000.0059, 100.0, 2500.0… |
| mean_rub_operation_type_15 | float32 | 897904 | 93.16 | 29924 | 100.0, 500.0002, 1000.0004, 1.01, 200.0001, 300.0001, 150.0, 400.0002, 2000.000… |
| mean_rub_operation_kind_6 | float32 | 897372 | 93.11 | 30198 | 100.0, 500.0002, 1000.0004, 1.01, 200.0001, 300.0001, 150.0, 400.0002, 2000.000… |
| mean_rub_country_5 | float32 | 896175 | 92.98 | 51607 | 149.0, 159.0, 199.0001, 75.0, 139.0, 99.0, 169.0, 299.0001, 200.0001, 150.0 |
| mean_rub_currency_11 | float32 | 893541 | 92.71 | 65431 | 1834.0209, 2328.011, 1845.6008, 2667.6611, 1319.5405, 1851.2208, 1187.2805, 126… |
| mean_rub_mcc_category_23 | float32 | 880163 | 91.32 | 35706 | 500.0002, 1000.0004, 100.0, 200.0001, 300.0001, 150.0, 50.0, 1500.0006, 2000.00… |
| mean_rub_card_type_3 | float32 | 873919 | 90.67 | 85730 | 50000.0312, 1200.0005, 10000.0059, 5000.0024, 1000.0004, 15000.0088, 3000.0015,… |
| mean_rub_country_9 | float32 | 873707 | 90.65 | 59884 | 59.0, 169.0, 19.0, 75.0, 149.0, 229.0001, 15.0, 379.0001, 299.0001, 150.0 |
| mean_rub_country_4 | float32 | 862454 | 89.48 | 77723 | 100.0, 99.0, 50.0, 590.0002, 1000.0004, 549.0002, 200.0001, 500.0002, 49.0, 150… |
| mean_rub_mcc_category_25 | float32 | 861480 | 89.38 | 52264 | 99.0, 85.0, 2320.001, 160.0, 140.0, 5188.6826, 5929.9229, 10377.3652, 4076.822,… |
| mean_rub_operation_type_14 | float32 | 861139 | 89.35 | 23256 | 5000.0024, 10000.0059, 2000.0009, 3000.0015, 1000.0004, 15000.0088, 4000.002, 2… |

(451 more rows not shown)

</details>

### Target distribution

| default | count | pct |
|---|---|---|
| No | 937234 | 97.24 |
| Yes | 26577 | 2.76 |

### Numeric features

<details>
<summary>Show the table (497 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| issue_month | 963811 | 13.8979 | 6.44445 | 0 | 23 |
| n_transactions | 963811 | 280.605 | 309.929 | 6 | 9580 |
| share_no_amount | 963811 | 0.00506559 | 0.0197845 | 0 | 1 |
| rub_sum | 963811 | 1.17172e+06 | 2.97686e+06 | 0 | 4.22199e+08 |
| rub_mean | 963808 | 5538.63 | 9758.51 | 37.975 | 857144 |
| rub_median | 963808 | 2109.84 | 6814.6 | 0.4 | 995001 |
| rub_std | 963808 | 11167.3 | 17069.9 | 0 | 3.27961e+06 |
| rub_min | 963808 | 158.429 | 1380.55 | 0.01 | 500000 |
| rub_max | 963808 | 90019.6 | 183849 | 70 | 5.48932e+07 |
| hour_diff_mean | 963811 | 99.9743 | 152.536 | 0 | 1713.2 |
| hour_diff_median | 963811 | 61.42 | 148.009 | 0 | 2189 |
| hour_diff_std | 963811 | 131.141 | 161.392 | 0 | 3612.48 |
| hour_diff_max | 963811 | 703.319 | 653.93 | 0 | 8453 |
| days_before_min | 963811 | 10.2249 | 27.5434 | 1 | 357 |
| days_before_max | 963811 | 322.04 | 70.4774 | 1 | 359 |
| days_before_mean | 963811 | 158.401 | 47.6649 | 1 | 358 |
| days_before_median | 963811 | 155.405 | 57.867 | 1 | 359 |
| hour_mean | 963811 | 13.8663 | 2.05523 | 1 | 22.5 |
| hour_std | 963811 | 4.14072 | 1.01699 | 0 | 11.8603 |
| share_night | 963811 | 0.0363845 | 0.0538646 | 0 | 1 |
| rub_q05 | 963808 | 309.395 | 1739.52 | 0.024 | 503000 |
| rub_q25 | 963808 | 907.202 | 3590.41 | 0.4 | 752501 |
| rub_q75 | 963808 | 5334.73 | 13517.9 | 1 | 1.12369e+06 |
| rub_q95 | 963808 | 21650.9 | 36376.2 | 20 | 1.90901e+06 |
| hour_diff_q25 | 963811 | 25.3951 | 103.265 | 0 | 1531 |
| hour_diff_q75 | 963811 | 126.362 | 205.489 | 0 | 3802 |
| share_hour_diff_0 | 963811 | 0.20959 | 0.0939884 | 0 | 1 |
| share_hour_diff_1_2 | 963811 | 0.118408 | 0.0733671 | 0 | 0.8 |
| share_hour_diff_3_10 | 963811 | 0.127828 | 0.0818505 | 0 | 0.8 |
| share_hour_diff_11_100 | 963811 | 0.351448 | 0.133933 | 0 | 1 |
| share_hour_diff_over_100 | 963811 | 0.192727 | 0.231777 | 0 | 1 |
| share_operation_kind_1 | 963811 | 0.660033 | 0.268514 | 0 | 1 |
| share_operation_kind_2 | 963811 | 0.135952 | 0.16893 | 0 | 1 |
| share_operation_kind_3 | 963811 | 0.0710948 | 0.12891 | 0 | 1 |
| share_operation_kind_4 | 963811 | 0.124066 | 0.214843 | 0 | 1 |
| share_operation_kind_5 | 963811 | 0.00393539 | 0.0127172 | 0 | 0.947368 |
| share_operation_kind_6 | 963811 | 0.00424556 | 0.0259192 | 0 | 1 |
| amount_share_operation_kind_1 | 963808 | 0.278047 | 0.197827 | 0 | 1 |
| amount_share_operation_kind_2 | 963808 | 0.351602 | 0.282262 | 0 | 1 |
| amount_share_operation_kind_3 | 963808 | 0.118677 | 0.17576 | 0 | 1 |
| amount_share_operation_kind_4 | 963808 | 0.24521 | 0.254655 | 0 | 1 |
| amount_share_operation_kind_5 | 963808 | 0.00356551 | 0.0184058 | 0 | 1 |
| amount_share_operation_kind_6 | 963808 | 0.00124767 | 0.015075 | 0 | 0.933356 |
| mean_rub_operation_kind_1 | 906156 | 1889.99 | 6937.21 | 0.29 | 3.15e+06 |
| mean_rub_operation_kind_2 | 842764 | 18387.4 | 30079.6 | 50 | 1.35791e+06 |
| mean_rub_operation_kind_3 | 684400 | 8432.37 | 11792 | 0.2 | 550000 |
| mean_rub_operation_kind_4 | 757875 | 20364.4 | 35750.2 | 50 | 1.18295e+06 |
| mean_rub_operation_kind_5 | 345165 | 3860.35 | 12322.9 | 0.01 | 1.84554e+06 |
| mean_rub_operation_kind_6 | 66439 | 3238.67 | 15389.7 | 0.01 | 1.24594e+06 |
| share_operation_type_1 | 963811 | 0.350547 | 0.345203 | 0 | 1 |
| share_operation_type_2 | 963811 | 0.295668 | 0.33096 | 0 | 1 |
| share_operation_type_3 | 963811 | 0.103567 | 0.148715 | 0 | 1 |
| share_operation_type_4 | 963811 | 0.113784 | 0.201124 | 0 | 1 |
| share_operation_type_5 | 963811 | 0.0224341 | 0.0499719 | 0 | 1 |
| share_operation_type_6 | 963811 | 0.0233619 | 0.0752004 | 0 | 1 |
| share_operation_type_7 | 963811 | 0.0170426 | 0.0590073 | 0 | 1 |
| share_operation_type_8 | 963811 | 0.0147375 | 0.0557542 | 0 | 1 |
| share_operation_type_9 | 963811 | 0.00648793 | 0.0250735 | 0 | 1 |
| share_operation_type_10 | 963811 | 0.0122536 | 0.0604285 | 0 | 1 |
| share_operation_type_11 | 963811 | 0.0108051 | 0.0483756 | 0 | 1 |

(437 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (67 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| default | 1 | No | 937234 | 97.24 |
| default | 2 | Yes | 26577 | 2.76 |
| last_card_type | 1 | 2 | 89315 | 9.27 |
| last_card_type | 2 | 5 | 76000 | 7.89 |
| last_card_type | 3 | 1 | 74827 | 7.76 |
| last_card_type | 4 | 3 | 54655 | 5.67 |
| last_card_type | 5 | 6 | 39277 | 4.08 |
| last_city | 1 | 1 | 260929 | 27.07 |
| last_city | 2 | 2 | 142819 | 14.82 |
| last_city | 3 | 3 | 51125 | 5.3 |
| last_city | 4 | 4 | 27434 | 2.85 |
| last_city | 5 | 5 | 22335 | 2.32 |
| last_country | 1 | 1 | 928047 | 96.29 |
| last_country | 2 | 2 | 6805 | 0.71 |
| last_country | 3 | 3 | 6432 | 0.67 |
| last_country | 4 | 24 | 4071 | 0.42 |
| last_country | 5 | 4 | 3447 | 0.36 |
| last_mcc | 1 | 2 | 297297 | 30.85 |
| last_mcc | 2 | 1 | 200559 | 20.81 |
| last_mcc | 3 | 9 | 50830 | 5.27 |
| last_mcc | 4 | 4 | 50447 | 5.23 |
| last_mcc | 5 | 3 | 37966 | 3.94 |
| last_mcc_category | 1 | 2 | 350457 | 36.36 |
| last_mcc_category | 2 | 1 | 230786 | 23.95 |
| last_mcc_category | 3 | 3 | 78772 | 8.17 |
| last_mcc_category | 4 | 4 | 56547 | 5.87 |
| last_mcc_category | 5 | 8 | 47029 | 4.88 |
| last_operation_type | 1 | 1 | 310217 | 32.19 |
| last_operation_type | 2 | 2 | 242878 | 25.2 |
| last_operation_type | 3 | 4 | 135375 | 14.05 |
| last_operation_type | 4 | 3 | 115896 | 12.02 |
| last_operation_type | 5 | 6 | 30844 | 3.2 |
| mode_card_type | 1 | 5 | 87001 | 9.03 |
| mode_card_type | 2 | 1 | 78779 | 8.17 |
| mode_card_type | 3 | 2 | 74965 | 7.78 |
| mode_card_type | 4 | 6 | 41276 | 4.28 |
| mode_card_type | 5 | 3 | 40457 | 4.2 |
| mode_city | 1 | 1 | 241708 | 25.08 |
| mode_city | 2 | 2 | 105863 | 10.98 |
| mode_city | 3 | 3 | 69271 | 7.19 |
| mode_city | 4 | 4 | 33438 | 3.47 |
| mode_city | 5 | 5 | 27391 | 2.84 |
| mode_country | 1 | 1 | 958530 | 99.45 |
| mode_country | 2 | 3 | 1047 | 0.11 |
| mode_country | 3 | 24 | 993 | 0.1 |
| mode_country | 4 | 5 | 448 | 0.05 |
| mode_country | 5 | 6 | 440 | 0.05 |
| mode_mcc | 1 | 1 | 417280 | 43.29 |
| mode_mcc | 2 | 2 | 322555 | 33.47 |
| mode_mcc | 3 | 4 | 38647 | 4.01 |
| mode_mcc | 4 | 3 | 35422 | 3.68 |
| mode_mcc | 5 | 9 | 34380 | 3.57 |
| mode_mcc_category | 1 | 1 | 412165 | 42.76 |
| mode_mcc_category | 2 | 2 | 365531 | 37.93 |
| mode_mcc_category | 3 | 4 | 62369 | 6.47 |
| mode_mcc_category | 4 | 3 | 59933 | 6.22 |
| mode_mcc_category | 5 | 8 | 18585 | 1.93 |
| mode_operation_type | 1 | 1 | 437124 | 45.35 |
| mode_operation_type | 2 | 2 | 356745 | 37.01 |
| mode_operation_type | 3 | 4 | 78306 | 8.12 |

(7 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-c950-7f90-938a-b436f5718240 |
| checksum | v2:5b54eb7102e2255ab66c2947e99e204f655c2a60bfbfe235aca930a4b1b65e8d |
| built_at | 2026-12-14T03:00:50+00:00 |
| path | alfa_battle_2_0_task_2/01a2727d-c950-7f90-938a-b436f5718240 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
