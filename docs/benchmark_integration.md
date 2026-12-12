# Benchmark guide

This page is for whoever runs methods on Data Foundry datasets: a benchmark harness, or a study of your own. It
covers the task a dataset becomes, what each call hands out, and the rules a harness has to keep.

The short version: get a `Task`, and use only what it gives you.

```python
from data_foundry.examples import load_toy_container
from data_foundry.task import Predictions, Task

task = Task.from_container(load_toy_container(format_version=2))
for facts in task.spec.split_facts:
    split = task.split(facts.repeat, facts.fold)
    train, test = split.train(), split.test()
    model.fit(train.X, train.y, sample_weight=train.sample_weight)
    scores = split.score(Predictions(model.predict(test.X), kind=task.info.metric.prediction, index=test.X.index))
    scores.test_error  # lower is better, 0 at the metric's best value
```

[`examples/run_a_task.py`](../examples/run_a_task.py) is this loop as a script,
[`examples/benchmark_task.py`](../examples/benchmark_task.py) adds the row budget and the encodings of dates and
text, [`examples/task_from_a_frame.py`](../examples/task_from_a_frame.py) makes a task of your own data, and
[`examples/task_and_release.py`](../examples/task_and_release.py) runs the tasks of a release from a mirror.

## Install

| Install | What it gives |
|---|---|
| `pip install data-foundry` | tasks, releases, containers and collections, the outer splits and the row budget |
| `pip install "data-foundry[benchmark]"` | also scoring: scikit-learn (within the pin of `build`) and scipy, imported when a metric is computed |
| `pip install "data-foundry[encodings]"` | skrub's date encoding and the e5 text embeddings (pulls in torch) |
| `pip install "data-foundry[build]"` | building datasets from their definitions, and RDKit for the SMILES encodings |

A harness needs the core install plus `benchmark`. The consumer modules (`data_foundry.task`, `release`, `metrics`,
`sampling`, `special`, `encodings`, `curation_container`) import nothing of the build side; a test guards it.

## Get a task

A `Task` is a `TaskSpec` (`task.json`: the task's identity, the part a method may see and the size of every outer
split) plus lazy access to the rows. It comes from three places, and all three go through the same code:

```python
from data_foundry.task import Task

task = Task.load("fremtpl2", release="MyBenchmark@2026.12.0")  # a dataset of a release
task = Task.from_container(container)                          # a built container, format 1 or 2
task = Task.from_frame(df, target="churned", metric="roc_auc", splits=splits, group="customer_id")  # your own data
```

A container comes from a collection (`BEYOND_ARENA.get_dataset(name)`, downloaded once into
`~/.cache/data_foundry/<collection>/` or `$DATA_FOUNDRY_CACHE`), from a folder (`CuratedContainer.load(path)`), or
from the package: `load_toy_container()` is a format-1 toy (binary classification, IID folds) and
`load_toy_container(format_version=2)` a format-2 one (claims per year insured, grouped by customer, a weight that
is both a scoring column and the training weight, an ordered category). Both need no network.

`Task.from_container` and `Task.from_frame` write the task's files to a folder (`path=`, by default
`<cache>/tasks/<name>/<task_fp>/`) and open them like a released task, so the same data gives the same folder.
`Task.from_frame` takes a frame whose columns are named by unique strings and whose rows all have a label, and a
task name that is one path segment. The splits are a list of `(train, test)` row positions or
`{repeat: {fold: (train, test)}}`. The columns that are no features are declared by their role (the fields of
`ColumnRoles`: `group`, `time`, `sample_weight`, ...). What a container states about its columns beyond the dtypes,
a frame states with two options: `special_features` (the `data_foundry.schema.SpecialFeature` records of a SMILES
column or of the columns of a spectrum) and `group_context` (what a model may use about a row's group when it
predicts the row).

A work item names a task by a `TaskRef` (`task.ref`), and a worker turns it back into the task and one split with
`open_split(ref, repeat, fold)`.

## One split

