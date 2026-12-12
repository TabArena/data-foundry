"""Curated dataset definition for `bacteremia_vienna` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    drop_columns,
)

RAW_FILE = "Bacteremia_public_S2.csv"

FEATURES = {
    "SEX": "sex",
    "AGE": "age",
    "MCV": "mean_corpuscular_volume_fl",
    "HGB": "haemoglobin_g_dl",
    "HCT": "haematocrit_pct",
    "PLT": "platelets_g_l",
    "MCH": "mean_corpuscular_haemoglobin_pg",
    "MCHC": "mean_corpuscular_haemoglobin_concentration_g_dl",
    "RDW": "red_cell_distribution_width_pct",
    "MPV": "mean_platelet_volume_fl",
    "LYM": "lymphocytes_g_l",
    "MONO": "monocytes_g_l",
    "EOS": "eosinophils_g_l",
    "BASO": "basophils_g_l",
    "NT": "normotest_pct",
    "APTT": "aptt_sec",
    "FIB": "fibrinogen_mg_dl",
    "SODIUM": "sodium_mmol_l",
    "POTASS": "potassium_mmol_l",
    "CA": "calcium_mmol_l",
    "PHOS": "phosphate_mmol_l",
    "MG": "magnesium_mmol_l",
    "CREA": "creatinine_mg_dl",
    "BUN": "blood_urea_nitrogen_mg_dl",
    "HS": "uric_acid_mg_dl",
    "GBIL": "bilirubin_mg_dl",
    "TP": "total_protein_g_l",
    "ALB": "albumin_g_l",
    "AMY": "amylase_u_l",
    "PAMY": "pancreatic_amylase_u_l",
    "LIP": "lipase_u_l",
    "CHE": "cholinesterase_ku_l",
    "AP": "alkaline_phosphatase_u_l",
    "ASAT": "asat_u_l",
    "ALAT": "alat_u_l",
    "GGT": "ggt_u_l",
    "LDH": "ldh_u_l",
    "CK": "creatine_kinase_u_l",
    "GLU": "glucose_mg_dl",
    "TRIG": "triglycerides_mg_dl",
    "CHOL": "cholesterol_mg_dl",
    "CRP": "crp_mg_dl",
    "BASOR": "basophils_pct",
    "EOSR": "eosinophils_pct",
    "LYMR": "lymphocytes_pct",
    "MONOR": "monocytes_pct",
    "NEU": "neutrophils_g_l",
    "NEUR": "neutrophils_pct",
    "PDW": "platelet_distribution_width_pct",
    "RBC": "red_blood_cells_t_l",
    "WBC": "white_blood_cells_g_l",
}
"""The 51 predictors, renamed from the data dictionary's codes (German abbreviations among them: HS Harnsaeure, uric
acid; GBIL Gesamtbilirubin; NT Normotest) to English names with the unit the values are in. The dictionary swaps the
units of MCV (fl, given as pg) and MCH (pg, given as fl) and gives GGT in G/L; the values (MCV median 88, MCH 30, GGT
49) are in fl, pg and U/L. Haemoglobin is in g/dl (median 11.4), not the dictionary's G/L."""

SEX = {1: "male", 2: "female"}
"""The data dictionary: 1 = male, 2 = female. The labs confirm it: code 1 has the male values (creatinine 1.08 against
0.88 mg/dl, uric acid 5.4 against 4.5 mg/dl, medians). The paper's Table 1 gives 58.06% female, and code 1 is 58.1% of
rows, so the paper's table has the two sexes swapped."""

WINDOW_ROWS = 1457
"""Rows per test window: five windows over the newest half of the ID rank. The curator chose five windows of 1,469
rows (2026-12-01); with the 60-row gap the oldest of those trains on 7,286 rows (49.6%), under half, so the windows
are 12 rows shorter (the oldest then trains on 7,346 rows, 50.0%), signed off by the curator (2026-12-01)."""
GAP_ROWS = 60
"""Rows left out between training and each test window, about one week at the file's 267 patients a month: the
culture result arrives one to five days after the request."""

COUNTS = ["BASO", "EOS", "LYM", "MONO", "NEU"]
SHARES = ["BASOR", "EOSR", "LYMR", "MONOR", "NEUR"]


