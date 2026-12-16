---
unique_name: smartshark_release_defect_prediction
name: SmartSHARK release-level defect prediction data (Herbold, Trautsch, Trautsch, Ledel 2022), IND-JLMIV+R labels
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
tags:
- AI-Filled (Verify)
- Non-IID (Grouped)
- Many features
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Panel Data
original_source: Other
year: '2021'
collection_period: 2001-2018
domain: technology & internet
required_split:
- Grouped (NON-IID)
problem_type: Binary Classification
source_links:
- https://doi.org/10.5281/zenodo.5675024
- https://doi.org/10.1007/s10664-021-10092-4
- https://doi.org/10.5281/zenodo.4071448
v2_path: datasets/_dev/tabarena-v0pt2/smartshark_release_defect_prediction/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: file-level defect labels for 398 releases of 38 Apache Java projects, from manually validated bug issues (IND-JLMIV+R), with 4,198 static, process and warning features; a documented, recent form of the defect task `jm1` ships, with label timing and recurring files to handle.
- Source: Herbold, Trautsch, Trautsch and Ledel (TU Clausthal, University of Goettingen), "Problems with SZZ and Features: An empirical study of the state of practice of defect prediction data collection", Empirical Software Engineering, 2022 (doi 10.1007/s10664-021-10092-4; preprint arXiv 1911.08938, read); replication kit on Zenodo (doi 10.5281/zenodo.5675024, v1 2021-11-11, "All materials are licensed under the Apache 2.0 License"): `release-level-data.tar.gz` (616 MB, "labeled with IND-JLMIV+R for the 398 releases") and `DO_NOT_USE_release-level-data.tar.gz` (6M-SZZ labels, which "should not be re-used"). Built from SmartSHARK MongoDB Release 1.0 (doi 10.5281/zenodo.4071448, 2020, 36.2 GB, CC BY 4.0): issue, mailing-list and version-control data of 38 Java Apache projects with manually validated issue types and links. As published (Sec. 5.1): static code metrics, clone metrics, PMD warnings, AST node counts, change and refactoring counts "from the last six months", churn metrics and aggregations; "The data set contains a total of 4198 features"; per file the number of bugs fixed, and a file-by-issue matrix whose column names hold the issue id, its severity and "the date of the last bug fixing commit". Releases per project in Table 4 (for example commons-lang 1.0 to 3.7); release dates, rows per release and the file layout not read (archive not opened).
- Use case: before a release, a project team decides where to spend quality assurance; the paper scores models by Herbold's (2019) cost model, built on "the ratio C between the costs for quality assurance and the cost of defects" (Sec. 5.2); fit direct for release-level QA planning. Regime: the source trains on the other projects and tests on one release (Sec. 5.9: releases with at least 100 files and five defective files, 203 releases), so grouped by project; a temporal split by release within a project is the other reading (USE-10: a known project has history), and the curator picks one.
- Siblings and duplicates: `jm1` (`Yes`, shipped; NASA MDP modules, 2004), `defect_data` (`TBD -> 2nd Tier`, Outdated; the curator: "take one or two representative cases"), `kc2`, `mc1`, `pc1`, `pc3` (`No`, Duplicate), `mozilla4` (`TBD -> 2nd Tier`), `apachejit` (AI `TBD -> Yes`, priority 2: commit-level labels of 14 Apache projects), `unified_bug_dataset` (unscreened: class and file level, five older sets merged). The same family from other sources and units: no duplicate (PROV-4, PROV-7); the curator may want one release-level and one commit-level set. External collections: none found; the curator's Zotero items 93 and 94.
- Better data: found as better data for `defect_data` and `jm1`, and from the curator's Zotero collection (item 93); no further search this round.
- Papers and pages: the EMSE paper; Herbold, Trautsch and Grabowski, "A Comparative Study to Benchmark Cross-Project Defect Prediction Approaches", IEEE TSE (doi 10.1109/TSE.2017.2724538), the Zotero item, whose cross-project procedure the paper reuses on other data: related work, moved here from the links (PROV-12); Trautsch et al. on the SmartSHARK platform.
- Metric: the source evaluates cost bounds (a lower and an upper bound on the cost ratio C, Sec. 5.2, eq. 3) that need lines of code as effort and the file-by-issue matrix, with no single score; it sets recall, precision and F-measure aside and does not adopt MCC. No threshold or cost is fixed (MET-6, MET-7), so the fallback `roc_auc` (MET-8); inputs none.
- Risks for /add-dataset: label maturity: a bug fixed after a training cut must not label a training row (the issue dates ship; SPLIT-9, SPLIT-10, LEAK-24); the same file recurs in every release of a project (SPLIT-29); 4,198 features, many of them aggregations (width is no reason to drop, CLEAN-22); the bug count and the issue matrix define the target and are never features (SEL-5); the 6M-SZZ archive stays unused, as the authors ask.
- Priority: gap 0 (technology & internet has 4 accepted datasets; binary and grouped not thin), use case + (the source names the QA decision and its cost), source + (a peer-reviewed paper with a replication kit), shape + (398 releases, project groups, many features), risk - (label maturity, files recurring across releases).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `defect_data`, `jm1`; the curator's Zotero collection, item 93: "A Comparative Study to Benchmark Cross-Project Defect Prediction Approaches".
- as published: Java source files per release: 398 releases of 38 Apache projects (about 2003-2020), static code, process and warning metrics; release-level-data.tar.gz 616 MB; row and column counts not on the page; target: file is defective in the release, from bug issues validated by issue type and link (IND-JLMIV+R); the 6M-SZZ variant is marked DO_NOT_USE by the authors; access: open.
- Why: Same task as defect_data and jm1 (defect-prone module prediction from code metrics) by the authors of the Zotero CPDP benchmark, with validated labels and the authors' explicit release for re-use
- Adds: Newer (to about 2020 instead of 2004), far larger, curated labels instead of unknown labelling (MDP), project and release structure for a grouped or temporal split

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates (most rows, most features).

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (applied: ages in months and the release year, a protocol line and a note for the next-release link that still gains 0.046 ROC AUC after the rounding, per-file fix dates (31 rows turn defective, 4,074 in all), the target names the 16.8% already reported, fit approximate, notes on `ISSUE_*` at collection, `_improvment` as Jira's "wish" type and the 279 release dates); rebuttal round skipped (the briefs converged); disputed: LEAK-25 (the left cohort cut reads the label), LEAK-9 (a protocol line against a +0.046 link), LEAK-10 (`ISSUE_*` read at collection), MET-1/MET-5 (pooled or within release); for the curator: issues 1-5 (5: two check-warning acceptances). Priority 3: gap 0, use case 0, source +, shape +, risk - (use case: a real QA ranking with an approximate fit and size dominating; source: peer-reviewed kit with validated links; shape: 113,066 rows x 3,260 features, grouped; risk: a protocol-only leak and an open cohort rule).

**Exception to SPLIT-33 (2026-12-14, Andrej):** 10 repeats (30 splits) where the rule asks for 20 at this number of scored units, at any size of the frame. Each repeat draws a new partition of the 38 projects and tests one release of each held-out project, so a repeat varies the projects as well as the releases; a fit costs 112,388 rows by 3,231 features, and the order the 30 splits give is the order the 60 give: re-measured under the declared metric on six separately fitted rankers, in 2,000 draws of 10 of the 20 repeats no pair more than 0.0190 Popt apart changed its 60-split order (the largest gap that flipped is 0.0128, a random order against file size, in 0.4% of draws; 2 of 15 pairs flip at all), and the 30 shipped splits give the 60-split order for every pair measured; a second run over twelve rankers, ten of them transforms of one fit, finds 52 of its 66 pairs more than 0.018 apart and none of them flipping. What the threshold is worth: the six rankers span 0.105 Popt, so 0.019 resolves a fifth of the field, where under the retired metric 0.023 resolved a fourteenth of a wider one; the task probe's five families sit inside 0.060 with the top three inside 0.006, gaps neither 30 nor 60 splits resolve. Serves P6: a benchmark's splits must separate the methods it compares, which that measurement shows they do, at half the compute (19 minutes against 37 for the three fitted models); the price is a wider standard error of a method's mean (0.0078 at 30 splits against 0.0054 at 60, in the declared metric) and 48 releases never scored.

CC (2026-12-14, Andrej): 10 repeats (30 splits) stay as implemented, against the repeats rule's 20; the reason now names the frame's cost (112,388 rows by 3,231 features) and the ranking's measured stability, not the stale "mean over 38 releases", and the rule's cases carry the exception (review issue 10, ok, A).

**Assessment (AI, 2026-12-01):** port onto main's collection facts: `Panel Data`, as the release-level files name each file by its path in every dated release, and most rows are files seen in two or more releases (81% link to the same file in the project's next release; SPLIT-34, panel data first). `Samples: Over Time` and `Time: Dated`: each release's date is in its JSON. `Target: Varying Delay`: a bug counts when its fix comes after the release (median 232 days). `Entities: Recur`: files across releases, releases within projects. `Features: Read Later`: the `ISSUE_*` counts read priority and type as Jira held them at the 2018-2019 collection. `collection_period` 2001-2018 (the kit's 398 releases, 2001-07-14 to 2018-08-17). Split leaf `L-PLACE.groups` with the time basis `UnseenGroup`: a project whose own defect history the model has not seen, 38 projects (the source's cross-project experiment); a later release of a known project stays untested. For the curator: a consistency check on issue 4.

CC (2026-12-02, Andrej): the left cohort cut uses each project's first release with a linked issue in its six-month issue counts, not its first linked bug fix, so the cut no longer reads the label; 279 releases and 112,388 rows remain (review issue 1, change, C).

CC (2026-12-03, Andrej): Review issue 6, D ("go with D, implement it"): the declared split (grouped on `project`, 3x3 folds, each test side one release of each held-out project, the project's other releases out of that fold, `UnseenGroup`) is checked and changed from testing all releases of the held-out projects together: it is the source's own design (one release tested, the other projects' releases in training, Sec. 5.9), and it closes the next-release link in the data (-0.008 ± 0.004 ROC AUC against +0.019 ± 0.003); 64.5% of the rows are never tested (three repeats test up to three releases per project), a warning accepted with the split.

CC (2026-12-03, Andrej): Review issue 2, D, with issue 6's D: the next-release link is closed by the split; the protocol line and its note stay, as the rule asks of every dataset whose later rows carry the label.

CC (2026-12-03, Andrej): the 25 `ISSUE_*` counts are dropped: they sort the linked issues by the priority and type Jira held at the 2018-2019 collection, not at the release, an attribute read after the outcome (review issue 3, change, B).

CC (2026-12-03, Andrej): the declared metric is the mean ROC AUC within each test release (`mean_group_roc_auc`, new in the metric library, with `release` as its group scoring column), as the team ranks one release's files; the pooled ROC AUC is named as the original, and the protocol's repeats rise from 3 to 20 for the releases the metric scores (review issue 4, change, B).

CC (2026-12-03, Andrej): the two check warnings stay unaccepted, as implemented; the few test projects are fine, since the AUC is computed within release over many files (review issue 5, ok, B).

CC (2026-12-04, Andrej): 10 repeats of the 3 project folds (30 splits), not SPLIT-33's 20, as the curator's exception: each repeat's score is a mean over 38 releases, one per project, so more repeats only draw other releases of the same projects; 10 test 222 of the 279 releases and every release of each project with up to 10, and the ranking of methods is stable from 30 splits on; 57 releases (22.6% of the rows) are never tested (review issue 7, change, B).

CC (2026-12-04, Andrej): the declared split (grouped on `project`, 10 repeats of 3 folds, each test side one release of each held-out project, the curator's exception to SPLIT-33's 20 repeats of review issue 7) is checked and signed off as declared.

CC (2026-12-04, Andrej): the declared metric (mean ROC AUC within each test release, `mean_group_roc_auc` with `release` as its group, from context) is checked and signed off as declared.

CC (2026-12-12, Andrej): "Option C: Mean Popt within release, on the source's release filter." The metric is the mean Popt within each test release, with the file's logical lines as the effort (`mean_group_popt`, new in the metric library; `release` its group, a scoring copy of `SM_file_lloc` its effort), scored only on test releases with at least 100 files and five defective files, the source's filter (all rows stay in training); declared as a stand-in for the source's cost-ratio bounds with the effort in logical lines (review issue 8, change, C).

CC (2026-12-12, Andrej): "Option B: Accept it." The few-groups warning (`groups_test_groups_few`, 9 to 16 of 38 projects per test fold) is accepted, with the note of 2026-12-03 as its reason (the score is computed within each test release over many files) and the group probe's 0.805 ± 0.027 on unseen projects against 0.928 on random folds (review issue 11, change, B).

CC (2026-12-13, Andrej): the protocol line names the held-out projects' other releases that stay in the shipped table and the +0.018 ROC AUC a link to a file's later release there would gain; a method that reads them breaks the protocol; no data change (review issue 9, change, B, after his question whether only transductive models could use it).

CC (2026-12-15, Andrej): review issue 13 retired, the protocol line as it stands: the sat-out releases' channel is not a leak, since nothing of the test side reaches training and it needs rows no method is handed (the transductive form of the same link is -0.008 +/- 0.004). The corrected size is already in the definition. No data, split or metric change.
CC (2026-12-16, Andrej): the declared Popt reads a submission by the score per logical line, not by the score itself (review issue 12, change, A): `mean_group_popt` gains a `rank_by` parameter with its tests, and the definition declares `rank_by="score_per_effort"`. The decision the use case makes is which files to read first under a budget in lines, which is the order the curve is normalised against, and participants submit probabilities, so the key is ours to declare. Read by the probability, the same models score 0.040 +/- 0.006 Popt lower (27 of 30 splits) and a single training-side column matches them; under the declared key the model leads every one-column ranker measured and a size-only order collapses to exactly 0.500. No data, split or target change.

**Assessment (AI, 2026-12-12):** second-round marks applied. Issue 8 C: under the declared mean Popt within release on the source's filter, on the 30 shipped splits, file size alone (largest first) scores 0.487, a random order 0.504, untuned LightGBM (200 trees) 0.554, +0.067 ± 0.004 over file size (ahead on 30 of 30 splits) and +0.050 ± 0.011 over random (24 of 30); its probability per logical line scores 0.594. Under the former mean ROC AUC within release file size led untuned LightGBM, 0.834 against 0.811. 192 of the 279 releases (95,243 rows) pass the filter; each split scores 5 to 11 test releases (7.3 on average), 141 releases over the 30 splits; 17 files have 0 logical lines, none defective. Issue 11 B: the warning accepted. Text fixes of the round made in the definition (the cohort's 50 Commons releases, the 3,081 feature copies, the 440 constant measures and 63 `ISSUE_*` counts, the median fix delay of 232 days, the `FOLLOW_UP_END` comment, the `CHANGE_TYPE_*` note, `project` no longer listed as a categorical feature, the reworded metric reason). Issues 9 and 10 stay open.

**Assessment (AI, 2026-12-14):** review panel (full): ship after changes (applied, all of it text: the sat-out-releases channel restated in the declared metric (+0.073 ± 0.018 Popt, 8 of 9 splits, 40% of test rows matched); the repeats exception's stability restated under Popt (in 2,000 draws of 10 of the 20 repeats no pair of six separately fitted rankers more than 0.0190 apart changed its 60-split order) and its compute corrected from a third to half (19 minutes against 37); the scored coverage (141 of the 192 eligible releases over the 30 splits, each 1.55 times, six projects tested but never scored); the release filter read on our label (192 of 279 releases against 213 on the source's) and the 26.8% of a split's test rows in releases it scores nothing on; the refuted F1 sentence (recall, precision and F1 are all only in the replication package); four wrong numbers (median fix delay 232 days, median project 5.5 releases, 4-9% defective from 2003 on, group probe 0.801 ± 0.031) and the record judgment's SM count (2,769 columns, 2,716 of them aggregates); the size note's baselines (`MOSER_revisions` 0.565 and `MOSER_authors` 0.558 at or above untuned LightGBM's 0.554, file size below a random order) and what these splits separate (families yes, tuning not at all, +0.0000 ± 0.0021 over 60 splits); the anomaly bullet widened to all four dispersion families (590 mis-named columns, 0 also their undefined return); the `REFACTOR_*` and `MOSER_weighted_age` notes the second round decided and never wrote; and a time-basis clause on the label rate moving with the release year); rebuttal round skipped (both briefs converged on ship); disputed: whether the metric's ranking key must change now (critic) or is a conceded option (advocate), and which stability run the record quotes (the six separately fitted rankers' 0.0190 Popt, with the twelve-ranker run's 52 of 66 pairs as corroboration); for the curator: issues 12-13.

## Review

