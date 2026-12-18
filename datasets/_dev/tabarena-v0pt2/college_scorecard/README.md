---
report_format: data-foundry-report-v2
unique_name: college_scorecard
container_format: 2
checksum: v2:b6ed2924f6a75d4a7b80cfa058b832db31f671f9e7b3f37afd1e61bd2e8891ec
build:
  uuid: 01a2727e-2233-7f62-ae7e-882d8c2a2e3a
  checksum: v2:b6ed2924f6a75d4a7b80cfa058b832db31f671f9e7b3f37afd1e61bd2e8891ec
  built_at: '2026-12-14T03:00:01+00:00'
  path: college_scorecard/01a2727e-2233-7f62-ae7e-882d8c2a2e3a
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
  n_rows: 34431
  n_features: 92
  dtypes:
    category: 10
    float64: 81
    int64: 2
  n_test_dataset_rows: null
task:
  target: completion_rate_150pct
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: cohort_year
  time_unit: years
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 4
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: 5
  time_gap_unit: years
  reason: 'Train is every cohort that entered at least six years before the test cohort
    (a gap of five cohort years): a cohort''s 150% completion rate is published six
    Scorecard files after it entered, in the file that also publishes the entry data
    of the cohort being predicted, so the five cohorts in between have no label yet
    at the prediction point. The windows roll back from the newest cohort while train
    keeps at least half of the 18 cohorts, which allows 4 windows instead of the 9
    an IID task of this size would get. The cohorts of 2013 and 2014 are in no split:
    they sit in the gap of every window and before the oldest test window. Without
    the gap, untuned LightGBM reaches R² 0.86 instead of 0.81 (mean of the 4 windows):
    training on cohorts whose rate is not yet published overstates the scores.'
  n_train:
    min: 17634
    max: 23353
  n_test:
    min: 1842
    max: 1858
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Four windows against the nine an IID split of
      34,431 institution cohorts would get (SPLIT-33): the five-year gap until a cohort''s
      completion rate is published leaves no fifth window that trains on half of the
      18 cohorts. The splits comment names the target, the count reached and what
      stops more (SPLIT-15; Lennart, 2026-11-26).'
    splits_feature_missing_in_test: 'Decided (Lennart, 2026-11-11): `DISTANCEONLY`
      is recorded from the 2011 cohort on, so the 2015 and 2016 windows train on cohorts
      without it (curation_comments).'
decisions:
- Temporal split by entering cohort, not grouped by institution
- The institution's latest published completion and retention rates are features
---

# college_scorecard

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `completion_rate_150pct`, scored with `rmse` on temporal splits by `cohort_year` (one step is a year). 34,431 rows and 92 features. Source: GOV Website (2026).

Built as `01a2727e-2233-7f62-ae7e-882d8c2a2e3a` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What share of the students entering a US four-year college this fall will graduate within six years?

**Use case.** For example, when a new class enters, the college itself, or an agency that receives its entry-year report, estimates the class's six-year completion rate from the college's figures of that year, to plan support or review classes likely to fall short.

