---
report_format: data-foundry-report-v2
unique_name: duolingo_spaced_repetition_recall_1m
container_format: 2
checksum: v2:2cb1c217d8cc9c6464e5580b03d7aefe23841e222ea2c038da5136635174c515
build:
  uuid: 01a272c1-af6e-7f13-9752-3629fcf542dc
  checksum: v2:2cb1c217d8cc9c6464e5580b03d7aefe23841e222ea2c038da5136635174c515
  built_at: '2026-12-14T04:13:59+00:00'
  path: duolingo_spaced_repetition_recall_1m/01a272c1-af6e-7f13-9752-3629fcf542dc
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
  n_rows: 12116635
  n_features: 8
  dtypes:
    category: 5
    datetime64[ns]: 1
    float64: 1
    int64: 2
  n_test_dataset_rows: null
task:
  target: session_more_than_half_correct
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: session_more_than_half_correct
  time_on: timestamp
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: days
  reason: All learners are eligible and may recur; no learner holdout. Actual timestamps
    are sorted, with all training clocks strictly before each test window minus the
    gap. No learner partition. The current correct count is excluded from predictors;
    the learner ID is an input. The newest day is partial (ends 16:14:57 UTC) but
    as full per hour as earlier days. The timestamp marks the lesson's end, so the
    label exists at the recorded time and the one-day gap is longer than the label's
    delay; the source names no refit cadence, so the daily windows are our assumption.
    Fit on the training side only and predict each test row from its own covariates
    with frozen model state; no other test rows, future histories, test-block statistics
    or held-out labels from another split may enter a prediction.
  n_train:
    min: 9101009
    max: 11116635
  n_test:
    min: 500000
    max: 500000
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: session_more_than_half_correct
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted: {}
decisions:
- Session performance criterion
---

# duolingo_spaced_repetition_recall_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `session_more_than_half_correct`, scored with `roc_auc` on temporal splits by `timestamp`. 12,116,635 rows and 8 features. Source: Other (2016).

