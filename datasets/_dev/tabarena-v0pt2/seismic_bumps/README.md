---
report_format: data-foundry-report-v2
unique_name: seismic_bumps
container_format: 2
checksum: v2:8d2724f83c0e5016446916f69fd145a713e58233dfb9fbe7c20fee3fd41381d1
build:
  uuid: 01a27286-05d3-7fa7-ac96-10c2c1743b3e
  checksum: v2:8d2724f83c0e5016446916f69fd145a713e58233dfb9fbe7c20fee3fd41381d1
  built_at: '2026-12-14T03:08:36+00:00'
  path: seismic_bumps/01a27286-05d3-7fa7-ac96-10c2c1743b3e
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
  n_rows: 2578
  n_features: 15
  dtypes:
    category: 5
    float64: 11
    int64: 1
  n_test_dataset_rows: null
task:
  target: bump_next_shift
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: bump_next_shift
  time_on: shift_order
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 15
  n_folds: 1
  random_state: 4267
  time_horizon: 84
  time_horizon_unit: steps
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf (SPLIT-36): Database Snapshot -> new cases that arrive one by one
    -> the arrival order rebuilt from the

    data and checked (the file order; each row''s label equals the next row''s recorded
    bump in 2,577 of 2,577

    pairs) -> at least three windows of the use case''s size -> Temporal · rebuilt
    order. The bump rate moves

    strongly along the order (positives per tenth of the shipped rows 11, 72, 33,
    2, 3, 8, 15, 8, 11, 7), so later shifts

    are tested on earlier ones; another mine or a new longwall''s first weeks stay
    untested. Each test window is a run

    of 84 consecutive shifts (`shift_order`), trained on every earlier shift (SPLIT-11);
    the windows walk back from

    the newest and do not overlap (Andrej, 2026-11-20). Window length (SPLIT-12):
    four weeks of

    the file''s measured week, a monthly refit of the service''s model (Andrej, 2026-11-20).
    The

    shift types of rows 150-905 follow a 21-row week (18 coal-getting and 3 preparation
    shifts, three a day;

    autocorrelation of the preparation flag 0.37 at lag 21, 0.38 at lag 84), so four
    weeks are 84 shifts; the cycle

    is not visible after row 1105, where the test windows lie. The source states no
    refit cadence; the monthly

    cadence remains our assumption (Andrej, 2026-11-20): within each of the 15 windows,

    a model refit every day (every 3 shifts) on all earlier shifts did not beat the
    window''s model (ROC AUC refit

    better in 3-8 of 15 windows per model, worse on average for logistic regression
    and Kumo-Tabular; log loss

    better in 10 of 15, p 0.14-0.33, not significant). With no dates there is no season
    or month to choose between, so the windows walk back

    (SPLIT-15). Target: 30 windows (SPLIT-33 for two thirds of 2,578 shifts); 15 are
    reached: 84-shift windows

    within the newest half (1,289 shifts) fit 15 times. What stops more: the window
    length and the 50% floor

    (SPLIT-14). Every window holds a bump (1 to 10, 49 in all; TP-9, SPLIT-16), and
    each trains on 51.1% to 96.7%

    of the shifts. No gap: the label (a bump in the next

    shift) is known when that shift ends, which is the prediction point of the next
    row, so the label of the

    last training row is known when the first test row is rated (one step of the order,
    SPLIT-10). `shift_order`

    orders the split and is no input. Protocol (LEAK-9): each test shift is predicted
    from the training rows and its

    own features only; a method that reads other test rows (whose next row holds a
    row''s label) is called out.'
  n_train:
    min: 1318
    max: 2494
  n_test:
    min: 84
    max: 84
bundle_checks:
  ok: true
  errors: []
  warnings:
  - splits_test_minority_few
  infos: []
  accepted:
    splits_dimensions_off_protocol: '15 of the 30 windows an IID split of this size
      would get: windows of four weeks (84 shifts) fit 15 times within the newest
      half, so the window length and the 50% training floor stop more; overlapping
      windows are not used, so each test shift is scored once (Andrej, 2026-11-20).'
