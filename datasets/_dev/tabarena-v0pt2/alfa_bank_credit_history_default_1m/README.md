---
report_format: data-foundry-report-v2
unique_name: alfa_bank_credit_history_default_1m
container_format: 2
checksum: v2:7b443f79a27b70c05ae26b466d7daf220c855c6d95157c1a931fb1873f29003e
build: null
build_stale: false
data:
  n_rows: 2628867
  n_features: 417
  dtypes:
    category: 1
    int64: 1
    uint8: 417
  n_test_dataset_rows: null
task:
  target: default
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: default
  time_on: time_index
  time_unit: null  # none: an application id has no calendar; this README was built with a placeholder unit until the train sampler for a row order exists (data-foundry #191)
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 250000
  time_horizon_unit: steps
  time_gap: 720000
  time_gap_unit: steps
  reason: 'A scoring model is refit on the applications so far and used on the next
    ones (SPLIT-11). The competition trained on 3,000,000 applications and tested
    on the next 500,000 (ids 3,000,000-3,499,999 in test_target.csv), whose labels
    are not public, so we cut the labelled applications by their stated order (SPLIT-12,
    SPLIT-19). The window is a count of applications because the data has no dates;
    the competition speaks of "M months" of training and "the following K months"
    of test. From the payment records of products open in two linked reports of one
    client, 100,000 applications span about 0.7 to 0.85 months, so the 3,000,000 applications
    cover about two years; the newest 150,000 are dropped (curation_comments, "Cut
    at the release end").

    Windows of 250,000 applications (about 2 months), the newest three of the 2,850,000
    kept (ids 2,100,000-2,849,999), each trained on the applications up to 720,000
    before its start (about 6 months; the curator''s choice of the horizon, 2026-12-03).
    The gap follows the label''s delay (SPLIT-10): a default shows months after the
    loan is issued, and among clients who came back the earlier loan''s default rate
    falls from 3.06% at 1-2 months to 0.54% at 6-8 and 0.10% at 9-12 months, as a
    client whose default shows gets no new loan; so 6 months is about when almost
    every default of the training loans is known. The gap leaves ids 1,880,000-2,099,999
    in no training side and no test window. A gap costs untuned LightGBM 0.002 to
    0.007 ROC AUC at equal training size, measured on windows of 500,000: what the
    immature newest labels add, together with the cost of older data.

    Each training side leaves out the applications linked to an application of the
    test window (curation_comments, "Repeat clients"; 3,577, 2,527 and 2,184, newest
    window first): their default flags were most likely not known when the test applications
    were made (SPLIT-9). No row is filtered by its target. The training sides hold
    65.8%, 57.1% and 48.3% of the 2,850,000 applications. The oldest window under
    SPLIT-14''s floor of half is the curator''s exception (2026-12-04, review issue
    8, B): the cut of the newest 150,000 moved the windows back. Fewer than three
    windows are not allowed (SPLIT-14), and no later layout exists, as the windows
    already end at the newest kept application; smaller windows of 200,000 would keep
    the floor (67.6%, 60.6% and 53.6%) but change the window size decided with the
    horizon.

    Protocol: each test application is predicted from the training side and its own
    features only; a later application of the same client, in a later window or later
    in the same one, may list the test application''s loan with its payment record
    and carry its outcome in its own default (curation_comments, "Protocol"; LEAK-9).'
  n_train:
    min: 1377816
    max: 1876423
  n_test:
    min: 250000
    max: 250000
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: null  # pending the row-order sampler (data-foundry #191): the newest N rows or random rows
    unit: rows
    stratify_on: default
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_feature_rare_rate_shift
  accepted:
    splits_train_under_half: The oldest window (ids 2,100,000-2,349,999) trains on
      1,377,816 of the 2,850,000 applications, 48.3%, after the cut of the newest
      150,000 (review issue 8, B) moved the windows back; windows of 250,000 and the
      gap of 720,000 stay as decided with the horizon, so the curator accepts it as
      the exception for the floor (2026-12-04).
    task_label_time_gap: '`time_index` is the application id and dates the application,
      the prediction point, not the moment the default became known; it is declared
      `time_of="label"` only so that it orders and splits the rows and is no model
      input, as a running id that only extrapolates (Andrej, 2026-12-03). The gap
      of 720,000 applications (about 6 months) is the default''s own delay, which
      the id cannot show: each window trains only on loans whose default had time
      to show (SPLIT-10; review horizon, Andrej, 2026-12-03).'
    dataset_constant_column: '`pre_loans3060__4` is 0 in every shipped row: its only
      non-zero application, 2,004,475, lies in ids 1,880,000-2,099,999, which no window
      trains or tests on (the newest trains below 1,880,000, the oldest tests from
      2,100,000), so it leaves the container with them. The column is kept as the
      organiser''s encoding made it, as a column constant once rows in no split leave
      (Andrej, 2026-12-12, review issue 8).'
decisions:
- Training sides without the earlier applications of the test window's clients
- The newest 150,000 applications dropped (ids from 2,850,000)
---

# alfa_bank_credit_history_default_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `default`, scored with `roc_auc` on temporal splits by `time_index` (one step is a day). 2,628,867 rows and 417 features. Source: Other (2022).

Not built yet. The current definition gives checksum `v2:7b443f79a27b70c05ae26b466d7daf220c855c6d95157c1a931fb1873f29003e`.

## In brief

**Question.** Will an applicant default on the loan the bank issues, judged from the credit-bureau history?

**Use case.** When a client applies for a loan, Alfa-Bank scores the applicant from the credit-bureau report, the past credit products with their limits, balances and late payments, to decide whether to issue it.

**One row.** One loan application with a label, that is a loan the bank issued (the oldest 2,850,000 of the competition's 3,000,000 training applications), with the client's bureau history up to the application.

**Predicted.** Whether the client defaulted on the loan (3.6% did); the source states no horizon.

**Known at prediction time.** The number of past credit products and, for each coded field of a product, how many products carry each code (417 counts); the amounts and day counts arrive cut into intervals numbered at random.

**What the test data stands for.** Each test window is 250,000 consecutive applications (about 2 months); training is the applications up to 720,000 before it (about 6 months, by when a loan's default has shown), without other applications of the window's clients, of which a benchmark fits on a million.

**Our changes to the source.** We count the codes of each application's products as the organisers' baseline did, split the labelled applications by their order, as the test labels are not public, drop the newest 150,000, whose default rate falls below any earlier period, leave a gap for the default to show, and remove linked earlier applications.

> **Use case fit: approximate (a stand-in with a known gap).** The bureau report is the bank's real input at application, but the values are cut into intervals numbered at random, there are no dates, and a default has no stated horizon, so the gap of about 6 months is estimated from the data.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/alfa_bank_credit_history_default.md`](../../../../curation/records/alfa_bank_credit_history_default.md)
- The original source: <https://ods.ai/competitions/dl-fintech-bki>

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/alfa_bank_credit_history_default/`. To get them:

```text
The organiser's files on the competition's data tab (https://ods.ai/competitions/dl-fintech-bki/data), downloadable without a login (checked 2026-11-09). We download the labelled training files; the test labels were never released.

mkdir -p local-data-warehouse/alfa_bank_credit_history_default && cd local-data-warehouse/alfa_bank_credit_history_default
wget https://storage.yandexcloud.net/ds-ods/files/materials/3c36dbad/train_target.csv
wget https://storage.yandexcloud.net/ds-ods/files/materials/f020b5d6/train_data.zip
wget https://storage.yandexcloud.net/ds-ods/files/materials/12a02f6d/description.xlsx
unzip train_data.zip && rm train_data.zip

This gives train_target.csv (28,888,898 bytes, sha256 9aa12a8e...7df9), description.xlsx and the 12 files train_data/train_data_<0-11>.pq (403,391,940 bytes; 26,162,717 product rows of 3,000,000 applications). Fallback: the Hugging Face copy pytorch-lifestream/alfa-scoring-bki (same row counts, 2026-11-08). `_prepare_raw_files` counts the codes per application once into application_features.parquet.
```

On first use, `_prepare_raw_files` writes `application_features.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/alfa_bank_credit_history_default_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/alfa_bank_credit_history_default_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://ods.ai/competitions/dl-fintech-bki |
| year | 2022 |
| domain | finance |
| license | Competition rules (Data Fest 2022 rules, 6.1.5 and 6.1.9): participants must not reproduce, publish or pass on the data without the organiser's consent. The organiser still hosts the files without a login on ODS.ai; the later Hugging Face copy mllab/alfa_bki (2023) is labelled CC BY 4.0 by its uploader |
| data_tags | Non-IID, Temporal, Anonymized |
| reference | AlfaBank2022CreditHistories |
| rows x columns | 2,628,867 x 419 |
| task.target | default |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | default |
| task.time_on | time_index |
| task.time_unit | none (an application id has no calendar; sampler pending, data-foundry #191) |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | ROC AUC |
| reference | https://ods.ai/competitions/dl-fintech-bki (Проверка решений: 'Метрика соревнования – ROC AUC'; scored on the private part of the test set) |
| definition | ROC AUC of the default flag per application |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime</summary>

- categorical (1): `default`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{AlfaBank2022CreditHistories,
  author = {{Alfa-Bank} and {Open Data Science}},
  title  = {Data Fest 2022: Credit Scoring Competition on Credit History Data},
  year   = {2022},
  howpublished = {\url{https://ods.ai/competitions/dl-fintech-bki}},
  note   = {Data science competition on ODS.ai, 4 June to 31 July 2022; baselines at https://github.com/SmirnovValeriy/dl-fintech-bki}
}
```

</details>

## Sample rows

The first 5 of 2,628,867 rows of the final frame (the oldest rows: the frame is sorted by `time_index`); 12 of 419 columns, the target first. Cells are cut at 40 characters.

| default | time_index | n_products | pre_since_opened__0 | pre_since_opened__1 | pre_since_opened__2 | pre_since_opened__3 | pre_since_opened__4 | pre_since_opened__5 | pre_since_opened__6 | pre_since_opened__7 | pre_since_opened__8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 0 | 10 | 0 | 1 | 1 | 1 | 1 | 2 | 0 | 1 | 0 |
| No | 1 | 14 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |
| No | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| No | 3 | 15 | 0 | 3 | 1 | 0 | 2 | 1 | 3 | 0 | 0 |
| No | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Curation notes

We start with train_target.csv and the 12 product files train_data/train_data_*.pq of the Data Fest 2022 credit-history competition (Alfa-Bank with ODS.ai), from the organiser's files on ODS.ai.

- Prediction point: a client applies for a loan. The bank knows the client's credit-bureau history "up to the moment of the application" (organisers' baseline notebook: "кредитной истории клиента до момента подачи заявки на новый кредит"); every day count of a product runs to the "date of data collection", which is that moment. The loan applied for is not in its own history: only 23% of applications have their newest product in the most recent opening interval (the order of the intervals recovered from `rn`, in the note on the rules below), where a later report would put it for all of them (LEAK-10). The target `default` is the source's `flag`, "1 - факт ухода клиента в дефолт" (1: the client defaulted on the loan), with no horizon stated; 106,442 of 3,000,000 applications (3.55%).
- Features: the source is a sequence of credit products per application (8.7 on average, 1 to 58), each with 59 coded fields. We count, per application, the products with each code of each field (`{field}__{code}`, 419 counts, 416 after the drop below), as the organisers' boosting baseline did (CV ROC AUC 0.763, about 0.795 on the public test; https://github.com/SmirnovValeriy/dl-fintech-bki, gb_baseline), and add the number of products (`n_products`). No top solution is published (searched the ODS page, GitHub and Habr, 2026-11-09); the best private score was 0.783 ROC AUC. Counts stay numeric (CLEAN-14: an aggregate over a history). The counts are a bag of codes: they lose the order of the products and how recent each one is, which the sequence models of the competition used, so scores stay below theirs (untuned LightGBM 0.73 ROC AUC on our windows against 0.783 best private on the sequences; CLEAN-19).
- Encoding: the organisers cut every amount, day count and ratio into intervals and numbered the intervals at random, and recoded every categorical field to random integers (description of the fields, data tab), so the codes carry no order and no field can be put back on its scale; we keep them as published (`Anonymized`). The fields themselves are documented: days since opening and to the planned and actual closing, limit, next payment, outstanding and overdue amounts, cost of credit, late-payment counts by bucket, utilisation ratios, 25 monthly payment statuses, the client's relation to the product, its status, currency and type.
- Potential leak, kept on purpose: the organisers' intervals were cut before release, over data that likely held the test applications too (the counts per interval of `pre_loans_credit_limit` are near even, 18 of 20 between 1.0M and 1.5M of 26.2M products, as quantile intervals give). A label-free transform over all rows is a weak leak (LEAK-30); the cut points are not published, so it cannot be undone.
- Real, not generated (PROV-3, SEL-16): the competition rules call the data "fictitious credit histories" of a "fictitious client" (rules 3.3, the only use of the word), while the competition page calls them carefully anonymised data of Alfa-Bank's clients ("Все публикуемые данные тщательно анонимизированы") and the mllab/alfa_bki card says they come "from the real data source of credit history bureaus". We read "fictitious" as the rules' legal wording for depersonalised records (curator, 2026-12-03), on these tests over all rows; each control is the same statistic with the products shuffled across applications or each field shuffled on its own (independent marginals):
  - The same client's report read again: 61,961 pairs of applications (103,519 applications) where a history of 6 or more products, read on the fields that do not change between reports, is the start of a later application's history; 0 in both controls (124,138 pairs at 3 or more products, against 369 with the products shuffled).
  - Time runs one way: a shared product's "days since opening" interval is older in the later report in 53.7% of cases, the same in 46.3% and younger in 0.09%; the months between the two reports (growth of the payment record of products open in both) rise with the id distance (median 1 month at 50,000-200,000 ids apart, 3 at 300,000-500,000, 6 at 750,000-1,000,000; Spearman 0.46 over 59,815 pairs).
  - The payment-status strings of shared products agree with the later report's at a median of 0.977 (76.1% of pairs at 0.95 or more), against 0.608 for an unrelated later application; only the moving fields change between reports (outstanding amount on 8.9%, status on 6.5% of shared products).
  - Structure within a product: the months without a payment record form one block, the months before opening, on 97.5% of the products with such months (0.09% with the fields independent); a ratio follows its parts (entropy of utilisation given outstanding and limit 0.47 of its own, 1.00 with the fields independent); 75.5% of the products with a 30-60-day delay carry status code 2 in their 25 months (0.18% of those without); 46.1% of product rows are exact copies of another (0.0% with the fields independent). Every `is_zero_*`, `pclose_flag` and `fclose_flag` = 1 falls into a single code of the field it summarises, and `rn` moves `pre_since_opened` one way in 99.53% of 14.8M changes between consecutive products (42% shuffled).
  - A lender's outcomes across rows a generator would draw independently: in linked pairs the later application defaults in 87% to 94% of cases when the earlier one did, against 1.5% to 3.3% when it did not, and the earlier default rate of returning clients falls with the months between the reports (2.35% at 0 months, 3.06% at 1-2, 1.63% at 3-5, 0.54% at 6-8, 0.10% at 9-12), as a client whose default shows gets no new loan. The default rate rises with the bureau risk signals (3.2% with no 90-day delay, 8.6% with three or more; 2.9% to 10.2% with the recency of the newest product; 5.2% for a single product).
  - Not testable: Benford's law and rounding, as every amount arrives as an interval number. The sibling card-transactions competition of Data Fest 2022 links no rules of its own, so its wording cannot settle the word. A real table reworked by noise on single codes cannot be fully excluded, but it would not keep one client's reports consistent across applications and months.
- Time: the data has no dates, but the organiser's description of the fields states the order (description.xlsx, sheet 1, row `id`, re-read 2026-11-09): "Идентификатор заявки. Заявки пронумерованы так, что более поздним заявкам соответствует более поздняя дата." (Application id. The applications are numbered so that a later application has a later date.) Also the 12 files hold consecutive blocks of 250,000 ids. We keep `id` as the time column `time_index` (SPLIT-7, SPLIT-22). It orders and splits the rows and is no model input (curator, 2026-12-03): a running application number lies beyond the training range in every test window, so a model can read it only as "newer than any training row", which cannot generalise. `Temporal(..., time_of="label")` is the API's way to keep a time column out of the inputs; the id dates the application, the prediction point, not the moment the label became known.
- Dropped: `pre_loans_total_overdue` (current overdue debt) has code 1 on one product of the 26,162,717 and code 0 on all others, so its count of code 0 equals `n_products` on every other application; code 0 of `pre_loans_max_overdue_sum` sits on that same product. The three counts go (`ONE_PRODUCT_CODES`). Code 0 is not "no overdue debt": by `is_zero_over2limit`, 7% of products have some, so the organisers' intervals put all values but one into one interval and the field carries nothing as published. Five other codes occur on one product each and stay.
- Repeat clients: there is no client id, but a client's later bureau report lists the same products again, with the newer ones after them. We link two applications when the earlier history, read on the fields that do not change between reports (`STATIC_FIELDS`), is the start of the later one or equals it, over at least 6 products (`client_keys`): 60,048 links join 103,519 applications (3.5%) into 48,841 clients. Over linked pairs the later application defaults in 89.0% of cases when the earlier one did and in 2.0% when it did not, while the earlier one had defaulted in only 47.3% of the later defaults: the earlier flag was most likely set after the later application, so it carries the later application's own outcome (SPLIT-9, as for alfa_battle_2_0_task_2). Each training side leaves out the applications linked to an application of the test window (`exclude_test_entities_on`), 2,184 to 3,577 per window (first decision); in the newest window the 19 test applications whose linked earlier application (at least 720,000 applications before, the gap) defaulted default at 31.6%, the other linked ones at 2.4% and the unlinked ones at 3.5% (on the earlier windows of 500,000 with no gap: 131 at 71.0%, as the closest pairs then sat on both sides). On those earlier windows untuned LightGBM on 1M training rows gained -0.0007 to +0.0019 ROC AUC from the linked rows on the whole window and +0.0024 to +0.0102 on the linked test applications (one draw per window; two draws from one pool differ by 0.0016). Histories under 6 products are not linked, so the filter is partial; at 6 products and more, links at long distance agree less (later default after an earlier one: 53% for pairs over 1,000,000 ids apart, against 91% within 300,000), so some links are chance matches, which only cost training rows.
- Protocol (LEAK-9, an evaluation channel): a client's later application lists the earlier loan again with its payment record, and its own default follows the earlier one, so a later application of the same client in the shipped frame (in a later test window, or later in the same window) can tell a test application's outcome. Measured on the linked applications (`client_keys`, 6 products or more) of the windows of 500,000 of 2026-12-01 (ids 1,500,000-2,499,999), where 1.4% to 2.2% of the test applications had a later one: the later application's new products add +0.08 to +0.10 ROC AUC to the test application's own counts (untuned LightGBM, grouped by client), and the later application's default flag alone ranks the earlier default at 0.96 to 0.97. No shipped column keys a client (the later-rows probe finds no unit), so a model fit on a split's two sides and given each test row alone cannot read it, and the score is honest. The protocol reads only the fold's training side and each test row's own features; no feature or model step may read other test rows or rows outside the split's two sides.
- Cut at the release end: the newest 150,000 applications (ids 2,850,000-2,999,999) are dropped. They default at 2.79% (the newest 75,000 at 2.61%, the next 2.97%), below every earlier period of 75,000 (2.99% to 4.15%; leak probe of 2026-12-01 on 40 periods: z -3.2, the newest 600,000 pooled at z -4.3), the mark of labels not yet set (LEAK-24); the source states no horizon and no dates, and released one extraction. A model trained on the applications before 2,500,000 predicts most of the fall (its mean prediction drops from 3.6% to 2.9-3.1%, the observed minus predicted rate -0.2 to -0.5 points, within that of the blocks from 2,620,000 to 2,740,000), so it may be a change of applicants instead; as neither can be shown, the curator took the safe side, which the size of the data affords (2026-12-04, review issue 8, B; second decision). After the cut the newest blocks of 100,000 default at 3.3% to 3.9%, and the leak probe flags no period (2026-12-04: the newest of 40 periods at z -1.2, the newest 8 pooled at z -2.8).
- Duplicates: the inputs are the counts alone (`time_index` is no input), so 53,699 applications share their counts with another (17,048 profiles, 53,079 of them one-product histories), 12,743 of them in profiles with both labels: natural repeats of coarse codes (LEAK-18), kept; across the split 0.7% to 0.8% of each test window's applications have an exact copy in its training side (0.1% with copies of both labels; leak probe, 2026-12-04). Of the 300 applications with an identical history of 5 or more products (150 pairs), every pair shares its label: the same client's report twice; at 6 products and more they are linked.
- Row budget: every train side holds 1,377,816 to 1,876,423 applications after the gap and the repeat-client filter, over TabArena v0.2's budget of 1M training rows, so the dataset ships as this `_1m` version. Each test window holds 250,000 applications, under the test budget, so none is sampled; the train sides keep every eligible application, and a benchmark sub-samples them (until 2026-12-01 the definition drew a random 1M of all earlier applications itself, in one random order for all windows; the framework no longer lets a `_1m` version build its own split). The sampler needs what one step of the time column counts, and an application id has no calendar: the curator chose a sampler for an order without a calendar (the newest N rows or random rows, declared on the row order; 2026-12-03), which the framework does not have yet, so the definition imports but does not build until it does. No nominal unit is set, as none is true.

## Splits

Expanding-window temporal splits: 3 test window(s) of 250000 rows, walking back from the newest data, newest first; train is all earlier data up to a gap of 720000 rows. Each train side keeps no row of an entity of `client_key` that its window tests. The test windows by `time_index`, as listed: 2600000 to 2849999 (250,000 test, 1,876,423 train rows); 2350000 to 2599999 (250,000 test, 1,627,473 train rows); 2100000 to 2349999 (250,000 test, 1,377,816 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

A scoring model is refit on the applications so far and used on the next ones (SPLIT-11). The competition trained on 3,000,000 applications and tested on the next 500,000 (ids 3,000,000-3,499,999 in test_target.csv), whose labels are not public, so we cut the labelled applications by their stated order (SPLIT-12, SPLIT-19). The window is a count of applications because the data has no dates; the competition speaks of "M months" of training and "the following K months" of test. From the payment records of products open in two linked reports of one client, 100,000 applications span about 0.7 to 0.85 months, so the 3,000,000 applications cover about two years; the newest 150,000 are dropped (curation_comments, "Cut at the release end").
Windows of 250,000 applications (about 2 months), the newest three of the 2,850,000 kept (ids 2,100,000-2,849,999), each trained on the applications up to 720,000 before its start (about 6 months; the curator's choice of the horizon, 2026-12-03). The gap follows the label's delay (SPLIT-10): a default shows months after the loan is issued, and among clients who came back the earlier loan's default rate falls from 3.06% at 1-2 months to 0.54% at 6-8 and 0.10% at 9-12 months, as a client whose default shows gets no new loan; so 6 months is about when almost every default of the training loans is known. The gap leaves ids 1,880,000-2,099,999 in no training side and no test window. A gap costs untuned LightGBM 0.002 to 0.007 ROC AUC at equal training size, measured on windows of 500,000: what the immature newest labels add, together with the cost of older data.
Each training side leaves out the applications linked to an application of the test window (curation_comments, "Repeat clients"; 3,577, 2,527 and 2,184, newest window first): their default flags were most likely not known when the test applications were made (SPLIT-9). No row is filtered by its target. The training sides hold 65.8%, 57.1% and 48.3% of the 2,850,000 applications. The oldest window under SPLIT-14's floor of half is the curator's exception (2026-12-04, review issue 8, B): the cut of the newest 150,000 moved the windows back. Fewer than three windows are not allowed (SPLIT-14), and no later layout exists, as the windows already end at the newest kept application; smaller windows of 200,000 would keep the floor (67.6%, 60.6% and 53.6%) but change the window size decided with the horizon.
Protocol: each test application is predicted from the training side and its own features only; a later application of the same client, in a later window or later in the same one, may list the test application's loan with its payment record and carry its outcome in its own default (curation_comments, "Protocol"; LEAK-9).

3 repeat(s) x 1 fold(s) with seed 4267; train 1,377,816 to 1,876,423 rows, test 250,000 rows. Prediction horizon: 250000 steps. Gap between train and test: 720000 steps. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows. The time column `time_index` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1876423 | 250000 | 0 | 1879999 | 2600000 | 2849999 |
| 1 | 0 | 1627473 | 250000 | 0 | 1629999 | 2350000 | 2599999 |
| 2 | 0 | 1377816 | 250000 | 0 | 1379999 | 2100000 | 2349999 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows alfa_bank_credit_history_default_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2600000 - 2849999 (application ids) | 250000 | 0.714 | Yes 3.6% (about 9,025) | Yes 3.5% (about 66,425) | 0.555 | enc_loans_credit_type__1 (0.55), pre_since_confirmed__17 (0.19), pre_loans_cred… | 147: pre_since_confirmed__15, pre_pterm__5, pre_pterm__10, ... | nan |
| 1 | 2350000 - 2599999 (application ids) | 250000 | 0.619 | Yes 3.3% (about 8,175) | Yes 3.5% (about 57,124) | 0.679 | enc_loans_credit_type__1 (0.68), pre_since_confirmed__3 (0.15), pre_since_opene… | 147: pre_since_confirmed__15, pre_pterm__5, pre_fterm__4, ... | nan |
| 2 | 2100000 - 2349999 (application ids) | 250000 | 0.524 | Yes 3.5% (about 8,638) | Yes 3.6% (about 48,981) | 0.86 | enc_loans_credit_type__1 (0.86), pre_since_confirmed__3 (0.19), pre_since_opene… | 148: pre_since_confirmed__15, pre_pterm__5, pre_fterm__4, ... | nan |

## Decisions

### 1. Training sides without the earlier applications of the test window's clients

A client's earlier application, linked by its bureau history (`client_keys`), carries the later one's outcome: its default flag was most likely set after the later application. Each training side leaves these earlier applications out (`exclude_test_entities_on`, SPLIT-9).

| split | test ids | training applications removed | test applications with a linked earlier one | of them, the earlier one defaulted | their default rate | default rate when it did not | default rate of the other test applications |
|---|---|---|---|---|---|---|---|
| 0 | 2,600,000-2,849,999 | 3577 | 3010 | 19 | 0.316 | 0.0244 | 0.0347 |
| 1 | 2,350,000-2,599,999 | 2527 | 2175 | 21 | 0.333 | 0.0227 | 0.0347 |
| 2 | 2,100,000-2,349,999 | 2184 | 1895 | 9 | 0.111 | 0.0249 | 0.0351 |

### 2. The newest 150,000 applications dropped (ids from 2,850,000)

The newest two periods of 75,000 default at 2.61% and 2.97%, below every earlier period (2.99% to 4.15%), as labels not yet set at the release end would (LEAK-24). A model trained on the earlier applications predicts most of the fall, so it may be a change of applicants; as neither can be shown, the curator dropped them (LABELLED_END; review issue 8, B).

| first id of the period | applications | default rate |
|---|---|---|
| 0 | 75000 | 0.0299 |
| 75000 | 75000 | 0.0323 |
| 150000 | 75000 | 0.0305 |
| 225000 | 75000 | 0.0322 |
| 300000 | 75000 | 0.0323 |
| 375000 | 75000 | 0.0334 |
| 450000 | 75000 | 0.0329 |
| 525000 | 75000 | 0.0361 |
| 600000 | 75000 | 0.0333 |
| 675000 | 75000 | 0.0369 |
| 750000 | 75000 | 0.0356 |
| 825000 | 75000 | 0.0348 |
| 900000 | 75000 | 0.0376 |
| 975000 | 75000 | 0.0412 |
| 1050000 | 75000 | 0.0396 |
| 1125000 | 75000 | 0.0415 |
| 1200000 | 75000 | 0.0391 |
| 1275000 | 75000 | 0.0367 |
| 1350000 | 75000 | 0.0375 |
| 1425000 | 75000 | 0.0376 |
| 1500000 | 75000 | 0.039 |
| 1575000 | 75000 | 0.0382 |
| 1650000 | 75000 | 0.0385 |
| 1725000 | 75000 | 0.0398 |
| 1800000 | 75000 | 0.0369 |
| 1875000 | 75000 | 0.0356 |
| 1950000 | 75000 | 0.0383 |
| 2025000 | 75000 | 0.0386 |
| 2100000 | 75000 | 0.0391 |
| 2175000 | 75000 | 0.0349 |
| 2250000 | 75000 | 0.0324 |
| 2325000 | 75000 | 0.0315 |
| 2400000 | 75000 | 0.0355 |
| 2475000 | 75000 | 0.0351 |
| 2550000 | 75000 | 0.0351 |
| 2625000 | 75000 | 0.032 |
| 2700000 | 75000 | 0.033 |
| 2775000 | 75000 | 0.0389 |
| 2850000 | 75000 | 0.0297 |
| 2925000 | 75000 | 0.0261 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 1,101,495,273 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 1,101,495,273 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_feature_rare_rate_shift`: 18 feature(s) mostly one value whose other values become much rarer or more common in a test window: `pre_pterm__5` (r0f0 0.03% of the train rows other than 0.0, 0.06% of the test rows); `pre_loans5__2` (r0f0 0.10% of the train rows other than 0.0, 0.22% of the test rows); `pre_loans5__5` (r0f0 0.33% of the train rows other than 0.0, 0.53% of the test rows); `pre_loans5__16` (r0f0 0.05% of the train rows other than 0.0, 0.11% of the test rows); `pre_loans530__12` (r0f0 0.06% of the train rows other than 0.0, 0.09% of the test rows); and 13 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_train_under_half`: The oldest window (ids 2,100,000-2,349,999) trains on 1,377,816 of the 2,850,000 applications, 48.3%, after the cut of the newest 150,000 (review issue 8, B) moved the windows back; windows of 250,000 and the gap of 720,000 stay as decided with the horizon, so the curator accepts it as the exception for the floor (2026-12-04).
- `task_label_time_gap`: `time_index` is the application id and dates the application, the prediction point, not the moment the default became known; it is declared `time_of="label"` only so that it orders and splits the rows and is no model input, as a running id that only extrapolates (Andrej, 2026-12-03). The gap of 720,000 applications (about 6 months) is the default's own delay, which the id cannot show: each window trains only on loans whose default had time to show (SPLIT-10; review horizon, Andrej, 2026-12-03).
- `dataset_constant_column`: `pre_loans3060__4` is 0 in every shipped row: its only non-zero application, 2,004,475, lies in ids 1,880,000-2,099,999, which no window trains or tests on (the newest trains below 1,880,000, the oldest tests from 2,100,000), so it leaves the container with them. The column is kept as the organiser's encoding made it, as a column constant once rows in no split leave (Andrej, 2026-12-12, review issue 8).

## Data checks

### Feature summary

<details>
<summary>Show the table (419 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| default | category | 0 | 0 | 2 | No, Yes |
| time_index | int64 | 0 | 0 | 2.62887e+06 | 2638601, 1511023, 266489, 2424017, 664280, 1161189, 2423641, 2731609, 794774, 6… |
| n_products | uint8 | 0 | 0 | 53 | 2, 3, 4, 1, 5, 6, 7, 8, 9, 10 |
| pre_since_opened__0 | uint8 | 0 | 0 | 17 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__1 | uint8 | 0 | 0 | 26 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__2 | uint8 | 0 | 0 | 24 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__3 | uint8 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__4 | uint8 | 0 | 0 | 23 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__5 | uint8 | 0 | 0 | 21 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__6 | uint8 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__7 | uint8 | 0 | 0 | 27 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__8 | uint8 | 0 | 0 | 18 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__9 | uint8 | 0 | 0 | 25 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 10 |
| pre_since_opened__10 | uint8 | 0 | 0 | 16 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__11 | uint8 | 0 | 0 | 24 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__12 | uint8 | 0 | 0 | 39 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__13 | uint8 | 0 | 0 | 17 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__14 | uint8 | 0 | 0 | 16 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__15 | uint8 | 0 | 0 | 17 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__16 | uint8 | 0 | 0 | 21 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__17 | uint8 | 0 | 0 | 24 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__18 | uint8 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_opened__19 | uint8 | 0 | 0 | 26 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__0 | uint8 | 0 | 0 | 26 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__1 | uint8 | 0 | 0 | 23 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__2 | uint8 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__3 | uint8 | 0 | 0 | 24 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__4 | uint8 | 0 | 0 | 18 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__5 | uint8 | 0 | 0 | 29 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__6 | uint8 | 0 | 0 | 23 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__7 | uint8 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__8 | uint8 | 0 | 0 | 23 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__9 | uint8 | 0 | 0 | 33 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__10 | uint8 | 0 | 0 | 24 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__11 | uint8 | 0 | 0 | 21 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__12 | uint8 | 0 | 0 | 20 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__13 | uint8 | 0 | 0 | 25 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__14 | uint8 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__15 | uint8 | 0 | 0 | 4 | 0, 1 |
| pre_since_confirmed__16 | uint8 | 0 | 0 | 20 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_since_confirmed__17 | uint8 | 0 | 0 | 24 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__0 | uint8 | 0 | 0 | 14 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__1 | uint8 | 0 | 0 | 12 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__2 | uint8 | 0 | 0 | 17 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__3 | uint8 | 0 | 0 | 35 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__4 | uint8 | 0 | 0 | 38 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__5 | uint8 | 0 | 0 | 4 | 0, 1, 3, 2 |
| pre_pterm__6 | uint8 | 0 | 0 | 20 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 10 |
| pre_pterm__7 | uint8 | 0 | 0 | 18 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__8 | uint8 | 0 | 0 | 17 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__9 | uint8 | 0 | 0 | 16 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__10 | uint8 | 0 | 0 | 11 | 0, 1, 2, 3, 4, 5, 6, 7, 10 |
| pre_pterm__11 | uint8 | 0 | 0 | 14 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__12 | uint8 | 0 | 0 | 13 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__13 | uint8 | 0 | 0 | 15 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__14 | uint8 | 0 | 0 | 21 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__15 | uint8 | 0 | 0 | 16 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__16 | uint8 | 0 | 0 | 13 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| pre_pterm__17 | uint8 | 0 | 0 | 15 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 10 |
| pre_fterm__0 | uint8 | 0 | 0 | 15 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |

(359 more rows not shown)

</details>

### Target distribution

| default | count | pct |
|---|---|---|
| No | 2534905 | 96.43 |
| Yes | 93962 | 3.57 |

### Numeric features

<details>
<summary>Show the table (418 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| time_index | 262887 | 1.37534e+06 | 838559 | 0 | 2.84998e+06 |
| n_products | 262887 | 8.66048 | 6.15085 | 1 | 50 |
| pre_since_opened__0 | 262887 | 0.518196 | 0.919971 | 0 | 17 |
| pre_since_opened__1 | 262887 | 0.430561 | 0.761633 | 0 | 22 |
| pre_since_opened__2 | 262887 | 0.424422 | 0.755102 | 0 | 16 |
| pre_since_opened__3 | 262887 | 0.396878 | 0.736707 | 0 | 16 |
| pre_since_opened__4 | 262887 | 0.418001 | 0.772917 | 0 | 24 |
| pre_since_opened__5 | 262887 | 0.389951 | 0.737393 | 0 | 23 |
| pre_since_opened__6 | 262887 | 0.520033 | 0.895854 | 0 | 20 |
| pre_since_opened__7 | 262887 | 0.436218 | 0.771686 | 0 | 19 |
| pre_since_opened__8 | 262887 | 0.473839 | 0.973555 | 0 | 16 |
| pre_since_opened__9 | 262887 | 0.433939 | 0.766825 | 0 | 28 |
| pre_since_opened__10 | 262887 | 0.459513 | 0.865824 | 0 | 12 |
| pre_since_opened__11 | 262887 | 0.409339 | 0.746736 | 0 | 16 |
| pre_since_opened__12 | 262887 | 0.326224 | 0.81356 | 0 | 37 |
| pre_since_opened__13 | 262887 | 0.555045 | 0.937531 | 0 | 12 |
| pre_since_opened__14 | 262887 | 0.427967 | 0.842833 | 0 | 14 |
| pre_since_opened__15 | 262887 | 0.383206 | 0.816954 | 0 | 10 |
| pre_since_opened__16 | 262887 | 0.377489 | 0.914167 | 0 | 23 |
| pre_since_opened__17 | 262887 | 0.395638 | 0.741228 | 0 | 26 |
| pre_since_opened__18 | 262887 | 0.47102 | 0.834404 | 0 | 14 |
| pre_since_opened__19 | 262887 | 0.412999 | 0.787156 | 0 | 19 |
| pre_since_confirmed__0 | 262887 | 0.401937 | 0.819738 | 0 | 18 |
| pre_since_confirmed__1 | 262887 | 0.42268 | 0.937995 | 0 | 20 |
| pre_since_confirmed__2 | 262887 | 0.411975 | 0.731418 | 0 | 19 |
| pre_since_confirmed__3 | 262887 | 0.468806 | 0.979531 | 0 | 21 |
| pre_since_confirmed__4 | 262887 | 0.502623 | 0.970589 | 0 | 16 |
| pre_since_confirmed__5 | 262887 | 0.401039 | 0.89909 | 0 | 19 |
| pre_since_confirmed__6 | 262887 | 0.652657 | 1.39123 | 0 | 17 |
| pre_since_confirmed__7 | 262887 | 0.42295 | 0.92793 | 0 | 16 |
| pre_since_confirmed__8 | 262887 | 0.406426 | 0.822227 | 0 | 18 |
| pre_since_confirmed__9 | 262887 | 1.61576 | 2.1386 | 0 | 32 |
| pre_since_confirmed__10 | 262887 | 0.452765 | 0.772368 | 0 | 18 |
| pre_since_confirmed__11 | 262887 | 0.34985 | 0.758301 | 0 | 20 |
| pre_since_confirmed__12 | 262887 | 0.367561 | 0.807769 | 0 | 16 |
| pre_since_confirmed__13 | 262887 | 0.419568 | 0.928606 | 0 | 19 |
| pre_since_confirmed__14 | 262887 | 0.474596 | 0.901648 | 0 | 13 |
| pre_since_confirmed__15 | 262887 | 7.60783e-05 | 0.00872197 | 0 | 1 |
| pre_since_confirmed__16 | 262887 | 0.401267 | 0.71647 | 0 | 19 |
| pre_since_confirmed__17 | 262887 | 0.48794 | 0.9949 | 0 | 26 |
| pre_pterm__0 | 262887 | 0.433574 | 0.722578 | 0 | 11 |
| pre_pterm__1 | 262887 | 0.488651 | 0.80293 | 0 | 9 |
| pre_pterm__2 | 262887 | 0.511087 | 0.875207 | 0 | 15 |
| pre_pterm__3 | 262887 | 0.310521 | 1.12401 | 0 | 32 |
| pre_pterm__4 | 262887 | 1.46004 | 1.81203 | 0 | 35 |
| pre_pterm__5 | 262887 | 0.00028149 | 0.0176591 | 0 | 3 |
| pre_pterm__6 | 262887 | 0.458589 | 0.825051 | 0 | 18 |
| pre_pterm__7 | 262887 | 0.467524 | 0.863346 | 0 | 14 |
| pre_pterm__8 | 262887 | 0.435959 | 0.847343 | 0 | 14 |
| pre_pterm__9 | 262887 | 0.472998 | 0.83555 | 0 | 12 |
| pre_pterm__10 | 262887 | 0.122273 | 0.390296 | 0 | 10 |
| pre_pterm__11 | 262887 | 0.473782 | 0.800898 | 0 | 12 |
| pre_pterm__12 | 262887 | 0.400883 | 0.744093 | 0 | 12 |
| pre_pterm__13 | 262887 | 0.436442 | 0.816745 | 0 | 11 |
| pre_pterm__14 | 262887 | 0.766577 | 1.21584 | 0 | 20 |
| pre_pterm__15 | 262887 | 0.432924 | 0.782073 | 0 | 12 |
| pre_pterm__16 | 262887 | 0.480864 | 0.804799 | 0 | 9 |
| pre_pterm__17 | 262887 | 0.507507 | 0.804102 | 0 | 12 |
| pre_fterm__0 | 262887 | 0.527257 | 0.903566 | 0 | 14 |
| pre_fterm__1 | 262887 | 0.393572 | 0.738383 | 0 | 11 |

(358 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| default | 1 | No | 253415 | 96.4 |
| default | 2 | Yes | 9472 | 3.6 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
