---
report_format: data-foundry-report-v2
unique_name: garments_worker_productivity
container_format: 2
checksum: v2:7341ef56559d9d9da0d35d1d34f6b98af16d8bebfe1dc1e782b7fce67e3b3e1d
build:
  uuid: 01a2727f-bee5-711c-85d3-fc14b1ab85a5
  checksum: v2:7341ef56559d9d9da0d35d1d34f6b98af16d8bebfe1dc1e782b7fce67e3b3e1d
  built_at: '2026-12-14T03:01:45+00:00'
  path: garments_worker_productivity/01a2727f-bee5-711c-85d3-fc14b1ab85a5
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
  n_rows: 1197
  n_features: 15
  dtypes:
    category: 4
    datetime64[ns]: 1
    float64: 10
    int64: 1
  n_test_dataset_rows: null
task:
  target: actual_productivity
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 30
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: days
  time_gap: null
  time_gap_unit: null
  reason: 'A day''s productivity and its other end-of-day values are in the efficiency
    report written after the shift; the

    prediction is made at the start of the next day, so every training label is known
    and no gap is needed. The

    end-of-day values enter lagged to the team''s previous recorded day (no team has
    two rows on one day), and each

    window is a whole factory day. The one-day windows hold fewer than the 33 scored
    units SPLIT-14 asks of a

    test window: the curator''s exception (Andrej, 2026-11-19 and 2026-11-20), as
    the factory

    plans and is judged by the day, so a day''s 17-24 team records are the natural
    test unit. Measured against

    two-day windows (15 windows, the second day scored by a model trained before the
    first): the second day is no

    harder (worse than the first in 5 to 8 of 15 windows for LightGBM, ridge and Kumo-Tabular),
    but a model one day

    older is worse for Kumo-Tabular in 12 of 15 windows (+0.006 MAE, 6.5%, Wilcoxon
    p 0.012; LightGBM +0.0007,

    p 0.89), so two-day windows would penalise methods that learn from the newest
    day: the daily refit stays.'
  n_train:
    min: 599
    max: 1173
  n_test:
    min: 17
    max: 24
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_test_too_small: 'The curator''s exception (Andrej, 2026-11-19 and 2026-11-20):
      one-day windows of 17-24 team records, under SPLIT-14''s 33 scored units, because
      a factory day is the task''s natural test unit; two-day windows would score
      each second day with a day-old model, which costs Kumo-Tabular 6.5% MAE (12
      of 15 windows, p 0.012).'
decisions: []
---

# garments_worker_productivity

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `actual_productivity`, scored with `rmse` on temporal splits by `date`. 1,197 rows and 15 features. Source: UCI (2020).

Built as `01a2727f-bee5-711c-85d3-fc14b1ab85a5` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How productive will a garment-factory team be today?

**Use case.** At the start of each working day, a production manager estimates each team's productivity, for example to plan staffing or adjust targets; the curators set this prediction point, as the paper studied drivers of productivity.

**One row.** One team of the sewing or finishing department of a garment factory on one working day, January to March 2015 (1,197 team-days).

**Predicted.** The team's actual productivity that day, a ratio from the factory's daily efficiency report (0.23 to 1.12 in the data).

**Known at prediction time.** The quarter, weekday, department and team, the day's productivity target, workers and style changes, and the previous recorded day's standard minutes, work in progress, overtime, idle time, idle workers and incentive, with the days since that record.

**What the test data stands for.** Each of 30 test windows is one working day between 4 February and 11 March 2015 (17 to 24 team-days), with every earlier day for training.

**Our changes to the source.** We lag the values recorded during the day (work in progress, overtime, idle time and workers, standard minutes, incentive) to the team's previous working day; the paper used the same day's values, and the incentive is paid for the day's output.

> **Use case fit: direct (the rows, features and split mirror the use case).** Every input is set or known at the start of the day, and each test day follows its training days. The numbers of workers and style changes showed no same-day link, but the source does not say when every value is recorded.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/garments_worker_productivity.md`](../../../../curation/records/garments_worker_productivity.md)
- The original source: <https://doi.org/10.24432/C51S6D>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/garments_worker_productivity/`. To get them:

