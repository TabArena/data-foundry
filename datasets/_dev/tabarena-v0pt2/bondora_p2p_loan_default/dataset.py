"""Curated dataset definition for `bondora_p2p_loan_default` (data-foundry v2). Evidence: README.md."""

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

# The last default date in the file: the default fields of loans issued before 24 May 2024 were exported on 23-24 May
# 2024 (the newest DefaultDate, DebtOccuredOn and LastPaymentOn of those loans), although the file holds loans issued
# up to 22 August 2024 (curation notes).
LABEL_SNAPSHOT = pd.Timestamp("2024-05-23")
# Loans issued before this date have a complete 12-month label at the snapshot; the newest whole month is April 2023.
LAST_LABELLED_ISSUE = pd.Timestamp("2023-05-01")

# Test windows: one month each, a model refit monthly, 12 months after its training loans were issued (curation notes).
SPLIT_WINDOWS = TemporalSplits(
    window=1,
    unit="months",
    gap=12,
    cutoffs=(
        "2023-04-01",
        "2023-02-01",
        "2022-12-01",
        "2022-10-01",
        "2022-08-01",
        "2022-06-01",
        "2022-04-01",
        "2022-02-01",
        "2021-12-01",
    ),
)

# Fields after the prediction point: the repayment, debt, default and recovery record up to the export, the loan's
# current status, schedule changes, and the investors' bids after listing (curation notes).
AFTER_PREDICTION_POINT = [
    "BidsPortfolioManager",
    "BidsApi",
    "BidsManual",
    "Amount",  # the amount funded after listing (below the applied amount for up to 39% of a year's loans)
    "ContractEndDate",
    "MaturityDate_Last",
    "ActiveScheduleFirstPaymentReached",
    "PlannedPrincipalTillDate",
    "PlannedInterestTillDate",
    "LastPaymentOn",
    "CurrentDebtDaysPrimary",
    "DebtOccuredOn",
    "CurrentDebtDaysSecondary",
    "DebtOccuredOnForSecondary",
    "DefaultDate",  # the target's source
    "PrincipalOverdueBySchedule",
    "PlannedPrincipalPostDefault",
    "PlannedInterestPostDefault",
    "EAD1",
    "EAD2",
    "PrincipalRecovery",
    "InterestRecovery",
    "RecoveryStage",
    "StageActiveSince",
    "Status",
    "Restructured",
    "ActiveLateCategory",
    "WorseLateCategory",
    "ActiveLateLastPaymentCategory",
    "PrincipalPaymentsMade",
    "InterestAndPenaltyPaymentsMade",
    "PrincipalWriteOffs",
    "InterestAndPenaltyWriteOffs",
    "PrincipalBalance",
    "InterestAndPenaltyBalance",
    "GracePeriodStart",
    "GracePeriodEnd",
    "NextPaymentDate",
    "NextPaymentNr",
    "NrOfScheduledPayments",
    "ReScheduledOn",
    "PrincipalDebtServicingCost",
    "InterestAndPenaltyDebtServicingCost",
    "LoanCancelled",
]

# Bondora's own assessment and pricing, set after the application by its rating model: the task predicts before it, as
# lending_club leaves out LendingClub's grade and rate (curation notes).
BONDORA_ASSESSMENT = [
    "Rating",
    "ProbabilityOfDefault",
    "ExpectedLoss",
    "LossGivenDefault",
    "ExpectedReturn",
    "ModelVersion",
    "Interest",
    "MonthlyPayment",  # the instalment at Bondora's interest rate
    "VerificationType",
]

