---
report_format: data-foundry-report-v2
unique_name: smartshark_release_defect_prediction
container_format: 2
checksum: v2:022c7704a632259e24356085575bf88d6dcaa71f2389cca4fe0664f358f18727
build: null
build_stale: false
data:
  n_rows: 112388
  n_features: 3231
  dtypes:
    category: 3
    float64: 2949
    int32: 1
    int64: 282
  n_test_dataset_rows: null
task:
  target: defect_within_1y
  problem_type: binary_classification
  metric: mean_group_popt
  metric_origin: stand_in
  scoring_columns:
  - release
  - SM_file_lloc_effort
  split_regime: grouped_non_iid
  stratify_on: defect_within_1y
  time_on: null
  group_on: project
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 38
    test_groups_per_fold:
      min: 9
      max: 16
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped splits on the project, as the source''s cross-project experiment
    (one release tested, all releases of the other projects in training): each fold
    trains on every release of its training projects and tests one release of each
    held-out project, chosen per repeat from a fixed shuffle of the project''s releases
    (10 repeats, 30 splits; a project with fewer releases cycles through them); the
    held-out projects'' other releases sit the fold out. Testing all releases of a
    held-out project together would put each file''s next release beside it in the
    test side, whose change counts fall in the label window. The paper''s filter (releases
    with at least 100 files and five defective files) is applied to scoring only (curator''s
    choice, 2026-12-12): every release stays in the training sides, and the metric
    leaves the test releases below it out of the mean, as the source scores only those
    releases. It is the source''s rule read on our label, so 192 of the 279 releases
    pass against 213 on the source''s any-later-fix label, and 21 releases the source
    scored go unscored; the source''s further condition, five defective files under
    both labelings, cannot be applied at all, since we ship one label. A mean 26.8%
    of a split''s test rows lie in test releases the filter scores nothing on.

    Fewer splits than the repeats rule gives (curator''s exception, 2026-12-04, confirmed
    2026-12-14): the rule asks for 20 repeats (60 splits) at this number of scored
    units, at any size of the frame. Each repeat draws a new partition of the 38 projects
    and tests one release of each held-out project, so a repeat varies the projects
    held out as well as the releases tested; under the source''s release filter a
    split scores 5 to 11 releases, 141 of the 192 eligible releases over the 30 splits
    (183 of 192 at 60), each scored 1.55 times on average, while six projects hold
    no release that passes the filter and are tested but never scored. The fact that
    sets this case apart is the frame''s cost (112,388 rows by 3,231 features) together
    with a measured stability: in 2,000 draws of 10 of the 20 repeats, no pair of
    rankers more than 0.019 Popt apart (measured with the files read by the probability,
    the key before 2026-12-16) changed its 60-split order (the largest gap that flipped
    is 0.0128, a random order against file size, in 0.4% of draws; 2 of 15 pairs flip
    at all), and the 30 shipped splits give the 60-split order for every pair measured.
    Ten repeats test 222 of the 279 releases and every release of each project with
    up to 10 releases (the median project has 5.5); 20 add 48 releases, nearly all
    from the few projects with more than 10, and re-test the small projects'' releases
    up to 20 times; testing all 279 takes 25 repeats, the largest project''s release
    count.'
  n_train:
    min: 51880
    max: 96885
  n_test:
    min: 2332
    max: 8626
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 'Each fold tests one release of each held-out project,
      as the source tests one release at a time, and leaves the project''s other releases
      out of that fold: testing them together would put a file''s next release in
      the test side (curator''s choice, 2026-12-03). The 10 repeats test up to 10
      releases of each project, a project with fewer cycling through its releases;
      57 of the 279 releases (22.6% of the rows) are never tested, all in projects
      with more than 10 releases. Of the releases that are tested, the 30 splits score
      141 of the 192 that pass the source''s release filter, each 1.55 times on average,
      and six projects hold no release that passes it, so they are tested but never
      scored.'
    groups_test_groups_few: 'A test fold holds 9 to 16 of the 38 projects, as the
      source''s cross-project design holds out whole projects; the score is computed
      within each test release over many files, so few test projects are fine here
      (the curator, 2026-12-03, accepted 2026-12-12), and the signal across projects
      is real: the group probe gives LightGBM 0.801 ± 0.031 ROC AUC on unseen projects
      against 0.928 on random folds.'
    splits_dimensions_off_protocol: '30 splits (10 repeats) against the repeats rule''s
      60 for this number of scored units (curator''s exception, 2026-12-04, confirmed
      2026-12-14). Each repeat draws a new partition of the 38 projects and tests
      one release of each held-out project; ten test 222 releases and every release
      of each project with up to 10, while 20 add 48 releases of the few larger projects
      and re-test the small ones'' up to 20 times. The fact that sets this case apart
      is the frame''s cost (112,388 rows by 3,231 features) with a measured stability:
      in 2,000 draws of 10 of the 20 repeats, no pair of rankers more than 0.019 Popt
      apart (read by the probability, the key before 2026-12-16) changed its 60-split
      order (the largest gap that flipped is 0.0128, a random order against file size,
      in 0.4% of draws; 2 of 15 pairs flip at all), and the 30 shipped splits give
      the 60-split order for every pair measured.'
decisions:
- A one-year label window, and the releases followed up for it
---

# smartshark_release_defect_prediction

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `defect_within_1y`, scored with `mean_group_popt` on grouped splits by `project`. 112,388 rows and 3,231 features. Source: Other (2021).

Not built yet. The current definition gives checksum `v2:022c7704a632259e24356085575bf88d6dcaa71f2389cca4fe0664f358f18727`.

## In brief

**Question.** Which source files of a new release of a Java project will need a bug fix within a year, for a project whose own defect history the model has not seen?

**Use case.** At a release, the quality-assurance team of an open-source Java project decides which files to review or test first, from the code, its static-analysis warnings and its recent changes (the source scores this by the cost of quality assurance against the cost of defects).

**One row.** One production Java file in one release of one of 38 Apache projects (279 releases from 2002 to 2016; test files excluded by the source), measured at the release commit.

**Predicted.** Whether a bug that was already in the file at the release, validated by hand as a bug and linked to the file, was fixed in the file within a year after the release (3.6% of files); for 16.8% of them the bug was already reported in Jira at the release.

**Known at prediction time.** About 3,230 measures of the file at the release: code size, complexity and coupling of its classes and methods with their spread, syntax-tree counts, static-analysis warnings, and the changes, authors and refactorings of the six months before; the release year.

**What the test data stands for.** Whole projects are held out and each fold tests one release of each held-out project, the project's other releases left out of that fold, so the test data stands for a project whose defect history the model has never seen, as in the source's own experiment (one release tested at a time).

