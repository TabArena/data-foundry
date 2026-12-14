"""Curated dataset definition for `els2002_bachelors_attainment` (data-foundry v2). Evidence: README.md."""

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
    set_missing,
)

# The codebook's words for each coded column (CLEAN-12), decoded after the reserve codes are missing. The codes
# ascend with each ordered scale, so the codebook's order is the scale's order (`ORDINAL`, CLEAN-14).
CODE_LABELS = {
    "sex": {1: "Male", 2: "Female"},
    "race_ethnicity": {
        1: "Amer. Indian/Alaska Native, non-Hispanic",
        2: "Asian, Hawaii/Pac. Islander,non-Hispanic",
        3: "Black or African American, non-Hispanic",
        4: "Hispanic, no race specified",
        5: "Hispanic, race specified",
        6: "More than one race, non-Hispanic",
        7: "White, non-Hispanic",
    },
    "native_language": {
        1: "English",
        2: "Spanish",
        3: "Other European language",
        4: "West/South Asian language",
        5: "Pacific Asian/Southeast Asian language",
        6: "Other language",
    },
    "generational_status": {
        1: "SM born in Puerto Rico or non-US country",
        2: "SM born in US; mother born in PR/non-US",
        3: "SM and mother both born in US",
    },
    "parents_highest_education": {
        1: "Did not finish high school",
        2: "Graduated from high school or GED",
        3: "Attended 2-year school, no degree",
        4: "Graduated from 2-year school",
        5: "Attended college, no 4-year degree",
        6: "Graduated from college",
        7: "Completed Master's degree or equivalent",
        8: "Completed PhD, MD, other advanced degree",
    },
    "mother_education": {
        1: "Did not finish high school",
        2: "Graduated from high school or GED",
        3: "Attended 2-year school, no degree",
        4: "Graduated from 2-year school",
        5: "Attended college, no 4-year degree",
        6: "Graduated from college",
        7: "Completed Master's degree or equivalent",
        8: "Completed PhD, MD, other advanced degree",
    },
    "father_education": {
        1: "Did not finish high school",
        2: "Graduated from high school or GED",
        3: "Attended 2-year school, no degree",
        4: "Graduated from 2-year school",
        5: "Attended college, no 4-year degree",
        6: "Graduated from college",
        7: "Completed Master's degree or equivalent",
        8: "Completed PhD, MD, other advanced degree",
    },
    "mother_occupation": {
        0: "No job for pay",
        1: "Clerical",
        2: "Craftsperson",
        3: "Farmer, farm manager",
        4: "Homemaker",
        5: "Laborer",
        6: "Manager, administrator",
        7: "Military",
        8: "Operative",
        9: "Professional A",
        10: "Professional B",
        11: "Proprietor, owner",
        12: "Protective service",
        13: "Sales",
        14: "School teacher",
        15: "Service",
        16: "Technical",
    },
    "father_occupation": {
        0: "No job for pay",
        1: "Clerical",
        2: "Craftsperson",
        3: "Farmer, farm manager",
        4: "Homemaker",
        5: "Laborer",
        6: "Manager, administrator",
        7: "Military",
        8: "Operative",
        9: "Professional A",
        10: "Professional B",
        11: "Proprietor, owner",
        12: "Protective service",
        13: "Sales",
        14: "School teacher",
        15: "Service",
        16: "Technical",
    },
    "family_income_2001": {
        1: "None",
        2: "$1,000 or less",
        3: "$1,001-$5,000",
        4: "$5,001-$10,000",
        5: "$10,001-$15,000",
        6: "$15,001-$20,000",
        7: "$20,001-$25,000",
        8: "$25,001-$35,000",
        9: "$35,001-$50,000",
        10: "$50,001-$75,000",
        11: "$75,001-$100,000",
        12: "$100,001-$200,000",
        13: "$200,001 or more",
    },
    "family_composition": {
        1: "Mother and father",
        2: "Mother and male guardian",
        3: "Father and female guardian",
        4: "Two guardians",
        5: "Mother only",
        6: "Father only",
        7: "Female guardian only",
        8: "Male guardian only",
        9: "Lives with student less than half time",
    },
    "siblings_at_home": {
        0: "0 siblings",
        1: "1 sibling",
        2: "2 siblings",
        3: "3 siblings",
        4: "4 siblings",
        5: "5 siblings",
        6: "6 siblings",
        7: "7 or more siblings",
    },
    "hs_gpa_band": {
        0: "0.00 - 1.00",
        1: "1.01 - 1.50",
        2: "1.51 - 2.00",
        3: "2.01 - 2.50",
        4: "2.51 - 3.00",
        5: "3.01 - 3.50",
        6: "3.51 - 4.00",
    },
    "hs_curriculum_concentration": {
        1: "Academic concentrator",
        2: "Occupational concentrator",
        3: "Academic and occupational concentrator",
        4: "Other",
    },
    "highest_math_course": {
        1: "No math course or math course is other",
        2: "Pre-algebra, general or consumer math",
        3: "Algebra I",
        4: "Geometry",
        5: "Algebra II",
        6: "Trigonometry, pre-calculus, or calculus",
    },
    "expected_education_grade10": {
        1: "Less than high school graduation",
        2: "High school graduation or GED only",
        3: "Attend or complete 2-year college/school",
        4: "Attend college, 4-year degree incomplete",
        5: "Graduate from college",
        6: "Obtain Master's degree or equivalent",
        7: "Obtain PhD, MD, or other advanced degree",
    },
    "expected_education_grade12": {
        1: "Less than high school graduation",
        2: "GED or other equivalency only",
        3: "High school graduation only",
        4: "Attend or complete 2-year college/school",
        5: "Attend college, 4-year degree incomplete",
        6: "Graduate from college",
        7: "Obtain Master's degree or equivalent",
        8: "Obtain PhD, MD, or other advanced degree",
    },
    "plans_after_high_school": {
        1: "Don't plan to continue",
        2: "Don't know or planning but unspecified",
        3: "Vocational, technical, or trade school",
        4: "Two-year community college",
        5: "Four-year college or university",
        6: "Early hs grad attending postsec school",
    },
    "school_activities_grade10": {
        0: "0 school-sponsored activities",
        1: "1 school-sponsored activity",
        2: "2 school-sponsored activities",
        3: "3 school-sponsored activities",
        4: "4 school-sponsored activities",
        5: "5 school-sponsored activities",
        6: "6 school-sponsored activities",
        7: "7 school-sponsored activities",
        8: "8 or more school-sponsored activities",
    },
    "school_activities_grade12": {
        0: "0 school-sponsored activities",
        1: "1 school-sponsored activity",
        2: "2 school-sponsored activities",
        3: "3 school-sponsored activities",
        4: "4 school-sponsored activities",
        5: "5 school-sponsored activities",
        6: "6 school-sponsored activities",
        7: "7 school-sponsored activities",
        8: "8 school-sponsored activities",
        9: "9 or more school-sponsored activities",
    },
    "athletics_level_grade10": {
        0: "Did not participate",
        1: "Junior varsity participation",
        2: "Varsity participation",
        3: "Varsity captain",
    },
    "work_hours_grade10": {
        0: "Did not work during 01-02 school year",
        1: "1-5 hours a week",
        2: "6-10 hours a week",
        3: "11-15 hours a week",
        4: "16-20 hours a week",
        5: "21-25 hours a week",
        6: "26-30 hours a week",
        7: "31-35 hours a week",
        8: "36-40 hours a week",
        9: "Over 40 hours a week",
    },
    "work_hours_grade12": {
        0: "Did not work during 03-04 school year",
        1: "1-5 hours a week",
        2: "6-10 hours a week",
        3: "11-15 hours a week",
        4: "16-20 hours a week",
        5: "21-25 hours a week",
        6: "26-30 hours a week",
        7: "31-35 hours a week",
        8: "36-40 hours a week",
        9: "Over 40 hours a week",
    },
    "hs_control": {1: "Public", 2: "Catholic", 3: "Other private"},
    "hs_urbanicity": {1: "Urban", 2: "Suburban", 3: "Rural"},
    "hs_region": {1: "Northeast", 2: "Midwest", 3: "South", 4: "West"},
    "hs_free_lunch_percent": {
        1: "0-5 percent",
        2: "6-10 percent",
        3: "11-20 percent",
        4: "21-30 percent",
        5: "31-50 percent",
        6: "51-75 percent",
        7: "76-100 percent",
    },
    "hs_grade10_enrollment": {
        1: "1-99 students",
        2: "100-199 students",
        3: "200-299 students",
        4: "300-399 students",
        5: "400-549 students",
        6: "550-699 students",
        7: "700 or more students",
    },
    "hs_total_enrollment": {
        1: "1-399 students",
        2: "400-599 students",
        3: "600-799 students",
        4: "800-999 students",
        5: "1,000-1,199 students",
        6: "1,200-1,599 students",
        7: "1,600-1,999 students",
        8: "2,000-2,499 students",
        9: "2,500 or more students",
    },
    "hs_attendance_pattern": {
        1: "BY public - F1 public (transfer)",
        2: "BY public - F1 private (transfer)",
        3: "BY private - F1 private (transfer)",
        4: "BY private - F1 public (transfer)",
        5: "BY public - F1 public (no transfer)",
        6: "BY private - F1 private (no transfer)",
        7: "BY public or private - F1 homeschool stu",
        8: "BY public - F1 early grad",
        9: "BY private - F1 early grad",
        10: "BY public - F1 dropout",
        11: "BY private - F1 dropout",
    },
    "college_sector": {1: "4-year public", 2: "4-year private, not-for-profit", 3: "4-year private, for-profit"},
    "college_entry_timing": {2: "Delayed postsecondary enrollment", 3: "Immediate postsecondary enrollment"},
}

