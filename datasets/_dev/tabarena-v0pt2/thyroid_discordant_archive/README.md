---
report_format: data-foundry-report-v2
unique_name: thyroid_discordant_archive
container_format: 2
checksum: v2:40f0c01228053b156f51eb4d48c8e12b203dbaf1e25b59ed94909f14b44b5fae
build:
  uuid: 01a27286-82d4-78dd-85f8-97b7b2a6dcda
  checksum: v2:40f0c01228053b156f51eb4d48c8e12b203dbaf1e25b59ed94909f14b44b5fae
  built_at: '2026-12-14T03:09:08+00:00'
  path: thyroid_discordant_archive/01a27286-82d4-78dd-85f8-97b7b2a6dcda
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
  n_rows: 9162
  n_features: 29
  dtypes:
    category: 22
    datetime64[ns]: 1
    float64: 7
  n_test_dataset_rows: null
task:
  target: discordant
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: discordant
  time_on: request_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 4
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'The windows hold 1,215, 1,230 and 1,145 requests with 25, 54 and 24 discordant
    results. They

    follow option C of thyroid_discordant''s split decision (train on 1984-1985; test
    on the first half of 1986, its third

    quarter, and its fourth quarter with January 1987), as four-month windows, which
    one declaration can express:

    the archive holds only 2 requests in January 1986 and 1 in June 1986, none discordant,
    so the windows differ

    from option C''s by those three requests (January trains the oldest window, June
    is tested with the summer) and

    keep its positives. An IID split of this size would get 9 splits (SPLIT-15); the
    three windows follow that

    decision, and four-month windows fit five only down to 30% training, the curator''s
    exception (SPLIT-14). The

    source split by time too: the ann-thyroid files of the same UCI zip, which their
    readme gives as the data of

    Quinlan''s 1987 case study, train on 3,772 requests of 1985 and test on the 3,428
    of 1986 (every row that matches

    exactly one archive record by its values falls in those years). Training on earlier
    requests only scores like

    random training rows of the same size (untuned LightGBM, within 0.01 ROC AUC in
    each window), so the windows

    test later requests, with their changes in the tests ordered and in the share
    of code R, rather than remove a

    leak.'
  n_train:
    min: 5572
    max: 7947
  n_test:
    min: 1145
    max: 1230
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Three windows against the nine an IID split of
      9,162 requests would get (SPLIT-33): they follow thyroid_discordant''s split
      decision, and five four-month windows fit only down to 30% training, the curator''s
      exception (SPLIT-14). The splits comment names the target, the count reached
      and what stops more (SPLIT-15; Lennart, 2026-11-26).'
    dataset_pure_feature_value: 'on_thyroxine and TSH_measured are on the request,
      before the report comment: a patient on thyroxine or without a TSH result is
      rarely commented as discordant (1 of 1,239 and 1 of 834); no leak'
decisions: []
---

# thyroid_discordant_archive

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `discordant`, scored with `roc_auc` on temporal splits by `request_date`. 9,162 rows and 29 features. Source: UCI (1987).

Built as `01a27286-82d4-78dd-85f8-97b7b2a6dcda` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Would the laboratory comment a patient's thyroid test results as discordant?

**Use case.** For example, a laboratory's interpretation system flags thyroid results that the laboratory would comment as discordant, so that a specialist reviews them before the report goes out.

**One row.** One request for thyroid tests at the Garvan Institute in Sydney, August 1984 to January 1987 (9,162 requests after removing 10 repeated entries); a patient tested more than once appears more than once.

**Predicted.** Whether the report's comment includes 'discordant assay results', code R of the archive (2.2%).

**Known at prediction time.** The request date, age, sex, medication (thyroxine, antithyroid drugs, lithium), conditions and history (pregnancy, illness, thyroid surgery, radioiodine treatment, goitre, tumour), the referring doctor's suspicion of an under- or overactive thyroid, and six thyroid test results with flags for which were measured.

**What the test data stands for.** Later requests: three test windows of four months from February 1986 to January 1987, each trained on all earlier requests.

**Our changes to the source.** We build the label from the archive's diagnosis codes, take the request date from the record id and drop the referral source.