# Fields Bondora stopped filling in 2017-2019: zero, -1, "M" or empty for every loan issued after 2 June 2017 (the
# two Spanish scores: after 18 December 2018 and 18 March 2019), so no test window holds a value (curation notes).
STOPPED_2018 = [
    "CreditScoreEsMicroL",  # "M" for every loan after 18 March 2019; M1-M10 only for Spanish loans before
    "CreditScoreEsEquifaxRisk",  # empty after 18 December 2018
    "DebtToIncome",
    "FreeCash",
    "IncomeFromPrincipalEmployer",
    "IncomeFromPension",
    "IncomeFromFamilyAllowance",
    "IncomeFromSocialWelfare",
    "IncomeFromLeavePay",
    "IncomeFromChildSupport",
    "IncomeOther",
    "OccupationArea",
    "RefinanceLiabilities",
]

# The Estonian bureau score, worst first, in the words of Bondora's field documentation (curation notes).
EE_MINI_LEVELS = {
    500: "Active payment problems",
    600: "Payment problems finished <6 months ago",
    700: "Payment problems finished 6-12 months ago",
    800: "Payment problems finished 12-24 months ago",
    900: "Payment problems finished 24-36 months ago",
    1000: "No previous payment problems",
}

# Bondora's code tables, from its Public Reports field table (Wayback Machine snapshots of
# https://www.bondora.com/en/public-reports, 2019-12-22 and 2024-03-02; curation notes).
EDUCATION = {
    1: "Primary or basic education",  # 1 Primary and 2 Basic education, merged: Basic fades out by 2021
    2: "Primary or basic education",
    3: "Vocational education",
    4: "Secondary education",
    5: "Higher education",
}
HOME_OWNERSHIP = {
    0: "Homeless",
    1: "Owner",
    2: "Living with parents",
    3: "Tenant, pre-furnished property",
    4: "Tenant, unfurnished property",
    5: "Council house",
    6: "Joint tenant",
    7: "Joint ownership",
    8: "Mortgage",
    9: "Owner with encumbrance",
    10: "Other",
}
# The documented languages; the codes the table does not name (7, 8, 10, 13, 15, 19, 21, 22) stay codes.
LANGUAGE = {1: "Estonian", 2: "English", 3: "Russian", 4: "Finnish", 5: "German", 6: "Spanish", 9: "Slovakian"}
# The Finnish Asiakastieto risk grade used up to 15 June 2017; its digits 1-8 from that day on are undocumented and stay.
FI_RISK_GRADE = {
    "RL1": "Very low risk",
    "RL2": "Low risk",
    "RL3": "Average risk",
    "RL4": "Big risk",
    "RL5": "Huge risk",
}
# The employment bands of 2 to 5 years, folded into "UpTo5Years" from 2017-2019 (curation notes).
EMPLOYMENT_1_TO_5 = ("UpTo2Years", "UpTo3Years", "UpTo4Years", "UpTo5Years")
# The fixed Estonian kroon to euro rate: income and liabilities of loans issued before 2011 are in kroon.
EEK_PER_EUR = 15.6466
EURO_ADOPTED = pd.Timestamp("2011-01-01")


