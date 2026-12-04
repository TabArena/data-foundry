"""Curated dataset definition for `ed_uti_urine_culture_prediction` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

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
    drop_columns,
)

RAW_FILE = "S1 File.csv"

LABEL_PERIOD_START = 0.26
"""Relative position in each `split` block from which the culture label is complete (curation notes): before it, a
model trained on later visits expects 1.4 to 4 times the positives the file records."""

AFTER_DECISION = [
    "UTI_diag",  # the provider's UTI diagnosis: the paper's comparator, not an input at the urinalysis result
    "abx",  # antibiotics given or prescribed in the ED: the treatment decision
    "abxUTI",  # "UTI diagnosis or antibiotics", the paper's second comparator
    "alt_diag",  # an alternative infectious diagnosis found by key words in the ED diagnoses
    "dispo",  # ED disposition (admit, discharge), after the diagnosis
    "disposition",  # the same disposition from another table
    # outpatient anti-infective classes that follow this visit's prescription (curation notes)
    "ANTIBIOTICS",
    "ANTIINFECTIVES",
    "ANTIINFECTIVES_MISCELLANEOUS",
]
"""Columns recorded with or after the provider's diagnosis and treatment decision, which follow the prediction point."""

IDENTIFIERS = ["ID", "PATID", "split"]
"""The row number, a patient number that does not identify patients, and the paper's 80/20 split (curation notes)."""

PRESENT_ONLY_FLAGS = ["abd_soft", "gen_neg", "alert", "oriented", "ams"]
"""Exam flags that ship as "1" (present) or "not documented" (CLEAN-10): the first four hold only "1" or
"not_reported"; `ams` also held a "0" that stops being recorded inside the test period (curation notes)."""

UNKNOWN_CODES = {
    "race": ["Unknown", "Patient Refused"],
    "ethnicity": ["Unknown", "Patient Refused"],
    "maritalStatus": ["Unknown"],
    "employStatus": ["Unknown"],
}
"""Registration codes that only mean the value is unknown: missing (CLEAN-10)."""

# The urinalysis scales, lowest level first, as the release spells them; "other" is outside the scale (curation notes)
_GRADES = ["negative", "small", "moderate", "large"]
ORDINAL_LEVELS = {
    "ua_bacteria": ["none", "few", "moderate", "many", "marked"],
    **dict.fromkeys(["ua_bili", "ua_blood", "ua_epi", "ua_glucose", "ua_ketones", "ua_leuk", "ua_protein"], _GRADES),
    **dict.fromkeys(["ua_rbc", "ua_wbc"], _GRADES),
}

VITALS = ["Temp", "HR", "SBP", "DBP", "RR", "O2_Sat", "O2_Amount"]
"""Vitals released as five columns (First, Last, Max, Min, Mean) that are identical in every row."""