```text
mkdir -p local-data-warehouse/garments_worker_productivity \
&& wget -P local-data-warehouse/garments_worker_productivity/ https://archive.ics.uci.edu/static/public/597/productivity+prediction+of+garment+employees.zip \
&& unzip local-data-warehouse/garments_worker_productivity/productivity+prediction+of+garment+employees.zip -d local-data-warehouse/garments_worker_productivity/ \
&&  rm local-data-warehouse/garments_worker_productivity/productivity+prediction+of+garment+employees.zip
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/garments_worker_productivity   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/garments_worker_productivity   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C51S6D |
| year | 2020 |
| domain | industry & manufacturing |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | imran2021mining |
| rows x columns | 1,197 x 16 |
| task.target | actual_productivity |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | date |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | The intro paper (Al Imran, Rahim, Ahmed 2021, IJBIDM) reports six evaluation metrics without naming one (full text 403); the same authors' earlier CoDIT 2019 paper headlines MAE. No unique metric of the first publication. rmse is the regression fallback. |

<details>
<summary>Feature types: 2 categorical, 2 ordinal, 0 string, 0 datetime</summary>

- categorical (2): `department`, `team`
- ordinal (2): `quarter (Quarter1 < Quarter2 < Quarter3 < Quarter4 < Quarter5)`, `day (Saturday < Sunday < Monday < Tuesday < Wednesday < Thursday)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{imran2021mining,
    title={Mining the productivity data of the garment industry},
    author={Imran, Abdullah Al and Rahim, Md Shamsur and Ahmed, Tanvir},
    journal={International Journal of Business Intelligence and Data Mining},
    volume={19},
    number={3},
    pages={319--342},
    year={2021},
    publisher={Inderscience Publishers (IEL)}
}
```

</details>

## Sample rows

The first 5 of 1,197 rows of the final frame (the oldest rows: the frame is sorted by `date`); 12 of 16 columns, the target first. Cells are cut at 40 characters.

| actual_productivity | date | quarter | department | day | team | targeted_productivity | no_of_style_change | no_of_workers | days_since_prev_obs | smv_lag_1 | wip_lag_1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.712205 | 2015-01-01 00:00:00 | Quarter1 | sweing | Thursday | 10 | 0.75 | 0 | 54 | nan | nan | nan |
| 0.80057 | 2015-01-01 00:00:00 | Quarter1 | sweing | Thursday | 12 | 0.8 | 0 | 30.5 | nan | nan | nan |
| 0.750428 | 2015-01-01 00:00:00 | Quarter1 | sweing | Thursday | 1 | 0.75 | 0 | 57.5 | nan | nan | nan |
| 0.755167 | 2015-01-01 00:00:00 | Quarter1 | finishing | Thursday | 2 | 0.75 | 0 | 8 | nan | nan | nan |
| 0.436326 | 2015-01-01 00:00:00 | Quarter1 | finishing | Thursday | 11 | 0.7 | 0 | 12 | nan | nan | nan |

## Curation notes

- We fix typos in data entries (e.g., "finishing " becomes "finishing").
- We transform the date to datetime.
- The associated paper conceptualizes the task as an interpretable ML task without consideration of realistic predictive scenarios. Therefore, we define a new predictive ML task.
- We define the decision point in time as the start of the day.
- We set the target variable to "actual_productivity", and use the targeted_productivity as an input feature.
- We do not include all features directly for prediction, because some can't be expected to be available at the decision point in time: "smv", "wip", "over_time", "idle_time", "idle_men", "incentive". To still keep as much information as possible, we impute the value of the previous recorded working day (by department and team).
- "incentive" is a structured incentive, i.e. "higher pay for achieving the milestone or targeted performance", which "depends on the performance, so it fluctuates with the change in performance level" (Al Imran et al. 2021, Sec. 3.1). It is paid for the day's achieved output and recorded in the end-of-day efficiency report. In sewing, day-to-day changes in the incentive follow the same day's productivity (Spearman 0.53 within teams) and not the previous day's (0.07). We therefore use the previous day's value.
- Because the timestamps are irregularly spaced, we additionally include the days passed since the last recording per department and team.
- Note that we try to keep feature engineering minimalistic and only with the sole purpose to prevent leaks with minimal loss of information.
- It can be expected that feature engineering exposing the non-iid properties of the dataset will be crucial for good predictive performance.
- We cannot fully exclude the possibility of leaks, since not enough information about the date of collection for some features is given.
- We define 30 splits with one day for testing each, resulting in small test sizes of 17-24 samples per split.
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 2 columns are ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`); 2 are calendar or compass cycles, in
  their usual order (the wrap is not shown).

