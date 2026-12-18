---
report_format: data-foundry-report-v2
unique_name: ieee_fraud_detection
container_format: 2
checksum: v2:b839d0903f81c2febde5f89975442729509de57afd7c6019d47460469525b6f6
build:
  uuid: 01a27280-eced-79dd-bc61-bad4430eed07
  checksum: v2:b839d0903f81c2febde5f89975442729509de57afd7c6019d47460469525b6f6
  built_at: '2026-12-14T03:03:20+00:00'
  path: ieee_fraud_detection/01a27280-eced-79dd-bc61-bad4430eed07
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
  n_rows: 590540
  n_features: 434
  dtypes:
    category: 51
    datetime64[ns]: 1
    float64: 383
  n_test_dataset_rows: null
task:
  target: isFraud
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: isFraud
  time_on: Transaction_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 21
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: months
  reason: 'Each test window is three weeks (Andrej, 2026-11-19). No source fixes the
    length: Vesta decides on each payment as it arrives and states no refit cadence,
    the competition scores one model on six months (July to December 2018), and the
    month the first-place team validated on ("GroupKFold training validation data
    splitting, with ordered months as non-overlapping groups", https://developer.nvidia.com/blog/leveraging-machine-learning-to-detect-fraud-tips-to-developing-a-winning-kaggle-solution)
    is a validation scheme. The gap is one month, for the chargeback delay (Andrej,
    2026-11-09): a fraud label waits for the cardholder''s chargeback, which Visa
    accepts up to 120 days after a card-absent payment, and the release holds the
    final labels, so a refit at a window''s start must not train on the newest payments,
    whose frauds were not yet reported. Its length is the competition''s own (its
    labelled payments end on 31 May 2018 and its test payments start on 1 July 2018),
    shorter than the longest delay. The payments run from 1 December 2017 to 31 May
    2018 (dated from the assumed start day of 30 November 2017); half of them lie
    before 22 February 2018, so with the gap only windows from about 22 March on train
    on half the payments, about ten weeks, which hold three windows of three weeks
    but only two of a month (one-month windows put March on 38.9%). The test windows
    are back to back, newest first: 11-31 May, 20 April-10 May and 30 March-19 April
    2018, with 58,731, 59,803 and 61,405 payments (fraud 3.8%, 3.1% and 3.5%).'
  n_train:
    min: 312574
    max: 447995
  n_test:
    min: 58731
    max: 61405
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# ieee_fraud_detection

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `isFraud`, scored with `roc_auc` on temporal splits by `Transaction_date`. 590,540 rows and 434 features. Source: Kaggle (2019).

Built as `01a27280-eced-79dd-bc61-bad4430eed07` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Is an online card payment fraudulent?

**Use case.** When an online payment arrives, a payment processor (Vesta, the source of the data) decides whether to accept it or decline it as fraud; once a card is charged back, the client's later payments count as fraud.

**One row.** One e-commerce card payment processed by Vesta, December 2017 to May 2018, with dates from an assumed start day (590,540 payments).

**Predicted.** Whether the payment is fraud (3.5%): a payment on a card reported as charged back, or a later payment linked to it by account, email or billing address.

**Known at prediction time.** The amount and product, card and address details, email domains, device and browser data, counts and time gaps from the processor's records (mostly anonymized), and a client key rebuilt by the competition's winners.

**What the test data stands for.** Three back-to-back test windows of three weeks, 30 March to 31 May 2018, each trained on all payments up to one month before it, a gap for the chargeback delay as long as the competition's own; every window trains on 53% to 76% of the payments.

**Our changes to the source.** We split into three-week windows with a one-month gap for the chargeback delay and add the client key of the first-place solution, which links the payments of one client.

> **Use case fit: direct (the rows, features and split mirror the use case).** The features describe the payment and its history, and later months stand for the payments to come. The calendar rests on an assumed start day, and the anonymized features cannot be checked one by one.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |
| [`uids_v1_no_multiuid_cleaning.csv`](uids_v1_no_multiuid_cleaning.csv) | Read by `dataset.py`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/ieee_fraud_detection.md`](../../../../curation/records/ieee_fraud_detection.md)
- The original source: <https://www.kaggle.com/competitions/ieee-fraud-detection/overview>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/ieee_fraud_detection/`. To get them:

```text
kaggle competitions download -c ieee-fraud-detection -p local-data-warehouse/ieee_fraud_detection \
&& unzip local-data-warehouse/ieee_fraud_detection/ieee-fraud-detection.zip -d local-data-warehouse/ieee_fraud_detection/ \
&& rm local-data-warehouse/ieee_fraud_detection/ieee-fraud-detection.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/ieee_fraud_detection   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/ieee_fraud_detection   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/competitions/ieee-fraud-detection/overview |
| year | 2019 |
| domain | finance |
| license | non-commercial purposes only, including academic research |
| data_tags | Non-IID, Temporal, Anonymized |
| reference | ieee-fraud-detection |
| rows x columns | 590,540 x 435 |
| task.target | isFraud |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | isFraud |
| task.time_on | Transaction_date |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | Area under the ROC curve |
| reference | https://www.kaggle.com/competitions/ieee-fraud-detection/overview/evaluation |
| definition | Area under the ROC curve between predicted probability and isFraud, per transaction. |

<details>
<summary>Feature types: 51 categorical, 0 string, 0 datetime</summary>

- categorical (51): `ProductCD`, `addr1`, `addr2`, `P_emaildomain`, `R_emaildomain`, `DeviceType`, `DeviceInfo`, `card1`, `card2`, `card3`, `card4`, `card5`, `card6`, `M1`, `M2`, `M3`, `M4`, `M5`, `M6`, `M7`, `M8`, `M9`, `id_12`, `id_13`, `id_14`, `id_15`, `id_16`, `id_17`, `id_18`, `id_19`, `id_20`, `id_21`, `id_22`, `id_23`, `id_24`, `id_25`, `id_26`, `id_27`, `id_28`, `id_29`, `id_30`, `id_31`, `id_32`, `id_33`, `id_34`, `id_35`, `id_36`, `id_37`, `id_38`, `uid`, `isFraud`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{ieee-fraud-detection,
    author = {Addison Howard and Bernadette Bouchon-Meunier and IEEE CIS and inversion and John Lei and Lynn@Vesta and Marcus2010 and Prof. Hussein Abbass},
    title = {IEEE-CIS Fraud Detection},
    year = {2019},
    howpublished = {\url{https://kaggle.com/competitions/ieee-fraud-detection}},
    note = {Kaggle}
}
```

</details>

## Sample rows

The first 5 of 590,540 rows of the final frame (the oldest rows: the frame is sorted by `Transaction_date`); 12 of 435 columns, the target first. Cells are cut at 40 characters.

| isFraud | TransactionAmt | ProductCD | card1 | card2 | card3 | card4 | card5 | card6 | addr1 | addr2 | dist1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 68.5 | W | 13926 | nan | 150 | discover | 142 | credit | 315 | 87 | 19 |
| No | 29 | W | 2755 | 404 | 150 | mastercard | 102 | credit | 325 | 87 | nan |
| No | 59 | W | 4663 | 490 | 150 | visa | 166 | debit | 330 | 87 | 287 |
| No | 50 | W | 18132 | 567 | 150 | mastercard | 117 | debit | 476 | 87 | nan |
| No | 50 | H | 4497 | 514 | 150 | mastercard | 102 | credit | 420 | 87 | nan |

## Curation notes

- We use insights of the first place solution on Kaggle for conceptualizing the task: https://www.kaggle.com/competitions/ieee-fraud-detection/discussion/111284
- The data is given as transactions, but the task is to predict fraudulent clients. Once a transaction is detected as fraud, the entire account is considered fraudulent.
- The competition host commented on the labeling logic: "The logic of our labeling is define reported chargeback on the card as fraud transaction (isFraud=1) and transactions posterior to it with either user account, email address or billing address directly linked to these attributes as fraud too" (https://www.kaggle.com/c/ieee-fraud-detection/discussion/101203#589276)
- We load train_transaction.csv and train_identity.csv and merge them on TransactionID.
- We drop `TransactionID` after the merges: it is a row number, unique, consecutive and in the order of
  TransactionDT (rank correlation 1.0 over 590,540 rows), so it holds only the time, which `day` gives; a code
  shipped as a number with no meaning of its own (CLEAN-3; the curator's marks of 2026-10-31, point 4).
- We derive Transaction_date from TransactionDT using the competition reference start date 2017-11-30.
- The Kaggle competition also provides test_transaction.csv and test_identity.csv, but they are unlabeled and are therefore excluded from df for curation checks.
- We normalize the D-columns, since they correspond to days since a certain event, we can normalize them by the transaction date to get the actual day of the event. This is also what the first place solution on Kaggle did.
- We add a uid feature used by the first place solution on Kaggle to identify unique users. Note that this feature is not perfect and just an approximation by the Kaggle users. Moreover, due to missing values, for ~15% of the samples no uid could be reconstructed.
- Test windows of three weeks (Andrej, 2026-11-19): neither Vesta nor the competition states a refit cadence, and the month of the first-place solution's validation ("GroupKFold training validation data splitting, with ordered months as non-overlapping groups") is a validation scheme; with the one-month gap only about ten weeks of windows train on half the payments, room for three windows of three weeks but not of a month (splits comment).
- Gap (2026-11-09, Andrej): one month, for the label's delay. A payment counts as fraud once its card is
  charged back, which Visa allows up to 120 days after the processing date for card-absent fraud
  (https://chargebacks911.com/chargeback-reason-codes/visa/10-4-card-absent-environment/), and the host then
  also marks the client's later linked payments. The release holds the final labels (fraud 3.1% to 4.0% a week
  in May 2018, as in earlier months), so only a gap keeps out the labels a refit could not have known. Its
  length is the competition's own: its labelled payments end on 31 May 2018 and its unlabelled test payments
  start on 1 July 2018. The release has no report dates, so the delay cannot be measured; the host's 30 days
  are the best supported length.
- Anomaly: Missing values.
- Anomaly: Several features might allow to approximate to the uid and can lead to overfitting.
- Anomaly: Grouped data with members of a group often sharing the same label, depending on whether fraud occurred previously or not.
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 1 unordered codes carry their words:
  `id_14`.
- The target (2026-11-01, CLEAN-25): `isFraud` ships its classes as words (1 is the event). Binary: "Yes" is the
  event, the class that sorts second, so it is the metrics' positive class.

## Splits

Expanding-window temporal splits: 3 test window(s) of 21 days, starting at 2018-05-11, 2018-04-20, 2018-03-30, newest first; train is all earlier data up to a gap of 1 months. The test windows by `Transaction_date`, as listed: 2018-05-11 to 2018-05-31 (58,731 test, 447,995 train rows); 2018-04-20 to 2018-05-10 (59,803 test, 380,100 train rows); 2018-03-30 to 2018-04-19 (61,405 test, 312,574 train rows).

Each test window is three weeks (Andrej, 2026-11-19). No source fixes the length: Vesta decides on each payment as it arrives and states no refit cadence, the competition scores one model on six months (July to December 2018), and the month the first-place team validated on ("GroupKFold training validation data splitting, with ordered months as non-overlapping groups", https://developer.nvidia.com/blog/leveraging-machine-learning-to-detect-fraud-tips-to-developing-a-winning-kaggle-solution) is a validation scheme. The gap is one month, for the chargeback delay (Andrej, 2026-11-09): a fraud label waits for the cardholder's chargeback, which Visa accepts up to 120 days after a card-absent payment, and the release holds the final labels, so a refit at a window's start must not train on the newest payments, whose frauds were not yet reported. Its length is the competition's own (its labelled payments end on 31 May 2018 and its test payments start on 1 July 2018), shorter than the longest delay. The payments run from 1 December 2017 to 31 May 2018 (dated from the assumed start day of 30 November 2017); half of them lie before 22 February 2018, so with the gap only windows from about 22 March on train on half the payments, about ten weeks, which hold three windows of three weeks but only two of a month (one-month windows put March on 38.9%). The test windows are back to back, newest first: 11-31 May, 20 April-10 May and 30 March-19 April 2018, with 58,731, 59,803 and 61,405 payments (fraud 3.8%, 3.1% and 3.5%).

3 repeat(s) x 1 fold(s) with seed 4267; train 312,574 to 447,995 rows, test 58,731 to 61,405 rows. Prediction horizon: 21 days. Gap between train and test: 1 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 447995 | 58731 | 2017-12-01 00:00:00 | 2018-04-10 23:59:55 | 2018-05-11 00:00:14 | 2018-05-31 23:58:51 |
| 1 | 0 | 380100 | 59803 | 2017-12-01 00:00:00 | 2018-03-19 23:59:43 | 2018-04-20 00:00:34 | 2018-05-10 23:59:59 |
| 2 | 0 | 312574 | 61405 | 2017-12-01 00:00:00 | 2018-02-27 23:59:59 | 2018-03-30 00:00:12 | 2018-04-19 23:59:52 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows ieee_fraud_detection`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | May 2018 | 58731 | 0.759 | Yes 3.8% (about 2,217) | Yes 3.6% (about 15,949) | 8.283 | day (8.28), D10 (1.25), id_31 (1.09) | 161: C3, V1, V2, ... | 0.5896 |
| 1 | Apr 2018 - May 2018 | 59803 | 0.644 | Yes 3.2% (about 1,929) | Yes 3.3% (about 12,391) | 8.283 | day (8.28), D10 (1.30), id_13 (1.19) | 175: C3, V1, V2, ... | 0.58 |
| 2 | Mar 2018 - Apr 2018 | 61405 | 0.529 | Yes 3.6% (about 2,226) | Yes 3.3% (about 10,424) | 8.283 | day (8.28), id_13 (1.34), D10 (1.33) | 176: C3, V1, V2, ... | 0.5867 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 256,884,900 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 256,884,900 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_feature_rare_rate_shift`: 75 feature(s) mostly one value whose other values become much rarer or more common in a test window: `addr2` (r0f0 0.91% of the train rows other than 87.0, 0.33% of the test rows); `C3` (r0f0 0.40% of the train rows other than 0.0, 0.68% of the test rows); `V2` (r0f0 3.41% of the train rows other than 1.0, 5.46% of the test rows); `V8` (r0f0 2.21% of the train rows other than 1.0, 3.65% of the test rows); `V9` (r0f0 3.39% of the train rows other than 1.0, 5.21% of the test rows); and 70 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (435 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| id_24 | category | 585793 | 99.2 | 12 | 11.0, 15.0, 16.0, 18.0, 21.0, 24.0, 17.0, 26.0, 25.0, 19.0 |
| id_21 | category | 585381 | 99.13 | 490 | 252.0, 228.0, 255.0, 596.0, 576.0, 849.0, 277.0, 755.0, 848.0, 668.0 |
| id_25 | category | 585408 | 99.13 | 341 | 321.0, 205.0, 426.0, 501.0, 371.0, 524.0, 442.0, 509.0, 123.0, 126.0 |
| id_26 | category | 585377 | 99.13 | 95 | 161.0, 184.0, 142.0, 102.0, 100.0, 119.0, 169.0, 147.0, 215.0, 121.0 |
| id_22 | category | 585371 | 99.12 | 25 | 14.0, 41.0, 33.0, 21.0, 17.0, 39.0, 36.0, 22.0, 12.0, 31.0 |
| id_23 | category | 585371 | 99.12 | 3 | IP_PROXY:TRANSPARENT, IP_PROXY:ANONYMOUS, IP_PROXY:HIDDEN |
| id_27 | category | 585371 | 99.12 | 2 | Found, NotFound |
| id_18 | category | 545427 | 92.36 | 18 | 15.0, 13.0, 12.0, 18.0, 20.0, 17.0, 26.0, 21.0, 24.0, 11.0 |
| id_33 | category | 517251 | 87.59 | 260 | 1920x1080, 1366x768, 1334x750, 2208x1242, 1440x900, 1600x900, 2048x1536, 1280x8… |
| id_30 | category | 512975 | 86.87 | 75 | Windows 10, Windows 7, iOS 11.2.1, iOS 11.1.2, Android 7.0, Mac OS X 10_12_6, M… |
| id_32 | category | 512954 | 86.86 | 4 | 24.0, 32.0, 16.0, 0.0 |
| id_34 | category | 512735 | 86.82 | 4 | match_status:2, match_status:1, match_status:0, match_status:-1 |
| id_14 | category | 510496 | 86.45 | 25 | UTC-05:00, UTC-06:00, UTC-08:00, UTC-07:00, UTC-10:00, UTC+01:00, UTC+00:00, UT… |
| DeviceInfo | category | 471874 | 79.91 | 1786 | Windows, iOS Device, MacOS, Trident/7.0, rv:11.0, rv:57.0, SM-J700M Build/MMB29… |
| id_13 | category | 463220 | 78.44 | 54 | 52.0, 49.0, 64.0, 33.0, 27.0, 20.0, 14.0, 63.0, 19.0, 25.0 |
| id_16 | category | 461200 | 78.1 | 2 | Found, NotFound |
| R_emaildomain | category | 453249 | 76.75 | 60 | gmail.com, hotmail.com, anonymous.com, yahoo.com, aol.com, outlook.com, comcast… |
| id_20 | category | 451279 | 76.42 | 394 | 507.0, 222.0, 325.0, 533.0, 214.0, 549.0, 600.0, 563.0, 333.0, 595.0 |
| id_19 | category | 451222 | 76.41 | 522 | 266.0, 410.0, 427.0, 529.0, 312.0, 100.0, 542.0, 215.0, 153.0, 417.0 |
| id_17 | category | 451171 | 76.4 | 104 | 166.0, 225.0, 102.0, 159.0, 100.0, 121.0, 148.0, 150.0, 191.0, 142.0 |
| id_31 | category | 450258 | 76.25 | 130 | chrome 63.0, mobile safari 11.0, mobile safari generic, ie 11.0 for desktop, sa… |
| DeviceType | category | 449730 | 76.16 | 2 | desktop, mobile |
| id_15 | category | 449555 | 76.13 | 3 | Found, New, Unknown |
| id_28 | category | 449562 | 76.13 | 2 | Found, New |
| id_29 | category | 449562 | 76.13 | 2 | Found, NotFound |
| id_35 | category | 449555 | 76.13 | 2 | T, F |
| id_36 | category | 449555 | 76.13 | 2 | F, T |
| id_37 | category | 449555 | 76.13 | 2 | T, F |
| id_38 | category | 449555 | 76.13 | 2 | F, T |
| id_12 | category | 446307 | 75.58 | 2 | NotFound, Found |
| M5 | category | 350482 | 59.35 | 2 | F, T |
| M7 | category | 346265 | 58.64 | 2 | F, T |
| M8 | category | 346252 | 58.63 | 2 | F, T |
| M9 | category | 346252 | 58.63 | 2 | T, F |
| M4 | category | 281444 | 47.66 | 3 | M0, M2, M1 |
| M1 | category | 271100 | 45.91 | 2 | T, F |
| M2 | category | 271100 | 45.91 | 2 | T, F |
| M3 | category | 271100 | 45.91 | 2 | T, F |
| M6 | category | 169360 | 28.68 | 2 | F, T |
| P_emaildomain | category | 94456 | 15.99 | 59 | gmail.com, yahoo.com, hotmail.com, anonymous.com, aol.com, comcast.net, icloud.… |
| uid | category | 92436 | 15.65 | 306173 | 3428022.0, 2987225.0, 2997296.0, 3006103.0, 3144059.0, 2987765.0, 2989224.0, 31… |
| addr1 | category | 65706 | 11.13 | 332 | 299.0, 325.0, 204.0, 264.0, 330.0, 315.0, 441.0, 272.0, 123.0, 126.0 |
| addr2 | category | 65706 | 11.13 | 74 | 87.0, 60.0, 96.0, 32.0, 65.0, 16.0, 31.0, 19.0, 26.0, 27.0 |
| card2 | category | 8933 | 1.51 | 500 | 321.0, 111.0, 555.0, 490.0, 583.0, 170.0, 194.0, 545.0, 360.0, 514.0 |
| card5 | category | 4259 | 0.72 | 119 | 226.0, 224.0, 166.0, 102.0, 117.0, 138.0, 195.0, 137.0, 126.0, 219.0 |
| card3 | category | 1565 | 0.27 | 114 | 150.0, 185.0, 106.0, 144.0, 146.0, 117.0, 143.0, 119.0, 102.0, 147.0 |
| card4 | category | 1577 | 0.27 | 4 | visa, mastercard, american express, discover |
| card6 | category | 1571 | 0.27 | 4 | debit, credit, debit or credit, charge card |
| isFraud | category | 0 | 0 | 2 | No, Yes |
| ProductCD | category | 0 | 0 | 5 | W, C, R, H, S |
| card1 | category | 0 | 0 | 13553 | 7919, 9500, 15885, 17188, 15066, 12695, 12544, 6019, 2803, 7585 |
| Transaction_date | datetime64\[ns\] | 0 | 0 | 573349 | 2018-03-19 15:53:37, 2018-01-19 21:24:26, 2018-04-12 23:49:11, 2018-02-21 18:09… |
| id_07 | float64 | 585385 | 99.13 | 84 | 0.0, 16.0, 14.0, 12.0, 15.0, 17.0, 4.0, 13.0, 5.0, 10.0 |
| id_08 | float64 | 585385 | 99.13 | 94 | -100.0, 0.0, -34.0, -33.0, -32.0, -35.0, -25.0, -31.0, -30.0, -24.0 |
| dist2 | float64 | 552913 | 93.63 | 1751 | 7.0, 0.0, 1.0, 9.0, 4.0, 2.0, 3.0, 68.0, 6.0, 13.0 |
| D7 | float64 | 551623 | 93.41 | 38869 | -62.0756, -169.0062, -22.7203, -53.7887, -22.7571, -22.9456, -13.8738, -117.220… |
| D13 | float64 | 528588 | 89.51 | 61772 | -9.9515, -169.0062, -19.1569, -145.642, -29.0092, -55.179, -166.706, -78.9215, … |
| D14 | float64 | 528353 | 89.47 | 62047 | -21.8569, 84.3218, -52.641, -67.2717, -9.0177, -170.6809, -6.1058, -22.6582, -1… |
| D12 | float64 | 525823 | 89.04 | 64551 | -159.8919, -62.0756, -154.0968, -23.0734, -21.7893, -22.8682, -85.6475, -74.981… |
| id_03 | float64 | 524216 | 88.77 | 24 | 0.0, 1.0, 3.0, 2.0, 5.0, 4.0, 6.0, -5.0, -6.0, -7.0 |

(375 more rows not shown)

</details>

### Target distribution

| isFraud | count | pct |
|---|---|---|
| No | 569877 | 96.5 |
| Yes | 20663 | 3.5 |

### Numeric features

<details>
<summary>Show the table (383 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| TransactionAmt | 590540 | 135.027 | 239.163 | 0.251 | 31937.4 |
| dist1 | 238269 | 118.502 | 371.872 | 0 | 10286 |
| dist2 | 37627 | 231.855 | 529.053 | 0 | 11623 |
| C1 | 590540 | 14.0925 | 133.569 | 0 | 4685 |
| C2 | 590540 | 15.2697 | 154.669 | 0 | 5691 |
| C3 | 590540 | 0.00564399 | 0.150536 | 0 | 26 |
| C4 | 590540 | 4.09219 | 68.8485 | 0 | 2253 |
| C5 | 590540 | 5.57153 | 25.787 | 0 | 349 |
| C6 | 590540 | 9.07108 | 71.5085 | 0 | 2253 |
| C7 | 590540 | 2.84848 | 61.7273 | 0 | 2255 |
| C8 | 590540 | 5.14457 | 95.3786 | 0 | 3331 |
| C9 | 590540 | 4.48024 | 16.6749 | 0 | 210 |
| C10 | 590540 | 5.24034 | 95.5814 | 0 | 3257 |
| C11 | 590540 | 10.2415 | 94.3363 | 0 | 3188 |
| C12 | 590540 | 4.07623 | 86.6662 | 0 | 3188 |
| C13 | 590540 | 32.5399 | 129.365 | 0 | 2918 |
| C14 | 590540 | 8.29521 | 49.5443 | 0 | 1429 |
| D1 | 589271 | 94.3476 | 157.66 | 0 | 640 |
| D2 | 309743 | 169.563 | 177.316 | 0 | 640 |
| D3 | 327662 | 28.3433 | 62.3847 | 0 | 819 |
| D4 | 421618 | 50.1628 | 194.923 | -215.672 | 698.509 |
| D5 | 280699 | 42.336 | 89.0001 | 0 | 819 |
| D6 | 73187 | -14.2907 | 149.142 | -215.672 | 696.884 |
| D7 | 38917 | -46.9587 | 117.04 | -182.995 | 696.884 |
| D8 | 74926 | 72.8675 | 242.181 | -182.042 | 1692.97 |
| D9 | 74926 | 0.561057 | 0.31688 | 0 | 0.958333 |
| D10 | 514518 | 34.6156 | 186.964 | -182.999 | 698.509 |
| D11 | 311253 | 45.1383 | 187.788 | -182.999 | 491.04 |
| D12 | 64717 | -29.6397 | 132.335 | -215.672 | 485.262 |
| D13 | 61952 | -69.2449 | 85.1012 | -182.998 | 698.052 |
| D14 | 62187 | -26.271 | 141.613 | -194.876 | 698.03 |
| D15 | 501427 | 74.4294 | 205.586 | -215.672 | 698.509 |
| V1 | 311253 | 0.999945 | 0.00739021 | 0 | 1 |
| V2 | 311253 | 1.0452 | 0.240133 | 0 | 8 |
| V3 | 311253 | 1.07807 | 0.32089 | 0 | 9 |
| V4 | 311253 | 0.846456 | 0.440053 | 0 | 6 |
| V5 | 311253 | 0.876991 | 0.475902 | 0 | 6 |
| V6 | 311253 | 1.04569 | 0.239385 | 0 | 9 |
| V7 | 311253 | 1.07287 | 0.304779 | 0 | 9 |
| V8 | 311253 | 1.0277 | 0.186069 | 0 | 8 |
| V9 | 311253 | 1.04153 | 0.226339 | 0 | 8 |
| V10 | 311253 | 0.463915 | 0.521522 | 0 | 4 |
| V11 | 311253 | 0.478987 | 0.552431 | 0 | 5 |
| V12 | 514467 | 0.559711 | 0.510533 | 0 | 3 |
| V13 | 514467 | 0.599166 | 0.532185 | 0 | 6 |
| V14 | 514467 | 0.9995 | 0.022345 | 0 | 1 |
| V15 | 514467 | 0.122342 | 0.332422 | 0 | 7 |
| V16 | 514467 | 0.12346 | 0.342841 | 0 | 15 |
| V17 | 514467 | 0.13404 | 0.364456 | 0 | 15 |
| V18 | 514467 | 0.135363 | 0.371763 | 0 | 15 |
| V19 | 514467 | 0.816371 | 0.425512 | 0 | 7 |
| V20 | 514467 | 0.847843 | 0.459451 | 0 | 15 |
| V21 | 514467 | 0.129684 | 0.33906 | 0 | 5 |
| V22 | 514467 | 0.132292 | 0.359415 | 0 | 8 |
| V23 | 514467 | 1.03479 | 0.247681 | 0 | 13 |
| V24 | 514467 | 1.0581 | 0.305485 | 0 | 13 |
| V25 | 514467 | 0.97766 | 0.185245 | 0 | 7 |
| V26 | 514467 | 0.98804 | 0.209302 | 0 | 13 |
| V27 | 514467 | 0.00077556 | 0.0285959 | 0 | 4 |
| V28 | 514467 | 0.000829985 | 0.0311328 | 0 | 4 |

(323 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (218 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| DeviceInfo | 1 | &lt;NA> | 471874 | 79.91 |
| DeviceInfo | 2 | Windows | 47722 | 8.08 |
| DeviceInfo | 3 | iOS Device | 19782 | 3.35 |
| DeviceInfo | 4 | MacOS | 12573 | 2.13 |
| DeviceInfo | 5 | Trident/7.0 | 7440 | 1.26 |
| DeviceType | 1 | &lt;NA> | 449730 | 76.16 |
| DeviceType | 2 | desktop | 85165 | 14.42 |
| DeviceType | 3 | mobile | 55645 | 9.42 |
| M1 | 1 | T | 319415 | 54.09 |
| M1 | 2 | &lt;NA> | 271100 | 45.91 |
| M1 | 3 | F | 25 | 0 |
| M2 | 1 | T | 285468 | 48.34 |
| M2 | 2 | &lt;NA> | 271100 | 45.91 |
| M2 | 3 | F | 33972 | 5.75 |
| M3 | 1 | &lt;NA> | 271100 | 45.91 |
| M3 | 2 | T | 251731 | 42.63 |
| M3 | 3 | F | 67709 | 11.47 |
| M4 | 1 | &lt;NA> | 281444 | 47.66 |
| M4 | 2 | M0 | 196405 | 33.26 |
| M4 | 3 | M2 | 59865 | 10.14 |
| M4 | 4 | M1 | 52826 | 8.95 |
| M5 | 1 | &lt;NA> | 350482 | 59.35 |
| M5 | 2 | F | 132491 | 22.44 |
| M5 | 3 | T | 107567 | 18.22 |
| M6 | 1 | F | 227856 | 38.58 |
| M6 | 2 | T | 193324 | 32.74 |
| M6 | 3 | &lt;NA> | 169360 | 28.68 |
| M7 | 1 | &lt;NA> | 346265 | 58.64 |
| M7 | 2 | F | 211374 | 35.79 |
| M7 | 3 | T | 32901 | 5.57 |
| M8 | 1 | &lt;NA> | 346252 | 58.63 |
| M8 | 2 | F | 155251 | 26.29 |
| M8 | 3 | T | 89037 | 15.08 |
| M9 | 1 | &lt;NA> | 346252 | 58.63 |
| M9 | 2 | T | 205656 | 34.83 |
| M9 | 3 | F | 38632 | 6.54 |
| P_emaildomain | 1 | gmail.com | 228355 | 38.67 |
| P_emaildomain | 2 | yahoo.com | 100934 | 17.09 |
| P_emaildomain | 3 | &lt;NA> | 94456 | 15.99 |
| P_emaildomain | 4 | hotmail.com | 45250 | 7.66 |
| P_emaildomain | 5 | anonymous.com | 36998 | 6.27 |
| ProductCD | 1 | W | 439670 | 74.45 |
| ProductCD | 2 | C | 68519 | 11.6 |
| ProductCD | 3 | R | 37699 | 6.38 |
| ProductCD | 4 | H | 33024 | 5.59 |
| ProductCD | 5 | S | 11628 | 1.97 |
| R_emaildomain | 1 | &lt;NA> | 453249 | 76.75 |
| R_emaildomain | 2 | gmail.com | 57147 | 9.68 |
| R_emaildomain | 3 | hotmail.com | 27509 | 4.66 |
| R_emaildomain | 4 | anonymous.com | 20529 | 3.48 |
| R_emaildomain | 5 | yahoo.com | 11842 | 2.01 |
| Transaction_date | 1 | 2018-03-19 15:53:37 | 8 | 0 |
| Transaction_date | 2 | 2018-01-19 21:24:26 | 5 | 0 |
| Transaction_date | 3 | 2018-04-12 23:49:11 | 5 | 0 |
| Transaction_date | 4 | 2018-02-21 18:09:48 | 5 | 0 |
| Transaction_date | 5 | 2017-12-23 23:54:56 | 4 | 0 |
| addr1 | 1 | &lt;NA> | 65706 | 11.13 |
| addr1 | 2 | 299.0 | 46335 | 7.85 |
| addr1 | 3 | 325.0 | 42751 | 7.24 |
| addr1 | 4 | 204.0 | 42020 | 7.12 |

(158 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27280-eced-79dd-bc61-bad4430eed07 |
| checksum | v2:b839d0903f81c2febde5f89975442729509de57afd7c6019d47460469525b6f6 |
| built_at | 2026-12-14T03:03:20+00:00 |
| path | ieee_fraud_detection/01a27280-eced-79dd-bc61-bad4430eed07 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