**One row.** One four-year US institution and the first-time, full-time class that entered it in one fall, 2001 to 2018, with at least 30 students (34,431 rows, U.S. Department of Education's College Scorecard).

**Predicted.** The share of the class that completes within 150% of normal time (six years for a four-year degree), published six years after entry; a rate from 0 to 1.

**Known at prediction time.** The college's figures in the Scorecard file of the entry year: type, control, state and region, degrees, admission rate, ACT and SAT scores, cost and net price, aid and loan shares, enrollment by race and field of study, spending and faculty, and its latest completion and retention rates of older classes.

**What the test data stands for.** Each of four test windows is one entering class (2015 to 2018, newest first); training is every class that entered at least six years before, whose rate was published by then. About 92% of the test colleges also appear in training with older classes.

**Our changes to the source.** We rebuilt the task from the Department of Education's files: features from the entry year, the rate from six years later, and a five-year gap before each test class. The TableShift copy binarises the rate and takes features from the year it is reported. SAT scores from 2017 on, on the redesigned test, are put back on the old scale with the College Board's tables.

> **Use case fit: direct (the rows, features and split mirror the use case).** Everything the model sees is in the college's entry-year figures and the rate follows six years later, as in use. Only colleges still in the file six years after entry have a row (about a fifth of the 2015 entry rows are absent, and they completed less), so the task scores survivors. State and region carry their newest value in old files, a small exception.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |
| [`sat_concordance.csv`](sat_concordance.csv) | Read by `dataset.py`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/college_scorecard.md`](../../../../curation/records/college_scorecard.md)
- The original source: <https://collegescorecard.ed.gov/data/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/college_scorecard/`. To get them:

```text
College Scorecard "All Data Files" release of June 10, 2026 (U.S. Department of Education). The official link
on https://collegescorecard.ed.gov/data/ is
https://ed-public-download.scorecard.network/downloads/College_Scorecard_Raw_Data_06102026.zip; it answered
HTTP 403 (CloudFront) from our servers on 2026-10-06, so we take the Internet Archive copy of the same file.
Its MD5 equals the ETag of the original (38f26ca8776518f77836ddfa1e219de8).

mkdir -p local-data-warehouse/college_scorecard
wget -O local-data-warehouse/college_scorecard/College_Scorecard_Raw_Data_06102026.zip \
  "https://web.archive.org/web/20260822105756id_/https://ed-public-download.scorecard.network/downloads/College_Scorecard_Raw_Data_06102026.zip"
md5sum local-data-warehouse/college_scorecard/College_Scorecard_Raw_Data_06102026.zip

`sat_concordance.csv` next to this file holds Table 2 (total score) and Table 3 (math section) of the College
Board's "Concordance Tables" for converting new SAT scores to old ones (released May 9, 2016):
https://satsuite.collegeboard.org/media/pdf/higher-ed-brief-sat-concordance.pdf

The zip (470 MB) stays packed; `_load_raw` reads the 30 files MERGED1996_97_PP.csv to MERGED2025_26_PP.csv
from it. Which year each column of each file covers is in the data dictionary of this release (sheet
Institution_Cohort_Map; README "Released June 10, 2026") and in the technical documentation (version September
2025, the pages cited in the curation notes), pinned as Internet Archive snapshots:
https://web.archive.org/web/20260830015514/https://collegescorecard.ed.gov/files/CollegeScorecardDataDictionary.xlsx
https://web.archive.org/web/20260630125853/https://collegescorecard.ed.gov/files/InstitutionDataDocumentation.pdf
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/college_scorecard   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/college_scorecard   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://collegescorecard.ed.gov/data/ |
| year | 2026 |
| domain | education |
| license | CC BY (data.gov catalog entry of the U.S. Department of Education) |
| data_tags | Non-IID, Temporal, Spatial |
| reference | usdoe2026collegescorecard |
| rows x columns | 34,431 x 93 |
| task.target | completion_rate_150pct |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | cohort_year |
| task.time_unit | years |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | The Scorecard release defines no prediction task; TableShift binarizes the rate at 0.5 and scores accuracy, a different target from ours. |

<details>
<summary>Feature types: 7 categorical, 3 ordinal, 0 string, 0 datetime</summary>

- categorical (7): `STABBR`, `CONTROL`, `REGION`, `OPEFLAG`, `OPENADMP`, `MAIN`, `DISTANCEONLY`
- ordinal (3): `PREDDEG (Predominantly certificate-degree granting < Predominantly associate's-degree granting < Predominantly bachelor's-degree granting < Entirely graduate-degree granting)`, `HIGHDEG (Non-degree-granting < Certificate degree < Associate degree < Bachelor's degree < Graduate degree)`, `ADMCON7 (Neither required nor recommended < Considered but not required < Recommended < Required)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{usdoe2026collegescorecard,
    author       = {{U.S. Department of Education}},
    title        = {{College Scorecard}: All Data Files (Institution-Level Data, 1996-97 to 2025-26)},
    year         = {2026},
    month        = jun,
    note         = {Data release of June 10, 2026},
    howpublished = {\url{https://collegescorecard.ed.gov/data/}}
}
```

</details>

## Sample rows

The first 5 of 34,431 rows of the final frame (the oldest rows: the frame is sorted by `cohort_year`); 12 of 93 columns, the target first. Cells are cut at 40 characters.

| completion_rate_150pct | cohort_year | STABBR | MAIN | NUMBRANCH | PREDDEG | HIGHDEG | CONTROL | REGION | ADM_RATE | ADM_RATE_ALL | SATMT25 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.8191 | 2001 | IL | 1 | 1 | Predominantly bachelor's-degree granting | Graduate degree | Public | Great Lakes (IL, IN, MI, OH, WI) | 0.6443 | 0.6443 | nan |
| 0.5027 | 2001 | NC | 1 | 1 | Predominantly bachelor's-degree granting | Graduate degree | Public | Southeast (AL, AR, FL, GA, KY, LA, MS, … | 0.4245 | 0.4245 | 470 |
| 0.5446 | 2001 | NC | 1 | 1 | Predominantly bachelor's-degree granting | Graduate degree | Public | Southeast (AL, AR, FL, GA, KY, LA, MS, … | 0.737 | 0.737 | 470 |
| 0.5323 | 2001 | FL | 1 | 1 | Predominantly bachelor's-degree granting | Graduate degree | Private for-profit | Southeast (AL, AR, FL, GA, KY, LA, MS, … | 1 | 1 | nan |
| 0.3653 | 2001 | MD | 1 | 1 | Predominantly bachelor's-degree granting | Graduate degree | Public | Mid East (DE, DC, MD, NJ, NY, PA) | 0.5283 | 0.5283 | 390 |

## Curation notes

We start with the files MERGED1996_97_PP.csv to MERGED2025_26_PP.csv of the College Scorecard release of June 10, 2026 (U.S. Department of Education).

- Prediction point: the fall a first-time, full-time cohort enters a four-year institution. The college has its figures of that year, including its latest published outcomes, and predicts the share of the cohort that completes within 150% of normal time, published six files later (Institution_Cohort_Map).
- One row per institution and entering cohort of fall 2001-2018 (the first test scores and the last completion rates): the features of a four-year institution (ICLEVEL = 1) from the entry-year file, and as target `completion_rate_150pct` the C150_4 of the file six years later, joined on UNITID. The entry file's own C150_4, the rate of the cohort six years older, becomes C150_4_LATEST.
- We keep cohorts of at least 30 students (D150_4), the size below which the Scorecard suppresses its pooled rates (documentation p. 25).
- Selection Bias (Andrej, 2026-11-27): a row exists only if the institution is still in the file six years after entry, because its rate is published then, and its class has 30 or more students. The survivor cut removes 699 of 3,335 entry rows of the 2015 test cohort and 409 of 3,111 of 2018 (for-profit colleges most: 57% absent in 2015, 36% in 2018), the 30-student cut a further 244 and 265. The removed colleges completed less (prior completion rate 0.34 to 0.39 against 0.52 to 0.53 kept), so the task scores colleges that survived while a deployed model sees every entering class, the closing colleges included. The cut follows from the label and cannot be undone, only named.
- Features: close to TableShift's list. We drop columns the release fills from its newest file or one fixed year (LOCALE, CCBASIC, CCSIZSET, ACCREDAGENCY, HBCU, SCH_DEG), which would show old cohorts later information, series that end before the newest test cohort (the NSLDS student profile, the census shares, the writing scores) and mostly blank ones, and add per-year columns such as PREDDEG, C150_4_LATEST and RET_FT4. UG25ABV stays, though IPEDS collects it for odd falls only.
- SAT: from the 2017 cohort on the Scorecard reports the redesigned test, unlike every training cohort (median change within an institution from 2016 to 2017: +30 SATMT25, +70 SAT_AVG, against at most 7 between any two other years up to 2018). We put SATMT25, SATMT75 and SAT_AVG of those cohorts back on the old scale with the College Board's concordance tables (May 2016; linear between their 10-point steps), after which the median 2016-2017 change is 0 and -5 (Lennart, 2026-10-16). Untuned LightGBM R² on the 2018 and 2017 windows: 0.783 and 0.802 as published, 0.798 and 0.808 converted, 0.796 and 0.809 without SAT; the ACT columns cover most of the same institutions. SATVR25/75 stay out: the new reading-and-writing section has no table to the old critical reading section.
- The institution's own history stays: C150_4_LATEST and RET_FT4 are published in the entry-year file, and an entity's own history is legitimate under a temporal split. The latest rate carried forward scores R² 0.734 on the 2018 window (decision table), untuned LightGBM on all features 0.797.
- Codes become the data dictionary's labels. ADMCON7's -1 (not reported) and -2 (not applicable, the open-admission institutions up to 2013, blank from 2014 on) become missing.
- Race and ethnicity shares: in the 2008-09 and 2009-10 files an institution reports in the old IPEDS categories, the new ones or both, with 0.0 in the set it does not use. Each share becomes the sum of its new and old category, and UGDS_NHPI and UGDS_2MOR are missing where only the old set was used.
- We drop the identifier UNITID, ICLEVEL (constant after the filter) and D150_4 (from the outcome file). STABBR and REGION stay, though old files hold their newest value.
- Split: temporal by entering cohort with a label gap (splits comment), not grouped by institution, since a model is used on the next cohorts of institutions it has seen (decision table).
- Anomaly: completion rates of 0 (24 institution-cohorts) and 1 (14), and ACT 25th percentiles below 10 (56 rows), kept as reported.
- Note: we keep the rate as a regression target; TableShift binarizes it at 0.5.
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 3 columns are ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`); codes that mean unknown are missing
  (CLEAN-10).
- Columns recorded on one side of a window only (Lennart, 2026-11-11): `DISTANCEONLY` is recorded from the 2011 cohort on, so the 2015 and 2016 windows, whose train sides end at 2009 and 2010, train on cohorts without it and test on cohorts that all have it. Kept: a model fit then met the column the same way.

## Splits

Expanding-window temporal splits: 4 test window(s) of 1 time value, walking back from the newest data, newest first; train is all earlier data up to a gap of 5 time values. The test windows by `cohort_year`, as listed: 2018 (1,858 test, 23,353 train rows); 2017 (1,847 test, 21,491 train rows); 2016 (1,855 test, 19,576 train rows); 2015 (1,842 test, 17,634 train rows).

Train is every cohort that entered at least six years before the test cohort (a gap of five cohort years): a cohort's 150% completion rate is published six Scorecard files after it entered, in the file that also publishes the entry data of the cohort being predicted, so the five cohorts in between have no label yet at the prediction point. The windows roll back from the newest cohort while train keeps at least half of the 18 cohorts, which allows 4 windows instead of the 9 an IID task of this size would get. The cohorts of 2013 and 2014 are in no split: they sit in the gap of every window and before the oldest test window. Without the gap, untuned LightGBM reaches R² 0.86 instead of 0.81 (mean of the 4 windows): training on cohorts whose rate is not yet published overstates the scores.

4 repeat(s) x 1 fold(s) with seed 4267; train 17,634 to 23,353 rows, test 1,842 to 1,858 rows. Prediction horizon: 1 years. Gap between train and test: 5 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 23353 | 1858 | 2001 | 2012 | 2018 | 2018 |
| 1 | 0 | 21491 | 1847 | 2001 | 2011 | 2017 | 2017 |
| 2 | 0 | 19576 | 1855 | 2001 | 2010 | 2016 | 2016 |
| 3 | 0 | 17634 | 1842 | 2001 | 2009 | 2015 | 2015 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows college_scorecard`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2018 - 2018 (years) | 1858 | 0.678 | mean 0.5379, median 0.5381, p10 0.2857, p90 0.7978 | mean 0.4999, median 0.4917, p10 0.2397, p90 0.7781 | 9.074 | DISTANCEONLY (9.07), UGDS_2MOR (7.71), UGDS_NHPI (7.11) | 10: PCIP04, PCIP10, PCIP12, ... | 0.0807 |
| 1 | 2017 - 2017 (years) | 1847 | 0.624 | mean 0.5406, median 0.544, p10 0.2811, p90 0.8006 | mean 0.4973, median 0.4893, p10 0.2358, p90 0.7762 | 10.526 | DISTANCEONLY (10.53), UGDS_2MOR (8.62), UGDS_NHPI (8.03) | 10: PCIP04, PCIP10, PCIP12, ... | 0.0666 |
| 2 | 2016 - 2016 (years) | 1855 | 0.569 | mean 0.5421, median 0.5442, p10 0.277, p90 0.8077 | mean 0.4962, median 0.4873, p10 0.2356, p90 0.7746 | 18.419 | DISTANCEONLY (18.42), UGDS_2MOR (9.83), UGDS_NHPI (9.22) | 10: PCIP04, PCIP10, PCIP12, ... | 1 |
| 3 | 2015 - 2015 (years) | 1842 | 0.512 | mean 0.5454, median 0.5544, p10 0.2858, p90 0.8068 | mean 0.4953, median 0.4859, p10 0.2351, p90 0.7742 | 18.419 | DISTANCEONLY (18.42), UGDS_2MOR (11.82), UGDS_NHPI (11.26) | 10: PCIP04, PCIP10, PCIP12, ... | 1 |

## Decisions

### 1. Temporal split by entering cohort, not grouped by institution

A model is used on the next entering cohorts of institutions it has seen; train holds every cohort whose completion rate was published when the test cohort entered (six or more years older).

| test cohort | train cohorts | test rows | test institutions with a train cohort |
|---|---|---|---|
| 2018 | 2001-2012 | 1858 | 92.4% |
| 2017 | 2001-2011 | 1847 | 92.1% |
| 2016 | 2001-2010 | 1855 | 92.3% |
| 2015 | 2001-2009 | 1842 | 91.9% |

### 2. The institution's latest published completion and retention rates are features

Both are in the entry-year file, so the college has them at the prediction point. The latest completion rate, carried forward through a line fit on the train side, is the baseline to beat (table); untuned LightGBM on all features beats it on every window.

| test cohort | with a published rate | R² of the carried-forward rate |
|---|---|---|
| 2018 | 98.9% | 0.734 |
| 2017 | 98.9% | 0.759 |
| 2016 | 98.8% | 0.753 |
| 2015 | 98.3% | 0.742 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `splits_rows_unused`: 3,676 row(s) (10.7%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 3 feature(s) mostly one value whose other values become much rarer or more common in a test window: `PCIP46` (r0f0 2.53% of the train rows other than 0.0, 5.11% of the test rows); `PCIP47` (r0f0 4.76% of the train rows other than 0.0, 7.91% of the test rows); `PCIP48` (r0f0 2.19% of the train rows other than 0.0, 5.49% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Four windows against the nine an IID split of 34,431 institution cohorts would get (SPLIT-33): the five-year gap until a cohort's completion rate is published leaves no fifth window that trains on half of the 18 cohorts. The splits comment names the target, the count reached and what stops more (SPLIT-15; Lennart, 2026-11-26).
- `splits_feature_missing_in_test`: Decided (Lennart, 2026-11-11): `DISTANCEONLY` is recorded from the 2011 cohort on, so the 2015 and 2016 windows train on cohorts without it (curation_comments).

## Data checks

### Feature summary

<details>
<summary>Show the table (93 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| DISTANCEONLY | category | 19576 | 56.86 | 2 | 0.0, 1.0 |
| ADMCON7 | category | 5646 | 16.4 | 4 | Required, Recommended, Neither required nor recommended, Considered but not req… |
| OPENADMP | category | 21 | 0.06 | 3 | No, Yes, Does not enroll first-time students |
| STABBR | category | 0 | 0 | 57 | NY, CA, PA, OH, FL, TX, MA, IL, NC, GA |
| MAIN | category | 0 | 0 | 2 | 1, 0 |
| PREDDEG | category | 1 | 0 | 4 | Predominantly bachelor's-degree granting, Predominantly associate's-degree gran… |
| HIGHDEG | category | 0 | 0 | 5 | Graduate degree, Bachelor's degree, Associate degree, Non-degree-granting, Cert… |
| CONTROL | category | 0 | 0 | 3 | Private nonprofit, Public, Private for-profit |
| REGION | category | 0 | 0 | 10 | Southeast (AL, AR, FL, GA, KY, LA, MS, NC, SC, TN, VA, WV), Mid East (DE, DC, M… |
| OPEFLAG | category | 0 | 0 | 5 | Participates in Title IV federal financial aid programs, Branch campus of a mai… |
| NPT4_PUB | float64 | 27908 | 81.05 | 5402 | 14183.0, 12503.0, 8258.0, 14656.0, 8909.0, 14589.0, 9493.0, 12152.0, 8243.0, 14… |
| NPT4_PRIV | float64 | 22443 | 65.18 | 9483 | 20989.0, 23345.0, 21336.0, 18539.0, 22302.0, 19725.0, 18963.0, 24231.0, 18595.0… |
| UG25ABV | float64 | 17320 | 50.3 | 6075 | 0.0, 0.0073, 0.0096, 0.0034, 0.0061, 0.0955, 0.0038, 0.0053, 0.0057, 0.0045 |
| ACTMT75 | float64 | 16799 | 48.79 | 29 | 25.0, 24.0, 26.0, 23.0, 27.0, 22.0, 28.0, 29.0, 21.0, 20.0 |
| ACTMT25 | float64 | 16796 | 48.78 | 34 | 17.0, 18.0, 16.0, 19.0, 20.0, 21.0, 22.0, 15.0, 23.0, 24.0 |
| ACTEN75 | float64 | 16788 | 48.76 | 29 | 25.0, 24.0, 26.0, 23.0, 27.0, 22.0, 28.0, 29.0, 21.0, 30.0 |
| ACTEN25 | float64 | 16785 | 48.75 | 34 | 19.0, 20.0, 18.0, 17.0, 21.0, 16.0, 15.0, 22.0, 23.0, 24.0 |
| UGDS_NHPI | float64 | 16400 | 47.63 | 432 | 0.0, 0.0006, 0.0007, 0.0008, 0.001, 0.0009, 0.0005, 0.0011, 0.0004, 0.0013 |
| UGDS_2MOR | float64 | 16400 | 47.63 | 1147 | 0.0, 0.0295, 0.0195, 0.0236, 0.0154, 0.0199, 0.018, 0.0181, 0.0238, 0.0177 |
| COSTT4_A | float64 | 15942 | 46.3 | 15125 | 17700.0, 24725.0, 18700.0, 21120.0, 33700.0, 16682.0, 32045.0, 21105.0, 21029.0… |
| PCTFLOAN | float64 | 15680 | 45.54 | 7038 | 0.0, 1.0, 0.6628, 0.6667, 0.8333, 0.5597, 0.6043, 0.6966, 0.7722, 0.6253 |
| FTFTPCTPELL | float64 | 13686 | 39.75 | 7049 | 0.0, 0.5, 1.0, 0.3333, 0.6667, 0.4, 0.4286, 0.375, 0.6, 0.4444 |
| FTFTPCTFLOAN | float64 | 13686 | 39.75 | 7345 | 0.0, 1.0, 0.75, 0.8333, 0.6667, 0.8571, 0.8, 0.5, 0.625, 0.7778 |
| ACTCM75 | float64 | 13682 | 39.74 | 28 | 25.0, 24.0, 26.0, 23.0, 27.0, 28.0, 22.0, 29.0, 21.0, 30.0 |
| ACTCM25 | float64 | 13677 | 39.72 | 34 | 19.0, 20.0, 18.0, 21.0, 17.0, 22.0, 23.0, 16.0, 24.0, 25.0 |
| PCTPELL | float64 | 13669 | 39.7 | 6916 | 0.0, 0.3333, 0.2681, 0.5, 0.3478, 0.3317, 0.2965, 0.2498, 0.3937, 0.4444 |
| STUFACR | float64 | 13596 | 39.49 | 76 | 12.0, 14.0, 13.0, 11.0, 15.0, 16.0, 17.0, 10.0, 18.0, 19.0 |
| SATMT25 | float64 | 13397 | 38.91 | 304 | 450.0, 460.0, 430.0, 440.0, 470.0, 490.0, 420.0, 500.0, 480.0, 410.0 |
| SATMT75 | float64 | 13398 | 38.91 | 274 | 570.0, 560.0, 580.0, 550.0, 590.0, 610.0, 540.0, 600.0, 530.0, 620.0 |
| SAT_AVG | float64 | 11064 | 32.13 | 808 | 1010.0, 1030.0, 1050.0, 990.0, 970.0, 1070.0, 1090.0, 950.0, 930.0, 1105.0 |
| GRADS | float64 | 9879 | 28.69 | 5806 | 1.0, 18.0, 4.0, 7.0, 5.0, 8.0, 12.0, 3.0, 13.0, 9.0 |
| ENDOWBEGIN | float64 | 9297 | 27 | 24441 | 0.0, 39000.0, 442871.0, 65712.0, 134104.0, 1660594.0, 312884.0, 58622.0, 190100… |
| RET_FT4 | float64 | 6743 | 19.58 | 5307 | 0.75, 0.8, 1.0, 0.7, 0.5, 0.71, 0.78, 0.72, 0.68, 0.76 |
| ADM_RATE | float64 | 5778 | 16.78 | 7562 | 1.0, 0.5, 0.6667, 0.7438, 0.75, 0.6279, 0.685, 0.7147, 0.8333, 0.8381 |
| ADM_RATE_ALL | float64 | 5229 | 15.19 | 7462 | 1.0, 0.6625, 0.6544, 0.6409, 0.6747, 0.6642, 0.6706, 0.6335, 0.6773, 0.6742 |
| PFTFAC | float64 | 2256 | 6.55 | 8113 | 1.0, 0.5, 0.6667, 0.3333, 0.25, 0.6, 0.75, 0.8, 0.4, 0.8333 |
| C150_4_LATEST | float64 | 1221 | 3.55 | 8074 | 0.5, 1.0, 0.3333, 0.4, 0.0, 0.6667, 0.4286, 0.6, 0.25, 0.2 |
| TUITIONFEE_IN | float64 | 425 | 1.23 | 15435 | 17148.0, 16356.0, 15600.0, 14880.0, 0.0, 14196.0, 11880.0, 13548.0, 9000.0, 566… |
| TUITIONFEE_OUT | float64 | 425 | 1.23 | 15806 | 17148.0, 15600.0, 16356.0, 14880.0, 14196.0, 0.0, 11880.0, 13548.0, 18000.0, 90… |
| AVGFACSAL | float64 | 288 | 0.84 | 9006 | 5781.0, 6876.0, 5723.0, 5914.0, 4977.0, 5605.0, 5685.0, 5894.0, 6244.0, 5820.0 |
| TUITFTE | float64 | 204 | 0.59 | 17681 | 0.0, 3860.0, 7723.0, 6433.0, 4518.0, 6694.0, 5727.0, 3130.0, 11059.0, 6657.0 |
| INEXPFTE | float64 | 204 | 0.59 | 14090 | 5032.0, 0.0, 5089.0, 6199.0, 4963.0, 5196.0, 4362.0, 6090.0, 4405.0, 7042.0 |
| PPTUG_EF | float64 | 35 | 0.1 | 5793 | 0.0, 0.0011, 0.0082, 0.006, 0.0074, 0.0073, 0.0193, 0.0019, 0.0006, 0.0157 |
| PCIP01 | float64 | 28 | 0.08 | 1187 | 0.0, 0.0333, 0.012, 0.0018, 0.0016, 0.0106, 0.0331, 0.0028, 0.0037, 0.0387 |
| PCIP03 | float64 | 28 | 0.08 | 1042 | 0.0, 0.0034, 0.0033, 0.0026, 0.0044, 0.0053, 0.0023, 0.0038, 0.0022, 0.005 |
| PCIP04 | float64 | 28 | 0.08 | 860 | 0.0, 0.0019, 0.0029, 0.0025, 0.0039, 0.0049, 0.0077, 0.0036, 0.0008, 0.0126 |
| PCIP05 | float64 | 28 | 0.08 | 846 | 0.0, 0.0008, 0.0011, 0.0009, 0.0016, 0.0032, 0.0022, 0.0017, 0.0021, 0.0006 |
| PCIP09 | float64 | 28 | 0.08 | 1858 | 0.0, 0.0333, 0.0476, 0.0385, 0.0305, 0.0238, 0.0357, 0.0336, 0.0192, 0.0495 |
| PCIP10 | float64 | 28 | 0.08 | 1036 | 0.0, 0.0018, 0.002, 0.0008, 0.0004, 0.0022, 0.0015, 0.0019, 0.0014, 0.0024 |
| PCIP11 | float64 | 28 | 0.08 | 2677 | 0.0, 0.0101, 0.0169, 0.0115, 0.012, 0.0097, 0.0119, 0.014, 0.0144, 0.0149 |
| PCIP12 | float64 | 28 | 0.08 | 1035 | 0.0, 1.0, 0.0019, 0.0032, 0.0034, 0.0043, 0.0046, 0.0009, 0.005, 0.0008 |
| PCIP13 | float64 | 28 | 0.08 | 3279 | 0.0, 0.1429, 0.125, 0.0833, 0.1, 0.1111, 0.0455, 0.2, 0.0909, 0.1176 |
| PCIP14 | float64 | 28 | 0.08 | 2598 | 0.0, 0.0027, 0.0014, 0.0016, 0.0022, 0.0032, 0.003, 0.0023, 0.0026, 0.0039 |
| PCIP15 | float64 | 28 | 0.08 | 2180 | 0.0, 0.0011, 0.0009, 0.001, 0.0017, 0.0056, 0.0005, 0.0019, 0.004, 0.0054 |
| PCIP16 | float64 | 28 | 0.08 | 932 | 0.0, 0.0093, 0.0056, 0.0066, 0.0047, 0.0065, 0.0068, 0.005, 0.0067, 0.0033 |
| PCIP19 | float64 | 28 | 0.08 | 1294 | 0.0, 0.0078, 0.0095, 0.0115, 0.014, 0.0053, 0.0042, 0.0017, 0.0076, 0.016 |
| PCIP22 | float64 | 28 | 0.08 | 1005 | 0.0, 0.0047, 0.0026, 0.0048, 0.0034, 0.0033, 0.0036, 0.0041, 0.0045, 0.0049 |
| PCIP23 | float64 | 28 | 0.08 | 1510 | 0.0, 0.0132, 0.0161, 0.0153, 0.0233, 0.0175, 0.0216, 0.0179, 0.0261, 0.0198 |
| PCIP24 | float64 | 28 | 0.08 | 3439 | 0.0, 1.0, 0.0017, 0.0024, 0.0018, 0.0023, 0.0028, 0.0027, 0.0022, 0.0019 |
| PCIP25 | float64 | 28 | 0.08 | 117 | 0.0, 0.0003, 0.0025, 0.0053, 0.0035, 0.0006, 0.0022, 0.0026, 0.0019, 0.0011 |

(33 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.07 | 0.045 | -0.262 | 0.04 | 0.018 | log1p | 22990 | 4.45193e+08 | exponential |

### Numeric features

<details>
<summary>Show the table (83 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| cohort_year | 34431 | 2009.42 | 5.13661 | 2001 | 2018 |
| NUMBRANCH | 34431 | 2.57291 | 7.4031 | 1 | 84 |
| ADM_RATE | 28653 | 0.661677 | 0.193928 | 0.0348 | 1 |
| ADM_RATE_ALL | 29202 | 0.660205 | 0.190437 | 0.0348 | 1 |
| SATMT25 | 21034 | 480.24 | 73.3256 | 100 | 799 |
| SATMT75 | 21033 | 590.138 | 70.4069 | 100 | 800 |
| ACTCM25 | 20754 | 20.2827 | 3.45335 | 1 | 35 |
| ACTCM75 | 20749 | 25.4175 | 3.3352 | 8 | 36 |
| ACTEN25 | 17646 | 19.3663 | 3.78721 | 1 | 35 |
| ACTEN75 | 17643 | 25.6955 | 3.75054 | 6 | 36 |
| ACTMT25 | 17635 | 19.2291 | 3.40503 | 1 | 35 |
| ACTMT75 | 17632 | 25.1222 | 3.40352 | 8 | 36 |
| SAT_AVG | 23367 | 1062.53 | 128.823 | 510 | 1599 |
| PCIP01 | 34403 | 0.00521458 | 0.0239788 | 0 | 0.5821 |
| PCIP03 | 34403 | 0.00648868 | 0.0247151 | 0 | 0.9158 |
| PCIP04 | 34403 | 0.00359872 | 0.0302291 | 0 | 1 |
| PCIP05 | 34403 | 0.00349528 | 0.0136827 | 0 | 0.5299 |
| PCIP09 | 34403 | 0.0312546 | 0.0407549 | 0 | 1 |
| PCIP10 | 34403 | 0.0045534 | 0.0352161 | 0 | 1 |
| PCIP11 | 34403 | 0.0389503 | 0.0875863 | 0 | 1 |
| PCIP12 | 34403 | 0.00666789 | 0.0555703 | 0 | 1 |
| PCIP13 | 34403 | 0.0662541 | 0.0859977 | 0 | 1 |
| PCIP14 | 34403 | 0.0255403 | 0.0844615 | 0 | 1 |
| PCIP15 | 34403 | 0.0193951 | 0.0775433 | 0 | 1 |
| PCIP16 | 34403 | 0.00813709 | 0.015533 | 0 | 0.5 |
| PCIP19 | 34403 | 0.00807298 | 0.0263283 | 0 | 0.7701 |
| PCIP22 | 34403 | 0.00467183 | 0.0287524 | 0 | 1 |
| PCIP23 | 34403 | 0.0246295 | 0.0299702 | 0 | 0.8211 |
| PCIP24 | 34403 | 0.0508728 | 0.125311 | 0 | 1 |
| PCIP25 | 34403 | 5.27977e-05 | 0.00122597 | 0 | 0.0718 |
| PCIP26 | 34403 | 0.0417736 | 0.0474625 | 0 | 1 |
| PCIP27 | 34403 | 0.00850847 | 0.0123037 | 0 | 0.5 |
| PCIP29 | 34403 | 9.96512e-05 | 0.00315349 | 0 | 0.2745 |
| PCIP30 | 34403 | 0.017111 | 0.0465125 | 0 | 1 |
| PCIP31 | 34403 | 0.0177906 | 0.0316303 | 0 | 0.642 |
| PCIP38 | 34403 | 0.00918431 | 0.0453805 | 0 | 1 |
| PCIP39 | 34403 | 0.0352324 | 0.157046 | 0 | 1 |
| PCIP40 | 34403 | 0.011757 | 0.0193646 | 0 | 0.3502 |
| PCIP41 | 34403 | 0.000336811 | 0.00460113 | 0 | 0.2769 |
| PCIP42 | 34403 | 0.048524 | 0.0493484 | 0 | 1 |
| PCIP43 | 34403 | 0.0277533 | 0.0547233 | 0 | 1 |
| PCIP44 | 34403 | 0.0152579 | 0.0358613 | 0 | 0.7464 |
| PCIP45 | 34403 | 0.053261 | 0.0713581 | 0 | 1 |
| PCIP46 | 34403 | 0.00139725 | 0.0158547 | 0 | 0.6429 |
| PCIP47 | 34403 | 0.00342943 | 0.0294121 | 0 | 0.7728 |
| PCIP48 | 34403 | 0.000890512 | 0.00825364 | 0 | 0.2946 |
| PCIP49 | 34403 | 0.00330846 | 0.0325076 | 0 | 1 |
| PCIP50 | 34403 | 0.0694291 | 0.166086 | 0 | 1 |
| PCIP51 | 34403 | 0.113515 | 0.180078 | 0 | 1 |
| PCIP52 | 34403 | 0.192134 | 0.163596 | 0 | 1 |
| PCIP54 | 34403 | 0.0156143 | 0.0202216 | 0 | 0.2591 |
| UGDS | 34428 | 4566.96 | 6803.5 | 0 | 175200 |
| UGDS_WHITE | 34428 | 0.599589 | 0.266563 | 0 | 1 |
| UGDS_BLACK | 34428 | 0.134524 | 0.19688 | 0 | 1 |
| UGDS_HISP | 34428 | 0.107442 | 0.183492 | 0 | 1 |
| UGDS_ASIAN | 34428 | 0.0391354 | 0.0640384 | 0 | 1 |
| UGDS_AIAN | 34428 | 0.011897 | 0.0642584 | 0 | 1 |
| UGDS_NHPI | 18031 | 0.00355948 | 0.0269691 | 0 | 0.9973 |
| UGDS_2MOR | 18031 | 0.0257509 | 0.0256161 | 0 | 0.4072 |
| UGDS_NRA | 34428 | 0.0307382 | 0.0499117 | 0 | 1 |

(23 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (42 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ADMCON7 | 1 | Required | 22904 | 66.52 |
| ADMCON7 | 2 | &lt;NA> | 5646 | 16.4 |
| ADMCON7 | 3 | Recommended | 3039 | 8.83 |
| ADMCON7 | 4 | Neither required nor recommended | 2502 | 7.27 |
| ADMCON7 | 5 | Considered but not required | 340 | 0.99 |
| CONTROL | 1 | Private nonprofit | 19266 | 55.96 |
| CONTROL | 2 | Public | 11319 | 32.87 |
| CONTROL | 3 | Private for-profit | 3846 | 11.17 |
| DISTANCEONLY | 1 | &lt;NA> | 19576 | 56.86 |
| DISTANCEONLY | 2 | 0.0 | 14772 | 42.9 |
| DISTANCEONLY | 3 | 1.0 | 83 | 0.24 |
| HIGHDEG | 1 | Graduate degree | 23553 | 68.41 |
| HIGHDEG | 2 | Bachelor's degree | 9730 | 28.26 |
| HIGHDEG | 3 | Associate degree | 895 | 2.6 |
| HIGHDEG | 4 | Non-degree-granting | 217 | 0.63 |
| HIGHDEG | 5 | Certificate degree | 36 | 0.1 |
| MAIN | 1 | 1 | 31180 | 90.56 |
| MAIN | 2 | 0 | 3251 | 9.44 |
| OPEFLAG | 1 | Participates in Title IV federal financial aid programs | 33981 | 98.69 |
| OPEFLAG | 2 | Branch campus of a main campus that participates in Title IV | 272 | 0.79 |
| OPEFLAG | 3 | Deferment only - limited participation | 120 | 0.35 |
| OPEFLAG | 4 | Not currently participating in Title IV, has an OPE ID number | 46 | 0.13 |
| OPEFLAG | 5 | New participants (became eligible during the collection year) | 12 | 0.03 |
| OPENADMP | 1 | No | 28837 | 83.75 |
| OPENADMP | 2 | Yes | 5571 | 16.18 |
| OPENADMP | 3 | &lt;NA> | 21 | 0.06 |
| OPENADMP | 4 | Does not enroll first-time students | 2 | 0.01 |
| PREDDEG | 1 | Predominantly bachelor's-degree granting | 29327 | 85.18 |
| PREDDEG | 2 | Predominantly associate's-degree granting | 4371 | 12.69 |
| PREDDEG | 3 | Predominantly certificate-degree granting | 704 | 2.04 |
| PREDDEG | 4 | Entirely graduate-degree granting | 28 | 0.08 |
| PREDDEG | 5 | &lt;NA> | 1 | 0 |
| REGION | 1 | Southeast (AL, AR, FL, GA, KY, LA, MS, NC, SC, TN, VA, WV) | 8390 | 24.37 |
| REGION | 2 | Mid East (DE, DC, MD, NJ, NY, PA) | 6228 | 18.09 |
| REGION | 3 | Great Lakes (IL, IN, MI, OH, WI) | 5169 | 15.01 |
| REGION | 4 | Plains (IA, KS, MN, MO, NE, ND, SD) | 3607 | 10.48 |
| REGION | 5 | Far West (AK, CA, HI, NV, OR, WA) | 3596 | 10.44 |
| STABBR | 1 | NY | 2788 | 8.1 |
| STABBR | 2 | CA | 2207 | 6.41 |
| STABBR | 3 | PA | 2166 | 6.29 |
| STABBR | 4 | OH | 1540 | 4.47 |
| STABBR | 5 | FL | 1484 | 4.31 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727e-2233-7f62-ae7e-882d8c2a2e3a |
| checksum | v2:b6ed2924f6a75d4a7b80cfa058b832db31f671f9e7b3f37afd1e61bd2e8891ec |
| built_at | 2026-12-14T03:00:01+00:00 |
| path | college_scorecard/01a2727e-2233-7f62-ae7e-882d8c2a2e3a |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
