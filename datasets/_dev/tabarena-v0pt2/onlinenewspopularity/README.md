---
report_format: data-foundry-report-v2
unique_name: onlinenewspopularity
container_format: 2
checksum: v2:9c9e7f06a61a1007044de6d024091ddaaa850618c55259b73bbe2749643a4f02
build:
  uuid: 01a27284-4bb2-70ed-9149-e09ff55e7740
  checksum: v2:9c9e7f06a61a1007044de6d024091ddaaa850618c55259b73bbe2749643a4f02
  built_at: '2026-12-14T03:06:46+00:00'
  path: onlinenewspopularity/01a27284-4bb2-70ed-9149-e09ff55e7740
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
  n_rows: 39643
  n_features: 39
  dtypes:
    category: 1
    datetime64[ns]: 1
    float64: 38
  n_test_dataset_rows: null
task:
  target: log_shares
  problem_type: regression
  metric: rmsle
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: publication_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: weeks
  time_gap: 1
  time_gap_unit: weeks
  reason: 'Expanding-window temporal splits: 9 test windows of two calendar weeks
    (Sunday to Saturday), one every five weeks from 2014-03-09 to 2014-12-27 (CC 2026-11-11),
    newest first: 14-27 December, 9-22 November, 5-18 October, 31 August-13 September,
    27 July-9 August, 22 June-5 July, 18-31 May, 13-26 April and 9-22 March 2014,
    with 769, 1,003, 988, 902, 877, 855, 763, 785 and 699 articles (7,641). The windows
    are spread over 2014 instead of the newest nine (2014-08-24 to 2014-12-27, the
    windows until 2026-11-11): nothing in the editor''s use case ties the model to
    the autumn, the paper evaluates on rolling test sets from about July 2013 to December
    2014, and the share level falls through 2014 (mean log shares 7.53 to 7.60 in
    the windows of March to May, 7.37 to 7.45 in those of June to December), so the
    windows cover spring, summer, autumn and early winter. Nine windows are the 3
    x 3 splits an IID task of this size would get; the floor would admit more two-week
    windows, down to 30% of the articles, and nine were kept (CC 2026-11-11). A model
    is refit every two weeks and predicts the articles of the next two weeks before
    they are published, as in the paper''s rolling windows of L = 1,000 predictions
    (Sec. 3.1, p. 7; 1,000 articles are two to three weeks of Mashable''s output).
    The one-week gap keeps the training labels to shares that had settled at the cutoff
    (the paper: the shares of some articles younger than 4 days had not, Sec. 2.1,
    p. 3). The labels are the counts at the 2015-01-08 crawl for train and test alike,
    so the gap stands in for the settling time only. The paper trains on a sliding
    window of W = 10,000 articles; we expand the train side, which keeps a full season
    before the first window and scored no lower on the windows used until 2026-11-11
    (R^2 0.158 expanding, 0.146 sliding).'
  n_train:
    min: 21234
    max: 38385
  n_test:
    min: 699
    max: 1003
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_rows_unused
  accepted:
    splits_feature_missing_in_test: 'Decided (Lennart, 2026-11-11): `kw_min_min` is
      -1 (missing) for every 2014 article, so every test window lacks it (curation_comments).'
decisions:
- Publication date from the URL; `timedelta` and the weekday flags dropped
- 'LDA topic columns dropped: one topic model, fitted on all texts'
- 'The newest articles kept: their shares had settled'
---

# onlinenewspopularity

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_shares`, scored with `rmsle` on temporal splits by `publication_date`. 39,643 rows and 39 features. Source: UCI (2015).

Built as `01a27284-4bb2-70ed-9149-e09ff55e7740` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How often will a Mashable article be shared?

**Use case.** Before publishing, a news editor estimates an article's shares and tries changes to the article and its publication day, as the source's decision-support system does (Fernandes et al. 2015).

**One row.** One article published on Mashable from 7 January 2013 to 27 December 2014 (39,643 articles).

**Predicted.** The number of shares at the crawl of 8 January 2015, on a log scale; the source's popular/unpopular task cuts this count at 1,400.

**Known at prediction time.** Statistics of the text and page (word counts, title length, links, images, videos, sentiment, subjectivity, keywords), the channel (business, tech and others), the earlier Mashable articles it links to or shares keywords with and their shares at the crawl of 8 January 2015, and the publication date.

**What the test data stands for.** Each test window is two weeks of articles, nine windows one every five weeks from 9 March to 27 December 2014; training is every article published at least a week before, as for a model refit every two weeks.

**Our changes to the source.** We take the publication date from the URL and drop the weekday flags and the age column, which follow a later date for 24% of the articles, and the topic scores, fitted on all texts including the test ones.

> **Use case fit: direct (the rows, features and split mirror the use case).** Articles are scored before publication on later windows, as in the source's system. Two potential leaks are kept and noted, which do not make the fit approximate: the keyword and link statistics use other articles' shares at the crawl, and for half the test rows the keyword statistics include same-day articles published later (R² 0.158 with both, 0.135 and 0.143 without each, on the windows used until 2026-11-11).

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/onlinenewspopularity.md`](../../../../curation/records/onlinenewspopularity.md)
- The original source: <https://doi.org/10.24432/C5NS3V>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/onlinenewspopularity/`. To get them:

```text
mkdir -p local-data-warehouse/onlinenewspopularity
wget -P local-data-warehouse/onlinenewspopularity https://archive.ics.uci.edu/static/public/332/online+news+popularity.zip
unzip local-data-warehouse/onlinenewspopularity/online+news+popularity.zip -d local-data-warehouse/onlinenewspopularity

The zip (7,476,401 bytes, sha256 dba2ae526f62ccef6f2f8efb53b0268319f4d0d2719bb98d88958cfe31d58a22, files
dated 2015-05-31) holds OnlineNewsPopularity/OnlineNewsPopularity.csv and OnlineNewsPopularity.names; the
definition reads the CSV. UCI states the license (CC BY 4.0) on the dataset page; the articles themselves
belong to Mashable, so the release holds statistics of each article and its URL, not its text.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/onlinenewspopularity   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/onlinenewspopularity   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C5NS3V |
| year | 2015 |
| domain | technology & internet |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | fernandes2015proactive |
| rows x columns | 39,643 x 40 |
| task.target | log_shares |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | publication_date |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | sqrt(mean((log1p(y) - log1p(max(p, 0)))^2)); y >= 0, a prediction below 0 counts as 0 |
| reason | The paper's task is binary (shares > 1,400, a cut set for class balance), ranked by ROC AUC; we ship a regression on the shares, which ranks articles as well (ROC AUC 0.727 on the paper's label against 0.730 for a classifier), so the original target is not ours. Shares are a heavy-tailed count (1 to 843,300) whose error matters relative to the count, so RMSLE on the shares. |
| target scale | ships on the `log` scale for modelling; scored on the original scale after the inverse of `log` |

<details>
<summary>Feature types: 1 categorical, 0 string, 1 datetime</summary>

- categorical (1): `data_channel`
- string (0): none
- datetime (1): `publication_date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@inproceedings{fernandes2015proactive,
  author = {Fernandes, Kelwin and Vinagre, Pedro and Cortez, Paulo},
  title = {A Proactive Intelligent Decision Support System for Predicting the Popularity of Online News},
  booktitle = {Progress in Artificial Intelligence. 17th Portuguese Conference on Artificial Intelligence, EPIA 2015},
  series = {Lecture Notes in Computer Science},
  volume = {9273},
  pages = {535--546},
  publisher = {Springer},
  year = {2015},
  doi = {10.1007/978-3-319-23485-4_53}
}
```

</details>

## Sample rows

The first 5 of 39,643 rows of the final frame (the oldest rows: the frame is sorted by `publication_date`); 12 of 40 columns, the target first. Cells are cut at 40 characters.

| log_shares | n_tokens_title | n_tokens_content | n_unique_tokens | n_non_stop_unique_tokens | num_hrefs | num_self_hrefs | num_imgs | num_videos | average_token_length | num_keywords | kw_min_min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.13556 | 10 | 243 | 0.619247 | 0.824427 | 1 | 1 | 0 | 0 | 4.38272 | 10 | nan |
| 6.56667 | 9 | 255 | 0.604743 | 0.791946 | 3 | 1 | 1 | 0 | 4.91373 | 4 | nan |
| 6.74759 | 13 | 244 | 0.56 | 0.680272 | 3 | 2 | 1 | 0 | 4.42213 | 4 | nan |
| 7.78322 | 9 | 1115 | 0.424132 | 0.564539 | 21 | 21 | 20 | 0 | 4.63139 | 8 | nan |
| 9.74683 | 8 | 1207 | 0.410579 | 0.548969 | 24 | 24 | 42 | 0 | 4.71665 | 8 | nan |

## Curation notes

We start with OnlineNewsPopularity.csv from the UCI repository (dataset 332): Mashable articles published from 2013-01-07 to 2014-12-27, with 58 features extracted from each article's HTML and its shares at the crawl of 2015-01-08 (Fernandes et al. 2015). The R^2 values below are LightGBM on the 9 windows used until 2026-11-11 (the newest nine, 2014-08-24 to 2014-12-27), averaged over 3 seeds; they were not measured again on the windows of 2026-11-11.

- Prediction point: before publication. The source's system "analyzes articles prior to their publication" (abstract) and suggests changes to the article and its publication day; the earlier Mashable articles are known, with their shares at the crawl of 2015-01-08 (see the potential leaks below).
- Target: `log_shares`, the natural log of the shares at the crawl. The source's binary task (popular: more than 1,400 shares, a threshold "which resulted in a balanced 'popular'/'unpopular' class distribution in the first training set", Fernandes et al. 2015, Sec. 3.1) is a cut of this count. The paper's decision acts on a score, not a label: its optimiser raises each article's probability of the popular class by suggesting changes before publication (Sec. 2.2, 2.4). The two framings rank articles alike on our windows: the regression's predictions score ROC AUC 0.727 on the > 1,400 label, a classifier 0.730 (paired difference 0.003, SE 0.003; LightGBM, 3 seeds, the 9 windows used until 2026-11-11), so we keep the count.
- Time: the publication date comes from the URL, which Mashable's archived pages confirm; the URL is dropped.
- We drop `timedelta` and the seven weekday flags with `is_weekend`. They follow the authors' date, 1 to 5 days after the URL date for 24% of the articles, which is not known before publication and goes with the outcome (decision table).
- The six `data_channel_is_*` flags become one categorical `data_channel`, `other` when no flag is set.
- We drop one article whose text processing failed (counts in its rate columns, zero topic and sentiment values).
- Proxy missing values, set to missing: statistics of words, links or earlier articles that do not exist (no body words, no positive or negative words, a self-reference maximum of 0, the first day's keywords) and negative keyword statistics (-1 and averages that include it). The share count 1.59, the only one that is not a whole number (`kw_max_min` 111 rows, `self_reference_min_shares` 10, `self_reference_max_shares` 3; 120 rows), is set to missing with the averages that include it.
- We drop `n_non_stop_words`, which only repeats `n_tokens_content` > 0 (1 with body words, 0 without), and `rate_negative_words`, which is 1 - `rate_positive_words` in every row where both are defined.
- We drop the five LDA topic columns: the paper applied LDA "to all Mashable texts" (Sec. 2.1), test windows included, and without the texts it cannot be refitted per window (decision table).
- Potential leak, kept on purpose (LEAK-10 and LEAK-6 as amended 2026-10-26: the late cells cannot be located row by row, and the traceable part shows no gain; CC): the keyword and self-reference statistics hold other articles' share counts at the crawl of 2015-01-08, not at publication. They include the counts of articles from the gap week and from earlier in the same test window (at least 0.9% and 0.4% of the test rows of the windows used until 2026-11-11), whose shares an editor would have seen younger. On those windows, masking the 2,907 cells traced to an article less than 8 days older than the row changes R^2 by -0.0004, less than the spread over seeds (0.002). Without the keyword columns R^2 falls from 0.158 to 0.135, without the self-reference columns to 0.143. Revisit if a source with counts at publication appears.
- Potential leak, kept on purpose: the keyword statistics summarize the articles with an earlier authors' date, so for the shifted rows (51% of the test rows, 3,880 of 7,641, the newest window entirely; 80%, 6,627 of 8,289, on the windows used until 2026-11-11) they include articles of the same day published hours later. These bring no measurable gain on the windows used until 2026-11-11: the keyword columns lower the squared error by 0.0187 for shifted and 0.0264 for unshifted test articles (difference -0.008, standard error 0.008). The self-reference statistics come from the page's links at the crawl, so a link added after publication can point to a newer article; such links are rare (4 of 895 traceable articles link to an article 1 to 2 days newer, about what chance gives). The page counts (`num_hrefs`, `num_imgs` and the rest) are read at the crawl too.
- We keep the newest articles. The paper discarded articles less than three weeks old, but the shares of the 481 articles from 2014-12-18 on show no deficit (decision table).
- No duplicate rows; the URLs are unique.
- Text: the release holds statistics of the text only; a TF-IDF encoding of the URL slug does not help (R^2 0.152 with it).
- Columns recorded on one side of a window only (Lennart, 2026-11-11): `kw_min_min` is -1 (set to missing above) for every article of 2014 and recorded for most of 2013, so every test window lacks it while the train sides hold it. Kept: the data as published.

## Splits

Expanding-window temporal splits: 9 test window(s) of 2 weeks, starting at 2014-12-14, 2014-11-09, 2014-10-05, 2014-08-31, 2014-07-27, 2014-06-22, 2014-05-18, 2014-04-13, 2014-03-09, newest first; train is all earlier data up to a gap of 1 weeks. The test windows by `publication_date`, as listed: 2014-12-14 to 2014-12-27 (769 test, 38,385 train rows); 2014-11-09 to 2014-11-22 (1,003 test, 36,031 train rows); 2014-10-05 to 2014-10-18 (988 test, 33,583 train rows); 2014-08-31 to 2014-09-13 (902 test, 31,354 train rows); 2014-07-27 to 2014-08-09 (877 test, 29,269 train rows); 2014-06-22 to 2014-07-05 (855 test, 27,020 train rows); 2014-05-18 to 2014-05-31 (763 test, 24,996 train rows); 2014-04-13 to 2014-04-26 (785 test, 23,035 train rows); 2014-03-09 to 2014-03-22 (699 test, 21,234 train rows).

Expanding-window temporal splits: 9 test windows of two calendar weeks (Sunday to Saturday), one every five weeks from 2014-03-09 to 2014-12-27 (CC 2026-11-11), newest first: 14-27 December, 9-22 November, 5-18 October, 31 August-13 September, 27 July-9 August, 22 June-5 July, 18-31 May, 13-26 April and 9-22 March 2014, with 769, 1,003, 988, 902, 877, 855, 763, 785 and 699 articles (7,641). The windows are spread over 2014 instead of the newest nine (2014-08-24 to 2014-12-27, the windows until 2026-11-11): nothing in the editor's use case ties the model to the autumn, the paper evaluates on rolling test sets from about July 2013 to December 2014, and the share level falls through 2014 (mean log shares 7.53 to 7.60 in the windows of March to May, 7.37 to 7.45 in those of June to December), so the windows cover spring, summer, autumn and early winter. Nine windows are the 3 x 3 splits an IID task of this size would get; the floor would admit more two-week windows, down to 30% of the articles, and nine were kept (CC 2026-11-11). A model is refit every two weeks and predicts the articles of the next two weeks before they are published, as in the paper's rolling windows of L = 1,000 predictions (Sec. 3.1, p. 7; 1,000 articles are two to three weeks of Mashable's output). The one-week gap keeps the training labels to shares that had settled at the cutoff (the paper: the shares of some articles younger than 4 days had not, Sec. 2.1, p. 3). The labels are the counts at the 2015-01-08 crawl for train and test alike, so the gap stands in for the settling time only. The paper trains on a sliding window of W = 10,000 articles; we expand the train side, which keeps a full season before the first window and scored no lower on the windows used until 2026-11-11 (R^2 0.158 expanding, 0.146 sliding).

9 repeat(s) x 1 fold(s) with seed 4267; train 21,234 to 38,385 rows, test 699 to 1,003 rows. Prediction horizon: 2 weeks. Gap between train and test: 1 weeks.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 38385 | 769 | 2013-01-07 00:00:00 | 2014-12-06 00:00:00 | 2014-12-14 00:00:00 | 2014-12-27 00:00:00 |
| 1 | 0 | 36031 | 1003 | 2013-01-07 00:00:00 | 2014-11-01 00:00:00 | 2014-11-09 00:00:00 | 2014-11-22 00:00:00 |
| 2 | 0 | 33583 | 988 | 2013-01-07 00:00:00 | 2014-09-27 00:00:00 | 2014-10-05 00:00:00 | 2014-10-18 00:00:00 |
| 3 | 0 | 31354 | 902 | 2013-01-07 00:00:00 | 2014-08-23 00:00:00 | 2014-08-31 00:00:00 | 2014-09-13 00:00:00 |
| 4 | 0 | 29269 | 877 | 2013-01-07 00:00:00 | 2014-07-19 00:00:00 | 2014-07-27 00:00:00 | 2014-08-09 00:00:00 |
| 5 | 0 | 27020 | 855 | 2013-01-07 00:00:00 | 2014-06-14 00:00:00 | 2014-06-22 00:00:00 | 2014-07-05 00:00:00 |
| 6 | 0 | 24996 | 763 | 2013-01-07 00:00:00 | 2014-05-10 00:00:00 | 2014-05-18 00:00:00 | 2014-05-31 00:00:00 |
| 7 | 0 | 23035 | 785 | 2013-01-07 00:00:00 | 2014-04-05 00:00:00 | 2014-04-13 00:00:00 | 2014-04-26 00:00:00 |
| 8 | 0 | 21234 | 699 | 2013-01-07 00:00:00 | 2014-03-01 00:00:00 | 2014-03-09 00:00:00 | 2014-03-22 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows onlinenewspopularity`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2014 | 769 | 0.968 | mean 7.41, median 7.244, p10 6.58, p90 8.575 | mean 7.479, median 7.244, p10 6.56, p90 8.748 | 3.58 | kw_min_min (3.58), kw_max_max (1.49), kw_max_avg (1.12) | 0 |
| 1 | Nov 2014 | 1003 | 0.909 | mean 7.399, median 7.17, p10 6.611, p90 8.572 | mean 7.48, median 7.244, p10 6.559, p90 8.748 | 3.901 | kw_min_min (3.90), kw_max_max (1.82), kw_max_avg (1.12) | 0 |
| 2 | Oct 2014 | 988 | 0.847 | mean 7.374, median 7.17, p10 6.547, p90 8.537 | mean 7.492, median 7.313, p10 6.564, p90 8.764 | 4.275 | kw_min_min (4.27), kw_max_max (2.03), kw_max_avg (1.23) | 0 |
| 3 | Aug 2014 - Sep 2014 | 902 | 0.791 | mean 7.405, median 7.09, p10 6.503, p90 8.716 | mean 7.5, median 7.313, p10 6.569, p90 8.764 | 4.607 | kw_min_min (4.61), kw_max_max (2.19), kw_max_avg (1.21) | 0 |
| 4 | Jul 2014 - Aug 2014 | 877 | 0.738 | mean 7.392, median 7.244, p10 6.478, p90 8.601 | mean 7.499, median 7.313, p10 6.564, p90 8.764 | 5.047 | kw_min_min (5.05), kw_max_max (2.04), kw_avg_max (1.15) | 0 |
| 5 | Jun 2014 - Jul 2014 | 855 | 0.682 | mean 7.445, median 7.244, p10 6.656, p90 8.594 | mean 7.503, median 7.313, p10 6.561, p90 8.78 | 5.559 | kw_min_min (5.56), kw_max_max (2.54), kw_max_avg (1.63) | 0 |
| 6 | May 2014 | 763 | 0.631 | mean 7.567, median 7.378, p10 6.738, p90 8.745 | mean 7.503, median 7.313, p10 6.55, p90 8.78 | 6.176 | kw_min_min (6.18), kw_max_max (2.59), kw_max_avg (1.64) | 0 |
| 7 | Apr 2014 | 785 | 0.581 | mean 7.531, median 7.313, p10 6.622, p90 8.748 | mean 7.497, median 7.313, p10 6.541, p90 8.78 | 5.559 | kw_min_min (5.56), kw_max_max (2.88), kw_max_avg (2.41) | 0 |
| 8 | Mar 2014 | 699 | 0.536 | mean 7.599, median 7.313, p10 6.719, p90 8.995 | mean 7.48, median 7.313, p10 6.521, p90 8.764 | 6.214 | kw_min_min (6.21), kw_max_max (2.87), kw_max_avg (1.45) | 0 |

