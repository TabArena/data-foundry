# Briefs for a second round

A second round ([SKILL.md](../SKILL.md), "A second round") reflects on the past decisions on datasets another curator
(or an earlier round) settled, for a curator who has not looked at them: a fresh panel, a devil's advocate against
every past decision, a debate and the mediator's ruling. The main session runs every agent (subagents do not start
subagents), keeps the review page, `CHANGELOG.md` and the knowledge files for itself, and gives each agent the brief
below for its role.

## Prepare once per dataset

In the run folder `local-data-warehouse/_runs/<date>_second_round/<unique_name>/` (never committed):

* the raw files, downloaded as the definition's `download_description` says; when a download needs a login the
  curator does not have at hand, the round works from the recorded evidence for that dataset and says so;
* `dataset check` and the probes ([review_panel.md](../../add-dataset/references/review_panel.md), "Before the panel":
  the probe outputs, the clean room, the participant kit), on today's definition;
* the claims list, as for a first panel, plus the claims of the review's answers and the record's `CC` and Assessment
  lines;
* the decisions on trial: `review_page.py debated --names <name> --json`, the definition's choices no issue argued
  (rows, columns, target, prediction point, split, metric, accepted warnings, exceptions) and the first panel's
  disputed points.

## What every brief says

The worktree and its branch, the Python to run with (`.venv/bin/python`), the record (`curation/records/<name>.md`)
and its folder (from `v2_path`), the reviewing curator and the curator(s) who settled it, the run folder and the
thread caps of [agent_runs.md](../../knowledge-data-foundry/references/agent_runs.md), and the context of the round:
the PR, what the datasets replace (a retired record is read too), and what changed in the rules or the code since the
reviews (the `CHANGELOG.md` entries since the review dates, `git log origin/main --since=<the review date>`).

## Per role

* **The fresh panel** (phase A of review_panel.md: claim, column and split auditors, domain practitioner, blind
  reviewer, task gamer, precedent checker): their usual brief, with the definition and the record's `## Comments`
  only. They are told not to read the record's `## Review`: the point is to see what they find unanchored. The claim
  auditor's claims list includes the claims of the review's answers, quoted without the decision they led to.
* **The devil's advocate** (`devils-advocate`, one per dataset): the decisions on trial, the record with its full
  review, and the raw data. It returns the overlooked problems it confirmed (the questions no issue, panel report or
  answer asked), one line per gap it looked at and found sound, its verdict per decision (stands, weakened, falls),
  and the reflection for each.
* **The advocate**: defends the past decisions as the earlier curator's side, from the fresh panel's reports and the
  devil's advocate's; it concedes a decision whose evidence does not hold.
* **The critic**: argues the devil's advocate's case (the overlooked problems and the decisions) and the fresh
  panel's findings that the past decisions missed.
* **The mediator**: every report, both briefs and both rebuttals, and the record's review. Per past decision: stands
  (one line, what was tried), reopen (a weighing call the second curator could reasonably take otherwise: each side's
  best evidence) or falls (the fact that refutes it); per new finding as in a first panel. It runs the decisive
  experiment where the sides disagree on a fact.

## The bar for an issue

An issue only where the reviewing curator could reasonably decide otherwise:

* the evidence a decision cited does not reproduce, or a fact refutes it, and it bears on a decision (the rows, the
  split, the windows, the metric, a leak, whether to ship);
* the case against a decision is close, or the debate split and the mediator calls it a weighing;
* a decision departs from a rule or a precedent without a fact that sets the case apart, or is the third exception of
  its kind;
* a decision that matters was closed with no curator words in the review;
* the devil's advocate or the fresh panel finds what the first round overlooked, and it needs a decision;
* whether the dataset is worth shipping at all, or whether the retirement it replaces was right.

Not issues: wording, a stale count or sentence that changes no decision, a decision that stands. Zero issues for a
dataset is a fine result.

## Writing the issues

One agent per dataset (or the main session) writes them from the mediator's ruling, in the record's `## Review`, with
exact-string edits ([review_file_format.md](review_file_format.md), "Issues"): at the end of the record's numbered
issues, under its `**Issues for ...:**` block, with the next number the review has not used. The bullets
`**Problem:**` (at most three sentences), `**Reopens:**` when it reopens a closed issue (its number, the decision, who
and when; never edit the closed issue), `**Background:**`, `**Effect on the task:**`, `**Experiments:**` (the
recorded numbers against the second round's, in a table), `**Consistency:**`, `**Panel:**` (the fresh panel, the
devil's advocate, the debate), `**Reflection:**` for a decision that falls or is weakened (why it went wrong), then
the options table with `(implemented)` on the earlier decision, `**Recommendation:**` (the mediator's) and
`**Decision:**`; rule IDs only in footnotes; `**Notes for the AI:**` with what to change for another option. A dispute
about the windows is a new numbered issue, not an edit of the `**Horizon:**` block. Append to `**Main points:**`:
"Second round (<date>, for <curator>): issues N and M (short names)." Leave the `**Outcome:**` first sentence as it
is. The reports go into the record's panel block (review_file_format.md, "Review panel", a second round). Then
`review-editor` reads the new issues cold, and its fixes are applied.

Numbers are quoted with where they come from, never made up. Nothing is committed, pushed or posted; no other file is
touched (a claim warning on the records is expected: the second round was asked for, and the main session tells the
curator).

## What the main session checks after

* Read each record's diff, not only the summary: that every new issue meets the bar, that its numbers match the
  reports it cites, and that no closed issue or other text changed.
* For each `**Reflection:**` that names a rule that misled, draft the amendment in the rule's knowledge file for the
  curator to confirm.
* Run `review_page.py check` over the round and `pytest -q tests/test_review_page.py tests/test_internal_references.py`.
* Build the page with `--names` of the round, hand it over (Step 2), and tell the curator per dataset what was
  reopened or fell, and in one line each the decisions that stand.