ORDINAL = {
    "generational_status": [
        "SM born in Puerto Rico or non-US country",
        "SM born in US; mother born in PR/non-US",
        "SM and mother both born in US",
    ],
    "parents_highest_education": [
        "Did not finish high school",
        "Graduated from high school or GED",
        "Attended 2-year school, no degree",
        "Graduated from 2-year school",
        "Attended college, no 4-year degree",
        "Graduated from college",
        "Completed Master's degree or equivalent",
        "Completed PhD, MD, other advanced degree",
    ],
    "mother_education": [
        "Did not finish high school",
        "Graduated from high school or GED",
        "Attended 2-year school, no degree",
        "Graduated from 2-year school",
        "Attended college, no 4-year degree",
        "Graduated from college",
        "Completed Master's degree or equivalent",
        "Completed PhD, MD, other advanced degree",
    ],
    "father_education": [
        "Did not finish high school",
        "Graduated from high school or GED",
        "Attended 2-year school, no degree",
        "Graduated from 2-year school",
        "Attended college, no 4-year degree",
        "Graduated from college",
        "Completed Master's degree or equivalent",
        "Completed PhD, MD, other advanced degree",
    ],
    "family_income_2001": [
        "None",
        "$1,000 or less",
        "$1,001-$5,000",
        "$5,001-$10,000",
        "$10,001-$15,000",
        "$15,001-$20,000",
        "$20,001-$25,000",
        "$25,001-$35,000",
        "$35,001-$50,000",
        "$50,001-$75,000",
        "$75,001-$100,000",
        "$100,001-$200,000",
        "$200,001 or more",
    ],
    "siblings_at_home": [
        "0 siblings",
        "1 sibling",
        "2 siblings",
        "3 siblings",
        "4 siblings",
        "5 siblings",
        "6 siblings",
        "7 or more siblings",
    ],
    "hs_gpa_band": [
        "0.00 - 1.00",
        "1.01 - 1.50",
        "1.51 - 2.00",
        "2.01 - 2.50",
        "2.51 - 3.00",
        "3.01 - 3.50",
        "3.51 - 4.00",
    ],
    "highest_math_course": [
        "No math course or math course is other",
        "Pre-algebra, general or consumer math",
        "Algebra I",
        "Geometry",
        "Algebra II",
        "Trigonometry, pre-calculus, or calculus",
    ],
    "expected_education_grade10": [
        "Less than high school graduation",
        "High school graduation or GED only",
        "Attend or complete 2-year college/school",
        "Attend college, 4-year degree incomplete",
        "Graduate from college",
        "Obtain Master's degree or equivalent",
        "Obtain PhD, MD, or other advanced degree",
    ],
    "expected_education_grade12": [
        "Less than high school graduation",
        "GED or other equivalency only",
        "High school graduation only",
        "Attend or complete 2-year college/school",
        "Attend college, 4-year degree incomplete",
        "Graduate from college",
        "Obtain Master's degree or equivalent",
        "Obtain PhD, MD, or other advanced degree",
    ],
    "school_activities_grade10": [
        "0 school-sponsored activities",
        "1 school-sponsored activity",
        "2 school-sponsored activities",
        "3 school-sponsored activities",
        "4 school-sponsored activities",
        "5 school-sponsored activities",
        "6 school-sponsored activities",
        "7 school-sponsored activities",
        "8 or more school-sponsored activities",
    ],
    "school_activities_grade12": [
        "0 school-sponsored activities",
        "1 school-sponsored activity",
        "2 school-sponsored activities",
        "3 school-sponsored activities",
        "4 school-sponsored activities",
        "5 school-sponsored activities",
        "6 school-sponsored activities",
        "7 school-sponsored activities",
        "8 school-sponsored activities",
        "9 or more school-sponsored activities",
    ],
    "athletics_level_grade10": [
        "Did not participate",
        "Junior varsity participation",
        "Varsity participation",
        "Varsity captain",
    ],
    "work_hours_grade10": [
        "Did not work during 01-02 school year",
        "1-5 hours a week",
        "6-10 hours a week",
        "11-15 hours a week",
        "16-20 hours a week",
        "21-25 hours a week",
        "26-30 hours a week",
        "31-35 hours a week",
        "36-40 hours a week",
        "Over 40 hours a week",
    ],
    "work_hours_grade12": [
        "Did not work during 03-04 school year",
        "1-5 hours a week",
        "6-10 hours a week",
        "11-15 hours a week",
        "16-20 hours a week",
        "21-25 hours a week",
        "26-30 hours a week",
        "31-35 hours a week",
        "36-40 hours a week",
        "Over 40 hours a week",
    ],
    "hs_free_lunch_percent": [
        "0-5 percent",
        "6-10 percent",
        "11-20 percent",
        "21-30 percent",
        "31-50 percent",
        "51-75 percent",
        "76-100 percent",
    ],
    "hs_grade10_enrollment": [
        "1-99 students",
        "100-199 students",
        "200-299 students",
        "300-399 students",
        "400-549 students",
        "550-699 students",
        "700 or more students",
    ],
    "hs_total_enrollment": [
        "1-399 students",
        "400-599 students",
        "600-799 students",
        "800-999 students",
        "1,000-1,199 students",
        "1,200-1,599 students",
        "1,600-1,999 students",
        "2,000-2,499 students",
        "2,500 or more students",
    ],
}