## Splits

Expanding-window temporal splits: 30 test window(s) of 1 time value, walking back from the newest data, newest first; train is all earlier data. The test windows by `date`, as listed: 2015-03-11 (24 test, 1,173 train rows); 2015-03-10 (23 test, 1,150 train rows); 2015-03-09 (22 test, 1,128 train rows); 2015-03-08 (22 test, 1,106 train rows); 2015-03-07 (19 test, 1,087 train rows); 2015-03-05 (19 test, 1,068 train rows); 2015-03-04 (21 test, 1,047 train rows); 2015-03-03 (22 test, 1,025 train rows); 2015-03-02 (20 test, 1,005 train rows); 2015-03-01 (20 test, 985 train rows); 2015-02-28 (21 test, 964 train rows); 2015-02-26 (21 test, 943 train rows); 2015-02-25 (21 test, 922 train rows); 2015-02-24 (19 test, 903 train rows); 2015-02-23 (19 test, 884 train rows); 2015-02-22 (20 test, 864 train rows); 2015-02-19 (20 test, 844 train rows); 2015-02-18 (21 test, 823 train rows); 2015-02-17 (20 test, 803 train rows); 2015-02-16 (18 test, 785 train rows); 2015-02-15 (19 test, 766 train rows); 2015-02-14 (17 test, 749 train rows); 2015-02-12 (19 test, 730 train rows); 2015-02-11 (19 test, 711 train rows); 2015-02-10 (19 test, 692 train rows); 2015-02-09 (18 test, 674 train rows); 2015-02-08 (19 test, 655 train rows); 2015-02-07 (19 test, 636 train rows); 2015-02-05 (18 test, 618 train rows); 2015-02-04 (19 test, 599 train rows).

A day's productivity and its other end-of-day values are in the efficiency report written after the shift; the
prediction is made at the start of the next day, so every training label is known and no gap is needed. The
end-of-day values enter lagged to the team's previous recorded day (no team has two rows on one day), and each
window is a whole factory day. The one-day windows hold fewer than the 33 scored units SPLIT-14 asks of a
test window: the curator's exception (Andrej, 2026-11-19 and 2026-11-20), as the factory
plans and is judged by the day, so a day's 17-24 team records are the natural test unit. Measured against
two-day windows (15 windows, the second day scored by a model trained before the first): the second day is no
harder (worse than the first in 5 to 8 of 15 windows for LightGBM, ridge and Kumo-Tabular), but a model one day
older is worse for Kumo-Tabular in 12 of 15 windows (+0.006 MAE, 6.5%, Wilcoxon p 0.012; LightGBM +0.0007,
p 0.89), so two-day windows would penalise methods that learn from the newest day: the daily refit stays.

