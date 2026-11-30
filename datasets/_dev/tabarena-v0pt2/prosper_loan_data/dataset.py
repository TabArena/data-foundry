"""Curated dataset definition for `prosper_loan_data` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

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

# The outcome horizon: a loan is a default when Prosper charged it off (or marked it defaulted) within its first 12
# monthly payment cycles (curation notes).
HORIZON_MONTHS = 12

# The history: listings created from 2011, after Prosper replaced its auctions by rates it sets at listing (December
# 2010), up to the end of 2012, the last whole quarter whose loans all have 12 months of follow-up at the snapshot of
# 2014-03-11 (curation notes).
HISTORY_START = "2011-01-01"
HISTORY_END = "2013-01-01"

# The listing categories of the variable dictionary (CLEAN-12).
LISTING_CATEGORY = {
    0: "Not Available",
    1: "Debt Consolidation",
    2: "Home Improvement",
    3: "Business",
    4: "Personal Loan",
    5: "Student Use",
    6: "Auto",
    7: "Other",
    8: "Baby&Adoption",
    9: "Boat",
    10: "Cosmetic Procedure",
    11: "Engagement Ring",
    12: "Green Loans",
    13: "Household Expenses",
    14: "Large Purchases",
    15: "Medical/Dental",
    16: "Motorcycle",
    17: "RV",
    18: "Taxes",
    19: "Vacation",
    20: "Wedding Loans",
}

# The ordinal scales, lowest level first, in the order of the variable dictionary (CLEAN-14).
ORDINAL_LEVELS = {
    "ProsperRating": ["HR", "E", "D", "C", "B", "A", "AA"],  # high risk to the best rating
    "IncomeRange": [
        "$0",
        "$1-24,999",
        "$25,000-49,999",
        "$50,000-74,999",
        "$75,000-99,999",
        "$100,000+",
    ],  # open-ended
}

# The borrower's earlier Prosper loans at listing: the dictionary says each "will be null if the borrower had no
# prior loans", so a missing value is a count or an amount of 0 (CLEAN-10).
PRIOR_PROSPER_LOANS = [
    "TotalProsperLoans",
    "TotalProsperPaymentsBilled",
    "OnTimeProsperPayments",
    "ProsperPaymentsLessThanOneMonthLate",
    "ProsperPaymentsOneMonthPlusLate",
    "ProsperPrincipalBorrowed",
    "ProsperPrincipalOutstanding",
]


class ProsperLoanData(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will a Prosper loan be charged off within its first year?",
        use_case=(
            "When a borrower posts a loan listing on Prosper, an investor decides whether to fund it at the rate "
            "Prosper set, from the borrower's credit profile, the loan's terms and Prosper's own rating and loss "
            "estimate."
        ),
        row=(
            "One loan listed on Prosper, a US peer-to-peer lending marketplace, in 2011 or 2012 and funded "
            "(30,996 loans of 12, 36 or 60 months)."
        ),
        predicted=(
            "Whether Prosper charged the loan off or marked it defaulted within its first 12 monthly payment cycles "
            "(7.2%)."
        ),
        known=(
            "The borrower's credit-bureau profile from the latest credit pull before the loan funded (credit score "
            "band, credit lines, inquiries, delinquencies, utilisation, debt-to-income ratio), stated income and "
            "employment, home ownership, state, occupation, earlier Prosper loans; the amount requested, the term, "
            "purpose and rate; and Prosper's rating, score and estimated loss and return."
        ),
        split=(
            "The last nine months of 2012 are test months, each trained on all loans listed before it except those "
            "of borrowers who take a loan in that month."
        ),
        changes=(
            "We predict a default within 12 months instead of the final status, which half the loans had not reached "
            "at the snapshot; we keep the listings of 2011 and 2012, drop every field recorded after the listing, and "
            "use the amount requested instead of the amount funded."
        ),
        fit="approximate",
        fit_reason=(
            "The features are what an investor sees on the listing, but a loan can still default after its first "
            "year (the final status is censored for most loans), only funded listings are in the data, and the "
            "training side holds outcomes of loans listed in the 12 months before each test month, which a model "
            "refit then would not yet have."
        ),
    )

    # Dataset
    unique_name = "prosper_loan_data"
    domain = "finance"
    sources = (
        Source(
            role="publication",
            platform="Other",  # Prosper Marketplace's Data Export, a nightly snapshot of its public marketplace data
            url="https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf",
            license=None,  # the export is "Subject to the Prosper API Services Terms of Use Agreement"; no licence
            year="2014",
            bibtex="""
                @misc{prosper2014loandata,
                  title = {Prosper Loan Data: the Prosper Marketplace Data Export, loans listed 2005 to March 2014},
                  author = {{Prosper Marketplace, Inc.}},
                  year = {2014},
                  howpublished = {Snapshot of 2014-03-11, redistributed by Udacity for course ud651},
                  url = {https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf}
                }
            """,
        ),
        Source(
            role="copy",
            platform="Other",
            url="https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv",
            license=None,  # Udacity states none
            year="2014",
            name="Udacity's course file prosperLoanData.csv (113,937 loans x 81 columns)",
            files=("prosperLoanData.csv",),
        ),
    )
    data_tags = ("Spatial",)  # the borrower's state
    download_description = """
        Udacity's copy of the Prosper Data Export (the same file as the Kaggle mirrors, e.g.
        https://www.kaggle.com/datasets/henryokam/prosper-loan-data). The column meanings are Udacity's variable
        dictionary (https://docs.google.com/spreadsheets/d/1gDyi_L4UvIrLTEC6Wri5nbaMmkGmLQBk-Yx3z0XDEtI) and Prosper's
        Data Export Specification v1.2.7.

        mkdir -p local-data-warehouse/prosper_loan_data
        curl -L -o local-data-warehouse/prosper_loan_data/prosperLoanData.csv https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv
        # sha256 71c1c1931f65bc4d2e3a8f3603d865e074e327b2271590f3a06829197b9cce0f (2026-11-30)
    """
    curation_comments = """
        We start with prosperLoanData.csv, Udacity's copy of Prosper Marketplace's Data Export as of 2014-03-11
        (113,937 loans listed from November 2005 to March 2014, 81 columns); it is the only file of the release.

        - Target: `LoanStatus` is the status at the snapshot, and 56,576 loans (50%) were still Current (most loans of
          2012-2014). We predict instead whether a loan was charged off or defaulted within its first 12 monthly
          cycles (`LoanFirstDefaultedCycleNumber`, "the cycle the loan was charged off"; in the whole file set for
          99.9% of charged-off and 97.9% of defaulted loans, among the defaulted loans we keep for 90.5%), over loans
          with at least 12 months since origination at the snapshot (`LoanMonthsSinceOrigination`). A charged-off loan's cycle matches the months from origination to its
          `ClosedDate` (median difference 0.0 months), so a default within the horizon is recorded by the snapshot.
          A defaulted loan without a cycle takes the months from origination to its `ClosedDate`; 35 positives (1.6%)
          come from this fallback. 12 months is the usual horizon of a probability of default; a 24-month horizon
          would keep 2011 Q1 to 2012 Q1 only, the full term only loans listed before 2011. The horizon holds a part of
          a loan's defaults: on the matured 36-month loans listed from July 2009 to 2010, the first 12 cycles hold
          35.4% of the lifetime defaults, the first 24 cycles 72.9%.
        - History: listings from 2011-01-01. Prosper set rates by auction until December 2010 and itself at listing
          since: the distinct borrower rates per quarter fall from 219-365 (2009 Q3 to 2010 Q4) to 54-69 (2011 Q1 to
          Q3; up to 121 in 2011 Q4), and the spread of the rate within a rating and term from 0.024-0.038 (2009 Q3 to
          2010 Q3) to 0.009 in 2010 Q4 and 0.005-0.012 in 2011-2012. Before 2011 the
          rate was the auction's result, known only when the listing closed; before July 2009 Prosper rated loans by
          `CreditGrade` and published no score or loss estimate, and it lent nothing from October 2008 to July 2009.
          Listings up to 2012-12-31: the last whole quarter whose loans all reach 12 months of follow-up.
        - We drop every field recorded after the listing: the payment and loss fields `LP_*`, `ClosedDate`,
          `LoanCurrentDaysDelinquent`, `LoanFirstDefaultedCycleNumber` and `LoanMonthsSinceOrigination` (outcomes or
          their timing), the funding fields `PercentFunded` (after it gives the amount requested), `Investors`,
          `InvestmentFromFriendsCount` and `InvestmentFromFriendsAmount` (known when the listing closes, after the
          investor's decision), and
          `LoanOriginationDate` and `LoanOriginationQuarter` (set when the listing has funded).
        - We keep Prosper's own assessment at listing as inputs (USE-6): `ProsperRating` and `ProsperScore`
          ("assigned at the time the listing was created"), `EstimatedLoss`, `EstimatedEffectiveYield`,
          `EstimatedReturn` (`EstimatedEffectiveYield` minus `EstimatedLoss`), and the rate fields `BorrowerRate` and
          `BorrowerAPR`, all shown to the investor on the listing. `LenderYield` is dropped: it is `BorrowerRate` minus
          0.0100 on all 30,996 loans. `ProsperScore` = 10 defaults at 0.49% (within AA at 0.3%, against 1.2-1.7% for
          scores 8-9): a graded score, not a recorded outcome; whether Prosper re-assigned scores after listing is
          untested for 2011-2012 (the only evidence, the 871 listings repeated with another score, lies in 2013-2014).
          lending_club leaves its company's grade and rate out, for a use case before the company's own assessment;
          ours is the investor's.
        - We drop the identifiers `ListingKey`, `ListingNumber` (issued in sequence, a copy of the time), `LoanKey`,
          `LoanNumber` and `GroupKey`; `MemberKey` is the borrower, used only by the split and then dropped.
        - We drop `CreditGrade` (empty after July 2009), `ProsperRating (numeric)` (a code of `ProsperRating`),
          `CreditScoreRangeUpper` (always the lower bound plus 19) and `DateCreditPulled`. The credit pull is not always
          the listing's time: 85% of pulls fall within a day of the listing, 10.8% before it, and 4.2% (1,238-1,331
          loans) 30 to 324 days after it, a re-pull a median of 8 days before origination and never after it (those
          loans default at 4.3%). The bureau fields, and probably Prosper's rating and score, come from the latest pull
          before funding.
        - Note: `CurrentlyInGroup` and `Recommendations` are remnants of Prosper's borrower groups and friend
          recommendations, set for 3.4% and 1.7% of the kept loans and rarer in the late-2012 test months (1.5% and
          0.7%); kept as recorded.
        - `IncomeRange` is an ordinal scale; "Not employed" (the same rows as `EmploymentStatus` "Not employed") is
          set missing, the state kept in `EmploymentStatus`. `ListingCategory` is decoded into the dictionary's words.
        - The borrower's earlier Prosper loans (`TotalProsperLoans` and six more) are missing when there were none
          ("null if the borrower had no prior loans"); we set them to 0. `ScorexChangeAtTimeOfListing` stays missing.
        - Anomaly: 871 rows repeat a listing (827 listings), differing only in `ProsperScore`; all were listed in 2013
          and 2014, outside the history we keep.
        - Note: `DebtToIncomeRatio` is capped at 10.01 by the source.
        - `LoanOriginalAmount` is the funded amount, set when the listing closed for the 2.6% of loans that funded
          below the amount listed (`PercentFunded` under 1; amounts that are not multiples of $25 mark 92.5% of these
          partial fundings). We replace it by the amount requested, `LoanOriginalAmount / PercentFunded` rounded to the
          dollar (a whole number before rounding for 98.3% of the loans).
        - `MonthlyLoanPayment` is recomputed as the annuity of the amount requested at `BorrowerRate / 12` over
          `Term` months: the stored value holds 198 zeros and 124 values re-set after a prepayment, and matches the
          annuity within 1% for 98.96% of the loans.
        - Note: Prosper's own fields carry most of the single-feature signal (ROC AUC alone, raw values on each test
          month, mean over the nine: `BorrowerRate` 0.691, `EstimatedLoss` 0.688, `ProsperScore` 0.661), against
          untuned LightGBM at 0.721 (ahead of `BorrowerRate` in 7 of 9 months) and 0.707 without Prosper's
          assessment and rates. Prosper recalibrated its estimates within 2012: `EstimatedReturn` and
          `EstimatedEffectiveYield` drift most between the training sides and the test months (PSI up to 1.6).
    """

    # Task
    target = "Default"
    problem_type = "binary_classification"
    metric = Metric.fallback(
        reason=(
            "No source metric: Prosper's Data Export defines no task, and Udacity's course file is for exploratory "
            "analysis; no competition or paper fixes a metric for this file. roc_auc is the binary fallback."
        ),
    )

    # Splits
    splits_comment = """
        An investor decides on each listing as it is posted, with a model refit on the loans whose outcome it has.
        Each test window is one calendar month, a model refit every month: no source names a cadence (Prosper's Data
        Export is a nightly snapshot), a month keeps 1,017 to 1,920 loans and 55 to 146 defaults per window, and nine
        months reach the 9 splits an IID split of the data would get while every window trains on at least half the
        loans (April 2012: 50.7%). Quarters would give three windows (April-June, July-September and October-December
        2012). The test months are the last nine of 2012, the newest data with a full 12-month outcome, and April to
        December 2012 are the only months whose training side holds at least half the loans (March 2012: 46.8%).

        The default rate falls from 7.2-7.9% (April-August 2012) to 5.4-6.1% (September-December 2012). Not
        censoring: 851 of the 866 defaults within 12 months of the 2011 listings (98.3%) had closed 15 months after the
        start of their listing month, the margin December 2012 has to the snapshot. The mix of loans explains only a
        part: Prosper's rating or `EstimatedLoss` expects 7.0% against 5.86% observed (about 0.4 of the 1.5 points), a
        logistic model on Prosper's estimates about half; default falls within the rating bands too (D 9.2% to 6.1%, E
        11.2% to 8.3%). A similar dip came in September and October 2011.

        No gap, an application of SPLIT-10's fixed-horizon clause: a loan's outcome is known 12 months after it
        originates, so a refit at a window's start would not yet know the outcomes of loans listed in the year before,
        but the fixed horizon selects no loan by its outcome and the newest labels add little. LightGBM (300 trees, 10
        seeds) trained per window on as many earlier loans as had a known outcome at the window's start (1,575 to
        9,576): the newest loans score +0.0068 ROC AUC over the known-outcome loans on average over the nine months
        (95% CI -0.008 to +0.021, paired bootstrap over test rows), random earlier loans +0.003 and recency alone
        +0.004; only October 2012 has an interval above 0. The shipped training sides score +0.027 over the
        known-outcome loans alone, which is training size. A 12-month gap would leave 6.7-32.5% of the rows for
        training, under SPLIT-14's floor. Two measured facts set this apart from bondora_p2p_loan_default, which has
        a gap: a Prosper borrower whose loan defaulted takes no new loan (6 earlier defaults among the test months'
        borrowers, all removed by the `MemberKey` filter), and the history is one rate regime (2011-2012, a monthly
        default rate of 5.4-9.5%).

        Repeat borrowers (SPLIT-9): each training side leaves out the loans of borrowers (`MemberKey`) who take a loan
        in the test month: the release has an exact borrower id, and the filter costs 286 to 468 training loans
        (1.2-1.9%). The link is weak here: 274 to
        447 test loans per month have an earlier loan of their borrower in training, but only 6 of those earlier loans
        defaulted within 12 months; test loans after a repaid or running earlier loan default at 4.9-8.6%, those
        without one at 5.3-8.2%. The borrower's Prosper history at listing is a feature (`TotalProsperLoans` and six
        more).
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="ListingCreationDate",
        splits=TemporalSplits(window=1, unit="months", n_windows=9),
        exclude_test_entities_on="MemberKey",
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / "prosperLoanData.csv")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.rename(
            columns={
                "ProsperRating (Alpha)": "ProsperRating",
                "ListingCategory (numeric)": "ListingCategory",
                "TradesNeverDelinquent (percentage)": "TradesNeverDelinquentShare",
            }
        )
        df["ListingCreationDate"] = pd.to_datetime(df["ListingCreationDate"], format="mixed")
        # The history: rates set by Prosper at listing, loans with a full 12 months of follow-up.
        df = df[(df["ListingCreationDate"] >= HISTORY_START) & (df["ListingCreationDate"] < HISTORY_END)]
        df = df[df["LoanMonthsSinceOrigination"] >= HORIZON_MONTHS].copy()
        # The target: charged off or defaulted within the first 12 cycles; a defaulted loan without a cycle takes the
        # months from origination to its close.
        cycle = df["LoanFirstDefaultedCycleNumber"]
        months_to_close = (
            pd.to_datetime(df["ClosedDate"], format="mixed") - pd.to_datetime(df["LoanOriginationDate"], format="mixed")
        ).dt.days / 30.4375
        no_cycle = cycle.isna() & df["LoanStatus"].isin(["Chargedoff", "Defaulted"])
        cycle = cycle.where(~no_cycle, months_to_close)
        df["Default"] = (cycle <= HORIZON_MONTHS).map({True: "Yes", False: "No"})
        # The amount requested: the funded amount over the share funded, before `PercentFunded` is dropped.
        df["LoanOriginalAmount"] = (df["LoanOriginalAmount"] / df["PercentFunded"]).round()
        # The scheduled payment of the amount requested: the annuity at the borrower rate over the term.
        rate = df["BorrowerRate"] / 12
        annuity = df["LoanOriginalAmount"] * rate / (1 - (1 + rate) ** -df["Term"])
        df["MonthlyLoanPayment"] = annuity.where(rate > 0, df["LoanOriginalAmount"] / df["Term"]).round(2)
        # Earlier Prosper loans: missing means none.
        df[PRIOR_PROSPER_LOANS] = df[PRIOR_PROSPER_LOANS].fillna(0)
        df = set_missing(df, {"IncomeRange": ["Not employed"]})
        df = decode(df, {"ListingCategory": LISTING_CATEGORY})
        df = drop_columns(
            df,
            [
                # identifiers (MemberKey stays for the split's filter)
                "ListingKey",
                "ListingNumber",
                "LoanKey",
                "LoanNumber",
                "GroupKey",
                # the outcome and fields recorded after the listing
                "LoanStatus",
                "ClosedDate",
                "LoanCurrentDaysDelinquent",
                "LoanFirstDefaultedCycleNumber",
                "LoanMonthsSinceOrigination",
                "LoanOriginationDate",
                "LoanOriginationQuarter",
                "LP_CustomerPayments",
                "LP_CustomerPrincipalPayments",
                "LP_InterestandFees",
                "LP_ServiceFees",
                "LP_CollectionFees",
                "LP_GrossPrincipalLoss",
                "LP_NetPrincipalLoss",
                "LP_NonPrincipalRecoverypayments",
                # funding, known when the listing closes
                "PercentFunded",
                "Investors",
                "InvestmentFromFriendsCount",
                "InvestmentFromFriendsAmount",
                # empty, a code of another column, or a copy
                "CreditGrade",
                "ProsperRating (numeric)",
                "LenderYield",  # BorrowerRate minus 0.0100 on every row
                "CreditScoreRangeUpper",
                "DateCreditPulled",
            ],
        )
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            ordinal=ORDINAL_LEVELS,
            categorical=(
                "ListingCategory",
                "BorrowerState",
                "Occupation",
                "EmploymentStatus",
            ),
            string=("MemberKey",),
            datetime=["ListingCreationDate", "FirstRecordedCreditLine"],
        )
