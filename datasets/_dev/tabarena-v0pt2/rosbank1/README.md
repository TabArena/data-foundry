---
report_format: data-foundry-report-v2
unique_name: rosbank1
container_format: 2
checksum: v2:3578a8d6d237017f8a1711e4f02035aafe0c79b199931f32bb05f481a6ffa309
build:
  uuid: 01a27286-5a1f-7ab0-be24-4a95189958b6
  checksum: v2:3578a8d6d237017f8a1711e4f02035aafe0c79b199931f32bb05f481a6ffa309
  built_at: '2026-12-14T03:09:02+00:00'
  path: rosbank1/01a27286-5a1f-7ab0-be24-4a95189958b6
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
  n_rows: 4791
  n_features: 695
  dtypes:
    category: 2
    datetime64[ns]: 3
    float64: 572
    int64: 119
  n_test_dataset_rows: null
task:
  target: churn
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: churn
  time_on: period_end
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: months
  time_gap: 3
  time_gap_unit: months
  reason: 'A churn model is refit, for example every month, and scores the clients
    whose grace period ends in that month. A client''s label covers the three months
    after its period, so it is known three months after period_end: each window trains
    on the clients whose period ended at least three months before the window starts.
    Windows of one calendar month of period_end, newest first: December 2017 (63 clients,
    23 churned), November 2017 (123, 49) and October 2017 (515, 179), training on
    3,566, 3,078 and 2,559 clients. Three windows, against the 9 an IID split of 4,791
    clients would get: with one-month windows and the three-month label gap, September
    2017 would train on 44.5% of the clients (Andrej, 2026-11-20); two-month windows
    would leave one window above the half-data floor. The periods ending from January
    2018 on are not in the dataset (curation_comments, "Cohort"). The client intake
    drops after July 2017 (first transactions 400 to 800 a month, then about 50 to
    110), so November and December are a thin tail of late or irregular clients; the
    period end is estimated from the last transaction for 11%, 29% and 38% of the
    October, November and December clients. Every test label window spans the New
    Year and no training label window does. The competition split its clients at random
    (its unlabelled test file covers the same months); this split mirrors the refit,
    and on the same test windows a random training side scores about 0.01 AUC higher,
    while 3 x 3 random folds score lower (0.817 against 0.860) as the later clients
    are easier to score.'
  n_train:
    min: 2559
    max: 3566
  n_test:
    min: 63
    max: 515
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Three windows, against the 9 an IID split of
      4,791 clients would get: with one-month windows and the three-month label gap,
      September 2017 would train on 44.5% of the clients (Andrej, 2026-11-20).'
    time_newest_period_short: 'Decided (Lennart, 2026-11-11): the periods ending in
      November and December 2017 hold 123 and 63 clients against 416 to 524 a month
      from May to October, the thin tail of the client intake the notes describe (curation_comments,
      Cohort).'
decisions:
- 'churn is target_flag 0: no POS purchase in the three months after the period'
- 'Periods ending from January 2018 are dropped: their labels may not be complete'
- Temporal split on the estimated period end, with a three-month gap
- channel_type is one column per client
- The period end is three months after the first transaction, or the last transaction
  when later
- Amounts in rubles at the Bank of Russia's rate of the day; currencies it did not
  quote are masked
---

# rosbank1

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `churn`, scored with `roc_auc` on temporal splits by `period_end`. 4,791 rows and 695 features. Source: Other (2018).

Built as `01a27286-5a1f-7ab0-be24-4a95189958b6` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a bank client stop using the bank's card in the three months after its introductory period?

**Use case.** At the end of a client's three-month introductory period on a Rosbank card, the bank scores the risk that the client stops using it, for example to make a retention offer; the model is refit, for example every month.

**One row.** One client of Rosbank, a Russian bank, whose introductory period ended by December 2017, with the card transactions of that period (4,791 clients).

**Predicted.** Whether the client makes no card purchases in the three months after the period (churn); in the October 2017 window 179 of 515 clients did.

**Known at prediction time.** Summaries of the client's card transactions up to the end of the period (counts, and sums, means and spreads in rubles, by transaction type, currency and the 97 most frequent merchant categories), when and how regularly the client was active (the competition winner's time features), the dates of the first and last transaction, and the client's channel type (undocumented; constant per client, read as how the client was acquired).

**What the test data stands for.** Each test window is one month of period ends (October, November, December 2017); training holds the clients whose three-month outcome was known before the window starts.

**Our changes to the source.** We summarise the transactions in rubles, add the competition winner's time features, rebuild each period's end date from the first and last transactions, and split by it, where the competition split clients at random; periods ending from January 2018 on are left out as their outcome window may not be complete.

> **Use case fit: approximate (a stand-in with a known gap).** How the label window was placed is not published, and the newest rows contradict 'after the period' (clients whose period had not ended when the data stops still have full spend labels). The period end dates are reconstructed from the transactions, as the data has no dates. The test windows are small (63 to 515 clients) and the two newest are a thin tail of the client intake.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/rosbank1.md`](../../../../curation/records/rosbank1.md)
- The original source: <https://boosters.pro/championship/rosbank1/overview>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/rosbank1/`. To get them:

