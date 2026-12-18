---
report_format: data-foundry-report-v2
unique_name: bondora_p2p_loan_default
container_format: 2
checksum: v2:332d53c4209766c7915d7ede80e1ea6d037a0b2831598dd930dc483b41f77c18
build: null
build_stale: false
raw_files:
  bondora-p2p-loans.zip: 3243899a9915cd2ca38d625c2f22e073bdb05c3f313e015c0ebde5eb8d191187
data:
  n_rows: 300246
  n_features: 23
  dtypes:
    category: 9
    datetime64[ns]: 1
    float64: 11
    int64: 3
  n_test_dataset_rows: null
task:
  target: default_within_12_months
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: default_within_12_months
  time_on: LoanDate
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
  time_gap: 12
  time_gap_unit: months
  reason: 'A model scores each application when it arrives and is refit regularly
    on the loans whose first-year outcome

    is known. Bondora names no refit cadence and no test period, so the one-month
    window is our proposal for the

    curator''s sign-off (SPLIT-12): a month of loans (4,279 to 7,418 in the test windows)
    is a refit''s worth of applications.


    The 12-month gap removes the shortcut of SPLIT-9. The release has no borrower
    id, but a borrower''s next loan is

    linked on a rebuilt key (curation notes): a test loan whose earlier loan by the
    same borrower defaulted after

    the test loan was issued defaults at 89.3% to 98.8%, against 2.8% to 6.3% otherwise,
    and 849 to 1,229 uniquely

    matched test loans a window have that earlier loan inside the 12 months before
    the window. With the gap, an

    earlier loan trains only when its first-year label was final before the window
    starts. The gap is also the

    outcome window (SPLIT-10, the gap rules): a loan''s label is known 12 months after
    its issue, the same horizon

    for every loan, so the training sides are not selected by the outcome. What the
    unmatured labels add, ROC AUC

    of LightGBM at gap 12 (shipped) and gap 0 (both at the full training side, and
    gap 0 cut to the size of gap

    12 by dropping the oldest loans):


    | window | gap 12 | gap 0 | gap 0, equal size |

    |---|---|---|---|

    | Apr 2023 | 0.618 | 0.700 | 0.700 |

    | Oct 2022 | 0.726 | 0.761 | 0.764 |

    | Apr 2022 | 0.693 | 0.763 | 0.759 |

    | Dec 2021 | 0.635 | 0.725 | 0.726 |


    The +0.04 to +0.09 come from the newest labels, not from more rows, and those
    resolve inside or after the

    test month, where a refit at the window''s start could not hold them. Dropping
    every key-matched loan at gap

    0 moves the score by only -0.003 to -0.005 against an equal random drop, so a
    key filter (lending_club''s

    remedy) could not replace the gap.


    Nine windows, the count SPLIT-15 aims at (3 x 3 for about 200,000 training loans),
    every second month from

    December 2021 to April 2023: the newest whole month with a complete label, April
    2023, and eight more over two

    years and six calendar months (February, April, June, August, October, December).
    Each trains on at least half

    the loans (51.7% for December 2021 to 75.4% for April 2023); a window before December
    2021 would train on

    under half from August 2021 back, and the months before are the pandemic''s low
    lending (900 to 2,700 loans a

    month in April 2020 to March 2021). The loans of the 12 months before the newest
    window that fall in no window

    are in no split (33,559 loans, `splits_rows_unused`). Not tested: loans issued
    after April 2023, whose labels

    the file does not have, and the years before 2021, when Bondora lent mostly in
    Estonia and Spain.'
  n_train:
    min: 155214
    max: 226451
  n_test:
    min: 4279
    max: 7418
bundle_checks:
  ok: true
  errors: []
  warnings:
  - meta_license_unknown
  infos:
  - dataset_duplicate_rows
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# bondora_p2p_loan_default

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `default_within_12_months`, scored with `roc_auc` on temporal splits by `LoanDate`. 300,246 rows and 23 features. Source: Other (2024).

Not built yet. The current definition gives checksum `v2:332d53c4209766c7915d7ede80e1ea6d037a0b2831598dd930dc483b41f77c18`.

## In brief

**Question.** Will a Bondora consumer loan default within 12 months of being issued?

**Use case.** When a loan application reaches Bondora, a peer-to-peer lender in Estonia, Finland, Spain and the Netherlands, a model scores the borrower's risk of default in the first year, before the platform sets its own rating and interest rate and lists the loan for investors.

