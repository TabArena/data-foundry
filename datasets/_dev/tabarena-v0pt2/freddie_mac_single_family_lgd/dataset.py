"""Curated dataset definition for `freddie_mac_single_family_lgd` (data-foundry v2). Evidence: README.md."""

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
    decode,
    drop_columns,
    set_missing,
)

ORIG_COLUMNS = [
    "credit_score",
    "first_payment_date",
    "first_time_homebuyer",
    "maturity_date",
    "msa",
    "mi_pct",
    "n_units",
    "occupancy_status",
    "original_cltv",
    "original_dti",
    "original_upb",
    "original_ltv",
    "original_interest_rate",
    "channel",
    "prepayment_penalty",
    "amortization_type",
    "property_state",
    "property_type",
    "postal_code",
    "loan_id",
    "loan_purpose",
    "original_loan_term",
    "n_borrowers",
    "seller_name",
    "super_conforming",
    "pre_harp_loan_id",
    "special_eligibility_program",
    "harp_indicator",
    "property_valuation_method",
    "interest_only",
    "vantage_score_4",
]
"""The 31 fields of the origination file, in file order (file_layout.xlsx of release 48; the files have no header)."""

PERF_COLUMNS = [
    "loan_id",
    "period",
    "current_upb",
    "delinquency_status",
    "loan_age",
    "remaining_months",
    "defect_settlement_date",
    "modification_flag",
    "zero_balance_code",
    "zero_balance_date",
    "current_interest_rate",
    "non_interest_bearing_upb",
    "ddlpi",
    "mi_recoveries",
    "net_sales_proceeds",
    "non_mi_recoveries",
    "total_expenses",
    "legal_costs",
    "maintenance_costs",
    "taxes_insurance",
    "misc_expenses",
    "actual_loss",
    "cumulative_modification_cost",
    "step_rate_indicator",
    "payment_deferral",
    "eltv",
    "zero_balance_removal_upb",
    "delinquent_accrued_interest",
    "disaster_delinquency",
    "borrower_assistance_plan",
    "current_modification_cost",
    "interest_bearing_upb",
    "mi_cancellation",
    "servicer_name",
    "bankruptcy_cramdown_costs",
]
"""The 35 fields of the monthly performance file, in file order (file_layout.xlsx of release 48)."""

STATE_FIELDS = [
    "period",
    "current_upb",
    "delinquency_status",
    "loan_age",
    "remaining_months",
    "modification_flag",
    "current_interest_rate",
    "non_interest_bearing_upb",
    "cumulative_modification_cost",
    "step_rate_indicator",
    "payment_deferral",
    "eltv",
    "disaster_delinquency",
    "borrower_assistance_plan",
    "mi_cancellation",
    "servicer_name",
]
"""The monthly fields kept from the loan's record in its default month (suffix `_at_default`). The loss fields are
filled only at the disposition, and `interest_bearing_upb` is the current UPB minus the non-interest-bearing UPB."""

OUTCOME_FIELDS = [
    "zero_balance_code",
    "zero_balance_date",
    "defect_settlement_date",
    "mi_recoveries",
    "net_sales_proceeds",
    "non_mi_recoveries",
    "total_expenses",
    "legal_costs",
    "maintenance_costs",
    "taxes_insurance",
    "misc_expenses",
    "actual_loss",
    "zero_balance_removal_upb",
    "delinquent_accrued_interest",
    "bankruptcy_cramdown_costs",
]
"""The fields of the loan's final record (its disposition): the target and its parts, never features (LEAK-10)."""

CREDIT_EVENT_CODES = [2, 3, 9, 15]
"""Zero Balance Codes with a calculated Actual Loss (user guide): third party sale, short sale or charge off, REO
disposition, whole loan sale."""

DEFECT_CODE = 96
"""Zero Balance Code of a confirmed underwriting or servicing defect before a credit event (Actual Loss null)."""

DEFAULT_MONTHS_PAST_DUE = 3
"""The delinquency status from which a loan is in default: 03 = 90-119 days past due."""

REO_ACQUISITION = 999
"""The delinquency status `RA` (REO acquisition) as a number above every count of months past due."""

