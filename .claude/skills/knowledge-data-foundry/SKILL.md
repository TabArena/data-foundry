---
name: knowledge-data-foundry
description: "Reference knowledge, no workflow: how this repository (Data Foundry) implements dataset curation. The pipeline and its stages, the curation records and their conventions (CC and Assessment lines, the record's ## Review section with the dataset's review, AI (UNVERIFIED), pointers), the dashboard, the v2 dataset.py API and patterns, the split protocol (a decision tree from rows to splits and the row budget), the bundle checks, how to run the probes, the TabArena v0.2 working copy (CHANGELOG, where reviews live, builds and how to rebuild, the local warehouse), source access recipes, batch runs with agents, pull requests (the body a curator reads first, one PR per independent change, stacks only for a dependency, made with gh stack), and the house rules every workflow follows. Load it when editing a record or a definition, running checks or probes, when writing, stacking or merging a pull request, or when a workflow skill points to one of its files."
user-invocable: false
---

# Data Foundry knowledge

This skill holds knowledge, not steps: it never acts on its own. The workflow skills (`/screen-candidates`,
`/review-screened-candidates`, `/add-dataset`, `/review-added-datasets`) say which file to read at which step. It holds
what is specific to this repository; the curation knowledge that holds with any tooling, ranked and with rule IDs, is
the sibling skill [knowledge-curation](../knowledge-curation/SKILL.md), and each file here names the general rule it
implements. The overview for people is the [skills README](../README.md).

