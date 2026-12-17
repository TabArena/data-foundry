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
"""The delinquency status `RA` (REO acquisition) as a number above every count of months past due, so that it counts
as in default when the spells are found; the rows whose default month is the REO acquisition are then dropped (review
issue 4 B)."""

LOSS_DISCLOSURE_LAG_MONTHS = 3
"""Months from the zero-balance date until the loss is disclosed (FAQ: "Loss information is populated after a 90-day
lag based on the Zero Balance Date"; user guide: Actual Loss is null for loans disposed within the three months prior
to the performance cutoff date)."""

LAST_DEFAULT_MONTH = pd.Timestamp("2022-12-01")
"""The newest default month kept: later defaults are not yet resolved often enough for their losses to stand for the
month (LEAK-24, SPLIT-9). Measured on the sample files of the same release (the prepared files keep no loan's status
at the cutoff): of the defaults whose last 90-day spell began in 2022, 14 were still 90 or more days past due at the
June 2026 cutoff against 98 with a disclosed loss (12.5% open); 2023: 39 against 139 (22%); 2024: 152 against 130
(54%); 2025: 745 against 29 (96%)."""

LGD_BOUNDS = (-1.0, 2.0)
"""The target is winsorised to these bounds (review issue 3 C, Andrej 2026-12-17): 149 rows below -1 and 1,175 above 2
(0.2%) are set to the bound; every gain on sale and every loss up to twice the balance stays as published, and no
single small-balance loan sets a window's score (before, 48 of the 2022 window's 3,238 test rows gave 70% of the
training mean's squared error)."""

HPI_FILES = {"zip3": "hpi_at_3zip.xlsx", "state": "hpi_at_state.csv"}
"""FHFA's quarterly all-transactions house price indexes (not seasonally adjusted): three-digit ZIP codes (from 1995,
a developmental index; FHFA reports the MSA or the state's non-metro index where a ZIP area has too few sales) and
states (from 1975)."""

HPI_RELEASE_LAG_MONTHS = 2
"""Months from a quarter's end until FHFA releases its index (late in the second month: 2026Q3 came out in November
2026). In the default month the holder has the index of the last quarter that ended at least this long before the
month began."""

MIN_REMOVAL_UPB = 1_000
"""The smallest balance removed at disposition kept as a denominator: below it the loss is mostly expenses on a
balance already paid down (306 loans), not a share of the exposure."""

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
    "property_valuation_method": ["7"],
    "mi_cancellation_at_default": ["7"],
    "delinquency_status_at_default": ["XX"],
}
"""The user guide's codes for Not Available (and 000 = Unknown for the postal code), written as in the files."""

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
"""The user guide's enumerations in words (CLEAN-12); every code in the files has a label (a code without one
raises)."""

FLAG_FILLS = {
    "modification_flag_at_default": "not modified",
    "step_rate_indicator_at_default": "not modified",
    "payment_deferral_at_default": "none",
    "disaster_delinquency_at_default": "no",
    "borrower_assistance_plan_at_default": "none",
}
"""What an empty monthly flag means (user guide: Null = Not Modified, not delinquency due to disaster, no workout
plan). The disaster and assistance-plan flags are populated only from January 2014 (user guide; the first filled
monthly record of the defaulted loans is in 2014), so before then an empty value means "not recorded" and becomes
missing (NOT_RECORDED_BEFORE, LEAK-25)."""

NOT_RECORDED_BEFORE = {
    "disaster_delinquency_at_default": pd.Timestamp("2014-01-01"),
    "borrower_assistance_plan_at_default": pd.Timestamp("2014-01-01"),
}
"""Default months before which a monthly flag was not recorded (user guide: "Only populated for January 2014 and
following periods"): missing there, not "no" or "none"."""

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


def last_released_quarter(month: pd.Series) -> pd.Series:
    """The newest quarter whose FHFA index was out when the month began (HPI_RELEASE_LAG_MONTHS after its end)."""
    return (month - pd.DateOffset(months=HPI_RELEASE_LAG_MONTHS)).dt.to_period("Q") - 1


