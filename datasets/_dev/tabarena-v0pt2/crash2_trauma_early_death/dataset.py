"""Curated dataset definition for `crash2_trauma_early_death` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    GroupBasis,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
    drop_columns,
)

LABEL_DAYS = 28
"""The trial's primary outcome is death in hospital within four weeks; the outcome form closes at discharge, transfer
or day 28 after randomisation, whichever comes first."""

CAUSE_CLASSES = {"head injury": "Head injury death", "bleeding": "Bleeding death"}
"""The outcome form's main cause of a death within 28 days, as the target's classes; the other five codes (multi
organ failure, other, pulmonary embolism, myocardial infarction, stroke) are "Other death", and a patient not dead in
hospital by day 28 is "Alive"."""

# The baseline items of the entry form (questions 4 to 14), read before randomisation: the model inputs, renamed.
BASELINE = {
    "sex": "sex",
    "age": "age",
    "injurytime": "hours_since_injury",
    "injurytype": "injury_type",
    "sbp": "systolic_bp",
    "rr": "respiratory_rate",
    "cc": "capillary_refill_time",
    "hr": "heart_rate",
    "gcseye": "gcs_eye",
    "gcsmotor": "gcs_motor",
    "gcsverbal": "gcs_verbal",
    "gcs": "gcs_total",
}

# Every other column of crash2.dta, with the reason it is not a feature.
DROPPED_COLUMNS = {
    "entryid": "database number of the entry form, issued in order of randomisation (Spearman 0.98 with the date)",
    "source": "how the entry form reached the trial centre (telephone, e-mail, web form): a trial procedure the "
    "clinician of the use case does not have, and a proxy of the site",
    "trandomised": "randomisation date: dates the row; in a random split a proxy of the site's enrolment period",
    "outcomeid": "database number of the outcome form (missing for the 80 patients without one)",
    "ddeath": "outcome form: date of death (builds the target)",
    "cause": "outcome form: main cause of death (builds the target)",
    "scauseother": "outcome form: cause of death in words",
    "status": "outcome form: discharged, still in hospital or transferred, if alive",
    "ddischarge": "outcome form: date of discharge, transfer or day 28",
    "condition": "outcome form: dependency at discharge, if alive",
    "ndaysicu": "outcome form: days in intensive care",
    "bheadinj": "outcome form: significant head injury, judged during the stay",
    "bneuro": "outcome form: neurosurgery done",
    "bchest": "outcome form: chest surgery done",
    "babdomen": "outcome form: abdominal surgery done",
    "bpelvis": "outcome form: pelvic surgery done",
    "bpe": "outcome form: pulmonary embolism",
    "bdvt": "outcome form: deep vein thrombosis",
    "bstroke": "outcome form: stroke",
    "bbleed": "outcome form: surgery for bleeding",
    "bmi": "outcome form: myocardial infarction",
    "bgi": "outcome form: gastrointestinal bleeding",
    "bloading": "outcome form: complete loading dose of the trial drug given",
    "bmaint": "outcome form: complete maintenance dose of the trial drug given",
    "btransf": "outcome form: blood products transfused",
    "ncell": "outcome form: units of red cells transfused",
    "nplasma": "outcome form: units of fresh frozen plasma transfused",
    "nplatelets": "outcome form: units of platelets transfused",
    "ncryo": "outcome form: units of cryoprecipitate transfused",
    "bvii": "outcome form: recombinant factor VIIa given",
    "boxid": "treatment box number, half of the patient's trial number; a box of eight packs went to one hospital",
    "packnum": "treatment pack number within the box, the other half of the patient's trial number",
}

GCS_PARTS = ["gcseye", "gcsmotor", "gcsverbal"]
"""The Glasgow Coma Scale parts. The dictionary's ranges start at 1, and a 0 stands for a part not assessed: 1,642 rows
have a part of 0; in 1,639 all three parts are 0 and the total differs from their sum; in 3 only the verbal part is 0
and the total equals eye + motor, so those 3 totals were summed with a part not assessed and are set missing too."""


class Crash2TraumaEarlyDeath(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a bleeding trauma patient die in hospital within four weeks, and if so, of a head injury, of "
            "bleeding or of another cause?"
        ),
        use_case=(
            "An emergency clinician, at the first assessment of an adult trauma patient who is bleeding or at risk "
            "of it, estimates the risk of early death from a few bedside measurements to triage the patient, as the "
            "CRASH-2 prognostic model was built to do (Perel et al. 2012); the risk per cause points to the decision: "
            "imaging and neurosurgery for a head injury, haemorrhage control and transfusion for bleeding."
        ),
        row=(
            "One adult trauma patient with, or at risk of, significant bleeding, enrolled within eight hours of "
            "injury at one of 274 hospitals in 40 countries (CRASH-2 trial, May 2005 to January 2010)."
        ),
        predicted=(
            "Whether the patient dies in hospital within 28 days of randomisation, and the main cause of death the "
            "hospital's clinician gave: alive (84.7%), head injury death (6.1%), bleeding death (5.3%), other "
            "death (3.9%)."
        ),
        known=(
            "Age, sex, hours since injury, blunt or penetrating injury, systolic blood pressure, respiratory rate, "
            "capillary refill time, heart rate and the Glasgow Coma Scale with its three parts, as written on the "
            "entry form before randomisation."
        ),
        split=(
            "Random patients. The release withholds the hospital and the country, so no test fold can hold out "
            "a hospital, which is what the use case meets."
        ),
        changes=(
            "We keep only the entry-form items and drop the outcome form (deaths, surgery, transfusions, the trial "
            "drug's doses), the trial numbers and the randomisation date; the 80 patients without an outcome form "
            "and 3 deaths without a date are left out."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are what the clinician has at the bedside and the label is the 28-day outcome by main cause "
            "of death, but the test hospitals are seen in training, not new as in use, and Other death is partly "
            "site-dependent; the country's income level, a published predictor, is withheld; deaths after transfer "
            "are unseen; the cause is one clinician's attribution; only bleeding has a published model."
        ),
    )

    # Dataset
    unique_name = "crash2_trauma_early_death"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.17037/DATA.10",
            license=(
                "CC BY 3.0 (LSHTM Data Compass record 34: 'Creative Commons: Attribution 3.0'); released by the "
                "CRASH-2 trials unit through freeBIRD (Bank of Injury and Emergency Research Data, LSHTM)"
            ),
            year="2015",
            bibtex="""
                @misc{crash2data2015,
                  title = {{CRASH-2} - Clinical Randomisation of an Antifibrinolytic in Significant Haemorrhage},
                  author = {{CRASH-2 Collaborators}},
                  publisher = {London School of Hygiene \\& Tropical Medicine},
                  year = {2015},
                  doi = {10.17037/DATA.10},
                  howpublished = {\\url{https://datacompass.lshtm.ac.uk/id/eprint/34/}},
                  note = {Dataset, released through freeBIRD}
                }
            """,
        ),
        Source(
            role="copy",
            platform="Other",
            name="hbiostat crash2",
            url="https://hbiostat.org/data/repo/crash2.html",
            license=(
                "hbiostat.org/data: 'Permission is granted to anyone wishing to use the data sets provided here', "
                "citing the original paper and noting 'Data obtained from http://hbiostat.org/data courtesy of the "
                "Vanderbilt University Department of Biostatistics'; the data itself is CC BY 3.0 (the publication)"
            ),
            files=["crash2.dta"],
        ),
    )
    data_tags = ()
    split_leaf = "L-PLACE.random"
    group_basis = GroupBasis(
        """
        the use case predicts for patients of hospitals the model has not seen (Perel et al. 2012 validate the
        model on another country's trauma registry), but the release withholds the hospital and the country, which
        the trials unit gives only on request. Each treatment box of eight packs went to one hospital, so a box is a
        fragment of a hospital: 2,719 boxes, median 8 patients, a patient's death correlating 0.16 with the
        death rate of the rest of their box. Overlap left: test patients have patients of their own hospital in
        training. On the four classes (LightGBM, 3 folds x 3 repeats, log loss, 2026-12-12), folds grouped by box
        cost +0.0014 against random folds and blocks of 10 or 50 consecutive boxes +0.003, about one SE; the training
        rows' per-cause death rates of the patient's box improve log loss by 0.006 (SE 0.0006), mostly for Other death
        (one-against-rest ROC AUC +0.026; bleeding +0.006, head injury +0.001), so Other death is partly
        site-dependent. On all-cause death (the binary target shipped until 2026-12-01) the box rate adds +0.002 to
        +0.004 ROC AUC, depending on the model. These are lower bounds of the optimism for a new hospital: leaving the
        test quarter's neighbourhood of 25 boxes either side out of random training costs +0.005 to +0.025 log loss
        (mixed with time). Calibration at a new hospital, where Perel's income term is missing, is not measured.
        """,
    )
    time_basis = TimeBasis(
        "ForcedIIDFromTemporal",
        """
        patients enrolled one by one from May 2005 to January 2010, each dated by randomisation; a model at the first
        assessment is used on later patients, but the use case's question is a new hospital, which the release cannot
        key (Group basis). Later patients are untested. On the four classes and log loss (LightGBM, 2026-12-12),
        forward against contemporaneous training reads flat or not flat depending on the windows (whole half-years
        +0.004, +0.000, +0.005; the probe's rule, whose newest window is January 2010 alone, flat), and the quarterly
        forward gap (+0.002 to +0.022 against random training) mostly vanishes when training rows from the test
        quarter's box neighbourhood are left out of the control, so time and site cannot be separated without a site
        key; the death rate falls from 19.0% (2005) to 14.7% (2009). Not taken as stationary. The randomisation date
        is dropped: in a random split it stands for a hospital's enrolment period, and it adds +0.001.
        """,
    )
    download_description = """
        mkdir -p local-data-warehouse/crash2_trauma_early_death && cd local-data-warehouse/crash2_trauma_early_death
        wget https://hbiostat.org/data/repo/crash2.dta
        wget https://datacompass.lshtm.ac.uk/id/eprint/34/3/CRASH-2_DataDictionary_PDF.pdf
        # The trials unit's own CSV (CRASH-2 data.csv) is at
        # https://freebird.lshtm.ac.uk/index.php/data-sharing/downloads/crash2/ behind a browser check.
    """
    curation_comments = """
        We start with crash2.dta, the Stata file of the CRASH-2 trial data on hbiostat.org (Vanderbilt Department of
        Biostatistics), made from the trials unit's CSV, read with the trials unit's data dictionary.

        - Prediction point: the first assessment of the patient in the emergency department, when the entry form is
          filled in and the patient randomised (within eight hours of injury); everything on the outcome form is
          later.
        - Provenance: the copy is tied to the trials unit's release by its page ("generously supplied by the freeBIRD
          Bank of Injury and Emergency Research Data"), its 20,207 patients (the release: 20,211 randomised, 4
          withdrew consent) and its 44 columns, the 44 variables of the trials unit's dictionary with the leading
          type letter dropped (ientryid to entryid). The release's own CSV on freeBIRD sits behind a browser check
          that scripts cannot pass. Data Compass (doi 10.17037/DATA.10) lists the release under CC BY 3.0, issued in
          2015, so the publication year is 2015; the trial ran 2005-2010. The copy was not compared row by row with
          that CSV. Data Compass gives 46 fields; the dictionary and the copy have 44: the withheld treatment code is
          one, the other is unexplained.
        - Files: crash2.dta is read; the hbiostat page also offers crash2.rda (the same data for R, not read) and the
          trials unit's dictionary (CRASH-2_DataDictionary_PDF.pdf, read for the codes, no data).
        - Treatment arm: the release withholds the treatment code (tranexamic acid or placebo; dictionary, page 1), so
          it cannot be a feature. Its effect (death from all causes 14.5% against 16.0%, CRASH-2 Lancet 2010)
          stays in the label as variation the inputs cannot explain. The effect falls mostly on bleeding death (4.9%
          against 5.7%, RR 0.85; all causes RR 0.91; CRASH-2 Lancet 2010), so absolute bleeding risks run high for
          today's treated patients. The trial numbers (box and pack) do not reveal it without the randomisation list.
        - Target, four classes (CC 2026-12-01, Andrej: "the four task target is the most reasonable for triaging
          since it is the one that actually can steer treatment decisions"), in place of the binary death within 28
          days shipped until 2026-12-01: a death the outcome form dates at most 28 days after randomisation (the
          trial's primary outcome; 3,076 of 20,124 patients, 15.3%, the death count Perel et al. 2012 give for 20,127
          patients) is split by the form's main cause of death: Head injury death 1,224 (6.1%), Bleeding death 1,063
          (5.3%), Other death 789 (3.9%: multi organ failure 442, other 266, pulmonary embolism 39, myocardial
          infarction 29, stroke 13); every other patient is Alive, 17,048 (84.7%). Ten deaths dated 30 to 397 days
          after randomisation are Alive: alive at day 28. Every death within 28 days has a cause: one main cause,
          ticked by the hospital's clinician from seven codes; the "other" code's free text holds sepsis, ARDS,
          respiratory failure, 25 texts naming both a head injury and bleeding ("bleeding & head injury"), about 14
          naming a single head-injury or bleeding cause (kept as the clinician ticked) and 14 "Missing data", so Other
          death is a mixed class. Three classes of exactly no death, head-injury death and bleeding death would drop
          the 789 other deaths by their outcome, an easier task than in use; all-cause death read off the four classes (one
          minus the probability of Alive) scores as the binary task did (LightGBM, 3 folds x 3 repeats, ROC AUC 0.839
          against 0.840; 2026-11-30).
        - Rows left out: the 80 patients without an outcome form (no label), and 3 patients whose outcome form gives a
          cause of death (multi organ failure) but no date and no discharge, so the day of death is unknown.
        - Transfers: 1,388 patients transferred alive to another hospital (8.1% of Alive) are Alive, because the
          trial's protocol fixes the endpoint as death in hospital within 28 days; a death after the transfer is not
          seen. nhamcs_ed_death_after_triage drops its transfers instead, because NHAMCS has no source label after a
          transfer (USE-5).
        - Duplicates: 42 sets of identical rows, 46 extra copies, each with its own `entryid`; 38 sets span different
          boxes and dates, so they are distinct patients with coarse vitals; 4 sets share a box and a date; all kept
          (LEAK-19).
        - Dropped: every column of the outcome form (filled in at death, discharge or day 28), the form numbers, the
          trial's box and pack numbers (a box went to one hospital: a site fragment), the form's route to the trial
          centre (a trial procedure and a site proxy) and the randomisation date (in a random split, a hospital's
          enrolment period). The cause of death leaves after it builds the target.
        - Missing values: a Glasgow Coma Scale part of 0 is missing (the dictionary's ranges start at 1). 1,642 rows
          have a part of 0: in 1,639 all three parts are 0 and the total differs from their sum; in 3 only the verbal
          part is 0 and the total equals eye + motor, so those 3 totals are set missing too; the total, recorded in
          all but 26 rows, stays as recorded otherwise. The dictionary's other missing codes (0 or 999 hours since
          injury, 0 or 999 for the blood pressure, 0 for the respiratory rate) do not occur in this copy.
        - Heart and respiratory rates swapped back in 6 rows where the heart rate is under 30/min and the respiratory
          rate 60/min or more, a swap visible in the row.
        - Note: 80 heart rates under 30/min (74 after the swap; median SBP 90, 14 deaths within 28 days); 62 of the
          74 have a systolic BP of 60 mmHg or more, 9 under 60 and 3 none. They and the 30 rows with equal heart and
          respiratory rates are kept as recorded: a slip is not provably impossible in a single row and cannot be
          told from a peri-arrest rate (CC 2026-12-12, Andrej).
        - Note: five patients are recorded under 16 (one aged 1, the next youngest 14; the trial enrolled adults) and
          21 more than eight hours after injury; both kept as recorded.
        - Note: the Glasgow Coma Scale parts and total stay numbers (CLEAN-14): the dictionary gives no words per
          level.
        - Note: the model of Perel et al. 2012 also uses the country's income level and adjusts for the treatment
          allocation, both withheld by the release, and it uses the respiratory rate, a feature here.
        - Note: Ageron et al. 2019 (BMJ Open 9:e026823) model death due to bleeding within 28 days, our Bleeding death
          class, on CRASH-2 patients treated within 3 hours and a French registry (C statistic 0.88 at development,
          0.85 pooled); here bleeding against the rest scores ROC AUC 0.806 (LightGBM, all rows, 2026-12-12), on a
          trial population without the registry's many easy negatives. No published model predicts head-injury or
          other death.
    """

    # Task
    target = "outcome_28_days"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "Perel et al. 2012 (BMJ 345:e5166) predict all-cause death on these patients and Ageron et al. 2019 "
            "(BMJ Open 9:e026823) death due to bleeding, our Bleeding death class; both judge the model by "
            "discrimination (C statistic) and calibration side by side, with no single criterion (MET-5); no source "
            "scores the four classes together, and the trial's own papers test a treatment, not a prediction. A "
            "risk per cause asks for probabilities: the multiclass fallback, log loss (MET-8; CC 2026-12-01, Andrej)."
        )
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_stata(raw_dir / "crash2.dta")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        # 1. Rows without a label: no outcome form (80 patients), or a cause of death without a date (3 patients).
        df = df[df["outcomeid"].notna()]
        df = df[~(df["cause"].notna() & df["ddeath"].isna())]
        # 2. The target: a death dated within 28 days of randomisation (the trial's primary outcome), by its main
        #    cause of death; everyone else is alive at day 28. Both dates are whole days since 1960 in the Stata file.
        died = (df["ddeath"] - df["trandomised"]).le(LABEL_DAYS)
        cause = df["cause"].astype(object)
        assert cause[died].notna().all(), "a death within 28 days without a cause"
        df["outcome_28_days"] = np.where(died, cause.map(CAUSE_CLASSES).fillna("Other death"), "Alive")
        # 3. A Glasgow Coma Scale part of 0 is a part not assessed; a total that equals eye + motor while the verbal
        #    part is 0 was summed with a part not assessed (3 rows), so it is missing too.
        summed_without_verbal = df["gcsverbal"].eq(0) & df["gcs"].eq(df["gcseye"] + df["gcsmotor"])
        df["gcs"] = df["gcs"].mask(summed_without_verbal)
        for column in GCS_PARTS:
            df[column] = df[column].mask(df[column].eq(0))
        # 4. Heart and respiratory rates entered in each other's box: a heart rate under 30/min with a respiratory
        #    rate of 60/min or more (6 rows).
        swapped = df["hr"].lt(30) & df["rr"].ge(60)
        df.loc[swapped, ["hr", "rr"]] = df.loc[swapped, ["rr", "hr"]].to_numpy()
        # 5. Keep the entry-form items and the target; everything else is after the prediction point or an id.
        df = drop_columns(df, list(DROPPED_COLUMNS))
        df = df.rename(columns=BASELINE)
        # 6. The Stata value labels arrive as categories; plain strings here, cast by `_feature_types`.
        for column in ["sex", "injury_type"]:
            df[column] = df[column].astype(object).where(df[column].notna())
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["sex", "injury_type"])