| Call | Reads | Gives |
|---|---|---|
| `split.train_index()` | the labels and role columns of the train side, no feature | `TrainIndex`: `y`, `groups`, `time`, `units`, `sampling_unit`, `sample_weight` and `default_rows`, the sample Data Foundry drew for the row budget (every row without one) |
| `split.train(rows)` | the rows a sampler chose, at most `row_budget.train` | `TrainData`: `X` (features and nothing else), `y`, `sample_weight`, `validation_weight`, `groups` (one key for several group columns), `time`, `units`, `entities` and `scorer`, the task metric bound to these rows |
| `split.test()` | the features and role keys of the test rows | `TestData`: `X`, `groups`, `units`, and `time` when it dates the features (a time that dates the label is not known when a row is predicted) |
| `split.score(final, raw=None)` | the test labels and scoring columns; nothing else reads them | `Scores`: `test_error` and `test_error_raw`, lower is better, with the `score_fp` they were computed under |
| `split.test_index()` | the group and unit keys of the test side, no label and no feature | `TestIndex`: `rows`, `groups`, `units` and `sampling_unit`, for a study that predicts a sample of the test side: `split.test(rows)` and `split.score(final, rows=rows)` take the positions it draws. A benchmark predicts every test row |
| `split.reference()` | the target, the role columns and the scoring columns of both sides, without a feature; no run calls it | `SplitReference`: `score(final, raw=None)` like the split, `train_rows(positions)` (the labels, weights and scorer of stored fit rows), and `write(path)` / `SplitReference.read(path)` for one Parquet file next to stored results |


Every row identifier is a row position in the task's frame: the index of `X`, `y` and the role Series, the index of
`Predictions`, and the rows a scorer is bound to. Positions into a row set are plain positions:
`TrainIndex.default_rows` and the argument of `split.train` count into the train side, the `rows` of `split.test`
and `split.score` into the test side, and `train.take(rows)` and `train.without(rows)` into the train data.

## What a method may see

`task.info` (`TaskInfo`) is the part of a task a method may read. It names no dataset and no build, so a wrapper
cannot branch on them.

| Field | What it is |
|---|---|
| `problem_type`, `classes`, `target` | `binary`, `multiclass` or `regression`; the sorted classes, the column order of class probabilities (`None` for regression); the target column |
| `metric` | the metric spec: name, kind, the prediction it takes (`proba`, `label` or `value`), params, inputs, origin and reference |
| `column_roles` | the columns that are no features, by role: group, time (with its unit and the gap of the outer splits), unit, entity, training weight and validation weight |
| `feature_kinds`, `features`, `columns(kind)` | every feature column with its kind: `numeric`, `categorical`, `text`, `datetime` or `other` by dtype, `smiles` or `spectrum` for the columns of a special feature |
| `special` | the features that need an encoding by kind: a SMILES column, the columns of a spectrum with its technique, state and axis |
| `outer` | how the task is tested: `iid`, `grouped` or `temporal`, with its repeats, folds, test share and horizon |
| `row_budget`, `train_sampling` | the most rows a fit and a test side hold, and how a train side is sampled down to it |
| `grouping_context` | what a model may use about a row's group when it predicts the row: `none` (the row), `all_rows` or `past_rows` |

`task.spec.split_facts` lists the outer splits with their sizes (`repeat`, `fold`, `n_train`, `n_test`, the groups
and the class counts), read from `task.json` without a data file.

## Rows and the row budget