**Outcome:** added. File-level defect prediction for 279 releases of 38 Apache Java projects (Herbold et al.,
EMSE 2022, the IND-JLMIV+R labels of the authors' Zenodo kit): 112,388 file-release rows x 3,231 static, warning and
six-month history measures; the target is a validated bug present at the release and fixed in the file within a year
(3.6%); grouped by project, each fold testing one release of each held-out project, the source's cross-project
design; scored by the mean Popt within release (effort in logical lines) on the source's release filter (issue 8, C, 2026-12-12). The AI recommends shipping it.
Already changed after the panel: file ages in whole months and the release by its year, labels from each file's own
fix date, a protocol line against linking a file to its next release, and (2026-12-03, issues 2 and 6, D) a split
that tests one release per held-out project, so a test file's next release is never in the test side and the link
gains nothing. A third panel (2026-12-14) found no validity failure and changed only text; two questions are open,
both on how the task is scored: the metric's ranking key (issue 12) and the size of the sat-out-releases channel the
protocol line names (issue 13).

**Main points:** The left cohort cut now reads the first release with a linked issue, not the first linked fix (issue 1, decided 2026-12-02); the next-release link is closed by testing one release per held-out project, the source's own design (issues 2 and 6, D, decided 2026-12-03); the `ISSUE_*` counts dropped (issue 3), the mean ROC AUC within release declared (issue 4) and the two check warnings
left unaccepted (issue 5), decided 2026-12-03; 30 splits (10 repeats) in place of the repeat rule's 60, the curator's
exception (issue 7, B, decided 2026-12-04).
Second round (2026-12-12): the metric is the mean Popt within release on the source's release filter (issue 8, C) and the few-groups warning is accepted (issue 11, B); the protocol line names the held-out projects' other releases and the +0.018 a link to them would gain (issue 9, B, 2026-12-13); the 10 repeats stay with the frame's cost and the ranking's stability as the reason (issue 10, A, 2026-12-14).
Third round (2026-12-14, for Andrej): issues 12 and 13 (the metric's ranking key, the sat-out releases' measured size).

**Record judgment:** valid, approximate fit (the one-year window is ours); the next-release link is closed by the split and the cohort cut is decided (issues 1, 2, 6). Value: under the declared Popt untuned LightGBM beats file size by +0.067 ± 0.004 (30 of 30 splits), but file size is below a random order there, and the single columns `MOSER_revisions` (0.565) and `MOSER_authors` (0.558) rank at or above the fitted model; under ROC AUC within release file size alone led it (0.834 against 0.811). Quality: 2,769 `SM_*` columns, 2,716 of them aggregates of the same class and method measures (pruning optional), and four of `mynbou`'s dispersion statistics compute something other than their name. Weighed: source +, real use +, size dominance -, width -. Priority 3: gap 0, use
case 0, source +, shape +, risk - (fit approximate, size dominates).

**Issues for Lennart:**

1. **Keep the left cohort cut that uses each project's first linked bug fix?**

   * **Problem:**
     - 62 releases (5,815 rows, all `No`) are dropped because their label year closed before their project's first fix linked to an issue, a date taken from the label.
     - A label-free marker exists in the kit: the project's first release whose files have any linked issue in the six months before it (the `ISSUE_*` counts, which are features).
     - The two markers agree on 54 of the 62 releases, and the label-free one drops 63 releases (6,493 rows).
   * **Effect on the task:** validity; kept, the 62 releases would add 5,815 `No` rows from years when no fix could be recorded; the label-free cut keeps 8 of them and drops 9 others.
   * **Experiments:** label-free cut (a release is dropped when its label year ends before the project's first release with a linked issue): agrees with the current cut on 325 of the 342 releases whose year closes before the 2018 cut-off; 8 dropped now are kept, 9 kept now are dropped. For 13 projects the first linked issue comes later than the first linked fix (up to 9 years for `commons-validator`), so issue links in the six-month counts start late there.
   * **Consistency:** the rule's 2026-10-21 amendment accepts a cut located by a rule that does not read the label (`caracas_cervical_cancer`, `account_debt_south_africa`, `fraud_detection_in_electricity_and_gas_consumption_1m`)[^r1]; the current cut reads it, so A departs unless the recording-start reason is written as an exception, the first of its kind.
   * **Panel:** the builder, the advocate and the domain practitioner keep A: the first linked fix dates when a project started linking issues to commits, a recording event. The critic and the precedent checker want a label-free marker or a reason that does not use the label. The mediator hands it over; it named the kit's own start date as what would settle it; the kit has one only through the issue counts, and it differs from the first fix in 17 releases, so C is not free.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | First linked fix (implemented until 2026-12-02) | drops 62 releases whose year closed before the project's first linked fix | dates the start of linking directly; keeps 8 releases C drops, where issue counts start up to 9 years late | reads the label; an exception to the amended rule, the first of its kind |
     | B | Keep every followed-up release | no left cut | no rule on the label | 5,815 `No` rows from years with no recording |
     | C | First release with a linked issue (implemented) | drops 63 releases (6,493 rows) by the `ISSUE_*` counts | label-free, follows the amendment | 17 releases differ from A; for 13 projects the issue counts start later than the fixes |

   * **Recommendation:** C, which follows the amendment at the cost of 17 releases moved; A if you take the recording-start reason as an exception. **Decision:** A, B or C?

   **Notes for the AI:** on C, in `_clean` replace `recorded_from` by the date of the project's first release with any `ISSUE_*` count > 0 over its files, computed before the cohort cut, and drop releases whose `window_end` falls before it; same in `_decisions`; update the cohort bullet and `task_summary.changes`; re-run `dataset check`, the leak and group probes. The comparison is in the run folder (`panel/work_finisher/cohort_marker.py`). On A, write the exception into the record's comments: the first linked fix stands for the project's start of issue linking, a recording event.

   **Andrej (2026-12-02, change):** Option C: First release with a linked issue.

   **Resolved (2026-12-02, Andrej):** change, C (first release with a linked issue). `dataset.py`: the left cut now reads the date of the project's first release with any `ISSUE_*` count above 0 over its files (computed before the cut, in `_clean` and `_decisions`), so it no longer reads the label; the cohort bullet, the release-date note, the duplicate and column counts, `task_summary.row` and `task_summary.changes` updated. The 17 releases moved as the issue said: 8 kept now (744 rows, none defective, 2002-2012, `commons-lang`, `commons-jexl`, `commons-jcs`, `commons-digester`, `giraph`), 9 cut now (1,422 rows, 29 defective, `commons-io`, `commons-validator`, `parquet-mr`). Left: 112,388 rows (was 113,066), 279 releases (was 280), 38 projects, 4,045 defective (3.6%), 2002-10-04 to 2016-12-31. The 8 releases kept are all `No` because their label year closed before their project's first linked fix: the cut is now blind to the label, and these 744 rows are what it costs.

   [^r1]: **LEAK-25** (Must): "no event" mixed with "not recorded" is a censoring bias: retire unless the recording process can be recovered; recovered includes unrecorded rows located by a rule that does not read the label, and dropped (amended 2026-10-21, Lennart).

2. **Accept a protocol line against linking a file to its next release?**

   * **Problem:**
     - Whole projects sit in one test fold with all their releases, so a participant can match a file to itself in the next release, whose change, bug-fix and issue counts cover months inside the label window.
     - The panel's fix (ages in months, the release by its year, applied) only lowers the gain from 0.053 to 0.046: the syntax-tree and size profile of an unchanged file still finds its next-release row for 77% of rows.
     - So the data still lets a participant gain 0.046 ROC AUC, about twenty times the noise, and only the protocol line, which the benchmark has to enforce, stands in the way.
   * **Effect on the task:** a participant who links rows gains 0.046 ROC AUC (0.788 to 0.834, up in 9 of 9 splits; noise 0.002); the definition's protocol line forbids it; a submission that does it scores higher unless the benchmark catches it.
   * **Experiments:** the task gamer's link re-run on the changed frame (same LightGBM, the shipped splits). Its second exploit, the release's position from the end, used the release dates and is gone with the year (not re-measured).

     2026-12-01, the link rebuilt from the shipped columns only (the gamer's script is not kept): each row is matched to the row of its project with the identical syntax-tree counts and file size and the nearest larger age in months (with the year: a year not earlier), and gets that row's `MOSER_*` change counts and `ISSUE_*` counts as features; untuned LightGBM (200 trees), the shipped 9 splits, links built within each side (a fold holds whole projects). Noise: the same model with one random column added. Mean ± SE over the 9 splits; "match right" is the share of matched test rows whose match is the same file in the project's next release (by the path, which does not ship).

     | Frame | Base ROC AUC | Noise (random column) | Link gain | Splits up | Test rows matched | Match right | Test rows with the file in the next release |
     |---|---|---|---|---|---|---|---|
     | as shipped (release year, ages in months) | 0.777 ± 0.006 | +0.001 ± 0.001 | +0.023 ± 0.004 | 9 of 9 | 57% | 82% | 72% |
     | release year dropped too | 0.774 ± 0.005 | -0.001 ± 0.001 | +0.019 ± 0.004 | 8 of 9 | 57% | 80% | 72% |
     | thinned (option B: releases at least 18 months apart, greedy from the oldest) | 0.756 ± 0.009 | -0.000 ± 0.002 | +0.013 ± 0.003 | 9 of 9 | 19% | 71% | 35% |

     - This rebuild matches fewer rows than the gamer's (57% against 77%) and gains half as much (+0.023 against +0.046); either way the gain stays far above the noise, with the year kept or dropped.
     - Thinning keeps 112 of the 280 releases, 39,027 of the 113,066 rows (35%) and 1,336 of the 4,074 defective files, all 38 projects; the link still gains +0.013 ± 0.003 (9 of 9 splits): the next kept release's counts fall after the label year but still tell which files stay bug-prone.
   * **Consistency:** evaluation leaks that read other test rows are handled by a protocol line, as in `bank_marketing` and `acs_food_stamps_2014_2024_1m`[^e1]; those gain 0.003 to 0.006, this one ten times more.
   * **Panel:** the mediator, the advocate and the critic asked for the protocol line if the gain stayed above noise; nobody weighed a gain of this size.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Protocol line (implemented until 2026-12-03) | the note and the protocol line in the curation comments; ages in months, release year | keeps every release; follows the evaluation-leak rule | the benchmark has to catch a method that links rows |
     | B | Thin the releases | keep per project only releases at least 18 months apart, so the next release's six-month counts fall after the label year | removes the link's information within the label year | keeps 112 of 280 releases and 35% of the rows (1,336 of 4,074 defective); the link still gains +0.013 ± 0.003 |
     | C | Temporal split (decided in issue 6, its C) | test windows on the release date, training only on rows whose label year closed; the protocol line stays | the link gain falls to noise (-0.009 ± 0.006 on three four-month windows of 2016): only 12% of test rows have their next release in the same window | changes the use case to a team with its own history, a split decision that belongs to issue 6; the protocol line is still needed, the rule asks it of every dataset |
     | D | One release per held-out project (implemented; decided in issue 6, its D; added 2026-12-03) | the project folds of A, each test side keeping one release of each held-out project; the project's other releases sit the fold out; the protocol line stays | the link gain falls to noise (-0.008 ± 0.004, 2 of 9 splits up): no test row has its file's next release in the test side; keeps the source's cross-project experiment | test sides of 2,332 to 8,626 rows; 64.5% of the rows never tested (a check warning to accept); custom split code |

   * **Recommendation:** follow issue 6: D with its D, C with its C, both close the link in the data rather than by the protocol alone; A only if issue 6 keeps all releases of a held-out project in one test side, since thinning (B) neither closes the link nor keeps the rows. Changed 2026-12-02 from A alone (temporal split measured) and 2026-12-03 (D measured). **Decision:** A, B, C or D (C and D only with the same letter in issue 6)?

   **Notes for the AI:** on B, keep per project the releases whose next kept release is at least 18 months later (greedy from the oldest), re-run `dataset check`, the leak, group and task probes and `panel/work_finisher/relink.py` in the run folder.

   [^e1]: **LEAK-9** (Should): an evaluation leak, where a model can read other test rows, is fixed in the scoring or by a protocol line the benchmark checks, not in the data; a method that learns from the test block is called out and not benchmarked.

   **Consistency check (AI, 2026-12-01):** in a recheck against main's rules; findings only, the issue stays open.
   - The consistency bullet above compares this gain with protocol lines that gained 0.003 to 0.006; since the review
     panel, protocol lines were kept against far larger gains read from a unit's next row: the next year's premium of a
     test policy (+0.12 on the declared Gini, `spanish_motor_insurance_coverage_level_2022_2024`, Andrej, 2026-11-09)
     and the next loan's default flags (normalized Gini 0.20 to 0.63, `loan_default_prediction_imperial_college`,
     Andrej, 2026-11-10)[^c2-l9].
   - The rule now states the benchmark's protocol for every dataset: it reads only the fold's train side and each test
     row's own features, and a definition where a later row carries the label says so in its notes, as this one
     does[^c2-l9].
   - A file's later release never reaches training for its earlier row, since the whole project sits in one fold, which
     is what the rule on later records of one unit asks; the link stays inside the test fold[^c2-l44].
   - On the shipped rows, 74.4% have a file of the same path in the project's next kept release (the path itself does
     not ship; counted on the source files).

   [^c2-l9]: **LEAK-9** (Should; amended 2026-11-29, Lennart): the protocol covers every row outside a fold; the benchmark reads only the fold's train side and each test row's own features; a definition where a later row carries the label says so in its notes. Mechanisms table: spanish_motor_insurance_coverage_level_2022_2024 (applied, Andrej, 2026-11-09), loan_default_prediction_imperial_college (applied, Andrej, 2026-11-10).
   [^c2-l44]: **LEAK-44** (Should): a later record of the same unit that holds this record's label in a feature carries the label forward; the split keeps a unit's later records out of training for its earlier ones (temporal, or grouped by the unit).

   **Andrej (2026-12-02, discuss):** Sounds like a temporal leak and we even have temporal information, so why don't we do a temporal split then?

   **Answer (AI, 2026-12-02):** a temporal split does remove the link as a measurable leak: on three four-month windows of 2016 the link gains -0.009 ± 0.006 ROC AUC against +0.019 ± 0.003 under the shipped project split, because a file's next release lands in the same test window for 12% of the test rows, against 72% when whole projects are held out; but the temporal split changes the use case, so the choice is issue 6's.
   - Why the project split leaks and the temporal split hardly does: a held-out project brings all its releases into one test fold, so most test rows have their file's next release beside them. A test window of a few months is shorter than a project's release cycle (median 164 days), and releases after the window are not in the fold, so few pairs remain. The one-year gap keeps every unsettled label out of training (SPLIT-10), so no bug labels a training row and a test row at once.
   - We have the temporal information: each release's date ships in the source (the frame keeps the year). With the one-year gap, a window trains on at least half the rows only from January 2016 on, and the follow-up ends with 2016, so the windows that meet the split rules all lie in 2016: three four-month windows train on 53%, 61% and 69% of the rows, each on its own training side, with 6,740 to 10,894 test rows (the scored unit of the pooled ROC AUC is the row, so far above 33)[^a2-s14].
   - Across or within projects: across all projects (each project's own earlier releases and the other projects' in training) meets the rules. Holding out the test window's projects as well (other projects' earlier releases only) trains on 22% to 42% of the rows, under the 30% floor in one window, so it is no option.
   - Measured on the new cohort (issue 1, 112,388 rows): the link rebuilt from the shipped columns as on 2026-12-01 (each row matched to the row of its project with the identical syntax-tree counts and file size and the nearest later age in months; that row's `MOSER_*` and `ISSUE_*` counts added as features), built within each side; untuned LightGBM (200 trees); the project a feature under the temporal splits (a known project). Noise: the same model with one random column. Mean ± SE over the folds or windows (one fit per window, so a window's noise is ±0.01).

   | Split | Splits | Training share | Test rows (releases) | Base ROC AUC | Noise | Link gain, pooled | Link gain, within release | Test rows with the file's next release in the same test side | Test rows matched | Match right |
   |---|---|---|---|---|---|---|---|---|---|---|
   | projects held out (shipped, 3 x 3) | 9 | 67% | about 37,500 (93) | 0.777 ± 0.007 | +0.001 ± 0.001 | +0.019 ± 0.003 (9 of 9) | +0.026 ± 0.002 (9 of 9) | 72% | 56% | 81% |
   | four-month windows from 2016-01, -05, -09, all projects | 3 | 53%, 61%, 69% | 6,740-10,894 (12-16) | 0.817 ± 0.028 | +0.004 ± 0.002 | -0.009 ± 0.006 (1 of 3) | +0.002 ± 0.001 (2 of 3) | 12% | 10% | 54% |
   | quarter windows of 2016, all projects | 4 | 53% to 70% | 4,256-7,649 (6-13) | 0.827 ± 0.029 | +0.001 ± 0.003 | -0.004 ± 0.006 (2 of 4) | -0.004 ± 0.004 (1 of 4) | 8% | 9% | 59% |
   | half-year windows from 2015-07 (issue 6, B), all projects | 3 | 44%, 53%, 66% | 11,422-15,272 (18-24) | 0.798 ± 0.024 | -0.008 ± 0.005 | -0.007 ± 0.006 (1 of 3) | +0.006 ± 0.005 (2 of 3) | 33% | 27% | 85% |
   | four-month windows, other projects only | 3 | 22%, 32%, 42% | 6,740-10,894 (12-16) | 0.802 ± 0.022 | -0.002 ± 0.007 | -0.000 ± 0.010 (2 of 3) | +0.001 ± 0.009 (2 of 3) | 12% | 10% | 54% |

   - Under the project split the leak is real and the earlier work was not too lenient in size, rather the other way: on the new cohort this rebuild gains +0.019 (the panel's matcher +0.046 on the old cohort, not re-run); within release, the score of issue 4's B, it gains +0.026. Under the windows no gain shows above the window's noise; the link can reach at most the 8% to 12% of test rows it finds, so even a perfect link would move the pooled score little.
   - What the temporal split costs, for issue 6: the use case becomes a team ranking its next release with its own project's history, not the source's cross-project experiment; all windows lie in 2016, so one year stands for the deployment period and the window count stays at 3 or 4 against a target of 9 (the gap and the 50% floor stop more)[^a2-s15]; and if issue 4 takes the within-release score, the scored unit becomes the release and 12 to 16 per window fall under the 33 the rule asks, an exception the curator would have to sign.
   - The protocol line stays under either split: the rule states the protocol for every dataset and asks a definition whose later rows carry the label to say so[^c2-l9]; under the windows it guards 12% of the test rows instead of 72%.
   - Model ranking under the four-month windows: file size alone 0.834 ± 0.020 pooled, untuned LightGBM 0.817, as under the project split (issue 4): the split does not change how little the task separates models from size.

   [^a2-s14]: **SPLIT-14** (Must): at least 3 windows, each training on at least 50% of the rows (a curator's exception down to 30%), each test window with at least 33 scored units, each window on its own training side.
   [^a2-s15]: **SPLIT-15** (Should): the newest window is always tested; the others follow the use case, spread over the history where it allows, aiming at the count an IID split would get; fewer are accepted, never under 3, with the reason in the splits comment.

   **Resolved (2026-12-03, Andrej):** D, with issue 6's D. The split tests one release of each held-out project per fold, so no test row has its file's next release in the test side (link gain -0.008 ± 0.004 against +0.019 ± 0.003); the protocol line and the note stay, the note now saying the split closes the link.

3. **Keep the `ISSUE_*` counts, whose priority and type are as Jira held them at collection?**

   * **Problem:**
     - The 25 `ISSUE_<priority>_<type>` counts sort the issues linked in the six months before the release by the priority and type they had in 2018-2019, not at the release.
     - The kit has no history, so a retyping after the release cannot be shown or ruled out.
   * **Effect on the task:** they add 0.0016 ROC AUC, below the noise of 0.002: whatever was retyped carries little.
   * **Experiments:** one grouped run (untuned LightGBM, the shipped 9 splits) with and without the 25 columns: 0.7882 against 0.7866, higher in 6 of 9 splits.
   * **Consistency:** a soft leak of an attribute read late is kept with a note when the data shows little gain[^l1]; the across-datasets item on late-filled values covers the rule.
   * **Panel:** the column auditor and the advocate keep them with the note (the standard "prior bugs" feature, best single column 0.626); the critic wants them measured first and dropped if they matter.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with a note (implemented) | the 25 counts stay; the note names the collection date | the prior-bug counts of the defect literature | type and priority may have changed after the release |
     | B | Drop them | 25 columns out | no attribute read after the release | loses the issue history the source uses |

   * **Recommendation:** A: the measured gain is at noise, so a late retyping cannot move the ranking much. **Decision:** A or B?

   **Notes for the AI:** on B, drop the columns starting with `ISSUE_` in `_clean` (step 4), update `task_summary.known` and the note, re-run `dataset check`. The run is `panel/work_finisher/issue_ablation.py` in the run folder.

   [^l1]: **LEAK-10** (Must): a feature holds only what existed at the prediction point; attributes looked up after the outcome are out unless the data shows they did not change.

   **Andrej (2026-12-03, change):** Option B: Drop them. This is a leak, so we need to drop them.

   **Resolved (2026-12-03, Andrej):** change to B, drop the `ISSUE_*` counts. dataset.py: step 4 of `_clean` drops
   every `ISSUE_` column after the cohort cut (the cut of issue 1 still reads them, before the drop, and keeps the
   same 279 releases and 112,388 rows); 3,230 measures and the release year remain. `known`, `changes`, the
   prediction-point, dropped-columns and next-release bullets are updated, and the notes on the `ISSUE_*` counts and
   on `_improvment` (one of them) are removed. The earlier answer kept them on a gain at noise (0.0016 ROC AUC); that
   was too lenient: the counts hold an attribute read years after the release, and the kit cannot show it unchanged,
   which LEAK-10 asks before such an attribute stays. The tag `Features: Read Later` named only these counts and is
   removed.

4. **Score ROC AUC pooled over all held-out files, or within each release?**

   * **Problem:**
     - The quality-assurance team ranks the files of one release, but the pooled score also rewards telling projects and releases apart.
     - Within release, file size alone (logical lines) scores 0.821 against 0.811 for untuned LightGBM; pooled both score about 0.783.
   * **Effect on the task:** B scores the decision as the team makes it; under it the size baseline beats an untuned model, so the task would separate models by little unless tuned models gain.
   * **Experiments:** mean ROC AUC over the 261 held-out releases with both classes, against pooled, on the shipped splits (claim auditor, builder).
   * **Consistency:** B follows `protein_model_quality_rf_pcp` and `huesken_sirna_efficacy`, the two within-unit exceptions to the metric rule; this would be the third, so the rule's amendment is due[^m1]. `github_pull_request_acceptance` issue 1 asks the same question (pooled or within project); decide the two alike. The rule's change is the across-datasets item **Scoring within groups**; this issue decides only this dataset.
   * **Panel:** the advocate, the critic, the domain practitioner and the precedent checker favour B; the domain practitioner names an effort-aware score as a further option. A is the standard fallback with no new code.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Pooled ROC AUC (implemented) | one ROC AUC over all test files of a fold | standard fallback, no new code | mixes projects and releases the team never compares |
     | B | Mean ROC AUC within release | `release` kept as a scoring column, ROC AUC per release averaged | the unit the team acts on; the source scores per release | new metric code with tests; the size baseline beats untuned LightGBM |

   * **Recommendation:** B, decided alike with `github_pull_request_acceptance` issue 1; the rule's amendment is in **Scoring within groups**. **Decision:** A or B?

   **Notes for the AI:** on B, keep the release name as a scoring column (never a feature), declare the within-group ROC AUC metric with its tests, write the amendment of the metric rule (third within-unit exception), re-run `dataset check` and the task probe, and check that tuned models still separate from `SM_file_lloc` (0.821).

   [^m1]: **MET-1** (Must): the declared metric scores the real task, at the unit the actor acts on. **MET-5** (Should): a paper's metric is the source's only when it is one deliberate choice; otherwise the fallback, with the reported metrics in the reason.

   **Consistency check (AI, 2026-12-01):** written in the port onto main; findings only, the issue stays open.
   - The metric rule this issue waited for is now written: where the rows fall into groups that are a column of the
     table and the actor acts inside one group at a time, the source's metric is computed within the group; where the
     source names no metric, these two facts settle it[^c-met18].
   - Here the source ranks by no single metric (the definition declares the fallback), the team ranks the files of one
     release, and option B keeps the release as a scoring column, so the written rule reads as B.
   - The rule asks the declaration to report the share of the target's variance between releases and what a predictor
     that knows only each release's defect rate scores pooled; neither is measured yet, and the port fitted no model.
   - The metric registry has no within-group ROC AUC yet (its within-group metrics are a correlation, a normalised
     RMSE and a top-k overlap), so B still needs the metric code the notes name.

   [^c-met18]: **MET-18** (Should; narrows MET-4 and MET-5): score inside the group when the rows come in groups the
     actor works within; the group is a column of the table and the actor acts inside one group at a time. These
     settle the metric where the source names none: the source's metric computed within the group, the pooled score
     named as the original from context (MET-11).

   **Consistency check (AI, 2026-12-01):** in a recheck against main's rules, the two numbers the within-group rule asks
   the declaration to report, counted on the shipped rows (no model fitted); findings only, the issue stays open.

   | Measure | Value |
   |---|---|
   | share of the target's variance between releases (between projects) | 2.4% (0.9%) |
   | pooled ROC AUC of each release's own defect rate (the group-mean predictor) | 0.721 |
   | pooled ROC AUC of `SM_file_lloc` alone | 0.784 |
   | mean ROC AUC of `SM_file_lloc` within release (261 releases with both classes) | 0.821 |
   | untuned LightGBM, pooled (task probe, 5 of 9 splits, 2026-12-01) | 0.785 |

   - The release holds little of the variance, yet its own defect rate alone reaches 0.721 pooled, 78% of LightGBM's
     gain over 0.5; a model cannot know that rate for an unseen project, but the pooled score pays for whatever part of
     it the features carry[^c4-met18].
   - The claim audit's size numbers hold on today's data (0.7835 pooled, 0.8212 within release).

   * **Experiments:** 2026-12-01, file size against untuned and tuned LightGBM on the shipped 9 splits; within release
     is the mean ROC AUC over a fold's held-out releases with both classes (58 to 121 per fold). Tuned: six settings
     (leaves 7 to 63, column share 0.1 to 0.5, one with extra trees), early stopping up to 2,000 trees on a hold-out of
     a quarter of the training projects, the setting chosen by the within-release score there, then refitted on the
     whole training side. Mean ± SE over the 9 splits (the 3 repeats reuse the same 38 projects, so the SE is
     optimistic).

     | Model | Pooled ROC AUC | Within release | Within release, minus file size | Splits above file size (within) |
     |---|---|---|---|---|
     | `SM_file_lloc` alone | 0.788 ± 0.008 | 0.824 ± 0.008 | | |
     | LightGBM, untuned (200 trees) | 0.777 ± 0.006 | 0.801 ± 0.009 | -0.023 ± 0.003 | 0 of 9 |
     | LightGBM, tuned | 0.796 ± 0.006 | 0.827 ± 0.009 | +0.003 ± 0.002 | 7 of 9 |

     - Tuning gains +0.026 ± 0.002 within release over the untuned model (9 of 9), but only reaches file size: +0.003,
       under two SE. Pooled, the tuned model is ahead of file size by +0.008 ± 0.003 (8 of 9).
     - So under B the task separates models from the size baseline by about nothing at this tuning; B's con (the size
       baseline beats untuned LightGBM) holds for tuned LightGBM too, as a tie. The recommendation is unchanged: the
       score follows the team's unit; how far a model gets past size is what the benchmark would measure.

   [^c4-met18]: **MET-18** (Should): where the source names no metric, the group column and an actor who acts inside one group settle it; the share of variance between groups and the group-mean predictor's pooled score are reported as evidence of size, not as a gate.

   **Andrej (2026-12-03, change):** Option B: Mean ROC AUC within release.

   **Resolved (2026-12-03, Andrej):** change to B, mean ROC AUC within release. The metric library gains
   `mean_group_roc_auc` (ROC AUC within each group, averaged; a group with one class left out; NaN when none has
   both), tested against scikit-learn's `roc_auc_score` group by group on random inputs (to 1e-9), on cases computed
   by hand and on 1M rows, and checked by the stability tests every metric runs. dataset.py: `release` stays in the
   table as a category, the metric's `group` scoring column and the split's release key, never a feature; the metric
   is declared from context with the pooled ROC AUC named as the original and the two MET-18 numbers in its reason;
   the fit reason no longer names the pooled score, and the size note gives the numbers under the new metric. With
   the release as the scored unit, the protocol counts some 186 training releases and so gives 20 repeats in place
   of 3 (60 splits, each still testing one release of each held-out project); 9 of the 279 releases (3.5% of the
   rows) are never tested, against 64.5% before, and the accepted `splits_rows_never_tested` text says so.
   - The two MET-18 numbers and the baselines on the 60 shipped splits (mean ± SE over splits; within release is the
     mean over a test fold's releases with both classes, 11.0 of 12.7 on average):

     | Measure | Pooled ROC AUC | Mean ROC AUC within release |
     |---|---|---|
     | share of the target's variance between releases (projects) | 2.4% (0.9%) | |
     | each test release's own defect rate | 0.726 ± 0.007 | 0.500 |
     | file size alone (`SM_file_lloc`) | 0.807 ± 0.006 | 0.834 ± 0.003 |
     | LightGBM, untuned (200 trees) | 0.790 ± 0.006 | 0.810 ± 0.004 |
     | LightGBM minus file size (splits ahead) | -0.017 ± 0.003 (15 of 60) | -0.024 ± 0.003 (4 of 60) |

   - Task probe under the declared metric (5 of the 60 splits) and leak probe (3 splits; copies on all 60):

     | Probe | Result |
     |---|---|
     | Task: mean ROC AUC within release, dummy / linear / selected linear / random forest / LightGBM / one feature | 0.500 / 0.680 / 0.780 / 0.804 / 0.820 / 0.776 |
     | Task: pooled ROC AUC, same order | 0.500 / 0.647 / 0.761 / 0.775 / 0.793 / 0.762 |
     | Task: LightGBM beats the dummy | 100% of the splits; spread LightGBM - linear +0.293 (paired SE 0.022); flags none |
     | Leak: all features / best single feature (`SM_method_nl_sum`) | 0.795 / 0.796 |
     | Leak: number format alone / nearest-neighbour distance alone | 0.758 / 0.715 |
     | Leak: test rows with an exact feature copy in training | 0.0% |

   - Under the declared metric file size stays ahead of untuned LightGBM within release, as the earlier answer found
     for the tuned model's tie; how far a model gets past size is what the task measures.

5. **Accept the two check warnings, few test projects and the Gini value -1?**

   * **Problem:**
     - 38 projects leave 10 to 14 per test fold, so the check warns about few groups (group probe: 0.790 grouped against 0.927 IID, a signal across projects).
     - -1 in `SM_method_numpar_gini` (9.9% of rows) is a real value of `mynbou`'s formula (two values, one of them 0), not a missing marker.
   * **Effect on the task:** none on the data; the acceptances record why the warnings stand.
   * **Panel:** the builder, the precedent checker and the mediator accept both with the builder's texts.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept both with the builder's texts | both warnings accepted with the texts in the notes below (written into `dataset.py` on yes) | follows the definitions that accept few groups; the reason stays with the data | none found |
     | B | Leave them unaccepted (implemented) | the warnings stay open in `dataset check` | none found | two warnings with nothing to fix |

   * **Recommendation:** A. **Decision:** accept both warnings with these texts, yes or no?

   **Notes for the AI:** on yes, write into `accepted_check_warnings` in `dataset.py`:
   `groups_test_groups_few`: "38 Apache projects are all the source has (10-14 held out per fold), and a project without its own defect data is the use case. The signal across projects is real: random forest 0.769 and LightGBM 0.697 ROC AUC on unseen projects (group_probes.py, 17 projects sampled, 2026-11-08), LightGBM 0.754-0.814 on all six grouped folds of the builder's check; every fold holds hundreds of defective files."
   `dataset_missing_value_sentinel`: "`SM_method_numpar_gini = -1` is a real value of the source's gini formula (mynbou aggregation.py): two methods, one without parameters (median 2 method declarations, minimum parameters 0 on those rows); not a missing-value code."
   Then re-run `dataset check`.

   **Consistency check (AI, 2026-12-01):** in a recheck against main's rules; today's `dataset check` gives both
   warnings again, still unaccepted; findings only, the issue stays open.
   - Today's group probe ran on all 38 projects and the shipped 3 x 3 folds; its numbers can replace the 17-project
     sample of 2026-11-08 in the few-groups text:

     | Group probe, 2026-12-01 (ROC AUC) | Value |
     |---|---|
     | LightGBM, grouped folds | 0.790 ± 0.014 |
     | LightGBM, random folds | 0.928 ± 0.003 |
     | across projects: LightGBM, random forest, linear, 5 nearest neighbours | 0.777, 0.768, 0.617, 0.565 |

   - The few-groups acceptance follows from the split of issue 6: with its A it stands, with its B the groups and the
     warning go[^c5-split].
   - The sentinel is unchanged: `SM_method_numpar_gini = -1` on 9.9% of the rows.

   [^c5-split]: **SPLIT-36** (Should): the split is the leaf of the decision tree; a warning that follows from the chosen split is accepted with that decision.

   **Andrej (2026-12-03, ok):** The few groups are perfectly fine here since we still have many samples overall and actually compute the AUC on a within-project level.

   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (B), the two warnings are not written into
   `accepted_check_warnings`. Nothing changed for this issue. Today's check gives `groups_test_groups_few` (9 to 16
   projects per test fold under issue 6's split); the sentinel warning on `SM_method_numpar_gini` does not fire in
   today's check (the check flags a sentinel-looking value only where it is the column's most common one).

6. **Hold out whole projects, or test each project's later releases on its earlier ones?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the split is now decided by walking the tree from
     the use case, the screening left this choice to the curator, and no curator has made it.
   * **Problem:**
     - The definition holds out whole projects, the source's cross-project experiment, and argues against a split by release date that a one-year label gap leaves 28%, 36% and 53% of the rows for training.
     - That holds for yearly windows only: with half-year windows, about one release cycle (median 164 days between a project's releases), three windows from July 2015 train on 44%, 53% and 66% of the rows, every training label closed.
     - So the choice rests on the use case alone: a team without defect data of its own, or a team ranking its next release with its own project's history, which the domain practitioner called the more common practice.
     - A as implemented departs from the source in one point, and that point carries issue 2's leak: the source tests one release at a time ("all data from projects other than the release for training, the data from the release itself for testing", Sec. 5.9), A tests all releases of a held-out project together, so 72% of test rows have their file's next release beside them. D keeps the source's design and closes the link (added 2026-12-03).
   * **Effect on the task:** A tests the step to a new project and never a later release of a known one; B tests later releases of the projects with their own earlier releases in training, and the next-release link of issue 2 would then also reach later windows.
   * **Experiments:** counts on the shipped rows (no model fitted); a training row counts only when its label year closed before the window starts:

     | Test window | Test rows | Test projects | Defective | Training share of all rows |
     |---|---|---|---|---|
     | 2014, a year | 19,247 | 21 | 446 | 27.6% |
     | 2015, a year | 25,694 | 20 | 886 | 36.2% |
     | 2016, a year | 27,177 | 22 | 977 | 53.2% |
     | 2015, July to December | 11,422 | 14 | 334 | 44.1% |
     | 2016, January to June | 15,272 | 16 | 539 | 53.2% |
     | 2016, July to December | 11,905 | 15 | 438 | 65.9% |

     Scores under B (2026-12-01): untuned LightGBM (200 trees) per window, trained on the rows whose label year closed
     before the window, with the project as a feature (a known project) or without it; on the same test rows, the same
     model trained only on the other projects' rows (all years), the cross-project setting of A. Pooled / within-release
     ROC AUC; mean ± SE over the 3 windows.

     | Test window | File size alone | B, project a feature | B, no project feature | Other projects only (as A) |
     |---|---|---|---|---|
     | 2015, July to December | 0.780 / 0.823 | 0.765 / 0.809 | 0.761 / 0.818 | 0.769 / 0.802 |
     | 2016, January to June | 0.811 / 0.822 | 0.811 / 0.820 | 0.810 / 0.824 | 0.772 / 0.791 |
     | 2016, July to December | 0.846 / 0.846 | 0.847 / 0.849 | 0.842 / 0.840 | 0.824 / 0.831 |
     | mean ± SE | 0.812 ± 0.019 / 0.830 ± 0.008 | 0.808 ± 0.024 / 0.826 ± 0.012 | 0.804 ± 0.023 / 0.827 ± 0.007 | 0.788 ± 0.018 / 0.808 ± 0.012 |

     - The project's own history helps: B beats the other-projects model on the same rows by +0.020 ± 0.012 pooled and
       +0.018 ± 0.006 within release (3 of 3 windows within release).
     - Under B the untuned model does not pass file size (-0.005 ± 0.005 pooled, -0.004 ± 0.005 within release), as
       under A (issue 4). Recommendation unchanged: the numbers support either use case and do not pick one.

     Option D (2026-12-03): the shipped project folds (3 x 3, the same training sides as A), each test side keeping one
     release of each held-out project (each repeat the next release of a fixed shuffle of the project's releases); the
     project's other releases sit the fold out. The link rebuilt as in issue 2's answer (each row matched within its side to
     the row of its project with the identical syntax-tree counts and file size and the nearest later age in months; that
     row's `MOSER_*` and `ISSUE_*` counts added); untuned LightGBM (200 trees). Mean ± SE over the 9 splits; A's link figures from issue 2's answer, its
     within-release and file-size scores re-read on the same splits.

     | Split | Training share | Test rows (releases) per split | Base ROC AUC, pooled / within release | Noise | Link gain, pooled | Link gain, within release | Test rows with the file's next release in the test side | File size alone, pooled / within release |
     |---|---|---|---|---|---|---|---|---|
     | A, all releases of the held-out projects (shipped) | 67% | 15,503-60,508 (46-129) | 0.777 ± 0.007 / 0.800 ± 0.006 | +0.001 ± 0.001 | +0.019 ± 0.003 (9 of 9) | +0.026 ± 0.002 (9 of 9) | 72% | 0.786 ± 0.006 / 0.821 ± 0.006 |
     | D, one release per held-out project | 67% | 2,332-8,626 (9-16) | 0.777 ± 0.020 / 0.809 ± 0.010 | -0.004 ± 0.002 | -0.008 ± 0.004 (2 of 9) | -0.003 ± 0.004 (3 of 9) | 0% | 0.787 ± 0.021 / 0.824 ± 0.009 |
     | D's test rows, the link built over all releases of the held-out projects (as under A) | 67% | as D | as D | as D | +0.004 ± 0.005 (6 of 9) | +0.012 ± 0.006 (7 of 9) | 46% | as D |

     - Under D the link has nothing to reach: the matcher still links 2.3% of test rows, all to another file of the same
       release, and none of them right. On the same test rows the link built as under A gains again (within release
       +0.012, 7 of 9), so the gain comes from the split, not from the rows D picks.
     - D tests 46,048 rows over the 9 splits (A: 337,164); 7 to 16 releases per split have both classes, under the 33
       scored units if issue 4 scores within release, as under C. Untuned LightGBM stays at or below file size, as
       under A and C (issue 4).
     - `dataset check` on a trial build of D: 0 errors; the few-groups warning of issue 5 as under A, and one new
       warning: 72,507 rows (64.5%) are never tested, since 3 repeats test at most 3 releases of each project
       (`splits_rows_never_tested`, accepted with the split if D is chosen).
     - Probes on the trial build of D: leak, 0.0% of the 46,048 test rows with an exact copy in training, the best single
       feature 0.792 against 0.782 for all; task (5 of 9 splits), LightGBM 0.793, random forest 0.769, linear 0.645, as
       under A (0.789, 0.772, 0.642), the smallest class in a test side 63 rows (A: 422); group, unchanged (it reads the
       project folds, not the test sides).
   * **Consistency:** the tree reaches the project split when the use case meets projects the data does not hold, and windows on the release date when it meets later releases of the projects it holds, with your exception for a window under half[^s6-tree][^s6-floor]; for a known project its own history is then a legitimate input, and the label gap keeps unsettled labels out of training[^s6-use10][^s6-gap].
   * **Panel:** the split auditor, the advocate and the domain practitioner backed the project split, the practitioner noting that most teams that care have their own history; the definition rejected a split by date on the yearly windows only.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Whole projects held out (implemented until 2026-12-03) | grouped by project, 3 x 3 folds | the source's own experiment; no exception needed; a file's releases stay in one fold | a later release of a known project stays untested; 10 to 14 test projects per fold |
     | B | Half-year windows on the release date | temporal, three windows from July 2015, training only on rows whose label year closed | tests a team with its own history; follows the time order | needs your exception for the 44% window; 14 to 16 projects per window; the source's cross-project experiment untested |
     | C | Four-month windows of 2016 on the release date (added 2026-12-02) | temporal, windows from 2016-01-01, 2016-05-01 and 2016-09-01, training only on rows whose label year closed | tests a team with its own history; every window trains on at least 50% (53%, 61%, 69%), no exception; issue 2's link falls to noise (-0.009 ± 0.006, 12% of test rows with the next release in the window) | all windows in one year; 3 windows against a target of 9; 12 to 16 releases per window, under 33 if issue 4 scores within release; the source's cross-project experiment untested |
     | D | One release per held-out project (implemented; added 2026-12-03) | grouped by project, 3 x 3 folds as A; each test side keeps one release of each held-out project, the project's other releases sit the fold out | the source's own design (one release tested, the other projects in training); issue 2's link falls to noise (-0.008 ± 0.004, 0% of test rows with the next release in the test side); 9 splits, no exception | 2,332 to 8,626 test rows per split; 64.5% of the rows never tested (a warning to accept); 9 to 16 releases per split, under 33 if issue 4 scores within release; a custom `_make_splits`; a later release of a known project untested |

     Effort for B or C: a temporal declaration on the release date, the gap, the time basis and the record's split tags.
     Effort for D: a `_make_splits` of about 15 lines (written and checked in a trial build), the release kept as a
     number for the split only and dropped from the shipped frame.

   * **Added (AI, 2026-12-02):** option C, from issue 2's answer of today (Andrej asked there why not a temporal split, since the leak is temporal and the data is dated): the windows that meet the floor without your exception all lie in 2016, and they close issue 2's link in the data; the measurements are in issue 2's answer.
   * **Added (AI, 2026-12-03):** option D, after Andrej asked whether the source's cross-project experiment can be tested without the link: A pools all releases of a held-out project in one test side, the source tests one release; D does as the source and closes the link in the data.
   * **Recommendation:** D, changed 2026-12-03 from C: with the link closed under D as under C, the leak no longer picks the split; D is the source's design and keeps 9 splits without an exception, where C rests on three windows of 2016. C if you want the team ranking its next release with its own history, the more common practice. A no longer: it leaves the link to the protocol line. **Decision:** A, B, C or D?

   **Notes for the AI:** on A, a CC line naming the use case (a team without its own defect data); issue 5's
   few-groups acceptance follows. On B, keep `release_date` as the split column (no input; `release_year` stays one),
   declare `temporal` with test windows starting 2015-07-01, 2016-01-01 and 2016-07-01 of six months each and
   training only on rows whose release date plus 365 days falls before the window, `split_leaf = "L-ORDER.exception"`,
   the 44% window in `splits_comment` with your CC line and `splits_train_under_half` accepted with its date; set
   `required_split` and the `Non-IID` tag to temporal, drop issue 5's few-groups acceptance, re-run `dataset check`,
   the task, leak and later-rows probes, and re-weigh issues 2 and 4. The counts come from the source files with the
   cohort of `_clean`.
   On C, the same as B with test windows starting 2016-01-01, 2016-05-01 and 2016-09-01 of four months each, the leaf
   `L-ORDER` without the exception (no `splits_train_under_half`), and `splits_dimensions_off_protocol` accepted with
   the reason (3 windows against 9: the one-year gap and the 50% floor leave only 2016); issue 2 then takes its C.
   On D, in `dataset.py`: `release_id` (the release as category codes) kept in `_clean` and left out of the
   column-copy check; `_make_splits` on the grouped default's folds, one release per held-out project
   in each test side, dropping `release_id` from the returned frame; the new `splits_comment`; `split_leaf` stays
   `L-PLACE.groups`; update `task_summary.split`, the grouping definition and the time-basis text; accept
   `splits_rows_never_tested` with the reason (one release per held-out project, as the source); issue 5's few-groups
   acceptance stays; re-run `dataset check`, the leak, task and group probes; issue 2 then takes its D.

   **Andrej (2026-12-03, change):** go with D, implement it.

   **Resolved (2026-12-03, Andrej):** change, D (one release per held-out project). `dataset.py`: `release_id` kept in `_clean` for the split only; `_make_splits` takes the grouped default's project folds (3 x 3) and keeps in each test side one release of each held-out project (each repeat the next release of a fixed shuffle of the project's releases), the project's other releases out of that fold, and drops `release_id` from the shipped frame; `splits_comment`, `task_summary.split`, the grouping definition, the time-basis text and the protocol note updated; `splits_rows_never_tested` accepted (64.5% of rows never tested). `split_leaf` stays `L-PLACE.groups`. Issue 5's few-groups warning is still open.

   [^s6-tree]: **SPLIT-36** (Should): the split is the leaf the decision tree reaches from the record's collection type, the use case first. Panel data: units of a place or group the data does not hold go to the place step (`L-PLACE.groups` with several groups); later occasions of the same units on a shared calendar go to the order and windows step, where a window under half needs a person's exception (`L-ORDER.exception`).
   [^s6-floor]: **SPLIT-14** (Must): at least 3 windows, each training on at least 50% of the rows; a window under 50% is the curator's exception for that dataset, down to 30%.
   [^s6-use10]: **USE-10** (Must): decide from the use case whether the entity is new or known; for a known entity its history is legitimate and the split temporal; a cold start is tested by a grouped split.
   [^s6-gap]: **SPLIT-10** (Should): when a label is known only some time after its row, training holds only rows whose outcome window has closed before the test window.

7. **Keep 60 splits (20 repeats), or test with fewer?**

   * **Raised (2026-12-03):** Andrej's mark on the declared split; the definition stays as implemented until decided.

   **Andrej (2026-12-03, discuss):** 60 splits are quite a lot. Are you sure we need that many?

   **Answer (AI, 2026-12-03):** No: 30 splits (10 repeats) give the same model order as 60 for every pair of models
   more than 0.018 apart, in every one of 2,000 random draws of 10 of the 20 repeats, and their means lie within 0.002
   of the 60-split means; the one pair that flips is file size against a slower LightGBM, a tie that 60 splits do not
   resolve either (ahead on 32 of 60 splits).
   - Why 60: each split tests one release of each held-out project (issue 6, D), and since the metric became the mean
     ROC AUC within release (issue 4, B) the protocol counts releases as the scored unit. A training side of some 186
     releases is under 500 units, so the protocol's count gives 20 repeats of 3 folds[^s7-repeats]; with the project
     as the unit (38) it gave 3 before, which left 64.5% of the rows untested.
   - The scores vary mostly with which releases are tested, not with the training side: the ROC AUC of one release
     differs between releases by an SD of 0.095 (LightGBM slow, below), and the same release tested in different
     repeats by 0.018. Repeats add distinct releases while each project cycles through a fixed shuffle of its
     releases (median 5 releases per project, at most 25), so after 10 repeats most further tests re-test a release.
   - Measured on the shipped 60 splits: file size alone (`SM_file_lloc`), a logistic regression (signed log, standard
     scaling, L2, C = 0.01), LightGBM default (200 trees) and LightGBM slow (800 trees, learning rate 0.02, 15 leaves,
     a fifth of the columns per tree, row subsampling 0.8; nothing chosen on the data). Fewer splits are the first 3,
     5 or 10 repeats, as the protocol would draw them, and 2,000 random draws of that many of the 20 repeats.

     | Repeats (splits) | 20 (60) | 10 (30) | 5 (15) | 3 (9) |
     |---|---|---|---|---|
     | Rows never tested | 3.5% | 22.6% | 49.3% | 64.5% |
     | Releases tested (with both classes) | 270 (245) | 222 (198) | 150 (130) | 102 (86) |
     | Release tests in all | 760 | 380 | 190 | 114 |
     | File size, mean within release ± SE over splits | 0.834 ± 0.003 | 0.833 ± 0.005 | 0.832 ± 0.007 | 0.824 ± 0.009 |
     | LightGBM slow | 0.832 ± 0.004 | 0.833 ± 0.004 | 0.833 ± 0.007 | 0.828 ± 0.011 |
     | LightGBM default | 0.810 ± 0.004 | 0.810 ± 0.005 | 0.805 ± 0.008 | 0.801 ± 0.012 |
     | Logistic regression | 0.792 ± 0.004 | 0.790 ± 0.005 | 0.789 ± 0.008 | 0.783 ± 0.012 |
     | SD of a model's mean over draws of that many repeats | | 0.003-0.004 | 0.005-0.007 | 0.008-0.010 |
     | Draws giving the 60-split order of all four models | 100% | 85% | 75% | 64% |
     | Draws flipping file size and LightGBM slow (gap +0.002) | 0% | 15% | 25% | 35% |
     | Draws flipping any other pair (gaps 0.018 to 0.042) | 0% | 0% | 0% | 0.9% (LightGBM default against logistic regression) |
     | Fit time of the three fitted models, 16 cores (minutes) | 37 | 19 | 9 | 6 |

   - Paired differences on the first repeats (mean ± SE, splits ahead), within release:

     | Pair | 60 splits | 30 splits | 15 splits | 9 splits |
     |---|---|---|---|---|
     | file size minus LightGBM slow | +0.002 ± 0.002 (32 of 60) | +0.000 ± 0.003 (16 of 30) | -0.001 ± 0.003 (6 of 15) | -0.004 ± 0.003 (2 of 9) |
     | LightGBM slow minus LightGBM default | +0.022 ± 0.002 (56 of 60) | +0.023 ± 0.003 (26 of 30) | +0.028 ± 0.003 (14 of 15) | +0.027 ± 0.005 (8 of 9) |
     | LightGBM default minus logistic regression | +0.018 ± 0.003 (50 of 60) | +0.020 ± 0.005 (26 of 30) | +0.016 ± 0.008 (11 of 15) | +0.018 ± 0.010 (7 of 9) |

   - Pooled ROC AUC, for comparison: the same pairs keep their order; file size and LightGBM slow tie there too
     (+0.001 ± 0.003 for LightGBM slow at 60 splits) and flip in 30% of the draws of 10 repeats.
   - What the second ten repeats buy: an SE 0.7 times as large (0.0033 against 0.0047, so differences of about 0.007
     instead of 0.010 reach two SE), 48 more releases tested and a further 19% of the rows; at twice the cost of every
     method run on the task (75,000 training rows by 3,231 features per split).
   - The earlier count was not checked against the cost: the 20 repeats were taken from the protocol's tier when the
     metric changed, without measuring whether the ranking needs them.

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 20 repeats, 60 splits (implemented) | the protocol's count for the scored releases | the protocol's tier, no exception; 270 of 279 releases tested (3.5% of rows never); smallest SE (0.003) | twice the cost of B for the same order of models more than 0.018 apart; repeats 11-20 mostly re-test releases |
     | B | 10 repeats, 30 splits | the first 10 repeats of the shipped plan | half the cost; means within 0.002 of 60 splits; every pair more than 0.018 apart in the same order in all draws | a departure from the protocol's 20-repeat tier (your exception); 22.6% of rows and 57 releases never tested; SE 0.005 |
     | C | 5 repeats, 15 splits | the first 5 repeats | a quarter of the cost; pairs more than 0.018 apart still in order | 49% of rows never tested; SE 0.007; the 60-split order of all four models in 75% of draws |
     | D | 3 repeats, 9 splits (the count before the metric change) | the first 3 repeats | the cheapest; the count of most grouped tasks | 64.5% of rows never tested; SE 0.009-0.012; one draw in a hundred flips models 0.018 apart |

   * **Recommendation:** B: 30 splits keep every ordering the 60 resolve and cost half; the second ten repeats mainly
     narrow the SE from 0.005 to 0.003. A if you prefer to stay on the protocol's tier and test nearly every release.
     **Decision:** A, B, C or D?

   **Andrej (2026-12-04):** How many releases can we even test at most? Go with 30 splits and state the reasons as an
   exception.

   **Answer (AI, 2026-12-04):** At most the 279 releases of the cohort; each repeat tests 38, one per project, so all
   279 take 25 repeats, the largest project's release count (median 5). Ten repeats test 222 and every release of each
   project with up to 10; 20 add 48 releases of the few larger projects and re-test the small projects' releases up to
   20 times. Of the 270 releases 20 repeats test, 245 hold both classes and can be scored.

   **Resolved (2026-12-04, Andrej):** change, B (10 repeats, 30 splits), as the curator's exception to SPLIT-33's
   20-repeat tier. `dataset.py`: `N_REPEATS = 10`; `_make_splits` keeps the first 10 repeats of the grouped default;
   the splits comment states the exception and its reasons (each repeat weighs every project equally, so more repeats
   only draw other releases of the same projects; 10 cover every release of the projects with up to 10; the ranking is
   stable from 30 splits); `splits_dimensions_off_protocol` accepted with that reason; the accepted
   `splits_rows_never_tested` text now says 57 releases (22.6% of the rows) are never tested; the size note gives the
   30-split numbers (file size 0.833 ± 0.005 within release against 0.810 ± 0.005 for untuned LightGBM, ahead on 2 of
   30 splits; 0.804 against 0.790 pooled).

   **Notes for the AI:** on B, C or D, in `_make_splits` keep only the first 10, 5 or 3 repeats of the grouped default
   (the first repeats are the ones measured here); update `splits_comment`, the never-tested numbers in
   `accepted_check_warnings` (22.6%, 49.3% or 64.5% of rows), and accept the dimensions warning the check raises with
   the curator's reason; the 60-split numbers in the metric reason, the size note and the record then move to the kept
   splits (re-read them on the kept splits). Re-run `dataset check` and the task probe; add a CC line naming the
   repeats and the curator's reason, and the split's CC line `the declared split ... is checked` once the split box is
   signed off.

   [^s7-repeats]: **SPLIT-33** (Should): repeated 3-fold cross-validation with 20, 10, 3 or 1 repeats as the training side holds fewer than 500, 2,500 or 250,000 units, or more; the unit is the scored unit (the rows the metric combines into one term of its score) when each lies in one group. Why: the noise of a score follows the number of units scored.

8. **Score each release by ROC AUC, or by an effort-aware Popt that counts the lines a reviewer must read?**

   * **Problem:**
     - The source evaluates its models by the cost of quality assurance, with the logical lines a team must read as the effort (Section 5.2 of the source paper), and the declared mean ROC AUC within release leaves that effort out.
     - Under ROC AUC within release, file size alone ranks ahead of untuned LightGBM, and the best tuned LightGBM the panel built is not told apart from it (+0.0019 ± 0.0023 over 30 splits, t 0.86).
     - Under Popt within release, the effort-aware score, the order flips: untuned LightGBM beats file size by +0.053 ± 0.005 (29 of 30 splits), and reading the largest files first scores little above a random order (+0.029).
   * **Reopens:** issue 4, settled by Andrej on 2026-12-03 as option B (mean ROC AUC within release)[^s2r8-i4]; the grouping by release is not in question, only the measure inside the release.
   * **Background:**
     - Popt ranks a release's files by the model's score, reads them in that order and takes the area under the curve of the share of defective files found against the share of the release's lines read, normalised between the best and the worst order (Mende and Koschke 2010; Kamei and colleagues 2013); ranking big files first gains nothing there unless they hold more defects per line.
     - The source chose its cost model on purpose, instead of recall, precision, F-measure and MCC, and leaves only the cost ratio open as a range; a deliberate criterion whose cost is a range is scored by a threshold-free stand-in, and Popt keeps the source's effort unit where ROC AUC drops it[^s2r8-met5][^s2r8-met7].
     - The metric reason in `dataset.py` reads the source as ranking "by no single metric" with recall, precision and F1 side by side; the source reports only the cost-ratio bounds, puts recall and precision in its replication package only and reports no F1 (claim auditor).
     - The source's own evaluation keeps only releases with at least 100 files and 5 defective files (203 releases, Section 5.9); applied to scoring only (the rows stay in training) it tightens the Popt contrast.
   * **Effect on the task:** under ROC AUC the benchmark rewards "read the biggest files first", which the source's cost model and a QA lead count as no saving, so a method that finds more defects per line read can rank below one that copies file size[^s2r8-met1].
   * **Experiments:** the 30 shipped splits; mean within release over the test releases with both classes; mean ± SE over splits of paired differences. Untuned LightGBM is 200 trees (devil's advocate); tuned LightGBM is the task gamer's regularised model (600 trees, learning rate 0.02, 15 leaves, a fifth of the columns per tree).

     | Ranker, mean within release (30 splits) | ROC AUC | Popt (lines as effort) |
     |---|---|---|
     | file size, largest first | 0.834 | 0.513 |
     | untuned LightGBM | 0.811 | 0.566 |
     | untuned LightGBM probability per line | 0.643 | 0.586 |
     | random order | 0.485 | 0.484 |

     Source: devil's advocate. The domain practitioner found the same on 9 splits on its own, and smallest file first scores 0.495 Popt against 0.514 for random there, so no one-column size rule wins under Popt.

     | Paired difference, mean within release | Recorded | Second round | Source |
     |---|---|---|---|
     | untuned LightGBM minus file size, ROC AUC (in brackets: splits the first is ahead) | -0.024 ± 0.003 (4 of 60, issue 4) | -0.023 ± 0.003 (3 of 30) | devil's advocate |
     | tuned LightGBM minus file size, ROC AUC | +0.003 ± 0.002 (7 of 9, issue 4, 2026-12-01) | +0.0019 ± 0.0023, t 0.86 (16 of 30) | mediator, on the task gamer's per-split scores |
     | tuned minus untuned LightGBM, ROC AUC | +0.026 ± 0.002 (9 of 9, issue 4) | +0.0191 ± 0.0020 (28 of 30) | mediator, task gamer |
     | untuned LightGBM minus file size, Popt | not measured | +0.053 ± 0.005, t 10.7 (29 of 30) | devil's advocate |
     | same, on the source's release filter (scoring only) | not measured | +0.066 ± 0.004 (30 of 30); SE 0.0049 down to 0.0036 | devil's advocate |
     | untuned LightGBM minus random, Popt | not measured | +0.082 ± 0.013, t about 6 (26 of 30) | devil's advocate |
     | file size minus random, Popt | not measured | +0.029 ± 0.012 (22 of 30) | devil's advocate |

   * **Consistency:** the grouping follows `protein_model_quality_rf_pcp`, `huesken_sirna_efficacy` and `wadden_sea_sibes_macoma_abundance`; the siblings `jm1` and `defect_data` ship a pooled ROC AUC with no release column. An effort-aware metric would be the collection's first, which counts for it as a new kind of score against the work of adding it[^s2r8-met10].
   * **Panel:**
     - Devil's advocate and domain practitioner (30 and 9 splits, measured apart): the order of file size and LightGBM flips between the two scores; both recommend B.
     - Critic: the source's cost with lines as effort is its deliberate criterion, its range of costs asks for a threshold-free score, and Popt keeps the effort unit; B, with C as the fallback.
     - Advocate: opened for A (ROC AUC still separates tuning, +0.019 on 28 of 30; Popt is not in the paper and needs new code; against random only t about 6); in the rebuttal conceded the measure, called B the rules' reading and kept C as the fallback.
     - Mediator: the tied pair settles the reading the sides disputed (t 0.86 under ROC AUC, against t 10.7 for untuned LightGBM over file size under Popt); B.
   * **Reflection:** evidence missing and the source misread: the first round's domain practitioner named an effort-aware score, but issue 4 compared only pooled and within-release ROC AUC, and the source's cost model was read as "no single metric", which sent the choice to the fallback.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Mean ROC AUC within release (implemented until 2026-12-12) | as now; the metric reason reworded to what the source reports | no new code; a familiar score; separates tuned from untuned LightGBM (28 of 30) | the best model ties file size (t 0.86); review effort ignored; rewards ranking big files first |
     | B | Mean Popt within release, all test releases | `SM_file_lloc` also a scoring column (the effort, still a feature); Popt per release, averaged over the test releases with both classes; the source's cost bounds named as the original | the source's criterion as far as its range of costs allows; every test release scored; LightGBM against file size resolved (+0.053 ± 0.005, 29 of 30); no one-column size rule wins | against random modest (t about 6); releases with 1 or 2 defective files add noise |
     | C | Mean Popt within release, on the source's release filter (implemented) | as B, scored only on test releases with at least 100 files and 5 defective files (rows stay in training) | the source's own filter (Section 5.9); the tightest contrast (+0.066 ± 0.004, 30 of 30) | small releases are no longer scored |
     | D | ROC AUC declared, Popt reported | A, with Popt within release in the notes and a sentence that file size ties the best model under the declared score | no metric change in the ranking | the ranking still rewards file size |

     Effort: B needs a new metric in the library with a reference implementation, its tests and a 1M-row timing[^s2r8-met13]; it is declared as a stand-in for the source's cost bounds[^s2r8-met11].
   * **Recommendation:** C: it scores the source's effort-aware criterion as far as its range of costs allows, and under it the decisive pair (a model against file size) is resolved, which ROC AUC within release cannot do (t 0.86); the release filter is the source's own and tightens the contrast, so C over B. D if the new metric code weighs more than the measure. **Decision:** A, B, C or D?

   **Notes for the AI:**
   - Every option: the reworded metric reason (the source scores by the lower and upper bounds of a cost ratio with effort in logical lines, Section 5.2, eq. 3, chosen instead of recall, precision, F-measure and MCC; recall and precision only in its replication package; no F1), listed in the round's text fixes.
   - B and C: add `mean_group_popt` to the metric library (per group, the area under the cumulative defective share against the cumulative effort share, normalised against the optimal and the worst orderings; tied scores counted by the mean over their orderings; a group with one class left out; NaN when none is left), tested on a case computed by hand, on random inputs against a direct loop and on 1M rows. In `dataset.py` add `SM_file_lloc` as a second scoring column with the effort role (it stays a feature), (C only) score only test releases with at least 100 files and 5 defective files (a scoring filter; the rows stay in training), declare the metric as a stand-in with the source's cost bounds (Section 5.2, eq. 3) as the original, and rewrite the metric reason, `task_summary` and the size note with the Popt numbers above. Re-run `dataset check` and the task probe under the new metric; a CC line.
   - D: as A, and add to the size note the Popt table above and that file size ties the best tuned LightGBM under the declared score (+0.0019 ± 0.0023, 16 of 30 splits); a CC line.

   [^s2r8-i4]: Andrej, 2026-12-03, on issue 4: "Option B: Mean ROC AUC within release."
   [^s2r8-met1]: **MET-1** (Must): the declared metric scores the real task, the decision of the use case at the unit the actor acts on, the way a practitioner would have chosen a model for it.
   [^s2r8-met5]: **MET-5** (Should): a paper's metric is the source's only when it is one deliberate choice: the paper names it as the criterion it ranks or selects models by, or argues why it fits the decision.
   [^s2r8-met7]: **MET-7** (Should): a source that fixes a cost matrix or a threshold is scored by that cost; a source that gives a range of costs is scored by a threshold-free metric.
   [^s2r8-met10]: **MET-10** (Weigh): the factors on a borderline call between the source's metric and the fallback, among them the source's track record, the resolution on our folds and a new kind of score for the collection.
   [^s2r8-met11]: **MET-11** (Must): every metric has one origin; a stand-in is declared where the source's unique metric cannot be computed on our data, and the notes name the original.
   [^s2r8-met13]: **MET-13** (Must): a custom metric ships with the dataset that needs it, as a tested reference implementation in the shared metric library, in the same change.

   **Andrej (2026-12-12, change):** Option C: Mean Popt within release, on the source's release filter.

   **Resolved (2026-12-12, Andrej):** C. `mean_group_popt` is in the metric library (per group the area under the share of positives found against the share of effort spent, normalised between the worst and the optimal order, tied scores by the mean over their orderings, groups with one class or below `min_group_rows` / `min_group_positives` left out), tested on a case by hand, against a direct loop on random inputs, against all orderings of tied scores and on 1M rows. `dataset.py` declares it as a stand-in for the source's cost-ratio bounds (Section 5.2, eq. 3), with `min_group_rows=100` and `min_group_positives=5`, `release` as its group and `SM_file_lloc_effort`, a scoring copy of the logical lines, as its effort (`SM_file_lloc` stays a feature); the metric reason is reworded to what the source reports, and `task_summary`, the splits comment and the size note carry the new numbers. On the 30 shipped splits: file size 0.487, random 0.504, untuned LightGBM 0.554 (+0.067 ± 0.004 over file size, 30 of 30); 192 of 279 releases pass the filter, 5 to 11 scored per split. `dataset check`: 0 errors, 0 warnings, 2 info (112,388 rows, 3,231 features; three warnings accepted). Task probe on 5 of the 30 splits under the new metric: no flag; the best family (selected linear) scores 0.557 against the dummy's 0.5, ahead on 4 of 5 splits (+0.057 ± 0.026), LightGBM 0.550, the best single feature 0.497.

9. **Rewrite the protocol line with the link to the held-out projects' other releases, which gains +0.018?**

   * **Problem:**
     - The definition's protocol line says that, with one release per held-out project tested, linking a test file to its next release "gains nothing (-0.008 ± 0.004 ROC AUC)".
     - That was measured inside the test side only, but the held-out projects' other releases, on neither the training nor the test side of a fold, stay in the shipped table a participant downloads (12,194 to 53,076 rows per split, 29% of it on average).
     - Linking a test row to its file's later release there gains +0.018 ± 0.0025 mean ROC AUC within release (28 of 30 splits), about as much as tuning, while the same link to the earlier release gains nothing.
   * **Reopens:** issue 2, settled by Andrej on 2026-12-03 as option D (one release per held-out project, with issue 6's D; the protocol line and the note stay)[^s2r9-i2]; the split stands, only the size the line states falls.
   * **Background:**
     - The protocol already forbids the link: a method predicts each row from the fold's training rows and that row's own features, the benchmark never hands the sat-out rows to a method, and a definition where a later row carries the label says so in its notes[^s2r9-l9].
     - The task gamer, who saw only the participant kit, matched each row to the nearest row with a larger file age on the static measures (a "future twin"): 85% of the matches lie in the same project and 50% are exact static copies; its premise that the test side holds every release of a held-out project is wrong for the shipped splits, but the rows it reached are in the frame.
     - Rows whose future twin has a bug-fix commit are defective in 8.6% of cases, against 1.9% when it has none (task gamer).
   * **Effect on the task:** the scored task is unchanged; a method that reads the whole frame breaks the protocol and gains about as much as tuning (+0.019), so the note has to name the channel and its size for the benchmark to catch it.
   * **Experiments:** the task gamer's tuned LightGBM, mean ROC AUC within release, paired over the 30 shipped splits; the SE from the mediator's paired differences over the gamer's per-split scores.

     | Link | Recorded (issue 2, 2026-12-03) | Second round | Source |
     |---|---|---|---|
     | to the file's next release inside the test side | -0.008 ± 0.004 (2 of 9 up) | not re-run: every test side holds exactly one release per held-out project (30 of 30) | issue 2; split and claim auditors |
     | future twin over the whole frame, its 210 history columns | not measured | +0.0181 ± 0.0025 (0.8354 to 0.8535), t 7.4, 28 of 30 | task gamer; mediator |
     | future twin, 7 history columns | not measured | +0.012 (26 of 30) | task gamer |
     | past twin, the same construction (control) | not measured | -0.000 | task gamer |
     | a random column (noise) | not measured | -0.0009 ± 0.0008, per-split SD 0.0043 | task gamer; mediator |

     The later-rows probe skipped this dataset (not a temporal split), so only the gamer's run measures the channel.
   * **Consistency:** in his first-round calls Andrej kept a protocol line alone against larger gains read from a unit's later rows: `spanish_motor_insurance_coverage_level_2022_2024` (+0.12 on the declared Gini, 2026-11-09) and `loan_default_prediction_imperial_college` (normalized Gini 0.20 to 0.63, 2026-11-10); B follows them, C changes the split a second time for this channel.
   * **Panel:**
     - Advocate: the rule places this remedy in a protocol line, Andrej's first-round calls kept a line alone on larger gains on two datasets, and testing only the latest release tests the same 38 releases in every repeat instead of 222.
     - Critic: the stated size is refuted by a gain of about four noise SDs, and the notes must say where a later row carries the label; withdrew "latest release only" as a recommendation after the advocate's cost.
     - Mediator: "latest release only" stays in the table with its measured cost, not recommended, since nothing sets this case apart from the two precedents.
   * **Reflection:** evidence missing: the 2026-12-03 test searched links inside the test side only, though the rule's amendment of 2026-11-29 (the protocol covers every row outside a fold) was already in force.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Protocol line as written (implemented) | no change | none found | states a gain that does not hold; the note does not name the sat-out rows |
     | B | Rewrite the protocol line | the line names the held-out projects' other releases, on neither side of the fold but in the shipped table, and the gain of linking to them (+0.018 ± 0.0025, 28 of 30); the -0.008 inside the test side stays as the link the split closes | the rule's remedy; follows the two precedents; no data change | the benchmark must catch a method that reads the sat-out rows |
     | C | Score only each held-out project's latest release | each test side keeps only the newest release of each held-out project | no later release of a test file exists anywhere in the frame | the same 38 releases tested in every repeat (against 222 now); scored releases cluster at project ends, mostly the last years; repeats vary only the project draw |

   * **Recommendation:** B: the link is one the protocol already forbids, the line is the rule's remedy, and Andrej, in his first-round calls, kept a line alone against larger gains on two datasets; C removes the channel at the cost of testing 38 releases instead of 222. **Decision:** A, B or C?

   **Notes for the AI:**
   - B: in `dataset.py`, replace the protocol bullet's last sentence by: "The split tests one release of each held-out project per fold, so no test row has its file's next release in the test side (the link inside the test side gains -0.008 ± 0.004 ROC AUC over 9 splits; curator's choice, 2026-12-03). The held-out projects' other releases are on neither side of the fold but stay in the shipped table (12,194 to 53,076 rows per split); linking a test row to its file's later release there gains +0.018 ± 0.0025 mean ROC AUC within release (28 of 30 splits; the same link to an earlier release gains nothing), and a method that reads them breaks the protocol." A CC line.
   - C: in `_make_splits`, keep in each test side only each held-out project's latest release; recount the releases tested and the rows never tested in `splits_comment`, `accepted_check_warnings` and `task_summary`; re-run `dataset check`, the group and task probes and the gamer's twin construction on the new splits; a CC line.

   [^s2r9-i2]: Andrej, 2026-12-03, resolved issue 2 as D with issue 6's D: the split tests one release of each held-out project per fold; the protocol line and the note stay, the note saying the split closes the link.
   [^s2r9-l9]: **LEAK-9** (Should; amended 2026-11-29, Lennart): an evaluation leak is fixed in the scoring or by a protocol line the benchmark checks, not in the data; the protocol covers every row outside a fold and reads only the fold's train side and each test row's own features; a definition where a later row carries the label says so in its notes.

   **Andrej (2026-12-12, change):** This could only benefit models with transductive learning, correct? If that's the case, we can close this.

   **Answer (AI, 2026-12-12):**
   * The question: can only a transductive model take the +0.018?
   * Not quite. A transductive model, one that also reads the test rows' features, gets nothing: the link inside the test side gains -0.008 ± 0.004, and every test side holds exactly one release per held-out project, so no test row has its later release there.
   * The gain needs rows that are on neither side of the fold: the held-out projects' other releases, 12,194 to 53,076 rows per split, which stay in the shipped table with their labels. A method that fits on the training side and predicts each test row from its own features cannot reach them. Only a method that reads the whole table, which the protocol already forbids, can.
   * So the data needs no change. What "close" means is a choice between the two options that change no data: A keeps the protocol line, which states a gain that does not hold (-0.008 measured inside the test side) and does not name the rows outside the fold; B rewrites only that line, with the measured size, so the benchmark knows what to catch.
   * Recommendation: B, a text change only. Decision: A or B (C, testing only each project's latest release, stays in the table above)?

   **Andrej (2026-12-13, change):** Agree.

   **Resolved (2026-12-13, Andrej):** B, the protocol line rewritten, no data change: `curation_comments` now names the held-out projects' other releases, on neither side of the fold but in the shipped table, and the gain of linking a test row to its file's later release there (+0.018 ± 0.0025 mean ROC AUC within release, 28 of 30 splits, measured before issue 8's release filter); the -0.008 inside the test side stays as the link the split closes. A CC line in the record.

10. **Keep 10 repeats as an exception with a corrected reason, or take the rule's 20 as on `huesken_sirna_efficacy`?**

   * **Problem:**
     - The splits comment's reason that more repeats "only draw other releases of the same projects" is inexact, since each repeat also draws a new partition of the projects and so a new training side.
     - The rest of the reason is the frame's cost, which the repeat rule does not weigh: it sets the count by the scored releases, whatever the table's size.
     - On `huesken_sirna_efficacy`, with the same structure (whole groups held out, a mean within group), Andrej, in a first-round call, took 20 repeats on 2026-11-23 to follow the rule, a precedent issue 7 did not show.
   * **Reopens:** issue 7, settled by Andrej on 2026-12-04 as option B (10 repeats, 30 splits, as the curator's exception)[^s2r10-i7].
   * **Background:** the repeat rule counts the releases the metric scores (about 186 per training side, under 500), which gives 20 repeats whatever the frame's size[^s2r10-s33]; a departure from it is written with the fact that sets the case apart and entered in the rule's cases as an exception[^s2r10-exc].
   * **Effect on the task:** none on the ranking the panel measured: the decisive pairs are resolved at 30 splits, and the one tie (tuned LightGBM against file size under ROC AUC, issue 8) was still a tie at 60 splits in issue 7.
   * **Experiments:** mean within release, paired over splits; the 60-split SE of the tie is the 30-split SE scaled by the square root of the split count (mediator).

     | Measure | Recorded (issue 7) | Second round | Source |
     |---|---|---|---|
     | untuned LightGBM against file size at 30 splits, t | not reported | 7.5 (ROC AUC), 10.7 (Popt) | devil's advocate |
     | best LightGBM against file size, ROC AUC | issue 7's slower LightGBM (800 trees): tied at 30 splits (+0.000 ± 0.003, file size ahead in 16 of 30) and at 60 (+0.002 ± 0.002 for file size, ahead in 32 of 60) | tuned LightGBM minus file size +0.0019 ± 0.0023 (model ahead in 16 of 30) | issue 7; mediator |
     | SE of a model's mean | 0.0047 at 30 splits, 0.0033 at 60 | not re-run | issue 7 |
     | releases tested (rows never tested) | 222 (22.6%) at 30 splits; 270 (3.5%) at 60 | 222 (22.6%) at 30, reproduced | issue 7; claim auditor |
     | pairs more than 0.018 apart kept in the 60-split order | all 2,000 draws of 10 repeats | not re-run | issue 7 |

   * **Consistency:** `huesken_sirna_efficacy` (20 repeats, Andrej, 2026-11-23)[^s2r10-hu] and `sat11_hand_algo_runtime` (20, 2026-11-23) follow the count, `asp_potassco_classification` gets 10 by the same count; A departs from them on the frame's size (112,388 rows by 3,231 features, against 2,431 rows on huesken); a second exception for cost on a wide frame would make an amendment of the rule due (precedent checker).
   * **Panel:**
     - Advocate: keep 10, correct the sentence and add the cases row; nothing in the evidence makes 30 splits too noisy.
     - Critic: offered the same two options and conceded the advocate's framing; a consistency call for the curator.
     - Precedent checker (reading without the review): 20 unless the curator holds the cost as the fact, then 10 with the reason reworded and the cases row.
     - Devil's advocate and mediator: A, a weighing.
   * **Reflection:** a weighing the evidence now tips less clearly: the reason misstated how the protocol draws its repeats, and the huesken precedent was not put beside the decision.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 10 repeats, 30 splits, as an exception (implemented) | as now; the splits comment and the two warning texts corrected (each repeat draws a new partition of the projects and other releases); a cases row names the fact set apart (a 112,388 × 3,231 frame, the ranking stable for gaps above 0.018) | half the cost of B; every pair more than 0.018 apart keeps the 60-split order | departs from the huesken call; 22.6% of rows and 57 releases never tested; rests on the frame's size |
     | B | 20 repeats, 60 splits | the rule's count | consistent with huesken and sat11; 270 releases tested (3.5% of rows never); SE 0.0033 | twice the cost of every method run; the one tie stays unresolved |

   * **Recommendation:** A: 30 splits resolve every pair the panel measured but a tie that 60 would not resolve either, and the corrected reason with its cases row makes the departure readable; B if consistency with huesken weighs more. **Decision:** A or B?

   **Notes for the AI:**
   - A: rewrite the reason in `splits_comment` and in the `splits_dimensions_off_protocol` and `splits_rows_never_tested` texts of `accepted_check_warnings`: each repeat draws a new partition of the 38 projects and tests one release of each held-out project; 10 repeats rest on the frame's size (112,388 rows by 3,231 features) and the measured stability (every pair more than 0.018 apart in the 60-split order in all 2,000 draws of 10 repeats). Add a row of kind `exception` to SPLIT-33's cases in `splits.md` naming that fact; a CC line.
   - B: `N_REPEATS = 20`; drop the `splits_dimensions_off_protocol` acceptance; the never-tested text back to 9 releases (3.5% of the rows); the 30-split numbers in the metric reason, the size note and the record move to the 60 splits (re-read them); re-run `dataset check` and the task probe; a CC line.

   [^s2r10-i7]: Andrej, 2026-12-04, on issue 7: "Go with 30 splits and state the reasons as an exception."
   [^s2r10-s33]: **SPLIT-33** (Should): repeated 3-fold cross-validation with 20, 10, 3 or 1 repeats as the training side holds fewer than 500, 2,500 or 250,000 units, or more, at any size of the frame; the unit is the scored unit when each lies in one group.
   [^s2r10-exc]: principles.md, "Exceptions and amendments": a departure from a Should is recorded with the fact that sets the case apart, as a row of kind `exception` in the rule's cases.
   [^s2r10-hu]: `huesken_sirna_efficacy`, issue 10, Andrej, 2026-11-23: "B: 20 x 3, as the rule gives (follow the rule and correct this)."

    **Andrej (2026-12-12, ok):** As implemented (A).

    **Answer (AI, 2026-12-12):** a consistency check before applying.
    * The rule on repeats sets the count by the scored units "at any size of the frame"; the reason this exception gives (the 112,388 x 3,231 frame's cost) is the one the rule leaves out. On `huesken_sirna_efficacy`, with the same structure, you took 20 repeats on 2026-11-23 ("follow the rule and correct this").

      | | Option | Pro | Con |
      |---|---|---|---|
      | a | 10 repeats (your mark), with the frame's cost recorded as the fact, and the rule amended to admit a frame's cost | keeps the mark; a second such case would follow the rule | a rule change |
      | b | 20 repeats, 60 splits, as on huesken | the rule and the precedent | twice the benchmark's cost on this frame |

    * Since issue 8 C (applied today), each split scores only the releases that pass the source's filter: 5 to 11 per split, 141 over the 30 splits, against 38 before. The rule's count is unchanged (it counts the training side's releases, about 186, under 500, so 20 repeats), but each split's score now rests on fewer releases, which adds to the case for more repeats; the splits comment's "a mean over 38 releases" is stale under either option and is rewritten with the decision.
    * Recommendation: b, unless frame cost should count in general (then a). Decision: a or b?

    **Andrej (2026-12-14, ok):** As implemented (A).

    **Resolved (2026-12-14, Andrej):** A, 10 repeats (30 splits) kept, no data change: the reason is rewritten in `splits_comment`, in the two accepted warnings and in the split code's comment. It no longer says that a repeat's score is a mean over 38 releases, one per project (under issue 8 C a split scores 5 to 11 releases, 141 over the 30 splits); it says that each repeat draws a new partition of the 38 projects and tests one release of each held-out project, and that the fact which sets this case apart is the frame's cost (112,388 rows by 3,231 features) with the measured stability of the ranking (in 2,000 draws of 10 repeats every pair of methods more than 0.018 apart keeps the order it has over the 60 splits). A row of kind `exception` is added to the repeats rule's cases, and a CC line to the record. The rule text itself is unchanged.

11. **Accept the few-groups warning, with your 2026-12-03 note as its reason?**

   * **Problem:**
     - `dataset check` warns that each test fold holds few projects (9 to 16 of 38), and issue 5's `ok` mark left the warning unaccepted (as implemented).
     - Your note on issue 5 ("the few groups are perfectly fine here", since the AUC is computed "on a within-project level") reads as a reason to accept it, so the second-round mediator proposes writing it in.
   * **Background:** the warning follows from the split decided in issues 2 and 6 (whole projects held out); the group probe gives 0.805 ± 0.027 ROC AUC on unseen projects against 0.928 on random folds, so there is real signal across projects[^s2r11-split].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave it unaccepted (implemented until 2026-12-12) | the warning stays open in `dataset check` | issue 5 stands as marked | a warning with nothing to fix stays open |
     | B | Accept it (implemented) | `groups_test_groups_few` in `accepted_check_warnings`, with your note and the group probe as the text | the reason stays with the data; follows the definitions that accept few groups | changes a resolved mark |

   * **Recommendation:** B, if the note meant acceptance. **Decision:** A or B?

   [^s2r11-split]: **SPLIT-36** (Should): a warning that follows from the chosen split is accepted with that decision.

   **Andrej (2026-12-12, change):** Option B: Accept it.

   **Resolved (2026-12-12, Andrej):** B: `groups_test_groups_few` is in `accepted_check_warnings`, with your 2026-12-03 note as the reason (the score is computed within each test release over many files, so 9 to 16 test projects per fold are fine) and the group probe's evidence (LightGBM 0.805 ± 0.027 ROC AUC on unseen projects against 0.928 on random folds). Issue 5's ok stays as it was marked; this acceptance follows it. `dataset check` after the change: 0 errors, 0 warnings, 2 info (the warning now in the accepted list).

12. **Rank each release's files by the model's probability, or by its probability per logical line?**

   * **Problem:**
     - The declared metric reads the submitted probability as the order in which the files are read, while the curve it normalises against, its own best order, reads the defective files found per line read.
     - Two submissions of the same model, its probability and that probability divided by the file's logical lines, differ by +0.040 ± 0.006 Popt (27 of 30 splits), more than three quarters of the model's whole margin over a random order (+0.049 ± 0.007).
     - Under the shipped key a single column chosen on each training side (`MOSER_revisions`, the file's revisions in the six months before the release) matches or beats every method the panel fitted, the reading under which a dataset becomes a candidate to drop and the call goes to you[^s3r12-tp4].
   * **Reopens:** issue 8, settled by Andrej on 2026-12-12 as option C (mean Popt within release on the source's release filter)[^s3r12-i8]; the measure, its group, its effort column and the release filter stand, and only the key the metric ranks by is in question.
   * **Background:**
     - Popt as published is computed on whatever ranking a method submits (Mende and Koschke 2010; Kamei and colleagues 2013), and the effort-aware models of that literature are the ones that output defects per line; the source itself ranks nothing, scoring a hard classification (Section 7.2 of the source paper), so neither key is literally the source's.
     - Our participants submit class probabilities, so the key is not a method's choice here but part of the task definition, which makes it ours to declare rather than a participant's business[^s3r12-met1][^s3r12-met2].
     - Three of the facts below were measured in this round and were not in front of you on 2026-12-12, when the free +0.040 was: the family ordering against discrimination, the zero tuning gap over 60 splits, and a training-side-selected single column beating the fitted model.
   * **Effect on the task:** under the key as shipped, the probability itself, the leaderboard pays +0.040 for a post-processing step any participant can add, so a score moves with how much size normalisation a model happens to bake in rather than with how well it predicts; under the per-line key it moves with prediction quality, and the single-column question disappears.
   * **Experiments:** the 30 shipped splits, paired per split, mean ± SE over splits. Six untuned families were fitted once per split (LightGBM 200 trees, histogram gradient boosting, random forest, extra trees, Gaussian naive Bayes, and a logistic regression that does not converge inside its iteration cap); the single columns are ranked largest first and picked on the training side (`MOSER_revisions` on 28 of 30 splits); both keys are scored on the same stored predictions, so no comparison needed a new fit. The 60-split rows come from a separate run of six separately fitted rankers.

     | Ranker, mean Popt over the 30 splits | by the probability | per logical line |
     |---|---|---|
     | untuned LightGBM (200 trees) | 0.554 | 0.594 |
     | histogram gradient boosting | 0.551 | 0.598 |
     | logistic regression | 0.544 | 0.541 |
     | `MOSER_revisions` | 0.565 | not measured |
     | `MOSER_authors` | 0.558 | 0.558 |
     | random order | 0.506 | not measured |
     | file size | 0.487 | 0.500 exactly |

     | Paired difference, Popt | mean ± SE | t | ahead on |
     |---|---|---|---|
     | LightGBM per line minus LightGBM by the probability | +0.0400 ± 0.0056 | 7.1 | 27 of 30 |
     | LightGBM per line minus `MOSER_revisions` | +0.0289 ± 0.0062 | 4.7 | 22 of 30 |
     | LightGBM per line minus `MOSER_authors` | +0.0365 ± 0.0068 | 5.4 | 25 of 30 |
     | LightGBM per line minus `MOSER_authors` per line | +0.0367 ± 0.0098 | 3.8 | 22 of 30 |
     | LightGBM per line minus logistic regression per line | +0.0531 ± 0.0067 | 7.9 | 27 of 30 |
     | LightGBM by the probability minus `MOSER_revisions` | -0.0111 ± 0.0070 | -1.6 | 13 of 30 |
     | LightGBM 600 trees minus LightGBM 200 trees, 60 splits | +0.0000 ± 0.0021 | 0.0 | 29 of 60 |

     The same tuned pair is +0.0230 ± 0.0014 mean ROC AUC within release over those 60 splits (59 of 60), so the flat Popt difference is the key, not the number of splits. How the two keys order the six families against how well they discriminate:

     | Six families ordered by the key, against their discrimination | by the probability | per logical line |
     |---|---|---|
     | Spearman with pooled ROC AUC | 0.60 | 0.94 |
     | Spearman with ROC AUC within release | 0.086 | 0.66 |
     | mean per-split Spearman with pooled ROC AUC | 0.242 ± 0.084 | 0.573 ± 0.051 |
     | splits where that is negative | 9 of 30 | 1 of 30 |
     | mean per-split Spearman with ROC AUC within release | 0.211 ± 0.072 | 0.560 ± 0.061 |
     | splits where that is negative | 11 of 30 | 3 of 30 |

   * **Consistency:** a declared score has been overruled twice on this kind of measurement, both times by a curator of this collection: the MAE of `loan_default_prediction_imperial_college`, which ranks predicting 0 first, and the F1 of `african_credit_scoring_challenge`, which the competition's forum showed gamed[^s3r12-prec]; keeping the shipped key is consistent with the 2026-12-12 call on this dataset and with nothing else in particular.
   * **Panel:** the metric check, the split audit and the task gamer measured the +0.040 apart from one another, the gamer from the participant kit alone as its strongest attack; the domain practitioner and the critic ask for the per-line key, the advocate concedes it as an option and disputes no number, and the mediator recommends it after pairing both keys on all 30 splits.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Rank by the score divided by the effort | a ranking-key parameter on the declared metric; the same group, effort column, filter and stand-in origin; no change to data, split or target | scores the order a budget in lines implies, which is the metric's own best order; orders the six families with their discrimination (0.94 pooled and 0.66 within release, against 0.60 and 0.086); the model then leads every one-column ranker measured (t 3.8 to 5.4), so the candidate-to-drop reading goes away; a size-only key collapses to exactly 0.500, so dividing cannot be gamed further | the stand-in moves one step further from the source's classification cost model; tuning stays invisible (the one tuned pair measured per line is flat, 0.599 against 0.602) |
     | B | Keep the probability as the key (implemented) | no code change; the size note now names `MOSER_revisions` and `MOSER_authors` as the baselines and says what these splits separate | the 2026-12-12 call stands; no second metric change in two days | the leaderboard pays +0.040 for a post-processing step; a one-column ranker matches the fitted methods, so the candidate-to-drop question returns in the next round |
     | C | Keep the key and ask participants to submit the score per line | B, with a line in the task card and the generated README | honest about what the score rewards | the leaderboard then measures who read the note; our own harness submits probabilities |
     | D | Back to the mean ROC AUC within release | the metric as it stood before 2026-12-12 | familiar, and it separates tuning (+0.023 ± 0.001 over 60 splits) | file size alone wins (0.834 against 0.811); the order it rewards wastes the budget (14.9% of the defective files at 20% of the lines, below a random order's 19.9%) |

     Effort: A needs the ranking key as a parameter of the library metric with its tests, a re-run of `dataset check` and the task probe, and every Popt number in the definition and the record restated[^s3r12-met13].
   * **Recommendation:** A: the decision the use case makes is which files to read first under a budget in lines, and that order is defects per line; under A the score moves with prediction quality and the task's value becomes visible, where under B it measures how much size normalisation a model happened to bake in[^s3r12-met10]. B if a second metric change on this dataset in two days weighs more than the measurement, and then the size note's corrected baselines carry the value claim and the single-column question comes back next round. **Decision:** A, B, C or D?

   **Notes for the AI:**
   - A: add the ranking key as a parameter of `mean_group_popt` (`score / max(effort, eps)`, the tie rule unchanged), with its tests (a case computed by hand, against a direct loop on random inputs, over tied orderings, on 1M rows). Restate the metric reason, `task_summary.changes`, the size note, the splits comment and the record's numbers from the paired run above; re-run `dataset check` and the task probe; a CC line.
   - B: nothing further. The size note already names the baselines that win under the declared key and what these splits separate (families from the simple orders, not tuning); a CC line.
   - C: B, plus one sentence in the task summary's changes and in the metric reason saying that a submission is ranked as it stands, so a method that means defects per line submits that; a CC line.
   - D: `metric` back to `mean_group_roc_auc` with `release` as its group, the effort scoring column dropped, the release filter gone, and every Popt number in the definition and the record replaced by the ROC AUC figures; re-run `dataset check` and the task probe; a CC line.

   [^s3r12-i8]: Andrej, 2026-12-12, on issue 8: "Option C: Mean Popt within release, on the source's release filter."
   [^s3r12-met1]: **MET-1** (Must): the declared metric scores the real task, the decision of the use case at the unit the actor acts on, the way a practitioner would have chosen a model for it.
   [^s3r12-met2]: **MET-2** (Must): the data, the metric and the real task match; the metric's unit of evaluation exists in our data, and every input it needs ships as a column and is never a feature, except the task's own group or time column, which the metric reads where it is.
   [^s3r12-met10]: **MET-10** (Weigh): the factors on a borderline call between the source's metric and the fallback, among them the resolution on our folds, the ceiling, whether our task is still the source's, diversity, and a new kind of score, whose work of adding counts against no option.
   [^s3r12-met13]: **MET-13** (Must): a custom metric ships in the shared metric library in the same change, tested against one case computed by hand, a direct loop on random inputs, the orderings of tied scores and a 1M-row timing.
   [^s3r12-tp4]: **TP-4** (Must; amended 2026-11-12, Lennart and Andrej): where a feature or a rule not fitted on the data matches the methods (a paired difference small against its spread, each side ahead on about half of the splits), the dataset is a candidate to drop and the curator decides; where the methods beat it on most splits, their gain is real.
   [^s3r12-prec]: `loan_default_prediction_imperial_college`: the competition's MAE overruled because predicting 0 ranks first once the leaking features are dropped (Andrej, 2026-11-03; Lennart, 2026-11-05). `african_credit_scoring_challenge`: the host's F1 overruled, the forum showing it gamed by a hand-written rule worth +0.07 to +0.10 (Lennart, 2026-10-26).

   **Andrej (2026-12-16, change):** Option A, with a short justification.

   **Resolved (2026-12-16, Andrej):** change, A: the declared metric reads a submission by the score divided by the file's logical lines. `mean_group_popt` takes a `rank_by` parameter (`score`, the old behaviour and still the default, or `score_per_effort`, the score over `max(effort, 1e-12)`, so a file of no lines is read first); the measure, its group, its effort column, the release filter and the stand-in origin are untouched, and the definition declares `rank_by="score_per_effort"`. Tests in `tests/test_v2_metrics_custom.py` cover the new key against a direct loop on random inputs (three seeds), a case computed by hand (the four files of the existing hand case, which the per-line key reads in the optimal order, so Popt is 1 where the probability gives 6/7), tied keys (scores proportional to the effort are one tied block, exactly the diagonal 0.500), a row of no effort, the rejected parameter value, and a 1M-row timing. The justification, in the metric reason: the decision the use case makes is which files to read first under a budget in lines, which is the order the curve is normalised against, and our participants submit class probabilities, so the key is part of the task rather than a method's choice. Read by the probability instead, the same models score 0.040 +/- 0.006 Popt lower (27 of 30 splits), nearly all of their margin over a random order, so the leaderboard would pay for a post-processing step; the per-line key orders six untuned families with their discrimination (Spearman 0.94 pooled and 0.66 within release, against 0.60 and 0.086), the model then leads every one-column ranker measured (+0.029 to +0.053, t 3.8 to 5.4), and a size-only ranking collapses to exactly 0.500, so dividing cannot be gamed further. The size note and the splits comment say which key each figure is on, and the task probe, re-run under the declared key on 5 of the 30 splits, puts untuned LightGBM at 0.598 against 0.561 for a selected linear model, 0.545 for a random forest and a linear model, 0.527 for the best single feature chosen per split and 0.517 for the class shares, with no flag raised, so the single-column reading that made this a candidate to drop is gone. `dataset check`: 0 errors, 0 warnings. No data, split or target change.

13. **Keep the protocol line with the sat-out releases' measured size, or score only each held-out project's latest release?**

   * **Problem:**
     - The protocol bullet gave the channel's size as "+0.018 ± 0.0025 mean ROC AUC within release", a number measured under the retired metric, before the release filter, and on the mildest form of the exploit, a twin's 210 history columns.
     - Measured under the declared metric, its strongest and simplest form gains +0.073 ± 0.018 Popt (8 of 9 splits): match a test row to a later sat-out release of its own project on a 66-column syntax-tree and size profile, and add that row's label.
     - That is more than the whole value of the task under the same metric, where untuned LightGBM beats file size by +0.065 ± 0.003 (60 of 60 splits), and it reaches the 40% of test rows that find such a match (22% to 62% per split).
   * **Reopens:** issue 9, settled by Andrej on 2026-12-13 as option B (the protocol line rewritten, no data change)[^s3r13-i9]; the remedy is not in question, only the size the line states, which is restated in the definition with this round's text fixes.
   * **Effect on the task:** none on the scored task. The channel needs rows no method is handed: each test side holds exactly one release of each held-out project, so a transductive model gets nothing (the same link inside the test side is -0.008 ± 0.004 ROC AUC over 9 splits), and what changes is only what the benchmark has to catch.
   * **Background:**
     - No sat-out release can leave the frame: each is a training row in every fold whose training side holds its project, and the rule that covers rows outside a fold rules out shipping a frame per split[^s3r13-l9].
     - The 2026-12-13 decision rested on +0.018 being far below the two gains the curator had settled with a protocol line alone, so at +0.073 that comparison has to be made again.
   * **Experiments:** 9 splits, untuned LightGBM (200 trees), the twin matched inside the project on 66 syntax-tree and size columns and only among later releases; mean ± SE over splits.

     | Ranker on the test fold | Popt | ROC AUC |
     |---|---|---|
     | untuned LightGBM (200 trees) | 0.5502 ± 0.0178 | 0.7991 ± 0.0118 |
     | the same, with the sat-out twin's label added | 0.6234 ± 0.0198 | 0.8258 ± 0.0143 |
     | gain | +0.0732 ± 0.0182 (8 of 9 splits) | +0.0267 ± 0.0086 (9 of 9) |

     The earlier figure, the twin's 210 history columns under the retired metric and before the release filter, was +0.018 ± 0.0025 mean ROC AUC within release (28 of 30 splits); 80% to 82% of these profile matches are the same file in the project's next release.
   * **Consistency:** the two channels of this kind the curator kept with a protocol line alone were of the same size relative to their tasks, `spanish_motor_insurance_coverage_level_2022_2024` (+0.12 on the declared Gini) and `loan_default_prediction_imperial_college` (normalized Gini 0.20 to 0.63)[^s3r13-prec], and the alternative that removes the channel was priced and declined on 2026-12-13.
   * **Panel:** the split audit measured the stronger form and asks for the restatement, the critic calls the stated size refuted, the advocate concedes that it understates the channel, and the mediator finds nothing in the new number that sets this case apart from the two precedents.
   * **Beyond this dataset:** the participant kit writes no protocol line into its task card and its scoring script loads the whole frame, so a line in the kit or a harness that hands a method only the fold's train and test rows would close this class of channel for every dataset that carries a protocol line.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | B' | Protocol line with the measured size (implemented) | the bullet names the sat-out releases and the +0.073 ± 0.018 Popt a method reading them would gain, on 40% of test rows; no change to data, split or score | the rule's own remedy; the same call as the two precedents; nothing in the frame has to move | the benchmark must catch a method that reads rows outside its fold |
     | C | Score only each held-out project's latest release | each test side keeps the newest release of a held-out project | no later release of a test file exists anywhere in the frame | the same 38 releases tested in every repeat instead of 222; the scored releases cluster at the project ends; priced and declined on 2026-12-13 |

   * **Recommendation:** B', the restatement alone: nothing in the larger number sets this case apart from the two channels kept with a line, and C's cost was already weighed and declined. **Decision:** B' or C?

   **Added (AI, 2026-12-15), the source's own evaluation read from the preprint and the replication notebook:** the
   source scores no ranking at all. Its Sec. 5.2 eq. 3 bounds the cost ratio C between quality assurance and defects,
   `sum of size(s) over the files predicted defective / |D_PRED| < C < sum of size(s) over the files predicted clean /
   |D_MISS|`, with size in logical lines, a defect defined as the set of files it affects, and `D_PRED` the defects
   every one of whose files is predicted defective. The notebook computes it on hard labels from a Gaussian naive
   Bayes, with `efforts = data['SM_file_lloc']` - the column this definition already uses as the effort - and reports
   per model the median and the mean absolute deviation of the two bounds over the releases, with infinities replaced
   by a constant, ranked by a Friedman test with a Nemenyi post-hoc. There is no scalar per model, by construction.
   Two things follow for this issue. First, the per-issue matrix the bound needs is in the raw release CSVs, as one
   0/1 column per issue named `<issueid>_<severity>_<fixdate>` (33 of the 4,225 columns of `commons-compress-1.7`),
   so a metric faithful to the source is not blocked by missing data, only by its need for a threshold, which the
   shipped prediction format (probabilities) does not give. Second, the quantity the source's lower bound minimises
   is lines reviewed per defect caught, so the order that minimises it is defects per line - which is this issue's
   option A, now on the source's own ground rather than on a comparison with discrimination.

   **Notes for the AI:**
   - B': nothing further in the definition; the protocol bullet carries the measured size since 2026-12-14. A CC line.
   - C: in `_make_splits`, keep in each test side only each held-out project's latest release; recount the releases tested, the rows never tested and the scored releases in `splits_comment`, `accepted_check_warnings` and `task_summary`; re-measure the twin channel and the size note's figures on the new splits; re-run `dataset check` and the group and task probes; a CC line.

   **Resolved (2026-12-15, Andrej):** retired, the protocol line as it stands. The channel is not a leak: nothing of
   the test side reaches training, and as the issue states it "needs rows no method is handed" - each test side holds
   exactly one release of a held-out project, so the transductive form of the same link is worth -0.008 +/- 0.004.
   The corrected size is already in the definition with this round's text fixes, so nothing was left to decide.
   `dataset.py` unchanged; the record has the CC line.

   [^s3r13-i9]: Andrej, 2026-12-13, on issue 9: "Agree", on the answer that recommended B, the protocol line rewritten with the measured size and no data change.
   [^s3r13-l9]: **LEAK-9** (Should; amended 2026-11-29, Lennart): an evaluation leak is fixed in the scoring or by a protocol line the benchmark checks, not in the data; the protocol covers every row outside a fold and reads only the fold's train side and each test row's own features; a definition where a later row carries the label says so in its notes.
   [^s3r13-prec]: `spanish_motor_insurance_coverage_level_2022_2024`, the next year's premium and bonus class read from another test row, +0.12 on the declared Gini (Andrej, 2026-11-09); `loan_default_prediction_imperial_college`, the next loan's default flags, normalized Gini 0.20 to 0.63 (Andrej, 2026-11-10); both kept with a protocol line and no data change.

**Review panel:** ship after changes (third-round mediator, 2026-12-14). Third round: a fresh panel with two independent measurement runs reproduces every validity finding and leaves the data, the target, the cohort, the features and the split standing; what it changes is text (the sat-out channel's size in the declared metric, the repeats exception's stability sentence and compute, the scored coverage, the release filter on our label, four wrong numbers, the baselines of the size note, the dispersion columns, two notes round 2 decided, the time basis) and it puts two questions to the curator: the metric's ranking key (issue 12) and whether the restated protocol line is remedy enough for a channel now measured at +0.073 Popt (issue 13).
ship after changes (second-round mediator, 2026-12-12). Second round: the fresh panel, the devil's advocate and the debate reproduce the recorded counts and leave the left cut, the `ISSUE_*` drop and the split standing. The metric is reopened on its measure (issue 8: under the source's effort-aware Popt a model beats file size, under ROC AUC within release the best tuned model ties it), the protocol line's size falls (issue 9: +0.018 through the held-out projects' other releases in the frame) and the 10 repeats are put beside huesken (issue 10); the `FOLLOW_UP_END` comment, the `CHANGE_TYPE_*` and small-release notes, `project` out of `_feature_types` and the reworded metric reason are text fixes that need no decision. The mediator also proposes accepting the few-groups warning, with Andrej's 2026-12-03 note on issue 5 as the reason; issue 5 was resolved as "left unaccepted", so this waits for Andrej's yes (issue 11).
ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and
the critic's briefs converged. Claim audit: no validity claim refuted; the target wording (16.8% already reported),
the issue-level fix date and "size carries most of the signal" corrected (file size alone 0.783 pooled, 0.821 within
release; the note in `dataset.py` now says so). Column audit: no column leak; `_improvment` is Jira's "wish" type. Split audit: right with notes (grouped by
project; a temporal split fails on shared bugs). Domain practitioner: fit approximate; scores within a release.
Blind review: would benchmark; asks to prune the SM aggregates (optional). Task gamer: a next-release self-link,
+0.053; after the applied rounding still +0.046 (issue 2). Applied with no decision: ages in months and the release
year, the protocol line, per-file fix dates (31 more rows `Yes`, 4,074 against 4,043; a file's own fix never comes after the issue's last fixing commit, so no row turns `No`; the claim audit's 39 came from its own match of files and was not reproduced), the target wording, fit approximate, the notes.
Disputed and handed over: the left cohort cut (issue 1), the protocol-only remedy (issue 2), the `ISSUE_*` counts (issue 3),
the metric unit (issue 4), the warning acceptances (issue 5).

<details><summary>Mediator: smartshark_release_defect_prediction</summary>

```text
MEDIATOR REPORT: smartshark_release_defect_prediction (2026-11-09)

Summary (15 lines or fewer):
- Verdict: ship after changes. No Must is broken in a way the definition cannot fix.
- Must-fix: the next-release self-link (LEAK-10). release_date - MOSER_age gives each file a birth day. That links 81% of rows to the same file in the next release, whose counts fall inside the label window (0.787 -> 0.839, up in 9 of 9 splits). Fix: round MOSER_age to months and drop release_date or round it to the year, then re-run the gamer's link.py. If the gain stays above noise (+0.002), add a LEAK-9 protocol line. I did not run this experiment: the gamer's work/link.py is not in the run folder. The re-run is part of the change.
- Changes that need no decision: the target wording, per-file fix dates for the 39 rows, fit set to approximate (jm1 precedent), and notes on ISSUE_*, _improvment = Jira 'wish', and 279 vs 398 release dates.
- For the curator: (1) LEAK-25 left cohort rule, a validity Must and a departure from the 2026-10-21 amendment; (2) the metric, B (mean ROC AUC within release) vs pooled, plus a MET-5 amendment; (3) ISSUE_*: measure them, then keep or drop.
- Consistency: label window and regime are consistent. Fit approximate follows jm1. A cohort rule that reads the label departs from precedent unless the curator accepts the recording-start fact. Metric B follows protein/huesken and is the third case of its kind, so an amendment is due.

1. JUDGMENT RECORD
Verdict: ship after changes.
Validity: SEL-1/2/16 hold. USE-1 holds; the fit is approximate, not direct (USE-8: the one-year horizon is ours). LEAK-24 holds (one-year window, probe 13 clean). LEAK-10 is triggered by the next-release self-link and is fixed by rounding age and dropping or rounding the date; the gamer's link re-run confirms it. LEAK-10 for ISSUE_* is a weak soft leak, noted (best single column 0.626). LEAK-25 is open: the left cut reads the label at project level (curator, issue 1). LEAK-16..21 hold (0.0% copies). SPLIT-1/3 hold (grouped by project, the source's design; temporal fails SPLIT-9/14).
Value: TP-1 is flagged as a question, not a failure. File size alone scores 0.783 pooled (= LightGBM) and 0.821 per release (> LightGBM 0.811). Keep it; check model separation under the chosen metric.
Quality: CLEAN notes on _improvment (Jira wish), the gini sentinel, and the 2,773 redundant SM_* aggregates (pruning optional). groups_test_groups_few is accepted with the builder's wording.
Weighed: source +, real use +, size dominance -, width -.
For the curator: issue 1 (LEAK-25 cohort marker), issue 2 (metric unit, MET-1/MET-5), issue 3 (ISSUE_* measure-then-keep/drop).

2. CHANGES TO MAKE NOW (no decision needed)
a. LEAK-10 (Must, P4): round MOSER_age (to months, or coarser if needed) and drop release_date or round it to the year. MOSER_weighted_age and any other exact-day age field need the same treatment if they let the birth-day key be rebuilt. Re-run the gamer's link.py and exploit.py on the changed frame. If the gain is at noise (about +0.002), add a "Potential leak, kept on purpose:" line only if some gain is left. If it stays above noise, add a LEAK-9 protocol line (a participant must not link rows across releases) and a note with the measured gain. Exploit 2 (position from the end, +0.006, at noise) goes away with the same fix; re-measure it in the same run.
b. USE-5: the target reads "a bug present at the release, fixed within one year". Add the sentence that 16.8% of Yes rows were already reported in Jira at the release.
c. USE-5 (May): take the per-file fix date from _bug_fixes.json (this flips 39 rows) or say "the issue's fix date". Both sides accept either; per-file is the more exact.
d. USE-8: set fit to approximate, with fit_reason naming the one-year window, the cross-project-only regime and the pooled unit (if A). This follows the jm1, alfa_battle_2_0_task_2 and differentiated_thyroid_cancer_recurrence precedents. The builder argued for direct; no precedent keeps a curator-chosen horizon as direct.
e. P7 notes: ISSUE_* use Jira priority/type as of the 2018-19 collection (LEAK-10 note, weak). `_improvment` = Jira type "wish" (constants.py l.57), so it gets a note or a rename to `_wish` and is not merged with improvement (the blind reviewer's merge is wrong by the source code). Explain the 279 release dates vs 398 releases (the cohort cuts: 56 right, 62 left; several releases share dates). Accept groups_test_groups_few and the gini sentinel with the builder's texts.
f. Optional quality (CLEAN, no Must): prune the redundant SM_* inequality aggregates. Not required for shipping.

3. ISSUES FOR THE CURATOR (ranked)
Issue 1. Left cohort rule (P4, LEAK-25 Must).
- Problem: 62 releases (5,815 rows, all No) are dropped because their window closed before the project's first linked fix. That date comes from the label.
- Effect: validity. The rule reads the label; the alternative keeps 5,815 possibly unrecorded No rows or cuts 100 releases.
- Advocate/builder/domain: keep A. The first linked fix dates the start of issue linking, a recording event. This is like account_debt_south_africa (located by a data property, then shown by the label). Option C loses 100 releases, including calcite-1.0.0 with 130 defective files.
- Critic/precedent checker: the 2026-10-21 amendment allows only rules that do not read the label. Use a label-free marker (the project's Jira/link start from kit metadata) or give a reason that does not use the label.
- Not a rank conflict: LEAK-25 holds on its own. Under the rule as worded, A departs from it.
- Decision: (a) keep A, writing the recording-start reason as an exception, which is the first of its kind; (b) keep the rows; (c) a label-free marker. What would settle it: whether the kit has a per-project issue-tracker or link start date. If it does and it matches the first linked fix, (c) costs nothing.

Issue 2. Metric unit (P6, MET-1 Must, MET-5).
- Problem: the actor ranks within one release; pooled ROC AUC mixes projects (LightGBM 0.783 pooled vs 0.811 per release).
- For B (advocate, critic, domain, precedent): mean ROC AUC within release, with `release` as a scoring column. This follows protein_model_quality_rf_pcp and huesken_sirna_efficacy. An effort-aware Popt is a further option (domain).
- For A: the standard fallback, no new code (mean_group_roc_auc needs tests).
- Decide together with github_pull_request_acceptance. If B, write the MET-5 amendment (third within-unit exception) and re-run the TP check that models still separate from SM_file_lloc (0.821 per release).

Issue 3. ISSUE_* fields read at collection (P4, LEAK-10 Should/weak; critic).
- Critic: measure what ISSUE_* add over the other counts; keep them with a note if the gain is small, otherwise drop the fields that can change.
- Column auditor/advocate: best single column 0.626, the standard "prior bugs" feature; a note is enough.
- What would settle it: one grouped run with and without ISSUE_* (minutes). This is a weighing call because the kit has no history to show actual retyping.

Cross-dataset items (kept for the curator's review, as the curator asked): scoring within groups (issue 2) and late-filled values (issue 3).

4. TASK GAMER EXPLOITS MAPPED
- Exploit 1, next-release self-link (+0.053): LEAK-10 Must (a join across rows to future counts); LEAK-9 if a protocol line is needed. NEW. The definition has no "Potential leak, kept on purpose" note for it. Fixed by change 2a.
- Exploit 2, release position from the end (+0.006, at noise): LEAK-10 (future knowledge). NEW, but negligible; it goes with 2a.
- Lookup in the published CSVs: out of scope (not a task flaw), as the gamer says.

5. AGREED FACTS
113,066 rows; 280 releases; 38 projects; 3.58% Yes; 3,260 features. No missing values. 0.0% copies across splits. Random split 0.945 vs grouped 0.784. Temporal split fails SPLIT-9 (8-22% shortcut positives) and SPLIT-14. Probe 13 is clean after the one-year cut. Single-feature AUC: ISSUE_major_bug 0.626, MOSER_bugfix 0.612. SM_file_lloc scores 0.783 pooled and 0.821 per release; LightGBM 0.783-0.786 pooled and 0.811 per release. 16.8% of Yes rows were already reported at the release; 39 rows flip with per-file fix dates. Self-link: 0.787 -> 0.839, 9/9 splits up; noise +0.002. _improvment = Jira wish. Cohort cuts: 56 releases right (35,390 rows), 62 left (5,815 rows).

6. CONSISTENCY
- Label window: consistent (LEAK-24 cases, cirrhosis LEAK-23).
- Grouped regime and groups_test_groups_few: consistent (heart_disease, huesken, etc.).
- Fit approximate: follows jm1, alfa_battle, thyroid.
- Left cohort A: departs from the 2026-10-21 LEAK-25 amendment. The distinguishing fact offered is that the first linked fix marks the recording start. Whether that counts is the curator's call (issue 1).
- Metric B: follows protein/huesken; A would depart without a distinguishing fact. Third of its kind, so the MET-5 amendment is due.
- No drift found.

Files: (the run folder) (reports) and (the run folder)
```

</details>

<details><summary>Claim audit: smartshark_release_defect_prediction</summary>

```text
Claim auditor: smartshark_release_defect_prediction (2026-11-09)
Verdict: ship-able after notes; one worth-benchmarking concern and two label-wording corrections. No validity refutation.
Tests run on the warehouse release_level_files.parquet and the builder's bug_fixes_long.parquet (no build).

| claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|
| 26,28,29 cohort counts | curation_comments, claims 26-29 | recompute filters | holds | right 35,390 rows/56 rel; left 5,815/62 (left-only = left-any); kept 113,066, 280 rel, 38 proj, 3.58% Yes. (shipped_stats.txt "left-dropped 100 / 17,823" is the stricter option C, not the code) | LEAK-24/25 |
| 24 label = a bug present at release, fixed within 1y | task_summary.predicted, claim 24 | first_bug_fix vs release_date; per-file fix dates in _bug_fixes.json | holds with nuance | 0 rows with a fix before the release; 3 at delay 0 days; column date is the issue-level date: 39 rows labelled No whose own per-file fix commit is within 1y (1.0% of Yes), 359 files whose column date differs >1 day from the per-file earliest fix | USE-5 |
| features known at release, no label in features | claim 13-14, 36 | ROC AUC of each ISSUE_*bug count and MOSER_bugfix vs label | holds | best ISSUE_major_bug 0.626, MOSER_bugfix 0.612, others ~0.50 | LEAK-10 |
| "predicted: a bug that will need a fix" (forecast framing) | task_summary.question/predicted | share of Yes rows whose labelling bug's Jira issue was created before the release | partly refuted in wording | 16.8% of the 4,043 Yes rows: the bug was already reported at the release (known to the team, not in the features) | USE-5, USE-3 |
| 43/40 "size carries most of the signal" (lloc 0.755 vs LightGBM 0.786) | curation note, claims 40,43 | SM_file_lloc as an unfitted score on all kept rows | refuted in degree | pooled ROC AUC 0.783 (= builder's LightGBM pooled 0.783); mean per release 0.821 over 261 releases with both classes (> LightGBM per-release 0.811) | TP-1..TP-5 |
| no copy across split, project groups | claims 30-31 | release_date -> project unique | holds | each release_date maps to one project; builder probe 5 0.0% | LEAK-16..21 |
| metric fallback roc_auc | metric reason, claim 35 | read reason; per-release vs pooled | holds as fallback; unit concern stands | pooled vs per-release differ by ~0.04 for both lloc and LightGBM | MET-1, MET-5 |
| fold computability (dummy via scorer) | README splits | untested | untested: needs the 18 GB build; README gives 20-56k test rows, >=818 Yes per fold | MET-2 |
| ISSUE_* as of collection | claim 15 | untested | kit has no history | LEAK-10 |

Ranked refuted / untested:
1. Worth benchmarking (TP, Should): one raw feature, file size, equals untuned LightGBM pooled (0.783) and beats it per release (0.821 vs 0.811). Changes: the note "size carries most of the signal" understates; the task may not separate models. Mildest remedy: rewrite the note with these numbers and add a REVIEW.md issue (keep, or rerun task probes with a tuned model before shipping); if the metric goes per-release (builder issue 4), report that lloc alone already scores 0.82.
2. Target wording (USE-5, Should): 16.8% of positives are bugs already reported in Jira at the release; "will need a fix" reads as unknown future bugs. Remedy: one sentence in the target bullet and task_summary.predicted ("including bugs already reported but not yet fixed").
3. Label date (USE-5, May): the fix date is the issue-level column date, not the file's own fix commit; 39 rows (1% of Yes) flip. Remedy: say "the issue's fix date" in the bullet, or take the per-file date from _bug_fixes.json.
4. Untested: dummy scoring per fold (needs build); ISSUE field edits after release.
Scratch: none kept (inline runs).
```

</details>

<details><summary>Column audit: smartshark_release_defect_prediction</summary>

```text
Column auditor: smartshark_release_defect_prediction (2026-11-09)
Verdict: ship after one small cleaning fix; no leak found among the 3,260 features.

Frame audited: the builder's expframe.parquet (113,066 rows; the same cohort and label as the definition). Source code read:
mynbou smartshark_plugin.py, mynbou/path.py, mynbou/constants.py (collection-tools in the kit).

COLUMN TABLE (by family; 3,260 columns cannot be listed one per line, and every member of a family shares meaning, timing and dtype)
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
SM_* (2,773 after drops) | SourceMeter static measures of the file, and of its classes, methods, enums, interfaces and annotations aggregated as sum/min/max/avg/median/stdev/gini/atkinson/hoover... | yes, measured at the release commit | float/int, numeric by meaning; gini in [-2,0] is the source's formula, not a sentinel | fine (gini scale anomaly is documented) | CLEAN-10, CLEAN-14
PMD_* (186) | PMD rule violation counts, by rule, severity and rule type | yes, at the release commit | int counts; dtype probe flags 2 PMD_rule_type_* as code_name: they are counts of 0-3, numeric is correct | fine | CLEAN-1
AST_* (65) | number of Java syntax-tree nodes per type | yes | int counts | fine |
DAMBROS_* (170), HASSAN_* (5) | D'Ambros change/entropy history measures, Hassan change-entropy measures | yes, over the window before the release | float | fine | LEAK-37 (window ends at release, not at outcome)
MOSER_* (17) | Moser process measures: revisions, authors, churn, bug-fix commits, refactorings, age, weighted age | yes; age = days from file creation to release (path.py l.592); MOSER_bugfix counts fix commits BEFORE the release | int/float; *_code_churn = added minus deleted, so negative values (min -3,194) are real; the dtype flag code_name is wrong, they are measured quantities | fine | CLEAN-1
CHANGE_TYPE_* (5) | counts of changes by type (computation, data, interface, logic/control, other) in the window | yes | int | fine |
REFACTOR_* (13) | RefDiff refactorings in the window | yes | int | fine |
ISSUE_<priority>_<type> (25) | number of distinct Jira issues linked to commits that touched the file in the six months before the release, by Jira priority and Jira issue type (path.py l.419, _add_linked_issues; NOT the hand-validated type) | the links exist before the release; priority and type are as Jira held them at collection (2018-19) | int counts; CLEANING PROBLEM: `improvment` is the source's mapping of Jira type "wish" (constants.py l.57: 'wish': 'improvment'); the four columns ISSUE_{major,minor,critical,trivial}_improvment are a distinct category (wish), not a typo duplicate of improvement - see finding 2 | leak: none measured (best single ISSUE column ROC AUC 0.626, ISSUE_major_bug; files with any pre-release bug issue 10.5% Yes vs 2.5%) ; mild hindsight only | LEAK-10
release_date | date of the release commit | yes (USE-6) | datetime | fine; under project-grouped splits it carries era only (yearly Yes rate 2.3-5.9%) | USE-6
project | Apache project name, the group | yes | categorical; group column, removed from features by feature_columns | fine | SPLIT-3
defect_within_1y (target) | a hand-validated bug present at the release and fixed within 365 days | outcome | Yes/No | fine |
Dropped (correct): file (path id), release (id), imports (names own packages), BUGFIX_count and the per-issue columns (the label), first_bug_fix (label date), 478 constants, 452 exact copies.

PROBLEMS, RANKED (principles.md order: leaks before cleaning before wording)
1. (P4, LEAK-10, Should-note; strength weak) ISSUE_* priority and type are read at collection, not at the release, and the type is the raw Jira type, while the label uses the hand-verified type (path.py l.347 issue_type_verified vs l.419 issue_type). So the features do not use the post-hoc validation: good. Remaining hindsight: an issue retyped or reprioritised after the release. Measured strength: per-column ROC AUC <= 0.626; removing nothing is warranted. Also checked: a multi-commit bug fix whose early commits precede the release would show in ISSUE_*_bug and MOSER_bugfix while its last fix labels the row; the builder found 9.8% of label bugs created before the release. ISSUE_*_bug>0 rows are 10.5% Yes, MOSER_bugfix AUC 0.612: ordinary, the field's standard "prior bugs" feature. Remedy: the curation note already says this; nothing more.
2. (P7, cleaning, minor) The dtype probe's four `code_name` flags (MOSER_max/sum_code_churn, PMD_rule_type_security..., PMD_rule_type_unnecessary...) are all counts or measured quantities: numeric is right, no change. The `_improvment` ISSUE columns (465, 70, 9, 29 nonzero rows for major/minor/critical/trivial) are Jira "wish" issues by the source's mapping; the names mislead. Mildest remedy: a note bullet saying `improvment` = Jira type wish (constants.py), or rename to `ISSUE_<p>_wish`. No merge.
3. (P7, CLEAN-14) `_gini` aggregates lie in [-2,0] with -2 for a single value (a constant-member sentinel by construction); builder already proposes accepting the sentinel warning. Agree; note is present.
4. Builder's draft issues, column view: issue 1 (one-year window) - the label columns and first_bug_fix are all dropped from features, no remnant of the window leaks; agree A. Issue 3 (left cohort uses project-level first fix) - not a feature, no column effect. Issue 4 (metric per release) needs a `release` scoring column, which the frame no longer has (dropped in step 4); if B is chosen, keep `release` as a scoring column, never a feature.

No question for the curator beyond the builder's five.
```

</details>

<details><summary>Split audit: smartshark_release_defect_prediction</summary>

```text
SPLIT AUDITOR - smartshark_release_defect_prediction
Verdict: RIGHT WITH NOTES (grouped by project, 3x3, 10-14 test projects per fold).

Regime. Use case as written (task_summary, Question) is a project without its own defect history = cold start on a
new entity; the source's experiment (Sec. 5.9) is cross-project. Group id `project` is a true id (38 Apache
projects), not a cluster. Files recur across releases within a project (a bug labels a file in 2.6 releases on
average): all of a project's releases stay on one side, so no recurrence crosses the split. Probe 5: 0.0% copies
across 9 splits; all 2,021 duplicate rows inside one project. Hidden-group check: IID 0.945 vs grouped 0.784
(gap 0.160) - IID would reward file recurrence; grouped is the honest score for the declared use.

Alternative (temporal, known project) measured by the builder (experiments.log), not re-run: without a gap
220/445, 187/866, 472/977 test positives share the same bug+file with training (SPLIT-9 shortcut, worth +0.03 to
+0.05 AUC); a 1-year gap equal to the label window removes it but leaves 27.6% / 36.2% / 53.2% of rows for training
(SPLIT-14 fails in 2 of 3). I agree with the builder's draft issue 2: grouped, recommend keep.

Notes (ranked):
1. P4 (USE-10, note only): grouped split trains on later releases of other projects when testing older ones
   (2005-2016 mixed). No shared files/bugs cross, so no label leak; ecosystem-wide drift (tools, PMD rule versions)
   is seen from the future. Mild; remedy: none needed, say it in the "What the test data stands for" line.
2. P4/P6: prediction unit = row, aggregation none, but the actor ranks within one release; pooled ROC AUC mixes
   projects with very different base rates and sizes (per-release 0.811 vs pooled 0.783). This is a metric issue
   (builder's P6 concern), not a split one; the split supports a per-release metric if the curator wants one.
3. Warning `groups_test_groups_few` (10-14 test projects/fold; grouped fold SD 0.051): accept; 3 repeats keep it
   readable. Remedy if wanted: 5 folds x 3 repeats.
4. Label delay: the one-year label window plus the cohort cut (window closed by 2018-01-01) means every shipped row's
   label is matured; under a grouped split no training row's label is in the test's future-unknown sense. Pass.
No re-split, gap or filter required.
```

</details>

<details><summary>Domain practitioner: smartshark_release_defect_prediction</summary>

```text
Domain practitioner report: smartshark_release_defect_prediction (2026-11-09)
Actor: QA / release lead of an Apache Java project with no defect history of its own, at the release commit, choosing which files to review or test first under a fixed review budget.

FIT: approximate (the declared "direct" is a slight overstatement). One sentence: the inputs are all mine at the release and the label is a hand-validated bug I would want to catch, but I act on a budgeted ranking of one release's files weighted by review effort, while the dataset scores a pooled ranking of rows across several held-out projects, and the one-year label horizon is our choice, not the source's (USE-8, builder issue 5).

1. Inputs at the prediction moment (USE-6)
 - Have: static measures, PMD warnings, six-month change/author/refactoring history - all computed from the release commit backwards (mynbou). Good.
 - ISSUE_<priority>_<type> counts use Jira priority/type as of collection, not as of the release: small soft leak; I would only have the then-current values. Accept with the note already in curation_comments.
 - release_date: I have it, but in a cross-project model it is a calendar proxy for prevalence era (2.3-5.9% by year); harmless, not a decision input I would use. Low.
 - Missing that I would always have: the file's own past defect count in my project (dropped by design of the cross-project setting) and the release identity. The release is what I rank within (see metric). Not a feature gap, a unit gap.
2. Target: "bug present at release, fixed within 365 days" is a reasonable proxy of "file will cost a post-release fix"; one year matches a typical support/maintenance horizon. I would want a score/probability to rank, then cut at my budget (effort in LOC). Option A of builder issue 1 is right; I support it. Bugs never linked to a fix stay invisible, as in all defect data.
3. Row vs decision: one row = one file-release = one review/test-priority decision. Yes. Test data = unseen projects, matching "a team without its own data" (the source's cross-project design, Sec. 5.9). In practice most teams that care have their own history (release-wise within-project is the more common practice), so the grouped regime covers the minority but literature-backed scenario; the builder's leakage numbers (8-22% of temporal test positives share file+bug with training, SPLIT-9) justify grouped. Support builder issue 2 grouped.
4. Would I use it: as a triage aid, yes, if it beats "sort by LOC" clearly. The probe shows LOC alone 0.755 vs LightGBM 0.786 ROC AUC: the model's lift over size is small, which is the known story of the field (effort-aware evaluation exists precisely because size dominates). I would distrust a model that just ranks big files first, since reviewing big files costs proportionally more. Trust needs effort-aware gains per release.
5. Metric: PARTLY. The fallback ROC AUC is a ranking metric (MET-8 ok; source fixes no threshold or single cost, so no MET-6/MET-7 threshold metric; imbalance alone does not argue for AUPRC, MET-9). But (a) the unit is wrong for MET-1: I rank within one release, pooled AUC across projects rewards calibrating between-project base rates (pooled 0.783 vs per-release mean 0.811); (b) it ignores effort: the source's own cost model uses LOC as effort (Sec. 5.2), and the field's standard is effort-aware ranking (Popt / recall at 20% of LOC, Mende & Koschke 2010, Kamei et al. 2013).
 Choice: my ideal is mean over releases of an effort-aware measure (Popt or recall@20%LOC); the minimum fix I would accept is builder option B, mean within-release ROC AUC with a `release` scoring column (MET-1). Support B over A. An effort-aware metric needs a new library metric and a LOC scoring column (which is also a feature, so it must be kept as a feature and flagged as metric input); log that as a curator option.

Gaps ranked by how much they change the task
 1. Metric unit and effort (pooled AUC vs within-release, effort-aware ranking) - MET-1; changes which models win (size-only rankers look good under AUC, bad under Popt).
 2. Regime: cross-project only; within-project release-wise is the more common real deployment (USE-10). Justified by leakage, state in fit_reason.
 3. Label horizon chosen by us (365 days) - USE-5/USE-8; fine, but argues fit = approximate.
 4. ISSUE_* counts read at collection time - small leak (USE-6).
 5. release_date as feature - minor.

What an expert would change: score per release, effort-aware (Popt or recall at 20% LOC), or at least mean within-release ROC AUC; label fit approximate; keep one-year window and grouped split; keep the 62-release left-cohort drop (builder issue 3 option A, sensible: those files cannot have a recorded fix).

Sources: dataset.py and README.md of the folder; builder_report.md draft issues 1-5; Herbold et al. 2022 EMSE 27:42 Sec. 4.1, 5.2, 5.9 (as quoted in the definition); Mende & Koschke 2010 (effort-aware defect prediction, Popt); Kamei et al. 2013 TSE (JIT, effort-aware recall at 20% LOC); metrics.md MET-1, MET-6-MET-9; use_case.md USE-1, USE-5, USE-6, USE-8, USE-10. No web lookups beyond domain knowledge.
```

</details>

<details><summary>Blind review: smartshark_release_defect_prediction</summary>

```text
BLIND REVIEW: smartshark_release_defect_prediction
Verdict: include with changes. It is a real, well-known cross-project defect-prediction task (SmartSHARK, Herbold et al., EMSE 2022, IND-JLMIV+R labels). Prune the 2773 SM_* aggregate columns and keep the grouped split.

Task: each row is one Java source file at one release of one of 38 Apache projects (113,066 rows). The target says whether the file gets a post-release defect within 1 year. QA staff or developers would use the prediction at release time to decide where to spend review and testing. The use is real, and cross-project (grouped by project) matches how it would be deployed on a new project.

Evidence:
- Positive rate 3.6% (4043/113066); per-project rate 0.4%-9.1%.
- Signal: LightGBM with GroupKFold(3) on project, using 491 non-SM + SM_file features, gives AUC 0.785/0.777/0.811. A single feature (SM_file_lloc, file size) already gives 0.773/0.757/0.762. Best single-column AUCs are about 0.78, all size proxies (AST_node_count, SM_*_loc_sum).
- No column looks leaky. ISSUE_*, MOSER_bugfix and HASSAN_* are history up to the release, which is standard in this literature. I could not confirm from the source that the windows end at the release date.

Concerns, ranked:
1. The benchmark mostly measures file size. Models gain only about 0.02-0.04 AUC over LOC alone, and the "effort-aware" literature notes this size confound. The task is still useful, but differences between models will be small and noisy. With only 38 groups, one project (manifoldcf, 19,125 rows = 17%) moves the fold scores a lot.
2. Width: 3259 features, of which 2773 are SM_* distributional aggregates (gini, theil, hoover, atkinson, entropy, ... of per-method/class metrics). They are highly redundant, and a 3-fold LightGBM on all columns did not finish in 9 minutes on 4 threads. Change: keep the SM_file_* metrics and a few avg/sum/max aggregates, or drop the inequality indices.
3. Near-duplicates across releases: unchanged files repeat release to release. 2,575 feature rows are exact duplicates (2,566 even with project included). The grouped-by-project split keeps them out of test, so this is fine, but it would break under a random split. Keep the group split.
4. Release coverage: 38 projects and ~279 project-release dates, while Zenodo says "IND-JLMIV+R for the 398 releases". Some releases appear to have been filtered out (maybe because of the 1-year window or a cut at 2016-12-31). I could not verify why.
5. Prep: release_date (datetime) is a feature. Across projects it adds little, but it lets a model learn era effects; I would drop it or turn it into release age. Typos in the source columns (ISSUE_*_improvment next to ISSUE_*_improvement) are split counts that should be merged. No missing values; no constant columns. The target is categorical Yes/No; that is fine.
6. Label quality: SZZ-style labels are noisy. The source itself says the 6M-SZZ version "should not be re-used", and this uses the recommended IND-JLMIV+R. It is acceptable.

Could not check: the replication notebook (how the 1-year window and the feature windows were computed), the paper text (paywalled), or a full-width model run.
```

</details>

<details><summary>Task gamer: smartshark_release_defect_prediction</summary>

```text
Task gamer report: smartshark_release_defect_prediction (ROC AUC, 9 grouped-by-project splits)

VERDICT: gameable by a lot. A file can be linked to itself in its project's next release, and that release's
counts cover the six months after the prediction point, inside the 1-year label window. AUC 0.787 -> 0.839.

HONEST BASELINE (work/baseline.py, work/baseline.log): untuned LightGBM, 300 trees, colsample 0.3, all features
  0.811 0.7906 0.7808 0.774 0.7781 0.8204 0.7879 0.7699 0.767  mean 0.7866
  Noise (+ random column): mean 0.7885, +0.002 (per split -0.001 to +0.005)

EXPLOITS, ranked by gain
1. Next-release file link (work/link.py, work/exploit.py, work/exploit.log)
   Birth day = release_date - MOSER_age (age is in days) is constant per file across releases; with the nearest
   AST/SM_file profile it links 81% of rows to the same file in the next release of the project. Features from
   the matched row: summed ISSUE_*_bug, MOSER_bugfix, revisions, churn, match distance, found flag, gap in days.
   Score 0.8392 (0.8514 0.8569 0.826 0.8431 0.8329 0.8511 0.827 0.8248 0.8399), gain +0.053 (+0.031..+0.066), 9/9 up.
   Single-feature AUC: next-release bug issues 0.71, next-release revisions 0.71. Link features alone 0.737;
   control on current-release counts plus release-level counts (work/linkonly.py) 0.671.
   Deployed model has it: no (counts cover the label window). Works because whole projects, with all their
   releases, sit in one test fold.
   Fix: round or drop MOSER_age, or round release_date to the month or year; or keep one release per project.
2. Release position from the end (fromlast, nrel; work/exploit.py)
   Label rate is 2.2% in the last release, 2.6% one before, 4-4.5% five or more back.
   Score 0.7923, gain +0.006 (-0.016..+0.016): barely above noise. Future knowledge (how many releases follow).
   Fix: same as 1.

FLAWS THAT HURT AN HONEST MODEL: none found. Not tested: dropping late-release training rows, whose lower label
rate may be censoring.

FOUND NOTHING
- Row order: shuffled; 104,930 project runs, 112,413 date runs in 113,066 rows;
  P(y=1 | previous row y=1) = 0.0386 vs base 0.0358.
- Missing values: none in any column.
- Release size AUC 0.48; gap to next release AUC 0.51; number of releases AUC 0.51.
- Copies across the split: impossible, folds hold whole projects.

NOT CHECKED: format/decimal artefacts, train-vs-test classifier, all-row transforms, a better linkage for
the 19% unmatched rows, the "+all" run (stopped).
Lookup in the published CSVs (they carry file names) would work; not a task flaw, not ranked.
Sources: doi 10.1007/s10664-021-10092-4; arxiv 1911.08938; zenodo.org/record/5675021
```

</details>

<details><summary>Precedent check: smartshark_release_defect_prediction</summary>

```text
Precedent check: smartshark_release_defect_prediction (2026-11-09)
Sources: register.json (5,226 decisions), leak_checks.md Cases (LEAK-23/24/25), metrics.md Cases (MET-5), use_case.md (USE-8), sibling jm1.

1. Label window, one year (draft issue 1, A) -- CONSISTENT.
   Precedents: LEAK-24 cases sf_permit_time (cut before 2024), consumer_complaints (settled archive); tunisian_fraud_detection_challenge
   (2026-11-04, Lennart: newest fiscal year cut). LEAK-23 cirrhosis_patient_survival_prediction: an outcome "within a fixed horizon,
   over the rows followed that long" - exactly A plus the follow-up cut. Probe 13 clean after the cut. No departure.

2. Regime, grouped by project (issue 2) -- CONSISTENT. The source's own cross-project design (SPLIT-1/3), temporal measured failing
   SPLIT-9 (8-22% shortcut positives) and SPLIT-14 (28%/36% train share). Accepting groups_test_groups_few with 38 groups follows the
   other definitions that accept it (heart_disease, open_university_learning_analytics_dataset, huesken_sirna_efficacy, airfoil_self_noise).

3. Left cohort rule (issue 3, A) -- DEPARTS WITHOUT A STATED REASON.
   LEAK-25 as amended 2026-10-21 (Lennart; caracas_cervical_cancer, account_debt_south_africa,
   fraud_detection_in_electricity_and_gas_consumption_1m) allows dropping unrecorded rows only when located "by a rule that does not
   read the label". Option A locates them by the project's first linked fix, i.e. by the label column of the same project (the builder
   says so: "reads the labels at the project level"). Option C (release-date cut) does not read the label and matches the amendment.
   Possible distinguishing fact: the first linked fix marks when issue linking started for the project (a recording event), the
   same kind of evidence as account_debt_south_africa's zero-debt file runs (located by a data property, then shown by the label).

   Reflection prompt (draft issue):
   Should the 62 releases before a project's first linked fix be dropped by a rule that reads the labels?
   **Problem:**
   - LEAK-25 (amended 2026-10-21) admits a drop only for rows located by a rule that does not read the label.
   - Option A locates the 62 releases (5,815 rows, all No) by the project's earliest fix linked to an issue, a label-derived date.
   - Option C (cut by release date) does not read the label but drops 100 releases, calcite-1.0.0 with 130 defective files among them.
   | Option | Pro | Con |
   |---|---|---|
   | a | Keep A, stating the fact: the first linked fix dates the start of the project's issue linking (the recording process), not an outcome of the dropped releases | reads labels at project level; first such exception to the 2026-10-21 wording |
   | b | Keep the 62 releases | no label reading; ships 5,815 rows that may be "not recorded" as No (LEAK-25 Must) |
   | c | Cut by a label-free recording marker (release date or the project's Jira/link start from the kit's metadata) | matches the amendment exactly | drops more rows (100 releases) or needs a marker the kit may lack |
   Recommendation: (a) only if the curator accepts the recording-start reading and writes it as the reason; otherwise (c) with a
   label-free marker if the kit has one.
   Footnotes: LEAK-25, LEAK-22.

4. Metric unit (issue 4) -- B FOLLOWS PRECEDENT; THIRD EXCEPTION OF ITS KIND.
   protein_model_quality_rf_pcp and huesken_sirna_efficacy (both 2026-11-04, Lennart) replaced the fallback with a within-group mean
   (mean_group_pearsonr) when the paper reports several metrics and the actor ranks within a unit (MET-5 exceptions). Here: several
   metrics, no criterion; the QA team ranks within a release; per-release 0.811 vs pooled 0.783. Choosing B is like-for-like; choosing A
   would depart from both without a distinguishing fact. Either way this is the third MET-5 exception of the "rank within a unit" kind:
   an amendment to MET-5 is due (principles.md, Exceptions and amendments). Note: mean_group_roc_auc is new code (definitions.md
   "Metrics" tests needed); a release scoring column must not be a feature (feature_columns drops scoring columns).

5. Fit wording direct (issue 5) -- DEPARTS, WEAK REASON GIVEN.
   USE-8 lists "a label definition the sources do not settle" as approximate; alfa_battle_2_0_task_2 (approximate: "a label without a
   stated horizon"), differentiated_thyroid_cancer_recurrence (2026-10-21, approximate: label definition not verified). Sibling jm1 is
   approximate. The one-year horizon is ours, not the source's. The builder's reason (a stated horizon on the source's validated labels)
   is a real fact but no precedent kept direct with a curator-chosen horizon. Prompt: option (a) direct, reason "horizon is a
   truncation of the source's own label, not a new definition"; (b) approximate naming the one-year window in fit_reason (matches
   alfa_battle/thyroid). Recommendation: (b). Footnotes: USE-8, USE-5.

Drift: none found (Lennart decided LEAK-24 and the MET-5 within-unit exceptions the same way each time).
Other calls (keep size/complexity single-feature signal, duplicates noted, ROC AUC fallback otherwise) consistent with LEAK-41/TP notes.
```

</details>

<details><summary>Advocate: smartshark_release_defect_prediction</summary>

```text
ADVOCATE OPENING BRIEF: smartshark_release_defect_prediction

Position: ship after changes. The problems found are fixed by changing the definition, which is the second-mildest rung of the remedy ladder. No Must is left that cannot be fixed, so exclusion does not apply.

1. The task gamer's next-release link is real; I concede it and propose a fix. Evidence: birth day = release_date - MOSER_age links 81% of rows to the same file in the next release. That release's counts cover the label window. AUC goes from 0.787 to 0.839, up in 9 of 9 splits. This breaks LEAK-10 (Must, P4) through a join across rows. Mildest fix: round MOSER_age, for example to whole months, and drop release_date or round it to the year. This removes the link key and keeps the age signal. Rerun the gamer's link.py to confirm the gain is back near noise (+0.002). This outranks excluding the dataset because the remedy ladder puts fixing the definition ahead of exclusion.

2. No other leak, and the split matches the use. The column auditor found no leak among 3,260 features. The best single counts are ISSUE_major_bug 0.626 and MOSER_bugfix 0.612. Probe 5 found 0.0% copies across splits. The grouped-by-project split is the source's cross-project design (Sec. 5.9, SPLIT-1/3). A random split scores 0.945 against 0.784 grouped, so random would reward file recurrence. A temporal split fails SPLIT-9 (8-22% of test positives share bug and file with training) and SPLIT-14. The precedent checker finds both the label window and the regime consistent (LEAK-23/24 cases). The split auditor says accept groups_test_groups_few as it stands; 5 folds x 3 repeats is the option if the curator wants it.

3. The use case is real, with an approximate fit, not a direct one (P3, USE-1). The domain practitioner (a QA or release lead) would use it as a triage aid. One row is one review decision, and every input exists at the release commit. I accept downgrading the fit to "approximate", as with the jm1 precedent. That is a wording change, not a reason to exclude.

4. "Size carries most of the signal" is not a TP failure (P6, TP-1: a flag is a question). File size alone scores 0.783 pooled, the same as LightGBM pooled. Per release it scores 0.821 against LightGBM's 0.811. The task still has headroom: the baseline is untuned, and defect prediction is known to be hard to beat over LOC, which is itself a finding a benchmark should show. Also, the mean ROC AUC within each release (option B) is the unit the actor ranks on. Under that metric, models must beat LOC within a release, which is the honest test. I back option B with release as a scoring column, as a third MET-5 exception that follows the protein and huesken precedents.

5. The left cohort rule (LEAK-25): keep option A and state the reason. The first linked fix marks when the project started linking issues to commits. That is a recording event, the same kind of evidence the account_debt_south_africa precedent accepted. Option C would lose 100 releases, including calcite-1.0.0 with 130 defective files. If the curator rejects the recording-start argument, use option C. Either way the dataset ships.

6. Label wording (USE-5), fixed without a decision. 16.8% of Yes rows were already reported at the release, so the target should read "a bug present at release, fixed within a year", not a pure forecast. The 39 rows whose own per-file fix falls within the year but are labelled No: switch them to per-file fix dates.

7. Cleaning (P7, CLEAN), changes that need no decision. Note the ISSUE_* fields as Jira type at collection time (a soft leak under LEAK-11 that weakens the signal; best AUC 0.626). Rename _improvment to its meaning (the Jira 'wish' type). Explain why 279 release dates differ from 398. Pruning the 2,773 SM_* aggregates is optional; it is a quality matter that does not block shipping.

Sources: the seven panel/*.report.txt files and builder_report.md in (the run folder)
```

</details>

<details><summary>Critic: smartshark_release_defect_prediction</summary>

```text
My position: ship only after changes 1 and 2. Points 3 to 5 are fixes or notes, and 6 and 7 are no reason to exclude. I took the phase-A evidence from the task gamer's report and from your digest; I did not re-measure anything myself. The full brief is in (the run folder)

1. **Next-release self-link (LEAK-10 Must; LEAK-9 Should).** release_date minus MOSER_age gives each file a fixed birth day, so 81% of rows link to the same file in the project's next release. That release's counts cover six months inside the label window, and whole projects sit in one test fold. AUC rises 0.787 -> 0.839 (+0.053, up in 9 of 9 splits). Remedy: round MOSER_age or release_date and re-run the gamer's link; if the gain stays above noise, add a LEAK-9 protocol line and a note.
2. **Cohort cut reads the label (LEAK-25 Must).** 62 releases are cut by the date of the first linked bug fix. Remedy: base the cut on a marker that is not the label (the recording start) or give a reason that does not use the label, then rebuild.
3. **ISSUE_* fields read at the 2018-19 collection, not at release (LEAK-10, LEAK-6).** Remedy: measure what they add over the counts alone; keep them with a note if small, otherwise drop the ones that can change.
4. **Target wording.** 16.8% of Yes are already reported at release, and the fix date is per file in 39 rows. Remedy: describe the target as "a bug fix linked within 1 year" and state the 39 rows.
5. **Metric (MET-5).** Pooled AUC is 0.783, the mean per release 0.811. Remedy: option B (mean ROC AUC within release, release as a scoring column) plus the MET-5 amendment.
6. **Value (TP-2; not an exclusion).** File size alone gets 0.783 pooled against 0.786 for LightGBM. Remedy: a note, and a check under metric B that the task still separates models.
7. **Quality (notes only).** 2,773 redundant SM_* aggregates, 279 release dates against 398 releases, the `_improvment` name, and a fit that is approximate rather than direct.
```

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

Decisive check, run here (a paired difference over the task gamer's per-split score files,
`participant_kit/work/scores_<mode>.csv`, 30 rows each; no model fit):

| Paired difference, mean ROC AUC within release, 30 shipped splits | Mean | SD | SE | t | Splits ahead |
|---|---|---|---|---|---|
| tuned LightGBM − file size alone (`size_only`) | +0.0019 | 0.0124 | 0.0023 | 0.86 | 16 of 30 |
| tuned + future twin (`t_twin2_fut`) − tuned | +0.0181 | 0.0135 | 0.0025 | 7.36 | 28 of 30 |
| tuned + random column (`t_noise`) − tuned | −0.0009 | 0.0043 | 0.0008 | −1.17 | 15 of 30 |
| tuned − untuned LightGBM (`base`) | +0.0191 | 0.0109 | 0.0020 | 9.57 | 28 of 30 |

This settles the one reading the sides disputed: under the declared score the best model the panel built is not told
apart from the size rule (t 0.86, 16 of 30), while the future twin is (t 7.4). The 0.0043 "noise SD" is the per-split
SD of a random-column difference, not the SE of the tuned − size gap.

**Judgment record**

```text
Verdict: ship after changes.
Validity: USE-1 holds (approximate fit); LEAK-10 holds (`ISSUE_*` dropped); LEAK-25 holds (label-free left cut);
  SPLIT-1 holds (projects held out, one release each); LEAK-9 holds as a protocol line, its size stale (+0.018, not
  -0.008); MET-1 in question: ROC AUC within release ties the best model with the size rule (issue 8).
Value: TP-2, real signal across projects (group probe 0.805 ± 0.027 grouped); keep.
Quality: SPLIT-33 departure (10 repeats) kept with a corrected reason (issue 10); CLEAN-10 notes.
Weighed: source +, size +, metric -, consistency (repeats) -.
For the curator: issue 8, the metric (validity); issue 9, the protocol line's size (leak note); issue 10, repeats
  against huesken (consistency).
```

**Per decision**

| # | Decision (Andrej) | Verdict | One line |
|---|---|---|---|
| 1 | Left cut on first linked issue (12-02, C) | stands | marker is any linked issue, untouched by retyping; totals reproduce (claim auditor, devil's advocate) |
| 2 | Protocol line, link closed by the split (12-03, D) | reopen (size) | remedy stands; the stated gain falls: +0.018 through sat-out rows (issue 9) |
| 3 | `ISSUE_*` dropped (12-03, B) | stands | LEAK-10 Must; no case found against |
| 4 | Mean ROC AUC within release (12-03, B) | reopen (weakened on the measure) | grouping stands (MET-18); measure drops the source's effort (issue 8) |
| 5 | Warnings left unaccepted (12-03, ok) | falls (bookkeeping) | the curator's note is an acceptance reason; accept now, no decision needed |
| 6 | One release per held-out project (12-03, D) | stands | source's Sec. 5.9 design; train-as-deployed adds no era gain (0.784 vs 0.776 size-matched) |
| 7 | 10 repeats (12-04, B) | reopen (consistency) | reason inexact; huesken (same structure, 20) never shown to the curator (issue 10) |

**Changes to make now (no decision)**

- Accept `groups_test_groups_few` with the curator's 12-03 reason ("few test projects fine, since the AUC is computed
  within release over many files") and the group probe (grouped 0.805 ± 0.027 vs IID 0.928, `panel/probes/group`)
  (`definitions.md`, SPLIT-27).
- `FOLLOW_UP_END` comment: Table 3 is an inclusion criterion, not a follow-up date; name commons-math (last fix
  2015-11-27), mahout (2016-05-01) and commons-beanutils (2014-01-03) and the releases past it: commons-math-3.6
  (914 rows, 0 defective, training only), mahout-0.11.0 and 0.12.0 (4 and 1 defective of 829 and 810, scored),
  commons-beanutils-1.9.0 (1 of 104, scored) (`da_scripts/releases.csv`; LEAK-24). No row change: the last fix reads
  the label (LEAK-25).
- Notes (CLEAN-10): `CHANGE_TYPE_*` is 0 on every row of `tika` and `parquet-mr` (set missing: −0.0005 ± 0.0021);
  55 of 329 scored release tests hold 1-2 defective files (per-release SD 0.122 vs 0.067-0.085 with 5 or more).
- `project` is not an input (`non_feature_columns`, `n_features` 3,231): drop it from `_feature_types` so the README
  no longer lists it as a categorical feature.
- Metric reason (whatever issue 8 decides): the source scores by the lower and upper bounds of a cost ratio with
  effort in logical lines (Sec. 5.2, eq. 3; it chose the cost model instead of recall, precision, F-measure and MCC);
  recall and precision are only in the replication package; F1 is not reported (claim auditor, item 4).

Text fixes (stale, no decision): "50 Apache Commons releases", not 47 (50 + 8 + 5 = 63); duplicates "3,081 rows share
all features with another row (3,072 counting the label)"; 440 + 38 constant columns; median label delay 232 days
where it says 234 (claim auditor); the size note's tuned figures (0.827 vs 0.824 on 9 splits of 12-01) gain the
30-split figure 0.8354 vs 0.8335 (+0.0019 ± 0.0023, 16 of 30); the duplicates note says why the copies are kept
unlike jm1's drop (grouped split keeps them on one side; precedent checker).

**Issues for the curator, ranked**

**8. Score within each release by ROC AUC, or by an effort-aware Popt? (validity; decision 4 weakened)**

- **Problem:** ROC AUC within release leaves out review effort, which the source puts at the centre (cost with logical
  lines as effort, Sec. 5.2). Under it the size rule ranks first among untuned models and ties the best tuned model;
  under Popt with LOC as effort the order flips.
- **Effect:** the benchmark rewards "read the biggest files first", which the source's cost model and a QA lead count
  as no saving (size-first Popt 0.513 vs random 0.484).
- **Numbers:**

  | | Recorded (12-03/12-04) | Second round |
  |---|---|---|
  | size − untuned LightGBM, ROC AUC within release | +0.023 (LGBM ahead 2 of 30) | +0.023 ± 0.003 (3 of 30), devil's advocate |
  | tuned LightGBM − size, ROC AUC | +0.003 ± 0.002 (7 of 9, 12-01) | +0.0019 ± 0.0023, t 0.86, 16 of 30 (task gamer's files, this report) |
  | untuned LightGBM − size, Popt within release | not measured | +0.053 ± 0.005, 29 of 30 (devil's advocate) |
  | smallest-file-first, Popt | not measured | 0.495 vs random 0.514 (domain practitioner, 9 splits): no one-column rule wins under Popt |
  | LightGBM − random, Popt | not measured | +0.082 ± 0.013, 26 of 30; t ≈ 6 |

- **Best evidence, advocate (A/C):** ROC AUC within release still separates tuning (+0.019, 28 of 30); Popt is not in
  the paper and needs new library code; resolution against random is modest (t ≈ 6). In rebuttal the advocate
  conceded the measure and called B "the rules' reading", with C as fallback.
- **Best evidence, critic (B):** MET-5 makes the source's cost model with LOC effort its deliberate metric; its cost
  ratio is a range, so MET-7 asks for a threshold-free score; Popt keeps the effort unit and is threshold-free, the
  closer MET-11 stand-in. The key pair is resolved under Popt (t 10.7) and not under ROC AUC (t 0.86 tuned vs size).
- **Rules:** MET-1 (Must) and MET-5/MET-7 (Should) point to B; MET-10 counts a new kind of score for an option and the
  work of adding it against none; MET-13 (Must) sets the cost of B (reference implementation, tests, edge cases).
  The rules lean to B; choosing the Popt variant and accepting the modest resolution against random is the curator's.
- **Reflection:** evidence missing (the effort-aware option was named in round 1 and never measured) and the source
  misread ("ranks by no single metric").
- **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | A | Mean ROC AUC within release, reason reworded (implemented) | no new code; familiar | best model ties the size rule (t 0.86); effort ignored |
  | B | Mean Popt within release, `SM_file_lloc` as effort scoring column (also a feature), source's LOC cost bounds named as original (stand-in) | the source's criterion, threshold-free; model vs size resolved (t 10.7); no one-column rule wins | new library metric with tests (MET-13); vs random t ≈ 6 |
  | C | ROC AUC declared, Popt reported, note that size ties the best model | no new metric in the ranking | ranking still the size-rewarding one |

- **Recommendation:** B. Sub-choice with B: the source's release filter (≥100 files, ≥5 defective) on scoring only
  (tightens the Popt contrast, SE 0.0049 → 0.0036, +0.066, 30 of 30); recommend it with B, not with A.
- **Notes for the AI (B):** add `mean_group_popt` (normalised against the optimal and worst orderings, ties by the mean
  over orderings, one-class releases left out) to the metric library with tests and a 1M-row timing; add the
  `SM_file_lloc` scoring column (role effort); rewrite the metric reason; re-run `dataset check` and the task probe.

**9. Rewrite the protocol line with the future-twin channel and its size? (leak note; decision 2's figure falls)**

- **Problem:** the protocol line says the next-release link "gains nothing (-0.008 ± 0.004)". Each fold leaves the
  held-out projects' other releases on neither side, but they sit in `data.parquet` (12,194-53,076 rows per split,
  29% of the frame); linking a test row to its file's later release there gains +0.018.
- **Effect:** a method that breaks the protocol gains about as much as tuning; the harness never hands those rows to a
  method, so the scored task is unchanged. Known channel (LEAK-9, the definition's protocol line), measured size
  differs: a curator item.
- **Numbers:**

  | | Recorded (12-03) | Second round |
  |---|---|---|
  | link inside the test side | −0.008 ± 0.004 (2 of 9) | not re-run (no test row has its next release in the test side; split auditor) |
  | future twin over the whole frame | not measured | +0.0181 ± 0.0025, t 7.4, 28 of 30 (task gamer, `twins.py`) |
  | past twin (control) | — | −0.000 |

  The `later-rows` probe skipped this dataset (not a temporal split), so only the gamer's run measures it.
- **Best evidence, advocate:** LEAK-9 (amended 11-29) covers every row outside a fold and places the remedy in a
  protocol line; the same curator kept a line alone on larger gains (spanish_motor_insurance +0.12,
  loan_default_imperial_college 0.20 → 0.63); scoring only the latest release tests the same 38 releases in every
  repeat instead of 222.
- **Best evidence, critic:** the stated size is refuted by a 4-SD gain; LEAK-9 requires the note to say where a later
  row carries the label. Withdrew "latest release only" as a recommendation.
- **Ruling on the dispute:** "latest release only" goes in the table as a row with its measured cost, not
  recommended: the options table shows the curator what the stronger fix costs; LEAK-9 (Should) and two same-curator
  precedents favour the line, and nothing sets this case apart from them.
- **Reflection:** evidence missing: the 12-03 test searched links inside the test side only; LEAK-9's 11-29 amendment
  (rows outside a fold) was already in force.
- **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | A | Protocol line as written (implemented) | none | states a gain that does not hold |
  | B | Rewrite the line: other releases of the held-out projects sit in the frame on neither side; linking to the file's later release gains +0.018 (28 of 30); inside the test side −0.008 | LEAK-9's remedy; precedents; no data change | the benchmark must catch a method that reads sat-out rows |
  | C | Score only each held-out project's latest release | no later release exists anywhere | 38 releases tested in every repeat (vs 222); scored releases cluster at project ends; repeats vary only the project draw |

- **Recommendation:** B.

**10. Keep 10 repeats as an exception, or take SPLIT-33's 20 as on huesken? (consistency; decision 7)**

- **Problem:** the reason "more repeats only draw other releases" is inexact (each repeat also redraws the project
  folds), the rest rests on the frame's cost, which SPLIT-33 sets aside ("at any size of the frame"), and
  huesken_sirna_efficacy (same structure, 11-23) took 20 "to follow the rule"; issue 7 did not show it.
- **Numbers:** untuned LightGBM − size t = 7.5 (ROC AUC), 10.7 (Popt) at 30 splits (devil's advocate); 30 splits
  cannot resolve tuned vs size under ROC AUC (SE 0.0023) and 60 would not either (about 0.0016); 60 splits test 270
  releases (3.5% of rows never) vs 222 (22.6%).
- **Both sides:** A with the reason corrected and a SPLIT-33 Cases row (kind `exception`) naming the fact set apart
  (112,388 × 3,231 frame, ranking stable for gaps > 0.018); B if consistency with huesken weighs more.
- **Options:** A 10 repeats, exception (implemented), reason corrected + Cases row; B 20 repeats (60 splits).
- **Recommendation:** A. Reflection: a weighing; the reason misstated the protocol and the precedent was not shown.

**Agreed facts**

- Every test side holds exactly one release per held-out project; 0 rows of a held-out project in training (split
  auditor).
- Left cut totals: 63 releases, 6,493 rows, 29 defective; 8 in / 9 out vs the first-fix marker (claim auditor).
- `project` is excluded by `non_feature_columns`; adding it by hand gives +0.0001 ± 0.0051 (split auditor).
- Size alone 0.834 ROC AUC within release; untuned LightGBM 0.811-0.817; tuned 0.8354 (task gamer).
- Fixes before the release: 0 of 4,045 positives; no release dropped for having no fix (devil's advocate).

**Consistency with precedent**

- Metric grouping: consistent with protein_model_quality_rf_pcp, huesken_sirna_efficacy, wadden_sea (MET-18);
  jm1/defect_data ship pooled `roc_auc` without a release column, the fact that sets them apart. An effort-aware
  metric would be the collection's first; MET-10 counts that for it.
- Protocol line: consistent with spanish_motor_insurance and loan_default_imperial_college (line only); the split
  change is set apart by the source's own design (Sec. 5.9).
- Warning acceptance: consistent with 12 definitions incl. gusto_i_mi_mortality (same curator).
- Repeats: departs from huesken and sat11 (20); issue 10.
- Duplicates with both labels: kept here, dropped on jm1 (LEAK-20's case); set apart by the grouped split; a note.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Baseline numbers on the 30 shipped splits (all later sections use them)**

| Ranker | Mean ROC AUC within release | Mean Popt within release (LOC as effort) |
|---|---|---|
| file size (`SM_file_lloc`), largest first | 0.834 | 0.513 |
| LightGBM, `project` as shipped (categorical) | 0.817 | 0.571 |
| LightGBM without `project` | 0.811 | 0.566 |
| LightGBM probability / LOC (density) | 0.643 | 0.586 |
| random | 0.485 | 0.484 |

| Paired difference (30 splits) | ROC AUC | Popt |
|---|---|---|
| LightGBM − size | −0.023 ± 0.003 (3 of 30 ahead) | **+0.053 ± 0.005 (29 of 30)** |
| density − size | −0.191 ± 0.008 (0 of 30) | +0.073 ± 0.010 (28 of 30) |
| LightGBM − random | +0.326 ± 0.009 | +0.082 ± 0.013 (26 of 30) |
| size − random | +0.349 ± 0.010 | +0.029 ± 0.012 (22 of 30) |

Recorded: size 0.833 ± 0.005 vs LightGBM 0.810 ± 0.005, ahead on 2 of 30. Reproduced (3 of 30 here).

**Part 1: overlooked problems (confirmed), most fundamental first**

**1. The declared metric rewards the ranking the source's own criterion calls worthless (validity, MET-1/MET-5)**

- Decisive fact: under the source's effort criterion (QA cost in logical lines, Sec. 5.2: the authors "decided to
  directly evaluate costs" and "use the size in logical lines of code as proxy for the effort") the order of the two
  leading rankers flips: LightGBM beats size by +0.053 ± 0.005 Popt (29 of 30), while ROC AUC puts size ahead by
  0.023 (27 of 30). Size-first sits near random in Popt (0.513 vs 0.484).
- So the declared score ranks "read the biggest files first" best, which the source's cost model, and a QA lead,
  count as no saving. The domain practitioner found this on 9 splits; it holds on all 30, and it is sharper on the
  source's release filter (≥100 files, ≥5 defective: +0.066 ± 0.004, 30 of 30).
- Why missed: the round-1 domain practitioner named an effort-aware score; the issue 4 table listed only pooled vs
  within-release ROC AUC, and nobody measured the effort-aware option. The metric reason reads the source as "ranks by
  no single metric", but the source's cost bounds are one deliberate, effort-aware choice; only its threshold is open
  (the cost ratio C is a range). Reflection: a question nobody tested; the source's criterion misread as "no metric".
- Options: A keep mean within-release ROC AUC (the benchmark then rewards size ranking); **B mean within-release Popt**,
  `SM_file_lloc` also a scoring column (effort), pooled ROC AUC and the source's cost bounds named as originals, a new
  library metric; C declare ROC AUC and report Popt beside it (no effect on ranking). Pro of B: the source's effort
  model, threshold-free, separates models well (t ≈ 11). Con: new metric code; resolution against random is modest
  (t ≈ 6). Recommendation: B (this is decision 4 on trial, below).

**2. Follow-up per project is assumed from Table 3, which is an inclusion criterion (LEAK-24, low effect)**

- Table 3 lists "Activity since 2018-01-01: Project is still active in both Jira and Git" as a criterion for choosing
  projects, not a collection or follow-up date. `FOLLOW_UP_END` reads it as "every project's data runs to here".
- Per project the latest validated fix in the kit (column names of all 398 CSVs) ends early for some: commons-math
  2015-11-27 (14 fixes in 2014, 7 in 2015, 0 after), mahout 2016-05-01 (1 in 2016), commons-beanutils 2014-01-03.
  Kept releases whose year runs past that: commons-math-3.6 (2016-01, 914 rows, 0 defective against 6-35 in every
  earlier release), mahout-0.11/0.12 (4 and 1 defective of ~820), beanutils-1.9.0.
- Not settled: these can be real quiet years (commons-math moved to `math4` packages in 2016, so later fixes may not
  match 3.x paths; mahout moved to Scala). The last fix reads the label, so it cannot be the cut (LEAK-25 amendment).
- Effect: about 2,500 rows (2%); zero-positive releases are never scored, so the effect is on training only.
- Options: A keep, and correct the comment (Table 3 is an inclusion rule; name the projects whose recorded fixes stop
  early); B drop the releases after a label-free per-project end (for example the project's last kit release), which
  needs a check. Recommendation: A. Reflection: evidence misread (the table quoted for what it does not say).

**3. `project` is a feature, never seen at test, and it moves the score (quality)**

- With `project` as the shipped categorical, LightGBM scores +0.0065 ± 0.0026 ROC AUC (22 of 30) above the same model
  without it. Every test project is unseen, so the gain cannot be about the project: it comes from how the learner
  routes an unseen category (always the "other" branch), an encoder artefact that differs between libraries.
- Options: A keep (as shipped); B drop `project` from the features (it stays the split's group). Recommendation: B; a
  column that only adds library-dependent noise has no use under `UnseenGroup`. Reflection: a question nobody asked
  (the domain practitioner raised it this round; untested until now).

**4. Small releases make the per-release score noisy (quality; the source's filter not applied)**

- 55 of 329 scored release tests hold 1-2 defective files; their ROC AUC has SD 0.122 (0.067-0.085 for releases with
  5 or more). With the source's filter (≥100 files, ≥5 defective) applied to scoring only, the Popt contrast tightens
  (SE 0.0049 → 0.0036) and the ROC AUC contrast is unchanged (−0.019 ± 0.003).
- Options: A keep all releases ("a small release is still a decision"); B score only releases meeting the source's
  filter (rows stay in training). Recommendation: A unless the metric becomes Popt, where B is the source's own
  design. A note on the noise is enough under A.

**Weighed and found without effect**

- `CHANGE_TYPE_*` zeros for tika and parquet-mr (column auditor): setting them missing changes nothing overall (−0.0005
  ± 0.0021, 16 of 30) and lowers tika/parquet-mr releases (0.756 vs 0.776, 20 release tests). Recommend a note only.
- Training on other projects' later releases (55% of training rows come after the test release; SPLIT-10 "train as
  deployed"): on 9 splits, training only on rows whose label year closed by the test year scores 0.784, a random
  draw of the same size 0.776, the full side 0.796. The full side gains from size, not from later eras. Sound.

**Looked at and found sound**

- Fix before the release: 0 of 4,045 positives (fixes 0-364 days after the release, median 117). Sound.
- Issue types: all 12,058 linked fixes in `_bug_fixes.json` have type `bug`. Improvements and other types are not
  counted. Sound.
- Missing rows (blind reviewer's point 1): 154,271 − 112,388 = 41,883 = 35,390 (56 releases whose year closes after
  2018-01-01, cut on the release date) + 6,493 (63 releases before the project's first release with any linked issue
  of any type, a label-free marker). No release is dropped for having no bug fix: 25 releases with 0 defective files
  (3,439 rows) stay. No selection on the outcome. Documented in the curation comments' cohort bullet and in the
  README's "Our changes".
- Label documentation (blind reviewer's point 2): the README ("Predicted", "Our changes"), `task_summary.changes`,
  `fit_reason` and the target bullet state the one-year window, the per-file fix date and the departure from the
  source's "any later fix". The gap is only in the clean room's `task.md`, not in the definition.
- Blind reviewer's headroom figure (log LOC 0.767 vs LightGBM 0.791 pooled, its own GroupKFold): consistent with the
  recorded pooled numbers. "No release id": `release` ships as the scoring column. Within-project copies: already in
  the notes.
- `REFACTOR_*` inflation and the 213 negative `MOSER_weighted_age` (column auditor): as published, small (0.19% of
  rows). A note each; not tested further.
- Leading zero-defect releases after cut C: 18 releases (1,761 rows) at project starts, never scored; training only.

**Part 2: decisions on trial**

| # | Decision (who, when) | Case against | Test | Recorded | Mine | Verdict |
|---|---|---|---|---|---|---|
| 4 | Mean ROC AUC within release (Andrej, 12-03) | the source's criterion is effort-aware; ROC AUC rewards size | Popt on 30 splits | size 0.833 vs LGBM 0.810 ROC AUC | Popt: LGBM 0.566 vs size 0.513, +0.053 ± 0.005 (29/30) | **weakened** |
| 2 | Protocol line, with D closing the link (Andrej, 12-03) | the link may survive D | recorded link rerun; not re-run | −0.008 ± 0.004 | not re-run; no channel found (no test row has its next release in the test side) | stands |
| 6 | One release per held-out project, D (Andrej, 12-03) | known-project use case (C); training on later eras | train as deployed vs same-size random, 9 splits | link +0.019 → −0.008 | deployed 0.784, same-size 0.776, full 0.796: no era gain | stands |
| 7 | 10 repeats, not 20 (Andrej, 12-04) | SPLIT-33 Should; huesken took 20 (11-23); "only redraw releases" inexact (each repeat redraws the project folds) | paired SE at 30 splits | SE 0.005 | LGBM − size t = 7.5 (ROC AUC), 10.7 (Popt) at 30 | **weakened** (consistency, not resolution) |
| 5 | Warnings left unaccepted (Andrej, 12-03, ok) | judged fine but left open; 12 definitions accept it (gusto by the same curator) | precedent | group probe 0.790 | as recorded | **weakened** (bookkeeping) |
| 1 | Left cut on the first linked issue, C (Andrej, 12-02) | still keeps 18 leading all-`No` releases | leading-zero count | 8 releases kept, 744 rows all `No` | 18 releases, 1,761 rows, never scored | stands |
| 3 | `ISSUE_*` dropped (Andrej, 12-03) | gain at noise | — | +0.0016 | — (LEAK-10 Must holds) | stands |
| — | One-year label window | the source's label; 2-year window | — | 55% of fixes within 1y | — | stands (LEAK-24) |
| — | Right cut `FOLLOW_UP_END` 2018-01-01 | Table 3 is not a follow-up date | last fix per project | "every project active after" | commons-math ends 2015-11, mahout 2016-05 | **weakened** (problem 2) |
| — | `project` as a feature | unseen at test | with vs without | — | +0.0065 ± 0.0026 (22/30) from an unseen category | **weakened** (problem 3) |
| — | Paper filter not applied | per-release noise | filter on scoring | — | Popt SE 0.0049 → 0.0036; ROC AUC unchanged | stands under ROC AUC |
| — | Duplicates kept, 26 with both labels | jm1 dropped them (LEAK-20) | — | — | grouped split keeps copies on one side | stands, reword the note |
| — | `CHANGE_TYPE_*` kept as zeros | proxy-missing for 2 projects | NaN variant | — | −0.0005 ± 0.0021 | stands (note) |

**Decision 4, weakened: the metric**

- Case: MET-1 scores the decision at the actor's unit. The within-release grouping is right (MET-18), but ROC AUC
  leaves out the effort the source puts at the centre (MET-5: the cost evaluation is one deliberate choice; MET-7
  leaves only the threshold open, so the threshold-free Popt is the stand-in).
- Evidence: table above; the order of size and LightGBM flips between the two scores, both at t > 7.
- Options: A ROC AUC within release (as decided): familiar, no new code; rewards size, which the source counts as no
  saving. B Popt within release, LOC as the effort scoring column: the source's criterion; new metric code with tests.
  C ROC AUC declared, Popt reported: no new code; the ranking stays the size-rewarding one.
- Recommendation: B. Reflection: evidence missing (the option was named in round 1 and never measured) and the
  source's metric misread as "none".

**Decision 7, weakened: 10 repeats**

- 30 splits resolve the decisive pair (t = 7.5 ROC AUC, 10.7 Popt), so resolution is not the problem. The problem is
  consistency: the same curator took 20 on huesken_sirna_efficacy (same structure) "to follow the rule", and the
  stated reason "more repeats only draw other releases" is inexact (each repeat also redraws the project folds).
- Options: A 10 as an exception (as decided), with the reason corrected and a Cases row under SPLIT-33; B 20 as the
  rule gives. Recommendation: A with the corrected reason (cost of a 112,388 × 3,231 frame, measured ranking
  stability), or B if consistency with huesken weighs more. Reflection: a weighing call; the reason misstated the
  protocol.

**Decision 5, weakened: warnings**

- The curator's 12-03 note is an acceptance reason ("few groups fine, AUC within release"), yet the warning stays
  open. Recommend accepting `groups_test_groups_few` with that reason and the group probe (0.790 grouped). Reflection:
  `ok` read as "as implemented", correctly, but the implemented state contradicts the note.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Main session's fact, which I rely on: each shipped split tests exactly one release per held-out project, and no
test project trains (also split auditor: "exactly 1 in all 30", "0" other releases in training). The held-out
projects' other releases are on neither side, but their rows are in `data.parquet`.

**Opening brief: ship as defined, with text fixes and one bookkeeping acceptance**

**1. The split (decision 6) and the protocol line (decision 2) stand. The task gamer's future twin is a protocol breach the line already forbids; only one sentence of the note is wrong**

- Claim: the split closes the next-release channel inside every fold; the twin the gamer found reads rows that sit
  the fold out, which the protocol forbids. The fix is a corrected sentence, not a new split.
- Evidence:
  - Split auditor: 0 project overlaps, 1 release per held-out project in all 30 test sides, 0 rows
    of held-out projects in training. Claim auditor: max 1 release per project per test fold. So no test row has a
    later release of its file on either side of the fold.
  - The gamer's twin (+0.018, 28 of 30; past twin -0.000) therefore matches rows outside both sides. The gamer's
    premise, "the test set holds every release of a held-out project", is wrong for the shipped splits.
  - The definition's line: "a method predicts each row from the training rows and that row's own features ...
    a method that does it is called out and not benchmarked". LEAK-9 as amended 2026-11-29: "The protocol covers
    every row outside a fold, not only the other test rows ... reads only the fold's train side and each test
    row's own features". The twin's construction is exactly the step this forbids.
- Concession: the note's "the link gains nothing (-0.008 ± 0.004)" held only for links inside the test side. With
  the sit-out rows in the frame the same channel gains +0.018 (gamer, 30 splits). The note must say so, since
  LEAK-9 requires "a definition where a later row carries the label says so in its notes".
- Mildest remedy: rewrite that sentence: the split keeps every later release of a test file off both sides; the
  frame still holds them, and reading them (the gamer's future twin, +0.018 mean ROC AUC within release, 28 of 30
  splits, no gain from the past twin) breaks the protocol.
- Rule: LEAK-9 (Should): an evaluation-level leak is fixed "by a protocol line the benchmark checks, not in the
  data"; the 2026-11-30 sweep row: "no change to the splits or the frame". The split itself follows the source's
  design (Sec. 5.9) under the source-task-first rule and SPLIT-36's `L-PLACE.groups` (precedent checker:
  consistent).
- Why it outranks the gamer's fix ("score only each project's latest release"): that leaves 38 testable releases
  out of 222 now tested, so every repeat would only redraw the project folds over the same 38 releases. It buys
  nothing the protocol line does not already give, and LEAK-9 places the remedy in the protocol, not the data.
  Training on other projects' later eras gains nothing either (split auditor: deployed vs size-matched +0.008 ±
  0.007; devil's advocate: 0.784 vs 0.776). So SPLIT-10 asks for no gap here.

**2. Decision 4's grouping (within release) stands; the measure (ROC AUC vs an effort-aware Popt) is a fair weighing, and ROC AUC does not crown file size**

- Claim: MET-18's two conditions hold. The source scores each test release on its own, and the precedents agree
  (precedent checker: protein_model_quality, huesken, wadden_sea). The critique concerns the measure inside the
  release, not the grouping.
- Evidence against "ROC AUC rewards size over models": that result uses untuned LightGBM (200 trees). Regularised,
  the model beats size under the declared metric: task gamer 0.8354 vs `size_only` 0.8335; `tuned` - `base`
  +0.019, 28 of 30. The 12-01 tuned run gave 0.827 vs 0.824 (7 of 9). So ROC AUC within release separates
  modelling effort (28 of 30). It is not a metric where a one-column rule is unbeatable.
- Against Popt as the source's metric: the source's criterion is the lower and upper bound of a cost ratio (Sec.
  5.2, 5.9; claim auditor). That criterion needs hard predictions and leaves the ratio open (a range). MET-7: "a
  source that gives a range of costs ... is scored by a threshold-free metric". Popt is not in the paper. It would
  be a MET-11 stand-in of our own choosing, and MET-13 would require new library code. Its resolution against random
  is modest (devil's advocate: t ≈ 6; domain practitioner: +0.036, SD 0.05 on 9 splits).
- Concession: the metric reason misreads the source. "Ranks by no single metric ... recall, precision, F1" is
  wrong: the paper chose the cost model and puts recall and precision only in the kit (claim auditor, item 4).
  Reword. The effort-aware option was named in round 1 and never measured. It is now measured (Popt flips the size
  vs LightGBM order, +0.053 ± 0.005, 29 of 30), so a second curator could weigh it differently. That is a reopen,
  not a fall.
- Rule: MET-18 (Should), MET-7 (Should), MET-11/MET-13 (Must) for any switch. Recommendation: keep
  `mean_group_roc_auc` with the reason reworded. Offer Popt within release as the curator's option, with the cost
  of the new metric stated.

**3. Decision 1 (left cut on the first linked issue, C) stands: the marker is label-free, and the `ISSUE_*` drop does not undo it**

- Evidence: `recorded_from` tests `issues.gt(0).any(axis=1)`, whether any linked issue of any priority or type exists
  in the six months. A retyping after the release, the reason the counts were dropped (LEAK-10), moves an issue
  between `ISSUE_<priority>_<type>` columns but not out of the sum. So the existence of a link is unaffected. Claim
  auditor: totals exact (63 releases, 6,493 rows, 29 defective; 8 in / 9 out). Devil's advocate: stands. The 18
  leading all-`No` releases (1,761 rows) are never scored and are used for training only.
- Rule: LEAK-25 (amended 10-21: a label-free marker may cut). Precedents: caracas_cervical_cancer,
  account_debt_south_africa (precedent checker: consistent). Text fix only: "50 Apache Commons releases", not 47.

**4. Decision 3 (`ISSUE_*` dropped) stands on a Must**

- Evidence: Jira's priority and type are read at the 2018-19 collection with no history (column auditor:
  `_add_linked_issues` reads them as held at collection). The drop costs 0.0016 ROC AUC. Domain practitioner: "I
  would never see Jira's re-typed priorities from years later."
- Rule: LEAK-10 (Must) needs no measured gain. Precedent: distribution_transformers_at_cauca_department (drop). It
  is set apart from tunisian_fraud by a named mechanism (precedent checker).

**5. Decision 7 (10 repeats) holds as a stated exception; the inexact reason and the missing Cases row are the fix, not 20 repeats**

- Evidence: at 30 splits the decisive pair is resolved: LightGBM - size t = 7.5 (ROC AUC), 10.7 (Popt) (devil's
  advocate). Means are within 0.002 of 60 splits. The pair order is stable for gaps above 0.018 in 2,000 draws. The
  frame is 112,388 x 3,231 against huesken's 2,431 rows, the fact that sets it apart.
- Concession: "more repeats only draw other releases" is inexact, since each repeat also redraws the project folds
  (precedent checker, `grouped_splits`). SPLIT-33 says "at any size of the frame", so cost alone is a weak reason.
  The exception also lacks its row in SPLIT-33's Cases table.
- Mildest remedy: correct the sentence (each repeat draws a new project partition and other releases), and add the
  Cases row as kind `exception` (principles.md, "Exceptions and amendments"). Rule: SPLIT-33 (Should), and
  departing from a Should with a measured reason is allowed. This is a weighing. If the curator puts consistency
  with huesken first, option B (20 repeats) is the alternative. Nothing in the evidence makes 30 splits too noisy.

**6. Decision 5: concede the bookkeeping; accept `groups_test_groups_few` with the curator's own reason**

- Evidence: the 12-03 note is an acceptance reason ("few test projects fine, since the AUC is computed within
  release over many files"). The group probe gives 0.805 ± 0.027 grouped. Twelve definitions accept this warning,
  among them gusto_i_mi_mortality by the same curator (precedent checker).
- Remedy: move the note into `accepted_check_warnings`. It changes no data and no score. The `_gini` -1 is
  documented in the notes, and the check does not flag it.
- Rule: SPLIT-27 (Should), and the check's own advice.

**7. The devil's advocate's other overlooked problems need no task change**

- `project` as a feature: it is not one. The split auditor found `non_feature_columns` excludes the group column, so
  `n_features` is 3,231 without `project`. The devil's advocate's +0.0065 comes from feeding it in by hand, and the
  split auditor measured +0.0001 ± 0.0051 the same way. Remedy: a README wording nit only.
- `FOLLOW_UP_END` from Table 3: the devil's advocate itself recommends A (keep, and correct the comment that Table 3
  is an inclusion criterion). Zero-positive releases are never scored, and the effect is about 2% of rows,
  training only. Rule: LEAK-24, where any later cut would have to be label-free (LEAK-25).
- `CHANGE_TYPE_*` zeros for tika and parquet-mr: -0.0005 ± 0.0021 when set missing (devil's advocate). A note
  under CLEAN-10. The small-release noise is unchanged under ROC AUC (-0.019 ± 0.003 either way).
- Text-fix list from the claim auditor: 50 Commons releases, 3,081 vs 3,072 copies, 440 + 38 constant columns,
  median delay 232 days. None of these changes a decision.

Summary: decisions 1, 3 and 6 stand. Decision 2 stands, with its gain figure corrected (+0.018 outside the fold,
protocol-forbidden). Decision 4 stands on the grouping, and its measure is a fair reopen. Decision 7 stands with
the reason corrected. Decision 5 becomes an acceptance.

**Rebuttal to the critic's opening brief**

**Critic 1 (metric): I concede the measure, and dispute one claim**

- **Conceded.** The critic's chain of rules holds once the claim auditor's finding is applied:
  - The source's cost model, with logical lines as effort, is one deliberate, argued choice (Sec. 5.2: they
    "decided to directly evaluate costs"). By MET-5 that makes it the source's metric. Decision 4's premise, that the
    source "ranks by no single metric", is refuted.
  - The cost ratio is a range, so MET-7 asks for a threshold-free score. MET-11's stand-in is the closest metric
    computable on our data. An effort-aware, threshold-free score (Popt with `SM_file_lloc` as effort) is closer to
    that than plain ROC AUC.
  - So decision 4 is weakened on the measure, not only open to reweighing. The within-release grouping still stands
    (MET-18; both sides agree).
- **Disputed: "the benchmark cannot tell a model from the size rule".**
  - Under the declared metric, tuned LightGBM is +0.019 over untuned LightGBM, ahead on 28 of 30 splits (task
    gamer). So ROC AUC within release does separate methods.
  - The tie at the top, tuned 0.8354 against size alone 0.8335, is a fact about the task: size is the known
    strongest predictor (Zhou et al. 2018, ManualDown). A tie with a strong baseline is not a broken metric.
  - The real argument is the critic's first one: ROC AUC leaves out effort.
- **What the switch costs** (for the curator's option table):
  - MET-13 (Must): a new metric with a reference implementation and tests, in the same change.
  - Weak separation from random: t ≈ 6 (devil's advocate); +0.036 with a split SD of 0.05 (domain practitioner).
  - Small releases add noise under Popt. The source's scoring filter (≥100 files, ≥5 defective) would then follow
    (critic's point 6).
- **Revised position.** One issue: A as implemented (ROC AUC, with the reason reworded); B mean Popt within
  release; C ROC AUC declared and Popt reported, with a note that size alone matches the best model. B is the rules'
  reading. I no longer recommend A. My fallback is C if the curator weighs the new code higher.

**Critic 2 (protocol line): the size is agreed; I dispute offering "latest release only" as an option**

- **Agreed.** Both sides read the facts the same way:
  - The link to the left-out releases gains +0.018 (28 of 30 splits); inside the test side it gained -0.008.
  - The protocol line forbids it, and the harness never hands those rows to a method.
  - The remedy is to rewrite the protocol line with the channel and its size.
- **Disputed: that "test only each project's latest release" belongs in front of the curator.**
  - *The bar.* An issue needs a call the second curator could reasonably take otherwise. The same curator kept a
    protocol line alone on larger gains of the same channel:
    - spanish_motor_insurance: +0.12;
    - loan_default_imperial_college: 0.20 to 0.63.
    - LEAK-9's 11-30 sweep row says "no change to the splits or the frame".
    - A smaller gain (+0.018) changes no decision. It is a stale number, so it goes on the text-fix list.
  - *The cost.* The option tests the same 38 releases in every repeat, against 222 now. Repeats would then vary
    only the project draw, and the scored releases would cluster at each project's end, mostly the last years. That
    is worse for the noise SPLIT-33 guards against, and it moves the fix into the data, which LEAK-9 (Should) places
    in the protocol.
  - If the mediator lists it anyway, it belongs as a rejected row with these costs, not as a recommendation.

**Critic 3 (`FOLLOW_UP_END`): conceded in fact, no dispute on the remedy**

- mahout-0.11 and 0.12 are scored: 4 and 1 defective files of about 820 rows. They are 2 of the 222 tested
  releases.
- The remedy we both give is a text fix: Table 3 is an inclusion criterion, and the comment should name
  commons-math, mahout and commons-beanutils and the affected releases.
- A cut on the last fix would read the label (LEAK-25). No label-free end has been found, so dropping rows is not
  yet an option. The censoring cause is not settled either: the math4 package move and mahout's move to Scala could
  be real quiet years.

**Critic 4-7: agreed**

- **4 (10 repeats).** Resolution is not the issue (t = 7.5 and 10.7). Both of us give two options: correct the
  reason and add a Cases row as kind `exception`, or take 20 repeats as on huesken. I keep the first. It is a
  consistency call for the curator.
- **5.** Accept `groups_test_groups_few` with the curator's 12-03 reason and the probe numbers. It matches my
  point 6.
- **6.** A `CHANGE_TYPE_*` note; the small-release note, with the scoring filter tied to the metric choice.
- **7.** `project` is not an input, so only a README text fix. We agree.

**Net after the rebuttal**

- Decisions 1 and 3 stand. Decision 6 (the split) stands.
- Decision 2 stands, with its number corrected as a text fix.
- Decision 4 is weakened on the measure (conceded), and the grouping stands.
- Decisions 5 and 7 are bookkeeping and consistency calls.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

Position: **ship after changes.** The task is real (cross-project defect prediction, the source's own design) and no
point below is a Must that cannot be fixed. One decision is weakened on validity (the metric), one protocol line
states a size that no longer holds, one source claim is misread; the rest is bookkeeping.

**Opening brief**

**1. The declared metric ranks "read the biggest files first" best, which the source's own criterion counts as no saving (MET-1 Must, MET-5 Should, MET-7 Should; decision 4 weakened)**

- Problem: within-release ROC AUC ignores review effort. The source evaluates by cost with logical lines as effort
  (Herbold et al. 2022, Sec. 5.2, eq. 3: they "decided to directly evaluate costs" and "use the size in logical lines
  of code as proxy for the effort"). That is one deliberate, argued choice (MET-5); only its cost ratio is a range, so
  under MET-7 the faithful stand-in is a threshold-free effort-aware score, not ROC AUC.
- Evidence (devil's advocate, 30 shipped splits, `da_scripts/models.py`): ROC AUC puts file size ahead
  of LightGBM by 0.023 ± 0.003 (27 of 30); Popt reverses it, LightGBM +0.053 ± 0.005 (29 of 30); size-first sits at
  random in Popt (0.513 vs 0.484). The domain practitioner found the same on 9 splits independently:
  size 0.824 ROC AUC / 0.505 Popt, LightGBM 0.799 / 0.550. The task gamer's honest ceiling (tuned 0.835) is
  indistinguishable from size alone (0.8335) under the declared metric: the benchmark cannot tell a model from the
  size rule.
- Effect: the benchmark rewards the ranking a QA lead would never use (MET-1: score the decision as a practitioner
  would choose the model).
- Why missed: the effort-aware option was named in round 1 and never measured; issue 4 compared only pooled vs
  within-release ROC AUC, and the metric reason reads the source as "ranks by no single metric".
- Remedy: mean within-release Popt, `release` the group, `SM_file_lloc` as an effort scoring column (also a feature),
  the source's LOC cost bounds named as the original (MET-11 `stand-in`), the metric shipped with its reference
  implementation (MET-13 Must). If the curator weighs the new code too high: ROC AUC declared with Popt reported, and a
  note that size alone matches the best model under the declared score.

**2. The protocol line against the next-release link states a size that no longer holds: the link gains +0.018, not -0.008 (LEAK-9 Should; decision 2 weakened)**

- Fact checked on the kit: every shipped test side holds exactly one release per held-out project (`splits.parquet`
  x `scoring.parquet`: 9-16 releases per test side, one per project). The held-out projects' other releases sit the
  fold out, but they are in `data.parquet` ("holds every row", `task.md`): per split 12,194-53,076 rows (mean 32,392,
  29% of the frame) are on neither side.
- The task gamer's "future twin" (nearest row by static profile with a larger `MOSER_age`, searched over all of
  `data.parquet`, `twins.py`) reaches exactly those rows: 85% of matches in the same project, 50% exact static copies.
  Taking the twin's history columns gains +0.018 mean-group ROC AUC over the tuned model (0.8354 → 0.8535, 28 of 30,
  noise SD 0.0043, about 4 SDs); the same construction aimed at the past twin gains -0.000. Label rate 8.6% vs 1.9%
  by whether the twin has `MOSER_bugfix` > 0. (The gamer's wording, "the test set holds every release", is wrong; the
  mechanism is the sat-out rows in the frame.)
- The definition's protocol line says "no test row has its file's next release in the test side and the link gains
  nothing (-0.008 ± 0.004)". That held for links inside the test side only. LEAK-9 (amended 11-29) is explicit that the
  protocol covers every row outside a fold, and that a definition where a later row carries the label says so in its
  notes. The protocol forbids the exploit and the benchmark harness never hands the sat-out rows to a method, so this
  is a known channel whose measured size differs, not a new leak.
- Remedy (mildest): rewrite the protocol line with the channel and its size (the held-out project's other releases
  sit in the frame on neither side; a link to the file's later release gains +0.018, 28 of 30; the link inside the
  test side gained -0.008), and record the `probe later-rows` result. Stronger option for the curator: test only each
  held-out project's latest release (no later twin exists anywhere), at the cost of 38 testable releases instead of
  222 and a training side that varies only through the project draw.

**3. `FOLLOW_UP_END` reads the source's Table 3 as a follow-up date; it is an inclusion criterion (LEAK-24 Must; low effect)**

- Table 3, "Activity since 2018-01-01: Project is still active in both Jira and Git", selects projects. The definition
  comment ("every project of the source had activity ... so its data runs at least to here") treats it as each
  project's end of follow-up.
- Evidence (devil's advocate, `da_scripts/raw_checks.py`): last validated fix in the kit ends early
  for some projects: commons-math 2015-11-27, mahout 2016-05-01, commons-beanutils 2014-01-03. Kept releases whose
  label year runs past that: commons-math-3.6 (914 rows, 0 defective vs 6-35 in each earlier release),
  mahout-0.11 / 0.12 (4 and 1 defective of about 820, scored), beanutils-1.9.0; about 2,500 rows (2%), almost all
  `No`. The cause may be real quiet years (math4 package move, mahout to Scala); it is not settled.
- Effect: possible censored `No` on about 2% of rows, two scored releases. The last fix reads the label, so it cannot
  be the cut (LEAK-25).
- Remedy: correct the comment (Table 3 is an inclusion rule; name the projects whose recorded fixes stop early and
  the releases affected). A label-free per-project end is a curator's option only if a check finds one.

**4. Ten repeats rest on an inexact reason and depart from the same curator's call on huesken (SPLIT-33 Should; decision 7 weakened on consistency, not resolution)**

- The stated reason, "more repeats only draw other releases of the same projects", is inexact: each repeat also
  redraws the project folds (split auditor: "a new draw per repeat", n_train 51,880-96,885). The other part rests on
  the frame's cost, which SPLIT-33 sets aside ("at any size of the frame"). huesken_sirna_efficacy, same structure
  (whole groups held out, mean within group), took 20 on 11-23 "to follow the rule" (precedent checker).
- Resolution is not the problem: LightGBM − size t = 7.5 (ROC AUC), 10.7 (Popt) at 30 splits.
- Remedy: either 20 repeats (60 splits, 270 releases tested, 3.5% never), or keep 10 with the reason corrected in
  `splits_comment` and both warning texts, and a Cases row under SPLIT-33 (kind `exception`) naming what sets it
  apart from huesken.

**5. `groups_test_groups_few` is judged fine in the curator's note but left unaccepted (definitions.md; decision 5 weakened, bookkeeping)**

- 9-16 projects per test fold. The 12-03 note is an acceptance reason ("few groups fine since AUC is computed within
  release"); `definitions.md` says to accept this warning with the group-probe evidence, which exists (0.790 grouped vs
  0.928 random; four learners 0.565-0.777 across projects).
- Remedy: accept it in `accepted_check_warnings` with that reason and the probe numbers, so the implemented state
  matches the decision.

**6. Two quality notes the definition should carry (CLEAN-10 Should; MET-18)**

- `CHANGE_TYPE_*` is 0 for every row of `tika` and `parquet-mr` although their files changed (column auditor): a
  proxy-missing value that differs by project, which matters under a project split. Setting it missing changes
  nothing overall (-0.0005 ± 0.0021, 16 of 30, devil's advocate), so a note, not a repair.
- 55 of 329 scored release tests hold 1-2 defective files (per-release ROC AUC SD 0.122 vs 0.067-0.085 with 5 or
  more). Under ROC AUC this adds noise only; under Popt (point 1) the source's filter (≥100 files, ≥5 defective) on
  scoring is its own design and tightens the contrast (SE 0.0049 → 0.0036). A note under ROC AUC; the filter on
  scoring if the metric changes.

**7. Dropped from the devil's case: `project` is not a model input (text fix only)**

- The devil's advocate measured +0.0065 ± 0.0026 with `project` fed as a categorical. But the group column is
  excluded by `non_feature_columns` (`n_features` 3,231; `task.md`: "The group column is not a feature"); the split
  auditor's add-it-anyway test gives +0.0001 ± 0.0051 (5 of 9). No change to the task. Only `_feature_types` lists
  `project` as categorical, so the README shows it under "categorical (2)"; a text fix.

**Text fixes (no decision)**

- Cohort bullet: "50 Apache Commons releases", not 47 (claim auditor; 50 + 8 + 5 = 63).
- Duplicates: "3,081 rows share all features with another row (3,072 counting the label)" (claim auditor).
- README / `_feature_types`: `project` is the group, never an input.

**Rebuttal (to the advocate's opening brief)**

**Advocate 1 (split and protocol line): concede, with one correction kept**

- Conceded: the remedy is the protocol line, not a new split. LEAK-9 puts an evaluation-level leak in "a protocol
  line the benchmark checks, not in the data", and the harness reads only the fold's train side and each test row's
  own features. I named "latest release only" only as a stronger option for the curator. The advocate's cost holds:
  38 testable releases instead of 222, and no benefit the protocol does not already give. I withdraw it as a
  recommendation.
- Kept: the note's figure falls, as the advocate concedes. "Gains nothing (-0.008)" becomes +0.018 (28 of 30, about
  4 noise SDs) through the sat-out rows, which are 29% of the frame per split. That is a known channel whose
  measured size differs, so it is an item for the curator. It is not "stands" with silent wording.

**Advocate 2 (metric): dispute the measure; agree it is a reopen, not a fall**

- "Tuned LightGBM beats size (0.8354 vs 0.8335)": the gap is +0.002. The gamer's paired noise floor on the same
  splits is SD 0.0043. The 12-01 tuned run gave 0.827 vs 0.824. Under the declared score the best model the panel
  produced cannot be told apart from the one-column size rule. "Separates modelling effort" holds for tuned vs
  untuned LightGBM (+0.019), not for model vs size, and model vs size is the comparison that matters to the QA lead
  (MET-1 Must).
- "Popt is not in the paper, so it would be our own stand-in (MET-11)": ROC AUC is a stand-in too, since the paper
  ranks by neither. The choice is between two stand-ins. MET-7 asks for a threshold-free metric when the cost ratio
  is a range; it does not ask us to drop the cost's unit. The source's cost counts effort in logical lines (Sec.
  5.2, eq. 3); that is not a threshold, and it is the part ROC AUC throws away. Popt is threshold-free and keeps it.
  With the source's deliberate criterion (MET-5) followed as far as MET-7 allows, Popt is the closer stand-in.
- MET-13 (new library code) is a cost of the switch, not a reason against it: the rule says how to ship a custom
  metric, not to avoid one. The modest resolution against random (t ≈ 6) is still resolved, and the decisive pair is
  t = 10.7 under Popt against 7.5 under ROC AUC (devil's advocate, 30 splits).
- Agreed: the metric reason misreads the source and must be reworded whatever is chosen. The second curator could
  weigh this either way, so it is a reopen. My recommendation stays B (Popt within release, `SM_file_lloc` as an
  effort scoring column). If ROC AUC is kept, the note should say that size alone matches the best model under the
  declared score.

**Advocate 3 (left cut) and 4 (`ISSUE_*` drop): concede**

- `recorded_from` reads whether any linked issue exists, and a retyping does not change that. I raised neither.

**Advocate 5 (10 repeats): concede the framing**

- Same remedy as my point 4: correct the sentence, add the Cases row as an `exception`, and leave 20 repeats as the
  curator's alternative if consistency with huesken weighs more.

**Advocate 6 (warning acceptance): agree**

- Same remedy as my point 5.

**Advocate 7: agree on `project`, `CHANGE_TYPE_*` and the text fixes; one fact disputed on `FOLLOW_UP_END`**

- "Zero-positive releases are never scored, ... training only" is not true of every affected release. mahout-0.11
  and 0.12 hold 4 and 1 defective files, so they are scored (devil's advocate, `da_scripts/releases.csv`). Only
  commons-math-3.6 (0 defective) is training-only. The remedy is the same (correct the comment and name the
  affected projects and releases), but the note should not say "training only".

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

The definition's claims hold almost entirely: counts, cohort, label timing, split structure, metric inputs and the baselines all reproduce. I refuted nothing that changes validity. Four small text errors (wrong sub-counts or wording) and one overstatement of the source's metrics. The implied claims (features known at the release, no copy across the split, the split is the source's design) hold.

**Refuted / imprecise (ranked)**

1. **Left-cut project breakdown is wrong (claim 12; curation_comments, Cohort bullet).** It says "63 releases ... 47 Apache Commons releases of 2001-2014, 8 of JSPWiki, 5 of Parquet"; 47+8+5 = 60, not 63. On the data it is 50 Commons + 8 JSPWiki + 5 Parquet = 63 (commons-bcel 3, -beanutils 8, -codec 3, -collections 6, -configuration 2, -dbcp 3, -digester 8, -io 2, -jcs 2, -jexl 1, -math 2, -net 5, -validator 5). Remedy: "50 Apache Commons releases". The totals (63 releases, 6,493 rows, 29 defective) hold.
2. **Duplicate count describes features + label, not features (claim 18).** "3,072 rows (2.7%) copy another row exactly (3,077 when the release year is left aside)". On the 3,231 features, 3,081 rows copy an earlier row (2.74%), or 3,086 without the year. 3,072 is the count when the label is part of the row: the 9 groups that hold both labels split in two, 3,081 − 9 = 3,072. Groups (2,227), median 19 logical lines, no group across projects, 26 rows in 9 groups with both labels: all hold. Remedy: say "3,081 rows share all features with another row (3,072 counting the label)".
3. **"478 columns constant" includes 38 `ISSUE_*` columns (claim 14).** On the kept cohort, 440 of the 4,126 non-ISSUE measures are constant, 456 are copies, and 25 of the 63 `ISSUE_*` columns vary, so 4,189 − 478 − 456 − 25 = 3,230 adds up only if the 38 constant ISSUE columns are counted under "constant". The code drops all ISSUE columns before the constant check. Remedy: "440 constant measures, 456 copies, and the 63 `ISSUE_*` counts (25 of them not constant)".
4. **The metric reason overstates what the source reports (claims 27, 32).** "The source ranks by no single metric (Sec. 5.2, 5.9: recall, precision, F1 and the lower and upper bounds of a cost ratio ... side by side)". The paper (Sec. 5.2) chooses the Herbold (2019) cost model *instead of* recall, precision and F-measure, which it calls unreliable, and sets MCC aside. Sec. 5.9 / Fig. 7 reports only the cost-ratio bounds. Recall and precision appear only "in the replication package" (Sec. 6 discussion), and F1 not at all. The screening bullet (claim 32) has it right. This does not change the declared metric (no threshold or cost is fixed, so a fallback is needed either way). Remedy: reword to "the source scores by the lower and upper bounds of the cost ratio (effort in LOC), and puts recall and precision in its replication package only".
5. **Median fix delay 234 days (claim 11): 232 on the shipped `first_bug_fix`** (the file's own earliest fix). It is a two-day difference, probably the issue-date variant. Within a year 54.6% and within two years 73.5% for 2006-2011 (claimed 55% / 74%): holds.

**Untested**

- Claims 15-16 (birth-date link 0.787 → 0.839; profile matching +0.046; link gain −0.008 ± 0.004 under the shipped split): not re-run (they need the task gamer's matcher). The structural precondition holds: every one of the 30 test folds holds at most one release per project (max = 1), and no project is on both sides (0 violations). So no test row's next release can be in the test side.
- Claims 40-42 (temporal-window table, 2,000-draw ranking stability), 41's 60-split table, 45 (2026-11-09 panel's numbers): not re-run. They concern alternatives that were not chosen.
- Claim 28 md5: not recomputed (archive not re-downloaded).

**Table**

| # | claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|---|
| 9 | 154,271 rows, 398 releases, 38 projects, 2001-07-14..2018-08-17, 4,189 numeric features, ISSUE block 63 | curation_comments | count raw parquet | holds | all exact | PROV |
| 9 | paper says 4,198 features | comments | paper | holds | Sec. 5.1 "a total of 4198 features" | PROV |
| 10 | change counts over the six months before the release; MOSER known at release | comments | mynbou source | holds | `MOSER_bugfix` = commit messages containing "fix" (`change.py` l.227), not a later-validated label, so it is not the `ISSUE_*` problem | LEAK-10 |
| 11 | median fix delay 234 d; 2006-11: 55% ≤1y, 74% ≤2y; source rate 3.5% (2017), 2.0% (2018) vs 4-9% | comments | `first_bug_fix − release_date` | holds (232 d) | 0.546 / 0.735; 0.035 / 0.020; 2003-2016: 4.1%-9.4% | LEAK-24 |
| 4,11 | 16.8% of defective rows' bugs already reported at release | task_summary, comments | `issue_created_at` < release for any in-window bug in `_bug_fixes.json` | holds | 0.168 of 4,045 | - |
| 12 | right cut 56 releases / 35,390 rows; left cut 63 / 6,493 / 29 defective | comments | recompute | holds | exact | LEAK-25 |
| 12 | left cut = 47 Commons + 8 JSPWiki + 5 Parquet | comments | by project | **refuted** | 50 + 8 + 5 = 63 | - |
| 12 | marker vs first-linked-fix: 8 in (744 rows, 0 def), 9 out (1,422 rows, 29 def) | comments | recompute with min fix date per project | holds | exact | LEAK-25 |
| 3,12 | 112,388 rows, 279 releases, 38 projects, 2002-10-04..2016-12-31, 3.6% (4,045), 0% 2002-03, 2.3-5.3% from 2005 | task_summary, comments | `_clean` | holds | 2005 3.5%, 2014 2.3%, 2009 5.3% | - |
| 13 | date windows 2014/15/16: 19%/8%/22% of test positives with same file + bug in training | comments | proxy: same project+path+first fix date among earlier positive rows | holds (approx.) | 16.4% / 7.3% / 18.9% (the proxy misses renames, so it reads lower) | SPLIT-9 |
| 14 | 478 constant, 456 copies, 25 ISSUE dropped, 3,230 + year remain | comments | `colcount.py` | **imprecise** | 440 constant measures + 38 constant ISSUE; 456 copies; 3,230 left; 3,231 features | CLEAN-5 |
| 18 | 3,072 dup rows (3,077 w/o year), 2,227 groups, median 19 lloc, none across projects, 26 rows / 9 groups both labels | comments | `duplicated` on features | **imprecise** | 3,081 / 3,086 on features (3,072 = with label); the rest exact; 0 groups across projects | LEAK-18/20 |
| 37,43 | 74.4% of shipped rows have the same path in the next kept release; most files recur | record, review | path match | holds | 73.9%; 90.4% of rows' paths appear in ≥2 kept releases | SPLIT-34 |
| 6,22 | grouped on project; each fold tests 1 release per held-out project; 10 repeats / 30 splits | dataset.py | `_make_splits` | holds | 10 x 3; 0 project overlaps; max 1 release per project per test fold | SPLIT-29 |
| 23,25 | 222 of 279 releases tested; 57 never (22.6% rows), all in projects with >10 releases | splits_comment, warnings | count | holds | 222 / 57 / 0.226 / True | SPLIT-33 |
| check | test folds hold 9-16 groups | check.txt | count | holds | 9-16 projects; 6-16 releases with both classes per fold | - |
| 27 | releases with one class left out of the metric | metric | count | holds, undisclosed size | 51 of 380 tested release-instances (13.4%) hold one class and drop out; min positives per test fold 63 | MET-2 |
| 27 | `release` scoring column, never a feature | metric | feature list | holds | 3,231 features = 3,230 measures + `release_year` | MET-2 |
| 19 | size alone within release 0.833 ± 0.005, pooled 0.804 | comments | `SM_file_lloc` on 30 splits | holds | 0.8335 ± 0.0047; pooled 0.8043 ± 0.0084 | - |
| 19,27 | untuned LightGBM 0.810 ± 0.005 within, 0.790 pooled, ahead of size on 2 of 30 | comments, metric | LGBM 200 trees, 30 splits | holds | 0.809 ± 0.005 / 0.790 ± 0.008; ahead on 3 of 30 (seed) | - |
| 27 | release defect rate scores 0.726 pooled (60 splits) | metric | own-release rate as score, 30 splits | holds | 0.722 ± 0.009 | MET-18 |
| - | (implied) `release_year` is harmless | known | LGBM without year | holds | within 0.811 vs 0.809, pooled 0.790 vs 0.790: no gain from the year | USE-6 |
| 27,32 | source metrics "recall, precision, F1 and cost bounds side by side" | metric reason | paper Sec. 5.2, 5.9, 6 | **overstated** | cost bounds only; recall/precision in the kit only; F1 not used | MET-1 |
| 22,30 | source trains on other projects, tests one release, 203 releases after ≥100 files / ≥5 defective | splits_comment, screening | paper Sec. 5.9 | holds | quoted verbatim, "This leaves us with 203 releases" | SPLIT-36 |
| 12 | every project active after 2018-01-01 (Table 3) | comments | paper Table 3 | holds | "Activity since 2018-01-01: Project is still active in both Jira and Git" | LEAK-24 |
| 11 | source label: all inducing changes before release, a fix after it | comments | paper Sec. 4.1 | holds | "at least one bug fixing commit took place after the release" | - |
| 17 | `_gini` in [-2, 0], -1 on 9.9% of `SM_method_numpar_gini` | comments | - | untested here | (probe of 12-01 reported 9.9%) | - |
| 15,16 | link gains (0.046; −0.008 ± 0.004) | comments | - | untested | precondition (≤1 release per project per test fold) holds | LEAK-9 |

**Side note (not a claim)**

The source's model (Camargo Cruz and Ochimizu) shifts each feature by the test release's median, so it reads the test release's own feature distribution (transductive). Under our protocol a method predicts each row from training rows and its own features, which excludes it. The record does not mention this. It does not change the task, but a "source-model" baseline would have to be adapted.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict**

No leak found: every feature family is computed at the release commit or on the commit path walked backwards from it
for six months (`Volg._change_paths`, break at release - 6 months; D'Ambros snapshots on that same path). Two cleaning
problems in the process families, one of them a proxy-missing value that differs by project, which matters in a
cross-project split. One small impossible-value case.

**Files**

Zenodo lists: README, LICENSE, LICENSE.txt, Replication-Notebook.ipynb/.html, release-level-data.tar.gz,
DO_NOT_USE_release-level-data.tar.gz, collection-tools.tar.gz, sampled_commits_without_validation.xlsx. The ones not
read hold no rows or features of this task (code, a notebook copy, a sample of commits for the validation study, the
6M-SZZ labels the authors ask not to reuse). The per-release `.json` holds the un-aggregated per-class values behind
the CSV's aggregates (checked on commons-validator-1.4.0), so nothing is left out. No finding.

**Column table (by family)**

| family (n) | meaning (kit code / paper Sec. 5.1) | known at the release? | dtype and cleaning | verdict |
|---|---|---|---|---|
| `SM_file_*` (5), `SM_package_*` (48) | OpenStaticAnalyzer metrics of the file and its package at the release commit (LOC, LLOC, McCC...) | yes | numeric, no negatives | fine |
| `SM_{class,method,interface,enum,annotation}_*` aggregates (780/416/617/621/282) | per-class/method static metrics aggregated per file by 13 statistics (`mynbou/aggregation.py`) | yes | numeric; negatives only in `_gini` ([-2,0], documented anomaly) and the maintainability indices `SM_method_mi*`/`misei*` (down to -100.8; MI is negative by definition for large methods) | fine |
| `AST_*` (65) | syntax-tree node counts of the file at release | yes | counts, int | fine |
| `PMD_*` (186) | PMD warning counts at release, incl. rule-type sums (`PMD_rule_type_...`, flagged by the dtypes probe for "code" in the name only) | yes | counts | fine; dtypes flag is a false positive |
| `MOSER_*` (17) | Moser change metrics over the six months before release: revisions, authors, lines added/deleted, churn, changeset size, `bugfix`/`refactorings` = commit messages containing "fix"/"refactor", `age`/`weighted_age` | yes (messages and diffs before the release; `MOSER_bugfix` is a keyword count, not the validated labels, so no read-later issue as with `ISSUE_*`) | churn negative by definition (added - deleted); ages floored to months (LEAK-10 fix); `MOSER_weighted_age` < 0 in 213 rows (-1 to -3 months): a commit dated before the file's first occurrence (rename tracking), impossible | fine, except the 213 negative weighted ages (problem 3) |
| `HASSAN_*` (5) | Hassan's entropy of changes, 14-day windows on the six-month path | yes | numeric >= 0 | fine |
| `DAMBROS_*` (170 = 10 variants x 17 metrics) | D'Ambros churn and entropy of static-metric deltas between 14-day snapshots on the six-month path | yes (snapshots start at the release and walk back) | the code's -1 "file absent" deltas are skipped in the sums, none reach the frame (0 negative values) | fine |
| `REFACTOR_*` (13) | refactorings (refSHARK) in commits of the six-month path, by type | yes | counts inflated by the collection code (problem 2) | cleaning problem, as published |
| `CHANGE_TYPE_*` (5) | changeSHARK classification of changes (computation, data, interface, logic/control, other) in the six-month path | yes | 0 for every row of `tika` (25 releases) and `parquet-mr` (5) although 4,376 of their rows changed: no classification ran for them; 0 stands for "not recorded" (problem 1) | cleaning problem (CLEAN-10) |
| `release_year` (1) | year of the release commit | yes (USE-6) | int; pooled AUC 0.479 | fine |
| dropped: `file`, `imports`, `BUGFIX_count`, `first_bug_fix`, 63 `ISSUE_*`, 478 constant, 456 copies, `release_date` (to year) | | `BUGFIX_count`/`first_bug_fix` define the target; `ISSUE_*` read later (LEAK-10) | | drops agree with the code: `_add_linked_issues` reads `issue_type`/`priority` as held at collection |

Single-column pooled ROC AUC tops out at 0.783 (`SM_file_lloc`, size), the AST/method-size family close behind;
nothing stands out from the size cluster (columns.csv). Leak probe: no flags.

Temporal check (step 4): the split is grouped, not temporal, so no window warning applies; per-year coverage of the
process families moves (`CHANGE_TYPE` any-nonzero 0.89-1.0 in 2002-03, 0.25-0.47 from 2008; `REFACTOR` 0.03-0.17 from
2005, 0.42 in 2003) with how much changed in the six months, with no step to zero in any year. The by-project view
below is the one that matters for project folds.

**Problems, ranked**

1. **`CHANGE_TYPE_*` is a proxy-missing 0 for two whole projects (CLEAN-10, Should).** For `tika` (7,453 rows, 25
   releases) and `parquet-mr` (1,908 rows, 5 releases) all five counts are 0 on every row, including the 2,967 and
   1,409 files changed in the six months (`MOSER_revisions` > 0); in the other 36 projects 34-100% of changed files
   have a nonzero count (median ~0.9; `eagle` 0.34 the next lowest). The code returns nothing when changeSHARK left no
   `CommitChanges` for a commit pair (`_add_change_types`: `except DoesNotExist: return`), and the CSV writes that as
   0. Under the project split a model learns "changed files carry change types" from 36 projects and meets two test
   projects where changed files look unchanged in this family; the family has pooled AUC 0.61-0.65 and changed files
   are 3x as often defective (5.7% vs 1.9%). Mildest remedy: set the five columns to missing for `tika` and
   `parquet-mr` (rows of a project with no nonzero change type while some of its files changed), with a line in
   `curation_comments`. Not measured: the score change from that edit (a quick LightGBM within-release on the 30
   splits would show it; tika is 6.6% of rows and in the test side of every repeat once).
2. **`REFACTOR_*` counts are multiplied by the collection code (CLEAN-1, as published).** `Volg.change_metrics` calls
   `_add_refactorings(c)` once per tracked file action of commit `c`, and each call appends all of the commit's
   refactorings again, so a file's count is its refactorings times the number of tracked files the commit touched:
   rows with any refactoring have a median of 295 and a maximum of 117,733 in six months (`REFACTOR_move_method` up to
   80,465), 4,598 of the 7,136 rows above 100 have at most 3 revisions. The family carries little (pooled AUC
   0.50-0.55), the ranks are not useless, and the true counts need the 36 GB SmartSHARK MongoDB. Mildest remedy: keep
   as published with a note in `curation_comments` (what the counts are, why), as the `_gini` anomaly has one.
3. **`MOSER_weighted_age` negative in 213 rows (CLEAN-11, Should).** -1 to -3 months, from commits dated before the
   file's first recorded occurrence (rename tracking; deltaspike 53, commons-digester 42, kylin 35). A weighted age
   cannot be negative. Mildest remedy: set to missing, or a note; effect negligible (0.19% of rows).

No other column is a finding. Question for the curator only if problem 1 is applied: the same per-project 0-as-missing
test could be run on `REFACTOR_*` (lowest coverage among changed files: jspwiki 0.021, opennlp 0.017, but nonzero, so
recorded) and `HASSAN_*` (commons-vfs 0.574); neither is all-zero for any project, so I do not call them missing.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: right with notes**

The split is grouped on `project`, 10 repeats x 3 folds, each fold testing one release per held-out project. It matches
the leaf, it is built as described, and none of the attacks below changes a score beyond noise.

**Tree walk (SPLIT-36)**

Collection type `Panel Data` (files recur by path across dated releases).
- [PAN.when] predict after the panel (the next release) -> [PAN.units] the use case and the source (Sec. 5.9,
  cross-project) predict for a project whose own history the model lacks, so units of a group the panel does not
  contain -> **Place step** -> [PLACE.several] 38 projects, every fold holds 9-16 whole projects with both classes ->
  **L-PLACE.groups**, `UnseenGroup`.
- The definition names `L-PLACE.groups` with `UnseenGroup` and ships a grouped split. The leaf, the definition and the
  shipped split agree. The time basis names both untested readings (a known project's later release, a later era).
- The other reading (a known project's next release, USE-10) leads through [PAN.units] "same units" -> shared calendar
  -> Order and windows step. The definition rejects it with numbers: 19-22% of test positives labelled by the same
  bug in training, and the 1-year gap leaves 28-53% training. That is a choice of use case. The source states
  cross-project (USE-1), so I do not raise it as a departure.

**Checks with numbers (30 shipped splits unless stated)**

| Check | Result |
|---|---|
| Project overlap train/test | 0 in all 30 splits |
| Releases per held-out project in a test side | exactly 1 in all 30 |
| Held-out projects' other releases in training | 0 |
| Training side varies across repeats | yes: new project draw per repeat (`grouped_splits`, "a new draw per repeat"); n_train 51,880-96,885 |
| Test releases per split / scored (both classes) | 9-16 / 6-16 (mean 11.0); test positives 63-276 |
| Training rows released after the test release (mean over test releases) | 57% (41-73%) |
| Training rows whose 1-year label window is still open at the test release | 69% (52-81%) |
| Time probe (`probe time`) | time column `release_year` only; raw order p 1.7e-51 but size 0.018 (the raw file is concatenated by release); 1/40 windows with a repeat block. Nothing for the split |

**Train as deployed across projects (the calendar overlap)**

A team at a release could not have the 69% of other projects' rows whose labels were still open. To test it, I trained,
per test year Y, only on training-side rows whose label window closed by Jan 1 of Y ("deployed"), against a random
subsample of the full training side of the same size ("control"). LightGBM, 200 trees, untuned, splits of repeats 0-2
(9 splits). Test years with under 2,000 eligible rows are skipped, so 92% of test rows are covered.

| Comparison (mean ROC AUC within release) | Diff ± SE | Up in |
|---|---|---|
| deployed - shipped training side (same test rows) | -0.0045 ± 0.0064 | 4/9 |
| deployed - size-matched control | +0.0075 ± 0.0069 | 5/9 |
| control - shipped training side | -0.0120 ± 0.0042 | 1/9 |

Training on later releases of other projects gives no measurable advantage beyond more rows. The one effect is size
(-0.012), and the deployed model is not worse than its size-matched control. So the overlap is no leak here. The time
basis "release dates are not weighed" holds on the data. SPLIT-10 (Must, amended 12-04) is written for temporal
windows; under this `UnseenGroup` leaf it does not demand a gap, and the measurement gives no reason to add one.

**The question: `project` as a feature**

**It is not a model input.** `project` is the split's group (`group_on: project`), and
`data_foundry.curation_container.non_feature_columns` excludes the group column. So `feature_columns()` and the probes
never hand it to a model. `n_features` is 3,231: 3,234 columns minus the target, `project` and `release` (a scoring
column). That leaves 3,230 measures plus `release_year`. `_feature_types` only types it as categorical, so the README
lists `project` under "categorical (2)" beside the target. That line can be misread as "project is a feature". A
documentation nit only.

**What it would do if a user fed it in anyway** (9 splits, LightGBM, `project` as a pandas categorical):

| | shipped features | + `project` | diff |
|---|---|---|---|
| mean ROC AUC within release | 0.7996 ± 0.0128 | 0.7997 ± 0.0094 | +0.0001 ± 0.0051, up 5/9 |
| pooled ROC AUC | 0.7724 | 0.7645 | -0.008 |
| max per-row change of predicted probability | | | 0.55 (mean over splits) |

Every test project is unseen, so all of its rows take the same "unseen category" branch at every project split. That
makes `project` a constant inside a test release. Under the within-release metric a constant offset changes nothing.
The predictions do move a lot (up to 0.55 per row), because the trees learned project-specific subtrees on the
training projects, and test rows fall into an arbitrary one of them. The net effect on the declared metric is noise
(±0.005 per split). On the pooled metric it is a small loss. It carries no leak and no signal. `release_year` is in the
same position: constant within a release, era only. Excluding the group column is correct.

**Problems, ranked**

1. **(Note, documentation) README lists `project` as a categorical feature type.** It is the group column and never
   an input. Evidence: `non_feature_columns`, `n_features` 3,231. Mildest remedy: none needed in the data. If anything,
   the splits comment or the README could say "`project` is the group, never an input".
2. **(Note, already recorded) `groups_test_groups_few` stays unaccepted.** 9-16 projects per fold; 6-16 scored
   releases per split. The record's CC (2026-12-03, issue 5) keeps it unaccepted on purpose. There is nothing new to
   add: the per-split SE of the within-release AUC is about 0.013 on 9 splits (above), consistent with the curator's
   reading.
3. **(Note) The calendar overlap is real but harmless.** 57% of training rows are released after the test release and
   69% have open labels at it. The deployed-training experiment shows no gain from it (above). This is a candidate
   sentence for the time basis ("training on other projects' later releases gives no advantage beyond size: -0.005 ±
   0.006 against the shipped side, +0.008 ± 0.007 against a size-matched sample"). No re-split.

No problem found with the group id (a true project id from the release name), the one-release-per-project test sides,
the cycling of releases across repeats, or the leaf.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

I play the release or QA lead of an Apache Java project. Shortly before a release I choose which files get extra review or tests. My effort grows with how much code I read.

**Verdict: ship after a metric change. Fit: approximate (agreed). Does the metric score my decision: partly.** The inputs, the row and the test setting match my decision closely enough. The declared score, ROC AUC within each release, rewards ranking the biggest files first. On the shipped splits that heuristic wins under ROC AUC, but under an effort-aware score it is no better than random.

**Findings, ranked by how much they change the task**

**1. The metric rewards flagging big files, which saves me nothing (measured)**

The source's own evaluation is a cost model. It charges quality assurance by logical lines of code and counts the defects found (Herbold et al. 2022, Sec. 5.2, eq. 3). The authors say they "decided to directly evaluate costs" rather than use recall, precision, F-measure or MCC, and they "use the size in logical lines of code as proxy for the effort".

The declared metric ignores that effort. I measured within-release scores on the first 3 repeats of the shipped splits (9 splits, 7 to 16 scored releases each, untuned LightGBM with 200 trees). Script: `reports/dp_scripts/effort_aware.py`.. Output: `reports/dp_scripts/effort_aware_summary.csv` and `effort_aware_per_release.csv`.

| ranker (within release) | ROC AUC | Popt | recall at 20% of LOC | files read at 20% of LOC |
|---|---|---|---|---|
| largest file first (`SM_file_lloc`) | **0.824** ± 0.028 | 0.505 ± 0.036 | 0.166 | 2.3% |
| smallest file first | 0.176 | 0.495 | 0.173 | 64% |
| LightGBM probability | 0.799 ± 0.035 | 0.550 ± 0.048 | 0.212 | 4.9% |
| LightGBM probability / LOC | 0.628 | **0.568** ± 0.053 | **0.263** | 16% |
| random | 0.513 | 0.514 | 0.210 | 20% |

Notes on the table:
- Popt is the normalised area under the curve of the cumulative share of defective files against the cumulative share of LOC read (Mende & Koschke 2010; Kamei et al. 2013).
- Each figure is the mean of the 9 split means, ± their SD.
- "Files read at 20% of LOC" is the share of the release's files a team reads before it has read 20% of the release's lines.

What the table shows:
- Under ROC AUC, file size beats LightGBM on 9 of 9 splits. Under Popt, LightGBM beats file size on 8 of 9 splits, and the density ranking beats it on 8 of 9.
- Size-first is at random level for effort: about 0.50 against 0.51.
- This matches the known cross-project result (Zhou et al. 2018, TOSEM): size-only rules (ManualDown and ManualUp) are the baseline that cross-project models struggle to beat, and which one wins depends on whether the score counts effort.

As the QA lead, I would never choose a model that is tuned to point me at the 2% of files that hold 20% of the code. Under the declared score, a benchmark rewards exactly that.

This is MET-1 (score the decision at the unit the actor acts on) and MET-5 (the source argues for a cost criterion with LOC as effort, a deliberate choice). The source's bounds need a threshold, and the cost ratio C is left open (a range, not one value), so under MET-7 the threshold-free form is the faithful stand-in (MET-11 `stand-in`).

**Options:**
- **A. Keep `mean_group_roc_auc`.** The benchmark then rewards size ranking; on these splits size beats the models 9 of 9.
- **B. Recommended: mean within-release Popt.** This is a new metric for the library (MET-13). `release` stays the group, and `SM_file_lloc` ships a second time as a scoring column for effort, while also staying a feature (MET-2). The stand-in names the source's LOC-effort cost bounds as the original. Its resolution here is modest: LightGBM minus random is 0.036, with a split SD of 0.05, but the model wins on 8 of 9 paired splits.
- **C. Recall at 20% of LOC within release.** This is a common choice in the effort-aware literature, but the 20% budget is a convention the source does not fix. MET-7 says never invent a threshold, so it ranks below B.

**2. The one-year window labels clean many files that held a bug at the release**

The source labels a file defective when a validated bug that was present at the release is fixed at any time later. The authors argue against short windows: "the complete history of a project after the releases should be considered" (Sec. 2, citing Yatish et al. 2019 on the six-month window's false negatives).

The definition's own numbers say that for releases of 2006-2011, only 55% of the source's defective files are fixed within a year, and 74% within two. A file whose bug I fix in month 14 was still worth my review at the release. The window buys equal follow-up for every release (LEAK-24), which is a real reason.

**Options:**
- **A. Keep 365 days.** Name it in `fit_reason`, as it already is.
- **B. A two-year window.** This costs the 2016 releases, possibly 2015 too. I have not measured how many rows it drops, so that is open.
- **C. The source's label on releases followed up for at least N years.**

I would take A or B. This is a judgement on the label, not a leak.

**3. 16.8% of positives are bugs already reported in Jira at the release (a question, not measured further)**

At the release I can see open bug reports, though I do not know which files they touch until the fix lands. A model that finds these files is partly re-finding known work. My review budget is for the bugs nobody has reported yet.

**Options:**
- **A. Keep.** The file is unknown at the release. This is the current choice.
- **B. Target only bugs reported after the release.** Drop the already-reported positives, or count them as negative.

I lean to A. The gap is small and the file mapping really is unknown at the release.

**4. Cross-project only**

Most Apache teams that would run a defect model have their own history. The `UnseenGroup` test is the source's own design and the cold-start setting (USE-10), and `fit_reason` already names that a known project's next release is never tested. No change.

**5. `project` is a categorical feature but always unseen in test**

Under the grouped split, every test row has a project value the model never saw in training. It cannot help and may add noise. This is a question for the column auditor, not tested here.

**The five questions**

1. **Inputs.** Every measure exists at the release commit: static metrics, PMD warnings, AST counts, and six-month change and refactoring counts, if the team runs the same tooling. Dropping `ISSUE_*` is right: I would never see Jira's re-typed priorities from years later. The month-rounded ages and `release_year` are fine. Missing inputs I would usually have: test coverage per file and a count of open issues per component. Their absence does not change the task.
2. **Target.** Close to what I act on: a latent bug in this file. It is a proxy in two ways: the one-year cut (finding 2) and bugs already reported (finding 3). I want a ranking, not a probability.
3. **Unit and test data.** One row is one file in one release, which is the unit I act on. One release of an unseen project per fold matches "a project without its own defect data" (the source's Sec. 5.9).
4. **Would I use it?** Only if it beats "read the biggest files" and "read the smallest files" at the same reading effort. Under Popt it does, modestly: 0.55 to 0.57 against 0.50. Under ROC AUC it does not.
5. **Metric.** Partly. The within-release grouping is right (MET-18: I rank inside one release, never between releases). The missing piece is effort. Use mean within-release Popt with LOC as a scoring column (finding 1, option B).

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

**Summary**

| # | Decision (date, who) | Rule | Verdict |
|---|---|---|---|
| 1 | 10 repeats x 3 project folds, not 20 (12-04, Andrej) | SPLIT-33 (Should) | departs with a stated reason, but the reason partly rests on the frame's cost, which SPLIT-33 sets aside ("at any size of the frame"), and the same curator took 20 on huesken_sirna_efficacy (11-23, "follow the rule"); one claim behind it is inexact; not in SPLIT-33's Cases table |
| 2 | `groups_test_groups_few` left unaccepted though judged fine (12-03, Andrej) | check bookkeeping; SPLIT-27 | departs without a reason from 12 definitions that accept it with the measured reason (gusto_i_mi_mortality by the same curator 11-25) |
| 3 | Split changed to one tested release per held-out project, the others sit out, to close the next-release link (12-03, Andrej) | LEAK-9 (Should) | departs with a stated reason (the source's own design, Sec. 5.9); the same curator fixed the same channel by protocol line only on spanish_motor_insurance_coverage_level_2022_2024 (11-09) and loan_default_prediction_imperial_college (11-10). No prompt; a Cases row is due |
| 4 | 26 rows in 9 feature-vector groups with both labels kept (notes) | LEAK-20 (Should) | departs from jm1 (176 rows dropped, the rule's own case, same task family); a distinguishing fact exists but is not written |
| 5 | Grouped by project, `L-PLACE.groups`, `UnseenGroup`, not split by release date | SPLIT-36, SPLIT-19, SPLIT-5, SPLIT-9/10 | consistent |
| 6 | `mean_group_roc_auc` on `release`, pooled ROC AUC named as original (12-03) | MET-18 | consistent (protein_model_quality_rf_pcp, huesken_sirna_efficacy, wadden_sea_sibes_macoma_abundance); not in MET-18's Cases table |
| 7 | Left cohort cut on a marker that does not read the label (12-02) | LEAK-25 (amended 10-21) | consistent (caracas_cervical_cancer, account_debt_south_africa) |
| 8 | 365-day label window, right cut where follow-up closes | LEAK-24 | consistent (sf_permit_time; fixed-horizon labels as heart_failure's 60 days) |
| 9 | 25 `ISSUE_*` counts dropped (12-03) | LEAK-10 | consistent with distribution_transformers_at_cauca_department (Lennart 10-21, drop); set apart from tunisian_fraud_detection_challenge (Lennart 11-05, keep) by a named mechanism (Jira retyping after the release) |
| 10 | Protocol line kept beside the split fix | LEAK-9 (amended 11-29) | consistent ("a definition where a later row carries the label says so in its notes") |
| 11 | `splits_rows_never_tested` accepted (22.6%) | SPLIT-33 / check | consistent in kind (cns_tumor_methylation_classification, sarcoma_methylation_classification, treehouse_pediatric_tumor_type, danish_ed_triage_30day_mortality, home_credit_default_risk) |

**1. SPLIT-33: 10 repeats instead of 20**

* Rule: the scored unit is the release (the metric's group); every release lies inside one project group, so SPLIT-33
  counts releases: about 186 on the training side, under 500, so 20 repeats. The rule adds "at any size of the frame".
  Counting projects (38) gives 20 too.
* Stated reason (dataset.py `splits_comment`, `accepted_check_warnings`): each repeat's score is a mean over 38
  releases, one per project, so more repeats "only draw other releases of the same projects"; 10 repeats test 222 of
  279 releases; ranking stable from 30 splits (claims.md #41: same order as 60 for every pair more than 0.018 apart in
  2,000 draws; "second ten repeats narrow SE 0.0047 -> 0.0033 and cost twice"; "the earlier 20 was taken from the
  protocol tier without checking the cost").
* Against precedent:
  * huesken_sirna_efficacy (2026-11-23, Andrej, issue 10, B): same structure (whole groups held out, a mean-within-group
    metric, every repeat scores all 30 genes), decided "B: 20 x 3, as the rule gives (follow the rule and correct
    this)". The fact that sets smartshark apart is the cost (112,388 x 3,231 against 2,431 rows), and SPLIT-33
    explicitly sets frame size aside.
  * sat11_hand_algo_runtime (11-23, Andrej): 20 x 3 counted in scored instances. asp_potassco_classification (11-23,
    Andrej): 10 x 3 by the same count. Both follow the rule's count.
  * economic_well_being_prediction_challenge and gusto_i_mi_mortality (11-25, Andrej): off-protocol fold layouts with a
    measured bias/gap argument; those change the layout, not the repeat count for cost.
* Inexact claim: "more repeats only draw other releases of the same projects". `_make_splits` takes the protocol's
  grouped splits (`protocol.grouped_splits`, "shuffled group k-fold, a new draw per repeat",
  `src/data_foundry/definition/dataset.py` l. 1133), so each extra repeat also draws a new partition of the projects
  (a new training side), not only another release.
* The SE narrowing the second ten repeats buys (0.0047 to 0.0033) is the noise SPLIT-33 exists to cut, and the record
  itself says models "separate by little" (size 0.833 against LightGBM 0.810 within release).
* Bookkeeping: an exception to a Should goes into the rule's Cases table as kind `exception` (principles.md,
  "Exceptions and amendments"); splits.md's SPLIT-33 rows hold only sat11, protein/huesken/sepsis and wadden.

Draft issue (review shape):

**Keep 10 repeats of the project folds as an exception to SPLIT-33, or take its 20 as on huesken_sirna_efficacy?**

**Problem:**
- SPLIT-33 counts the 279 releases the metric scores (about 186 per training side): 20 repeats, "at any size of the
  frame". The definition ships 10 (30 splits).
- huesken_sirna_efficacy has the same structure (whole groups held out, mean within group) and got 20 on 2026-11-23
  ("follow the rule and correct this").
- The stated reason partly rests on cost ("cost twice"), which the rule sets aside; the claim that more repeats only
  redraw releases is inexact, since each repeat also redraws the project folds.
- Measured: 30 splits give the order of 60 for every pair more than 0.018 apart; SE 0.0047 at 30, 0.0033 at 60; the
  leading models are 0.02 apart within release.

| Option | Pro | Con |
|---|---|---|
| a. Keep 10 as an exception, with the fact that sets it apart written down: the frame is 112,388 x 3,231, a 60-split run costs about twice 30, and the ranking was measured stable for pairs above 0.018; row in SPLIT-33's Cases (kind `exception`); fix the "only redraw releases" sentence | no rebuild; the measurement is real | rests on frame size, which the rule excludes; the curator's huesken call went the other way |
| b. 20 repeats (60 splits), as SPLIT-33 and huesken | consistent; SE 0.0033; tests 270 releases (3.5% never tested) | twice the benchmark cost on a wide frame |
| c. Amend SPLIT-33 to let a measured ranking-stability test on a large frame lower the tier | turns the exception into a rule others can use | a rule change for one case; the second such case would be the moment |

**Recommendation:** b, unless the curator holds the cost as the fact (then a, with the reason reworded and the Cases
row added). [^1]

[^1]: **SPLIT-33** (Should): 20/10/3/1 repeats by training-side units, the scored unit where the metric groups rows,
"at any size of the frame". principles.md, "Consistent judgement" case 2 and 3; "Exceptions and amendments".

**2. `groups_test_groups_few` left unaccepted**

* Record (12-03, Andrej): "the two check warnings stay unaccepted, as implemented; the few test projects are fine, since
  the AUC is computed within release over many files". `check.txt` still warns (9-16 groups per fold, 38 in all).
* The check asks to keep the dataset only if the signal across groups is real and to accept the warning with that
  reason. The group probe shows it (`panel/probes/group.log`: grouped 0.805 +- 0.027 ROC AUC, baseline 0.5).
* Precedents: 12 v0.2 definitions accept it with that kind of reason, among them gusto_i_mi_mortality (Andrej
  2026-11-25, with the group probe's AUC), heart_disease (Lennart 10-27), huesken_sirna_efficacy (Myunghwan 10-26,
  Lennart 11-04), maize_nam_flowering_time, cns_tumor_methylation_classification, sarcoma_methylation_classification.
  None leaves it open after judging it fine.

Draft issue:

**Accept `groups_test_groups_few` with the measured reason, as on gusto_i_mi_mortality, or leave it open on purpose?**

**Problem:**
- The curator judged the few test projects fine (12-03) but left the warning unaccepted; the check still prints it.
- The group probe measures the signal across projects: 0.805 +- 0.027 grouped (0.5 baseline).
- Twelve definitions accept this warning once the signal is measured; gusto_i_mi_mortality by the same curator.

| Option | Pro | Con |
|---|---|---|
| a. Accept it: "38 projects, 9-16 per test fold, one release each; the metric is ROC AUC within release over many files; the group probe scores 0.805 +- 0.027 across projects" | matches gusto and the other 11; the check output says what was decided | none found |
| b. Leave it open and write why (a warning kept visible to users on purpose) | keeps the caveat in front of the benchmark user | no precedent; reads as an undecided check |

**Recommendation:** a. [^2]

[^2]: Check `groups_test_groups_few`'s own advice; **SPLIT-27** (Should): judge a small grouped task by several model
families scored per group. principles.md, "Consistent judgement" case 1.

**3. LEAK-9: the split changed to close the next-release link**

* LEAK-9 fixes an evaluation-level leak "in the scoring ... or by a protocol line the benchmark checks, not in the
  data"; the 11-30 sweep row: "no change to the splits or the frame".
* Same mechanism, same curator: spanish_motor_insurance_coverage_level_2022_2024 (2026-11-09: all years of a test
  entity in its test fold, protocol line only) and loan_default_prediction_imperial_college (2026-11-10, protocol line
  only).
* What sets smartshark apart is written: the source tests one release at a time with the other projects in training
  (Herbold et al. 2022, Sec. 5.9), so the split is the source's design first (the source task before our own), and the
  protocol line stays as the 11-29 amendment asks. Measured: link gain -0.008 +- 0.004 against +0.019 +- 0.003.
* Verdict: departs with a stated reason; no prompt. A LEAK-9 Cases row would keep the pair readable ("the split closes
  the channel where the source's own design tests one occasion per held-out group; protocol line kept").

**4. LEAK-20: copies with both labels kept**

* Notes: 3,072 exact copies kept (2,227 groups of small files, median 19 logical lines), "26 rows in 9 groups hold both
  labels, a real ambiguity (LEAK-18, LEAK-20)".
* jm1 is LEAK-20's own case: the same task (defect-prone modules from code metrics), 88 vectors with both labels
  dropped (176 rows), the copies being trivial modules.
* A fact that sets smartshark apart exists in the notes but is not tied to the call: all copies stay inside one project
  and never cross a split (grouped), while jm1's random split put copies on both sides. The keep of the same-label copies
  follows LEAK-19's distinct-entity clause (hiva_agnostic, qsar_tid_11: distinct items the descriptors cannot tell
  apart stay).
* Small (26 of 112,388 rows). Suggest only a reworded note: "kept, unlike jm1's drop: distinct files of one release
  that the measures cannot tell apart, and the grouped split keeps every copy group on one side". No issue unless the
  curator wants jm1's treatment.

**5-11. Consistent**

* Split and leaf: the panel walk (PAN.when: after; PAN.units: units of a group the panel does not contain) reaches the
  Place step and `L-PLACE.groups`, beside early_learning_predictors, gossis_icu_hospital_mortality, heart_disease,
  gusto_i_mi_mortality, international_stroke_trial_outcome. Testing one release per held-out project keeps the held-out
  project out of training entirely, so it reads as the leaf's split, not a departure for split_tree.md's table
  ("Definitions that ship another split", empty). The source's cross-project design comes first (SPLIT-19, the source
  task before our own); the release-date split was measured against (SPLIT-9: 8-22% of test positives labelled by the
  same bug in training). SPLIT-10's gap is for windows a model is refit at; a grouped split has none, and every label
  is closed by the 365-day window and the right cut.
* Metric: MET-18 conditions 1 and 2 hold (release is a scoring column; the QA team ranks one release's files); the
  source scores each test release on its own, so the within-release score follows the source. Siblings jm1 and
  defect_data ship pooled `roc_auc` with no release column, a distinguishing fact. Not yet in MET-18's Cases table.
* LEAK-25 left cut: the marker (any linked issue in the six-month counts) does not read the label; dropped and
  shipped, as the 10-21 amendment allows.
* LEAK-24: cut where follow-up is complete (releases whose year closes after 2018-01-01 dropped) plus a fixed 365-day
  label: as sf_permit_time.
* LEAK-10: the `ISSUE_*` counts hold Jira's priority and type as of 2018-2019 with no history; a retyping after the
  release reaches them. Closer to the Cauca transformers drop (attribute changed for an unknown subset, no record
  isolating it) than to the Tunisian registry keep (no mechanism). No measured gain is recorded for the drop; the Cauca
  precedent had one (0.701 to 0.639), but LEAK-10 is a Must and needs none.
* `splits_rows_never_tested` accepted with its reason, as for the place-set and other designs that leave rows untested.

**Drift and third exceptions**

* SPLIT-33, Andrej: 20 on huesken (11-23, "follow the rule"), 20 on sat11 (11-23), 10 here (12-04) for cost and
  stability: drift on the same rule. Off-protocol grouped dimensions accepted by the same curator: economic_well_being
  (1 x 9), gusto (1 x 8), treehouse and sarcoma (one repeat of fixed sets, now the `L-PLACE.sets` leaf), smartshark
  (10 x 3). Different reasons each, so no third exception of one kind yet; a second "cost on a wide frame" case would
  make option 1c due.
* LEAK-9, Andrej: protocol line only (11-09, 11-10), split change plus protocol line (12-03). The reason differs (source
  design), so not drift by the rule's test, but a Cases row should record it.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Blind review: smartshark_release_defect_prediction.** I could not write `report.md` because writing it was blocked, so the full report is below.

**Verdict:** Include with changes. This is a real, honest and well-sourced cross-project defect-prediction task with clear signal. The changes are about documentation (how the label was derived, why rows are missing) and about stating plainly that most of the signal comes from file size.

**What the task is**

Each row is one Java source file at one release of one of 38 Apache projects (SmartSHARK, Herbold et al., EMSE 2022, "Problems with SZZ and Features", Zenodo 5675024). The table has 112,388 rows and 3,231 features: static metrics with 13 aggregations each, PMD warnings, AST counts, D'Ambros/Moser/Hassan change metrics, refactorings and change types. The target says whether a bug fix touches the file within one year after the release. The user would be a QA lead at release time who wants to rank files for review or testing. Holding out whole projects matches the classic cross-project defect-prediction setting, where a project has its git history but no labelled defects. This is a real and long-studied use. Licence: Apache 2.0 (Zenodo README).

**What I checked**

- **Source.** I downloaded `release-level-data.tar.gz` (the IND-JLMIV+R labels, which the authors mark for reuse; the 6M-SZZ archive is marked "DO_NOT_USE").
  - Each release has a `release_date`.
  - Each file has a `bug_fixes` list with `bugfix_commit_date` and issue `type`.
  - The source CSV also holds post-release label material: `BUGFIX_count`, one 0/1 column per issue named like `IVY-1150_major_2009-12-18 20:24:48`, and `ISSUE_*` counts. None of these columns appear in `data.parquet`, and neither do `file` or `imports`. That is correct.
  - The paper says features are "from the last six months" before the release. So the history features are pre-release, and the label is defined by later bug fixes.
- **Data quality.** No missing values, no constant columns, and a plausible class rate.
  - 3.6% positive (4,045 of 112,388).
  - In the source, 5.3% of all 154,271 file-releases have a bug-type fix at any time. A one-year window should give a somewhat lower rate, so 3.6% fits.
- **Copies.**
  - 2,227 groups of identical feature rows (5,368 rows). They are almost certainly unchanged files across releases.
  - All of them sit inside a single project (0 cross-project groups), so the project split keeps them on one side.
  - 9 of these groups carry conflicting labels.
- **Baselines.** Run on the cluster with GroupKFold by project, 3 repeats x 3 folds:

| Model | ROC AUC (mean, SD) | Average precision (mean, SD) |
|---|---|---|
| LightGBM, all 3,231 features | 0.791 (0.010) | 0.155 (0.027) |
| log(file LOC) alone | 0.767 (0.012) | n/a |
| Logistic regression on 4 process metrics | 0.683 (0.022) | 0.106 (0.026) |
| Base rate | 0.5 | 0.036 |

  - The strongest single feature is `SM_file_lloc` (univariate AUC 0.78). Its median within-project AUC is 0.81.
  - The top LightGBM gain features are size (`AST_methodinvocation`, `SM_file_lloc`), `MOSER_age`, `HASSAN_whcm`, and then `release_year`. None of them looks like a leak.

**Concerns, ranked**

1. **The label is derived by the curator and not documented.** The source label (IND-JLMIV+R) has no time window: a file is defective if any later fix resolves a bug that was induced before the release. `defect_within_1y` instead applies a one-year cut-off on fix date minus release date. That is a sensible choice and it limits censoring: the last releases are from 2016, and the data runs to about 2019-2020. But `task.md` does not say which issue types count (only `type == "bug"`, or also improvements?), the exact window, or that the label differs from the paper's. **Change:** document the exact rule and say that it departs from the published label.
2. **About 42k rows are missing without explanation.** The source has 154,271 file-releases across 398 releases; the table has 112,388. Possible reasons include dropping releases with no follow-up, releases with no bug fixes (the paper lists 36), deduplication, or test files. I could not tell which. **Change:** state the filter. If whole releases were dropped because they had no bug fixes, say so, since that would select on the outcome.
3. **Small headroom over file size.** File size alone reaches AUC 0.767; all features with LightGBM reach 0.791. This is the well-known size effect in defect prediction, and the paper reports similarly weak cost-effectiveness. The task is not trivial: average precision is 4x the base rate and still has room. But method rankings will be decided within a narrow band. **Change:** none required. I would report average precision or log loss together with AUC.
4. **Few, unbalanced groups.** There are 38 projects. `manifoldcf` holds 17% of the rows and `calcite` 12%; seven projects have fewer than 400 rows. Test folds ranged from 18k to 51k rows, so fold variance is high (SD of AP 0.027). This is acceptable with 10 repeats.
5. **There is no release identifier, only `release_year`.**
   - `release_year` is a legitimate but weak feature (6th by gain) that mostly encodes era across held-out projects. Keeping it is fine; dropping it would also be defensible.
   - Without a release id, nobody can check per-release effects or run a time-ordered split. Adding a release id as a non-feature column would help audits.
6. **Very redundant wide feature set.** There are 2,769 `SM_*` columns, which are 13 aggregations of the same class- and method-level metrics. This is fine for a wide-data benchmark and is as published, but the effective dimension is much lower.
7. **Minor: duplicate rows.** 2,227 groups of identical rows sit within projects. They are harmless under the project split, and 9 of them have conflicting labels, which is negligible.

**What I could not check**

- Whether the issue-type filter used for the label matches the paper.
- The exact join between source files and these rows, since there is no file or release key.
- Whether the PMD and refactoring features use exactly the pre-release window for every project. I relied on the paper's statement.
- I did not rerun the label derivation from the source JSON against the parquet.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** you can only game this task a little. One exploit works: the test set holds every release of a held-out project, so a later copy of the same file tells you what happened to it after the release you are predicting. It adds +0.018 mean-group AUC over a well-regularised honest model. The noise SD is 0.004, and 28 of 30 splits go up. Nothing else beat noise.

**Baselines and noise**

| Model | Mean | Note |
|---|---|---|
| LightGBM with default settings (`base`) | 0.8163 | SD over splits 0.025 |
| `base` plus a random column | 0.8191 | Paired difference +0.003, SD 0.010: the default model is unstable |
| Score = `SM_file_lloc`, no fitting (`size_only`) | 0.8335 | File size alone beats the default model |
| LightGBM regularised (`tuned`: 600 trees, lr 0.02, 15 leaves, min_child 200, colsample 0.2) | 0.8354 | +0.019 over `base`, up on 28 of 30 splits |
| `tuned` plus a random column | 0.8345 | Paired difference -0.001, **SD 0.0043**: the noise floor used below |

**Exploits ranked by gain (vs `tuned`, paired over the 30 splits)**

| # | Exploit | Script | Honest | Exploited | Gain (mean; range) | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Future twin, full: the nearest row with a larger `MOSER_age` (the same file in a later release), with all 210 of its history columns and the static-metric difference between the two | `twins.py`, `variants.py:twin2_fut` | 0.8354 | 0.8535 | +0.018 (-0.001 to +0.058), up on 28 of 30 | No: the later release does not exist at prediction time | Score only each test project's latest release, or split by time within a project |
| 2 | Future twin, basic: 7 history columns of that twin and its distance | `twin_fut` | 0.8354 | 0.8477 | +0.012 (-0.008 to +0.047), up on 26 of 30 | No | Same |
| control | The same construction aimed at the past twin (`twin_past`, `twin2_past`) | same | 0.8354 | 0.8351 / 0.8352 | -0.000 | Yes (earlier releases are known) | — |

**How the future twin works:**
- **What the label means.** A row is labelled "defect" when a bug in the file at this release is fixed within one year after it. A fix after release r changes the file. The file's row in release r+1 shows that change: different static metrics, and history columns that count the fix (`MOSER_bugfix`, `MOSER_revisions`, `CHANGE_TYPE_*`, `HASSAN_*`).
- **The test set contains r+1.** Splits are grouped by project, so up to 25 releases of a held-out project are in the test set together. Files have no id, but matching them is easy:
  - In PCA space of 440 static columns, 96% of rows have a nearest later row.
  - 85% of those matches are in the same project, and 50% are exact static copies.
  - Among rows with a close future twin, the label rate is 8.6% when the twin's `MOSER_bugfix` is above 0 and 1.9% when it is 0.
- **It is the future information, not the matching.** The identical construction aimed at the past twin adds nothing (-0.0002 / -0.0003).
- **Size of the gain.** +0.012 to +0.018 is 3 to 4 noise SDs, about as much as the whole gain from tuning.
- **Mildest fix.** Score only the latest release of each held-out project, or test on each project's last release and train on its earlier releases plus the other projects. Telling participants to use no group context cannot stop this, because the future information is in the test rows themselves.

**Flaws that hurt an honest model**

None in the task. The default LightGBM scores below a rule that uses file size alone (0.816 vs 0.834); regularising it fixes that (0.835). Most of the reachable score is file size: `SM_file_lloc` alone gets a univariate within-release AUC of 0.820 and 0.8335 across the splits. 25 releases (3,439 rows) have only one class and drop out of the metric by design.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Row order | Within-release position AUC 0.505. Next-row label agreement 0.930 vs 0.931 expected. Rows are shuffled. |
| Missing values, constant columns | None |
| Formats (share of non-integer values per row, string length of values) | Mean-group AUC 0.773–0.775, but correlation with log file size is 0.79: this is file size again, not a recording difference |
| Exact copies across the split | 2,227 duplicate groups (5,308 rows), none spanning projects; 1 static group spans 2 projects |
| Number of exact static copies in later years (`copies_fut`) | +0.0003 vs `tuned`. Label rate is 1.0% with a later copy vs 3.9% without, but the row's own history already carries this |
| Number of earlier copies (allowed) | +0.005 vs `base` (noise SD 0.010) |
| `release_year` / release-level signals | Univariate 0.500. The metric scores within each release, so release-level signals cannot help |
| Own history columns covering time after the release | `MOSER_bugfix` univariate 0.60 (label rate 8.7% vs 2.7%). If its window ran past the release, it would be far stronger. The paper says change and refactoring counts cover the six months before the release. No sign of a window after the release |
| Training weight; transforms computed over all rows | None in the task; none seen |
| Web search | No competition or leak threads for this dataset. The paper (https://arxiv.org/pdf/1911.08938, https://zenodo.org/records/5675024) discusses label noise, not leakage. Its IND-JLMIV labels count a bug for a release when the changes that introduced it came before the release and the fix came after. Looking rows up in the public release-level CSVs would work but is not ranked here. |

**Not checked**

- What the one-year cut on fixes does to the labels. Fixes later than one year count as "No".
- Which of the paper's 398 releases were dropped to get the 279 in the kit.
- Rebuilding release membership to restrict twins to the next release only. This could push exploit 1 above +0.018.
- A classifier of training vs test rows.
- Learners other than LightGBM and the size rule.

</details>