def _birth_month_levels() -> list[str]:
    """The levels of the year and month of birth, lowest (oldest) first; the codebook cuts both ends."""
    months = [f"{year}-{month:02d}" for year in range(1983, 1988) for month in range(1, 13)]
    return ["1982 or earlier", *months, "1988 or later"]


BIRTH_MONTH_LEVELS = _birth_month_levels()
# F1DOB_P: YYYYMM; 198300 holds the births of 1980 to 1982 and 198700 those of 1988 and 1989 (codebook).
BIRTH_MONTH_LABELS = {
    198300: "1982 or earlier",
    198700: "1988 or later",
    **{int(level.replace("-", "")): level for level in BIRTH_MONTH_LEVELS[1:-1]},
}

# The source's columns and the names they ship under (codebook labels in the curation notes and the README).
NAMES = {
    # the student and the family, as of the end of high school (2004 composites where NCES updated the 2002 ones)
    "F1SEX": "sex",
    "F1RACE": "race_ethnicity",
    "F1HOMLNG": "native_language",
    "BYGNSTAT": "generational_status",
    "F1DOB_P": "birth_month",
    "F1PARED": "parents_highest_education",
    "F1MOTHED": "mother_education",
    "F1FATHED": "father_education",
    "F1OCCUM": "mother_occupation",
    "F1OCCUF": "father_occupation",
    "BYINCOME": "family_income_2001",
    "F1SES1": "ses_composite",
    "F1FCOMP": "family_composition",
    "BYSIBHOM": "siblings_at_home",
    # the high-school record: transcript, the study's own tests, course taking
    "F1RGPP2": "hs_gpa_band",
    "F1RTRCC": "hs_curriculum_concentration",
    "F1HIMATH": "highest_math_course",
    "BYTXMSTD": "math_score_grade10",
    "BYTXRSTD": "reading_score_grade10",
    "F1TXMSTD": "math_score_grade12",
    "F1EVERDO": "ever_dropped_out",
    # plans, activities and work in high school
    "BYSTEXP": "expected_education_grade10",
    "F1STEXP": "expected_education_grade12",
    "F1PSEPLN": "plans_after_high_school",
    "BYXTRACU": "school_activities_grade10",
    "F1XTRACU": "school_activities_grade12",
    "BYHISPOR": "athletics_level_grade10",
    "BYWRKHRS": "work_hours_grade10",
    "F1WRKHRS": "work_hours_grade12",
    # the high school (2002)
    "BYSCTRL": "hs_control",
    "BYURBAN": "hs_urbanicity",
    "BYREGION": "hs_region",
    "BY10FLP": "hs_free_lunch_percent",
    "BYG10EP": "hs_grade10_enrollment",
    "BYSCENP": "hs_total_enrollment",
    "F1CTLPTN": "hs_attendance_pattern",
    # the entry into the first four-year college, the prediction point
    "F3PS1SEC": "college_sector",
    "F2PS1OUT": "college_out_of_state",
    "F3PSTIMING": "college_entry_timing",
    "F3PS1START": "college_entry_year",
}
# Columns read only to choose the rows, build the target and the high school of the split, and to fill the gaps of
# `F2PS1OUT` (`F3PS1OUT`, the same 0/1 codes; curation notes).
ROW_COLUMNS = ["STU_ID", "F3PS1LVL", "F3ATTAINMENT", "F3ATTAINMENTIM", "F3PS2BA", "F3PS1OUT"]
# The bachelor's counts when it came within 72 months of the first entry (150% of four years, the federal window).
WINDOW_MONTHS = 72