## Decisions

### 1. Publication date from the URL; `timedelta` and the weekday flags dropped

The weekday flags follow 2015-01-08 minus `timedelta`, a date 1 to 5 days after the URL date for 24% of the articles (all of December 2014), while Mashable's pages carry the URL date. Within a publication date, the shifted articles have more shares, and the shifted date is not known before publication.

| days the authors' date falls after the URL date | articles | mean log shares relative to the same URL date | standard error | articles before April 2014 | their mean |
|---|---|---|---|---|---|
| 0 | 30181 | -0.01 | 0.005 | 22295 | -0.004 |
| 1 | 7059 | 0.038 | 0.011 | 427 | 0.205 |
| 2 | 1464 | 0.024 | 0.022 | 0 |  |
| 3 | 677 | 0.009 | 0.034 | 0 |  |
| 4 | 235 | -0.003 | 0.054 | 0 |  |
| 5 | 28 | -0.257 | 0.156 | 0 |  |

### 2. LDA topic columns dropped: one topic model, fitted on all texts

Every channel loads on the same topics in both years, so there is one topic model, and the paper says it was fitted on all Mashable texts (Sec. 2.1, p. 4), the test windows' texts included. The columns cannot be refitted per window and carry no measurable signal (R^2 0.158 with and without them).

