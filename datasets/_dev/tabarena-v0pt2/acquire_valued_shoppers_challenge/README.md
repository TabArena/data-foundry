---
report_format: data-foundry-report-v2
unique_name: acquire_valued_shoppers_challenge
container_format: 2
checksum: v2:157a9a576124d9194939650dbfc1190fd89de7318d3061b18c303ca7716171d9
build:
  uuid: 01a2727d-94c8-7fd4-a073-14c5329e2e98
  checksum: v2:157a9a576124d9194939650dbfc1190fd89de7318d3061b18c303ca7716171d9
  built_at: '2026-12-14T02:59:29+00:00'
  path: acquire_valued_shoppers_challenge/01a2727d-94c8-7fd4-a073-14c5329e2e98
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
  n_rows: 160057
  n_features: 111
  dtypes:
    category: 7
    datetime64[ns]: 1
    float64: 68
    int16: 1
    int8: 2
    uint32: 33
  n_test_dataset_rows: null
task:
  target: target
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: target
  time_on: offerdate
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 4
  n_folds: 1
  random_state: 4267
  time_horizon: 5
  time_horizon_unit: days
  time_gap: 5
  time_gap_unit: days
  reason: 'A model is deployed for 5 days before it is refit (the test window of TabRed):
    four test windows of five days,

    11 to 30 April 2013, each trained on the offers made up to five days before it
    (56% to 69% of the rows).

    Arrival: each shopper is predicted on its offer day (1 March to 30 April 2013),
    from purchases before that day;

    the offers come in waves that run over a week, and the repeat label arrives after
    a period the source does not

    state, final for every row of the release. A repeat purchase is not known within
    days of the offer, so a refit

    at a window''s start does not know the outcomes of the wave it scores; without
    the gap the five newest days add

    ROC AUC 0.061 where a window continues a wave (LightGBM, equal training size).
    The repeat period is not

    published: the gap removes the same-wave outcomes, not every open label. Four
    of the nine windows an IID split

    of this size would get: the data hold 61 days, and with five-day windows and the
    five-day gap the next window

    (6-10 April) would train on 41.4% of the offers (Andrej, 2026-11-19).'
  n_train:
    min: 90387
    max: 110396
  n_test:
    min: 2758
    max: 30305
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Four of the nine windows an IID split of this
      size would get: the data hold 61 days, and with five-day windows and the five-day
      gap the next window (6-10 April) would train on 41.4% of the offers (Andrej,
      2026-11-19).'
decisions: []
---

# acquire_valued_shoppers_challenge

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `target`, scored with `roc_auc` on temporal splits by `offerdate`. 160,057 rows and 111 features. Source: Kaggle (2014).

Built as `01a2727d-94c8-7fd4-a073-14c5329e2e98` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a shopper who gets a discount on a product come back and buy that product again?