class BondoraP2pLoanDefault(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will a Bondora consumer loan default within 12 months of being issued?",
        use_case=(
            "When a loan application reaches Bondora, a peer-to-peer lender in Estonia, Finland, Spain and the "
            "Netherlands, a model scores the borrower's risk of default in the first year, before the platform sets "
            "its own rating and interest rate and lists the loan for investors."
        ),
        row="One loan issued by Bondora between February 2009 and April 2023 (300,246 loans).",
        predicted=(
            "Whether the loan went into default, the state in which Bondora starts collection, within 12 months of "
            "its issue date (20.6% of the loans; 9.8% to 15.3% in the test months)."
        ),
        known=(
            "The borrower's age, country, language, education, employment length, home ownership, total "
            "income and monthly liabilities, local credit-bureau scores, earlier Bondora loans and repayments; the "
            "applied amount and term, and the hour and weekday the application was signed."
        ),
        split=(
            "Nine months, every second month from December 2021 to April 2023, are test windows; each trains on the "
            "loans issued at least 12 months before the window starts, whose first-year outcome was known by then."
        ),
        changes=(
            "We build the 12-month default label from the default date, keep the loans whose first year had passed "
            "at the export, and leave out Bondora's rating, default probability and interest rate, the borrower's sex "
            "and every field recorded after the loan was issued."
        ),
        fit="direct",
        fit_reason=(
            "In the test years investors chose only 3-8% of the funding, so the decision is the platform's own "
            "scorecard before its rating, and each window is scored with outcomes known when it starts. Its inputs "
            "are thinner than Bondora's: no bureau field for Spanish and Dutch loans, two totals for affordability, "
            "and Bondora's own probability of default scores higher in every window tested."
        ),
    )

    # Dataset
    unique_name = "bondora_p2p_loan_default"
    domain = "finance"
    sources = (
        Source(
            role="publication",
            platform="Other",  # Bondora's Public Reports page (now Go & Grow), the loan dataset updated daily
            url="https://www.bondora.com/en/public-reports",
            license=None,  # Bondora states no licence for the file; the CC0 of the Kaggle copy is its uploader's
            year="2024",  # the year of the export we pin (PROV-9: a source that grows over time)
            bibtex="""
                @misc{bondora2024loandataset,
                  title = {Bondora Loan Dataset (LoanData.csv), Public Reports},
                  author = {{Bondora AS}},
                  year = {2024},
                  howpublished = {\\url{https://www.bondora.com/en/public-reports}},
                  note = {Export of 2024, loans issued 2009-02-28 to 2024-08-22}
                }
            """,
        ),
        Source(
            role="copy",
            platform="Kaggle",
            url="https://www.kaggle.com/datasets/marcobeyer/bondora-p2p-loans",
            license="CC0: Public Domain",  # set by its uploader
            year="2025",
            name="Bondora P2P Loans (LoanData.csv), uploaded 2025-09-12",
            files=("bondora-p2p-loans.zip",),
        ),
    )
    data_tags = ()
    download_description = """
        Bondora (now Go & Grow) published LoanData.csv, every loan with 112 fields documented as the API model
        PublicDatasetItem, on its Public Reports page; the page and the API documentation are offline (2026-11-30), and
        the page that replaced it (https://www.goandgrow.eu/public-statistics) offers only a 30-column file. We read the
        copy uploaded to Kaggle in September 2025 (97 of the fields, loans to 2024-08-22).

        kaggle datasets download marcobeyer/bondora-p2p-loans
        mkdir -p local-data-warehouse/bondora_p2p_loan_default && mv bondora-p2p-loans.zip local-data-warehouse/bondora_p2p_loan_default/
    """
    curation_comments = """
        We start with LoanData.csv, Bondora's loan dataset as copied to Kaggle (marcobeyer/bondora-p2p-loans,
        2025-09-12): 409,951 loans issued 2009-02-28 to 2024-08-22, 97 columns.

        - The prediction point is the loan application, when Bondora decides whether to grant the loan, before its
          rating model sets the rating, the default probability and the interest rate and the loan is listed for
          investors. Every feature is a field of the application or of the borrower's history before it.
        - Files: LoanData.csv is the only file of the Kaggle copy, and we read it. The IEEE DataPort snapshot named by
          the record (doi 10.21227/33kz-0s65, Siddhartha 2020, loans to January 2020) needs an account and is an older
          cut of the same file, preprocessed by its uploader; a second Kaggle copy
          (sid321axn/bondora-peer-to-peer-lending-loan-data, 2021, LoanData_Bondora.csv) is older too. Go & Grow's
          live loan_dataset_investor.xlsx (843,755 loans issued 2009 to September 2026, 30 columns) has no loan id
          and, of the application, only the country, amount, term, interest rate, a combined income and the risk
          rating, so it can neither replace nor join the borrower fields; we used it only to check our label (below).
        - Target: `default_within_12_months` is "Yes" when the loan's `DefaultDate` ("The date when loan went into
          defaulted state and collection process was started", Bondora's field documentation) falls within 12
          calendar months of `LoanDate`, the issue date. 12 months is the horizon of Bondora's own probability of
          default ("a loan's probability of default within one year horizon") and of Go & Grow's
          `has_default_within_12_months` ("Indicates if a loan default was observed in 12 MOB, NULL if not measurable
          yet"). Our label matches Go & Grow's: loan by loan, 99.53% of 91,271 loans matched across the two files in
          2009-2019 agree; month by month, the default rates differ by at most 0.7 percentage points from January 2016
          to April 2023 and by at most 0.17 in the nine test months (the per-loan match does not reach 2020-2023).
          From June 2023 on ours falls away (7.7% against 8.9% in June 2023, 0.0% against 8.5% in March 2024), where
          our file's default dates end.
        - Snapshot and censoring: the default, debt and payment fields of the loans issued before 24 May 2024 end on
          23-24 May 2024 (the newest `DefaultDate` is 2024-05-23), although the file also holds 19,510 loans issued
          from 24 May to 22 August 2024; the Kaggle upload date (September 2025) is not the export date. A loan issued
          after 23 May 2023 has no complete 12-month outcome, so we keep the loans issued before 1 May 2023 (300,246
          of 409,951), each with its full first year observed; leak probe 13 finds no newest quarter outside the band
          of the earlier ones (the default rate and the rows a day, |z| < 3).
        - Dropped as recorded after the prediction point (LEAK-10): the repayment, debt, default, recovery and
          write-off fields, balances, schedule changes and late categories as of the export, `Status`,
          `Restructured`, `LoanCancelled`, and the investors' bids (`BidsPortfolioManager`, `BidsApi`, `BidsManual`)
          and the funded `Amount`, both set after listing (the funded amount is below the applied amount for 39% of
          2009's loans, 0% in 2019 and from 2021 on, 5.4% in 2020, and equal to it on every loan of every test window).
        - Dropped as Bondora's own assessment and pricing, made after the prediction point (USE-3; lending_club leaves
          out LendingClub's grade, rate and verification status the same way): `Rating`, `ProbabilityOfDefault`, `ExpectedLoss`, `LossGivenDefault`,
          `ExpectedReturn`, `ModelVersion`, `Interest`, `MonthlyPayment` (the instalment at that rate) and
          `VerificationType`. They were set at issue, not recomputed later: `ModelVersion` rises with the issue date
          (0 in 2013, 1 in 2014-2015, 2 to 4 in 2015-2016, 5 and 6 in 2017-2022, a version numbered 0 again from
          2022, and 99 on 2,277 loans of 2021-2022). Bondora's default probability scores a ROC AUC of 0.617 to 0.709
          for our label in the nine test windows: what the platform's own model reached with its own data. What sets
          the actor apart from an investor at listing (prosper_loan_data keeps Prosper's rating for that actor): in
          2021-2023 manual, Portfolio Manager and API bids funded 3-8% of the issued amount (2021: 4.8%, 0.1% and
          3.1%; 2022: 2.5%, 0.0% and 1.9%; 2023: 0.8%, 0.2% and 2.4%), against 100% in 2014-2017; Go & Grow funded
          the rest without investors picking loans, so the decision in the test years is the platform's scorecard
          before its rating.
        - Dropped as no longer recorded (as lending_club drops the fields filled on one side of its history only): the
          debt-to-income ratio, free cash, the seven income components, `OccupationArea` and `RefinanceLiabilities`
          are 0 or -1 for every loan issued after 2 June 2017; the Spanish bureau scores `CreditScoreEsEquifaxRisk`
          (empty after 18 December 2018) and `CreditScoreEsMicroL` ("M" for every loan after 18 March 2019). No test
          window holds a value of any of them. `IncomeTotal` and `LiabilitiesTotal` stay: they are filled throughout.
        - Dropped as identifiers or copies of the issue date: `LoanId`, `LoanNumber` (a running number), the listing,
          bidding and application timestamps (median 0 days from `LoanDate`), and the first payment and original
          maturity dates, set from the issue date and the term.
        - One encoding per column: from 2018 on the file leaves empty what it wrote as 0 before, the repayments of a
          borrower without earlier Bondora loans (106,043 loans) and the early repaid amount of a borrower without
          early repayments (237,497 loans); both are set to 0. The 8,573 empty repayments of borrowers with earlier
          loans and the 2,182 empty early repaid amounts of borrowers with early repayments stay missing. Borrowers
          with early repayments are 7.6% of the loans before 2018 and 2.7% after (`splits_feature_rare_rate_shift`, an
          info): a change of the population or of the recording that the file does not tell apart.
        - Codes made missing (CLEAN-10, CLEAN-11): `Education` -1 (not collected, 2-3% of the kept loans a year from
          2021; 7% and 12% of all of 2023 and 2024) and 0 (8 loans); `HomeOwnershipType` -1 (3 loans);
          `CreditScoreEeMini` 0 (3 loans, outside its scale); `CreditScoreFiAsiakasTietoRiskGrade` RL0 (1 loan, outside
          its scale); `MonthlyPaymentDay` 0 (31 loans, no day of a month); an `Age` under 18 (53 loans, 48 of them 0);
          and `ExistingLiabilities` and `LiabilitiesTotal` of the loans of 2009, 0 on every one of them (not recorded).
          52% of the loans of 2010 have 0 there too; they cannot be told from true zeros and stay.
        - Kroon to euro (CLEAN-21): `IncomeTotal` and `LiabilitiesTotal` of the 1,822 Estonian loans issued before 2011
          are in kroon (median income 10,100-12,200 a month in June-December 2010, 720-865 from January 2011), while
          `AppliedAmount` of the same loans is already in euro (319.56 = 5,000 kroon); both are divided by the fixed
          rate 15.6466. They are all on training sides.
        - Codes decoded (CLEAN-12) from Bondora's Public Reports field table, read in the Wayback Machine's snapshots of
          https://www.bondora.com/en/public-reports of 2019-12-22 and 2024-03-02: `Education`, `HomeOwnershipType` (0
          Homeless to 10 Other), `LanguageCode` (1 Estonian, 2 English, 3 Russian, 4 Finnish, 5 German, 6 Spanish, 9
          Slovakian; the undocumented codes 7, 8, 10, 13, 15, 19, 21 and 22 stay codes, 19 being the Dutch loans of
          2022-2023, most likely Dutch but not documented) and the RL scale of `CreditScoreFiAsiakasTietoRiskGrade` (RL1
          "Very low risk" to RL5 "Huge risk"). That grade holds a second, undocumented scale, the digits 1 to 8 from 15
          June 2017 on, kept as codes in the same unordered column. `CreditScoreEeMini` is an ordinal scale, worst
          first, in the words of the field documentation (500 "Active payment problems" to 1000 "No previous payments
          problems").
        - Scales that changed within the history (CLEAN-21): `Education` 1 Primary and 2 Basic are merged into
          "Primary or basic education" (Basic falls from 925 loans in 2015 to 4 in 2021 and none from 2022 as Primary
          rises), and the column stays unordered (vocational and secondary education have no order). In
          `EmploymentDurationCurrentEmployer`, `UpTo2Years` to `UpTo5Years` are merged into "1 to 5 years": the 2- to
          4-year bands stop in 2019-2020 (0 to 2 loans a year from 2021) as `UpTo5Years` jumps from 927 loans in 2016
          to 14,740 in 2019; the merge loses nothing in the test windows, and the column stays unordered (Retiree,
          Other and TrialPeriod are off the scale). `HomeOwnershipType` 4, 6, 7 and 9 fall to about zero from 2020
          and 10 Other starts in 2017; no source maps the old levels to the new, so they stay as published. Its code
          0 Homeless reappears on 73 Estonian loans of 2022-2023 (9.6% default, below the period's 12-14%) after 39
          loans in 2009-2010 and none in between; a documented level, kept.
        - Dropped on the curator's call (Andrej, 2026-12-12): `Gender`. Sex is not an input of an EU lender's credit
          decision: the Consumer Credit Directive 2 (Directive (EU) 2023/2225, Article 6, as the review reads it) bars
          discrimination on the grounds of sex in granting credit from 20 November 2026, today's law of the countries
          the loans come from. Bondora's code 2 "Undefined" (16,451 kept loans, 16,694 of its 17,001 in the whole file
          Spanish, 93-95% of the Spanish loans of the test years) made the column also a second Spain flag. Dropping it
          cost 0.003 to 0.004 ROC AUC in three windows (LightGBM, 3 seeds) and 0.005 to 0.008 in the mean of the task
          probe's five windows (random forest 0.670 to 0.662, LightGBM 0.667 to 0.662, linear 0.655 to 0.649). The
          credit datasets that keep sex (home_credit_default_risk, credit_card_clients_default and others) are left to
          the cross-dataset issue on sex in credit (https://github.com/TabArena/data-foundry/issues/201).
        - Note: no borrower id ships (Bondora's `UserName` is not in this copy). A borrower's next loan can be linked on
          a rebuilt key (its previous-loan count one higher, its previous-loan amount higher by this loan's funded
          amount, the same country and gender, read from Bondora's file, the age 0 to 3 years higher); the splits
          comment gives what that link carries.
        - Potential leak, kept on purpose: `AppliedAmount` is the requested amount up to 2014; from 2015-2016 on it
          includes Bondora's contract fee, a tariff by country and period (about 6.0-6.3% in Estonia, Spain and
          Finland up to 2018, 3.6-3.77% in Finland from 2019, 1% in the Netherlands). The file holds no base amount,
          and recovering it would need a rate table we would infer. Within Finland the implied fee rate scores ROC
          AUC 0.493 for the label and 0.556 for Bondora's rating. Three Finnish amounts (4,150, 518 and 3,632 on bases
          of 4,000, 500 and 3,500; 36,569 loans of 2021-2023) occur only with ratings B to D, and the amount and term
          predict "rating B to D" at 0.692 against 0.580 for the label. The change of definition is the largest drift
          in every test window (PSI 1.36 to 2.25). Revisit if a source of the fee tariff turns up.
        - Protocol (LEAK-9, an evaluation leak): the file holds the loans issued after each inner test window, and a
          test loan's next loan by the same borrower (linked on the previous-loan count and amount) tells that the
          loan was not in collection. A method that reads the whole file gains ROC AUC +0.03 to +0.06 on the three
          oldest windows and about 0 on the newest four. Each test row is to be predicted from the training rows and
          its own features only.
        - Duplicate rows: two pairs of Spanish loans of 2017 with identical features and the same label; kept.
        - Anomaly: the default rate of the training sides (22% to 29%) is about twice that of the test windows (10% to
          15%): the loans of 2014-2019 defaulted far more often (27% to 37% a year) than those issued from April 2020
          on (9% to 15%), and Bondora's lending moved from Estonia and Spain to Finland and the Netherlands.
    """

    # Task
    target = "default_within_12_months"
    problem_type = "binary_classification"
    metric = Metric.fallback(
        reason=(
            "No competition or fixed task: Bondora publishes the loans and its own probability of default, with no "
            "evaluation. The papers on the data (abstracts read) report AUC beside other criteria (Lyocsa et al. "
            "2022, Financial Innovation: default against profit scoring; Liu et al. 2024, Finance Research Letters), "
            "none fixing a threshold or costs (MET-5, MET-6). roc_auc is the binary fallback."
        ),
    )

    # Splits
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(on="LoanDate", splits=SPLIT_WINDOWS)
    splits_comment = """
        A model scores each application when it arrives and is refit regularly on the loans whose first-year outcome
        is known. Bondora names no refit cadence and no test period, so the one-month window is our proposal for the
        curator's sign-off (SPLIT-12): a month of loans (4,279 to 7,418 in the test windows) is a refit's worth of applications.

        The 12-month gap removes the shortcut of SPLIT-9. The release has no borrower id, but a borrower's next loan is
        linked on a rebuilt key (curation notes): a test loan whose earlier loan by the same borrower defaulted after
        the test loan was issued defaults at 89.3% to 98.8%, against 2.8% to 6.3% otherwise, and 849 to 1,229 uniquely
        matched test loans a window have that earlier loan inside the 12 months before the window. With the gap, an
        earlier loan trains only when its first-year label was final before the window starts. The gap is also the
        outcome window (SPLIT-10, the gap rules): a loan's label is known 12 months after its issue, the same horizon
        for every loan, so the training sides are not selected by the outcome. What the unmatured labels add, ROC AUC
        of LightGBM at gap 12 (shipped) and gap 0 (both at the full training side, and gap 0 cut to the size of gap
        12 by dropping the oldest loans):

        | window | gap 12 | gap 0 | gap 0, equal size |
        |---|---|---|---|
        | Apr 2023 | 0.618 | 0.700 | 0.700 |
        | Oct 2022 | 0.726 | 0.761 | 0.764 |
        | Apr 2022 | 0.693 | 0.763 | 0.759 |
        | Dec 2021 | 0.635 | 0.725 | 0.726 |

        The +0.04 to +0.09 come from the newest labels, not from more rows, and those resolve inside or after the
        test month, where a refit at the window's start could not hold them. Dropping every key-matched loan at gap
        0 moves the score by only -0.003 to -0.005 against an equal random drop, so a key filter (lending_club's
        remedy) could not replace the gap.

        Nine windows, the count SPLIT-15 aims at (3 x 3 for about 200,000 training loans), every second month from
        December 2021 to April 2023: the newest whole month with a complete label, April 2023, and eight more over two
        years and six calendar months (February, April, June, August, October, December). Each trains on at least half
        the loans (51.7% for December 2021 to 75.4% for April 2023); a window before December 2021 would train on
        under half from August 2021 back, and the months before are the pandemic's low lending (900 to 2,700 loans a
        month in April 2020 to March 2021). The loans of the 12 months before the newest window that fall in no window
        are in no split (33,559 loans, `splits_rows_unused`). Not tested: loans issued after April 2023, whose labels
        the file does not have, and the years before 2021, when Bondora lent mostly in Estonia and Spain.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / "bondora-p2p-loans.zip", low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        # Dates in two formats ("2022-09-09" and "2022-09-09T00:00:00").
        df["LoanDate"] = pd.to_datetime(df["LoanDate"], format="ISO8601")
        default_date = pd.to_datetime(df["DefaultDate"], format="ISO8601")
        assert default_date.max() == LABEL_SNAPSHOT
        # Keep the loans whose 12 months after issue had passed at the export of the default fields.
        df = df[df["LoanDate"] < LAST_LABELLED_ISSUE]
        default_date = default_date.loc[df.index]
        # The target: a default date within 12 calendar months of the issue date.
        within = default_date.notna() & (default_date <= df["LoanDate"] + pd.DateOffset(months=12))
        df[self.target] = np.where(within, "Yes", "No")
        df = drop_columns(
            df,
            [
                "LoanId",  # identifier
                "LoanNumber",  # a running number, issued in order
                # timestamps of the same application (median 0 days from LoanDate), and the schedule set from it
                "ListedOnUTC",
                "BiddingStartedOn",
                "LoanApplicationStartedDate",
                "FirstPaymentDate",
                "MaturityDate_Original",
                *AFTER_PREDICTION_POINT,
                *BONDORA_ASSESSMENT,
                *STOPPED_2018,
                "Gender",  # sex, not an input of an EU lender's credit decision (curator, 2026-12-12; curation notes)
            ],
        )
        # Codes outside the tables: Education -1 (not collected, 2-3% of the loans a year from 2021) and 0 (8 loans),
        # HomeOwnershipType -1 (3 loans), MonthlyPaymentDay 0 (31 loans).
        df = set_missing(df, {"Education": [-1, 0], "HomeOwnershipType": [-1], "MonthlyPaymentDay": [0]})
        df = decode(df, {"Education": EDUCATION, "HomeOwnershipType": HOME_OWNERSHIP})
        # The documented languages to words; the undocumented codes stay codes.
        df["LanguageCode"] = df["LanguageCode"].map(lambda code: LANGUAGE.get(code, str(code)))
        # The Finnish grade: RL0 is outside the RL scale (1 loan); RL1-RL5 to words, the later digits stay codes.
        df = set_missing(df, {"CreditScoreFiAsiakasTietoRiskGrade": ["RL0"]})
        grade = df["CreditScoreFiAsiakasTietoRiskGrade"]
        df["CreditScoreFiAsiakasTietoRiskGrade"] = grade.map(FI_RISK_GRADE).fillna(grade)
        # The employment bands of 2 to 5 years, folded into one from 2017-2019, merged for the whole history.
        employment = df["EmploymentDurationCurrentEmployer"]
        df["EmploymentDurationCurrentEmployer"] = employment.mask(employment.isin(EMPLOYMENT_1_TO_5), "1 to 5 years")
        # Income and liabilities of the loans issued before the euro (Estonian kroon, 1,822 loans) to euro.
        kroon = df["LoanDate"] < EURO_ADOPTED
        df.loc[kroon, ["IncomeTotal", "LiabilitiesTotal"]] = (
            df.loc[kroon, ["IncomeTotal", "LiabilitiesTotal"]] / EEK_PER_EUR
        )
        # Liabilities were not recorded in 2009: 0 on every loan.
        not_recorded = df["LoanDate"] < pd.Timestamp("2010-01-01")
        df["ExistingLiabilities"] = df["ExistingLiabilities"].astype("float64").mask(not_recorded)
        df["LiabilitiesTotal"] = df["LiabilitiesTotal"].mask(not_recorded)
        # An age under 18 is impossible for a borrower (53 loans: 48 at 0, 5 at 1 or 2).
        df["Age"] = df["Age"].where(df["Age"] >= 18)
        # From 2018 on the file leaves empty what it wrote as 0 before: the repayments of a borrower without earlier
        # Bondora loans, and the early repaid amount of a borrower without early repayments (curation notes).
        no_previous = df["NoOfPreviousLoansBeforeLoan"] == 0
        df.loc[no_previous & df["PreviousRepaymentsBeforeLoan"].isna(), "PreviousRepaymentsBeforeLoan"] = 0.0
        no_early = df["PreviousEarlyRepaymentsCountBeforeLoan"] == 0
        early = "PreviousEarlyRepaymentsBeforeLoan"
        df.loc[no_early & df[early].isna(), early] = 0.0
        # The Estonian bureau score: 0 is outside its scale (3 loans); the codes to the documented words.
        df = set_missing(df, {"CreditScoreEeMini": [0]})
        df = decode(df, {"CreditScoreEeMini": EE_MINI_LEVELS})
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=(
                "NewCreditCustomer",
                "LanguageCode",
                "Country",
                "Education",
                "EmploymentDurationCurrentEmployer",
                "HomeOwnershipType",
                "CreditScoreFiAsiakasTietoRiskGrade",
            ),
            ordinal={"CreditScoreEeMini": list(EE_MINI_LEVELS.values())},
            datetime={"LoanDate": "%Y-%m-%d"},
        )