def _bacteremia(raw: pd.DataFrame) -> pd.Series:
    return raw["BloodCulture"].eq("yes").astype(int)


class BacteremiaVienna(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will the blood culture of an adult with suspected bloodstream infection grow a bacterial pathogen?",
        use_case=(
            "When a physician requests a blood culture, a decision support tool reads the routine blood tests taken "
            "with it and flags the patients at very low risk of bacteremia, for whom the culture or its processing may be omitted."
        ),
        row=(
            "One adult patient of Vienna General Hospital, January 2006 to July 2010, whose physician requested a "
            "blood culture and routine blood tests (14,691 patients, the study's derivation set; patients with "
            "contaminated cultures, fungi, isolates without a species or rare species excluded)."
        ),
        predicted="Whether the blood culture was positive for a bacterial pathogen (8.0% Yes).",
        known=(
            "Age, sex and 49 routine laboratory values: blood count with differential, coagulation, electrolytes, "
            "kidney and liver values, enzymes, glucose, lipids and CRP. Which tests were ordered varies by patient."
        ),
        split=(
            "Later patients: five windows of 1,457 patients on the newest half of the order of the IDs, which is "
            "taken as the order of the requests, each trained on every earlier patient."
        ),
        changes=(
            "This is the owner's public version, slightly modified for privacy; the study's later validation patients "
            "(August to December 2010) are not public. We set 25 impossible values (haematocrit near 0, potassium "
            "36.6) to missing."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are the tests taken with the culture request and the label is its result, but the paper "
            "keeps one row per patient without saying which of a patient's requests gives the values, nor whether "
            "the label is that request's culture or any of the stay; 3% were excluded by their culture's result. "
            "The windows follow the ID order, taken as the request order; no row is dated."
        ),
    )

    # Dataset
    unique_name = "bacteremia_vienna"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.5281/zenodo.7554815",
            license="CC BY 4.0",
            year="2023",
            bibtex=r"""
                @misc{heinze2023bacteremia,
                  author = {Heinze, Georg},
                  title = {Bacteremia},
                  year = {2023},
                  publisher = {Zenodo},
                  version = {S2},
                  doi = {10.5281/zenodo.7554815},
                  note = {Public version of the data of Ratzinger et al. (2014), slightly modified for privacy;
                    cleared by the Medical University of Vienna for public use (DC 2019-0054)}
                }
                @article{ratzinger2014risk,
                  author = {Ratzinger, Franz and Dedeyan, Michel and Rammerstorfer, Matthias and Perkmann, Thomas
                    and Burgmann, Heinz and Makristathis, Athanasios and Dorffner, Georg and L{\"o}tsch, Felix and
                    Blacky, Alexander and Ramharter, Michael},
                  title = {A Risk Prediction Model for Screening Bacteremic Patients: A Cross Sectional Study},
                  journal = {PLoS ONE},
                  volume = {9},
                  number = {9},
                  pages = {e106765},
                  year = {2014},
                  doi = {10.1371/journal.pone.0106765}
                }
            """,
            files=(RAW_FILE, "bacteremia-DataDictionary.csv"),
        ),
        Source(
            role="copy",
            platform="Other",
            url="https://hbiostat.org/data/repo/cbacteremia",
            license="CC BY 4.0",
            name="Vanderbilt Biostatistics data repository (bacteremia)",
        ),
    )
    download_description = """
        The public version on Zenodo (record 7554815, version S2): the data and its data dictionary.

        mkdir -p local-data-warehouse/bacteremia_vienna && cd local-data-warehouse/bacteremia_vienna
        wget -O Bacteremia_public_S2.csv https://zenodo.org/api/records/7554815/files/Bacteremia_public_S2.csv/content
        wget -O bacteremia-DataDictionary.csv https://zenodo.org/api/records/7554815/files/bacteremia-DataDictionary.csv/content
        md5sum Bacteremia_public_S2.csv bacteremia-DataDictionary.csv
        # 732416931afbdad6247fb26368aacb97  Bacteremia_public_S2.csv
        # bbe9f86aac95320d766a7a19be9cb24c  bacteremia-DataDictionary.csv
    """
    curation_comments = """
        We start with Bacteremia_public_S2.csv, the public version of the Vienna bacteremia data on Zenodo (G. Heinze,
        Medical University of Vienna, 2023, CC BY 4.0), with its data dictionary. The data dictionary is read for the
        codes only; it is not a model input. The Vanderbilt Biostatistics repository (hbiostat) holds the same table
        (14,691 rows, the same missing counts per column).

        - Prediction point: the blood culture request. Ratzinger et al. (2014) built the model "to identify those
          patients for whom blood culture sampling may safely be omitted" by an automated decision support tool;
          patients were included "if blood culture analysis was requested by the responsible physician and blood was
          sampled for assessment of haematology and biochemistry" (Methods, "Study Design and Data Collection"). Its
          Discussion sets the study apart from one whose laboratory markers were "allowed a considerable lag time to
          blood culture sampling of up to 72 hours" ("In contrast to our study"); the exact window is not stated.
        - The full cohort and the public version. The study included 15,985 adults of 23,765 with a culture request
          (excluded: under 18, laboratory results unavailable, contaminated cultures, fungi or isolates without a
          species, and isolates under 0.15% frequency; Results, "Study population"). It split them by date: a
          derivation set (January 2006 to July 2010, 14,691 patients, 8% bacteremia) and a validation set (August to
          December 2010, 1,294 patients). Only the derivation set is public: the file holds 14,691 rows, 1,180 Yes
          (8.0%). The full data has access restrictions (the paper's data statement); the owner "slightly modified" the
          public version "to protect data privacy" without saying how. Signs of it: 29 patients are 16 or 17 years old
          although the study excluded patients under 18, and the IDs run from 1 to 62,455 with gaps, while the paper
          numbered its patients consecutively; RBC is off its identity with haematocrit and MCV by a median 0.075 T/L,
          WBC off the sum of the five counts by a median 0.12 G/L, and potassium carries a jitter of about 0.01, all
          the same in both classes. Medians and single-variable ROC AUCs agree with the paper's Table 1 (neutrophil
          share 0.696 here and in the paper), except the basophil share (below).
        - Target `bacteremia`: the column BloodCulture (no / yes) as No / Yes. Contaminants were excluded by the
          study, so No means no growth.
        - Potential leak, removed: we drop ID. It is not a plain row number: the 14,691 IDs spread over 1 to 62,455,
          and the gaps between neighbouring IDs carry the label. A patient whose nearest neighbouring ID is 1 away is
          positive in 5.1%, one 6 or more away in 14% to 15% (the gap alone: ROC AUC 0.62), and after a positive ID
          the next ID is positive in 67% when it follows directly (runs of 2 or 3 positives: 105 and 4 runs). The
          neighbours are not the same patients (age and sex agree no more often than at random). One reading is that
          the IDs number culture requests or patients before the study's exclusions and its one row per patient, so
          the gap counts dropped requests, more of them around bacteremic patients (repeat cultures follow a positive
          one); the source does not say, and its data dictionary gives ID as "1-14691" while the file runs to 62,455,
          more than the 23,765 patients screened. The ID itself adds nothing to LightGBM (5-fold ROC AUC 0.781 with,
          0.780 without), but the gap to the nearest ID as a feature raises it from 0.778 to 0.790, so dropping the ID
          is necessary. The ID's rank (`id_rank`, 1 to 14,691) orders the split and ships as its time key, never as
          an input (below): a rank keeps the order and the neighbours and loses the gaps. Neighbouring positives
          cluster (P(Yes | previous Yes) 0.264 against 0.064), so the rank is no input.
        - Time order: the ID order is taken as the order of the requests (CC 2026-12-01, Andrej), a judgement call
          (SPLIT-22), since no row has a date and the owner does not say how the IDs were assigned. The check against
          something dated: the paper's Table 2 compares the derivation period (January 2006 to July 2010) with the
          validation period (August to December 2010), and the 7 missing shares that shift by at least 1 point there
          and trend along the ID (p < 0.01) all move the same way from the first to the last ID fifth (sign test p
          about 0.008; sodium missing 6.4% to 11.4%, the paper 8.8% to 12.4%; creatine kinase 17.0% to 12.4%, the
          paper 14.2% to 11.0%), and so do the 3 medians that move (CRP, neutrophil share, phosphate).
          Cholinesterase is reported with more decimals after the second ID fifth (mean 1.72, 1.78, then 1.89 by
          fifth), and the lipase median steps down once from 26-28 to 19-22 U/L at rank about 5,900 to 6,600: steps in
          practice, each at one place. Which tests are missing agrees more between near rows than far ones (0.191 at
          lag 1, 0.171 at lags 20 to 2,000, 0.163 for random pairs). The bacteremia rate stays at 7.3% to 8.8% by
          fifths (p 0.17) but moves by tenths (6.7% to 10.3%, p 0.004). An open fact about the source: the rate varies
          more than chance by fortieths of the rank (367 rows each; chi2 81.8 on 39 df), and the newest fortieth has
          51 Yes of 367 (13.9%, z +4.1), which the features and the ID gaps do not carry; it is not a cut at the end
          of the file and the paper's validation period (8.2%) does not continue it; its cause is unknown. Against
          it: the IDs are not the
          paper's consecutive numbers and their gaps go with the label (above), so the numbering is not a plain count
          of requests; the evidence is period aggregates, not row dates. Row dates, or the owner's account of how the
          IDs were assigned, would overturn it either way.
        - The time key is no model input (`Temporal(..., time_of="label")`): the rank is a place in an undocumented
          numbering, not a date the laboratory holds at the request.
        - Stationary relation along the rank (LightGBM, 5 seeds, ROC AUC; forward against contemporaneous training of
          the same size on the newest three periods; floor 0.003): flat on tenths of the rank (gaps -0.001, -0.005,
          -0.005), not flat on fifths (newest fifth 0.778 forward against 0.787, +0.009 ± 0.004); a model trained on
          the first half scores the second half as random training of the same size does (0.783 both). On the
          shipped windows, training on every earlier row scores ROC AUC 0.788 and random training of the same size
          0.787 (mean over the five windows, +0.0015).
        - We rename the 51 predictors from the dictionary's codes to English names with their units (`FEATURES`); the
          dictionary swaps the units of MCV and MCH and gives GGT in G/L, the values are in fl, pg and U/L.
          `sex` is decoded from the dictionary's 1 = male, 2 = female (CLEAN-12), and the labs confirm it: code 1 has
          the male values (median creatinine 1.08 against 0.88 mg/dl, uric acid 5.4 against 4.5 mg/dl). The paper's
          Table 1 gives 58.06% female while code 1 is 58.1% of rows, so the paper's table has the two sexes swapped.
          Every other column is numeric.
        - The five differential shares (`*_pct`) are computed from the five counts: on every row with all five they
          sum to exactly 100, each share being the count over the sum of the five counts (not over WBC), with up to
          15 decimals while the counts have one. The paper's shares had one decimal, so the owner rebuilt them from
          the counts. We keep them: the neutrophil share is the paper's best single predictor. The rebuilt basophil
          share is 0 in 83.5% of rows and lost the paper's signal (single-variable ROC AUC 0.531 here, 0.606 in the
          paper); the other four shares are within 0.015 of the paper's. At low counts the rebuilt shares are coarse: 473
          rows have counts summing under 2 G/L, and 46 lymphocyte shares are exactly 100.
        - Impossible values to missing (25): haematocrit 0 to 0.2% in 24 rows (3 Yes), whose haemoglobin and MCHC rule
          such a value out (MCHC normal, RBC missing in all 24), and one potassium of 36.62 mmol/L. The other extremes are kept as possible: white cell counts up to 604 G/L with
          lymphocytes up to 578 G/L (leukaemia), potassium 11 to 15 mmol/L in 3 rows (haemolysed samples), counts of 0.
        - Missing values are tests not ordered or not reported; there are no sentinels. Which tests were ordered says
          something about the patient (missing indicators alone: logistic regression ROC AUC 0.609, 5 folds; glucose
          missing in 29.5% of No and 18.1% of Yes, sodium in 9.2% and 3.1%). The ordering is part of the request and
          known at the prediction point, so it is kept as missing values, not recorded differently by class.
        - No duplicate rows; no two patients share all 51 predictors.
        - One row per patient; the paper counts patients, not culture episodes, and does not say which request of a
          patient with several gives the laboratory values, nor whether the label covers every culture of the stay.
          An unverified label definition is a known gap, so the fit is approximate; it goes back to direct if the
          owner confirms the index request and its culture.
        - The number format scores ROC AUC 0.617 alone (leak probe 17), from the eosinophil count and share: a value
          of 0, written without decimals, is the value itself (eosinopenia goes with bacteremia, single-feature ROC
          AUC 0.62), not a recording difference. Every other column has the same mix of formats in both classes.
        - Metric: ROC AUC, the paper's. It compares its classifiers by the area under the ROC curve (DeLong,
          Hanley-McNeil and paired t-tests over cross-validation folds; Methods, "Statistical Analysis") and reports
          it for every model (MET-5). Its low-risk cut-off is fit per model to a 1% post-test probability on the
          derivation folds, an operating point rather than a fixed threshold, so no threshold metric is declared
          (MET-6).
    """
    accepted_check_warnings = {
        "task_label_time_gap": (
            "The time key is the ID's rank, marked as dating the label so that it stays out of the features; it "
            "orders the culture requests, the prediction point, and the 60-row gap (about one week) stands for the "
            "culture result's one to five days after the request (Andrej, 2026-12-01)."
        ),
        "splits_dimensions_off_protocol": (
            "Five windows of 1,457 rows against the nine an IID split would get: the curator chose five windows on "
            "the ID rank, and the paper's five-month validation period is the horizon that stops more; each window "
            "trains on 50.0% to 89.7% of the rows (Andrej, 2026-12-01)."
        ),
    }
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="id_rank",
        splits=TemporalSplits(window=WINDOW_ROWS, unit="rows", n_windows=5, gap=GAP_ROWS),
        # the rank of an undocumented ID, not a date the laboratory holds: it orders the split, no input
        time_of="label",
    )
    splits_comment = """
        Five test windows of 1,457 patients over the newest half of the ID rank, newest first, each trained on every
        earlier patient up to 60 rows before the window (CC 2026-12-01, Andrej: five windows on the ID rank, the ID
        order taken as time):

        | Test window (ID rank) | Train rows (share) | Test rows | Yes |
        |---|---|---|---|
        | 13,235-14,691 | 13,174 (89.7%) | 1,457 | 150 |
        | 11,778-13,234 | 11,717 (79.8%) | 1,457 | 98 |
        | 10,321-11,777 | 10,260 (69.8%) | 1,457 | 124 |
        | 8,864-10,320 | 8,803 (59.9%) | 1,457 | 103 |
        | 7,407-8,863 | 7,346 (50.0%) | 1,457 | 107 |

        The tool scores later patients, and the paper validated on a later period (derived on January 2006 to July
        2010, validated on August to December 2010, not public). The file has no dates; the ID order is taken as the
        order of the requests, a judgement call checked against the paper's dated Table 2 (the curation notes give
        the check, the evidence against it, and what would overturn it: row dates, or the owner's account of the IDs).
        A window of 1,457 patients is about five and a half months at the file's 267 patients a month, close to the
        paper's five-month validation period; the source names no refit cadence. The curator chose windows of 1,469
        rows; with the gap the oldest of those trains on 49.6%, so they are 12 rows shorter, which the curator signed
        off (CC 2026-12-01, Andrej: the horizon as implemented). Five windows against the nine an IID split would
        get: the curator chose five, and the paper's five-month validation is the horizon that stops more. Gap: 60
        rows, about one week, for the culture result, which arrives one to five days after the request; the rank has
        no calendar, so the gap is an estimate. Measured: forward training with and without the gap differs by at
        most 0.004 ROC AUC per window (mean 0.788 against 0.787). A urine culture (ed_uti_urine_culture_prediction)
        ships without a gap: its result is final in 24 to 48 hours and its rows carry a calendar. The newest window
        has 150 Yes of 1,457 (10.3%), mostly from its last fortieth (51 Yes of 367). The time key `id_rank` is the ID's rank, no
        model input; the ID itself is dropped.
    """

    # Task
    target = "bacteremia"
    problem_type = "binary_classification"
    metric = Metric.source(
        "roc_auc",
        original="ROC-AUC",
        reference="https://doi.org/10.1371/journal.pone.0106765",
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / RAW_FILE)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        # the target as No / Yes (CLEAN-25)
        df[self.target] = df["BloodCulture"].map({"no": "No", "yes": "Yes"})
        assert df[self.target].notna().all()
        # the time key: the ID's rank (its order, not its gaps; curation notes), then the identifier and the raw target
        df["id_rank"] = df["ID"].rank(method="first").astype(int)
        df = drop_columns(df, ["ID", "BloodCulture"])
        # impossible values to missing: haematocrit near 0 (MCHC normal, RBC missing), potassium 36.62 mmol/L
        df.loc[df["HCT"] < 1, "HCT"] = np.nan
        df.loc[df["POTASS"] > 20, "POTASS"] = np.nan
        # sex decoded (CLEAN-12), the codes renamed to English names with units
        df["SEX"] = df["SEX"].map(SEX)
        assert df["SEX"].notna().all()
        return df.rename(columns=FEATURES)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        del df
        return FeatureTypes(categorical=["sex"])

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        del df
        y = _bacteremia(raw)
        complete = raw[COUNTS + SHARES].notna().all(axis=1)
        sums = raw.loc[complete, SHARES].sum(axis=1)
        implied = raw.loc[complete, "NEU"] / raw.loc[complete, "NEUR"] * 100
        shares = pd.DataFrame(
            {
                "rows with all five counts and shares": [int(complete.sum())],
                "shares sum to 100 (within 1e-9)": [int((sums - 100).abs().lt(1e-9).sum())],
                "median count / share x 100 against the sum of the counts": [
                    float((implied / raw.loc[complete, COUNTS].sum(axis=1)).median())
                ],
            }
        )
        quintile = pd.qcut(raw["ID"].rank(method="first"), 5, labels=[f"ID fifth {i}" for i in range(1, 6)])
        by_id = pd.DataFrame(
            {
                "ID range": raw.groupby(quintile, observed=True)["ID"].agg(lambda s: f"{s.min()}-{s.max()}"),
                "bacteremia rate": y.groupby(quintile, observed=True).mean().round(3),
                "pancreatic amylase missing": raw["PAMY"].isna().groupby(quintile, observed=True).mean().round(3),
                "sodium missing": raw["SODIUM"].isna().groupby(quintile, observed=True).mean().round(3),
                "cholinesterase missing": raw["CHE"].isna().groupby(quintile, observed=True).mean().round(3),
            }
        )
        missing = raw.drop(columns=["ID", "BloodCulture"]).isna()
        by_missing = pd.DataFrame(
            {
                "missing in No": missing[y.eq(0)].mean().round(3),
                "missing in Yes": missing[y.eq(1)].mean().round(3),
                "ROC AUC of missing alone": {
                    c: round(roc_auc_score(y, missing[c]), 3) for c in missing.columns if missing[c].any()
                },
            }
        ).dropna()
        by_missing = by_missing[(by_missing["ROC AUC of missing alone"] - 0.5).abs() >= 0.02]
        impossible = pd.DataFrame(
            {
                "rows": [int(raw["HCT"].lt(1).sum()), int(raw["POTASS"].gt(20).sum())],
                "of them Yes": [int(y[raw["HCT"].lt(1)].sum()), int(y[raw["POTASS"].gt(20)].sum())],
            },
            index=["haematocrit below 1%", "potassium above 20 mmol/L"],
        )
        return [
            Decision(
                "Differential shares rebuilt from the counts",
                "The five shares sum to 100 on every complete row and equal each count over the sum of the five "
                "counts, so the owner rebuilt them; they are kept as features.",
                shares,
            ),
            Decision(
                "ID order taken as time",
                "Along the ID, the missing share of some tests drifts, while the bacteremia rate is steady by fifths "
                "(7.3% to 8.8%, p 0.17) but moves by tenths (6.7% to 10.3%, p 0.004); the drifts point the way the paper's dated Table 2 shifts from the derivation to the validation period, so the "
                "ID order is taken as the order of the requests (CC 2026-12-01, Andrej), a judgement call: the IDs "
                "are undocumented and no row has a date. Row dates or the owner's account of the IDs would overturn "
                "it. The split is five windows on the ID's rank.",
                by_id,
            ),
            Decision(
                "Missing tests kept as missing values",
                "Tests not ordered at the request; the columns whose missingness alone gives a ROC AUC 0.02 or more "
                "away from 0.5.",
                by_missing,
            ),
            Decision("Impossible values set to missing", "Haematocrit near 0 and one potassium of 36.62.", impossible),
        ]
