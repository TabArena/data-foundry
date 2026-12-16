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

LAST_DEFAULT_MONTH = pd.Timestamp("2022-12-01")
"""The newest default month kept: later defaults are not yet resolved often enough for their losses to stand for the
month (LEAK-24, SPLIT-9). Of the defaults whose last 90-day spell began in 2022, 14 were still 90 or more days past
due at the June 2026 cutoff against 98 with a disclosed loss (12.5% open); 2023: 39 against 139 (22%); 2024: 152
against 130 (54%); 2025: 745 against 29 (96%)."""

MIN_REMOVAL_UPB = 1_000
"""The smallest balance removed at disposition kept as a denominator: below it the loss is mostly expenses on a
balance already paid down (12 loans in the sample, LGD from -0.33 to 657,341), not a share of the exposure."""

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
            "Each of the default years 2014 to 2022, trained on the earlier defaults whose losses were disclosed when "
            "the year began."
        ),
        changes=(
            "We build the task from the monthly records: the default month and the loan's state then, the target as "
            "Actual Loss over the removal balance; loans repurchased for defects and defaults too recent to be "
            "resolved are left out."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are what the holder knows in the default month and the target is the agency's own loss, but "
            "only defaults that ended in a credit event are in (a third of the loans that reached 90 days), which "
            "the holder cannot know at default."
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
            files=("sample_orig_*.txt", "sample_perf_*.txt"),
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
    )
    data_tags = ("Spatial",)
    download_description = """
        Freddie Mac's Single-Family Loan-Level Dataset is downloaded from Clarity Data Intelligence after a free
        registration and sign-in (https://capitalmarkets.freddiemac.com/clarity; the dataset page
        https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset links to it). In Clarity, the Data Download
        section of the Single-Family Loan-Level Dataset (https://claritydownload.fmapps.freddiemac.com/CRT/#/sflld)
        lists the Standard Dataset's sample files, one zip per origination year, sample_YYYY.zip, each holding
        sample_orig_YYYY.txt (origination) and sample_perf_YYYY.txt (monthly performance), pipe-delimited and without
        a header. Download every year, 1999 to 2026, and unzip them:

        mkdir -p local-data-warehouse/freddie_mac_single_family_lgd
        for y in $(seq 1999 2026); do unzip -o sample_$y.zip -d local-data-warehouse/freddie_mac_single_family_lgd/; done

        The files used (downloaded 2026-12-16) are release 48: the newest monthly reporting period is June 2026 (the
        performance cutoff) and the newest first payment date July 2026 (originations to June 2026). 28 zips, 1.17 GB
        (56 text files, 8.3 GB unzipped; 50,000 loans per origination year 1999-2025 and 25,000 for 2026). sha256:

        sample_1999.zip b6856604c4e033e01740221ee5cd80f6621ce6132f9d5ae507a1f6792c3e3660
        sample_2000.zip 511c105da3caf34a19093a207b1e4ffc3b7b0f045db3d4c52a6e584c5e78f736
        sample_2001.zip f4d9f32e37c43ac10dbd57bc0cadc5aa55e390a3359fadc244a19890480a7d38
        sample_2002.zip 2242e100a42e02387d0114779b1f66b046abd7cfaabedc0897520d5266274318
        sample_2003.zip 2b113dd630978eb907f38743de3d89eb3047a0d916be37179d7d3f7b3923c3af
        sample_2004.zip b3494418210179db76896464fcddc617bbb6921279bcbd72feb2b3cc233e3f76
        sample_2005.zip 27a82584e56ae9c061a9ff58940be6783da585158a4234e2480bb4a9126a1803
        sample_2006.zip 5a704b2ba4b8bfe4571331dccf6ed6cdd4b1e4181ede434932e2769518abee1a
        sample_2007.zip 7704cd03e7ddc2a373fd34fea0f0286d80863db19c7d4d9e6d32e5e0e03736b3
        sample_2008.zip e279a97b0f899b5736a1a657b8137afb0aa1c22fc3208a606459f6db7e77d4f7
        sample_2009.zip 3c4c986651f890dfc3c88bdf0380ce4abfd8e16c99bc96ef57e0ed4c38595702
        sample_2010.zip c57625e99ef5ef615139ea3b912cda7b4c9a8f3313b88dae0fe95feae6bbc0ac
        sample_2011.zip a35a45170f16023e13ab24ef998f256a63e47b977ec4a54e636e84672165585b
        sample_2012.zip 05392148095fb323be1d06fb94eb0939a52c0f5620f9799e8f378fdf2bd0c992
        sample_2013.zip e35f93f12bcc1408497de0c3ba7650d9dc4b05c0ac1c2077c7731cb5d7dd192a
        sample_2014.zip 09d4f890ba9ec4e2c01acc9f39abee439b7151ec77462b7c5f91de9903f1e57c
        sample_2015.zip b07254b7ad222a41572ca8ad5ced4c17412391bc3b1bfdaf73c70e67ce79d4c9
        sample_2016.zip 6af6b0fd41756e6c101ff39c0ae33db087a3a2fc6b3b72df4c934db6d534aec1
        sample_2017.zip de74a5bdda8d8a72b64709c75aec22c08fdc2b8e16d71b52f90e2e9818431834
        sample_2018.zip 436616d0e628b85572fbaba144b2ce2c26e92cee6940116f9ebaf1e611aeb284
        sample_2019.zip e943fe71352c414a3efd8b039a78689af0ffd422ab7a8e23423f5957918b9707
        sample_2020.zip 2487090c7bfa88e3831183e2eb633109004d3a427e031cca64ea790c04a40ded
        sample_2021.zip cc31fd0fcc8206797c549353ddb4b57486cdf0fd4ef87fb2b2c9a48082faf787
        sample_2022.zip 53055dcb1f49bde3263ec371d5051b4ad1ca7fb8c102a4a12279178da4c10bb1
        sample_2023.zip b3645dfa849d1928828019721f643e21b54cb4429f0a5ea246c19cfcc6b5bb80
        sample_2024.zip 757aa308feb66d4dd00061241cde08734f4a17d7daf3a96858e1ab8098d1bae4
        sample_2025.zip 1881f7b452212cae43849dddd3b31a192ad2522cde8a987dd9930b1e146876e0
        sample_2026.zip 09a72bbce1706a2246033fd48fd58ee0ac291fc7b954bb10a8a5ad832affa364

        `_prepare_raw_files` then writes credit_event_loans.parquet and default_outcomes.parquet into the same folder
        once.
    """
    curation_comments = """
        We start with the sample files of Freddie Mac's Single-Family Loan-Level Dataset (Standard Dataset, release 48, performance cutoff June 2026), sample_orig_YYYY.txt and sample_perf_YYYY.txt for every origination year from 1999 to 2026: a simple random sample of 50,000 loans per full vintage year (25,000 for the first half of 2026), 1,375,000 loans with every monthly record up to the loan's termination or the cutoff.

        - Prediction point: the default month, the month a loan's last spell of 90 or more days past due begins before its disposition (delinquency status 03 or more). The holder of the credit risk then estimates the loss for reserves, capital and the pricing of risk transfer (user guide: the data is to "help investors build more accurate credit performance models in support of ongoing credit risk-sharing initiatives"). Nothing from the months between the default and the disposition is a feature (LEAK-10).
        - The default month is the start of the last spell: 4,655 of the 21,213 credit events (22%) had more than one 90-day spell (median 23 months between the first and the last), and the last one is the spell that led to the loss. In 18,825 of the 19,141 rows the delinquency status in the default month is 03; 294 enter the spell at 4 or more months past due (a gap in the monthly reports) and 22 at REO acquisition. Open for the curator (record's review).
        - Rows: the sample holds 21,213 credit events (zero-balance codes 02, 03, 09, 15) and 4,149 defects (code 96). Dropped: 1,472 credit events with a defect settlement (Actual Loss null); 232 short sales or charge-offs (code 03) without any 90-day spell (no default month the holder would see); 60 with Actual Loss null (56 disposed from April to June 2026, within the three months before the cutoff, 3 with a zero-balance date in July 2026, after the cutoff, and 1 in March 2026); 12 whose balance removed at disposition is under $1,000 (the loss is then mostly expenses on a balance already paid down, LGD from -0.33 to 657,341); 296 defaulting after December 2022 (below). 19,141 rows remain.
        - Target: `lgd` = Actual Loss / Zero Balance Removal UPB, the user guide's Actual Loss = (Zero Balance Removal UPB + Net Sale Proceeds) + Delinquent Accrued Interest + Expenses + MI Recoveries + Non-MI Recoveries (recoveries negative), which the components rebuild to the cent on all 19,681 disclosed losses; modification costs are not in it. Kept as published, not clipped (Baesens et al. 2026 clip to [0, 1]): mean 0.488, median 0.462, 3.7% below 0 (gains), 0.5% exactly 0, 7.9% above 1, from -6.46 to 3.72. The removal UPB differs from the UPB in the default month by more than 1% on 3.8% of the rows. Scaling and clipping are open for the curator (record's review).
        - Population, open for the curator (USE-5): of the 65,865 sample loans that ever reached 90 days past due, 19,509 ended in a credit event with Actual Loss, 1,456 in a credit event later found defective, 1,868 in a defect, 22,317 prepaid, 5,712 were sold as reperforming loans (code 16, no loss disclosed), 12,659 cured and are still active and 2,344 were 90 or more days past due at the cutoff. The holder does not know at default which loans will cure, so a model trained here predicts the loss given a disposition with a credit event, not the loss given default.
        - Newest default month kept: December 2022 (LAST_DEFAULT_MONTH). Of the defaults whose last spell began in 2022, 12.5% were still 90 or more days past due at the cutoff, against 22% for 2023, 54% for 2024 and 96% for 2025; the resolved ones of those years lean to quick dispositions (the median time from default to disposition is 15 months for 2024 and 6 for 2025, against 17-25 months for 2017-2022; LEAK-24, SPLIT-9).
        - Time: `default_month` orders and splits the rows and is a feature (the holder knows it). `loss_known_month`, the zero-balance month plus the three-month disclosure lag (FAQ: "Loss information is populated after a 90-day lag based on the Zero Balance Date"), is a split input only (`label_known_on`): each train side holds only the defaults whose loss was disclosed before its window begins.
        - Note: Freddie Mac updates a disposed loan's loss in later releases when trailing expenses or recoveries arrive (user guide, "Actual Loss": they "will be updated in subsequent data refreshes"), and 1,472 credit events lose their loss to a defect found later (56% of them more than 3 months after the disposition), so the newest losses may still move or drop out, and a model refit in the past saw the first-disclosed values; with one release at hand this cannot be sized.
        - Features at default: the current UPB, delinquency status, loan age, remaining months, current interest rate, non-interest-bearing (deferred) UPB, cumulative modification cost, the modification, step-rate, payment-deferral, disaster-delinquency, borrower-assistance-plan and MI-cancellation flags, the servicer name, and the estimated LTV (ELTV) from Freddie Mac's AVM.
        - Recording breaks (`splits_feature_missing_in_test` for ELTV; open for the curator): ELTV is 999 (not available) on every monthly record up to March 2017 and filled from April 2017 (on 79% of the rows defaulting from then on), so it is missing on 94% of the rows and on 96% of the newest window's train side. The disaster-delinquency and borrower-assistance-plan flags are filled only from 2014 (user guide: "Only populated for January 2014 and following periods"); their empty values before January 2014 are "not recorded" and become missing (15,455 rows, 81%, all on train sides; LEAK-25), as the MI-cancellation 7 does before 2015. The MI-cancellation indicator is 7 (not applicable) on every record before 2015. The AVM is revised ("Enhancements to our Automated Valuation Model (AVM) may also impact the estimated value of a property over time"), so a past ELTV may be a later estimate (a possible `Features: Revised Later`).
        - Left out: the monthly DDLPI (filled on 0.1% of the monthly records before 2019 and at most 2.5% after; the months past due are in the delinquency status); the bankruptcy cramdown costs (filled only from October 2025, at the disposition).
        - Features at origination: every field of the origination file but the loan id, the pre-HARP loan id (an identifier; the HARP indicator stays; 40 of the 1,871 HARP loans among the credit events and defects have their pre-HARP loan in the sample, none of those itself a credit event or defect), the maturity date (the first payment date plus the term less one month on every loan), the amortization type and the interest-only indicator (FRM and N on every loan) and VantageScore 4.0 (reported only for loans originated in 2026).
        - Proxy missing values from the user guide's codes become missing (9999 credit scores, 999 LTV, CLTV, DTI, MI percentage and ELTV, 99 units and borrowers, 9, 99 and 7 category codes, postal code 000, delinquency XX), and the category codes become the user guide's words (CLEAN-12); an empty monthly flag means not modified, no deferral, no plan. Coding changes in the origination fields: LTVs above 105% appear only for HARP refinances from 2010 (the DTI of HARP loans is 999), counts of 3 or more borrowers only from 2018, and the property valuation method only from 2017 originations (7 before).
        - Files left out: the full Standard Dataset (historical_data_YYYYQn.zip, the same fields for about 56 million loans; a larger version of the same task, for the curator), the Non-Standard Dataset (historical_data_excl_*, other products in another layout, last refreshed in release 30) and the CRT dashboards.
        - Note: Baesens et al. 2026 (arXiv 2605.18147) use this release as LGD1 (16,002 loans, 20 features, LGD clipped to [0, 1], ranked on R²); their recipe is not public, so this is our own construction.
        - Note: the terms (version of 2025-11-03) allow internal and noncommercial research use and bar redistributing the data or derived products, so only this definition ships, built from each user's own download.
    """

    # Task
    target = "lgd"
    problem_type = "regression"
    metric = Metric.fallback(
        reason=(
            "Freddie Mac releases data and sets no task or metric. Baesens et al. 2026 (arXiv 2605.18147, LGD1) call R² "
            "the primary LGD metric and rank on it, on a target and predictions clipped to [0, 1]; our target is not "
            "clipped (MET-3), and within a fold R² ranks models as RMSE does, so the fallback rmse."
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
        LGD of 0.10, against 0.25 for the same default months read in 2026; such rows are 0.3% to 9.7% of each train
        side. Nine consecutive years walking back from
        2022, the newest year whose defaults are mostly resolved at the June 2026 cutoff (12.5% still open), the
        count an IID split of these rows would get (SPLIT-15): 2014 to 2022 hold the end of the crisis wave, the
        calm years and the COVID forbearance years 2020-2022 (most of whose 90-day defaults cured: 222 credit events
        out of 11,867 loans whose last spell began in 2020). The newest windows hold few rows (97 to 220 for
        2020-2022) and a lower mean LGD (0.24 to 0.28, against 0.49 on their train sides). An earlier window
        (2013, 2012) would keep 74% and 64% of the rows before it but only about 50% and 36% with the label known. 13 defaults of 2013 or earlier
        whose loss was disclosed only after January 2022 train no window and are tested in none.
    """
    temporal = Temporal(
        on="default_month",
        splits=TemporalSplits(window=1, unit="years", n_windows=9),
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
            # Release 48 files: 31 origination and 35 monthly fields on every line (earlier releases had fewer).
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
        pd.concat(loans, ignore_index=True).sort_values("loan_id", kind="stable").to_parquet(
            raw_dir / "credit_event_loans.parquet"
        )
        pd.concat(outcomes, ignore_index=True).sort_values("loan_id", kind="stable").to_parquet(
            raw_dir / "default_outcomes.parquet"
        )

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {
            "loans": pd.read_parquet(raw_dir / "credit_event_loans.parquet"),
            "outcomes": pd.read_parquet(raw_dir / "default_outcomes.parquet"),
        }

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        df = raw["loans"].replace({"": np.nan})

        # 1. Only the credit events with a calculated Actual Loss: codes 02, 03, 09 and 15, without a defect
        #    settlement (code 96, and a defect found after the event, both leave Actual Loss null).
        df = df[df["zero_balance_code"].isin(CREDIT_EVENT_CODES) & df["defect_settlement_date"].isna()]

        # 2. Loans with a 90-day spell before the disposition; the others (short sales and charge-offs, code 03)
        #    have no default month the holder would see.
        df = df[df["default_basis"] == "90 days past due"]

        # 3. Proxy missing values, numbers, and the user guide's words for the codes.
        df = set_missing(df, SENTINELS)
        df["delinquency_status_at_default"] = df["delinquency_status_at_default"].replace("RA", REO_ACQUISITION)
        for column in NUMERIC:
            df[column] = pd.to_numeric(df[column], errors="raise")
        df = decode(df, CODE_LABELS)
        df = df.fillna(FLAG_FILLS)

        # 4. Actual Loss disclosed (null for loans disposed within the three months before the cutoff) and a removed
        #    balance of at least MIN_REMOVAL_UPB.
        df = df[df["actual_loss"].notna() & (df["zero_balance_removal_upb"] >= MIN_REMOVAL_UPB)]

        # 5. The target: the loss over the balance removed at disposition, as published (not clipped; the curator
        #    decides in the record's review).
        df[self.target] = df["actual_loss"] / df["zero_balance_removal_upb"]

        # 6. Times: the default month (the prediction point, a feature); the month the loss was disclosed (a split
        #    input only); the first payment date as a month.
        df["default_month"] = months(df["period_at_default"])
        df["loss_known_month"] = months(df["zero_balance_date"]) + pd.DateOffset(months=LOSS_DISCLOSURE_LAG_MONTHS)
        df["first_payment_date"] = months(df["first_payment_date"])

        # Flags not recorded before their start date are missing, not "no" (LEAK-25).
        for column, start in NOT_RECORDED_BEFORE.items():
            df.loc[df["default_month"] < start, column] = np.nan

        # 7. Defaults too recent to be resolved often enough (LEAK-24).
        df = df[df["default_month"] <= LAST_DEFAULT_MONTH]

        # 8. Identifiers, a copy (the maturity date is the first payment date plus the term less one month on every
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