**One row.** One loan issued by Bondora between February 2009 and April 2023 (300,246 loans).

**Predicted.** Whether the loan went into default, the state in which Bondora starts collection, within 12 months of its issue date (20.6% of the loans; 9.8% to 15.3% in the test months).

**Known at prediction time.** The borrower's age, country, language, education, employment length, home ownership, total income and monthly liabilities, local credit-bureau scores, earlier Bondora loans and repayments; the applied amount and term, and the hour and weekday the application was signed.

**What the test data stands for.** Nine months, every second month from December 2021 to April 2023, are test windows; each trains on the loans issued at least 12 months before the window starts, whose first-year outcome was known by then.

**Our changes to the source.** We build the 12-month default label from the default date, keep the loans whose first year had passed at the export, and leave out Bondora's rating, default probability and interest rate, the borrower's sex and every field recorded after the loan was issued.

> **Use case fit: direct (the rows, features and split mirror the use case).** In the test years investors chose only 3-8% of the funding, so the decision is the platform's own scorecard before its rating, and each window is scored with outcomes known when it starts. Its inputs are thinner than Bondora's: no bureau field for Spanish and Dutch loans, two totals for affordability, and Bondora's own probability of default scores higher in every window tested.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/bondora_p2p_loan_default.md`](../../../../curation/records/bondora_p2p_loan_default.md)
- The original source: <https://www.bondora.com/en/public-reports>
- A copy (Bondora P2P Loans (LoanData.csv), uploaded 2025-09-12): <https://www.kaggle.com/datasets/marcobeyer/bondora-p2p-loans>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/bondora_p2p_loan_default/`. To get them:

```text
Bondora (now Go & Grow) published LoanData.csv, every loan with 112 fields documented as the API model
PublicDatasetItem, on its Public Reports page; the page and the API documentation are offline (2026-11-30), and
the page that replaced it (https://www.goandgrow.eu/public-statistics) offers only a 30-column file. We read the
copy uploaded to Kaggle in September 2025 (97 of the fields, loans to 2024-08-22).

kaggle datasets download marcobeyer/bondora-p2p-loans
mkdir -p local-data-warehouse/bondora_p2p_loan_default && mv bondora-p2p-loans.zip local-data-warehouse/bondora_p2p_loan_default/
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `bondora-p2p-loans.zip` | Bondora P2P Loans (LoanData.csv), uploaded 2025-09-12 | 66,836,596 |  | `3243899a9915cd2c` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/bondora_p2p_loan_default   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/bondora_p2p_loan_default   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.bondora.com/en/public-reports |
| year | 2024 |
| domain | finance |
| license |  |
| data_tags | Non-IID, Temporal |
| reference | bondora2024loandataset |
| copy: Bondora P2P Loans (LoanData.csv), uploaded 2025-09-12 | Kaggle (2025): https://www.kaggle.com/datasets/marcobeyer/bondora-p2p-loans; license: CC0: Public Domain |
| rows x columns | 300,246 x 24 |
| task.target | default_within_12_months |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | default_within_12_months |
| task.time_on | LoanDate |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | No competition or fixed task: Bondora publishes the loans and its own probability of default, with no evaluation. The papers on the data (abstracts read) report AUC beside other criteria (Lyocsa et al. 2022, Financial Innovation: default against profit scoring; Liu et al. 2024, Finance Research Letters), none fixing a threshold or costs (MET-5, MET-6). roc_auc is the binary fallback. |

<details>
<summary>Feature types: 8 categorical, 1 ordinal, 0 string, 1 datetime</summary>

- categorical (8): `NewCreditCustomer`, `LanguageCode`, `Country`, `Education`, `EmploymentDurationCurrentEmployer`, `HomeOwnershipType`, `CreditScoreFiAsiakasTietoRiskGrade`, `default_within_12_months`
- ordinal (1): `CreditScoreEeMini (Active payment problems < Payment problems finished <6 months ago < Payment problems finished 6-12 months ago < Payment problems finished 12-24 months ago < Payment problems finished 24-36 months ago < No previous payment problems)`
- string (0): none
- datetime (1): `LoanDate (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{bondora2024loandataset,
  title = {Bondora Loan Dataset (LoanData.csv), Public Reports},
  author = {{Bondora AS}},
  year = {2024},
  howpublished = {\url{https://www.bondora.com/en/public-reports}},
  note = {Export of 2024, loans issued 2009-02-28 to 2024-08-22}
}
```

</details>

## Sample rows

The first 5 of 300,246 rows of the final frame (the oldest rows: the frame is sorted by `LoanDate`); 12 of 24 columns, the target first. Cells are cut at 40 characters.

| default_within_12_months | NewCreditCustomer | LoanDate | ApplicationSignedHour | ApplicationSignedWeekday | LanguageCode | Age | Country | AppliedAmount | LoanDuration | Education | EmploymentDurationCurrentEmployer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | True | 2009-02-28 00:00:00 | 18 | 7 | Estonian | 38 | EE | 639.116 | 12 | Secondary education | 1 to 5 years |
| No | True | 2009-03-01 00:00:00 | 12 | 5 | Estonian | 30 | EE | 447.382 | 6 | Secondary education | nan |
| No | True | 2009-03-03 00:00:00 | 17 | 7 | Estonian | 19 | EE | 958.675 | 24 | Primary or basic education | UpTo1Year |
| No | True | 2009-03-03 00:00:00 | 18 | 7 | Estonian | 55 | EE | 958.675 | 24 | Vocational education | MoreThan5Years |
| No | True | 2009-03-03 00:00:00 | 11 | 2 | Estonian | 34 | EE | 127.823 | 1 | Primary or basic education | 1 to 5 years |

## Curation notes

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

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 month, starting at 2023-04-01, 2023-02-01, 2022-12-01, 2022-10-01, 2022-08-01, 2022-06-01, 2022-04-01, 2022-02-01, 2021-12-01, newest first; train is all earlier data up to a gap of 12 months. The test windows by `LoanDate`, as listed: 2023-04-01 to 2023-04-30 (7,418 test, 226,451 train rows); 2023-02-01 to 2023-02-28 (6,621 test, 214,382 train rows); 2022-12-01 to 2022-12-31 (5,792 test, 202,628 train rows); 2022-10-01 to 2022-10-31 (4,962 test, 189,647 train rows); 2022-08-01 to 2022-08-31 (4,408 test, 181,056 train rows); 2022-06-01 to 2022-06-30 (4,279 test, 172,232 train rows); 2022-04-01 to 2022-04-30 (6,756 test, 164,959 train rows); 2022-02-01 to 2022-02-28 (5,736 test, 159,862 train rows); 2021-12-01 to 2021-12-31 (6,249 test, 155,214 train rows).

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

9 repeat(s) x 1 fold(s) with seed 4267; train 155,214 to 226,451 rows, test 4,279 to 7,418 rows. Prediction horizon: 1 months. Gap between train and test: 12 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 226451 | 7418 | 2009-02-28 00:00:00 | 2022-03-31 00:00:00 | 2023-04-01 00:00:00 | 2023-04-30 00:00:00 |
| 1 | 0 | 214382 | 6621 | 2009-02-28 00:00:00 | 2022-01-31 00:00:00 | 2023-02-01 00:00:00 | 2023-02-28 00:00:00 |
| 2 | 0 | 202628 | 5792 | 2009-02-28 00:00:00 | 2021-11-30 00:00:00 | 2022-12-01 00:00:00 | 2022-12-31 00:00:00 |
| 3 | 0 | 189647 | 4962 | 2009-02-28 00:00:00 | 2021-09-30 00:00:00 | 2022-10-01 00:00:00 | 2022-10-31 00:00:00 |
| 4 | 0 | 181056 | 4408 | 2009-02-28 00:00:00 | 2021-07-31 00:00:00 | 2022-08-01 00:00:00 | 2022-08-31 00:00:00 |
| 5 | 0 | 172232 | 4279 | 2009-02-28 00:00:00 | 2021-05-31 00:00:00 | 2022-06-01 00:00:00 | 2022-06-30 00:00:00 |
| 6 | 0 | 164959 | 6756 | 2009-02-28 00:00:00 | 2021-03-31 00:00:00 | 2022-04-01 00:00:00 | 2022-04-30 00:00:00 |
| 7 | 0 | 159862 | 5736 | 2009-02-28 00:00:00 | 2021-01-31 00:00:00 | 2022-02-01 00:00:00 | 2022-02-28 00:00:00 |
| 8 | 0 | 155214 | 6249 | 2009-02-28 00:00:00 | 2020-11-30 00:00:00 | 2021-12-01 00:00:00 | 2021-12-31 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows bondora_p2p_loan_default`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Apr 2023 | 7418 | 0.754 | Yes 13.0% (about 964) | Yes 22.9% (about 51,959) | 1.987 | AppliedAmount (1.99), Country (1.17), LanguageCode (1.16) | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0.031 |
| 1 | Feb 2023 | 6621 | 0.714 | Yes 15.3% (about 1,013) | Yes 23.6% (about 50,605) | 1.433 | AppliedAmount (1.43), CreditScoreFiAsiakasTietoRiskGrade (1.11), LanguageCode (… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0.0109 |
| 2 | Dec 2022 | 5792 | 0.675 | Yes 14.5% (about 838) | Yes 23.9% (about 48,448) | 1.392 | AppliedAmount (1.39), CreditScoreFiAsiakasTietoRiskGrade (0.75), IncomeTotal (0… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0 |
| 3 | Oct 2022 | 4962 | 0.632 | Yes 15.2% (about 756) | Yes 24.4% (about 46,264) | 1.685 | AppliedAmount (1.69), LoanDuration (0.65), IncomeTotal (0.63) | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0.0371 |
| 4 | Aug 2022 | 4408 | 0.603 | Yes 13.9% (about 612) | Yes 25.4% (about 46,043) | 2.079 | AppliedAmount (2.08), CreditScoreFiAsiakasTietoRiskGrade (0.68), LoanDuration (… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0 |
| 5 | Jun 2022 | 4279 | 0.574 | Yes 12.4% (about 531) | Yes 26.3% (about 45,288) | 1.851 | AppliedAmount (1.85), LoanDuration (0.72), CreditScoreFiAsiakasTietoRiskGrade (… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0 |
| 6 | Apr 2022 | 6756 | 0.549 | Yes 14.0% (about 947) | Yes 27.2% (about 44,869) | 1.669 | AppliedAmount (1.67), CreditScoreFiAsiakasTietoRiskGrade (0.86), LoanDuration (… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0 |
| 7 | Feb 2022 | 5736 | 0.532 | Yes 11.8% (about 677) | Yes 27.2% (about 43,466) | 1.538 | AppliedAmount (1.54), CreditScoreFiAsiakasTietoRiskGrade (0.95), LanguageCode (… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0 |
| 8 | Dec 2021 | 6249 | 0.517 | Yes 9.8% (about 612) | Yes 27.8% (about 43,181) | 1.602 | AppliedAmount (1.60), CreditScoreFiAsiakasTietoRiskGrade (0.86), LanguageCode (… | 2: PreviousEarlyRepaymentsCountBeforeLoan, PreviousEarlyRepaymentsBeforeLoan | 0 |

## Bundle checks

0 error(s), 1 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **warning** `meta_license_unknown`: The license is None (unknown or missing) for ['Other publication']. (hint: Record the license if one exists — downstream users need it to redistribute the data.)
- **info** `dataset_duplicate_rows`: 2 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `splits_rows_unused`: 33,559 row(s) (11.2%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `PreviousEarlyRepaymentsCountBeforeLoan` (r0f0 4.08% of the train rows other than 0.0, 1.69% of the test rows); `PreviousEarlyRepaymentsBeforeLoan` (r0f0 3.29% of the train rows other than 0.0, 1.42% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (24 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| CreditScoreFiAsiakasTietoRiskGrade | category | 187877 | 62.57 | 13 | 3, 4, 5, 2, Low risk, 6, 1, Very low risk, Average risk, 7 |
| CreditScoreEeMini | category | 150125 | 50 | 6 | No previous payment problems, Payment problems finished 24-36 months ago, Payme… |
| EmploymentDurationCurrentEmployer | category | 4213 | 1.4 | 6 | MoreThan5Years, 1 to 5 years, UpTo1Year, Retiree, Other, TrialPeriod |
| Education | category | 3700 | 1.23 | 4 | Secondary education, Vocational education, Higher education, Primary or basic e… |
| HomeOwnershipType | category | 1660 | 0.55 | 11 | Owner, Tenant, pre-furnished property, Living with parents, Mortgage, Other, Te… |
| NewCreditCustomer | category | 0 | 0 | 2 | True, False |
| LanguageCode | category | 0 | 0 | 15 | Estonian, Finnish, Russian, Spanish, English, 19, Slovakian, 22, German, 8 |
| Country | category | 0 | 0 | 5 | EE, FI, ES, NL, SK |
| default_within_12_months | category | 0 | 0 | 2 | No, Yes |
| LoanDate | datetime64\[ns\] | 0 | 0 | 4691 | 2023-04-28 00:00:00, 2019-10-15 00:00:00, 2023-02-23 00:00:00, 2023-03-17 00:00… |
| PreviousRepaymentsBeforeLoan | float64 | 8579 | 2.86 | 91473 | 0.0, 724.48, 4153.46, 204.04, 194.82, 187.9, 519.39, 518.43, 518.14, 200.58 |
| PreviousEarlyRepaymentsBeforeLoan | float64 | 2187 | 0.73 | 699 | 0.0, 500.0, 3000.0, 1000.0, 530.0, 2000.0, 1500.0, 531.0, 2500.0, 5000.0 |
| ExistingLiabilities | float64 | 665 | 0.22 | 39 | 1.0, 0.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| LiabilitiesTotal | float64 | 665 | 0.22 | 76958 | 0.0, 250.0, 200.0, 300.0, 100.0, 350.0, 500.0, 400.0, 150.0, 600.0 |
| Age | float64 | 53 | 0.02 | 59 | 34.0, 33.0, 32.0, 31.0, 35.0, 30.0, 37.0, 38.0, 36.0, 29.0 |
| MonthlyPaymentDay | float64 | 31 | 0.01 | 31 | 13.0, 18.0, 3.0, 1.0, 10.0, 8.0, 15.0, 4.0, 11.0, 5.0 |
| AppliedAmount | float64 | 0 | 0 | 2310 | 4150.0, 530.0, 531.0, 2126.0, 518.0, 4146.0, 2125.0, 4253.0, 4250.0, 3189.0 |
| IncomeTotal | float64 | 0 | 0 | 6030 | 1200.0, 1000.0, 1500.0, 2000.0, 2500.0, 1300.0, 1100.0, 1800.0, 800.0, 1400.0 |
| NoOfPreviousLoansBeforeLoan | float64 | 12 | 0 | 75 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| AmountOfPreviousLoansBeforeLoan | float64 | 12 | 0 | 19886 | 0.0, 4150.0, 531.0, 530.0, 518.0, 2125.0, 8300.0, 4250.0, 2126.0, 4253.0 |
| PreviousEarlyRepaymentsCountBeforeLoan | float64 | 12 | 0 | 13 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 6.0, 8.0, 9.0 |
| ApplicationSignedHour | int64 | 0 | 0 | 24 | 10, 11, 12, 13, 14, 15, 16, 9, 17, 18 |
| ApplicationSignedWeekday | int64 | 0 | 0 | 7 | 3, 2, 5, 4, 6, 7, 1 |
| LoanDuration | int64 | 0 | 0 | 59 | 60, 36, 48, 24, 12, 18, 6, 30, 9, 3 |

</details>

### Target distribution

| default_within_12_months | count | pct |
|---|---|---|
| No | 238499 | 79.43 |
| Yes | 61747 | 20.57 |

### Numeric features

<details>
<summary>Show the table (14 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| ApplicationSignedHour | 300246 | 13.3474 | 4.98453 | 0 | 23 |
| ApplicationSignedWeekday | 300246 | 3.96127 | 1.79094 | 1 | 7 |
| Age | 300193 | 40.284 | 12.2516 | 18 | 77 |
| AppliedAmount | 300246 | 2729.87 | 2187.51 | 10 | 15948 |
| LoanDuration | 300246 | 49.64 | 17.5906 | 1 | 120 |
| IncomeTotal | 300246 | 1970.53 | 10474.5 | 0 | 1.01202e+06 |
| ExistingLiabilities | 299581 | 2.64162 | 2.93634 | 0 | 40 |
| LiabilitiesTotal | 299581 | 421.457 | 22696.5 | 0 | 1.24e+07 |
| MonthlyPaymentDay | 300215 | 11.3736 | 7.10247 | 1 | 31 |
| NoOfPreviousLoansBeforeLoan | 300234 | 1.67816 | 2.70931 | 0 | 74 |
| AmountOfPreviousLoansBeforeLoan | 300234 | 3532.95 | 5377.37 | 0 | 119983 |
| PreviousRepaymentsBeforeLoan | 291667 | 713.774 | 1632.21 | 0 | 34077.4 |
| PreviousEarlyRepaymentsCountBeforeLoan | 300234 | 0.0473997 | 0.299007 | 0 | 13 |
| PreviousEarlyRepaymentsBeforeLoan | 298059 | 90.5942 | 833.701 | 0 | 48100 |

</details>

### Categorical features

<details>
<summary>Show the table (44 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Country | 1 | EE | 155939 | 51.94 |
| Country | 2 | FI | 112497 | 37.47 |
| Country | 3 | ES | 30829 | 10.27 |
| Country | 4 | NL | 685 | 0.23 |
| Country | 5 | SK | 296 | 0.1 |
| CreditScoreEeMini | 1 | &lt;NA> | 150125 | 50 |
| CreditScoreEeMini | 2 | No previous payment problems | 109990 | 36.63 |
| CreditScoreEeMini | 3 | Payment problems finished 24-36 months ago | 13434 | 4.47 |
| CreditScoreEeMini | 4 | Payment problems finished 12-24 months ago | 12915 | 4.3 |
| CreditScoreEeMini | 5 | Payment problems finished &lt;6 months ago | 7110 | 2.37 |
| CreditScoreFiAsiakasTietoRiskGrade | 1 | &lt;NA> | 187877 | 62.57 |
| CreditScoreFiAsiakasTietoRiskGrade | 2 | 3 | 38905 | 12.96 |
| CreditScoreFiAsiakasTietoRiskGrade | 3 | 4 | 31804 | 10.59 |
| CreditScoreFiAsiakasTietoRiskGrade | 4 | 5 | 21232 | 7.07 |
| CreditScoreFiAsiakasTietoRiskGrade | 5 | 2 | 9348 | 3.11 |
| Education | 1 | Secondary education | 95653 | 31.86 |
| Education | 2 | Vocational education | 88634 | 29.52 |
| Education | 3 | Higher education | 69284 | 23.08 |
| Education | 4 | Primary or basic education | 42975 | 14.31 |
| Education | 5 | &lt;NA> | 3700 | 1.23 |
| EmploymentDurationCurrentEmployer | 1 | MoreThan5Years | 109696 | 36.54 |
| EmploymentDurationCurrentEmployer | 2 | 1 to 5 years | 93406 | 31.11 |
| EmploymentDurationCurrentEmployer | 3 | UpTo1Year | 55736 | 18.56 |
| EmploymentDurationCurrentEmployer | 4 | Retiree | 18278 | 6.09 |
| EmploymentDurationCurrentEmployer | 5 | Other | 18165 | 6.05 |
| HomeOwnershipType | 1 | Owner | 112892 | 37.6 |
| HomeOwnershipType | 2 | Tenant, pre-furnished property | 85540 | 28.49 |
| HomeOwnershipType | 3 | Living with parents | 37361 | 12.44 |
| HomeOwnershipType | 4 | Mortgage | 25044 | 8.34 |
| HomeOwnershipType | 5 | Other | 24689 | 8.22 |
| LanguageCode | 1 | Estonian | 120889 | 40.26 |
| LanguageCode | 2 | Finnish | 110918 | 36.94 |
| LanguageCode | 3 | Russian | 33675 | 11.22 |
| LanguageCode | 4 | Spanish | 30689 | 10.22 |
| LanguageCode | 5 | English | 3089 | 1.03 |
| LoanDate | 1 | 2023-04-28 00:00:00 | 486 | 0.16 |
| LoanDate | 2 | 2019-10-15 00:00:00 | 455 | 0.15 |
| LoanDate | 3 | 2023-02-23 00:00:00 | 432 | 0.14 |
| LoanDate | 4 | 2023-03-17 00:00:00 | 419 | 0.14 |
| LoanDate | 5 | 2023-03-28 00:00:00 | 415 | 0.14 |
| NewCreditCustomer | 1 | True | 163232 | 54.37 |
| NewCreditCustomer | 2 | False | 137014 | 45.63 |
| default_within_12_months | 1 | No | 238499 | 79.43 |
| default_within_12_months | 2 | Yes | 61747 | 20.57 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