LOSS_DISCLOSURE_LAG_MONTHS = 3
"""Months from the zero-balance date until the loss is disclosed (FAQ: "Loss information is populated after a 90-day
lag based on the Zero Balance Date"; user guide: Actual Loss is null for loans disposed within the three months prior
to the performance cutoff date)."""

LAST_DEFAULT_MONTH: pd.Timestamp | None = None
"""The newest default month kept: later defaults are not yet resolved often enough for their losses to stand for the
month (LEAK-24, SPLIT-9). TODO(verify): set it from `default_outcomes.parquet` (the share of the 90-day defaults of each
month still open at the performance cutoff), where the open share stays below a level the curator signs off."""

SENTINELS = {
    "credit_score": ["9999"],
    "vantage_score_4": ["9999"],
    "mi_pct": ["999"],
    "n_units": ["99"],
    "original_cltv": ["999"],
    "original_dti": ["999"],
    "original_ltv": ["999"],
    "n_borrowers": ["99"],
    "eltv_at_default": ["999"],
    "first_time_homebuyer": ["9"],
    "occupancy_status": ["9"],
    "channel": ["9"],
    "loan_purpose": ["9"],
    "property_type": ["99"],
    "postal_code": ["000"],
    "property_valuation_method": ["7", "9"],  # TODO(verify): 9 on loans before 2017 (not in the release 48 guide)
    "mi_cancellation_at_default": ["7"],
    "delinquency_status_at_default": ["XX"],
}
"""The user guide's codes for Not Available (and 000 = Unknown for the postal code). TODO(verify): written as in the
files (a code read as text with leading zeros or spaces would not match)."""

CODE_LABELS = {
    "first_time_homebuyer": {"Y": "yes", "N": "no"},
    "occupancy_status": {"P": "primary residence", "I": "investment property", "S": "second home"},
    "channel": {"R": "retail", "B": "broker", "C": "correspondent", "T": "third party, not specified"},
    "prepayment_penalty": {"Y": "yes", "N": "no"},
    "property_type": {
        "CP": "cooperative",
        "CO": "condominium",
        "PU": "planned unit development",
        "SF": "single-family",
        "MH": "manufactured housing",
    },
    "loan_purpose": {
        "P": "purchase",
        "C": "refinance, cash out",
        "N": "refinance, no cash out",
        "R": "refinance, not specified",
    },
    "super_conforming": {"Y": "yes", "N": "no"},
    "special_eligibility_program": {"H": "Home Possible", "F": "HFA Advantage", "R": "Refi Possible"},
    "harp_indicator": {"Y": "relief refinance", "N": "not relief refinance"},
    "property_valuation_method": {"1": "appraisal waiver (ACE)", "2": "appraisal", "3": "other", "4": "ACE+ PDR"},
    "interest_only": {"Y": "yes", "N": "no"},
    "modification_flag_at_default": {"Y": "modified this month", "P": "modified before"},
    "step_rate_indicator_at_default": {"Y": "step modification", "N": "non-step modification"},
    "payment_deferral_at_default": {"C": "this month", "P": "before"},
    "disaster_delinquency_at_default": {"Y": "yes"},
    "borrower_assistance_plan_at_default": {"F": "forbearance", "R": "repayment", "T": "trial period"},
    "mi_cancellation_at_default": {"Y": "cancelled", "N": "not cancelled"},
}
"""The user guide's enumerations in words (CLEAN-12). TODO(verify): every code in the files has a label (a code
without one raises)."""

FLAG_FILLS = {
    "modification_flag_at_default": "not modified",
    "step_rate_indicator_at_default": "not modified",
    "payment_deferral_at_default": "none",
    "disaster_delinquency_at_default": "no",
    "borrower_assistance_plan_at_default": "none",
}
"""What an empty monthly flag means (user guide: Null = Not Modified, not delinquency due to disaster, no workout
plan). TODO(verify): before January 2014 the disaster and assistance-plan flags are not populated, so their empty value
there is "not recorded", not "no" (a column that starts being recorded within the history)."""

