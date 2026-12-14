---
report_format: data-foundry-report-v2
unique_name: anes_voting_2026
container_format: 2
checksum: v2:b5754d75e115aa96408cb1a617246c87179956df2f8ae9d2a3a21d2dd29fd01e
build:
  uuid: 01a2727d-d2fa-7a83-868a-544a3616e688
  checksum: v2:b5754d75e115aa96408cb1a617246c87179956df2f8ae9d2a3a21d2dd29fd01e
  built_at: '2026-12-14T02:59:48+00:00'
  path: anes_voting_2026/01a2727d-d2fa-7a83-868a-544a3616e688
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
  n_rows: 48587
  n_features: 261
  dtypes:
    category: 215
    float64: 47
  n_test_dataset_rows: null
task:
  target: VCF0702
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: VCF0702
  time_on: VCF0004
  time_unit: years
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Each test window is one study, that is one election: a pollster builds
    a likely-voter screen from the elections already studied and applies it at the
    next one, the test Pew''s likely-voter study names for such a model ("Applying
    these models to other elections will reveal how well they can be generalized").
    ANES sets no prediction task and TableShift splits its voting task by region,
    so no source sets the length. The studies are four years apart from 2004 on (two
    years between 2000, 2002 and 2004), so a window''s model is up to four years old,
    as a pollster''s would be. The test windows are the nine newest studies (CC 2026-11-11),
    newest first: 2024, 2020, 2016, 2012, 2008, 2004, 2002 (the data''s only midterm
    study with both interviews), 2000 and 1996; nine is also the count a random split
    of this many respondents gets (3 x 3 folds). Four windows train on less than half
    the respondents: 2004 (49.2%), 2002 (46.4%), 2000 (43.2%) and 1996 (40.0%), as
    the studies from 2012 on hold 3,648 to 7,442 respondents against 1,066 to 2,102
    before; the five newest train on half or more, so no more windows are under half
    than above it, and the four add the only midterm and three more presidential elections
    (5,498 test respondents). No gap is needed: a study''s labels come from its post-election
    interview, held after the election and years before the next study''s pre-election
    interview. How the data arrive (Andrej, 2026-11-11): a study''s respondents answer
    in the weeks before one election day and report their vote in the post-election
    interview within about two months, while the next study comes two to four years
    later, so every training label is in before a window starts. The cross-year id
    (dropped from the features) links 2,917 respondents across studies, all in the
    panels of 1956-1960, 1972-1976, 1992-1996 and 2000-2002; of the nine test windows,
    two hold re-interviewed respondents whose earlier row is on the training side,
    1996 (545 of 1,534, all from 1992) and 2002 (991 of 1,344, all from 2000), and
    the other seven hold none. Turnout travels with the respondent: of the 1996 repeats,
    87.8% of those who said they voted in 1992 say so again, against 35.3% of those
    who did not (2002: 84.7% against 19.9%).'
  n_train:
    min: 19455
    max: 43633
  n_test:
    min: 1066
    max: 7442
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  - splits_feature_rare_rate_shift
  accepted:
    splits_train_under_half: 'Signed off (Lennart, 2026-11-11): the four oldest elections
      train on 49.2%, 46.4%, 43.2% and 40.0% of the respondents, beside five on 51.4%
      to 89.8%; kept as the curator''s exception to SPLIT-14''s half-data floor (Andrej,
      2026-11-19).'
    splits_feature_missing_in_test: 'Decided (Lennart, 2026-11-11): 95 questions asked
      in some election years only, missing in the test elections whose questionnaire
      left them out; a model fit before the election met the same questionnaire (curation_comments).'
decisions: []
---

# anes_voting_2026

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `VCF0702`, scored with `roc_auc` on temporal splits by `VCF0004` (one step is a year). 48,587 rows and 261 features. Source: Other (2026).

Built as `01a2727d-d2fa-7a83-868a-544a3616e688` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a survey respondent vote in the coming US national election?

**Use case.** For example, a pollster estimates after the pre-election interview whether each respondent will turn out, to weight the poll towards likely voters.

**One row.** One respondent of the American National Election Studies who completed both the pre-election and the post-election interview of a presidential or midterm election, 1948-2024.

**Predicted.** Whether the respondent says in the post-election interview that they voted (78% say so).

**Known at prediction time.** The year and the pre-election answers: background (age, gender, race, education, income, region), party identification, interest in the campaign, likes and dislikes of parties and candidates, opinions on issues and the economy, and the stated intention to vote.

**What the test data stands for.** Each of the last nine studies (1996 to 2024: eight presidential elections and the 2002 midterm) is the test data once, with every earlier study for training, as a pollster applies a likely-voter screen built on the elections already studied at the next one; the four oldest train on 40% to 49% of the respondents.

**Our changes to the source.** We keep only respondents with both interviews and drop the questions the codebook ties to the post-election interview, among them an item built from the respondent's House vote.

> **Use case fit: approximate (a stand-in with a known gap).** The questions are not marked as pre- or post-election; we drop those the codebook ties to the post-election interview, so a few later answers may remain. The label is the respondent's own report of voting, not a checked record.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/anes_voting_2026.md`](../../../../curation/records/anes_voting_2026.md)
- The original source: <https://electionstudies.org/data-center/anes-time-series-cumulative-data-file/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/anes_voting_2026/`. To get them:

```text
No automatic download supported!

mkdir -p local-data-warehouse/anes_voting_2026/

Download the February 5, 2026 CSV version, unzip and place the .csv in local-data-warehouse/anes_voting_2026/anes_timeseries_cdf_csv_20260205.csv.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/anes_voting_2026   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/anes_voting_2026   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://electionstudies.org/data-center/anes-time-series-cumulative-data-file/ |
| year | 2026 |
| domain | social science |
| license | Use for research or statistical purposes |
| data_tags | Non-IID, Temporal |
| reference | anes2026timeseries |
| rows x columns | 48,587 x 262 |
| task.target | VCF0702 |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | VCF0702 |
| task.time_on | VCF0004 |
| task.time_unit | years |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | ANES (the data's first publication) defines no prediction task. TableShift (Gardner et al. 2023), which defined the voting task, scores accuracy for every task of its benchmark, a house convention, not a choice from the decision; our task differs (temporal year splits, pre-election items only) and 78% voted, so accuracy at 0.5 is coarse. Original rejected: TableShift accuracy. roc_auc is the binary fallback. |

<details>
<summary>Feature types: 150 categorical, 65 ordinal, 0 string, 0 datetime</summary>

- categorical (150): `VCF0104`, `VCF0105a`, `VCF0105b`, `VCF0106`, `VCF0107`, `VCF0108`, `VCF0109`, `VCF0112`, `VCF0113`, `VCF0115`, `VCF0116`, `VCF0118`, `VCF0126`, `VCF0127`, `VCF0127a`, `VCF0127b`, `VCF0132`, `VCF0134`, `VCF0135`, `VCF0137`, `VCF0143`, `VCF0146`, `VCF0147`, `VCF0148`, `VCF0148a`, `VCF0149`, `VCF0150`, `VCF0151`, `VCF0152`, `VCF0154a`, `VCF0154b`, `VCF0156`, `VCF0157`, `VCF0170d`, `VCF0302`, `VCF0358`, `VCF0359`, `VCF0360`, `VCF0361`, `VCF0370`, `VCF0371`, `VCF0372`, `VCF0373`, `VCF0374`, `VCF0375a`, `VCF0375b`, `VCF0376a`, `VCF0376b`, `VCF0377a`, `VCF0377b`, `VCF0378a`, `VCF0378b`, `VCF0379a`, `VCF0379b`, `VCF0380`, `VCF0381a`, `VCF0381b`, `VCF0382a`, `VCF0382b`, `VCF0383a`, `VCF0383b`, `VCF0384a`, `VCF0384b`, `VCF0385a`, `VCF0385b`, `VCF0386`, `VCF0387a`, `VCF0387b`, `VCF0388a`, `VCF0388b`, `VCF0389a`, `VCF0389b`, `VCF0390a`, `VCF0390b`, `VCF0391a`, `VCF0391b`, `VCF0392`, `VCF0393a`, `VCF0393b`, `VCF0394a`, `VCF0394b`, `VCF0395a`, `VCF0395b`, `VCF0396a`, `VCF0396b`, `VCF0397a`, `VCF0397b`, `VCF0450`, `VCF0475`, `VCF0476a`, `VCF0476b`, `VCF0477a`, `VCF0477b`, `VCF0478a`, `VCF0478b`, `VCF0479a`, `VCF0479b`, `VCF0480a`, `VCF0480b`, `VCF0481`, `VCF0482a`, `VCF0482b`, `VCF0483a`, `VCF0483b`, `VCF0484a`, `VCF0484b`, `VCF0485a`, `VCF0485b`, `VCF0486a`, `VCF0486b`, `VCF0487`, `VCF0488a`, `VCF0488b`, `VCF0489a`, `VCF0489b`, `VCF0490a`, `VCF0490b`, `VCF0491a`, `VCF0491b`, `VCF0492a`, `VCF0492b`, `VCF0493`, `VCF0494a`, `VCF0494b`, `VCF0495a`, `VCF0495b`, `VCF0496a`, `VCF0496b`, `VCF0497a`, `VCF0497b`, `VCF0498a`, `VCF0498b`, `VCF0702`, `VCF0713`, `VCF0714`, `VCF9028`, `VCF9029`, `VCF9044`, `VCF9217`, `VCF9218`, `VCF9222`, `VCF9224`, `VCF9243`, `VCF9265`, `VCF9277`, `VCF9278`, `VCF9279`, `VCF9280`, `VCF9281`, `VCF9282`
- ordinal (65): `VCF0110 (grade school or less (0-8 grades) < high school (12 grades or fewer, incl. non-college training) < some college (13 grades or more, no degree) < college or advanced degree)`, `VCF0111 (rural, small towns, outlying and adjacent areas < suburban areas < central cities)`, `VCF0114 (0-16 percentile < 17-33 percentile < 34-67 percentile < 68-95 percentile < 96-100 percentile)`, `VCF0130a (never < a few times a year < once or twice a month < almost every week < every week, once a week < every week, more than once a week)`, `VCF0138 (none < one < two < three or more)`, `VCF0140 (8 grades or less < 9-12 grades, no diploma or equivalency < 12 grades, diploma or equivalency < 12 grades, diploma or equivalency plus non-academic training < some college, no degree; junior or community college degree (AA) < BA level degrees; advanced degrees)`, `VCF0140a (8 grades or less < 9-12 grades, no diploma or equivalency < 12 grades, diploma or equivalency < 12 grades, diploma or equivalency plus non-academic training < some college, no degree; junior or community college degree (AA) < BA level degrees < advanced degrees incl. LLB)`, `VCF0301 (strong Democrat < weak Democrat < independent - Democrat < independent - independent < independent - Republican < weak Republican < strong Republican)`, `VCF0303 (Democrats (including leaners) < independents < Republicans (including leaners))`, `VCF0305 (independent < leaning independent < weak partisan < strong partisan)`, `VCF0310 (not much interested < somewhat interested < very much interested)`, `VCF0311 (don't care very much < care a good deal)`, `VCF0314 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0315 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0318 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0319 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0338 (not well at all < not too well < quite well < extremely well)`, `VCF0339 (not well at all < not too well < quite well < extremely well)`, `VCF0341 (not well at all < not too well < quite well < extremely well)`, `VCF0350 (not well at all < not too well < quite well < extremely well)`, `VCF0351 (not well at all < not too well < quite well < extremely well)`, `VCF0353 (not well at all < not too well < quite well < extremely well)`, `VCF0354 (not well at all < not too well < quite well < extremely well)`, `VCF0355 (not well at all < not too well < quite well < extremely well)`, `VCF0356 (not well at all < not too well < quite well < extremely well)`, `VCF0357 (not well at all < not too well < quite well < extremely well)`, `VCF0362 (not well at all < not too well < quite well < extremely well)`, `VCF0365 (not well at all < not too well < quite well < extremely well)`, `VCF0366 (not well at all < not too well < quite well < extremely well)`, `VCF0367 (not well at all < not too well < quite well < extremely well)`, `VCF0368 (not well at all < not too well < quite well < extremely well)`, `VCF0369 (not well at all < not too well < quite well < extremely well)`, `VCF0401 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0402 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0405 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0406 (no mentions < one mention < two mentions < three mentions < four mentions < five mentions)`, `VCF0451 (approve strongly < approve not strongly < disapprove not strongly < disapprove strongly)`, `VCF0850 (a book written by men, not the Word of God < the Word of God, but not everything in it to be taken literally < the actual Word of God, to be taken literally, word for word)`, `VCF0870 (better < stayed same < worse)`, `VCF0871 (much better < somewhat better < stayed same < somewhat worse < much worse)`, `VCF0872 (get better < stay about the same < get worse)`, `VCF9009 (approve strongly < approve not strongly < disapprove not strongly < disapprove strongly)`, `VCF9044a (better < same (haven't made much difference) < worse)`, `VCF9045 (weaker < same < stronger)`, `VCF9122 (one < two < three < four < five < six < seven or more)`, `VCF9209 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9210 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9211 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9212 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9213 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9214 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9215 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9216 (not well at all < slightly well < moderately well < very well < extremely well)`, `VCF9220 (gotten better < stayed the same < gotten worse)`, `VCF9225 (better < stayed same < worse)`, `VCF9226 (much better < somewhat better < same < somewhat worse < much worse)`, `VCF9238 (more difficult < keep these rules about the same < make it easier)`, `VCF9239 (not at all important < not too important < somewhat important < very important < extremely important)`, `VCF9244 (never < once in a while < about half the time < most of the time < always)`, `VCF0102 (17-24 < 25-34 < 35-44 < 45-54 < 55-64 < 65-74 < 75-99 and over)`, `VCF0103 (before 1895 < 1895-1910 < 1911-1926 < 1927-1942 < 1943-1958 < 1959-1974 < 1975-1990 < 1991-present)`, `VCF0130 (no religious preference < never < a few times a year < once or twice a month < almost every week < every week)`, `VCF0155 (not much at all < somewhat < a lot)`, `VCF9002 (4 years or less < 5-9 years < 10-19 years < 20-29 years < 30 or more years)`, `VCF9266 (English more < both equally (bilingual) < Spanish more)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{anes2026timeseries,
    author       = {{American National Election Studies}},
    title        = {{ANES Time Series Cumulative Data File [dataset and documentation]}},
    year         = {2026},
    month        = feb,
    note         = {February 5, 2026 version},
    howpublished = {\url{https://www.electionstudies.org}}
}
```

</details>

## Sample rows

The first 5 of 48,587 rows of the final frame (the oldest rows: the frame is sorted by `VCF0004`); 12 of 262 columns, the target first. Cells are cut at 40 characters.

| VCF0702 | VCF0004 | VCF0101 | VCF0102 | VCF0103 | VCF0104 | VCF0105a | VCF0105b | VCF0106 | VCF0107 | VCF0108 | VCF0109 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 1948 | nan | 65-74 | before 1895 | female | white non-Hispanic | white non-Hispanic | white non-Hispanic | nan | nan | nan |
| Yes | 1948 | nan | 25-34 | 1911-1926 | male | white non-Hispanic | white non-Hispanic | white non-Hispanic | nan | nan | nan |
| Yes | 1948 | nan | 45-54 | 1895-1910 | female | white non-Hispanic | white non-Hispanic | white non-Hispanic | nan | nan | nan |
| Yes | 1948 | nan | 45-54 | 1895-1910 | female | white non-Hispanic | white non-Hispanic | white non-Hispanic | nan | nan | nan |
| Yes | 1948 | nan | 45-54 | 1895-1910 | female | white non-Hispanic | white non-Hispanic | white non-Hispanic | nan | nan | nan |

## Curation notes

- We remove all samples with missing pre-election data, missing post-election data or a missing target.
- We drop 327 that are missing from the last 9 years, which will be used for the test splits.
- We drop all columns with questions that appear only in one year.
- Question availability in the test years (from the v1 exploration, counted 2026-10-22 on the cleaned data): of the 261 columns besides the year (target included), 33 vary (more than one distinct value) in all of the last nine studies, 115 in three of them and 13 in only one; most questions are asked in only some of the test years.
- These column choices look at every election year, the test years included: a pipeline choice that approximates the task (the questions of an election year are known before its vote), not a value computed from test rows; kept (Lennart, 2026-10-19).
- The question columns partially stem from post-election interviews. However, there is no simple way to tell which is post-election. We therefore drop all questions for which "no Post IW" or "no post data" is listed as a reason for missing values in the codebook (February 5, 2026 version), and VCF1005, which is built from the post-election House vote ("R Voted" / "R did not vote"). Some additional questions are dropped based on common sense.
- We encode gender as a categorical variable, because Other was introduced in 2016. However there are very few of these samples. This would actually require split-specific preprocessing.
- For all features, we assign " " as missing values. Most features have additional types of missingness with own codes. We keep them as categories. That means NA only is assigned if a question was missing in a survey.
- We transform only high-cardinality (>10) numeric features to numeric, and leave all other ordinal features as categorical, since they all include at least one value that is out-of-order (e.g., "Don't know", "Refused", "Not applicable", "Other", etc.).
- Although there are several ways to further preprocess features, we leave the preprocessing minimal to enable the development of models that can handle even complex preprocessing on their own.
- Note: Alternative target could be constructed using who the candidate voted for (VCF0704). This could be a multi-class target with [Democrat, Republican, Other Party, Did not vote, Voted but unknown who]. However, the last category is less useful to predict, and might introduce problems. We therefore stick to predicting whether someone voted or not.
- The alternative target in the kept rows (from the v1 exploration, counted 2026-10-22): of the 37,880 respondents who say they voted, VCF0704 gives 18,488 Democrat, 16,159 Republican and 687 other votes, and 2,546 have code 0 or a blank (no candidate recorded); of the 10,707 who say they did not vote, all but 4 have code 0 or a blank.
- Note: While the data was also used in the TableShift benchmark, we define an entirely different task, with a temporal split and more features.
- We drop the nine survey-weight columns (VCF0009x-VCF0011z) together with the other survey-related columns listed in `_clean`: they describe the survey design, not the respondent. A survey weight is never a feature (MET-16, 2026-11-06); the task scores each respondent's turnout, not a population estimate, so it is scored unweighted and declares no training weight (the poll a pollster later weights is the estimate, not this task).
  Weighting by `VCF0009z` (equal to `VCF0010z` and `VCF0011z` in 1996-2024) lowers the share who say they voted
  in 8 of the 9 test years, by 2 to 9 points (2002: 0.716 unweighted, 0.623 weighted; 2024: 0.831 and 0.797;
  2008 is the exception, 0.763 and 0.776), and the mean weight falls with interest in the campaign (`VCF0310`,
  1996-2024: 1.11 for the least interested, 0.93 for the most): the kept rows hold more self-reported voters
  than the population the weights describe (measured 2026-11-06).
- Note: Ideally, we would select different feature sets per data split, depending on feature availability. However, for simplicity, we just keep all features.
- Note: We considered keeping the unique respondent identifier in the data, because otherwise models that are able to reconstruct this information would unfairly benefit. However, for now we drop the identifier since it is not a desirable predictive feature for the given task, because the goal is generalization to the population, not memorizing individual behavior.
- Metric: the fallback ROC AUC, not TableShift's accuracy (Lennart, 2026-10-21; metric spec).
- Ordinal scales (2026-10-30, the curator's decisions of 2026-10-31 and 2026-11-01, CLEAN-14): 65 columns are
  ordered categories in the order of the source's codebook (`ORDINAL_LEVELS`); 65 of them decoded from the
  source's codes into its words (`CODE_LABELS`, 2026-11-01); 4 hold a state outside the scale, placed by the
  curator's rule (missing when the column has no other missing value, else the lowest level; a state that is
  simply not on the scale, such as Other, is missing); codes that mean unknown are missing (CLEAN-10); 20 counts
  and indices stored as text are numbers.
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 65 ordered codes carry their codebook's
  words (`CODE_LABELS`), in the same order; 92 unordered codes carry their words: `VCF0385b`, `VCF0391b`,
  `VCF0397b`, `VCF0379b`, `VCF0486b`, `VCF0384b`, `VCF0390b`, `VCF0492b`, `VCF0396b`, `VCF0480b`, `VCF0498b`,
  `VCF0378b`, `VCF0485b`, `VCF0491b`, `VCF0383b`, `VCF0389b`, `VCF0479b`, `VCF0497b`, `VCF0395b`, `VCF0377b`,
  `VCF0484b`, `VCF0490b`, `VCF0478b`, `VCF0382b`, `VCF0496b`, `VCF0388b`, `VCF0394b`, `VCF0376b`, `VCF0483b`,
  `VCF0104`, `VCF0105a`, `VCF0105b`, `VCF0106`, `VCF0107`, `VCF0108`, `VCF0112`, `VCF0113`, `VCF0115`,
  `VCF0151`, `VCF0116`, `VCF0118`, `VCF0126`, `VCF0127`, `VCF0127a`, `VCF0127b`, `VCF0134`, `VCF0135`,
  `VCF0137`, `VCF0146`, `VCF0147`, `VCF0148`, `VCF0148a`, `VCF0149`, `VCF0150`, `VCF0154b`, `VCF0156`,
  `VCF0157`, `VCF0302`, `VCF0358`, `VCF0359`, `VCF0360`, `VCF0361`, `VCF0370`, `VCF0371`, `VCF0372`, `VCF0373`,
  `VCF0450`, `VCF0713`, `VCF0714`, `VCF9028`, `VCF9029`, `VCF9044`, `VCF9217`, `VCF9218`, `VCF9222`, `VCF9277`,
  `VCF9279`, `VCF0109`, `VCF0132`, `VCF0152`, `VCF0154a`, `VCF0375b`, `VCF0381b`, `VCF0387b`, `VCF0393b`,
  `VCF0476b`, `VCF0477b`, `VCF0482b`, `VCF0488b`, `VCF0489b`, `VCF0494b`, `VCF0495b`; 12 scores with no words
  per level are numbers (`SCORES`): `VCF0834`, `VCF0839`, `VCF0842`, `VCF0843`, `VCF9073`, `VCF9077`, `VCF9081`,
  `VCF9085`, `VCF9086`, `VCF9089`, `VCF9093`, `VCF9094`.
- Decode follow-ups (2026-11-01, the curator's answers on the review board): the 40 master-code columns (`...a`)
  carry the appendix's words, their don't-know codes missing; church attendance in 2024 reads the filter's "No"
  (stored as 9) as never, except the short form that did not ask, and in 2020 VCF0130a recovers never from
  VCF0130; "all of life" is the respondent's age, so VCF9001 (years in the community) is a number and VCF9002
  places those rows in their age's band. Left as they are: the like-dislike mention counts, whose 0 also holds
  don't know (splitting it needs each count's filter, a few hundred rows each).
- The target (2026-11-01, CLEAN-25): `VCF0702` ships its classes as words (2 means voted (ANES codebook)).
  Binary: "Yes" is the event, the class that sorts second, so it is the metrics' positive class.
- Columns recorded on one side of a window only (Lennart, 2026-11-11): 95 questions are asked in some election years only, so a test election misses the questions its questionnaire left out while its train side holds them (VCF0401 to VCF0411 last asked in 2004, VCF0358 to VCF0373 in 2016, VCF0113 in 2020). Kept: a model fit before that election met the same questionnaire, as the column choices above.

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 time value, walking back from the newest data, newest first; train is all earlier data. The test windows by `VCF0004`, as listed: 2024 (4,954 test, 43,633 train rows); 2020 (7,442 test, 36,191 train rows); 2016 (3,648 test, 32,543 train rows); 2012 (5,488 test, 27,055 train rows); 2008 (2,102 test, 24,953 train rows); 2004 (1,066 test, 23,887 train rows); 2002 (1,344 test, 22,543 train rows); 2000 (1,554 test, 20,989 train rows); 1996 (1,534 test, 19,455 train rows).

Each test window is one study, that is one election: a pollster builds a likely-voter screen from the elections already studied and applies it at the next one, the test Pew's likely-voter study names for such a model ("Applying these models to other elections will reveal how well they can be generalized"). ANES sets no prediction task and TableShift splits its voting task by region, so no source sets the length. The studies are four years apart from 2004 on (two years between 2000, 2002 and 2004), so a window's model is up to four years old, as a pollster's would be. The test windows are the nine newest studies (CC 2026-11-11), newest first: 2024, 2020, 2016, 2012, 2008, 2004, 2002 (the data's only midterm study with both interviews), 2000 and 1996; nine is also the count a random split of this many respondents gets (3 x 3 folds). Four windows train on less than half the respondents: 2004 (49.2%), 2002 (46.4%), 2000 (43.2%) and 1996 (40.0%), as the studies from 2012 on hold 3,648 to 7,442 respondents against 1,066 to 2,102 before; the five newest train on half or more, so no more windows are under half than above it, and the four add the only midterm and three more presidential elections (5,498 test respondents). No gap is needed: a study's labels come from its post-election interview, held after the election and years before the next study's pre-election interview. How the data arrive (Andrej, 2026-11-11): a study's respondents answer in the weeks before one election day and report their vote in the post-election interview within about two months, while the next study comes two to four years later, so every training label is in before a window starts. The cross-year id (dropped from the features) links 2,917 respondents across studies, all in the panels of 1956-1960, 1972-1976, 1992-1996 and 2000-2002; of the nine test windows, two hold re-interviewed respondents whose earlier row is on the training side, 1996 (545 of 1,534, all from 1992) and 2002 (991 of 1,344, all from 2000), and the other seven hold none. Turnout travels with the respondent: of the 1996 repeats, 87.8% of those who said they voted in 1992 say so again, against 35.3% of those who did not (2002: 84.7% against 19.9%).

9 repeat(s) x 1 fold(s) with seed 4267; train 19,455 to 43,633 rows, test 1,066 to 7,442 rows. Prediction horizon: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 43633 | 4954 | 1948 | 2020 | 2024 | 2024 |
| 1 | 0 | 36191 | 7442 | 1948 | 2016 | 2020 | 2020 |
| 2 | 0 | 32543 | 3648 | 1948 | 2012 | 2016 | 2016 |
| 3 | 0 | 27055 | 5488 | 1948 | 2008 | 2012 | 2012 |
| 4 | 0 | 24953 | 2102 | 1948 | 2004 | 2008 | 2008 |
| 5 | 0 | 23887 | 1066 | 1948 | 2002 | 2004 | 2004 |
| 6 | 0 | 22543 | 1344 | 1948 | 2000 | 2002 | 2002 |
| 7 | 0 | 20989 | 1554 | 1948 | 1996 | 2000 | 2000 |
| 8 | 0 | 19455 | 1534 | 1948 | 1992 | 1996 | 1996 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows anes_voting_2026`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 2024.0 - 2024.0 (years) | 4954 | 0.898 | Yes 83.1% (about 4,119) | Yes 77.7% (about 33,912) | 12.762 | VCF0113 (12.76), VCF0127b (12.37), VCF1015 (10.97) | 0.0002 |
| 1 | 2020.0 - 2020.0 (years) | 7442 | 0.745 | Yes 86.0% (about 6,403) | Yes 75.8% (about 27,436) | 8.59 | VCF0311 (8.59), VCF0149 (7.94), VCF0148a (7.58) | 0.0103 |
| 2 | 2016.0 - 2016.0 (years) | 3648 | 0.67 | Yes 78.5% (about 2,862) | Yes 75.3% (about 24,495) | 10.436 | VCF0311 (10.44), VCF9220 (6.00), VCF0151 (5.98) | 0.0077 |
| 3 | 2012.0 - 2012.0 (years) | 5488 | 0.557 | Yes 79.8% (about 4,382) | Yes 74.2% (about 20,086) | 8.874 | VCF9244 (8.87), VCF0151 (7.93), VCF0115 (7.91) | 0.0406 |
| 4 | 2008.0 - 2008.0 (years) | 2102 | 0.514 | Yes 76.3% (about 1,603) | Yes 74.1% (about 18,501) | 18.419 | VCF9282 (18.42), VCF9279 (12.93), VCF9280 (12.84) | 1 |
| 5 | 2004.0 - 2004.0 (years) | 1066 | 0.492 | Yes 78.5% (about 837) | Yes 73.9% (about 17,652) | 9.117 | VCF0111 (9.12), VCF9239 (8.91), VCF0134 (8.72) | 0.2467 |
| 6 | 2002.0 - 2002.0 (years) | 1344 | 0.464 | Yes 71.6% (about 962) | Yes 74.0% (about 16,685) | 16.978 | VCF0713 (16.98), VCF0311 (11.38), VCF0151 (10.93) | 0 |
| 7 | 2000.0 - 2000.0 (years) | 1554 | 0.432 | Yes 76.1% (about 1,182) | Yes 74.1% (about 15,561) | 15.13 | VCF9239 (15.13), VCF9238 (14.05), VCF9224 (13.43) | 0.9974 |
| 8 | 1996.0 - 1996.0 (years) | 1534 | 0.4 | Yes 76.6% (about 1,175) | Yes 73.8% (about 14,355) | 12.161 | VCF9218 (12.16), VCF0134 (11.30), VCF0135 (9.41) | 0.9668 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 156 exact duplicate row(s) (0.3% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 30 row(s) (0.1%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_feature_rare_rate_shift`: 3 feature(s) mostly one value whose other values become much rarer or more common in a test window: `VCF9279` (r0f0 5.31% of the train rows other than heterosexual or straight, 8.39% of the test rows); `VCF0107` (r3f0 8.97% of the train rows other than no, not Hispanic, 16.70% of the test rows); `VCF0108` (r3f0 8.97% of the train rows other than no, not Hispanic, 16.70% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_train_under_half`: Signed off (Lennart, 2026-11-11): the four oldest elections train on 49.2%, 46.4%, 43.2% and 40.0% of the respondents, beside five on 51.4% to 89.8%; kept as the curator's exception to SPLIT-14's half-data floor (Andrej, 2026-11-19).
- `splits_feature_missing_in_test`: Decided (Lennart, 2026-11-11): 95 questions asked in some election years only, missing in the test elections whose questionnaire left them out; a model fit before the election met the same questionnaire (curation_comments).

## Data checks

### Feature summary

<details>
<summary>Show the table (262 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| VCF0385a | category | 48345 | 99.5 | 115 | tax policy --Anti lower taxes; for higher taxes, public morality --Permissive/n… |
| VCF0385b | category | 48345 | 99.5 | 9 | domestic policies, government activity/philosophy, foreign policies, group conn… |
| VCF0391a | category | 48323 | 99.46 | 100 | good/Efficient/Businesslike administration; balanced budget; lower/wouldn't inc… |
| VCF0391b | category | 48323 | 99.46 | 9 | domestic policies, foreign policies, government activity/philosophy, government… |
| VCF0397a | category | 48235 | 99.28 | 144 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0397b | category | 48235 | 99.28 | 10 | domestic policies, group connections, foreign policies, government activity/phi… |
| VCF0379a | category | 48201 | 99.21 | 122 | aid to education --Pro, general assessment of ideas/policies/stands (unspecifie… |
| VCF0379b | category | 48201 | 99.21 | 9 | domestic policies, group connections, government activity/philosophy, foreign p… |
| VCF0486a | category | 48023 | 98.84 | 161 | general assessment of ideas/policies/stands (unspecified), dishonest/Insincere;… |
| VCF0486b | category | 48023 | 98.84 | 11 | domestic policies, candidate personal qualities, government activity/philosophy… |
| VCF0384a | category | 47984 | 98.76 | 181 | bad/Inefficient/Unbusinesslike administration; wasteful; "bureaucratic"; defici… |
| VCF0384b | category | 47984 | 98.76 | 11 | domestic policies, government activity/philosophy, government management, forei… |
| VCF0390a | category | 47966 | 98.72 | 161 | strong military position/Preparedness/Weapons systems/Pentagon spending/Overkil… |
| VCF0390b | category | 47966 | 98.72 | 9 | domestic policies, government activity/philosophy, foreign policies, government… |
| VCF0492a | category | 47876 | 98.54 | 161 | general reference to him as "a good/bad man or a good/bad guy"; respondent has … |
| VCF0492b | category | 47876 | 98.54 | 11 | domestic policies, candidate personal qualities, candidate experience, ability,… |
| VCF0396a | category | 47840 | 98.46 | 193 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0396b | category | 47840 | 98.46 | 12 | domestic policies, group connections, government activity/philosophy, foreign p… |
| VCF0480a | category | 47771 | 98.32 | 188 | general assessment of ideas/policies/stands (unspecified), general assessment o… |
| VCF0480b | category | 47771 | 98.32 | 11 | domestic policies, candidate personal qualities, government activity/philosophy… |
| VCF0498a | category | 47717 | 98.21 | 212 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0498b | category | 47717 | 98.21 | 11 | domestic policies, foreign policies, candidate personal qualities, group connec… |
| VCF0378a | category | 47696 | 98.17 | 167 | poor people/needy people/handicapped/disabled; the unemployed -- Pro, aid to ed… |
| VCF0378b | category | 47697 | 98.17 | 9 | domestic policies, group connections, government activity/philosophy, foreign p… |
| VCF0485a | category | 47380 | 97.52 | 224 | dishonest/Insincere; breaks promises; no integrity; doesn't mean what he says; … |
| VCF0485b | category | 47381 | 97.52 | 12 | domestic policies, candidate personal qualities, candidate experience, ability,… |
| VCF0491a | category | 47195 | 97.14 | 220 | general reference to him as "a good/bad man or a good/bad guy"; respondent has … |
| VCF0491b | category | 47195 | 97.14 | 11 | domestic policies, candidate personal qualities, candidate experience, ability,… |
| VCF0383a | category | 47139 | 97.02 | 252 | for government activity; believe government should take care of things; for big… |
| VCF0383b | category | 47138 | 97.02 | 12 | domestic policies, government activity/philosophy, government management, party… |
| VCF0389a | category | 47056 | 96.85 | 237 | strong military position/Preparedness/Weapons systems/Pentagon spending/Overkil… |
| VCF0389b | category | 47057 | 96.85 | 12 | domestic policies, government activity/philosophy, foreign policies, government… |
| VCF0479a | category | 47012 | 96.76 | 233 | general assessment of ideas/policies/stands (unspecified), honest/Sincere; keep… |
| VCF0479b | category | 47012 | 96.76 | 12 | domestic policies, candidate personal qualities, group connections, government … |
| VCF0497a | category | 46959 | 96.65 | 247 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0497b | category | 46959 | 96.65 | 12 | domestic policies, group connections, foreign policies, candidate personal qual… |
| VCF0395a | category | 46788 | 96.3 | 252 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0395b | category | 46788 | 96.3 | 11 | domestic policies, group connections, government activity/philosophy, foreign p… |
| VCF0377a | category | 46569 | 95.85 | 218 | poor people/needy people/handicapped/disabled; the unemployed -- Pro, common ma… |
| VCF0377b | category | 46570 | 95.85 | 10 | domestic policies, group connections, government activity/philosophy, party cha… |
| VCF9266 | category | 46168 | 95.02 | 3 | English more, Spanish more, both equally (bilingual) |
| VCF0484a | category | 45865 | 94.4 | 308 | dishonest/Insincere; breaks promises; no integrity; doesn't mean what he says; … |
| VCF0484b | category | 45865 | 94.4 | 12 | domestic policies, candidate personal qualities, candidate experience, ability,… |
| VCF0490a | category | 45578 | 93.81 | 296 | honest/Sincere; keeps promises; man of integrity; means what he says; fair; not… |
| VCF0490b | category | 45578 | 93.81 | 11 | domestic policies, candidate personal qualities, foreign policies, candidate ex… |
| VCF0478a | category | 45545 | 93.74 | 286 | wages/Salaries/Income/Employment--higher/better under him/them, honest/Sincere;… |
| VCF0478b | category | 45546 | 93.74 | 11 | domestic policies, candidate personal qualities, group connections, government … |
| VCF0382a | category | 45481 | 93.61 | 309 | for government activity; believe government should take care of things; for big… |
| VCF0382b | category | 45479 | 93.6 | 12 | domestic policies, government activity/philosophy, government management, party… |
| VCF0496a | category | 45435 | 93.51 | 334 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0496b | category | 45436 | 93.51 | 11 | domestic policies, foreign policies, candidate personal qualities, group connec… |
| VCF0388a | category | 45393 | 93.43 | 284 | good/Efficient/Businesslike administration; balanced budget; lower/wouldn't inc… |
| VCF0388b | category | 45396 | 93.43 | 12 | domestic policies, government activity/philosophy, foreign policies, government… |
| VCF0394a | category | 44843 | 92.29 | 311 | big Business/Corporate rich/The rich individuals/People with power/Wall Street/… |
| VCF0394b | category | 44843 | 92.29 | 12 | domestic policies, group connections, government activity/philosophy, party cha… |
| VCF0376b | category | 44565 | 91.72 | 12 | domestic policies, group connections, government activity/philosophy, party cha… |
| VCF0376a | category | 44558 | 91.71 | 264 | common man/People/Little people/Working people--Pro, poor people/needy people/h… |
| VCF0483a | category | 43517 | 89.57 | 359 | dishonest/Insincere; breaks promises; no integrity; doesn't mean what he says; … |
| VCF0483b | category | 43518 | 89.57 | 12 | domestic policies, candidate personal qualities, candidate experience, ability,… |
| VCF0477a | category | 43428 | 89.38 | 323 | honest/Sincere; keeps promises; man of integrity; means what he says; fair; not… |

(202 more rows not shown)

</details>

### Target distribution

| VCF0702 | count | pct |
|---|---|---|
| Yes | 37880 | 77.96 |
| No | 10707 | 22.04 |

### Numeric features

<details>
<summary>Show the table (47 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| VCF0004 | 48587 | 1997.46 | 22.8987 | 1948 | 2024 |
| VCF0101 | 47200 | 48.3613 | 17.2821 | 17 | 99 |
| VCF0138a | 7840 | 0.245153 | 0.583265 | 0 | 4 |
| VCF0138b | 7839 | 0.1652 | 0.446566 | 0 | 3 |
| VCF0138c | 7839 | 0.165837 | 0.448753 | 0 | 4 |
| VCF0138d | 7839 | 0.163924 | 0.457753 | 0 | 4 |
| VCF0218 | 34462 | 52.791 | 29.1794 | 0 | 97 |
| VCF0222 | 6057 | 53.7936 | 19.2713 | 0 | 97 |
| VCF0224 | 34423 | 46.892 | 28.71 | 0 | 97 |
| VCF0290 | 29413 | 50.8438 | 14.8223 | 0 | 97 |
| VCF0291 | 29413 | 53.305 | 24.0399 | 2 | 99 |
| VCF0316 | 21138 | 0.233702 | 1.75833 | -5 | 5 |
| VCF0317 | 21138 | 1.94361 | 1.8577 | 0 | 10 |
| VCF0320 | 21138 | -0.0947109 | 1.68578 | -5 | 5 |
| VCF0321 | 21138 | 1.77283 | 1.80786 | 0 | 10 |
| VCF0322 | 21138 | 0.328413 | 2.95885 | -10 | 10 |
| VCF0323 | 21138 | 3.71643 | 3.30811 | 0 | 20 |
| VCF0324 | 21138 | 0.170782 | 1.57963 | -9 | 8 |
| VCF0403 | 21880 | 0.141545 | 2.21813 | -5 | 5 |
| VCF0404 | 21880 | 2.39145 | 1.85704 | 0 | 10 |
| VCF0407 | 21880 | 0.121481 | 2.32208 | -5 | 5 |
| VCF0408 | 21880 | 2.57057 | 1.90348 | 0 | 10 |
| VCF0409 | 21880 | 0.020064 | 3.97215 | -10 | 10 |
| VCF0410 | 21880 | 4.96202 | 3.28481 | 0 | 20 |
| VCF0411 | 21880 | -0.179113 | 1.83133 | -9 | 8 |
| VCF0412 | 34748 | 51.9597 | 15.3584 | 0 | 97 |
| VCF0413 | 34791 | 52.4384 | 27.7476 | 2 | 99 |
| VCF0414 | 29972 | 50.1903 | 14.6733 | 0 | 97 |
| VCF0415 | 30614 | 53.1194 | 25.4236 | 2 | 99 |
| VCF0429 | 27646 | 52.1264 | 29.2821 | 0 | 97 |
| VCF0834 | 15159 | 2.64595 | 1.92166 | 1 | 7 |
| VCF0839 | 27546 | 4.24152 | 1.7157 | 1 | 7 |
| VCF0842 | 12562 | 3.15181 | 1.93303 | 1 | 7 |
| VCF0843 | 24134 | 4.28748 | 1.66026 | 1 | 7 |
| VCF1015 | 42976 | 32.7714 | 19.2229 | 0 | 77 |
| VCF9001 | 26511 | 21.8673 | 18.9413 | 0 | 90 |
| VCF9033 | 12394 | 3.5635 | 2.94127 | 0 | 7 |
| VCF9035 | 12368 | 3.97768 | 2.74833 | 0 | 7 |
| VCF9073 | 13724 | 4.40644 | 1.72927 | 1 | 7 |
| VCF9077 | 8523 | 2.94016 | 1.88235 | 1 | 7 |
| VCF9081 | 13105 | 3.6013 | 1.4925 | 1 | 7 |
| VCF9085 | 26088 | 2.65747 | 1.65537 | 1 | 7 |
| VCF9086 | 29588 | 5.27072 | 1.51503 | 1 | 7 |
| VCF9089 | 13425 | 5.2692 | 1.45828 | 1 | 7 |
| VCF9093 | 26014 | 5.51499 | 1.61678 | 1 | 7 |
| VCF9094 | 29668 | 2.93488 | 1.6803 | 1 | 7 |
| VCF9123 | 16062 | 5.66449 | 5.13168 | 1 | 48 |

</details>

### Categorical features

<details>
<summary>Show the table (982 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| VCF0102 | 1 | 35-44 | 9100 | 18.73 |
| VCF0102 | 2 | 25-34 | 8792 | 18.1 |
| VCF0102 | 3 | 45-54 | 8083 | 16.64 |
| VCF0102 | 4 | 55-64 | 7890 | 16.24 |
| VCF0102 | 5 | 65-74 | 6439 | 13.25 |
| VCF0103 | 1 | 1943-1958 | 12492 | 25.71 |
| VCF0103 | 2 | 1959-1974 | 9318 | 19.18 |
| VCF0103 | 3 | 1927-1942 | 7113 | 14.64 |
| VCF0103 | 4 | 1975-1990 | 6471 | 13.32 |
| VCF0103 | 5 | 1911-1926 | 5807 | 11.95 |
| VCF0104 | 1 | female | 26521 | 54.58 |
| VCF0104 | 2 | male | 21943 | 45.16 |
| VCF0104 | 3 | &lt;NA> | 114 | 0.23 |
| VCF0104 | 4 | other | 9 | 0.02 |
| VCF0105a | 1 | white non-Hispanic | 36812 | 75.77 |
| VCF0105a | 2 | black non-Hispanic | 5453 | 11.22 |
| VCF0105a | 3 | Hispanic | 3904 | 8.04 |
| VCF0105a | 4 | other or multiple races, non-Hispanic | 901 | 1.85 |
| VCF0105a | 5 | Asian or Pacific Islander, non-Hispanic | 806 | 1.66 |
| VCF0105b | 1 | white non-Hispanic | 36812 | 75.77 |
| VCF0105b | 2 | black non-Hispanic | 5453 | 11.22 |
| VCF0105b | 3 | Hispanic | 3904 | 8.04 |
| VCF0105b | 4 | other or multiple races, non-Hispanic | 2105 | 4.33 |
| VCF0105b | 5 | &lt;NA> | 313 | 0.64 |
| VCF0106 | 1 | white non-Hispanic | 36812 | 75.77 |
| VCF0106 | 2 | other | 6009 | 12.37 |
| VCF0106 | 3 | black non-Hispanic | 5453 | 11.22 |
| VCF0106 | 4 | &lt;NA> | 313 | 0.64 |
| VCF0107 | 1 | no, not Hispanic | 32609 | 67.11 |
| VCF0107 | 2 | &lt;NA> | 12200 | 25.11 |
| VCF0107 | 3 | yes, Mexican, Mexican-American or Chicano | 1999 | 4.11 |
| VCF0107 | 4 | yes, other Hispanic | 1287 | 2.65 |
| VCF0107 | 5 | yes, Puerto Rican | 378 | 0.78 |
| VCF0108 | 1 | no, not Hispanic | 32564 | 67.02 |
| VCF0108 | 2 | &lt;NA> | 12225 | 25.16 |
| VCF0108 | 3 | yes, Hispanic | 3798 | 7.82 |
| VCF0109 | 1 | &lt;NA> | 31301 | 64.42 |
| VCF0109 | 2 | 'American', 'just American', none, neither, or not ascertained | 4053 | 8.34 |
| VCF0109 | 3 | German; also Pennsylvania Dutch | 2098 | 4.32 |
| VCF0109 | 4 | Black; Negro; American Black; African American | 1574 | 3.24 |
| VCF0109 | 5 | Irish (not specified as from Northern Ireland, Ulster--22) | 1399 | 2.88 |
| VCF0110 | 1 | high school (12 grades or fewer, incl. non-college training) | 16797 | 34.57 |
| VCF0110 | 2 | college or advanced degree | 13748 | 28.3 |
| VCF0110 | 3 | some college (13 grades or more, no degree) | 12799 | 26.34 |
| VCF0110 | 4 | grade school or less (0-8 grades) | 4838 | 9.96 |
| VCF0110 | 5 | &lt;NA> | 405 | 0.83 |
| VCF0111 | 1 | &lt;NA> | 27312 | 56.21 |
| VCF0111 | 2 | rural, small towns, outlying and adjacent areas | 8272 | 17.03 |
| VCF0111 | 3 | suburban areas | 7553 | 15.55 |
| VCF0111 | 4 | central cities | 5450 | 11.22 |
| VCF0112 | 1 | South | 17175 | 35.35 |
| VCF0112 | 2 | North Central | 12499 | 25.72 |
| VCF0112 | 3 | West | 9574 | 19.7 |
| VCF0112 | 4 | Northeast | 8763 | 18.04 |
| VCF0112 | 5 | &lt;NA> | 576 | 1.19 |
| VCF0113 | 1 | Nonsouth | 30042 | 61.83 |
| VCF0113 | 2 | South | 13015 | 26.79 |
| VCF0113 | 3 | &lt;NA> | 5530 | 11.38 |
| VCF0114 | 1 | 34-67 percentile | 14794 | 30.45 |
| VCF0114 | 2 | 68-95 percentile | 12178 | 25.06 |

(922 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-d2fa-7a83-868a-544a3616e688 |
| checksum | v2:b5754d75e115aa96408cb1a617246c87179956df2f8ae9d2a3a21d2dd29fd01e |
| built_at | 2026-12-14T02:59:48+00:00 |
| path | anes_voting_2026/01a2727d-d2fa-7a83-868a-544a3616e688 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