| data_channel | year | LDA_00 | LDA_01 | LDA_02 | LDA_03 | LDA_04 |
|---|---|---|---|---|---|---|
| business | 2013 | 0.66 | 0.08 | 0.07 | 0.06 | 0.13 |
| business | 2014 | 0.65 | 0.08 | 0.09 | 0.08 | 0.11 |
| entertainment | 2013 | 0.07 | 0.44 | 0.08 | 0.34 | 0.07 |
| entertainment | 2014 | 0.06 | 0.41 | 0.1 | 0.37 | 0.06 |
| lifestyle | 2013 | 0.16 | 0.07 | 0.07 | 0.1 | 0.61 |
| lifestyle | 2014 | 0.21 | 0.06 | 0.09 | 0.2 | 0.44 |
| other | 2013 | 0.06 | 0.17 | 0.06 | 0.65 | 0.06 |
| other | 2014 | 0.06 | 0.12 | 0.06 | 0.7 | 0.07 |
| social_media | 2013 | 0.4 | 0.08 | 0.19 | 0.17 | 0.16 |
| social_media | 2014 | 0.37 | 0.08 | 0.2 | 0.2 | 0.15 |
| tech | 2013 | 0.08 | 0.07 | 0.11 | 0.06 | 0.69 |
| tech | 2014 | 0.07 | 0.06 | 0.11 | 0.06 | 0.69 |
| world | 2013 | 0.07 | 0.05 | 0.68 | 0.08 | 0.12 |
| world | 2014 | 0.06 | 0.06 | 0.66 | 0.07 | 0.14 |

