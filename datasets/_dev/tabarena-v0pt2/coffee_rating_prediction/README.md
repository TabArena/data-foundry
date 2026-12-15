---
report_format: data-foundry-report-v2
unique_name: coffee_rating_prediction
container_format: 2
checksum: v2:b9e99bf9e49b0ca060d1129bbde87686b98b73aaff0ea184a64cd40b90c01ee1
build:
  uuid: 01a2727d-e484-7ff5-9c99-0c3d5d556b1d
  checksum: v2:b9e99bf9e49b0ca060d1129bbde87686b98b73aaff0ea184a64cd40b90c01ee1
  built_at: '2026-12-14T02:59:44+00:00'
  path: coffee_rating_prediction/01a2727d-e484-7ff5-9c99-0c3d5d556b1d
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
  n_rows: 2367
  n_features: 8
  dtypes:
    category: 1
    datetime64[ns]: 1
    float64: 3
    int64: 1
    string: 4
  n_test_dataset_rows: null
task:
  target: rating
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: review_date
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 12
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: months
  time_gap: 1
  time_gap_unit: months
  reason: 'We simulate a setting where we refit the model every 2 months and only
    test on the next 2 months, walking back

    from the newest review until the training data would fall below 50% of the rows
    (12 windows,

    August-September 2023 back to October-November 2021, 62 to 137 test reviews each).
    Twelve windows against the

    30 an IID split of 2,367 reviews would get (SPLIT-33): monthly windows would reach
    25, but some months hold

    only 2-10 reviews, which makes per-window RMSE noise; 2-month windows keep at
    least ~50 test rows each, and

    the window length and the gap follow the use case rather than the count (SPLIT-15).

    A score is published with its review month, weeks or months after the roaster
    submitted the coffee (the delay is

    not stated). The roaster predicts at submission, so each window trains only on
    reviews published at least one

    month before it starts: a one-month gap, the smallest the monthly dates allow
    (Andrej, 2026-11-18). Reviews of

    one month share their scoring (the month explains 8% of the score''s variance;
    some months are themed tastings),

    and whole two-month windows keep each month on one side.'
  n_train:
    min: 1211
    max: 2212
  n_test:
    min: 62
    max: 137
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    meta_license_unknown: Kaggle gives the licence as 'Other (specified in description)',
      but the description names none (checked 2026-11-10).
    task_label_time_gap: '`review_date` is the month the review was published, which
      is when the score exists, so it is declared `time_of="label"` and is no input.
      The one-month gap stands for the roaster''s submission delay: the roaster predicts
      at submission, weeks or months before publication, so each window trains only
      on reviews published at least a month before it starts (Andrej, 2026-11-18).
      The gap is the publication delay the split cannot read off the dates, not a
      second copy of it.'
    splits_dimensions_off_protocol: 12 two-month windows against the 30 an IID split
      of 2,367 reviews would get (SPLIT-33). Monthly windows would reach 25, but some
      months hold only 2 to 10 reviews, which makes a per-window RMSE of noise; the
      window length and the gap follow the use case and are not shortened to reach
      the count (SPLIT-15). The splits comment names the target, the count reached
      and what stops more.
decisions: []
---

# coffee_rating_prediction

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `rating`, scored with `rmse` on temporal splits by `review_date`. 2,367 rows and 8 features. Source: Kaggle (2023).

Built as `01a2727d-e484-7ff5-9c99-0c3d5d556b1d` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What overall score will Coffee Review give a coffee?

**Use case.** For example, a roaster or importer predicts the overall score one specific rating service, here Coffee Review, would give a coffee, to decide which coffees to submit for review, stock or feature; the model learns that service's scoring, not a general measure of quality.

**One row.** One coffee reviewed by Coffee Review (coffeereview.com), October 2018 to September 2023.

**Predicted.** The review's overall score on a 100-point scale (82 to 98 here, mean 93).

**Known at prediction time.** The roaster and its location, the coffee's name and origin, the roast level and roast colour readings, the price per gram in US dollars; the review month orders the split but is no model input.

**What the test data stands for.** Thirteen test periods of two months, walking back from the newest review, each with every earlier review for training, as for a model refit every two months.

