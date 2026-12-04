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

**Assessment (AI, 2026-12-01):** port onto main's collection facts: `Panel Data`, as the release-level files name each file by its path in every dated release, and most rows are files seen in two or more releases (81% link to the same file in the project's next release; SPLIT-34, panel data first). `Samples: Over Time` and `Time: Dated`: each release's date is in its JSON. `Target: Varying Delay`: a bug counts when its fix comes after the release (median 234 days). `Entities: Recur`: files across releases, releases within projects. `Features: Read Later`: the `ISSUE_*` counts read priority and type as Jira held them at the 2018-2019 collection. `collection_period` 2001-2018 (the kit's 398 releases, 2001-07-14 to 2018-08-17). Split leaf `L-PLACE.groups` with the time basis `UnseenGroup`: a project whose own defect history the model has not seen, 38 projects (the source's cross-project experiment); a later release of a known project stays untested. For the curator: a consistency check on issue 4.

CC (2026-12-02, Andrej): the left cohort cut uses each project's first release with a linked issue in its six-month issue counts, not its first linked bug fix, so the cut no longer reads the label; 279 releases and 112,388 rows remain (review issue 1, change, C).

CC (2026-12-03, Andrej): Review issue 6, D ("go with D, implement it"): the declared split (grouped on `project`, 3x3 folds, each test side one release of each held-out project, the project's other releases out of that fold, `UnseenGroup`) is checked and changed from testing all releases of the held-out projects together: it is the source's own design (one release tested, the other projects' releases in training, Sec. 5.9), and it closes the next-release link in the data (-0.008 ± 0.004 ROC AUC against +0.019 ± 0.003); 64.5% of the rows are never tested (three repeats test up to three releases per project), a warning accepted with the split.

CC (2026-12-03, Andrej): Review issue 2, D, with issue 6's D: the next-release link is closed by the split; the protocol line and its note stay, as the rule asks of every dataset whose later rows carry the label.

CC (2026-12-03, Andrej): the 25 `ISSUE_*` counts are dropped: they sort the linked issues by the priority and type Jira held at the 2018-2019 collection, not at the release, an attribute read after the outcome (review issue 3, change, B).

CC (2026-12-03, Andrej): the declared metric is the mean ROC AUC within each test release (`mean_group_roc_auc`, new in the metric library, with `release` as its group scoring column), as the team ranks one release's files; the pooled ROC AUC is named as the original, and the protocol's repeats rise from 3 to 20 for the releases the metric scores (review issue 4, change, B).

CC (2026-12-03, Andrej): the two check warnings stay unaccepted, as implemented; the few test projects are fine, since the AUC is computed within release over many files (review issue 5, ok, B).

CC (2026-12-04, Andrej): 10 repeats of the 3 project folds (30 splits), not SPLIT-33's 20, as the curator's exception: each repeat's score is a mean over 38 releases, one per project, so more repeats only draw other releases of the same projects; 10 test 222 of the 279 releases and every release of each project with up to 10, and the ranking of methods is stable from 30 splits on; 57 releases (22.6% of the rows) are never tested (review issue 7, change, B).

CC (2026-12-04, Andrej): the declared split (grouped on `project`, 10 repeats of 3 folds, each test side one release of each held-out project, the curator's exception to SPLIT-33's 20 repeats of review issue 7) is checked and signed off as declared.

CC (2026-12-04, Andrej): the declared metric (mean ROC AUC within each test release, `mean_group_roc_auc` with `release` as its group, from context) is checked and signed off as declared.

## Review

**Outcome:** added. File-level defect prediction for 279 releases of 38 Apache Java projects (Herbold et al.,
EMSE 2022, the IND-JLMIV+R labels of the authors' Zenodo kit): 112,388 file-release rows x 3,231 static, warning and
six-month history measures; the target is a validated bug present at the release and fixed in the file within a year
(3.6%); grouped by project, each fold testing one release of each held-out project, the source's cross-project
design; scored by the mean ROC AUC within release. The AI recommends shipping it.
Already changed after the panel: file ages in whole months and the release by its year, labels from each file's own
fix date, a protocol line against linking a file to its next release, and (2026-12-03, issues 2 and 6, D) a split
that tests one release per held-out project, so a test file's next release is never in the test side and the link
gains nothing.

**Main points:** The left cohort cut now reads the first release with a linked issue, not the first linked fix (issue 1, decided 2026-12-02); the next-release link is closed by testing one release per held-out project, the source's own design (issues 2 and 6, D, decided 2026-12-03); the `ISSUE_*` counts dropped (issue 3), the mean ROC AUC within release declared (issue 4) and the two check warnings
left unaccepted (issue 5), decided 2026-12-03; 30 splits (10 repeats) in place of SPLIT-33's 60, the curator's
exception (issue 7, B, decided 2026-12-04).
Port onto main (2026-12-01, for Lennart): a consistency check on issue 4 (the within-group metric rule is now
written). Recheck (2026-12-01, for Andrej): issue 6 (whole projects or later releases); consistency checks on issues
2 (protocol-line precedents), 4 (group-mean numbers) and 5 (today's group probe).

**Record judgment:** valid, approximate fit (the one-year window is ours); the next-release link is closed by the split and the cohort cut is decided (issues 1, 2, 6). Value: file size alone beats untuned LightGBM within release (0.834 against
0.810), so models separate by little. Quality: 2,773 redundant SM aggregates (pruning optional), the Gini scale of `mynbou`. Weighed: source +, real use +, size dominance -, width -. Priority 3: gap 0, use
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

**Review panel:** ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and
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