**Our changes to the source.** We count only bugs fixed within a year of the release, keep the releases whose year closed by 2018 and not before the project's first release with a linked issue, drop the linked-issue counts (their issue types and priorities are as Jira held them years later) and constant and duplicated measures, and score each larger release on its own by the defective files found per line of code read.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what the project has at the release and the label a validated bug present at it, but the one-year window is ours and the test projects are always unseen ones.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/smartshark_release_defect_prediction.md`](../../../../curation/records/smartshark_release_defect_prediction.md)
- The original source: <https://doi.org/10.5281/zenodo.5675024>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/smartshark_release_defect_prediction/`. To get them:

```text
The release-level archive of the authors' replication kit on Zenodo (doi 10.5281/zenodo.5675024, 616 MB, md5 e81b745db794beecfcabd4e8cff14036); the archive DO_NOT_USE_release-level-data.tar.gz (6M-SZZ labels) is not used, as the authors ask.
mkdir -p local-data-warehouse/smartshark_release_defect_prediction && cd local-data-warehouse/smartshark_release_defect_prediction
wget -O release-level-data.tar.gz https://zenodo.org/api/records/5675024/files/release-level-data.tar.gz/content
wget -O README https://zenodo.org/api/records/5675024/files/README/content
wget -O LICENSE https://zenodo.org/api/records/5675024/files/LICENSE/content
wget -O Replication-Notebook.ipynb https://zenodo.org/api/records/5675024/files/Replication-Notebook.ipynb/content
tar xzf release-level-data.tar.gz   # release-level-data/<project>-<version>{_aggregated.csv,.json,_bug_fixes.json}
```

On first use, `_prepare_raw_files` writes `release_level_files.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/smartshark_release_defect_prediction   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/smartshark_release_defect_prediction   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.5675024 |
| year | 2021 |
| domain | technology & internet |
| license | Apache-2.0 |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | herbold2022problems |
| rows x columns | 112,388 x 3,235 |
| task.target | defect_within_1y |
| task.problem_type | binary_classification |
| task.metric | mean_group_popt |
| task.split_regime | grouped_non_iid |
| task.stratify_on | defect_within_1y |
| task.group_on | project |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `mean_group_popt` (custom; takes proba; higher is better) |
| origin | stand_in: a stand-in for the source's metric, which cannot be computed |
| original | the lower and upper bounds of the cost ratio between quality assurance and defects at which a model saves cost, with the effort in logical lines of code (Herbold et al. 2022, Sec. 5.2, eq. 3), on the test releases with at least 100 files and five defective files (Sec. 5.9) |
| reference | https://doi.org/10.1007/s10664-021-10092-4 |
| definition | mean over groups of Popt = (A_model - A_worst) / (A_optimal - A_worst), A the area under the share of the group's positives found against the share of its effort spent, rows read by the submitted score or by that score per unit of effort (rank_by; ties by the mean over their orderings), by positives per effort (optimal) or by its reverse (worst); groups with one class, no effort, or fewer than min_group_rows rows or min_group_positives positives are left out |
| reason | The source scores its models by a cost model with the logical lines a team must read as the effort, chosen instead of recall, precision, F-measure and MCC (Sec. 5.2); it leaves the cost ratio open as a range, so no threshold or single cost can be fixed, and its bounds need the file-by-issue matrix. Popt keeps the source's effort unit and needs no threshold: per test release, the files read by the model's score per logical line (`rank_by="score_per_effort"`), the area under the share of defective files found against the share of the release's logical lines read, normalised between the best and the worst order (Mende and Koschke 2010; Kamei et al. 2013); averaged over the test releases. Only releases with at least 100 files and five defective files are scored, the source's filter (Sec. 5.9), with two departures from its replication notebook: it excludes at six defective files (`sum(labels)<6`) where its text says five, and it drops a filtered release from the training data as well, while here such a release is not scored but all its rows stay in training. The quality-assurance team ranks the files of one release, so the score is taken within each release (MET-18). Recall, precision and F1 are computed only in the source's replication package; the paper reports none of them. Until 2026-12-12 the declared metric was the mean ROC AUC within release, under which file size alone (largest first) ranks ahead of untuned LightGBM and ties tuned LightGBM; under Popt untuned LightGBM beats file size on every one of the 30 splits (curator's choice, 2026-12-12; measured figures in the size note). The reading order is the submitted score divided by the file's logical lines, not the score itself (curator's choice, 2026-12-16): the decision the use case makes is which files to read first under a budget in lines, which is the order the curve is normalised against, and a submission reads as it stands here, since participants submit class probabilities. Read by the probability instead, the same models score 0.040 +/- 0.006 Popt lower (27 of 30 splits), nearly all of their margin over a random order, so the score would move with how much size normalisation a model happens to bake in; the per-line key also orders six untuned families with their discrimination (Spearman 0.94 against pooled ROC AUC and 0.66 within release, against 0.60 and 0.086), and a size-only ranking collapses to exactly 0.500 under it, so dividing cannot be gamed further |
| params | {'min_group_rows': 100, 'min_group_positives': 5, 'rank_by': 'score_per_effort'} |
| inputs | group: `release`, effort: `SM_file_lloc_effort` |

**Scoring columns**

Kept in the frame for the metric; do not use them as features. Drop them from the inputs (`feature_columns(container)`), then pass the test rows' values to the scorer (`data_foundry.metrics.scorer(container)(y_test, y_pred, test_idx)`).

| column | role | how the metric uses it | model input |
|---|---|---|---|
| `release` | group | mean_group_popt: the release, `<project>-<version>` as the kit names it (279 releases): the metric computes Popt within each test release and averages them; never a feature (the project is the split's group) | never a feature |
| `SM_file_lloc_effort` | effort | mean_group_popt: a copy of `SM_file_lloc`, the file's logical lines of code: the effort of reading the file, which Popt counts on its x-axis and divides the submitted score by to read the files (`rank_by="score_per_effort"`); `SM_file_lloc` stays a feature | never a feature |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime</summary>

- categorical (1): `defect_within_1y`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{herbold2022problems,
  title = {Problems with {SZZ} and features: An empirical study of the state of practice of defect prediction data collection},
  author = {Herbold, Steffen and Trautsch, Alexander and Trautsch, Fabian and Ledel, Benjamin},
  journal = {Empirical Software Engineering},
  volume = {27},
  number = {2},
  pages = {42},
  year = {2022},
  doi = {10.1007/s10664-021-10092-4}
}
```

</details>

## Sample rows

The first 5 of 112,388 rows of the final frame (random rows: the frame is shuffled); 12 of 3,235 columns, the target first. Cells are cut at 40 characters.

| defect_within_1y | release | release_year | AST_annotation | AST_annotationdeclaration | AST_annotationmethod | AST_arraycreator | AST_arrayinitializer | AST_arrayselector | AST_assertstatement | AST_assignment | AST_basictype |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | commons-math-3.6 | 2016 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |
| No | gora-0.4 | 2014 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| No | parquet-mr-1.6.0 | 2015 | 45 | 0 | 0 | 4 | 1 | 6 | 0 | 47 | 31 |
| No | tika-1.14 | 2016 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 3 |
| No | manifoldcf-2.0 | 2014 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Curation notes

