"""Curated dataset definition for `ofsted_school_inspection_outcomes` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from data_foundry.v2 import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    SplitPlan,
    TaskSummary,
    Temporal,
    TemporalSplits,
    decode,
    drop_columns,
)

# The raw files read, one per span of inspections: the one-off file of September 2015 to August 2019 (published by
# 31 January 2020), then for each later academic year the "all inspections - year to date" file that closes it. From
# 2021/22 on the October file closes the year: the August file misses the reports published in September and October
# (more of them inadequate, whose reports take longer). 2019/20 (no inspections after March 2020) and 2020/21 have no
# later file that holds them.
RAW_FILES = (
    "Management_information_-_state-funded_schools_1_September_2015_to_31_August_2019.csv",
    "Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_August_2020.csv",
    "Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Aug_2021.csv",
    "Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2022.csv",
    "Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2023.csv",
    "Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2024.csv",
)
ASSETS = "https://assets.publishing.service.gov.uk/media"
RAW_URLS = (
    f"{ASSETS}/5f6b4b76d3bf7f72337b6ef7/{RAW_FILES[0]}",
    f"{ASSETS}/5f5891b18fa8f51061921e7c/{RAW_FILES[1]}",
    f"{ASSETS}/6141a83c8fa8f503ba3dc8e1/{RAW_FILES[2]}",
    f"{ASSETS}/636b6b8fd3bf7f164de3c9d3/{RAW_FILES[3]}",
    f"{ASSETS}/654cc4d2b9068c000d0e762e/{RAW_FILES[4]}",
    f"{ASSETS}/678f9cd47bb65baf62c2ad68/{RAW_FILES[5]}",
)

# One name per field across the files (the files rename some fields between frameworks and years).
RENAME = {
    "Inspection number": "inspection_number",
    "URN": "urn",
    "Ofsted phase": "ofsted_phase",
    "Type of education": "type_of_education",
    "School open date": "school_open_date",
    "Admissions policy": "admissions_policy",
    "Sixth form": "sixth_form",
    "Designated religious character": "designated_religious_character",
    "Religious ethos": "religious_ethos",
    "Faith grouping": "faith_grouping",
    "Ofsted region": "ofsted_region",
    "Region": "region",
    "Local authority": "local_authority",
    "The income deprivation affecting children index (IDACI) quintile": "idaci_quintile",
    "Total number of pupils": "total_pupils",
    "Inspection type": "inspection_type",
    "Inspection start date": "inspection_start_date",
    "Publication date": "publication_date",
    "Overall effectiveness": "overall_effectiveness",
    "Outcomes for S8 inspections that did not convert": "ungraded_outcome",
    "Outcomes for section 8 inspections": "ungraded_outcome",
    "Outcomes for ungraded and monitoring inspections": "ungraded_outcome",
    "Previous inspection start date": "previous_inspection_start_date",
    "Previous overall effectiveness": "previous_overall_effectiveness",
    "Previous full inspection overall effectiveness": "previous_overall_effectiveness",
    "Previous category of concern": "previous_category_of_concern",
    "Previous effectiveness of leadership and management": "previous_leadership_and_management",
    "Previous early years provision (where applicable)": "previous_early_years_provision",
    "Previous 16 to 19 study programmes (where applicable)": "previous_sixth_form_provision",
    "Previous sixth form provision (where applicable)": "previous_sixth_form_provision",
    "Previous is safeguarding effective?": "previous_safeguarding_effective",
    "Previous safeguarding is effective?": "previous_safeguarding_effective",
    "Does the previous inspection relate to the school in its current form?": "previous_inspection_same_school",
    "Does the previous full inspection relate to the URN of the current school?": "previous_inspection_same_school",
    "School type at time of previous inspection": "school_type_at_previous_inspection",
    "School type at time of previous full inspection": "school_type_at_previous_inspection",
}
KEPT = sorted(set(RENAME.values()))

# The inspection as Ofsted plans it, before the visit. A short (ungraded) inspection of a good school that converts to
# a graded one keeps its planned kind: the conversion happens during the visit, on what the inspectors find.
UNGRADED = "ungraded inspection of a good or outstanding school"
EXEMPT = "inspection of an exempt outstanding school"
PLANNED_KIND = {
    "S5 Inspection": "graded inspection",
    "Academy First Section 5": "first graded inspection of a new academy",
    "Requires Improvement S5 Reinspection Visit 1": "graded reinspection, requires improvement, first",
    "Requires Improvement S5 Reinspection Visit 2": "graded reinspection, requires improvement, second",
    "Requires Improvement S5 Reinspection Visit 3": "graded reinspection, requires improvement, third or later",
    "Requires Improvement S5 Reinspection Visit 4": "graded reinspection, requires improvement, third or later",
    "Special Measures S5 ReInspection": "graded reinspection, special measures",
    "Serious Weaknesses S5 Reinspection": "graded reinspection, serious weaknesses",
    "Exempt School Inspection": EXEMPT,
    "Outstanding Primary School Inspection": EXEMPT,
    "Maintained Academy and School Short inspection": UNGRADED,
    "Section 8 inspection of good and outstanding schools": UNGRADED,
    "Section 8 inspections of good and non-exempt outstanding schools": UNGRADED,
}
# Visits that grade nothing as planned (monitoring of a school in a category, unannounced visits): history only.
VISIT_KIND = {
    "Requires Improvement monitoring Visit": "monitoring visit, requires improvement",
    "Schools into Special Measures Visit": "monitoring visit, special measures",
    "Schools with Serious Weaknesses Visit": "monitoring visit, serious weaknesses",
    "S8 No Formal Designation Visit": "unannounced visit",
    "Section 8 Inspection due to Parental Complaint": "unannounced visit",
}
GRADES = {"1": "Outstanding", "2": "Good", "3": "Requires improvement", "4": "Inadequate"}
GRADE_ORDER = ["Inadequate", "Requires improvement", "Good", "Outstanding"]
GRADE_COLUMNS = [
    "previous_overall_effectiveness",
    "previous_leadership_and_management",
    "previous_early_years_provision",
    "previous_sixth_form_provision",
]
# 0 is not in the codebook (a few previous early-years judgements); read as missing
NOT_JUDGED = ["0", "8", "9", "NULL", "Not judged"]
# Test windows: the school terms of the three newest academic years with an overall grade, newest first.
TERM_STARTS = (
    "2024-05-01",
    "2024-01-01",
    "2023-09-01",
    "2023-05-01",
    "2023-01-01",
    "2022-09-01",
    "2022-05-01",
    "2022-01-01",
    "2021-09-01",
)


def _visit_kind(inspection_type: pd.Series) -> pd.Series:
    kind = inspection_type.map(PLANNED_KIND)
    for prefix, name in VISIT_KIND.items():
        kind = kind.mask(kind.isna() & inspection_type.fillna("").str.startswith(prefix), name)
    return kind


class OfstedSchoolInspectionOutcomes(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will this state-funded school in England come out of its next routine inspection judged 'requires "
            "improvement' or 'inadequate'?"
        ),
        use_case=(
            "Ofsted (the schools inspectorate) ranks the schools due an inspection by the risk of a poor outcome, to "
            "inspect the riskiest first and to choose which get a full graded inspection."
        ),
        row=(
            "One routine inspection of one school, September 2015 to July 2024: a graded inspection, a short ungraded "
            "inspection of a good or outstanding school (which converts to a graded one on concerns), or an "
            "inspection of an exempt outstanding school."
        ),
        predicted=(
            "Whether the school's overall effectiveness after the inspection is 'requires improvement' or "
            "'inadequate'; an inspection that gave no grade keeps the school's good or outstanding grade."
        ),
        known=(
            "The school's type, phase, size, deprivation, faith and area; its previous graded inspection (grades, "
            "date); and its most recent published visit (kind, outcome, date). Not the kind of inspection: the risk "
            "assessment chooses it."
        ),
        split=(
            "The school terms of 2021/22 to 2023/24, each trained on the inspections that started at least two months "
            "before the term and whose reports were published before it began."
        ),
        changes=(
            "We kept routine inspections only (not monitoring or unannounced visits), counted an inspection that gave "
            "no grade as a good outcome, left out the kind of inspection, and added the school's most recent earlier "
            "visit."
        ),
        fit="direct",
        fit_reason=(
            "The rows are the inspections Ofsted held and their outcomes, the features what its risk assessment "
            "holds before a visit, without the performance data it also uses. The grade was retired in September "
            "2024, so the task stands for the years it existed. Exempt outstanding schools were inspected before 2020 "
            "only on risk concerns, so those rows are selected."
        ),
    )

    # Dataset
    unique_name = "ofsted_school_inspection_outcomes"
    domain = "education"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes",
            license="Open Government Licence v3.0",
            year="2015",
            bibtex=r"""
                @misc{ofsted_school_inspections_mi,
                  author = {{Ofsted}},
                  title = {State-funded school inspections and outcomes: management information},
                  year = {2015},
                  howpublished = {\url{https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes}},
                  note = {Official management information; files of September 2015 to August 2019 and of the
                          academic years 2019/20 to 2023/24}
                }
            """,
            files=RAW_FILES,
        ),
    )
    data_tags = ("Spatial",)
    download_description = "\n".join(
        [
            "mkdir -p local-data-warehouse/ofsted_school_inspection_outcomes",
            "cd local-data-warehouse/ofsted_school_inspection_outcomes",
            *(f"wget {url}" for url in RAW_URLS),
        ]
    )
    curation_comments = """
        We start with six CSV files of Ofsted's management information on state-funded school inspections (46,254 rows): the one-off file of all inspections from 1 September 2015 to 31 August 2019 (published by 31 January 2020), and the "all inspections - year to date" file that closes each academic year from 2019/20 to 2023/24.

        - Prediction point: before an inspection, when Ofsted's risk assessment decides which schools to inspect and with which kind of inspection. What the school is (type, phase, size, deprivation, area, faith), its previous graded inspection and the visits published since are known then; the kind of inspection is not (the risk assessment chooses it, see below), nor anything the inspection itself records.
        - Rows: the routine inspections, 40,651 rows: graded inspections, graded reinspections of schools that require improvement or are in special measures or serious weaknesses, first inspections of new academies, inspections of exempt outstanding schools (851), and short ungraded inspections of good or outstanding schools (21,200). Left out: 5,602 monitoring visits of schools in a category and unannounced visits, which grade nothing as planned (the 676 of them the inspectors deemed a graded inspection during the visit go with them, since the deeming follows what they found), used only for the history feature below; one row without an inspection type. The rows are chosen by the kind of inspection planned, never by its outcome.
        - Target: `requires_improvement_or_inadequate`, "Yes" when the overall effectiveness is 3 (requires improvement) or 4 (inadequate), "No" for 1 or 2, and "No" for a short ungraded inspection that did not convert, which keeps the school good or outstanding ("School remains Good", "Yes - improving (good)", and "(Concerns) - S5 Next" or "(Improving) - S5 Next", where the school keeps its grade until the graded inspection that follows, a row of its own), and "No" for an inspection of an exempt outstanding school that the inspectors did not deem graded (144; for all 94 of them with a later inspection, that inspection's previous grade is still the outstanding grade from before the visit). 7,022 Yes (17.3%), falling from 25% in 2015/16 to 10% in 2023/24. The practice for short inspections changed in 2017/18: before, a visit with concerns converted to a graded inspection on the spot (35% of short inspections of good schools in 2015/16, 29% in 2016/17); from then on it mostly ends "(Concerns) - S5 Next" (8% converted in 2017/18, 1-2% from 2018/19), a "No" here, with the grade in the later graded row (at least 1,585 such rows). All test windows fall under the later practice. The framing is the Behavioural Insights Team's inspection-targeting model (2017): "requires improvement" and "inadequate" schools.
        - Short inspections that converted (2,049; 19,151 did not): the conversion happens during the visit on what the inspectors find, so the row takes the grade of the converted inspection; Ofsted's inspection type grouping, which names the conversion, is dropped. Without the non-converted short inspections as "No", the good schools in the data would be those whose visit found concerns (graded rows only: 21,356 rows, 32.9% Yes). The same holds for the exempt-school inspections: 707 were deemed graded during the visit (32.8% Yes), and keeping only those would select by the visit's findings (27.3% Yes with the 144 others).
        - Kind of inspection left out: Ofsted's risk assessment decides which schools get a graded and which a short ungraded inspection ("Schools at greater risk of decline are more likely to receive a graded inspection", Ofsted's risk assessment methodology), so at the prediction point the kind is the decision the model serves, not an input. It is used only to choose the rows. With it LightGBM scores ROC AUC 0.812 over the nine windows, without it 0.715; on the good and outstanding schools the kind alone scores 0.776 (see the decisions). Reinspections of schools that require improvement or are in a category follow from the previous grade and category, which stay.
        - The time span ends in July 2024. Ofsted removed the single-word overall effectiveness judgement for inspections from September 2024 (gov.uk news, "Building a better Ofsted: the response to the Big Listen", 3 September 2024); the 2024/25 file has no overall effectiveness column, and from November 2025 report cards grade other areas on a five-point scale. Under the education inspection framework (2019-2024) an overall grade of 3 or 4 matches "any of the four key judgements 3 or 4" for 99.6% of 11,711 graded inspections, the label the 2024/25 file could give (not used; a question for the curator).
        - Files left out: the 2005-2015 one-off file (section 5 inspections only, no short inspections; grade 3 meant "satisfactory" before September 2012; no deprivation or pupil columns; its grades reach the task as the previous inspection of the first rows); the monthly "latest inspections" and "as at" snapshots (each school's latest inspection, copies of rows we read); the August files of 2021/22 to 2023/24 (the October files hold all their rows and the reports published later); the 2024/25 and 2025/26 files (no overall effectiveness); the monthly files before September 2015 (another framework).
        - Late reports (LEAK-24): the August "year to date" file of a year misses the reports published after 31 August, and the October file of the next autumn holds them (2021/22: 4,640 rows against 3,820). Inadequate outcomes take longest to publish (median 70-82 days from the visit start against 44-55 for the others in 2021/22 to 2023/24), so the August files under-count them; we read the October files. The 2015-2019 file holds every report published by January 2020; 2019/20 ended in March 2020 (COVID-19) and its file holds the reports published by August 2020. No later file holds 2023/24 inspections: 8-16 graded reports a year of 2021/22-2023/24 came out after the October file (latest-inspections file of October 2026), so the newest window misses a few late reports, mostly inadequate ones.
        - Leaks dropped (the same inspection): category of concern, the sub-judgements (quality of education or of teaching, behaviour, personal development, leadership, early years, sixth form, outcomes for pupils), safeguarding, the ungraded outcome, whether a short inspection converted, the inspection type grouping and event type grouping (they say whether it converted or was deemed graded), the end date and the publication date of the inspection (the publication date stays until the split step, which needs it), and the number of warning notices issued in the academic year (2015-2019 only, and it may follow the inspection).
        - Identifiers dropped: web link, URN (used only to find a school's earlier visits), LAESTAB, school name, postcode, inspection number, and the previous inspection's number, URN, LAESTAB and name.
        - Dropped as recorded only part of the time: the multi-academy trust and academy sponsor (from 2020/21), the statutory lowest and highest ages (from 2021/22), the parliamentary constituency (boundaries redrawn in 2024; the local authority and regions stay), the academic year (the date stays), and the previous sub-judgements of one framework only (common inspection framework: teaching, outcomes for pupils, personal development; education inspection framework: quality of education, behaviour, personal development), missing for most rows of the other framework. The previous overall effectiveness, leadership and management, early years, sixth form (16 to 19 study programmes before 2019), safeguarding and category of concern exist under both and stay.
        - History feature (from earlier rows of the files, never a row's own label): `latest_visit_kind`, `latest_visit_outcome` ("graded: Good", "School remains Good (Concerns) - S5 Next", "Taking effective action ...") and `days_since_latest_visit` describe the school's most recently published visit of any kind before the inspection starts, matched by URN with a report published before the start date. The files begin in September 2015, so the feature is present for 2% of the rows of 2015/16, 32% of 2018/19 and 71-78% of 2021/22 to 2023/24 (44% overall); visits before September 2015 and visits under a predecessor URN are not in it.
        - Derived numbers: `days_since_previous_inspection` (the start date less the previous graded inspection's start date; missing for the 1.7% without one) and `years_since_school_opened` (present for 44%: the files record an opening date mostly for academies, which take a new URN and date on conversion, and for new schools).
        - Codes: judgements 1-4 as words, an ordered scale (inadequate lowest); 8 (does not apply), 9 (no judgement), "NULL", "Not judged" and a code 0 the codebook does not list (6 previous early-years judgements) are missing. The deprivation quintile stays a number (quintiles of the pupils' home areas): the 2015-2019 file's notes name IDACI 2015; the later files carry no notes, and their quintile shares change (16-24% in the October 2022 file, 19-21% in October 2024), which fits IDACI 2019 there (not stated by the source). "Unknown" stays a category where the files use it. One exact duplicate row is kept (two inspections the features do not tell apart).
        - Anomaly (Features: Read Later): in the later files the school's characteristics are those of the file's snapshot, as at the end of each year, months after the inspection (one pupil number per school and file). In the 2015-2019 file the pupil numbers and the deprivation quintile are per inspection (2,732 of the 3,171 schools inspected twice there have different pupil numbers), and the local authority is the one the school "currently resides" in.
        - New local authorities: North and West Northamptonshire (from 2021/22) and Cumberland and Westmorland and Furness (from 2022/23) appear only in the test years (71, 215 and 191 rows of 2021/22, 2022/23 and 2023/24); the regions carry the area for them.
        - Selection (Selection Bias): most schools come up for inspection on the statutory cycle, the population the use case ranks. Outstanding schools were exempt from routine inspection from 2012 to 2020 and appear before 2020 only when the risk assessment raised concerns: 851 rows, 27% Yes, all in training sides. The fit stays direct (USE-8).
        - Not in the data: the school performance tables (attainment, progress), the school census (pupil characteristics, attendance) and the parent survey that Ofsted's risk assessment reads; they could be joined by URN from the Department for Education, which would bring the task closer to the deployed model.
    """

    # Task
    target = "requires_improvement_or_inadequate"
    problem_type = "binary_classification"
    metric = Metric.fallback(
        reason=(
            "Ofsted publishes no model or metric. The Behavioural Insights Team's inspection-targeting model "
            "(https://www.bi.team/publications/using-data-science-in-policy/, 2017) reports how many of the 'requires "
            "improvement' and 'inadequate' schools its 10% and 20% riskiest caught (65% and 87%): two values of k, "
            "so no single k fixes the decision (MET-7), and no report of the model's evaluation is public. ROC AUC "
            "scores the ranking at every cut-off."
        )
    )

    # Splits
    splits_comment = """
        Leaf L-ORDER.windows: a dated event log whose use case meets later inspections. Ofsted's risk assessment ranks the schools due an inspection before each term and inspects during it, so a test window is one school term of four calendar months (September-December, January-April, May-August), and nine windows cover the three newest academic years with an overall grade, 2021/22 to 2023/24, newest first (the nine splits an IID split of this size would get). Each window trains on the inspections that started at least two months before it and whose report was published before it. The split step drops the training rows still unpublished at the window start (inadequate reports take longest), and the 2-month gap leaves out the last two months, in which only the fast reports, mostly good outcomes, are out yet (0-10% Yes kept against 7-16% of all rows of those months). The windows hold 1,376 to 2,702 inspections (9.3% to 17.5% Yes), and the training sides 55.7% (September 2021) to 92.2% (May 2024) of the rows. The term length and the refit before each term are our proposal: Ofsted publishes no cadence for its risk assessment. Windows before September 2021 would test on 2020/21 (69 inspections in the COVID-19 pause) or train below half of the rows. All windows fall under the education inspection framework (from September 2019), while the training sides hold the common inspection framework of 2015-2019 too, as a model refit in those years would have.
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(on="inspection_start_date", horizon=4, horizon_unit="months", gap=2, gap_unit="months")

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        frames = []
        for name in RAW_FILES:
            # the 2015-2019 file has a title line above its header; the files are Windows-1252 text
            df = pd.read_csv(
                raw_dir / name, skiprows=1 if "1_September_2015" in name else 0, encoding="cp1252", dtype=str
            )
            df.columns = [c.strip().lstrip("﻿").lstrip("ï»¿") for c in df.columns]
            frames.append(df.assign(source_file=name))
        return pd.concat(frames, ignore_index=True)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        # 1. One name per field across the files (each file uses one variant); everything else is dropped (notes:
        #    leaks, identifiers, fields recorded only part of the time).
        merged = {}
        for source_col, name in RENAME.items():
            if source_col in raw:
                merged[name] = merged[name].fillna(raw[source_col]) if name in merged else raw[source_col]
        df = pd.DataFrame(merged)[KEPT]
        assert df["inspection_number"].is_unique
        for col in ["inspection_start_date", "publication_date", "previous_inspection_start_date", "school_open_date"]:
            df[col] = pd.to_datetime(df[col], format="%d/%m/%Y", errors="coerce")

        # 2. The kind of each visit and the outcome a later inspection can read.
        df["visit_kind"] = _visit_kind(df["inspection_type"])
        grade = df["overall_effectiveness"].map(GRADES)
        df["visit_outcome"] = ("graded: " + grade).where(grade.notna(), df["ungraded_outcome"].str.strip())

        # 3. History: every visit with a published report, by school.
        history = (
            df.loc[
                df["visit_kind"].notna() & df["publication_date"].notna(),
                ["urn", "publication_date", "inspection_start_date", "visit_kind", "visit_outcome"],
            ]
            .rename(
                columns={
                    "publication_date": "latest_visit_published",
                    "inspection_start_date": "latest_visit_start",
                    "visit_kind": "latest_visit_kind",
                    "visit_outcome": "latest_visit_outcome",
                }
            )
            .sort_values(["latest_visit_published", "urn"], kind="stable")
        )

        # 4. Rows: routine inspections, chosen by the kind planned, never by the outcome (notes). An inspection that
        #    gave no grade leaves the school good or outstanding: a short inspection that did not convert, and an
        #    exempt-school inspection the inspectors did not deem graded (95 of them record no outcome at all). The
        #    planned kind itself is not a feature: the risk assessment the task stands for chooses it.
        planned = df["inspection_type"].map(PLANNED_KIND)
        graded = df["overall_effectiveness"].isin(list(GRADES))
        not_converted = (planned == UNGRADED) & ~graded & df["ungraded_outcome"].notna()
        exempt_not_deemed = (planned == EXEMPT) & ~graded
        df = df[planned.notna() & (graded | not_converted | exempt_not_deemed)].copy()
        df[self.target] = np.where(df["overall_effectiveness"].isin(["3", "4"]), "Yes", "No")

        # 5. The school's most recently published visit before this inspection starts (a report published that day
        #    does not count).
        df = df.sort_values(["inspection_start_date", "urn"], kind="stable")
        df = pd.merge_asof(
            df,
            history,
            left_on="inspection_start_date",
            right_on="latest_visit_published",
            by="urn",
            allow_exact_matches=False,
        )
        df["days_since_latest_visit"] = (df["inspection_start_date"] - df["latest_visit_start"]).dt.days

        # 6. Derived numbers.
        df["days_since_previous_inspection"] = (
            df["inspection_start_date"] - df["previous_inspection_start_date"]
        ).dt.days
        opened = (df["inspection_start_date"] - df["school_open_date"]).dt.days / 365.25
        df["years_since_school_opened"] = opened.where(opened >= 0)

        # 7. Codes: "not judged" and "does not apply" are missing; grades as words.
        df = df.replace({"NULL": np.nan})
        for col in [*GRADE_COLUMNS, "previous_safeguarding_effective"]:
            df[col] = df[col].mask(df[col].isin(NOT_JUDGED))
        df = decode(df, dict.fromkeys(GRADE_COLUMNS, GRADES))
        df["previous_category_of_concern"] = df["previous_category_of_concern"].fillna("None")
        df["idaci_quintile"] = pd.to_numeric(df["idaci_quintile"])
        df["total_pupils"] = pd.to_numeric(df["total_pupils"])

        return drop_columns(
            df,
            [
                "inspection_number",
                "urn",
                "inspection_type",
                "overall_effectiveness",
                "ungraded_outcome",
                "latest_visit_published",
                "latest_visit_start",
                "visit_kind",
                "visit_outcome",
                "previous_inspection_start_date",
                "school_open_date",
            ],
        )

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        """Term windows after a 2-month gap; train keeps only the inspections published before the term starts."""
        time_on = self.temporal.on
        windows = TemporalSplits(window=4, unit="months", gap=2, cutoffs=TERM_STARTS).splits(df, time_on)
        published = df["publication_date"].to_numpy()
        splits = {}
        for split, folds in windows.items():
            train, test = folds[0]
            start = np.datetime64(TERM_STARTS[split])
            train = np.asarray(train)
            splits[split] = {0: (train[published[train] < start].tolist(), test)}
        return SplitPlan(splits=splits, df=df.drop(columns=["publication_date"]))

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        del raw, df
        # Measured at the review on the nine term windows (LightGBM, default settings, ROC AUC), before the rows of
        # the exempt-school visits that gave no grade were added (training sides only).
        kind = pd.DataFrame(
            {
                "rows": ["all rows", "good or outstanding before (graded or short inspection due)"],
                "the kind alone": [0.732, 0.776],
                "model without the kind": [0.715, 0.680],
                "model with the kind": [0.812, 0.843],
            }
        ).set_index("rows")
        gap = pd.DataFrame(
            {
                "training side": ["published before the term", "published before the term, 2-month gap"],
                "training rows (mean)": [29_009, 28_890],
                "ROC AUC": [0.8106, 0.8085],
                "log loss": [0.3175, 0.3172],
                "mean prediction (observed 0.128)": [0.107, 0.118],
            }
        ).set_index("training side")
        return [
            Decision(
                "The kind of inspection is not a feature",
                "Ofsted's risk assessment, the decision the task stands for, chooses whether a school gets a graded "
                "or a short ungraded inspection, so the kind does not exist yet at the prediction point. With it the "
                "benchmark would mostly score reading back Ofsted's own choice.",
                kind,
            ),
            Decision(
                "A 2-month gap beside the publication filter",
                "In the two months before a term only the fast reports are published, and fast reports are mostly "
                "good outcomes (0-10% Yes kept against 7-16% of all rows of those months). The gap leaves those "
                "months out; it moves the mean prediction towards the observed rate at no measurable cost.",
                gap,
            ),
        ]

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=[
                "ofsted_phase",
                "type_of_education",
                "admissions_policy",
                "sixth_form",
                "designated_religious_character",
                "religious_ethos",
                "faith_grouping",
                "ofsted_region",
                "region",
                "local_authority",
                "previous_category_of_concern",
                "previous_safeguarding_effective",
                "previous_inspection_same_school",
                "school_type_at_previous_inspection",
                "latest_visit_kind",
                "latest_visit_outcome",
            ],
            ordinal=dict.fromkeys(GRADE_COLUMNS, GRADE_ORDER),
            datetime=["inspection_start_date", "publication_date"],
        )
