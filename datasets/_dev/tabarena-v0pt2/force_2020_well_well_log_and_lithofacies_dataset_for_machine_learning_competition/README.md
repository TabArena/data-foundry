---
report_format: data-foundry-report-v2
unique_name: force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition
container_format: 2
checksum: v2:3eb05dcd927f860e6694508cc92f23e27eb0ef52f3e5037222eb23840e0963ab
build:
  uuid: 01a2727e-b86e-7cef-a1b0-8e5ebfb0d52b
  checksum: v2:3eb05dcd927f860e6694508cc92f23e27eb0ef52f3e5037222eb23840e0963ab
  built_at: '2026-12-14T03:01:20+00:00'
  path: force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition/01a2727e-b86e-7cef-a1b0-8e5ebfb0d52b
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
  n_rows: 1429591
  n_features: 26
  dtypes:
    category: 4
    float64: 24
  n_test_dataset_rows: null
task:
  target: lithology
  problem_type: multiclass_classification
  metric: cost_matrix
  metric_origin: source
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: lithology
  time_on: null
  group_on: WELL
  group_labels: per_sample
  group_time_on: DEPTH_MD
  grouping:
    prediction_unit: row
    aggregation: null
    context: all_rows
    n_groups: 118
    test_groups_per_fold:
      min: 37
      max: 41
splits:
  n_repeats: 1
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped 3-fold cross-validation by well over all 118 wells (37 to 41 whole
    wells per test fold, one repeat) replaces the competition''s 98 training, 10 open-test
    and 10 blind wells: the organisers found the blind set too small to represent
    the lithologies ("With hindsight we should have chosen a larger blind dataset",
    blog post, p. 3). Test wells have drilled neighbours, as the competition''s held-out
    wells had (14 of its 20 share a licence block with a training well): the median
    distance from a test well to the nearest training well is 8 km and 55-76% share
    a licence block, so the score stands for new wells in explored areas, not frontier
    wells (random forest log loss 0.763 grouped by well, 0.814 by licence block, 1.015
    by quadrant). A split by the wells'' public release date holds out no more than
    a random draw of wells (2026-11-12; random forest on every 5th depth sample, four
    expanding windows against training sides of the same size on the same test wells):
    mean penalty 0.698 and log loss 0.811 forward by release date, 0.674 and 0.802
    with random wells, 0.768 and 0.924 with wells from other quadrants; 62% of the
    forward test wells keep a training well in their licence block (median 10 km to
    the nearest), as random draws do (62%, 9.5 km). Halite (4 wells) and Anhydrite
    (10) are absent from one test fold.'
  n_train:
    min: 931093
    max: 973462
  n_test:
    min: 456129
    max: 498498
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_class_missing: Halite occurs in 4 wells (14,711 rows) and Anhydrite in
      10 (1,807 rows). The grouped folds keep wells whole, and fold r0f2 tests none
      of them; r0f0 and r0f1 test 1 and 3 halite wells and 6 and 4 anhydrite wells,
      and every train side holds both classes. The mean penalty is defined on the
      classes a fold holds.
decisions:
- All 118 wells in one frame, split by well
- 'Basement dropped: one well'
- LAS null values and impossible readings set to missing
---

# force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `lithology`, scored with `cost_matrix` on grouped splits by `WELL`. 1,429,591 rows and 26 features. Source: GitHub (2020).

Built as `01a2727e-b86e-7cef-a1b0-8e5ebfb0d52b` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Which rock type lies at each depth of a newly drilled or a released well, judging from its well logs?

