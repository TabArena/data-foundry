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

HORIZON_DAYS = 30
"""The target's horizon: the clinicians' probability estimate is of surviving 30 days from study entry."""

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


class Pips2ClinicianSurvivalPredictions(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a patient with incurable cancer, newly referred to palliative care, die within 30 days, given the "
            "clinician's own estimate and the findings at referral?"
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
        predicted="Whether the patient dies within 30 days of study entry (39% do).",
        known=(
            "The clinician's estimates (the doctor's, else the nurse's) of the chance of surviving 30 days, in tens "
            "from 0 to 90, and of the survival in weeks, the setting, "
            "symptoms of the past week, performance scales, pulse, a mental test, cancer site and metastases, blood "
            "tests when taken, and three published prognostic scores computed from these."
        ),
        split=(
            "Random patients, so the test data stands for new patients of the same services; the move to a service "
            "not in the study is untested."
        ),
        changes=(
            "We keep the clinician's estimate as an input, the forecast the model corrects, and drop the 3 patients "
            "without one; copies of other columns are dropped."
        ),
        fit="approximate",
        fit_reason=(
            "Inputs come from around entry (bloods up to 72 hours after); every death date is known. The source "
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
    )
    download_description = """
        One file of the UCL Research Data Repository item doi:10.5522/04/13726900 (version 1, published 2021-03-31,
        CC0; md5 c8be53945259d133fdf054540f3f2df5). The second PiPS2 release, doi:10.5522/04/19212984 (2022), is not
        read (curation notes).

        mkdir -p local-data-warehouse/pips2_clinician_survival_predictions
        wget -O local-data-warehouse/pips2_clinician_survival_predictions/PiPS_Secondaryoutcomes_Nov2020_Plos.xls https://ndownloader.figshare.com/files/26372458
    """
    curation_comments = """
        We start with `PiPS_Secondaryoutcomes_Nov2020_Plos.xls` (sheet `data`, 1,833 patients x 43 columns; sheet `Variables` the labels) from the UCL Research Data Repository, doi:10.5522/04/13726900, the data of Stone et al. (2021, PLOS ONE 16:e0249763) from the Prognosis in Palliative care Study II (PiPS2). We keep 1,829 patients.

        - Prediction point: study entry, "shortly after referral to palliative care services" (2021 paper, Methods), when "the attending doctor and nurse estimated survival of study participants independently" (2021), "shortly after patients were enrolled" (Stone et al. 2022, PLOS ONE 17:e0267050). The symptoms cover the past week, weight loss the past month; the blood results are those "available within 72 h of being enrolled in the study" (protocol, Stone et al. 2018, BMC Palliat Care 17:101), so some come up to three days after entry.
        - Use case: the palliative team refines its own survival estimate with the patient's findings, for "prioritising hospice admissions, assessing eligibility for certain benefits, arranging community care" (2022 paper, Discussion). The clinician's estimate is the input the model corrects (USE-6, LEAK-37), not a comparator as in 2_month_survival_rate_prediction, which keeps SUPPORT's physicians' estimates out because its actor is the user of an objective estimate; here the actor is the team that made the estimate. The source compared prognostic scores against the clinicians' estimates; the correction framing is ours, so the fit is approximate.
        - The clinician's estimate (`clinician_survival_30d`, the probability of surviving 30 days in tens, 0 to 90 as the file's label gives it ("0, 10, 20, 30, 40,.., 90"), and `clinician_survival_weeks`, ten bands) is the 2021 paper's CPS: the doctor's estimate, else the nurse's. We drop the 3 patients without one (USE-7: no estimate to correct; raw IDs 54, 314 and 1469).
        - Target `died_within_30_days`: died, and `days_followed` under 30: the horizon of the clinicians' probability estimate, of the PaP score and of `fpn_survival_30d`. The papers do not say whether a death on day 30 counts; we follow 2_month_survival_rate_prediction (days under the horizon). 719 of 1,829 (39.3%). Chosen by the AI; 60 days and the 2022 paper's three bands are the alternatives (decision table).
        - We drop the one patient censored before day 30 (raw ID 1754, a hospital team's patient censored on day 4): the outcome is unknown. Every other survivor was followed at least 90 days (death dates from NHS Digital, follow-up "at least three months after the last participant had been recruited").
        - Patients who died on the day of entry (13) stay: they were assessed at entry, and the clinicians gave 11 of them a 0% chance of surviving 30 days.
        - Dropped as copies: `clinician_survival_30d_band` (the 30-day probability cut at 30 and 70, no disagreement on any row), `clinician_survival_3_groups` (the weeks estimate cut at 3 and 6 weeks, no disagreement), `fpn_survival_15d` and `fpn_survival_60d` (the FPN's survival at 15 and 60 days, Spearman 1.000 with the 30-day value: one linear predictor).
        - Kept as published prognostic scores (USE-6: known at entry; LEAK-27 does not apply, none is fitted on these patients): `pap_risk_group`, the Palliative Prognostic score's three groups (dyspnoea, anorexia, KPS, the clinician's estimate, white count and lymphocyte share; Pirovano et al. 1999); `fpn_survival_30d`, the Feliu Prognostic Nomogram's 30-day survival (ECOG, albumin, LDH, lymphocytes, time from diagnosis to terminal disease; Feliu et al. 2011); `ppi_group`, the Palliative Prognostic Index's three groups (PPS, oral intake, oedema, dyspnoea at rest, delirium; Morita et al. 1999). The file holds only the PaP and PPI groups, not their points. They add nothing measurable: with them, logistic regression scores -0.0008 ROC AUC (SE 0.0002) and gradient boosting -0.0003 (SE 0.0005), 30 splits (3 folds x 10). The PaP group is missing for 238 kept patients and the FPN for 399 (3 of them set missing with their impossible LDH): both need bloods. Kept missing.
        - Bloods missing and bloods drawn after entry, kept with a note; the model numbers in this bullet were(measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count (LEAK-10, the clause for values read at a later pull; the curator's case-by-case call, review issue 1). The blood results count when "available within 72 h" of entry, and they are missing for whole patients: 210 of the 1,829 kept have none (174 in inpatient units). Those died on days 0-2 in 20.5% of cases against 2.0% of the others, so the gap carries some of the outcome, and 33 patients with bloods died within 72 hours, so some values postdate the prediction point; which ones is not in the file. The gap is mostly fixed before entry: for patients without capacity bloods were recorded only when taken for routine care (protocol), and the 212 of the file's patients without bloods are about as many as the 223 enrolled without capacity (2021 paper; capacity is not in the file). The traceable part shows no gain: a no-bloods flag adds +0.0004 ROC AUC to logistic regression on the clinician's estimate and PPS (ahead on 26 of 30 splits), and missing-value indicators make logistic regression on all features worse (log loss +0.0144, ahead on 1 of 30; ROC AUC -0.0067). The values themselves carry the patient's state at entry: dropping the bloods, PaP and FPN costs logistic regression 0.014 log loss (28 of 30) and 0.016 ROC AUC (30 of 30), LightGBM 0.024 ROC AUC. Marker `Class-dependent Recording` on the record. Revisit if the capacity flag or the draw dates are released.
        - Impossible lab values set missing (CLEAN-11): LDH 1.3, 3.1 and 3.2 U/L on three inpatient rows (the next value is 30, the middle half 251-571; likely another unit, not converted as it is unconfirmed) and their `fpn_survival_30d`, computed from them; a white count of 0 on a row with every other blood value missing. Lab floors and caps stay as published (ALT 7, CRP 4, LDH 3001 for "> 3000"), as do 11 rows whose lymphocyte and neutrophil counts exceed the white count.
        - Better than the clinician on log loss (TP-4) (measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count): against the death rate of each of the clinician's ten weeks levels (training rows, log loss 0.4979), logistic regression on all features scores 0.4598 (7.7% lower, ahead on 29 of 30 splits) and 0.4454 without missing-value indicators (10.5%, 29 of 30); untuned LightGBM scores 0.5624, worse than the rates, from overconfident probabilities on about 1,200 training rows (its ROC AUC 0.850 and the within-level ranking show the signal). 30 splits (3 folds x 10), all 1,829 patients.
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
    target = "died_within_30_days"
    problem_type = "binary_classification"
    metric = Metric.fallback(
        reason=(
            "No single source metric. The 2021 paper reports C-statistics (PaP 0.771, PPS 0.757, FPN C-index 0.684) "
            "and the % correct of three bands (CPS 62.5%, PPI 54.2%); the 2022 paper the % correct of three bands, "
            "PPV and sensitivity for death within a week, and Brier scores and the IPA for the probabilities. "
            "Several metrics and no one deliberate choice (MET-5), so the fallback ROC AUC for the binary 30-day "
            "target, the papers' C-statistic for a binary outcome."
        )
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
        give no order, so the forced random split would follow as well.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_excel(raw_dir / RAW_FILE, sheet_name="data")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = _renamed(raw)
        # 1. rows: the patients with a clinician's estimate (USE-7) and a known 30-day outcome (one censored on day 4)
        df = df[df["clinician_survival_30d"].notna()]
        df = df[df["died"].eq(1) | df["days_followed"].ge(HORIZON_DAYS)]
        # 2. the target: death before day 30 after study entry
        died = df["died"].eq(1) & df["days_followed"].lt(HORIZON_DAYS)
        df = df.assign(**{self.target: died.map({True: "Yes", False: "No"})})
        # 3. codes to words and numbers (the PaP's group B relabelled 30-70%, as the score defines it)
        df = decode(df, CODE_LABELS)
        # 4. outcomes, the row number, and columns that are copies of others
        return drop_columns(df, list(DROPPED_COLUMNS))

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            ordinal=ORDINAL_LEVELS,
            categorical=["setting", *YES_NO_FIELDS],
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        from sklearn.metrics import roc_auc_score

        full = _renamed(raw)
        cohort = full[full["clinician_survival_30d"].notna()]

        def died_by(days: int) -> pd.Series:
            return cohort["died"].eq(1) & cohort["days_followed"].lt(days)

        def known_at(days: int) -> pd.Series:
            return cohort["died"].eq(1) | cohort["days_followed"].ge(days)

        # 1. the candidate targets
        band = np.select([died_by(14), died_by(56)], ["days (0-13)", "weeks (14-55)"], default="months (56+)")
        band_counts = pd.Series(band[known_at(56).to_numpy()]).value_counts()
        targets = pd.DataFrame(
            {
                "definition": {
                    "death within 30 days (shipped)": "died and days_followed < 30",
                    "death within 60 days": "died and days_followed < 60",
                    "the 2022 paper's three bands": "death on days 0-13 / 14-55 / later or alive",
                },
                "patients with a known outcome": {
                    "death within 30 days (shipped)": int(known_at(30).sum()),
                    "death within 60 days": int(known_at(60).sum()),
                    "the 2022 paper's three bands": int(known_at(56).sum()),
                },
                "positives or classes": {
                    "death within 30 days (shipped)": f"{int(died_by(30).sum()):,}",
                    "death within 60 days": f"{int(died_by(60).sum()):,}",
                    "the 2022 paper's three bands": ", ".join(f"{k} {v:,}" for k, v in sorted(band_counts.items())),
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

        # 4. the dropped columns and why
        dropped = pd.Series(DROPPED_COLUMNS, name="why").rename_axis("column").to_frame()
        return [
            Decision(
                "Target: death within 30 days of study entry",
                "The clinicians' probability estimate, the PaP score and the FPN column kept are all for 30 days, so "
                "the model corrects an estimate of its own target. 60 days (beside SUPPORT's 2-month task) and the "
                "2022 paper's three bands are the alternatives. Patients with a clinician's estimate.",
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
            Decision("Dropped columns", "Outcomes, the row number and copies of other columns.", dropped),
        ]