NUMERIC = [
    "credit_score",
    "vantage_score_4",
    "mi_pct",
    "n_units",
    "original_cltv",
    "original_dti",
    "original_upb",
    "original_ltv",
    "original_interest_rate",
    "original_loan_term",
    "n_borrowers",
    "current_upb_at_default",
    "delinquency_status_at_default",
    "loan_age_at_default",
    "remaining_months_at_default",
    "current_interest_rate_at_default",
    "non_interest_bearing_upb_at_default",
    "cumulative_modification_cost_at_default",
    "eltv_at_default",
    "actual_loss",
    "zero_balance_removal_upb",
]

CATEGORICAL = [
    "first_time_homebuyer",
    "msa",
    "occupancy_status",
    "channel",
    "prepayment_penalty",
    "property_state",
    "property_type",
    "postal_code",
    "loan_purpose",
    "seller_name",
    "super_conforming",
    "special_eligibility_program",
    "harp_indicator",
    "property_valuation_method",
    "interest_only",
    "modification_flag_at_default",
    "step_rate_indicator_at_default",
    "payment_deferral_at_default",
    "disaster_delinquency_at_default",
    "borrower_assistance_plan_at_default",
    "mi_cancellation_at_default",
    "servicer_name_at_default",
]


def months(text: pd.Series) -> pd.Series:
    """A YYYYMM field as the first day of its month."""
    return pd.to_datetime(text, format="%Y%m", errors="raise")


def default_state(history: pd.DataFrame) -> pd.DataFrame:
    """One row per loan: its record in the month its last spell of 90 or more days past due began, before the
    disposition record. A loan that reaches the disposition without such a spell gets its last record before it,
    marked in `default_basis`.
    """
    h = history.sort_values(["loan_id", "period"], kind="stable")
    before = h[h["zero_balance_code"].isna()]
    in_default = before["dq"] >= DEFAULT_MONTHS_PAST_DUE
    previous = in_default.groupby(before["loan_id"], sort=False).shift(1, fill_value=False)
    starts = before[in_default & ~previous].groupby("loan_id", sort=False).tail(1)
    last = before.groupby("loan_id", sort=False).tail(1)
    state = pd.concat(
        [
            starts.assign(default_basis="90 days past due"),
            last[~last["loan_id"].isin(starts["loan_id"])].assign(default_basis="last record before disposition"),
        ]
    )
    return state.sort_values("loan_id", kind="stable")