### 3. The newest articles kept: their shares had settled

The paper dropped articles under three weeks old, but the release keeps them; the last weeks show no deficit of shares against the weeks before.

| week | articles | median_shares | share_at_least_1400 |
|---|---|---|---|
| 2014-10-27/2014-11-02 | 515 | 1200 | 0.44 |
| 2014-11-03/2014-11-09 | 498 | 1300 | 0.48 |
| 2014-11-10/2014-11-16 | 498 | 1400 | 0.5 |
| 2014-11-17/2014-11-23 | 511 | 1300 | 0.48 |
| 2014-11-24/2014-11-30 | 362 | 1400 | 0.52 |
| 2014-12-01/2014-12-07 | 484 | 1200 | 0.44 |
| 2014-12-08/2014-12-14 | 487 | 1100 | 0.42 |
| 2014-12-15/2014-12-21 | 451 | 1300 | 0.46 |
| 2014-12-22/2014-12-28 | 288 | 1600 | 0.65 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_rows_unused`: 489 row(s) (1.2%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)

Accepted on purpose:

- `splits_feature_missing_in_test`: Decided (Lennart, 2026-11-11): `kw_min_min` is -1 (missing) for every 2014 article, so every test window lacks it (curation_comments).

## Data checks

### Feature summary

<details>
<summary>Show the table (40 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| data_channel | category | 0 | 0 | 7 | world, tech, entertainment, business, other, social_media, lifestyle |
| publication_date | datetime64\[ns\] | 0 | 0 | 720 | 2014-10-09 00:00:00, 2014-10-28 00:00:00, 2014-10-16 00:00:00, 2014-12-10 00:00… |
| kw_min_min | float64 | 23058 | 58.16 | 24 | 4.0, 217.0, 47.0, 57.0, 86.0, 82.0, 294.0, 129.0, 45.0, 63.0 |
| self_reference_min_shares | float64 | 7184 | 18.12 | 1253 | 1100.0, 1300.0, 1200.0, 1400.0, 1500.0, 1000.0, 1600.0, 1700.0, 1900.0, 2000.0 |
| self_reference_avg_sharess | float64 | 7184 | 18.12 | 8616 | 1200.0, 1300.0, 1100.0, 1400.0, 1500.0, 1600.0, 1700.0, 2000.0, 1900.0, 1800.0 |
| self_reference_max_shares | float64 | 7177 | 18.1 | 1135 | 1200.0, 1100.0, 1300.0, 1500.0, 1400.0, 1900.0, 1600.0, 2000.0, 1800.0, 1700.0 |
| avg_negative_polarity | float64 | 2549 | 6.43 | 13840 | -0.125, -0.4, -0.2, -0.25, -0.3, -0.1667, -0.5, -0.1, -0.15, -0.1875 |
| min_negative_polarity | float64 | 2549 | 6.43 | 53 | -0.5, -1.0, -0.4, -0.6, -0.8, -0.7, -0.3, -0.2, -0.25, -0.1667 |
| max_negative_polarity | float64 | 2549 | 6.43 | 48 | -0.05, -0.1, -0.125, -0.0714, -0.1667, -0.2, -0.1556, -0.025, -0.1875, -0.4 |
| avg_positive_polarity | float64 | 1216 | 3.07 | 27300 | 0.5, 0.4, 0.35, 0.3, 0.375, 0.45, 0.3667, 0.4333, 0.4167, 0.25 |
| min_positive_polarity | float64 | 1216 | 3.07 | 32 | 0.1, 0.0333, 0.05, 0.1364, 0.0625, 0.2, 0.25, 0.1667, 0.16, 0.5 |
| max_positive_polarity | float64 | 1216 | 3.07 | 37 | 1.0, 0.5, 0.8, 0.6, 0.7, 0.9, 0.75, 0.85, 0.4, 0.375 |
| rate_positive_words | float64 | 1185 | 2.99 | 2284 | 0.6667, 1.0, 0.75, 0.5, 0.8, 0.7143, 0.8333, 0.6, 0.8571, 0.7778 |
| n_unique_tokens | float64 | 1181 | 2.98 | 27279 | 0.6667, 0.5521, 0.6404, 0.6235, 0.6497, 0.6135, 0.6181, 0.6748, 0.6364, 0.6488 |
| n_non_stop_unique_tokens | float64 | 1181 | 2.98 | 22928 | 0.8155, 0.7628, 0.7656, 0.8244, 0.8732, 0.8557, 0.7079, 0.75, 0.703, 0.831 |
| average_token_length | float64 | 1181 | 2.98 | 30134 | 5.0, 4.5, 4.6667, 4.6, 4.75, 4.8, 4.4286, 4.8333, 4.625, 4.7 |
| global_subjectivity | float64 | 1181 | 2.98 | 34501 | 0.5, 0.45, 0.5167, 0.55, 0.6, 0.4, 0.4333, 0.475, 0.3667, 0.4667 |
| global_sentiment_polarity | float64 | 1181 | 2.98 | 34695 | 0.15, 0.25, 0.125, 0.1, 0.1667, 0.2, 0.175, 0.0167, 0.3, 0.05 |
| global_rate_positive_words | float64 | 1181 | 2.98 | 13159 | 0.0417, 0.04, 0.0455, 0.0435, 0.0385, 0.05, 0.0357, 0.0345, 0.037, 0.0476 |
| global_rate_negative_words | float64 | 1181 | 2.98 | 10271 | 0.0, 0.0204, 0.0192, 0.0172, 0.0154, 0.0182, 0.0222, 0.0217, 0.0159, 0.0145 |
| kw_avg_min | float64 | 933 | 2.35 | 16975 | 43.25, 125.0, 107.6667, 80.5, 194.0, 11.5, 63.0, 282.0, 103.0, 143.0 |
| kw_max_min | float64 | 190 | 0.48 | 1075 | 1100.0, 1200.0, 1300.0, 1400.0, 0.0, 1000.0, 1500.0, 1600.0, 1700.0, 1800.0 |
| kw_min_avg | float64 | 85 | 0.21 | 15980 | 0.0, 1100.0, 1200.0, 1300.0, 1400.0, 1500.0, 1600.0, 1000.0, 1700.0, 1900.0 |
| kw_min_max | float64 | 79 | 0.2 | 1021 | 0.0, 1500.0, 1400.0, 1200.0, 1300.0, 1100.0, 1600.0, 1900.0, 2100.0, 2000.0 |
| kw_max_max | float64 | 79 | 0.2 | 34 | 843300.0, 690400.0, 617900.0, 69100.0, 51900.0, 80400.0, 39400.0, 28000.0, 3740… |
| kw_avg_max | float64 | 79 | 0.2 | 30832 | 843300.0, 406425.0, 384225.0, 483900.0, 534200.0, 559366.6667, 383800.0, 741366… |
| kw_max_avg | float64 | 79 | 0.2 | 19437 | 3483.3051, 3517.7271, 3445.034, 3399.3314, 3396.6918, 3572.0135, 3483.5381, 344… |
| kw_avg_avg | float64 | 79 | 0.2 | 39298 | 2688.9893, 2902.8015, 2167.2272, 3941.366, 4109.9538, 2587.24, 2704.1314, 2826.… |
| n_tokens_title | float64 | 0 | 0 | 20 | 10.0, 11.0, 9.0, 12.0, 8.0, 13.0, 7.0, 14.0, 6.0, 15.0 |
| n_tokens_content | float64 | 0 | 0 | 2406 | 0.0, 286.0, 335.0, 225.0, 279.0, 242.0, 301.0, 258.0, 294.0, 246.0 |
| num_hrefs | float64 | 0 | 0 | 133 | 4.0, 5.0, 6.0, 3.0, 7.0, 8.0, 9.0, 2.0, 10.0, 11.0 |
| num_self_hrefs | float64 | 0 | 0 | 59 | 2.0, 1.0, 3.0, 0.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| num_imgs | float64 | 0 | 0 | 91 | 1.0, 0.0, 2.0, 3.0, 11.0, 10.0, 4.0, 12.0, 6.0, 9.0 |
| num_videos | float64 | 0 | 0 | 53 | 0.0, 1.0, 2.0, 3.0, 11.0, 4.0, 10.0, 21.0, 5.0, 26.0 |
| num_keywords | float64 | 0 | 0 | 10 | 7.0, 6.0, 10.0, 8.0, 5.0, 9.0, 4.0, 3.0, 1.0, 2.0 |
| title_subjectivity | float64 | 0 | 0 | 673 | 0.0, 0.5, 1.0, 0.4, 0.4545, 0.3, 0.1, 0.2, 0.3333, 0.6 |
| title_sentiment_polarity | float64 | 0 | 0 | 813 | 0.0, 0.5, 0.1364, 0.25, 0.1, 0.2, 0.4, 1.0, -0.5, -0.4 |
| abs_title_subjectivity | float64 | 0 | 0 | 532 | 0.5, 0.0, 0.1, 0.2, 0.4, 0.0455, 0.3, 0.1667, 0.25, 0.125 |
| abs_title_sentiment_polarity | float64 | 0 | 0 | 653 | 0.0, 0.5, 0.25, 0.1364, 0.2, 0.1, 0.4, 1.0, 0.3, 0.125 |
| log_shares | float64 | 0 | 0 | 1454 | 7.0031, 7.0901, 7.1701, 7.2442, 7.3132, 6.9078, 7.3778, 7.4384, 7.4955, 7.5496 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1.018 | 0.224 | 0.866 | 0.011 | log1p | 240559 | 106421 | lognormal |

### Numeric features

<details>
<summary>Show the table (38 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| n_tokens_title | 39643 | 10.3988 | 2.11405 | 2 | 23 |
| n_tokens_content | 39643 | 546.489 | 471.085 | 0 | 8474 |
| n_unique_tokens | 38462 | 0.546837 | 0.102314 | 0.114964 | 1 |
| n_non_stop_unique_tokens | 38462 | 0.693455 | 0.100644 | 0.119134 | 1 |
| num_hrefs | 39643 | 10.8837 | 11.3322 | 0 | 304 |
| num_self_hrefs | 39643 | 3.29347 | 3.85504 | 0 | 116 |
| num_imgs | 39643 | 4.54297 | 8.30626 | 0 | 128 |
| num_videos | 39643 | 1.24991 | 4.1079 | 0 | 91 |
| average_token_length | 38462 | 4.68789 | 0.283234 | 3.6 | 8.04153 |
| num_keywords | 39643 | 7.22377 | 1.90915 | 1 | 10 |
| kw_min_min | 16585 | 63.7901 | 95.6514 | 4 | 377 |
| kw_max_min | 39453 | 1159.51 | 3866.49 | 0 | 298400 |
| kw_avg_min | 38710 | 319.92 | 626.298 | 0 | 42827.9 |
| kw_min_max | 39564 | 13639.3 | 58041.4 | 0 | 843300 |
| kw_max_max | 39564 | 753824 | 212065 | 11100 | 843300 |
| kw_avg_max | 39564 | 259798 | 134740 | 2240 | 843300 |
| kw_min_avg | 39558 | 1119.51 | 1137.49 | 0 | 3613.04 |
| kw_max_avg | 39564 | 5668.56 | 6099.78 | 1953.14 | 298400 |
| kw_avg_avg | 39564 | 3142.13 | 1312.01 | 424.344 | 43567.7 |
| self_reference_min_shares | 32459 | 4883.88 | 21714.9 | 1 | 843300 |
| self_reference_max_shares | 32466 | 12612.9 | 45018.1 | 4 | 843300 |
| self_reference_avg_sharess | 32459 | 7815.43 | 26546.3 | 4 | 843300 |
| global_subjectivity | 38462 | 0.456996 | 0.088356 | 0 | 1 |
| global_sentiment_polarity | 38462 | 0.122976 | 0.0960905 | -0.39375 | 0.727841 |
| global_rate_positive_words | 38462 | 0.0408426 | 0.0162283 | 0 | 0.155488 |
| global_rate_negative_words | 38462 | 0.0171226 | 0.0105878 | 0 | 0.184932 |
| rate_positive_words | 38458 | 0.703187 | 0.150003 | 0 | 1 |
| avg_positive_polarity | 38427 | 0.365031 | 0.0847623 | 0.0333333 | 1 |
| min_positive_polarity | 38427 | 0.0984683 | 0.0703508 | 0.0333333 | 1 |
| max_positive_polarity | 38427 | 0.780693 | 0.211262 | 0.0333333 | 1 |
| avg_negative_polarity | 37094 | -0.277365 | 0.111744 | -1 | -0.0125 |
| min_negative_polarity | 37094 | -0.557824 | 0.264661 | -1 | -0.0125 |
| max_negative_polarity | 37094 | -0.11489 | 0.0941927 | -1 | -0.00833333 |
| title_subjectivity | 39643 | 0.28236 | 0.324248 | 0 | 1 |
| title_sentiment_polarity | 39643 | 0.0714272 | 0.265453 | -1 | 1 |
| abs_title_subjectivity | 39643 | 0.341851 | 0.188785 | 0 | 0.5 |
| abs_title_sentiment_polarity | 39643 | 0.156068 | 0.226296 | 0 | 1 |
| log_shares | 39643 | 7.47482 | 0.930478 | 0 | 13.6451 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| data_channel | 1 | world | 8427 | 21.26 |
| data_channel | 2 | tech | 7346 | 18.53 |
| data_channel | 3 | entertainment | 7056 | 17.8 |
| data_channel | 4 | business | 6258 | 15.79 |
| data_channel | 5 | other | 6134 | 15.47 |
| publication_date | 1 | 2014-10-09 00:00:00 | 105 | 0.26 |
| publication_date | 2 | 2014-10-28 00:00:00 | 104 | 0.26 |
| publication_date | 3 | 2014-10-16 00:00:00 | 102 | 0.26 |
| publication_date | 4 | 2014-12-10 00:00:00 | 100 | 0.25 |
| publication_date | 5 | 2014-11-10 00:00:00 | 99 | 0.25 |

## Build

| field | value |
|---|---|
| uuid | 01a27284-4bb2-70ed-9149-e09ff55e7740 |
| checksum | v2:9c9e7f06a61a1007044de6d024091ddaaa850618c55259b73bbe2749643a4f02 |
| built_at | 2026-12-14T03:06:46+00:00 |
| path | onlinenewspopularity/01a27284-4bb2-70ed-9149-e09ff55e7740 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
