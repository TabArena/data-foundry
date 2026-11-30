---
report_format: data-foundry-report-v2
unique_name: prosper_loan_data
container_format: 2
checksum: v2:c0d249b7ee9f8fa73b44ee2d0a07495411747d2590fdbcdc5724eb02cd070618
build: null
build_stale: false
raw_files:
  prosperLoanData.csv: 71c1c1931f65bc4d2e3a8f3603d865e074e327b2271590f3a06829197b9cce0f
data:
  n_rows: 30996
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
    defaults per window, and nine

    months reach the 9 splits an IID split of the data would get while every window
    trains on at least half the

    loans (April 2012: 50.7%). Quarters would give three windows (April-June, July-September
    and October-December

    2012). The test months are the last nine of 2012, the newest data with a full
    12-month outcome, and April to

    December 2012 are the only months whose training side holds at least half the
    loans (March 2012: 46.8%).


    The default rate falls from 7.2-7.9% (April-August 2012) to 5.4-6.1% (September-December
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


    No gap, an application of SPLIT-10''s fixed-horizon clause: a loan''s outcome
    is known 12 months after it

    originates, so a refit at a window''s start would not yet know the outcomes of
    loans listed in the year before,

    but the fixed horizon selects no loan by its outcome and the newest labels add
    little. LightGBM (300 trees, 10

    seeds) trained per window on as many earlier loans as had a known outcome at the
    window''s start (1,575 to

    9,576): the newest loans score +0.0068 ROC AUC over the known-outcome loans on
    average over the nine months

    (95% CI -0.008 to +0.021, paired bootstrap over test rows), random earlier loans
    +0.003 and recency alone

    +0.004; only October 2012 has an interval above 0. The shipped training sides
    score +0.027 over the

    known-outcome loans alone, which is training size. A 12-month gap would leave
    6.7-32.5% of the rows for

    training, under SPLIT-14''s floor. Two measured facts set this apart from bondora_p2p_loan_default,
    which has

    a gap: a Prosper borrower whose loan defaulted takes no new loan (6 earlier defaults
    among the test months''

    borrowers, all removed by the `MemberKey` filter), and the history is one rate
    regime (2011-2012, a monthly

    default rate of 5.4-9.5%).


    Repeat borrowers (SPLIT-9): each training side leaves out the loans of borrowers
    (`MemberKey`) who take a loan

    in the test month: the release has an exact borrower id, and the filter costs
    286 to 468 training loans

    (1.2-1.9%). The link is weak here: 274 to

    447 test loans per month have an earlier loan of their borrower in training, but
    only 6 of those earlier loans

    defaulted within 12 months; test loans after a repaid or running earlier loan
    default at 4.9-8.6%, those

    without one at 5.3-8.2%. The borrower''s Prosper history at listing is a feature
    (`TotalProsperLoans` and six

    more).'
  n_train:
    min: 15710
    max: 29668
  n_test:
    min: 1017
    max: 1920
bundle_checks:
  ok: true
  errors: []
  warnings:
  - dataset_pure_feature_value
  - meta_license_unknown
  infos:
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# prosper_loan_data

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `Default`, scored with `roc_auc` on temporal splits by `ListingCreationDate`. 30,996 rows and 51 features. Source: Other (2014).

Not built yet. The current definition gives checksum `v2:c0d249b7ee9f8fa73b44ee2d0a07495411747d2590fdbcdc5724eb02cd070618`.

## In brief

**Question.** Will a Prosper loan be charged off within its first year?

**Use case.** When a borrower posts a loan listing on Prosper, an investor decides whether to fund it at the rate Prosper set, from the borrower's credit profile, the loan's terms and Prosper's own rating and loss estimate.

**One row.** One loan listed on Prosper, a US peer-to-peer lending marketplace, in 2011 or 2012 and funded (30,996 loans of 12, 36 or 60 months).

**Predicted.** Whether Prosper charged the loan off or marked it defaulted within its first 12 monthly payment cycles (7.2%).

**Known at prediction time.** The borrower's credit-bureau profile from the latest credit pull before the loan funded (credit score band, credit lines, inquiries, delinquencies, utilisation, debt-to-income ratio), stated income and employment, home ownership, state, occupation, earlier Prosper loans; the amount requested, the term, purpose and rate; and Prosper's rating, score and estimated loss and return.

**What the test data stands for.** The last nine months of 2012 are test months, each trained on all loans listed before it except those of borrowers who take a loan in that month.

**Our changes to the source.** We predict a default within 12 months instead of the final status, which half the loans had not reached at the snapshot; we keep the listings of 2011 and 2012, drop every field recorded after the listing, and use the amount requested instead of the amount funded.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what an investor sees on the listing, but a loan can still default after its first year (the final status is censored for most loans), only funded listings are in the data, and the training side holds outcomes of loans listed in the 12 months before each test month, which a model refit then would not yet have.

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
| rows x columns | 30,996 x 52 |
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

The first 5 of 30,996 rows of the final frame (the oldest rows: the frame is sorted by `ListingCreationDate`); 12 of 52 columns, the target first. Cells are cut at 40 characters.

| Default | ListingCreationDate | Term | BorrowerAPR | BorrowerRate | EstimatedEffectiveYield | EstimatedLoss | EstimatedReturn | ProsperRating | ProsperScore | ListingCategory | BorrowerState |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 2011-01-01 08:10:08.633000 | 60 | 0.11219 | 0.11 | 0.0999 | 0.0155 | 0.0844 | AA | 10 | Debt Consolidation | TX |
| No | 2011-01-01 09:58:37.277000 | 36 | 0.20321 | 0.1699 | 0.1563 | 0.077 | 0.0793 | C | 6 | Debt Consolidation | MA |
| No | 2011-01-01 12:46:20.677000 | 60 | 0.09766 | 0.0955 | 0.0854 | 0.0155 | 0.0699 | AA | 10 | Debt Consolidation | CA |
| No | 2011-01-01 12:53:35.060000 | 36 | 0.15549 | 0.134 | 0.1219 | 0.0495 | 0.0724 | B | 8 | Debt Consolidation | GA |
| No | 2011-01-01 13:49:52.177000 | 36 | 0.0799 | 0.0765 | 0.0665 | 0.013 | 0.0535 | AA | 10 | Debt Consolidation | CA |

## Curation notes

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

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 month, walking back from the newest data, newest first; train is all earlier data. Each train side keeps no row of an entity of `MemberKey` that its window tests. The test windows by `ListingCreationDate`, as listed: 2012-12-01 to 2012-12-31 (1,017 test, 29,668 train rows); 2012-11-01 to 2012-11-30 (1,455 test, 28,220 train rows); 2012-10-01 to 2012-10-31 (1,799 test, 26,275 train rows); 2012-09-01 to 2012-09-30 (1,820 test, 24,456 train rows); 2012-08-01 to 2012-08-31 (1,920 test, 22,517 train rows); 2012-07-01 to 2012-07-31 (1,855 test, 20,781 train rows); 2012-06-01 to 2012-06-30 (1,853 test, 18,832 train rows); 2012-05-01 to 2012-05-31 (1,657 test, 17,294 train rows); 2012-04-01 to 2012-04-30 (1,624 test, 15,710 train rows).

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

9 repeat(s) x 1 fold(s) with seed 4267; train 15,710 to 29,668 rows, test 1,017 to 1,920 rows. Prediction horizon: 1 months.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 29668 | 1017 | 2011-01-01 08:10:08.633000 | 2012-11-30 21:51:42.883000 | 2012-12-01 01:45:33.830000 | 2012-12-31 23:23:52.907000 |
| 1 | 0 | 28220 | 1455 | 2011-01-01 08:10:08.633000 | 2012-10-31 22:49:05.703000 | 2012-11-01 04:43:06.620000 | 2012-11-30 21:51:42.883000 |
| 2 | 0 | 26275 | 1799 | 2011-01-01 08:10:08.633000 | 2012-09-30 22:02:39.303000 | 2012-10-01 04:46:58.593000 | 2012-10-31 22:49:05.703000 |
| 3 | 0 | 24456 | 1820 | 2011-01-01 08:10:08.633000 | 2012-08-31 23:30:00.360000 | 2012-09-01 01:34:38.370000 | 2012-09-30 22:02:39.303000 |
| 4 | 0 | 22517 | 1920 | 2011-01-01 08:10:08.633000 | 2012-07-31 22:49:27.423000 | 2012-08-01 03:18:27.503000 | 2012-08-31 23:30:00.360000 |
| 5 | 0 | 20781 | 1855 | 2011-01-01 08:10:08.633000 | 2012-06-30 23:01:22.450000 | 2012-07-01 01:02:04.153000 | 2012-07-31 22:49:27.423000 |
| 6 | 0 | 18832 | 1853 | 2011-01-01 08:10:08.633000 | 2012-05-31 23:16:49.930000 | 2012-06-01 00:46:06.070000 | 2012-06-30 23:01:22.450000 |
| 7 | 0 | 17294 | 1657 | 2011-01-01 08:10:08.633000 | 2012-04-30 23:05:13.210000 | 2012-05-01 04:26:04.360000 | 2012-05-31 23:16:49.930000 |
| 8 | 0 | 15710 | 1624 | 2011-01-01 08:10:08.633000 | 2012-03-31 21:53:28.733000 | 2012-04-01 05:39:26.773000 | 2012-04-30 23:05:13.210000 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows prosper_loan_data`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2012 | 1017 | 0.957 | Yes 5.4% (about 55) | Yes 7.2% (about 2,130) | 1.623 | EstimatedReturn (1.62), EstimatedEffectiveYield (1.59), EstimatedLoss (0.21) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 1 | Nov 2012 | 1455 | 0.91 | Yes 5.9% (about 86) | Yes 7.5% (about 2,116) | 1.757 | EstimatedEffectiveYield (1.76), EstimatedReturn (1.73), BorrowerAPR (0.62) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 2 | Oct 2012 | 1799 | 0.848 | Yes 6.1% (about 110) | Yes 7.5% (about 1,971) | 0.672 | EstimatedReturn (0.67), EstimatedEffectiveYield (0.54), BorrowerAPR (0.45) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 3 | Sep 2012 | 1820 | 0.789 | Yes 5.8% (about 106) | Yes 7.7% (about 1,884) | 0.392 | BorrowerAPR (0.39), EstimatedLoss (0.24), EstimatedReturn (0.23) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 4 | Aug 2012 | 1920 | 0.726 | Yes 7.4% (about 143) | Yes 7.6% (about 1,716) | 0.476 | EstimatedEffectiveYield (0.48), BorrowerAPR (0.39), BorrowerRate (0.28) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 5 | Jul 2012 | 1855 | 0.67 | Yes 7.2% (about 134) | Yes 7.6% (about 1,581) | 0.398 | BorrowerAPR (0.40), EstimatedEffectiveYield (0.32), BorrowerRate (0.28) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 6 | Jun 2012 | 1853 | 0.608 | Yes 7.9% (about 146) | Yes 7.7% (about 1,446) | 0.938 | BorrowerAPR (0.94), EstimatedEffectiveYield (0.33), EstimatedReturn (0.31) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 7 | May 2012 | 1657 | 0.558 | Yes 6.8% (about 112) | Yes 7.7% (about 1,332) | 0.882 | EstimatedLoss (0.88), EstimatedReturn (0.61), BorrowerAPR (0.39) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |
| 8 | Apr 2012 | 1624 | 0.507 | Yes 7.7% (about 125) | Yes 7.7% (about 1,208) | 1.205 | EstimatedLoss (1.21), EstimatedReturn (0.49), EstimatedEffectiveYield (0.44) | 4: PublicRecordsLast12Months, ProsperPaymentsLessThanOneMonthLate, ProsperPayme… | 0 |

## Bundle checks

0 error(s), 2 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `dataset_pure_feature_value`: 1 feature value(s) determine the class on their own: ProsperScore = 10.0: 1,437 rows, 99.5% Default=No (overall 92.8%, ListingCreationDate 2011-01-01 08:10:08.633000-2012-12-31 16:37:15.027000). (hint: Often a leak: a column derived from the outcome or recorded after it. Check the column's documentation; drop it if so, otherwise accept the warning with the reason.)
- **warning** `meta_license_unknown`: The license is None (unknown or missing) for ['Other publication', "Udacity's course file prosperLoanData.csv (113,937 loans x 81 columns)"]. (hint: Record the license if one exists — downstream users need it to redistribute the data.)
- **info** `splits_feature_rare_rate_shift`: 3 feature(s) mostly one value whose other values become much rarer or more common in a test window: `CurrentlyInGroup` (r1f0 3.45% of the train rows other than False, 1.51% of the test rows); `Recommendations` (r1f0 1.84% of the train rows other than 0.0, 0.69% of the test rows); `PublicRecordsLast12Months` (r5f0 1.38% of the train rows other than 0.0, 0.59% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (52 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| IsBorrowerHomeowner | bool | 0 | 0 | 2 | True, False |
| CurrentlyInGroup | bool | 0 | 0 | 2 | False, True |
| IncomeVerifiable | bool | 0 | 0 | 2 | True, False |
| IncomeRange | category | 500 | 1.61 | 6 | $25,000-49,999, $50,000-74,999, $100,000+, $75,000-99,999, $1-24,999, $0 |
| ProsperRating | category | 0 | 0 | 7 | D, C, HR, B, A, E, AA |
| ListingCategory | category | 0 | 0 | 19 | Debt Consolidation, Other, Home Improvement, Business, Auto, Household Expenses… |
| BorrowerState | category | 0 | 0 | 48 | CA, FL, NY, TX, IL, GA, OH, VA, PA, NC |
| Occupation | category | 0 | 0 | 66 | Other, Professional, Computer Programmer, Administrative Assistant, Executive, … |
| EmploymentStatus | category | 0 | 0 | 7 | Employed, Full-time, Self-employed, Other, Not employed, Retired, Part-time |
| Default | category | 0 | 0 | 2 | No, Yes |
| ListingCreationDate | datetime64\[ns\] | 0 | 0 | 30995 | 2012-10-20 12:21:46.333000, 2012-06-24 15:50:21.403000, 2012-06-24 15:30:44.793… |
| FirstRecordedCreditLine | datetime64\[ns\] | 0 | 0 | 8271 | 1993-12-01 00:00:00, 1994-11-01 00:00:00, 1995-03-01 00:00:00, 1994-03-01 00:00… |
| ScorexChangeAtTimeOfListing | float64 | 21687 | 69.97 | 349 | 3.0, -12.0, -30.0, -5.0, -10.0, -8.0, -13.0, 7.0, -11.0, 1.0 |
| DebtToIncomeRatio | float64 | 3397 | 10.96 | 218 | 0.18, 0.22, 0.14, 0.17, 0.16, 0.13, 0.15, 0.08, 0.11, 0.21 |
| EmploymentStatusDuration | float64 | 4 | 0.01 | 543 | 2.0, 6.0, 3.0, 7.0, 4.0, 5.0, 1.0, 8.0, 9.0, 10.0 |
| BorrowerAPR | float64 | 0 | 0 | 445 | 0.358, 0.3564, 0.3053, 0.2951, 0.1736, 0.2746, 0.2476, 0.2425, 0.3462, 0.1253 |
| BorrowerRate | float64 | 0 | 0 | 370 | 0.3177, 0.3199, 0.2699, 0.2599, 0.1449, 0.2489, 0.2199, 0.2099, 0.3099, 0.1799 |
| EstimatedEffectiveYield | float64 | 0 | 0 | 434 | 0.2896, 0.2957, 0.2534, 0.2437, 0.1326, 0.2799, 0.2917, 0.2861, 0.2332, 0.1904 |
| EstimatedLoss | float64 | 0 | 0 | 107 | 0.165, 0.147, 0.112, 0.089, 0.0595, 0.0565, 0.02, 0.119, 0.1625, 0.038 |
| EstimatedReturn | float64 | 0 | 0 | 447 | 0.1246, 0.1487, 0.1414, 0.1074, 0.115, 0.111, 0.1271, 0.1442, 0.1014, 0.1561 |
| ProsperScore | float64 | 0 | 0 | 10 | 8.0, 6.0, 7.0, 5.0, 4.0, 9.0, 3.0, 10.0, 2.0, 1.0 |
| CreditScoreRangeLower | float64 | 0 | 0 | 15 | 660.0, 680.0, 700.0, 720.0, 740.0, 640.0, 760.0, 780.0, 620.0, 800.0 |
| CurrentCreditLines | float64 | 0 | 0 | 48 | 7.0, 8.0, 6.0, 9.0, 5.0, 10.0, 11.0, 4.0, 12.0, 3.0 |
| OpenCreditLines | float64 | 0 | 0 | 45 | 7.0, 6.0, 5.0, 8.0, 9.0, 4.0, 10.0, 3.0, 11.0, 12.0 |
| TotalCreditLinespast7years | float64 | 0 | 0 | 103 | 25.0, 20.0, 22.0, 21.0, 19.0, 23.0, 17.0, 24.0, 18.0, 27.0 |
| OpenRevolvingMonthlyPayment | float64 | 0 | 0 | 2042 | 0.0, 25.0, 15.0, 50.0, 40.0, 65.0, 75.0, 60.0, 35.0, 70.0 |
| InquiriesLast6Months | float64 | 0 | 0 | 22 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| TotalInquiries | float64 | 0 | 0 | 45 | 2.0, 1.0, 3.0, 4.0, 5.0, 0.0, 6.0, 7.0, 8.0, 9.0 |
| CurrentDelinquencies | float64 | 0 | 0 | 23 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| AmountDelinquent | float64 | 0 | 0 | 3188 | 0.0, 25.0, 50.0, 100.0, 30.0, 15.0, 60.0, 75.0, 300.0, 65.0 |
| DelinquenciesLast7Years | float64 | 0 | 0 | 91 | 0.0, 1.0, 3.0, 2.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| PublicRecordsLast10Years | float64 | 0 | 0 | 12 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 11.0 |
| PublicRecordsLast12Months | float64 | 0 | 0 | 5 | 0.0, 1.0, 2.0, 3.0, 4.0 |
| RevolvingCreditBalance | float64 | 0 | 0 | 18266 | 0.0, 75.0, 59.0, 39.0, 521.0, 300.0, 100.0, 9.0, 200.0, 80.0 |
| BankcardUtilization | float64 | 0 | 0 | 137 | 0.0, 0.98, 0.99, 0.97, 0.95, 0.96, 0.94, 0.93, 0.92, 0.7 |
| AvailableBankcardCredit | float64 | 0 | 0 | 15375 | 0.0, 500.0, 300.0, 1000.0, 2000.0, 3000.0, 1500.0, 2500.0, 5000.0, 800.0 |
| TotalTrades | float64 | 0 | 0 | 96 | 16.0, 17.0, 18.0, 14.0, 19.0, 20.0, 15.0, 23.0, 21.0, 25.0 |
| TradesNeverDelinquentShare | float64 | 0 | 0 | 80 | 1.0, 0.96, 0.95, 0.9, 0.94, 0.88, 0.92, 0.93, 0.97, 0.8 |
| TradesOpenedLast6Months | float64 | 0 | 0 | 16 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0 |
| StatedMonthlyIncome | float64 | 0 | 0 | 4184 | 5000.0, 4166.6667, 3333.3333, 3750.0, 2500.0, 5416.6667, 6250.0, 6666.6667, 291… |
| TotalProsperLoans | float64 | 0 | 0 | 8 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0 |
| TotalProsperPaymentsBilled | float64 | 0 | 0 | 108 | 0.0, 9.0, 35.0, 6.0, 10.0, 11.0, 7.0, 12.0, 13.0, 8.0 |
| OnTimeProsperPayments | float64 | 0 | 0 | 104 | 0.0, 9.0, 6.0, 35.0, 10.0, 7.0, 11.0, 8.0, 12.0, 13.0 |
| ProsperPaymentsLessThanOneMonthLate | float64 | 0 | 0 | 37 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 9.0, 10.0 |
| ProsperPaymentsOneMonthPlusLate | float64 | 0 | 0 | 17 | 0.0, 1.0, 2.0, 3.0, 4.0, 7.0, 5.0, 6.0, 8.0, 19.0 |
| ProsperPrincipalBorrowed | float64 | 0 | 0 | 827 | 0.0, 4000.0, 5000.0, 3000.0, 2000.0, 10000.0, 7500.0, 15000.0, 7000.0, 1000.0 |
| ProsperPrincipalOutstanding | float64 | 0 | 0 | 5722 | 0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.09, 0.44, 0.06, 6233.29 |
| LoanOriginalAmount | float64 | 0 | 0 | 595 | 4000.0, 15000.0, 2000.0, 5000.0, 10000.0, 3000.0, 7500.0, 7000.0, 2500.0, 6000.0 |
| MonthlyLoanPayment | float64 | 0 | 0 | 6050 | 173.71, 174.2, 86.85, 130.28, 326.62, 136.98, 168.89, 87.1, 172.56, 108.57 |
| Term | int64 | 0 | 0 | 3 | 36, 60, 12 |
| OpenRevolvingAccounts | int64 | 0 | 0 | 40 | 4, 5, 3, 6, 2, 7, 8, 9, 1, 10 |
| Recommendations | int64 | 0 | 0 | 6 | 0, 1, 2, 3, 18, 5 |

</details>

### Target distribution

| Default | count | pct |
|---|---|---|
| No | 28770 | 92.82 |
| Yes | 2226 | 7.18 |

### Numeric features

<details>
<summary>Show the table (43 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Term | 30996 | 40.6783 | 11.8547 | 12 | 60 |
| BorrowerAPR | 30996 | 0.256298 | 0.0834581 | 0.05927 | 0.35858 |
| BorrowerRate | 30996 | 0.223438 | 0.077853 | 0.0499 | 0.3304 |
| EstimatedEffectiveYield | 30996 | 0.205225 | 0.0721882 | 0.04 | 0.3057 |
| EstimatedLoss | 30996 | 0.0934884 | 0.0495243 | 0.0049 | 0.203 |
| EstimatedReturn | 30996 | 0.111736 | 0.0299128 | 0.0178 | 0.1755 |
| ProsperScore | 30996 | 6.09998 | 2.19986 | 1 | 10 |
| EmploymentStatusDuration | 30992 | 96.286 | 93.1388 | 0 | 755 |
| IsBorrowerHomeowner | 30996 | 0.518002 | 0.499684 | 0 | 1 |
| CurrentlyInGroup | 30996 | 0.0335527 | 0.180078 | 0 | 1 |
| CreditScoreRangeLower | 30996 | 700.945 | 50.4633 | 600 | 880 |
| CurrentCreditLines | 30996 | 9.50236 | 5.40271 | 0 | 59 |
| OpenCreditLines | 30996 | 8.43228 | 4.87093 | 0 | 48 |
| TotalCreditLinespast7years | 30996 | 26.4801 | 13.7888 | 2 | 120 |
| OpenRevolvingAccounts | 30996 | 6.46354 | 4.35062 | 0 | 47 |
| OpenRevolvingMonthlyPayment | 30996 | 369.204 | 419.799 | 0 | 5770 |
| InquiriesLast6Months | 30996 | 1.13686 | 1.59015 | 0 | 27 |
| TotalInquiries | 30996 | 4.18396 | 3.84637 | 0 | 71 |
| CurrentDelinquencies | 30996 | 0.422119 | 1.24456 | 0 | 27 |
| AmountDelinquent | 30996 | 1220.06 | 7815.61 | 0 | 279970 |
| DelinquenciesLast7Years | 30996 | 3.91512 | 9.44325 | 0 | 99 |
| PublicRecordsLast10Years | 30996 | 0.280197 | 0.631932 | 0 | 12 |
| PublicRecordsLast12Months | 30996 | 0.0137437 | 0.132011 | 0 | 4 |
| RevolvingCreditBalance | 30996 | 16314.8 | 33016.8 | 0 | 879891 |
| BankcardUtilization | 30996 | 0.526207 | 0.32079 | 0 | 2.23 |
| AvailableBankcardCredit | 30996 | 10466.7 | 18420.3 | 0 | 498374 |
| TotalTrades | 30996 | 22.8 | 12.0784 | 1 | 118 |
| TradesNeverDelinquentShare | 30996 | 0.890244 | 0.128803 | 0.08 | 1 |
| TradesOpenedLast6Months | 30996 | 0.781907 | 1.07786 | 0 | 20 |
| DebtToIncomeRatio | 27599 | 0.259547 | 0.44124 | 0 | 10.01 |
| IncomeVerifiable | 30996 | 0.890631 | 0.312107 | 0 | 1 |
| StatedMonthlyIncome | 30996 | 5693.06 | 11784.7 | 0 | 1.75e+06 |
| TotalProsperLoans | 30996 | 0.428765 | 0.76838 | 0 | 7 |
| TotalProsperPaymentsBilled | 30996 | 7.16302 | 15.0963 | 0 | 120 |
| OnTimeProsperPayments | 30996 | 6.91521 | 14.6528 | 0 | 110 |
| ProsperPaymentsLessThanOneMonthLate | 30996 | 0.225836 | 1.54962 | 0 | 42 |
| ProsperPaymentsOneMonthPlusLate | 30996 | 0.0219706 | 0.390236 | 0 | 21 |
| ProsperPrincipalBorrowed | 30996 | 2342.98 | 5057.53 | 0 | 72499 |
| ProsperPrincipalOutstanding | 30996 | 786.027 | 2171.47 | 0 | 22894.6 |
| ScorexChangeAtTimeOfListing | 9309 | -11.9104 | 51.1462 | -209 | 286 |
| LoanOriginalAmount | 30996 | 7501.04 | 5216.71 | 2000 | 25004 |
| MonthlyLoanPayment | 30996 | 262.643 | 163.525 | 43.25 | 2218.53 |
| Recommendations | 30996 | 0.0212285 | 0.216442 | 0 | 18 |

</details>

### Categorical features

<details>
<summary>Show the table (42 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| BorrowerState | 1 | CA | 3643 | 11.75 |
| BorrowerState | 2 | FL | 2167 | 6.99 |
| BorrowerState | 3 | NY | 2110 | 6.81 |
| BorrowerState | 4 | TX | 1891 | 6.1 |
| BorrowerState | 5 | IL | 1583 | 5.11 |
| Default | 1 | No | 28770 | 92.82 |
| Default | 2 | Yes | 2226 | 7.18 |
| EmploymentStatus | 1 | Employed | 25049 | 80.81 |
| EmploymentStatus | 2 | Full-time | 2253 | 7.27 |
| EmploymentStatus | 3 | Self-employed | 1594 | 5.14 |
| EmploymentStatus | 4 | Other | 1409 | 4.55 |
| EmploymentStatus | 5 | Not employed | 500 | 1.61 |
| FirstRecordedCreditLine | 1 | 1993-12-01 00:00:00 | 76 | 0.25 |
| FirstRecordedCreditLine | 2 | 1994-11-01 00:00:00 | 65 | 0.21 |
| FirstRecordedCreditLine | 3 | 1995-03-01 00:00:00 | 58 | 0.19 |
| FirstRecordedCreditLine | 4 | 1994-03-01 00:00:00 | 46 | 0.15 |
| FirstRecordedCreditLine | 5 | 1995-11-01 00:00:00 | 45 | 0.15 |
| IncomeRange | 1 | $25,000-49,999 | 9718 | 31.35 |
| IncomeRange | 2 | $50,000-74,999 | 8516 | 27.47 |
| IncomeRange | 3 | $100,000+ | 5112 | 16.49 |
| IncomeRange | 4 | $75,000-99,999 | 4775 | 15.41 |
| IncomeRange | 5 | $1-24,999 | 2346 | 7.57 |
| ListingCategory | 1 | Debt Consolidation | 14850 | 47.91 |
| ListingCategory | 2 | Other | 4509 | 14.55 |
| ListingCategory | 3 | Home Improvement | 3414 | 11.01 |
| ListingCategory | 4 | Business | 2896 | 9.34 |
| ListingCategory | 5 | Auto | 1301 | 4.2 |
| ListingCreationDate | 1 | 2012-10-20 12:21:46.333000 | 2 | 0.01 |
| ListingCreationDate | 2 | 2012-06-24 15:50:21.403000 | 1 | 0 |
| ListingCreationDate | 3 | 2012-06-24 15:30:44.793000 | 1 | 0 |
| ListingCreationDate | 4 | 2012-06-24 15:13:32.383000 | 1 | 0 |
| ListingCreationDate | 5 | 2012-06-24 15:07:31.047000 | 1 | 0 |
| Occupation | 1 | Other | 8547 | 27.57 |
| Occupation | 2 | Professional | 3888 | 12.54 |
| Occupation | 3 | Computer Programmer | 1245 | 4.02 |
| Occupation | 4 | Administrative Assistant | 1192 | 3.85 |
| Occupation | 5 | Executive | 1192 | 3.85 |
| ProsperRating | 1 | D | 6518 | 21.03 |
| ProsperRating | 2 | C | 4857 | 15.67 |
| ProsperRating | 3 | HR | 4777 | 15.41 |
| ProsperRating | 4 | B | 4709 | 15.19 |
| ProsperRating | 5 | A | 4273 | 13.79 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