class FreddieMacSingleFamilyLgd(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "When a US mortgage held by Freddie Mac goes 90 days past due, what share of its balance will be lost "
            "once the loan is disposed of?"
        ),
        use_case=(
            "When a loan defaults, the holder of its credit risk (Freddie Mac, or an investor in its credit risk "
            "transfer deals) estimates the loss given default for its loss reserve, its capital (the LGD of the Basel "
            "IRB approach) and the pricing of risk-sharing deals, before the foreclosure or sale settles it."
        ),
        row=(
            "One fixed-rate single-family mortgage of Freddie Mac's loan-level sample (50,000 loans drawn per "
            "origination year) that went 90 days past due and was later disposed of in a credit event: a "
            "third-party sale, short sale or charge-off, REO sale or whole-loan sale."
        ),
        predicted=(
            "Loss given default: Freddie Mac's Actual Loss (balance plus delinquent interest and expenses, minus sale "
            "proceeds and recoveries) over the balance removed at disposition, months to years after the default."
        ),
        known=(
            "The loan's terms and borrower at origination (credit score, LTV, debt-to-income, rate, purpose, property, "
            "state and area, seller) and its state in the default month: balance, age, rate, modification, deferral "
            "and assistance flags, servicer, and from April 2017 Freddie Mac's estimated current LTV."
        ),
        known_at_scoring="",
        split=(
            "Later years of defaults, each trained on the earlier defaults whose losses were disclosed when the year "
            "began. TODO(verify): the windows."
        ),
        changes=(
            "We build the task from the monthly records: the default month and the loan's state then, the target as "
            "Actual Loss over the removal balance; loans repurchased for defects and defaults too recent to be "
            "resolved are left out."
        ),
        fit="direct",  # TODO(verify): "approximate" while the population question (cures left out) is open
        fit_reason=(
            "TODO(verify): the inputs are what the holder knows in the default month and the target is the agency's "
            "own loss; but only defaults that ended in a disposition with a loss are in, which the holder cannot "
            "know at default."
        ),
    )

    # Dataset
    unique_name = "freddie_mac_single_family_lgd"
    domain = "finance"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset",
            license=(
                "Freddie Mac Terms and Conditions for the Single-Family Loan-Level Dataset (version effective November "
                "2025): use for internal purposes and for academic or research purposes; research results and derived "
                "products may be made public only for noncommercial purposes and only if they cannot be used to derive "
                "or recreate any part of the dataset; no licensing, distributing or re-posting of the dataset or "
                "derived products to third parties without a separate licence and distribution agreement "
                "(https://capitalmarkets.freddiemac.com/crt/docs/pdfs/fre_terms_conditions_sflld.pdf)."
            ),
            year="2013",
            files=("sample_orig_*.txt", "sample_perf_*.txt"),
            bibtex=r"""
                @misc{freddiemac2013sflld,
                  title = {Single-Family Loan-Level Dataset},
                  author = {{Freddie Mac}},
                  year = {2013},
                  howpublished = {\url{https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset}},
                  note = {First released March 2013; loan-level Actual Loss from the July 2016 refresh; General User Guide, release 48}
                }
            """,
        ),
    )
    data_tags = ("Spatial",)
    download_description = """
        Freddie Mac's Single-Family Loan-Level Dataset is downloaded from Clarity Data Intelligence after a free
        registration and sign-in (https://capitalmarkets.freddiemac.com/clarity; the dataset page
        https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset links to it). In Clarity, the Data Download
        section of the Single-Family Loan-Level Dataset (https://claritydownload.fmapps.freddiemac.com/CRT/#/sflld)
        lists the Standard Dataset's sample files, one zip per origination year, sample_YYYY.zip, each holding
        sample_orig_YYYY.txt (origination) and sample_perf_YYYY.txt (monthly performance), pipe-delimited and without
        a header. Download every year, 1999 to the newest (partial) year of the release, and unzip them:

        mkdir -p local-data-warehouse/freddie_mac_single_family_lgd
        for y in $(seq 1999 2026); do unzip -o sample_$y.zip -d local-data-warehouse/freddie_mac_single_family_lgd/; done

        TODO(verify): the release (number and performance cutoff date) of the files used, the file count and sizes,
        and the sha256 of each zip. `_prepare_raw_files` then writes credit_event_loans.parquet and
        default_outcomes.parquet into the same folder once.
    """
    curation_comments = """
        We start with the sample files of Freddie Mac's Single-Family Loan-Level Dataset (Standard Dataset), sample_orig_YYYY.txt and sample_perf_YYYY.txt for every origination year from 1999: a simple random sample of 50,000 loans per full vintage year and a proportionate number from the partial newest year, with every monthly record up to the loan's termination or the performance cutoff.

        - Prediction point: the default month, the month a loan's last spell of 90 or more days past due begins before its disposition (delinquency status 03 or more, from the due date of the last paid installment the servicer reports). The holder of the credit risk then estimates the loss for reserves, capital and the pricing of risk transfer (user guide: the data is to "help investors build more accurate credit performance models in support of ongoing credit risk-sharing initiatives"). Nothing from the months between the default and the disposition is a feature (LEAK-10).
        - TODO(verify): the default month. A loan that defaults, cures and defaults again is dated by its last spell before the disposition, the one that leads to the loss; count the loans with more than one spell and how far apart the first and last are.
        - TODO(verify): loans that reach a credit event without a 90-day spell (a short sale or third-party sale at under 90 days past due) are dropped: they have no default month the holder would see, only the month before the disposition. Count them by disposition code.
        - Target: `lgd` = Actual Loss / Zero Balance Removal UPB, for loans whose Zero Balance Code is 02 (third party sale), 03 (short sale or charge off), 09 (REO disposition) or 15 (whole loan sale), the codes for which the user guide computes Actual Loss = (Zero Balance Removal UPB + Net Sale Proceeds) + Delinquent Accrued Interest + Expenses + MI Recoveries + Non-MI Recoveries (recoveries negative); modification costs are not in it. TODO(verify): the identity on the components; the removal UPB against the UPB in the default month (modifications and deferrals in between); the share of LGD below 0 (gains) and above 1; clipping (Baesens et al. 2026 clip to [0, 1]; the values stay as published until the curator decides).
        - Dropped loans: Zero Balance Code 96 (a defect confirmed before a credit event) and loans with a defect settlement date after a credit event: Actual Loss is null for both (the seller repurchases the loan or makes Freddie Mac whole). TODO(verify): their count and default months.
        - Dropped loans: Actual Loss null for loans disposed within the three months before the performance cutoff (user guide), and a removal UPB of 0 or less. TODO(verify): counts.
        - Population, open for the curator (USE-5): loans that default and then cure, prepay, are modified and perform, or are sold as reperforming loans (code 16) carry no Actual Loss and are not in the data, nor are defaults still open at the cutoff. The holder does not know at default which loans will cure, so a model trained here predicts the loss given a disposition with a credit event, not the loss given default. TODO(verify): the shares from default_outcomes.parquet.
        - Time: `default_month` orders and splits the rows and is a feature (the holder knows it). `loss_known_month`, the zero-balance month plus the three-month disclosure lag, is a split input only (`label_known_on`): each train side holds only the defaults whose loss was disclosed before its window begins.
        - TODO(verify): LAST_DEFAULT_MONTH, the newest default month kept. Defaults near the cutoff are mostly unresolved (foreclosure takes months to years, longer in judicial states and after 2010), and the resolved ones lean to quick, cheaper dispositions (LEAK-24, SPLIT-9).
        - Note: Freddie Mac updates a disposed loan's loss in later releases when trailing expenses or recoveries arrive (user guide, "Actual Loss"), so the newest losses may still move, and a model refit in the past saw earlier values of some losses. TODO(verify): compare two releases if one is at hand.
        - Features at default: the current UPB, delinquency status, loan age, remaining months, current interest rate, non-interest-bearing (deferred) UPB, cumulative modification cost, the modification, step-rate, payment-deferral, disaster-delinquency, borrower-assistance-plan and MI-cancellation flags, the servicer name, and the estimated LTV (ELTV, from Freddie Mac's AVM, populated only from April 2017). TODO(verify): ELTV, the disaster flag and the assistance plan start being recorded within the history (`splits_feature_missing_in_test`); the AVM is revised ("Enhancements to our Automated Valuation Model (AVM) may also impact the estimated value of a property over time"), so a past ELTV may be a later estimate (a possible `Features: Revised Later`).
        - TODO(verify): the monthly DDLPI is left out until it is checked to be filled every month, not only at the disposition; the months past due are in the delinquency status.
        - Features at origination: every field of the origination file but the loan id, the pre-HARP loan id (an identifier; the HARP indicator stays), the maturity date (TODO(verify): the first payment date plus the term) and the amortization type (TODO(verify): constant FRM in the Standard Dataset).
        - Proxy missing values from the user guide's codes become missing (9999 credit scores, 999 LTV, CLTV, DTI, MI percentage and ELTV, 99 units and borrowers, 9, 99 and 7 category codes, postal code 000, delinquency XX), and the category codes become the user guide's words (CLEAN-12); an empty monthly flag means not modified, no deferral, no plan. TODO(verify): coding changes within the history (LTV 6-105% up to 2018 Q1 and 1-998% after; borrowers 1 or "more than 1" up to 2018 Q1 and a count after).
        - Left out as outcomes: the Zero Balance Code (the kind of disposition, decided after the default), the zero-balance date, the loss components, the delinquent accrued interest (it grows with the time to disposition) and the removal UPB (the denominator).
        - TODO(verify): repeated loans: one row per loan id; a HARP refinance links to its pre-HARP loan, rarely both in the sample; count the pairs.
        - Files left out: the full Standard Dataset (historical_data_YYYYQn.zip, the same fields for about 56 million loans; a larger version of the same task, for the curator), the Non-Standard Dataset (historical_data_excl_*, other products in another layout, last refreshed in release 30) and the CRT dashboards.
        - Note: Baesens et al. 2026 (arXiv 2605.18147) use this release as LGD1 (16,002 loans, 20 features, LGD clipped to [0, 1], ranked on R²); their recipe is not public, so this is our own construction.
    """

    # Task
    target = "lgd"
    problem_type = "regression"
    metric = Metric.fallback(
        reason=(
            "Freddie Mac releases data and sets no task or metric. Baesens et al. 2026 (arXiv 2605.18147, LGD1) "
            "report twelve regression metrics and rank on R², one ranked criterion among several (MET-5); on one test "
            "set R² orders models as RMSE does, so the fallback rmse."
        )
    )

    # Splits
    split_leaf = "L-ORDER.windows"
    splits_comment = """
        A credit-risk holder refits its LGD model once a year and estimates the loss of each loan that defaults in
        the next year, knowing the losses disclosed before the refit (PAN.when: after the panel; PAN.units: the same
        and new loans; PAN.calendar: shared months; the default month is recorded; L-ORDER.windows). One calendar
        year of default months per window, the refit cadence of an annual model review (assumed; the source gives
        none, for the curator's sign-off, SPLIT-12). Each train side keeps only the defaults whose loss was disclosed
        (the zero-balance month plus three months) before the window starts, so no slow, costly disposition still
        open then trains the model (SPLIT-9, SPLIT-10); no further gap. TODO(verify): the windows from
        `dataset windows` (the newest kept year always, the others argued; the crisis years hold most defaults, so
        SPLIT-14's floor of half the rows for training binds), the newest default month kept, and the share of each
        window's defaults still open at the cutoff.
    """
    temporal = Temporal(
        on="default_month",
        splits=TemporalSplits(window=1, unit="years", min_train_fraction=0.5),  # TODO(verify): cutoffs from windows
        label_known_on="loss_known_month",  # train only on losses disclosed before the window
    )

    # The monthly performance files are too large for pandas (tens of millions of loan-months): `_prepare_raw_files`
    # keeps, per vintage with polars, the records of the loans that ended in a credit event or a defect, and the first
    # 90-day month and final outcome of every loan that reached 90 days past due.
    prepared_raw_files = ("credit_event_loans.parquet", "default_outcomes.parquet")

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        import polars as pl

        read = {"separator": "|", "has_header": False, "infer_schema": False}
        loans, outcomes = [], []
        for orig_path in sorted(raw_dir.glob("sample_orig_*.txt")):
            vintage = orig_path.stem.removeprefix("sample_orig_")
            # TODO(verify): the files of the release downloaded have the 31 and 35 fields of ORIG_COLUMNS and
            # PERF_COLUMNS (earlier releases had fewer; a mismatch shifts every column after it).
            perf = pl.scan_csv(raw_dir / f"sample_perf_{vintage}.txt", new_columns=PERF_COLUMNS, **read)
            status = pl.col("delinquency_status").str.strip_chars()
            perf = perf.with_columns(
                pl.when(status == "RA")
                .then(REO_ACQUISITION)
                .otherwise(status.cast(pl.Int32, strict=False))
                .alias("dq"),
                pl.col("zero_balance_code").str.strip_chars().cast(pl.Int32, strict=False),
            )
            final = perf.filter(pl.col("zero_balance_code").is_not_null()).collect(engine="streaming")
            first_default = (
                perf.filter(pl.col("dq") >= DEFAULT_MONTHS_PAST_DUE)
                .group_by("loan_id", maintain_order=True)
                .agg(pl.col("period").min().alias("first_default_period"))
                .collect(engine="streaming")
            )
            outcomes.append(
                first_default.join(
                    final.select("loan_id", "zero_balance_code", "zero_balance_date"), on="loan_id", how="left"
                )
                .with_columns(pl.lit(vintage).alias("vintage"))
                .to_pandas()
            )
            events = final.filter(pl.col("zero_balance_code").is_in([*CREDIT_EVENT_CODES, DEFECT_CODE]))
            history = (
                perf.join(events.lazy().select("loan_id"), on="loan_id", how="semi")
                .select("loan_id", "zero_balance_code", "dq", *STATE_FIELDS)
                .collect(engine="streaming")
                .to_pandas()
            )
            state = default_state(history).drop(columns=["zero_balance_code", "dq"])
            state = state.rename(columns={c: f"{c}_at_default" for c in STATE_FIELDS})
            orig = pl.read_csv(orig_path, new_columns=ORIG_COLUMNS, **read).to_pandas()
            outcome = events.select("loan_id", *OUTCOME_FIELDS).to_pandas()
            loans.append(orig.merge(outcome, on="loan_id", how="inner").merge(state, on="loan_id", how="left"))
        pd.concat(loans).sort_values("loan_id", kind="stable").to_parquet(raw_dir / "credit_event_loans.parquet")
        pd.concat(outcomes).sort_values("loan_id", kind="stable").to_parquet(raw_dir / "default_outcomes.parquet")

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {
            "loans": pd.read_parquet(raw_dir / "credit_event_loans.parquet"),
            "outcomes": pd.read_parquet(raw_dir / "default_outcomes.parquet"),
        }

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        df = raw["loans"].replace({"": np.nan})

        # 1. Only the credit events with a calculated Actual Loss: codes 02, 03, 09 and 15, without a defect
        #    settlement (code 96, and a defect found after the event, both leave Actual Loss null).
        #    TODO(verify): the counts dropped.
        df = df[df["zero_balance_code"].isin(CREDIT_EVENT_CODES) & df["defect_settlement_date"].isna()]

        # 2. Loans with a 90-day spell before the disposition; the others have no default month the holder would
        #    see. TODO(verify): the count dropped, by disposition code.
        df = df[df["default_basis"] == "90 days past due"]

        # 3. Proxy missing values, numbers, and the user guide's words for the codes.
        df = set_missing(df, SENTINELS)
        df["delinquency_status_at_default"] = df["delinquency_status_at_default"].replace("RA", REO_ACQUISITION)
        for column in NUMERIC:
            df[column] = pd.to_numeric(df[column], errors="raise")
        df = decode(df, CODE_LABELS)
        df = df.fillna(FLAG_FILLS)

        # 4. Actual Loss disclosed (null for loans disposed within the three months before the cutoff) and a positive
        #    removal balance. TODO(verify): counts; the user guide's formula rebuilt from the components.
        df = df[df["actual_loss"].notna() & (df["zero_balance_removal_upb"] > 0)]

        # 5. The target: the loss over the balance removed at disposition. TODO(verify): the distribution (below 0,
        #    above 1) and the curator's call on clipping (Baesens et al. 2026 clip to [0, 1]).
        df[self.target] = df["actual_loss"] / df["zero_balance_removal_upb"]

        # 6. Times: the default month (the prediction point, a feature); the month the loss was disclosed (a split
        #    input only); the first payment date as a month.
        df["default_month"] = months(df["period_at_default"])
        df["loss_known_month"] = months(df["zero_balance_date"]) + pd.DateOffset(months=LOSS_DISCLOSURE_LAG_MONTHS)
        df["first_payment_date"] = months(df["first_payment_date"])

        # 7. Defaults too recent to be resolved often enough (LEAK-24). TODO(verify): LAST_DEFAULT_MONTH.
        if LAST_DEFAULT_MONTH is not None:
            df = df[df["default_month"] <= LAST_DEFAULT_MONTH]

        # 8. TODO(verify): duplicate loans (none expected: one row per loan id), HARP pairs, constant and all-missing
        #    columns (the amortization type; VantageScore before it was collected).
        return drop_columns(
            df,
            ["loan_id", "pre_harp_loan_id", "maturity_date", "amortization_type", "period_at_default", "default_basis"]
            + OUTCOME_FIELDS,
        )

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=CATEGORICAL,  # TODO(verify): msa and postal_code as categories (hundreds of levels)
            datetime=["default_month", "first_payment_date", "loss_known_month"],
        )