decisions: []
---

# seismic_bumps

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `bump_next_shift`, scored with `roc_auc` on temporal splits by `shift_order`. 2,578 rows and 15 features. Source: UCI (2013).

Built as `01a27286-05d3-7fa7-ac96-10c2c1743b3e` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a high-energy seismic bump (10^4 J or more) occur at a coal-mine longwall in the next shift?

**Use case.** For example, the mine's rock-burst prevention service assesses the seismic hazard of a longwall at the end of each 8-hour shift and, where it expects a strong bump in the next one, orders destress blasting or withdraws the crew from the threatened area (the source's stated use).

**One row.** One 8-hour shift at a longwall of a Polish hard-coal mine, summarised by its monitoring systems (2,578 shifts in shift order after six copied rows are dropped; the file has no dates, and the shifts come from two longwalls without a longwall id).

**Predicted.** Whether any seismic bump of 10^4 J or more is registered in the next shift (6.6% of shifts), known when that shift ends.

**Known at prediction time.** The shift just ended: whether it was a coal-getting or a preparation shift, the hazard ratings of the seismic, seismoacoustic and most active geophone's methods, that geophone's energy and pulse count and their deviations from the eight shifts before, and the number and energy of the bumps registered by energy band.

**What the test data stands for.** Later shifts: 15 test windows of 84 consecutive shifts (four weeks of the 21-shift week measured in the file) over the newest half, each trained on all earlier shifts.

**Our changes to the source.** We drop six rows that repeat the two shifts before them, and three bump counts (10^6 J and above) that are zero in every shift; the codes of the hazard ratings and the shift type become their words.

> **Use case fit: approximate (a stand-in with a known gap).** Later shifts are tested on earlier ones, but the order is rebuilt without dates, the two longwalls cannot be told apart, and the monthly refit cadence is our assumption (over all 15 windows a daily refit did not beat it). The target is a proxy: a bump of 10^4 J or more stands for raised seismic activity, not a rockburst.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/seismic_bumps.md`](../../../../curation/records/seismic_bumps.md)
- The original source: <https://doi.org/10.24432/C5W902>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/seismic_bumps/`. To get them:

