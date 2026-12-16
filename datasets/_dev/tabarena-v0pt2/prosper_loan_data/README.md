---
report_format: data-foundry-report-v2
unique_name: prosper_loan_data
container_format: 2
checksum: v2:cbaa5b02c4e5923c504c2849248e92c07285da2f87c5e82b87660d58acdc1cce
build: null
build_stale: false
raw_files:
  prosperLoanData.csv: 71c1c1931f65bc4d2e3a8f3603d865e074e327b2271590f3a06829197b9cce0f
data:
  n_rows: 67783
  n_features: 51
  dtypes:
    bool: 3
    category: 7
    datetime64[ns]: 2
    float64: 37
    int64: 3
  n_test_dataset_rows: null
task:
  target: Default
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: Default
  time_on: ListingCreationDate
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'An investor decides on each listing as it is posted, with a model refit
    on the loans whose outcome it has.

    Each test window is one calendar month, a model refit every month: no source names
    a cadence (Prosper''s Data

    Export is a nightly snapshot), a month keeps 1,017 to 1,920 loans and 55 to 146
    defaults, and nine months

    reach the 9 splits an IID split of the data would get.


    Train as deployed (SPLIT-10; Andrej, 2026-12-16, review H, row F (the second answer''s
    option c)): a loan''s

    12-cycle label is known 12

    months after it originates (`LabelKnownDate`, origination plus 12 months, the
    same date for a default and a

    repaid loan, so no loan trains because its outcome came early), and each test
    month trains only on the

    loans whose label was known when it began. Every positive closes on or before
    the start of each window it

    trains in. The 6,301 loans listed in January-March 2012 and December 2011, 320
    of November 2011 and 71

    earlier ones are in no training side and no test month. On the 2011-2012 history
    alone this left 5.1-30.9% of

    the rows for training, so the history reaches back to November 2005: each test
    month trains on 56.6% (April

    2012) to 68.6% (December 2012) of the rows.


    Exception to SPLIT-20 (Andrej, 2026-12-16, review H, row F (the second answer''s
    option c)): the history

    crosses two breaks in the

    platform''s rules, the 2008-2009 lending pause and the end of the rate auctions
    in December 2010, because the

    gap and the floor, both Must, need the 2005-2010 labels. 79-96% of each training
    side predates 2011, priced

    by auction (rate fields missing); 63-76% predates July 2009, without Prosper''s
    rating, score or loss

    estimate; and the training sides default at 10.2-10.7% against 5.4-7.9% in the
    test months. For untuned

    LightGBM (300 trees, 5 seeds) ROC AUC 0.713 on average over the nine months (measured
    for the review: 0.720

    on the same history without the known-date filter, 0.722 on the 2011-2012 history
    without it). The +0.0065

    the old rows add at full size is information, not the reason for the history (SPLIT-21).


    The test months are the nine newest, April to December 2012 (SPLIT-15). September
    2011 to March 2012 also

    train on half the rows (51.1-55.6%), but their training sides hold no loan priced
    at listing (`BorrowerRate`

    missing on 100% of the training rows for September 2011 to January 2012, 97.6-99.1%
    for February and March

    2012), a state a model deployed from 2012 on never meets; the nine newest months
    reach the target of 9 splits

    and span spring to December.


    The default rate falls from 6.8-7.9% (April-August 2012) to 5.4-6.1% (September-December
    2012). Not

    censoring: 851 of the 866 defaults within 12 months of the 2011 listings (98.3%)
    had closed 15 months after the

    start of their listing month, the margin December 2012 has to the snapshot. The
    mix of loans explains only a

    part: Prosper''s rating or `EstimatedLoss` expects 7.0% against 5.86% observed
    (about 0.4 of the 1.5 points), a

    logistic model on Prosper''s estimates about half; default falls within the rating
    bands too (D 9.2% to 6.1%, E

    11.2% to 8.3%). A similar dip came in September and October 2011.


    Repeat borrowers (SPLIT-9): the known-date filter keeps every label not yet known
    at a test listing out of

    training, the borrower''s earlier loans included; the borrower''s known history
    stays, as the investor sees it

    (the earlier-loan features and the borrower''s earlier loans in training). A later
    loan of the same borrower,

    by the earlier loan''s label and whether it was known at the later listing (whole
    history):


    | Earlier loan | Its label at the later listing | Later loans | Later default
    rate |

    |---|---|---|---|

    | defaulted | not yet known | 12 | 100% |

    | defaulted | known | 4 | 0% |

    | not defaulted | not yet known | 6,372 | 7.7% |

    | not defaulted | known | 8,330 | 4.1% |


    A borrower filter on `MemberKey` (dropped with the review of 2026-12-16) removed
    280-485 known-label loans

    per month and changed ROC AUC by 0.001.'
  n_train:
    min: 38378
    max: 46482
  n_test:
    min: 1017
    max: 1920