class EdUtiUrineCulturePrediction(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will the urine culture of this emergency department visit come back positive?",
        use_case=(
            "When the urinalysis of an ED patient with a possible urinary tract infection returns and a urine culture "
            "is sent, before the provider records a diagnosis, the health system's model predicts the culture, to "
            "guide antibiotics before it returns one to two days later, the task of Taylor et al. (2018)."
        ),
        row=(
            "One adult ED visit with a urine culture and a symptom that may come from a UTI, at four EDs of one US "
            "health system, 2013-2016, without the first quarter of the history, whose culture results are "
            "incomplete."
        ),
        predicted="Whether the culture grows more than 10^4 colony forming units (27% do).",
        known=(
            "The urinalysis, symptoms and exam findings, chief complaint, "
            "demographics and arrival mode, vitals and blood labs as five-level codes, past diagnoses and outpatient "
            "medication classes."
        ),
        split=(
            "Nine windows of later visits in the file's order, which follows time, each trained on every earlier "
            "visit, as when the health system scores its next patients with a model fit on the past."
        ),
        changes=(
            "We drop the provider's diagnosis, as the paper did, the treatment, disposition and outpatient antibiotic "
            "columns, the four identical copies of each vital and the first 26% of the history; and rebuild the "
            "visit order from the file."
        ),
        fit="approximate",
        fit_reason=(
            "The visit order is rebuilt, not dated; vitals and labs ship only as the authors' k-means codes over all "
            "visits, of unknown reading time; there is no patient history (no key, no earlier cultures). A positive "
            "culture stands in for a UTI needing treatment, with an ambiguous threshold unit; collection method and "
            "pregnancy are not released. The cohort exists because a culture was sent, as in the use case."
        ),
    )

    # Dataset
    unique_name = "ed_uti_urine_culture_prediction"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1371/journal.pone.0194085",
            license="CC BY 4.0",
            year="2018",
            bibtex="""
                @article{taylor2018predicting,
                  title={Predicting urinary tract infections in the emergency department with machine learning},
                  author={Taylor, R. Andrew and Moore, Christopher L. and Cheung, Kei-Hoi and Brandt, Cynthia},
                  journal={PLOS ONE},
                  volume={13},
                  number={3},
                  pages={e0194085},
                  year={2018},
                  doi={10.1371/journal.pone.0194085}
                }
            """,
        ),
    )
    data_tags = ()
    download_description = """
        The paper's supporting information on figshare (article 5959417, CC BY 4.0). The definition reads S1 File.csv;
        S2 File.R (the authors' code) and S1/S2 Table.docx (variable list, UTI ICD codes) document it.

        mkdir -p local-data-warehouse/ed_uti_urine_culture_prediction
        cd local-data-warehouse/ed_uti_urine_culture_prediction
        curl -L -o "S1 File.csv" https://ndownloader.figshare.com/files/10679215  # md5 0e51d504f41b15944a02a8fd5dd81a17
        curl -L -o "S2 File.R" https://ndownloader.figshare.com/files/10679236
        curl -L -o "S1 Table.docx" https://ndownloader.figshare.com/files/10679239
        curl -L -o "S2 Table.docx" https://ndownloader.figshare.com/files/10679245
    """
    curation_comments = """
        We start with S1 File.csv, the paper's minimal data set (80,387 visits, 220 columns). The other three files of
        the figshare article are documentation and are not read: S2 File.R (the authors' analysis code), S1 Table (the
        variable list) and S2 Table (the ICD-9/10 codes that define a UTI diagnosis).

        - Prediction point: the urinalysis result, with the culture sent and before the provider records a diagnosis or decides on antibiotics, the paper's task: it left out "Medications received during the ED visit and ED diagnosis ... to eliminate the influence of provider knowledge" and compared its models with the diagnosis afterwards; its R code drops `abx`, `dispo`, `UTI_diag` and `abxUTI` from the full model. `UTI_diag` (a UTI ICD code among the visit's ED diagnoses, S2 Table) is therefore no input (curator's decision, 2026-12-01; first kept as the input a correction task would hold). It adds nothing to the score once the urinalysis is in (LightGBM ROC AUC 0.887 with and without it, within about 0.002 in every window), and its coding changes inside the test period: at about 0.74 of each block, about two thirds along the kept order, it steps once in both blocks (rate 0.179 to 0.150 in training, 0.168 to 0.146 in validation; share of positive cultures coded 0.42 to 0.34 and 0.40 to 0.34; positive predictive value 0.64 to 0.67 and 0.65 to 0.69), while the culture and antibiotic rates change by under 4 points, against the diagnosis's fall (positives 0.267 to 0.290 and 0.255 to 0.293; `abx` 0.583 to 0.616 and 0.505 to 0.529): a coding change, not the patients, most likely the ICD-9 to ICD-10 switch of 1 October 2015 (S2 Table lists both code sets). In the kept rows 16.4% have a UTI diagnosis, 65.1% of them with a positive culture, against 20.1% of the rest.
        - Dropped as the decision or after it (LEAK-10): `UTI_diag` (above), `abx` (antibiotics in the ED), `abxUTI` (UTI diagnosis or
          antibiotics: equals `UTI_diag` OR `abx` in every row), `alt_diag`, `dispo`, `disposition`, and the outpatient
          classes ANTIBIOTICS, ANTIINFECTIVES and ANTIINFECTIVES_MISCELLANEOUS: ANTIBIOTICS is Yes in 46.8% of visits
          with ED antibiotics against 1.4% without (1.9% against 0.1% and 3.0% against 0.1% for the other two), which a
          medication list taken before the visit would not show; it reads as this visit's prescription. ANTIBIOTICS
          also rises with ED antibiotics among admitted visits (odds ratio 27.9), so this visit's prescription is one
          of two readings for the three dropped classes. The other 45 outpatient classes stay. Potential leak, kept on
          purpose: their timing is not documented, and some rise with ED antibiotics beyond the rise in the class
          count (stratified by list length, ANESTHETICS odds ratio 1.48 / 1.32 and ANTIFUNGALS 1.47 / 1.62,
          discharged / admitted), so the list may hold some of this visit's discharge prescriptions; but the
          discharge-prescription signature was tested and is absent in the kept classes (odds ratios 0.9-1.5, against
          3.5-13.4 for the dropped three), and among discharged visits with ED antibiotics ANTIBIOTICS was Yes in only
          29.3% of those with a UTI diagnosis, so the list is no complete discharge record either. The list grows by
          1.4-2.6 classes with ED antibiotics, with no gain to the score: dropping all 45 leaves the nine-window ROC
          AUC at 0.887 (-0.0021 to +0.0003 per window).
        - Dropped as no features (LEAK-33): `ID` (the row number), `split` (the paper's 80/20 split) and `PATID`.
          `PATID` does not identify patients: it rises with the row number (it falls once in 80,386 steps), and the
          visits sharing one are different people (gender agrees within 46% of the 13,891 PATIDs with several visits,
          race within 29%; the ages within one PATID span a median 30 years; PATID 31172 holds 66 consecutive rows aged
          18 to 94). Its count, 55,365, is the paper's patient count, but the column was sorted apart from the rows, so
          no patient key exists and repeat visits cannot be grouped.
        - The file is in time order inside each `split` block (rows 1-64,310 training, then 16,077 validation),
          rebuilt as `visit_order` (SPLIT-22, `Time: Inferred`; no date in the release to check it against): changes
          in how the labs were reported show at the same relative position in both blocks (urobilinogen goes from 76%
          not reported to 1% at 4-6% of each block, the absolute lymphocyte count from always to 22% not reported,
          clarity starts to go unreported at 10-12%, the bacteria level "none" appears at 20%), the share with a past
          UTI diagnosis grows from 2.5% to 7.5% as the health record fills, and the profiles of the two blocks over 40
          bins correlate at 0.96 (positive culture, `UTI_diag`, GCS not reported). The paper split at random, so a
          position in either block stands for the same moment; `visit_order` interleaves them by relative position.
          It orders the split and is no input (`time_of="label"`, as fremtpl2's rebuilt blocks). Checked against a
          dated fact, the ICD-9 to ICD-10 switch of 1 October 2015 (about 0.795 of each block at an even volume
          over March 2013 to May 2016): `UTI_diag`, the one current-visit column built from ICD codes, has a single
          change point at 0.739 (training) and 0.736 (validation), with culture and antibiotic rates changing by
          under 4 points; GCS "not reported" steps from 0.58 to 0.69 at 0.802 and 0.803. Both steps fall at the same
          place in both blocks, which backs the alignment by relative position; the ICD step comes about 2.5 months
          early at an even volume, which a growing volume would explain. This agrees with the order and does not
          prove it. More that ties the blocks: seasonal phases (shortness of breath and falls peak in winter, positive
          cultures in summer, a fever period of 11.5 months); two one-bin urobilinogen outages at the same positions
          in both blocks; aligned reporting steps in RDW (not reported 0.11 to 0.29-0.30 at 0.46-0.48 of both
          blocks), Basophils (cluster 1 0.47 to 0.33 and cluster 3 0.21 to 0.34 at 0.60) and `ams` (below); a sort
          by site or by patient is ruled out. The RDW and Basophils steps fall in training only: reporting changes a
          deployed model meets. The 0.96 correlation is mostly trend (first differences -0.16 to +0.19); the aligned
          steps tie the blocks.
        - Rows: the first 26% of each block dropped (20,902 visits): their culture results are incomplete (LEAK-25:
          "no event" mixed with "not recorded", recovered by dropping the rows located by position). Without a
          model: 19-73% of the nitrite-positive visits there are culture positive against 76-87% later, and 5-17% of
          all visits per 2% bin against 23-29% from 26% on, in both blocks. Trained on the second half of both blocks,
          LightGBM expects 16-25% positive per 2% bin there where the file records 5-18% (observed/expected
          0.25-0.73; 0.93-1.09 from 26% on). A small undercount remains just after the cut (observed/expected
          0.94-0.95 at 26-32% of the training blocks), so where to cut is a weighing call. In the first 15.7% of each
          block (10,101 + about 2,470 visits) `UTI_diag` is also a copy of `abx` (equal in every training row there)
          and `alt_diag` is 0: the paper's Table 3 counts 6,717 positive visits with a documented UTI diagnosis, which
          the file reaches (6,719) only without these rows, so there the diagnosis was not recorded (USE-7, while
          `UTI_diag` was an input). Run 2026-11-30. The early months of the extraction were not linked to the
          diagnosis and microbiology tables as the later ones were (an inference; the paper does not mention it). The
          paper's own figures reproduce only with these rows (18,284 positives; validation 1,616 / 1,712 diagnosed,
          99.6% / 98.9% given antibiotics; History of UTI 2,764 / 2,025); only Table 3's diagnosis row matches the cut
          file, so the defect sits in the authors' analysis data. Measured on the nine windows (LightGBM): kept, the
          defective rows only lower the score (log loss 0.3699 with every row, 0.3645 from 15.7%, 0.3622 from 26%,
          0.3630 from 32%), a cost of 3% of the inputs' gain over the class share (0.6011); they are recognisable from
          the inputs (early against later at ROC AUC 0.87), but no test visit is early, so a model cannot profit from
          them.
        - Exact duplicate rows (every column but `ID`, `PATID` and `split`) dropped, keeping the first: 1,624 of the
          kept rows; 69% of the duplicate sets in the full file are adjacent rows, a collection artefact (LEAK-18,
          LEAK-16). 113 sets of identical inputs with both labels (226 rows) stay.
        - Vitals: the First, Last, Max, Min and Mean columns of each vital are identical in every row, as are
          O2_Dependency_First/Last and GCS_First/Last, so only `*_First` ships. Which reading the values hold cannot
          be told; the paper says only that inputs were "data available during the ED visit until the time of
          admission or discharge". Potential leak, kept on purpose: a vital or lab taken after the diagnosis.
        - Vitals and blood labs are released as k-means clusters (k = 5) of the values plus "not recorded" (paper,
          Data preprocessing). Potential leak, kept on purpose: the authors fit the clusters over all visits, so the
          cluster edges include our test windows (a weak transductive step, LEAK-30); the raw values are not
          released. Kept as bioresponse, taiwanese_bankruptcy and cooking_time (Lennart, 2026-10-19). The cluster labels are not in value order (temperature: fever in 81% of cluster
          3, 53% of cluster 2, 15% of 1, 6-7% of 4 and 5), so they ship as unordered categories (CLEAN-14).
        - "not_reported" means not recorded and becomes missing (CLEAN-10); a missing value keeps the information the
          paper wanted from it. Five exam flags ship as present-only, "1" or "not documented": `abd_soft`, `gen_neg`,
          `alert` and `oriented` hold only "1" or "not_reported", so there the code is the flag's other state; the
          altered-mental-status flag `ams` also held a documented "0", but the "0" stops being recorded at 0.84-0.86
          of both blocks, inside the newest test windows ("0" 0.05-0.06 of visits to 0.00-0.01, "not_reported" 0.87
          to 0.95, "1" steady at 0.05-0.06), so its "0" joins "not documented" (curator's decision, 2026-12-01).
          The registration codes "Unknown" (race, ethnicity, marital status, employment) and "Patient Refused"
          (race, ethnicity) only mean the value is unknown and become missing too (CLEAN-10, as anes_voting_2026).
          Ten urinalysis
          grades ship as ordered categories in their scale's order (`ORDINAL_LEVELS`: bacteria none to marked, the
          others negative, small, moderate, large; CLEAN-14), and "other", outside the scale, is missing (999 rows of
          `ua_blood` in the file, 17-150 elsewhere; what it held is not documented); the 15 ketone results "4+" join
          "large", the top of the scale. `ua_nitrite` is nominal, and its "other" (150 rows in the file, 106 kept) is
          missing too, as in the grades. `ua_ph` ships as a number ("other" is missing); `ua_spec_grav` outside
          1.000-1.060 (199 rows in the file, from 0.018 to 5.5) is impossible and becomes missing (CLEAN-11).
        - In 724 kept visits (1.3%) every registration field is missing at once (gender, race, ethnicity, language,
          marital status, employment, insurance): a failed join, spread over the history, 21.0% positive against
          27.5%. Kept as missing (CLEAN-10).
        - Past diagnoses and outpatient medication classes fill over the history as the health record grows (a past
          UTI diagnosis in 2.5% of the first visits, 7.5% of the last); the check's rarer-value shifts
          (`Diabetes_mellitus_with_complications`, `SMOKING_DETERRENTS`, `IMMUNOSUPPRESANT`, the mental health
          history) are that filling, which the health system's next visits share. Kept.
        - What carries the signal (untuned LightGBM on the nine windows, run 2026-11-30, with `UTI_diag` then an input): ROC AUC 0.887 (0.875-0.894)
          against 0.645 for the diagnosis's training rates, log loss 29-36% lower in all nine windows; the urinalysis
          alone 0.879; without `UTI_diag` 0.887 (within about 0.002 in every window); without the vitals and blood labs
          0.886 (log loss 0.0006 better to 0.0046 worse). Within each diagnosis group the model ranks at 0.849 (UTI
          diagnosis) and 0.863 (none). The paper's XGBoost reached 0.904 on its random 80/20 split without the
          diagnosis but with `alt_diag`, the disposition and the outpatient anti-infective classes, which we drop as
          the decision or after it: not like for like (TP-11); it was also measured on the defective rows.
        - Published urinalysis rules, unfitted (TP-4), on the same nine windows (mean, min-max; log loss from each
          rule cell's training rate; run 2026-11-30): LightGBM beats every rule in every window.

        | Rule | ROC AUC | Log loss | LightGBM log loss lower by |
        |---|---|---|---|
        | Nitrite positive | 0.642 (0.628-0.650) | 0.525 | 27-32% |
        | Leukocyte esterase positive | 0.736 (0.721-0.748) | 0.502 | 25-30% |
        | Nitrite or leukocyte esterase positive (sensitivity 0.86, specificity 0.63) | 0.747 (0.734-0.757) | 0.490 | 23-28% |
        | Nitrite and leukocyte esterase positive | 0.630 (0.620-0.639) | 0.531 | 28-33% |
        | Leukocyte esterase grade + 3 x nitrite (ranked) | 0.815 (0.807-0.825) | 0.445 | 16-20% |
        | Positive rate of training | | 0.601 | |
        | LightGBM, all features | 0.887 (0.875-0.894) | 0.363 | |

        - Target: `UCX_abnormal` (yes/no). Methods: ">10^4 colony forming units (CFU)/high powered field (HPF)";
          Limitations: "Our choice of 10^4 cfu/mL". A culture count is per mL and HPF is a microscopy unit, so the
          threshold is read as 10^4 cfu/mL. "Mixed flora results were only considered positive if there was the
          presence of Escherichia coli." A positive culture stands in for a UTI that needs treatment: in this sick
          cohort (45% admitted) some positives are asymptomatic bacteriuria or contamination (USE-5). The collection
          method (clean catch or catheter), pregnancy and earlier cultures, which the provider holds, are not in the
          release.
    """

    # Task
    target = "UCX_abnormal"
    problem_type = "binary_classification"
    metric = Metric.source(
        "roc_auc",
        original="Area under the ROC curve",
        reference=(
            "Taylor et al. 2018, PLOS ONE 13(3):e0194085, Methods, Model comparison/Analysis: 'We report the area "
            "under the curve (AUC) of the receiver operating characteristic (ROC) as the primary measure of model "
            "prediction.'"
        ),
        definition="Area under the ROC curve of the predicted probability of a positive urine culture",
    )

    # Splits
    splits_comment = """
        Nine windows of 3,200 visits in the rebuilt order (`visit_order`), walking back from the newest; each trains
        on every earlier visit (50% to 94% of the rows, SPLIT-14), and nine windows match the 3 x 3 folds a random split
        of this size gets (SPLIT-15). The use case is the health system scoring its next visits with a model fit on its
        past ones: the paper says other institutions would "build their own models", and the release names no ED, so
        the step to another site cannot be tested. At about 2,000 kept visits a month, a window is about 5-7 weeks
        (ICD anchor / even volume); the windows hold 27% to 30% positive cultures against 26-27% in training. They walk
        back contiguously from the newest because the 50% training floor confines the tests to the newest visits
        anyway: the nine windows cover about 12-14 months (about late May 2015 or March 2015 to May 2016), every season
        once (SPLIT-12). The refit cadence (every 1-2 months) is assumed; the source gives none. No gap: the culture
        returns within 24-48 hours (paper, Introduction), about 130 visits, under 5% of a window, and the outcome
        horizon is fixed (SPLIT-10); a 200-visit gap (about three days) changes the ROC AUC by -0.0003 on average (at
        most 0.0013 in a window); the 130-180 cultures still pending at each window start are accepted: dropping the
        last 150 training rows changes the ROC AUC by -0.0004.
        The order is rebuilt (curation notes), so the windows count visits, not days, and a block boundary can be off by
        about a week. A change point in one block only, or at different relative positions in the two blocks, would
        overturn it (SPLIT-22). The dated check found none: the ICD-9 to ICD-10 switch (1 October 2015) shows in
        `UTI_diag` at 0.739 and 0.736 of the two blocks, and a GCS reporting change at 0.802 and 0.803; this agrees
        with the order without proving it. Seasonal phases (shortness of breath and falls peak in winter, positive
        cultures in summer, a fever period of 11.5 months), two one-bin urobilinogen outages at the same positions in
        both blocks and the aligned RDW, Basophils and `ams` reporting steps back it too, and a sort by site or by
        patient is ruled out. The 0.96 correlation of the two blocks' profiles is mostly trend (first differences -0.16
        to +0.19); the aligned steps tie the blocks. Patients cannot be identified (`PATID` does not key them), so a
        returning patient's earlier visits may train a window that tests a later one, as when the health system scores
        a returning patient (USE-10). The source split visits at random 80/20 (its `split` column); the random folds
        cannot show the step forward.
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="visit_order",
        splits=TemporalSplits(window=3200, unit="rows", n_windows=9, min_train_fraction=0.5),
        # the visit's order (the prediction point), declared `label` only to keep it out of the inputs, as fremtpl2
        time_of="label",
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / RAW_FILE, low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.sort_values("ID", kind="stable").reset_index(drop=True)
        # The rebuilt order: the relative position inside each `split` block, which is in time order (curation notes)
        rel = df.groupby("split").cumcount() / df.groupby("split")["ID"].transform("size")
        # Drop the period with incomplete culture results (and, within it, the diagnosis copied from `abx`)
        keep = rel >= LABEL_PERIOD_START
        df = df[keep].copy()
        df["_rel"] = rel[keep]
        df = df.sort_values(["_rel", "split"], kind="stable").reset_index(drop=True)
        df["visit_order"] = np.arange(len(df), dtype="int64")
        df = df.drop(columns="_rel")
        # Exact duplicate visits: keep the first
        df = df[~df.drop(columns=[*IDENTIFIERS, "visit_order"]).duplicated(keep="first")]
        # Identifiers, and the decision or what follows it
        df = drop_columns(df, IDENTIFIERS + AFTER_DECISION)
        # Identical copies of each vital: keep `*_First`
        copies = [f"{v}_{s}" for v in VITALS for s in ("Last", "Max", "Min", "Mean")]
        df = drop_columns(df, [*copies, "O2_Dependency_Last", "GCS_Last"])
        # "not_reported" is not recorded: missing (CLEAN-10)
        # except in the exam flags shipped as present-only, where it is the other state ("not documented"); the
        # documented "0" of `ams`, which stops being recorded inside the test period, joins it
        flags = df[PRESENT_ONLY_FLAGS]
        df = df.mask(df == "not_reported")
        df[PRESENT_ONLY_FLAGS] = flags.replace({"not_reported": "not documented", "0": "not documented"})
        # Registration codes that only mean unknown or refused are missing (CLEAN-10)
        for col, codes in UNKNOWN_CODES.items():
            df.loc[df[col].isin(codes), col] = np.nan
        # A urinalysis grade outside its scale, or a nitrite result, of "other" is missing (CLEAN-14)
        for col in [*ORDINAL_LEVELS, "ua_nitrite"]:
            df.loc[df[col] == "other", col] = np.nan
        # "4+" (15 ketone results in the file) is the top of a dipstick scale whose 3+ reads as large
        df.loc[df["ua_ketones"] == "4+", "ua_ketones"] = "large"
        # pH as a number; "other" is missing
        df["ua_ph"] = pd.to_numeric(df["ua_ph"], errors="coerce")
        # Impossible specific gravity: missing (CLEAN-11)
        df.loc[~df["ua_spec_grav"].between(1.0, 1.06), "ua_spec_grav"] = np.nan
        return df.reset_index(drop=True)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        numeric = {"age", "ua_spec_grav", "ua_ph", "visit_order", self.target}
        return FeatureTypes(
            categorical=[c for c in df.columns if c not in numeric and c not in ORDINAL_LEVELS],
            ordinal=ORDINAL_LEVELS,
            string=[],
            datetime={},
        )