```text
Rosbank released the data on boosters.pro for its ML Competition (27 April to 28 May 2018). The competition page (https://boosters.pro/championship/rosbank1/overview) is a JavaScript app whose content (name, dates, task texts, metrics, rules, leaderboards) comes from https://boosters.pro/api/champ/champ?champname=rosbank1; it lists no data files (checked 2026-10-07). The pytorch-lifestream team (Sber AI Lab, authors of the CoLES paper that uses the data) keeps the competition files on Hugging Face (dllllb/rosbank-churn, now pytorch-lifestream/rosbank-churn; earlier as rosbank-ml-contest-boosters.pro.zip on Yandex Cloud, now removed). The decompressed train.csv (33,672,402 bytes, sha256 cd19fe2557a4364f85a27a248ca68cb06efcd2e0642cea98d9319e1e8f90e392) is byte-identical to the copies participants put on GitHub in 2018: kianya/rosbank-competition (data/train.csv, committed 2018-10-26) and Ikitan/ML-Rosbank-competition (train.csv). We download the labelled file at a pinned revision; test.csv.gz (518,376 transactions of 5,217 clients, no labels) is not used.

mkdir -p local-data-warehouse/rosbank1
wget -O local-data-warehouse/rosbank1/train.csv.gz https://huggingface.co/datasets/pytorch-lifestream/rosbank-churn/resolve/aad1b512deaee7ffea4c289e496785bc9e17bd80/train.csv.gz

train.csv.gz: 4,646,502 bytes, sha256 fe27320183acbe038577080ae8b30b9d7f7b8a40dd92cf43e405b56fdd6627f6 (the Git LFS object id on Hugging Face); 490,513 transactions of 5,000 clients.

The Bank of Russia's official exchange rates (open on its site, no login; downloaded 2026-10-26): its currency list, and the daily rates of 1 September 2016 to 3 April 2018 of the 30 currencies in the data it quoted then (series ids from the list; the other 27 currencies return no rates for these dates).

cd local-data-warehouse/rosbank1
curl -fo cbr_currencies.xml https://www.cbr.ru/scripts/XML_valFull.asp
mkdir -p cbr_rates && for id in R01010 R01020A R01035 R01060 R01090B R01100 R01115 R01135 R01200 R01215 R01235 R01239 R01270 R01335 R01350 R01370 R01375 R01500 R01535 R01565 R01585F R01625 R01700J R01720 R01760 R01770 R01775 R01810 R01815 R01820; do
    curl -fo cbr_rates/$id.xml "https://www.cbr.ru/scripts/XML_dynamic.asp?date_req1=01/09/2016&date_req2=03/04/2018&VAL_NM_RQ=$id"
done

cbr_currencies.xml: sha256 b6bc755432f5f3cfa8827496263ce6978a0382ae24c7a1b9ff2568406e6d7ec3 (the list grows when the Bank adds a currency; the 30 ids above are what the definition needs). The 30 rate files concatenated in name order (cat cbr_rates/*.xml | sha256sum): 50cbff2632b63e7f9e0c9b461c6fa47d717f5b5854d9e1f202c485018bd9b339.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/rosbank1   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/rosbank1   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://boosters.pro/championship/rosbank1/overview |
| year | 2018 |
| domain | business & marketing |
| license | None stated: the competition rules (boosters.pro API, `regulations`) and the Hugging Face card give no data licence |
| data_tags | Non-IID, Temporal |
| reference | Rosbank2018MLCompetition |
| rows x columns | 4,791 x 696 |
| task.target | churn |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | churn |
| task.time_on | period_end |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | AUC - Area Under the ROC Curve (task 1, churn); task 2 POS spend used RMSE |
| reference | https://boosters.pro/api/champ/champ?champname=rosbank1 (metric: 'AUC', checked 2026-10-21) |
| definition | Area under the ROC curve; our label churn = target_flag 0 is the competition label flipped, and AUC is unchanged under the flip of both label and score. |

<details>
<summary>Feature types: 2 categorical, 0 string, 3 datetime</summary>

- categorical (2): `channel_type`, `churn`
- string (0): none
- datetime (3): `first_transaction`, `last_transaction`, `period_end`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{Rosbank2018MLCompetition,
  author = {{Rosbank}},
  title = {Rosbank {ML} Competition},
  year = {2018},
  howpublished = {\url{https://boosters.pro/championship/rosbank1/overview}},
  note = {Data science competition on Boosters.pro, 27 April to 28 May 2018; task 1 churn (ROC AUC), task 2 POS spend (RMSE); files mirrored at https://huggingface.co/datasets/pytorch-lifestream/rosbank-churn}
}
```

</details>

## Sample rows

The first 5 of 4,791 rows of the final frame (the oldest rows: the frame is sorted by `period_end`); 12 of 696 columns, the target first. Cells are cut at 40 characters.

| churn | n_transactions | amount_sum | amount_mean | amount_std | channel_type | count_trx_POS | count_trx_DEPOSIT | count_trx_WD_ATM_ROS | count_trx_WD_ATM_PARTNER | count_trx_C2C_IN | count_trx_WD_ATM_OTHER |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 165 | 606314 | 3674.63 | 5540.24 | type2 | 149 | 0 | 11 | 0 | 0 | 0 |
| No | 34 | 50855.4 | 1495.75 | 2145.03 | type2 | 17 | 0 | 0 | 4 | 5 | 0 |
| No | 109 | 234565 | 2151.98 | 4535.65 | type1 | 105 | 4 | 0 | 0 | 0 | 0 |
| No | 158 | 185369 | 1173.22 | 3094.07 | type1 | 154 | 0 | 0 | 0 | 0 | 0 |
| Yes | 11 | 158358 | 14396.2 | 20785 | type3 | 10 | 0 | 0 | 0 | 0 | 0 |

## Curation notes

We start with train.csv.gz of Rosbank's ML Competition on Boosters.pro (2018), from the pytorch-lifestream mirror on Hugging Face: 490,513 card transactions of the 5,000 labelled clients. One row is one client.