30 repeat(s) x 1 fold(s) with seed 4267; train 599 to 1,173 rows, test 17 to 24 rows. Prediction horizon: 1 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1173 | 24 | 2015-01-01 00:00:00 | 2015-03-10 00:00:00 | 2015-03-11 00:00:00 | 2015-03-11 00:00:00 |
| 1 | 0 | 1150 | 23 | 2015-01-01 00:00:00 | 2015-03-09 00:00:00 | 2015-03-10 00:00:00 | 2015-03-10 00:00:00 |
| 2 | 0 | 1128 | 22 | 2015-01-01 00:00:00 | 2015-03-08 00:00:00 | 2015-03-09 00:00:00 | 2015-03-09 00:00:00 |
| 3 | 0 | 1106 | 22 | 2015-01-01 00:00:00 | 2015-03-07 00:00:00 | 2015-03-08 00:00:00 | 2015-03-08 00:00:00 |
| 4 | 0 | 1087 | 19 | 2015-01-01 00:00:00 | 2015-03-05 00:00:00 | 2015-03-07 00:00:00 | 2015-03-07 00:00:00 |
| 5 | 0 | 1068 | 19 | 2015-01-01 00:00:00 | 2015-03-04 00:00:00 | 2015-03-05 00:00:00 | 2015-03-05 00:00:00 |
| 6 | 0 | 1047 | 21 | 2015-01-01 00:00:00 | 2015-03-03 00:00:00 | 2015-03-04 00:00:00 | 2015-03-04 00:00:00 |
| 7 | 0 | 1025 | 22 | 2015-01-01 00:00:00 | 2015-03-02 00:00:00 | 2015-03-03 00:00:00 | 2015-03-03 00:00:00 |
| 8 | 0 | 1005 | 20 | 2015-01-01 00:00:00 | 2015-03-01 00:00:00 | 2015-03-02 00:00:00 | 2015-03-02 00:00:00 |
| 9 | 0 | 985 | 20 | 2015-01-01 00:00:00 | 2015-02-28 00:00:00 | 2015-03-01 00:00:00 | 2015-03-01 00:00:00 |
| 10 | 0 | 964 | 21 | 2015-01-01 00:00:00 | 2015-02-26 00:00:00 | 2015-02-28 00:00:00 | 2015-02-28 00:00:00 |
| 11 | 0 | 943 | 21 | 2015-01-01 00:00:00 | 2015-02-25 00:00:00 | 2015-02-26 00:00:00 | 2015-02-26 00:00:00 |
| 12 | 0 | 922 | 21 | 2015-01-01 00:00:00 | 2015-02-24 00:00:00 | 2015-02-25 00:00:00 | 2015-02-25 00:00:00 |
| 13 | 0 | 903 | 19 | 2015-01-01 00:00:00 | 2015-02-23 00:00:00 | 2015-02-24 00:00:00 | 2015-02-24 00:00:00 |
| 14 | 0 | 884 | 19 | 2015-01-01 00:00:00 | 2015-02-22 00:00:00 | 2015-02-23 00:00:00 | 2015-02-23 00:00:00 |
| 15 | 0 | 864 | 20 | 2015-01-01 00:00:00 | 2015-02-19 00:00:00 | 2015-02-22 00:00:00 | 2015-02-22 00:00:00 |
| 16 | 0 | 844 | 20 | 2015-01-01 00:00:00 | 2015-02-18 00:00:00 | 2015-02-19 00:00:00 | 2015-02-19 00:00:00 |
| 17 | 0 | 823 | 21 | 2015-01-01 00:00:00 | 2015-02-17 00:00:00 | 2015-02-18 00:00:00 | 2015-02-18 00:00:00 |
| 18 | 0 | 803 | 20 | 2015-01-01 00:00:00 | 2015-02-16 00:00:00 | 2015-02-17 00:00:00 | 2015-02-17 00:00:00 |
| 19 | 0 | 785 | 18 | 2015-01-01 00:00:00 | 2015-02-15 00:00:00 | 2015-02-16 00:00:00 | 2015-02-16 00:00:00 |
| 20 | 0 | 766 | 19 | 2015-01-01 00:00:00 | 2015-02-14 00:00:00 | 2015-02-15 00:00:00 | 2015-02-15 00:00:00 |
| 21 | 0 | 749 | 17 | 2015-01-01 00:00:00 | 2015-02-12 00:00:00 | 2015-02-14 00:00:00 | 2015-02-14 00:00:00 |
| 22 | 0 | 730 | 19 | 2015-01-01 00:00:00 | 2015-02-11 00:00:00 | 2015-02-12 00:00:00 | 2015-02-12 00:00:00 |
| 23 | 0 | 711 | 19 | 2015-01-01 00:00:00 | 2015-02-10 00:00:00 | 2015-02-11 00:00:00 | 2015-02-11 00:00:00 |
| 24 | 0 | 692 | 19 | 2015-01-01 00:00:00 | 2015-02-09 00:00:00 | 2015-02-10 00:00:00 | 2015-02-10 00:00:00 |
| 25 | 0 | 674 | 18 | 2015-01-01 00:00:00 | 2015-02-08 00:00:00 | 2015-02-09 00:00:00 | 2015-02-09 00:00:00 |
| 26 | 0 | 655 | 19 | 2015-01-01 00:00:00 | 2015-02-07 00:00:00 | 2015-02-08 00:00:00 | 2015-02-08 00:00:00 |
| 27 | 0 | 636 | 19 | 2015-01-01 00:00:00 | 2015-02-05 00:00:00 | 2015-02-07 00:00:00 | 2015-02-07 00:00:00 |
| 28 | 0 | 618 | 18 | 2015-01-01 00:00:00 | 2015-02-04 00:00:00 | 2015-02-05 00:00:00 | 2015-02-05 00:00:00 |
| 29 | 0 | 599 | 19 | 2015-01-01 00:00:00 | 2015-02-03 00:00:00 | 2015-02-04 00:00:00 | 2015-02-04 00:00:00 |

