# Examples

Runnable scripts for using Data Foundry. Run them from the repository root, for example
`python examples/run_a_task.py`. Every script defaults to the toy containers shipped with the package and needs no
network unless it says so.

| Script | What it shows | Needs |
|---|---|---|
| [`run_a_task.py`](run_a_task.py) | The smallest run of a method on a task: every outer split fitted on `split.train()`, predicted on `split.test()` and scored by `split.score()`. Takes a container folder or a BeyondArena dataset name. | scikit-learn |
| [`benchmark_task.py`](benchmark_task.py) | A benchmark loop for real datasets: the fit within the row budget (`split.train_index().default_rows`), every feature kind encoded (ordinals by their order, dates by skrub, text by TF-IDF fitted on the train rows), the training weight, and the error by the task's metric. | scikit-learn; skrub optional |
| [`task_from_a_frame.py`](task_from_a_frame.py) | A task of your own DataFrame (`Task.from_frame`): a group column declared by its role stays out of the features, and an inner validation split keeps each group whole and scores with the task's metric (`train.take`, `train.without`, `scorer`). | scikit-learn |
| [`task_and_release.py`](task_and_release.py) | Releases: write the two toys as a release into a folder store, mirror it as a run does before its workers start, and fit and score every outer split from the mirror through `open_split`. | scikit-learn |
| [`load_curated_container.py`](load_curated_container.py) | The files behind a task: load a container and print its identity, data, metadata (both container formats) and extra files. | nothing |
| [`read_metric_without_data_foundry.py`](read_metric_without_data_foundry.py) | Read a container's metric spec, scoring columns and features with plain `json` and pandas, and score a dummy prediction with scikit-learn; imports nothing from `data_foundry`. | scikit-learn |
| [`dataset_family/`](dataset_family/) | A family of dataset definitions: a parent (`exam_scores`, no target) with the shared data and cleaning, and two tasks derived from it (`exam_scores_math` grouped by school, `exam_scores_reading` IID), which drop the columns the parent declares as never features (the other score, the provenance of each row); the raw files listed with their hashes. Its README explains the idea; `run_family.py` checks the parent and both tasks on generated raw files and tries a third task from a class written in the script, as in a notebook. Builds nothing. | nothing |
| [`curation_records.py`](curation_records.py) | Read, filter, edit and snapshot the curation log (`curation/records/`) from code. | a repository checkout |

A task with a training weight hands it out as `train.sample_weight`: every model is fitted with it as each row's
weight, never as a feature. The long form of all of this is the
[benchmark guide](../docs/benchmark_integration.md).

To curate a dataset there is no example script beyond the family above: a dataset is a `dataset.py` folder made from
[`datasets/_template/`](../datasets/_template/) (`dataset new`), and the definitions under
[`datasets/`](../datasets) are the worked examples. See [CONTRIBUTING_DATASETS.md](../CONTRIBUTING_DATASETS.md).

## Older interfaces

[`legacy/`](legacy) holds the scripts written against the container view (`container.task()`, which predates
`Task`) and against the format-1 BeyondArena collection. They still run.

| Script | What it shows | Needs |
|---|---|---|
| [`legacy/minimal_adapter.py`](legacy/minimal_adapter.py) | The fold loop of the container view: `task.folds()`, `task.X`, `task.score`, `task.error`. | scikit-learn |
| [`legacy/benchmark_container.py`](legacy/benchmark_container.py) | The container view with the recommended encodings of dates, text and special features (`task.X(special="encode")`). | scikit-learn |
| [`legacy/benchmark_on_beyond_arena.py`](legacy/benchmark_on_beyond_arena.py) | A random forest on every outer split of one BeyondArena (format 1) dataset, scored by RMSE. | network (first run), scikit-learn |
| [`legacy/data_foundry_data_regimes.py`](legacy/data_foundry_data_regimes.py) | One IID, two grouped (`per_group`, `per_sample`) and one temporal BeyondArena dataset side by side: how the regime shows up in the format-1 metadata. | network (first run) |
| [`legacy/download_all_beyond_arena_datasets.py`](legacy/download_all_beyond_arena_datasets.py) | The registered collections, then the whole BeyondArena collection downloaded once (`prefetch`) and every checksum verified. | network, several GB |