**Use case.** After a well has been drilled and logged, or once it is released to the public, a geologist interprets the rock type along the whole well from its wireline logs, its position and the official stratigraphic picks (the FORCE 2020 competition's task, whose labels cover 118 released wells).

**One row.** One depth sample (every 0.152 m) of one of 118 wells in the Norwegian North Sea.

**Predicted.** The rock type at that depth as interpreted by hand, one of 11 classes such as shale, sandstone or limestone.

**Known at prediction time.** The well's logs at that depth (gamma ray, resistivity, density, neutron, sonic, caliper and others, some missing), the depth and position, drilling data (bit size, mud weight, rate of penetration) and the stratigraphic group and formation; the same well's other depths may be used.

**What the test data stands for.** Whole wells are held out in three folds, so the test data stands for newly drilled or released wells never interpreted.

**Our changes to the source.** We pool the competition's training, open-test and blind wells and split by well across all 118; we drop the interpreter's confidence in the label and the basement class, found in one well only.

> **Use case fit: direct (the rows, features and split mirror the use case).** Everything the model sees is known once a well is logged and released, and a held-out well is a new well; the stratigraphic picks are the national register's (NPD), published for released wells. The known gap: the interpreters also drew on mud logs, completion logs and in-house data the model does not get, which the organisers say caps the reachable accuracy near 80%.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition.md`](../../../../curation/records/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition.md)
- The original source: <https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition/`. To get them:

```text
We download the competition files from the organisers' GitHub repository, pinned to a commit (the data files
are unchanged since they were added on 2020-11-13). The Zenodo record (https://doi.org/10.5281/zenodo.4351156)
archives the same 118 wells as LAS files; we do not use them.

mkdir -p local-data-warehouse/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition
cd local-data-warehouse/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition
BASE=https://raw.githubusercontent.com/bolgebrygg/Force-2020-Machine-Learning-competition/c8d01ee92c1c8e1ecba36f96cca6ea7b689338a1/lithology_competition/data
wget $BASE/train.zip $BASE/leaderboard_test_features.csv $BASE/leaderboard_test_target.csv $BASE/hidden_test.csv

md5: train.zip d935a5161fb47421a07f0a51abfc3d46, leaderboard_test_features.csv b562ce84d315de526e5983bfe85aaf30,
leaderboard_test_target.csv 50d873b9ee892ff5f0d8b8075c474482, hidden_test.csv 1ea8d4310de00f1beb7d5ba7e7006c26.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GitHub: https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition |
| year | 2020 |
| domain | environmental science & climate |
| license | CC BY 4.0 (Zenodo record); the original well logs: NLOD 2.0 |
| data_tags | Non-IID, GroupedTemporal, Spatial, UnseenGroup |
| reference | bormann2020force |
| rows x columns | 1,429,591 x 28 |
| task.target | lithology |
| task.problem_type | multiclass_classification |
| task.metric | cost_matrix |
| task.split_regime | grouped_non_iid |
| task.stratify_on | lithology |
| task.group_on | WELL |
| task.group_labels | per_sample |
| task.group_time_on | DEPTH_MD |

**Metric**

| field | value |
|---|---|
| name | `cost_matrix` (custom; takes label; lower is better) |
| origin | source: the source's metric |
| original | penalty matrix score S = -(1/N) sum_i A[y_true_i, y_pred_i] |
| reference | FORCE 2020 starter notebook, https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition/blob/master/lithology_competition/data/starter_notebook.ipynb |
| definition | mean over depth samples of the competition's penalty A[true, predicted] on hard labels (the competition's score is its negative); 11 x 11 sub-matrix of penalty_matrix.npy after Basement was dropped, symmetric, zero diagonal, order of the starter notebook's lithology_numbers |
| params | {'labels': ['Sandstone', 'Sandstone/Shale', 'Shale', 'Marl', 'Dolomite', 'Limestone', 'Chalk', 'Halite', 'Anhydrite', 'Tuff', 'Coal'], 'matrix': [[0.0, 2.0, 3.5, 3.0, 3.75, 3.5, 3.5, 4.0, 4.0, 2.5, 3.875], [2.0, 0.0, 2.375, 2.75, 4.0, 3.75, 3.75, 3.875, 4.0, 3.0, 3.75], [3.5, 2.375, 0.0, 2.0, 3.5, 3.5, 3.75, 4.0, 4.0, 2.75, 3.25], [3.0, 2.75, 2.0, 0.0, 2.5, 2.0, 2.25, 4.0, 4.0, 3.375, 3.75], [3.75, 4.0, 3.5, 2.5, 0.0, 2.625, 2.875, 3.75, 3.25, 3.0, 4.0], [3.5, 3.75, 3.5, 2.0, 2.625, 0.0, 1.375, 4.0, 3.75, 3.5, 4.0], [3.5, 3.75, 3.75, 2.25, 2.875, 1.375, 0.0, 4.0, 3.75, 3.125, 4.0], [4.0, 3.875, 4.0, 4.0, 3.75, 4.0, 4.0, 0.0, 2.75, 3.75, 3.75], [4.0, 4.0, 4.0, 4.0, 3.25, 3.75, 3.75, 2.75, 0.0, 4.0, 4.0], [2.5, 3.0, 2.75, 3.375, 3.0, 3.5, 3.125, 3.75, 4.0, 0.0, 2.5], [3.875, 3.75, 3.25, 3.75, 4.0, 4.0, 4.0, 3.75, 4.0, 2.5, 0.0]]} |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `WELL`, `GROUP`, `FORMATION`, `lithology`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{bormann2020force,
  author = {Bormann, Peter and Aursand, Peder and Dilib, Fahad and Manral, Surrender and Dischington, Peter},
  title = {{FORCE} 2020 Well well log and lithofacies dataset for machine learning competition},
  year = {2020},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.4351156},
  howpublished = {\url{https://doi.org/10.5281/zenodo.4351156}},
  note = {FORCE 2020 Machine Learning Competition, \url{https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition}}
}
```

</details>

## Sample rows

The first 5 of 1,429,591 rows of the final frame (random rows: the frame is shuffled); 12 of 28 columns, the target first. Cells are cut at 40 characters.

| lithology | WELL | DEPTH_MD | X_LOC | Y_LOC | Z_LOC | GROUP | FORMATION | CALI | RSHA | RMED | RDEP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Shale | 25/5-3 | 1476.83 | 479084 | 6.60546e+06 | -1454.76 | HORDALAND GP. | Grid Fm. | 12.1438 | nan | 0.844066 | 0.833696 |
| Shale | 16/10-3 | 2386.7 | 460443 | 6.45374e+06 | -2346.35 | CROMER KNOLL GP. | Sola Fm. | 8.92856 | 1.48426 | 1.47794 | 1.87302 |
| Shale | 34/3-3 A | 3019.41 | 485334 | 6.8519e+06 | -2848.07 | SHETLAND GP. | Kyrre Fm. | 12.4201 | nan | 1.87896 | 1.977 |
| Shale | 31/3-2 | 651.209 | 536838 | 6.74864e+06 | -626.18 | HORDALAND GP. | nan | nan | nan | 1.56795 | 1.50001 |
| Shale | 34/11-2 S | 2040.23 | 466833 | 6.78824e+06 | -2014.98 | SHETLAND GP. | Jorsalfare Fm. | 17.6425 | nan | 1.28306 | 1.56104 |

## Curation notes

We start with the four files of the FORCE 2020 lithology competition on GitHub: train.zip (98 wells), leaderboard_test_features.csv with leaderboard_test_target.csv (10 open-test wells) and hidden_test.csv (10 blind wells, labels included). Each row is one depth sample (every 0.152 m) of one of 118 wells in the Norwegian North Sea.

- Prediction point: a well has been drilled and logged, and its lithology is interpreted from the wireline logs, the NPD lithostratigraphy (GROUP, FORMATION) and the well position (GitHub readme). Every feature is known then, for every depth of the well.
- We stack the three files (1,429,694 rows), joining the open-test features to their labels row by row after checking that both list the same WELL and DEPTH_MD.
- Grouped cross-validation by well over all 118 wells replaces the competition's 98 / 10 / 10 split, whose blind set the organisers found too small to represent the lithologies (see the splits comment). Neighbouring depths of a well are nearly identical, so a row-random split would let a model recognise the well (a random forest of 150 trees on every 10th depth sample: log loss 0.315 on row-random folds against 0.763 on the grouped folds, 3 folds each).
- We drop FORCE_2020_LITHOFACIES_CONFIDENCE, the interpreter's confidence in the label: it is recorded with the label and is missing for the open-test wells.
- Target: FORCE_2020_LITHOFACIES_LITHOLOGY, mapped to the names of the starter notebook and renamed lithology. We drop the Basement class, whose 103 rows are all in well 16/4-1, so no grouped split can both train and test it; 11 classes remain.
- Proxy missing values: values below -900 in the 20 log curves become missing. They are the LAS null values -999.0, -999.25 and -999.9 (in RXO, SP and ROPA) and interpolation ramps from them (RXO -995.9 and -968.1, ROPA -965.9 and -948.9, DRHO -7,429.3). Z_LOC is not masked: it is the true vertical depth, below -900 m on most rows.
- Impossible values become missing: negative readings of the resistivity, gamma-ray and penetration-rate curves (RMED 7, RXO 131, SGR 39, ROP 52 and ROPA 20 rows; SGR down to -778) and DCAL above 100 inches (2 rows, one of 10,006.8).
- DRHO becomes missing in two wells where it holds another curve: in 36/7-3 it equals RHOB on all 3,474 rows, in 31/4-10 it is a bulk density (median 2.38 g/cm3, 2,208 rows); a density correction is normally within about 0.2 g/cm3. We mask by well, not by a threshold: |DRHO| > 1 would also take 3,339 rows of 28 other wells (median -1.16), unusual bad-hole readings that stay.
- Off-scale wells become missing per curve (Lennart, 2026-10-21): ROP in 25/6-2 (median 17,778 against 0.6-365 in the other 66 wells, 2,925 rows), ROPA in 34/4-10 R (median 0.099 against 10-82; 1/87 of its own ROP, no unit factor), SGR in 34/12-1 and 35/11-15 S (medians 0.012 and 0.020 against 46-106; GR is 5,283 and 3,323 times SGR there, no unit factor) and MUDWEIGHT above 100 (a third scale of about 156: all 1,275 rows of 16/10-2 and 281 of 15/9-14). No training side shares these scales, and the LAS headers give no other unit (ROP m/h, SGR gAPI in every well).
- Interpolated values and spikes otherwise stay ("slightly cleaned up and partially despiked", Zenodo), as do missing curves: only WELL, DEPT and GR are guaranteed (starter notebook).
- WELL (the group of the split), GROUP and FORMATION are categorical. Three rock units appear under two FORMATION codes, ranked as a formation or as a member, never in the same well and always in the same group: Grid Mb. (2 wells) becomes Grid Fm. (15), Skade Mb. (4) Skade Fm. (20) and Ty Mb. (2) Ty Fm. (13), one code per unit (CLEAN-14; Lennart, 2026-10-21).
- Note: GROUP and FORMATION are NPD's lithostratigraphy picks, not the FORCE interpreters' (every top in the Zenodo record's NPD files has Interpreter NPD; the deepest top above each sample reproduces GROUP on 100% and FORMATION on 99.95% of the rows). They are not independent of the label: lithostratigraphic units are defined by their rock, the labels and the NPD tops draw on the same post-well material (completion and mud logs), 14,709 of 14,711 Halite rows lie in the Zechstein group, four formation names state a lithology ("Intra ... Fm. Sst.", "Ran Sst Mb."; 0.66% of the rows), and within 0.76 m (NPD's whole-metre rounding) 65.7% of group and 62.8% of formation boundaries sit on a lithology change, against 23.4% of random samples (4x). The competition gave them as features, so we keep them; without both, a random forest's log loss rises from 0.764 to 0.809 (100 trees, 200k training rows per grouped fold). NPD publishes its picks for released wells, the wells the labels were built for; at the first interpretation of a newly drilled well the interpreter would have the operator's own tops, so the use case names both (USE-9; Lennart, 2026-10-21).
- Note: 34/5-1 A and 34/5-1 S, two wellbores of one well, share 2,273 measured depths but no identical readings and lie 1.5-1.9 km apart at equal measured depth, so the group stays the wellbore, as in the competition; both are in one fold of the shipped splits.
- Note: the task probes show a real signal that the model families spread over: random forest log loss 0.742, untuned LightGBM 0.872, the linear model 0.886, the class shares 1.288 (3 grouped folds). Before the impossible values were masked, untuned LightGBM diverged (2.68) and the probes flagged no_spread.
- Units converted where the data give the factor (CLEAN-21; Lennart, 2026-10-21). The curves of each rig's mud-logging system were joined by name without a unit, and the LAS headers give none for MUDWEIGHT and ROPA (ROP says m/h in every well, also where it is not). ROP is in ft/h in 32/2-1 and 16/10-5 (5,814 rows): the same well's ROPA is 0.31 and 0.30 times ROP there (1/3.28 = 0.305) against 0.83-1.08 in the 26 other wells with both curves, and the per-well ROP medians of 101 and 67 become 31 and 20 m/h, the ROPA medians there, so ROP is multiplied by 0.3048. MUDWEIGHT is on two scales, per-well medians of 0.13-0.17 in 19 wells and 1.08-1.80 in 9; the lower one is a pressure gradient in bar/m, and divided by 0.0980665 (the gradient of 1 g/cm3) its per-well medians become 1.34-1.77 g/cm3, the range of the g/cm3 wells. The unit is inferred from the two clusters, not stated: between 1.5 and 2.5 km the converted wells sit higher (median 1.53 against 1.34 g/cm3), which may be their fields. The rule is per row (below 0.5 is bar/m), so 16/7-4 and 25/3-1, which hold both scales, are converted where needed (225,528 rows in all). After the conversion the 28 wells with MUDWEIGHT have per-well medians of 1.08-1.80 g/cm3.
- Anomaly: the labels are a hand interpretation; the organisers put the reachable accuracy near 80% (repository blog post, p. 9).
- Metric: the competition's penalty matrix scores the hard labels (the spec); the top three teams trained on multiclass log loss (technical retrospective in the repository, p. 3-4).
- No duplicate rows or repeated (WELL, DEPTH_MD) pairs.
- All 118 wells are dated in the national register (the Norwegian Offshore Directorate's factpages: entry,
  completion and release date; 115 released exactly two years after completion, releases from 1969 to 2018).
  The release order was measured as a split and not taken (see the splits comment): wells reach the public
  database one by one, so a new well's released neighbours are already public, and the labels were all
  made once for the 2020 competition (2026-11-12).
- Partial order, left unordered (2026-11-01, CLEAN-14): `GROUP`: the groups stack by geological age, but
  regional equivalents that never occur in the same well (Viking, Tyne and Boknfjord in the Upper Jurassic, for
  example) have no order between them.
- The curves a well carries change with its completion year (Sodir register): shear sonic in 0% of the
  wells completed before 1990, 35% in the 1990s, 82% in the 2000s, 92% in the 2010s; SP and mud weight gone after
  2000. A change in how features are recorded, kept as a note (SPLIT-37 step 4(a), Andrej, 2026-11-18): the newest
  wells, which the use case meets, are logged like the newest training wells. Windows on the release date cost
  little against random wells of the same size (mean penalty 0.698 against 0.674).
- Time basis: UnseenGroup (Andrej, 2026-11-13; `Timeless` before): the use case interprets a well not yet drilled, from its logs, so the split holds out whole wells. The lithology at a depth is a property of the rock, and the wells reach the public one by one, not in waves: a split by release date holds out no more than random wells (the splits comment). It cannot test wells logged with later tools or in parts of the North Sea the 118 wells do not cover.

## Splits

Repeated 3-fold cross-validation keeping each group of `WELL` whole (shuffled group k-fold, a new draw per repeat), stratified on `lithology`: 1 repeat(s) x 3 folds, 3 splits, the repeats set by the 1,429,591 rows (SPLIT-33).

Grouped 3-fold cross-validation by well over all 118 wells (37 to 41 whole wells per test fold, one repeat) replaces the competition's 98 training, 10 open-test and 10 blind wells: the organisers found the blind set too small to represent the lithologies ("With hindsight we should have chosen a larger blind dataset", blog post, p. 3). Test wells have drilled neighbours, as the competition's held-out wells had (14 of its 20 share a licence block with a training well): the median distance from a test well to the nearest training well is 8 km and 55-76% share a licence block, so the score stands for new wells in explored areas, not frontier wells (random forest log loss 0.763 grouped by well, 0.814 by licence block, 1.015 by quadrant). A split by the wells' public release date holds out no more than a random draw of wells (2026-11-12; random forest on every 5th depth sample, four expanding windows against training sides of the same size on the same test wells): mean penalty 0.698 and log loss 0.811 forward by release date, 0.674 and 0.802 with random wells, 0.768 and 0.924 with wells from other quadrants; 62% of the forward test wells keep a training well in their licence block (median 10 km to the nearest), as random draws do (62%, 9.5 km). Halite (4 wells) and Anhydrite (10) are absent from one test fold.

1 repeat(s) x 3 fold(s) with seed 4267; train 931,093 to 973,462 rows, test 456,129 to 498,498 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 973462 | 456129 |
| 0 | 1 | 954627 | 474964 |
| 0 | 2 | 931093 | 498498 |

## Group structure

One group is a wellbore (WELL, 118 in the Norwegian North Sea); its rows are the depth samples of its logs, which DEPTH_MD orders (`time_on`: the order inside a well, for a method that reads the neighbouring depths; it does not change the split, and the dataset ships no window features). The use case is to interpret the lithology of a newly drilled or a released well from its logs, and the organisers held out whole wells: "We held out 10 wells where we only provided the logs (test dataset) and 10 wells that were not provided at all to the contestants" (blog post in the repository, p. 3). Each depth sample is one prediction, scored per sample as in the competition. The whole log of a new well is known when it is interpreted, so a model may use the well's other depths: the starter notebook keeps WELL "so the data can be separated per well. This will be necessary for any 'windowed' approaches where we use non-local information in the ML features".

| field | value |
|---|---|
| group column | `WELL` |
| labels | per_sample |
| order inside a group | `DEPTH_MD` |
| prediction unit | row |
| known about a group when predicting | all_rows |

| statistic | value |
|---|---|
| groups | 118 |
| rows per group (min / median / max) | 1,734 / 12,100.5 / 25,131 |
| largest group | 1.8% of the rows |
| test groups per fold | 37 to 41 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 96.2% of the rows (chance: 1.1%) |
| label variance explained by the group | 0.10 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. All 118 wells in one frame, split by well

The competition's split is 98 training, 10 open-test and 10 blind wells; the organisers found the 10 blind wells too few to represent the lithologies. Grouped 3-fold cross-validation over all wells tests about 39 wells per fold.

| file | rows | wells |
|---|---|---|
| train | 1170511 | 98 |
| open_test | 136786 | 10 |
| hidden_test | 122397 | 10 |

### 2. Basement dropped: one well

A class that occurs in a single well cannot be in the train and the test side of a grouped split. All other classes occur in at least 4 wells.

| lithology | rows | wells |
|---|---|---|
| Shale | 876605 | 118 |
| Sandstone | 207030 | 118 |
| Sandstone/Shale | 180296 | 117 |
| Limestone | 69492 | 114 |
| Marl | 41031 | 92 |
| Tuff | 17431 | 67 |
| Halite | 14711 | 4 |
| Chalk | 14043 | 15 |
| Coal | 4754 | 63 |
| Dolomite | 2391 | 47 |
| Anhydrite | 1807 | 10 |
| Basement | 103 | 1 |

### 3. LAS null values and impossible readings set to missing

Values below -900 are the LAS null values -999.0, -999.25 and -999.9 (stored as float32) or interpolation ramps from them. Resistivity, gamma ray and penetration rate cannot be negative, a differential caliper above 100 inches is impossible, and DRHO holds a bulk density in 36/7-3 and 31/4-10. ROP, ROPA and SGR in single wells and MUDWEIGHT above 100 are on a scale no other well shares. Rows masked per curve and reason (Basement rows dropped):

| index | below -900 (LAS null or ramp) | negative | DCAL above 100 | DRHO holds a density | off-scale well |
|---|---|---|---|---|---|
| RMED | 0 | 7 | 0 | 0 | 0 |
| SGR | 0 | 39 | 0 | 0 | 8716 |
| SP | 402 | 0 | 0 | 0 | 0 |
| ROP | 0 | 52 | 0 | 0 | 2925 |
| DCAL | 0 | 0 | 2 | 0 | 0 |
| DRHO | 1 | 0 | 0 | 5682 | 0 |
| MUDWEIGHT | 0 | 0 | 0 | 0 | 1556 |
| ROPA | 26 | 18 | 0 | 0 | 3880 |
| RXO | 34483 | 129 | 0 | 0 | 0 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_class_missing`: Halite occurs in 4 wells (14,711 rows) and Anhydrite in 10 (1,807 rows). The grouped folds keep wells whole, and fold r0f2 tests none of them; r0f0 and r0f1 test 1 and 3 halite wells and 6 and 4 anhydrite wells, and every train side holds both classes. The mean penalty is defined on the classes a fold holds.

## Data checks

### Feature summary

<details>
<summary>Show the table (28 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| FORMATION | category | 152217 | 10.65 | 67 | Utsira Fm., Kyrre Fm., Lista Fm., Heather Fm., Skade Fm., Grid Fm., Statfjord F… |
| GROUP | category | 1278 | 0.09 | 14 | HORDALAND GP., SHETLAND GP., ROGALAND GP., VIKING GP., DUNLIN GP., NORDLAND GP.… |
| WELL | category | 0 | 0 | 118 | 34/10-16 R, 25/2-7, 29/3-1, 29/6-1, 25/7-2, 34/2-4, 25/4-5, 34/11-2 S, 35/11-6,… |
| lithology | category | 0 | 0 | 11 | Shale, Sandstone, Sandstone/Shale, Limestone, Marl, Tuff, Halite, Chalk, Coal, … |
| SGR | float64 | 1.36785e+06 | 95.68 | 61491 | 60.031, 65.1634, 89.6772, 69.632, 83.8457, 161.4161, 85.7195, 11.1882, 61.593, … |
| RMIC | float64 | 1.22693e+06 | 85.82 | 201811 | 1.5, 2000.0, 0.204, 7.136, 0.315, 4.715, 2.6636, 1.6387, 1.56, 0.5365 |
| DTS | float64 | 1.13889e+06 | 79.67 | 286788 | 172.0, 176.0, 168.0, 184.0, 194.6611, 152.0368, 216.8315, 192.6964, 339.1577, 1… |
| ROPA | float64 | 1.12118e+06 | 78.43 | 299347 | 16.4, 5.0, 3.49, 14.3, 15.4, 14.7, 16.3, 51.1, 14.8, 15.8 |
| RXO | float64 | 1.09803e+06 | 76.81 | 327714 | 2000.0, 15.648, 0.571, 0.17, 1.381, 2.354, 3.135, 8.813, 11.367, 0.738 |
| MUDWEIGHT | float64 | 1.09483e+06 | 76.58 | 284 | 1.5518, 1.5885, 1.5274, 1.4663, 1.6496, 1.393, 1.3807, 1.5151, 1.4296, 1.1983 |
| DCAL | float64 | 1.07424e+06 | 75.14 | 319106 | -0.25, 1.5, 0.156, -0.0938, 0.356, 0.832, 0.453, 0.1641, 0.297, 0.2578 |
| ROP | float64 | 738134 | 51.63 | 598200 | 183.0769, 169.2308, 30.0, 0.6, 20.0, 62.5, 50.0, 194.0298, 386.3636, 45.508 |
| RSHA | float64 | 734161 | 51.35 | 682498 | 0.2, 2000.0, 0.5708, 1999.8, 0.2024, 0.1943, 1.3809, 2.3535, 3.1348, 8.813 |
| BS | float64 | 605576 | 42.36 | 176 | 12.25, 8.5, 17.5, 8.375, 14.75, 12.5, 6.0, 9.875, 26.0, 9.87 |
| PEF | float64 | 543957 | 38.05 | 861960 | 3.7441, 4.4258, 6.16, 5.6809, 0.1, 1.0557, 4.9707, 4.0669, 6.9804, 4.1457 |
| NPHI | float64 | 463682 | 32.43 | 926790 | 0.31, 0.34, 0.4, 0.38, 0.32, 0.39, 0.36, 0.3, 0.37, 0.41 |
| SP | float64 | 452497 | 31.65 | 937347 | 0.0, 179.986, -400.0, 18.2, 14.0, -14.8, 22.63, 44.5, 47.0, 17.075 |
| DRHO | float64 | 223697 | 15.65 | 1.14136e+06 | 0.0, -0.002, -0.001, -0.004, 0.001, 0.002, 0.004, 0.005, -0.006, -0.003 |
| RHOB | float64 | 187748 | 13.13 | 1.04175e+06 | 2.5568, 1.853, 1.852, 1.95, 2.041, 2.043, 2.0391, 2.5781, 2.0371, 2.061 |
| CALI | float64 | 96957 | 6.78 | 1.0535e+06 | 12.0, 8.4297, 12.1953, 8.25, 8.2734, 8.6797, 8.4648, 17.3906, 17.5313, 19.0 |
| DTC | float64 | 85782 | 6 | 1.25219e+06 | 160.2191, 38.2344, 69.0, 147.7926, 142.8057, 69.4, 86.7303, 154.1539, 76.9273, … |
| RMED | float64 | 49401 | 3.46 | 1.34229e+06 | 1950.0, 0.2, 5.7578, 0.2185, 0.2119, 1.82, 1.9546, 0.585, 0.708, 2.0 |
| RDEP | float64 | 11085 | 0.78 | 1.37838e+06 | 0.75, 0.8268, 0.7012, 1.1462, 0.8057, 0.938, 1.3574, 0.6564, 0.822, 0.777 |
| X_LOC | float64 | 10845 | 0.76 | 219874 | 454469.5312, 520153.1875, 437780.3438, 515574.4375, 475895.8438, 455758.2812, 4… |
| Y_LOC | float64 | 10845 | 0.76 | 23191 | 6603730.0, 6452287.5, 6791573.5, 6495507.0, 6593126.5, 6560993.0, 6773610.0, 65… |
| Z_LOC | float64 | 10845 | 0.76 | 1.3705e+06 | -2469.2126, -1282.442, -3687.2102, -2583.4355, -1800.1747, -1984.5592, -2566.43… |
| DEPTH_MD | float64 | 0 | 0 | 1.38714e+06 | 958.584, 906.448, 1368.376, 1290.248, 1815.56, 1114.688, 620.08, 1173.968, 864.… |
| GR | float64 | 0 | 0 | 1.37604e+06 | 55.1676, 70.3098, 80.3497, 78.6622, 104.9291, 81.7881, 94.4005, 45.7408, 91.771… |

</details>

### Target distribution

<details>
<summary>Show the table (11 rows)</summary>

| lithology | count | pct |
|---|---|---|
| Shale | 876605 | 61.32 |
| Sandstone | 207030 | 14.48 |
| Sandstone/Shale | 180296 | 12.61 |
| Limestone | 69492 | 4.86 |
| Marl | 41031 | 2.87 |
| Tuff | 17431 | 1.22 |
| Halite | 14711 | 1.03 |
| Chalk | 14043 | 0.98 |
| Coal | 4754 | 0.33 |
| Dolomite | 2391 | 0.17 |
| Anhydrite | 1807 | 0.13 |

</details>

### Numeric features

<details>
<summary>Show the table (24 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| DEPTH_MD | 142959 | 2213.84 | 992.202 | 138.214 | 5434.66 |
| X_LOC | 141861 | 484788 | 35280.1 | 423238 | 572633 |
| Y_LOC | 141861 | 6.68088e+06 | 131290 | 6.40664e+06 | 6.85666e+06 |
| Z_LOC | 141861 | -2164.43 | 958.507 | -5393.62 | -113.214 |
| CALI | 133115 | 13.0946 | 3.70272 | 2.344 | 28.279 |
| RSHA | 69344 | 10.884 | 102.932 | 0.0001 | 2046.36 |
| RMED | 138017 | 4.71921 | 50.6392 | 0.0450603 | 1950 |
| RDEP | 141830 | 11.1276 | 107.263 | 0.0409401 | 1999.84 |
| RHOB | 124107 | 2.29279 | 0.249027 | 0.791735 | 3.26204 |
| GR | 142959 | 70.4664 | 34.221 | 0.514754 | 865.501 |
| SGR | 6286 | 74.5369 | 33.808 | 9.97597 | 891.336 |
| NPHI | 96535 | 0.328278 | 0.129084 | -0.0156121 | 0.993587 |
| PEF | 88398 | 6.26289 | 10.3911 | 0.1 | 360.854 |
| DTC | 134434 | 112.564 | 29.8057 | 7.96786 | 305.903 |
| SP | 97808 | 57.5631 | 71.3663 | -400 | 525.97 |
| BS | 82180 | 11.7916 | 3.15083 | 6 | 26 |
| ROP | 68804 | 33.1113 | 86.808 | 0 | 2771.34 |
| DTS | 28953 | 209.978 | 78.323 | 80.7244 | 676.578 |
| DCAL | 35304 | 0.806404 | 1.58216 | -11.7413 | 14.4194 |
| DRHO | 120658 | 0.00784388 | 0.0878457 | -2.82726 | 1.94756 |
| MUDWEIGHT | 33080 | 1.46814 | 0.252247 | 0.599132 | 3.66567 |
| RMIC | 20190 | 6.91389 | 63.107 | 0.0586104 | 2841.07 |
| ROPA | 30807 | 26.2823 | 24.011 | 0.597691 | 732.237 |
| RXO | 32954 | 13.0063 | 124.992 | 0.0026843 | 2027.53 |

</details>

### Categorical features

<details>
<summary>Show the table (20 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| FORMATION | 1 | Utsira Fm. | 20702 | 14.48 |
| FORMATION | 2 | &lt;NA> | 15327 | 10.72 |
| FORMATION | 3 | Kyrre Fm. | 13197 | 9.23 |
| FORMATION | 4 | Lista Fm. | 8332 | 5.83 |
| FORMATION | 5 | Heather Fm. | 7424 | 5.19 |
| GROUP | 1 | HORDALAND GP. | 34786 | 24.33 |
| GROUP | 2 | SHETLAND GP. | 30751 | 21.51 |
| GROUP | 3 | ROGALAND GP. | 15715 | 10.99 |
| GROUP | 4 | VIKING GP. | 15421 | 10.79 |
| GROUP | 5 | DUNLIN GP. | 14043 | 9.82 |
| WELL | 1 | 34/10-16 R | 2540 | 1.78 |
| WELL | 2 | 25/2-7 | 2524 | 1.77 |
| WELL | 3 | 29/3-1 | 2500 | 1.75 |
| WELL | 4 | 29/6-1 | 2441 | 1.71 |
| WELL | 5 | 25/7-2 | 2382 | 1.67 |
| lithology | 1 | Shale | 87457 | 61.18 |
| lithology | 2 | Sandstone | 20726 | 14.5 |
| lithology | 3 | Sandstone/Shale | 18091 | 12.65 |
| lithology | 4 | Limestone | 7073 | 4.95 |
| lithology | 5 | Marl | 4133 | 2.89 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727e-b86e-7cef-a1b0-8e5ebfb0d52b |
| checksum | v2:3eb05dcd927f860e6694508cc92f23e27eb0ef52f3e5037222eb23840e0963ab |
| built_at | 2026-12-14T03:01:20+00:00 |
| path | force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition/01a2727e-b86e-7cef-a1b0-8e5ebfb0d52b |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
