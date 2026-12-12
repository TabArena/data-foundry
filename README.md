# Data Foundry: Curate, Share and Use Tabular Datasets as Well-Defined Tasks

---

| 📂 [Examples](examples) | 📘 [Benchmark Guide](docs/benchmark_integration.md) | 🧑‍🔬 [Contribute a Dataset](CONTRIBUTING_DATASETS.md) | 🗂️ [Curation Log](https://tabarena.github.io/data-foundry/) | 📄 [Paper](https://arxiv.org/abs/2606.30410) |
|:---:|:---:|:---:|:---:|:---:|

---

**Data Foundry** is the place where tabular datasets are curated for machine learning, and a format to share and use
them. An AI agent does the curation work and a curator verifies it. The result is a dataset with a well-defined task:
it states what a model may see, how the model is tested and how its predictions are scored, so two people who use the
same dataset run the same experiment.

What you get:

- A dataset as a `Task`: the features, the target, the roles of the other columns (group, time, weight), outer
  splits for IID, grouped and temporal data, and the task's own metric. A task comes from a shipped dataset or from
  your own DataFrame, and code written against it runs on both.
- An open container format: data, metadata and splits as Parquet and JSON files with a checksum, the license and the
  provenance of every source.
- Releases: a named, pinned set of datasets, read from Hugging Face or from a folder, that a run on a cluster mirrors
  once and every worker reads in place.
- Agentic curation: one `dataset.py` definition per dataset, with the split protocol, the checks, the leak probes
  and a review panel of agents built in, driven by the Claude Code skills of this repository.
- A curation log: one markdown record per candidate dataset, edited in a local dashboard and published as a
  [public site](https://tabarena.github.io/data-foundry/).

## ⚡ Quickstart

```bash
pip install "data-foundry[benchmark]"
```

```python
from sklearn.ensemble import HistGradientBoostingRegressor

from data_foundry.collections import BEYOND_ARENA
from data_foundry.task import Predictions, Task

task = Task.from_container(BEYOND_ARENA.get_dataset("airfoil_self_noise"))  # downloaded once from Hugging Face
print(task.info.problem_type, task.info.metric.name, task.info.outer.kind)  # regression rmse iid

split = task.split(repeat=0, fold=0)
train, test = split.train(), split.test()  # X holds the features and nothing else; the test side has no labels
model = HistGradientBoostingRegressor().fit(train.X, train.y)
scores = split.score(Predictions(model.predict(test.X), kind="value", index=test.X.index))
print(scores.metric, scores.test_error)  # an error: lower is better, 0 at the metric's best value
```

The scripts in [`examples/`](examples) run this on every split, on your own data and from a release. They are not
part of the PyPI package: run them from a clone ([From source](#-installation)).

## 🕹️ Use Cases

<details>
<summary><b>🎯 Run a method on a dataset</b>: a task gives each part of the data to who may read it</summary>

A `Task` splits a dataset into what a method may learn from, what it predicts, and what only the scorer reads:

```python
from data_foundry.examples import load_toy_container  # two toy datasets ship with the package, no network
from data_foundry.task import Predictions, Task

task = Task.from_container(load_toy_container(format_version=2))
info = task.info  # what a method may see: problem type, classes, metric, feature kinds, how the task is tested
for facts in task.spec.split_facts:  # the shipped outer splits: never re-split or shuffle them
    split = task.split(facts.repeat, facts.fold)
    train, test = split.train(), split.test()
    model.fit(train.X, train.y, sample_weight=train.sample_weight)
    scores = split.score(Predictions(model.predict(test.X), kind=info.metric.prediction, index=test.X.index))
```

| Call | What it holds |
|---|---|
| `split.train()` | `X` (the features and nothing else), `y`, and next to them the training weight, the groups, the time and a `scorer` bound to the train rows, for an inner validation split that follows the outer one |
| `split.test()` | the features of the test rows, without labels |
| `split.score(predictions)` | the only reader of the test labels: the task's metric as an error, lower is better and 0 at the best value |
| `task.info` | the problem type, the classes, the metric, the column roles, the feature columns by kind (`info.columns("text")`), the row budget and how the task is tested (`iid`, `grouped` or `temporal`). It names no dataset |

A group column, a scoring column or a time that dates the label is never in `X`, so a method cannot train on it by
accident. A task with a row budget hands out the sample a fit uses (`split.train_index().default_rows`).

Scripts: [`examples/run_a_task.py`](examples/run_a_task.py) is the loop above with a model,
[`examples/benchmark_task.py`](examples/benchmark_task.py) adds the row budget and the encodings of dates and text.
The [benchmark guide](docs/benchmark_integration.md) is the long form: rows and budgets, inputs, weights,
predictions, scoring and what a benchmark harness has to keep.

</details>

<details>
<summary><b>📦 Use your own data as a task</b>: a DataFrame, a target, a metric and splits</summary>

`Task.from_frame` gives the same `Task` a shipped dataset gives. Declare the columns that are no features by their
role, and the task keeps them out of `X` and hands them to the method and the scorer:

```python
from sklearn.model_selection import GroupKFold

from data_foundry.task import Task

outer = list(GroupKFold(n_splits=3).split(df, groups=df["customer_id"]))  # (train, test) row positions
task = Task.from_frame(df, target="returned", metric="roc_auc", splits=outer, group="customer_id")
train = task.split(0, 0).train()
train.groups  # the customer of every train row; train.X does not hold it
```

Other roles go the same way (`time="date"`, `sample_weight="exposure"`), and `metric` takes any name of
`data_foundry.metrics.METRICS` (the standard metrics and the custom ones of the shipped datasets) or a full spec.
[`examples/task_from_a_frame.py`](examples/task_from_a_frame.py) fits with an inner validation split by customer.

</details>

<details>
<summary><b>🗂️ Pin a set of datasets as a release</b>: one manifest, read from Hugging Face or a folder</summary>

A release names a set of datasets and pins each one by its uuid, its fingerprints and the sha256 of its files. It is
read through a store: a Hugging Face repo (`hf://<org>/<repo>`) or a folder.

```python
from data_foundry.release import build_release, get_release
from data_foundry.task import Task, TaskRef, open_split

build_release("MyBenchmark@2026.12.0", containers, "/data/store")  # built containers, or task sources
release = get_release("MyBenchmark@2026.12.0", store="/data/store")
specs = release.tasks()  # every task spec, no data file read

release.mirror("/shared/run_17/release", datasets=[spec.name for spec in specs])  # once, before the workers start
task, split = open_split(TaskRef(specs[0].name, release="MyBenchmark@2026.12.0"), 0, 0, store="/shared/run_17/release")
task = Task.load(specs[0].name, release="MyBenchmark@2026.12.0", store="/data/store")  # or one task directly
```

A worker that opens a split from the mirror downloads and copies nothing, and a file that is not the pinned one is
refused. Every task has fingerprints of its data, its splits, what a fit sees and what only the scorer reads, so a
stored result says exactly what it was computed on, and a metric fix re-scores stored predictions without a refit.
[`examples/task_and_release.py`](examples/task_and_release.py) builds, mirrors and runs a release of the two toys.

</details>

<details>
<summary><b>🧪 Inspect a curated container</b>: the files behind a task</summary>

A dataset ships as a `CuratedContainer`: the data (`dataset.parquet`), the dataset, task and split metadata (JSON),
the outer splits as a row table (`rows.parquet`) and a checksum. Two toy containers ship with the package:

```python
from data_foundry.examples import load_toy_container

container = load_toy_container(format_version=2)
print(container.describe())    # identity, license and sources, dtypes, task, splits
print(container.dataset.shape)
container.verify()             # recompute the checksum and compare it with the stored one
```

[`examples/load_curated_container.py`](examples/load_curated_container.py) prints every metadata field, and
[`examples/read_metric_without_data_foundry.py`](examples/read_metric_without_data_foundry.py) reads the files with
plain `json` and pandas, without this package.

</details>

<details>
<summary><b>🧑‍🔬 Curate a dataset</b>: an agent builds it, a curator verifies it</summary>

A dataset is one class in a `dataset.py`: flat attributes for the metadata and the task, and hooks for reading and
cleaning. The base class adds the dtype casts, the row order, the split protocol, the checks and the export. A
small definition, shortened (the definitions under [`datasets/`](datasets) are the worked examples):

```python
import pandas as pd
from data_foundry.definition import AbstractCuratedDataset, Source


class BloodTransfusion(AbstractCuratedDataset):
    unique_name = "blood_transfusion"
    domain = "medical & healthcare"
    sources = (Source(role="publication", platform="UCI", url="https://doi.org/10.24432/C5GS39", license="CC BY 4.0"),)
    curation_comments = """
        - We renamed the target and mapped binary values to "Yes"/"No".
        - Anomaly: the data has a lot of duplicates (29%) and several duplicates with different target values.
    """
    target = "DonatedBloodInMarch2007"
    problem_type = "binary_classification"  # metric roc_auc and a stratified IID split by default

    def _load_raw(self, raw_dir):
        return pd.read_csv(raw_dir / "transfusion.data")

    def _clean(self, raw):
        df = raw.set_axis([..., "DonatedBloodInMarch2007"], axis=1)
        df["DonatedBloodInMarch2007"] = df["DonatedBloodInMarch2007"].map({1: "Yes", 0: "No"})
        return df
```

A grouped task adds `grouping = Grouping(on=..., labels=..., prediction_unit=..., definition=...)`, a temporal one
`temporal = Temporal(on=..., splits=TemporalSplits(...))`. The command line scaffolds, checks and builds a folder:

```bash
data-foundry-curation dataset new <unique_name> --root <working copy>   # scaffold the folder from the template
data-foundry-curation dataset check <folder>    # run the definition and every check, write the README.md evidence page
data-foundry-curation dataset build <folder>    # save the container (curators)
data-foundry probe leak <unique_name>           # the probes: leak, task, group, time, ... (the probes extra)
```

With Claude Code the work goes through the skills in [`.claude/skills/`](.claude/skills/README.md). In each stage the
agent works and the curator verifies:

| Stage | The agent works | The curator verifies |
|---|---|---|
| Screen: a quick pass from the source, with a priority | `/screen-candidates` | `/review-screened-candidates` (the dashboard) |
| Add: build the dataset and attack it with a review panel | `/add-dataset` | `/review-added-datasets` (the review page) |

Two knowledge skills hold what every command applies:
[`knowledge-curation`](.claude/skills/knowledge-curation/SKILL.md) (how we decide and curate, as ranked rules) and
[`knowledge-data-foundry`](.claude/skills/knowledge-data-foundry/SKILL.md) (how this repository implements it).
The full flow is in [**CONTRIBUTING_DATASETS.md**](CONTRIBUTING_DATASETS.md).

</details>

<details>
<summary><b>📋 Track candidates in the curation log</b>: one record per dataset, a local dashboard, a public site</summary>

Before a dataset becomes a definition it lives in the curation log: one markdown record per candidate under
[`curation/records/`](curation/records), with YAML front matter for the structured fields and a free-text body.
Add or triage a dataset by editing its file by hand, with an agent, or through the dashboard:

```bash
pip install "data-foundry[curation]"   # or the editable dev install
data-foundry-curation serve            # the dashboard, at http://127.0.0.1:8765
data-foundry-curation validate         # check the records against the vocabularies
data-foundry-curation export --format xlsx out.xlsx   # a flat snapshot (csv or xlsx)
data-foundry-curation build-site site/ # the read-only static copy
```

The dashboard filters by status, pins a working row and has a Guidelines tab with the selection criteria and the
processing conventions. A read-only copy is published at
[tabarena.github.io/data-foundry](https://tabarena.github.io/data-foundry/) and regenerated from the records on
every push to `main`, which makes every record's comments, reviewer names and decision notes public.
[`examples/curation_records.py`](examples/curation_records.py) reads and edits the records from code.

</details>

<details>
<summary><b>🏛️ BeyondArena and the older interfaces</b>: the shipped collection, format 1 and the container view</summary>

[BeyondArena](https://huggingface.co/datasets/TabArena/BeyondArena) is the collection of the paper. A collection
pins its datasets by `(unique_name, uuid)` and downloads each one once into `~/.cache/data_foundry/<collection>/`
(or `$DATA_FOUNDRY_CACHE`):

```python
from data_foundry.collections import BEYOND_ARENA

container = BEYOND_ARENA.get_dataset("airfoil_self_noise")  # one dataset; Task.from_container(container) is its task
paths = BEYOND_ARENA.prefetch()                             # the whole collection in one download, several GB
for container in BEYOND_ARENA.iter_containers():            # now from disk
    print(container.dataset_metadata.unique_name, container.dataset.shape)
BEYOND_ARENA.clear_cache()
```

Its containers are the April 2026 builds and stay pinned, so an old task can still carry a leak that its current
definition has since fixed ([known issues](DATA_FOUNDRY_V1.md#known-issues-of-the-shipped-containers)). They are
format 1 (`container.format_version`), built by the notebook pipeline of Data Foundry v1 and pinned in
[`datasets/beyond_iid/final_uuid_list.py`](datasets/beyond_iid/final_uuid_list.py); v1 is retired for new datasets,
and [DATA_FOUNDRY_V1.md](DATA_FOUNDRY_V1.md) keeps what is needed to read, check or maintain them. A format-1
container states a metric name and no weights, special features or row budget; every dataset built by a `dataset.py`
definition is format 2. `Task.from_container` and `CuratedContainer.load` read both.

`container.task()` (`BenchmarkTask`) is the view of a loaded container that predates `Task`. It still works and is
described at the end of the [benchmark guide](docs/benchmark_integration.md#the-container-view-older-interface);
new code uses `Task`. The scripts written against it and against format 1 are in
[`examples/legacy/`](examples/legacy).

</details>

## 🪄 Installation

> [!IMPORTANT]
> Requires Python **3.10+**.

<details>
<summary><b>📦 From PyPI</b>: use Data Foundry as a library</summary>

```bash
pip install data-foundry                # load and use curated datasets
pip install "data-foundry[benchmark]"   # also score them (scikit-learn, scipy)
pip install "data-foundry[build]"       # also build datasets from their definitions
```

</details>

<details>
<summary><b>🌱 From source</b>: clone and install editable</summary>

```bash
git clone https://github.com/TabArena/data-foundry.git
cd data-foundry
uv pip install -e .
```

</details>

<details>
<summary><b>🛠️ Developer setup</b>: extras for curation, tests and tooling</summary>

```bash
git clone https://github.com/TabArena/data-foundry.git
cd data-foundry
uv pip install -e ".[dev]"
pytest                                 # run the test suite
uvx ruff@0.15.15 check . && uvx ruff@0.15.15 format --check .  # lint + format, as CI does
```

Loading and using a container needs only the core install; the `benchmark` extra adds scikit-learn and scipy, which
the metrics import when they score. The `build` extra adds what building a dataset from its
definition needs: `scikit-learn` for the splits, `scipy` for the checks, and the readers the definitions use
(`liac-arff`, `openml`, `polars`, the Excel engines, `matplotlib`). The `probes` extra adds LightGBM for the probes
(`data-foundry probe ...`). `tests` adds `build`, `probes` and `pytest`; `dev` adds
both plus the curation tools (`autogluon`, `kaggle`, `seaborn`, `ruff`, …). pandas 2.3 and 3 build and load the same
containers; the lock stays on pandas 2 because AutoGluon (and so TabArena) requires pandas below 2.4.

</details>

## 🗂️ Repository Structure

<details>
<summary><b>The folders of this repository</b></summary>

```
data-foundry/
├── src/data_foundry/         # the package
│   ├── task/                 # Task, Split, TaskSpec: a dataset as a task, from a release, a container or a frame
│   ├── release/              # releases: the manifest, the stores (Hugging Face, a folder), mirrors, the catalog
│   ├── curation_container.py # CuratedContainer (save/load + describe + checksum), feature_columns and the other helpers
│   ├── collections/          # DatasetCollection, HuggingFaceSource, cache helpers, BEYOND_ARENA
│   ├── schema.py             # the container metadata: DatasetMetadataV2, PredictiveMLTaskMetadataV2 (+ Grouping, MetricSpec)
│   ├── metrics.py            # every metric of a metric spec and the scorer of a container
│   ├── sampling.py           # subsample_train: the default sampler of a train side under a row budget
│   ├── special/, encodings.py   # special features (SMILES, spectra) and the recommended encodings
│   ├── definition/           # the definition API (`dataset.py` classes): AbstractCuratedDataset, split protocol, README report
│   ├── checks/               # the checks: run_bundle_checks / verify_saved_container, the README tables
│   │                         #   (run_all_checks), the task and definition checks, registry.py of every slug
│   ├── probes/               # the probes (leak, task, group, hidden groups, time, dtypes, generated): `data-foundry probe`
│   ├── curation/             # curation log toolkit: CurationRecord, store, dashboard (serve), import/export, build-site
│   ├── v1/                   # the format-1 metadata of the shipped BeyondArena containers
│   └── examples/             # two tiny ready-to-load containers shipped in the package
├── curation/                 # the curation log (git-tracked data): records/*.md + vocabularies.yaml
├── datasets/                 # dataset definitions; see datasets/README.md
│   ├── _template/            # the template `dataset new` copies (dataset.py)
│   ├── _dev/                 # the working copy: the datasets being curated
│   ├── _maintenance/         # deprecated, suspended and out-of-scope datasets
│   └── beyond_iid/           # the shipped BeyondArena notebooks (v1), pinned by `final_uuid_list.py`
├── examples/                 # runnable scripts for the use cases above; see examples/README.md
├── docs/                     # the benchmark guide
├── scripts/                  # one-off tooling (toy container builder, release)
├── .claude/skills/           # Claude Code skills; each skill's scripts/ holds the tools it runs
│   ├── knowledge-curation/   # curation knowledge (references/)
│   ├── knowledge-data-foundry/  # this repo's conventions (references/), the pipeline and rebuild scripts
│   └── <command>/            # screen-candidates, review-screened-candidates, add-dataset, review-added-datasets,
│                             #   review-split-tree
├── .claude/agents/           # the agents of screening and of the review panel
├── tests/                    # pytest test suite
└── local-data-warehouse/     # gitignored: curators write raw downloads and saved containers here
```

</details>

## 📄 Citation

If you use Data Foundry or the BeyondArena datasets, please cite:

> **Beyond IID: How General Are Tabular Foundation Models, Really?**
> Lennart Purucker, Andrej Tschalzev, Nick Erickson, Gioia Blayer, David Holzmüller,
> Alan Arazi, Alexander Pfefferle, Mustafa Tajjar, Gaël Varoquaux, Frank Hutter.
> arXiv:2606.30410, 2026. <https://arxiv.org/abs/2606.30410>

```bibtex
@misc{purucker2026iidgeneraltabularfoundation,
      title={Beyond IID: How General Are Tabular Foundation Models, Really?},
      author={Lennart Purucker and Andrej Tschalzev and Nick Erickson and Gioia Blayer and David Holzmüller and Alan Arazi and Alexander Pfefferle and Mustafa Tajjar and Gaël Varoquaux and Frank Hutter},
      year={2026},
      eprint={2606.30410},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/2606.30410},
}
```
