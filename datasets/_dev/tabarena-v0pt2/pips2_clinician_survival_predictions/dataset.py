"""Curated dataset definition for `pips2_clinician_survival_predictions` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    GroupBasis,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
    decode,
    drop_columns,
)

RAW_FILE = "PiPS_Secondaryoutcomes_Nov2020_Plos.xls"
VALIDATION_FILE = "PiPS2_validation_PLOS_ONE_20-Oct-2020.xls"
"""The third PiPS2 release (doi:10.5522/04/13117589, published as "PiPS2 dataset for PLOS ONE publication 20-Oct-2020
Final.xls"): the same 1,833 patients, with the treatment flag and the agreed estimate this file lacks."""

# The columns both releases share, ours -> the validation release's: the join key. The releases' patient IDs were
# shuffled separately, so the patients are matched on these values (blood values rounded to 3 decimals).
LINK_NUMERIC = {
    "white_blood_count": "wbc_bloods",
    "lymphocyte_count": "lymphocyte_10exp9_bloods",
    "neutrophil_count": "neutrophil_bloods",
    "platelet_count": "platelet_bloods",
    "urea": "urea_bloods",
    "albumin": "albumin_bloods",
    "alkaline_phosphatase": "alkaline_bloods",
    "alanine_transaminase": "alanine_bloods",
    "c_reactive_protein": "creactive_bloods",
    "pulse": "pulse",
}
LINK_CODED = {
    "setting": "setting",
    "ecog": "ecog",
    "global_health": "overall_health",
    "abbreviated_mental_test": "amts",
    "anorexia_last_week": "anorexia",
    "dysphagia_last_week": "dysphagia",
    "dyspnoea_at_rest_last_week": "dyspnoea",
    "fatigue_last_week": "fatigue",
    "weight_loss_last_month": "lost_weight",
    "breast_cancer": "primary_breast",
    "prostate_cancer": "mgo_cancer",
    "liver_metastases": "mets_liver",
    "bone_metastases": "mets_bone",
    "any_metastases": "distant_mets",
}
AGREED_ESTIMATE_LEVELS = ["days (0-13)", "weeks (14-55)", "months or more (56+)"]

# The 43 columns of the `data` sheet, in file order, and our names. The `Variables` sheet holds the long labels.
COLUMNS = {
    "Subject ID": "subject_id",
    "Setting in which patient was recruited": "setting",
    "White blood count x10exp9/L": "white_blood_count",
    "Lymphocyte count x10exp9/L": "lymphocyte_count",
    "Neutrophil count x10exp9/L": "neutrophil_count",
    "Platelet count x10exp9/L": "platelet_count",
    "Urea mmol/L": "urea",
    "Albumin g/L": "albumin",
    "Alkaline phosphatase U/L": "alkaline_phosphatase",
    "Alanine transaminase U/L": "alanine_transaminase",
    "C Reactive Protein mg/L": "c_reactive_protein",
    "Lactate Dehydrogenase U/L": "lactate_dehydrogenase",
    "Peripheral oedema - Yes or No": "peripheral_oedema",
    "Pulse bpm": "pulse",
    "Delirious in the last week - Yes or No": "delirium_last_week",
    "Oral intake during last week - normal, moderately reduced or severely reduced": "oral_intake_last_week",
    "ECOG performance status (0-4)": "ecog",
    "How would you rate this patient’s overall health during the past week?": "global_health",
    "Karnofsky Performance Scale (KPS)": "karnofsky",
    "Palliative Performance scale": "palliative_performance_scale",
    "Time to terminal disease - months": "months_diagnosis_to_terminal_disease",
    "Abbreviated Mental Test Score (<4 or >=4)": "abbreviated_mental_test",
    "Anorexia in last week - Yes or No": "anorexia_last_week",
    "Dysphagia in last week - Yes or No": "dysphagia_last_week",
    "Dyspnoea at rest in last week - Yes or No": "dyspnoea_at_rest_last_week",
    "Fatigue in last week- Yes or No": "fatigue_last_week",
    "Weight loss in last month – Yes or No": "weight_loss_last_month",
    "Breast Cancer - Yes or No": "breast_cancer",
    "Male Genital Organ Cancer (Prostate) - Yes or No": "prostate_cancer",
    "Liver Mets - Yes or No": "liver_metastases",
    "Bone mets - Yes or No": "bone_metastases",
    "Any site of mets (includes liver and bone) - Yes or No": "any_metastases",
    "Patient died (1) or censored (0)": "died",
    "days from study entry until died or censored": "days_followed",
    "Palliative Prognostic Score - 30-day survival probability": "pap_risk_group",
    "Clinicians guess at probability surviving 30 days 1 = <30, 2=30-70, 3=70+": "clinician_survival_30d_band",
    "FPN model - predicted survival at 15days": "fpn_survival_15d",
    "FPN model - predicted survival at 30days": "fpn_survival_30d",
    "FPN model - predicted survival at 60days": "fpn_survival_60d",
    "PPI in 3groups:<3wks, <6wks, >6wks ": "ppi_group",
    "Clinicians' estimate of survival: <3wks, <6wks, >6wks": "clinician_survival_3_groups",
    "Clinicians specific estimate of this patient’s survival - weeks": "clinician_survival_weeks",
    "Clinicians guess at probability surivivng 30 days: 0, 10, 20, 30, 40,.., 90": "clinician_survival_30d",
}

BLOODS = [
    "white_blood_count",
    "lymphocyte_count",
    "neutrophil_count",
    "platelet_count",
    "urea",
    "albumin",
    "alkaline_phosphatase",
    "alanine_transaminase",
    "c_reactive_protein",
    "lactate_dehydrogenase",
]

IMPOSSIBLE_LDH_BELOW = 10
"""LDH in U/L below this is impossible (the file's next value is 30, its middle half 251-571): 1.3, 3.1 and 3.2,
likely another unit."""

LANDMARK_DAYS = 3
"""The prediction point, in days after study entry: every blood result the study counts ("available within 72 h of
being enrolled") is known by then, and patients who died before it are not in the task (curator's decision,
2026-11-30)."""

BAND_CUTS = (14, 56)
"""The survival bands' cuts, in days after study entry: days (0-13), weeks (14-55), months or more (56+), the bands of
the PiPS2 validation paper and of the agreed estimate (curator's decision, 2026-11-30)."""

BAND_LEVELS = ["days (3-13)", "weeks (14-55)", "months or more (56+)"]
"""The target's classes, worst first; the days band starts at the landmark."""

# Columns of the file that are not features at the prediction point (study entry), with the reason.
DROPPED_COLUMNS = {
    "subject_id": "row number, sorted by recruitment setting (inpatient units 1-1,241, community teams 1,242-1,709, "
    "hospital teams 1,710-1,833): no recruitment order",
    "died": "outcome (builds the target)",
    "days_followed": "outcome: days from study entry to death or censoring (builds the target)",
    "clinician_survival_30d_band": "copy: clinician_survival_30d cut at 30 and 70",
    "clinician_survival_3_groups": "copy: clinician_survival_weeks cut at 3 and 6 weeks",
    "fpn_survival_15d": "copy: the same FPN linear predictor as fpn_survival_30d (Spearman 1.000)",
    "fpn_survival_60d": "copy: the same FPN linear predictor as fpn_survival_30d (Spearman 1.000)",
}

YES_NO_FIELDS = [
    "peripheral_oedema",
    "delirium_last_week",
    "anorexia_last_week",
    "dysphagia_last_week",
    "dyspnoea_at_rest_last_week",
    "fatigue_last_week",
    "weight_loss_last_month",
    "breast_cancer",
    "prostate_cancer",
    "liver_metastases",
    "bone_metastases",
    "any_metastases",
]

CODE_LABELS = {
    "setting": {
        "Inpatient palliative care units": "inpatient palliative care unit",
        "Community palliative care teams": "community palliative care team",
        "Hospital Palliative care teams": "hospital palliative care team",
    },
    "ecog": {f"Grade {g}": g for g in range(5)},
    "global_health": {"1 (Very poor)": 1, "7 (Excellent)": 7, **{str(g): g for g in range(2, 7)}},
    "abbreviated_mental_test": {"less than 4": "under 4", "greater or equal 4": "4 or more"},
    # the file labels group B "30%-40%"; the PaP's group B is a 30-70% chance (its other labels, the 2021 paper)
    "pap_risk_group": {
        ">70%: Score0-5.5": "A: score 0-5.5, over 70%",
        "30%-40%: score 5.6-11.0": "B: score 5.6-11.0, 30-70%",
        "<30%: 11.1-17.5": "C: score 11.1-17.5, under 30%",
    },
    "ppi_group": {
        "more than 6 weeks": "more than 6 weeks",
        "shorter than 6 weeks": "shorter than 6 weeks",
        "shorter than 3wks": "shorter than 3 weeks",
    },
    # prostate_cancer and any_metastases are 0/1 in the file, the other flags yes/no
    **{c: {0: "No", 1: "Yes", "no": "No", "yes": "Yes"} for c in YES_NO_FIELDS},
}

# The ordinal scales, lowest level first, in the order of the source's labels (CLEAN-14).
ORDINAL_LEVELS = {
    "oral_intake_last_week": ["Severely reduced", "Moderately reduced", "Normal"],
    "abbreviated_mental_test": ["under 4", "4 or more"],
    "clinician_survival_weeks": [
        "1 week or less",
        "2 weeks",
        "3 weeks",
        "4 weeks",
        "5 weeks",
        "6 weeks",
        "7 - 8 weeks",
        "9 - 10 weeks",
        "11 - 12 weeks",
        "more than 12 weeks",
    ],
    "pap_risk_group": ["C: score 11.1-17.5, under 30%", "B: score 5.6-11.0, 30-70%", "A: score 0-5.5, over 70%"],
    "ppi_group": ["shorter than 3 weeks", "shorter than 6 weeks", "more than 6 weeks"],
}


def _renamed(raw: pd.DataFrame) -> pd.DataFrame:
    """The data sheet with our column names, the setting's trailing blanks stripped and impossible lab values missing.

    Three LDH values under 10 U/L and their FPN survival (computed from them) and one white count of 0 (on a row with
    every other blood value missing) become missing (CLEAN-11).
    """
    assert list(raw.columns) == list(COLUMNS), list(raw.columns)
    df = raw.rename(columns=COLUMNS)
    bad_ldh = df["lactate_dehydrogenase"].lt(IMPOSSIBLE_LDH_BELOW)
    df.loc[bad_ldh, ["lactate_dehydrogenase", "fpn_survival_30d"]] = np.nan
    df.loc[df["white_blood_count"].eq(0), "white_blood_count"] = np.nan
    return df.assign(setting=df["setting"].str.strip())


def _coded(values: pd.Series) -> pd.Series:
    """A coded field in a form both releases share: lower case, the leading word or digit only."""
    text = values.astype(str).str.strip().str.lower()
    return text.str.extract(r"^(\d|yes|no|less|greater|inpatient|community|hospital)", expand=False).fillna(text)


def _link_key(df: pd.DataFrame, numeric: list[str], coded: list[str]) -> pd.Series:
    parts = [df[c].round(3).astype(str) for c in numeric] + [_coded(df[c]) for c in coded]
    return pd.concat(parts, axis=1).agg("|".join, axis=1)


def _linked(df: pd.DataFrame, secondary: pd.DataFrame, validation: pd.DataFrame) -> pd.DataFrame:
    """``df`` (from ``_renamed(secondary)``) with the validation release's treatment flag and agreed estimate.

    The key is built from the raw values of ``secondary``, before any cleaning, as the validation release has them.
    Patients whose key is shared with another patient in either release cannot be placed and get missing values.
    """
    ours = _link_key(secondary.rename(columns=COLUMNS), list(LINK_NUMERIC), list(LINK_CODED))
    theirs = _link_key(validation, list(LINK_NUMERIC.values()), list(LINK_CODED.values()))
    ours_unique = ours[~ours.duplicated(keep=False)]
    theirs_unique = pd.Series(validation.index, index=theirs.values)[~theirs.duplicated(keep=False).to_numpy()]
    match = ours_unique.map(theirs_unique).reindex(df.index)
    extra = pd.DataFrame(index=df.index, columns=["on_anticancer_treatment", "agreed_survival_estimate"], dtype=object)
    linked = match.dropna().astype(int)
    treatment = validation["therapies_excl"].eq(1).map({True: "Yes", False: "No"})
    agreed = (
        validation["mdt_3categories"]
        .str.extract(r"(Days|Weeks|Months)", expand=False)
        .map(dict(zip(["Days", "Weeks", "Months"], AGREED_ESTIMATE_LEVELS, strict=True)))
    )
    extra.loc[linked.index, "on_anticancer_treatment"] = treatment.loc[linked.to_numpy()].to_numpy()
    extra.loc[linked.index, "agreed_survival_estimate"] = agreed.loc[linked.to_numpy()].to_numpy()
    return df.join(extra)


class Pips2ClinicianSurvivalPredictions(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a patient with incurable cancer, newly referred to palliative care and alive three days later, die "
            "within days, weeks or months, given the clinician's own estimates and the findings at referral?"
        ),
        use_case=(
            "Shortly after referral, a palliative care service like those in the study, whose team has just "
            "estimated how long the patient will live, refines that estimate with the patient's findings, to plan "
            "care and its place (hospice admission, community care, eligibility for benefits)."
        ),
        row=(
            "One adult with incurable cancer at study entry, recruited by 27 inpatient units, community teams and "
            "hospital teams in England and Wales (2016-2018)."
        ),
        predicted=(
            "When the patient dies, counted from study entry: in days (3-13), weeks (14-55) or months or more (56+), "
            "for patients alive on day 3."
        ),
        known=(
            "The clinician's estimates (the doctor's, else the nurse's) of the chance of surviving 30 days and of "
            "the survival in weeks, the doctor's and nurse's agreed estimate (days, weeks or months), the setting, "
            "symptoms, performance scales, pulse, a mental test, cancer site and metastases, ongoing anticancer "
            "treatment, blood tests when taken, and three published prognostic scores."
        ),
        split=(
            "Random patients, so the test data stands for new patients of the same services; the move to a service "
            "not in the study is untested, a limitation the curator accepted."
        ),
        changes=(
            "We keep the clinician's estimate as an input, the forecast the model corrects, and drop the 3 patients "
            "without one and copies of other columns. Two inputs come from a second release, joined on shared "
            "values (5 patients cannot be placed). The prediction is made on day 3, so the 76 patients who died "
            "earlier leave."
        ),
        fit="approximate",
        fit_reason=(
            "Inputs come from entry, bloods up to 72 hours after it, all before the day-3 prediction point; patients "
            "who died earlier are not in the task. Every death date is known. The source "
            "used the estimates as a benchmark; refining them is our framing. Age, sex and primary site are not in "
            "the file; the estimate is the doctor's, else the nurse's, unflagged, its probability 0-90 in tens "
            "as labelled. The 27 services are not in the file: a new service is untested."
        ),
    )

    # Dataset
    unique_name = "pips2_clinician_survival_predictions"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.5522/04/13726900",
            license="CC0 1.0",
            year="2021",
            bibtex="""
                @article{stone2021prognostic,
                  title   = {Prognostic tools or clinical predictions: Which are better in palliative care?},
                  author  = {Stone, Patrick and Vickerstaff, Victoria and Kalpakidou, Anastasia and Todd, Chris and
                             Griffiths, Jane and Keeley, Vaughan and Spencer, Karen and Buckle, Peter and Finlay,
                             Dori-Anne and Omar, Rumana Z.},
                  journal = {PLOS ONE},
                  volume  = {16},
                  number  = {4},
                  pages   = {e0249763},
                  year    = {2021},
                  doi     = {10.1371/journal.pone.0249763},
                  note    = {Data: UCL Research Data Repository, https://doi.org/10.5522/04/13726900}
                }
            """,
            files=(RAW_FILE,),
        ),
        Source(
            role="part",
            platform="Other",
            url="https://doi.org/10.5522/04/13117589",
            license="CC0 1.0",
            year="2021",
            bibtex="""
                @article{stone2021pips2,
                  title   = {The Prognosis in Palliative care Study II (PiPS2): A prospective observational validation
                             study of a prognostic tool with an embedded qualitative evaluation},
                  author  = {Stone, P. C. and Kalpakidou, A. and Todd, C. and Griffiths, J. and Keeley, V. and
                             Spencer, K. and Buckle, P. and Finlay, D. and Vickerstaff, V. and Omar, R. Z. and
                             {on behalf of the PiPS2 investigators' group}},
                  journal = {PLOS ONE},
                  volume  = {16},
                  number  = {4},
                  pages   = {e0249297},
                  year    = {2021},
                  doi     = {10.1371/journal.pone.0249297},
                  note    = {Data: UCL Research Data Repository, https://doi.org/10.5522/04/13117589}
                }
            """,
            files=(VALIDATION_FILE,),
        ),
    )
    download_description = """
        One file of the UCL Research Data Repository item doi:10.5522/04/13726900 (version 1, published 2021-03-31,
        CC0; md5 c8be53945259d133fdf054540f3f2df5), and one of the item doi:10.5522/04/13117589 (version 1, published
        2021-03-30, CC0; md5 b641385ca7c096ab2e14020556f70ef9; published as "PiPS2 dataset for PLOS ONE publication
        20-Oct-2020 Final.xls", saved under a name without spaces). The 2022 release, doi:10.5522/04/19212984, is not
        read (curation notes).

        mkdir -p local-data-warehouse/pips2_clinician_survival_predictions
        wget -O local-data-warehouse/pips2_clinician_survival_predictions/PiPS_Secondaryoutcomes_Nov2020_Plos.xls https://ndownloader.figshare.com/files/26372458
        wget -O local-data-warehouse/pips2_clinician_survival_predictions/PiPS2_validation_PLOS_ONE_20-Oct-2020.xls https://ndownloader.figshare.com/files/25162724
    """
    curation_comments = """
        We start with `PiPS_Secondaryoutcomes_Nov2020_Plos.xls` (sheet `data`, 1,833 patients x 43 columns; sheet `Variables` the labels) from the UCL Research Data Repository, doi:10.5522/04/13726900, the data of Stone et al. (2021, PLOS ONE 16:e0249763) from the Prognosis in Palliative care Study II (PiPS2), joined with a second release of the same patients for two inputs. We keep 1,748 patients alive on day 3. Model numbers below were measured on the 1,829 patients, from entry and for death within 30 days, before the join and the landmark unless a bullet says otherwise.

        - Prediction point: day 3 after study entry, a 72-hour landmark (curator's decision, 2026-11-30), with the findings and the clinicians' estimates of entry, "shortly after referral to palliative care services" (2021 paper, Methods), when "the attending doctor and nurse estimated survival of study participants independently" (2021), "shortly after patients were enrolled" (Stone et al. 2022, PLOS ONE 17:e0267050). The symptoms cover the past week, weight loss the past month; the blood results are those "available within 72 h of being enrolled in the study" (protocol, Stone et al. 2018, BMC Palliat Care 17:101), so some come up to three days after entry; the landmark puts every one of them before the prediction point. The 76 patients who died on days 0-2 (13 on the day of entry) leave the task: a team acts on them before the bloods are back.
        - Use case: the palliative team refines its own survival estimate with the patient's findings, for "prioritising hospice admissions, assessing eligibility for certain benefits, arranging community care" (2022 paper, Discussion). The clinician's estimate is the input the model corrects (USE-6, LEAK-37), not a comparator as in 2_month_survival_rate_prediction, which keeps SUPPORT's physicians' estimates out because its actor is the user of an objective estimate; here the actor is the team that made the estimate. The source compared prognostic scores against the clinicians' estimates; the correction framing is ours, so the fit is approximate.
        - The clinician's estimate (`clinician_survival_30d`, the probability of surviving 30 days in tens, 0 to 90 as the file's label gives it ("0, 10, 20, 30, 40,.., 90"), and `clinician_survival_weeks`, ten bands) is the 2021 paper's CPS: the doctor's estimate, else the nurse's. We drop the 3 patients without one (USE-7: no estimate to correct; raw IDs 54, 314 and 1469).
        - Two inputs from the PiPS2 validation release (`PiPS2_validation_PLOS_ONE_20-Oct-2020.xls`, doi:10.5522/04/13117589, Stone et al. 2021, PLOS ONE 16:e0249297; 1,833 patients x 36 columns; curator's decision, 2026-11-30): `on_anticancer_treatment`, whether the patient was receiving non-hormonal systemic anticancer treatment (230 of the kept; collected at enrolment with "the nature of on-going cancer treatment", 2021 validation paper, Methods), and `agreed_survival_estimate`, the agreed multi-professional estimate ("The attending doctor and nurse independently estimated survival. When they agreed, this was deemed as the AMPES. When estimates were initially discordant, the doctor and nurse discussed, and the consensus prediction was regarded as the AMPES"), in the paper's bands: days (0-13), weeks (14-55), months or more (56+). Both are known to the team at referral (USE-6). The releases' patient IDs were shuffled separately, so the patients are matched on the values both share: the ten blood values (rounded to 3 decimals), pulse and 14 coded findings (setting, ECOG, global health, the mental test, five symptoms, breast and prostate cancer, liver, bone and any metastases), built from the raw values before cleaning. 1,826 of the 1,833 match one to one; on the 1,824 kept before the landmark, the setting agrees on every patient and the release's survival bands agree with `days_followed` on every patient. The 5 kept-cohort patients who share every key value with another patient cannot be placed and are dropped (raw IDs 406, 449, 512, 828, 909); they are chosen by their inputs, not their outcome, though 4 of the 5 died within 30 days, so leaving them with missing values would have tied the gap to the outcome. Not taken from that release: its survival bands (outcome) and the PiPS-A and PiPS-B scores (no gain: logistic regression better on 15 of 30 splits, LightGBM on 12). On the 1,824 linked patients (3 folds x 10), the treatment flag improves log loss on 22 of 30 splits (logistic regression) and 21 (LightGBM), the agreed estimate on 25 and 28. Treated patients died within 30 days in 20% of cases against 42%, lower in every setting.
        - Target `survival_band` (curator's decision, 2026-11-30): when the patient dies, counted from study entry, in the bands of the PiPS2 validation paper and of the agreed estimate: days (3-13 after the landmark), weeks (14-55) or months or more (56 and later, or alive), worst first. 323, 600 and 825 of the 1,748 kept. Every survivor but one was followed at least 90 days, so every band is known. The clinician's 30-day probability and the PaP and FPN 30-day scores stay as inputs: they forecast a neighbouring quantity. Alternatives were death within 30 or 60 days and the bands from entry (decision table).
        - We drop the one patient censored before day 56 (raw ID 1754, a hospital team's patient censored on day 4): the outcome is unknown. Every other survivor was followed at least 90 days (death dates from NHS Digital, follow-up "at least three months after the last participant had been recruited").
        - Patients who died before day 3 (76, 13 of them on the day of entry) leave the task with the landmark; the clinicians gave most of them a 0% chance of surviving 30 days.
        - Dropped as copies: `clinician_survival_30d_band` (the 30-day probability cut at 30 and 70, no disagreement on any row), `clinician_survival_3_groups` (the weeks estimate cut at 3 and 6 weeks, no disagreement), `fpn_survival_15d` and `fpn_survival_60d` (the FPN's survival at 15 and 60 days, Spearman 1.000 with the 30-day value: one linear predictor).
        - Kept as published prognostic scores (USE-6: known at entry; LEAK-27 does not apply, none is fitted on these patients): `pap_risk_group`, the Palliative Prognostic score's three groups (dyspnoea, anorexia, KPS, the clinician's estimate, white count and lymphocyte share; Pirovano et al. 1999); `fpn_survival_30d`, the Feliu Prognostic Nomogram's 30-day survival (ECOG, albumin, LDH, lymphocytes, time from diagnosis to terminal disease; Feliu et al. 2011); `ppi_group`, the Palliative Prognostic Index's three groups (PPS, oral intake, oedema, dyspnoea at rest, delirium; Morita et al. 1999). The file holds only the PaP and PPI groups, not their points. They add nothing measurable: with them, logistic regression scores -0.0008 ROC AUC (SE 0.0002) and gradient boosting -0.0003 (SE 0.0005), 30 splits (3 folds x 10). The PaP group is missing for 238 kept patients and the FPN for 399 (3 of them set missing with their impossible LDH): both need bloods. Kept missing.
        - Bloods missing and bloods drawn after entry, kept with a note; the model numbers in this bullet were(measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count (LEAK-10, the clause for values read at a later pull; the curator's case-by-case call, review issue 1). The blood results count when "available within 72 h" of entry, and they are missing for whole patients: 210 of the 1,829 kept have none (174 in inpatient units). Those died on days 0-2 in 20.5% of cases against 2.0% of the others, so the gap carries some of the outcome, and 33 patients with bloods died within 72 hours, so some values postdate the prediction point; which ones is not in the file. The gap is mostly fixed before entry: for patients without capacity bloods were recorded only when taken for routine care (protocol), and the 212 of the file's patients without bloods are about as many as the 223 enrolled without capacity (2021 paper; capacity is not in the file). The traceable part shows no gain: a no-bloods flag adds +0.0004 ROC AUC to logistic regression on the clinician's estimate and PPS (ahead on 26 of 30 splits), and missing-value indicators make logistic regression on all features worse (log loss +0.0144, ahead on 1 of 30; ROC AUC -0.0067). The values themselves carry the patient's state at entry: dropping the bloods, PaP and FPN costs logistic regression 0.014 log loss (28 of 30) and 0.016 ROC AUC (30 of 30), LightGBM 0.024 ROC AUC. Marker `Class-dependent Recording` on the record. Revisit if the capacity flag or the draw dates are released.
        - Impossible lab values set missing (CLEAN-11): LDH 1.3, 3.1 and 3.2 U/L on three inpatient rows (the next value is 30, the middle half 251-571; likely another unit, not converted as it is unconfirmed) and their `fpn_survival_30d`, computed from them; a white count of 0 on a row with every other blood value missing. Lab floors and caps stay as published (ALT 7, CRP 4, LDH 3001 for "> 3000"), as do 11 rows whose lymphocyte and neutrophil counts exceed the white count.
        - Better than the clinician on log loss (TP-4) (measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count): against the death rate of each of the clinician's ten weeks levels (training rows, log loss 0.4979), logistic regression on all features scores 0.4598 (7.7% lower, ahead on 29 of 30 splits) and 0.4454 without missing-value indicators (10.5%, 29 of 30); untuned LightGBM scores 0.5624, worse than the rates, from overconfident probabilities on about 1,200 training rows (its ROC AUC 0.850 and the within-level ranking show the signal). 30 splits (3 folds x 10), all 1,829 patients. After the join, before the landmark and for death within 30 days (1,824 patients, 30 splits, log loss): logistic regression on all features scores 0.435 against the death rates of the clinician's weeks levels 0.498 (12.6% lower), of the agreed estimate's three levels 0.501 (13.2%) and of the two crossed 0.489 (11.0%), ahead on 30 of 30 splits each. On the shipped task (1,748 patients alive on day 3, three bands, 30 splits, log loss): logistic regression scores 0.771 and LightGBM 0.759 against the band shares of the clinician's weeks levels 0.847 (8.9% and 10.3% lower), of the agreed estimate's levels 0.854 (9.7%, 11.1%) and of the two crossed 0.832 (7.3%, 8.7%), ahead on 30 of 30 splits each; the class shares score 1.033.
        - Note: the number of decimals written for the white cell counts and CRP follows the recruiting service's laboratory (CRP has a decimal for 86 of 424 community patients and 24 of 1,021 inpatients), so alone it scores ROC AUC 0.61 (leak probe), through the setting. Within a setting it scores 0.50-0.57, and adding it to logistic regression on all features changes ROC AUC by +0.0001 (SE 0.0003, 30 splits). Not a recording by class (LEAK-13); kept as published.
        - `pap_risk_group`: the file labels group B "30%-40%: score 5.6-11.0"; PaP group B is a 30-70% chance of surviving 30 days (scores 5.6-11.0), so we decode it as such. Ordinal, worst group first.
        - `subject_id` dropped: the IDs run by recruitment setting (inpatient units 1-1,241, community teams 1,242-1,709, hospital teams 1,710-1,833), so they give no recruitment order and tell the setting, which ships as `setting`.
        - `months_diagnosis_to_terminal_disease` is the FPN's "time from diagnosis to terminal disease" in months (the file: "Time to terminal disease - months"), 0 to 468.
        - Ordinal scales (CLEAN-14): oral intake, the mental test (under 4, 4 or more), the clinician's weeks estimate, and the PaP and PPI groups. ECOG (0-4) and the global health rating (1 very poor to 7 excellent) are numbers: the file gives words only for the ends of the rating.
        - Yes/no fields decoded to words; `prostate_cancer` and `any_metastases` are 0/1 in the file.
        - Not read: the second release (doi:10.5522/04/19212984, 2022), the same 1,833 patients with the doctor's and nurse's estimates kept apart (probabilities of surviving 1, 3, 7, 15, 30 and 60 days), the clinicians' characteristics and the agreed estimate. It holds no patient features, no survival days and no ID, and its rows are in another order (its three-band outcome agrees with this file's on 36% of rows, chance level), so it cannot be joined.
        - No duplicate rows; no two patients share all features.
    """

    # Task
    target = "survival_band"
    problem_type = "multiclass_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "No single source metric: the 2021 paper reports C-statistics (PaP 0.771, PPS 0.757, FPN C-index 0.684) "
            "and the % correct of three bands (CPS 62.5%, PPI 54.2%); the 2022 paper the % correct of three bands, "
            "PPV and sensitivity for death within a week, and Brier scores and the IPA for the probabilities "
            "(MET-5: no unique original). The use case acts on the absolute probability of each band (telling a "
            "family, a hospice priority, fast-track funding), and the 2022 paper scores the probabilities' "
            "calibration (Brier, IPA), which neither a C-statistic nor the % correct scores. So log loss from "
            "context, over the three bands, as for heart_disease and gusto_i_mi_mortality (curator's decision, "
            "2026-11-30)."
        ),
    )

    split_leaf = "L-PLACE.random"
    time_basis = TimeBasis(
        "ForcedIIDFromTemporal",
        """
        patients were recruited from August 2016 to April 2018 and no date ships; the IDs run by setting, not by
        recruitment, so the order is lost. For a stable relation: under two years of one study, one protocol and one
        outcome source (NHS Digital). Against: nothing in the file can test it. A dated release would test patients
        recruited later.
        """,
    )
    group_basis = GroupBasis(
        """
        the use case is palliative services in general, which whole services held out would stand for, but the 27
        recruiting sites are not in the file: `setting` is the type of service (inpatient unit, community team,
        hospital team), three kinds, not places. So the split is random over patients, one row each; every test fold
        holds patients of services seen in training: with about 68 patients per site, almost every one of the 27
        sites has patients on both sides. No site can be rebuilt (the IDs are shuffled within a setting, and the
        laboratories' decimal patterns agree between neighbouring IDs no more than at random), and holding out one
        setting moves ROC AUC by -0.02 to +0.04 against random rows of the same size, so the score may be
        optimistic for a new service by an amount we cannot measure.
        """,
    )
    splits_comment = """
        Random patients, stratified on the outcome, on the forced leaf L-PLACE.random: the use case is other
        palliative services [CLI.meets], the sites do not ship [PLACE.several], and a patient has one row
        [PLACE.units]. Were the use case later patients of the same services, [CLI.dated] finds no date and the IDs
        give no order, so the forced random split would follow as well. Limitation, accepted by the curator
        (2026-11-30): the score stands for new patients of the 27 services, not for a new service or a later period.
        A later version could ask the data owner (UCL) for the site, the recruitment date, age, sex and primary site.
    """

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {
            "secondary": pd.read_excel(raw_dir / RAW_FILE, sheet_name="data"),
            "validation": pd.read_excel(raw_dir / VALIDATION_FILE, sheet_name="data"),
        }

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        df = _renamed(raw["secondary"])
        # 0. the treatment flag and the agreed estimate from the validation release, joined by content (curator's
        # decision, 2026-11-30); the patients who cannot be placed (identical shared values) are dropped
        df = _linked(df, raw["secondary"], raw["validation"])
        df = df[df["agreed_survival_estimate"].notna()]
        # 1. rows: the patients with a clinician's estimate (USE-7), alive on day 3 (the landmark), and a known band
        #    (every survivor was followed 90 days or more but one, censored on day 4)
        df = df[df["clinician_survival_30d"].notna()]
        df = df[~(df["died"].eq(1) & df["days_followed"].lt(LANDMARK_DAYS))]
        df = df[df["died"].eq(1) | df["days_followed"].ge(BAND_CUTS[1])]
        # 2. the target: the band of the day of death after study entry, or months or more for a survivor
        died = df["died"].eq(1)
        band = np.select(
            [died & df["days_followed"].lt(BAND_CUTS[0]), died & df["days_followed"].lt(BAND_CUTS[1])],
            BAND_LEVELS[:2],
            default=BAND_LEVELS[2],
        )
        df = df.assign(**{self.target: band})
        # 3. codes to words and numbers (the PaP's group B relabelled 30-70%, as the score defines it)
        df = decode(df, CODE_LABELS)
        # 4. outcomes, the row number, and columns that are copies of others
        return drop_columns(df, list(DROPPED_COLUMNS))

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            ordinal={**ORDINAL_LEVELS, "agreed_survival_estimate": AGREED_ESTIMATE_LEVELS, self.target: BAND_LEVELS},
            categorical=["setting", "on_anticancer_treatment", *YES_NO_FIELDS],
        )

    def _decisions(self, raw: dict[str, pd.DataFrame], df: pd.DataFrame) -> list[Decision]:
        from sklearn.metrics import roc_auc_score

        full = _linked(_renamed(raw["secondary"]), raw["secondary"], raw["validation"])
        cohort = full[full["clinician_survival_30d"].notna()]

        def died_by(days: int) -> pd.Series:
            return cohort["died"].eq(1) & cohort["days_followed"].lt(days)

        def known_at(days: int) -> pd.Series:
            return cohort["died"].eq(1) | cohort["days_followed"].ge(days)

        # 1. the candidate targets
        band = np.select([died_by(14), died_by(56)], ["days (0-13)", "weeks (14-55)"], default="months (56+)")
        band_counts = pd.Series(band[known_at(56).to_numpy()]).value_counts()
        shipped = df[self.target].value_counts().reindex(BAND_LEVELS)
        targets = pd.DataFrame(
            {
                "definition": {
                    "three bands from day 3 (shipped)": "alive on day 3; death on days 3-13 / 14-55 / later or alive",
                    "three bands from entry": "death on days 0-13 / 14-55 / later or alive",
                    "death within 30 days": "died and days_followed < 30",
                    "death within 60 days": "died and days_followed < 60",
                },
                "patients with a known outcome": {
                    "three bands from day 3 (shipped)": len(df),
                    "three bands from entry": int(known_at(56).sum()),
                    "death within 30 days": int(known_at(30).sum()),
                    "death within 60 days": int(known_at(60).sum()),
                },
                "positives or classes": {
                    "three bands from day 3 (shipped)": ", ".join(f"{k} {v:,}" for k, v in shipped.items()),
                    "three bands from entry": ", ".join(f"{k} {v:,}" for k, v in sorted(band_counts.items())),
                    "death within 30 days": f"{int(died_by(30).sum()):,}",
                    "death within 60 days": f"{int(died_by(60).sum()):,}",
                },
            }
        )

        # 2. one column alone, no training: ROC AUC for death within 30 and 60 days
        def auc_alone(x: pd.Series, y: pd.Series, rows: pd.Series) -> str:
            keep = x.notna() & rows
            auc = roc_auc_score(y[keep], x[keep])
            return f"{max(auc, 1 - auc):.3f} (n={int(keep.sum()):,})"

        ranked = {
            "clinician_survival_30d": cohort["clinician_survival_30d"],
            "clinician_survival_weeks": cohort["clinician_survival_weeks"].map(
                {level: i for i, level in enumerate(ORDINAL_LEVELS["clinician_survival_weeks"])}
            ),
            "palliative_performance_scale": cohort["palliative_performance_scale"],
            "karnofsky": cohort["karnofsky"],
            "pap_risk_group": cohort["pap_risk_group"].map(
                {">70%: Score0-5.5": 0, "30%-40%: score 5.6-11.0": 1, "<30%: 11.1-17.5": 2}
            ),
            "fpn_survival_30d": cohort["fpn_survival_30d"],
            "ppi_group": cohort["ppi_group"].map(
                {"more than 6 weeks": 0, "shorter than 6 weeks": 1, "shorter than 3wks": 2}
            ),
            "no bloods taken": cohort[BLOODS].isna().all(axis=1).astype(int),
        }
        y30, y60 = died_by(30).astype(int), died_by(60).astype(int)
        alone = pd.DataFrame(
            {
                "ROC AUC, death within 30 days": {k: auc_alone(v, y30, known_at(30)) for k, v in ranked.items()},
                "ROC AUC, death within 60 days": {k: auc_alone(v, y60, known_at(60)) for k, v in ranked.items()},
            }
        ).rename_axis("column")

        # 3. patients without bloods, by setting, and when they died
        rows = known_at(30)
        no_bloods = cohort[BLOODS].isna().all(axis=1).map({True: "no bloods", False: "bloods"})
        frame = pd.DataFrame(
            {
                "setting": cohort["setting"],
                "bloods": no_bloods,
                "died within 30 days": y30,
                "died on days 0-2": died_by(3).astype(int),
                "clinician's estimate 0%": cohort["clinician_survival_30d"].eq(0).astype(int),
            }
        )[rows]
        by_setting = (
            frame.groupby(["setting", "bloods"])
            .agg(
                patients=("died within 30 days", "size"),
                died_within_30_days=("died within 30 days", "mean"),
                died_on_days_0_2=("died on days 0-2", "mean"),
                clinician_estimate_0=("clinician's estimate 0%", "mean"),
            )
            .round(3)
        )

        # 4. the two joined inputs
        joined = pd.concat(
            [
                pd.crosstab(df[col].astype(str), df[self.target].astype(str), normalize="index")
                .reindex(columns=BAND_LEVELS)
                .round(3)
                .assign(patients=df[col].astype(str).value_counts())
                .rename_axis("level")
                .reset_index()
                .assign(input=col)
                for col in ["on_anticancer_treatment", "agreed_survival_estimate"]
            ]
        ).set_index(["input", "level"])
        joined.loc[("linked of the release's 1,833", "patients"), "patients"] = int(
            full["agreed_survival_estimate"].notna().sum()
        )

        # 5. the dropped columns and why
        dropped = pd.Series(DROPPED_COLUMNS, name="why").rename_axis("column").to_frame()
        return [
            Decision(
                "Target: the survival band, for patients alive on day 3",
                "The bands the team plans in and the agreed estimate's form (curator's decision, 2026-11-30); the "
                "landmark at day 3 puts every blood result before the prediction point. 30 and 60 days and the bands "
                "from entry were the alternatives. Patients with a clinician's estimate.",
                targets,
            ),
            Decision(
                "One column alone, no training",
                "The clinician's estimate leads the published scores, as in both papers. Patients with a clinician's "
                "estimate and a known outcome; each column on its non-missing rows, in the better direction.",
                alone,
            ),
            Decision(
                "Patients without bloods",
                "Bloods are missing for whole patients, most of them in inpatient units, and those patients die "
                "sooner, many within the 72 hours in which bloods could be recorded. The clinicians saw it: they gave "
                "most of them a low estimate. Shares of the kept patients.",
                by_setting,
            ),
            Decision(
                "Inputs from the validation release",
                "The treatment flag and the agreed estimate, joined on the values both releases share; the 5 "
                "patients who cannot be placed are dropped. Kept patients: the share of each band by level.",
                joined,
            ),
            Decision("Dropped columns", "Outcomes, the row number and copies of other columns.", dropped),
        ]