def mark_to_market_ltv(df: pd.DataFrame, hpi: dict[str, pd.DataFrame]) -> pd.Series:
    """The current LTV in the default month: the balance then over the property's value at origination moved by the
    house price index of its three-digit ZIP area (its state where FHFA gives none) from the origination quarter to
    the last quarter released by the default month.
    """
    origination = pd.PeriodIndex(
        pd.to_datetime(df["loan_id"].str[1:3], format="%y").dt.year.astype(str) + "Q" + df["loan_id"].str[4],
        freq="Q",
    )
    released = pd.PeriodIndex(last_released_quarter(df["default_month"]), freq="Q")
    origination = origination.where(origination <= released, released)  # an index not yet out: no change
    ratio = pd.Series(np.nan, index=df.index)
    for area, key in (("zip3", df["postal_code"]), ("state", df["property_state"])):
        table = hpi[area].set_index(["area", "quarter"])["index"]
        start = table.reindex(pd.MultiIndex.from_arrays([key, origination])).to_numpy()
        end = table.reindex(pd.MultiIndex.from_arrays([key, released])).to_numpy()
        ratio = ratio.fillna(pd.Series(end / start, index=df.index))
    value_at_origination = df["original_upb"] / (df["original_ltv"] / 100)
    return (100 * df["current_upb_at_default"] / (value_at_origination * ratio)).round(1)


