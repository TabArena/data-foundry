---
report_format: data-foundry-report-v2
unique_name: home_credit_default_risk
container_format: 2
checksum: v2:ed91c3ba205a1765cbfd256ed7b590cb74a0c2c8333f9387c4d51840f8b843a7
build:
  uuid: 01a27282-5c6d-722b-bff3-6c494909ab06
  checksum: v2:ed91c3ba205a1765cbfd256ed7b590cb74a0c2c8333f9387c4d51840f8b843a7
  built_at: '2026-12-14T03:04:51+00:00'
  path: home_credit_default_risk/01a27282-5c6d-722b-bff3-6c494909ab06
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
  n_rows: 307507
  n_features: 709
  dtypes:
    category: 49
    float64: 654
    int64: 7
  n_test_dataset_rows: null
task:
  target: TARGET
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: iid
  stratify_on: TARGET
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Stratified 3-fold cross-validation with 3 repeats over each client''s latest
    application (299,590 rows;

    one-application clients included, a client''s same-day applications in one fold).
    The 7,917 earlier

    applications of returning clients (2.6% of rows) are added to every train side
    and never tested, so a

    returning client''s later application is scored with the earlier one known, as
    a lender meets it. The client

    is the same sex and the same days between birth and ID issue and between birth
    and registration; the

    release has no application dates, so this stands in for a split by time.'
  n_train:
    min: 207621
    max: 207663
  n_test:
    min: 99844
    max: 99886
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 'The 7,917 earlier applications of returning clients
      (2.6% of rows) are training only on purpose: the split tests each client''s
      latest application with the earlier ones known, as a lender meets a returning
      client, and never trains on a later application to test an earlier one (Andrej,
      2026-11-11).'
    dataset_missing_value_sentinel: 'POS_MONTHS_BALANCE_MAX = -1 is a real value:
      MONTHS_BALANCE counts months relative to the application, so -1 is a POS/cash
      loan still reported in the month before it.'
decisions: []
---

# home_credit_default_risk

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `TARGET`, scored with `roc_auc` on IID splits. 307,507 rows and 709 features. Source: Kaggle (2018).

Built as `01a27282-5c6d-722b-bff3-6c494909ab06` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a loan applicant have trouble repaying the loan?

**Use case.** When a client applies for a loan, a consumer lender scores the risk of payment difficulties from the application and the client's earlier credits, to decide whether to lend (the Home Credit competition's task).

**One row.** One loan application to Home Credit, with the client's earlier credits at Home Credit and at the credit bureau; the release gives no dates and no country.

**Predicted.** Whether the client paid late, by more than a number of days the source does not state, on at least one of the loan's first installments.

**Known at prediction time.** 709 features: the application (contract type, amounts, income, family, job, housing, documents and three external scores) and summaries of the client's credit bureau loans, earlier Home Credit applications and their installment, card and cash-loan payment records.

**What the test data stands for.** Random clients' latest applications; the earlier applications of a returning client are only in training. The data has no application dates.

**Our changes to the source.** We build the features as a popular public competition notebook does, keeping categories as categories, but not its feature selection, which measured importance on all labelled rows.

> **Use case fit: approximate (a stand-in with a known gap).** The features are known at the application and the label follows within the first installments, and a returning client's later application is tested with the earlier one in training, as a lender meets it; but without application dates the test applications come from the same period as the training ones, whereas a lender scores later applicants.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/home_credit_default_risk.md`](../../../../curation/records/home_credit_default_risk.md)
- The original source: <https://www.kaggle.com/c/home-credit-default-risk>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/home_credit_default_risk/`. To get them:

