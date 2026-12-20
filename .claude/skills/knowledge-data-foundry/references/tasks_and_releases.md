# Tasks, releases and the dev registry

How a built container reaches a benchmark in this repository: as a task, pinned in a release, read from a store. The
user-facing description is the [benchmark guide](../../../../docs/benchmark_integration.md); this file holds what a
curator or an agent working in the repository needs beyond it.

## A container as a task

`data_foundry.task.Task.from_container(container)` writes the task folder of a built container (format 1 or 2) and
opens it: `data.parquet` (features and target), `rows.parquet` (the outer splits as a row table), `task.json` (the
`TaskSpec`: identity, `TaskInfo`, the split facts, the fingerprints) and `container.json` (the three metadata objects
of the container), plus `about.json` for the descriptive metadata. `Task.from_frame` goes through the same code for a
frame. Changing what a definition declares changes the task, and the fingerprints say how:

| Fingerprint | Covers | A change means |
|---|---|---|
| `data` | the features and the target | every stored prediction is void |
| `splits` | the row table, the row budget and its sampling | every stored prediction is void |
| `fit` | what a fit sees besides: the role columns and their values, the metric's name, the outer split, the root seed | every stored prediction is void |
| `score` | what only the scorer reads: the metric's params and inputs, the scoring columns, the aggregation | stored predictions are re-scored, no refit |

`fit_key` joins the first three; `task_fp` adds `score`. A metric fix in a definition (a param, a scoring column)
therefore costs a re-score, and a cleaning fix a refit; say which one in the working copy's CHANGELOG entry
([working_copy.md](working_copy.md)). Descriptive metadata (`task_summary`, sources, comments) is in no fingerprint.

## Releases and stores

A release (`data_foundry.release`) is one manifest, `<line>@<version>`, that pins every dataset by uuid, its
fingerprints and the sha256 of its four files. `build_release(name, sources, store)` writes the blobs and the
manifest into a folder store and refuses a second, different release of the same name. A store is a folder or a
Hugging Face repo (`hf://<org>/<repo>`, read at the commit the manifest names); `DATA_FOUNDRY_RELEASE_STORE` names
the default one. `release.mirror(folder, datasets=...)` copies a release to a folder before a run's workers start, and
`open_split(TaskRef(name, release=...), repeat, fold, store=folder)` reads it in place. `write_catalog` writes the
browse tables (datasets, splits, history, the diff against the release before) from the task specs; no manifest pins
them.

## The dev registry

The working copy `datasets/_dev/tabarena-v0pt2/` is read by benchmark development through two dev collections,
`TabArena-v0.2-dev-tiny` (16 datasets, for CI) and `TabArena-v0.2-dev` (45, the whole dev registry), defined in
`src/data_foundry/collections/_dev.py`:

- `get_dev_collection(name)` returns them; `get_collection` and `list_collections` do not, so they never appear as
  official collections.
- Every dataset is read from the private Hub repo `LennartPurucker/TabArena-v0.2-dev` (`TABARENA_V0PT2_DEV_REPO`)
  at the commit `TABARENA_V0PT2_DEV_REVISION`; `TABARENA_V0PT2_DEV_TAG` is the tag of that commit, for people.
  `$DATA_FOUNDRY_DEV_REPO` points the dev collections at a mirror (`<org>/<name>`, or `<org>/<name>@<commit>` when
  the mirror's history differs); the sha256 and uuid checks still pin the builds. The repo is a
  private backup that holds every dataset of the registry, so `TABARENA_V0PT2_DEV_LOCAL_ONLY` is empty. A dataset
  added there loads from `$DATA_FOUNDRY_WAREHOUSE` (no default, so a dev run never reads a working copy by accident),
  and `hub_only=True` leaves it out.
- `data_foundry.release.DEV_RELEASES` turns each dev collection into a dev release, `<collection>@<tag>` and
  `<collection>-hub@<tag>` (the Hub datasets only). `get_release(name)` builds a dev release into
  `<cache>/dev_releases` on first read (`DevStore`). The fingerprints are the same on every machine; the sha256 of the
  files follow the local Parquet writer, so a run pins the release it built by mirroring that store.

Updating the registry (only when the curator asks): rebuild the datasets ([rebuild.md](rebuild.md)), upload the
containers to the Hub repo and tag the commit, then change the tag, the revision and the `<name>/<uuid>` paths in
`collections/_dev.py` together, and run `tests/test_dev_collections.py` and `tests/test_release.py`. Never write to
any other Hub repo, and never make the dev repo public.

## Where these appear in user-facing text

The README, `examples/` and the benchmark guide describe tasks, releases and stores in general terms. The dev
registry, the dev collections, the Hub repo and the working copy's name stay out of them and live here, in
[working_copy.md](working_copy.md) and in the code.