</details>


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows garments_worker_productivity`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Mar 2015 | Wed | 24 | 0.98 | mean 0.728, median 0.7502, p10 0.6256, p90 0.8175 | mean 0.7352, median 0.7782, p10 0.4683, p90 0.9407 | 7.823 | day (7.82), quarter (6.62), over_time_lag_1 (1.77) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 1 | Mar 2015 | Tue | 23 | 0.961 | mean 0.7548, median 0.7582, p10 0.5746, p90 0.8989 | mean 0.7348, median 0.7782, p10 0.4667, p90 0.9422 | 7.856 | day (7.86), quarter (6.81), over_time_lag_1 (5.38) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 2 | Mar 2015 | Mon | 22 | 0.942 | mean 0.7288, median 0.795, p10 0.5106, p90 0.863 | mean 0.735, median 0.7757, p10 0.4651, p90 0.9433 | 7.823 | day (7.82), quarter (7.00), no_of_workers (1.87) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 3 | Mar 2015 | Sun | 22 | 0.924 | mean 0.7374, median 0.8002, p10 0.4558, p90 0.9252 | mean 0.7349, median 0.7733, p10 0.4663, p90 0.9439 | 7.718 | day (7.72), quarter (7.21), over_time_lag_1 (2.13) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 4 | Mar 2015 | Sat | 19 | 0.908 | mean 0.7113, median 0.75, p10 0.5226, p90 0.8501 | mean 0.7353, median 0.7733, p10 0.4648, p90 0.9464 | 8.044 | days_since_prev_obs (8.04), day (7.86), quarter (5.99) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 5 | Mar 2015 | Thu | 19 | 0.892 | mean 0.7316, median 0.8004, p10 0.4357, p90 0.932 | mean 0.7354, median 0.7733, p10 0.4665, p90 0.9462 | 7.644 | day (7.64), quarter (6.14), over_time_lag_1 (3.30) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 6 | Mar 2015 | Wed | 21 | 0.875 | mean 0.7187, median 0.8, p10 0.4333, p90 0.8859 | mean 0.7357, median 0.7733, p10 0.4673, p90 0.9501 | 7.842 | day (7.84), quarter (6.31), over_time_lag_1 (2.88) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 7 | Mar 2015 | Tue | 22 | 0.856 | mean 0.6706, median 0.7265, p10 0.3653, p90 0.8007 | mean 0.7371, median 0.7798, p10 0.4709, p90 0.9502 | 7.897 | day (7.90), quarter (6.50), over_time_lag_1 (2.27) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 8 | Mar 2015 | Mon | 20 | 0.84 | mean 0.7347, median 0.7621, p10 0.6007, p90 0.8122 | mean 0.7372, median 0.7798, p10 0.4689, p90 0.9502 | 7.834 | day (7.83), quarter (6.69), over_time_lag_1 (2.62) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 9 | Mar 2015 | Sun | 20 | 0.823 | mean 0.6687, median 0.6918, p10 0.4486, p90 0.8017 | mean 0.7386, median 0.79, p10 0.4709, p90 0.9503 | 7.722 | day (7.72), quarter (6.88), over_time_lag_1 (1.92) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 10 | Feb 2015 | Sat | 21 | 0.805 | mean 0.6491, median 0.7002, p10 0.4078, p90 0.8008 | mean 0.7405, median 0.7984, p10 0.4739, p90 0.9514 | 8.061 | days_since_prev_obs (8.06), day (7.89), quarter (6.98) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 11 | Feb 2015 | Thu | 21 | 0.788 | mean 0.6341, median 0.7003, p10 0.3789, p90 0.8008 | mean 0.7429, median 0.8, p10 0.4931, p90 0.952 | 7.643 | day (7.64), quarter (7.21), over_time_lag_1 (2.26) | 2: idle_time_lag_1, idle_men_lag_1 | 0 |
| 12 | Feb 2015 | Wed | 21 | 0.77 | mean 0.7167, median 0.7502, p10 0.4404, p90 0.9008 | mean 0.7435, median 0.8, p10 0.4955, p90 0.953 | 7.868 | day (7.87), quarter (7.46), smv_lag_1 (3.08) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 13 | Feb 2015 | Tue | 19 | 0.754 | mean 0.6859, median 0.7502, p10 0.4419, p90 0.8026 | mean 0.7447, median 0.8, p10 0.4968, p90 0.9552 | 7.905 | day (7.91), quarter (7.70), smv_lag_1 (2.30) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 14 | Feb 2015 | Mon | 19 | 0.739 | mean 0.679, median 0.7503, p10 0.371, p90 0.9081 | mean 0.7461, median 0.8, p10 0.5, p90 0.9559 | 7.972 | quarter (7.97), day (7.84), smv_lag_1 (3.49) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 15 | Feb 2015 | Sun | 20 | 0.722 | mean 0.6555, median 0.714, p10 0.378, p90 0.8303 | mean 0.7482, median 0.8, p10 0.5001, p90 0.9585 | 8.281 | quarter (8.28), days_since_prev_obs (8.14), day (7.73) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 16 | Feb 2015 | Thu | 20 | 0.705 | mean 0.689, median 0.7006, p10 0.6072, p90 0.8005 | mean 0.7496, median 0.8001, p10 0.5, p90 0.9601 | 7.702 | day (7.70), quarter (7.13), over_time_lag_1 (2.67) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 17 | Feb 2015 | Wed | 21 | 0.688 | mean 0.6709, median 0.7346, p10 0.3036, p90 0.9191 | mean 0.7516, median 0.8001, p10 0.5001, p90 0.9609 | 7.98 | day (7.98), quarter (7.41), over_time_lag_1 (2.00) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 18 | Feb 2015 | Tue | 20 | 0.671 | mean 0.7038, median 0.7008, p10 0.5594, p90 0.9151 | mean 0.7528, median 0.8001, p10 0.5001, p90 0.9616 | 8.002 | day (8.00), quarter (7.70), over_time_lag_1 (2.83) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 19 | Feb 2015 | Mon | 18 | 0.656 | mean 0.6988, median 0.7505, p10 0.3478, p90 0.9122 | mean 0.754, median 0.8001, p10 0.5002, p90 0.9619 | 7.981 | quarter (7.98), day (7.89), over_time_lag_1 (1.85) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 20 | Feb 2015 | Sun | 19 | 0.64 | mean 0.6907, median 0.7006, p10 0.4031, p90 1.022 | mean 0.7556, median 0.8001, p10 0.5003, p90 0.9614 | 8.312 | quarter (8.31), day (7.79), over_time_lag_1 (2.57) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 21 | Feb 2015 | Sat | 17 | 0.626 | mean 0.7023, median 0.7504, p10 0.4938, p90 0.9135 | mean 0.7568, median 0.8001, p10 0.5004, p90 0.9618 | 8.234 | days_since_prev_obs (8.23), day (7.57), quarter (6.13) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 22 | Feb 2015 | Thu | 19 | 0.61 | mean 0.6821, median 0.6567, p10 0.459, p90 1.02 | mean 0.7588, median 0.8001, p10 0.5007, p90 0.9611 | 7.707 | day (7.71), quarter (6.35), over_time_lag_1 (2.08) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 23 | Feb 2015 | Wed | 19 | 0.594 | mean 0.7922, median 0.8004, p10 0.5408, p90 1.004 | mean 0.7579, median 0.8001, p10 0.5005, p90 0.9576 | 8.038 | day (8.04), quarter (6.59), over_time_lag_1 (3.47) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 24 | Feb 2015 | Tue | 19 | 0.578 | mean 0.7733, median 0.7968, p10 0.6028, p90 0.9139 | mean 0.7574, median 0.8001, p10 0.5004, p90 0.9575 | 8.07 | day (8.07), quarter (6.86), over_time_lag_1 (4.36) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 25 | Feb 2015 | Mon | 18 | 0.563 | mean 0.7356, median 0.795, p10 0.3503, p90 0.9192 | mean 0.758, median 0.8001, p10 0.5006, p90 0.9572 | 7.915 | day (7.92), quarter (7.13), over_time_lag_1 (3.31) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 26 | Feb 2015 | Sun | 19 | 0.547 | mean 0.7593, median 0.8004, p10 0.5257, p90 0.9064 | mean 0.758, median 0.8001, p10 0.5006, p90 0.9584 | 7.822 | day (7.82), quarter (7.44), over_time_lag_1 (2.28) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 27 | Feb 2015 | Sat | 19 | 0.531 | mean 0.7698, median 0.8, p10 0.5261, p90 0.9602 | mean 0.7576, median 0.8001, p10 0.5006, p90 0.9583 | 8.183 | days_since_prev_obs (8.18), day (7.56), quarter (5.58) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 28 | Feb 2015 | Thu | 18 | 0.516 | mean 0.7998, median 0.823, p10 0.5162, p90 1 | mean 0.7564, median 0.8001, p10 0.5005, p90 0.9555 | 7.697 | day (7.70), quarter (5.80), over_time_lag_1 (4.17) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |
| 29 | Feb 2015 | Wed | 19 | 0.5 | mean 0.7853, median 0.7798, p10 0.627, p90 1 | mean 0.7555, median 0.8001, p10 0.5004, p90 0.9535 | 8.119 | day (8.12), quarter (6.05), over_time_lag_1 (3.91) | 3: no_of_style_change, idle_time_lag_1, idle_men_lag_1 | 0 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_test_too_small`: The curator's exception (Andrej, 2026-11-19 and 2026-11-20): one-day windows of 17-24 team records, under SPLIT-14's 33 scored units, because a factory day is the task's natural test unit; two-day windows would score each second day with a day-old model, which costs Kumo-Tabular 6.5% MAE (12 of 15 windows, p 0.012).

