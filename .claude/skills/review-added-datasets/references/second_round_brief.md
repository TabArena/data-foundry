# Brief for agents of a second round

A second round ([SKILL.md](../SKILL.md), "A second round") re-reviews datasets whose reviews another curator (or an
earlier round) settled, for a curator who has not looked at them. The main session merges the latest `main` into the
branch that holds the datasets, runs `review_page.py debated --names <the records>`, and hands each agent this brief
with three datasets and their part of the ranked list. It keeps for itself the review page, `CHANGELOG.md` and the
knowledge files. An agent edits only the `## Review` of its records.

## What the brief says

Name the worktree and its branch, the Python to run with (`.venv/bin/python`, or the environment the session built),
the three records (`curation/records/<name>.md`) with their folders (from `v2_path`), the reviewing curator and the
curator(s) who settled them, and the context of the round: the PR, what the datasets replace (a retired record is read
too), and what changed in the rules or the code since the reviews (the CHANGELOG entries since the review dates). Then:

1. **Read.** The record's `## Review` (the issues and their turns, the `**Horizon:**` block, the panel's reports)
   and its `## Comments` (the `CC` lines and Assessments); the definition and its generated README as they are now;
   [principles.md](../../knowledge-curation/references/principles.md) first, then the rule files the decisions cite;
   the precedents (`.claude/skills/knowledge-data-foundry/scripts/decision_register.py`), with an eye on the reviewing
   curator's own earlier calls on similar datasets.
2. **Weigh.** Start from the ranked list (the most debated decisions first) and the panel's disputed points (the
   advocate against the critic, what the mediator handed to the curator). Then double-check the earlier findings: each
   claim the definition and the review make (counts, shares, timings, the use case) against the evidence they cite.
   Then what today's rules and checks say that the panel could not know (a rule added or amended since).
3. **The bar.** An issue only where the reviewing curator could reasonably decide otherwise:
   - the panel disagreed and the call went against the mediator or the panel's recommendation, or the evidence was
     close;
   - a decision departs from a rule or a precedent without a fact that sets the case apart, or is the third exception
     of its kind;
   - a decision that matters was closed with no curator words in the review;
   - the definition or the review claims what the evidence contradicts or does not support, and it bears on a
     decision (the rows, the split, the windows, the metric, a leak, whether to ship);
   - whether the dataset is worth shipping at all, or whether the retirement it replaces was right.

   Not issues: wording, a stale count or sentence that changes no decision, a point already answered with no
   disagreement left. Zero issues for a dataset is a fine result; about 0 to 3 is usual.
4. **Write each issue** ([review_file_format.md](review_file_format.md), "Issues"): at the end of the record's
   numbered issues, under its `**Issues for ...:**` block (not in the panel's own ranked list), with the next number
   the review has not used. The bullets `**Problem:**` (at most three sentences), `**Reopens:**` when it reopens a
   closed issue (its number, the decision, who and when; never edit the closed issue), `**Background:**`, `**Effect on
   the task:**`, `**Experiments:**` (the measured numbers, in a table), `**Consistency:**`, `**Panel:**`, then the
   options table with `(implemented)` on the earlier decision, `**Recommendation:**` (the agent's own view, which may
   be to keep the decision, with why the point still deserves a look) and `**Decision:**`; rule IDs only in footnotes;
   `**Notes for the AI:**` with what to change for another option. A dispute about the windows is a new numbered issue,
   not an edit of the `**Horizon:**` block. Append to `**Main points:**`: "Second round (<date>, for <curator>): issues
   N and M (short names)." Leave the `**Outcome:**` first sentence as it is.
5. **Evidence.** From the record, the panel's reports, the definition and the README. Numbers are quoted with where
   they come from, never made up. Only when the brief says so (the curator asked for a full re-check, or a changed
   rule or check bears on the dataset): `dataset check` and the probes the change touches, with thread caps, output in
   the run folder `local-data-warehouse/_runs/<date>_second_round/` under the agent's own name; never a container
   build.
6. **Check.** `review_page.py check --names <the records>` with no warning or error on the new issues.

Nothing is committed, pushed or posted; no other file is touched (a claim warning on the records is expected: the
second round was asked for, and the main session tells the curator). The agent returns, per dataset, each issue it
opened (number, title, one line on why it is disputed and what it recommends) and one line for each point it weighed
and left closed, then the check's output.

## What the main session checks after

* Read each record's diff, not only the summary: that every new issue meets the bar, that its numbers match the
  evidence it cites, and that no closed issue or other text changed.
* Run `review_page.py check` over the round and `pytest -q tests/test_review_page.py tests/test_internal_references.py`.
* Build the page with `--names` of the round, hand it over (Step 2), and tell the curator what was reopened and what
  was weighed and left closed.
