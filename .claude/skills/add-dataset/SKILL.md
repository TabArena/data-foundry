---
name: add-dataset
description: "Add a dataset to the TabArena v0.2 working copy and attack it before the curator sees it: builds the v2 folder (one dataset.py class and a generated README.md) from the curation record and the source, loops on dataset check and the leak, task and group probes until clean, runs the verification checklist, then a review panel of agents (claim auditor, column and split auditors, domain practitioner, a blind reviewer without our notes, a task gamer that tries to beat the task as a participant would, precedent checker, an advocate and a critic, a mediator, an editor), and leaves the open questions, ranked, in the record's `## Review` section (no REVIEW.md in the folder). Use for an accepted record (`Yes`), for a batch on a dashboard filter, or to re-check an existing folder (\"is X ready / leaky / correct?\"). The curator reviews the result with /review-added-datasets. v2 only; never builds a container."
argument-hint: "<unique_name | dashboard filter> [--panel full|focused]"
user-invocable: true
---

# Add a dataset (v2)

Stage 2 of the pipeline ([pipeline.md](../knowledge-data-foundry/references/pipeline.md)): turn an accepted record into
a v2 dataset folder in `datasets/_dev/tabarena-v0pt2/<unique_name>/`, then try to break it. The aim is a dataset the
curator can judge in minutes: a short summary first, every detail below it. Screening comes first
(`/screen-candidates`, then the curator's `Yes`); the curator's review comes after (`/review-added-datasets`).

$ARGUMENTS

Two modes:

* **A record without a folder:** every step below.
* **An existing folder** ("is X ready?", or after a change): a re-check. Skip steps 0-3 (the claim stays), run steps
  4-8, and add to the record's existing `## Review` (new issues take the next free number; settled ones stay).

## Knowledge used

| Step | Read |
|---|---|
| all | [principles.md](../knowledge-curation/references/principles.md): rank, strengths, the remedy ladder, the judgment record |
| 0 | [claims.md](../knowledge-data-foundry/references/claims.md), [records.md](../knowledge-data-foundry/references/records.md) (pointers); for a batch [agent_runs.md](../knowledge-data-foundry/references/agent_runs.md) |
| 1 | [use_case.md](../knowledge-curation/references/use_case.md), [provenance.md](../knowledge-curation/references/provenance.md), [metrics.md](../knowledge-curation/references/metrics.md) (MET-1 to MET-3) |
| 1-3 | [definitions.md](../knowledge-data-foundry/references/definitions.md): the folder, the class, the field mapping, the recipe, the split declarations, the reference definitions |
| 3 | [cleaning_features.md](../knowledge-curation/references/cleaning_features.md), [splits.md](../knowledge-curation/references/splits.md), [metrics.md](../knowledge-curation/references/metrics.md) (MET-11 to MET-13) and definitions.md, "Metrics" |
| 5 | [leak_checks.md](../knowledge-curation/references/leak_checks.md), [task_probes.md](../knowledge-curation/references/task_probes.md), [evidence.md](../knowledge-curation/references/evidence.md) (reading a probe), [checks_and_probes.md](../knowledge-data-foundry/references/checks_and_probes.md) |
| 6 | [verification.md](../knowledge-curation/references/verification.md) |
| 7 | [review_panel.md](references/review_panel.md) |
| 8 | [writing.md](../knowledge-curation/references/writing.md), [review format](../review-added-datasets/references/review_file_format.md) (the record's `## Review`), [records.md](../knowledge-data-foundry/references/records.md), [working_copy.md](../knowledge-data-foundry/references/working_copy.md) (CHANGELOG) |

## The one rule

You have not seen the data until it is downloaded. Pre-fill structure, never facts:

* anything you can derive from the record or a convention, fill in;
* anything that needs a look at the data, write as an ordered, commented step with a `# TODO(verify): ...` marker
  saying what to check, in the method where it belongs;
* never invent a column name, a class label, a leak or a horizon. `"TODO"` is a safe value in a free-text field; a
  plausible guess is not. `domain`, a source's `platform` and `problem_type` take fixed values, so pick the closest
  match and say so.

The markers are enforced: `meta_placeholder_left` (a `TODO` in the metadata, the license included, or a
`TODO(verify)` in `dataset.py`) is an error, and `dataset build` refuses to save while any remains.

**Data you cannot fetch.** A source that needs a sign-in, an account, a signed agreement, a form or a click no
script can make is not a dataset you added: no check, probe or panel has run, so nothing about the task is measured.
Stop at that point and hand it back, whether you noticed it at Step 1 or after a definition was drafted:

* The outcome of the record's `## Review` carries the phrase **`blocked on data`** (``**Outcome:** added as a draft
  only: ... blocked on data: <what is needed>`` with a draft folder, ``**Outcome:** not added; blocked on data: ...``
  without one). The phrase puts the record in the page's **Blocked: no data** group, away from the datasets whose
  numbers are real, and the curator's verdict there is "Fetch the data", "Leave out" or "Discuss"
  ([review format](../review-added-datasets/references/review_file_format.md)).
* Its **issue 1 is the fetch**: what is needed in `**Background:**` (the page, the account or form, the files by
  name, where they go in the warehouse, the release and its date), and an options table against the alternatives
  (another release that downloads, a sibling source, park as `TBD -> 2nd Tier`, retire as `Not Available (from
  Paper))`), so the curator can weigh the work against the dataset.
* **Claim nothing you did not measure.** Say in the outcome that no check, probe or panel ran and how many
  `TODO(verify)` markers the draft carries; leave the counts, the distributions and the horizon out until the data
  is in. The later issues say what each needs from the data.
* **Report it as blocked** in the hand-over, and name it in the `/review-added-datasets --names` line with the rest
  of the round (below). A batch over a collection also names, in the hand-over, the records of that collection the
  curator accepted and this round did not add, with one reason each: the queue is invisible otherwise, which is how
  two accepted Raman datasets waited ten days for a question (the review page's Summary names them too). A dataset
  that stops here and is not on the round's page is a dataset the curator never sees:
  `freddie_mac_single_family_lgd` (2026-11-30) drafted 32 `TODO(verify)` markers behind a Clarity sign-in, and the
  round reported it as added.

## Step 0: Gather inputs and claim

Read `curation/records/<unique_name>.md`: the front matter and the comments, above all the screening block (the
source, the use case, the collection facts and the regime, the risks) and the record's collection facts (the
`Samples:`, `Time:`, `Target:`, `Entities:` and `Features:` tags; SPLIT-32). Verify its claims as you go instead of
redoing its research; a measurement on the data supersedes what screening read from the page. No record: stop and
point to `/screen-candidates`. Claim the records first, in the curator's name: `claims claim <names> --stage add
--note "add-dataset"` ([claims.md](../knowledge-data-foundry/references/claims.md)); it pushes the claim to the board,
and the records carry nothing about it. Never work on a dataset another curator holds: a name the
command skips is left out and reported.

A batch (several names or a dashboard filter) runs one `dataset-builder` agent per source unit for steps 0-6
([agent_runs.md](../knowledge-data-foundry/references/agent_runs.md)); the main session then runs the panel (step 7)
for each dataset, because subagents do not start subagents, and writes each record's review (step 8).

## Step 1: The source, the use case and the fields

Follow `source_links` to the first publication. Write the use case first, in `task_summary`: who uses the prediction,
when, the decision it informs, what one row is, what is predicted and what is known then. A dataset no decision fits
(`fit="none"`) is not added: it goes back as `No Good Target / Scientific Discovery`. Write the prediction point into
the first `curation_comments` bullet; every later choice is checked against it. Then note how the data was collected
for the use case: when each row, each feature and the target come into existence compared with that point (SPLIT-32 in
[splits.md](../knowledge-curation/references/splits.md)); it is information for the split and for which features are
available. Where the source or the data contradicts a collection fact or the collection type screening set (a date in
a raw file behind `Time: Lost`, recurring entities behind none), correct the record's tags through the store API with
the evidence in a comment, and run `tests/test_collection_types.py` and `tests/test_time_basis_facts.py`. The facts
also point to checks; in the review of 98 v0.2 definitions they found more leaks than they changed splits:

* `Target: Varying Delay` with a prediction point per row: a count or a length that the outcome stops
  (bank_marketing's `campaign`), the gap, the residual at the release end, what the newest labels add at equal
  training size.
* A target that is an event within a window: labels still in flight across the cut (acquire_valued_shoppers_challenge,
  hotel_booking_demand).
* `Entities: Recur`: exact keys from fixed fields, label agreement within a key, random against grouped scores
  (home_credit_default_risk, horse_colic_survival, lending_club).
* `Features: Read Later` or `Revised Later`: an as-of check (rossmann_store_sales' competitors before they opened).
* `Time: Lost` or `Inferred`: batches or blocks in the raw file's order before arguing that time does not matter
  (eryhemato_squamous_disease's two file parts); the time probe looks for them.
* A catalogue: which identifier a parent source could date its items by (qsar_tid_11 through ChEMBL).

Then map the fields (definition_fields.md, "Field mapping"); for a grouped task note what one real-world
prediction is and what is known about a new group.

Find the metric the source scored before falling back (MET-1): the competition's evaluation page (Kaggle's Evaluation
tab or the API's `evaluationMetric`, Zindi, DrivenData, a challenge page), the task description, the evaluation section
of the paper that defined the task (which may be later than the data). Start from the record's `Metric:` screening
line. Decide by MET-4 to MET-10 whether to keep it: a competition's metric, yes; a paper's only when it is one
deliberate choice; a threshold metric only with the threshold, k or cost matrix the source fixes. Then check on the
data that it fits (MET-2: its unit exists, every input it needs ships and the test folds hold it, the task still means
what the source's meant) and that the target is on the scale the source scored (MET-3). Note where you looked, for the
reason of a fallback.

List every file of the release (for a Kaggle competition `kaggle competitions files -c <name>`, for a dataset
`kaggle datasets files <owner/name>`; the data page of any other source) and decide for each whether the definition
reads it. Download the ones it reads, and say in `curation_comments` for every file left out why (no labels, another
task, a copy of a file read). A file left out without a reason is a gap a review cannot see, since the panel checks the
definition against the data it loads (g_research_crypto_forecasting_1m: `supplemental_train.csv`, four newer months of
the same series, never downloaded; Lennart, 2026-11-11: "how did we miss this data in the first pass?").

## Step 2: Scaffold

Read the closest reference definition in full (definitions.md, "Reference definitions"), then:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset new <unique_name> --root datasets/_dev/tabarena-v0pt2
```

It copies `datasets/_template/dataset.py`, names the class and pre-fills year, link, problem type,
domain and source from the record.

## Step 3: Fill `dataset.py`

1. The attributes: `task_summary` first, then every field of Step 1; `"TODO"` where the data must be seen first.
2. `_load_raw(self, raw_dir)`: reading only (and a join along the source's own keys). It is cached.
3. `_clean(self, raw)`: the recipe as ordered, commented steps with `TODO(verify)` markers, and
   `_feature_types(self, df)` for the dtypes. A record tagged `Spectral Data` holds measured spectra: the spectrum
   ships as the source publishes it and is declared in `special_features` as a `Spectrum(...)`, its columns left out
   of `_feature_types` (CLEAN-26); [spectra.md](../knowledge-curation/references/spectra.md) has what ships, the
   encodings, grouping the spectra of one sample (SPLIT-23) and the pitfalls.
4. The regime: walk the decision tree from the record's data collection type
   ([split_tree.md](../knowledge-curation/references/split_tree.md), SPLIT-36) and implement the leaf you reach: nothing
   for IID, `grouping = Grouping(...)` or `temporal = Temporal(...)`, the leaf's ID in `split_leaf`, and a
   `splits_comment` saying which leaf and why this window (and any gap, sub-sampling or trimming); the code describes
   the windows, their sizes and the budget before it, so it never restates them
   ([definitions.md](../knowledge-data-foundry/references/definitions.md), The splits comment). The leaf's tag and
   its reason go into `time_basis = TimeBasis(tag, reason)` (and `group_basis = GroupBasis(reason)` for
   `ForcedIIDFromGrouped`), which the dataset metadata stores and the README shows as the `Time basis:` (and
   `Group basis:`) line. A forced leaf, a leaf no
   definition reaches yet, a question only a person answers (the tree's "Who answers"), or a question no answer fits
   goes to the curator as an issue with the split you suggest. The record's collection facts and the
   use-case prototypes of SPLIT-32 ([splits.md](../knowledge-curation/references/splits.md)) are information for the
   answers. For a temporal task, run `dataset windows <name>` and choose
   the windows from the use case and those statistics, never a model's score (SPLIT-15: the newest always, the others
   argued; definitions.md, "Choosing the test windows"); the choice goes into the record's review as the curator's
   decision, with the alternatives you weighed. Before the windows, three checks the reviews of 2026-11-10 and 11 found
   missed: the time column is the moment the prediction is made, not an earlier one (kickstarter dated projects by
   creation, so its train sides held campaigns still running at a window's start; USE-3); a row whose input is issued
   ahead of its time column (a forecast, a quote) needs a gap of that lead time (climate_model's forecasts are issued up
   to three days ahead; SPLIT-10); and the newest period is not cut by the download (kickstarter's scrape held only
   ended campaigns, so its newest quarter had half the rows of the year before; LEAK-24): compare its rows a day and its
   target rate with earlier periods.
5. The metric: `metric = Metric.source(name, original=..., reference=..., params=..., inputs=...)`,
   `Metric.stand_in(name, original=..., reason=..., reference=...)` or `Metric.fallback(reason=<where we looked, and
   which source metric was rejected and why>)` (definition_fields.md, `metric`; MET-11). A standard name
   for a standard metric, a general one for a custom metric (MET-12). Every column the metric reads (a group, a time,
   a weight) stays in the frame and is declared in `scoring_columns = (ScoringColumn(column=..., role=..., used_by=...,
   description=...),)`; it is never a feature. A custom metric that is not yet in `METRICS` is added to
   `src/data_foundry/metrics.py` in the same change (MET-13, definitions.md, "Metrics"): the fastest well-tested
   implementation (scikit-learn or scipy, otherwise vectorised numpy; for a competition whose official code is slow,
   look for the faster versions in its Kaggle discussions and notebooks and check them), tested in
   `tests/test_v2_metrics_custom.py` to equal the official code on random inputs, on one hand-computed case, and timed
   on 1M rows.
6. `accepted_check_warnings` stays empty: the curator fills it once the warnings are known, one reason per slug. A
   temporal task with a window under half the rows (`splits_train_under_half`) always gets an issue in the record's
   review for the curator's exception: the windows and their shares, the reason for each, and an option without them
   (SPLIT-14); one with fewer windows than an IID split would get (`splits_dimensions_off_protocol`) names the
   target, the count and what stops more in the splits comment, and where only overlapping windows would reach it,
   offers them as an option. So does a feature that stops or starts being recorded within the history
   (`splits_feature_missing_in_test`) and a newest period cut short (`time_newest_period_short`).
7. `_decisions` only when there is something to show.

Then point the record at the definition:
`.venv/bin/python -m data_foundry.curation.cli sync-notebooks` (`--check` must stay clean).

## Step 4: Validate the scaffold

```bash
.venv/bin/python -m data_foundry.curation.cli dataset list --root datasets/_dev/tabarena-v0pt2
uvx ruff@0.15.15 check --fix datasets/_dev/tabarena-v0pt2/<unique_name>/dataset.py && uvx ruff@0.15.15 format datasets/_dev/tabarena-v0pt2/<unique_name>/dataset.py
```

`dataset list` exits non-zero when a class does not import or validate; fix it before going on.

## Step 5: The loop (when the raw data is present)

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/<unique_name>
```

runs the pipeline, the checks and `_decisions` without saving, and writes `README.md`. Resolve the TODOs, look at the
data (`ds = workbench()` in a scratch notebook or script, never committed), re-run, read the README diff. Stop when
there are no errors and every warning is fixed or proposed for acceptance with a reason. Run `dataset check` again after
every `ruff --fix`.

Then run the leak probes and the task probes, the group probes for a grouped task, the hidden-group probe for an IID
one, the time probe for a split that is not temporal and the dtype probe:
`data-foundry probe {leak,task,group,hidden-groups,time,dtypes} <name> --out <run folder>`
([checks_and_probes.md](../knowledge-data-foundry/references/checks_and_probes.md)). Every column the dtype probe
flags gets its meaning from the codebook, and its dtype from CLEAN-14. The time probe lists signs that the data
carries time (date columns, a drifting row order or ID, figures of a period), as information for the split. Read every
flag by [evidence.md](../knowledge-curation/references/evidence.md), "Reading a probe": the highest-ranked reading
first. A leak gets the mildest remedy that removes it (drop, lag, filter, re-split) with the deciding number in a
bullet; a task-probe flag is answered by the rules of
[task_probes.md](../knowledge-curation/references/task_probes.md).

## Step 6: The checklist

Run every check of [verification.md](../knowledge-curation/references/verification.md) marked "add", in its rank order,
with evidence and the rule IDs. The "Metric" row checks the declared spec against the source: open the `reference`
and confirm it names this metric (the `original`) with these params; for a fallback, that the reason says where we
looked; that the `task_metric_*` checks are clean (the metric computes on every fold, its inputs are scoring columns,
not features); and that a custom metric's tests against the official code pass. Fix what can be fixed now (re-run
`dataset check` after each fix); everything else becomes a draft issue for step 8.

## Step 7: The review panel

Attack the finished definition with the agents of [review_panel.md](references/review_panel.md): the evidence agents
in parallel, then the advocate and the critic with one rebuttal each, then the mediator. `--panel full` (all agents)
is the default for a new folder; `--panel focused` (the claim auditor, the auditors the change touches, the mediator
and the editor) for a re-check after a small change. Say which tier ran.

## Step 8: Synthesis and hand-over

1. Apply what the panel settled that needs no decision (a refuted claim with an obvious fix, a missing note), re-run
   `dataset check` and the probes it touches.
2. Write the review into the record's `## Review` (`curation/records/<unique_name>.md`, between `## Comments` and
   `## Reference`; [review format](../review-added-datasets/references/review_file_format.md)), with an exact-string
   edit of the current record file or through `record.review` after a fresh `load_record`, never by saving a record
   loaded earlier. No `REVIEW.md` is made in the folder: the record is the one source of the dataset's curation
   (Lennart, 2026-11-11). A re-check adds to the review that is there. The review holds the outcome as a
   judgment record ([principles.md](../knowledge-curation/references/principles.md)), the main points, the record fields
   that disagree with the definition, the issues in rank order (validity first, Must first), each in the issue shape of
   [writing.md](../knowledge-curation/references/writing.md): bullets for the problem, the effect, the experiments and
   the consistency with other datasets, a table of the options with pros and cons, the recommendation and the decision,
   the reasoning behind the recommendation (`**Why:**`), the rules in footnotes and what Claude needs to apply it in
   `**Notes for the AI:**`; and the `**Review panel:**`
   block with each agent's full report. A temporal dataset always gets the `**Horizon:**` block, in the issue shape of
   the format: the split auditor's argument for the window length and the gap (how far ahead the actor predicts, the
   refit cadence, the label delay, from the source) and for the period the windows cover, with the alternatives as an
   options table that gives the size of each option's test windows; the curator signs it off like the metric, as the
   issue "H" (Lennart, 2026-11-10). A review raises 0 to N issues: zero is a valid outcome when the checks and the panel
   leave nothing for the curator to decide (the outcome says so, and the curator only sets the verdict). Never raise an
   issue to have one; an issue is something whose answer would change the dataset.
3. The `review-editor` agent reads the draft as the curator would; apply its fixes.
4. Keep the decision tree current ([split_tree.md](../knowledge-curation/references/split_tree.md)): the definition
   names its leaf in `split_leaf`; a leaf with fewer than three examples may take it as one; and a definition that
   ships another split than its leaf, with the curator's agreement, gets a row in "Definitions that ship another
   split" (the leaf's ID, the shipped split, the reviewer, the date, the reason).
5. Add a dated CHANGELOG entry for the new folder, and the panel's summary in the record, one line in a fixed form:
   `**Assessment (AI, <date>):** review panel (<tier>): <the mediator's recommendation>; disputed: <the points, by
   rule ID>; for the curator: issues <n>-<m>.` The panel's reports stay in the record's review, also once its issues
   are settled; this line is their short form among the comments, where the decision register reads it (Lennart,
   2026-11-04: "we want all our history of curation be documented and readable going forward (in a good format and in
   short, but not lost!)"). Never build: a build is the curator's call
   ([rebuild.md](../knowledge-data-foundry/references/rebuild.md)).
6. Set the record's `priority` again from what was measured, so the review page puts the most important datasets
   first ([selection.md](../knowledge-curation/references/selection.md), "Priority"): `benchmark_coverage.py priority
   <name>` (in `knowledge-data-foundry/scripts/`) gives the gap and the shape; judge the use case, the source and the
   risk from the source and the open issues (the recommendation not to ship is a risk). End the assessment line with
   `Priority <n>: gap ±, use case ±, source ±, shape ±, risk ± (<the reason for each sign that is not obvious>).`

Report: the folder and its outcome in one line; the panel's recommendation and the disputed points; the issues for the
curator by rank; every `TODO(verify)` left, grouped by method; what could not be checked; next steps with paths filled
in (`/review-added-datasets`, with `--names` for a batch, `--metric-marks` and `--split-marks` with the same names,
since their metrics and splits are new, and `--horizon-marks` with the temporal ones). `--names` holds **every record
the round touched**, the ones blocked on data and the ones not added among them: a record left out of that list is a
decision the curator is never asked for.
