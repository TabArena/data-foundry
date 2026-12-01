# TabArena-v0.2 Curation Overview

Working setup towards TabArena-v0.2: one v2 folder (`dataset.py` and a generated `README.md`) per dataset.

- **New here?** [`GETTING_STARTED.md`](GETTING_STARTED.md): set-up, the two workflows (settling a record, adding a
  dataset) and the large-data candidates to start with.
- **How a dataset is split** (folds, repeats, the 1M / 500k row budget and the `_1m` versions): the decision tree in
  [`split_protocol.md`](../../../.claude/skills/knowledge-data-foundry/references/split_protocol.md) of the knowledge-data-foundry skill.
- **Every change is logged** in [`CHANGELOG.md`](CHANGELOG.md): edits, added or removed files, re-runs that change a
  container.
- [`BENCHMARK_CHANGES_TODO.md`](BENCHMARK_CHANGES_TODO.md) is the hand-off to the benchmark harness (TabArena):
  what it has to change to use these datasets as curated.
- Each dataset folder has a `README.md` that `.venv/bin/python -m data_foundry.curation.cli dataset check` generates
  from its `dataset.py`: links to the curation record and the source, how to rebuild, and the evidence.
- A dataset's review, the questions for the curator and how each was settled, is the `## Review` section of its
  curation record (`curation/records/<name>.md`), never a file in its folder; the review page of
  `/review-added-datasets` is built from these sections. An item that spans datasets becomes a draft rule in the
  knowledge skills or a GitHub issue. The decisions are in the records, the definitions and the `CHANGELOG.md`
  entries. How curation works
  here: the knowledge skills [`knowledge-curation`](../../../.claude/skills/knowledge-curation/SKILL.md) and
  [`knowledge-data-foundry`](../../../.claude/skills/knowledge-data-foundry/SKILL.md).

## Rebuild

Duolingo and Fugaku were rebuilt on November 16 with the current APIs under their canonical record names.
Their custom 1M/111,111 and 1M/500k train/test caps are retained. Exact comparisons preserve every accepted row,
value, dtype, category and ordered split; reload and traced-input reproduction checks pass. Custom split plans
retain the eligible history before sampling so the temporal training-floor check measures availability rather
than the capped draw. No scientific requalification or new exception is implied by the compatibility repair.

The other five PR59 cards retain their November 5–10 build identities and remain marked stale after the earlier
metadata migration. The PR remains a draft pending those current-build refreshes and the documented benchmark-side
method checks. SuperLender remains excluded under the November 12 redistribution decision.

- Last full rebuild: 2026-11-26, all 174 definitions, container format 2, from 2,658 traced raw files (107.3 GB);
  the [`CHANGELOG.md`](CHANGELOG.md) entry of that date has the checks.
- The raw files come from `local-data-warehouse/` (or `$DATA_FOUNDRY_WAREHOUSE`); each folder's `README.md` gives the
  download command.
- To rebuild, ask Claude; it follows
  [`rebuild.md`](../../../.claude/skills/knowledge-data-foundry/references/rebuild.md).
- Build with the `build` extra installed (the repository's `.venv` has it). scikit-learn must stay below 1.8, which
  changes the grouped splits. Rows and splits are the same on every machine, but a numpy log or exp can differ in its
  last bit between CPUs, so compare checksums on one machine. Build with pandas 2, as the `.venv` does: pandas 3
  parses a CSV's floats exactly where pandas 2 rounds some in the last bit, which changes the checksum of a dataset
  read from a CSV with long floats (fiat_500, airqo).
- `data-foundry probe task --all --built` sweeps the built containers against
  dummy baselines (answer its flags with
  [`task_probes.md`](../../../.claude/skills/knowledge-curation/references/task_probes.md)), and
  `data-foundry probe group <name>` probes a grouped task.