Run the shipped outer splits. Never re-split or shuffle them: they encode how the task is tested (IID, grouped,
temporal). A fit and its predictions read only the train rows of the split and each test row's own features: no step
may use other test rows, nor rows of the frame outside the split, which for a temporal window inside the history
are the rows after it (a unit's later row can give its label away).

A task with a row budget (`info.row_budget`) caps its test sides and keeps every row a train side may use.
`split.train_index()` reads the labels and role columns of the train side, without a feature, and its
`default_rows` is the sample a fit uses: at most `row_budget.train` rows, drawn by the sampler the task records
(`info.train_sampling`: for a temporal side the newest year, extended back in time until it holds that many rows,
then sampled at random; whole groups of a grouped side; stratified rows otherwise). The sample is deterministic.
`split.train()` without an argument takes it. A method that picks its own rows draws them from the train index,
keeps the unit `train_sampling` names whole, and hands them to `split.train(rows)`, which takes at most
`row_budget.train` rows. The budget is a hard cap, inner validation included, and is read from the task, never
assumed.

A numeric time column carries its calendar in `info.column_roles.time_unit`: a column that counts weeks has 52
values in its newest year.

## Inputs and special features

Build the model input from `train.X` and `test.X`, for every pipeline. `X` holds the feature columns and nothing
else: no target, no group column, no scoring column (a metric input such as an era or a weight), no unit of a unit
weight, and no time column that dates the label (the moment the label became known, after the prediction point).
A time column of the prediction point is a feature and also arrives as `train.time`.

Features come in several kinds (`info.columns(kind)`): numeric, categorical, ordinal (an ordered categorical, whose
order a model should get, for example as its codes), `datetime` and `text`. Pick a model that takes mixed dtypes, or
encode them; `data_foundry.encodings` has the recommended encodings of dates and text.

The columns of a special feature (`info.special`) are in `X` as stored: a SMILES as text, a spectrum as its numeric
columns. A SMILES must not reach a model as text: leave the column out (`info.columns("smiles")`) or encode it by
kind. `data_foundry.special.encode_special_feature(frame, feature)` applies the recommended encoding to the special
feature record of a container (`container.task_metadata.special_features`; RDKit for a SMILES).

## Inner validation

An inner validation split (early stopping, tuning, ensembling) follows the outer one, and the train data carries
what that takes:

- `train.groups`: each row's group, one key for several group columns. Whole groups go on one side.
- `train.time`: the time of a temporal task, or the order inside a group. The newest rows are held out, with the
  gap of the outer splits (`info.column_roles.gap`, `gap_unit`) left out between the two sides;
  `shift_time(times, at, by, unit, time_unit=...)` moves a time value by a gap, in distinct time values (`steps`) or
  calendar units.
- `train.units`: each row's scored unit, for a task that scores units. A unit's rows go on one side.
- `train.entities`: each row's entity key, when the outer splits keep test entities out of train.

`train.take(rows)` and `train.without(rows)` are the two sides as train data, and each side's `scorer` is the task
metric bound to its rows (`train.scorer.on(rows)` binds it to any row positions), so a validation error is computed
as the test error is. `train.validation_weight` is the metric's row weight: weight every validation loss by it, so
a model selects and stops on what the test score counts.

## Weights

A task may declare a training weight (`train.sample_weight`, for example the years insured behind a claim rate):
fit every model with it as the row weight. It is never a feature, and its test-row values are for the scorer only
(they are the realized exposure, which a model does not have when it predicts).

`train.validation_weight` is the training weight when there is one, or a unit weight that counts each unit once. A
unit weight is never a training weight.

## Predictions, scores and errors

`split.score(final, raw=None)` scores by the task's metric and is the only reader of the test labels. Predictions
are a `Predictions(values, kind, index)` and follow `info.metric.prediction`:

- `proba`: an array with one column per class in the order of `info.classes` (the sorted classes, scikit-learn's
  `classes_` for a model that saw every class), also for an ordered target, whose declared order is type information
  only. The columns are read by position, so `Predictions` refuses a DataFrame of probabilities;
  `proba[list(info.classes)].to_numpy()` orders one by name.
- `label`: predicted classes.
- `value`: numbers on the scale the target ships on. A target shipped on a modelling scale (`target_transform`
  `log`, `log1p`, `log10`) is scored after the inverse of both the truth and the predictions.

The scorer takes the metric's input columns (a group, an order, a weight) from the scored rows, floors the
predictions of a deviance at its `min_prediction`, and aggregates the row predictions of a task scored per group.

`Scores` holds `test_error` (the final predictions, after calibration and a decision rule) and `test_error_raw`
(the model's raw output), the number of scored units, a hash of the test labels and the `score_fp` they were
computed under. An error is the distance to the metric's best value: lower is better and 0 is the best. The optimum
per metric is in the registry (`data_foundry.metrics.METRICS[name].optimum_for(params)`):

| Optimum | Metrics |
|---|---|
| 1 | the AUCs, average precision, accuracy, balanced accuracy, F1, precision, recall, MCC, r2, the correlations, the normalized Ginis, `gini_top_capture`, `precision_at_k`, `average_precision_at_k`, `mean_group_top_k_overlap`, `hierarchical_balanced_accuracy`, `gini_stability`, `normalized_early_detection_utility` |
| 0 | the losses and deviances (log loss, RMSE, MAE, MSE, RMSLE, MAPE, the Poisson and Tweedie deviances), `rmspe`, `mean_group_normalized_rmse`, `par_k` |
| from the params | `cost_matrix`: the smallest cost of its matrix |
| none | `net_revenue_at_cost`, `ordered_lorenz_gini`: their best value changes with the scored rows |


A metric without a fixed optimum is held against the score of the true target on the scored rows, the best any
prediction reaches there.

A score is NaN where the metric is undefined on the rows (one class in a split for an AUC). The build checks refuse
shipped splits where the declared metric is undefined, so a NaN on a shipped split means the harness scored other
rows. `data_foundry.metrics.rank_only(spec)` says whether a metric reads the predictions only through their order
(the binary AUC, average precision, the Ginis), so a caller can skip a calibration such a metric cannot see.

`split.reference()` is the labels and role columns of one split as a file (`SplitReference`): stored predictions
are scored against it later, without the container.

## Fingerprints

A task has four fingerprints: `data` (features and target), `splits` (the row table, the row budget and its
sampling), `fit` (what a fit sees besides: the role columns and their values, the metric's name, the outer split,
the root seed) and `score` (what only the scorer reads: the metric's parameters and inputs, the scoring columns,
the aggregation). `fit_key` joins the first three and names records and prediction files; `task_fp` adds `score`,
so a metric fix re-scores stored predictions without a refit. Descriptive metadata is in none of them and lives in
`about.json`. `task.check()` recomputes all four from the files.

## Releases and stores

A release is one manifest that pins every dataset by uuid, fingerprints and the sha256 of its four files
(`data.parquet`, `rows.parquet`, `task.json`, `container.json`). The manifest has one byte form, and its sha256 is
the release's identity in every store:

```python
from data_foundry.release import build_release, get_release
from data_foundry.task import TaskRef, open_split

build_release("MyBenchmark@2026.12.0", containers, "/data/store")  # built containers, or task sources
release = get_release("MyBenchmark@2026.12.0", store="/data/store")
specs = release.tasks()                                          # every task.json, no data file
release.mirror("/shared/run_17/release", datasets=["fremtpl2"])  # before the workers start

task, split = open_split(TaskRef("fremtpl2", release=release.manifest.release), 0, 0, store="/shared/run_17/release")
```

A store is a Hugging Face repo (`hf://<org>/<repo>`, read at the commit the manifest names) or a folder of blobs
named by their sha256. A folder is read in place, so a worker that opens a split from the run's mirror downloads
and copies nothing; `DATA_FOUNDRY_RELEASE_STORE` names the store for calls that pass none. A file that is not the
pinned one is refused: small files on every read, every file when it is copied and in `release.verify()`.
`write_catalog` generates the catalog tables of a release (one row per task and per split) from the task specs.

## The container view (older interface)

`container.task()` returns a frozen `BenchmarkTask`, the view of a loaded container that predates `Task`. It reads
both container formats and stays until its callers have moved; new code uses `Task`. The scripts written against it
are in [`examples/legacy/`](../examples/legacy).

```python
task = load_toy_container(format_version=2).task()
for fold in task.folds():
    model.fit(task.X(fold.train), task.y(fold.train), sample_weight=task.train_weight(fold.train))
    score = task.score(task.y(fold.test), model.predict(task.X(fold.test)), fold.test)
    error = task.error(score)  # lower is better, 0 at the metric's best value; raises for a metric without an optimum
```

<details>
<summary>The fields and methods of the view</summary>

| Field | What it is |
|---|---|
| `name`, `format_version`, `target`, `problem_type` | the dataset, its container format (1 or 2), the target column and the problem type |
| `classes` | the sorted classes: the column order of `predict_proba` the scorer reads; `None` for regression |
| `features` | every model input, the columns of the special features included |
| `needs_encoding` | the feature columns whose raw values are no model input (a SMILES string); `X()` leaves them out by default |
| `regime` | `iid`, `grouped` or `temporal`: what the folds and an inner validation split follow |
| `split_columns` | the columns an inner validation split reads (group, time, unit), as a flat list |
| `split_roles` | the role of each: `SplitRoles(group, time, gap, gap_unit, unit)` |
| `special_features` | inputs that need an encoding by kind (a SMILES column, a spectrum's group of columns) |
| `metric`, `greater_is_better`, `optimum` | the metric spec, its direction and its best value |
| `grouping` | how a grouped task is used (`data_foundry.schema.Grouping`, as `container.grouping`), or `None` |
| `sample_weight`, `validation_weight`, `unit_column` | the training weight, the validation weight, the unit of a unit weight |
| `row_budget`, `time_unit` | the most rows a fit may use (`_1m` versions), the calendar of a numeric time column |


Its methods take row positions in `container.dataset`:

| Method | Returns |
|---|---|
| `folds(budget=True)` | every outer split as a `Fold(repeat, fold, train, test, train_side)`; read-only arrays, each train sample drawn once per task |
| `X(rows, special="drop")`, `y(rows)` | the inputs and the target of the rows, indexed by their positions |
| `validation_split(rows, fraction=0.2)` | the default inner validation split of the rows, `(fit, validation)`, cut by `split_roles` |
| `train_weight(rows)`, `validation_weights(rows)` | the weights as floats, or `None` |
| `score(y_true, y_pred, rows)` | the metric on the rows |
| `error(score)` | the distance to the optimum, 0 at best |
| `to_dict()` | the fields above as JSON-able data, with `task_view_version` and `data_foundry_version` |


`X(rows, special=...)` takes the special features by a mode: `"drop"` (default) leaves out a SMILES and keeps a
spectrum's numeric columns, `"encode"` gives every special feature in its recommended encoding, `"raw"` every
column as stored. `task.score` reads class probabilities in the order of `task.classes`, or by name from a
DataFrame whose columns are the class names; without `rows`, a pandas `y_true` gives the rows by its index.

</details>

A format-2 container saves `to_dict()` of the view next to its metadata as `benchmark_task.json`. The file is
derived from the metadata and is not part of the checksum; `verify_saved_container` flags one that differs or is
missing. Code that reads the container files without Data Foundry takes the feature list from it
([`examples/read_metric_without_data_foundry.py`](../examples/read_metric_without_data_foundry.py)).

`container.format_version` is 2 for a container built by a `dataset.py` definition and 1 for the shipped BeyondArena
containers. `Task.from_container` and the container view read both:

| | Format 1 (BeyondArena) | Format 2 (every `dataset.py` definition) |
|---|---|---|
| metric | `objective_metric_name` (`roc_auc`, `log_loss`, `rmse`), turned into a spec | `objective_metric`, the full spec |
| grouping | `None`; the group column is in `split_roles.group` | `Grouping`: prediction unit, aggregation, context |
| weights, special features, scoring columns | none | as declared |
| row budget | none | `_1m` versions |
| `benchmark_task.json` | not written | written on save |
| splits on disk | inline in the experiment metadata | the row table `rows.parquet` |


`container.experiment_metadata.splits` returns `{repeat: {fold: (train, test)}}` for both formats.
