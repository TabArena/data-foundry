---
report_format: data-foundry-report-v2
unique_name: african_credit_scoring_challenge
container_format: 2
checksum: v2:3e363864a215181707be6b8a5b748055cb12499fad30463b2e50c40a9b064547
build:
  uuid: 01a2727d-9362-727a-9820-e795e314efd9
  checksum: v2:3e363864a215181707be6b8a5b748055cb12499fad30463b2e50c40a9b064547
  built_at: '2026-12-14T02:59:24+00:00'
  path: african_credit_scoring_challenge/01a2727d-9362-727a-9820-e795e314efd9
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
  n_rows: 52826
  n_features: 8
  dtypes:
    category: 3
    datetime64[ns]: 2
    float64: 3
    int64: 1
  n_test_dataset_rows: null
task:
  target: default
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: default
  time_on: disbursement_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 6
  n_folds: 1
  random_state: 4267
  time_horizon: 7
  time_horizon_unit: days
  time_gap: null
  time_gap_unit: null
  reason: 'A lender scores each loan when it is disbursed and refits on the loans
    whose outcome it knows, at least once a month; the six windows hold about a week
    of loans each (6-11 days, the declared horizon 7 days). A loan''s label counts
    as known 30 days after its due date, so each training side holds the loans whose
    due date lies more than 30 days before the window starts; the loans of the five
    weeks before a window are not in its training side. Six windows of about equal
    numbers of rows cover the end of the product''s lending, newest first, from the
    first day by which half of the rows have a settled label to the last Type_1 loan
    on 2022-12-01; they hold 18-22 default rows each. Six of the nine windows an IID
    split of this size would get: a label settles 37 days after disbursement, so only
    the loans from 15 October 2022 have half the rows settled before them, and those
    48 days hold six windows of about a week (Andrej, 2026-11-19). The 2022 windows
    leave out the 8-18% of the rows of their dates whose lender funds less than one
    unit (curation comments).'
  n_train:
    min: 26490
    max: 39722
  n_test:
    min: 1821
    max: 2446
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  accepted:
    splits_dimensions_off_protocol: 'Six of the nine windows an IID split of this
      size would get: a label settles 37 days after disbursement, so only the loans
      from 15 October 2022 have half the rows settled before them, and those 48 days
      hold six windows of about a week (Andrej, 2026-11-19).'
decisions:
- 'Total_Amount_to_Repay and Lender_portion_to_be_repaid are dropped: recorded after
  the outcome'
- 'Rows whose lender funds less than one unit are dropped: labelled 0 whatever the
  customer did'
- A label counts as settled 30 days after the due date
- 'Test windows: the end of the Type_1 lending, none longer than 30 days'
---

# african_credit_scoring_challenge

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `default`, scored with `roc_auc` on temporal splits by `disbursement_date`. 52,826 rows and 8 features. Source: Zindi (2024).

Built as `01a2727d-9362-727a-9820-e795e314efd9` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a repeat borrower in Kenya default on a 7-day loan that has just been paid out?

**Use case.** When a 7-day loan of its main product is disbursed, a Kenyan lender scores the customer's risk of default from the loan's terms and the customer's settled earlier loans, and refits the model at least once a month on the loans whose outcome it knows.

**One row.** One loan of the lender's main product (Type_1, 7 days) in Kenya, July to December 2022; each loan has one row, as the product has one lender. 99.5% are repeat customers.

**Predicted.** The loan's default, as it stood when the data was pulled in October 2024, long after every loan was due (about 1% of rows).