**Use case.** A consumer brand, when it offers a shopper a discount on one of its products, wants to know whether the shopper will become a repeat buyer, to aim its offers at shoppers who stay (the competition's framing).

**One row.** One shopper given an offer on one product between 1 March and 30 April 2013 (160,057 shoppers, Kaggle's Acquire Valued Shoppers Challenge, 2014).

**Predicted.** Whether the shopper bought the offered product again after the offer (27.14% did); the period in which a repeat purchase counts is not stated.

**Known at prediction time.** The offer's value and date, the shopper's total spend, and how often, how many and for how much they had bought from the offered product's company, category and brand, in the 3 to 180 days before the offer and overall; not which product it is.

**What the test data stands for.** Four test windows of five days, 11 to 30 April 2013, each trained on the offers from 1 March 2013 until five days before it.

**Our changes to the source.** Following TabReD and a top competition solution, each shopper's purchase records are summarised into one row per shopper and offer.

> **Use case fit: approximate (a stand-in with a known gap).** Everything the model sees is from before the offer, and later offers are tested after a five-day gap that keeps the outcomes of the test window's own offer wave out of training. But the source states no period for the repeat purchase, so in use offers of older waves may still lack their outcome at a refit, while here every training offer comes with its final label.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/acquire_valued_shoppers_challenge.md`](../../../../curation/records/acquire_valued_shoppers_challenge.md)
- The original source: <https://www.kaggle.com/c/acquire-valued-shoppers-challenge>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/acquire_valued_shoppers_challenge/`. To get them:

```text
We start with the data from Kaggle.

kaggle competitions download -c acquire-valued-shoppers-challenge
mkdir -p local-data-warehouse/acquire_valued_shoppers_challenge && mv acquire-valued-shoppers-challenge.zip local-data-warehouse/acquire_valued_shoppers_challenge/ && cd local-data-warehouse/acquire_valued_shoppers_challenge/ && unzip acquire-valued-shoppers-challenge.zip && rm acquire-valued-shoppers-challenge.zip testHistory.csv.gz sampleSubmission.csv.gz
```

On first use, `_prepare_raw_files` writes `merged_input_data.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/acquire_valued_shoppers_challenge   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/acquire_valued_shoppers_challenge   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/c/acquire-valued-shoppers-challenge |
| year | 2014 |
| domain | business & marketing |
| license | Kaggle Competition Rules |
| data_tags | Non-IID, Temporal, Anonymized |
| reference | DMDave2014AcquireValuedShoppersChallenge |
| rows x columns | 160,057 x 112 |
| task.target | target |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | target |
| task.time_on | offerdate |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | Area Under Receiver Operating Characteristic Curve |
| reference | https://www.kaggle.com/competitions/acquire-valued-shoppers-challenge (Kaggle API evaluationMetric) |
| definition | ROC AUC of the probability that a shopper becomes a repeat buyer of the offer |

<details>
<summary>Feature types: 7 categorical, 0 string, 1 datetime</summary>

- categorical (7): `target`, `never_bought_company`, `never_bought_category`, `never_bought_brand`, `has_bought_brand_company_category`, `has_bought_brand_category`, `has_bought_brand_company`
- string (0): none
- datetime (1): `offerdate (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{DMDave2014AcquireValuedShoppersChallenge,
  author = {DMDave and Todd B and Will Cukierski},
  title  = {Acquire Valued Shoppers Challenge},
  year   = {2014},
  howpublished = {\url{https://kaggle.com/competitions/acquire-valued-shoppers-challenge}},
  note   = {Kaggle competition}
}
```

</details>

## Sample rows

The first 5 of 160,057 rows of the final frame (the oldest rows: the frame is sorted by `offerdate`); 12 of 112 columns, the target first. Cells are cut at 40 characters.

| target | total_spend | offervalue | offerdate | day_of_week | day_of_month | day_of_year | has_bought_company | has_bought_company_q | has_bought_company_a | has_bought_category | has_bought_category_q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 1849.54 | 1 | 2013-03-01 00:00:00 | 5 | 1 | 60 | 0 | 0 | 0 | 4 | 4 |
| No | 1013.41 | 1 | 2013-03-01 00:00:00 | 5 | 1 | 60 | 0 | 0 | 0 | 1 | 1 |
| No | 372.86 | 1 | 2013-03-01 00:00:00 | 5 | 1 | 60 | 0 | 0 | 0 | 1 | 1 |
| Yes | 349.81 | 1 | 2013-03-01 00:00:00 | 5 | 1 | 60 | 0 | 0 | 0 | 1 | 1 |
| Yes | 2103.07 | 1 | 2013-03-01 00:00:00 | 5 | 1 | 60 | 0 | 0 | 0 | 1 | 1 |

## Curation notes

We follow the preprocessing from TabRed https://github.com/yandex-research/tabred/tree/main/preprocessing#ecom-offers-acquire-valued-shoppers-by-dmdave (which follows a top solution https://github.com/MLWave/kaggle_acquire-valued-shoppers-challenge).

- The preprocessing by TabRed collapses customer groups into single entries per customer. So we go from grouped-temporal data to only temporal data. Future work could look into a version without preprocessing.
- The target (2026-11-01, CLEAN-25): `target` ships its classes as words (1 is the event). Binary: "Yes" is the
  event, the class that sorts second, so it is the metrics' positive class.
- Purchase history before the offer: the aggregation does not filter by date, but no purchase after the offer
  reaches the features (the 0.6% of shoppers who bought the offer's brand in the 3 days before it repeat at
  42.6%, those of the 7 and 14 days at 40%; checked 2026-11-06 on the shipped rows).

## Splits

Expanding-window temporal splits: 4 test window(s) of 5 days, walking back from the newest data, newest first; train is all earlier data up to a gap of 5 days. The test windows by `offerdate`, as listed: 2013-04-26 to 2013-04-30 (19,356 test, 110,396 train rows); 2013-04-21 to 2013-04-25 (30,305 test, 105,052 train rows); 2013-04-16 to 2013-04-20 (5,344 test, 102,294 train rows); 2013-04-11 to 2013-04-15 (2,758 test, 90,387 train rows).

A model is deployed for 5 days before it is refit (the test window of TabRed): four test windows of five days,
11 to 30 April 2013, each trained on the offers made up to five days before it (56% to 69% of the rows).
Arrival: each shopper is predicted on its offer day (1 March to 30 April 2013), from purchases before that day;
the offers come in waves that run over a week, and the repeat label arrives after a period the source does not
state, final for every row of the release. A repeat purchase is not known within days of the offer, so a refit
at a window's start does not know the outcomes of the wave it scores; without the gap the five newest days add
ROC AUC 0.061 where a window continues a wave (LightGBM, equal training size). The repeat period is not
published: the gap removes the same-wave outcomes, not every open label. Four of the nine windows an IID split
of this size would get: the data hold 61 days, and with five-day windows and the five-day gap the next window
(6-10 April) would train on 41.4% of the offers (Andrej, 2026-11-19).

4 repeat(s) x 1 fold(s) with seed 4267; train 90,387 to 110,396 rows, test 2,758 to 30,305 rows. Prediction horizon: 5 days. Gap between train and test: 5 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 110396 | 19356 | 2013-03-01 00:00:00 | 2013-04-20 00:00:00 | 2013-04-26 00:00:00 | 2013-04-30 00:00:00 |
| 1 | 0 | 105052 | 30305 | 2013-03-01 00:00:00 | 2013-04-15 00:00:00 | 2013-04-21 00:00:00 | 2013-04-25 00:00:00 |
| 2 | 0 | 102294 | 5344 | 2013-03-01 00:00:00 | 2013-04-10 00:00:00 | 2013-04-16 00:00:00 | 2013-04-20 00:00:00 |
| 3 | 0 | 90387 | 2758 | 2013-03-01 00:00:00 | 2013-04-05 00:00:00 | 2013-04-11 00:00:00 | 2013-04-15 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows acquire_valued_shoppers_challenge`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Apr 2013 | Mon, Tue, Fri, Sat, Sun | 19356 | 0.69 | Yes 36.1% (about 6,986) | Yes 23.0% (about 25,430) | 8.071 | day_of_year (8.07), day_of_month (5.60), offervalue (3.88) | 27: has_bought_company_3, has_bought_company_q_3, has_bought_company_a_3, ... | 0 |
| 1 | Apr 2013 | Mon, Tue, Wed, Thu, Sun | 30305 | 0.656 | Yes 36.6% (about 11,090) | Yes 23.0% (about 24,146) | 7.75 | day_of_year (7.75), day_of_month (7.52), day_of_week (1.56) | 27: has_bought_company_3, has_bought_company_q_3, has_bought_company_a_3, ... | 0 |
| 2 | Apr 2013 | Tue, Wed, Thu, Fri, Sat | 5344 | 0.639 | Yes 21.5% (about 1,150) | Yes 23.2% (about 23,707) | 8.884 | day_of_month (8.88), day_of_year (8.12), day_of_week (1.60) | 27: has_bought_company_3, has_bought_company_q_3, has_bought_company_a_3, ... | 0 |
| 3 | Apr 2013 | Mon, Thu, Fri, Sat, Sun | 2758 | 0.565 | Yes 29.7% (about 819) | Yes 22.6% (about 20,409) | 7.597 | day_of_year (7.60), day_of_month (6.80), offervalue (4.98) | 27: has_bought_company_3, has_bought_company_q_3, has_bought_company_a_3, ... | 0 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 23 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 7 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_feature_rare_rate_shift`: 27 feature(s) mostly one value whose other values become much rarer or more common in a test window: `has_bought_company_3` (r0f0 0.54% of the train rows other than 0.0, 0.06% of the test rows); `has_bought_company_q_3` (r0f0 0.54% of the train rows other than 0.0, 0.06% of the test rows); `has_bought_company_a_3` (r0f0 0.54% of the train rows other than 0.0, 0.06% of the test rows); `has_bought_category_3` (r0f0 0.53% of the train rows other than 0.0, 0.09% of the test rows); `has_bought_category_q_3` (r0f0 0.52% of the train rows other than 0.0, 0.09% of the test rows); and 22 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Four of the nine windows an IID split of this size would get: the data hold 61 days, and with five-day windows and the five-day gap the next window (6-10 April) would train on 41.4% of the offers (Andrej, 2026-11-19).

## Data checks

### Feature summary

<details>
<summary>Show the table (112 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| target | category | 0 | 0 | 2 | No, Yes |
| never_bought_company | category | 0 | 0 | 2 | 0.0, 1.0 |
| never_bought_category | category | 0 | 0 | 2 | 0.0, 1.0 |
| never_bought_brand | category | 0 | 0 | 2 | 1.0, 0.0 |
| has_bought_brand_company_category | category | 0 | 0 | 2 | 0.0, 1.0 |
| has_bought_brand_category | category | 0 | 0 | 2 | 0.0, 1.0 |
| has_bought_brand_company | category | 0 | 0 | 2 | 0.0, 1.0 |
| offerdate | datetime64\[ns\] | 0 | 0 | 56 | 2013-03-25 00:00:00, 2013-03-26 00:00:00, 2013-04-24 00:00:00, 2013-03-27 00:00… |
| total_spend | float64 | 0 | 0 | 147140 | 712.46, 3164.14, 2974.93, 4347.78, 1191.5, 3755.49, 2919.63, 936.96, 935.33, 51… |
| offervalue | float64 | 0 | 0 | 6 | 1.0, 0.75, 2.0, 1.5, 1.25, 3.0 |
| has_bought_company_q | float64 | 0 | 0 | 284 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_company_a | float64 | 0 | 0 | 14128 | 0.0, 2.0, 2.99, 1.0, 3.99, 3.0, 4.0, 4.99, 5.0, 1.99 |
| has_bought_category_q | float64 | 0 | 0 | 365 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_category_a | float64 | 0 | 0 | 20163 | 0.0, 2.99, 3.99, 1.99, 3.49, 4.99, 2.49, 2.79, 5.98, 5.99 |
| has_bought_brand_q | float64 | 0 | 0 | 227 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_brand_a | float64 | 0 | 0 | 12964 | 0.0, 3.99, 2.99, 3.49, 4.29, 3.0, 4.99, 4.5, 5.99, 5.0 |
| has_bought_company_q_3 | float64 | 0 | 0 | 25 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 8.0, 6.0, 7.0, 10.0 |
| has_bought_company_a_3 | float64 | 0 | 0 | 327 | 0.0, 3.99, 4.99, 3.0, 2.99, 3.49, 4.0, 1.0, 4.49, 5.99 |
| has_bought_category_q_3 | float64 | 0 | 0 | 25 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 10.0, 8.0 |
| has_bought_category_a_3 | float64 | 0 | 0 | 369 | 0.0, 2.99, 4.99, 3.99, 2.5, 3.49, 5.99, 5.0, 3.69, 1.99 |
| has_bought_brand_q_3 | float64 | 0 | 0 | 23 | 0.0, 1.0, 2.0, 3.0, 4.0, 6.0, 5.0, 7.0, 8.0, 10.0 |
| has_bought_brand_a_3 | float64 | 0 | 0 | 279 | 0.0, 3.99, 2.99, 3.49, 5.0, 4.99, 3.0, 2.5, 4.29, 4.49 |
| has_bought_company_q_7 | float64 | 0 | 0 | 39 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| has_bought_company_a_7 | float64 | 0 | 0 | 855 | 0.0, 3.99, 4.99, 2.99, 3.0, 3.49, 2.0, 4.0, 1.99, 1.0 |
| has_bought_category_q_7 | float64 | 0 | 0 | 41 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| has_bought_category_a_7 | float64 | 0 | 0 | 890 | 0.0, 4.99, 2.99, 3.99, 3.69, 3.49, 2.5, 5.99, 2.79, 3.0 |
| has_bought_brand_q_7 | float64 | 0 | 0 | 37 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_brand_a_7 | float64 | 0 | 0 | 682 | 0.0, 3.99, 2.99, 3.49, 4.99, 3.0, 5.0, 2.5, 4.29, 3.79 |
| has_bought_company_q_14 | float64 | 0 | 0 | 55 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| has_bought_company_a_14 | float64 | 0 | 0 | 1615 | 0.0, 3.99, 2.99, 4.99, 3.0, 2.0, 4.29, 3.49, 4.0, 1.99 |
| has_bought_category_q_14 | float64 | 0 | 0 | 58 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_category_a_14 | float64 | 0 | 0 | 1776 | 0.0, 4.99, 2.99, 3.99, 3.69, 3.49, 2.79, 5.99, 1.99, 2.5 |
| has_bought_brand_q_14 | float64 | 0 | 0 | 53 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_brand_a_14 | float64 | 0 | 0 | 1250 | 0.0, 3.99, 2.99, 3.49, 4.29, 4.99, 2.5, 3.0, 5.0, 1.99 |
| has_bought_company_q_21 | float64 | 0 | 0 | 66 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 7.0, 10.0 |
| has_bought_company_a_21 | float64 | 0 | 0 | 2268 | 0.0, 3.99, 2.99, 4.29, 2.0, 4.99, 3.0, 3.49, 4.0, 1.99 |
| has_bought_category_q_21 | float64 | 0 | 0 | 77 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_category_a_21 | float64 | 0 | 0 | 2687 | 0.0, 4.99, 2.99, 3.99, 3.69, 3.49, 5.99, 1.99, 2.5, 2.79 |
| has_bought_brand_q_21 | float64 | 0 | 0 | 59 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 7.0, 9.0 |
| has_bought_brand_a_21 | float64 | 0 | 0 | 1726 | 0.0, 3.99, 2.99, 4.29, 3.49, 2.5, 4.99, 5.0, 1.99, 3.0 |
| has_bought_company_q_28 | float64 | 0 | 0 | 75 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| has_bought_company_a_28 | float64 | 0 | 0 | 2815 | 0.0, 3.99, 2.99, 3.0, 2.0, 4.29, 4.99, 3.49, 1.99, 4.0 |
| has_bought_category_q_28 | float64 | 0 | 0 | 88 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_category_a_28 | float64 | 0 | 0 | 3510 | 0.0, 4.99, 2.99, 3.99, 3.69, 3.49, 1.99, 2.5, 5.99, 3.0 |
| has_bought_brand_q_28 | float64 | 0 | 0 | 65 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_brand_a_28 | float64 | 0 | 0 | 2300 | 0.0, 3.99, 2.99, 3.49, 4.29, 3.0, 2.5, 4.99, 5.0, 5.99 |
| has_bought_company_q_60 | float64 | 0 | 0 | 113 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| has_bought_company_a_60 | float64 | 0 | 0 | 5026 | 0.0, 3.99, 2.99, 2.0, 3.0, 4.99, 4.0, 1.0, 4.29, 1.99 |
| has_bought_category_q_60 | float64 | 0 | 0 | 126 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_category_a_60 | float64 | 0 | 0 | 6322 | 0.0, 2.99, 3.99, 4.99, 3.69, 1.99, 3.49, 5.98, 9.98, 7.98 |
| has_bought_brand_q_60 | float64 | 0 | 0 | 89 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_brand_a_60 | float64 | 0 | 0 | 4385 | 0.0, 3.99, 2.99, 6.2, 3.49, 4.29, 3.0, 4.99, 2.5, 5.0 |
| has_bought_company_q_90 | float64 | 0 | 0 | 139 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| has_bought_company_a_90 | float64 | 0 | 0 | 6595 | 0.0, 2.0, 3.99, 2.99, 3.0, 4.99, 1.0, 4.0, 1.99, 5.0 |
| has_bought_category_q_90 | float64 | 0 | 0 | 158 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_category_a_90 | float64 | 0 | 0 | 8241 | 0.0, 2.99, 3.99, 4.99, 1.99, 3.49, 3.69, 5.98, 3.79, 2.79 |
| has_bought_brand_q_90 | float64 | 0 | 0 | 107 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_brand_a_90 | float64 | 0 | 0 | 5792 | 0.0, 2.99, 3.99, 3.49, 4.29, 4.99, 3.0, 6.2, 5.0, 5.99 |
| has_bought_company_q_120 | float64 | 0 | 0 | 157 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| has_bought_company_a_120 | float64 | 0 | 0 | 7997 | 0.0, 2.0, 3.99, 2.99, 3.0, 1.0, 4.99, 4.0, 1.99, 5.0 |

(52 more rows not shown)

</details>

### Target distribution

| target | count | pct |
|---|---|---|
| No | 116619 | 72.86 |
| Yes | 43438 | 27.14 |

### Numeric features

<details>
<summary>Show the table (104 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| total_spend | 160057 | 5673.65 | 172110 | -5953.67 | 4.83217e+07 |
| offervalue | 160057 | 1.25532 | 0.524645 | 0.75 | 3 |
| day_of_week | 160057 | 3.62054 | 1.93721 | 1 | 7 |
| day_of_month | 160057 | 19.0045 | 9.63291 | 1 | 31 |
| day_of_year | 160057 | 96.165 | 15.0902 | 60 | 120 |
| has_bought_company | 160057 | 3.50027 | 31.999 | 0 | 9562 |
| has_bought_company_q | 160057 | 6.20474 | 108.014 | -3 | 29585 |
| has_bought_company_a | 160057 | 15.0036 | 278.383 | -28.47 | 90477.6 |
| has_bought_category | 160057 | 5.71503 | 33.7798 | 0 | 6244 |
| has_bought_category_q | 160057 | 8.62866 | 106.848 | -1 | 33992 |
| has_bought_category_a | 160057 | 27.9486 | 350.242 | -85.14 | 76002.7 |
| has_bought_brand | 160057 | 2.93518 | 24.7477 | 0 | 5415 |
| has_bought_brand_q | 160057 | 4.19569 | 62.2958 | -1 | 14227 |
| has_bought_brand_a | 160057 | 12.7028 | 178.25 | -14.85 | 44534 |
| has_bought_company_3 | 160057 | 0.00807837 | 0.1797 | 0 | 40 |
| has_bought_company_q_3 | 160057 | 0.0135639 | 0.458747 | 0 | 116 |
| has_bought_company_a_3 | 160057 | 0.0374279 | 1.21302 | -7.55 | 292.87 |
| has_bought_category_3 | 160057 | 0.0124393 | 0.249484 | 0 | 54 |
| has_bought_category_q_3 | 160057 | 0.018356 | 0.459009 | 0 | 98 |
| has_bought_category_a_3 | 160057 | 0.0607627 | 1.62637 | -12.98 | 303.94 |
| has_bought_brand_3 | 160057 | 0.00807212 | 0.161943 | 0 | 21 |
| has_bought_brand_q_3 | 160057 | 0.0123956 | 0.364623 | 0 | 66 |
| has_bought_brand_a_3 | 160057 | 0.0385015 | 1.03634 | -0.31 | 175.94 |
| has_bought_company_7 | 160057 | 0.0438594 | 0.496779 | 0 | 115 |
| has_bought_company_q_7 | 160057 | 0.0711809 | 1.24995 | -1 | 300 |
| has_bought_company_a_7 | 160057 | 0.196626 | 3.36561 | -7.55 | 894.07 |
| has_bought_category_7 | 160057 | 0.060241 | 0.688806 | 0 | 149 |
| has_bought_category_q_7 | 160057 | 0.0871565 | 1.31588 | 0 | 284 |
| has_bought_category_a_7 | 160057 | 0.286632 | 4.83098 | -12.98 | 975.22 |
| has_bought_brand_7 | 160057 | 0.0405418 | 0.449518 | 0 | 70 |
| has_bought_brand_q_7 | 160057 | 0.0582105 | 0.988351 | -2 | 199 |
| has_bought_brand_a_7 | 160057 | 0.185829 | 2.79138 | -6.39 | 436.06 |
| has_bought_company_14 | 160057 | 0.125649 | 1.02037 | 0 | 242 |
| has_bought_company_q_14 | 160057 | 0.203265 | 3.36103 | -2 | 1059 |
| has_bought_company_a_14 | 160057 | 0.559968 | 7.49107 | -7.55 | 1935.27 |
| has_bought_category_14 | 160057 | 0.16849 | 1.42196 | 0 | 311 |
| has_bought_category_q_14 | 160057 | 0.241027 | 2.74752 | -2 | 569 |
| has_bought_category_a_14 | 160057 | 0.79284 | 10.2272 | -11 | 2281.07 |
| has_bought_brand_14 | 160057 | 0.10998 | 0.946272 | 0 | 171 |
| has_bought_brand_q_14 | 160057 | 0.156263 | 2.33852 | -2 | 547 |
| has_bought_brand_a_14 | 160057 | 0.507327 | 6.44303 | -6.39 | 1294.88 |
| has_bought_company_21 | 160057 | 0.207901 | 1.57576 | 0 | 383 |
| has_bought_company_q_21 | 160057 | 0.337636 | 5.40246 | -2 | 1743 |
| has_bought_company_a_21 | 160057 | 0.934744 | 11.8035 | -14.99 | 3082.47 |
| has_bought_category_21 | 160057 | 0.28453 | 2.23603 | 0 | 456 |
| has_bought_category_q_21 | 160057 | 0.414059 | 4.60145 | -2 | 913 |
| has_bought_category_a_21 | 160057 | 1.36716 | 18.0341 | -11 | 4758.89 |
| has_bought_brand_21 | 160057 | 0.182635 | 1.48331 | 0 | 290 |
| has_bought_brand_q_21 | 160057 | 0.258327 | 3.96116 | -2 | 1121 |
| has_bought_brand_a_21 | 160057 | 0.848226 | 10.8847 | -6.39 | 2713.73 |
| has_bought_company_28 | 160057 | 0.287679 | 2.1363 | 0 | 514 |
| has_bought_company_q_28 | 160057 | 0.468158 | 6.7998 | -2 | 2086 |
| has_bought_company_a_28 | 160057 | 1.28001 | 15.8296 | -14.99 | 4180.51 |
| has_bought_category_28 | 160057 | 0.39619 | 3.07974 | 0 | 641 |
| has_bought_category_q_28 | 160057 | 0.576532 | 6.63079 | -2 | 1509 |
| has_bought_category_a_28 | 160057 | 1.92079 | 28.352 | -29.27 | 8746.95 |
| has_bought_brand_28 | 160057 | 0.259614 | 2.00286 | 0 | 405 |
| has_bought_brand_q_28 | 160057 | 0.363714 | 5.34863 | -2 | 1580 |
| has_bought_brand_a_28 | 160057 | 1.19242 | 14.822 | -6.39 | 3820.75 |
| has_bought_company_60 | 160057 | 0.65268 | 4.77498 | 0 | 1163 |

(44 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (19 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| has_bought_brand_category | 1 | 0.0 | 123196 | 76.97 |
| has_bought_brand_category | 2 | 1.0 | 36861 | 23.03 |
| has_bought_brand_company | 1 | 0.0 | 102210 | 63.86 |
| has_bought_brand_company | 2 | 1.0 | 57847 | 36.14 |
| has_bought_brand_company_category | 1 | 0.0 | 126984 | 79.34 |
| has_bought_brand_company_category | 2 | 1.0 | 33073 | 20.66 |
| never_bought_brand | 1 | 1.0 | 96906 | 60.54 |
| never_bought_brand | 2 | 0.0 | 63151 | 39.46 |
| never_bought_category | 1 | 0.0 | 87541 | 54.69 |
| never_bought_category | 2 | 1.0 | 72516 | 45.31 |
| never_bought_company | 1 | 0.0 | 86741 | 54.19 |
| never_bought_company | 2 | 1.0 | 73316 | 45.81 |
| offerdate | 1 | 2013-03-25 00:00:00 | 10922 | 6.82 |
| offerdate | 2 | 2013-03-26 00:00:00 | 9425 | 5.89 |
| offerdate | 3 | 2013-04-24 00:00:00 | 9044 | 5.65 |
| offerdate | 4 | 2013-03-27 00:00:00 | 7896 | 4.93 |
| offerdate | 5 | 2013-04-23 00:00:00 | 7554 | 4.72 |
| target | 1 | No | 116619 | 72.86 |
| target | 2 | Yes | 43438 | 27.14 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-94c8-7fd4-a073-14c5329e2e98 |
| checksum | v2:157a9a576124d9194939650dbfc1190fd89de7318d3061b18c303ca7716171d9 |
| built_at | 2026-12-14T02:59:29+00:00 |
| path | acquire_valued_shoppers_challenge/01a2727d-94c8-7fd4-a073-14c5329e2e98 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