## Data checks

### Feature summary

<details>
<summary>Show the table (16 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| quarter | category | 0 | 0 | 5 | Quarter1, Quarter2, Quarter4, Quarter3, Quarter5 |
| department | category | 0 | 0 | 2 | sweing, finishing |
| day | category | 0 | 0 | 6 | Wednesday, Sunday, Tuesday, Monday, Thursday, Saturday |
| team | category | 0 | 0 | 12 | 2, 8, 4, 1, 9, 10, 12, 7, 3, 6 |
| date | datetime64\[ns\] | 0 | 0 | 59 | 2015-01-31 00:00:00, 2015-03-11 00:00:00, 2015-01-11 00:00:00, 2015-01-24 00:00… |
| wip_lag_1 | float64 | 518 | 43.27 | 540 | 1039.0, 1282.0, 968.0, 1263.0, 1216.0, 1083.0, 759.0, 1209.0, 1144.0, 970.0 |
| days_since_prev_obs | float64 | 24 | 2.01 | 14 | 1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 6.0, 8.0, 11.0, 15.0 |
| smv_lag_1 | float64 | 24 | 2.01 | 70 | 3.94, 2.9, 22.52, 30.1, 4.15, 18.79, 4.6, 15.26, 25.9, 11.61 |
| over_time_lag_1 | float64 | 24 | 2.01 | 143 | 960.0, 1440.0, 6960.0, 6840.0, 1200.0, 1800.0, 10170.0, 0.0, 3360.0, 4080.0 |
| idle_time_lag_1 | float64 | 24 | 2.01 | 12 | 0.0, 3.5, 2.0, 5.0, 4.0, 4.5, 8.0, 150.0, 270.0, 90.0 |
| idle_men_lag_1 | float64 | 24 | 2.01 | 10 | 0.0, 15.0, 10.0, 30.0, 20.0, 35.0, 37.0, 45.0, 25.0, 40.0 |
| incentive_lag_1 | float64 | 24 | 2.01 | 48 | 0.0, 50.0, 63.0, 45.0, 30.0, 23.0, 38.0, 60.0, 40.0, 75.0 |
| targeted_productivity | float64 | 0 | 0 | 9 | 0.8, 0.7, 0.75, 0.65, 0.6, 0.5, 0.35, 0.4, 0.07 |
| no_of_workers | float64 | 0 | 0 | 61 | 8.0, 58.0, 57.0, 59.0, 10.0, 56.5, 56.0, 34.0, 9.0, 12.0 |
| actual_productivity | float64 | 0 | 0 | 879 | 0.8004, 0.9719, 0.8501, 0.8505, 0.7507, 1.0002, 0.8001, 0.7504, 0.8, 0.8581 |
| no_of_style_change | int64 | 0 | 0 | 3 | 0, 1, 2 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | -0.807 | -1.574 | 0.03 | 0.084 | log | 1859.1 | 4.87816e+15 | exponential |

### Numeric features

<details>
<summary>Show the table (11 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| targeted_productivity | 1197 | 0.729632 | 0.097891 | 0.07 | 0.8 |
| no_of_style_change | 1197 | 0.150376 | 0.427848 | 0 | 2 |
| no_of_workers | 1197 | 34.6099 | 22.1977 | 2 | 89 |
| actual_productivity | 1197 | 0.735091 | 0.174488 | 0.233705 | 1.12044 |
| days_since_prev_obs | 1173 | 1.38448 | 1.10135 | 1 | 16 |
| smv_lag_1 | 1173 | 15.0953 | 10.9455 | 2.9 | 54.56 |
| wip_lag_1 | 679 | 1195.24 | 1852.67 | 7 | 23122 |
| over_time_lag_1 | 1173 | 4584.75 | 3364.08 | 0 | 25920 |
| idle_time_lag_1 | 1173 | 0.745098 | 12.8388 | 0 | 300 |
| idle_men_lag_1 | 1173 | 0.376812 | 3.30186 | 0 | 45 |
| incentive_lag_1 | 1173 | 38.5524 | 161.763 | 0 | 3600 |

</details>

### Categorical features

<details>
<summary>Show the table (22 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| date | 1 | 2015-01-31 00:00:00 | 24 | 2.01 |
| date | 2 | 2015-03-11 00:00:00 | 24 | 2.01 |
| date | 3 | 2015-01-11 00:00:00 | 23 | 1.92 |
| date | 4 | 2015-01-24 00:00:00 | 23 | 1.92 |
| date | 5 | 2015-01-12 00:00:00 | 23 | 1.92 |
| day | 1 | Wednesday | 208 | 17.38 |
| day | 2 | Sunday | 203 | 16.96 |
| day | 3 | Tuesday | 201 | 16.79 |
| day | 4 | Monday | 199 | 16.62 |
| day | 5 | Thursday | 199 | 16.62 |
| department | 1 | sweing | 691 | 57.73 |
| department | 2 | finishing | 506 | 42.27 |
| quarter | 1 | Quarter1 | 360 | 30.08 |
| quarter | 2 | Quarter2 | 335 | 27.99 |
| quarter | 3 | Quarter4 | 248 | 20.72 |
| quarter | 4 | Quarter3 | 210 | 17.54 |
| quarter | 5 | Quarter5 | 44 | 3.68 |
| team | 1 | 2 | 109 | 9.11 |
| team | 2 | 8 | 109 | 9.11 |
| team | 3 | 4 | 105 | 8.77 |
| team | 4 | 1 | 105 | 8.77 |
| team | 5 | 9 | 104 | 8.69 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727f-bee5-711c-85d3-fc14b1ab85a5 |
| checksum | v2:7341ef56559d9d9da0d35d1d34f6b98af16d8bebfe1dc1e782b7fce67e3b3e1d |
| built_at | 2026-12-14T03:01:45+00:00 |
| path | garments_worker_productivity/01a2727f-bee5-711c-85d3-fc14b1ab85a5 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