**Known at prediction time.** The customer (as an id, so the same customer's settled earlier loans can be in training), the number of the customer's earlier loans in the data, new or repeat customer, the loan amount, the disbursement and due dates, the lender's funded amount and share.

**What the test data stands for.** Six test windows of 6-11 days at the end of the product's lending, October to December 2022. Each trains on the loans whose label had settled before the window starts.

**Our changes to the source.** We keep only the main product, add the customer's number of earlier loans, drop the amounts to repay, which grow after a default, and the rows of lenders funding less than one unit (labelled no default whatever happened), and split by disbursement date where the competition split rows at random and also tested a second country.

> **Use case fit: approximate (a stand-in with a known gap).** The customer's history is known only through labels settled before each window, while a lender learns of a repayment the day it is made. How the loans were sampled is not stated. The competition's test of a second country (Ghana, unlabelled) and of new applicants is not part of the task.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/african_credit_scoring_challenge.md`](../../../../curation/records/african_credit_scoring_challenge.md)
- The original source: <https://zindi.africa/competitions/african-credit-scoring-challenge>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/african_credit_scoring_challenge/`. To get them:

```text
The Zindi data page needs a login. We download a Kaggle copy of the competition files that a participant
(Kaggle user thelastsmilodon, 32nd place) uploaded on 2025-01-14, two days after submissions closed, with the
licence "other" and no description. Its Train.csv, Test.csv, economic_indicators.csv and
VariableDefinitions.txt have the byte sizes the Zindi data page lists (8,785,708, 2,379,732, 7,930 and 1,539).
The upload has no version, so we record the SHA-256 of our files (first 16 hex digits): Train.csv
20d437430408084a, Test.csv 8d31edd85335c681, economic_indicators.csv bc49ee02a535465a, VariableDefinitions.txt
0cc43fb6c53d6503.

mkdir -p local-data-warehouse/african_credit_scoring_challenge
uvx --from kaggle==2.2.2 kaggle datasets download thelastsmilodon/african-credit-scoring-challenge-data -p local-data-warehouse/african_credit_scoring_challenge
unzip local-data-warehouse/african_credit_scoring_challenge/african-credit-scoring-challenge-data.zip -d local-data-warehouse/african_credit_scoring_challenge/
rm local-data-warehouse/african_credit_scoring_challenge/african-credit-scoring-challenge-data.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/african_credit_scoring_challenge   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/african_credit_scoring_challenge   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Zindi: https://zindi.africa/competitions/african-credit-scoring-challenge |
| year | 2024 |
| domain | finance |
| license | Zindi Competition Rules |
| data_tags | Non-IID, Temporal |
| reference | Zindi2024AfricanCreditScoringChallenge |
| rows x columns | 52,826 x 9 |
| task.target | default |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | default |
| task.time_on | disbursement_date |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Original rejected (MET-4's overrule clause, Lennart 2026-10-26): Zindi's leaderboard F1 on hard 0/1 labels. The host's goal is default probabilities binned into risk grades, the forum shows the F1 was gamed, and with about 20 defaults per window one default moves F1 by about 0.05. roc_auc is the binary fallback. |

<details>
<summary>Feature types: 3 categorical, 0 string, 2 datetime</summary>

- categorical (3): `customer_id`, `New_versus_Repeat`, `default`
- string (0): none
- datetime (2): `disbursement_date (%Y-%m-%d)`, `due_date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{Zindi2024AfricanCreditScoringChallenge,
  author = {{Zindi}},
  title = {African Credit Scoring Challenge},
  year = {2024},
  howpublished = {\url{https://zindi.africa/competitions/african-credit-scoring-challenge}},
  note = {Zindi competition, 2024-11-29 to 2025-01-12}
}
```

</details>

## Sample rows

The first 5 of 52,826 rows of the final frame (the oldest rows: the frame is sorted by `disbursement_date`). Cells are cut at 40 characters.

| default | customer_id | Total_Amount | disbursement_date | due_date | New_versus_Repeat | Amount_Funded_By_Lender | Lender_portion_Funded | earlier_loans |
|---|---|---|---|---|---|---|---|---|
| No | 245476 | 435 | 2022-07-12 00:00:00 | 2022-07-19 00:00:00 | Repeat Loan | 217.5 | 0.5 | 0 |
| No | 252904 | 2250 | 2022-07-12 00:00:00 | 2022-07-19 00:00:00 | Repeat Loan | 1125 | 0.5 | 0 |
| No | 251902 | 8697 | 2022-07-12 00:00:00 | 2022-07-19 00:00:00 | Repeat Loan | 4348.5 | 0.5 | 0 |
| No | 259457 | 31397 | 2022-07-12 00:00:00 | 2022-07-19 00:00:00 | Repeat Loan | 15698.5 | 0.5 | 0 |
| No | 253896 | 1199 | 2022-07-12 00:00:00 | 2022-07-19 00:00:00 | Repeat Loan | 599.5 | 0.5 | 0 |

## Curation notes

We start with Train.csv of the Zindi African Credit Scoring Challenge, from a Kaggle copy of the competition files.

- Prediction point: when a loan is disbursed, with the customer's earlier loans and their settled outcomes known.
- We keep only the loans of the main product, Type_1 (Lennart, CC 2026-10-26): one lender's 7-day loans of 2022-07-12 to 2022-12-01, 52,826 rows after the lender-amount filter, 520 defaults (0.98%), 5,040 customers, 99.5% repeat loans. The file mixes this product with a few hundred loans a month of changing products (2021-2024) and a new product, Type_7, from July 2023; the other products default at about 10%, share 1.4% of their customers with Type_1, and are too few for test windows of their own. A mixed task would score telling the products apart rather than ranking the customers of one product (untuned LightGBM ROC AUC 0.68 on the mixed 2022 windows against 0.60 on Type_1 alone).
- Not reproduced: the competition's test file also held 3,525 loans from Ghana (products absent from Train.csv, no labels released) and a random 18% of the Kenyan loans of the same dates; the competition's goal of models that "generalise well" to a new country cannot be tested here, and the Ghana part was won by a hand-written rule (2026-10-26).
- Within Type_1, lender_id, loan_type and duration are constant, and we drop them.
- We rename target to default.
- We add earlier_loans, the number of the customer's loans in the release disbursed on an earlier day (Train.csv and the Kenyan rows of Test.csv, any product, one count per loan id), known at disbursement and built without labels (CLEAN-19, a history aggregated per prediction; Lennart, CC 2026-10-26). The models reach the customer's history only through customer_id otherwise (CatBoost falls from 0.66 to 0.55 ROC AUC without it); the count alone ranks defaults at 0.72 on the six windows (0.61-0.83 per window), above every model on the source's columns. It counts only loans in the release, so it grows over the first months of the data (median 9). A count of the customer's earlier defaults settled before disbursement is 0 in every row (a default ends the customer's history in the product), so it is not added.
- We add no count of a loan's other lender rows: built from the rows present at the data pull, which buy-outs can change, it cannot be dated to disbursement. Test.csv (no labels) is read only for earlier_loans and decision table 2.
- We drop ID and tbl_loan_id (identifiers) and country_id (Kenya in every row).
- We drop Total_Amount_to_Repay and Lender_portion_to_be_repaid: recorded at the data pull, they grow with a defaulted loan's days past due (decision table).
- We drop the 8,899 rows whose lender funds less than one unit (Amount_Funded_By_Lender below 0.5): none is labelled 1, where about 105 would be expected at the rate of their months, and for the same customers and months 1.04% of them carry a default-size repay charge against 0.40% of the customers' other loans. They are labelled 0 whatever the customer did and hide about 90-130 defaults (decision table).
- Unsettled labels: recent defaults include late payments paid later (decision table, counted per loan). A label counts as settled 30 days after the due date, a conservative cut rather than a measured end of settlement, and each training side holds only the loans settled before its window starts; every Type_1 loan was due long before the data pull.
- Temporal split on disbursement_date: 6 test windows of at most 30 days, each training on the loans settled before it starts (splits comment).
- customer_id stays as a categorical: an entity's own history is legitimate under a temporal split (ieee_fraud_detection's uid). A default usually ends a customer's history, which made "the customer's last loan" a winning rule in the competition's random split; here a training side holds only settled loans.
- New_versus_Repeat is a categorical (New Loan, Repeat Loan).
- disbursement_date and due_date are datetimes; we keep due_date, disbursement_date plus duration, as a source column.
- We do not join economic_indicators.csv: for Kenya alone it is a function of the year, with no values for 2024.
- Duplicates: the 267 extra copies of identical rows have their own tbl_loan_id and share a date; we keep them as separate loans.
- Anomaly: the source does not say how the loans were sampled.
- One row funds 2,627.1 of a loan of 2,249 (share 1.168): we set its Amount_Funded_By_Lender and Lender_portion_Funded to missing.
- Potential leak, kept on purpose: Amount_Funded_By_Lender and Lender_portion_Funded are values at the data pull, and lenders can buy each other out (host). On the Type_1 rows they show no link to the outcome (ROC AUC 0.46 and 0.49 alone). Kept like kick's unverified host fields; revisit if the host documents when shares are recorded.
- Metric (Lennart, CC 2026-10-26, under MET-4's overrule clause): ROC AUC instead of Zindi's leaderboard F1. Zindi asked for a model that "accurately predicts the probability of loan default" and had its top 10 build a "credit scoring function, using their model's outputs and probabilities ... binning model outputs into risk categories", so the lender's decision is a risk grade, not one hard label; the leaderboard's F1 was gamed by a hand-written rule worth +0.07-0.10; and on our windows, with about 20 defaults each, one more caught default moves F1 by about 0.05 (untuned LightGBM F1 0.00-0.16 per window).
- Licence: the Zindi rules call the data "private property of the client"; the Kaggle copy is a participant's upload.
- Potential leak, kept on purpose (an evaluation channel, LEAK-9; the later-rows probe, 2026-11-30): a customer who defaults rarely gets another loan, so a test loan's later loans of the same customer in the shipped frame say it was repaid. 77.2% of the 13,104 test loans have a later loan of their customer in the frame (34% in the newest window, 73-93% in the five older ones; 30% in the same window); 9 of their 10,113 loans default (0.09%), against 113 of the 2,991 without one (3.8%), and the number of later loans ranks default at ROC AUC 0.87 (the number of earlier loans: 0.71). A model fit on a split's two sides and given each test row alone cannot read it, so the score is honest; a per-customer count built over the whole frame, or a method that reads another test row of the same customer, reads it. Protocol: each test row is predicted from the training rows and its own features only; no feature or model step may read other test rows or rows outside the split's two sides.

## Splits

Custom temporal splits (`_make_splits`): 6 test window(s), each with its own train side. The test windows by `disbursement_date`, as listed: 2022-11-21 to 2022-12-01 (2,427 test, 39,722 train rows); 2022-11-14 to 2022-11-19 (1,952 test, 37,453 train rows); 2022-11-04 to 2022-11-12 (2,446 test, 33,785 train rows); 2022-10-27 to 2022-11-03 (2,274 test, 31,043 train rows); 2022-10-21 to 2022-10-26 (2,184 test, 28,746 train rows); 2022-10-15 to 2022-10-20 (1,821 test, 26,490 train rows).

A lender scores each loan when it is disbursed and refits on the loans whose outcome it knows, at least once a month; the six windows hold about a week of loans each (6-11 days, the declared horizon 7 days). A loan's label counts as known 30 days after its due date, so each training side holds the loans whose due date lies more than 30 days before the window starts; the loans of the five weeks before a window are not in its training side. Six windows of about equal numbers of rows cover the end of the product's lending, newest first, from the first day by which half of the rows have a settled label to the last Type_1 loan on 2022-12-01; they hold 18-22 default rows each. Six of the nine windows an IID split of this size would get: a label settles 37 days after disbursement, so only the loans from 15 October 2022 have half the rows settled before them, and those 48 days hold six windows of about a week (Andrej, 2026-11-19). The 2022 windows leave out the 8-18% of the rows of their dates whose lender funds less than one unit (curation comments).

6 repeat(s) x 1 fold(s) with seed 4267; train 26,490 to 39,722 rows, test 1,821 to 2,446 rows. Prediction horizon: 7 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 39722 | 2427 | 2022-07-12 00:00:00 | 2022-10-14 00:00:00 | 2022-11-21 00:00:00 | 2022-12-01 00:00:00 |
| 1 | 0 | 37453 | 1952 | 2022-07-12 00:00:00 | 2022-10-07 00:00:00 | 2022-11-14 00:00:00 | 2022-11-19 00:00:00 |
| 2 | 0 | 33785 | 2446 | 2022-07-12 00:00:00 | 2022-09-27 00:00:00 | 2022-11-04 00:00:00 | 2022-11-12 00:00:00 |
| 3 | 0 | 31043 | 2274 | 2022-07-12 00:00:00 | 2022-09-19 00:00:00 | 2022-10-27 00:00:00 | 2022-11-03 00:00:00 |
| 4 | 0 | 28746 | 2184 | 2022-07-12 00:00:00 | 2022-09-13 00:00:00 | 2022-10-21 00:00:00 | 2022-10-26 00:00:00 |
| 5 | 0 | 26490 | 1821 | 2022-07-12 00:00:00 | 2022-09-07 00:00:00 | 2022-10-15 00:00:00 | 2022-10-20 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows african_credit_scoring_challenge`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Nov 2022 - Dec 2022 |  | 2427 | 0.752 | Yes 0.9% (about 21) | Yes 1.0% (about 403) | 1.919 | earlier_loans (1.92), customer_id (0.10), Total_Amount (0.05) | 0.0222 |
| 1 | Nov 2022 | Mon, Tue, Wed, Thu, Fri, Sat | 1952 | 0.709 | Yes 1.0% (about 20) | Yes 1.0% (about 382) | 1.749 | earlier_loans (1.75), customer_id (0.09), Amount_Funded_By_Lender (0.08) | 0.0461 |
| 2 | Nov 2022 |  | 2446 | 0.64 | Yes 0.9% (about 21) | Yes 1.0% (about 340) | 1.805 | earlier_loans (1.81), Amount_Funded_By_Lender (0.11), customer_id (0.11) | 0.0785 |
| 3 | Oct 2022 - Nov 2022 |  | 2274 | 0.588 | Yes 0.8% (about 18) | Yes 1.0% (about 315) | 1.636 | earlier_loans (1.64), Amount_Funded_By_Lender (0.14), customer_id (0.09) | 0.1187 |
| 4 | Oct 2022 | Mon, Tue, Wed, Fri, Sat | 2184 | 0.544 | Yes 0.9% (about 20) | Yes 1.0% (about 285) | 1.492 | earlier_loans (1.49), Amount_Funded_By_Lender (0.15), customer_id (0.11) | 0.1369 |
| 5 | Oct 2022 | Mon, Tue, Wed, Thu, Sat, Sun | 1821 | 0.501 | Yes 1.2% (about 22) | Yes 0.9% (about 226) | 1.276 | earlier_loans (1.28), Amount_Funded_By_Lender (0.26), Lender_portion_Funded (0.… | 0.1636 |

## Decisions

### 1. Total_Amount_to_Repay and Lender_portion_to_be_repaid are dropped: recorded after the outcome

A repaid Type_7 row owes a median 3.5% over Total_Amount at 1-240 days past due at the data pull (2.0% for the 69 rows of 2023); a defaulted one owes more the longer it has been overdue (penalties). Lender_portion_to_be_repaid is the lender's part of that amount.

| days past due at the pull | defaulted: rows | repaid: rows | defaulted: median charge | repaid: median charge |
|---|---|---|---|---|
| 1-30 | 89 | 529 | 0.0461 | 0.0351 |
| 31-60 | 44 | 598 | 0.0766 | 0.0351 |
| 61-120 | 89 | 1003 | 0.0931 | 0.0351 |
| 121-240 | 10 | 201 | 0.2447 | 0.0352 |
| 241-480 | 3 | 69 | 0.3388 | 0.02 |

### 2. Rows whose lender funds less than one unit are dropped: labelled 0 whatever the customer did

None of the 8,899 rows whose lender funds less than one unit (8,520 with no share) is labelled 1. For the customers with Type_1 loans of both kinds in the same months, 1.04% of these rows carry a default-size repay charge (over 20%), against 0.40% of the customers' other loans, where such a charge means label 1 in 89% of cases; after a charged loan of either kind the customer almost never borrowed again. The rows hide about 90 defaults of these customers (about 130 in all) under the label 0.

| lender amount | repay charge | loans | labelled 1 | customer borrowed again after the due date |
|---|---|---|---|---|
| 0.5 or more | over 20% | 114 | 101 | 0 |
| 0.5 or more | up to 20% | 28480 | 26 | 0.879 |
| below 0.5 (dropped) | over 20% | 90 | 0 | 0.011 |
| below 0.5 (dropped) | up to 20% | 8577 | 0 | 0.869 |

### 3. A label counts as settled 30 days after the due date

Of the 2024 loans, counted once per loan, 20.4% of those 1-7 days overdue at the pull are labelled 1 and 11.8-14.9% of those 8-30 days overdue, against 5.8-9.8% from 31 days on (7.2% at 31-45 days), so recent defaults include late payments that are paid later. 30 days is a conservative cut, not a measured end of settlement. Loans due less than 30 days before the pull are dropped, and each training side holds only loans settled before its window starts.

| days past due at the pull | loans | defaults | default_rate |
|---|---|---|---|
| 1-7 | 93 | 19 | 0.204 |
| 8-14 | 74 | 11 | 0.149 |
| 15-30 | 203 | 24 | 0.118 |
| 31-45 | 209 | 15 | 0.072 |
| 46-60 | 173 | 10 | 0.058 |
| 61-90 | 367 | 33 | 0.09 |
| 91-120 | 302 | 25 | 0.083 |
| 121-180 | 172 | 13 | 0.076 |
| 181-365 | 92 | 9 | 0.098 |

### 4. Test windows: the end of the Type_1 lending, none longer than 30 days

Six windows of about equal numbers of rows run from the first day by which half of the rows have a settled label to the last Type_1 loan (2022-12-01). A row is one loan.

| window | first day | last day | test rows | test loans | default rows | defaulted loans | default rate | training rows | test rows of a customer in training | rows dropped for the lender amount |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 2022-11-21 | 2022-12-01 | 2427 | 2427 | 21 | 21 | 0.009 | 39722 | 0.98 | 0.151 |
| 1 | 2022-11-14 | 2022-11-19 | 1952 | 1952 | 20 | 20 | 0.01 | 37453 | 0.95 | 0.156 |
| 2 | 2022-11-04 | 2022-11-12 | 2446 | 2446 | 21 | 21 | 0.009 | 33785 | 0.92 | 0.179 |
| 3 | 2022-10-27 | 2022-11-03 | 2274 | 2274 | 18 | 18 | 0.008 | 31043 | 0.88 | 0.147 |
| 4 | 2022-10-21 | 2022-10-26 | 2184 | 2184 | 20 | 20 | 0.009 | 28746 | 0.86 | 0.067 |
| 5 | 2022-10-15 | 2022-10-20 | 1821 | 1821 | 22 | 22 | 0.012 | 26490 | 0.84 | 0.206 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 267 exact duplicate row(s) (0.5% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 1 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Six of the nine windows an IID split of this size would get: a label settles 37 days after disbursement, so only the loans from 15 October 2022 have half the rows settled before them, and those 48 days hold six windows of about a week (Andrej, 2026-11-19).

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| customer_id | category | 0 | 0 | 5040 | 247613, 250874, 259757, 260083, 255356, 262000, 249457, 246888, 254014, 263235 |
| New_versus_Repeat | category | 0 | 0 | 2 | Repeat Loan, New Loan |
| default | category | 0 | 0 | 2 | No, Yes |
| disbursement_date | datetime64\[ns\] | 0 | 0 | 133 | 2022-07-16 00:00:00, 2022-07-25 00:00:00, 2022-08-01 00:00:00, 2022-07-23 00:00… |
| due_date | datetime64\[ns\] | 0 | 0 | 133 | 2022-07-23 00:00:00, 2022-08-01 00:00:00, 2022-08-08 00:00:00, 2022-07-30 00:00… |
| Total_Amount | float64 | 0 | 0 | 16700 | 1500.0, 2199.0, 4699.0, 2000.0, 4989.0, 6499.0, 2250.0, 599.0, 5249.0, 4949.0 |
| Amount_Funded_By_Lender | float64 | 1 | 0 | 21467 | 450.0, 659.7, 600.0, 1496.7, 1949.7, 1409.7, 675.0, 1574.7, 179.7, 1649.7 |
| Lender_portion_Funded | float64 | 1 | 0 | 10681 | 0.3, 0.5, 0.6, 0.015, 0.18, 0.15, 0.1154, 0.0008, 0.0014, 0.04 |
| earlier_loans | int64 | 0 | 0 | 202 | 0, 1, 2, 3, 4, 5, 6, 7, 9, 8 |

### Target distribution

| default | count | pct |
|---|---|---|
| No | 52306 | 99.02 |
| Yes | 520 | 0.98 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Total_Amount | 52826 | 9610.83 | 16129.1 | 100 | 711171 |
| Amount_Funded_By_Lender | 52825 | 2273.66 | 4419.41 | 0.5 | 355586 |
| Lender_portion_Funded | 52825 | 0.257122 | 0.0972311 | 7.92984e-06 | 0.6 |
| earlier_loans | 52826 | 15.6867 | 20.5899 | 0 | 249 |

### Categorical features

<details>
<summary>Show the table (19 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| New_versus_Repeat | 1 | Repeat Loan | 52592 | 99.56 |
| New_versus_Repeat | 2 | New Loan | 234 | 0.44 |
| customer_id | 1 | 247613 | 192 | 0.36 |
| customer_id | 2 | 250874 | 159 | 0.3 |
| customer_id | 3 | 259757 | 127 | 0.24 |
| customer_id | 4 | 260083 | 115 | 0.22 |
| customer_id | 5 | 255356 | 105 | 0.2 |
| default | 1 | No | 52306 | 99.02 |
| default | 2 | Yes | 520 | 0.98 |
| disbursement_date | 1 | 2022-07-16 00:00:00 | 938 | 1.78 |
| disbursement_date | 2 | 2022-07-25 00:00:00 | 885 | 1.68 |
| disbursement_date | 3 | 2022-08-01 00:00:00 | 883 | 1.67 |
| disbursement_date | 4 | 2022-07-23 00:00:00 | 870 | 1.65 |
| disbursement_date | 5 | 2022-07-30 00:00:00 | 852 | 1.61 |
| due_date | 1 | 2022-07-23 00:00:00 | 938 | 1.78 |
| due_date | 2 | 2022-08-01 00:00:00 | 885 | 1.68 |
| due_date | 3 | 2022-08-08 00:00:00 | 883 | 1.67 |
| due_date | 4 | 2022-07-30 00:00:00 | 870 | 1.65 |
| due_date | 5 | 2022-08-06 00:00:00 | 852 | 1.61 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-9362-727a-9820-e795e314efd9 |
| checksum | v2:3e363864a215181707be6b8a5b748055cb12499fad30463b2e50c40a9b064547 |
| built_at | 2026-12-14T02:59:24+00:00 |
| path | african_credit_scoring_challenge/01a2727d-9362-727a-9820-e795e314efd9 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
