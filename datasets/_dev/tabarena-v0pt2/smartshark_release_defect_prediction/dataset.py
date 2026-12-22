"""Curated dataset definition for `smartshark_release_defect_prediction` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    Grouping,
    Metric,
    ScoringColumn,
    Source,
    SplitPlan,
    TaskSummary,
    TimeBasis,
    decode,
)

# The label window: a file counts as defective when a validated bug that was in it at the release is fixed within
# this many days after the release (curation notes, the target bullet).
LABEL_HORIZON_DAYS = 365
# A file's age in days, with the release day, dates the file's birth to the day and so links a file to itself in the
# next release (the review panel's task gamer); ages are kept in whole months and the release by its year.
DAYS_PER_MONTH = 30.4375
# The source's inclusion criterion: every project was "still active in both Jira and Git since 2018-01-01" (the
# paper's Table 3), so its data runs at least to here and a release whose label window closes by then counts as
# followed up. It is an inclusion criterion, not a follow-up date: commons-math's last validated fix is of 2015-11-27,
# mahout's of 2016-05-01 and commons-beanutils's of 2014-01-03, so commons-math-3.6 (914 rows, none defective),
# mahout-0.11.0 and 0.12.0 (4 and 1 defective of 829 and 810) and commons-beanutils-1.9.0 (1 of 104) have windows past
# their project's last fix. They stay: a cut on the last fix would read the label (LEAK-25).
FOLLOW_UP_END = pd.Timestamp("2018-01-01")
DATA_DIR = "release-level-data"
# Repeats of the 3 project folds: 10, against SPLIT-33's 20 (curator's exception; see the splits comment).
N_REPEATS = 10
# The metric's effort: a scoring copy of the file's logical lines, so `SM_file_lloc` stays a feature (MET-2).
EFFORT_COLUMN = "SM_file_lloc_effort"


def recorded_from(release_date: pd.Series, project: pd.Series, issues: pd.DataFrame) -> pd.Series:
    """Per row, the date of its project's first release with any linked issue in the six months before it (any
    `ISSUE_*` count above 0 over the release's files): the start of issue linking, located without the label.
    """
    linked = issues.gt(0).any(axis=1)
    first = release_date.where(linked).groupby(project).min()
    return project.map(first)


class SmartsharkReleaseDefectPrediction(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which source files of a new release of a Java project will need a bug fix within a year, for a project "
            "whose own defect history the model has not seen?"
        ),
        use_case=(
            "At a release, the quality-assurance team of an open-source Java project decides which files to review "
            "or test first, from the code, its static-analysis warnings and its recent changes (the source scores "
            "this by the cost of quality assurance against the cost of defects)."
        ),
        row=(
            "One production Java file in one release of one of 38 Apache projects (279 releases from 2002 to 2016; "
            "test files excluded by the source), measured at the release commit."
        ),
        predicted=(
            "Whether a bug that was already in the file at the release, validated by hand as a bug and linked to the "
            "file, was fixed in the file within a year after the release (3.6% of files); for 16.8% of them the bug was "
            "already reported in Jira at the release."
        ),
        known=(
            "About 3,230 measures of the file at the release: code size, complexity and coupling of its "
            "classes and methods with their spread, syntax-tree counts, static-analysis warnings, and the changes, "
            "authors and refactorings of the six months before; the release year."
        ),
        split=(
            "Whole projects are held out and each fold tests one release of each held-out project, the project's "
            "other releases left out of that fold, so the test data stands for a project whose defect history the "
            "model has never seen, as in the source's own experiment (one release tested at a time)."
        ),
        changes=(
            "We count only bugs fixed within a year of the release, keep the releases whose year closed by 2018 and "
            "not before the project's first release with a linked issue, drop the linked-issue counts (their issue "
            "types and priorities are as Jira held them years later) and constant and duplicated measures, and score "
            "each larger release on its own by the defective files found per line of code read."
        ),
        fit="approximate",
        fit_reason=(
            "The features are what the project has at the release and the label a validated bug present at it, but "
            "the one-year window is ours and the test projects are always unseen ones."
        ),
    )

    # Dataset
    unique_name = "smartshark_release_defect_prediction"
    domain = "technology & internet"
    sources = (
        Source(
            role="publication",
            platform="Other",  # the authors' Zenodo replication kit, the first release of this data
            url="https://doi.org/10.5281/zenodo.5675024",
            license="Apache-2.0",  # Zenodo: "All materials are licensed under the Apache 2.0 License (see LICENSE file)"
            year="2021",
            bibtex="""
                @article{herbold2022problems,
                  title = {Problems with {SZZ} and features: An empirical study of the state of practice of defect prediction data collection},
                  author = {Herbold, Steffen and Trautsch, Alexander and Trautsch, Fabian and Ledel, Benjamin},
                  journal = {Empirical Software Engineering},
                  volume = {27},
                  number = {2},
                  pages = {42},
                  year = {2022},
                  doi = {10.1007/s10664-021-10092-4}
                }
            """,
        ),
    )
    download_description = """
        The release-level archive of the authors' replication kit on Zenodo (doi 10.5281/zenodo.5675024, 616 MB, md5 e81b745db794beecfcabd4e8cff14036); the archive DO_NOT_USE_release-level-data.tar.gz (6M-SZZ labels) is not used, as the authors ask.
        mkdir -p local-data-warehouse/smartshark_release_defect_prediction && cd local-data-warehouse/smartshark_release_defect_prediction
        wget -O release-level-data.tar.gz https://zenodo.org/api/records/5675024/files/release-level-data.tar.gz/content
        wget -O README https://zenodo.org/api/records/5675024/files/README/content
        wget -O LICENSE https://zenodo.org/api/records/5675024/files/LICENSE/content
        wget -O Replication-Notebook.ipynb https://zenodo.org/api/records/5675024/files/Replication-Notebook.ipynb/content
        tar xzf release-level-data.tar.gz   # release-level-data/<project>-<version>{_aggregated.csv,.json,_bug_fixes.json}
    """
    curation_comments = """
        We start with the 398 files `<project>-<version>_aggregated.csv` of release-level-data.tar.gz (the authors' replication kit, IND-JLMIV+R labels), each release dated from its `<project>-<version>.json`: 154,271 file-release rows of 38 projects, 2001-07-14 to 2018-08-17, 4,189 numeric features (the paper says 4,198; the ISSUE block has 63 columns, not 72).

        - Prediction point: the release commit. Static measures are taken on it, change and refactoring counts on the six months before it (Sec. 5.1; the kit's `mynbou` walks back from the release commit), so every feature exists at the release. The kit's issue counts are dropped (below): their issue types and priorities are read years after the release.
        - Target: the source calls a file defective when a bug whose inducing changes all precede the release is fixed after it, however much later (Sec. 4.1). Fixes come late (median 232 days; for releases of 2006-2011, 55% of defective files fixed within a year, 74% within two), so the releases before the 2018-2019 collection lost bugs not yet fixed: 3.5% defective in 2017 and 2.0% in 2018 against 4-9% from 2003 on (LEAK-24). We count a bug when its fix in the file (the file's own fixing commit from `<release>_bug_fixes.json`; the date in the issue column's name, the issue's last fixing commit, where the JSON has none) falls within 365 days of the release, so every release has the same follow-up. The file's own commit labels 31 more rows defective than the issue's date would (4,074 against 4,043 on the 280 releases of the cohort before 2026-12-02). The label is a bug present at the release and fixed within the year, not one found after it: 16.8% of the defective rows' bugs were already reported in Jira at the release.
        - Cohort: dropped are 56 releases whose year closes after 2018-01-01 (35,390 rows; every project was active after that date, Table 3) and 63 whose year closed before their project's first release with a linked issue, any `ISSUE_*` count above 0 over its files (6,493 rows, 29 defective; 50 Apache Commons releases of 2001-2014, 8 of JSPWiki of 2001-2006, 5 of Parquet of 2013-2014): before issues were linked to commits, no fix of theirs could be linked (LEAK-25). The marker reads the issue counts, not the label (curator's choice, 2026-12-02; the counts are dropped as features after the cut); the first linked fix, the earlier marker, read the label. The two agree on all but 17 releases: 8 kept now were cut before (744 rows, none defective: their year closed before the project's first linked fix, in `commons-lang`, `commons-jexl`, `commons-jcs`, `commons-digester` and `giraph`), 9 cut now were kept (1,422 rows, 29 defective, `commons-io`, `commons-validator`, `parquet-mr`, where linked issues appear in the six-month counts up to 9 years after the first linked fix). Left: 112,388 rows, 279 releases of 38 projects, 2002-10-04 to 2016-12-31, 3.6% defective (0% in the 2002-2003 releases, 2.3% to 5.3% by year from 2005).
        - Not split by release date: a bug labels a file in every release from its inducing change to its fix, so 2014, 2015 and 2016 windows trained on all earlier releases give 19%, 8% and 22% of their test positives the same file labelled by the same bug in training (SPLIT-9); the one-year gap that removes it leaves 28%, 36% and 53% of the rows for training (SPLIT-14). The split is by project, the source's cross-project design.
        - Dropped: `file` (the path), the release name, `imports` (imported classes, dropped by the source's notebook too; it names the project's own packages), 440 measures constant on the kept rows and 456 exact copies of an earlier column (annotation, enum and interface aggregates that coincide when a file has at most one such member), and the 63 `ISSUE_<priority>_<type>` counts (25 of them not constant on the kept rows) (linked issues of the six months before the release, by priority and type): they sort the issues by the priority and type Jira held at the 2018-2019 collection, not at the release, and the kit keeps no history, so a retyping after the release reaches them (LEAK-10; curator's choice, 2026-12-03: "This is a leak, so we need to drop them"). 3,230 measures and the release year remain; the year is known at the release (USE-6), though the source does not use it.
        - Ages rounded: `MOSER_age` and `MOSER_weighted_age` (days since the file's first and weighted commit) are kept in whole months and the release date by its year (`release_year`). Release day minus age in days dates each file's birth to the day, which links 81% of rows to the same file in the project's next release, whose change counts fall inside the label window: ROC AUC 0.787 to 0.839, up in 9 of 9 splits (review panel's task gamer, LEAK-10). The rounding does not stop the link: matching on the file's syntax-tree and size profile within the project, with the birth month and a later year, still finds a next-release row for 77% of rows and gains 0.046 (0.788 to 0.834, up in 9 of 9 splits; noise 0.002), since unchanged files keep their profile.
        - Protocol (LEAK-9): a method predicts each row from the training rows and that row's own features. Linking a test row to the same file in a later release of its project (whose change and bug-fix counts cover the months after the release, inside the label window) is no feature step: it gained 0.046 ROC AUC when a fold tested all releases of its held-out projects, and a method that does it is called out and not benchmarked. The split tests one release of each held-out project per fold, so no test row has its file's next release in the test side (the link inside the test side gains -0.008 ± 0.004 ROC AUC over 9 splits; curator's choice, 2026-12-03). The held-out projects' other releases are on neither side of the fold but stay in the shipped table (12,194 to 53,076 rows per split); matching a test row to a later release of its project there on the file's syntax-tree and size profile (66 columns) and adding that row's label gains +0.073 ± 0.018 Popt over 9 splits (8 of 9), on the 40% of test rows that find such a match (22% to 62% per split), more than untuned LightGBM gains over file size under the same metric; the same link to an earlier release gains nothing, and a method that reads them breaks the protocol (curator's choice, 2026-12-13; size restated in the declared metric 2026-12-14).
        - Anomaly: four of the dispersion aggregates compute something other than the statistic their name gives (`mynbou`'s aggregation.py), and all of them are kept as published. The `_gini` columns (214) lie in [-2, 0], the formula without the usual scale: -2 for one value, -1 for two values one of them 0 (`SM_method_numpar_gini`, 9.9% of rows). `_shannon_entropy` (171) sums `p^2 ln p` over all values instead of `p ln p` over the distinct ones, so it is bounded by 1/e (the largest value anywhere is 0.36620) and falls as a file's methods grow in number. `_generalized_entropy` (214) and `_theil` (205) divide by the floored mean instead of the mean: 202 of the 214 generalized-entropy columns hold negative values (1,038,164 cells, down to -1.641), which the named statistic cannot. `SM_method_misei_hoover` reaches 1.1265, outside the Hoover index's [0, 1], because the maintainability index it aggregates is signed. In all seven dispersion statistics 0 is also the "undefined" return (an empty entity list, or a mean of 0), which here reads as a file with no class, enum or annotation of its own, not as perfect equality.
        - Duplicate rows kept: 3,081 rows (2.7%) share all features with an earlier row (3,072 counting the label; 3,086 when the release year is left aside), in 2,227 groups of small files, median 19 logical lines: distinct files of one release, or one file unchanged between releases of a year; all copies stay within a project, none crosses a split. 26 rows in 9 groups hold both labels, a real ambiguity (LEAK-18, LEAK-20); unlike `jm1`, which drops its conflicting copies, they stay: they are distinct files of one release that the measures cannot tell apart, and the grouped split keeps every copy group on one side.
        - Note: size carries most of the signal under ROC AUC, as in the defect literature, and none under the declared Popt. On the 30 shipped splits file size alone (`SM_file_lloc`, largest first) scores a mean ROC AUC within release of 0.834 against 0.811 for untuned LightGBM (200 trees; ahead of size on 3 of 30 splits), and LightGBM tuned on the training projects only ties it (0.8354 against 0.8335, +0.0019 ± 0.0023, ahead on 16 of 30; 0.827 against 0.824 on the 9 splits of 2026-12-01). Under the declared mean Popt within release (the files read by the submitted score per logical line, on the source's release filter) untuned LightGBM scores 0.594, histogram gradient boosting 0.598 and a logistic regression 0.541, while a ranking by file size alone collapses to exactly 0.500, the diagonal, since dividing by the lines undoes it. Read by the probability itself, the key before 2026-12-16, the same three score 0.554, 0.551 and 0.544, file size 0.487 and a random order 0.506: the key is worth +0.040 ± 0.006 Popt to LightGBM (27 of 30 splits), nearly all of its +0.050 ± 0.011 over a random order, since Popt rewards defects found per line read. On all test releases with both classes the same rankers score 0.513, 0.500, 0.566 and 0.586 (untuned LightGBM over file size +0.053 ± 0.005, 29 of 30). File size is not the baseline to clear under the declared metric: the single columns that rank highest, each chosen on the training side, are `MOSER_revisions` (0.565 by the probability) and `MOSER_authors` (0.558 either way), which match the untuned model read by the probability and stay below it under the declared key: LightGBM per line is +0.0289 ± 0.0062 Popt over `MOSER_revisions` (22 of 30 splits), +0.0365 ± 0.0068 over `MOSER_authors` (25 of 30), +0.0367 ± 0.0098 over `MOSER_authors` per line (22 of 30) and +0.0531 ± 0.0067 over a logistic regression per line (27 of 30). What these splits separate under Popt is the model families from the simple orders (untuned LightGBM over file size +0.065 ± 0.003 read by the probability, ahead on 60 of 60 splits) and not tuning: LightGBM with 600 trees minus the same model with 200 is +0.0000 ± 0.0021 Popt over 60 splits read by the probability (ahead on 29 of 60) and 0.599 against 0.602 for the one pair measured per line, where the same pair is +0.0230 ± 0.0014 mean ROC AUC within release (59 of 60). The paired figures above were measured on the stored predictions of both keys, so only the reading order differs; where a Popt figure elsewhere in these notes carries no key, it was measured by the probability, before the key was declared. The task probe, re-run under the declared key on 5 of the 30 splits, agrees: untuned LightGBM 0.598, a selected linear model 0.561, a random forest 0.545, a linear model 0.545, the best single feature chosen per split 0.527 and the class shares 0.517, with no flag raised. 192 of the 279 releases (95,243 rows) pass the filter; a split scores 5 to 11 of its test releases (7.3 on average), 141 releases over the 30 splits. Of the 329 release tests of all releases, 55 held one or two defective files, whose ROC AUC within release spreads with SD 0.122 against 0.067 to 0.085 with five or more; the filter leaves them unscored.
        - Note (CLEAN-1): the `REFACTOR_*` counts are inflated by the collection code, which appends a commit's whole refactoring list once per tracked file that commit touched, so a file's count is its refactorings times the files of the commit (`REFACTOR_move_method` up to 80,465 in six months, a median of 295 on the rows with any refactoring). Kept as published: the true counts need the SmartSHARK database the kit was built from.
        - Note (CLEAN-11): `MOSER_weighted_age` is -1 to -3 months in 213 rows (0.19%), where a commit on the walk back from the release commit is dated after it, although its content is in the release. Kept as published.
        - Note (CLEAN-10): `CHANGE_TYPE_*` is 0 on every row of `tika` and `parquet-mr` although their files changed, so 0 there means not collected; kept, since setting them missing moves untuned LightGBM by -0.0005 ± 0.0021 mean ROC AUC within release (ahead on 16 of 30 splits).
        - Note: 278 release dates for 279 releases, against 398 releases in the kit: the cohort drops 119 releases (56 at the right end, 63 at the left), and `santuario-java-1.0.0` and `santuario-java-1.2` share one release commit date (2010-09-11).
        - Note: better data for `jm1` (NASA MDP, 21 static measures of one C program, 2004), which keeps its verdict; `eclipse_bug_data_zimmermann` is kept for later. SmartSHARK's later database releases cover more projects, but release-level files exist only for these 398 releases.
    """

    # Task
    target = "defect_within_1y"
    problem_type = "binary_classification"
    metric = Metric.stand_in(
        "mean_group_popt",
        original=(
            "the lower and upper bounds of the cost ratio between quality assurance and defects at which a model "
            "saves cost, with the effort in logical lines of code (Herbold et al. 2022, Sec. 5.2, eq. 3), on the test "
            "releases with at least 100 files and five defective files (Sec. 5.9)"
        ),
        reason=(
            "The source scores its models by a cost model with the logical lines a team must read as the effort, "
            "chosen instead of recall, precision, F-measure and MCC (Sec. 5.2); it leaves the cost ratio open as a "
            "range, so no threshold or single cost can be fixed, and its bounds need the file-by-issue matrix. Popt "
            "keeps the source's effort unit and needs no threshold: per test release, the files read by the model's "
            'score per logical line (`rank_by="score_per_effort"`), the area under the share of defective files '
            "found against the share of the release's logical lines read, normalised between the best and the worst "
            "order (Mende and Koschke 2010; Kamei et al. 2013); averaged over the test releases. Only releases with at least 100 files and five defective "
            "files are scored, the source's filter (Sec. 5.9), with two departures from its replication notebook: "
            "it excludes at six defective files (`sum(labels)<6`) where its text says five, and it drops a filtered "
            "release from the training data as well, while here such a release is not scored but all its rows stay "
            "in training. The quality-assurance team ranks the files of "
            "one release, so the score is taken within each release (MET-18). Recall, precision and F1 are computed "
            "only in the source's replication package; the paper reports none of them. Until 2026-12-12 the declared "
            "metric was the mean "
            "ROC AUC within release, under which file size alone (largest first) ranks ahead of untuned LightGBM and "
            "ties tuned LightGBM; under Popt untuned LightGBM beats file size on every one of the 30 splits (curator's "
            "choice, 2026-12-12; measured figures in the size note). The reading order is the submitted score "
            "divided by the file's logical lines, not the score itself (curator's choice, 2026-12-16): the decision "
            "the use case makes is which files to read first under a budget in lines, which is the order the curve "
            "is normalised against, and a submission reads as it stands here, since participants submit class "
            "probabilities. Read by the probability instead, the same models score 0.040 +/- 0.006 Popt lower (27 of "
            "30 splits), nearly all of their margin over a random order, so the score would move with how much size "
            "normalisation a model happens to bake in; the per-line key also orders six untuned families with their "
            "discrimination (Spearman 0.94 against pooled ROC AUC and 0.66 within release, against 0.60 and 0.086), "
            "and a size-only ranking collapses to exactly 0.500 under it, so dividing cannot be gamed further"
        ),
        reference="https://doi.org/10.1007/s10664-021-10092-4",
        params={"min_group_rows": 100, "min_group_positives": 5, "rank_by": "score_per_effort"},
    )
    scoring_columns = (
        ScoringColumn(
            column="release",
            role="group",
            used_by="mean_group_popt",
            description=(
                "the release, `<project>-<version>` as the kit names it (279 releases): the metric computes Popt "
                "within each test release and averages them; never a feature (the project is the split's group)"
            ),
        ),
        ScoringColumn(
            column=EFFORT_COLUMN,
            role="effort",
            used_by="mean_group_popt",
            description=(
                "a copy of `SM_file_lloc`, the file's logical lines of code: the effort of reading the file, which "
                "Popt counts on its x-axis and divides the submitted score by to read the files "
                '(`rank_by="score_per_effort"`); `SM_file_lloc` stays a feature'
            ),
        ),
    )
    grouping = Grouping(
        on="project",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is an Apache project with all its releases. The source's experiment is cross-project: "We then use all data from projects other than the release for training, the data from the release itself for testing" (Herbold et al. 2022, Sec. 5.9), the setting of a team without defect data of its own. Holding out whole projects also keeps every release of a file on one side: a bug labels a file in every release between its inducing change and its fix, so a file's earlier release in training would hand over the label of its later one. Each fold tests one release of each held-out project and leaves the project's other releases out of that fold, as the source tests one release at a time: a file's next release in the same test side would carry change counts from inside the label window. Each row is one prediction, made from that file's measures at its release.
        """,
    )
    split_leaf = "L-PLACE.groups"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the source's experiment is cross-project: a team without defect data of its own predicts its release from
        the releases of other projects (Herbold et al. 2022, Sec. 5.9), so whole projects are held out, one release of
        each tested per fold, and the release dates are not weighed. It cannot test a later release of a project the model knows, nor a later era of all
        projects. The label's rate still moves with the release year (0% in the 2002-2003 releases, 2.3% to 5.3% by
        year from 2005), and the cohort's two cuts are recording cuts, the end of follow-up and the project's first
        release with a linked issue, not a choice of era.
        """,
    )
    splits_comment = """
        Grouped splits on the project, as the source's cross-project experiment (one release tested, all releases of the other projects in training): each fold trains on every release of its training projects and tests one release of each held-out project, chosen per repeat from a fixed shuffle of the project's releases (10 repeats, 30 splits; a project with fewer releases cycles through them); the held-out projects' other releases sit the fold out. Testing all releases of a held-out project together would put each file's next release beside it in the test side, whose change counts fall in the label window. The paper's filter (releases with at least 100 files and five defective files) is applied to scoring only (curator's choice, 2026-12-12): every release stays in the training sides, and the metric leaves the test releases below it out of the mean, as the source scores only those releases. It is the source's rule read on our label, so 192 of the 279 releases pass against 213 on the source's any-later-fix label, and 21 releases the source scored go unscored; the source's further condition, five defective files under both labelings, cannot be applied at all, since we ship one label. A mean 26.8% of a split's test rows lie in test releases the filter scores nothing on.
        Fewer splits than the repeats rule gives (curator's exception, 2026-12-04, confirmed 2026-12-14): the rule asks for 20 repeats (60 splits) at this number of scored units, at any size of the frame. Each repeat draws a new partition of the 38 projects and tests one release of each held-out project, so a repeat varies the projects held out as well as the releases tested; under the source's release filter a split scores 5 to 11 releases, 141 of the 192 eligible releases over the 30 splits (183 of 192 at 60), each scored 1.55 times on average, while six projects hold no release that passes the filter and are tested but never scored. The fact that sets this case apart is the frame's cost (112,388 rows by 3,231 features) together with a measured stability: in 2,000 draws of 10 of the 20 repeats, no pair of rankers more than 0.019 Popt apart (measured with the files read by the probability, the key before 2026-12-16) changed its 60-split order (the largest gap that flipped is 0.0128, a random order against file size, in 0.4% of draws; 2 of 15 pairs flip at all), and the 30 shipped splits give the 60-split order for every pair measured. Ten repeats test 222 of the 279 releases and every release of each project with up to 10 releases (the median project has 5.5); 20 add 48 releases, nearly all from the few projects with more than 10, and re-test the small projects' releases up to 20 times; testing all 279 takes 25 repeats, the largest project's release count.
    """
    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "Each fold tests one release of each held-out project, as the source tests one release at a time, and "
            "leaves the project's other releases out of that fold: testing them together would put a file's next "
            "release in the test side (curator's choice, 2026-12-03). The 10 repeats test up to 10 releases of each "
            "project, a project with fewer cycling through its releases; 57 of the 279 releases (22.6% of the rows) "
            "are never tested, all in projects with more than 10 releases. Of the releases that are tested, the 30 "
            "splits score 141 of the 192 that pass the source's release filter, each 1.55 times on average, and six "
            "projects hold no release that passes it, so they are tested but never scored."
        ),
        "groups_test_groups_few": (
            "A test fold holds 9 to 16 of the 38 projects, as the source's cross-project design holds out whole "
            "projects; the score is computed within each test release over many files, so few test projects are "
            "fine here (the curator, 2026-12-03, accepted 2026-12-12), and the signal across projects is real: the "
            "group probe gives LightGBM 0.801 ± 0.031 ROC AUC on unseen projects against 0.928 on random folds."
        ),
        "splits_dimensions_off_protocol": (
            "30 splits (10 repeats) against the repeats rule's 60 for this number of scored units (curator's "
            "exception, 2026-12-04, confirmed 2026-12-14). Each repeat draws a new partition of the 38 projects "
            "and tests one release of each held-out project; ten test 222 releases and every release of each "
            "project with up to 10, while 20 add 48 releases of the few larger projects and re-test the small "
            "ones' up to 20 times. The fact that sets this case apart is the frame's cost (112,388 rows by 3,231 "
            "features) with a measured stability: in 2,000 draws of 10 of the 20 repeats, no pair of rankers more "
            "than 0.019 Popt apart (read by the probability, the key before 2026-12-16) changed its 60-split "
            "order (the largest gap that flipped is 0.0128, a random "
            "order against file size, in 0.4% of draws; 2 of 15 pairs flip at all), and the 30 shipped splits give "
            "the 60-split order for every pair measured."
        ),
    }
    prepared_raw_files = ("release_level_files.parquet",)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # One table of the 398 per-release CSV files, with each release's date (from its JSON) and each file's
        # earliest bug fix: the file's own fixing commit from `<release>_bug_fixes.json`, for the issues the file's
        # columns after `BUGFIX_count` (named `<issue>_<severity>_<fix date>`) mark; the column date (the issue's
        # last fixing commit) where the JSON has no commit for that file.
        frames = []
        for path in sorted((raw_dir / DATA_DIR).glob("*_aggregated.csv")):
            release = path.name.removesuffix("_aggregated.csv")
            df = pd.read_csv(path, sep=";", low_memory=False)
            bugs_at = df.columns.get_loc("BUGFIX_count")
            issues = df.columns[bugs_at + 1 :]
            fixed = pd.to_datetime([name.rsplit("_", 2)[2] for name in issues]).to_numpy(dtype="datetime64[ns]")
            hit = df[issues].to_numpy() > 0
            first = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
            for j in np.argsort(fixed, kind="stable")[::-1]:  # latest first, so the earliest fix is written last
                first[hit[:, j]] = fixed[j]
            names = np.array([name.rsplit("_", 2)[0] for name in issues])
            per_file = {
                e["file"]: {b["name"]: pd.Timestamp(b["bugfix_commit_date"]) for b in e["bug_fixes"]}
                for e in json.loads((raw_dir / DATA_DIR / f"{release}_bug_fixes.json").read_text())
                if e["bug_fixes"]
            }
            for i in np.flatnonzero(hit.any(axis=1)):
                own = per_file.get(df.at[i, "file"], {})
                dates = [own.get(n, fixed[j]) for j, n in enumerate(names) if hit[i, j]]
                first.iat[i] = min(dates)
            # the JSON ends with `"release_date": "YYYY-MM-DD hh:mm:ss"`; read its tail only (the files hold 4-30 MB)
            with (raw_dir / DATA_DIR / f"{release}.json").open("rb") as fh:
                fh.seek(-300, 2)
                date = re.search(r'"release_date":\s*"([^"]+)"', fh.read().decode()).group(1)
            out = df.iloc[:, : bugs_at + 1].copy()
            out.insert(0, "release", release)
            out.insert(1, "release_date", pd.Timestamp(date))
            out["first_bug_fix"] = first
            frames.append(out)
        pd.concat(frames, ignore_index=True).to_parquet(raw_dir / "release_level_files.parquet")

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_parquet(raw_dir / "release_level_files.parquet")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. The project is the release name without its version (`commons-lang-3.7` -> `commons-lang`).
        df["project"] = df["release"].str.replace(r"-[0-9][^-]*$", "", regex=True)
        # 2. The target: a validated bug in the file at the release, fixed within the horizon after it.
        window_end = df["release_date"] + pd.Timedelta(days=LABEL_HORIZON_DAYS)
        df[self.target] = (df["first_bug_fix"] <= window_end).astype(int)
        # 3. The cohort: the window closes by the end of follow-up, and not before the project's first release with a
        # linked issue (read from the `ISSUE_*` counts, not from the label; LEAK-25).
        start = recorded_from(df["release_date"], df["project"], df.filter(regex="^ISSUE_"))
        df = df[(window_end <= FOLLOW_UP_END) & (window_end >= start)]
        # 4. Identifiers, the source's label columns, the imports list and the `ISSUE_*` counts (priority and type as
        # Jira held them at the 2018-2019 collection, not at the release; LEAK-10) leave; the release name stays as the
        # metric's group and the split's release key, never a feature.
        df = df.drop(columns=["file", "imports", "BUGFIX_count", "first_bug_fix", *df.filter(regex="^ISSUE_").columns])
        df["release"] = df["release"].astype("category")
        # 4b. Ages in whole months and the release by its year, so no row dates a file's birth to the day (LEAK-10).
        for col in ("MOSER_age", "MOSER_weighted_age"):
            df[col] = np.floor(df[col] / DAYS_PER_MONTH).astype(int)
        df.insert(df.columns.get_loc("release_date"), "release_year", df["release_date"].dt.year)
        df = df.drop(columns="release_date")
        # 5. Constant and exact-duplicate measures on the kept rows (CLEAN-5), the first of each copy kept.
        features = [c for c in df.columns if c not in (self.target, "project", "release_year", "release")]
        constant = [c for c in features if df[c].nunique(dropna=False) <= 1]
        kept = [c for c in features if c not in constant]
        values = {c: df[c].to_numpy(dtype=float).tobytes() for c in kept}
        seen: dict[bytes, str] = {}
        copies = [c for c in kept if seen.setdefault(values[c], c) != c]
        df = df.drop(columns=constant + copies)
        # 6. The metric's effort, a copy of the logical lines made after the copy check above (which would drop it).
        df[EFFORT_COLUMN] = df["SM_file_lloc"]
        df["project"] = df["project"].astype("category")
        return decode(df, {self.target: {0: "No", 1: "Yes"}})

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        # The project folds of the grouped default; each test side keeps one release per held-out project, and the
        # project's other releases sit the fold out (neither side), so no test row has its file's next release beside
        # it. Each repeat takes the next release of a fixed shuffle of the project's releases.
        splits, _ = self._cross_validation(df)
        release = df["release"].to_numpy()
        project = df["project"].astype(str).to_numpy()
        rng = np.random.default_rng(self.SPLIT_RANDOM_STATE)
        shuffled = {p: rng.permutation(np.unique(release[project == p])) for p in sorted(set(project))}
        out = {}
        # 10 repeats, not the rule's 20: the curator's exception on the frame's cost and the ranking's stability.
        for repeat, folds in list(splits.items())[:N_REPEATS]:
            tested = np.isin(release, [order[repeat % len(order)] for order in shuffled.values()])
            out[repeat] = {fold: (train, [i for i in test if tested[i]]) for fold, (train, test) in folds.items()}
        return SplitPlan(splits=out, df=df)

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        # The source's label (any later fix) against the one-year label, by release year, and what the cohort keeps.
        year = raw["release_date"].dt.year
        window_end = raw["release_date"] + pd.Timedelta(days=LABEL_HORIZON_DAYS)
        within = raw["first_bug_fix"] <= window_end
        project = raw["release"].str.replace(r"-[0-9][^-]*$", "", regex=True)
        start = recorded_from(raw["release_date"], project, raw.filter(regex="^ISSUE_"))
        kept = (window_end <= FOLLOW_UP_END) & (window_end >= start)
        table = pd.DataFrame(
            {
                "rows": raw.groupby(year).size(),
                "releases": raw.groupby(year)["release"].nunique(),
                "defective, any later fix (source)": (raw["BUGFIX_count"] > 0).groupby(year).mean().round(3),
                "defective, fixed within a year": within.groupby(year).mean().round(3),
                "rows kept": kept.groupby(year).sum(),
                "releases kept": raw.loc[kept, "release"].groupby(year[kept]).nunique(),
                "kept: defective within a year": within[kept].groupby(year[kept]).mean().round(3),
            }
        ).fillna({"releases kept": 0, "kept: defective within a year": "none kept"})
        table.index.name = "release year"
        return [
            Decision(
                "A one-year label window, and the releases followed up for it",
                "The source counts a bug however long after the release it was fixed, so the releases just before "
                "the 2018-2019 collection lose the bugs not yet fixed. Counting fixes within a year gives every "
                "release the same follow-up. Left out: releases whose year closes after 2018-01-01, and releases "
                "whose year closed before the project's first release with a linked issue in its six-month issue "
                "counts (before that, no fix of theirs could be linked).",
                table,
            ),
        ]