**Our changes to the source.** We drop the scores for aroma, acidity, body, flavour, aftertaste and with milk, which make up the overall score, the review notes, which can mention awards, and the two passages of the review that describe the coffee's taste and sum it up, which the reviewer writes with the score. We convert the prices in New Taiwan dollars to US dollars.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what a roaster knows before the review, but one rating service stands for the quality a buyer meets, and the time from a roaster's submission to the review is not stated.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/coffee_rating_prediction.md`](../../../../curation/records/coffee_rating_prediction.md)
- The original source: <https://www.kaggle.com/datasets/hanifalirsyad/coffee-scrap-coffeereview>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/coffee_rating_prediction/`. To get them:

```text
We download the data from Kaggle, which comes from scrapping www.coffeereview.com.

kaggle datasets download hanifalirsyad/coffee-scrap-coffeereview -f coffee_clean.csv && unzip coffee_clean.csv.zip && rm coffee_clean.csv.zip
mkdir -p local-data-warehouse/coffee_rating_prediction && mv coffee_clean.csv local-data-warehouse/coffee_rating_prediction
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/coffee_rating_prediction   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/coffee_rating_prediction   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/datasets/hanifalirsyad/coffee-scrap-coffeereview |
| year | 2023 |
| domain | business & marketing |
| license |  |
| data_tags | Non-IID, Temporal, Spatial |
| reference | AlIrsyad2023CoffeeDataCoffeeReview |
| rows x columns | 2,367 x 10 |
| task.target | rating |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | review_date |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | Scraped Kaggle dataset with no task, competition or paper; no metric defined. |

<details>
<summary>Feature types: 0 categorical, 1 ordinal, 4 string, 1 datetime</summary>

- categorical (0): none
- ordinal (1): `roast (Light < Medium-Light < Medium < Medium-Dark < Dark)`
- string (4): `roaster`, `name`, `location`, `origin`
- datetime (1): `review_date (%B %Y)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{AlIrsyad2023CoffeeDataCoffeeReview,
  author = {Hanif Al Irsyad},
  title  = {Coffee Data CoffeeReview},
  year   = {2023},
  howpublished = {\url{https://www.kaggle.com/datasets/hanifalirsyad/coffee-scrap-coffeereview}},
  note   = {Kaggle dataset}
}
```

</details>

## Sample rows

The first 5 of 2,367 rows of the final frame (the oldest rows: the frame is sorted by `review_date`). Cells are cut at 40 characters.

| rating | roaster | name | location | origin | roast | review_date | agtron_lower | agtron_upper | price_per_gram_in_usd |
|---|---|---|---|---|---|---|---|---|---|
| 93 | Big Creek Coffee Roasters | Kenya Gatuya | Hamilton, Montana | South-central Kenya | Medium | 2018-10-01 00:00:00 | 50 | 70 | 0.0499714 |
| 94 | Revel Coffee | Kenya Kiambu | Billings, Montana | Kiambu County, south-central Kenya | Medium-Light | 2018-10-01 00:00:00 | 53 | 81 | 0.0492366 |
| 96 | Dragonfly Coffee Roasters | Finca La Aurora Camilina Geisha | Boulder, Colorado | Piedra Candela, Chiriqui Province, far … | Medium-Light | 2018-10-01 00:00:00 | 56 | 76 | 0.198416 |
| 94 | JBC Coffee Roasters | Karimikui Kenya | Madison, Wisconsin | Kirinyaga District, south-central Kenya | Medium-Light | 2018-10-01 00:00:00 | 55 | 75 | 0.0573202 |
| 92 | Oceana Coffee | Costa Rica Microlot Series San Cristoba… | Tequesta, Florida | Llano Bonito, Naranjo, Costa Rica | Medium-Light | 2018-10-01 00:00:00 | 54 | 75 | 0.0646689 |

## Curation notes

We start with the Kaggle version. Note, we acknowledge that the dataset is not of the highest quality and likely does not represent a real-world prediction task. Nevertheless, it can be used to test models.

- We drop slug as it is a unique identifier that does not have predictive power.
- We drop desc_2 as it in general includes notes that may or may not be related to the coffee quality. Moreover, it sometimes leaks the rating (e.g. through award notes).
- Dropped (Andrej, 2026-11-10; LEAK-10): desc_1 (the blind assessment) and desc_3 (the bottom line), the
  reviewer's passages written together with the score, one clause per sensory sub-score. A roaster has neither
  before the review; ridge on their TF-IDF alone reached skill 0.71 (RMSE 0.861 against the training mean's
  1.598 on the 13 windows) and beat every benchmark method. Exception to LEAK-35 (2026-11-10, Andrej): the
  passages alone explain most of the score (skill 0.71 against the rule's case of 0.25 to 0.67), and the use
  case's roaster predicts before the review; the roaster's own information keeps skill 0.34 to 0.36.
- `review_date` orders and splits the rows and is no model input (`Temporal(..., time_of="label")`): it arrives with the target (2026-11-12, Andrej). The roaster decides which coffees to submit before any review, and the month is the month Coffee Review published the score.
- We drop all_text as it is a concatenation of desc_1, desc_2, and desc_3. And desc_2 includes data leakage (such as if the coffee won an award or not). Thus, we drop all_test.
- We drop aroma, acid, body, flavor, aftertaste, and with_milk as they are all features of the rating and thus leaking the target. Any of them could be used as a target, we focus on the overall rating.
- We parse agtron into a lower and upper value as float.
- Note, the data contains several spatial features about locations. We do not resolve these.
- The prices in New Taiwan dollars (606 coffees, all from Taiwanese roasters, written "NT $") were read as US
  dollars, as the parser split "NT" off the currency; they are converted at the table's NTD rate (0.031) and the
  `NT_price` flag is dropped (Andrej, 2026-11-10; CLEAN-21): the Taiwanese median price per gram falls from
  1.98 to 0.06, the others' range.
- The price feature is extremely messy as a result of web scrapping. We resolve this feature as real tabular data (not from a web scrapper but from the database source), would have these information stored in a more structured way. We drop coffees that are measured in "capsules" units as they exist only 8 times and seem to be strong outliers. We normalizes the price to be per grams. Moreover, we convert all currencies to USD (with a fixed rate); we ignore the temporal incorrectness this may introduce as it is most likely minimal.
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 1 column is ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`).
- We drop the 2 reviews of October 2023, the scrape's partial last month (24 to 65 reviews a month in the rest of 2023; Lennart, 2026-11-11). The windows walk back from September 2023.

## Splits

Expanding-window temporal splits: 12 test window(s) of 2 months, walking back from the newest data, newest first; train is all earlier data up to a gap of 1 months. The test windows by `review_date`, as listed: 2023-08-01 to 2023-09-01 (104 test, 2,212 train rows); 2023-06-01 to 2023-07-01 (88 test, 2,137 train rows); 2023-04-01 to 2023-05-01 (62 test, 2,048 train rows); 2023-02-01 to 2023-03-01 (92 test, 1,983 train rows); 2022-12-01 to 2023-01-01 (81 test, 1,868 train rows); 2022-10-01 to 2022-11-01 (137 test, 1,755 train rows); 2022-08-01 to 2022-09-01 (77 test, 1,679 train rows); 2022-06-01 to 2022-07-01 (101 test, 1,581 train rows); 2022-04-01 to 2022-05-01 (92 test, 1,504 train rows); 2022-02-01 to 2022-03-01 (87 test, 1,406 train rows); 2021-12-01 to 2022-01-01 (79 test, 1,302 train rows); 2021-10-01 to 2021-11-01 (111 test, 1,211 train rows).

We simulate a setting where we refit the model every 2 months and only test on the next 2 months, walking back
from the newest review until the training data would fall below 50% of the rows (12 windows,
August-September 2023 back to October-November 2021, 62 to 137 test reviews each). Twelve windows against the
30 an IID split of 2,367 reviews would get (SPLIT-33): monthly windows would reach 25, but some months hold
only 2-10 reviews, which makes per-window RMSE noise; 2-month windows keep at least ~50 test rows each, and
the window length and the gap follow the use case rather than the count (SPLIT-15).
A score is published with its review month, weeks or months after the roaster submitted the coffee (the delay is
not stated). The roaster predicts at submission, so each window trains only on reviews published at least one
month before it starts: a one-month gap, the smallest the monthly dates allow (Andrej, 2026-11-18). Reviews of
one month share their scoring (the month explains 8% of the score's variance; some months are themed tastings),
and whole two-month windows keep each month on one side.

12 repeat(s) x 1 fold(s) with seed 4267; train 1,211 to 2,212 rows, test 62 to 137 rows. Prediction horizon: 2 months. Gap between train and test: 1 months. The time column `review_date` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 12 splits</summary>

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 2212 | 104 | 2018-10-01 00:00:00 | 2023-06-01 00:00:00 | 2023-08-01 00:00:00 | 2023-09-01 00:00:00 |
| 1 | 0 | 2137 | 88 | 2018-10-01 00:00:00 | 2023-04-01 00:00:00 | 2023-06-01 00:00:00 | 2023-07-01 00:00:00 |
| 2 | 0 | 2048 | 62 | 2018-10-01 00:00:00 | 2023-02-01 00:00:00 | 2023-04-01 00:00:00 | 2023-05-01 00:00:00 |
| 3 | 0 | 1983 | 92 | 2018-10-01 00:00:00 | 2022-12-01 00:00:00 | 2023-02-01 00:00:00 | 2023-03-01 00:00:00 |
| 4 | 0 | 1868 | 81 | 2018-10-01 00:00:00 | 2022-10-01 00:00:00 | 2022-12-01 00:00:00 | 2023-01-01 00:00:00 |
| 5 | 0 | 1755 | 137 | 2018-10-01 00:00:00 | 2022-08-01 00:00:00 | 2022-10-01 00:00:00 | 2022-11-01 00:00:00 |
| 6 | 0 | 1679 | 77 | 2018-10-01 00:00:00 | 2022-06-01 00:00:00 | 2022-08-01 00:00:00 | 2022-09-01 00:00:00 |
| 7 | 0 | 1581 | 101 | 2018-10-01 00:00:00 | 2022-04-01 00:00:00 | 2022-06-01 00:00:00 | 2022-07-01 00:00:00 |
| 8 | 0 | 1504 | 92 | 2018-10-01 00:00:00 | 2022-02-01 00:00:00 | 2022-04-01 00:00:00 | 2022-05-01 00:00:00 |
| 9 | 0 | 1406 | 87 | 2018-10-01 00:00:00 | 2021-12-01 00:00:00 | 2022-02-01 00:00:00 | 2022-03-01 00:00:00 |
| 10 | 0 | 1302 | 79 | 2018-10-01 00:00:00 | 2021-10-01 00:00:00 | 2021-12-01 00:00:00 | 2022-01-01 00:00:00 |
| 11 | 0 | 1211 | 111 | 2018-10-01 00:00:00 | 2021-08-01 00:00:00 | 2021-10-01 00:00:00 | 2021-11-01 00:00:00 |

</details>


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows coffee_rating_prediction`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Aug 2023 - Sep 2023 | 104 | 0.935 | mean 92.52, median 93, p10 90, p90 95 | mean 93.1, median 93, p10 91, p90 95 | 0.207 | roast (0.21), agtron_lower (0.19), price_per_gram_in_usd (0.18) | 0 |
| 1 | Jun 2023 - Jul 2023 | 88 | 0.903 | mean 92.95, median 93, p10 90.7, p90 95 | mean 93.1, median 93, p10 91, p90 95 | 0.512 | agtron_lower (0.51), agtron_upper (0.31), roast (0.24) | 0 |
| 2 | Apr 2023 - May 2023 | 62 | 0.865 | mean 93.23, median 93, p10 92, p90 95 | mean 93.09, median 93, p10 91, p90 95 | 1.726 | agtron_lower (1.73), agtron_upper (0.93), roast (0.59) | 0 |
| 3 | Feb 2023 - Mar 2023 | 92 | 0.838 | mean 93.07, median 93, p10 91, p90 95 | mean 93.09, median 93, p10 91, p90 95 | 1.46 | agtron_lower (1.46), agtron_upper (0.98), roast (0.65) | 0 |
| 4 | Dec 2022 - Jan 2023 | 81 | 0.789 | mean 93.3, median 93, p10 92, p90 95 | mean 93.08, median 93, p10 91, p90 95 | 1.304 | agtron_lower (1.30), agtron_upper (0.79), roast (0.56) | 0 |
| 5 | Oct 2022 - Nov 2022 | 137 | 0.741 | mean 93.32, median 93, p10 92, p90 95 | mean 93.06, median 93, p10 91, p90 95 | 0.701 | agtron_lower (0.70), agtron_upper (0.47), roast (0.42) | 0 |
| 6 | Aug 2022 - Sep 2022 | 77 | 0.709 | mean 93.35, median 93, p10 92, p90 95 | mean 93.05, median 93, p10 91, p90 95 | 0.92 | agtron_upper (0.92), agtron_lower (0.54), roast (0.39) | 0 |
| 7 | Jun 2022 - Jul 2022 | 101 | 0.668 | mean 93.42, median 94, p10 92, p90 95 | mean 93.02, median 93, p10 91, p90 95 | 0.936 | agtron_lower (0.94), agtron_upper (0.48), roast (0.31) | 0 |
| 8 | Apr 2022 - May 2022 | 92 | 0.635 | mean 93.39, median 93, p10 92, p90 95 | mean 93, median 93, p10 91, p90 95 | 0.602 | agtron_upper (0.60), agtron_lower (0.49), roast (0.15) | 0 |
| 9 | Feb 2022 - Mar 2022 | 87 | 0.594 | mean 93.23, median 93, p10 92, p90 95 | mean 93.02, median 93, p10 91, p90 95 | 0.242 | agtron_upper (0.24), roast (0.18), agtron_lower (0.15) | 0 |
| 10 | Dec 2021 - Jan 2022 | 79 | 0.55 | mean 92.59, median 93, p10 88, p90 95 | mean 93, median 93, p10 91, p90 95 | 0.377 | agtron_lower (0.38), agtron_upper (0.18), roast (0.12) | 0 |
| 11 | Oct 2021 - Nov 2021 | 111 | 0.512 | mean 93.57, median 94, p10 92, p90 95 | mean 92.98, median 93, p10 91, p90 95 | 0.655 | agtron_lower (0.65), roast (0.39), agtron_upper (0.35) | 0 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `meta_license_unknown`: Kaggle gives the licence as 'Other (specified in description)', but the description names none (checked 2026-11-10).
- `task_label_time_gap`: `review_date` is the month the review was published, which is when the score exists, so it is declared `time_of="label"` and is no input. The one-month gap stands for the roaster's submission delay: the roaster predicts at submission, weeks or months before publication, so each window trains only on reviews published at least a month before it starts (Andrej, 2026-11-18). The gap is the publication delay the split cannot read off the dates, not a second copy of it.
- `splits_dimensions_off_protocol`: 12 two-month windows against the 30 an IID split of 2,367 reviews would get (SPLIT-33). Monthly windows would reach 25, but some months hold only 2 to 10 reviews, which makes a per-window RMSE of noise; the window length and the gap follow the use case and are not shortened to reach the count (SPLIT-15). The splits comment names the target, the count reached and what stops more.

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| roast | category | 11 | 0.46 | 5 | Medium-Light, Light, Medium, Medium-Dark, Dark |
| review_date | datetime64\[ns\] | 0 | 0 | 60 | 2022-11-01 00:00:00, 2023-03-01 00:00:00, 2021-11-01 00:00:00, 2022-10-01 00:00… |
| agtron_lower | float64 | 7 | 0.3 | 49 | 58.0, 60.0, 56.0, 62.0, 54.0, 52.0, 64.0, 57.0, 59.0, 50.0 |
| agtron_upper | float64 | 7 | 0.3 | 54 | 78.0, 76.0, 80.0, 74.0, 77.0, 72.0, 70.0, 82.0, 84.0, 68.0 |
| price_per_gram_in_usd | float64 | 0 | 0 | 654 | 0.0529, 0.0588, 0.0559, 0.0647, 0.0617, 0.047, 0.05, 0.0676, 0.0735, 0.0705 |
| rating | int64 | 0 | 0 | 17 | 93, 94, 92, 95, 91, 90, 96, 88, 97, 87 |
| roaster | string | 0 | 0 | 471 | JBC Coffee Roasters, Paradise Roasters, Kakalove Cafe, RamsHead Coffee Roasters… |
| name | string | 0 | 0 | 2164 | Espresso Blend, Holiday Blend, Ethiopia Kayon Mountain, Colombia Pink Bourbon, … |
| location | string | 0 | 0 | 301 | Madison, Wisconsin, Chia-Yi, Taiwan, Taipei, Taiwan, San Diego, California, Min… |
| origin | string | 0 | 0 | 1039 | Yirgacheffe growing region, southern Ethiopia, Guji Zone, Oromia Region, southe… |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | -1.147 | -1.281 | 2.75 | 0 | log | 51184 | 2.04284e+16 | exponential |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| rating | 2367 | 93.0701 | 1.65829 | 82 | 98 |
| agtron_lower | 2360 | 56.5233 | 5.95015 | 0 | 85 |
| agtron_upper | 2360 | 74.7258 | 7.32974 | 0 | 105 |
| price_per_gram_in_usd | 2367 | 0.103437 | 0.253834 | 0.00115214 | 7.75 |

### Categorical features

<details>
<summary>Show the table (30 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| location | 1 | Madison, Wisconsin | 186 | 7.86 |
| location | 2 | Chia-Yi, Taiwan | 152 | 6.42 |
| location | 3 | Taipei, Taiwan | 149 | 6.29 |
| location | 4 | San Diego, California | 124 | 5.24 |
| location | 5 | Minneapolis, Minnesota | 120 | 5.07 |
| name | 1 | Espresso Blend | 8 | 0.34 |
| name | 2 | Holiday Blend | 5 | 0.21 |
| name | 3 | Ethiopia Kayon Mountain | 5 | 0.21 |
| name | 4 | Colombia Pink Bourbon | 5 | 0.21 |
| name | 5 | Bella Carmona Guatemala | 5 | 0.21 |
| origin | 1 | Yirgacheffe growing region, southern Ethiopia | 79 | 3.34 |
| origin | 2 | Guji Zone, Oromia Region, southern Ethiopia | 70 | 2.96 |
| origin | 3 | Nyeri growing region, south-central Kenya | 61 | 2.58 |
| origin | 4 | Boquete growing region, western Panama | 34 | 1.44 |
| origin | 5 | Yirgacheffe growing region, south-central Ethiopia | 30 | 1.27 |
| review_date | 1 | 2022-11-01 00:00:00 | 72 | 3.04 |
| review_date | 2 | 2023-03-01 00:00:00 | 65 | 2.75 |
| review_date | 3 | 2021-11-01 00:00:00 | 65 | 2.75 |
| review_date | 4 | 2022-10-01 00:00:00 | 65 | 2.75 |
| review_date | 5 | 2021-03-01 00:00:00 | 63 | 2.66 |
| roast | 1 | Medium-Light | 1622 | 68.53 |
| roast | 2 | Light | 392 | 16.56 |
| roast | 3 | Medium | 286 | 12.08 |
| roast | 4 | Medium-Dark | 48 | 2.03 |
| roast | 5 | &lt;NA> | 11 | 0.46 |
| roaster | 1 | JBC Coffee Roasters | 181 | 7.65 |
| roaster | 2 | Paradise Roasters | 150 | 6.34 |
| roaster | 3 | Kakalove Cafe | 144 | 6.08 |
| roaster | 4 | RamsHead Coffee Roasters | 44 | 1.86 |
| roaster | 5 | Temple Coffee Roasters | 41 | 1.73 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-e484-7ff5-9c99-0c3d5d556b1d |
| checksum | v2:b9e99bf9e49b0ca060d1129bbde87686b98b73aaff0ea184a64cd40b90c01ee1 |
| built_at | 2026-12-14T02:59:44+00:00 |
| path | coffee_rating_prediction/01a2727d-e484-7ff5-9c99-0c3d5d556b1d |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
