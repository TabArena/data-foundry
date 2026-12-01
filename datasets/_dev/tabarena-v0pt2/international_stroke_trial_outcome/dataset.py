"""Curated dataset definition for `international_stroke_trial_outcome` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
    decode,
    set_missing,
)

# The randomisation form (IST_variables.csv, "Randomisation data"), renamed, and the target. Every other column of the
# file comes from the 14-day/discharge form, the 6-month follow-up or the trial's derived variables and is left out.
RANDOMISATION = {
    "HOSPNUM": "hospital",
    "RDELAY": "hours_since_onset",
    "RCONSC": "conscious_level",
    "SEX": "sex",
    "AGE": "age",
    "RSLEEP": "symptoms_on_waking",
    "RATRIAL": "atrial_fibrillation",
    "RCT": "ct_before_randomisation",
    "RVISINF": "infarct_visible_on_ct",
    "RHEP24": "heparin_within_24h",
    "RASP3": "aspirin_within_3d",
    "RSBP": "systolic_bp",
    "RDEF1": "deficit_face",
    "RDEF2": "deficit_arm_hand",
    "RDEF3": "deficit_leg_foot",
    "RDEF4": "deficit_dysphasia",
    "RDEF5": "deficit_hemianopia",
    "RDEF6": "deficit_visuospatial",
    "RDEF7": "deficit_brainstem_cerebellar",
    "RDEF8": "deficit_other",
    "STYPE": "stroke_subtype",
    "RDATE": "randomisation_month",
    "HOURLOCAL": "local_hour",
    "MINLOCAL": "local_minute",
    "DAYLOCAL": "local_weekday",
    "RXASP": "trial_aspirin",
    "RXHEP": "trial_heparin",
    "COUNTRY": "country",
    "OCCODE": "six_month_outcome",
}
YES_NO = {"Y": "yes", "N": "no"}
DEFICITS = [c for c in RANDOMISATION.values() if c.startswith("deficit_")]
FLAGS = [
    "symptoms_on_waking",
    "atrial_fibrillation",
    "ct_before_randomisation",
    "infarct_visible_on_ct",
    "heparin_within_24h",
    "aspirin_within_3d",
    "trial_aspirin",
]
# The codebook's words for its codes (CLEAN-12). RXHEP: "M is coded as H=high in pilot", so H is the medium dose.
CODE_LABELS = {
    "conscious_level": {"F": "fully alert", "D": "drowsy", "U": "unconscious"},
    "sex": {"M": "male", "F": "female"},
    "stroke_subtype": {"TACS": "TACS", "PACS": "PACS", "POCS": "POCS", "LACS": "LACS", "OTH": "other"},
    "trial_heparin": {"N": "none", "L": "low dose", "M": "medium dose", "H": "medium dose"},
    # not recovered (3) and recovered (4) merge into independent: the recovery answer barely follows the patient's
    # data and mostly the country's answering habit (curator's decision, 2026-11-30)
    "six_month_outcome": {1: "dead", 2: "dependent", 3: "independent", 4: "independent"},
    **{c: {**YES_NO, "C": "can't assess"} for c in DEFICITS},
    **dict.fromkeys(FLAGS, YES_NO),
}
# RDATE is written with Polish month abbreviations ("paź-95"), in the file's cp1250 encoding.
MONTHS = {
    "sty": 1,
    "lut": 2,
    "mar": 3,
    "kwi": 4,
    "maj": 5,
    "cze": 6,
    "lip": 7,
    "sie": 8,
    "wrz": 9,
    "paź": 10,
    "lis": 11,
    "gru": 12,
}
# The ordinal scales, lowest level first (CLEAN-14); the target's classes from worst to best.
ORDINAL_LEVELS = {
    "conscious_level": ["unconscious", "drowsy", "fully alert"],
    "trial_heparin": ["none", "low dose", "medium dose"],
    "six_month_outcome": ["dead", "dependent", "independent"],
}


class InternationalStrokeTrialOutcome(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Six months after a clinically suspected acute stroke, will a patient be dead, dependent on others or "
            "independent, judged from the randomisation form at a hospital the model has not seen?"
        ),
        use_case=(
            "At admission, once the stroke physician has examined the patient and graded consciousness (the "
            "randomisation program computes the stroke subtype from the form), a model refines the six-month "
            "prognosis for patients at hospitals outside the trial, to inform the family, plan rehabilitation and "
            "discharge, or select patients for a trial."
        ),
        row=(
            "One of 19,285 patients with a suspected ischaemic stroke and no clear indication for or against the trial "
            "drugs, randomised within 48 hours of onset in the International Stroke Trial (IST-1), 1991-1996, at 464 "
            "hospitals in 36 countries; 150 patients with no six-month outcome are left out."
        ),
        predicted=(
            "The six-month outcome from a blinded follow-up, a postal questionnaire answered by the patient (a "
            "telephone interview in Italy): dead (22%), dependent on others for daily activities (41%) or "
            "independent (37%). Dependency is the patient's own answer and its share varies by country (dead, "
            "dependent, independent: UK 27/52/21%, Poland 30/24/47%, Sweden 12/29/58%)."
        ),
        known=(
            "Age, sex, hours since onset, symptoms on waking, consciousness, eight neurological deficits, the "
            "Oxfordshire stroke subtype, blood pressure, atrial fibrillation, prior aspirin or heparin, whether a CT "
            "was done and showed an infarct, the country, the month and local time, and the trial drugs allocated."
        ),
        split=(
            "Whole hospitals are held out, so the test data stands for the patients of hospitals the model has never "
            "seen. Not tested: a later period at a known hospital, and a hospital in a country outside the trial "
            "(holding out whole countries scores log loss 0.89-0.93 against 0.867, depending on where the UK falls)."
        ),
        changes=(
            "We keep only the randomisation form, drop the 150 patients without an outcome, and record the infarct "
            "on CT as unknown for the 6,373 patients who had no CT before randomisation."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are the randomisation form, as at admission; the trial enrolled only patients with no clear "
            "indication for, or contraindication to, aspirin or heparin; care predates thrombolysis and thrombectomy; "
            "the form lacks pre-stroke dependency and a severity score; dependency is self-reported and varies by "
            "country. `country` (0.02 log loss, 84% on dependency, two thirds of the lead over a simple clinical "
            "model) may partly encode that: accepted."
        ),
    )

    # Dataset
    unique_name = "international_stroke_trial_outcome"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1186/1745-6215-12-101",
            license="CC BY (the article, per Europe PMC at screening; not re-read)",
            year="2011",
            bibtex="""
                @article{sandercock2011ist,
                  title = {The International Stroke Trial database},
                  author = {Sandercock, Peter A. G. and Niewada, Maciej and Cz{\\l}onkowska, Anna and {International Stroke Trial Collaborative Group}},
                  journal = {Trials},
                  volume = {12},
                  pages = {101},
                  year = {2011},
                  doi = {10.1186/1745-6215-12-101}
                }
            """,
        ),
        Source(
            role="copy",
            platform="Other",
            name="Edinburgh DataShare, International Stroke Trial database (version 2)",
            url="https://doi.org/10.7488/ds/104",
            license="ODC-By (Open Data Commons Attribution License)",
            year="2011",
            files=("IST_corrected.csv",),
        ),
    )
    split_leaf = "L-PLACE.groups"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the prognosis is made at hospitals the trial did not include, so whole hospitals are held out (464
        hospitals, 1 to 524 patients each). The rows carry the month of randomisation (January 1991 to May 1996), and
        the use case also meets later patients, but the step from 1990s care to today's is not one a window inside
        1991-1996 can test, so the split does not weigh the dates (the month is worth 0.0004 log loss, and the
        independent share drifts from 33% in 1993 to 41% in 1996). Not tested: a later period at a known hospital,
        and a hospital in a country outside the trial: only 1-5% (2.4% on average) of a fold's test rows come from a
        country absent from its training rows, and holding out whole countries scores log loss 0.89-0.93 against
        0.867, depending on where the UK falls (LightGBM, 3 repeats of 3 folds), so the score does not stand for a
        new country.
        """,
    )
    download_description = """
        Edinburgh DataShare (https://doi.org/10.7488/ds/104; the item https://datashare.ed.ac.uk/handle/10283/124) answers automated requests with HTTP 403. Fetch the files in a browser from the item page, or from the Internet Archive's copies of the same URLs (snapshot of 2024-08-22; checked to give the same checksums on 2026-11-30):

        mkdir -p local-data-warehouse/international_stroke_trial_outcome && cd local-data-warehouse/international_stroke_trial_outcome
        B=https://web.archive.org/web/20240822003411id_/https://datashare.ed.ac.uk/bitstream/handle/10283/124
        wget -O IST_corrected.csv "$B/IST_corrected.csv?sequence=5&isAllowed=y"
        wget -O IST_variables.csv "$B/IST_variables.csv?sequence=9&isAllowed=y"
        wget -O license_text "$B/license_text?sequence=12&isAllowed=y"
        sha256sum -c <<EOF
        a350aed2329bbcde23c05caaa96b9275b44b017adecc2fd02231d590454695d5  IST_corrected.csv
        bab564a5e44328d4c8c1cce534d029366d2847c79548d8a5de5f00f2d1bbcf8c  IST_variables.csv
        48d327284f2e0eb65312be37199ca20695eae409777e9aca99156ec309959626  license_text
        EOF
    """
    curation_comments = """
        We start with IST_corrected.csv (version 2, the corrected file; 19,435 patients x 112 columns) of the International Stroke Trial database on Edinburgh DataShare, documented by Sandercock et al. (Trials 12:101, 2011; erratum Trials 13:24, 2012), with the codebook IST_variables.csv.

        - Prediction point: the randomisation form, completed by the physician at entry within 48 hours of onset (`hours_since_onset` 1 to 48), after the examination, the consciousness grading, the Oxfordshire classification and any CT, with the trial drugs allocated by the randomisation itself. Everything later is left out: the 14-day/discharge form (treatments given, final diagnosis, recurrent strokes, discharge, death; DASP14 to DDEADX), the 6-month follow-up (FDEAD to FOAC), the derived outcome indicators (DIED, TD, SET14D, ID14, DEAD1-8, H14 to NCB14), compliance (NCCODE, CMPLASP, CMPLHEP) and the form dates (FU1_RECD, FU2_DONE, FU1_COMP).
        - EXPDD, EXPD6 and EXPD14 are the trial's predicted probabilities of death or dependence at six months, death at six months and death at 14 days, from a model the codebook does not describe (possibly fit on these outcomes, LEAK-27); left out. EXPDD is the trial's own baseline formula: dead-or-dependent ROC AUC 0.788 against 0.816 for LightGBM on the hospital folds.
        - Release files: the original version of the data (IST_data, with errors in the event dates that the erratum describes) is superseded by the corrected file; the tab-delimited copy repeats it; the papers, the protocol and the commentary are documentation. Only IST_corrected.csv is read.
        - Target: OCCODE ("Six month outcome (1-dead/2-dependent/3-not recovered/4-recovered/8 or 9 - missing status"); the file has 0 (97 patients) and 9 (53) for a missing status, and those 150 are dropped. Three ordered classes (curator's decision, 2026-11-30): dead, dependent, and independent, which merges OCCODE 3 (not recovered) and 4 (recovered); dead or dependent is the trial's primary outcome, and the three classes are that outcome with death split out (Sandercock et al. 2011), roughly the modified Rankin bands 6, 3-5 and 0-2. The outcome code is built from two yes/no answers of the follow-up form besides death: dependent (FDENNIS) takes precedence, and an independent patient is not recovered or recovered by the recovery answer (FRECOVER). The recovery answer barely follows the patient's data (LightGBM 1.1% better than its shares, hospital folds) and the country explains more than everything else, so that boundary records how each country answered rather than how the patient fared; this measurement supports the merge. The dependency answer follows the patient's data (17.8% better than its shares), and the country adds a fifth of that gain, which may be care, case mix or answering habit; accepted, as most of the signal is the patient's (approximate fit). Three-class shares 22%, 41% and 37%. Worth benchmarking (TP-4): LightGBM log loss 0.867 under the hospital folds against 0.965 for the outcome shares of each subtype and consciousness level (LightGBM's loss 10-12% below the rates', 9 of 9 folds) and 1.067 for the class shares. Collected six months after randomisation by a postal questionnaire to the patient, in Italy by a telephone interview, blinded to the treatment (Sandercock et al. 2011 and the trial report, Lancet 1997, per the screening; not re-read). OCCODE 2 includes 128 patients whom the follow-up form records as dead (FDEAD Y), whose death "is not necessarily within 6 months"; the source's code is kept; with 29 whose dependency answer is unknown (FDENNIS U), 157 dependent labels (0.8%) are the source's imputation; the 128 died on days 184-567; OCCODE 2 also holds 421 patients whose follow-up form says recovered (FRECOVER Y), as dependence takes precedence. Only death means the same in every country: dependency is the patient's own postal answer, and its share varies by country (dead, dependent, independent: UK 27/52/21%, Poland 30/24/47%, Sweden 12/29/58%); the corrected file has no column for the follow-up method (FMETHOD is in the codebook only). Under the hospital split the country is worth about 0.02 log loss (three classes: 0.867 with it, 0.889 without; tuned 0.8628 against 0.8840, worse without on 9 of 9 splits), which may partly encode how the outcome was assessed: about 84% of its worth sits on the dependency boundary (0.0170 on dependent against independent, 0.0033 on dead against alive), it makes up about 0.020 of the 0.032 lead over a 10-input logistic regression (age, consciousness, 8 deficits), it may partly encode each country's follow-up and answering habit, and its worth differs by method, from 0.009 (kNN) to 0.023 (MLP), swapping the MLP and the random forest in a six-family test. It stays (curator's decision, 2026-11-30, confirmed 2026-12-01), as a new hospital's country is known, and without it the other inputs name a patient's country no better than the largest country does (33.1-34.5% against 32.4%).
        - `infarct_visible_on_ct` (RVISINF, "Infarct visible on CT (Y/N)") is N for 6,410 of the file's 6,411 patients without a CT before randomisation (6,373 of them with an outcome), so its N mixed "no infarct seen" with "not scanned"; it is made missing where `ct_before_randomisation` is no (the one such patient with Y, a contradiction, too). `ct_before_randomisation` stays a feature.
        - Pilot phase: the first 984 patients (January 1991 to March 1993) were entered on the pilot form, which had no atrial fibrillation and no prior aspirin ("not coded for pilot phase"), and for 344 of them no prior heparin; these stay missing. The pilot coded the medium heparin dose as H ("M is coded as H=high in pilot"), merged into the medium dose.
        - `local_hour` and `local_minute` (HOURLOCAL, MINLOCAL, the local time of randomisation) are 99 for 348 patients: missing. `local_weekday` (DAYLOCAL, "Estimate of local day of week (assuming RDATE is Oxford)") is coded 1 to 7 and the codebook does not name the days; the counts (1,751 and 2,050 for 1 and 7 against 2,943 to 3,314 for the others) suggest 1 is Sunday. It is a cycle, so it stays numeric. The local hour, minute and weekday are trial artefacts with no prognostic meaning (dropping them lowered log loss by 0.0006 on the three classes, within noise); they stay, as known at the prediction point.
        - `randomisation_month` (RDATE, year and month) is written with Polish month abbreviations in the file's cp1250 encoding ("paź-95") and parsed to the month. It is known at the prediction point and stays a feature.
        - `hospital` (HOSPNUM, 466 hospitals in the file, 464 with an outcome) is the group column, never a feature; the numbers follow roughly the order in which hospitals joined (rank correlation with a hospital's first month 0.91). `country` (36) stays a feature, as a new hospital's country is known; CNTRYNUM, its numeric code, is left out.
        - The deficits (RDEF1-8) keep "can't assess" (C) as a level of its own. The Oxfordshire subtype is computed by the randomisation program from the deficits and consciousness, not written by the physician: of the 18,660 patients who share their deficits and consciousness with another patient, no such group holds two subtypes, and a gradient-boosted model predicts the subtype from them at 98.7% accuracy (every LACS patient is fully alert, every TACS has two or three of the face, arm and leg deficits). It stays: not an exact copy, and dropping it changed log loss by +0.0002 on the three classes.
        - The allocated trial drugs (`trial_aspirin`, `trial_heparin`) are set by the randomisation and known at the prediction point; kept, a trial allocation with no counterpart outside the trial; dropping both changes log loss by +0.0002. The trial found small effects on this outcome (Lancet 1997).
        - No duplicate rows; one pair of patients shares every randomisation value except the hospital, the month and the local hour, minute and weekday.
        - Codes get the codebook's words (CLEAN-12): Y/N flags yes/no; consciousness fully alert, drowsy, unconscious (ordered); the subtype keeps the Oxfordshire abbreviations (TACS, PACS, POCS, LACS; OTH as other); heparin none, low dose, medium dose (ordered).
        - Dated care (`Outdated`, a note): the patients were treated before thrombolysis (14 of them got it) and thrombectomy, and the form has no NIHSS; today's prognosis would add these. The task, a prognosis at admission, is still made.
    """

    # Task
    target = "six_month_outcome"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason="The data paper (Sandercock et al. 2011) offers the data for planning trials and sample-size "
        "calculations and names no prediction metric; the trial report (Lancet 1997) compared the share dead or "
        "dependent between the treatment arms, not a prognosis; the DataShare page and the codebook name none. The "
        "three-class outcome is scored with the multiclass fallback (MET-1, MET-8).",
    )
    grouping = Grouping(
        on="hospital",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a hospital that randomised patients into IST-1 (464 hospitals with an outcome, in 36 countries, 1 to 524 patients each; each hospital lies in one country). A six-month prognosis at admission is made at hospitals that were not in the trial, whose case mix and care differ, so whole hospitals are held out and the model is not told the hospital; the inputs are the baseline form ("the least biased assessment of the patient characteristics is that recorded at baseline, before randomisation", Sandercock et al. 2011). Each patient is one prediction.
        """,
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / "IST_corrected.csv", encoding="cp1250", low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        # Only the randomisation form and the target (curation notes), renamed
        df = raw[list(RANDOMISATION)].rename(columns=RANDOMISATION)
        # Patients without a six-month outcome (OCCODE 0 or 9) have no target
        df = df[df["six_month_outcome"].isin([1, 2, 3, 4])].copy()
        # Infarct visible on CT is unknown, not "no", without a CT before randomisation
        df.loc[df["ct_before_randomisation"].eq("N"), "infarct_visible_on_ct"] = np.nan
        # Local time 99: missing
        df = set_missing(df, {"local_hour": [99], "local_minute": [99]})
        # Month of randomisation, from the Polish abbreviations
        month = df["randomisation_month"].str[:-3].map(MONTHS)
        assert month.notna().all()
        year = 1900 + df["randomisation_month"].str[-2:].astype(int)
        df["randomisation_month"] = year.astype(str) + "-" + month.astype(int).astype(str).str.zfill(2)
        # The codebook's words
        return decode(df, CODE_LABELS)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=["sex", "stroke_subtype", "country", *FLAGS, *DEFICITS],
            ordinal=ORDINAL_LEVELS,
            datetime={"randomisation_month": "%Y-%m"},
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        ct = pd.crosstab(raw["RCT"], raw["RVISINF"]).rename_axis(index="RCT", columns="RVISINF")
        return [
            Decision(
                title="Infarct on CT is unknown without a CT",
                why=(
                    "The codebook codes RVISINF Y/N only, and the patients without a CT before randomisation (RCT N) "
                    "are N but one, so N meant both 'no infarct seen' and 'not scanned'. It is made missing for them; "
                    "whether a CT was done stays its own feature."
                ),
                evidence=ct,
            )
        ]