> **Use case fit: approximate (a stand-in with a known gap).** The label is the laboratory's own comment on these same test results, so the model reproduces that reading rather than predicting an outcome; the archive does not say who wrote the comments. The data are from 1984 to 1987.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/thyroid_discordant_archive.md`](../../../../curation/records/thyroid_discordant_archive.md)
- The original source: <https://doi.org/10.24432/C5D010>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/thyroid_discordant_archive/`. To get them:

```text
We download thyroid0387.data, the Garvan Institute archive, and its documentation from the UCI Thyroid Disease files (the same zip as thyroid_discordant's dis.data).

wget https://archive.ics.uci.edu/static/public/102/thyroid+disease.zip && unzip thyroid+disease.zip thyroid0387.data thyroid0387.names && rm thyroid+disease.zip && mkdir -p local-data-warehouse/thyroid_discordant_archive && mv thyroid0387.data thyroid0387.names local-data-warehouse/thyroid_discordant_archive/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/thyroid_discordant_archive   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/thyroid_discordant_archive   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C5D010 |
| year | 1987 |
| domain | medical & healthcare |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | quinlan1986thyroid,quinlan1987inductive |
| rows x columns | 9,162 x 30 |
| task.target | discordant |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | discordant |
| task.time_on | request_date |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Quinlan et al. (1987) score the error rate (accuracy) of decision trees on earlier versions of this archive; no publication defines a task or metric for the discordant comment over time, and accuracy is uninformative at about 2% positives |

<details>
<summary>Feature types: 22 categorical, 0 string, 1 datetime</summary>

- categorical (22): `sex`, `on_thyroxine`, `query_on_thyroxine`, `on_antithyroid_medication`, `sick`, `pregnant`, `thyroid_surgery`, `I131_treatment`, `query_hypothyroid`, `query_hyperthyroid`, `lithium`, `goitre`, `tumor`, `hypopituitary`, `psych`, `TSH_measured`, `T3_measured`, `TT4_measured`, `T4U_measured`, `FTI_measured`, `TBG_measured`, `discordant`
- string (0): none
- datetime (1): `request_date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{quinlan1986thyroid,
  author={Quinlan, Ross},
  title={{Thyroid Disease}},
  year={1986},
  howpublished={UCI Machine Learning Repository},
  doi={10.24432/C5D010}
}
@inproceedings{quinlan1987inductive,
  title={Inductive knowledge acquisition: a case study},
  author={Quinlan, John Ross and Compton, Paul J and Horn, KA and Lazarus, Leslie},
  booktitle={Proceedings of the Second Australian Conference on Applications of expert systems},
  pages={137--156},
  year={1987}
}
```

</details>

## Sample rows

The first 5 of 9,162 rows of the final frame (the oldest rows: the frame is sorted by `request_date`); 12 of 30 columns, the target first. Cells are cut at 40 characters.

| discordant | age | sex | on_thyroxine | query_on_thyroxine | on_antithyroid_medication | sick | pregnant | thyroid_surgery | I131_treatment | query_hypothyroid | query_hyperthyroid |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 41 | F | f | f | f | f | f | f | f | f | t |
| No | 29 | F | f | f | f | f | f | f | f | f | f |
| No | 29 | F | f | f | f | f | f | f | f | t | f |
| No | 60 | F | f | f | f | f | f | f | f | f | f |
| No | 32 | F | f | f | f | f | f | f | f | f | f |

## Curation notes

We start with thyroid0387.data from the UCI Thyroid Disease files: "the latest version of an archive of thyroid diagnoses obtained from the Garvan Institute, consisting of 9172 records from 1984 to early 1987" (thyroid0387.names). Each record is one request: 29 values, the report's diagnosis codes and a record id.

- Prediction point: the laboratory has the test results of a request and writes the report; the label is the comment in that report, known at once, so the windows leave no gap.
- The label: `discordant` is "Yes" when the diagnosis codes include R, "discordant assay results" (thyroid0387.names), 197 of 9,172 records: 196 "R" and one "D|R" ("consistent with D, but more likely R"; secondary toxic). This is the label of thyroid_discordant (UCI's dis file), built from an earlier version of the same archive: its 58 positives are R records here (2026-11-11); the one "D|R" record is negative in the dis file, where an earlier comment stood (allhypo labels it secondary hypothyroid).
- The request date is the record id's first six digits (YYMMDD), 1984-08-01 to 1987-01-19; the ids follow the dates. The archive holds almost no requests in February 1985 (1), January 1986 (2), May 1986 (2) and June 1986 (1).
- We drop the record id (date and sequence number), the other diagnosis codes (the same report as the label) and `referral_source`, as thyroid_discordant does: it marks where a request came from.
- We keep `TBG` and `TBG_measured`, constant in the dis file: TBG is measured for 341 requests (298 without any other test), none with code R.
- Impossible ages (455, 65511, 65512, 65526) are set to missing and the rows stay (CLEAN-11).
- We drop 10 later records whose 28 values and label repeat an earlier record (two of them one day apart, one with the next record id), keeping the first.
- The `_measured` flags repeat which test values are missing; we keep them, as thyroid_discordant does.
- Note: T3 is ordered for 79-88% of requests in each quarter up to September 1985 and for 32-75% after, and the share with code R is 4.4% from June to September 1986 against 1.7-2.1% in the other periods: the windows test these shifts.
- Note: the archive has no patient id, so a patient tested again (a follow-up on thyroxine, say) can sit on both sides of a cutoff; this is the patient's own history under a temporal split.

## Splits

Expanding-window temporal splits: 3 test window(s) of 4 months, starting at 1986-10-01, 1986-06-01, 1986-02-01, newest first; train is all earlier data. The test windows by `request_date`, as listed: 1986-10-01 to 1987-01-19 (1,215 test, 7,947 train rows); 1986-06-30 to 1986-09-30 (1,230 test, 6,717 train rows); 1986-02-03 to 1986-05-06 (1,145 test, 5,572 train rows).

The windows hold 1,215, 1,230 and 1,145 requests with 25, 54 and 24 discordant results. They
follow option C of thyroid_discordant's split decision (train on 1984-1985; test on the first half of 1986, its third
quarter, and its fourth quarter with January 1987), as four-month windows, which one declaration can express:
the archive holds only 2 requests in January 1986 and 1 in June 1986, none discordant, so the windows differ
from option C's by those three requests (January trains the oldest window, June is tested with the summer) and
keep its positives. An IID split of this size would get 9 splits (SPLIT-15); the three windows follow that
decision, and four-month windows fit five only down to 30% training, the curator's exception (SPLIT-14). The
source split by time too: the ann-thyroid files of the same UCI zip, which their readme gives as the data of
Quinlan's 1987 case study, train on 3,772 requests of 1985 and test on the 3,428 of 1986 (every row that matches
exactly one archive record by its values falls in those years). Training on earlier requests only scores like
random training rows of the same size (untuned LightGBM, within 0.01 ROC AUC in each window), so the windows
test later requests, with their changes in the tests ordered and in the share of code R, rather than remove a
leak.

3 repeat(s) x 1 fold(s) with seed 4267; train 5,572 to 7,947 rows, test 1,145 to 1,230 rows. Prediction horizon: 4 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 7947 | 1215 | 1984-08-01 00:00:00 | 1986-09-30 00:00:00 | 1986-10-01 00:00:00 | 1987-01-19 00:00:00 |
| 1 | 0 | 6717 | 1230 | 1984-08-01 00:00:00 | 1986-05-06 00:00:00 | 1986-06-30 00:00:00 | 1986-09-30 00:00:00 |
| 2 | 0 | 5572 | 1145 | 1984-08-01 00:00:00 | 1986-01-31 00:00:00 | 1986-02-03 00:00:00 | 1986-05-06 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows thyroid_discordant_archive`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Oct 1986 - Jan 1987 | 1215 | 0.867 | Yes 2.1% (about 25) | Yes 2.2% (about 172) | 0.397 | T3 (0.40), T3_measured (0.39), TSH (0.16) | 0 |
| 1 | Jun 1986 - Sep 1986 | 1230 | 0.733 | Yes 4.4% (about 54) | Yes 1.8% (about 118) | 0.144 | TSH (0.14), T4U (0.08), FTI (0.05) | 0 |
| 2 | Feb 1986 - May 1986 | 1145 | 0.608 | Yes 2.1% (about 24) | Yes 1.7% (about 94) | 0.339 | T3 (0.34), T3_measured (0.31), TSH (0.25) | 0 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `TT4_measured` (r1f0 5.40% of the train rows other than t, 2.52% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Three windows against the nine an IID split of 9,162 requests would get (SPLIT-33): they follow thyroid_discordant's split decision, and five four-month windows fit only down to 30% training, the curator's exception (SPLIT-14). The splits comment names the target, the count reached and what stops more (SPLIT-15; Lennart, 2026-11-26).
- `dataset_pure_feature_value`: on_thyroxine and TSH_measured are on the request, before the report comment: a patient on thyroxine or without a TSH result is rarely commented as discordant (1 of 1,239 and 1 of 834); no leak

## Data checks

### Feature summary

<details>
<summary>Show the table (30 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| sex | category | 306 | 3.34 | 2 | F, M |
| on_thyroxine | category | 0 | 0 | 2 | f, t |
| query_on_thyroxine | category | 0 | 0 | 2 | f, t |
| on_antithyroid_medication | category | 0 | 0 | 2 | f, t |
| sick | category | 0 | 0 | 2 | f, t |
| pregnant | category | 0 | 0 | 2 | f, t |
| thyroid_surgery | category | 0 | 0 | 2 | f, t |
| I131_treatment | category | 0 | 0 | 2 | f, t |
| query_hypothyroid | category | 0 | 0 | 2 | f, t |
| query_hyperthyroid | category | 0 | 0 | 2 | f, t |
| lithium | category | 0 | 0 | 2 | f, t |
| goitre | category | 0 | 0 | 2 | f, t |
| tumor | category | 0 | 0 | 2 | f, t |
| hypopituitary | category | 0 | 0 | 2 | f, t |
| psych | category | 0 | 0 | 2 | f, t |
| TSH_measured | category | 0 | 0 | 2 | t, f |
| T3_measured | category | 0 | 0 | 2 | t, f |
| TT4_measured | category | 0 | 0 | 2 | t, f |
| T4U_measured | category | 0 | 0 | 2 | t, f |
| FTI_measured | category | 0 | 0 | 2 | t, f |
| TBG_measured | category | 0 | 0 | 2 | f, t |
| discordant | category | 0 | 0 | 2 | No, Yes |
| request_date | datetime64\[ns\] | 0 | 0 | 518 | 1984-11-29 00:00:00, 1986-07-17 00:00:00, 1984-11-08 00:00:00, 1985-10-09 00:00… |
| TBG | float64 | 8821 | 96.28 | 66 | 24.0, 27.0, 28.0, 20.0, 23.0, 29.0, 22.0, 25.0, 21.0, 30.0 |
| T3 | float64 | 2596 | 28.33 | 85 | 1.8, 2.0, 1.9, 2.1, 1.7, 2.2, 1.6, 2.3, 1.5, 2.4 |
| TSH | float64 | 834 | 9.1 | 369 | 0.1, 1.3, 1.1, 1.4, 1.2, 1.5, 1.6, 1.9, 1.7, 0.2 |
| T4U | float64 | 801 | 8.74 | 176 | 0.96, 0.91, 0.93, 0.99, 0.97, 0.95, 1.01, 0.9, 1.0, 0.94 |
| FTI | float64 | 794 | 8.67 | 323 | 107.0, 100.0, 104.0, 109.0, 114.0, 106.0, 115.0, 96.0, 97.0, 93.0 |
| TT4 | float64 | 434 | 4.74 | 287 | 101.0, 98.0, 93.0, 91.0, 95.0, 102.0, 99.0, 90.0, 96.0, 105.0 |
| age | float64 | 4 | 0.04 | 96 | 60.0, 62.0, 72.0, 59.0, 61.0, 70.0, 57.0, 73.0, 58.0, 56.0 |

</details>

### Target distribution

| discordant | count | pct |
|---|---|---|
| No | 8965 | 97.85 |
| Yes | 197 | 2.15 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| age | 9158 | 52.1017 | 18.9114 | 1 | 97 |
| TSH | 8328 | 5.21943 | 24.1868 | 0.005 | 530 |
| T3 | 6566 | 1.97065 | 0.887711 | 0.05 | 18 |
| TT4 | 8728 | 108.704 | 37.5253 | 2 | 600 |
| T4U | 8361 | 0.976067 | 0.200377 | 0.17 | 2.33 |
| FTI | 8368 | 113.644 | 41.5538 | 1.4 | 881 |
| TBG | 341 | 29.9784 | 21.3046 | 0.1 | 200 |

### Categorical features

<details>
<summary>Show the table (50 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| FTI_measured | 1 | t | 8368 | 91.33 |
| FTI_measured | 2 | f | 794 | 8.67 |
| I131_treatment | 1 | f | 8993 | 98.16 |
| I131_treatment | 2 | t | 169 | 1.84 |
| T3_measured | 1 | t | 6566 | 71.67 |
| T3_measured | 2 | f | 2596 | 28.33 |
| T4U_measured | 1 | t | 8361 | 91.26 |
| T4U_measured | 2 | f | 801 | 8.74 |
| TBG_measured | 1 | f | 8821 | 96.28 |
| TBG_measured | 2 | t | 341 | 3.72 |
| TSH_measured | 1 | t | 8328 | 90.9 |
| TSH_measured | 2 | f | 834 | 9.1 |
| TT4_measured | 1 | t | 8728 | 95.26 |
| TT4_measured | 2 | f | 434 | 4.74 |
| discordant | 1 | No | 8965 | 97.85 |
| discordant | 2 | Yes | 197 | 2.15 |
| goitre | 1 | f | 9078 | 99.08 |
| goitre | 2 | t | 84 | 0.92 |
| hypopituitary | 1 | f | 9160 | 99.98 |
| hypopituitary | 2 | t | 2 | 0.02 |
| lithium | 1 | f | 9069 | 98.98 |
| lithium | 2 | t | 93 | 1.02 |
| on_antithyroid_medication | 1 | f | 9046 | 98.73 |
| on_antithyroid_medication | 2 | t | 116 | 1.27 |
| on_thyroxine | 1 | f | 7923 | 86.48 |
| on_thyroxine | 2 | t | 1239 | 13.52 |
| pregnant | 1 | f | 9055 | 98.83 |
| pregnant | 2 | t | 107 | 1.17 |
| psych | 1 | f | 8744 | 95.44 |
| psych | 2 | t | 418 | 4.56 |
| query_hyperthyroid | 1 | f | 8512 | 92.91 |
| query_hyperthyroid | 2 | t | 650 | 7.09 |
| query_hypothyroid | 1 | f | 8533 | 93.13 |
| query_hypothyroid | 2 | t | 629 | 6.87 |
| query_on_thyroxine | 1 | f | 9009 | 98.33 |
| query_on_thyroxine | 2 | t | 153 | 1.67 |
| request_date | 1 | 1984-11-29 00:00:00 | 44 | 0.48 |
| request_date | 2 | 1986-07-17 00:00:00 | 42 | 0.46 |
| request_date | 3 | 1984-11-08 00:00:00 | 41 | 0.45 |
| request_date | 4 | 1985-10-09 00:00:00 | 39 | 0.43 |
| request_date | 5 | 1985-05-23 00:00:00 | 39 | 0.43 |
| sex | 1 | F | 6064 | 66.19 |
| sex | 2 | M | 2792 | 30.47 |
| sex | 3 | &lt;NA> | 306 | 3.34 |
| sick | 1 | f | 8818 | 96.25 |
| sick | 2 | t | 344 | 3.75 |
| thyroid_surgery | 1 | f | 9028 | 98.54 |
| thyroid_surgery | 2 | t | 134 | 1.46 |
| tumor | 1 | f | 8921 | 97.37 |
| tumor | 2 | t | 241 | 2.63 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-82d4-78dd-85f8-97b7b2a6dcda |
| checksum | v2:40f0c01228053b156f51eb4d48c8e12b203dbaf1e25b59ed94909f14b44b5fae |
| built_at | 2026-12-14T03:09:08+00:00 |
| path | thyroid_discordant_archive/01a27286-82d4-78dd-85f8-97b7b2a6dcda |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