bundle_checks:
  ok: true
  errors: []
  warnings:
  - meta_license_unknown
  infos:
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    splits_feature_missing_in_test: BorrowerRate, BorrowerAPR, EstimatedEffectiveYield,
      EstimatedReturn and MonthlyLoanPayment are missing before 2011, where an auction
      set the rate after the investor's decision (Andrej, 2026-12-16, review H, row
      F (the second answer's option c)); 79-96% of each training side predates 2011.
decisions: []
---

# prosper_loan_data

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `Default`, scored with `roc_auc` on temporal splits by `ListingCreationDate`. 67,783 rows and 51 features. Source: Other (2014).

Not built yet. The current definition gives checksum `v2:cbaa5b02c4e5923c504c2849248e92c07285da2f87c5e82b87660d58acdc1cce`.

## In brief

**Question.** Will a Prosper loan be charged off within its first year?

**Use case.** When a borrower posts a loan listing on Prosper, an investor decides whether to fund it at the rate Prosper set, from the borrower's credit profile, the loan's terms and Prosper's own rating and loss estimate.

**One row.** One loan listed on Prosper, a US peer-to-peer lending marketplace, from November 2005 to December 2012 and funded (67,783 loans of 12, 36 or 60 months).

**Predicted.** Whether Prosper charged the loan off or marked it defaulted within its first 12 monthly payment cycles (9.2%; 5.4-7.9% in the test months).

**Known at prediction time.** The borrower's credit-bureau profile from the latest credit pull before the loan funded (credit score band, credit lines, inquiries, delinquencies, utilisation, debt-to-income ratio), stated income and employment, home ownership, state, occupation, earlier Prosper loans; the amount requested, the term, purpose and rate; and Prosper's rating, score and estimated loss and return.

**What the test data stands for.** The last nine months of 2012 are test months. Each trains on the loans whose 12-month outcome was known when the month began, those that originated more than a year before, back to 2005.

**Our changes to the source.** We predict a default within 12 months instead of the final status, which half the loans had not reached at the snapshot; we drop every field recorded after the listing, use the amount requested instead of the amount funded, and leave the rate and the fields set from it empty for loans priced by auction (before 2011).

> **Use case fit: approximate (a stand-in with a known gap).** The features are what an investor sees on the listing and a model trains only on outcomes it would know, but a loan can still default after its first year, only funded listings are in the data, and most training loans come from Prosper's auction era (2006-2010), with other underwriting, no rate fields and about twice the test months' default rate.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/prosper_loan_data.md`](../../../../curation/records/prosper_loan_data.md)
- The original source: <https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf>
- A copy (Udacity's course file prosperLoanData.csv (113,937 loans x 81 columns)): <https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/prosper_loan_data/`. To get them:

```text
Udacity's copy of the Prosper Data Export (the same file as the Kaggle mirrors, e.g.
https://www.kaggle.com/datasets/henryokam/prosper-loan-data). The column meanings are Udacity's variable
dictionary (https://docs.google.com/spreadsheets/d/1gDyi_L4UvIrLTEC6Wri5nbaMmkGmLQBk-Yx3z0XDEtI) and Prosper's
Data Export Specification v1.2.7.

mkdir -p local-data-warehouse/prosper_loan_data
curl -L -o local-data-warehouse/prosper_loan_data/prosperLoanData.csv https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv
# sha256 71c1c1931f65bc4d2e3a8f3603d865e074e327b2271590f3a06829197b9cce0f (2026-11-30)
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `prosperLoanData.csv` | Udacity's course file prosperLoanData.csv (113,937 loans x 81 columns) | 86,471,101 |  | `71c1c1931f65bc4d` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/prosper_loan_data   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/prosper_loan_data   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf |
| year | 2014 |
| domain | finance |
| license |  |
| data_tags | Non-IID, Temporal, Spatial |
| reference | prosper2014loandata |
| copy: Udacity's course file prosperLoanData.csv (113,937 loans x 81 columns) | Other (2014): https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv; license: None |
| rows x columns | 67,783 x 52 |
| task.target | Default |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | Default |
| task.time_on | ListingCreationDate |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | No source metric: Prosper's Data Export defines no task, and Udacity's course file is for exploratory analysis; no competition or paper fixes a metric for this file. roc_auc is the binary fallback. |

<details>
<summary>Feature types: 5 categorical, 2 ordinal, 0 string, 2 datetime</summary>

- categorical (5): `ListingCategory`, `BorrowerState`, `Occupation`, `EmploymentStatus`, `Default`
- ordinal (2): `ProsperRating (HR < E < D < C < B < A < AA)`, `IncomeRange ($0 < $1-24,999 < $25,000-49,999 < $50,000-74,999 < $75,000-99,999 < $100,000+)`
- string (0): none
- datetime (2): `ListingCreationDate`, `FirstRecordedCreditLine`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{prosper2014loandata,
  title = {Prosper Loan Data: the Prosper Marketplace Data Export, loans listed 2005 to March 2014},
  author = {{Prosper Marketplace, Inc.}},
  year = {2014},
  howpublished = {Snapshot of 2014-03-11, redistributed by Udacity for course ud651},
  url = {https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf}
}
```

</details>

## Sample rows

The first 5 of 67,783 rows of the final frame (the oldest rows: the frame is sorted by `ListingCreationDate`); 12 of 52 columns, the target first. Cells are cut at 40 characters.

| Default | ListingCreationDate | Term | BorrowerAPR | BorrowerRate | EstimatedEffectiveYield | EstimatedLoss | EstimatedReturn | ProsperRating | ProsperScore | ListingCategory | BorrowerState |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 2005-11-09 20:44:28.847000 | 36 | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| No | 2005-11-11 08:46:17.303000 | 36 | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| No | 2005-11-15 16:06:47.457000 | 36 | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| No | 2005-11-15 18:25:56.107000 | 36 | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| No | 2005-11-18 13:39:03.263000 | 36 | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## Curation notes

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

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 month, walking back from the newest data, newest first; train is all earlier data. Each train side keeps only the rows whose label was known (by `LabelKnownDate`) before its window starts. The test windows by `ListingCreationDate`, as listed: 2012-12-01 to 2012-12-31 (1,017 test, 46,482 train rows); 2012-11-01 to 2012-11-30 (1,455 test, 45,152 train rows); 2012-10-01 to 2012-10-31 (1,799 test, 43,949 train rows); 2012-09-01 to 2012-09-30 (1,820 test, 42,868 train rows); 2012-08-01 to 2012-08-31 (1,920 test, 41,781 train rows); 2012-07-01 to 2012-07-31 (1,855 test, 40,856 train rows); 2012-06-01 to 2012-06-30 (1,853 test, 39,950 train rows); 2012-05-01 to 2012-05-31 (1,657 test, 39,143 train rows); 2012-04-01 to 2012-04-30 (1,624 test, 38,378 train rows).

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

9 repeat(s) x 1 fold(s) with seed 4267; train 38,378 to 46,482 rows, test 1,017 to 1,920 rows. Prediction horizon: 1 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 46482 | 1017 | 2005-11-09 20:44:28.847000 | 2011-11-29 06:25:23.177000 | 2012-12-01 01:45:33.830000 | 2012-12-31 23:23:52.907000 |
| 1 | 0 | 45152 | 1455 | 2005-11-09 20:44:28.847000 | 2011-10-28 12:21:35.180000 | 2012-11-01 04:43:06.620000 | 2012-11-30 21:51:42.883000 |
| 2 | 0 | 43949 | 1799 | 2005-11-09 20:44:28.847000 | 2011-09-29 07:13:47.817000 | 2012-10-01 04:46:58.593000 | 2012-10-31 22:49:05.703000 |
| 3 | 0 | 42868 | 1820 | 2005-11-09 20:44:28.847000 | 2011-08-30 07:05:29.843000 | 2012-09-01 01:34:38.370000 | 2012-09-30 22:02:39.303000 |
| 4 | 0 | 41781 | 1920 | 2005-11-09 20:44:28.847000 | 2011-07-28 08:39:55.153000 | 2012-08-01 03:18:27.503000 | 2012-08-31 23:30:00.360000 |
| 5 | 0 | 40856 | 1855 | 2005-11-09 20:44:28.847000 | 2011-06-28 20:34:09.973000 | 2012-07-01 01:02:04.153000 | 2012-07-31 22:49:27.423000 |
| 6 | 0 | 39950 | 1853 | 2005-11-09 20:44:28.847000 | 2011-05-25 17:57:56.510000 | 2012-06-01 00:46:06.070000 | 2012-06-30 23:01:22.450000 |
| 7 | 0 | 39143 | 1657 | 2005-11-09 20:44:28.847000 | 2011-04-27 17:14:29.897000 | 2012-05-01 04:26:04.360000 | 2012-05-31 23:16:49.930000 |
| 8 | 0 | 38378 | 1624 | 2005-11-09 20:44:28.847000 | 2011-03-27 14:03:10.967000 | 2012-04-01 05:39:26.773000 | 2012-04-30 23:05:13.210000 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows prosper_loan_data`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2012 | 1017 | 0.686 | Yes 5.4% (about 55) | Yes 10.2% (about 4,732) | 9.282 | EstimatedReturn (9.28), EstimatedEffectiveYield (9.01), BorrowerRate (8.73) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.1908 |
| 1 | Nov 2012 | 1455 | 0.666 | Yes 5.8% (about 85) | Yes 10.3% (about 4,671) | 9.603 | EstimatedReturn (9.60), BorrowerRate (9.37), EstimatedEffectiveYield (9.33) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.1471 |
| 2 | Oct 2012 | 1799 | 0.648 | Yes 6.1% (about 109) | Yes 10.4% (about 4,584) | 9.708 | EstimatedReturn (9.71), EstimatedEffectiveYield (9.54), BorrowerRate (9.46) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.194 |
| 3 | Sep 2012 | 1820 | 0.632 | Yes 5.8% (about 105) | Yes 10.6% (about 4,561) | 9.787 | BorrowerRate (9.79), EstimatedEffectiveYield (9.79), EstimatedReturn (9.76) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.1714 |
| 4 | Aug 2012 | 1920 | 0.616 | Yes 7.4% (about 142) | Yes 10.4% (about 4,326) | 10.369 | BorrowerRate (10.37), EstimatedEffectiveYield (10.15), BorrowerAPR (10.10) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.2016 |
| 5 | Jul 2012 | 1855 | 0.603 | Yes 7.2% (about 134) | Yes 10.5% (about 4,302) | 10.792 | EstimatedReturn (10.79), EstimatedEffectiveYield (10.65), BorrowerRate (10.62) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.1989 |
| 6 | Jun 2012 | 1853 | 0.589 | Yes 7.9% (about 146) | Yes 10.8% (about 4,315) | 11.261 | BorrowerRate (11.26), EstimatedReturn (11.20), BorrowerAPR (11.04) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.2121 |
| 7 | May 2012 | 1657 | 0.577 | Yes 6.8% (about 112) | Yes 10.7% (about 4,180) | 11.786 | EstimatedReturn (11.79), BorrowerRate (11.70), BorrowerAPR (11.64) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.2076 |
| 8 | Apr 2012 | 1624 | 0.566 | Yes 7.6% (about 124) | Yes 10.9% (about 4,172) | 12.548 | EstimatedReturn (12.55), BorrowerRate (12.39), EstimatedEffectiveYield (12.18) | 5: Term, PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ... | 0.2445 |

## Bundle checks

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `meta_license_unknown`: The license is None (unknown or missing) for ['Other publication', "Udacity's course file prosperLoanData.csv (113,937 loans x 81 columns)"]. (hint: Record the license if one exists — downstream users need it to redistribute the data.)
- **info** `splits_rows_unused`: 6,301 row(s) (9.3%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 5 feature(s) mostly one value whose other values become much rarer or more common in a test window: `Term` (r0f0 2.99% of the train rows other than 36.0, 39.92% of the test rows); `PublicRecordsLast12Months` (r0f0 2.35% of the train rows other than 0.0, 0.59% of the test rows); `Recommendations` (r0f0 8.04% of the train rows other than 0.0, 0.69% of the test rows); `IncomeVerifiable` (r4f0 6.49% of the train rows other than True, 9.84% of the test rows); `ProsperPaymentsLessThanOneMonthLate` (r7f0 3.49% of the train rows other than 0.0, 5.55% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_feature_missing_in_test`: BorrowerRate, BorrowerAPR, EstimatedEffectiveYield, EstimatedReturn and MonthlyLoanPayment are missing before 2011, where an auction set the rate after the investor's decision (Andrej, 2026-12-16, review H, row F (the second answer's option c)); 79-96% of each training side predates 2011.

