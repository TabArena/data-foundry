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
    TaskSummary,
    TimeBasis,
    decode,
    drop_columns,
)

# The eight routine blood tests of the paper's full panel, by our names.
LABS = ["crp", "potassium", "sodium", "haemoglobin", "creatinine", "leukocytes", "albumin", "ldh"]

# The two files under one set of names.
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

# The resolution at which the 2010 laboratory reported potassium and creatinine: the values the 2010 file holds
# unconverted (about a fifth of the rows) carry it, the converted rest carry six or more digits.
LAB_DECIMALS_2010 = {"potassium": 1, "creatinine": 0}

# The four triage levels both cohorts share, least urgent first (blue, the fifth and lowest, was excluded by design).
TRIAGE_LEVELS = ["green", "yellow", "orange", "red"]


def _stack(raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Both cohorts under one set of names, with the cohort's year."""
    a = raw["2010"].rename(columns=RENAME_2010)
    a["cohort_year"] = 2010
    b = raw["2013"].drop(columns=["rownames"]).rename(columns=RENAME_2013)
    b["sex"] = b["sex"].map({0.0: "female", 1.0: "male"})
    b["cohort_year"] = 2013
    return pd.concat([a, b], ignore_index=True)


def _not_round(values: pd.Series, decimals: int) -> pd.Series:
    """Whether a value carries more digits than the laboratory's resolution (missing values count as round)."""
    scaled = values * 10**decimals
    return (scaled - scaled.round()).abs().gt(1e-6)


class DanishEdTriage30dayMortality(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will an adult emergency department patient die within 30 days, given the triage nurse's urgency level, "
            "age, sex, vital signs and the routine blood panel taken at triage?"
        ),
        use_case=(
            "In a Danish emergency department, once the nurse has set the triage level and the routine blood panel "
            "is back (about 15 minutes), a model refines the patient's short-term risk so that staff can correct "
            "the triage level and reprioritise who is seen first, the aim of Kristensen et al. (2017)."
        ),
        row=(
            "One presentation to the emergency department of Nordsjaelland University Hospital, Hillerod, with a "
            "triage level and the routine blood panel as far as it was taken, in one of two periods: 22 Sep 2009 - "
            "28 Feb 2010 and 4 Sep - 13 Dec 2013."
        ),
        predicted=(
            "Whether the patient died within 30 days of presentation, from the Danish Civil Registration System, "
            "which follows every resident whether admitted or sent home."
        ),
        known=(
            "The triage level (green, yellow, orange or red), age, sex, oxygen saturation, respiratory rate, heart "
            "rate, systolic blood pressure, the eight routine blood tests (C-reactive protein, potassium, sodium, "
            "haemoglobin, creatinine, leukocytes, albumin, lactate dehydrogenase) and the cohort's year, which also "
            "names the triage system in use."
        ),
        split=(
            "Random presentations of both periods, stratified by the outcome, so the test data stands for patients "
            "of the same department in the same two periods, not for a later year."
        ),
        changes=(
            "We pool the two cohorts, which the paper kept apart for development (2010) and validation (2013), "
            "add the patients whose panel is incomplete, round three converted 2010 blood tests to the laboratory's "
            "reporting resolution, and drop the stay, intensive care and readmission columns, known only later."
        ),
        fit="approximate",
        fit_reason=(
            "Inputs and a registry outcome for every patient match the decision, but 30-day death only proxies "
            "urgency: it counts chronic and terminal disease, and fast treatment lowers it. The random split mixes "
            "two triage systems and cannot test a later year, so the calibration shift the paper met (its 2010 model "
            "overestimated 2013 risk) stays untested. Patients sent to fast track are missing."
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

        The R files are exported to CSV with pyreadr (the 2013 file keeps its row names); in R, write.csv(data, ...)
        after load() gives the same values.

        uvx --from pyreadr==0.5.7 --with pandas==3.0.6 python -c "import pyreadr; pyreadr.read_r('PrimaryDataAkutDB_Upload2017.rda')['data'].to_csv('PrimaryDataAkutDB_Upload2017.csv', index=False); pyreadr.read_r('ValidationDataTriageDB_Upload2017.rda')['data'].to_csv('ValidationDataTriageDB_Upload2017.csv', index=True)"
        sha256sum *.csv
        # 34cbb2f0d60489b409eb7d678e33988e9b13cdb1b855638daf8fb2d2a7c5f9b3  PrimaryDataAkutDB_Upload2017.csv
        # ae18a8fc188ffc7815bc8736b9c22bdb7b54583549087e4bc163c17b76b920c7  ValidationDataTriageDB_Upload2017.csv
    """
    curation_comments = """
        We start with the two R files of the authors' Dryad deposit (doi:10.5061/dryad.m2bq5), exported to CSV: PrimaryDataAkutDB (the Acute Admission Database, 22 Sep 2009 - 28 Feb 2010, 6,249 presentations, 21 columns) and ValidationDataTriageDB (the TRIAGE study, 4 Sep - 13 Dec 2013, 6,383 presentations, 18 columns), each with a ReadME (read; their variable lists are all the deposit holds). Both cohorts come from the emergency department of Nordsjaelland University Hospital; the deposit keeps only the paper's variables and no admission time, personal ID or birthday (ReadMEs).

        - The two files are stacked under one set of names; `cohort_year` (2010 or 2013) says which file a row comes from. The paper developed its model on 2010 and validated it on 2013 (Methods, "Statistics").
        - Rows: every presentation with a triage level, 12,430, of which 574 died (6,203 and 325 in 2010, 6,227 and 249 in 2013); the curator added the 1,565 patients whose panel is incomplete (71 deaths), their missing tests left missing (2026-11-30). The paper's analysis set, patients "with a full routine biochemical screening ... and vital status" (Methods), is the 10,865 with a full panel: in 2010 it rebuilds the paper's 5,371 patients and 284 deaths exactly; in 2013 it gives 5,494 and 219, not the paper's 5,738 and 234, as the deposit holds only 5,600 rows with a full panel. Rows without a full panel die at the same rate (2010: 4.9% against 5.3%; 2013: 4.1% against 4.0%); they are another mix (red triage 7.6% against 1.8%, intensive care 2.4% against 1.6%, median age 59 against 63, as the paper says), and 959 of them had no panel at all. Which tests are missing predicts death at ROC AUC 0.534 (0.562 within the partial rows), and the gap adds nothing to a model on the full-panel rows (LightGBM ROC AUC 0.899 trained on full rows, 0.898 on all; measured before the definition's rounding was applied to the added rows).
        - The 63 rows triaged blue in 2013 are dropped (59 with a full panel). The paper says no patient of the lowest level was included ("no patients categorized at the lowest level of urgency were included", Methods) and its 2013 table counts only green to red; 2010 has no blue. Blue rows died at 14% (9 of 63), far above green (2.0%), so the deposit's blue may not be the fast-track level the paper describes; undocumented.
        - The triage system changed between the cohorts: HAPT in 2010, DEPT (HAPT customised for local conditions in 2011) in 2013 (Methods, "Triage"). Red holds 3.0% of the 2010 full-panel rows and 0.6% of the 2013 ones (the paper's 2013 table: 33 patients), so a level does not mean the same in both years. `cohort_year` stays a feature (curator's decision, 2026-11-30): it partly names the triage system in force (HAPT or DEPT), which a deployed model knows, and the flat stationary-relation reading on the 2013 window supports pooling the periods. Unlike pheochromocytoma_paraganglioma_metastasis, whose cohort flag became a non-feature, the cohort is recoverable from the other features at ROC AUC 0.963 (albumin alone 0.759), so dropping the year would not hide it; the year states it openly. Limitation: under the random split the year also carries each period's death rate (at the same features, 2010 patients died more: observed/expected 1.2-1.6 against 0.7-1.0 in 2013), which a later year, belonging to neither cohort, does not offer.
        - Dropped as known only after the triage decision (LEAK-10): length of stay, intensive care admission and days, and readmission within 30 days, declared as outcomes in `non_features`.
        - Dropped: the Glasgow coma score, recorded in 2010 only (missing for every 2013 row), so in the pooled table it would mostly name the cohort.
        - Missing values: in 2013, 91 rows of the deposit (63 kept) have all four vital signs at 0, a placeholder for not recorded; set to missing. Other missing values stay missing.
        - Class-dependent recording (record marker `Class-dependent Recording`; harmonised, LEAK-13): in 2010, about four in five values of potassium, sodium and creatinine carry six or more digits (3.266996 mmol/L) and the rest the laboratory's resolution (one decimal for potassium, whole numbers for the other two); the three are converted or not together (all albumin and LDH values and most CRP values carry the long digits too, haemoglobin and leukocytes none). Patients with the unconverted values died at 8.4% (89 of 1,058) against 4.5% (195 of 4,313) (the format alone: ROC AUC 0.561 in 2010). In 2013, 21% of sodium values are whole numbers (a tenth would be by chance) and those patients died at 7.3% against 3.1%. A model could read the format rather than the values, so potassium and creatinine are rounded to the laboratory's resolution in 2010 and sodium to whole mmol/L in both cohorts. After it, the number format alone scores ROC AUC 0.694 (probe 17), all from CRP (0.705, the same as CRP's value alone, 0.703): a CRP's digits follow its size and the reporting floors (1.0, 2.9), so they carry the value, not a recording artefact. The unconverted 2010 values also sit elsewhere (median sodium 136 against 138 mmol/L, creatinine 75 against 71 umol/L), which rounding cannot undo: sicker patients or another analyser, undocumented. After rounding, the unconverted group can still be told from the other 2010 rows by their values (gradient boosting ROC AUC 0.72-0.75), but it adds nothing to predicting death beyond the features: on the 2010 rows of the nine shipped splits, the true group flag or a cross-fitted group score lowers ROC AUC by 0.0001 to 0.0012 and raises log loss by 0.0001 to 0.0006 on average (logistic regression and LightGBM), and its odds ratio for death, 1.94 crude, falls to 1.15-1.19 (95% CI 0.85-1.60) given the features: sicker patients, not an outcome-linked recording, so it is kept. The added partial-panel rows bring no new recording difference: in 2010 they are mostly in the laboratory's own format (80% unconverted, against 20% of the full-panel rows), which the rounding removes; after it the format alone scores ROC AUC 0.536 on them, and the missing flags with the format add 0.001-0.002 to a model on all features.
        - Anomaly: albumin is lower in 2013 (median 37.2 against 42.0 g/L, the paper's Table 1) and every 2010 albumin value carries the long digits, so the 2010 values were converted or recalibrated by a rule the deposit does not give. The paper had to recalibrate its model for 2013 and names "biochemical assays used" among the possible reasons (Discussion). Kept as published.
        - Anomaly: CRP's lowest value is 1.0 in 2010 (15% of kept rows) and 2.9 in 2013 (42%), two reporting floors. CRP is in mg/L (median 5, maximum 728), though both ReadMEs write "nmol/L", a typo: no conversion is applied. Kept as published.
        - Anomaly: haemoglobin heaps at 10.0 mmol/L in 2013 (255 kept rows against 74 at 9.9, and 23 above, all whole numbers: 11.0, 12.0, 15.0): the 2013 laboratory reports haemoglobin of 10 and more as whole numbers, as it does CRP of 10 and more, a change of reporting resolution, not a cap; the format carries no class signal. Kept as published.
        - Impossible values, kept as published (the ReadMEs give no correction; six cells of 12,430 rows): ages 112 and 113 (2013), respiratory rate 96 (2013), haemoglobin 15.0 mmol/L (2013), creatinine 5 and 7 umol/L (2010).
        - Anomaly: age is rounded down to whole years by the depositors. Five kept 2013 rows are aged 14 to 16 though the TRIAGE study took patients from 17 (2010's 16-year-olds fit its "age > 16"); kept.
        - Repeat presentations (LEAK-42, verdict 4, not recoverable): no patient id, admission time or birthday survives, so a patient presenting twice within a cohort, or in both cohorts, cannot be linked. Repeats exist: 881 of the 6,249 2010 presentations (14%) were readmitted within 30 days (the dropped readmission column), and the paper counts 6,279 patients in the 2010 database. The tests find no copies to drop: among the full-panel rows no two share every feature value (one pair of added 2013 rows does: yellow, male, 28, no blood test and no vital sign, both survived; kept, as two such presentations are plausible), the nearest neighbour is never a near copy (smallest distance 0.565 on scaled features), and presumed repeat pairs (same cohort, sex and age, close creatinine, haemoglobin and albumin) die together at 6-12%, against 7.3% for random pairs. The random split stays, with an unknown share of patients on both sides.
        - Worth benchmarking (TP-4): on the nine shipped splits (4,143 test rows, 191 deaths per split on average), log loss is 0.1871 for the outcome's rate, 0.1803 for each triage level's own death rate (ROC AUC 0.640) and 0.1801 for each level's rate per cohort, against 0.1328 for logistic regression and 0.1342 for LightGBM (ROC AUC 0.887 and 0.891; without `cohort_year` 0.1346 and 0.1349): 23-30.5% below the triage levels' rates for logistic regression and 21.6-29% for LightGBM, on 9 of 9 splits.
    """

    # Task
    target = "death_within_30_days"
    problem_type = "binary_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "The paper reports ROC AUC and the Brier score with calibration plots side by side (Table 2, Figs. 3-4) "
            "and ranks by neither alone, so it has no unique original (MET-5; the headline comparison with the triage "
            "level is ROC AUC). The decision acts on absolute risk: the paper maps predicted 30-day risk to fixed "
            'bands (green below 1%, yellow 1-10%, orange 10-25%, red above 25%; Table 3), and says ROC AUC "cannot '
            'indicate failure to model calibration", the failure its 2010 model met in 2013 ("systematically '
            'overestimated"). A model with balanced class weights ranks as well as plain LightGBM (ROC AUC 0.897 '
            "against 0.898 on the shipped splits) but sends 20% of patients to red instead of 4%; log loss (0.218 "
            "against 0.132) and the Brier score flag it. So log loss from context, as for heart_disease and "
            "gusto_i_mi_mortality (curator's decision, 2026-11-30)."
        ),
    )
    non_features = (
        NonFeature("length_of_stay", "outcome", "Days admitted, known at discharge."),
        NonFeature("icu_admission", "outcome", "Admitted to intensive care during the stay."),
        NonFeature("icu_days", "outcome", "Days in intensive care (2010 only; 999999 = not admitted)."),
        NonFeature("readmitted_30d", "outcome", "Readmitted within 30 days (2010 only)."),
    )
    split_leaf = "L-FORCED.random"
    time_basis = TimeBasis(
        "ForcedIIDFromTemporal",
        """
        the use case meets later patients of the same department, but the deposit dates a patient only by its cohort
        file (22 Sep 2009 - 28 Feb 2010 or 4 Sep - 13 Dec 2013), with no date within it: two periods, too few for
        three test windows or for holding out whole periods over repeats. The stationary-relation test on the one window two periods allow (2013, trained on 2010;
        LightGBM, 5 seeds; no foundation model run) reads flat: gap +0.0070 ± 0.0060 ROC AUC against a floor of
        0.0040 (forward 0.892, contemporaneous 0.899); the death rate moves from 5.3% to 4.0% (factor 1.3). One
        window is a partial reading, and nobody has signed it off, so the forced tag stands. The training rows of a
        test row's own period add +0.012 ROC AUC within a period (SE 0.001, 9 of 9 splits; probe 23), which a model
        deployed in a new period would not have. The random split cannot test a later year, a new triage system or
        a new assay.
        """,
    )
    splits_comment = """
        Dated event log: each presentation is dated by its cohort file to one of two documented periods (SPLIT-34),
        and the use case meets later patients of the same department (SPLIT-36: LOG.meets, cases after the data), so
        the order and windows step. The two cohorts are the only order, and two periods cannot hold three windows
        (ORDER.windows no; the exception is a person's call, ORDER.exception), so the forced step: the stationary-relation test reads flat on its one
        window, which only a person can sign off (FORCED.reason); no patient id and two periods cannot form groups
        (FORCED.groups), so random rows (L-FORCED.random). The source's own split, a model built on 2010 and validated
        on 2013 (Methods, "Statistics"), is one window: logistic regression on the paper's inputs (eight blood
        tests, age, sex, triage) scores ROC AUC 0.900 on 2013 (the paper: 0.908; Brier score 3.40%, the paper's
        3.40%) and LightGBM on every input 0.899, against 0.887 and 0.901 on random folds of both cohorts (5 folds x
        3 seeds); one window cannot carry the repeats a benchmark needs (SPLIT-14, SPLIT-15), so it is no option here.
    """

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {
            "2010": pd.read_csv(raw_dir / "PrimaryDataAkutDB_Upload2017.csv"),
            "2013": pd.read_csv(raw_dir / "ValidationDataTriageDB_Upload2017.csv"),
        }

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        df = _stack(raw)
        # every presentation with a triage level, without the excluded lowest level (blue); patients whose panel is
        # incomplete stay, their missing tests missing (curator's decision, 2026-11-30)
        df = df.loc[df["triage"].isin(TRIAGE_LEVELS)].copy()
        # all four vital signs at 0: not recorded (2013)
        df.loc[df[VITALS].eq(0).all(axis=1), VITALS] = np.nan
        # 2010: potassium and creatinine to the laboratory's resolution, so the conversion's format is gone
        in_2010 = df["cohort_year"].eq(2010)
        for col, decimals in LAB_DECIMALS_2010.items():
            df.loc[in_2010, col] = df.loc[in_2010, col].round(decimals)
        # sodium to whole mmol/L in both cohorts: 2010's unconverted and part of 2013's values are whole numbers
        df["sodium"] = df["sodium"].round(0)
        # recorded in 2010 only
        df = drop_columns(df, ["gcs"])
        df = df.rename(columns={"mort30": self.target})
        df[self.target] = df[self.target].astype(int)
        return decode(df, {self.target: {0: "No", 1: "Yes"}})

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            ordinal={"triage": TRIAGE_LEVELS},
            categorical=["sex"],
        )

    def _decisions(self, raw: dict[str, pd.DataFrame], df: pd.DataFrame) -> list[Decision]:
        a = raw["2010"]
        a = a.loc[a[["crp", "k", "na", "hb", "crea", "leu", "alb", "ldh"]].notna().all(axis=1) & a["triage"].notna()]
        fmt = _not_round(a["k"], 1) | _not_round(a["na"], 0) | _not_round(a["crea"], 0)
        table = (
            a.groupby(fmt.map({True: "long digits (converted)", False: "laboratory resolution"}))["mort30"]
            .agg(rows="size", deaths="sum", death_rate="mean")
            .round(3)
        )
        triage = pd.crosstab(df["triage"], df["cohort_year"], normalize="columns").round(3)
        return [
            Decision(
                title="2010 potassium, sodium and creatinine rounded to the laboratory's resolution",
                why=(
                    "In 2010 the three tests are either converted (six or more digits) or at the laboratory's "
                    "resolution, and the two formats die at different rates, so a model could read the format."
                ),
                evidence=table,
            ),
            Decision(
                title="The triage levels shift between the two triage systems",
                why=(
                    "HAPT (2010) and DEPT (2013) put very different shares of patients at red; the cohort's year "
                    "stays a feature so a model can tell the systems apart."
                ),
                evidence=triage,
            ),
        ]
