"""Curated dataset definition for `danish_ed_triage_30day_mortality` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    NonFeature,
    Source,
    SplitPlan,
    TaskSummary,
    TimeBasis,
    decode,
)
from data_foundry.definition.splits import iid_splits

# The eight routine blood tests of the paper's full panel, by our names.
LABS = ["crp", "potassium", "sodium", "haemoglobin", "creatinine", "leukocytes", "albumin", "ldh"]

# The 2010 file (the Acute Admission Database) under our names: training rows only (curator's decision, 2026-12-01).
RENAME_2010 = {
    "k": "potassium",
    "na": "sodium",
    "hb": "haemoglobin",
    "crea": "creatinine",
    "leu": "leukocytes",
    "alb": "albumin",
    "saturation": "oxygen_saturation",
    "respirationsfrekvens": "respiratory_rate",
    "puls": "heart_rate",
    "systoliskblodtryk": "systolic_bp",
    "genindl.1": "readmitted_30d",
    "inddage": "length_of_stay",
    "icustatus": "icu_admission",
    "icutime": "icu_days",
}

# 2010's potassium and creatinine, converted to six or more digits in about four of five rows, go back to the
# laboratory's resolution, so the conversion's number format cannot tell the rows apart (LEAK-13).
LAB_DECIMALS_2010 = {"potassium": 1, "creatinine": 0}

# The triage system of each cohort: HAPT in 2010, DEPT (HAPT customised in 2011) in 2013.
TRIAGE_SYSTEMS = {2010: "HAPT", 2013: "DEPT"}

# The 2013 file (the TRIAGE study) under our names: the rows that are tested.
RENAME_2013 = {
    "k": "potassium",
    "natr": "sodium",
    "hb": "haemoglobin",
    "crea": "creatinine",
    "leu": "leukocytes",
    "alb": "albumin",
    "sat": "oxygen_saturation",
    "rf": "respiratory_rate",
    "puls": "heart_rate",
    "bts": "systolic_bp",
    "LOS": "length_of_stay",
    "ev_intensiv": "icu_admission",
}
VITALS = ["oxygen_saturation", "respiratory_rate", "heart_rate", "systolic_bp"]

# The four triage levels, least urgent first (blue, the fifth and lowest, was excluded by design).
TRIAGE_LEVELS = ["green", "yellow", "orange", "red"]


class DanishEdTriage30dayMortality(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will an adult emergency department patient die within 30 days, given the triage nurse's urgency level, "
            "age, sex, vital signs and the routine blood panel taken in the department (at least two of its eight "
            "tests)?"
        ),
        use_case=(
            "In a Danish emergency department, once the nurse has set the triage level and the routine blood panel "
            "taken in the department is back (about 15 minutes), a model refines the patient's short-term risk so "
            "that staff can correct the triage level and reprioritise who is seen first, the aim of Kristensen et "
            "al. (2017)."
        ),
        row=(
            "One admission from the emergency department of Nordsjaelland University Hospital, Hillerod, between 4 "
            "Sep and 13 Dec 2013 (the TRIAGE study, every admission; tested) or 22 Sep 2009 - 28 Feb 2010 (each "
            "patient's latest admission; training only), with a triage level and a routine blood panel taken (at "
            "least two of its eight tests)."
        ),
        predicted=(
            "Whether the patient died within 30 days of presentation, from the Danish Civil Registration System, "
            "which follows every resident whether admitted or sent home."
        ),
        known=(
            "The triage system (HAPT or DEPT) and its level (green, yellow, orange or red), age, sex, oxygen "
            "saturation, respiratory rate, "
            "heart rate, systolic blood pressure and the eight routine blood tests (C-reactive protein, potassium, "
            "sodium, haemoglobin, creatinine, leukocytes, albumin, lactate dehydrogenase)."
        ),
        split=(
            "Random 2013 admissions, stratified by the outcome, are tested; every split also trains on the 2010 "
            "cohort. The test data stands for patients of the same department in the same months, not a later year."
        ),
        changes=(
            "We test on the paper's 2013 validation cohort and train every split also on the 2010 cohort, with "
            "the triage system as a column; keep patients with at least two of the eight tests; harmonise lab "
            "formats; set impossible values missing; drop columns known only later."
        ),
        fit="approximate",
        fit_reason=(
            "Inputs and a registry outcome match the decision, but 30-day death only proxies urgency, and only "
            "admitted patients with a panel taken are included. One three-month period with no dates in it cannot "
            "test a later year; between 2010 and 2013 the relation measured not flat, and the 2010 training rows "
            "keep each patient's latest admission only. "
            "The curation notes give the fit in full."
        ),
    )

    # Dataset
    unique_name = "danish_ed_triage_30day_mortality"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",  # the authors' Dryad deposit of the paper's data
            url="https://doi.org/10.5061/dryad.m2bq5",
            license="CC0 1.0",  # the Dryad record; the paper itself is CC BY 4.0
            year="2017",
            bibtex="""
                @article{kristensen2017routine,
                  title={Routine blood tests are associated with short term mortality and can improve emergency department triage: a cohort study of {>}12,000 patients},
                  author={Kristensen, Michael and Iversen, Anne Kristine Servais and Gerds, Thomas Alexander and {\\O}stervig, Rebecca and Linnet, Jakob Danker and Barfod, Charlotte and Lange, Kai Henrik Wiborg and S{\\"o}l{\\'e}tormos, Gy{\\"o}rgy and Forberg, Jakob Lundager and Eugen-Olsen, Jesper and Rasmussen, Lars Simon and Schou, Morten},
                  journal={Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine},
                  volume={25},
                  pages={115},
                  year={2017},
                  doi={10.1186/s13049-017-0458-x}
                }
            """,
        ),
    )
    download_description = """
        Dryad asks for a login for every file download (web and API, 2026-11-30), so the files are downloaded by hand:
        log in at https://datadryad.org, open https://doi.org/10.5061/dryad.m2bq5 (version of 2018-11-28) and download
        the whole dataset as one zip, then

        mkdir -p local-data-warehouse/danish_ed_triage_30day_mortality && cd local-data-warehouse/danish_ed_triage_30day_mortality
        mv <download folder>/doi_10_5061_dryad_m2bq5__v20181128.zip . && unzip doi_10_5061_dryad_m2bq5__v20181128.zip
        sha256sum doi_10_5061_dryad_m2bq5__v20181128.zip *.rda
        # bdb0df27b52d6159420c16dd7a9effdc34082d5deb12f10669c9554d477574e7  doi_10_5061_dryad_m2bq5__v20181128.zip
        # 2254d025b1cfe354229d6cee1102a40b7940cd3c152ef520c4b69a39ffee6508  PrimaryDataAkutDB_Upload2017.rda
        # 1046369dfe896a831207397c77ad16e61e83b40d7c54e684207828b43117c758  ValidationDataTriageDB_Upload2017.rda
        md5sum *.rda
        # 9cfaf77268abd74ca71d02c051f70850  PrimaryDataAkutDB_Upload2017.rda (Dryad's file API, 260,836 bytes)
        # dc03e6c8874b1ad9a47b94944904370d  ValidationDataTriageDB_Upload2017.rda (Dryad's file API, 154,313 bytes)

        The R files are exported to CSV with pyreadr (the 2013 file keeps its row names); in R, write.csv(data, ...)
        after load() gives the same values.

        uvx --from pyreadr==0.5.7 --with pandas==3.0.6 python -c "import pyreadr; pyreadr.read_r('PrimaryDataAkutDB_Upload2017.rda')['data'].to_csv('PrimaryDataAkutDB_Upload2017.csv', index=False); pyreadr.read_r('ValidationDataTriageDB_Upload2017.rda')['data'].to_csv('ValidationDataTriageDB_Upload2017.csv', index=True)"
        sha256sum *.csv
        # 34cbb2f0d60489b409eb7d678e33988e9b13cdb1b855638daf8fb2d2a7c5f9b3  PrimaryDataAkutDB_Upload2017.csv
        # ae18a8fc188ffc7815bc8736b9c22bdb7b54583549087e4bc163c17b76b920c7  ValidationDataTriageDB_Upload2017.csv
    """
    curation_comments = """
        We start with the two R files of the authors' Dryad deposit (doi:10.5061/dryad.m2bq5), exported to CSV: PrimaryDataAkutDB (the Acute Admission Database, 22 Sep 2009 - 28 Feb 2010, 6,249 presentations, 21 columns) and ValidationDataTriageDB (the TRIAGE study, 4 Sep - 13 Dec 2013, 6,383 presentations, 18 columns), each with a ReadME (read; their variable lists are all the deposit holds). Plesner et al. (2015), the TRIAGE study's own paper, gives 5 Sep - 6 Dec 2013 and 6,005 included admissions (94.1% of the 6,383 admitted in the period); the dates above are Kristensen's. Both cohorts come from the emergency department of Nordsjaelland University Hospital; the deposit keeps only the paper's variables and no admission time, personal ID or birthday (ReadMEs). The task ships the 2013 cohort only (curator's decision, 2026-12-01); the paper developed its model on 2010 and validated it on 2013 (Methods, "Statistics").

        - Cohorts: the 2010 cohort is never tested but trains in every split, with `triage_system` (HAPT or DEPT) as a column (Andrej, 2026-12-01; after Lennart left 2010 out the same day, review issues 10 and 11; before, both cohorts were pooled, Andrej, 2026-11-30). Measured on the 2013 test folds (3 x 3, log loss): LightGBM 0.1296 trained on 2013 alone, 0.1144 with 2010 (better on 9 of 9 splits; ROC AUC 0.897 to 0.906), logistic regression 0.1147 and 0.1133 (6 of 9); without `triage_system`, the 2013 death rate is overestimated (4.45% predicted against 3.99%) and logistic regression gets worse (0.1161), so the column stays. The test scores only 2013, so the 2010 selection and the change between the periods below shape what a model learns, not what it is scored on. Trained on 2010 and tested on 2013, the stationary-relation test reads not flat in log loss for three models (the time basis), and the two periods differ in more than time: the triage system (HAPT in 2010, DEPT from 2011; red held 3.0% of the 2010 full-panel rows and 0.6% of 2013's), the albumin assay or its calibration (median 42.0 against 37.2 g/L, every 2010 value with six or more digits), the catchment (a closed local hospital; about 39 against 64 rows a day), the 2010 triage copied by hand from paper forms (Barfod et al. 2012), the 2010 laboratory values in two formats (converted or at the laboratory's resolution, the unconverted patients dying at 8.4% against 4.5%), and the selection: 2010 keeps each patient's latest admission only (Barfod: "Patients admitted more than once during the study period were only represented by the latest admission"), a selection on an event after triage. Measured 2026-12-01: the 2010 readmission flag is on 13.9% of the triaged rows, 26.5% of those who died against 13.2% of survivors, and in every tenth of the file (8.4% rising to 17.9%) with no jump at the end, so it most likely looks back; intensive care took 1.77% of 2010 and 1.67% of 2013 rows, so no sign that direct transfers are missing from 2010; the selection explains an estimated 12-45% of the gap between the periods' death rates (5.40% against 3.99% under the cut at two tests), if 11.7% of 2010's admissions were earlier ones dropped and those died at 0% to 3.99%. Pooled under random folds, a model learned each period's death rate from rows of the test row's own period.
        - Rows: every 2013 admission with a triage level and a panel taken, at least two of the eight tests: 5,837, of which 233 died (4.0%; measured 2026-12-01). 5,494 have the full panel, 153 miss one test (mostly sodium or LDH), 190 miss two to six; the 390 with none or one test (16 deaths), for whom the panel was in effect not taken or not back, are left out, since a model run once the panel is back never meets them (Lennart, 2026-12-01, review issue 6). The cut at two tests is ours: it follows how the review grouped the counts (seven and eight missing together); "at least one result" would be another reading. The TRIAGE study included patients with "blood samples drawn in the ED" (Plesner 2015), so rows with no panel are more likely results lost in the deposit or not back. The paper's 2013 analysis set, patients "with a full routine biochemical screening ... and vital status" (Methods), counts 5,738 patients and 234 deaths; the deposit holds only 5,494 triaged rows with a full panel (219 deaths), so it lost about 244 such rows. Which tests are missing does not predict death: the eight missing flags and their count score ROC AUC 0.492 (logistic regression, 5 folds), each missing indicator alone at most 0.519 (leak probe; measured 2026-12-01).
        - The 63 rows triaged blue are dropped (9 died). The paper says no patient of the lowest level was included ("no patients categorized at the lowest level of urgency were included", Methods) and its 2013 table counts only green to red. Blue rows died at 14%, far above green (1.9%), so the deposit's blue may not be the fast-track level the paper describes; undocumented.
        - Triage: DEPT, HAPT customised for local conditions in 2011 (Methods, "Triage"); red holds 0.7% of the rows (38; the paper's 2013 table: 33 patients). The level is largely a rule over the vital signs and the presenting complaint: it adds 1.1 ROC AUC points to the blood tests and demographics in the paper's Table 2 (2013).
        - Fit (USE-8): 30-day death only proxies urgency: it counts chronic and terminal disease, and fast treatment lowers it. The TRIAGE study holds admitted patients only, so patients sent home from the emergency department or to fast track are missing (Plesner 2015); it holds every admission, repeats included. One period with no date within it cannot test a later year; between 2010 and 2013 the relation measured not flat, mostly a calibration shift (the paper's 2010 model "systematically overestimated" 2013 risk), which is what a later year may bring.
        - Dropped as known only after the triage decision (LEAK-10): length of stay and intensive care admission, declared as outcomes in `non_features`.
        - Missing values: 91 rows of the 2013 file (67 kept) have all four vital signs at 0, a placeholder for not recorded; set to missing. Other missing values stay missing.
        - Class-dependent recording (record marker `Class-dependent Recording`; harmonised, LEAK-13): 21.5% of sodium values are whole numbers (a tenth would be by chance), and those patients died at 7.1% (88 of 1,231) against 3.1% (141 of 4,494). A model could read the format rather than the value, so sodium is rounded to whole mmol/L, which drops resolution from about four in five values. After the rounding the whole-number group stays recognisable from the other features (LightGBM ROC AUC 0.649) and adds little to predicting death: on the nine shipped splits the true flag lowers logistic regression's log loss by 0.0004 (0.0001 to 0.0007, 9 of 9 splits, about 1% of its gain over the triage levels) and raises LightGBM's by 0.0009 (-0.0023 to +0.0033), and its odds ratio, 2.37 crude, falls to 1.30 (95% CI 0.94-1.81) given the features: mostly sicker patients, so it is kept (measured 2026-12-01). CRP's digits follow its value and the reporting floor (number format alone ROC AUC 0.677, all from CRP, 0.710; leak probe), so they carry the value, not a recording artefact.
        - Anomaly: CRP's lowest value is 2.9 (41% of rows), a reporting floor; CRP is in mg/L (median 5, maximum 505), though the ReadME writes "nmol/L", a typo: no conversion is applied. Kept as published.
        - Anomaly: haemoglobin heaps at 10.0 mmol/L (263 rows against 77 at 9.9, and 25 above, all whole numbers: 11.0, 12.0, 15.0): the laboratory reports haemoglobin of 10 and more as whole numbers, as it does CRP of 10 and more, a change of reporting resolution, not a cap. Kept as published.
        - Impossible values set to missing, their rows kept (CLEAN-11; the ReadME gives no correction; three cells, counted 2026-12-01): ages 112 and 113 and respiratory rate 96. Haemoglobin 15.0 mmol/L is extreme but possible and stays.
        - Anomaly: age is rounded down to whole years by the depositors. Five rows are aged 14 to 15 though the TRIAGE study took patients from 17; kept.
        - Repeat admissions (LEAK-42, verdict 4, not recoverable): no patient id, admission time or birthday survives, so a patient admitted twice cannot be linked. The TRIAGE study holds every admission (Plesner et al. 2015, Table 2: 5,302 patients in 6,005 admissions, about 11.7% repeats). A later row tells that the earlier row's patient was alive then; the protocol reads only the training side (LEAK-9). No two rows share every feature value, and the hidden-groups probe finds no near copies. A pairing test (same sex, age within a year, creatinine within 10%, haemoglobin within 0.3 mmol/L, albumin within 2 g/L) finds 5,583 pairs against 5,466 ± 47 when the three tests are shuffled within sex and five-year age band: about 117 excess pairs, 2.0% of the rows, against the 11.7% expected (labs move between admissions weeks apart, so the test finds only part of them); when one partner of a candidate pair dies the other dies in 5 of 124 pairs (4.0%, the death rate), a weak test as 98% of the candidate pairs are chance matches (measured 2026-12-01). The random split stays, with an unknown share of patients on both sides.
        - History of the hold (Lennart, 2026-12-01, review issue 5): the dataset was held until the stationary-relation test was re-run in log loss, with the reading written before the run: not flat moves the leaf to too small, the curator's call between retiring and keeping. The run read not flat (the time basis), and the curator kept the 2013 cohort only (review issue 10, C).
        - Worth benchmarking (TP-4; measured 2026-12-01 on the nine shipped splits, 1,945 or 1,946 test rows and 77 or 78 deaths each): log loss is 0.1677 for the outcome's rate and 0.1619 for each triage level's own death rate (ROC AUC 0.632), against 0.1224 for logistic regression and 0.1248 for LightGBM (ROC AUC 0.884 and 0.895): 21.4-29.1% and 17.6-29.7% below the triage levels' rates, on 9 of 9 splits. The task probe: linear 0.117 against the dummy's 0.168 on every split, no flags; smallest test class 77.
    """

    # Task
    target = "death_within_30_days"
    problem_type = "binary_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "The paper compares every model by ROC AUC, its original, overruled here for calibration (MET-11); it "
            "reports the Brier score with calibration plots next to it (Table 2, Figs. 3-4). The decision acts on "
            "absolute risk: the paper maps predicted 30-day risk to fixed "
            'bands (green below 1%, yellow 1-10%, orange 10-25%, red above 25%; Table 3), and says ROC AUC "cannot '
            'indicate failure to model calibration", the failure its 2010 model met in 2013 ("systematically '
            'overestimated"). A model with balanced class weights ranks as well as plain LightGBM (ROC AUC 0.897 '
            "against 0.898 on the 10,865-row splits) but sends 20% of patients to red instead of 4%; log loss (0.218 "
            "against 0.132, the 10,865-row splits) and the Brier score flag it. So log loss from context, as for "
            "heart_disease and "
            "gusto_i_mi_mortality (curator's decision, 2026-11-30)."
        ),
    )
    non_features = (
        NonFeature("length_of_stay", "outcome", "Days admitted, known at discharge."),
        NonFeature("icu_admission", "outcome", "Admitted to intensive care during the stay."),
        NonFeature("icu_days", "outcome", "Days in intensive care (2010 only; 999999 = not admitted)."),
        NonFeature("readmitted_30d", "outcome", "Readmitted within 30 days (2010 only)."),
    )
    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "The 5,634 rows of the 2010 cohort train in every split and are never tested (curator's decision, "
            "2026-12-01): the test folds are the 2013 cohort, and the earlier cohort stands for a department's older "
            "records; with it LightGBM's log loss on the 2013 folds falls from 0.1296 to 0.1144 (9 of 9 splits)."
        ),
    }
    split_leaf = "L-FORCED.random"
    time_basis = TimeBasis(
        "ForcedIIDFromTemporal",
        """
        the use case meets later patients of the same department, but the shipped rows are one period, the TRIAGE
        study's 4 Sep - 13 Dec 2013, with no date within it (the deposit keeps no admission time), so nothing in them
        can be measured over time and no windows or whole periods can be held out. The deposit's earlier cohort
        (22 Sep 2009 - 28 Feb 2010, training rows only since 2026-12-01) shows what a later year may bring: trained on 2010 and
        tested on 2013 (5 seeds, log loss, 2026-12-01), the relation reads not flat for LightGBM (gap 0.0103 ±
        0.0033, floor 0.00054; forward 0.1238, contemporaneous 0.1135), logistic regression (0.0174 ± 0.0037) and
        TabPFN v3.5 (0.0149 ± 0.0010, floor 0.00060; 0.1223 against 0.1074; GPU), about two thirds of it the base
        rate (the 2010 models predict 6.3-7.4% deaths in 2013 against 3.9%), with a change of triage system,
        albumin assay, catchment and row selection between the periods. Read over the source's longest span, that
        leads the split tree to too small; the curator kept the 2013 period with a random split (Lennart,
        2026-12-01, review issue 10), so the step to a later year is untested, the task's main limit. The 2010
        cohort is in every training side and never tested (Andrej, 2026-12-01), as a department's older records
        are: a model learns from the earlier period and is scored on the later one only. No person signs a
        stationary relation.
        """,
    )
    splits_comment = """
        Dated event log by its source: the deposit dates a presentation only by its cohort file, and the shipped rows
        are one file, 4 Sep - 13 Dec 2013, with no date within it (SPLIT-34); the use case meets later patients of
        the same department (SPLIT-36: LOG.meets), and with no order within the period (ORDER.order no) the forced
        step follows. FORCED.test reads the deposit's two periods: not flat in log loss for three models (the time
        basis), and two periods cannot be held out as whole periods for the repeats (FORCED.periods no), so the
        tree's leaf over the source's span is L-FORCED.too-small. The curator kept the 2013 cohort only (Lennart,
        2026-12-01, review issue 10, C): the period mix the reading found leaves with 2010, and within the one period
        nothing is measurable, no person gives a reason (FORCED.reason no) or declines the risk (FORCED.risk no), and
        no patient id forms groups (FORCED.groups no), so random rows stratified by the outcome (L-FORCED.random),
        the step to a later year untested. The 2010 cohort trains in every split and is never tested (Andrej,
        2026-12-01): each training side is two thirds of the 2013 rows plus all 5,634 rows of 2010, each test fold a
        third of the 2013 rows, the same 2013 folds as without 2010; the paper's own direction (built on 2010,
        validated on 2013), with 2013's own rows added to training.
    """

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {
            "2010": pd.read_csv(raw_dir / "PrimaryDataAkutDB_Upload2017.csv"),
            "2013": pd.read_csv(raw_dir / "ValidationDataTriageDB_Upload2017.csv"),
        }

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        # Random 3 x 3 folds over the 2013 rows, stratified by the outcome; every 2010 row trains in every split
        # (curator's decision, 2026-12-01)
        tested = np.flatnonzero(df["triage_system"].eq(TRIAGE_SYSTEMS[2013]).to_numpy())
        train_only = np.flatnonzero(df["triage_system"].eq(TRIAGE_SYSTEMS[2010]).to_numpy()).tolist()
        inner = iid_splits(
            df.iloc[tested].reset_index(drop=True),
            n_repeats=3,
            stratify_on=self.target,
            random_state=self.SPLIT_RANDOM_STATE,
        )
        splits = {
            r: {f: (train_only + tested[tr].tolist(), tested[te].tolist()) for f, (tr, te) in folds.items()}
            for r, folds in inner.items()
        }
        return SplitPlan(splits=splits)

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        # the 2013 cohort (the TRIAGE study, DEPT triage) is tested; the 2010 cohort (HAPT triage) trains only
        # (curator's decisions, 2026-12-01)
        b = raw["2013"].drop(columns=["rownames"]).rename(columns=RENAME_2013)
        b["sex"] = b["sex"].map({0.0: "female", 1.0: "male"})
        b["triage_system"] = TRIAGE_SYSTEMS[2013]
        a = raw["2010"].rename(columns=RENAME_2010).drop(columns=["gcs"])  # GCS: recorded in 2010 only
        a["triage_system"] = TRIAGE_SYSTEMS[2010]
        # 2010's converted potassium and creatinine to the laboratory's resolution (LEAK-13)
        for col, decimals in LAB_DECIMALS_2010.items():
            a[col] = a[col].round(decimals)
        # impossible 2010 creatinine values (5 and 7 umol/L) to missing, rows kept (CLEAN-11)
        a.loc[a["creatinine"].lt(10), "creatinine"] = np.nan
        df = pd.concat([b, a], ignore_index=True)
        # every admission with a triage level, without the excluded lowest level (blue), and with a panel taken: at
        # least two of the eight tests (our cut), the missing ones left missing (curator's decision, 2026-12-01)
        df = df.loc[df["triage"].isin(TRIAGE_LEVELS) & df[LABS].isna().sum(axis=1).le(6)].copy()
        # all four vital signs at 0: not recorded
        df.loc[df[VITALS].eq(0).all(axis=1), VITALS] = np.nan
        # impossible values to missing, rows kept (CLEAN-11): ages 112 and 113, respiratory rate 96
        df.loc[df["age"].gt(110), "age"] = np.nan
        df.loc[df["respiratory_rate"].eq(96), "respiratory_rate"] = np.nan
        # sodium to whole mmol/L: a fifth of the values are whole numbers, and those patients die more (LEAK-13)
        df["sodium"] = df["sodium"].round(0)
        df = df.rename(columns={"mort30": self.target})
        df[self.target] = df[self.target].astype(int)
        return decode(df, {self.target: {0: "No", 1: "Yes"}})

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(ordinal={"triage": TRIAGE_LEVELS}, categorical=["sex", "triage_system"])

    def _decisions(self, raw: dict[str, pd.DataFrame], df: pd.DataFrame) -> list[Decision]:
        b = raw["2013"]
        b = b.loc[b["triage"].isin(TRIAGE_LEVELS) & b["natr"].notna()]
        whole = (b["natr"] - b["natr"].round()).abs().lt(1e-6)
        sodium = (
            b.groupby(whole.map({True: "whole number", False: "with a decimal"}))["mort30"]
            .agg(rows="size", deaths="sum", death_rate="mean")
            .round(3)
        )
        cohorts = []
        for name, file in (("2010 (left out)", raw["2010"]), ("2013", raw["2013"])):
            part = file.loc[file["triage"].isin(TRIAGE_LEVELS)]
            cohorts.append(
                {
                    "cohort": name,
                    "triaged rows": len(part),
                    "death rate": round(part["mort30"].mean(), 3),
                    "red share": round(part["triage"].eq("red").mean(), 3),
                    "albumin median": round(part["alb"].median(), 1),
                }
            )
        return [
            Decision(
                title="Sodium rounded to whole mmol/L",
                why=(
                    "A fifth of the sodium values are whole numbers and those patients die at more than twice the "
                    "rate of the others, so a model could read the format; after the rounding the group adds nothing "
                    "beyond noise to predicting death (LEAK-13, measured 2026-12-01)."
                ),
                evidence=sodium,
            ),
            Decision(
                title="The 2010 cohort trains only",
                why=(
                    "Trained on 2010 and tested on 2013 the relation reads not flat in log loss, and the two cohorts "
                    "differ in triage system, albumin assay, catchment and row selection (2010 keeps each patient's "
                    "latest admission only), so 2013 alone is tested; its rows still help a model: LightGBM's log "
                    "loss on the 2013 folds falls from 0.1296 to 0.1144 with them (9 of 9 splits), so they train in "
                    "every split (curator's decisions, 2026-12-01)."
                ),
                evidence=pd.DataFrame(cohorts).set_index("cohort"),
            ),
        ]
