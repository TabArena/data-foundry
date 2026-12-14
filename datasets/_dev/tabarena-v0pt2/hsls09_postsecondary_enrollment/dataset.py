"""Curated dataset definition for `hsls09_postsecondary_enrollment` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
    anonymize_ids,
    decode,
    object_columns,
)

STUDENT_CSV = "hsls_16_student_v1_0.csv"
STUDENT_DTA = "hsls_16_student_v1_0.dta"  # the same file in Stata format; read only for its value labels
TARGET_RAW = "S4EVRATNDCLG"  # S4 B12 "Ever attended college by the end of February 2016"
# The GPA and the credits earned in grades 9, 10 and 11, from the transcripts the study collected in 2013-14: grades
# the school holds at the end of 11th grade (curation notes). Read by name; no other column of that round is read.
GRADES = ("X3TGPA9TH", "X3TGPA10TH", "X3TGPA11TH", "X3TCRED9TH", "X3TCRED10TH", "X3TCRED11TH")
# The year of the first postsecondary start (2016 answer, year only on the public file): read to drop the students who
# started in 2011, before the prediction point (curation notes); no feature.
FIRST_START = "X4PS1START"
STARTED_2011 = 201100
# Whether the 2013 Update recorded the student as taking postsecondary classes on 1 November 2013 (imputed; 1 = yes):
# read to drop the No labels it contradicts (curation notes); no feature.
CLASSES_2013 = "X3CLASSES"
CONTRADICTED_NO = 872
# The grade the student was in during 2011-12 (first follow-up): codes 1 and 2 are 9th and 10th grade
GRADE_2012 = "S2GRD1112"
# The reserve codes of a column without value labels (the birth dates), on integer values only
RESERVE_CODES = (-9, -8, -7, -6, -5, -4, -3, -1)

# The rounds and instruments known by the end of 11th grade (spring 2012), the prediction point: the base year
# (fall 2009: student, parent, math and science teacher, administrator and counselor questionnaires and the
# composites) and the first follow-up (spring 2012: student, parent, administrator and counselor, composites).
# The 2013 Update and transcripts (X3, S3; but the grades above), the second follow-up (X4, S4) and the weights (W*)
# come later or are no features (curation notes).
KNOWN_PREFIXES = ("X1", "S1", "P1", "M1", "N1", "A1", "C1", "X2", "S2", "P2", "A2", "C2")

# Columns of the known rounds that are no property of the student, the family or the school (curation notes).
DATA_COLLECTION_COLUMNS = (
    # the response status flags of the rounds (X3UNIV1 and X4UNIV1, of the later rounds, are not read)
    "X2UNIV1",
    "X2UNIV2A",
    "X2UNIV2B",
    # questionnaire and test status, mode and date, and the teacher-link flags of the data collection
    "X1TESTSTAT",
    "X1TESTDATE",
    "X1SQSTAT",
    "X1SQDATE",
    "X1PQSTAT",
    "X1PQDATE",
    "X1TMQSTAT",
    "X1TMQDATE",
    "X1TMLINK",
    "X1TMCRSLINK",
    "X1TSQSTAT",
    "X1TSQDATE",
    "X1TSLINK",
    "X1TSCRSLINK",
    "X1AQSTAT",
    "X1AQDATE",
    "X1AQDESIGNEE",
    "X1CQSTAT",
    "X1CQDATE",
    "X2TESTSTAT",
    "X2TESTDATE",
    "X2SQSTAT",
    "X2SQDATE",
    "X2PQSTAT",
    "X2PQDATE",
    "X2AQSTAT",
    "X2AQDATE",
    "X2AQDESIGNEE",
    "X2CQSTAT",
    "X2CQDATE",
)


# The parent's religious group (2009, 2012): no school or programme records it, so it is no input (curation notes).
RELIGION = ("P1RELIGGRP", "P2RELIGGRP")


# The answer scales whose codes run in the scale's order (curation notes): one column of each family of columns whose
# codes carry the same words. Every decoded column of these families is an ordered category in code order.
SCALE_FAMILIES = (
    "C1PGIVEUP",  # Strongly agree < Agree < Disagree < Strongly disagree
    "P2BADGRADES",  # the same, capitalised
    "C1CBELIEVE",  # Strongly agree < Agree < Disagree or strongly disagree
    "C1CCARE",  # Strongly agree or agree < Disagree < Strongly disagree
    "A1APATHY",  # Not a problem < Minor problem < Moderate problem < Serious problem
    "A1HEALTH",  # Not a problem < Minor problem < Moderate to serious problem
    "C2PCTAPPS",  # percent bands: 5% or less < ... < 75-100%
    "C1HRSCAREER",  # 5% or less < ... < More than 50%
    "C1HRSJOBSKLL",  # 5% or less < ... < More than 20%
    "M1UNPREPPCT",  # 25% or less < ... < More than 75%
    "A2PCTRECOVERY",  # 5 percent or less < ... < 25 percent or more
    "C24YRCOL",  # Not offered < 5% or less < ... < 25-100%
    "C2COMCOL",  # Not offered < 5% or less < ... < 50-100%
    "C2INDSTD",  # Not offered < 5% or less < More than 5%
    "C2OTHHS",  # Not offered < 5% or less < 6-10% < 11-100%
    "C2PERSISTYR1",  # Less than 25% < ... < 75-100% (< School does not collect this information)
    "X2REPEATG11",  # 0% < ... < 20% or more
    "X2RETURNG11",  # less than 90% < ... < 100%
    "P1ATTEND",  # Never < Once or twice < Three or four times < More than four times
    "S1LATE",  # Never < Rarely < Sometimes < Often
    "S2MATTENTION",  # Never < Less than half of the time < ... < Always
    "S2ABSENT",  # Never < 1-2 times < ... < 10 or more times
    "S2ARRESTED",  # Never < Once or more
    "S2OUTSCHSUSP",  # Never < Once < More than once
    "S2REVIEWPLAN",  # Never < Less than once each school year < ... < More than once each school year
    "C2REVIEWPLAN",  # More than once each school year < Once each school year < Never or less than once
    "S1LANGFRIEND",  # Never < Sometimes < About half the time < Most of the time < Always
    "P1HHTIME",  # All of the time < ... < None of the time
    "P1HWOFTEN",  # Never < Less than once a week < ... < 5 or more days a week
    "A2CYBERBULLY",  # Daily < At least once a week < At least once a month < On occasion < Never happens
    "S1HRACTIVITY",  # Less than 1 hour < ... < 5 or more hours
    "S2MHOMEWRK",  # No time < Less than 1/2 hour < ... < More than 9 hours
    "A2DATADEC",  # No training < Topic of workshop or seminar < ... < Two or more college courses
    "A2HISTREQHS",  # Less than 3 years < 3 to less than 4 years < 4 years
    "A2ENGREQHS",  # Less than 4 years < 4 years
    "A2LANGREQHS",  # Not required < Less than 1 year < ... < 3 or more years
    "A2SCIREQHS",  # Not required < Less than 1 year < ... < 4 years
    "A2ENGREQ4YR",  # Less than < Equal to < More than (< Do not know)
    "S1MYRS",  # One year < Two years < Three years < Four or more years
    "M1HELPAVAIL",  # Poor < Fair < Good < Excellent
    "S2FR2YPUB",  # None of them < ... < All of them (< Don't know)
    "S2AIDTALKPAR",  # None < One to three < Four or more
    "S2NUMJOB",  # None < 1 < 2 < 3 or more
    "S2NUMCHILD",  # None < One or more
    "X2NUMHS",  # 1 High school < ... < 4 High schools
    "P1SAVEDPAY",  # None < $2,000 or less < ... < More than $60,000
    "P2MAXBORROW",  # None < $1 - $500 < ... < More than $35,000 (< Don't know)
    "S2MAXBORROW",  # the same, other spacing
    "X1FAMINCOME",  # family income bands, $15,000 or less < ... < more than $235,000
    "P1INCOMECAT",  # the same bands as the parent's answer
    "P1START",  # Within 3 months after completing HS < ... < More than one year after
    "P2CHOICECLGLV",  # 4 or more years < At least 2 but less than 4 years < Less than 2 years
    "P1EDUEXPECT",  # education expected: Less than high school < ... < Complete Ph.D/M.D/Law (< Don't know)
    "S2EDUEXP",  # the same in the first follow-up's wording
    "P2EDUEXP",  # the same in the parent's first follow-up wording
    "S2EDUASP",  # education wished for, Less than high school completion < ... (< Don't know)
    "S2HIDEG1",  # highest degree a parent completed, as the student reports it (< Don't know)
)
# Levels of these scales that only say the answer is unknown: missing values (CLEAN-10)
UNKNOWN_LEVELS = ("Don't know", "Do not know", "School does not collect this information")


def value_labels(raw_dir: Path) -> dict[str, dict[int, str]]:
    """The codebook's words for each coded column, read from the Stata version of the public-use file."""
    with pd.io.stata.StataReader(raw_dir / STUDENT_DTA) as reader:
        sets = reader.value_labels()
        names = dict(zip(reader._varlist, reader._lbllist, strict=True))
    return {col: {int(code): text for code, text in sets[name].items()} for col, name in names.items() if name in sets}


