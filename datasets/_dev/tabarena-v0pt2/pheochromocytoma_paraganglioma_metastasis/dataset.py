"""Curated dataset definition for `pheochromocytoma_paraganglioma_metastasis` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    GroupBasis,
    Metric,
    NonFeature,
    Source,
    TaskSummary,
    TimeBasis,
    decode,
    drop_columns,
)

# The first 14 columns of the sheet (header row 2), renamed; the 2 empty and the 24 specialist columns after them are
# not read.
COLUMNS = {
    "Patient ID": "patient_id",
    "Internal Testing (IT)/External Validatio (EV)": "cohort",
    "Sex (M/F)": "sex",
    "Age at diagnosis of first tumor {s)": "age_at_first_diagnosis",
    "Predictions for metastatic disease": "pmt_investigator_prediction",
    "Plasma NMN pg/ml": "plasma_normetanephrine",
    "Plasma MN pg/ml": "plasma_metanephrine",
    "Plasma MTY  pg/ml": "plasma_methoxytyramine",
    "Previous history of PPGLs?  (YES/NO)": "previous_ppgl",
    "Adrenal/Extra-adrenal location of primary tumor": "primary_tumour_location",
    "Presence of SDHB": "sdhb_variant",
    "Tumor category of primary tumor(S;B, M)": "tumour_category",
    "Spherical volume of  primary  tumor{s)": "primary_tumour_volume",
    "Metastatic YES/NO": "metastatic",
}
PLASMA = ["plasma_normetanephrine", "plasma_metanephrine", "plasma_methoxytyramine"]
NUMERIC = ["age_at_first_diagnosis", *PLASMA, "primary_tumour_volume"]
LABELS = {
    "sex": {"F": "female", "M": "male"},
    "primary_tumour_location": {"Adrenal": "adrenal", "Extra-adrenal": "extra-adrenal"},
    "sdhb_variant": {"NO": "No", "YES": "Yes", "not tested": "not tested"},
    "tumour_category": {"S": "solitary", "B": "bilateral", "M": "multifocal"},
    "metastatic": {"NO": "No", "YES": "Yes"},
}


class PheochromocytomaParagangliomaMetastasis(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Does a patient with a newly diagnosed pheochromocytoma or paraganglioma have, or go on to develop, distant "
            "metastases?"
        ),
        use_case=(
            "At the first diagnosis of a pheochromocytoma or paraganglioma, before surgery, an endocrinologist "
            "estimates the chance of metastatic disease to decide on functional imaging before the operation and how "
            "intensive and long the follow-up should be (the source's stated use)."
        ),
        row=(
            "One patient of seven tertiary centres in the USA and Europe at the first diagnosis of a tumour (567): 346 "
            "from the source's training cohorts, 221 from the prospective PMT trial."
        ),
        predicted=(
            "Whether metastases in tissues where chromaffin tissue is normally absent were found, at diagnosis or "
            "during follow-up of varying length (67 patients, 12%)."
        ),
        known=(
            "At the first diagnosis, before surgery: sex, age, the plasma levels of normetanephrine, metanephrine and "
            "methoxytyramine, the tumour's location, size and focality, and the germline SDHB test result, or that no "
            'test was done (the source: SDHB results are "usually not available preoperatively at initial tumor '
            'diagnosis").'
        ),
        split="Random patients, so the test data stands for new patients of the same centres.",
        changes=(
            "We keep only the patients at their first tumour (the source's 788 include 221 who came in with an earlier "
            "one), leave out the trial investigator's own prediction and the 24 risk ratings of 12 specialists, the "
            "source's comparators, and do not tell the model which cohort a patient came from."
        ),
        fit="approximate",
        fit_reason=(
            "The features are the source's preoperative findings at its moment, the first diagnosis, but the label has "
            "no fixed horizon: metastases count at diagnosis or during follow-up, shorter for the negatives (PMT 49 "
            "against 100 months), so some 'No' are not final. A later visit with metastases only may still count as a "
            "first presentation, its label known (0 to 67 positives). Transfer to a new centre is untested."
        ),
    )

    # Dataset
    unique_name = "pheochromocytoma_paraganglioma_metastasis"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.5281/zenodo.7749613",
            license="CC BY 4.0",
            year="2023",
            bibtex="""
                @article{pamporaki2023prediction,
                  title   = {Prediction of metastatic pheochromocytoma and paraganglioma: a machine learning modelling
                             study using data from a cross-sectional cohort},
                  author  = {Pamporaki, Christina and Berends, Annika M. A. and Filippatos, Angelos and Prodanov, Tamara
                             and Meuter, Leah and Prejbisz, Aleksander and Beuschlein, Felix and Fassnacht, Martin and
                             Timmers, Henri J. L. M. and N{\\"o}lting, Svenja and Abhyankar, Kaushik and Constantinescu,
                             Georgiana and Kunath, Carola and de Haas, Robbert J. and Wang, Katharina and Remde, Hanna
                             and Bornstein, Stefan R. and Januszewicz, Andrzej and Robledo, Mercedes and Lenders, Jacques
                             W. M. and Kerstens, Michiel N. and Pacak, Karel and Eisenhofer, Graeme},
                  journal = {The Lancet Digital Health},
                  volume  = {5},
                  number  = {9},
                  pages   = {e551--e559},
                  year    = {2023},
                  doi     = {10.1016/S2589-7500(23)00094-8},
                  note    = {Data: Zenodo, https://doi.org/10.5281/zenodo.7749613}
                }
            """,
            files=("DataZonodo.xlsx",),
        ),
    )
    download_description = """
        We download the one file of the Zenodo record 7749613 (published 2023-03-19, CC BY 4.0; md5
        ba4001d382fa638b46fd2b180a003017).

        mkdir -p local-data-warehouse/pheochromocytoma_paraganglioma_metastasis
        wget -O local-data-warehouse/pheochromocytoma_paraganglioma_metastasis/DataZonodo.xlsx "https://zenodo.org/records/7749613/files/DataZonodo.xlsx?download=1"
    """
    curation_comments = """
        We start with `DataZonodo.xlsx` from Zenodo 7749613, the data of Pamporaki et al. (2023, Lancet Digit Health): one sheet, 788 patients, 14 named columns, 2 empty ones and 24 columns of specialists' risk ratings. The release has this one file. We keep the 567 patients at their first tumour (below).

        - Prediction point: the first diagnosis of a tumour, before surgery, the source's own ("these models allow for predictions at first diagnosis of PPGL by utilizing clinical features routinely and preoperatively available", Discussion; "Availability of ML models at initial tumor diagnosis is important to guide pre-operative patient stratification", appendix p 17). The nine features are the paper's nine plus SDHB status, less the earlier-tumour flag, which is "NO" in every kept row.
        - Dropped (curator's decision, 2026-11-29, Lennart, reversing the keep of 2026-11-26, Andrej): the 221 patients who came in with an earlier tumour (`Previous history of PPGLs?` YES, "local recurrence and/or new tumor", Table 1), and the column with them. They held 156 of the 223 metastatic patients (116 of 147 in the training cohorts, 40 of 74 in the PMT trial). The appendix counts metastases from the first tumour on (synchronous: "diagnosed within a year after initial diagnosis of primary tumors", p 2) and drew plasma "when patients presented with primary, recurrent and/or metastatic PPGL" (p 2), so a recurrent patient's label can count metastases found before the presentation the row stands for: at least 19 of the 156 (Supplementary Table 1's synchronous metastases, 63 and 23, less the 50 and 17 metastatic first-tumour patients) if the recurrence came more than a year after the first tumour, and the file has no dates to tell. The training cohorts come "mainly from the NIH, a tertiary referral center that specializes in patients with recurrent and metastatic PPGL" (p 7). With these patients the tumour category also counted the later tumours (multifocal 29% against 5% of first presentations), and the missing tumour volume followed the outcome (27 of 156 metastatic against 2 of 65). Measured on all 788 patients before 2026-11-29: models scored ROC AUC 0.94-0.95 on all patients and 0.89-0.91 on the first presentations, and the earlier-tumour flag alone ordered 62% of the pairs ROC AUC counts.
        - We drop the 24 specialist columns (`1M` to `12M`, without and with SDHB status) and `Predictions for metastatic disease`: they are the paper's comparators, risk calls made by people on the same features (Methods, objectives 1 and 3), not inputs a model has at diagnosis. The prediction column exists only for the 295 PMT patients, and its value "false negative" marks the 28 PMT patients whose biochemical tests were negative (Methods; 9 metastatic, all with an earlier tumour; 9 of the 28 are kept, none metastatic).
        - We drop `Patient ID`: the file is sorted by cohort and, within each cohort, by the outcome (IDs 1-295 the PMT cohort, its 57 metastatic patients last; IDs 623-788 are the training cohorts' 166 metastatic patients), so the ID encodes the label.
        - The cohort flag (`Internal Testing (IT)/External Validatio (EV)`, kept as `cohort`) is no feature (curator's decision, 2026-11-25, Andrej): of the first presentations, 346 come from the source's training cohorts (50 metastatic, 14%; NIH and Groningen, enrolled under NIH protocol 00-CH-0093 and the Dutch PRESCRIPT trial by the Zenodo description) and 221 from the prospective PMT trial (17, 8%). It says which study enrolled the patient, not anything known about the patient, and a new patient belongs to neither. We declare it a provenance non-feature, so no task uses it as an input and a later task can hold the PMT trial out.
        - `sdhb_variant` keeps "not tested" as its own value (curator's decision, 2026-11-25, Andrej): 71 of the 567 (68 in the training cohorts, 3 in the PMT trial); the file's 80 are as many as Table 1 counts without genetic testing (60 + 17 + 2 + 1). The paper's best model (AUC 0.942) does not use SDHB status, and one with it scores 0.940; the Discussion calls it "often not available at initial diagnosis", the appendix "usually not available preoperatively at initial tumor diagnosis" (p 17).
        - Class-dependent recording (record marker `Class-dependent Recording`): 14 patients of the file, all metastatic and all in the training cohorts (IDs 626-788), carry plasma values with decimals (methoxytyramine 8.35, 16.70, 41.46; metanephrine 23.4), apparently converted from nmol/L (0.05 and 0.1 nmol/L of methoxytyramine are 8.35 and 16.7 pg/mL); every other value is a whole number. 5 of them are first presentations (IDs 659, 676, 734, 787 and 788). 13 of the 14, all 5 kept among them, also have an age in whole years, where most patients of the training cohorts carry one decimal (whole ages in 7 of the 45 other metastatic and 44 of the 296 non-metastatic first presentations there). We round the three plasma values to whole pg/mL and the age to whole years (the source's models used "Age (integer value)", appendix p 3), so these rows are written at the precision of every other row; the rounded methoxytyramine values 8 and 17 occur in both classes (23 and 14 patients). On the 567, the plasma format alone scores ROC AUC 0.537 on the raw values, and rounding plasma and age changes logistic regression, a random forest and LightGBM by at most 0.0012 (60 splits). Measured on all 788 patients before 2026-11-29: a flag for a whole-year age added +0.002 to a random forest (ahead on 21 of 30 splits), the trace the age rounding removes.
        - `primary_tumour_volume` is the tumour's volume in cm³, which the source computes as an ellipsoid, pi/6 · x · y · z, from at least two recorded diameters (the third the mean of the other two when missing), taken from imaging and/or pathology records (appendix pp 2-3); the file's header calls it "spherical". It runs from 0 to 2,243 cm³ among the kept rows. Missing for 7 of the 567 (2 of 67 metastatic against 5 of 500, Fisher p = 0.20), kept missing as published (decision table). One volume of 0.0 cm³ (under 0.05, extra-adrenal, PMT trial, not metastatic) is kept: unusual for a tumour, not impossible, and next to values of 0.1.
        - `plasma_metanephrine` is missing for 3 patients as published (1 metastatic); the other features are complete. Methoxytyramine is 0 for 2 PMT patients (below the assay's limit, presumably; neither metastatic) and kept; the lowest value in the training cohorts is 1 (the assays differ; time basis).
        - Note: follow-up differs by outcome (geometric means 82.8 against 95.6 months in the training cohorts, 49.3 against 99.7 in the PMT trial, Table 1, over all 788 patients), so some patients labelled non-metastatic may develop metastases later (the paper's stated limitation).
        - Note: a patient sampled at a later visit with metastases only, without a local recurrence or a new tumour, may still be coded "NO" for an earlier tumour and so be kept, with a label already known at the row's moment: 0 to 67 of the 67 positives, which the file cannot tell apart.
        - No duplicate rows, and no test row has an exact copy of its features in training.
        - Note: one patient is perhaps entered twice (curator's decision, 2026-11-26, Andrej: both rows kept), a link rebuilt from the features and not confirmed: raw `Patient ID` 468 and 475, both first presentations of the training cohorts and both kept, match on all six fields that stay fixed across enrolments: men, age 54.9 at the first tumour (the raw value; 55 as shipped), adrenal, no SDHB variant, bilateral tumours of volume 159.5 (no other row has it), and both are not metastatic. A six-field match is expected 0.09 times by chance among the 567 (age and volume shuffled within sex and location, 200 draws; 0.13 among all 788). Their normetanephrine (2,317 and 537) and metanephrine (339 and 537) differ, methoxytyramine is equal (16), and row 475's metanephrine equals its normetanephrine; metanephrine equals normetanephrine in 3 of the 567 rows against 0.4 expected by chance (5 of 788 against 0.8), possible copy errors, kept as published (CLEAN-11). Without a patient key we cannot tell which row is right.
        - Note: the cohort is not hidden in the features: they tell the PMT patients from the others with ROC AUC 0.71-0.73. Adding the cohort flag gains about +0.001 (-0.0001 to +0.0024 by model, 60 splits), and trained on the training cohorts' 346 first presentations, models score 0.91-0.95 on the PMT trial's 221 (17 metastatic; 95% CI about ±0.04 to ±0.07), as random folds score its patients (0.89-0.94), so the random split does not flatter a transfer the source tested.
        - Note: an untrained count of four risk factors with the field's cutoffs (extra-adrenal location, an SDHB variant, methoxytyramine over 0.2 nmol/L = 33 pg/mL, a tumour over 5 cm across = a sphere of 65.4 cm³; Eisenhofer et al. 2012, Eur J Cancer 48:1739: "optimal cut-offs of 5 cm for tumor diameter ... and 0.2 nmol/L for plasma methoxytyramine") scores ROC AUC 0.900 on the 60 shipped splits (TP-4). The count over all 788 patients had a fifth factor, an earlier tumour, which no kept row has. Paired per split, logistic regression on logged plasma values gains +0.023 over it (SE 0.001, ahead on 56 of 60 splits; 0.923), a random forest +0.0005 (SE 0.002, 33 of 60; 0.900) and LightGBM -0.015 (SE 0.003, 19 of 60; 0.885). A column of random numbers moves the two tree models by +0.006 (ahead on 44 and 45 of 60), more than the forest's gain over the count, so these default trees overfit; with more regularisation (leaves of at least 10 rows; four leaves per LightGBM tree; settings chosen after seeing these splits) they beat the count by +0.014 and +0.011 (ahead on 48 and 47 of 60). Measured on all 788 patients before 2026-11-29: the five-factor count scored 0.912, and every model beat it on 30 of 30 splits (+0.030 to +0.036). Kept on step 2 of TP-4 (curator's decision, 2026-11-29, Lennart): the best gain is above deafness_gene_carrier_hearing_loss's kept +0.013 and far above sepsis_survival_minimal_clinical_records's retired +0.001, and the methods spread.
    """
    non_features = (
        NonFeature(
            "cohort",
            "provenance",
            "the study that enrolled the patient: the source's training cohorts (IT) or the PMT trial (EV)",
        ),
    )
    split_leaf = "L-PLACE.random"
    time_basis = TimeBasis(
        "ForcedIIDFromTemporal",
        """
        the patients were enrolled over years at seven centres, with no date of diagnosis or enrolment per patient,
        so the time is lost; the two cohorts are studies that may overlap in time (PRESCRIPT, named for the training
        cohorts, ran 2012-2017; the PMT trial began in 2010) and are too few periods to test. Kept as forced rather
        than assumed stationary (curator's decision, 2026-11-29, Lennart). For a stable relation: the tumour biology,
        and models trained on the training cohorts score the PMT trial about as random folds do, which says little
        about time while the cohorts overlap. Against: the plasma assays differ (liquid chromatography with
        electrochemical detection, and with tandem mass spectrometry; the lowest methoxytyramine is 0 in the PMT trial
        and 1 in the training cohorts), germline testing became routine (SDHB not tested for 68 of the 346 first
        presentations in the training cohorts against 3 of 221 in the PMT trial), and the imaging that finds
        metastases and the referral patterns probably changed (not checked). A dated release would test patients
        diagnosed later, under later imaging and genetic testing.
        """,
    )
    group_basis = GroupBasis(
        """
        the source's use is at other centres (it trains on its training cohorts and validates on the PMT trial),
        which whole centres held out would stand for, but the file names no centre, only two cohorts, too few groups
        to hold out; the cohort flag is no feature. Overlap left: every test fold holds patients of both cohorts (59
        to 88 of its 189 from the PMT trial) and of centres seen in training; trained on the training cohorts' first
        presentations, models score 0.91-0.95 on the PMT trial's (95% CI about ±0.04 to ±0.07, 17 metastatic of
        221), about what random folds give its patients. The look-alikes across the cohorts are natural (LEAK-42,
        verdict 1): 25 pairs match on sex, age, SDHB status, location and category against 22.9 expected with age
        permuted within sex and location (p = 0.36), their labels agree at chance (23 against 23.0), and all 25
        differ in volume. 0-1.1% of test rows (mean 0.5%) have a training row equal on the six fixed fields with ages
        in whole years: the pair 468 and 475 (curation notes) and raw IDs 518 and 553, aged 33.0 and 33.4, which the
        rounding makes equal.
        """,
        set_by="Andrej",
        on="2026-11-25",
    )

    # Task
    target = "metastatic"
    problem_type = "binary_classification"
    splits_comment = """
        The folds are random over the 567 first presentations, stratified on the outcome, on the forced random leaf
        L-PLACE.random (curator's decision, 2026-11-25, Andrej); the row count sets 20 x 3 folds. The source trains on
        the 493 patients of its training cohorts and tests once on the 295 of the PMT trial (346 and 221 at their first
        tumour, 17 of the 221 metastatic); that split was weighed and not taken, as it gives a single training side and
        two cohorts are too few groups to test transfer to a centre.
    """
    metric = Metric.source(
        "roc_auc",
        original="AUC",
        reference=(
            "Pamporaki et al. 2023, Methods: candidate and top models selected according to AUC, with consideration of "
            "MCC and balanced accuracy; the final model chosen by MCC and balanced accuracy among the five top ENS "
            "models (appendix, Supplementary Table 4)"
        ),
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # Header in row 2 (row 1 labels the specialist blocks); the first 14 columns are the patient data.
        return pd.read_excel(raw_dir / "DataZonodo.xlsx", sheet_name="Sheet1", header=1, usecols="A:N")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.rename(columns=COLUMNS)
        assert list(df.columns) == list(COLUMNS.values()), list(df.columns)
        # the ID sorts the file by cohort and outcome; the PMT investigator's call is a comparator, given for one
        # cohort only ("false negative" marks the PMT patients with negative biochemistry); the cohort stays as a
        # provenance non-feature
        df = drop_columns(df, ["patient_id", "pmt_investigator_prediction"])
        # first presentations only: for a patient with an earlier tumour the label counts metastases from the first
        # tumour on, so it can predate the presentation the row stands for
        df = df[df["previous_ppgl"].eq("NO")].reset_index(drop=True)
        df = drop_columns(df, ["previous_ppgl"])
        df[NUMERIC] = df[NUMERIC].apply(pd.to_numeric)
        # metastatic patients of the training cohorts carry plasma values converted from nmol/L (8.35, 16.70) and
        # mostly whole-year ages; whole pg/mL and whole years for every row
        df[PLASMA] = df[PLASMA].round(0)
        df["age_at_first_diagnosis"] = df["age_at_first_diagnosis"].round(0)
        df = decode(df, LABELS)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=["sex", "primary_tumour_location", "sdhb_variant", "tumour_category"],
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        data = raw.rename(columns=COLUMNS)
        tumour = data["previous_ppgl"].map({"NO": "first tumour", "YES": "earlier tumour"})
        presentations = pd.crosstab([data["cohort"], tumour], data["metastatic"], margins=True)

        first = data[data["previous_ppgl"].eq("NO")]
        cells = [first["cohort"], first["metastatic"]]
        plasma = first[PLASMA].apply(pd.to_numeric)
        age = pd.to_numeric(first["age_at_first_diagnosis"])
        formats = pd.DataFrame(
            {
                "patients": first.groupby(cells).size(),
                "plasma with decimals": (plasma.ne(plasma.round(0)) & plasma.notna()).any(axis=1).groupby(cells).sum(),
                "age in whole years": age.eq(age.round(0)).groupby(cells).sum(),
            }
        )
        volume = pd.DataFrame(
            {
                "patients": first.groupby("metastatic").size(),
                "volume missing": pd.to_numeric(first["primary_tumour_volume"])
                .isna()
                .groupby(first["metastatic"])
                .sum(),
            }
        )
        by_cohort = pd.crosstab(first["cohort"], first["metastatic"], margins=True)
        return [
            Decision(
                title="Patients with an earlier tumour dropped",
                why=(
                    "Their label counts metastases from the first tumour on, so it can predate the presentation the "
                    "row stands for; the first presentations are the source's moment (curator's decision, 2026-11-29, "
                    "Lennart)."
                ),
                evidence=presentations,
            ),
            Decision(
                title="Plasma values with decimals only among metastatic patients",
                why=(
                    "Values converted from nmol/L carry decimals in 5 kept rows, all metastatic, which also have "
                    "whole-year ages; every row gets whole pg/mL and whole years."
                ),
                evidence=formats,
            ),
            Decision(
                title="Tumour volume missing for 7 first presentations",
                why="Kept missing as published; the gap does not follow the outcome (2 of 67 against 5 of 500).",
                evidence=volume,
            ),
            Decision(
                title="The two cohorts",
                why="The cohort flag is no feature; the split is random over both cohorts.",
                evidence=by_cohort,
            ),
        ]