```text
We download the ARFF file from the UCI repository (dataset 266); the zip holds only seismic-bumps.arff.

wget https://archive.ics.uci.edu/static/public/266/seismic+bumps.zip && unzip seismic+bumps.zip && rm seismic+bumps.zip
mkdir -p local-data-warehouse/seismic_bumps && mv seismic-bumps.arff local-data-warehouse/seismic_bumps/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/seismic_bumps   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/seismic_bumps   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C5W902 |
| year | 2013 |
| domain | industry & manufacturing |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | sikora2010application |
| rows x columns | 2,578 x 17 |
| task.target | bump_next_shift |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | bump_next_shift |
| task.time_on | shift_order |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | The UCI page (dataset 266) names no metric. The ARFF header's results table reports accuracy, balanced accuracy, specificity and sensitivity side by side for 14 classifiers (stratified 10 x 10 CV), each at its default threshold, with no threshold or cost matrix fixed: no unique, deliberate metric (MET-5, MET-6). The full text of Sikora & Wrobel 2010 (Archives of Mining Sciences 55(1)) could not be retrieved. roc_auc is the binary fallback (MET-8); the same authors chose AUC for the same shift-level decision in the AAIA'16 challenge (Janusz et al. 2016, FedCSIS, doi 10.15439/2016F560). |

<details>
<summary>Feature types: 2 categorical, 3 ordinal, 0 string, 0 datetime</summary>

- categorical (2): `shift`, `bump_next_shift`
- ordinal (3): `seismic (lack of hazard < low hazard < high hazard < danger state)`, `seismoacoustic (lack of hazard < low hazard < high hazard < danger state)`, `ghazard (lack of hazard < low hazard < high hazard < danger state)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{sikora2010application,
  title={Application of rule induction algorithms for analysis of data collected by seismic hazard monitoring systems in coal mines},
  author={Sikora, Marek and Wr{\'o}bel, {\L}ukasz},
  journal={Archives of Mining Sciences},
  volume={55},
  number={1},
  pages={91--114},
  year={2010}
}
```

</details>

## Sample rows

The first 5 of 2,578 rows of the final frame (the oldest rows: the frame is sorted by `shift_order`); 12 of 17 columns, the target first. Cells are cut at 40 characters.

| bump_next_shift | seismic | seismoacoustic | shift | genergy | gpuls | gdenergy | gdpuls | ghazard | nbumps | nbumps2 | nbumps3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | lack of hazard | lack of hazard | preparation | 15180 | 48 | -72 | -72 | lack of hazard | 0 | 0 | 0 |
| No | lack of hazard | lack of hazard | preparation | 14720 | 33 | -70 | -79 | lack of hazard | 1 | 0 | 1 |
| No | lack of hazard | lack of hazard | preparation | 8050 | 30 | -81 | -78 | lack of hazard | 0 | 0 | 0 |
| No | lack of hazard | lack of hazard | preparation | 28820 | 171 | -23 | 40 | lack of hazard | 1 | 0 | 1 |
| No | lack of hazard | lack of hazard | preparation | 12640 | 57 | -63 | -52 | lack of hazard | 0 | 0 | 0 |

## Curation notes

We start with seismic-bumps.arff from UCI (2,584 shifts, 18 features and the class; the release's only file).

- Prediction point: the end of a shift. Its features summarise that shift (the ARFF header's "previous shift"
  is the shift before the prediction), and the label is a bump of 10^4 J or more in the next shift (ARFF
  header; Sikora & Wrobel 2010, Archives of Mining Sciences 55(1), Sec. 2.1, prediction horizon one shift).
- Shift order: the file has no dates or shift numbers, but its order is the shift order: row t's label equals
  "row t+1 registered a bump of 10^4 J or more" (`nbumps4` to `nbumps89` above zero, equally `maxenergy` of
  10^4 J or more) in 2,583 of 2,583 consecutive pairs (SPLIT-22). That proves the rows are adjacent shifts; the
  calendar is shown only for rows 150-905, where the shift types follow a 21-row week (18 coal-getting and 3
  preparation shifts, three shifts a day; autocorrelation of the preparation flag 0.37 at lag 21). We keep the
  file position as `shift_order` before any row is dropped and split on it. It is no model input
  (`Temporal(..., time_of="label")`): it is a row's place in an exported file, not a date the service holds,
  as for wine_quality and labour_inspection_compliance.
- Six rows are copies of the two shifts before them (rows 89-90, 972-973 and 1017-1018 of the file repeat rows
  87-88, 970-971 and 1015-1016 in every column, all without a bump). Two consecutive real shifts cannot repeat
  the geophone's energy, pulses and their 8-shift deviations exactly, so they are export copies; we drop the
  second copy (LEAK-19). The shift-order check holds after the drop (2,577 of 2,577 pairs); no positive is
  lost (170 of 2,578, 6.6%).
- `nbumps6`, `nbumps7` and `nbumps89` (bumps of 10^6 J and above) are zero in every shift: dropped as
  constant. `nbumps4` and `nbumps5` stay: they and `maxenergy` record bumps of the class's energy in the
  shift just ended, which the service knows when it predicts the next one.
- Codes decoded to the header's words (CLEAN-12): the hazard ratings `seismic`, `seismoacoustic` and
  `ghazard` (a lack of hazard, b low hazard, c high hazard, d danger state; ordered, CLEAN-14; d never occurs)
  and `shift` (W coal-getting, N preparation).
- Two longwalls: the header says the data come from two longwalls of the mine; the file has no longwall id and
  the shift-order check runs through the whole file, so the two are not separable. The geophone energy drops
  about ninefold near rows 350-390 and fourfold near rows 720-740, and rows 906-1104 are 199 consecutive
  preparation shifts at low energy, most likely a move of the face between the two longwalls (not confirmed by
  the source); every test window lies after them, where the bump rate is about a quarter of the earlier one
  (116 of the 170 bumps fall before row 906). The paper's data (1,961 shifts of longwalls SC508 and
  SC503, threshold 5 x 10^5 J) differ from this later export (Lennart's CC of 2026-09-30).
- Potential leak, kept on purpose: inside a test window, a test row's label is the next test row's bump count
  and energy (83 of every 84 test rows; reading the next row scores ROC AUC 1.000 in every window). The rows
  reach a method in shift order (temporal tasks are sorted by their time column). Protocol (LEAK-9): each test
  shift is predicted from the training rows and its own features only; no feature or model step may use other
  test rows, and a method that reads them is called out and not benchmarked.
- The target (CLEAN-25): `class` renamed to `bump_next_shift`, "Yes" (1, a hazardous state) the event.
- Metric: the UCI page names none; the ARFF header reports accuracy, balanced accuracy, specificity and
  sensitivity side by side for 14 classifiers under stratified 10 x 10 cross-validation, each at its own
  default threshold, with no threshold or costs fixed (MET-5, MET-6). The full text of Sikora & Wrobel 2010
  was not reachable (journal archive and BazTech); `roc_auc` is the binary fallback (MET-8).
- Better data for the same task may exist: `aaia16_coal_mine_seismic_hazard` (AAIA'16 challenge, screened in
  its own record).

## Splits

Expanding-window temporal splits: 15 test window(s) of 84 rows, walking back from the newest data, newest first; train is all earlier data. The test windows by `shift_order`, as listed: 2500 to 2583 (84 test, 2,494 train rows); 2416 to 2499 (84 test, 2,410 train rows); 2332 to 2415 (84 test, 2,326 train rows); 2248 to 2331 (84 test, 2,242 train rows); 2164 to 2247 (84 test, 2,158 train rows); 2080 to 2163 (84 test, 2,074 train rows); 1996 to 2079 (84 test, 1,990 train rows); 1912 to 1995 (84 test, 1,906 train rows); 1828 to 1911 (84 test, 1,822 train rows); 1744 to 1827 (84 test, 1,738 train rows); 1660 to 1743 (84 test, 1,654 train rows); 1576 to 1659 (84 test, 1,570 train rows); 1492 to 1575 (84 test, 1,486 train rows); 1408 to 1491 (84 test, 1,402 train rows); 1324 to 1407 (84 test, 1,318 train rows).

Leaf (SPLIT-36): Database Snapshot -> new cases that arrive one by one -> the arrival order rebuilt from the
data and checked (the file order; each row's label equals the next row's recorded bump in 2,577 of 2,577
pairs) -> at least three windows of the use case's size -> Temporal · rebuilt order. The bump rate moves
strongly along the order (positives per tenth of the shipped rows 11, 72, 33, 2, 3, 8, 15, 8, 11, 7), so later shifts
are tested on earlier ones; another mine or a new longwall's first weeks stay untested. Each test window is a run
of 84 consecutive shifts (`shift_order`), trained on every earlier shift (SPLIT-11); the windows walk back from
the newest and do not overlap (Andrej, 2026-11-20). Window length (SPLIT-12): four weeks of
the file's measured week, a monthly refit of the service's model (Andrej, 2026-11-20). The
shift types of rows 150-905 follow a 21-row week (18 coal-getting and 3 preparation shifts, three a day;
autocorrelation of the preparation flag 0.37 at lag 21, 0.38 at lag 84), so four weeks are 84 shifts; the cycle
is not visible after row 1105, where the test windows lie. The source states no refit cadence; the monthly
cadence remains our assumption (Andrej, 2026-11-20): within each of the 15 windows,
a model refit every day (every 3 shifts) on all earlier shifts did not beat the window's model (ROC AUC refit
better in 3-8 of 15 windows per model, worse on average for logistic regression and Kumo-Tabular; log loss
better in 10 of 15, p 0.14-0.33, not significant). With no dates there is no season or month to choose between, so the windows walk back
(SPLIT-15). Target: 30 windows (SPLIT-33 for two thirds of 2,578 shifts); 15 are reached: 84-shift windows
within the newest half (1,289 shifts) fit 15 times. What stops more: the window length and the 50% floor
(SPLIT-14). Every window holds a bump (1 to 10, 49 in all; TP-9, SPLIT-16), and each trains on 51.1% to 96.7%
of the shifts. No gap: the label (a bump in the next
shift) is known when that shift ends, which is the prediction point of the next row, so the label of the
last training row is known when the first test row is rated (one step of the order, SPLIT-10). `shift_order`
orders the split and is no input. Protocol (LEAK-9): each test shift is predicted from the training rows and its
own features only; a method that reads other test rows (whose next row holds a row's label) is called out.

15 repeat(s) x 1 fold(s) with seed 4267; train 1,318 to 2,494 rows, test 84 rows. Prediction horizon: 84 steps. The time column `shift_order` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 15 splits</summary>

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 2494 | 84 | 0 | 2499 | 2500 | 2583 |
| 1 | 0 | 2410 | 84 | 0 | 2415 | 2416 | 2499 |
| 2 | 0 | 2326 | 84 | 0 | 2331 | 2332 | 2415 |
| 3 | 0 | 2242 | 84 | 0 | 2247 | 2248 | 2331 |
| 4 | 0 | 2158 | 84 | 0 | 2163 | 2164 | 2247 |
| 5 | 0 | 2074 | 84 | 0 | 2079 | 2080 | 2163 |
| 6 | 0 | 1990 | 84 | 0 | 1995 | 1996 | 2079 |
| 7 | 0 | 1906 | 84 | 0 | 1911 | 1912 | 1995 |
| 8 | 0 | 1822 | 84 | 0 | 1827 | 1828 | 1911 |
| 9 | 0 | 1738 | 84 | 0 | 1743 | 1744 | 1827 |
| 10 | 0 | 1654 | 84 | 0 | 1659 | 1660 | 1743 |
| 11 | 0 | 1570 | 84 | 0 | 1575 | 1576 | 1659 |
| 12 | 0 | 1486 | 84 | 0 | 1491 | 1492 | 1575 |
| 13 | 0 | 1402 | 84 | 0 | 1407 | 1408 | 1491 |
| 14 | 0 | 1318 | 84 | 0 | 1323 | 1324 | 1407 |

</details>


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows seismic_bumps`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2500 - 2583 | 84 | 0.967 | Yes 4.8% (about 4) | Yes 6.7% (about 166) | 3.462 | seismoacoustic (3.46), gpuls (1.95), genergy (1.76) | 2: nbumps4, nbumps5 | 0 |
| 1 | 2416 - 2499 | 84 | 0.935 | Yes 1.2% (about 1) | Yes 6.8% (about 165) | 2.824 | genergy (2.82), gpuls (1.56), nbumps (0.99) | 2: nbumps4, nbumps5 | 0 |
| 2 | 2332 - 2415 | 84 | 0.902 | Yes 2.4% (about 2) | Yes 7.0% (about 163) | 2.341 | genergy (2.34), gpuls (2.09), ghazard (0.68) | 2: nbumps4, nbumps5 | 0 |
| 3 | 2248 - 2331 | 84 | 0.87 | Yes 7.1% (about 6) | Yes 7.0% (about 157) | 1.067 | gpuls (1.07), genergy (1.04), seismic (0.65) | 2: nbumps4, nbumps5 | 0 |
| 4 | 2164 - 2247 | 84 | 0.837 | Yes 3.6% (about 3) | Yes 7.1% (about 154) | 4.267 | gpuls (4.27), seismoacoustic (2.67), genergy (2.37) | 2: nbumps4, nbumps5 | 0 |
| 5 | 2080 - 2163 | 84 | 0.804 | Yes 2.4% (about 2) | Yes 7.3% (about 152) | 3.562 | seismoacoustic (3.56), gpuls (2.38), gdpuls (1.61) | 2: nbumps4, nbumps5 | 0 |
| 6 | 1996 - 2079 | 84 | 0.772 | Yes 2.4% (about 2) | Yes 7.5% (about 150) | 3.364 | gpuls (3.36), genergy (2.61), gdpuls (1.06) | 2: nbumps4, nbumps5 | 0 |
| 7 | 1912 - 1995 | 84 | 0.739 | Yes 3.6% (about 3) | Yes 7.7% (about 147) | 1.641 | gpuls (1.64), genergy (1.49), nbumps (1.16) | 2: nbumps4, nbumps5 | 0 |
| 8 | 1828 - 1911 | 84 | 0.707 | Yes 2.4% (about 2) | Yes 8.0% (about 145) | 1.077 | gpuls (1.08), genergy (0.91), ghazard (0.54) | 2: nbumps4, nbumps5 | 0 |
| 9 | 1744 - 1827 | 84 | 0.674 | Yes 3.6% (about 3) | Yes 8.2% (about 142) | 2.531 | gpuls (2.53), genergy (1.58), seismic (0.54) | 2: nbumps4, nbumps5 | 0 |
| 10 | 1660 - 1743 | 84 | 0.642 | Yes 11.9% (about 10) | Yes 8.0% (about 132) | 2.584 | gpuls (2.58), genergy (2.56), gdpuls (0.79) | 2: nbumps4, nbumps5 | 0.0119 |
| 11 | 1576 - 1659 | 84 | 0.609 | Yes 2.4% (about 2) | Yes 8.3% (about 130) | 1.708 | genergy (1.71), gpuls (1.36), seismic (0.55) | 2: nbumps4, nbumps5 | 0 |
| 12 | 1492 - 1575 | 84 | 0.576 | Yes 7.1% (about 6) | Yes 8.3% (about 124) | 3.771 | seismic (3.77), gpuls (3.67), genergy (3.19) | 2: nbumps4, nbumps5 | 0 |
| 13 | 1408 - 1491 | 84 | 0.544 | Yes 1.2% (about 1) | Yes 8.8% (about 123) | 2.958 | genergy (2.96), gpuls (2.49), seismic (1.86) | 2: nbumps4, nbumps5 | 0 |
| 14 | 1324 - 1407 | 84 | 0.511 | Yes 2.4% (about 2) | Yes 9.2% (about 121) | 6.797 | seismoacoustic (6.80), genergy (4.28), gpuls (3.41) | 2: nbumps4, nbumps5 | 0 |

## Bundle checks

0 error(s), 1 warning(s), 0 info (29 checks run, plus the dataset's own checks).

- **warning** `splits_test_minority_few`: 14 of 15 test fold(s) hold fewer than 10 rows of the rarer class (smallest: 1): ['r0f0', 'r1f0', 'r2f0', 'r3f0', 'r4f0']. (hint: The score of such a fold rests on a handful of rows. Widen the test windows, or accept it when the folds together hold enough positives.)

Accepted on purpose:

- `splits_dimensions_off_protocol`: 15 of the 30 windows an IID split of this size would get: windows of four weeks (84 shifts) fit 15 times within the newest half, so the window length and the 50% training floor stop more; overlapping windows are not used, so each test shift is scored once (Andrej, 2026-11-20).

## Data checks

### Feature summary

<details>
<summary>Show the table (17 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| seismic | category | 0 | 0 | 2 | lack of hazard, low hazard |
| seismoacoustic | category | 0 | 0 | 3 | lack of hazard, low hazard, high hazard |
| shift | category | 0 | 0 | 2 | coal-getting, preparation |
| ghazard | category | 0 | 0 | 3 | lack of hazard, low hazard, high hazard |
| bump_next_shift | category | 0 | 0 | 2 | No, Yes |
| genergy | float64 | 0 | 0 | 2212 | 7400.0, 11230.0, 20160.0, 6790.0, 3610.0, 15300.0, 2960.0, 22710.0, 59210.0, 19… |
| gpuls | float64 | 0 | 0 | 1128 | 19.0, 213.0, 17.0, 46.0, 25.0, 53.0, 112.0, 262.0, 527.0, 402.0 |
| gdenergy | float64 | 0 | 0 | 334 | -14.0, -32.0, -7.0, -10.0, -38.0, -42.0, -31.0, -40.0, -20.0, -21.0 |
| gdpuls | float64 | 0 | 0 | 292 | 0.0, -32.0, -14.0, 2.0, -28.0, 6.0, -42.0, -6.0, -2.0, -40.0 |
| nbumps | float64 | 0 | 0 | 10 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 7.0, 9.0 |
| nbumps2 | float64 | 0 | 0 | 7 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 8.0 |
| nbumps3 | float64 | 0 | 0 | 7 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 7.0 |
| nbumps4 | float64 | 0 | 0 | 4 | 0.0, 1.0, 2.0, 3.0 |
| nbumps5 | float64 | 0 | 0 | 2 | 0.0, 1.0 |
| energy | float64 | 0 | 0 | 242 | 0.0, 4000.0, 3000.0, 2000.0, 300.0, 1000.0, 400.0, 5000.0, 200.0, 600.0 |
| maxenergy | float64 | 0 | 0 | 33 | 0.0, 3000.0, 2000.0, 4000.0, 1000.0, 5000.0, 300.0, 400.0, 6000.0, 20000.0 |
| shift_order | int64 | 0 | 0 | 2578 | 2583, 0, 1, 2, 3, 4, 5, 6, 7, 8 |

</details>

### Target distribution

| bump_next_shift | count | pct |
|---|---|---|
| No | 2408 | 93.41 |
| Yes | 170 | 6.59 |

### Numeric features

<details>
<summary>Show the table (12 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| genergy | 2578 | 90341.2 | 229434 | 100 | 2.59565e+06 |
| gpuls | 2578 | 539.367 | 562.946 | 2 | 4518 |
| gdenergy | 2578 | 12.3929 | 80.3528 | -96 | 1245 |
| gdpuls | 2578 | 4.52133 | 63.2113 | -96 | 838 |
| nbumps | 2578 | 0.861521 | 1.36557 | 0 | 9 |
| nbumps2 | 2578 | 0.394492 | 0.784454 | 0 | 8 |
| nbumps3 | 2578 | 0.393716 | 0.770372 | 0 | 7 |
| nbumps4 | 2578 | 0.0678821 | 0.279364 | 0 | 3 |
| nbumps5 | 2578 | 0.00465477 | 0.0680801 | 0 | 1 |
| energy | 2578 | 4986.85 | 20473.2 | 0 | 402000 |
| maxenergy | 2578 | 4288.81 | 19378.9 | 0 | 400000 |
| shift_order | 2578 | 1292.89 | 746.105 | 0 | 2583 |

</details>

### Categorical features

<details>
<summary>Show the table (12 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| bump_next_shift | 1 | No | 2408 | 93.41 |
| bump_next_shift | 2 | Yes | 170 | 6.59 |
| ghazard | 1 | lack of hazard | 2336 | 90.61 |
| ghazard | 2 | low hazard | 212 | 8.22 |
| ghazard | 3 | high hazard | 30 | 1.16 |
| seismic | 1 | lack of hazard | 1676 | 65.01 |
| seismic | 2 | low hazard | 902 | 34.99 |
| seismoacoustic | 1 | lack of hazard | 1576 | 61.13 |
| seismoacoustic | 2 | low hazard | 954 | 37.01 |
| seismoacoustic | 3 | high hazard | 48 | 1.86 |
| shift | 1 | coal-getting | 1662 | 64.47 |
| shift | 2 | preparation | 916 | 35.53 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-05d3-7fa7-ac96-10c2c1743b3e |
| checksum | v2:8d2724f83c0e5016446916f69fd145a713e58233dfb9fbe7c20fee3fd41381d1 |
| built_at | 2026-12-14T03:08:36+00:00 |
| path | seismic_bumps/01a27286-05d3-7fa7-ac96-10c2c1743b3e |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