Built as `01a272c1-af6e-7f13-9752-3629fcf542dc` on 2026-12-14. See [Build](#build).

## In brief

**Question.** From a learner's prior practice of a word, will they get more than half of its exercises right in their next session?

**Use case.** A language-learning application estimates, before a session, whether a learner will recall a word in most of its exercises, from the learner and their prior practice, as the source's own evaluation ranks it.

**One row.** One learner-word lesson or practice session in Duolingo's six-language historical logs, 28 February to 12 March 2013.

**Predicted.** Probability that more than half of the session's exercises on the word are right: positive when twice the correct count exceeds the exercise count. This is the source's own binary evaluation label (round of the fraction), not its conditional mean.

**Known at prediction time.** The learner, course, lexical tag, prior exposure and correct-answer counts, the time from the word's last practice to the end of the learner's previous lesson, and the clock, all known before the session; not the session's own exercise count, which failed lessons cut short. The timestamp marks the lesson's end, when the label exists. Each test row is predicted from the training-side model and its own inputs alone.

**What the test data stands for.** Three later one-day test windows with earlier training and a one-day gap; learners may recur. Each train side holds every earlier session, of which a benchmark samples 1M; each test window keeps at most 500k sessions, drawn at random. Scores of the earlier fixed draw (1M training, 111,111 test sessions) are not copied as qualification.

**Our changes to the source.** Replace expected-fraction regression with the source's binary evaluation label, more than half right. The label is coarsened, not filtered. Drop the session's exercise count; keep the learner id as an input; seven source inputs plus the learner, equal record weights, temporal-only windows.

> **Use case fit: approximate (a stand-in with a known gap).** Session performance includes learning and feedback within practice, and the label's cutoff allows fewer misses at some exercise counts than others, which the inputs do not see. The timestamp marks the lesson's end (measured), so the label exists at the recorded time; the one-day gap is a curator choice, longer than the label's delay.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/duolingo_spaced_repetition_recall.md`](../../../../curation/records/duolingo_spaced_repetition_recall.md)
- The original source: <https://doi.org/10.18653/v1/P16-1174>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/duolingo_spaced_repetition_recall/`. To get them:

```text
Obtain settles.acl16.learning_traces.13m.csv.gz, file 3091087, from version 1.0 of
https://doi.org/10.7910/DVN/N8XJME and place it in local-data-warehouse/duolingo_spaced_repetition_recall/.
Official data API: https://dataverse.harvard.edu/api/access/datafile/3091087.
Use the X-Dataverse-key header if authentication is needed, without saving a token in URLs or source code.
Verify MD5 0a1cae5eb7ad4b0bd9c0de91d74fcced and 379004009 bytes.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/duolingo_spaced_repetition_recall_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/duolingo_spaced_repetition_recall_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.18653/v1/P16-1174 |
| year | 2016 |
| domain | education |
| license | CC BY-NC 4.0 |
| data_tags | Non-IID, Temporal |
| reference | settles-meeder-2016-trainable |
| rows x columns | 12,116,635 x 9 |
| task.target | session_more_than_half_correct |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | session_more_than_half_correct |
| task.time_on | timestamp |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | AUC of the predicted recall against round(p), pooled over sessions |
| reference | https://github.com/duolingo/halflife-regression/blob/master/evaluation.r |
| definition | area under the ROC curve |

<details>
<summary>Feature types: 5 categorical, 0 string, 1 datetime</summary>

- categorical (5): `user_id`, `learning_language`, `ui_language`, `lexeme_string`, `session_more_than_half_correct`
- string (0): none
- datetime (1): `timestamp`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@inproceedings{settles-meeder-2016-trainable,
  title = {A Trainable Spaced Repetition Model for Language Learning},
  author = {Settles, Burr and Meeder, Brendan},
  booktitle = {Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics},
  pages = {1848--1858}, year = {2016}, doi = {10.18653/v1/P16-1174},
  url = {https://aclanthology.org/P16-1174/}
}
```

</details>

## Sample rows

The first 5 of 12,116,635 rows of the final frame (the oldest rows: the frame is sorted by `timestamp`). Cells are cut at 40 characters.

| session_more_than_half_correct | timestamp | user_id | learning_language | ui_language | lexeme_string | history_seen | history_correct | delta_to_previous_lesson |
|---|---|---|---|---|---|---|---|---|
| No | 2013-02-28 18:28:01 | u:FO | de | en | frau/frau&lt;n>&lt;f>&lt;sg>&lt;nom> | 6 | 5 | nan |
| Yes | 2013-02-28 18:28:01 | u:FO | de | en | der/der&lt;det>&lt;def>&lt;m>&lt;sg>&lt;nom> | 4 | 3 | nan |
| Yes | 2013-02-28 18:28:01 | u:FO | de | en | das/das&lt;det>&lt;def>&lt;nt>&lt;sg>&lt;nom> | 4 | 4 | nan |
| Yes | 2013-02-28 18:28:01 | u:FO | de | en | lernt/lernen&lt;vblex>&lt;pri>&lt;p3>&lt;sg> | 6 | 4 | nan |
| No | 2013-02-28 18:28:01 | u:FO | de | en | die/die&lt;det>&lt;def>&lt;f>&lt;sg>&lt;nom> | 4 | 4 | nan |

## Curation notes

We start with settles.acl16.learning_traces.13m.csv.gz, Harvard Dataverse version 1.0, file 3091087.

- Prediction contract: estimate session performance before the session, from the learner's prior practice of the word and the context. The session's exercise count (session_seen) is not an input (Andrej, 2026-11-24, review issue 10 B): it is the realized count, known when the session ends, failed lessons end early (lessons under 15 exercises, 7.9% of rows, fall below 75% in 23-33% of cases), and the source's own models never use it. The recorded timestamp marks the lesson's end (the gap to the learner's next stamp grows 2.22 s per exercise of the later lesson), and the label exists at that time.
- Practical purpose and changed estimand: the former regression estimated E[K/N | X], expected fraction correct. This version estimates P(2K > N | X), the source's own binary evaluation event (its `evaluation.r` scores `roc(round(p) ~ pp)`; R rounds 0.5 down, so exactly half is negative). Both concern session performance, but one does not recover the other. The label still depends on the exercise count (an odd count cannot split evenly), though the count is not an input. No rows are removed for having a particular outcome.
- Label construction: use original integer session_correct K and session_seen N to define Yes if 2*K > N, No otherwise (exactly half is No, as the source rounds). Verify the published p_recall equals K/N, remove identity-aware source copies before coarsening, and drop p_recall, session_correct, session_seen and lexeme_id from model data. Coarsening before source-copy removal could collapse distinct events; source-copy removal precedes it here.
- Training and evaluation: diagnostics fit binary-log-loss classifiers and score roc_auc, with log loss also reported. Benchmark methods retain their own training objective. AUROC evaluates ranking of this binary event, not expected fraction, probability calibration or accuracy at a fixed action threshold. Equal weight per existing record; no exercise/denominator weighting, class balancing or label smoothing. The label's cutoff on the fraction is not a threshold on predicted probabilities.
- Label choice (Andrej, 2026-11-24, review issue 11 B): the source's own label replaces Myunghwan's 75% cutoff of 2026-11-03. Without the exercise count both labels carry the same signal (ROC AUC 0.618 and 0.619, LightGBM, three shipped windows), and the source's label needs no curator-chosen cutoff.
- Identity-aware deduplication removes 81 exact source profiles with user_id retained. The learner id stays an input (Andrej, 2026-11-24, review issue 13 B): the application always knows its learner, 71-74% of test rows come from learners seen in training, and it adds 0.005-0.011 ROC AUC; the source's own models do not use it. The source lexeme_id is opaque and dropped; lexeme_string is a lexical and morphological tag, not free prose: the release has 19,279 lexeme_id values and 18,781 lexeme_string tags (at most 3 ids per tag). No current correct count or fraction remains as a predictor.
- Convert Unix timestamp to UTC-referenced datetime, retained as context and split key. Sort actual timestamps by the base class, not approximate source file order. Three March 12/11/10 2013 one-day windows use expanding history with a one-day gap; newest day is partial, ending 16:14:57 UTC. The row budget: each train side holds every earlier session (9,101,009 to 11,116,635 rows, 70.8% to 86.5% of the 12,854,145, before the gap), and a benchmark samples 1M of them; each test window keeps at most 500k of its sessions (the collection's budget, 2026-11-24, Andrej, issue 12 B, which replaced the fixed draw of 1M training and 111,111 test sessions). The original paper's single file-order 90/10 cut is not reproduced.
- Counter consistency from prior full-source verification: both prior counters match preceding history plus the preceding session in 98.18% of 6,992,475 strictly later visible learner-word pairs; exposure and correct counters decrease in 0.328% and 0.305%. Causes are unknown. Keep source histories rather than reconstructing left-truncated history. These observations do not demonstrate current-outcome leakage.
- The release holds no first encounter of a word: history_seen is at least 1 on every row, also on each learner-word pair's first row in the release. delta matches the gap to the pair's previous logged session in 88.0% of the rows that follow one; it is longer by the 1-second rounding in 11.5% and shorter in 0.45%, where a session is missing from the log, independent of the previous outcome.
- The lag as an input (Andrej, 2026-11-24, review issue 9 D): the timestamp marks a lesson's end, so the published delta runs from the word's last practice to this lesson's end and holds this lesson's own length, which a failed lesson cuts short. It is replaced by delta_to_previous_lesson, the time from the word's last practice to the end of the learner's previous lesson, known when this lesson starts; it is 0 where the word was practised in that previous lesson (27.6% of rows) and missing where that lesson is not in the release or comes before the last practice (15.7%). It leaves out the break before this lesson, which cannot be told apart from the lesson's length. It is built from the learner's earlier lesson times, as history_seen counts earlier sessions, and uses no label. Measured (LightGBM, three shipped days): ROC AUC 0.624-0.627 with it, 0.628-0.630 with the published delta, 0.621-0.624 with no lag.
- Source and limits: 83.886% of raw sessions are all correct and 58.937% have one exercise. Keep all genuine outcomes. Paper/archive first-90% mean recall differs, 0.859 versus 0.896172; historical paper scores are not reproduced results for this archive. The 2016 ACL paper/code predate this Dataverse deposit released 2017-12-14. The source added lexeme_string to the release; original experiments used lexeme_id.
- Curator decisions (Myunghwan, latest 2026-11-03): selected inclusive >=75% session-performance classification and AUROC (re-targeted to the source's round(p) on 2026-11-24, Andrej, issue 11 B); this supersedes the earlier fraction/RMSE choice. Keep numerical session_seen (dropped on 2026-11-24, Andrej, issue 10 B), equal records, temporal-only windows, one-day gap and no learner reservation; the 1M/111111 caps he approved became whole training sides under the `_1m` name on 2026-11-24 (Andrej, issue 12 B). The curator selected the formulation after seeing exploratory outer-window results. Model iteration selection uses inner validation, but these inspected dates are not a pristine confirmatory test of the formulation choice. No automated cutoff sweep was used. Final inclusion, warning acceptance and build/commit remain separate decisions.
- Metric provenance: Settles and Meeder (2016), section 4.1, deliberately use MAE for strength displays and AUC/half-life correlation for ranking; the source's AUC is computed on round(p), this dataset's label, pooled over rows, which is the metric here. The source display-MAE criterion answers a different quantitative target (MET-1, MET-2, MET-8, MET-11). Unit of the score: pooled AUROC ranks rows across learners and lessons, while a practice scheduler ranks one learner's words; within a lesson (mean over test lessons holding both classes) LightGBM scored 0.644-0.652 with session_seen as an input, 0.581-0.590 without it, against 0.666-0.672 pooled (2026-11-21, three windows, before session_seen was dropped). The metric stays pooled AUROC; this is a note on what it measures.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): fit preprocessing and the model on this split's training rows only, freeze learned state, and predict each test session from its own seven supplied covariates. No feature, model step or update may use other test rows, test-block statistics, future histories or held-out labels from another split. Batching is allowed only when each prediction is invariant to adding, removing, reordering or changing unrelated test rows; equal timestamps grant no ordering access. A later test row's history_correct can reveal an earlier session's correct count: a feature-only same-test successor attack recovers 3.32-5.18% of test labels at 99.97-100% precision, increasing the frozen honest model's AUROC by 0.0210-0.0349 across three windows. These are evaluation leaks; each row's own prior histories remain legitimate. The benchmark must check methods against this protocol and exclude test-block learning. Downstream enforcement is required, not established by a dataset check or this build.
- Final scientific review (2026-11-03, Myunghwan): approved inclusion as implemented with the documented conditional realized-N, clock/label-arrival, source-history, short-period and exploratory-selection limitations. The practical purpose is session-performance estimation via probability of achieving at least 75%, not expected fraction correct or source-defined mastery. Issue 6 is closed; there are no check warnings to accept. Build, commit and publication require a separate request.
- Split walk (the split decision tree, SPLIT-36, from the record's collection type Dated Event Log): [LOG.meets] the model meets practice sessions after the data, cases after the data → Order and windows step → [ORDER.order] the session timestamp is recorded: yes → [ORDER.windows] three one-day test windows, each training on at least half the rows: yes → leaf L-ORDER.windows, Temporal · windows on the time key, the split the definition ships (`split_leaf`; whole training sides under the collection's row budget since 2026-11-24, Andrej, issue 12 B). The gap follows the gap rules: the label's delay lies within the timestamp's resolution, which needs no gap; the gap is open for the curator.

Apply the temporal windows to the full release; each train side holds every earlier session and a benchmark samples 1M of them; each test window keeps at most 500k sessions. This does not reproduce the paper's single file-order cutoff. All learners are eligible; the learner id is an input.

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 day, walking back from the newest data, newest first; train is all earlier data up to a gap of 1 days. The test windows by `timestamp`, as listed: 2013-03-12 to 2013-03-12 16:14:57 (500,000 test, 11,116,635 train rows); 2013-03-11 00:00:04 to 2013-03-11 23:59:59 (500,000 test, 10,067,081 train rows); 2013-03-10 to 2013-03-10 23:59:58 (500,000 test, 9,101,009 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

All learners are eligible and may recur; no learner holdout. Actual timestamps are sorted, with all training clocks strictly before each test window minus the gap. No learner partition. The current correct count is excluded from predictors; the learner ID is an input. The newest day is partial (ends 16:14:57 UTC) but as full per hour as earlier days. The timestamp marks the lesson's end, so the label exists at the recorded time and the one-day gap is longer than the label's delay; the source names no refit cadence, so the daily windows are our assumption. Fit on the training side only and predict each test row from its own covariates with frozen model state; no other test rows, future histories, test-block statistics or held-out labels from another split may enter a prediction.

3 repeat(s) x 1 fold(s) with seed 4267; train 9,101,009 to 11,116,635 rows, test 500,000 rows. Prediction horizon: 1 days. Gap between train and test: 1 days. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 11116635 | 500000 | 2013-02-28 18:28:01 | 2013-03-10 23:59:58 | 2013-03-12 00:00:00 | 2013-03-12 16:14:57 |
| 1 | 0 | 10067081 | 500000 | 2013-02-28 18:28:01 | 2013-03-09 23:59:58 | 2013-03-11 00:00:04 | 2013-03-11 23:59:59 |
| 2 | 0 | 9101009 | 500000 | 2013-02-28 18:28:01 | 2013-03-08 23:59:59 | 2013-03-10 00:00:00 | 2013-03-10 23:59:58 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows duolingo_spaced_repetition_recall_1m`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Mar 2013 | Tue | 500000 | 0.917 | Yes 89.0% (about 445,150) | Yes 89.3% (about 9,926,043) | 0.022 | user_id (0.02), delta_to_previous_lesson (0.01), lexeme_string (0.00) | 0.2762 |
| 1 | Mar 2013 | Mon | 500000 | 0.831 | Yes 89.2% (about 446,250) | Yes 89.6% (about 9,015,574) | 0.025 | delta_to_previous_lesson (0.02), user_id (0.02), lexeme_string (0.01) | 0.2573 |
| 2 | Mar 2013 | Sun | 500000 | 0.751 | Yes 89.5% (about 447,400) | Yes 89.0% (about 8,103,538) | 0.025 | delta_to_previous_lesson (0.02), user_id (0.02), lexeme_string (0.01) | 0.2878 |

## Decisions

### 1. Session performance criterion

Coarsen observed session accuracy into the source's round(p) event; exclude the exercise count and the outcome ingredients, and preserve the conditional performance-estimation meaning.

| measure | value |
|---|---|
| source rows | 12854226 |
| learners | 115222 |
| lexeme ids | 19279 |
| lexeme strings | 18781 |
| source fraction = 0 | 906340 |
| source fraction = 1 | 10782942 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 109,049,715 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 109,049,715 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| user_id | category | 0 | 0 | 114795 | u:bcH_, u:IY_, u:g2Ev, u:gWfj, u:NPs, u:cpBu, u:goA, u:vxt, u:b5GM, u:hNfg |
| learning_language | category | 0 | 0 | 6 | en, es, fr, de, it, pt |
| ui_language | category | 0 | 0 | 4 | en, es, pt, it |
| lexeme_string | category | 0 | 0 | 18637 | a/a&lt;det>&lt;ind>&lt;sg>, is/be&lt;vbser>&lt;pri>&lt;p3>&lt;sg>, eats/eat&lt;vblex>&lt;pri>&lt;p3>&lt;sg>, we/… |
| session_more_than_half_correct | category | 0 | 0 | 2 | Yes, No |
| timestamp | datetime64\[ns\] | 0 | 0 | 573339 | 2013-03-07 22:36:13, 2013-03-10 23:42:07, 2013-03-07 20:10:17, 2013-03-05 15:51… |
| delta_to_previous_lesson | float64 | 1.93331e+06 | 15.96 | 1.31888e+06 | 0.0, 1.0, 169.0, 161.0, 138.0, 154.0, 146.0, 143.0, 153.0, 152.0 |
| history_seen | int64 | 0 | 0 | 5821 | 3, 4, 2, 5, 6, 7, 1, 8, 9, 10 |
| history_correct | int64 | 0 | 0 | 4756 | 3, 2, 4, 5, 1, 6, 7, 8, 9, 10 |

### Target distribution

| session_more_than_half_correct | count | pct |
|---|---|---|
| Yes | 10809336 | 89.21 |
| No | 1307299 | 10.79 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| history_seen | 1.21166e+06 | 22.0789 | 131.304 | 1 | 13475 |
| history_correct | 1.21166e+06 | 19.4232 | 113.373 | 1 | 12847 |
| delta_to_previous_lesson | 1.01826e+06 | 609891 | 2.09642e+06 | 0 | 4.02932e+07 |

### Categorical features

<details>
<summary>Show the table (26 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| learning_language | 1 | en | 472670 | 39.01 |
| learning_language | 2 | es | 320835 | 26.48 |
| learning_language | 3 | fr | 176969 | 14.61 |
| learning_language | 4 | de | 136323 | 11.25 |
| learning_language | 5 | it | 75127 | 6.2 |
| lexeme_string | 1 | a/a&lt;det>&lt;ind>&lt;sg> | 11600 | 0.96 |
| lexeme_string | 2 | is/be&lt;vbser>&lt;pri>&lt;p3>&lt;sg> | 9424 | 0.78 |
| lexeme_string | 3 | eats/eat&lt;vblex>&lt;pri>&lt;p3>&lt;sg> | 8648 | 0.71 |
| lexeme_string | 4 | we/prpers&lt;prn>&lt;subj>&lt;p1>&lt;mf>&lt;pl> | 6960 | 0.57 |
| lexeme_string | 5 | are/be&lt;vbser>&lt;pres> | 6559 | 0.54 |
| session_more_than_half_correct | 1 | Yes | 1080487 | 89.17 |
| session_more_than_half_correct | 2 | No | 131177 | 10.83 |
| timestamp | 1 | 2013-03-07 22:36:13 | 27 | 0 |
| timestamp | 2 | 2013-03-10 23:42:07 | 27 | 0 |
| timestamp | 3 | 2013-03-07 20:10:17 | 25 | 0 |
| timestamp | 4 | 2013-03-05 15:51:10 | 24 | 0 |
| timestamp | 5 | 2013-03-07 21:34:07 | 24 | 0 |
| ui_language | 1 | en | 738994 | 60.99 |
| ui_language | 2 | es | 342476 | 28.26 |
| ui_language | 3 | pt | 90016 | 7.43 |
| ui_language | 4 | it | 40178 | 3.32 |
| user_id | 1 | u:bcH_ | 1861 | 0.15 |
| user_id | 2 | u:IY_ | 795 | 0.07 |
| user_id | 3 | u:g2Ev | 678 | 0.06 |
| user_id | 4 | u:gWfj | 669 | 0.06 |
| user_id | 5 | u:NPs | 655 | 0.05 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a272c1-af6e-7f13-9752-3629fcf542dc |
| checksum | v2:2cb1c217d8cc9c6464e5580b03d7aefe23841e222ea2c038da5136635174c515 |
| built_at | 2026-12-14T04:13:59+00:00 |
| path | duolingo_spaced_repetition_recall_1m/01a272c1-af6e-7f13-9752-3629fcf542dc |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