- Prediction point: the end of a client's three-month grace period of Rosbank's card (the task text: "3 months of privileged usage"). Known then: the client's card transactions up to that day.
- Task: churn, the competition's task 1, as in CoLES (Babaev et al. 2022). target_flag is 1 exactly when target_sum, the POS spend of the next three months, is positive (decision table): churn "Yes" is target_flag 0, and target_sum is dropped.
- Tabular framing: for this sequence data, the tabular baseline in the literature is LightGBM on hand-crafted aggregates (CoLES, Sec. 4.1.2, Table 6: ROC AUC 0.825, level with the supervised sequence model at 0.817, above CPC, RTD and SOP at 0.782 to 0.802, and below CoLES embeddings fed to LightGBM at 0.843). We build them as pytorch-lifestream configures them for this dataset (`aggregate_transactions`).
- Features, where we deviate from that configuration: all 10 transaction categories and four currency values (rubles, euros, US dollars, "other") get their own columns, against its 7 categories and 1 currency; the 97 most frequent MCC codes plus "other", as there. A mean or standard deviation over no transactions or of one transaction is missing (the configuration writes 0).
- Time features of the 1st place (Lennart, CC 2026-10-26, CLEAN-19: the better of the baseline and the top solutions' features, or a reasonable combination): Kirill Khrylchenko won task 1 (private ROC AUC 0.8747) and published his code (github.com/KhrylchenkoKirill/rosbank, no licence; `time_features` is our rewrite, no code copied). His time block, which his slides rank as his best: for all transactions, each category, money in and money out, the span, spread, position and gaps of the client's active days, the same over the last active calendar month, the active days per month and the quarter of the last month (351 columns; two last-month gaps of cash advances copy the whole history's here and are dropped). Untuned LightGBM on our three windows: CoLES 0.857, CoLES plus the time block 0.896 (+0.038; October, 515 clients, +0.051). His full feature set scored lower than this combination (0.882), and his money and MCC blocks add nothing to CoLES (-0.016 to +0.004); his MCC-time block needs his 11 hand-made MCC groups and is not taken. Deviations from his code: days counted in days (not years of 360 days), unique active days per group, the last month and the months by year and month, the quarter as one number, and missing where he writes 0.
- The 97 MCC codes are the most frequent over all transactions, test windows included: a pipeline choice that approximates the task (a deployed model would choose from its own history), not a value computed from test rows; kept (Lennart, 2026-10-19).
- channel_type is undocumented (the competition publishes no column descriptions); it is constant per client and read as the acquisition channel (a participant notebook, kianya/rosbank-competition, says so), so it is one categorical column (decision table).
- Time: the data has no period dates. Most clients transact over 80 to 92 days, so period_end, the time column, is the first transaction plus three months, or the last transaction when that is later (decision table). first_transaction and last_transaction are features. All three are dates, as POS transactions carry a date only. For the clients at first plus three months the estimate is an upper bound of the true period end (a period that started before the first transaction ends earlier), so it errs on the safe side for the gap. The transactions in the file are not in the label window: 107 of the 479 clients with a POS purchase after first plus three months still churned.
- Cohort: how the label window was placed is not published, and the newest labels are off: 24 of the 36 clients whose period ends in March 2018 churned, against 35.5% for October 2017 to February 2018, while 37 of the 63 clients whose period ends from April 2018 on, after the transactions stop (2 April 2018), have full spend labels that a window after their period could not hold. We keep the periods ending before 1 January 2018, whose three-month window after the period closes by 31 March 2018, inside the transactions (decision table). A window fixed in calendar time would make churn rise with cohort age; in channel type1 (two thirds of the clients) it does not (logit slope +0.006 per month, SE 0.013, with activity controls; panel review 2026-10-20), so we read the window as per client.
- Split: temporal on period_end, with each training client's three-month label window as a gap (splits_comment; decision table).
- Not used: test.csv.gz (no labels), PERIOD (the month of TRDATETIME) and cl_id, which carries the label (alone ROC AUC 0.728).
- Currencies (Lennart, CC 2026-10-26, CLEAN-21): amount is in the transaction's own currency (2.6% of transactions are not in rubles, 1,072 clients have one, and the largest amounts are Vietnamese dong and Indonesian rupiah, up to 35.8 million), where CoLES adds them up as one unit. We convert it to rubles at the Bank of Russia's official rate in force on the transaction's day (a rate holds until the next one is set, so a weekend takes the last rate before it); the rate is public on that day, before the prediction point. currency holds ISO 4217 numeric codes, rubles as 810 (the ruble's code before 1998) and in 32 rows as 643 (the current code). The data has no codebook; the conversion confirms the reading (decision table: converted, the median POS purchase of every currency with 30 or more lies between 355 and 3,346 rubles, against 500 in rubles and 8 to 671,000 units before). The Bank quoted 30 of the 57 other currencies then. The 1,466 transactions (0.3%, of 184 clients) in a currency it did not quote on their day (27 currencies: Thai baht, UAE dirham, Georgian lari, Croatian kuna, rupiah, dong and smaller ones; Hong Kong dollars before April 2017) keep their counts but leave the amount statistics, rather than take a rate from another source. Every amount column changes; the counts do not. std_amount_trx_CASH_ADV is dropped: of the kept clients only one has two or more cash advances in a quoted currency, so it holds one value.
- Duplicates: 828 transaction rows repeat another row; we count them, as POS transactions carry a date only. Two pairs of clients share all aggregates, the label and period_end, so each pair falls on one side of every split; we keep them.
- Note: the task probes flag `no_spread` (LightGBM leads linear by 0.017 AUC, a skill gap of 0.034 with paired standard error 0.087), a gap 3 windows cannot test; we keep the task.

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 month, walking back from the newest data, newest first; train is all earlier data up to a gap of 3 months. The test windows by `period_end`, as listed: 2017-12-01 to 2017-12-30 (63 test, 3,566 train rows); 2017-11-01 to 2017-11-30 (123 test, 3,078 train rows); 2017-10-01 to 2017-10-31 (515 test, 2,559 train rows).

A churn model is refit, for example every month, and scores the clients whose grace period ends in that month. A client's label covers the three months after its period, so it is known three months after period_end: each window trains on the clients whose period ended at least three months before the window starts. Windows of one calendar month of period_end, newest first: December 2017 (63 clients, 23 churned), November 2017 (123, 49) and October 2017 (515, 179), training on 3,566, 3,078 and 2,559 clients. Three windows, against the 9 an IID split of 4,791 clients would get: with one-month windows and the three-month label gap, September 2017 would train on 44.5% of the clients (Andrej, 2026-11-20); two-month windows would leave one window above the half-data floor. The periods ending from January 2018 on are not in the dataset (curation_comments, "Cohort"). The client intake drops after July 2017 (first transactions 400 to 800 a month, then about 50 to 110), so November and December are a thin tail of late or irregular clients; the period end is estimated from the last transaction for 11%, 29% and 38% of the October, November and December clients. Every test label window spans the New Year and no training label window does. The competition split its clients at random (its unlabelled test file covers the same months); this split mirrors the refit, and on the same test windows a random training side scores about 0.01 AUC higher, while 3 x 3 random folds score lower (0.817 against 0.860) as the later clients are easier to score.

3 repeat(s) x 1 fold(s) with seed 4267; train 2,559 to 3,566 rows, test 63 to 515 rows. Prediction horizon: 1 months. Gap between train and test: 3 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 3566 | 63 | 2017-01-07 00:00:00 | 2017-08-31 00:00:00 | 2017-12-01 00:00:00 | 2017-12-30 00:00:00 |
| 1 | 0 | 3078 | 123 | 2017-01-07 00:00:00 | 2017-07-31 00:00:00 | 2017-11-01 00:00:00 | 2017-11-30 00:00:00 |
| 2 | 0 | 2559 | 515 | 2017-01-07 00:00:00 | 2017-06-30 00:00:00 | 2017-10-01 00:00:00 | 2017-10-31 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows rosbank1`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2017 | 63 | 0.744 | Yes 36.5% (about 23) | Yes 47.6% (about 1,698) | 8.281 | time_out_median (8.28), time_pos_lastmonth_mean (8.28), time_all_lastmonth_mean… | 77: count_trx_CAT, count_trx_CASH_ADV, count_currency_840, ... | 0 |
| 1 | Nov 2017 | 123 | 0.642 | Yes 39.8% (about 49) | Yes 48.4% (about 1,489) | 8.419 | time_all_last_quarter (8.42), time_out_last_quarter (8.40), time_pos_last_quart… | 68: count_trx_CAT, count_trx_CASH_ADV, count_currency_840, ... | 0 |
| 2 | Oct 2017 | 515 | 0.534 | Yes 34.8% (about 179) | Yes 49.7% (about 1,273) | 8.282 | time_pos_lastmonth_mean (8.28), time_pos_mean (8.28), time_all_mean (8.28) | 68: count_trx_CAT, count_trx_CASH_ADV, count_currency_978, ... | 0 |

## Decisions

### 1. churn is target_flag 0: no POS purchase in the three months after the period

target_flag is 1 exactly when target_sum, the POS spend of the next three months (the competition's task 2), is positive (5,000 labelled clients). target_sum defines the label and is dropped.

| target_flag | target_sum = 0 | target_sum > 0 |
|---|---|---|
| 0 | 2233 | 0 |
| 1 | 0 | 2767 |

### 2. Periods ending from January 2018 are dropped: their labels may not be complete

How the label window was placed is not published. Churn of the periods ending in March 2018 is far above the months before, and periods ending from April 2018 on end after the transactions (2 April 2018) yet have labels. A three-month window after a period that ends in 2017 closes by 31 March 2018, inside the transactions.

| period_end month | clients | churn share | label window ends | kept |
|---|---|---|---|---|
| 2017-10 | 515 | 0.348 | 2018-01 | True |
| 2017-11 | 123 | 0.398 | 2018-02 | True |
| 2017-12 | 63 | 0.365 | 2018-03 | True |
| 2018-01 | 62 | 0.29 | 2018-04 | False |
| 2018-02 | 48 | 0.396 | 2018-05 | False |
| 2018-03 | 36 | 0.667 | 2018-06 | False |
| 2018-04 | 25 | 0.32 | 2018-07 | False |
| 2018-05 | 25 | 0.44 | 2018-08 | False |
| 2018-06 | 13 | 0.538 | 2018-09 | False |

### 3. Temporal split on the estimated period end, with a three-month gap

Churn falls and the share of channel type2 rises over the periods. A refit model trains only on clients whose three-month outcome is known; the test windows are December, November and October 2017.

| period_end month | clients | churn share | type2 share |
|---|---|---|---|
| 2017-01 | 227 | 0.573 | 0.163 |
| 2017-02 | 566 | 0.519 | 0.163 |
| 2017-03 | 771 | 0.525 | 0.178 |
| 2017-04 | 151 | 0.444 | 0.278 |
| 2017-05 | 416 | 0.45 | 0.24 |
| 2017-06 | 428 | 0.444 | 0.301 |
| 2017-07 | 519 | 0.416 | 0.374 |
| 2017-08 | 488 | 0.428 | 0.348 |
| 2017-09 | 524 | 0.376 | 0.399 |
| 2017-10 | 515 | 0.348 | 0.412 |
| 2017-11 | 123 | 0.398 | 0.439 |
| 2017-12 | 63 | 0.365 | 0.333 |

### 4. channel_type is one column per client

No client has more than 1 channel type on its transactions (missing counted as a value), so the channel type is a client attribute and not a transaction code to aggregate.

| channel_type | clients | churn share |
|---|---|---|
| missing | 23 | 0.522 |
| type1 | 3216 | 0.574 |
| type2 | 1397 | 0.16 |
| type3 | 46 | 0.565 |
| type4 | 53 | 0.283 |
| type5 | 56 | 0.393 |

### 5. The period end is three months after the first transaction, or the last transaction when later

The data has no period dates; most clients transact over 80 to 92 days, the three months of the discounted period.

| days from first to last transaction | clients | period_end = last transaction | churn share |
|---|---|---|---|
| 0-30 | 352 | 0 | 0.847 |
| 31-79 | 1126 | 0 | 0.727 |
| 80-92 | 2861 | 72 | 0.323 |
| 93-100 | 268 | 268 | 0.168 |
| over 100 | 184 | 184 | 0.332 |

### 6. Amounts in rubles at the Bank of Russia's rate of the day; currencies it did not quote are masked

currency holds ISO 4217 numeric codes (810 and 643 are rubles): converted at the official rate, the median POS purchase of each currency lands near the ruble one, where the amounts as recorded range over five orders of magnitude. A missing median: the Bank set no rate for the currency on those days.

| currency | POS transactions | median amount | median in rubles |
|---|---|---|---|
| 810 | 404465 | 500 | 500 |
| 978 | 5260 | 25 | 1660 |
| 840 | 1755 | 38.4 | 2267.5 |
| 933 | 534 | 17 | 523.2 |
| 985 | 417 | 35 | 519.5 |
| 949 | 375 | 62 | 1010.6 |
| 203 | 374 | 538 | 1337.6 |
| 764 | 363 | 699 | nan |
| 826 | 255 | 14 | 1089.1 |
| 784 | 250 | 104.1 | nan |
| 975 | 248 | 28.3 | 1008.5 |
| 392 | 187 | 4201 | 2161.9 |
| 980 | 176 | 218.9 | 472.5 |
| 981 | 147 | 29.8 | nan |
| 348 | 141 | 3265 | 673.2 |
| 756 | 122 | 37 | 2240.1 |
| 578 | 109 | 188 | 1258.7 |
| 752 | 107 | 142 | 952.1 |
| 410 | 104 | 23235 | 1219.5 |
| 702 | 96 | 32.1 | 1308.7 |
| 398 | 91 | 3555 | 646.9 |
| 191 | 88 | 120 | nan |
| 360 | 65 | 409500 | nan |
| 352 | 59 | 3040 | nan |
| 51 | 55 | 12249 | 1533.5 |
| 376 | 55 | 53 | nan |
| 156 | 53 | 380 | 3346.4 |
| 484 | 53 | 327 | nan |
| 704 | 41 | 671000 | nan |
| 124 | 40 | 8.4 | 355.4 |
| 356 | 36 | 3781.5 | 3344.6 |
| 144 | 34 | 6134.5 | nan |
| 344 | 33 | 45 | 3375.8 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 2 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `splits_rows_unused`: 524 row(s) (10.9%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 3 feature(s) mostly one value whose other values become much rarer or more common in a test window: `count_mcc_7523` (r2f0 5.08% of the train rows other than 0.0, 8.93% of the test rows); `count_mcc_9399` (r2f0 4.69% of the train rows other than 0.0, 9.51% of the test rows); `count_mcc_5309` (r2f0 4.38% of the train rows other than 0.0, 7.96% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Three windows, against the 9 an IID split of 4,791 clients would get: with one-month windows and the three-month label gap, September 2017 would train on 44.5% of the clients (Andrej, 2026-11-20).
- `time_newest_period_short`: Decided (Lennart, 2026-11-11): the periods ending in November and December 2017 hold 123 and 63 clients against 416 to 524 a month from May to October, the thin tail of the client intake the notes describe (curation_comments, Cohort).

## Data checks

### Feature summary

<details>
<summary>Show the table (696 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| channel_type | category | 23 | 0.48 | 5 | type1, type2, type5, type4, type3 |
| churn | category | 0 | 0 | 2 | No, Yes |
| first_transaction | datetime64\[ns\] | 0 | 0 | 347 | 2016-12-01 00:00:00, 2017-06-01 00:00:00, 2016-11-01 00:00:00, 2016-12-23 00:00… |
| last_transaction | datetime64\[ns\] | 0 | 0 | 413 | 2017-02-28 00:00:00, 2017-01-31 00:00:00, 2017-06-30 00:00:00, 2017-02-22 00:00… |
| period_end | datetime64\[ns\] | 0 | 0 | 352 | 2017-03-01 00:00:00, 2017-09-01 00:00:00, 2017-02-28 00:00:00, 2017-02-01 00:00… |
| time_cash_adv_gap_mean | float64 | 4789 | 99.96 | 2 | 8.7143, 9.25 |
| time_cash_adv_gap_max | float64 | 4789 | 99.96 | 2 | 16.0, 22.0 |
| time_cash_adv_gap_min | float64 | 4789 | 99.96 | 2 | 3.0, 2.0 |
| time_cash_adv_gap_std | float64 | 4789 | 99.96 | 2 | 4.9487, 7.5952 |
| time_cash_adv_gap_p50 | float64 | 4789 | 99.96 | 2 | 9.0, 6.5 |
| time_cash_adv_gap_p95 | float64 | 4789 | 99.96 | 2 | 15.7, 19.75 |
| time_cash_adv_lastmonth_gap_mean | float64 | 4789 | 99.96 | 2 | 6.75, 12.0 |
| time_cash_adv_lastmonth_gap_std | float64 | 4789 | 99.96 | 2 | 5.3561, 10.0 |
| time_cash_adv_lastmonth_gap_p50 | float64 | 4789 | 99.96 | 2 | 4.0, 12.0 |
| time_cash_adv_lastmonth_gap_p95 | float64 | 4789 | 99.96 | 2 | 14.2, 21.0 |
| mean_amount_trx_CASH_ADV | float64 | 4773 | 99.62 | 18 | 40200.0, 170.7661, 50000.0, 676.0, 2621.21, 802.88, 150000.0, 3000.0, 9990.0086… |
| std_amount_mcc_9222 | float64 | 4771 | 99.58 | 19 | 0.0, 3640.1272, 49.4975, 1048.2631, 595.2481, 415.5053, 88.3883, 433.5, 840.031… |
| time_cash_adv_span | float64 | 4771 | 99.58 | 3 | 0.0, 61.0, 37.0 |
| time_cash_adv_std | float64 | 4771 | 99.58 | 3 | 0.0, 17.6489, 15.1182 |
| time_cash_adv_median | float64 | 4771 | 99.58 | 20 | 102.0, 73.0, 136.0, 76.0, 132.0, 151.0, 203.0, 178.0, 251.0, 282.0 |
| time_cash_adv_mean | float64 | 4771 | 99.58 | 20 | 102.0, 73.0, 136.0, 76.0, 132.0, 151.0, 203.0, 178.0, 251.0, 282.0 |
| time_cash_adv_max | float64 | 4771 | 99.58 | 20 | 102.0, 73.0, 136.0, 76.0, 132.0, 151.0, 203.0, 178.0, 251.0, 282.0 |
| time_cash_adv_lastmonth_span | float64 | 4771 | 99.58 | 3 | 0.0, 27.0, 24.0 |
| time_cash_adv_lastmonth_std | float64 | 4771 | 99.58 | 3 | 0.0, 9.3252, 10.873 |
| time_cash_adv_lastmonth_median | float64 | 4771 | 99.58 | 20 | 102.0, 73.0, 136.0, 76.0, 132.0, 151.0, 203.0, 178.0, 251.0, 282.0 |
| time_cash_adv_lastmonth_mean | float64 | 4771 | 99.58 | 20 | 102.0, 73.0, 136.0, 76.0, 132.0, 151.0, 203.0, 178.0, 251.0, 282.0 |
| time_cash_adv_days_per_month_mean | float64 | 4771 | 99.58 | 3 | 1.0, 2.6667, 2.5 |
| time_cash_adv_days_per_month_median | float64 | 4771 | 99.58 | 3 | 1.0, 2.0, 2.5 |
| time_cash_adv_days_per_month_max | float64 | 4771 | 99.58 | 3 | 1.0, 5.0, 3.0 |
| time_cash_adv_days_per_month_min | float64 | 4771 | 99.58 | 2 | 1.0, 2.0 |
| time_cash_adv_days_per_month_std | float64 | 4771 | 99.58 | 3 | 0.0, 1.6997, 0.5 |
| time_cash_adv_last_quarter | float64 | 4771 | 99.58 | 4 | 3.0, 2.0, 1.0, 4.0 |
| std_amount_mcc_7995 | float64 | 4757 | 99.29 | 30 | 0.0, 77.7817, 7.0711, 30053.0089, 212.132, 2913.0355, 141.4214, 25.237, 28.8675… |
| std_amount_mcc_4215 | float64 | 4757 | 99.29 | 34 | 1963.6355, 23264.5202, 197.9899, 675.287, 111.7229, 8611.8136, 3957.3956, 608.1… |
| std_amount_mcc_5948 | float64 | 4757 | 99.29 | 33 | 0.0, 8145.8701, 136.1409, 738.2195, 1556.9435, 7525.6529, 1030.2546, 848.6633, … |
| std_amount_mcc_5994 | float64 | 4757 | 99.29 | 34 | 39.3107, 0.0, 22.8348, 2803.8189, 253.1442, 47.6739, 0.0579, 164.0037, 116.4453… |
| std_amount_mcc_5993 | float64 | 4754 | 99.23 | 33 | 0.0, 14.1421, 141.4214, 102.0621, 15.2753, 9.7468, 714.1778, 6023.1509, 973.808… |
| std_amount_mcc_5422 | float64 | 4751 | 99.17 | 40 | 103.7467, 344.4928, 232.9292, 83.8629, 954.5942, 1233.1396, 1740.3656, 88.3883,… |
| std_amount_mcc_5949 | float64 | 4748 | 99.1 | 42 | 0.0, 8764.5886, 7.0711, 734.6839, 465.2763, 1718.6736, 2784.9613, 507.7027, 110… |
| std_amount_mcc_5714 | float64 | 4746 | 99.06 | 44 | 0.0, 226.2742, 248.9016, 121.9469, 19.799, 18650.7708, 1207.831, 56.5685, 397.6… |
| std_amount_mcc_7941 | float64 | 4744 | 99.02 | 39 | 0.0, 707.1068, 282.8427, 300.0, 9727.7068, 20243.7184, 636.3961, 15851.7559, 34… |
| std_amount_mcc_5811 | float64 | 4740 | 98.94 | 50 | 56.5685, 98.2878, 68.0686, 0.7071, 508.1624, 710.6423, 47.697, 1055.7104, 150.1… |
| mean_amount_mcc_5994 | float64 | 4735 | 98.83 | 55 | 60.0, 75.0, 453.6667, 71.0, 4490.0, 431.8905, 142.5, 4190.6685, 308.9585, 199.0 |
| time_cat_lastmonth_gap_mean | float64 | 4735 | 98.83 | 31 | 15.0, 5.0, 11.0, 9.0, 2.0, 1.0, 3.0, 8.0, 6.0, 14.0 |
| time_cat_lastmonth_gap_max | float64 | 4735 | 98.83 | 22 | 15.0, 11.0, 6.0, 9.0, 14.0, 3.0, 2.0, 5.0, 8.0, 1.0 |
| time_cat_lastmonth_gap_min | float64 | 4735 | 98.83 | 20 | 1.0, 3.0, 2.0, 15.0, 6.0, 8.0, 5.0, 11.0, 9.0, 14.0 |
| time_cat_lastmonth_gap_std | float64 | 4735 | 98.83 | 12 | 0.0, 2.5, 0.5, 6.5, 6.4931, 3.5, 4.0277, 3.2998, 4.0, 2.1651 |
| time_cat_lastmonth_gap_p50 | float64 | 4735 | 98.83 | 27 | 15.0, 11.0, 3.0, 5.0, 2.0, 9.0, 1.0, 6.0, 4.0, 5.5 |
| time_cat_lastmonth_gap_p95 | float64 | 4735 | 98.83 | 34 | 15.0, 11.0, 6.0, 3.0, 5.0, 1.0, 9.0, 2.0, 8.0, 14.0 |
| std_amount_mcc_5816 | float64 | 4730 | 98.73 | 49 | 0.0, 332.3402, 1736.2131, 106.066, 296.9162, 1202.0815, 3164.1008, 1804.4528, 4… |
| std_amount_mcc_5441 | float64 | 4730 | 98.73 | 60 | 125.1579, 13.5569, 448.1946, 19.799, 46.5224, 395.2727, 149.9066, 422.1251, 415… |
| std_amount_mcc_5462 | float64 | 4729 | 98.71 | 61 | 219.2031, 79.652, 215.4228, 70.7107, 252.7179, 73.5391, 490.7321, 232.795, 255.… |
| mean_amount_mcc_7995 | float64 | 4728 | 98.69 | 50 | 100.0, 200.0, 300.0, 350.0, 55.0, 811.3333, 3006.8462, 850.0, 700.0, 32017.7211 |
| std_amount_mcc_7991 | float64 | 4728 | 98.69 | 56 | 35.3553, 212.132, 636.3961, 353.5534, 838.6497, 290.7319, 271.2416, 1909.1883, … |
| std_amount_mcc_5631 | float64 | 4722 | 98.56 | 68 | 141.4214, 289.9138, 44.5, 205.7751, 416.2343, 3285.2181, 1697.7634, 1431.1841, … |
| std_amount_mcc_5251 | float64 | 4721 | 98.54 | 68 | 0.0, 1534.4217, 76.3675, 221.0583, 16268.9592, 158.3919, 189.6451, 92.0128, 853… |
| std_amount_mcc_6300 | float64 | 4720 | 98.52 | 68 | 0.0, 9647.1664, 20134.967, 14840.4743, 12530.8966, 2038.5676, 20942.2048, 31097… |
| std_amount_mcc_5611 | float64 | 4720 | 98.52 | 69 | 0.0, 70.7107, 15922.6305, 637.2753, 1773.1887, 4301.5501, 190.9188, 12232.9473,… |
| std_amount_mcc_7399 | float64 | 4717 | 98.46 | 69 | 0.0, 99.3202, 176.7767, 7787.6145, 364.5629, 155.1154, 471.9354, 1484.9242, 149… |
| mean_amount_mcc_9222 | float64 | 4713 | 98.37 | 50 | 3825.0, 299.0, 589.0, 510.0, 290.0, 765.0, 2699.0, 520.0, 2525.0, 420.0 |

(636 more rows not shown)

</details>

### Target distribution

| churn | count | pct |
|---|---|---|
| No | 2645 | 55.21 |
| Yes | 2146 | 44.79 |

### Numeric features

<details>
<summary>Show the table (691 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| n_transactions | 4791 | 98.7769 | 77.4164 | 1 | 512 |
| amount_sum | 4791 | 528616 | 614877 | 0 | 8.7996e+06 |
| amount_mean | 4790 | 10715.3 | 21522.8 | 5.495 | 718170 |
| amount_std | 4762 | 16161.6 | 20409.9 | 0 | 309214 |
| count_trx_POS | 4791 | 84.0044 | 71.4311 | 1 | 457 |
| count_trx_DEPOSIT | 4791 | 4.33145 | 6.80101 | 0 | 75 |
| count_trx_WD_ATM_ROS | 4791 | 3.76915 | 7.75664 | 0 | 194 |
| count_trx_WD_ATM_PARTNER | 4791 | 1.99374 | 4.66036 | 0 | 67 |
| count_trx_C2C_IN | 4791 | 1.45439 | 5.28471 | 0 | 220 |
| count_trx_WD_ATM_OTHER | 4791 | 1.40388 | 4.25962 | 0 | 101 |
| count_trx_C2C_OUT | 4791 | 1.0215 | 3.12865 | 0 | 52 |
| count_trx_BACK_TRX | 4791 | 0.546233 | 1.2343 | 0 | 17 |
| count_trx_CAT | 4791 | 0.245669 | 1.36385 | 0 | 32 |
| count_trx_CASH_ADV | 4791 | 0.00647047 | 0.14932 | 0 | 8 |
| mean_amount_trx_POS | 4790 | 5068.78 | 21374.1 | 2.78 | 1e+06 |
| mean_amount_trx_DEPOSIT | 2782 | 26676.4 | 24788.2 | 10 | 295000 |
| mean_amount_trx_WD_ATM_ROS | 2641 | 30049.6 | 38111.8 | 100 | 236100 |
| mean_amount_trx_WD_ATM_PARTNER | 1695 | 29234.8 | 42799 | 100 | 400000 |
| mean_amount_trx_C2C_IN | 1558 | 14679.1 | 24368.7 | 0.5 | 437009 |
| mean_amount_trx_WD_ATM_OTHER | 1138 | 7084.69 | 12875.2 | 100 | 200000 |
| mean_amount_trx_C2C_OUT | 1161 | 15370.8 | 22153.5 | 1.94 | 300000 |
| mean_amount_trx_BACK_TRX | 1397 | 7649.49 | 24797.9 | 0.93 | 430000 |
| mean_amount_trx_CAT | 388 | 14715.9 | 52955.4 | 0.04 | 511625 |
| mean_amount_trx_CASH_ADV | 18 | 23880.5 | 37140.7 | 170.766 | 150000 |
| std_amount_trx_POS | 4633 | 6512.9 | 10666.2 | 0 | 287585 |
| std_amount_trx_DEPOSIT | 2383 | 18599.8 | 16548.9 | 0 | 185969 |
| std_amount_trx_WD_ATM_ROS | 1973 | 24036.6 | 25946 | 0 | 137532 |
| std_amount_trx_WD_ATM_PARTNER | 1264 | 23717.5 | 32095.3 | 0 | 230940 |
| std_amount_trx_C2C_IN | 960 | 12090.7 | 15746.2 | 0 | 169706 |
| std_amount_trx_WD_ATM_OTHER | 806 | 5144.13 | 9237.89 | 0 | 94873.6 |
| std_amount_trx_C2C_OUT | 791 | 12719.5 | 19243.6 | 0 | 220046 |
| std_amount_trx_BACK_TRX | 561 | 4636.07 | 9679.24 | 0 | 95475.5 |
| std_amount_trx_CAT | 196 | 20091.3 | 75134.7 | 0 | 636396 |
| count_currency_810 | 4791 | 96.2488 | 76.7197 | 0 | 512 |
| count_currency_978 | 4791 | 1.09476 | 5.35696 | 0 | 162 |
| count_currency_840 | 4791 | 0.391776 | 4.34224 | 0 | 202 |
| count_currency_other | 4791 | 1.04154 | 5.05078 | 0 | 107 |
| mean_amount_currency_810 | 4755 | 10600.7 | 21459.2 | 5.495 | 718170 |
| mean_amount_currency_978 | 582 | 11919.6 | 22559.7 | 63.7852 | 240381 |
| mean_amount_currency_840 | 320 | 11649.4 | 26496.6 | 33.5122 | 236100 |
| mean_amount_currency_other | 419 | 6095.58 | 13823.9 | 17.9513 | 176641 |
| std_amount_currency_810 | 4715 | 16072.5 | 20377.9 | 0 | 309214 |
| std_amount_currency_978 | 436 | 8685.3 | 14539.7 | 0 | 140669 |
| std_amount_currency_840 | 172 | 8692.75 | 17881.7 | 0 | 172936 |
| std_amount_currency_other | 318 | 4344.64 | 8205.32 | 0 | 72545.9 |
| count_mcc_5411 | 4791 | 24.7115 | 26.9588 | 0 | 264 |
| count_mcc_6011 | 4791 | 10.8668 | 12.2085 | 0 | 194 |
| count_mcc_5814 | 4791 | 8.23231 | 15.3954 | 0 | 158 |
| count_mcc_5812 | 4791 | 5.99854 | 10.9944 | 0 | 153 |
| count_mcc_5499 | 4791 | 5.51972 | 11.0932 | 0 | 175 |
| count_mcc_5541 | 4791 | 4.02025 | 6.48691 | 0 | 81 |
| count_mcc_5912 | 4791 | 3.75976 | 5.50173 | 0 | 141 |
| count_mcc_5999 | 4791 | 2.61282 | 5.22358 | 0 | 94 |
| count_mcc_6012 | 4791 | 1.91275 | 5.03598 | 0 | 219 |
| count_mcc_5921 | 4791 | 1.71426 | 5.10536 | 0 | 88 |
| count_mcc_5331 | 4791 | 1.55813 | 3.606 | 0 | 55 |
| count_mcc_4121 | 4791 | 1.21645 | 7.79249 | 0 | 213 |
| count_mcc_5211 | 4791 | 1.28887 | 4.11698 | 0 | 67 |
| count_mcc_4829 | 4791 | 1.28658 | 4.73387 | 0 | 151 |
| count_mcc_5691 | 4791 | 1.04112 | 1.91003 | 0 | 25 |

(631 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (22 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| channel_type | 1 | type1 | 3216 | 67.13 |
| channel_type | 2 | type2 | 1397 | 29.16 |
| channel_type | 3 | type5 | 56 | 1.17 |
| channel_type | 4 | type4 | 53 | 1.11 |
| channel_type | 5 | type3 | 46 | 0.96 |
| churn | 1 | No | 2645 | 55.21 |
| churn | 2 | Yes | 2146 | 44.79 |
| first_transaction | 1 | 2016-12-01 00:00:00 | 63 | 1.31 |
| first_transaction | 2 | 2017-06-01 00:00:00 | 55 | 1.15 |
| first_transaction | 3 | 2016-11-01 00:00:00 | 46 | 0.96 |
| first_transaction | 4 | 2016-12-23 00:00:00 | 41 | 0.86 |
| first_transaction | 5 | 2016-12-28 00:00:00 | 40 | 0.83 |
| last_transaction | 1 | 2017-02-28 00:00:00 | 64 | 1.34 |
| last_transaction | 2 | 2017-01-31 00:00:00 | 57 | 1.19 |
| last_transaction | 3 | 2017-06-30 00:00:00 | 52 | 1.09 |
| last_transaction | 4 | 2017-02-22 00:00:00 | 43 | 0.9 |
| last_transaction | 5 | 2017-02-27 00:00:00 | 43 | 0.9 |
| period_end | 1 | 2017-03-01 00:00:00 | 54 | 1.13 |
| period_end | 2 | 2017-09-01 00:00:00 | 50 | 1.04 |
| period_end | 3 | 2017-02-28 00:00:00 | 48 | 1 |
| period_end | 4 | 2017-02-01 00:00:00 | 44 | 0.92 |
| period_end | 5 | 2017-03-28 00:00:00 | 42 | 0.88 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-5a1f-7ab0-be24-4a95189958b6 |
| checksum | v2:3578a8d6d237017f8a1711e4f02035aafe0c79b199931f32bb05f481a6ffa309 |
| built_at | 2026-12-14T03:09:02+00:00 |
| path | rosbank1/01a27286-5a1f-7ab0-be24-4a95189958b6 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