def _words(labels: dict[int, str]) -> tuple[str, ...]:
    """The words of a column's answer codes (the reserve codes left out), in code order."""
    return tuple(text for code, text in sorted(labels.items()) if code >= 0)


def scale_levels(labels: dict[str, dict[int, str]]) -> dict[str, list[str]]:
    """The levels of every column of a family in `SCALE_FAMILIES`, lowest code first, the unknown levels left out."""
    families = {_words(labels[col]) for col in SCALE_FAMILIES}
    return {
        col: [w for w in _words(mapping) if w not in UNKNOWN_LEVELS]
        for col, mapping in labels.items()
        if _words(mapping) in families
    }


class Hsls09PostsecondaryEnrollment(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a US 11th grader have enrolled in any college or other postsecondary school by February 2016, "
            "about two and a half years after on-time high school graduation?"
        ),
        use_case=(
            "A district or college-access programme screens students at the end of 11th grade, a year before "
            "applications, and offers advising, application and financial-aid help to those unlikely to enrol "
            "(He et al. 2025 study a close outcome, a 3-level status in 2016 (none, 2-year or less, 4-year) on a "
            "low-SES subset, to find intervention targets)."
        ),
        row=(
            "One student of the national cohort of 9th graders of fall 2009 (HSLS:09 public-use file) who answered "
            "the 2016 follow-up; a median of 18 students per school in the task."
        ),
        predicted=(
            "Whether the student reports having attended any college, university or trade school (2-year, 4-year or "
            "less than 2-year) by the end of February 2016; a yes for about four in five."
        ),
        known=(
            "Answers and scores of 9th grade (fall 2009) and of 11th grade (spring to fall 2012, most by June): the "
            "student's and a parent's questionnaires, the algebra test, the 9th-grade math and science teachers, and "
            "the school's administrator and counselor; and the GPA and credits of grades 9 to 11 from the transcript."
        ),
        split=(
            "Whole schools are held out (rebuilt from the school's questionnaire answers), so the test students "
            "stand for students at schools not seen in training; a later cohort is not tested."
        ),
        changes=(
            "We keep only what was known by the end of 11th grade (the grades 9 to 11 included, without zero credits "
            "of missing courses and post-point 11th-grade values), drop the 57 students already in college in 2011, "
            "the 872 No labels the 2013 Update contradicts, the weights, the data-collection flags and the 12 "
            "missing answers, order the answer scales, and rebuild the school."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs include parent, 9th-grade teacher and school questionnaires that a programme would have to "
            "field; a district's records, the grades and a short junior survey (28 columns) score almost as well "
            "(ROC AUC 0.868 against 0.886 for all columns, one build). The cohort is one of 2009, so a model meets "
            "later cohorts the data cannot test, and the public-use file coarsens, suppresses and swaps some answers."
        ),
    )

    # Dataset
    unique_name = "hsls09_postsecondary_enrollment"
    domain = "education"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://nces.ed.gov/surveys/hsls09/hsls09_data.asp",
            license="CC0 1.0 (public domain; data.gov catalogue entry of the study)",
            year="2018",
            bibtex="""
                @misc{nces2018hsls09public,
                  author = {{National Center for Education Statistics}},
                  title = {High School Longitudinal Study of 2009 ({HSLS:09}) Base-Year to Second Follow-Up
                           Public-Use Data File},
                  year = {2018},
                  publisher = {U.S. Department of Education, Institute of Education Sciences},
                  note = {NCES 2018-142. Documentation: Duprey et al., NCES 2018-140},
                  howpublished = {\\url{https://nces.ed.gov/surveys/hsls09/hsls09_data.asp}}
                }
            """,
            files=(STUDENT_CSV, STUDENT_DTA),
        ),
    )
    data_tags = ()
    split_leaf = "L-FORCED.groups"
    time_basis = TimeBasis(
        "ForcedGroupedFromTemporal",
        """
        one cohort (9th grade in fall 2009) predicted at one point, the end of 11th grade; the use case screens
        later cohorts, which cannot be tested, so whole schools are held out as the unit a programme meets new. Not
        tested: a later cohort.
        """,
    )
    download_description = """
        mkdir -p local-data-warehouse/hsls09_postsecondary_enrollment && cd local-data-warehouse/hsls09_postsecondary_enrollment
        wget https://nces.ed.gov/EDAT/Data/Zip/HSLS_2016_v1_0_CSV_Datasets.zip
        wget https://nces.ed.gov/EDAT/Data/Zip/HSLS_2016_v1_0_Stata_Datasets.zip
        unzip HSLS_2016_v1_0_CSV_Datasets.zip hsls_16_student_v1_0.csv
        unzip HSLS_2016_v1_0_Stata_Datasets.zip hsls_16_student_v1_0.dta
    """
    curation_comments = """
        We start with the student file of the HSLS:09 public-use release of 2018 (`hsls_16_student_v1_0.csv`,
        23,503 students, 8,509 columns) and take the words of the codes from its Stata version.

        - Prediction point: the end of 11th grade (spring 2012), when a college-access programme can still advise
          on courses, applications and aid. The base-year (fall 2009) and first follow-up rounds are features:
          student, parent, math and science teacher, administrator and counselor questionnaires and the composites
          built from them (`X1`, `S1`, `P1`, `M1`, `N1`, `A1`, `C1`, `X2`, `S2`, `P2`, `A2`, `C2`). The first
          follow-up's answers came in from spring to fall 2012, most by June (6% to 29% of each instrument later,
          the last in October 2012), all before the outcome window opens in fall 2013. The 2013 Update and the high
          school transcripts (`X3`, `S3`: senior-year plans, applications, graduation) and the 2016 follow-up
          (`X4`, `S4`) come after it and are not read, but for the grades below.
        - Grades 9 to 11 (USE-6): the GPA (`X3TGPA9TH`, `X3TGPA10TH`, `X3TGPA11TH`) and the credits earned
          (`X3TCRED9TH`, `X3TCRED10TH`, `X3TCRED11TH`) of each grade, which the school holds at the end of 11th
          grade; the study recorded them from transcripts in 2013-14 (`GRADES`). Repaired (review issue 7, B): a
          grade whose GPA is "did not attempt" carries 0 credits (514, 1,137 and 1,683 students in grades 9, 10 and
          11; 1,716 in 11th grade before the 57 early starters left), a transcript without a course of that grade,
          not 0 credits a school holds, so these credits are missing; the 11th-grade GPA (113 students) and credits
          of the 264 students in 9th or 10th grade in 2011-12 (`S2GRD1112`) describe a year after the prediction
          point and are missing too. The transcript's PSAT, SAT and ACT scores are suppressed in the public file.
        - Potential leak, kept on purpose: whether a transcript grade is missing records the study's transcript
          collection of 2013-14, after the prediction point (17.3% of the rows miss one of the six, Yes rate 0.546
          against 0.795; the 11th-grade GPA's missing flag alone scores ROC AUC 0.590 after the repair, 0.582
          before; a missing indicator adds nothing: 0.8862 against 0.8866); no earlier source holds the grades
          (review issue 7, B).
        - Target: `S4EVRATNDCLG`, the student's answer to "ever attended college by the end of February 2016"
          (any postsecondary school, from less-than-2-year to 4-year), decoded "No" / "Yes". The 6,168 students who
          did not answer the 2016 follow-up have no target and are dropped; so are the 12 whose answer is missing
          (`X4EVRATNDCLG` imputes them; an imputed label is no observation). 1,505 Yes labels are logical
          inferences (`S4EVRATNDCLG_I`): NCES set them from the student's other answers of the same 2016 interview,
          so they are observations and stay.
        - Dropped as no features: the analysis and replicate weights (`W*`, MET-16: the task is scored per student,
          not as a population estimate), the student id (`STU_ID`; `SCH_ID`, `STRAT_ID`, `PSU` and the NCES school
          ids are suppressed in the public-use file), the response-status flags of the rounds (`X2UNIV*`), the
          questionnaire and test status, mode, date and teacher-link fields of the data collection
          (`DATA_COLLECTION_COLUMNS`), the imputation flags (`*_IM`) and the five multiple-imputation draws of the
          math score, its error and the SES composites (`X1TXMTH1` to `X1TXMTH5` and the like, in both rounds),
          whose point values stay.
        - Reserve codes are missing values (CLEAN-10): the negative codes each column's value labels name, -9
          missing, -8 unit nonresponse (an instrument the student, parent, teacher or school did not answer), -7
          legitimate skip, -6 component not applicable, -5 suppressed in the public-use file, -4 not administered,
          -3 carry-through missing, -1 "don't know" or "did not attempt"; the birth dates, which have no labels,
          take the same integer codes (`RESERVE_CODES`). The standardised scores and scales (SES, math theta, the
          attitude and climate scales) keep their real negative values, some of them exactly -1, -2 or -3. A column
          without a value left is dropped (the suppressed ones), as are constant columns and exact copies of an
          earlier column.
        - Codes the codebook names in words are decoded into the words (CLEAN-12) when every value present has
          a label. The answer scales among them (agree to disagree, how often, hours, percent and money bands,
          education expected; 423 columns) are ordered categories in the codebook's order (CLEAN-14), one column
          of each family of identical code words in `SCALE_FAMILIES`; a level that only says the answer is unknown ("Don't know",
          "School does not collect this information") becomes missing. Sets without an order (race, household
          pattern, goals, plans) and scales with a level that is off the scale but says something ("no parent in
          household", "don't know what this is", "class was not graded", "it is teenager's decision") stay
          unordered categories. Columns without words per value (scores, scales, counts, amounts) stay numbers.
        - Group: the base-year school is suppressed, but every student of a school carries the same answers of the
          school's administrator and counselor (`A1`, `C1`). The students whose school answered at least one of the
          two questionnaires fall into 933 answer patterns, and each pattern equals the answers of a school in the
          public-use school file (`hsls_09_school_v1_0.csv`, not read otherwise; the study sampled 944 schools).
          The students of schools that answered neither questionnaire (152 in the task, at least 15 schools by
          their control, locale and region) share one more group, and 3 keys hold two schools each (their students
          differ in school control, locale or region, or in the 2012 school answers): coarser groups, which cannot
          leak. The 934 groups are anonymised (`school`); 1 to 152 students each, median 18 in the task.
        - Kept as inputs: the student's sex, race and ethnicity (`X1SEX`, `X1RACE`, `X1HISPANIC`, `X1WHITE`,
          `X1BLACK` and their 2012 copies) and the parents' race (`X1PAR1RACE`, `X1PAR2RACE`, `X1MOMRACE`,
          `X1DADRACE` and their 2012 copies). They are known at the prediction point, no law bars them for advising
          outreach (Title VI of the Civil Rights Act was read; the 2023 SFFA ruling concerns admissions), and the
          model does not lean on them: ROC AUC 0.8866 with them, 0.8858 without sex and race, 0.8860 without race
          alone (LightGBM, school-grouped folds, second review round). Race and ethnicity stay by the curator's
          decision (review issue 4, A, 2026-12-01): no law forbids them, and the predictions decide who gets
          advising, application and financial-aid help, where considering them may even make that help fairer.
        - Dropped: the parent's religious group (`P1RELIGGRP`, `P2RELIGGRP`, 2009 and 2012). No school records a
          family's religion and no source of this task uses it, and a programme that targets help would not use it;
          together with sex and race it moved the score by 0.001 (review issue 3, B).
        - Field check (TP-11): He et al. (2025) report ROC AUC 0.856 for their random forest on a 3-level status of
          low-SES students (SMOTE before cross-validation); on our label in SES quintiles 1 and 2 (4,988 rows, before
          the 57 early starters left) the school-grouped out-of-fold ROC AUC is 0.836 (LightGBM, second review
          round), not above theirs: passes.
        - Population: 1,013 students were not juniors in school in spring 2012 (`X2ENROLSTAT`: 366 dropouts, 213
          home-schooled, 136 early graduates, 84 out of scope, 214 of unknown status); they stay, since a broader
          programme reaches them too and the status is an input (scored on the students in school only, ROC AUC is
          0.8849 against 0.8884 on all, before the 57 early starters left; LightGBM, domain practitioner of the
          second review round).
        - Anomaly: the public-use file recodes, suppresses and swaps values between records for disclosure
          avoidance (Duprey et al. 2018, section 6.9), the 2016 items included, at undisclosed rates; the
          restricted-use file is licensed only and is not used.
        - Anomaly: 26% of the cohort did not answer the 2016 follow-up and leave the task; the survey's nonresponse
          weights correct population estimates for it, which a per-student score does not use.
        - Rows: 57 students who first attended a postsecondary school in 2011 (`X4PS1START`), before the
          prediction point, are dropped: their label was known then (review issue 5, B); 206 who started in 2012
          stay, since the public file gives the year only and the start may fall after the point (mostly dual
          enrolment and early graduates, all Yes; the 2012 answers that mark them are far from deciding the label).
        - Rows: 872 students labelled No (20% of the No class) whom the 2013 Update recorded as taking
          postsecondary classes on 1 November 2013 (`X3CLASSES`), inside the label's window, are dropped: their 2016
          answer is a late answer that misses attendance the 2013 Update recorded, and enough rows remain (review
          issue 6, D). That reading fits the 726 with a high-school credential by then; the other 146 had none,
          so their classes may have been dual enrolment, which the 2016 question excludes, and their No may be right
          (put back, they score as ordinary No rows: ROC AUC 0.914 against 0.913). The 2013 record exists only for students who answered the 2013 Update, so the No rows of the
          804 who did not cannot be checked and stay. With the 872, ROC AUC was 0.888, and 0.910 with them left
          out of the test folds only; without them, 0.913 (LightGBM, school-grouped splits).
    """

    accepted_check_warnings = {
        "dataset_pure_feature_value": (
            "C2AVGACTCOMP is the counselor's 2012 answer on the school's average ACT composite, known at the "
            "prediction point; the value 27 covers 11 schools (219 students) and its neighbours 26 and 25 are almost "
            "as pure (99.2%, 96.6% Yes): selective schools send nearly all students to college. The split holds out "
            "whole schools, so the value does not leak across it."
        ),
    }

    # Task
    target = "attended_college_by_2016"
    problem_type = "binary_classification"
    metric = Metric.fallback(
        reason=(
            "No benchmark or competition defines the task. He, Yousefpoori-Naeim, Cui and Cutumisu, BDCC 9(4):99 "
            "(2025), the one ML study of this outcome on HSLS:09 found, reports accuracy, macro precision, recall "
            "and F1 and ROC AUC for five classifiers on a 3-level 2016 status (none, 2-year or less, 4-year) of "
            "5,223 low-SES students; several metrics on another target and population are no deliberate choice "
            "for ours (MET-5, MET-6). NCES reports population percentages, no prediction metric."
        )
    )
    grouping = Grouping(
        on="school",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a base-year school (fall 2009), rebuilt from its administrator's and counselor's answers,
            which every sampled student of the school carries; a median of 18 students per school in the task (about
            25 were sampled). HSLS:09 sampled 944 schools and then students within them (Duprey et al. 2018, section
            2.1), so students of one school share its programmes, peers and neighbourhood. A district or college-access programme uses the model at
            schools that did not contribute training students, so whole schools are held out. Each student is one
            prediction.
        """,
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        header = pd.read_csv(raw_dir / STUDENT_CSV, nrows=0).columns
        usecols = (
            [c for c in header if c.startswith(KNOWN_PREFIXES)]
            + list(GRADES)
            + ["STU_ID", FIRST_START, CLASSES_2013, TARGET_RAW]
        )
        return pd.read_csv(raw_dir / STUDENT_CSV, usecols=usecols, dtype={"STU_ID": str}, low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        labels = value_labels(self.raw_dir)
        df = raw
        # 1. The target: the students' own answer; nonrespondents (-8) and missing answers (-9) leave
        df = df.loc[df[TARGET_RAW].isin([0, 1])]
        #    and the students who first attended a postsecondary school in 2011, whose label was known at the point
        df = df.loc[df[FIRST_START] != STARTED_2011]
        #    and the No labels whom the 2013 Update recorded as taking postsecondary classes on 1 November 2013
        contradicted = (df[TARGET_RAW] == 0) & (df[CLASSES_2013] == 1)
        assert contradicted.sum() == CONTRADICTED_NO, contradicted.sum()
        df = df.loc[~contradicted]
        df = df.rename(columns={TARGET_RAW: self.target})
        df = decode(df, {self.target: {0: "No", 1: "Yes"}})
        # 2. The school: the base-year administrator's and counselor's answers, the same for every student of a
        #    school (curation notes); built from the raw codes before any cleaning step
        school_items = [c for c in df.columns if c.startswith(("A1", "C1")) and (df[c] != -5).any()]
        key = df[school_items].astype(str).agg("|".join, axis=1)  # the raw file has no blank cell
        df = pd.concat([df, anonymize_ids(key).rename("school")], axis=1)
        # 3. Columns that are no features: the id, the data collection, imputation flags and imputation draws, and the
        #    parent's religion, the year of the first postsecondary start and the 2013 classes
        draws = [
            f"{wave}{name}{i}{suffix}"
            for wave in ("X1", "X2")
            for name, suffix in (("TXMTH", ""), ("TXMSEM", ""), ("SES", ""), ("SES", "_U"))
            for i in range(1, 6)
        ]
        flags = [c for c in df.columns if c.endswith("_IM")]
        df = df.drop(columns=["STU_ID", FIRST_START, CLASSES_2013, *DATA_COLLECTION_COLUMNS, *draws, *flags, *RELIGION])
        # 4. Reserve codes are missing values (CLEAN-10): the negative codes of each column's value labels, so the
        #    real negative values of the standardised scores stay; a column without labels takes `RESERVE_CODES`
        features = [c for c in df.columns if c not in (self.target, "school")]
        values = df[features].apply(pd.to_numeric)
        values = values.apply(
            lambda col: col.mask(
                col.isin([k for k in labels[col.name] if k < 0] if labels.get(col.name) else RESERVE_CODES)
            )
        )
        # 4b. The transcript grades (curation notes): 0 credits where the grade's GPA is "did not attempt" mark a
        #     transcript without a course of that grade, so missing; the 11th grade of students in 9th or 10th grade
        #     in 2011-12 was earned after the prediction point, so missing
        for grade in ("9TH", "10TH", "11TH"):
            gpa, cred = values[f"X3TGPA{grade}"], values[f"X3TCRED{grade}"]
            values[f"X3TCRED{grade}"] = cred.mask(gpa.isna() & (cred == 0))
        early = values[GRADE_2012].isin([1, 2])
        values[["X3TGPA11TH", "X3TCRED11TH"]] = values[["X3TGPA11TH", "X3TCRED11TH"]].mask(early, axis=0)
        df = pd.concat([df[[self.target, "school"]], values], axis=1)
        # 5. All-missing (suppressed) and constant columns, then exact copies of an earlier column
        df = df.drop(columns=[c for c in features if df[c].nunique() <= 1])
        features = [c for c in df.columns if c not in (self.target, "school")]
        # (each row's hash includes its index, so a column with the same values in another order is no copy)
        fingerprint = df[features].apply(lambda col: pd.util.hash_pandas_object(col, index=True).sum())
        df = df.drop(columns=fingerprint.index[fingerprint.duplicated()].tolist())
        # 6. Codes with words for every value present are decoded into the words (CLEAN-12); in an answer scale, a
        #    level that only says the answer is unknown becomes missing (CLEAN-10)
        features = [c for c in df.columns if c not in (self.target, "school")]
        scales = scale_levels(labels)
        coded = {}
        for col in features:
            words = {code: text for code, text in labels.get(col, {}).items() if code >= 0}
            present = df[col].dropna().unique()
            if words and all(float(v).is_integer() and int(v) in words for v in present):
                if col in scales:
                    unknown = [code for code, text in words.items() if text in UNKNOWN_LEVELS]
                    df[col] = df[col].mask(df[col].isin(unknown))
                    present = df[col].dropna().unique()
                coded[col] = {code: words[code] for code in sorted({int(v) for v in present})}
        return decode(df, coded)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # the decoded codes are the text columns, the answer scales among them ordered in code order (curation
        # notes); the anonymised school is the group column
        text = [c for c in object_columns(df) if c != self.target]
        scales = scale_levels(value_labels(self.raw_dir))
        return FeatureTypes(categorical=text, ordinal={c: scales[c] for c in text if c in scales})
