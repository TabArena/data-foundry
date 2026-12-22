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

# The history: every listing from the first (November 2005) to the end of 2012, the last whole quarter whose loans all
# have 12 months of follow-up at the snapshot of 2014-03-11 (Andrej, 2026-12-16, review H, row F (the second answer's
# option c); curation notes).
HISTORY_START = "2005-11-01"
HISTORY_END = "2013-01-01"

# Until December 2010 the rate came out of the listing's auction, known only when the listing closed; these fields,
# set from that rate, are missing for listings before 2011 (curation notes).
AUCTION_END = "2011-01-01"
AUCTION_RATE_FIELDS = [
    "BorrowerRate",
    "BorrowerAPR",
    "EstimatedEffectiveYield",
    "EstimatedReturn",
    "MonthlyLoanPayment",
]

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
PRIOR_RECORDED_FROM = "2007-08-16"  # no listing before 2007-08-13 records an earlier loan (curation notes)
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
            "One loan listed on Prosper, a US peer-to-peer lending marketplace, from November 2005 to December 2012 "
            "and funded (67,783 loans of 12, 36 or 60 months)."
        ),
        predicted=(
            "Whether Prosper charged the loan off or marked it defaulted within its first 12 monthly payment cycles "
            "(9.2%; 5.4-7.9% in the test months)."
        ),
        known=(
            "The borrower's credit-bureau profile from the latest credit pull before the loan funded (credit score "
            "band, credit lines, inquiries, delinquencies, utilisation, debt-to-income ratio), stated income and "
            "employment, home ownership, state, occupation, earlier Prosper loans; the amount requested, the term, "
            "purpose and rate; and Prosper's rating, score and estimated loss and return."
        ),
        split=(
            "The last nine months of 2012 are test months. Each trains on the loans whose 12-month outcome was known "
            "when the month began, those that originated more than a year before, back to 2005."
        ),
        changes=(
            "We predict a default within 12 months instead of the final status, which half the loans had not reached "
            "at the snapshot; we drop every field recorded after the listing, use the amount requested instead of the "
            "amount funded, and leave the rate and the fields set from it empty for loans priced by auction (before "
            "2011)."
        ),
        fit="approximate",
        fit_reason=(
            "The features are what an investor sees on the listing and a model trains only on outcomes it would "
            "know, but a loan can still default after its first year, only funded listings are in the data, and most "
            "training loans come from Prosper's auction era (2006-2010), with other underwriting, no rate fields and "
            "about twice the test months' default rate."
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
          cycles (`LoanFirstDefaultedCycleNumber`, "the cycle the loan was charged off"; set for 99.4% of the
          charged-off and defaulted loans we keep), over loans with at least 12 months since origination at the
          snapshot (`LoanMonthsSinceOrigination`). For cycles 5-12 the cycle matches the months from origination to
          the loan's `ClosedDate` (median difference 0.0 months), so a default within the horizon is recorded by the
          snapshot. A cycle of 0-4 contradicts the loan's close: 561 loans (70 at cycle 0, 488 at 1, 3 at 2-4, 4 of
          them Current or Past Due) closed a median 21 months after origination with a median 37% of principal
          repaid, and Prosper charges off from cycle 5; for them, as for a defaulted loan without a cycle, the months
          from origination to `ClosedDate` decide. 471 of them become No (2006 75, 2007 186, 2008 109, 2009 15, 2010
          66, 2011 15, 2012 5; 5 in the test months) and 90 stay Yes; 126 of the 6,223 positives come from the close
          date (36 without a cycle). 12 Completed loans of 2006-2008 defaulted within 12 cycles and were repaid later;
          they stay Yes. 12 months is the usual horizon of a probability of default. The horizon holds a part of a
          loan's defaults: on the matured 36-month loans listed from July 2009 to 2010, the first 12 cycles hold
          35.4% of the lifetime defaults, the first 24 cycles 73.8%. The 5 cancelled loans (2006-2008) have no
          repayment and are dropped.
        - History (Andrej, 2026-12-16, review H, row F (the second answer's option c)): every listing from the first,
          2005-11-09, to 2012-12-31,
          the last whole quarter whose loans all reach 12 months of follow-up (January 2013: 98.2%). The longer history
          lets each test month train only on outcomes known at its start and still keep more than half the rows
          (splits comment). It spans three eras of the platform, kept as they are:
          - 2005 to October 2008: rates by auction, Prosper's `CreditGrade`, no rating, score or loss estimate; all
            loans 36 months but one 12-month loan listed in April 2008. Listings stop after October 2008 (179 that
            month), 28 in April and May 2009, and resume in July 2009.
          - July 2009 to December 2010: rates by auction, Prosper's `ProsperRating`, `ProsperScore` and
            `EstimatedLoss` from July 2009 (98.7% of 2009's loans).
          - From 2011: rates set by Prosper at listing. The distinct borrower rates per quarter fall from 219-365
            (2009 Q3 to 2010 Q4) to 54-69 (2011 Q1 to Q3; up to 121 in 2011 Q4), and the spread of the rate within a
            rating and term from 0.024-0.038 (2009 Q3 to 2010 Q3) to 0.009 in 2010 Q4 and 0.005-0.012 in 2011-2012.
        - Default within 12 cycles by listing year: 2006 15.7% (6,209 loans), 2007 13.0% (11,557), 2008 10.4%
          (11,262), 2009 4.7% (2,206), 2010 4.8% (5,530), 2011 7.4% (11,442), 2012 6.9% (19,554); the 23 loans of
          2005 none; 9.2% in all.
        - Before 2011 the rate came out of the listing's auction and was known only when the listing closed, after
          the investor's decision. `BorrowerRate`, `BorrowerAPR`, `EstimatedEffectiveYield` (the rate minus fees and
          expected losses), `EstimatedReturn` and the recomputed `MonthlyLoanPayment` are set from it and are missing
          for listings before 2011 (`AUCTION_RATE_FIELDS`). `ProsperRating`, `ProsperScore` and `EstimatedLoss` stay
          for 2009-2010: Prosper assigned them "at the time the listing was created", and `EstimatedLoss` follows the
          rating there (39 distinct values, a spread of 0.009 within a rating and term). The amount requested and the
          term are the borrower's.
        - Fields recorded only from some date (missing before, as recorded): the bureau block `CurrentCreditLines`,
          `OpenCreditLines`, `AmountDelinquent`, `PublicRecordsLast12Months`, `RevolvingCreditBalance`,
          `BankcardUtilization`, `AvailableBankcardCredit`, `TotalTrades`, `TradesNeverDelinquentShare`,
          `TradesOpenedLast6Months` and `EmploymentStatusDuration` from 2007 (88% of 2007's loans, none in 2006);
          `EmploymentStatus` from 2007; the credit score band, `BorrowerState` and `Occupation` among others from 2006
          (49-91% of 2006's loans); the 23 loans of 2005 hold almost none of them.
        - Codes recorded differently over time, kept as recorded:
          - `EmploymentStatus` "Full-time" (most loans to 2010) gives way to "Employed" (from 2010; 84% of 2012's
            loans). In 2011-2012 "Full-time" mostly marks a repeat borrower's carried profile (86.8% have an earlier
            Prosper loan, against 25.3% of "Employed"); not harmonised (+0.002 ROC AUC, noise).
          - `ListingCategory` "Not Available" is the code of a question not asked: every listing before 2007 and
            10,709 of 2007's (16,954 loans with 13 later ones); set missing. "Personal Loan" and "Student Use" end in
            2008 and 2010, and the categories from "Baby&Adoption" to "Wedding Loans" start in 2011 or 2012.
          - `IncomeVerifiable`: the relation reverses (2006: verifiable 15.8% default, not verifiable 8.9%; 2012: 6.3%
            and 12.5%), as does the group's (in a group 15.7% against 10.8% before 2009, 3.9% against 7.2% in
            2011-2012).
        - We drop every field recorded after the listing: the payment and loss fields `LP_*`, `ClosedDate`,
          `LoanCurrentDaysDelinquent`, `LoanFirstDefaultedCycleNumber` and `LoanMonthsSinceOrigination` (outcomes or
          their timing), the funding fields `PercentFunded` (after it gives the amount requested), `Investors`,
          `InvestmentFromFriendsCount` and `InvestmentFromFriendsAmount` (known when the listing closes, after the
          investor's decision), and `LoanOriginationDate` and `LoanOriginationQuarter` (set when the listing has
          funded; the origination date gives `LabelKnownDate`, a split input only).
        - We keep Prosper's own assessment at listing as inputs (USE-6): `ProsperRating` and `ProsperScore`
          ("assigned at the time the listing was created"), `EstimatedLoss`, `EstimatedEffectiveYield`,
          `EstimatedReturn` (`EstimatedEffectiveYield` minus `EstimatedLoss` from 2011; not before, where it is
          missing anyway), and the rate fields `BorrowerRate` and `BorrowerAPR`, all shown to the investor on the
          listing. `LenderYield` is dropped: it is `BorrowerRate` minus 0.0100 on every loan of 2011-2012 (up to
          0.045 apart before 2008). `ProsperScore` = 10 defaults at 0.86% (19 of 2,222 loans; 1.5% in 2009-2010,
          0.5% in 2011-2012; within AA 0.53% against 1.1-1.8% for scores 8-9): a graded score, not a recorded
          outcome; whether Prosper re-assigned scores after listing is untested before 2013 (the only evidence, the
          871 listings repeated with another score, lies in 2013-2014). lending_club leaves its company's grade and
          rate out, for a use case before the company's own assessment; ours is the investor's.
        - We drop the identifiers `ListingKey`, `ListingNumber` (issued in sequence, a copy of the time), `LoanKey`,
          `LoanNumber`, `GroupKey` and `MemberKey` (the borrower; the earlier-loan fields carry the borrower's known
          history).
        - We drop `CreditGrade` (a coarsening of the credit score band, empty from July 2009), `ProsperRating
          (numeric)` (a code of `ProsperRating`), `CreditScoreRangeUpper` (always the lower bound plus 19) and
          `DateCreditPulled`. The credit pull is not always the listing's time and is never after origination. In
          2011-2012, 85% of pulls fall within a day of the listing, 10.8% before it, and 1,238 loans (4.0% of the
          2011-2012 loans; 1,957, or 2.9%, over the whole history) 30 to 324 days after it, a median of 8 days before
          origination (those loans default at 4.3%). In 2005-2010, 35-56% of pulls per year fall more than a day
          before the listing and 0-6.7% more than 30 days after it. The bureau fields, and probably Prosper's rating
          and score, come from the latest pull before funding.
        - Note: `CreditScoreRangeLower` 0 on 133 loans of 2006-2007 means no credit score (`CreditGrade` "NC"); they
          default at 39.9%; kept, not merged with a band that was not recorded.
        - Note: `CurrentlyInGroup` and `Recommendations` are remnants of Prosper's borrower groups and friend
          recommendations: in a group about half the loans of 2006-2007 and 2.5% of 2012's, with recommendations
          13% of 2007-2008's and 1.3% of 2012's; kept as recorded.
        - `IncomeRange` is an ordinal scale; "Not employed" (in 2009-2012 the same counts as `EmploymentStatus` "Not
          employed"; 157 against 186 loans in 2007-2008) and "Not displayed" (every listing of 2005-2006 and 13% of
          2007's, 7,737 loans) are set missing, the employment state kept in `EmploymentStatus`. `EmploymentStatus`
          "Not available" (2006-2007, 5,346 loans) is set missing. `StatedMonthlyIncome` of the "Not displayed"
          listings was stated at listing but hidden from the investors of the time; it is kept, as an investor of
          2012 training on the export holds it.
        - The borrower's earlier Prosper loans (`TotalProsperLoans` and six more) are missing when there were none
          ("null if the borrower had no prior loans"); we set them to 0 from 2007-08-16. No listing before
          2007-08-13 records an earlier loan, though 313 of those loans had one, so before that date a missing value
          means not recorded and stays missing. `ScorexChangeAtTimeOfListing` stays missing.
        - Anomaly: 871 rows repeat a listing (827 listings), differing only in `ProsperScore`; all were listed in 2013
          and 2014, outside the history we keep.
        - Note: `DebtToIncomeRatio` is capped at 10.01 by the source.
        - `LoanOriginalAmount` is the funded amount, set when the listing closed for the loans that funded below the
          amount listed (`PercentFunded` under 1: 2.6% of the 2011-2012 loans and 2 of December 2010, none before;
          amounts that are not multiples of $25 mark 92.5% of these partial fundings). We replace it by the amount
          requested, `LoanOriginalAmount / PercentFunded` rounded to the dollar.
        - `MonthlyLoanPayment` is recomputed as the annuity of the amount requested at `BorrowerRate / 12` over
          `Term` months: the stored value of the 2011-2012 loans holds 198 zeros and 124 values re-set after a
          prepayment, and matches the annuity within 1% for 98.96% of them. Missing before 2011 with the rate.
        - Note: Prosper's own fields carry most of the single-feature signal on the test months (ROC AUC of the raw
          value, mean over the nine: `BorrowerRate` 0.693, `EstimatedLoss` 0.689, `ProsperScore` 0.663), against
          untuned LightGBM at 0.713 (300 trees, 5 seeds, the shipped training sides). Between the training sides and
          the test months the rate fields drift most, as they are missing for 79-96% of the training loans (a
          classifier tells the two sides apart perfectly); Prosper also recalibrated its estimates within 2012.
    """

    accepted_check_warnings = {
        "splits_feature_missing_in_test": (
            "BorrowerRate, BorrowerAPR, EstimatedEffectiveYield, EstimatedReturn and MonthlyLoanPayment are missing "
            "before 2011, where an auction set the rate after the investor's decision (Andrej, 2026-12-16, review H, "
            "row F (the second answer's option c)); 79-96% of each training side predates 2011."
        ),
    }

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
        Export is a nightly snapshot), a month keeps 1,017 to 1,920 loans and 55 to 146 defaults, and nine months
        reach the 9 splits an IID split of the data would get.

        Train as deployed (SPLIT-10; Andrej, 2026-12-16, review H, row F (the second answer's option c)): a loan's
        12-cycle label is known 12
        months after it originates (`LabelKnownDate`, origination plus 12 months, the same date for a default and a
        repaid loan, so no loan trains because its outcome came early), and each test month trains only on the
        loans whose label was known when it began. Every positive closes on or before the start of each window it
        trains in. The 6,301 loans listed in January-March 2012 and December 2011, 320 of November 2011 and 71
        earlier ones are in no training side and no test month. On the 2011-2012 history alone this left 5.1-30.9% of
        the rows for training, so the history reaches back to November 2005: each test month trains on 56.6% (April
        2012) to 68.6% (December 2012) of the rows.

        Exception to SPLIT-20 (Andrej, 2026-12-16, review H, row F (the second answer's option c)): the history
        crosses two breaks in the
        platform's rules, the 2008-2009 lending pause and the end of the rate auctions in December 2010, because the
        gap and the floor, both Must, need the 2005-2010 labels. 79-96% of each training side predates 2011, priced
        by auction (rate fields missing); 63-76% predates July 2009, without Prosper's rating, score or loss
        estimate; and the training sides default at 10.2-10.7% against 5.4-7.9% in the test months. For untuned
        LightGBM (300 trees, 5 seeds) ROC AUC 0.713 on average over the nine months (measured for the review: 0.720
        on the same history without the known-date filter, 0.722 on the 2011-2012 history without it). The +0.0065
        the old rows add at full size is information, not the reason for the history (SPLIT-21).

        The test months are the nine newest, April to December 2012 (SPLIT-15). September 2011 to March 2012 also
        train on half the rows (51.1-55.6%), but their training sides hold no loan priced at listing (`BorrowerRate`
        missing on 100% of the training rows for September 2011 to January 2012, 97.6-99.1% for February and March
        2012), a state a model deployed from 2012 on never meets; the nine newest months reach the target of 9 splits
        and span spring to December.

        The default rate falls from 6.8-7.9% (April-August 2012) to 5.4-6.1% (September-December 2012). Not
        censoring: 851 of the 866 defaults within 12 months of the 2011 listings (98.3%) had closed 15 months after the
        start of their listing month, the margin December 2012 has to the snapshot. The mix of loans explains only a
        part: Prosper's rating or `EstimatedLoss` expects 7.0% against 5.86% observed (about 0.4 of the 1.5 points), a
        logistic model on Prosper's estimates about half; default falls within the rating bands too (D 9.2% to 6.1%, E
        11.2% to 8.3%). A similar dip came in September and October 2011.

        Repeat borrowers (SPLIT-9): the known-date filter keeps every label not yet known at a test listing out of
        training, the borrower's earlier loans included; the borrower's known history stays, as the investor sees it
        (the earlier-loan features and the borrower's earlier loans in training). A later loan of the same borrower,
        by the earlier loan's label and whether it was known at the later listing (whole history):

        | Earlier loan | Its label at the later listing | Later loans | Later default rate |
        |---|---|---|---|
        | defaulted | not yet known | 12 | 100% |
        | defaulted | known | 4 | 0% |
        | not defaulted | not yet known | 6,372 | 7.7% |
        | not defaulted | known | 8,330 | 4.1% |

        A borrower filter on `MemberKey` (dropped with the review of 2026-12-16) removed 280-485 known-label loans
        per month and changed ROC AUC by 0.001.
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="ListingCreationDate",
        splits=TemporalSplits(window=1, unit="months", n_windows=9),
        label_known_on="LabelKnownDate",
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
        # The history: loans with a full 12 months of follow-up; a cancelled loan has no repayment to predict.
        df = df[(df["ListingCreationDate"] >= HISTORY_START) & (df["ListingCreationDate"] < HISTORY_END)]
        df = df[(df["LoanMonthsSinceOrigination"] >= HORIZON_MONTHS) & (df["LoanStatus"] != "Cancelled")].copy()
        # The target: charged off or defaulted within the first 12 cycles; a defaulted loan without a cycle takes the
        # months from origination to its close.
        cycle = df["LoanFirstDefaultedCycleNumber"]
        originated = pd.to_datetime(df["LoanOriginationDate"], format="mixed")
        months_to_close = (pd.to_datetime(df["ClosedDate"], format="mixed") - originated).dt.days / 30.4375
        # A first-default cycle under 5 contradicts the loan's close (closed a median 21 months after origination, a
        # median 37% repaid; Prosper charges off from cycle 5): the months to the close decide (curation notes).
        cycle = cycle.where(~(cycle < 5), months_to_close)
        no_cycle = cycle.isna() & df["LoanStatus"].isin(["Chargedoff", "Defaulted"])
        cycle = cycle.where(~no_cycle, months_to_close)
        df["Default"] = (cycle <= HORIZON_MONTHS).map({True: "Yes", False: "No"})
        # When the label is known: 12 months after origination, for a default and a repaid loan alike; a split input
        # only (`label_known_on`), never a feature.
        df["LabelKnownDate"] = originated + pd.DateOffset(months=HORIZON_MONTHS)
        # The amount requested: the funded amount over the share funded, before `PercentFunded` is dropped.
        df["LoanOriginalAmount"] = (df["LoanOriginalAmount"] / df["PercentFunded"]).round()
        # The scheduled payment of the amount requested: the annuity at the borrower rate over the term.
        rate = df["BorrowerRate"] / 12
        annuity = df["LoanOriginalAmount"] * rate / (1 - (1 + rate) ** -df["Term"])
        df["MonthlyLoanPayment"] = annuity.where(rate > 0, df["LoanOriginalAmount"] / df["Term"]).round(2)
        # The auction's rate and what is set from it: missing before 2011.
        df.loc[df["ListingCreationDate"] < AUCTION_END, AUCTION_RATE_FIELDS] = float("nan")
        # Earlier Prosper loans: missing means none from 2007-08-16; before, they were not recorded.
        recorded = df["ListingCreationDate"] >= PRIOR_RECORDED_FROM
        df.loc[recorded, PRIOR_PROSPER_LOANS] = df.loc[recorded, PRIOR_PROSPER_LOANS].fillna(0)
        df = set_missing(
            df,
            {
                "IncomeRange": ["Not employed", "Not displayed"],
                "EmploymentStatus": ["Not available"],
                "ListingCategory": [0],  # "Not Available": not asked
            },
        )
        df = decode(df, {"ListingCategory": LISTING_CATEGORY})
        df = drop_columns(
            df,
            [
                # identifiers
                "MemberKey",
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
            datetime=["ListingCreationDate", "FirstRecordedCreditLine"],
        )