We start with the 398 files `<project>-<version>_aggregated.csv` of release-level-data.tar.gz (the authors' replication kit, IND-JLMIV+R labels), each release dated from its `<project>-<version>.json`: 154,271 file-release rows of 38 projects, 2001-07-14 to 2018-08-17, 4,189 numeric features (the paper says 4,198; the ISSUE block has 63 columns, not 72).

- Prediction point: the release commit. Static measures are taken on it, change and refactoring counts on the six months before it (Sec. 5.1; the kit's `mynbou` walks back from the release commit), so every feature exists at the release. The kit's issue counts are dropped (below): their issue types and priorities are read years after the release.
- Target: the source calls a file defective when a bug whose inducing changes all precede the release is fixed after it, however much later (Sec. 4.1). Fixes come late (median 232 days; for releases of 2006-2011, 55% of defective files fixed within a year, 74% within two), so the releases before the 2018-2019 collection lost bugs not yet fixed: 3.5% defective in 2017 and 2.0% in 2018 against 4-9% from 2003 on (LEAK-24). We count a bug when its fix in the file (the file's own fixing commit from `<release>_bug_fixes.json`; the date in the issue column's name, the issue's last fixing commit, where the JSON has none) falls within 365 days of the release, so every release has the same follow-up. The file's own commit labels 31 more rows defective than the issue's date would (4,074 against 4,043 on the 280 releases of the cohort before 2026-12-02). The label is a bug present at the release and fixed within the year, not one found after it: 16.8% of the defective rows' bugs were already reported in Jira at the release.
- Cohort: dropped are 56 releases whose year closes after 2018-01-01 (35,390 rows; every project was active after that date, Table 3) and 63 whose year closed before their project's first release with a linked issue, any `ISSUE_*` count above 0 over its files (6,493 rows, 29 defective; 50 Apache Commons releases of 2001-2014, 8 of JSPWiki of 2001-2006, 5 of Parquet of 2013-2014): before issues were linked to commits, no fix of theirs could be linked (LEAK-25). The marker reads the issue counts, not the label (curator's choice, 2026-12-02; the counts are dropped as features after the cut); the first linked fix, the earlier marker, read the label. The two agree on all but 17 releases: 8 kept now were cut before (744 rows, none defective: their year closed before the project's first linked fix, in `commons-lang`, `commons-jexl`, `commons-jcs`, `commons-digester` and `giraph`), 9 cut now were kept (1,422 rows, 29 defective, `commons-io`, `commons-validator`, `parquet-mr`, where linked issues appear in the six-month counts up to 9 years after the first linked fix). Left: 112,388 rows, 279 releases of 38 projects, 2002-10-04 to 2016-12-31, 3.6% defective (0% in the 2002-2003 releases, 2.3% to 5.3% by year from 2005).
- Not split by release date: a bug labels a file in every release from its inducing change to its fix, so 2014, 2015 and 2016 windows trained on all earlier releases give 19%, 8% and 22% of their test positives the same file labelled by the same bug in training (SPLIT-9); the one-year gap that removes it leaves 28%, 36% and 53% of the rows for training (SPLIT-14). The split is by project, the source's cross-project design.
- Dropped: `file` (the path), the release name, `imports` (imported classes, dropped by the source's notebook too; it names the project's own packages), 440 measures constant on the kept rows and 456 exact copies of an earlier column (annotation, enum and interface aggregates that coincide when a file has at most one such member), and the 63 `ISSUE_<priority>_<type>` counts (25 of them not constant on the kept rows) (linked issues of the six months before the release, by priority and type): they sort the issues by the priority and type Jira held at the 2018-2019 collection, not at the release, and the kit keeps no history, so a retyping after the release reaches them (LEAK-10; curator's choice, 2026-12-03: "This is a leak, so we need to drop them"). 3,230 measures and the release year remain; the year is known at the release (USE-6), though the source does not use it.
- Ages rounded: `MOSER_age` and `MOSER_weighted_age` (days since the file's first and weighted commit) are kept in whole months and the release date by its year (`release_year`). Release day minus age in days dates each file's birth to the day, which links 81% of rows to the same file in the project's next release, whose change counts fall inside the label window: ROC AUC 0.787 to 0.839, up in 9 of 9 splits (review panel's task gamer, LEAK-10). The rounding does not stop the link: matching on the file's syntax-tree and size profile within the project, with the birth month and a later year, still finds a next-release row for 77% of rows and gains 0.046 (0.788 to 0.834, up in 9 of 9 splits; noise 0.002), since unchanged files keep their profile.
- Protocol (LEAK-9): a method predicts each row from the training rows and that row's own features. Linking a test row to the same file in a later release of its project (whose change and bug-fix counts cover the months after the release, inside the label window) is no feature step: it gained 0.046 ROC AUC when a fold tested all releases of its held-out projects, and a method that does it is called out and not benchmarked. The split tests one release of each held-out project per fold, so no test row has its file's next release in the test side (the link inside the test side gains -0.008 ± 0.004 ROC AUC over 9 splits; curator's choice, 2026-12-03). The held-out projects' other releases are on neither side of the fold but stay in the shipped table (12,194 to 53,076 rows per split); matching a test row to a later release of its project there on the file's syntax-tree and size profile (66 columns) and adding that row's label gains +0.073 ± 0.018 Popt over 9 splits (8 of 9), on the 40% of test rows that find such a match (22% to 62% per split), more than untuned LightGBM gains over file size under the same metric; the same link to an earlier release gains nothing, and a method that reads them breaks the protocol (curator's choice, 2026-12-13; size restated in the declared metric 2026-12-14).
- Anomaly: four of the dispersion aggregates compute something other than the statistic their name gives (`mynbou`'s aggregation.py), and all of them are kept as published. The `_gini` columns (214) lie in [-2, 0], the formula without the usual scale: -2 for one value, -1 for two values one of them 0 (`SM_method_numpar_gini`, 9.9% of rows). `_shannon_entropy` (171) sums `p^2 ln p` over all values instead of `p ln p` over the distinct ones, so it is bounded by 1/e (the largest value anywhere is 0.36620) and falls as a file's methods grow in number. `_generalized_entropy` (214) and `_theil` (205) divide by the floored mean instead of the mean: 202 of the 214 generalized-entropy columns hold negative values (1,038,164 cells, down to -1.641), which the named statistic cannot. `SM_method_misei_hoover` reaches 1.1265, outside the Hoover index's [0, 1], because the maintainability index it aggregates is signed. In all seven dispersion statistics 0 is also the "undefined" return (an empty entity list, or a mean of 0), which here reads as a file with no class, enum or annotation of its own, not as perfect equality.
- Duplicate rows kept: 3,081 rows (2.7%) share all features with an earlier row (3,072 counting the label; 3,086 when the release year is left aside), in 2,227 groups of small files, median 19 logical lines: distinct files of one release, or one file unchanged between releases of a year; all copies stay within a project, none crosses a split. 26 rows in 9 groups hold both labels, a real ambiguity (LEAK-18, LEAK-20); unlike `jm1`, which drops its conflicting copies, they stay: they are distinct files of one release that the measures cannot tell apart, and the grouped split keeps every copy group on one side.
- Note: size carries most of the signal under ROC AUC, as in the defect literature, and none under the declared Popt. On the 30 shipped splits file size alone (`SM_file_lloc`, largest first) scores a mean ROC AUC within release of 0.834 against 0.811 for untuned LightGBM (200 trees; ahead of size on 3 of 30 splits), and LightGBM tuned on the training projects only ties it (0.8354 against 0.8335, +0.0019 ± 0.0023, ahead on 16 of 30; 0.827 against 0.824 on the 9 splits of 2026-12-01). Under the declared mean Popt within release (the files read by the submitted score per logical line, on the source's release filter) untuned LightGBM scores 0.594, histogram gradient boosting 0.598 and a logistic regression 0.541, while a ranking by file size alone collapses to exactly 0.500, the diagonal, since dividing by the lines undoes it. Read by the probability itself, the key before 2026-12-16, the same three score 0.554, 0.551 and 0.544, file size 0.487 and a random order 0.506: the key is worth +0.040 ± 0.006 Popt to LightGBM (27 of 30 splits), nearly all of its +0.050 ± 0.011 over a random order, since Popt rewards defects found per line read. On all test releases with both classes the same rankers score 0.513, 0.500, 0.566 and 0.586 (untuned LightGBM over file size +0.053 ± 0.005, 29 of 30). File size is not the baseline to clear under the declared metric: the single columns that rank highest, each chosen on the training side, are `MOSER_revisions` (0.565 by the probability) and `MOSER_authors` (0.558 either way), which match the untuned model read by the probability and stay below it under the declared key: LightGBM per line is +0.0289 ± 0.0062 Popt over `MOSER_revisions` (22 of 30 splits), +0.0365 ± 0.0068 over `MOSER_authors` (25 of 30), +0.0367 ± 0.0098 over `MOSER_authors` per line (22 of 30) and +0.0531 ± 0.0067 over a logistic regression per line (27 of 30). What these splits separate under Popt is the model families from the simple orders (untuned LightGBM over file size +0.065 ± 0.003 read by the probability, ahead on 60 of 60 splits) and not tuning: LightGBM with 600 trees minus the same model with 200 is +0.0000 ± 0.0021 Popt over 60 splits read by the probability (ahead on 29 of 60) and 0.599 against 0.602 for the one pair measured per line, where the same pair is +0.0230 ± 0.0014 mean ROC AUC within release (59 of 60). The paired figures above were measured on the stored predictions of both keys, so only the reading order differs; where a Popt figure elsewhere in these notes carries no key, it was measured by the probability, before the key was declared. The task probe, re-run under the declared key on 5 of the 30 splits, agrees: untuned LightGBM 0.598, a selected linear model 0.561, a random forest 0.545, a linear model 0.545, the best single feature chosen per split 0.527 and the class shares 0.517, with no flag raised. 192 of the 279 releases (95,243 rows) pass the filter; a split scores 5 to 11 of its test releases (7.3 on average), 141 releases over the 30 splits. Of the 329 release tests of all releases, 55 held one or two defective files, whose ROC AUC within release spreads with SD 0.122 against 0.067 to 0.085 with five or more; the filter leaves them unscored.
- Note (CLEAN-1): the `REFACTOR_*` counts are inflated by the collection code, which appends a commit's whole refactoring list once per tracked file that commit touched, so a file's count is its refactorings times the files of the commit (`REFACTOR_move_method` up to 80,465 in six months, a median of 295 on the rows with any refactoring). Kept as published: the true counts need the SmartSHARK database the kit was built from.
- Note (CLEAN-11): `MOSER_weighted_age` is -1 to -3 months in 213 rows (0.19%), where a commit on the walk back from the release commit is dated after it, although its content is in the release. Kept as published.
- Note (CLEAN-10): `CHANGE_TYPE_*` is 0 on every row of `tika` and `parquet-mr` although their files changed, so 0 there means not collected; kept, since setting them missing moves untuned LightGBM by -0.0005 ± 0.0021 mean ROC AUC within release (ahead on 16 of 30 splits).
- Note: 278 release dates for 279 releases, against 398 releases in the kit: the cohort drops 119 releases (56 at the right end, 63 at the left), and `santuario-java-1.0.0` and `santuario-java-1.2` share one release commit date (2010-09-11).
- Note: better data for `jm1` (NASA MDP, 21 static measures of one C program, 2004), which keeps its verdict; `eclipse_bug_data_zimmermann` is kept for later. SmartSHARK's later database releases cover more projects, but release-level files exist only for these 398 releases.
- Time basis: UnseenGroup: the source's experiment is cross-project: a team without defect data of its own predicts its release from the releases of other projects (Herbold et al. 2022, Sec. 5.9), so whole projects are held out, one release of each tested per fold, and the release dates are not weighed. It cannot test a later release of a project the model knows, nor a later era of all projects. The label's rate still moves with the release year (0% in the 2002-2003 releases, 2.3% to 5.3% by year from 2005), and the cohort's two cuts are recording cuts, the end of follow-up and the project's first release with a linked issue, not a choice of era.

## Splits

Custom splits (`_make_splits`): 10 repeat(s) x 3 folds, 30 splits.

Grouped splits on the project, as the source's cross-project experiment (one release tested, all releases of the other projects in training): each fold trains on every release of its training projects and tests one release of each held-out project, chosen per repeat from a fixed shuffle of the project's releases (10 repeats, 30 splits; a project with fewer releases cycles through them); the held-out projects' other releases sit the fold out. Testing all releases of a held-out project together would put each file's next release beside it in the test side, whose change counts fall in the label window. The paper's filter (releases with at least 100 files and five defective files) is applied to scoring only (curator's choice, 2026-12-12): every release stays in the training sides, and the metric leaves the test releases below it out of the mean, as the source scores only those releases. It is the source's rule read on our label, so 192 of the 279 releases pass against 213 on the source's any-later-fix label, and 21 releases the source scored go unscored; the source's further condition, five defective files under both labelings, cannot be applied at all, since we ship one label. A mean 26.8% of a split's test rows lie in test releases the filter scores nothing on.
Fewer splits than the repeats rule gives (curator's exception, 2026-12-04, confirmed 2026-12-14): the rule asks for 20 repeats (60 splits) at this number of scored units, at any size of the frame. Each repeat draws a new partition of the 38 projects and tests one release of each held-out project, so a repeat varies the projects held out as well as the releases tested; under the source's release filter a split scores 5 to 11 releases, 141 of the 192 eligible releases over the 30 splits (183 of 192 at 60), each scored 1.55 times on average, while six projects hold no release that passes the filter and are tested but never scored. The fact that sets this case apart is the frame's cost (112,388 rows by 3,231 features) together with a measured stability: in 2,000 draws of 10 of the 20 repeats, no pair of rankers more than 0.019 Popt apart (measured with the files read by the probability, the key before 2026-12-16) changed its 60-split order (the largest gap that flipped is 0.0128, a random order against file size, in 0.4% of draws; 2 of 15 pairs flip at all), and the 30 shipped splits give the 60-split order for every pair measured. Ten repeats test 222 of the 279 releases and every release of each project with up to 10 releases (the median project has 5.5); 20 add 48 releases, nearly all from the few projects with more than 10, and re-test the small projects' releases up to 20 times; testing all 279 takes 25 repeats, the largest project's release count.

10 repeat(s) x 3 fold(s) with seed 4267; train 51,880 to 96,885 rows, test 2,332 to 8,626 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 96885 | 3309 |
| 0 | 1 | 69921 | 6855 |
| 0 | 2 | 57970 | 4838 |
| 1 | 0 | 87399 | 4117 |
| 1 | 1 | 51880 | 7432 |
| 1 | 2 | 85497 | 4140 |
| 2 | 0 | 80951 | 2332 |
| 2 | 1 | 60025 | 8626 |
| 2 | 2 | 83800 | 4399 |
| 3 | 0 | 88921 | 3959 |
| 3 | 1 | 54268 | 6773 |
| 3 | 2 | 81587 | 3791 |
| 4 | 0 | 95714 | 3086 |
| 4 | 1 | 58120 | 6404 |
| 4 | 2 | 70942 | 6929 |
| 5 | 0 | 94421 | 3100 |
| 5 | 1 | 54627 | 7124 |
| 5 | 2 | 75728 | 4853 |
| 6 | 0 | 71392 | 3892 |
| 6 | 1 | 74887 | 6802 |
| 6 | 2 | 78497 | 4333 |
| 7 | 0 | 92048 | 3300 |
| 7 | 1 | 68812 | 7014 |
| 7 | 2 | 63916 | 4427 |
| 8 | 0 | 72724 | 4007 |
| 8 | 1 | 79279 | 6012 |
| 8 | 2 | 72773 | 5657 |
| 9 | 0 | 90726 | 2498 |
| 9 | 1 | 54814 | 6921 |
| 9 | 2 | 79236 | 5179 |

</details>

## Group structure

One group is an Apache project with all its releases. The source's experiment is cross-project: "We then use all data from projects other than the release for training, the data from the release itself for testing" (Herbold et al. 2022, Sec. 5.9), the setting of a team without defect data of its own. Holding out whole projects also keeps every release of a file on one side: a bug labels a file in every release between its inducing change and its fix, so a file's earlier release in training would hand over the label of its later one. Each fold tests one release of each held-out project and leaves the project's other releases out of that fold, as the source tests one release at a time: a file's next release in the same test side would carry change counts from inside the label window. Each row is one prediction, made from that file's measures at its release.

| field | value |
|---|---|
| group column | `project` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 38 |
| rows per group (min / median / max) | 62 / 1,315.5 / 19,125 |
| largest group | 17.0% of the rows |
| test groups per fold | 9 to 16 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 79.2% of the rows (chance: 7.2%) |
| label variance explained by the group | 0.01 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. A one-year label window, and the releases followed up for it

The source counts a bug however long after the release it was fixed, so the releases just before the 2018-2019 collection lose the bugs not yet fixed. Counting fixes within a year gives every release the same follow-up. Left out: releases whose year closes after 2018-01-01, and releases whose year closed before the project's first release with a linked issue in its six-month issue counts (before that, no fix of theirs could be linked).

| release year | rows | releases | defective, any later fix (source) | defective, fixed within a year | rows kept | releases kept | kept: defective within a year |
|---|---|---|---|---|---|---|---|
| 2001 | 114 | 9 | 0.035 | 0 | 0 | 0 | none kept |
| 2002 | 675 | 13 | 0.009 | 0 | 26 | 1 | 0 |
| 2003 | 593 | 11 | 0.071 | 0 | 57 | 1 | 0 |
| 2004 | 1446 | 13 | 0.063 | 0 | 0 | 0 | none kept |
| 2005 | 1592 | 11 | 0.058 | 0.011 | 454 | 3 | 0.035 |
| 2006 | 2629 | 15 | 0.064 | 0.027 | 1342 | 10 | 0.05 |
| 2007 | 2038 | 10 | 0.073 | 0.046 | 2038 | 10 | 0.046 |
| 2008 | 2289 | 13 | 0.069 | 0.04 | 2289 | 13 | 0.04 |
| 2009 | 2939 | 11 | 0.094 | 0.053 | 2939 | 11 | 0.053 |
| 2010 | 7009 | 22 | 0.064 | 0.034 | 7009 | 22 | 0.034 |
| 2011 | 6127 | 29 | 0.087 | 0.047 | 6127 | 29 | 0.047 |
| 2012 | 9517 | 32 | 0.074 | 0.038 | 9458 | 31 | 0.038 |
| 2013 | 9795 | 28 | 0.067 | 0.045 | 8840 | 24 | 0.049 |
| 2014 | 19247 | 39 | 0.041 | 0.023 | 18938 | 38 | 0.023 |
| 2015 | 25694 | 44 | 0.058 | 0.034 | 25694 | 44 | 0.034 |
| 2016 | 27177 | 42 | 0.05 | 0.036 | 27177 | 42 | 0.036 |
| 2017 | 30831 | 47 | 0.035 | 0.031 | 0 | 0 | none kept |
| 2018 | 4559 | 9 | 0.02 | 0.02 | 0 | 0 | none kept |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 363,575,180 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 363,575,180 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: Each fold tests one release of each held-out project, as the source tests one release at a time, and leaves the project's other releases out of that fold: testing them together would put a file's next release in the test side (curator's choice, 2026-12-03). The 10 repeats test up to 10 releases of each project, a project with fewer cycling through its releases; 57 of the 279 releases (22.6% of the rows) are never tested, all in projects with more than 10 releases. Of the releases that are tested, the 30 splits score 141 of the 192 that pass the source's release filter, each 1.55 times on average, and six projects hold no release that passes it, so they are tested but never scored.
- `groups_test_groups_few`: A test fold holds 9 to 16 of the 38 projects, as the source's cross-project design holds out whole projects; the score is computed within each test release over many files, so few test projects are fine here (the curator, 2026-12-03, accepted 2026-12-12), and the signal across projects is real: the group probe gives LightGBM 0.801 ± 0.031 ROC AUC on unseen projects against 0.928 on random folds.
- `splits_dimensions_off_protocol`: 30 splits (10 repeats) against the repeats rule's 60 for this number of scored units (curator's exception, 2026-12-04, confirmed 2026-12-14). Each repeat draws a new partition of the 38 projects and tests one release of each held-out project; ten test 222 releases and every release of each project with up to 10, while 20 add 48 releases of the few larger projects and re-test the small ones' up to 20 times. The fact that sets this case apart is the frame's cost (112,388 rows by 3,231 features) with a measured stability: in 2,000 draws of 10 of the 20 repeats, no pair of rankers more than 0.019 Popt apart (read by the probability, the key before 2026-12-16) changed its 60-split order (the largest gap that flipped is 0.0128, a random order against file size, in 0.4% of draws; 2 of 15 pairs flip at all), and the 30 shipped splits give the 60-split order for every pair measured.

## Data checks

### Feature summary

<details>
<summary>Show the table (3,235 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| release | category | 0 | 0 | 279 | cayenne-3.0.0, cayenne-3.1.0, calcite-1.9.0, calcite-1.10.0, calcite-1.8.0, cal… |
| project | category | 0 | 0 | 38 | manifoldcf, calcite, mahout, deltaspike, tika, commons-math, nutch, knox, kylin… |
| defect_within_1y | category | 0 | 0 | 2 | No, Yes |
| DAMBROS_edhh_cbo | float64 | 0 | 0 | 1810 | 0.0, 0.0159, 0.8706, 0.0061, 0.9669, 0.018, 0.3605, 0.118, 0.043, 0.3138 |
| DAMBROS_edhh_dit | float64 | 0 | 0 | 369 | 0.0, 0.1342, 0.0494, 0.025, 0.0001, 1.3335, 1.0, 0.0181, 0.0183, 0.0498 |
| DAMBROS_edhh_lcom5 | float64 | 0 | 0 | 762 | 0.0, 0.0145, 0.0498, 0.8253, 0.8062, 0.1009, 0.3034, 1.0, 0.2971, 0.0235 |
| DAMBROS_edhh_nii | float64 | 0 | 0 | 3556 | 0.0, 0.7453, 0.0203, 0.1038, 0.8635, 0.8926, 0.2763, 0.2775, 0.8703, 0.3298 |
| DAMBROS_edhh_noc | float64 | 0 | 0 | 426 | 0.0, 0.8481, 0.0498, 0.8262, 1.0, 0.8776, 0.0471, 0.0439, 0.3679, 0.0165 |
| DAMBROS_edhh_noi | float64 | 0 | 0 | 2130 | 0.0, 0.0151, 0.8209, 0.006, 0.117, 0.0426, 0.2947, 0.0211, 0.0062, 0.1263 |
| DAMBROS_edhh_rfc | float64 | 0 | 0 | 2669 | 0.0, 0.015, 0.823, 0.006, 0.0211, 0.1191, 0.3017, 0.0436, 0.0997, 0.0159 |
| DAMBROS_edhh_tloc | float64 | 0 | 0 | 3802 | 0.0, 0.8928, 0.7345, 0.0457, 0.7638, 0.4153, 0.0138, 0.7884, 0.095, 0.873 |
| DAMBROS_edhh_tna | float64 | 0 | 0 | 1656 | 0.0, 0.0175, 0.3594, 0.0066, 0.0063, 0.0486, 0.049, 0.0171, 0.0232, 0.1049 |
| DAMBROS_edhh_tna-tnla | float64 | 0 | 0 | 652 | 0.0, 0.0181, 0.0066, 0.3613, 0.0484, 0.0492, 0.0176, 0.0183, 0.9837, 0.1844 |
| DAMBROS_edhh_tna-tnpa | float64 | 0 | 0 | 1477 | 0.0, 0.049, 0.0483, 0.006, 0.0175, 0.0233, 0.9404, 1.0, 0.1336, 0.0183 |
| DAMBROS_edhh_tnlpm | float64 | 0 | 0 | 1548 | 0.0, 0.0064, 0.36, 0.8624, 0.0154, 0.1196, 0.3263, 0.8033, 0.3239, 0.0162 |
| DAMBROS_edhh_tnm | float64 | 0 | 0 | 2267 | 0.0, 0.9291, 0.0169, 0.91, 0.3075, 0.3274, 0.0061, 0.3482, 0.3588, 0.131 |
| DAMBROS_edhh_tnm-tnlm | float64 | 0 | 0 | 1046 | 0.0, 0.9438, 0.0169, 0.3505, 0.0065, 0.9321, 0.3483, 0.3505, 0.3588, 0.1331 |
| DAMBROS_edhh_tnm-tnpm | float64 | 0 | 0 | 1473 | 0.0, 0.3583, 0.0486, 0.0169, 0.8894, 0.0158, 0.3497, 0.0493, 0.0242, 0.1278 |
| DAMBROS_edhh_tnpa | float64 | 0 | 0 | 578 | 0.0, 0.0175, 0.0066, 0.3602, 0.1784, 0.9619, 0.1305, 0.0163, 0.1353, 0.0724 |
| DAMBROS_edhh_wmc | float64 | 0 | 0 | 2841 | 0.0, 0.9208, 0.8058, 0.0147, 0.0061, 0.8833, 0.0874, 0.0219, 0.3182, 0.8251 |
| DAMBROS_edpchu_cbo | float64 | 0 | 0 | 1742 | 0.0, 0.3716, 1.01, 0.0503, 0.0185, 0.1367, 0.0005, 0.0068, 0.0253, 0.187 |
| DAMBROS_edpchu_dit | float64 | 0 | 0 | 551 | 0.0, 0.1367, 0.0503, 0.0253, 1.01, 0.0185, 0.0001, 0.0068, 0.0002, 0.0034 |
| DAMBROS_edpchu_lcom5 | float64 | 0 | 0 | 813 | 0.0, 1.01, 0.3716, 0.1367, 0.0503, 0.0185, 0.0253, 0.136, 0.0068, 0.3697 |
| DAMBROS_edpchu_nii | float64 | 0 | 0 | 3306 | 0.0, 1.01, 0.3716, 0.1367, 0.0503, 0.0185, 0.0253, 0.187, 1.02, 0.3752 |
| DAMBROS_edpchu_noc | float64 | 0 | 0 | 454 | 0.0, 1.01, 0.3716, 0.0503, 0.1367, 0.0185, 0.0002, 1.02, 0.0034, 0.187 |
| DAMBROS_edpchu_noi | float64 | 0 | 0 | 2111 | 0.0, 0.3716, 1.01, 0.1367, 0.0185, 0.0503, 0.0253, 0.187, 1.02, 0.0068 |
| DAMBROS_edpchu_rfc | float64 | 0 | 0 | 2647 | 0.0, 0.1367, 1.01, 0.3716, 0.0185, 0.0503, 1.02, 0.3752, 0.0508, 0.0068 |
| DAMBROS_edpchu_tloc | float64 | 0 | 0 | 5532 | 0.0, 1.01, 0.3716, 1.02, 0.0503, 0.1367, 0.0185, 1.3816, 1.03, 0.3752 |
| DAMBROS_edpchu_tna | float64 | 0 | 0 | 1538 | 0.0, 1.01, 0.3716, 0.0185, 0.0503, 0.1367, 0.0068, 0.187, 1.3816, 0.0253 |
| DAMBROS_edpchu_tna-tnla | float64 | 0 | 0 | 809 | 0.0, 0.0185, 0.3716, 1.01, 0.0503, 0.0068, 0.1367, 0.187, 1.3816, 0.0756 |
| DAMBROS_edpchu_tna-tnpa | float64 | 0 | 0 | 1370 | 0.0, 1.01, 0.3716, 0.0503, 0.1367, 0.0185, 1.3816, 0.0068, 0.187, 0.0187 |
| DAMBROS_edpchu_tnlpm | float64 | 0 | 0 | 1505 | 0.0, 1.01, 0.3716, 0.1367, 0.0503, 0.0185, 0.0068, 0.3752, 0.0253, 0.187 |
| DAMBROS_edpchu_tnm | float64 | 0 | 0 | 2392 | 0.0, 0.3716, 1.01, 0.1367, 0.0503, 0.0185, 0.0508, 0.0068, 1.3816, 0.187 |
| DAMBROS_edpchu_tnm-tnlm | float64 | 0 | 0 | 1365 | 0.0, 0.3716, 1.01, 0.1367, 0.0503, 0.0185, 0.0068, 0.0508, 1.3816, 0.3901 |
| DAMBROS_edpchu_tnm-tnpm | float64 | 0 | 0 | 1457 | 0.0, 0.0185, 0.1367, 0.3716, 1.01, 0.0503, 0.3752, 0.0068, 1.3816, 0.187 |
| DAMBROS_edpchu_tnpa | float64 | 0 | 0 | 787 | 0.0, 0.0185, 0.3716, 0.0068, 0.1367, 1.01, 0.187, 0.0503, 0.0253, 0.0756 |
| DAMBROS_edpchu_wmc | float64 | 0 | 0 | 2901 | 0.0, 1.01, 0.1367, 0.3716, 0.0185, 0.0503, 1.02, 0.3752, 0.0508, 0.187 |
| DAMBROS_hh_cbo | float64 | 0 | 0 | 1648 | 0.0, 0.8691, 0.8706, 1.0, 0.8995, 0.9669, 0.981, 0.9799, 0.8633, 0.8721 |
| DAMBROS_hh_dit | float64 | 0 | 0 | 325 | 0.0, 0.9913, 0.9914, 1.9965, 1.0, 1.9932, 3.0, 1.9497, 1.0, 2.0 |
| DAMBROS_hh_lcom5 | float64 | 0 | 0 | 669 | 0.0, 1.0, 0.7908, 2.0, 0.8253, 0.9183, 0.8062, 0.7452, 0.8246, 3.0 |
| DAMBROS_hh_nii | float64 | 0 | 0 | 3319 | 0.0, 0.7453, 1.6242, 0.7667, 1.0, 0.8635, 2.0, 0.8926, 0.7511, 0.8703 |
| DAMBROS_hh_noc | float64 | 0 | 0 | 350 | 0.0, 1.0, 0.8481, 2.0, 0.9183, 0.8262, 0.8776, 2.7549, 0.8824, 0.9455 |
| DAMBROS_hh_noi | float64 | 0 | 0 | 1962 | 0.0, 0.8254, 0.8209, 0.8896, 1.0, 0.8645, 0.856, 0.801, 1.6814, 0.918 |
| DAMBROS_hh_rfc | float64 | 0 | 0 | 2520 | 0.0, 0.823, 0.8171, 0.8974, 1.683, 0.8202, 0.8803, 0.875, 0.7369, 1.0 |
| DAMBROS_hh_tloc | float64 | 0 | 0 | 3650 | 0.0, 0.8928, 0.7345, 0.9179, 0.7638, 0.4153, 0.7559, 0.7884, 0.702, 0.873 |
| DAMBROS_hh_tna | float64 | 0 | 0 | 1505 | 0.0, 0.9546, 1.0, 0.9769, 0.982, 0.9277, 0.9753, 0.9843, 0.9334, 1.8485 |
| DAMBROS_hh_tna-tnla | float64 | 0 | 0 | 578 | 0.0, 0.9865, 1.0, 0.9851, 0.982, 0.9728, 0.9877, 2.0, 0.9635, 0.9837 |
| DAMBROS_hh_tna-tnpa | float64 | 0 | 0 | 1337 | 0.0, 1.0, 0.984, 0.9711, 0.8904, 0.9578, 1.8603, 1.0, 0.9404, 0.9873 |
| DAMBROS_hh_tnlpm | float64 | 0 | 0 | 1419 | 0.0, 1.0, 0.9787, 0.9442, 0.8424, 0.8624, 2.0, 0.884, 0.8871, 0.8033 |
| DAMBROS_hh_tnm | float64 | 0 | 0 | 2118 | 0.0, 0.9291, 0.9204, 0.91, 0.8358, 0.8899, 0.911, 0.9465, 0.9754, 0.9683 |
| DAMBROS_hh_tnm-tnlm | float64 | 0 | 0 | 958 | 0.0, 0.9438, 0.9253, 1.0, 0.9527, 0.9583, 0.9321, 0.9469, 0.9527, 0.9837 |
| DAMBROS_hh_tnm-tnpm | float64 | 0 | 0 | 1339 | 0.0, 0.9739, 0.976, 0.9238, 1.0, 0.8894, 0.8618, 0.9505, 0.9899, 1.9308 |
| DAMBROS_hh_tnpa | float64 | 0 | 0 | 510 | 0.0, 0.9571, 0.9868, 0.9791, 1.0, 1.9261, 0.9619, 0.9645, 0.8892, 0.9031 |
| DAMBROS_hh_wmc | float64 | 0 | 0 | 2698 | 0.0, 0.9208, 0.8058, 0.8001, 0.9024, 0.8833, 0.6459, 1.749, 0.865, 0.8251 |
| DAMBROS_hwh_cbo | float64 | 0 | 0 | 3739 | 0.0, 0.0053, 0.005, 0.0173, 0.0152, 0.0223, 0.0037, 0.3333, 0.5, 0.0084 |
| DAMBROS_hwh_dit | float64 | 0 | 0 | 629 | 0.0, 0.01, 0.0382, 0.0181, 0.0532, 0.0435, 0.046, 0.0476, 0.0714, 0.072 |
| DAMBROS_hwh_lcom5 | float64 | 0 | 0 | 1313 | 0.0, 0.5, 1.0, 0.3333, 0.0242, 0.0237, 0.6122, 0.25, 0.1111, 0.1628 |
| DAMBROS_hwh_nii | float64 | 0 | 0 | 6882 | 0.0, 0.0002, 0.0055, 1.0, 0.0005, 0.0097, 0.0051, 0.0269, 0.0028, 0.0108 |
| DAMBROS_hwh_noc | float64 | 0 | 0 | 571 | 0.0, 0.5, 0.3333, 0.0053, 0.0105, 1.0, 0.6122, 0.0772, 1.5, 0.9183 |
| DAMBROS_hwh_noi | float64 | 0 | 0 | 4453 | 0.0, 0.5, 0.0042, 0.0024, 0.004, 0.003, 0.0076, 0.0079, 1.0, 0.0241 |

(3,175 more rows not shown)

</details>

### Target distribution

| defect_within_1y | count | pct |
|---|---|---|
| No | 108343 | 96.4 |
| Yes | 4045 | 3.6 |

### Numeric features

<details>
<summary>Show the table (3,232 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| release_year | 112388 | 2013.53 | 2.51841 | 2002 | 2016 |
| AST_annotation | 112388 | 2.10062 | 6.84387 | 0 | 332 |
| AST_annotationdeclaration | 112388 | 0.0104371 | 0.106918 | 0 | 3 |
| AST_annotationmethod | 112388 | 0.0134 | 0.215882 | 0 | 8 |
| AST_arraycreator | 112388 | 0.68163 | 4.56198 | 0 | 235 |
| AST_arrayinitializer | 112388 | 0.43122 | 9.47518 | 0 | 1029 |
| AST_arrayselector | 112388 | 2.3489 | 14.1073 | 0 | 787 |
| AST_assertstatement | 112388 | 0.138191 | 1.27457 | 0 | 56 |
| AST_assignment | 112388 | 7.64389 | 26.5009 | 0 | 1112 |
| AST_basictype | 112388 | 11.0783 | 62.2011 | 0 | 3984 |
| AST_binaryoperation | 112388 | 20.5554 | 107.365 | 0 | 4013 |
| AST_blockstatement | 112388 | 8.94502 | 29.0193 | 0 | 1225 |
| AST_breakstatement | 112388 | 0.524718 | 3.62238 | 0 | 264 |
| AST_cast | 112388 | 2.4801 | 52.7268 | 0 | 3861 |
| AST_catchclause | 112388 | 1.19557 | 5.69012 | 0 | 188 |
| AST_classcreator | 112388 | 5.68539 | 17.7657 | 0 | 479 |
| AST_classdeclaration | 112388 | 1.16765 | 1.78551 | 0 | 46 |
| AST_classreference | 112388 | 0.74629 | 5.38423 | 0 | 496 |
| AST_compilationunit | 112388 | 0.999786 | 0.0146117 | 0 | 1 |
| AST_constantdeclaration | 112388 | 0.180918 | 2.43921 | 0 | 344 |
| AST_constructordeclaration | 112388 | 1.20212 | 2.23454 | 0 | 111 |
| AST_continuestatement | 112388 | 0.181532 | 1.55312 | 0 | 81 |
| AST_dostatement | 112388 | 0.0217639 | 0.651321 | 0 | 166 |
| AST_elementarrayvalue | 112388 | 0.0264441 | 0.394236 | 0 | 37 |
| AST_elementvaluepair | 112388 | 0.124141 | 2.88652 | 0 | 316 |
| AST_enhancedforcontrol | 112388 | 0.601016 | 2.29226 | 0 | 76 |
| AST_enumbody | 112388 | 0.0352351 | 0.233859 | 0 | 14 |
| AST_enumconstantdeclaration | 112388 | 0.270136 | 4.31197 | 0 | 328 |
| AST_explicitconstructorinvocation | 112388 | 0.147302 | 0.675541 | 0 | 22 |
| AST_fielddeclaration | 112388 | 4.10388 | 9.86159 | 0 | 485 |
| AST_forcontrol | 112388 | 0.802292 | 4.23346 | 0 | 237 |
| AST_formalparameter | 112388 | 12.4078 | 28.5872 | 0 | 837 |
| AST_forstatement | 112388 | 1.40331 | 5.15405 | 0 | 243 |
| AST_ifstatement | 112388 | 7.58977 | 27.8093 | 0 | 846 |
| AST_import | 112388 | 7.4533 | 9.62989 | 0 | 168 |
| AST_innerclasscreator | 112388 | 0.000444887 | 0.0286077 | 0 | 3 |
| AST_interfacedeclaration | 112388 | 0.160026 | 0.520167 | 0 | 37 |
| AST_lambdaexpression | 112388 | 6.22842e-05 | 0.00789183 | 0 | 1 |
| AST_literal | 112388 | 32.5101 | 174.209 | 0 | 6938 |
| AST_localvariabledeclaration | 112388 | 10.2164 | 35.7465 | 0 | 940 |
| AST_memberreference | 112388 | 57.9812 | 182.212 | 0 | 5789 |
| AST_methoddeclaration | 112388 | 8.72187 | 22.9495 | 0 | 1480 |
| AST_methodinvocation | 112388 | 36.9848 | 123.225 | 0 | 4118 |
| AST_node_count | 112388 | 353.604 | 1048.15 | 0 | 37452 |
| AST_packagedeclaration | 112388 | 0.999493 | 0.0225149 | 0 | 1 |
| AST_referencetype | 112388 | 42.9025 | 187.67 | 0 | 14389 |
| AST_returnstatement | 112388 | 7.48322 | 24.5518 | 0 | 1572 |
| AST_statement | 112388 | 0.00565897 | 0.136708 | 0 | 16 |
| AST_statementexpression | 112388 | 19.5682 | 62.3744 | 0 | 2065 |
| AST_superconstructorinvocation | 112388 | 0.435981 | 1.2951 | 0 | 44 |
| AST_supermemberreference | 112388 | 0.00104993 | 0.0486387 | 0 | 4 |
| AST_supermethodinvocation | 112388 | 0.245062 | 1.43215 | 0 | 44 |
| AST_switchstatement | 112388 | 0.139632 | 0.978525 | 0 | 35 |
| AST_switchstatementcase | 112388 | 0.659804 | 4.96725 | 0 | 208 |
| AST_synchronizedstatement | 112388 | 0.0821796 | 0.909733 | 0 | 66 |
| AST_ternaryexpression | 112388 | 0.488184 | 2.40492 | 0 | 84 |
| AST_this | 112388 | 2.74788 | 8.96797 | 0 | 464 |
| AST_throwstatement | 112388 | 1.77219 | 7.78823 | 0 | 215 |
| AST_tryresource | 112388 | 0.00956508 | 0.339119 | 0 | 64 |
| AST_trystatement | 112388 | 1.00305 | 4.20253 | 0 | 188 |

(3,172 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (12 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| defect_within_1y | 1 | No | 108343 | 96.4 |
| defect_within_1y | 2 | Yes | 4045 | 3.6 |
| project | 1 | manifoldcf | 19125 | 17.02 |
| project | 2 | calcite | 13070 | 11.63 |
| project | 3 | mahout | 8866 | 7.89 |
| project | 4 | deltaspike | 7639 | 6.8 |
| project | 5 | tika | 7453 | 6.63 |
| release | 1 | cayenne-3.0.0 | 1708 | 1.52 |
| release | 2 | cayenne-3.1.0 | 1578 | 1.4 |
| release | 3 | calcite-1.9.0 | 1310 | 1.17 |
| release | 4 | calcite-1.10.0 | 1310 | 1.17 |
| release | 5 | calcite-1.8.0 | 1301 | 1.16 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