## Data checks

### Feature summary

<details>
<summary>Show the table (52 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| IsBorrowerHomeowner | bool | 0 | 0 | 2 | False, True |
| CurrentlyInGroup | bool | 0 | 0 | 2 | False, True |
| IncomeVerifiable | bool | 0 | 0 | 2 | True, False |
| ProsperRating | category | 29079 | 42.9 | 7 | D, HR, C, A, B, E, AA |
| ListingCategory | category | 16954 | 25.01 | 20 | Debt Consolidation, Other, Business, Home Improvement, Personal Loan, Auto, Hou… |
| IncomeRange | category | 8466 | 12.49 | 6 | $25,000-49,999, $50,000-74,999, $75,000-99,999, $100,000+, $1-24,999, $0 |
| EmploymentStatus | category | 7598 | 11.21 | 7 | Employed, Full-time, Self-employed, Other, Part-time, Retired, Not employed |
| BorrowerState | category | 5512 | 8.13 | 51 | CA, FL, IL, TX, NY, GA, OH, MI, WA, NC |
| Occupation | category | 2252 | 3.32 | 67 | Other, Professional, Computer Programmer, Administrative Assistant, Executive, … |
| Default | category | 0 | 0 | 2 | No, Yes |
| FirstRecordedCreditLine | datetime64\[ns\] | 696 | 1.03 | 9956 | 1993-12-01 00:00:00, 1994-11-01 00:00:00, 1990-04-01 00:00:00, 1995-03-01 00:00… |
| ListingCreationDate | datetime64\[ns\] | 0 | 0 | 67782 | 2012-10-20 12:21:46.333000, 2011-10-22 21:43:23.667000, 2011-10-22 21:05:35.490… |
| ScorexChangeAtTimeOfListing | float64 | 53418 | 78.81 | 367 | 0.0, -40.0, 40.0, 80.0, 3.0, -5.0, -13.0, -12.0, -1.0, -10.0 |
| BorrowerAPR | float64 | 36787 | 54.27 | 445 | 0.358, 0.3564, 0.3053, 0.2951, 0.1736, 0.2746, 0.2476, 0.2425, 0.3462, 0.1253 |
| BorrowerRate | float64 | 36787 | 54.27 | 370 | 0.3177, 0.3199, 0.2699, 0.2599, 0.1449, 0.2489, 0.2199, 0.2099, 0.3099, 0.1799 |
| EstimatedEffectiveYield | float64 | 36787 | 54.27 | 434 | 0.2896, 0.2957, 0.2534, 0.2437, 0.1326, 0.2799, 0.2917, 0.2861, 0.2332, 0.1904 |
| EstimatedReturn | float64 | 36787 | 54.27 | 447 | 0.1246, 0.1487, 0.1414, 0.1074, 0.115, 0.111, 0.1271, 0.1442, 0.1014, 0.1561 |
| MonthlyLoanPayment | float64 | 36787 | 54.27 | 6050 | 173.71, 174.2, 86.85, 130.28, 326.62, 136.98, 168.89, 87.1, 172.56, 108.57 |
| EstimatedLoss | float64 | 29079 | 42.9 | 119 | 0.165, 0.147, 0.0595, 0.112, 0.089, 0.1, 0.021, 0.108, 0.0565, 0.065 |
| ProsperScore | float64 | 29079 | 42.9 | 10 | 8.0, 6.0, 7.0, 5.0, 9.0, 4.0, 10.0, 3.0, 2.0, 1.0 |
| TotalProsperLoans | float64 | 13867 | 20.46 | 8 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0 |
| TotalProsperPaymentsBilled | float64 | 13867 | 20.46 | 108 | 0.0, 9.0, 6.0, 35.0, 10.0, 11.0, 7.0, 12.0, 13.0, 8.0 |
| OnTimeProsperPayments | float64 | 13867 | 20.46 | 104 | 0.0, 9.0, 6.0, 10.0, 35.0, 11.0, 7.0, 12.0, 8.0, 13.0 |
| ProsperPaymentsLessThanOneMonthLate | float64 | 13867 | 20.46 | 37 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 9.0, 10.0 |
| ProsperPaymentsOneMonthPlusLate | float64 | 13867 | 20.46 | 17 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 6.0, 8.0, 19.0 |
| ProsperPrincipalBorrowed | float64 | 13867 | 20.46 | 1035 | 0.0, 5000.0, 4000.0, 3000.0, 2000.0, 1000.0, 10000.0, 7500.0, 2500.0, 7000.0 |
| ProsperPrincipalOutstanding | float64 | 13867 | 20.46 | 9038 | 0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.09, 0.07, 0.06, 0.44 |
| AmountDelinquent | float64 | 7618 | 11.24 | 5593 | 0.0, 50.0, 30.0, 100.0, 25.0, 60.0, 40.0, 15.0, 75.0, 130.0 |
| EmploymentStatusDuration | float64 | 7613 | 11.23 | 555 | 3.0, 2.0, 1.0, 4.0, 8.0, 5.0, 6.0, 7.0, 0.0, 12.0 |
| CurrentCreditLines | float64 | 7600 | 11.21 | 53 | 7.0, 8.0, 6.0, 9.0, 5.0, 10.0, 4.0, 11.0, 12.0, 3.0 |
| OpenCreditLines | float64 | 7600 | 11.21 | 48 | 7.0, 6.0, 5.0, 8.0, 4.0, 9.0, 10.0, 3.0, 11.0, 2.0 |
| PublicRecordsLast12Months | float64 | 7600 | 11.21 | 6 | 0.0, 1.0, 2.0, 3.0, 4.0, 7.0 |
| RevolvingCreditBalance | float64 | 7600 | 11.21 | 26767 | 0.0, 59.0, 75.0, 39.0, 300.0, 50.0, 500.0, 200.0, 80.0, 9.0 |
| BankcardUtilization | float64 | 7600 | 11.21 | 201 | 0.0, 0.98, 0.99, 0.97, 0.95, 0.96, 0.94, 0.93, 0.92, 0.91 |
| AvailableBankcardCredit | float64 | 7540 | 11.12 | 22500 | 0.0, 500.0, 300.0, 1000.0, 2000.0, 3000.0, 1500.0, 2500.0, 5000.0, 19.0 |
| TotalTrades | float64 | 7540 | 11.12 | 104 | 16.0, 14.0, 17.0, 19.0, 15.0, 18.0, 20.0, 13.0, 12.0, 21.0 |
| TradesNeverDelinquentShare | float64 | 7540 | 11.12 | 97 | 1.0, 0.96, 0.9, 0.95, 0.94, 0.92, 0.88, 0.93, 0.8, 0.85 |
| TradesOpenedLast6Months | float64 | 7540 | 11.12 | 19 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| DebtToIncomeRatio | float64 | 5517 | 8.14 | 1179 | 0.18, 0.14, 0.17, 0.22, 0.16, 0.15, 0.13, 0.2, 0.19, 0.11 |
| TotalInquiries | float64 | 1155 | 1.7 | 102 | 2.0, 3.0, 1.0, 4.0, 5.0, 0.0, 6.0, 7.0, 8.0, 9.0 |
| DelinquenciesLast7Years | float64 | 987 | 1.46 | 100 | 0.0, 1.0, 3.0, 2.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| TotalCreditLinespast7years | float64 | 696 | 1.03 | 114 | 21.0, 19.0, 18.0, 22.0, 20.0, 17.0, 16.0, 15.0, 23.0, 24.0 |
| InquiriesLast6Months | float64 | 696 | 1.03 | 50 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| CurrentDelinquencies | float64 | 696 | 1.03 | 46 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| PublicRecordsLast10Years | float64 | 696 | 1.03 | 21 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| CreditScoreRangeLower | float64 | 590 | 0.87 | 26 | 680.0, 660.0, 640.0, 700.0, 720.0, 740.0, 760.0, 620.0, 600.0, 780.0 |
| OpenRevolvingMonthlyPayment | float64 | 0 | 0 | 2548 | 0.0, 15.0, 25.0, 20.0, 40.0, 30.0, 10.0, 50.0, 35.0, 65.0 |
| StatedMonthlyIncome | float64 | 0 | 0 | 9488 | 5000.0, 4166.6667, 3333.3333, 2500.0, 3750.0, 0.0, 2916.6667, 5416.6667, 6250.0… |
| LoanOriginalAmount | float64 | 0 | 0 | 1372 | 4000.0, 5000.0, 2000.0, 3000.0, 15000.0, 10000.0, 1000.0, 2500.0, 7500.0, 6000.0 |
| Term | int64 | 0 | 0 | 3 | 36, 60, 12 |
| OpenRevolvingAccounts | int64 | 0 | 0 | 47 | 4, 3, 5, 6, 2, 7, 8, 1, 9, 0 |
| Recommendations | int64 | 0 | 0 | 16 | 0, 1, 2, 3, 4, 5, 9, 7, 6, 8 |

</details>

### Target distribution

| Default | count | pct |
|---|---|---|
| No | 61560 | 90.82 |
| Yes | 6223 | 9.18 |

### Numeric features

<details>
<summary>Show the table (43 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Term | 67783 | 38.1485 | 8.37644 | 12 | 60 |
| BorrowerAPR | 30996 | 0.256298 | 0.0834581 | 0.05927 | 0.35858 |
| BorrowerRate | 30996 | 0.223438 | 0.077853 | 0.0499 | 0.3304 |
| EstimatedEffectiveYield | 30996 | 0.205225 | 0.0721882 | 0.04 | 0.3057 |
| EstimatedLoss | 38704 | 0.0924411 | 0.0539102 | 0.0049 | 0.366 |
| EstimatedReturn | 30996 | 0.111736 | 0.0299128 | 0.0178 | 0.1755 |
| ProsperScore | 38704 | 6.35381 | 2.22431 | 1 | 10 |
| EmploymentStatusDuration | 60170 | 84.7522 | 87.4444 | 0 | 755 |
| IsBorrowerHomeowner | 67783 | 0.483159 | 0.49972 | 0 | 1 |
| CurrentlyInGroup | 67783 | 0.180635 | 0.384719 | 0 | 1 |
| CreditScoreRangeLower | 67193 | 677.462 | 77.841 | 0 | 880 |
| CurrentCreditLines | 60183 | 9.54846 | 5.57631 | 0 | 59 |
| OpenCreditLines | 60183 | 8.35616 | 4.98741 | 0 | 51 |
| TotalCreditLinespast7years | 67087 | 25.3816 | 14.109 | 2 | 136 |
| OpenRevolvingAccounts | 67783 | 6.15402 | 4.5218 | 0 | 51 |
| OpenRevolvingMonthlyPayment | 67783 | 339.202 | 452.961 | 0 | 14985 |
| InquiriesLast6Months | 67087 | 1.8435 | 2.93178 | 0 | 105 |
| TotalInquiries | 66628 | 6.48406 | 7.66452 | 0 | 379 |
| CurrentDelinquencies | 67087 | 0.818892 | 2.40272 | 0 | 83 |
| AmountDelinquent | 60165 | 1088.79 | 6801.83 | 0 | 444745 |
| DelinquenciesLast7Years | 66796 | 4.50373 | 10.5698 | 0 | 99 |
| PublicRecordsLast10Years | 67087 | 0.32118 | 0.764455 | 0 | 30 |
| PublicRecordsLast12Months | 60183 | 0.0221159 | 0.172826 | 0 | 7 |
| RevolvingCreditBalance | 60183 | 16226.3 | 34742.4 | 0 | 1.43567e+06 |
| BankcardUtilization | 60183 | 0.532633 | 0.343284 | 0 | 5.95 |
| AvailableBankcardCredit | 60243 | 10635.6 | 20707.3 | 0 | 646285 |
| TotalTrades | 60243 | 21.8752 | 12.293 | 0 | 126 |
| TradesNeverDelinquentShare | 60243 | 0.861414 | 0.166554 | 0 | 1 |
| TradesOpenedLast6Months | 60243 | 0.864466 | 1.19918 | 0 | 20 |
| DebtToIncomeRatio | 62266 | 0.284865 | 0.69471 | 0 | 10.01 |
| IncomeVerifiable | 67783 | 0.917619 | 0.274946 | 0 | 1 |
| StatedMonthlyIncome | 67783 | 5203.5 | 8602.89 | 0 | 1.75e+06 |
| TotalProsperLoans | 53916 | 0.357723 | 0.684558 | 0 | 7 |
| TotalProsperPaymentsBilled | 53916 | 5.80588 | 13.143 | 0 | 120 |
| OnTimeProsperPayments | 53916 | 5.62672 | 12.7759 | 0 | 110 |
| ProsperPaymentsLessThanOneMonthLate | 53916 | 0.163736 | 1.26039 | 0 | 42 |
| ProsperPaymentsOneMonthPlusLate | 53916 | 0.0153387 | 0.319519 | 0 | 21 |
| ProsperPrincipalBorrowed | 53916 | 1923.27 | 4547.13 | 0 | 72499 |
| ProsperPrincipalOutstanding | 53916 | 652.428 | 1993.31 | 0 | 22894.6 |
| ScorexChangeAtTimeOfListing | 14365 | -2.33992 | 51.2223 | -209 | 286 |
| LoanOriginalAmount | 67783 | 6609.41 | 5322.71 | 1000 | 25004 |
| MonthlyLoanPayment | 30996 | 262.643 | 163.525 | 43.25 | 2218.53 |
| Recommendations | 67783 | 0.0760958 | 0.415599 | 0 | 39 |

</details>

### Categorical features

<details>
<summary>Show the table (42 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| BorrowerState | 1 | CA | 8622 | 12.72 |
| BorrowerState | 2 | &lt;NA> | 5512 | 8.13 |
| BorrowerState | 3 | FL | 3954 | 5.83 |
| BorrowerState | 4 | IL | 3688 | 5.44 |
| BorrowerState | 5 | TX | 3510 | 5.18 |
| Default | 1 | No | 61560 | 90.82 |
| Default | 2 | Yes | 6223 | 9.18 |
| EmploymentStatus | 1 | Employed | 26680 | 39.36 |
| EmploymentStatus | 2 | Full-time | 25903 | 38.21 |
| EmploymentStatus | 3 | &lt;NA> | 7598 | 11.21 |
| EmploymentStatus | 4 | Self-employed | 3551 | 5.24 |
| EmploymentStatus | 5 | Other | 1451 | 2.14 |
| FirstRecordedCreditLine | 1 | &lt;NA> | 696 | 1.03 |
| FirstRecordedCreditLine | 2 | 1993-12-01 00:00:00 | 121 | 0.18 |
| FirstRecordedCreditLine | 3 | 1994-11-01 00:00:00 | 112 | 0.17 |
| FirstRecordedCreditLine | 4 | 1990-04-01 00:00:00 | 105 | 0.15 |
| FirstRecordedCreditLine | 5 | 1995-03-01 00:00:00 | 103 | 0.15 |
| IncomeRange | 1 | $25,000-49,999 | 20264 | 29.9 |
| IncomeRange | 2 | $50,000-74,999 | 16211 | 23.92 |
| IncomeRange | 3 | &lt;NA> | 8466 | 12.49 |
| IncomeRange | 4 | $75,000-99,999 | 8374 | 12.35 |
| IncomeRange | 5 | $100,000+ | 8263 | 12.19 |
| ListingCategory | 1 | Debt Consolidation | 23600 | 34.82 |
| ListingCategory | 2 | &lt;NA> | 16954 | 25.01 |
| ListingCategory | 3 | Other | 7681 | 11.33 |
| ListingCategory | 4 | Business | 5549 | 8.19 |
| ListingCategory | 5 | Home Improvement | 4778 | 7.05 |
| ListingCreationDate | 1 | 2012-10-20 12:21:46.333000 | 2 | 0 |
| ListingCreationDate | 2 | 2011-10-22 21:43:23.667000 | 1 | 0 |
| ListingCreationDate | 3 | 2011-10-22 21:05:35.490000 | 1 | 0 |
| ListingCreationDate | 4 | 2011-10-22 20:53:24.993000 | 1 | 0 |
| ListingCreationDate | 5 | 2011-10-22 20:03:14.770000 | 1 | 0 |
| Occupation | 1 | Other | 17699 | 26.11 |
| Occupation | 2 | Professional | 8048 | 11.87 |
| Occupation | 3 | Computer Programmer | 2949 | 4.35 |
| Occupation | 4 | Administrative Assistant | 2457 | 3.62 |
| Occupation | 5 | Executive | 2346 | 3.46 |
| ProsperRating | 1 | &lt;NA> | 29079 | 42.9 |
| ProsperRating | 2 | D | 8215 | 12.12 |
| ProsperRating | 3 | HR | 5894 | 8.7 |
| ProsperRating | 4 | C | 5851 | 8.63 |
| ProsperRating | 5 | A | 5718 | 8.44 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