def prepare_quarter(outer: Path, inner: str, parts: Path) -> None:
    """One origination quarter (historical_data_YYYYQn.zip inside historical_data_YYYY.zip): unpack it into a
    temporary folder next to the parts, write its credit-event loans and default outcomes, delete the unpacked
    files.
    """
    import shutil
    import tempfile
    import zipfile

    import polars as pl

    quarter = inner.removeprefix("historical_data_").removesuffix(".zip")
    done = [parts / f"{quarter}_{stem}.parquet" for stem in ("credit_event_loans", "default_outcomes")]
    if all(f.exists() for f in done):
        return
    tmp = Path(tempfile.mkdtemp(prefix=f"unpack_{quarter}_", dir=parts))
    try:
        with zipfile.ZipFile(outer) as year, zipfile.ZipFile(year.open(inner)) as members:
            members.extractall(tmp)
        read = {"separator": "|", "has_header": False, "infer_schema": False}
        # Release 48 files: 31 origination and 35 monthly fields on every line (earlier releases had fewer).
        perf = pl.scan_csv(tmp / f"perf_{quarter}.txt", new_columns=PERF_COLUMNS, **read)
        status = pl.col("delinquency_status").str.strip_chars()
        perf = perf.with_columns(
            pl.when(status == "RA").then(REO_ACQUISITION).otherwise(status.cast(pl.Int32, strict=False)).alias("dq"),
            pl.col("zero_balance_code").str.strip_chars().cast(pl.Int32, strict=False),
        )
        final, first_default = pl.collect_all(
            [
                perf.filter(pl.col("zero_balance_code").is_not_null()),
                perf.filter(pl.col("dq") >= DEFAULT_MONTHS_PAST_DUE)
                .group_by("loan_id", maintain_order=True)
                .agg(pl.col("period").min().alias("first_default_period")),
            ],
            engine="streaming",
        )
        first_default.join(
            final.select("loan_id", "zero_balance_code", "zero_balance_date"), on="loan_id", how="left"
        ).with_columns(pl.lit(quarter).alias("vintage")).write_parquet(done[1].with_suffix(".tmp"))
        events = final.filter(pl.col("zero_balance_code").is_in([*CREDIT_EVENT_CODES, DEFECT_CODE]))
        history = (
            perf.join(events.lazy().select("loan_id"), on="loan_id", how="semi")
            .select("loan_id", "zero_balance_code", "dq", *STATE_FIELDS)
            .collect(engine="streaming")
            .to_pandas()
        )
        state = default_state(history).drop(columns=["zero_balance_code", "dq"])
        state = state.rename(columns={c: f"{c}_at_default" for c in STATE_FIELDS})
        orig = pl.read_csv(tmp / f"orig_{quarter}.txt", new_columns=ORIG_COLUMNS, **read).to_pandas()
        outcome = events.select("loan_id", *OUTCOME_FIELDS).to_pandas()
        orig.merge(outcome, on="loan_id", how="inner").merge(state, on="loan_id", how="left").to_parquet(
            done[0].with_suffix(".tmp")
        )
        for f in done:
            f.with_suffix(".tmp").rename(f)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class FreddieMacSingleFamilyLgd(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "When a US mortgage held by Freddie Mac goes 90 days past due, what share of its balance will be lost if "
            "the loan ends in a foreclosure or distressed sale?"
        ),
        use_case=(
            "When a loan defaults, the holder of its credit risk (Freddie Mac, or an investor in its risk-transfer "
            "deals) estimates the loss severity, the share of the balance lost if the loan is liquidated, for its "
            "reserve, capital and deal pricing; the chance of liquidation is a separate model (expected loss = "
            "probability of liquidation times severity)."
        ),
        row=(
            "One fixed-rate single-family mortgage of Freddie Mac's Standard loan-level dataset (every loan it "
            "acquired from 1999) that went 90 days past due and was later disposed of in a credit event: a "
            "third-party sale, short sale or charge-off, REO sale or whole-loan sale."
        ),
        predicted=(
            "Loss severity: Freddie Mac's Actual Loss (balance plus delinquent interest and expenses, minus sale "
            "proceeds and recoveries) over the balance removed at disposition, winsorised to [-1, 2], months to years "
            "after the default."
        ),
        known=(
            "The loan's terms and borrower at origination (credit score, LTV, debt-to-income, rate, purpose, property, "
            "state and area, seller) and its state in the default month: balance, age, rate, modification, deferral "
            "and assistance flags, servicer, from April 2017 Freddie Mac's estimated current LTV, and a current LTV "
            "updated with FHFA's house price index of the loan's ZIP area."
        ),
        known_at_scoring="",
        split=(
            "Each of the default years 2014, 2018 and 2022, trained on the earlier defaults whose losses were disclosed "
            "when the year began."
        ),
        changes=(
            "We build the task from the monthly records: the default month and the loan's state then, the target as "
            "Actual Loss over the removal balance, winsorised to [-1, 2]; we add a current LTV from FHFA's house price "
            "index; loans repurchased for defects, loans whose default month is the REO acquisition and defaults too "
            "recent to be resolved are left out."
        ),
        fit="direct",
        fit_reason=(
            "The rows are the liquidated defaults a severity model is fitted on, the inputs are what the holder knows "
            "in the default month, the target is the agency's own loss and the split runs by default year; which "
            "defaults are liquidated is the separate liquidation model, not this task."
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
            year="2026",
            files=("historical_data_*.zip",),
            bibtex=r"""
                @misc{freddiemac2013sflld,
                  title = {Single-Family Loan-Level Dataset},
                  author = {{Freddie Mac}},
                  year = {2026},
                  howpublished = {\url{https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset}},
                  note = {First released March 2013; loan-level Actual Loss from the July 2016 refresh; General User Guide, release 48}
                }
            """,
        ),
        Source(
            role="part",
            platform="Other",
            url="https://www.fhfa.gov/data/hpi/datasets",
            license=(
                "None stated; FHFA's House Price Index is a work of a US federal agency (no copyright in the US, "
                "17 U.S.C. 105)."
            ),
            year="2026",
            name="FHFA's quarterly all-transactions house price indexes (2026Q3 release), joined by area and quarter",
            files=tuple(HPI_FILES.values()),
        ),
    )
    data_tags = ("Spatial",)
    download_description = """
        Freddie Mac's Single-Family Loan-Level Dataset is downloaded from Clarity Data Intelligence after a free
        registration and sign-in (https://capitalmarkets.freddiemac.com/clarity; the dataset page
        https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset links to it). In Clarity, the Data Download
        section of the Single-Family Loan-Level Dataset (https://claritydownload.fmapps.freddiemac.com/CRT/#/sflld)
        lists the Standard Dataset's full files by origination year, historical_data_YYYY.zip, each holding one zip per
        origination quarter (historical_data_YYYYQn.zip) with orig_YYYYQn.txt (origination) and perf_YYYYQn.txt
        (monthly performance), pipe-delimited and without a header. Download every year, 1999 to 2026, into the
        warehouse folder, without unzipping:

        local-data-warehouse/freddie_mac_single_family_lgd/historical_data_1999.zip ... historical_data_2026.zip

        The files used (downloaded 2026-12-16 and 2026-12-17) are release 48: the newest monthly reporting period is
        June 2026 (the performance cutoff); originations from January 1999 to June 2026 (2026: Q1 and Q2 only). 28 zips,
        43.65 GB (110 quarters, about 350 GB unzipped). sha256:

        historical_data_1999.zip cbfce3ef41da1e06fb6de07d07523e53076461913dd8cc4fdbac0700b87f1570
        historical_data_2000.zip 6d9380887ccebefa70cfbc9f7a301535a3a7a6c2574fa884bcbb8bdefa8a392c
        historical_data_2001.zip 2a1d4c69cffb666bd95dfbf7ebd89a72158ab01abf91119552e2e91853b26df1
        historical_data_2002.zip 58a1ea4966cfff024e5f2b5522c7c225ce5822cc510fa8fb7d761b9e5a54d593
        historical_data_2003.zip de896211b172c8954aa0b3023222cc967f6bdc1523c17c96e89b86ae008dddd8
        historical_data_2004.zip cfdfb2ed6330583f5039587e1e0c5f1006645597352ef6c0e1220160b90d9bb8
        historical_data_2005.zip ba6e0e0a4953c1fe0d3edf1c158afce4827b0fdcb68e8c5b8100b8085a760e07
        historical_data_2006.zip d328ed906b54e3372cdb624194989d7540aa554adeda0ba05860e0533833fcd0
        historical_data_2007.zip f79627751bd74beeda746d0b32c8e6a917f1cd3ceeb92a93cbec57387b0c1217
        historical_data_2008.zip ebb1ad0c5bdec3eea37a14cc4de7e95e87fbddf21faf80298b350c4e65adab84
        historical_data_2009.zip a866b5c50c505ec1e1250d031c2dcfaf99ef26455ce65afd5f01e36146645dbd
        historical_data_2010.zip 32afdccca6c41b633c9f64e78f5c2e7bc0d6412f7abfc394640368a1374bbe35
        historical_data_2011.zip 7609bfb36b5622d627e0134753dc5d05cf081ba82e44ca19663dd1ff6e79be2f
        historical_data_2012.zip 9602a6737206eb314144eb8ca83baaeb2ac753b012c2250a1942c0b8d374caf4
        historical_data_2013.zip d547012c770eb743e578f460c40aa21d2e76c6e6c433870580b254949c4cd94a
        historical_data_2014.zip 217bd4af5bdf63d3665d6b7d43b47041e7059180295c5c43b838a2c8c96ce8e7
        historical_data_2015.zip 1c9f0204410a78e5db07abd39614baeecfc29fd61509ec7e44a018c8a8436ed1
        historical_data_2016.zip ccec3ff38049291424af12ac7f77b9b3b78eb9cb833674e44c30ba7af04bb5cc
        historical_data_2017.zip b65713c579cba342085e404c446d8b254be0fa93d7f52668ac62935d2b975b2f
        historical_data_2018.zip 072c5a8982f5dbeaa1c42cdf451025b9e342a05c436a1600603c4c4fb838568a
        historical_data_2019.zip 29ce1edd46e3bf035e67c64b2ca1f9be4c76df0c52a5de2e0c6a98ef8957fcf5
        historical_data_2020.zip 0ffc6e5920af9f342d7918de01bc0f1d76d3511a27b84d437b4f78f8d8c71d26
        historical_data_2021.zip 8d92b139b126c594e21f5236b0092e4ee37fd7f5991d8d9ef2ea3304f30e592e
        historical_data_2022.zip 54c6ebe95a16ea4265a3ce61b54243c235dc076374d7524906021bdb5a31b55e
        historical_data_2023.zip 7a50c01f845f3d0b8726333a8be0b01883751ab67afccdd483d337dbc91ce5ec
        historical_data_2024.zip 1c62444ef6682ccc39e098994e10860ce41d5eb11e6284db619ef1d9422b2eea
        historical_data_2025.zip 1385e390d17114837d905202d42050ceb26c8670f12b70cbd0810f309af4c103
        historical_data_2026.zip 507ea11df9186e991ea555bfd7174a374f32c5a24604e025e242a312a13fb03a

        FHFA's quarterly all-transactions house price indexes, from https://www.fhfa.gov/data/hpi/datasets (no
        registration), into the same folder: the three-digit ZIP index
        https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_at_3zip.xlsx and the state index
        https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_at_state.csv. The files used (downloaded 2026-12-17)
        run to 2026Q3; FHFA revises earlier quarters with each release, so a later download gives slightly different
        values. sha256:

        hpi_at_3zip.xlsx 1d9921e4d44f34d3e18c3ac43405d01ccc63b87fe20f174c07cfe4f0cb01ffc5 (3,217,809 bytes)
        hpi_at_state.csv 1df21673c8bf7d9607711e7d05ff265daae4c8993f3c4ded5adfbd1a466501dd (188,900 bytes)

        `_prepare_raw_files` unpacks one quarter at a time into `_parts/` (deleted after each quarter), writes
        credit_event_loans.parquet and default_outcomes.parquet into the same folder once (about an hour on 48 CPUs),
        and leaves the zips as they are.
    """
    curation_comments = """
        We start with the full Standard Dataset of Freddie Mac's Single-Family Loan-Level Dataset (release 48, performance cutoff June 2026): orig_YYYYQn.txt and perf_YYYYQn.txt for every origination quarter from 1999Q1 to 2026Q2, every fixed-rate loan Freddie Mac acquired (49,483,298 loans; the release's "approximately 56 million" counts the Non-Standard Dataset too), with every monthly record up to the loan's termination or the cutoff. 2,187,233 of them reached 90 days past due at least once.

        - Prediction point: the default month, the month a loan's last spell of 90 or more days past due begins before its disposition (delinquency status 03 or more). The holder of the credit risk then estimates the loss for reserves, capital and the pricing of risk transfer (user guide: the data is to "help investors build more accurate credit performance models in support of ongoing credit risk-sharing initiatives"). Nothing from the months between the default and the disposition is a feature (LEAK-10).
        - The default month is the start of the last spell: 144,015 of the 638,629 credit events with a spell (22.6%) had more than one 90-day spell (median 23 months between the first and the last), and the last one is the spell that led to the loss. In 578,932 of the 587,200 rows the delinquency status in the default month is 03; 8,268 enter the spell at 4 or more months past due (a gap in the monthly reports). 600 enter it at REO acquisition, with no 90-day month the holder saw before the property became REO, and are dropped as the loans without a spell are (review issue 4 B, Andrej 2026-12-17).
        - Rows: the files hold 646,307 credit events (zero-balance codes 02, 03, 09, 15) and 129,956 defects (code 96). Dropped: 40,004 credit events with a defect settlement (Actual Loss null); 7,353 credit events without any 90-day spell (7,347 short sales or charge-offs, code 03; no default month the holder would see); 1,722 with Actual Loss null and no defect settlement (the user guide leaves it null for loans disposed within the three months before the cutoff); 306 whose balance removed at disposition is under $1,000 (the loss is then mostly expenses on a balance already paid down); 9,122 defaulting after December 2022 (below). 600 whose default month is the REO acquisition (above). 587,200 rows remain.
        - Target: `lgd` = Actual Loss / Zero Balance Removal UPB, the user guide's Actual Loss = (Zero Balance Removal UPB + Net Sale Proceeds) + Delinquent Accrued Interest + Expenses + MI Recoveries + Non-MI Recoveries (recoveries negative), which the components rebuild to the cent on all 19,681 disclosed losses of the sample files; modification costs are not in it. As published it runs from -23.13 to 34.42 (mean 0.481, median 0.449, 4.0% below 0, 8.0% above 1), and the 1,205 rows outside [-2, 2], mostly small balances, carried most of the newest windows' squared error (70% in 2022). Winsorised to [-1, 2] (review issue 3 C, Andrej 2026-12-17; Baesens et al. 2026 clip to [0, 1], An & Cordell drop the extremes): 148 rows set to -1 and 1,175 to 2 (0.2%); mean 0.479, median 0.449, 3.9% below 0, 8.0% above 1. The numerator is Freddie Mac's Actual Loss as published, delinquent accrued interest and MI recoveries included (review issue 11 A), and the denominator the balance removed at disposition, Freddie Mac's own ratio and the published studies' "UPB at liquidation" (review issue 7 A). The removal UPB differs from the UPB in the default month by more than 1% on 4.1% of the rows.
        - Population, open for the curator (USE-5): of the 2,187,233 loans that ever reached 90 days past due, 600,188 ended in a credit event with Actual Loss, 39,802 in a credit event later found defective, 1,722 in a credit event whose loss is not yet disclosed, 56,672 in a defect, 796,278 prepaid, 177,887 were sold as reperforming loans (code 16, no loss disclosed), and 514,684 had no zero balance at the cutoff (cured and active, or still delinquent). The holder does not know at default which loans will cure, so the task is loss severity given a credit event, the severity leg of expected loss = probability of liquidation x severity that the published studies on this release model (An & Cordell: liquidated loans, repurchases left out), with `fit="direct"` and no `Selection Bias`: the label exists only for liquidated loans (review issue 2 A, Andrej 2026-12-17).
        - Newest default month kept: December 2022 (LAST_DEFAULT_MONTH). In the sample files of the same release, 12.5% of the defaults whose last spell began in 2022 were still 90 or more days past due at the cutoff, against 22% for 2023, 54% for 2024 and 96% for 2025; the resolved ones of those years lean to quick dispositions (the median time from default to disposition is 15 months for 2024 and 6 for 2025, against 17-25 months for 2017-2022; LEAK-24, SPLIT-9).
        - Time: `default_month` orders and splits the rows and is a feature (the holder knows it). `loss_known_month`, the zero-balance month plus the three-month disclosure lag (FAQ: "Loss information is populated after a 90-day lag based on the Zero Balance Date"), is a split input only (`label_known_on`): each train side holds only the defaults whose loss was disclosed before its window begins.
        - Note: Freddie Mac updates a disposed loan's loss in later releases when trailing expenses or recoveries arrive (user guide, "Actual Loss": they "will be updated in subsequent data refreshes"), and 40,004 credit events lose their loss to a defect found later (in the sample files, 56% of them more than 3 months after the disposition), so the newest losses may still move or drop out, and a model refit in the past saw the first-disclosed values; with one release at hand this cannot be sized.
        - Features at default: the current UPB, delinquency status, loan age, remaining months, current interest rate, non-interest-bearing (deferred) UPB, cumulative modification cost, the modification, step-rate, payment-deferral, disaster-delinquency, borrower-assistance-plan and MI-cancellation flags, the servicer name, the estimated LTV (ELTV) from Freddie Mac's AVM, and the mark-to-market LTV (below).
        - Mark-to-market LTV (`mtm_ltv_at_default`, added on Andrej's ask, 2026-12-17; the input every published severity model on this release uses and the panel's domain practitioner asked for): the current UPB in the default month over the property's value at origination (original UPB / original LTV) moved by FHFA's quarterly all-transactions house price index from the origination quarter (in the loan id) to the newest quarter released when the default month began (released about two months after the quarter's end, HPI_RELEASE_LAG_MONTHS); the index of the loan's three-digit ZIP area (FHFA substitutes the MSA or the state's non-metro index where a ZIP area has few sales), else its state. Missing on 1,370 rows (0.2%: no current UPB or original LTV); median 81.7, above 100 on 22.3% of the rows, peaking at a median 91.0 for 2012 defaults and falling to 51.9 for 2022; where ELTV is filled (34,434 rows) the two correlate at 0.83 (medians 67.0 and 65.3).
        - Potential leak, kept on purpose: FHFA revises the earlier quarters of its index with every release, and the files are today's (2026Q3) release, so the index ratio of a past default month is a later estimate than the holder had; FHFA keeps no older releases. Archived copies of its state file (19 releases, 2014Q1-2021Q4) size the effect on 56,544 test rows: the release the holder had moves the ratio by a median 1.5% (99th percentile 3.2%) and the LTV by a median 1.0 point (99th percentile 2.9), today's release giving about 1 point more on average, against a spread of the feature of about 26 points; the state index stands for the ZIP index, whose old releases are not archived (record's review, issue 12).
        - Recording breaks (`splits_feature_missing_in_test` for ELTV and the two flags, accepted with review issues 5 A and 6 A, Andrej 2026-12-17): ELTV is 999 (not available) on every monthly record up to March 2017 and filled from April 2017 (on 79% of the rows defaulting from then on), so it is missing on 94% of the rows and on 96% of the newest window's train side. The disaster-delinquency and borrower-assistance-plan flags are filled only from 2014 (user guide: "Only populated for January 2014 and following periods"); their empty values before January 2014 are "not recorded" and become missing (470,097 rows, 80%, all on train sides; LEAK-25), as the MI-cancellation 7 does before 2015. The MI-cancellation indicator is 7 (not applicable) on every record before 2015.
        - Potential leak, kept on purpose (review issue 10 B, Andrej 2026-12-17): ELTV comes from Freddie Mac's AVM, whose enhancements "may also impact the estimated value of a property over time"; past months may be later estimates; one release cannot test it; compare the same loan-months in an older release to settle it.
        - Left out: the monthly DDLPI (filled on 0.1% of the monthly records before 2019 and at most 2.5% after; the months past due are in the delinquency status); the bankruptcy cramdown costs (filled only from October 2025, at the disposition).
        - Features at origination: every field of the origination file but the loan id, the pre-HARP loan id (an identifier; the HARP indicator stays; 25 of the 61,684 HARP loans among the credit events and defects have their pre-HARP loan among them too), the maturity date (the first payment date plus the term less one month on every loan), the amortization type and the interest-only indicator (FRM and N on every loan) and VantageScore 4.0 (reported only for loans originated in 2026).
        - Proxy missing values from the user guide's codes become missing (9999 credit scores, 999 LTV, CLTV, DTI, MI percentage and ELTV, 99 units and borrowers, 9, 99 and 7 category codes, postal code 000, delinquency XX), and the category codes become the user guide's words (CLEAN-12); an empty monthly flag means not modified, no deferral, no plan. Coding changes in the origination fields: LTVs above 105% appear only for HARP refinances from 2010 (the DTI of HARP loans is 999), counts of 3 or more borrowers only from 2018, and the property valuation method only from 2017 originations (7 before).
        - Files left out: the sample files (sample_YYYY.zip, 50,000 loans per origination year; the task was first built on them: 19,141 rows, 97-220 in the 2020-2022 windows), the Non-Standard Dataset (historical_data_excl_*, other products in another layout, last refreshed in release 30) and the CRT dashboards.
        - Note: Baesens et al. 2026 (arXiv 2605.18147) use this release as LGD1 (16,002 loans, 20 features, LGD clipped to [0, 1], ranked on R²); their recipe is not public, so this is our own construction.
        - Note: the terms (version of 2025-11-03) allow internal and noncommercial research use and bar redistributing the data or derived products, so only this definition ships, built from each user's own download.
    """

    accepted_check_warnings = {
        "splits_feature_missing_in_test": (
            "Accepted (Andrej, 2026-12-17, review issues 5 A and 6 A): the disaster-delinquency and "
            "borrower-assistance-plan flags are not recorded before January 2014 (user guide) and missing there; ELTV "
            "is filled only from April 2017; the windows before them meet the columns in test only, and later "
            "windows learn them from earlier rows (as fremtpl2)."
        ),
    }

    # Task
    target = "lgd"
    problem_type = "regression"
    metric = Metric.fallback(
        reason=(
            "Freddie Mac releases data and sets no task or metric. Baesens et al. 2026 (arXiv 2605.18147, LGD1) call R² "
            "the primary LGD metric and rank on it, on a target and predictions clipped to [0, 1]; our target keeps gains "
            "and losses above the balance up to [-1, 2] (MET-3), and within a fold R² ranks models as RMSE does, so "
            "the fallback rmse, unweighted: each liquidated loan counts once, as a default-weighted severity."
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
        (the zero-balance month plus three months) before the window starts, the deployed model's own position
        (SPLIT-10); no further gap. The defaults of the last one to two years before a window therefore train only
        when they were disposed fast and cheaply: in the 2022 window the 2020-2021 defaults that train have a mean
        LGD of 0.13, against 0.27 for the same default months read in 2026; such rows are 0.3% to 9.6% of each train
        side. Three windows, the count an IID split of these rows would get (SPLIT-33: a train side of about 391,000
        rows, over 250,000, gets one repeat of 3 folds; SPLIT-15), spread over the history (Andrej, 2026-12-17):
        2022, the newest year whose defaults are mostly resolved at the June 2026 cutoff (12.5% still open in the
        sample files) and the COVID forbearance years' end; 2018, the calm years; 2014, the end of the crisis wave
        and the oldest year whose train side keeps over half of the rows. They hold 29,821, 10,891 and 3,237 test
        rows and train on 61.1%, 89.1% and 96.8% of the rows; mean LGD 0.47, 0.36 and 0.27 in test against 0.46,
        0.49 and 0.49 on their train sides. An earlier window (2013, 2012) would keep 73% and 63% of the rows before
        it but only 49% and 35% with the label known. The default years 2015-2017 and 2019-2021 are tested in no
        window and train the later ones once their losses are disclosed; 13,969 rows (2.4%), defaults outside the test
        years whose loss was disclosed only after January 2022, train no window and are tested in none.
    """
    temporal = Temporal(
        on="default_month",
        splits=TemporalSplits(window=1, unit="years", cutoffs=(2014, 2018, 2022)),
        label_known_on="loss_known_month",  # train only on losses disclosed before the window
    )

    # The monthly performance files are too large for pandas (about 350 GB unpacked, billions of loan-months):
    # `_prepare_raw_files` unpacks one origination quarter at a time and keeps, with polars, the records of the loans
    # that ended in a credit event or a defect, and the first 90-day month and final outcome of every loan that
    # reached 90 days past due. The quarters run in parallel processes; each writes its two parts to `_parts/`, so an
    # interrupted run resumes.
    prepared_raw_files = ("credit_event_loans.parquet", "default_outcomes.parquet")

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        import os
        import shutil
        import zipfile
        from multiprocessing import get_context

        parts = raw_dir / "_parts"
        parts.mkdir(exist_ok=True)
        quarters = [
            (outer, inner)
            for outer in sorted(raw_dir.glob("historical_data_[12][0-9][0-9][0-9].zip"))
            for inner in sorted(zipfile.ZipFile(outer).namelist())
        ]
        if not quarters:
            raise FileNotFoundError(f"no historical_data_YYYY.zip in {raw_dir}")
        cpus = len(os.sched_getaffinity(0))
        workers = max(1, min(len(quarters), cpus // 4))
        # Forked workers take quarters from a queue (a forked process inherits `prepare_quarter`, which the loader's
        # module name keeps from being pickled); polars starts its threads only in them, never in this process.
        os.environ["POLARS_MAX_THREADS"] = str(max(1, cpus // workers))
        context = get_context("fork")
        tasks = context.Queue()
        for task in [*quarters, *[None] * workers]:
            tasks.put(task)

        def work() -> None:
            while (task := tasks.get()) is not None:
                prepare_quarter(*task, parts)

        processes = [context.Process(target=work) for _ in range(workers)]
        for process in processes:
            process.start()
        for process in processes:
            process.join()
        failed = [process.exitcode for process in processes if process.exitcode != 0]
        if failed:
            raise RuntimeError(f"{len(failed)} of {workers} workers failed (their tracebacks are above)")
        for name in self.prepared_raw_files:
            stem = name.removesuffix(".parquet")
            pd.concat(
                [pd.read_parquet(f) for f in sorted(parts.glob(f"*_{stem}.parquet"))], ignore_index=True
            ).sort_values("loan_id", kind="stable").to_parquet(raw_dir / name)
        shutil.rmtree(parts)

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        columns = ["area", "year", "quarter", "index"]
        zip3 = pd.read_excel(raw_dir / HPI_FILES["zip3"], header=4, usecols=range(4), names=columns)
        state = pd.read_csv(raw_dir / HPI_FILES["state"], header=None, names=columns)
        zip3["area"] = zip3["area"].astype(str).str.zfill(3)  # the postal code's three digits, as in the loan files
        for table in (zip3, state):
            table["quarter"] = pd.PeriodIndex.from_fields(year=table["year"], quarter=table["quarter"], freq="Q")
        return {
            "loans": pd.read_parquet(raw_dir / "credit_event_loans.parquet"),
            "outcomes": pd.read_parquet(raw_dir / "default_outcomes.parquet"),
            "hpi_zip3": zip3.drop(columns="year"),
            "hpi_state": state.drop(columns="year"),
        }

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        df = raw["loans"].replace({"": np.nan})

        # 1. Only the credit events with a calculated Actual Loss: codes 02, 03, 09 and 15, without a defect
        #    settlement (code 96, and a defect found after the event, both leave Actual Loss null).
        df = df[df["zero_balance_code"].isin(CREDIT_EVENT_CODES) & df["defect_settlement_date"].isna()]

        # 2. Loans with a 90-day spell before the disposition; the others (short sales and charge-offs, code 03)
        #    have no default month the holder would see.
        df = df[df["default_basis"] == "90 days past due"]

        # 3. Loans whose default month is the REO acquisition (status RA): no 90-day month the holder saw before the
        #    property became REO, as the loans in 2 (review issue 4 B, Andrej 2026-12-17).
        df = df[df["delinquency_status_at_default"] != "RA"]

        # 4. Proxy missing values, numbers, and the user guide's words for the codes.
        df = set_missing(df, SENTINELS)
        for column in NUMERIC:
            df[column] = pd.to_numeric(df[column], errors="raise")
        df = decode(df, CODE_LABELS)
        df = df.fillna(FLAG_FILLS)

        # 5. Actual Loss disclosed (null for loans disposed within the three months before the cutoff) and a removed
        #    balance of at least MIN_REMOVAL_UPB.
        df = df[df["actual_loss"].notna() & (df["zero_balance_removal_upb"] >= MIN_REMOVAL_UPB)]

        # 6. The target: the loss over the balance removed at disposition, winsorised to LGD_BOUNDS.
        df[self.target] = (df["actual_loss"] / df["zero_balance_removal_upb"]).clip(*LGD_BOUNDS)

        # 7. Times: the default month (the prediction point, a feature); the month the loss was disclosed (a split
        #    input only); the first payment date as a month.
        df["default_month"] = months(df["period_at_default"])
        df["loss_known_month"] = months(df["zero_balance_date"]) + pd.DateOffset(months=LOSS_DISCLOSURE_LAG_MONTHS)
        df["first_payment_date"] = months(df["first_payment_date"])

        # Flags not recorded before their start date are missing, not "no" (LEAK-25).
        for column, start in NOT_RECORDED_BEFORE.items():
            df.loc[df["default_month"] < start, column] = np.nan

        # 8. Defaults too recent to be resolved often enough (LEAK-24).
        df = df[df["default_month"] <= LAST_DEFAULT_MONTH]

        # 9. The mark-to-market LTV in the default month, from FHFA's house price index (needs the loan id).
        df["mtm_ltv_at_default"] = mark_to_market_ltv(df, {"zip3": raw["hpi_zip3"], "state": raw["hpi_state"]})

        # 10. Identifiers, a copy (the maturity date is the first payment date plus the term less one month on every
        #    loan), constant columns (fixed rate, no interest-only loans) and VantageScore (reported only for loans
        #    originated in 2026), then the outcome fields.
        return drop_columns(
            df,
            [
                "loan_id",
                "pre_harp_loan_id",
                "maturity_date",
                "amortization_type",
                "interest_only",
                "vantage_score_4",
                "period_at_default",
                "default_basis",
            ]
            + OUTCOME_FIELDS,
        )

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=CATEGORICAL,  # msa and postal_code: codes, hundreds of levels
            datetime=["default_month", "first_payment_date", "loss_known_month"],
        )