```text
We download the files from the Kaggle data. This dataset starts as a SQL database with multiple tables, so it has multiple files.

kaggle competitions download -c home-credit-default-risk && unzip home-credit-default-risk.zip -d data_files && rm home-credit-default-risk.zip
mkdir -p local-data-warehouse/home_credit_default_risk && mv data_files local-data-warehouse/home_credit_default_risk/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/home_credit_default_risk   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/home_credit_default_risk   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/c/home-credit-default-risk |
| year | 2018 |
| domain | finance |
| license | Kaggle Competition Rules |
| data_tags | IID, ForcedIIDFromTemporal |
| reference | Montoya2018HomeCreditDefaultRisk |
| rows x columns | 307,507 x 710 |
| task.target | TARGET |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | iid |
| task.stratify_on | TARGET |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | Area Under Receiver Operating Characteristic Curve (Kaggle API evaluationMetric) |
| reference | https://www.kaggle.com/competitions/home-credit-default-risk/overview/evaluation |
| definition | ROC AUC between predicted probability and TARGET |

<details>
<summary>Feature types: 47 categorical, 2 ordinal, 0 string, 0 datetime</summary>

- categorical (47): `NAME_CONTRACT_TYPE`, `CODE_GENDER`, `FLAG_OWN_CAR`, `FLAG_OWN_REALTY`, `NAME_TYPE_SUITE`, `NAME_INCOME_TYPE`, `NAME_FAMILY_STATUS`, `NAME_HOUSING_TYPE`, `OCCUPATION_TYPE`, `FLAG_WORK_PHONE`, `FLAG_PHONE`, `REG_CITY_NOT_LIVE_CITY`, `LIVE_CITY_NOT_WORK_CITY`, `ORGANIZATION_TYPE`, `FONDKAPREMONT_MODE`, `HOUSETYPE_MODE`, `WALLSMATERIAL_MODE`, `EMERGENCYSTATE_MODE`, `FLAG_DOCUMENT_3`, `FLAG_DOCUMENT_8`, `FLAG_DOCUMENT_18`, `FLAG_MOBIL`, `FLAG_EMP_PHONE`, `FLAG_CONT_MOBILE`, `FLAG_EMAIL`, `REG_REGION_NOT_LIVE_REGION`, `REG_REGION_NOT_WORK_REGION`, `LIVE_REGION_NOT_WORK_REGION`, `REG_CITY_NOT_WORK_CITY`, `FLAG_DOCUMENT_2`, `FLAG_DOCUMENT_4`, `FLAG_DOCUMENT_5`, `FLAG_DOCUMENT_6`, `FLAG_DOCUMENT_7`, `FLAG_DOCUMENT_9`, `FLAG_DOCUMENT_10`, `FLAG_DOCUMENT_11`, `FLAG_DOCUMENT_12`, `FLAG_DOCUMENT_13`, `FLAG_DOCUMENT_14`, `FLAG_DOCUMENT_15`, `FLAG_DOCUMENT_16`, `FLAG_DOCUMENT_17`, `FLAG_DOCUMENT_19`, `FLAG_DOCUMENT_20`, `FLAG_DOCUMENT_21`, `TARGET`
- ordinal (2): `NAME_EDUCATION_TYPE (Lower secondary < Secondary / secondary special < Incomplete higher < Higher education < Academic degree)`, `WEEKDAY_APPR_PROCESS_START (MONDAY < TUESDAY < WEDNESDAY < THURSDAY < FRIDAY < SATURDAY < SUNDAY)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{Montoya2018HomeCreditDefaultRisk,
  author = {Anna Montoya and inversion and Kirill Odintsov and Martin Kotek},
  title  = {Home Credit Default Risk},
  year   = {2018},
  howpublished = {\url{https://kaggle.com/competitions/home-credit-default-risk}},
  note   = {Kaggle competition}
}
```

</details>

## Sample rows

The first 5 of 307,507 rows of the final frame (random rows: the frame is shuffled); 12 of 710 columns, the target first. Cells are cut at 40 characters.

| TARGET | NAME_CONTRACT_TYPE | CODE_GENDER | FLAG_OWN_CAR | FLAG_OWN_REALTY | CNT_CHILDREN | AMT_INCOME_TOTAL | AMT_CREDIT | AMT_ANNUITY | AMT_GOODS_PRICE | NAME_TYPE_SUITE | NAME_INCOME_TYPE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | Cash loans | F | N | N | 0 | 58500 | 547344 | 17316 | 472500 | Spouse, partner | Working |
| No | Cash loans | F | N | Y | 0 | 202500 | 1.1025e+06 | 46710 | 1.1025e+06 | Unaccompanied | Pensioner |
| Yes | Cash loans | F | N | Y | 0 | 180000 | 1.31736e+06 | 53784 | 1.1295e+06 | Unaccompanied | Working |
| Yes | Cash loans | F | Y | Y | 0 | 99000 | 225000 | 16002 | 225000 | Unaccompanied | Working |
| No | Cash loans | M | N | Y | 0 | 292500 | 454500 | 27936 | 454500 | Unaccompanied | Working |

## Curation notes

We start with the SQL tables from Kaggle. We then merge these tables into a single file following the top Kaggle solutions.
We start from this file.

- The top solutions start with various features from public notebooks/kernels. When selecting the kernel to use as our starting point, we looked among the most popular and best performance on the leaderboard. We found https://www.kaggle.com/code/jsaguiar/lightgbm-with-simple-features?scriptVersionId=6025993 and its follow-up https://www.kaggle.com/code/ogrellier/lighgbm-with-selected-features. We use the features of the later one, because it performs better, but not its feature selection (below).
- We do not follow the script exactly. We do not ordinal encode binary features. Moreover, we do not apply one-hot encoding to all categorical columns. Instead, we do it only when need for aggregations and otherwise keep the categorical column with the original semantics. Moreover, we fix some bugs in the original script that cause it to crash when run out of the box.
- We drop the columns that hold one value besides missing or copy an earlier column, mostly the shares of the "nan" category the one-hot encoding adds to every table.
- We compute no statistic over all rows (Lennart, 2026-10-19): the kernel's median income per organisation type (`NEW_INC_BY_ORG`) is dropped, `NEW_SCORES_STD` stays missing where the kernel filled in its mean, and the kernel's feature selection (columns without LightGBM importance, measured on all labelled rows) is not applied, so 709 features ship instead of 504. The kernel computed these over Kaggle's train and test applications, as a competition allows; whether to keep that transductive setting for this task can be checked later.
- Potential leak, kept on purpose: the 43 building columns (`*_AVG`, `*_MODE`, `*_MEDI`, `TOTALAREA_MODE`) are "normalized information about building where the client lives" (HomeCredit_columns_description.csv) and each spans exactly 0 to 1, so Home Credit likely scaled them over all applications, ours included; the method is not documented and no raw values exist. Kept (Lennart, 2026-10-19): a scaling over all rows is no strong leak; revisit if Home Credit documents it.
- We replace values that became inf after aggregation with NaN. This occurred across several aggregated columns.
- Returning clients (Andrej, 2026-11-11): 16,489 applications (5.4%) share a client key with another
  (8,004 clients); inside a client the order is exact, as `DAYS_BIRTH` counts back from each application, so
  the older (more negative) row is the later application, and in 61% of the pairs the later one lists the
  earlier among its earlier Home Credit applications, decided that many days before. The split puts each
  client's latest application (one-application clients included, same-day ties together) into the random
  folds and the 7,917 earlier applications (2.6% of rows) into every train side, never tested: a lender meets
  a returning client's later application knowing the earlier one, never the reverse. The key misses clients
  who renewed an ID or moved between applications. LightGBM, 3 folds, ROC AUC (application table 5 seeds,
  the earlier 504 features 3 seeds):

  | Split | Test rows whose client is in training | All test rows (app / 504) | Returning clients' later applications (504) |
  |---|---|---|---|
  | random (shipped before) | 3.7% | 0.7578 / 0.7865 | 0.7643 |
  | later application tested, earlier ones in training (shipped) | 2.5% | 0.7573 / 0.7862 | 0.7613 |
  | same folds, earlier applications dropped | 0% | 0.7570 / 0.7861 | 0.7556 |
- Ordinal scales (2026-10-30, the curator's decisions of 2026-10-31 and 2026-11-01, CLEAN-14): 2 columns are
  ordered categories in the order of the source's codebook (`ORDINAL_LEVELS`); 1 are calendar or compass
  cycles, in their usual order (the wrap is not shown).
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 2 scores with no words per level are
  numbers (`SCORES`): `REGION_RATING_CLIENT`, `REGION_RATING_CLIENT_W_CITY`.
- The target (2026-11-01, CLEAN-25): `TARGET` ships its classes as words (1 is the event). Binary: "Yes" is the
  event, the class that sorts second, so it is the metrics' positive class.
- Time basis: ForcedIIDFromTemporal: loan applications over a period Home Credit does not state, the label payment difficulties on the first instalments; a lender scores later applicants. Every date is relative to the application ("time only relative to the application", HomeCredit_columns_description.csv), the default rate is flat along SK_ID_CURR (7.9% to 8.3% per tenth), and the earlier applications' ids do not follow their decision day (Spearman 0.02), so no date can be rebuilt (Time: Lost). Leak test across the split: 5.4% of the applications share a client with another (same sex and the same days between birth and ID issue and between birth and registration); the split tests each client's latest application and keeps the client's earlier ones in training only (below), so no test row has its client's later application in training. The random split cannot test how the score holds for later applicants; application dates would allow a split by time. Not taken as stationary (Andrej, 2026-11-18): The same lender documents score decay and recording changes in its dated data; no mechanism makes later applicants interchangeable. A stationary-relation test on home_credit_default_stability_1m would add a measured similar case but cannot set ASR here.

## Splits

Custom splits (`_make_splits`): 3 repeat(s) x 3 folds, 9 splits.

Stratified 3-fold cross-validation with 3 repeats over each client's latest application (299,590 rows;
one-application clients included, a client's same-day applications in one fold). The 7,917 earlier
applications of returning clients (2.6% of rows) are added to every train side and never tested, so a
returning client's later application is scored with the earlier one known, as a lender meets it. The client
is the same sex and the same days between birth and ID issue and between birth and registration; the
release has no application dates, so this stands in for a split by time.

3 repeat(s) x 3 fold(s) with seed 4267; train 207,621 to 207,663 rows, test 99,844 to 99,886 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 207648 | 99859 |
| 0 | 1 | 207641 | 99866 |
| 0 | 2 | 207642 | 99865 |
| 1 | 0 | 207663 | 99844 |
| 1 | 1 | 207647 | 99860 |
| 1 | 2 | 207621 | 99886 |
| 2 | 0 | 207648 | 99859 |
| 2 | 1 | 207644 | 99863 |
| 2 | 2 | 207639 | 99868 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 218,329,970 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 218,329,970 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: The 7,917 earlier applications of returning clients (2.6% of rows) are training only on purpose: the split tests each client's latest application with the earlier ones known, as a lender meets a returning client, and never trains on a later application to test an earlier one (Andrej, 2026-11-11).
- `dataset_missing_value_sentinel`: POS_MONTHS_BALANCE_MAX = -1 is a real value: MONTHS_BALANCE counts months relative to the application, so -1 is a POS/cash loan still reported in the month before it.

## Data checks

### Feature summary

<details>
<summary>Show the table (710 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| FONDKAPREMONT_MODE | category | 210293 | 68.39 | 4 | reg oper account, reg oper spec account, not specified, org spec account |
| WALLSMATERIAL_MODE | category | 156340 | 50.84 | 7 | Panel, Stone, brick, Block, Wooden, Mixed, Monolithic, Others |
| HOUSETYPE_MODE | category | 154296 | 50.18 | 3 | block of flats, specific housing, terraced house |
| EMERGENCYSTATE_MODE | category | 145754 | 47.4 | 2 | No, Yes |
| OCCUPATION_TYPE | category | 96389 | 31.35 | 18 | Laborers, Sales staff, Core staff, Managers, Drivers, High skill tech staff, Ac… |
| NAME_TYPE_SUITE | category | 1292 | 0.42 | 7 | Unaccompanied, Family, Spouse, partner, Children, Other_B, Other_A, Group of pe… |
| TARGET | category | 0 | 0 | 2 | No, Yes |
| NAME_CONTRACT_TYPE | category | 0 | 0 | 2 | Cash loans, Revolving loans |
| CODE_GENDER | category | 0 | 0 | 2 | F, M |
| FLAG_OWN_CAR | category | 0 | 0 | 2 | N, Y |
| FLAG_OWN_REALTY | category | 0 | 0 | 2 | Y, N |
| NAME_INCOME_TYPE | category | 0 | 0 | 8 | Working, Commercial associate, Pensioner, State servant, Unemployed, Student, B… |
| NAME_EDUCATION_TYPE | category | 0 | 0 | 5 | Secondary / secondary special, Higher education, Incomplete higher, Lower secon… |
| NAME_FAMILY_STATUS | category | 0 | 0 | 6 | Married, Single / not married, Civil marriage, Separated, Widow, Unknown |
| NAME_HOUSING_TYPE | category | 0 | 0 | 6 | House / apartment, With parents, Municipal apartment, Rented apartment, Office … |
| FLAG_MOBIL | category | 0 | 0 | 2 | 1, 0 |
| FLAG_EMP_PHONE | category | 0 | 0 | 2 | 1, 0 |
| FLAG_WORK_PHONE | category | 0 | 0 | 2 | 0, 1 |
| FLAG_CONT_MOBILE | category | 0 | 0 | 2 | 1, 0 |
| FLAG_PHONE | category | 0 | 0 | 2 | 0, 1 |
| FLAG_EMAIL | category | 0 | 0 | 2 | 0, 1 |
| WEEKDAY_APPR_PROCESS_START | category | 0 | 0 | 7 | TUESDAY, WEDNESDAY, MONDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY |
| REG_REGION_NOT_LIVE_REGION | category | 0 | 0 | 2 | 0, 1 |
| REG_REGION_NOT_WORK_REGION | category | 0 | 0 | 2 | 0, 1 |
| LIVE_REGION_NOT_WORK_REGION | category | 0 | 0 | 2 | 0, 1 |
| REG_CITY_NOT_LIVE_CITY | category | 0 | 0 | 2 | 0, 1 |
| REG_CITY_NOT_WORK_CITY | category | 0 | 0 | 2 | 0, 1 |
| LIVE_CITY_NOT_WORK_CITY | category | 0 | 0 | 2 | 0, 1 |
| ORGANIZATION_TYPE | category | 0 | 0 | 58 | Business Entity Type 3, XNA, Self-employed, Other, Medicine, Business Entity Ty… |
| FLAG_DOCUMENT_2 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_3 | category | 0 | 0 | 2 | 1, 0 |
| FLAG_DOCUMENT_4 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_5 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_6 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_7 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_8 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_9 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_10 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_11 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_12 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_13 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_14 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_15 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_16 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_17 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_18 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_19 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_20 | category | 0 | 0 | 2 | 0, 1 |
| FLAG_DOCUMENT_21 | category | 0 | 0 | 2 | 0, 1 |
| NEW_RATIO_BURO_CREDIT_DAY_OVERDUE_MAX | float64 | 307456 | 99.98 | 5 | 0.0, 1.4333, 0.3872, 0.0248, 0.134 |
| NEW_RATIO_BURO_CREDIT_DAY_OVERDUE_MEAN | float64 | 307456 | 99.98 | 5 | 0.0, 3.7267, 0.6453, 0.0372, 0.1787 |
| NEW_RATIO_BURO_AMT_CREDIT_SUM_OVERDUE_MEAN | float64 | 307401 | 99.97 | 5 | 0.0, 2.5534, 0.0097, 1605.3333, 4.0 |
| NEW_RATIO_BURO_CNT_CREDIT_PROLONG_SUM | float64 | 304610 | 99.06 | 10 | 0.0, 1.0, 2.0, 0.5, 3.0, 0.3333, 5.0, 1.5, 4.0, 0.25 |
| NEW_RATIO_BURO_AMT_CREDIT_SUM_LIMIT_MEAN | float64 | 303906 | 98.83 | 1948 | 0.0, 1.0, 2.0, 0.3, 5.0, 1.875, 0.4364, 0.6667, 4.0, 2.5949 |
| NEW_RATIO_BURO_AMT_CREDIT_SUM_LIMIT_SUM | float64 | 303746 | 98.78 | 1923 | 0.0, 1.0, 0.3333, 0.0333, 2.0, 1.5, 0.2, 1.2, 0.5, 3.0 |
| NEW_RATIO_BURO_AMT_CREDIT_SUM_DEBT_MAX | float64 | 303273 | 98.62 | 3825 | 0.0, 0.7695, 0.5683, 0.6934, 0.1428, 3.2608, 27138.4, 1.1247, 0.9708, 121.3287 |
| NEW_RATIO_BURO_AMT_CREDIT_SUM_DEBT_MEAN | float64 | 301935 | 98.19 | 5072 | 0.0, -26288.0707, 1.1365, 22.8255, -727.7435, 1.6121, 0.1428, -488.9192, 1.5982… |
| NEW_RATIO_BURO_AMT_CREDIT_SUM_DEBT_SUM | float64 | 301411 | 98.02 | 5072 | 0.0, -13144.0353, 0.5683, 3.2608, -1455.487, 1.6121, 0.1428, -488.9192, 0.9589,… |
| NEW_RATIO_BURO_MONTHS_BALANCE_MAX_MAX | float64 | 296673 | 96.48 | 602 | 0.0, 1.0, 0.5, 0.3333, 0.6667, 0.2, 0.1111, 0.75, 3.0, 2.0 |
| NEW_RATIO_PREV_AMT_DOWN_PAYMENT_MIN | float64 | 291716 | 94.86 | 5635 | 0.0, 1.0, 2.0, 0.5, 1.5, 0.2, 0.4, 0.6, 1.6667, 0.6667 |

(650 more rows not shown)

</details>

### Target distribution

| TARGET | count | pct |
|---|---|---|
| No | 282682 | 91.93 |
| Yes | 24825 | 8.07 |

### Numeric features

<details>
<summary>Show the table (661 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| CNT_CHILDREN | 307507 | 0.417047 | 0.722119 | 0 | 19 |
| AMT_INCOME_TOTAL | 307507 | 168798 | 237125 | 25650 | 1.17e+08 |
| AMT_CREDIT | 307507 | 599029 | 402493 | 45000 | 4.05e+06 |
| AMT_ANNUITY | 307495 | 27108.7 | 14493.8 | 1615.5 | 258026 |
| AMT_GOODS_PRICE | 307229 | 538398 | 369447 | 40500 | 4.05e+06 |
| REGION_POPULATION_RELATIVE | 307507 | 0.020868 | 0.0138313 | 0.00029 | 0.072508 |
| DAYS_BIRTH | 307507 | -16037 | 4363.98 | -25229 | -7489 |
| DAYS_EMPLOYED | 252133 | -2384.14 | 2338.33 | -17912 | 0 |
| DAYS_REGISTRATION | 307507 | -4986.13 | 3522.88 | -24672 | 0 |
| DAYS_ID_PUBLISH | 307507 | -2994.2 | 1509.45 | -7197 | 0 |
| OWN_CAR_AGE | 104580 | 12.0611 | 11.9449 | 0 | 91 |
| CNT_FAM_MEMBERS | 307505 | 2.15266 | 0.91068 | 1 | 20 |
| REGION_RATING_CLIENT | 307507 | 2.05246 | 0.509034 | 1 | 3 |
| REGION_RATING_CLIENT_W_CITY | 307507 | 2.03152 | 0.502737 | 1 | 3 |
| HOUR_APPR_PROCESS_START | 307507 | 12.0634 | 3.26584 | 0 | 23 |
| EXT_SOURCE_1 | 134131 | 0.502129 | 0.211063 | 0.0145681 | 0.962693 |
| EXT_SOURCE_2 | 306847 | 0.514392 | 0.19106 | 8.17362e-08 | 0.855 |
| EXT_SOURCE_3 | 246542 | 0.510856 | 0.194843 | 0.000527265 | 0.89601 |
| APARTMENTS_AVG | 151447 | 0.117442 | 0.108241 | 0 | 1 |
| BASEMENTAREA_AVG | 127565 | 0.0884425 | 0.0824388 | 0 | 1 |
| YEARS_BEGINEXPLUATATION_AVG | 157501 | 0.977735 | 0.0592239 | 0 | 1 |
| YEARS_BUILD_AVG | 103021 | 0.752472 | 0.113279 | 0 | 1 |
| COMMONAREA_AVG | 92645 | 0.0446211 | 0.076036 | 0 | 1 |
| ELEVATORS_AVG | 143617 | 0.0789432 | 0.134577 | 0 | 1 |
| ENTRANCES_AVG | 152680 | 0.149726 | 0.10005 | 0 | 1 |
| FLOORSMAX_AVG | 154488 | 0.226284 | 0.144641 | 0 | 1 |
| FLOORSMIN_AVG | 98867 | 0.231897 | 0.16138 | 0 | 1 |
| LANDAREA_AVG | 124919 | 0.0663339 | 0.0811841 | 0 | 1 |
| LIVINGAPARTMENTS_AVG | 97310 | 0.100776 | 0.0925767 | 0 | 1 |
| LIVINGAREA_AVG | 153158 | 0.1074 | 0.110565 | 0 | 1 |
| NONLIVINGAPARTMENTS_AVG | 93995 | 0.00880882 | 0.0477322 | 0 | 1 |
| NONLIVINGAREA_AVG | 137827 | 0.0283581 | 0.0695236 | 0 | 1 |
| APARTMENTS_MODE | 151447 | 0.114232 | 0.107937 | 0 | 1 |
| BASEMENTAREA_MODE | 127565 | 0.0875434 | 0.0843079 | 0 | 1 |
| YEARS_BEGINEXPLUATATION_MODE | 157501 | 0.977065 | 0.064576 | 0 | 1 |
| YEARS_BUILD_MODE | 103021 | 0.759637 | 0.11011 | 0 | 1 |
| COMMONAREA_MODE | 92645 | 0.0425535 | 0.0744448 | 0 | 1 |
| ELEVATORS_MODE | 143617 | 0.0744913 | 0.132257 | 0 | 1 |
| ENTRANCES_MODE | 152680 | 0.145194 | 0.100978 | 0 | 1 |
| FLOORSMAX_MODE | 154488 | 0.222317 | 0.14371 | 0 | 1 |
| FLOORSMIN_MODE | 98867 | 0.228061 | 0.16116 | 0 | 1 |
| LANDAREA_MODE | 124919 | 0.0649583 | 0.0817508 | 0 | 1 |
| LIVINGAPARTMENTS_MODE | 97310 | 0.105646 | 0.097881 | 0 | 1 |
| LIVINGAREA_MODE | 153158 | 0.105976 | 0.111846 | 0 | 1 |
| NONLIVINGAPARTMENTS_MODE | 93995 | 0.00807652 | 0.0462767 | 0 | 1 |
| NONLIVINGAREA_MODE | 137827 | 0.0270227 | 0.0702543 | 0 | 1 |
| APARTMENTS_MEDI | 151447 | 0.117851 | 0.109076 | 0 | 1 |
| BASEMENTAREA_MEDI | 127565 | 0.0879551 | 0.0821794 | 0 | 1 |
| YEARS_BEGINEXPLUATATION_MEDI | 157501 | 0.977752 | 0.0598979 | 0 | 1 |
| YEARS_BUILD_MEDI | 103021 | 0.755746 | 0.112066 | 0 | 1 |
| COMMONAREA_MEDI | 92645 | 0.0445955 | 0.0761446 | 0 | 1 |
| ELEVATORS_MEDI | 143617 | 0.0780795 | 0.134468 | 0 | 1 |
| ENTRANCES_MEDI | 152680 | 0.149214 | 0.100369 | 0 | 1 |
| FLOORSMAX_MEDI | 154488 | 0.225899 | 0.145067 | 0 | 1 |
| FLOORSMIN_MEDI | 98867 | 0.231628 | 0.161934 | 0 | 1 |
| LANDAREA_MEDI | 124919 | 0.0671694 | 0.0821675 | 0 | 1 |
| LIVINGAPARTMENTS_MEDI | 97310 | 0.101956 | 0.0936429 | 0 | 1 |
| LIVINGAREA_MEDI | 153158 | 0.108608 | 0.112261 | 0 | 1 |
| NONLIVINGAPARTMENTS_MEDI | 93995 | 0.00865116 | 0.0474152 | 0 | 1 |
| NONLIVINGAREA_MEDI | 137827 | 0.0282363 | 0.0701669 | 0 | 1 |

(601 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (131 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| CODE_GENDER | 1 | F | 202448 | 65.84 |
| CODE_GENDER | 2 | M | 105059 | 34.16 |
| EMERGENCYSTATE_MODE | 1 | No | 159425 | 51.84 |
| EMERGENCYSTATE_MODE | 2 | &lt;NA> | 145754 | 47.4 |
| EMERGENCYSTATE_MODE | 3 | Yes | 2328 | 0.76 |
| FLAG_CONT_MOBILE | 1 | 1 | 306933 | 99.81 |
| FLAG_CONT_MOBILE | 2 | 0 | 574 | 0.19 |
| FLAG_DOCUMENT_10 | 1 | 0 | 307500 | 100 |
| FLAG_DOCUMENT_10 | 2 | 1 | 7 | 0 |
| FLAG_DOCUMENT_11 | 1 | 0 | 306304 | 99.61 |
| FLAG_DOCUMENT_11 | 2 | 1 | 1203 | 0.39 |
| FLAG_DOCUMENT_12 | 1 | 0 | 307505 | 100 |
| FLAG_DOCUMENT_12 | 2 | 1 | 2 | 0 |
| FLAG_DOCUMENT_13 | 1 | 0 | 306423 | 99.65 |
| FLAG_DOCUMENT_13 | 2 | 1 | 1084 | 0.35 |
| FLAG_DOCUMENT_14 | 1 | 0 | 306604 | 99.71 |
| FLAG_DOCUMENT_14 | 2 | 1 | 903 | 0.29 |
| FLAG_DOCUMENT_15 | 1 | 0 | 307135 | 99.88 |
| FLAG_DOCUMENT_15 | 2 | 1 | 372 | 0.12 |
| FLAG_DOCUMENT_16 | 1 | 0 | 304454 | 99.01 |
| FLAG_DOCUMENT_16 | 2 | 1 | 3053 | 0.99 |
| FLAG_DOCUMENT_17 | 1 | 0 | 307425 | 99.97 |
| FLAG_DOCUMENT_17 | 2 | 1 | 82 | 0.03 |
| FLAG_DOCUMENT_18 | 1 | 0 | 305007 | 99.19 |
| FLAG_DOCUMENT_18 | 2 | 1 | 2500 | 0.81 |
| FLAG_DOCUMENT_19 | 1 | 0 | 307324 | 99.94 |
| FLAG_DOCUMENT_19 | 2 | 1 | 183 | 0.06 |
| FLAG_DOCUMENT_2 | 1 | 0 | 307494 | 100 |
| FLAG_DOCUMENT_2 | 2 | 1 | 13 | 0 |
| FLAG_DOCUMENT_20 | 1 | 0 | 307351 | 99.95 |
| FLAG_DOCUMENT_20 | 2 | 1 | 156 | 0.05 |
| FLAG_DOCUMENT_21 | 1 | 0 | 307404 | 99.97 |
| FLAG_DOCUMENT_21 | 2 | 1 | 103 | 0.03 |
| FLAG_DOCUMENT_3 | 1 | 1 | 218340 | 71 |
| FLAG_DOCUMENT_3 | 2 | 0 | 89167 | 29 |
| FLAG_DOCUMENT_4 | 1 | 0 | 307482 | 99.99 |
| FLAG_DOCUMENT_4 | 2 | 1 | 25 | 0.01 |
| FLAG_DOCUMENT_5 | 1 | 0 | 302859 | 98.49 |
| FLAG_DOCUMENT_5 | 2 | 1 | 4648 | 1.51 |
| FLAG_DOCUMENT_6 | 1 | 0 | 280429 | 91.19 |
| FLAG_DOCUMENT_6 | 2 | 1 | 27078 | 8.81 |
| FLAG_DOCUMENT_7 | 1 | 0 | 307448 | 99.98 |
| FLAG_DOCUMENT_7 | 2 | 1 | 59 | 0.02 |
| FLAG_DOCUMENT_8 | 1 | 0 | 282483 | 91.86 |
| FLAG_DOCUMENT_8 | 2 | 1 | 25024 | 8.14 |
| FLAG_DOCUMENT_9 | 1 | 0 | 306309 | 99.61 |
| FLAG_DOCUMENT_9 | 2 | 1 | 1198 | 0.39 |
| FLAG_EMAIL | 1 | 0 | 290065 | 94.33 |
| FLAG_EMAIL | 2 | 1 | 17442 | 5.67 |
| FLAG_EMP_PHONE | 1 | 1 | 252121 | 81.99 |
| FLAG_EMP_PHONE | 2 | 0 | 55386 | 18.01 |
| FLAG_MOBIL | 1 | 1 | 307506 | 100 |
| FLAG_MOBIL | 2 | 0 | 1 | 0 |
| FLAG_OWN_CAR | 1 | N | 202922 | 65.99 |
| FLAG_OWN_CAR | 2 | Y | 104585 | 34.01 |
| FLAG_OWN_REALTY | 1 | Y | 213308 | 69.37 |
| FLAG_OWN_REALTY | 2 | N | 94199 | 30.63 |
| FLAG_PHONE | 1 | 0 | 221080 | 71.89 |
| FLAG_PHONE | 2 | 1 | 86427 | 28.11 |
| FLAG_WORK_PHONE | 1 | 0 | 246203 | 80.06 |

(71 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27282-5c6d-722b-bff3-6c494909ab06 |
| checksum | v2:ed91c3ba205a1765cbfd256ed7b590cb74a0c2c8333f9387c4d51840f8b843a7 |
| built_at | 2026-12-14T03:04:51+00:00 |
| path | home_credit_default_risk/01a27282-5c6d-722b-bff3-6c494909ab06 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
