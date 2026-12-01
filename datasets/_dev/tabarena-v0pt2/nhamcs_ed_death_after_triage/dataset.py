"""Curated dataset definition for `nhamcs_ed_death_after_triage` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    decode,
    set_missing,
)

# The Stata file of each survey year, as CDC publishes it (the case of the names is CDC's).
FILES = {
    2014: "ed2014-stata.zip",
    2015: "ED2015-stata.zip",
    2016: "ED2016-stata.zip",
    2017: "ed2017-stata.zip",
    2018: "ED2018-stata.zip",
    2019: "ED2019-stata.zip",
    2020: "ed2020-stata.zip",
    2021: "ed2021-stata.zip",
    2022: "ed2022-stata.zip",
}
RFV = ["RFV1", "RFV2", "RFV3", "RFV4", "RFV5"]
# "Does patient have:" chronic conditions, the same 22 boxes in every year 2014-2022 (2012-2013 lack 17 of them); the
# count TOTCHRON counts all 22.
CHRONIC = {
    "ETOHAB": "alcohol_misuse",
    "ALZHD": "dementia",
    "ASTHMA": "asthma",
    "CANCER": "cancer",
    "CEBVD": "cerebrovascular_disease",
    "CKD": "chronic_kidney_disease",
    "COPD": "copd",
    "CHF": "congestive_heart_failure",
    "CAD": "coronary_artery_disease",
    "DEPRN": "depression",
    "DIABTYP0": "diabetes_type_unspecified",
    "DIABTYP1": "diabetes_type_1",
    "DIABTYP2": "diabetes_type_2",
    "ESRD": "end_stage_renal_disease",
    "HPE": "history_of_pulmonary_embolism",
    "EDHIV": "hiv",
    "HYPLIPID": "hyperlipidemia",
    "HTN": "hypertension",
    "OBESITY": "obesity",
    "OSA": "obstructive_sleep_apnea",
    "OSTPRSIS": "osteoporosis",
    "SUBSTAB": "substance_misuse",
}
# The items read: the triage-time items, the outcome items and the filters. Everything else on the visit record is not
# read (curation notes).
TRIAGE_ITEMS = [
    "VMONTH",
    "VDAYR",
    "ARRTIME",
    "AGE",
    "SEX",
    "ETHUN",
    "RACEUN",
    "RESIDNCE",
    "ARREMS",
    "AMBTRANSFER",
    "PAYTYPER",
    "TEMPF",
    "PULSE",
    "RESPR",
    "BPSYS",
    "BPDIAS",
    "POPCT",
    "IMMEDR",
    "PAINSCALE",
    "SEEN72",
    "EPISODE",
    *RFV,
    *CHRONIC,
    "NOCHRON",
    "TOTCHRON",
]
OUTCOME_ITEMS = ["DOA", "DIEDED", "ADMITHOS", "HDSTAT", "TRANOTH", "TRANPSYC"]

# The codebook's words (doc22-ed-508.pdf); the value labels of every year's Stata file agree, 2014-2022, but for the
# wording of two levels (residence 3, payer 3), and 2014 words EPISODE 1/2 differently and leaves SEEN72 -7
# unlabelled; all are taken here in the 2022 form.
YES_NO = {1: "Yes", 2: "No"}
CODE_LABELS = {
    "triage_level": {1: "Immediate", 2: "Emergent", 3: "Urgent", 4: "Semi-urgent", 5: "Nonurgent"},
    "sex": {1: "Female", 2: "Male"},
    "ethnicity": {1: "Hispanic or Latino", 2: "Not Hispanic or Latino"},
    "race": {
        1: "White only",
        2: "Black/African American only",
        3: "Asian only",
        4: "Native Hawaiian/Other Pacific Islander only",
        5: "American Indian/Alaska Native only",
        6: "More than one race reported",
    },
    "residence": {1: "Private residence", 2: "Nursing home", 3: "Homeless/homeless shelter", 4: "Other"},
    "arrived_by_ambulance": YES_NO,
    "ambulance_transfer_from_hospital": {**YES_NO, -7: "Not arrived by ambulance"},
    "expected_payer": {
        1: "Private insurance",
        2: "Medicare",
        3: "Medicaid or CHIP or other state-based program",
        4: "Worker's compensation",
        5: "Self-pay",
        6: "No charge/Charity",
        7: "Other",
    },
    "seen_in_this_ed_last_72h": YES_NO,
    "episode": {1: "Initial visit to this ED", 2: "Follow-up visit to this ED"},
}
# Two reason-for-visit codes the 2018 file uses without a value label, in the words of the Reason for Visit
# Classification tabular list of the 2018-2022 codebooks.
EXTRA_RFV_WORDS = {20152: "Hemorrhagic fevers", 26754: "Stomatitis"}
# Reasons for visit that mean the patient arrives in or near arrest: a zero vital sign is then a value, not "not taken".
ARREST_RFV = [
    "Cardiac arrest",
    "Cardiopulmonary arrest",
    "Respiratory arrest",
    "Unconscious on arrival",
    "Dead on arrival (DOA)",
]
VITALS = ["heart_rate", "respiratory_rate", "systolic_bp", "diastolic_bp", "pulse_oximetry_pct"]
TRIAGE_ORDER = ["Immediate", "Emergent", "Urgent", "Semi-urgent", "Nonurgent"]
CATEGORICAL = [
    "sex",
    "ethnicity",
    "race",
    "residence",
    "arrived_by_ambulance",
    "ambulance_transfer_from_hospital",
    "expected_payer",
    "seen_in_this_ed_last_72h",
    "episode",
    *[f"reason_for_visit_{i}" for i in range(1, 6)],
    *CHRONIC.values(),
]


def _read_year(path: Path) -> tuple[pd.DataFrame, dict[int, str]]:
    """One year's visit file (the .dta inside CDC's zip): the items read, and the words of its reason-for-visit codes
    (the file's own value labels).
    """
    with zipfile.ZipFile(path) as archive:
        (name,) = [n for n in archive.namelist() if n.lower().endswith(".dta")]
        blob = archive.read(name)
    with pd.io.stata.StataReader(io.BytesIO(blob)) as reader:
        value_labels = reader.value_labels()
        label_of = dict(zip(reader._varlist, reader._lbllist, strict=True))
    frame = pd.read_stata(io.BytesIO(blob), convert_categoricals=False, columns=TRIAGE_ITEMS + OUTCOME_ITEMS)
    words = {int(code): label for code, label in value_labels[label_of["RFV1"]].items() if code > 0}
    return frame, words


class NhamcsEdDeathAfterTriage(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a patient who has just been triaged in a US emergency department die in the department or later in "
            "the same hospital, judging from the triage nurse's level and the other triage-time items?"
        ),
        use_case=(
            "Once the triage nurse has assigned the patient's level (1 immediate to 5 nonurgent), a model reads the "
            "same triage-time items and refines the risk of dying, to flag patients the level under-calls for earlier "
            "assessment, as published triage models are compared against the ESI level (Raita et al. 2019)."
        ),
        row=(
            "One visit to a US hospital emergency department sampled by the National Hospital Ambulatory Medical Care "
            "Survey in 2014-2022, with a triage level recorded; visits dead on arrival, admitted visits whose "
            "hospital discharge status is unknown and visits transferred to another hospital are left out."
        ),
        predicted=(
            "Whether the patient died in the emergency department or in this hospital: in the department, or, when "
            "admitted to this hospital, before discharge from it. Patients transferred to another hospital, whose "
            "later death is not recorded, are left out."
        ),
        known=(
            "The triage level, the first vital signs and pain score, up to five reasons for the visit in the "
            "patient's words, age, sex, race and ethnicity, residence, expected payer, arrival by ambulance and from "
            "another hospital, a visit to this department in the last 72 hours, chronic conditions, and the month, "
            "weekday and hour of arrival."
        ),
        split=(
            "Whole survey years are held out, each tested on a model trained on the years before it, so the test "
            "visits stand for later visits to the departments the survey samples."
        ),
        changes=(
            "We keep only visits with a triage level (levels 1-5): visits from departments without nursing triage, "
            "with no triage for the visit, or with the level unknown or blank leave the task. Every item recorded "
            "after triage is left out."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are what the triage desk holds, and the level is the nurse's own estimate. The target is "
            "death in the ED or in this hospital, not death in general: the 3,128 visits transferred to another or a "
            "psychiatric hospital are left out, and patients discharged "
            "home, and their later deaths are not seen. Children and adults are pooled."
        ),
    )

    # Dataset
    unique_name = "nhamcs_ed_death_after_triage"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/stata/",
            license=(
                "US federal government data (public domain); the NCHS data use restrictions of the readme apply: use "
                "for statistical reporting and analysis only, no attempt to identify persons or establishments, no "
                "linkage with individually identifiable data"
            ),
            year="2016",
            bibtex=r"""
                @misc{nchs2016nhamcsed,
                  author       = {{Centers for Disease Control and Prevention, National Center for Health Statistics}},
                  title        = {{National Hospital Ambulatory Medical Care Survey: Emergency Department Public Use
                                  Data Files, 2014-2022}},
                  year         = {2016},
                  howpublished = {\url{https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHAMCS/}},
                  note         = {One file per survey year, with its documentation (for 2022:
                                  \url{https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/doc22-ed-508.pdf})}
                }
            """,
            files=("*-stata.zip",),
        ),
    )
    download_description = """
        We download CDC's Stata version of the NHAMCS emergency department file for each survey year 2014-2022 (nine
        zip files, 25 MB), with the 2022 readme (the data use restrictions) and codebook. The SHA-256 of each file as
        downloaded on 2026-11-30:

        ea5d226415c5c9b8e10a8fd03fa44d99cba00345ef94004e4ec60058f58ad7e5  ed2014-stata.zip
        e6022e0811ccc4d9bb1196f60c9f467f8baa1032989822cc8ba24c693eec1184  ED2015-stata.zip
        537832e04aaad5949f38bbb0492e45041ba5fbdc716b4a416cb55e79f327f655  ED2016-stata.zip
        1c2ef8fb29e24d6e7ce2c455c830e9fa994e335dba139df30ff11bbfdb6162a4  ed2017-stata.zip
        78cbde244c3ec6e1f9d41853b027df12a40ccac75a7fdb5ed3c45a865750f132  ED2018-stata.zip
        1c62f4f240390b9f73bf32bce2b65ec662e98db13d81bfe5aaa5192a148aae9f  ED2019-stata.zip
        1c9de2ddd3e3ada0fa1b9faafeac6471f5f27b4e614908636d4eaff511d93a1b  ed2020-stata.zip
        d1e33d8189077b6ad3271068f9765dd96c3affbfe628f2079611326968623e47  ed2021-stata.zip
        aa32e635ef9564b1c8e03cea16c87ec2ed02e9a928d22a257df18100a38ad683  ed2022-stata.zip
        5cc1269b3dd4b8aa77cfac6e5c7d22da442956cc2032739743a4067aa2b1d7cc  readme2022.txt

        mkdir -p local-data-warehouse/nhamcs_ed_death_after_triage && cd local-data-warehouse/nhamcs_ed_death_after_triage
        B=https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS
        for f in ed2014 ED2015 ED2016 ed2017 ED2018 ED2019 ed2020 ed2021 ed2022; do
          curl -sSfO "$B/stata/$f-stata.zip"
        done
        curl -sSfO "$B/readme2022.txt" && curl -sSfO "$B/doc22-ed-508.pdf"
        sha256sum *-stata.zip readme2022.txt
    """
    curation_comments = """
        We start with CDC's Stata files of the NHAMCS emergency department survey, one per year 2014-2022 (the
        visit records of each year's sampled departments; codebook doc22-ed-508.pdf and those of earlier years).

        - Prediction point: triage. The nurse has recorded the first vital signs, the pain score, the reasons for the
          visit and the triage level ("Immediacy with which patient should be seen", IMMEDR). The level stays an
          input: it is the nurse's own estimate, made before the outcome, and the task refines it (USE-6).
        - Target `died`: "Died in ED" (DIEDED), or, for a patient admitted to this hospital, a hospital discharge
          status of dead (HDSTAT 2): 408 deaths among the 112,603 task rows (138 died in the department, 271 in
          hospital; one 2016 visit is coded both). Deaths per year 45, 43, 39, 30, 45, 43, 47, 57 and 59 (2014-2022): 0.27% of
          the 2014 rows, 0.59% of the 2022 rows, rising through the pandemic years.
        - The target is death in the ED or in this hospital, not death in general (USE-5, fit approximate): hospital
          status is abstracted only for patients admitted to this hospital, so a patient transferred out has no
          recorded outcome after the transfer. The 2,066 task visits transferred to a non-psychiatric hospital
          (TRANOTH) and the 1,066 transferred to a psychiatric hospital (TRANPSYC), 3,128 in all (4 coded both, none
          died in the department), are left out as outcome unknown, like the admitted visits of unknown status
          (curator's decision, 2026-11-30: one rule for every unknown death; a transfer soon after arrival leaves the
          department's care, and keeping them as alive mislabels the sickest; over 100,000 rows remain). They are
          mostly levels 2-3 (1,197 and 1,492). Deaths after a discharge home are not seen.
        - Left out as outside the task: visits dead on arrival (DOA), whose outcome precedes triage, and admitted
          visits whose discharge status is unknown or blank (HDSTAT -8, -9), whose target is not known: 51 and 917
          visits of the 167,945 of 2014-2022.
        - Visits without a triage level leave the task (USE-7): IMMEDR 0 ("no triage" for the visit in a department
          that triages), 7 (a department without nursing triage), -8 unknown and -9 blank. The level is the input the
          task corrects, and "Since 2012, this item is NOT imputed" (2022 codebook). This drops 51,246 visits (31% of
          the visits left after the two filters above) and 226 of their 634 deaths: IMMEDR -8 34,267 visits (125
          deaths), 7 7,010 (30), -9 5,417 (50), 0 4,552 (21). 115,731 visits and 408 deaths remained before the
          transfers left; 112,603 visits and 408 deaths remain. Model numbers below were measured on the 115,731 visits
          unless a bullet says otherwise.
        - Years: 2014-2022. 2012 and 2013 lack 17 of the 22 chronic-condition boxes and the fourth and fifth reasons
          for visit; before 2012 the level was imputed.
        - Not read, as recorded after triage (LEAK-10, USE-3): waiting time and length of visit, diagnostic services,
          imaging, procedures, medications, providers seen, vitals after triage, diagnoses and the injury items coded
          from them (INJURY, INJPOISAD, INJURY72, INTENT15, CAUSE1-3), every disposition, the admission unit, the
          hospital stay and discharge diagnoses, boarding and observation times.
        - Not read, as no property of the patient at triage: the survey design and weights (CSTRATM, CPSUM, PATWT,
          EDWT), the imputation flags, the imputed race and ethnicity (we ship the unimputed ones, missing where
          blank), the age recode, the hospital and patient codes ("Hospital codes are randomly assigned each year",
          so a code names no hospital across years), and the hospital's ED questionnaire (electronic records, boarding,
          ambulance diversion and the like).
        - Reasons for visit: up to five per visit, in the patient's words, coded by NCHS's Reason for Visit
          Classification; decoded into the words of the value labels the Stata files carry (the same words for a
          code in every year). Cardiac arrest (5837.0), cardiopulmonary arrest (5839.0) and unconscious on arrival
          (5840.0) are reasons known at triage and stay inputs: they are what the patient arrives with, not the
          criterion of the label (87 of the 105 cardiac-arrest visits died, 72 of the 810 unconscious ones), so no
          circular feature (LEAK-4, SEL-5). With respiratory arrest and the one "dead on arrival" reason of a visit
          not coded DOA, 903 visits hold 144 of the 408 deaths (35%): the task is partly to recognise them.
          The task is more than the level and these reasons (TP-4; untuned logistic regression against each level's
          training death rate, the five test years 2018-2022, measured after the transfers left): log loss 22-33%
          below the level's rates, ROC AUC 0.94-0.98 against 0.84-0.90, ROC AUC within levels 1-3 0.78-0.99
          (logistic regression and LightGBM); with the 903 visits left out, 15-25% and 0.92-0.97 against 0.76-0.86.
          Untuned LightGBM gains less (9-25%, and on rare positives without the 903 visits loses on one year).
        - 2018 uses two codes without a value label in its file (20152, 26754): taken in the words of the 2018-2022
          codebooks' tabular list (hemorrhagic fevers, stomatitis).
        - Codes that mean unknown become missing (-9 blank, -8 unknown, -7 not applicable for the 72-hour item). A heart
          rate of 998 ("DOPP or DOPPLER", 79 task visits) and a diastolic pressure of 998 ("P, Palp, DOP or DOPPLER",
          30) are a way of measuring, not a value, and become missing too. Zeros of heart rate (20), systolic
          pressure (8) and oximetry (64) are in the codebook's reported ranges, but a zero vital sign is a value only for
          a patient in or near arrest: it stays at level Immediate or with one of the arrest reasons for visit below,
          and otherwise becomes missing, "not taken" written as 0 (55 oximetry, 10 heart-rate, 14 respiratory-rate and
          5 diastolic zeros, none of them a death; mostly levels 2-5 with a normal heart rate and blood pressure, and a
          2018 run of young psychiatric visits with heart rate, respiratory rate and oximetry all 0). Every death with
          a zero vital sign is level Immediate or has an arrest reason. Arrest is usually shown by missing vital signs,
          not zeros (of the 903 arrest visits, 92 have no oximetry, 6 a zero). Vital signs typed into the wrong field
          become missing: a respiratory rate above 90 (166 visits, 92-150, mostly with a normal oximetry: the
          oximetry typed into the rate) and an oximetry of 1-49 equal to the respiratory rate (79 visits: the rate
          typed twice). When the whole chronic-condition item is blank (NOCHRON 2, 840 visits) the 22 boxes become
          missing, not "no".
          Temperature carries an implied decimal (84.0-109.9 F kept as recorded); the arrival time HHMM becomes hours
          after midnight. Age is top-coded at 94 by NCHS (259 visits).
        - Chronic conditions: the 22 "Does patient have" boxes and their count. SUBSTAB (substance abuse or
          dependence) is read as `substance_misuse` (8,198 task visits, 6-9% a year, 27 deaths): left out, the count
          exceeded the boxes by one on exactly those visits. The boxes are abstracted by Census field representatives
          from the visit record, not only the triage form, so whether they are held at triage in this form is not
          certain (LEAK-10), and "none" is recorded for 33% of the deaths in the department and 8% of the deaths in
          hospital (LEAK-13). Measured on the four test years (untuned logistic regression and LightGBM, three seeds),
          the block changes log loss by 2% or less and ROC AUC by 0.007 or less, often in favour of dropping it, and
          its gain does not follow the documentation: the deaths in the department are ranked no better with it. The
          "none" share follows the length of the visit (33% of the deaths in the department with or without an
          arrest reason, 34.5% of the arrest survivors). Kept, with the drop for the curator (review).
        - Class-dependent recording (record marker `Class-dependent Recording`): the first vital signs are missing
          more often for the deaths (each vital 19-21% of the deaths against 3-9% of the survivors, temperature 30%
          against 4%, the pain score 54% against 23%); the missing values alone give ROC AUC 0.66. Kept as recorded,
          not harmonised: a patient arriving in arrest is resuscitated before any vital sign is taken, and the triage
          desk meets the same blanks; adding counts of missing values to an untuned model changes nothing (ROC AUC
          0.9327 against 0.9323).
        - Feature drift: a case-mix step in 2020. Most chronic boxes are filled more often from 2020 (hypertension
          25% of the visits to 29.5%, depression 11% to 14.6%, hyperlipidemia 9.6% to 13.2%; the mean count 1.19 to
          1.48), level Emergent rises from 9.8% to 15.6% of the visits and self-pay falls from 10.9% to 5.1% (2022);
          obesity, sleep apnoea, chronic kidney disease, end-stage renal disease and a past pulmonary embolism grow
          further in the newest years (obesity 5.1% of the 2014-2021 rows, 8.5% of 2022; the box read "Obesity" in
          2014 and "Obesity (BMI >=30)" in 2022). Kept as the deployed model meets it.
        - Note: the task probe on log loss, the declared metric, flags `no_spread` (four windows, untuned: logistic
          regression 0.0202, the triage level alone 0.0245, LightGBM 0.0282, random forest 0.0282, the class share
          0.0306): the untuned tree models overfit the rare deaths, which a tuned model avoids; the logistic regression
          beats the class share on every window.
        - Children (25,283 visits, 10 deaths) and adults are pooled, as the triage scale is.
        - 19 rows repeat another row exactly, 38 rows share all features with another; kept as natural (distinct
          visits with the same coarse values, mostly young nonurgent visits with items blank).
    """

    # Task
    target = "died"
    problem_type = "binary_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "NCHS publishes national estimates, not a prediction task. Raita et al. 2019 (Crit Care 23:64), the "
            "triage-model paper on NHAMCS, report the ROC AUC with net benefit (decision curves) and counts of under- "
            "and over-triage, several criteria (MET-5), so no source fixes one metric; the original is their ROC AUC, "
            "also the binary fallback. Log loss is declared from context: the task refines a risk the nurse's level "
            "already sets, so what counts is whether a model's probability beats each level's own death rate, which "
            "log loss scores and a ranking does not (TP-4 is measured on it: 22-33% below the level's rates); the "
            "pooled ROC AUC (0.94-0.98) is carried by level 1 and the 903 arrest and unconscious visits, which hold "
            "35% of the deaths. Log loss, a strictly proper rule, scores calibration and discrimination together "
            "(MET-1, MET-8), as on heart_disease and gusto_i_mi_mortality. Unweighted: the survey weights produce "
            "national estimates, and the triage desk scores the patient in front of it."
        ),
    )

    # Splits
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="year",
        splits=TemporalSplits(window=1, unit="unique", n_windows=5),
        horizon=1,
        horizon_unit="years",
        time_unit="years",
    )
    accepted_check_warnings = {
        "splits_train_under_half": (
            "The curator's exception (Andrej, 2026-11-30): the 2018 window trains on 49.996% of the visits (56,298 of "
            "112,603), 4 visits short of half; it is the second window before the pandemic, beside four on 62.2% to "
            "91.2%."
        ),
    }
    splits_comment = """
        Leaf L-ORDER.windows: a triage model is fitted on the visits seen so far and used on later visits; the survey
        year orders the visits. Each test window is one survey year, NHAMCS's sampling round: each sampled hospital
        reports the visits of one 4-week period of the year, so a shorter window holds other hospitals and another
        season rather than later visits of the same ones, and a half-year window would hold 21-33 deaths (SPLIT-17).
        The month ships as an input and, with the year, orders the visits by month, but no window is cut shorter than
        the round. The length and the refit are an assumption, since the source is silent on how a deployed model is
        refitted (SPLIT-12): one window per annual round, refitted yearly. The target of SPLIT-33 is 9 splits; 5 are
        reached: the fifth window, 2018, trains on 49.996% of the rows (56,298 of 112,603), under the half-the-data
        floor by 4 rows, by the curator's exception (Andrej, 2026-11-30), so that two windows test the years before
        the pandemic; a sixth, 2017, would train on 39.5%. Half-year windows were weighed and declined (Andrej,
        2026-11-30): a window keeps one whole survey year, enough deaths, and a year's sample together. The five
        windows test 2018 and 2019, the last years before the pandemic, and the three pandemic years 2020-2022, in which
        the death rate rises from 0.3% to 0.5-0.6%. No gap: the label is
        known at the department or hospital discharge, days to weeks after the visit, against windows of a year; this
        assumes the department trains on its own records, while a model built from the public files would wait for
        NCHS's release, about two years (not checked). Hospital codes are re-drawn every year, so a hospital may
        recur between training and test years under another code, as a deployed model meets the same departments
        again.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        frames, words = [], dict(EXTRA_RFV_WORDS)
        for year, file in FILES.items():
            frame, year_words = _read_year(raw_dir / file)
            for code, label in year_words.items():
                assert words.setdefault(code, label) == label, (code, label)
            frames.append(frame.assign(year=year))
        raw = pd.concat(frames, ignore_index=True)
        # The reason-for-visit codes in the words of the files' own labels (-9 is blank).
        for col in RFV:
            codes = raw[col].where(raw[col] > 0)
            raw[col] = codes.map(lambda c: np.nan if pd.isna(c) else words[int(c)])
        return raw

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. The target: died in the ED, or died in this hospital after admission.
        df = df.assign(died=((df["DIEDED"] == 1) | (df["HDSTAT"] == 2)).map({False: "No", True: "Yes"}))
        # 2. Rows outside the task: dead on arrival; admitted with an unknown discharge status; transferred to another
        # hospital or a psychiatric hospital, whose later death is not recorded (curator's decision, 2026-11-30).
        unknown_status = (df["ADMITHOS"] == 1) & df["HDSTAT"].isin([-8, -9]) & (df["DIEDED"] != 1)
        transferred = ((df["TRANOTH"] == 1) | (df["TRANPSYC"] == 1)) & (df["DIEDED"] != 1)
        df = df.loc[(df["DOA"] != 1) & ~unknown_status & ~transferred]
        # 3. USE-7: only visits with a triage level 1-5.
        df = df.loc[df["IMMEDR"].isin([1, 2, 3, 4, 5])]
        # 4. Names.
        df = df.rename(
            columns={
                "IMMEDR": "triage_level",
                "VMONTH": "month",
                "VDAYR": "day_of_week",
                "AGE": "age_years",
                "SEX": "sex",
                "ETHUN": "ethnicity",
                "RACEUN": "race",
                "RESIDNCE": "residence",
                "ARREMS": "arrived_by_ambulance",
                "AMBTRANSFER": "ambulance_transfer_from_hospital",
                "PAYTYPER": "expected_payer",
                "PULSE": "heart_rate",
                "RESPR": "respiratory_rate",
                "BPSYS": "systolic_bp",
                "BPDIAS": "diastolic_bp",
                "POPCT": "pulse_oximetry_pct",
                "PAINSCALE": "pain_scale",
                "SEEN72": "seen_in_this_ed_last_72h",
                "EPISODE": "episode",
                "TOTCHRON": "n_chronic_conditions",
                **{c: f"reason_for_visit_{i}" for i, c in enumerate(RFV, start=1)},
                **CHRONIC,
            }
        )
        # 5. Proxy missing values: -9 blank, -8 unknown, -7 not applicable; 998 "Doppler" heart rate and "palpated"
        #    diastolic pressure (a way of measuring, not a value); the chronic boxes when the whole item is blank.
        df = set_missing(
            df,
            {
                "ethnicity": [-9],
                "race": [-9],
                "residence": [-9, -8],
                "arrived_by_ambulance": [-9, -8],
                "ambulance_transfer_from_hospital": [-9, -8],
                "expected_payer": [-9, -8],
                "seen_in_this_ed_last_72h": [-9, -8, -7],
                "episode": [-9, -8],
                "heart_rate": [-9, 998],
                "respiratory_rate": [-9],
                "systolic_bp": [-9],
                "diastolic_bp": [-9, 998],
                "pulse_oximetry_pct": [-9],
                "pain_scale": [-9, -8],
                "n_chronic_conditions": [-9],
            },
        )
        blank_history = df["NOCHRON"] == 2
        for col in CHRONIC.values():
            df[col] = df[col].mask(blank_history)
        # 6. Vital signs typed into the wrong field: a respiratory rate above 90 (an oximetry value), an oximetry of
        #    1-49 equal to the respiratory rate (the rate typed twice).
        swapped_spo2 = df["pulse_oximetry_pct"].between(1, 49) & (df["pulse_oximetry_pct"] == df["respiratory_rate"])
        df["pulse_oximetry_pct"] = df["pulse_oximetry_pct"].mask(swapped_spo2)
        df["respiratory_rate"] = df["respiratory_rate"].mask(df["respiratory_rate"] > 90)
        # 7. A zero vital sign is a value only for a patient in or near arrest (level Immediate or an arrest reason for
        #    visit); otherwise it is "not taken" written as 0.
        in_arrest = (df["triage_level"] == 1) | df[[f"reason_for_visit_{i}" for i in range(1, 6)]].isin(ARREST_RFV).any(
            axis=1
        )
        for col in VITALS:
            df[col] = df[col].mask((df[col] == 0) & ~in_arrest)
        # Temperature: tenths of a degree Fahrenheit (implied decimal); arrival time HHMM to hours after midnight.
        df["temperature_f"] = df["TEMPF"].where(df["TEMPF"] > 0) / 10
        arrival = pd.to_numeric(df["ARRTIME"], errors="coerce")
        arrival = arrival.where((arrival >= 0) & (arrival < 2400))
        df["arrival_hour"] = arrival // 100 + (arrival % 100) / 60
        df = decode(df, CODE_LABELS)
        keep = [
            "year",
            "month",
            "day_of_week",
            "arrival_hour",
            "triage_level",
            "age_years",
            "sex",
            "ethnicity",
            "race",
            "residence",
            "arrived_by_ambulance",
            "ambulance_transfer_from_hospital",
            "expected_payer",
            "temperature_f",
            "heart_rate",
            "respiratory_rate",
            "systolic_bp",
            "diastolic_bp",
            "pulse_oximetry_pct",
            "pain_scale",
            "seen_in_this_ed_last_72h",
            "episode",
            *[f"reason_for_visit_{i}" for i in range(1, 6)],
            *CHRONIC.values(),
            "n_chronic_conditions",
            "died",
        ]
        return df[keep]

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=CATEGORICAL, ordinal={"triage_level": TRIAGE_ORDER})