| Topic | File | Read it when |
|---|---|---|
| The pipeline: the stages and commands, the record after each step, the queues, which file is the truth for what, the agents | [pipeline.md](references/pipeline.md) | finding where a record stands or what comes next |
| The curation records: editing through the store API, comment lines (`CC`, `Assessment`, `Counter-argument`), the `## Review` section (a dataset's review) and how to edit it, AI triage, fields and vocabulary, claims, duplicates and retirements, the review queue, the definition pointers | [records.md](references/records.md) | before reading or writing any record |
| Claims: the live board of who works on which dataset (a git branch), the `claims` commands, the hook (the record carries no claim) | [claims.md](references/claims.md) | before working on records or folders, and when a claim warning shows |
| The dashboard: running and restarting it, its filters, pills, pins and links | [dashboard.md](references/dashboard.md) | starting it or explaining it to a curator |
| The v2 definition: the folder, `dataset.py`, the base class, `task_summary`, `curation_comments`, the `_clean` recipe, `Grouping` / `Temporal` / `TemporalSplits`, `_1m` versions, traps, bundle-check slugs, `_decisions`, recording decisions, reference definitions, the harness | [definitions.md](references/definitions.md) | writing or reviewing a `dataset.py` |
| The definition's fields, one by one, from the record: `unique_name`, `domain`, `sources`, `data_tags` and the time basis, `problem_type`, the metric, weights and scoring columns, `special_features` and the rest | [definition_fields.md](references/definition_fields.md) | filling in or checking an attribute of a `dataset.py` |
| The split protocol at a glance: a decision tree from a definition to the fit (regime, units, repeats, the 1M / 500k row budget and the `_1m` versions, the sampling at fit time), worked examples, the guards, where each number is set | [split_protocol.md](references/split_protocol.md) | explaining or checking how a dataset is split, or whether it needs a `_1m` version |
| Running `dataset check` and the probes, and the checks only Data Foundry has (pointers, template, README) | [checks_and_probes.md](references/checks_and_probes.md) | verifying a definition |
| Every check slug: its severities, the stage it runs at, whether a definition may accept it (generated from `src/data_foundry/checks/registry.py`) | [check_slugs.md](references/check_slugs.md) | a finding's slug is unfamiliar, or before accepting one |
| Molecule datasets: `Smiles(column=...)` in `special_features`, `canonical_smiles`, `scaffold_groups`, `encode_smiles` and the recommended encodings, the SMILES check, structures recovered from a release | knowledge-curation [molecules.md](../knowledge-curation/references/molecules.md), "In Data Foundry" | a dataset has a SMILES, a structure file or molecule identifiers |
| Spectrum datasets: `Spectrum(name=..., prefix=...)` in `special_features`, `encode_spectrum` and the recommended encodings, the spectrum check | knowledge-curation [spectra.md](../knowledge-curation/references/spectra.md), "In Data Foundry" | a dataset's features are a spectrum (intensities along an m/z, wavenumber or wavelength axis, or numbered bins) |
| The TabArena v0.2 working copy: CHANGELOG and README rules, where reviews live (the records; across datasets, a draft rule or an issue), builds, the local warehouse, superseded containers | [working_copy.md](references/working_copy.md) | changing anything under `datasets/_dev/tabarena-v0pt2/` |
| Tasks and releases: a container as a task folder, the four fingerprints and what a change to each means, releases and stores, the dev registry (the dev collections, the private Hub repo, the dev releases) and how to update it | [tasks_and_releases.md](references/tasks_and_releases.md) | a change reaches a benchmark, or the dev registry is updated |
| Rebuilding the working copy and verifying the build (only when the curator asks) | [rebuild.md](references/rebuild.md) | the curator asks for a rebuild |
| Reaching sources: the Kaggle command line, PubChem, Zindi, SEC EDGAR, paywalls | [sources_access.md](references/sources_access.md) | a page does not load |
| Batch runs with several agents and the machine's limits | [agent_runs.md](references/agent_runs.md) | planning a run of more than a few datasets |
| Pull requests: the title, a body with the summary on top and the details folded, one PR per independent change against `main`, stacks only for a dependency (made with `gh stack`), updating and merging | [pull_requests.md](references/pull_requests.md) | before opening, updating, stacking or merging a PR |
| Exploring a dataset in a notebook: an optional starting point (`ds = workbench()`), not part of a dataset folder | [explore_notebook_reference.ipynb](references/explore_notebook_reference.ipynb) | you want a notebook to look at a dataset; copy it next to `dataset.py`, do not commit the copy |

The probes are in the package (`data_foundry.probes`) and run as one command,
`data-foundry probe {leak,task,group,hidden-groups,time,dtypes,generated} NAME...`
([checks_and_probes.md](references/checks_and_probes.md)). The scripts are in [scripts/](scripts/):

* beside the probes: `tuned_results.py` (the tuned results that settle a probe flag) and `check_collection_bundles.py`;
* for the pipeline: `benchmark_coverage.py` (`coverage`: the accepted set per domain, problem type and regime, for
  screening priorities; `priority`: the two measured factors of a record's priority, the gap and the shape),
  `clean_room.py` (the blind reviewer's folder, and with `--participant` the task gamer's kit) and
  `decision_register.py` (the decisions grouped by rule, with the consistency flags; it reads the records' reviews
  through `data_foundry.curation.review` and their comments through `data_foundry.curation.comments`);
* for a rebuild: `build_all.py`, `build_one.py`, `compare_builds.py`, `minimal_inputs.py`.

## House rules

Every workflow follows these; each comes from a curator's decision.

* No commit or push without the curator's explicit ask. A commit ends with the attribution line the session gives.
* A pull request follows [pull_requests.md](references/pull_requests.md); read it before opening, updating, stacking
  or merging one.
* Prose a person reads (docstrings, docs, records, commit messages, PR bodies) follows the knowledge-curation
  [style.md](../knowledge-curation/references/style.md).
* No `dataset build` without an explicit ask; `dataset check` verifies without saving.
* Never delete raw files, a UUID pinned in `src/data_foundry/collections/_registry.py`, or a retired dataset's
  containers without asking. Superseded working-copy containers may go after a verified rebuild
  ([working_copy.md](references/working_copy.md)). Removing a dataset folder is the curator's call.
* The data in `local-data-warehouse/` never leaves the machine and is never committed. A private review page built for
  the curator may be published.
* Committed text names no local path: no run folder (`local-data-warehouse/_runs/<date>_<run>/`) and no home folder
  (`~/<folder>/`, `/home/<user>/`). Only one machine has it, so the pointer leads nowhere for every other reader. The
  evidence goes into the text (the numbers, the method, the source), and a script worth keeping goes into the
  repository. This holds for records, definitions, the CHANGELOG, reviews, the knowledge files, commit messages and PR
  bodies; `tests/test_no_local_paths.py` fails on such a path in a committed file (Lennart, 2026-11-11).
* Never name company code repositories in records, notes, reports, commit messages or the knowledge files; cite only
  public sources. Before a commit, `git grep` the change for such names.
* Never send the curator's email address or other personal data to an outside service, for example in a request
  header; ask for an organisation contact instead.
* A licence is never a verdict reason; other benchmarks' scores are never evidence; a model's feature cap or runtime is
  never an argument (knowledge-curation, [evidence.md](../knowledge-curation/references/evidence.md), EV-4).
* The curator decides; the AI drafts, assesses and argues, and checks every decision it applies for consistency with
  the rules and precedents, asking the curator to reflect rather than overriding
  ([principles.md](../knowledge-curation/references/principles.md), "Consistent judgement").
* Records are edited only through the store API, right after a reload; `CC` lines only for the curator's decisions
  ([records.md](references/records.md)). The one exception is the record's `## Review`, which may also be edited in
  place with an exact-string edit of the current file.
* A dataset's review is the `## Review` section of its record, never a `REVIEW.md` in its folder, and it is never
  deleted: a settled issue keeps its `**Resolved (<date>, <who>):**` turn ([records.md](references/records.md)).
* Every change to the working copy gets a CHANGELOG entry ([working_copy.md](references/working_copy.md)).
* A standing rule that comes out of a decision goes into the knowledge skills in the same change, not only into an
  agent's memory: general rules into `knowledge-curation`, rules about this repository here.