# Codes outside every scale: -1 don't know, -2 refused, -3 item skip, -4 nonrespondent, -5 suppressed, -6 multiple
# response, -7 partial interview, -8 component skip, -9 missing (the codebook's reserve codes, CLEAN-10).
RESERVE_CODES = [-1, -2, -3, -4, -5, -6, -7, -8, -9]
# The three reserve codes the numeric composites use; SES runs to -2.12 and holds -1.0 as a real value.
NUMERIC_RESERVE_CODES = [-4, -8, -9]
NUMERIC = ["ses_composite", "math_score_grade10", "reading_score_grade10", "math_score_grade12", "college_entry_year"]
FLAGS = ["ever_dropped_out", "college_out_of_state"]
# States off a scale (CLEAN-14): no sports programme at the school, and "don't know" how far one will get.
# A birth year without its month (198400, 198500, 198600) fits no level of the month scale.
OFF_SCALE = {
    "athletics_level_grade10": [99],
    "expected_education_grade12": [9],
    "birth_month": [198400, 198500, 198600],
}


class Els2002BachelorsAttainment(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a student who enters a four-year college earn a bachelor's degree within 72 months (six years) of "
            "first entering college?"
        ),
        use_case=(
            "A four-year college's student-success model scores each entering student, to plan advising and "
            "retention support for those least likely to finish (Gándara et al. 2024 name budgeting and student-success "
            "interventions). A national survey cohort stands in for one college's own students."
        ),
        row=(
            "One student of the US Education Longitudinal Study of 2002 (10th graders of 2002) whose first college "
            "was a four-year institution, entered 2003 to 2005 (94% in 2004), answering the 2012 follow-up."
        ),
        predicted=(
            "Whether the student earned a bachelor's degree within 72 months of first entering college, the federal "
            "graduation-rate window (150% of four years), counted from the months to the bachelor's the 2012 "
            "follow-up records."
        ),
        known=(
            "What a college can know at entry: sex, race and ethnicity, language, birth month, parents' education, "
            "occupations and income, the high-school GPA band, courses, the study's math and reading tests, plans, "
            "activities and work in school, the high school's type, size and region, and the college's sector, "
            "state and entry year."
        ),
        split=(
            "Whole high schools are held out, so the test students come from schools not seen in training; a later "
            "entering class, the use case's next year, stays untested."
        ),
        changes=(
            "We keep 40 of the public file's 4,012 columns, the application-type record at college entry, and drop "
            "every later wave; we turn the attainment at the 2012 interview into a degree within 72 months of entry, "
            "so entrants of 2006 and later (not followed that long), those without an entry year and imputed "
            "outcomes are dropped."
        ),
        fit="approximate",
        fit_reason=(
            "A college knows grades, test scores and family facts at admission; here SAT or ACT scores, Pell amounts "
            "and selectivity are suppressed, and full-time status and first-year aid are not used. Plans and activity items "
            "stand in for an application. The label counts a bachelor's from any college (26% of the Yes came after "
            "leaving the first), unlike a college's 150% rate. The next class is untested (2004 cohort)."
        ),
    )

    # Dataset
    unique_name = "els2002_bachelors_attainment"
    domain = "education"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url=(
                "https://ies.ed.gov/use-work/resource-library/data/data-file/"
                "education-longitudinal-study-2002-els2002-postsecondary-transcripts-public-use-data-file"
            ),
            license="CC0 1.0 (US federal government data; data.gov lists the study under cc-zero)",
            year="2015",
            bibtex="""
                @misc{nces2015els2002,
                  author = {{National Center for Education Statistics}},
                  title = {Education Longitudinal Study of 2002 (ELS:2002): Base Year to Third Follow-up with
                           Postsecondary Transcripts, Public-Use Data File},
                  howpublished = {\\url{https://nces.ed.gov/surveys/els2002/avail_data.asp}},
                  note = {NCES 2015-314; public-use file distributed through the NCES DataLab Online Codebook},
                  year = {2015}
                }
            """,
            files=("els_02_12_byf3pststu_v1_0.csv",),
        ),
    )
    download_description = """
        No account is needed; the NCES DataLab Online Codebook serves the public-use files
        (https://nces.ed.gov/datalab/onlinecodebook, ELS:2002-12 including PETS, "Download data files", CSV).
        mkdir -p local-data-warehouse/els2002_bachelors_attainment && cd local-data-warehouse/els2002_bachelors_attainment
        B=https://nces.ed.gov/datalab/files/zip/OnlineCodebook
        wget $B/ELS_2002-12_PETS_v1_0_Student_CSV_Datasets.zip $B/ELS_2002-12_v1_0_CodeBook_RecordFileLayout.zip
        unzip ELS_2002-12_PETS_v1_0_Student_CSV_Datasets.zip
        unzip ELS_2002-12_v1_0_CodeBook_RecordFileLayout.zip -d codebook
    """
    curation_comments = """
        We start with `els_02_12_byf3pststu_v1_0.csv` (16,197 students, 4,012 columns), the student file of the
        ELS:2002 public-use release that holds the base year (2002), the first (2004), second (2006) and third (2012)
        follow-ups and the postsecondary-transcript composites; the codebook `Codebook_ELS_02_12.txt` gives every
        label below.

        - Prediction point: the student's entry into their first four-year college (2003 to 2005; 94% in fall
          2004). Every feature is known by then: the 2002 and 2004 waves (10th and 12th grade), the high-school
          transcript, and the facts of the entry itself (the college's sector, whether it is out of state, the year,
          immediate or delayed entry). The second follow-up (2006, mostly during college) and every third follow-up
          variable but these entry facts are dropped. Whether the college is out of state is read from the second
          follow-up's `F2PS1OUT`, which compares it with the 2004 (or 2002) address; the third follow-up's
          `F3PS1OUT` uses the 2012 address. Gaps of `F2PS1OUT` (mostly 2006 nonresponse or no college recorded in
          2006, a post-entry fact) are filled from `F3PS1OUT`, which the codebook defines on the 2012 address but
          which agrees on all 5,978 kept rows where both exist; 346 filled, 16 missing (review issue 4, B).
        - Rows: third follow-up respondents whose first postsecondary institution was a four-year institution
          (`F3PS1LVL` = 1; 6,820), the population of a four-year college's student-success model (Gándara et al.
          2024 keep "students who attended four-year postsecondary institutions"). Students who reached a four-year
          college only after a two-year one are left out: their prediction point would be the transfer, with a
          college record this file does not carry.
        - Rows: 47 students whose highest education NCES imputed (`F3ATTAINMENTIM` = 1) are dropped: their label is
          a model's guess, not an observation.
        - Rows: entrants of 2003 to 2005 (`F3PS1START`, the year only on the public file), the students the 2012
          interview followed for 72 months after entry. The 80 entrants of 2006 (not followed 72 months), the 300 of
          2007 to 2012 and the 36 without an entry year are dropped. The result: 6,357 students, 3,899 (61.3%) with
          a bachelor's within 72 months; 94% entered in 2004 (review issue 1, B).
        - Rows: 44 students first attended their four-year college in 2003, before their 2004 high-school
          credential (dual or early enrolment); they stay, and their 72 months count from that 2003 entry.
        - Target: a bachelor's degree within 72 months of the first postsecondary entry, the federal graduation-rate
          window (150% of the normal four years), which a college reports for its entering class: `F3PS2BA`
          ("Number of months between PS entry and BA completion") from 0 to 72, shipped as "No"/"Yes" (CLEAN-25).
          `F3PS2BA` is -3 for every student without a bachelor's (`F3ATTAINMENT` 1 to 5), every student with one
          has a value (33 to 100 months). The codebook says `F3PS2BA` is imputed when missing, and its flag `F3PS2BAIM`
          is suppressed (-5) on the public file, so imputed months cannot be identified or removed (the 47 rows with
          an imputed attainment stay dropped). The public file coarsens `F3PS2BA` (each value held by at least 27
          students; the ends coded at 33 and 100): month 73 is pooled into 72 (25 rows) or 74 (30 rows), so the
          72-month cut is exact to about a month (about 25 to 30 rows). The label counts a bachelor's from any
          college: 1,021 of the 3,899 Yes (26%) earned it after leaving the first college, while a college's own
          150% rate counts only its completers (a same-college label: 45.3% Yes, LightGBM ROC AUC 0.683 against
          0.756; domain practitioner of the review). The source's label, a bachelor's or higher by the
          2012 interview (`F3ATTAINMENT` 6 or higher, as Gándara et al. label it), gave a 2003 entrant about nine
          years and a 2005 entrant about seven; 353 of its 4,252 degree holders on these rows (8.3%) finished after
          72 months and are No here. The share with the degree by entry year: 2003 41%, 2004 63%, 2005 26%
          (review issue 1, B).
        - Features (40 of 4,012): the record a four-year college holds at admission or can obtain then, by the actor
          test: demographics and the family (the 2004 composites, which NCES completed from the 2002 ones), the
          transcript's GPA band and curriculum, the highest math course, the study's own 10th- and 12th-grade tests
          in place of the SAT and ACT scores (suppressed on the public file), plans, school activities, athletics
          and work hours, the high school's control, urbanicity, region, free-lunch share and enrollment, and the
          entry facts. The expectation, plans, activities, athletics, work-hours, siblings and generational-status
          items (8 columns) are survey stand-ins for what an application or entering-student survey holds, not a
          record a college holds; dropping the 8 costs 0.002 ROC AUC. The study's attitude scales, time-use and
          parent, teacher and school questionnaires are left out: a college does not hold them. The 2002
          individualized-education-plan flag (`BYIEPFLG`) is left out too: a college does not hold it. Narrower than
          the sibling `hsls09_postsecondary_enrollment` on purpose: the rows are chosen by events at college entry,
          so the actor is the college and its record at entry sets the columns (review issue 2).
        - Features suppressed on the public file are not available: the transcript GPA as a number (`F1RGP`), SAT,
          ACT and PSAT scores, AP counts, credits, the Pell amounts (`F3PELL0405`), the college's selectivity
          (`F2PS1SLC`, `F3PS1SLC`); the restricted-use file holds them. Full-time status (`F2PS1FTP`) and first-year
          aid (`F2PS1AID`, `F2PS1GRT`, `F2PS1LN`) are on the public file but come from the 2006 interview and are
          not used.
        - Dropped as a leak: `F3HS2PS1` (months from high school to college). Where the first college precedes the
          high-school credential, NCES sets it to 0 when the student "ultimately earned a postsecondary credential
          from their first-attended postsecondary school" or still attended it (codebook), so 0 partly encodes the
          outcome. `college_entry_timing` (`F3PSTIMING`) and `college_entry_year` carry the timing without it.
        - Reserve codes (-1 to -9: don't know, refused, legitimate skip, nonrespondent, suppressed, multiple
          response, partial interview, component skip, missing) are missing values (CLEAN-10); in the numeric
          composites only -4, -8 and -9 are codes, since the SES composite runs to -2.12 and holds -1.0 as a value.
          53.5% of the students miss at least one feature, most often siblings at home (17%), 10th-grade work
          hours (16%) and the high school's total enrollment (14%). Off-scale states are missing too: "no sports
          programs at school" (99) in the athletics level and "Don't know" (9) in the 12th-grade expectation.
        - Codes are decoded into the codebook's words (CLEAN-12); scales are ordered categories in the codebook's
          order (education levels, income and enrollment bands, the GPA band, counts cut at an open end, work-hour
          bands, generation since immigration; CLEAN-14); 0/1 flags stay 0/1 categories; the birth month is an
          ordered category, since the codebook pools 1980-1982 and 1988-1989 births at the ends; a birth year
          without its month (5 students) is missing. `hs_attendance_pattern` (`F1CTLPTN`) uses a 2006 recode of the
          spring-2004 status for 5 of the kept students.
        - Race and ethnicity ship as a feature, as in Gándara et al., whose question is the bias of such models
          across racial groups; the use case is a live advising model after admission, not an admissions decision.
          It stays by the curator's decision (review issue 3, A, 2026-12-01), as in the NCES sibling
          `hsls09_postsecondary_enrollment`: no law bars it for advising after entry, and the model decides who gets
          advising and student-success help. On the 72-month label LightGBM scores ROC AUC 0.7576 with it and
          0.7588 without (3 folds x 3 seeds; claim auditor of the review).
        - Not read: the BRR replicate-weight file (variance estimation only), the school file `els_02_12_byf1sch`
          (its public 2002 and 2004 school measures that a college could know are already on the student file as
          the high-school columns), and the institution files `f2inst` and `f3inst` (one row per college attended
          after entry). The design weights are not used: the 2002 sampling does not depend on the outcome, but a row
          needs a 2012 response, which can; the source scores unweighted.
        - High schools: the students come from 733 base-year schools (the school is the first four digits of the
          student id), 1 to 40 kept students each, a median of 7. The split holds whole schools out, as the NCES
          sibling `hsls09_postsecondary_enrollment` does (review issue 2, B); it costs nothing against random
          students (LightGBM ROC AUC 0.740 both, 3 x 3 folds), and the anonymised school (`high_school`) ships only
          as the group of the split.
        - Note: the raw file is ordered by student id, that is by sampling stratum and school, and the degree share
          drifts along it (time probe); it is the sample design's order, not time, and the base class shuffles.
        - Note: against the field, the grouped LightGBM accuracy is 0.719 (majority class 0.613), below Gándara et
          al. 2024's 77% accuracy and 75% support-weighted F1, which are on another label (a bachelor's by 2012)
          and sample (n = 15,244); the score is not above the field.
        - Anomaly: the cohort is the study's 2004 senior cohort plus 2002 sophomores who left school early; 283
          students did not answer the 2002 questionnaire (most of them freshened into the sample in 2004), and 51
          lack the 2002 tests.
    """
    split_leaf = "L-FORCED.groups"
    time_basis = TimeBasis(
        "ForcedGroupedFromTemporal",
        """
        one national cohort, 10th graders of 2002 who entered a four-year college in 2003 to 2005 (94% in 2004) and
        were followed to 2012. The use case scores a college's next entering class, but the entry years are not
        successive classes of one population (the later ones are delayed entrants), and 2003 and 2005 hold under
        400 students, too few for three windows; no later cohort shares the questionnaire (HSLS:09 asks other
        questions). Whole high schools are held out, as in the NCES sibling `hsls09_postsecondary_enrollment`, whose
        students are grouped by school too: the students of one school share its programmes and peers, and an
        entering class brings students of high schools the college has not admitted from. The base-year high school
        is ELS's sampling cluster, a unit the next entering class partly meets new. Grouping does not change the
        score (`dataset check` info `groups_not_clustered`: the school's mean label scores ROC AUC 0.589, grouped and
        random alike); the grouping comes from the use case and the sibling, not from the score. A forward reading
        on 2005, the only forward period (292 rows): LightGBM trained on 2003-04, size-matched to 195 rows, scores
        0.713 ± 0.052 against 0.739 ± 0.038 within 2005, inconclusive. Not tested: a later entering class.
        """,
    )

    # Task
    target = "bachelors_within_72_months"
    problem_type = "binary_classification"
    metric = Metric.fallback(
        reason=(
            "Gándara et al. (AERA Open 2024, Analysis Methods) report accuracy, support-weighted F1 and fairness "
            "gaps (statistical parity, equal opportunity, predictive equality, equalized odds) and fix no threshold "
            "or cost for a decision (MET-6); NCES defines no task, so the fallback ROC AUC."
        )
    )
    splits_comment = """
        Default splits, grouped by base-year high school (`high_school`): whole schools are held out, as in the NCES
        sibling `hsls09_postsecondary_enrollment` (review issue 2, B: the split aligned across the two cohorts, each
        keeping its own inputs). Holding schools out costs nothing against random students (LightGBM ROC AUC 0.740
        both, 3 x 3 folds).
        Gándara et al. split 80:20 at random, stratified by outcome and race, 30 times.
    """
    grouping = Grouping(
        on="high_school",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a base-year high school (2002), the first four digits of the student id (codebook); it
            agrees with the 2004 school (`F1SCH_ID`) for 99.7% of the 5,727 students with a 2004 school (89.8% of
            the rows). ELS:2002 sampled schools and then
            students within them, so the students of one school share its programmes, peers and neighbourhood. 733
            schools, 1 to 40 students each in the task, a median of 7.
            The first college's id is suppressed in the public file, so the high school is the only school key. Each
            student is one prediction.
        """,
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / "els_02_12_byf3pststu_v1_0.csv", usecols=[*NAMES, *ROW_COLUMNS], low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. Rows: first college a four-year institution, observed (not imputed) attainment, entry 2003 to 2005, the
        #    entrants followed 72 months by the 2012 interview (notes).
        df = df.loc[(df["F3PS1LVL"] == 1) & (df["F3ATTAINMENT"] > 0) & (df["F3ATTAINMENTIM"] == 0)]
        df = df.loc[df["F3PS1START"].between(2003, 2005)]
        # 2. Target: a bachelor's within 72 months of the first entry; F3PS2BA is -3 for every student without one
        #    (F3ATTAINMENT 1 to 5), and every student with one has a value.
        within = df["F3PS2BA"].between(0, WINDOW_MONTHS)
        df[self.target] = within.map({False: "No", True: "Yes"})
        # 3. The base-year high school: the first four digits of the six-digit student id (codebook), anonymised.
        df["high_school"] = anonymize_ids(df["STU_ID"] // 100)
        # 3b. Out of state: a reserve code of `F2PS1OUT` (mostly no 2006 interview or no college recorded then, a
        #     post-entry fact) is filled from `F3PS1OUT`, which agrees wherever both exist (notes).
        df["F2PS1OUT"] = df["F2PS1OUT"].where(~df["F2PS1OUT"].isin(RESERVE_CODES), df["F3PS1OUT"])
        df = df.drop(columns=ROW_COLUMNS).rename(columns=NAMES)
        # 4. Reserve codes and off-scale states to missing (CLEAN-10, CLEAN-14).
        coded = [col for col in NAMES.values() if col not in NUMERIC]
        df = set_missing(df, dict.fromkeys(coded, RESERVE_CODES))
        df = set_missing(df, dict.fromkeys(NUMERIC, NUMERIC_RESERVE_CODES))
        df = set_missing(df, OFF_SCALE)
        # 5. Codes into the codebook's words (CLEAN-12); flags stay 0/1.
        df = decode(df, {**CODE_LABELS, "birth_month": BIRTH_MONTH_LABELS})
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=[col for col in CODE_LABELS if col not in ORDINAL] + FLAGS + ["high_school"],
            ordinal={**ORDINAL, "birth_month": BIRTH_MONTH_LEVELS},
        )
