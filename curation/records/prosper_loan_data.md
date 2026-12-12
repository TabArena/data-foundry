---
unique_name: prosper_loan_data
name: Prosper loan data
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
- Non-IID (Temporal)
original_source: Company
year: '2014'
collection_period: 2005-2014
domain: finance
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf
- https://www.kaggle.com/datasets/henryokam/prosper-loan-data
- https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv
v2_path: datasets/_dev/tabarena-v0pt2/prosper_loan_data/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 2: Prosper Marketplace's own loan export (US P2P loans with the borrower's credit-bureau profile at listing), in a 2014 snapshot of 113,937 loans x 81 columns; default at listing is a clear lending task, but half the loans were still running at the snapshot and the copy is a course's redistribution.
- Source: Prosper Marketplace, Inc., its public Data Export (Prosper Data Export Specification v1.2.7, rev. 2011-09-16, 32 pp.: "These files are update nightly with latest snapshot from the Prosper Marketplace", XML of the Listing, Loan, Bid, Member and Group objects since 2006, the schema "Subject to the Prosper API Services Terms of Use Agreement" (terms not read)). As published here: Udacity's course file (https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv, 86 MB), 113,937 loans x 81 columns with a variable dictionary (as quoted on the Kaggle copies), listings Nov 2005 to Mar 2014 (data last updated 2014-03-11 per course write-ups); target `LoanStatus` ("Cancelled, Chargedoff, Completed, Current, Defaulted, FinalPaymentInProgress, PastDue" with a delinquency bucket). Preview of the first 5,269 rows (2026-11-30): Current 2,640, Completed 1,761, Chargedoff 520, Defaulted 244, Past Due 94, FinalPaymentInProgress 9, Cancelled 1; origination dates 2005-12-12 to 2014-03-12 in that slice. Today Prosper offers loan-level data only to account holders (help centre, a "Loan Level Monthly" file "upon request after signing a Data License Agreement"); the course copy's own licence is unstated (no criterion, EV-4).
- Use case: a lender on the marketplace, when a listing is posted, decides whether to fund it and at what rate, from the listing's credit profile, Prosper's rating and score (ProsperRating and ProsperScore "assigned at the time the listing was created"); fit approximate: the target is the status at one snapshot, so a resolved label (charged off or defaulted against completed) exists only for loans that ended before Mar 2014, and the loans still current are censored. Collection: loans listed 2005-2014 with their listing, credit-pull and origination dates; the outcome arrives after a varying delay (up to the 12-60 month term); borrowers recur (`MemberKey`, `TotalProsperLoans`); type `Dated Event Log`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the use case scores later listings (LOG.meets: cases after the data), ListingCreationDate and LoanOriginationDate are recorded (ORDER.order) and eight years of listings give three windows or more (ORDER.windows); open: the label horizon and the gap (loans whose term had not ended by the snapshot carry no final status, SPLIT-9, SPLIT-10), the break of 2008-2009 (no originations during Prosper's SEC registration; CreditGrade before, ProsperRating and the Prosper estimates only "for loans originated after July 2009"), and whether the newest windows keep enough resolved loans (SPLIT-14).
- Siblings and duplicates: no other Prosper record (`grep -il prosper`); `lending_club` (`Yes`, BeyondArena, US P2P 2007-2018) and `bondora_p2p_loan_default` (screened in the same batch) are other platforms of the same task, not duplicates (PROV-4); `p2p_loan` and `loan_data` (`No`, both lending_club copies); `lending_club_loan_data_not_fully_paid` (a Lending Club cut). External collections: none found; many Kaggle mirrors of the course file (`henryokam/prosper-loan-data`, `nurudeenabdulsalaam/prosper-loan-dataset`, `yousuf28/prosper-loan`, all 23.6 MB zipped, the same file).
- Better data: Prosper's own loan-level download for registered account holders, all loans since 2005 and updated each quarter (help.prosper.com article 210013083; the monthly file under a Data License Agreement; not public, terms not read): newer and larger, the same source (PROV-6). A third-party concatenation of Prosper and Lending Club loan summaries 2013-2018 (https://www.kaggle.com/datasets/skihikingkevin/online-p2p-lending, CC BY-SA 4.0, summary fields only so far) is no better: it lacks the credit profile.
- Papers and pages: the Prosper Data Export Specification (read, v1.2.7); Prosper data underlie much P2P research (e.g. Lin, Prabhala and Viswanathan, Management Science 2013, on friendships and borrowing; not read); Udacity's ud651 course (exploratory analysis, no prediction task).
- Metric: none found (the course file is for exploratory analysis; no competition; the spec defines no task), so the fallback `roc_auc` (MET-1, MET-8); inputs none.
- Loss given default (PROV-7): `LP_GrossPrincipalLoss`, `LP_NetPrincipalLoss` and `LP_NonPrincipalRecoverypayments` give a loss per charged-off loan, a distinct task predicted at charge-off; recoveries after charge-off run past the snapshot. A note, not a record yet.
- Risks for /add-dataset: drop every field after origination: the `LP_*` payment and loss fields, `LoanCurrentDaysDelinquent`, `LoanFirstDefaultedCycleNumber`, `LoanMonthsSinceOrigination`, `ClosedDate` (LEAK-10, USE-3); funding fields (`Investors`, `PercentFunded`, `Recommendations`, `InvestmentFromFriends*`) are known only when the listing closes, so they depend on the prediction point (USE-3); the target needs a horizon or only matured loans (current loans censored; SPLIT-9) and a decision on `Chargedoff` with `Defaulted` against `Completed` and the past-due buckets (USE-5); `ListingKey` is not unique (827 duplicates reported by course write-ups); ProsperScore, EstimatedLoss and the rating are Prosper's own estimates at listing, legitimate inputs (USE-6); the course copy's columns are a selection of Prosper's export, so check them against the spec (PROV-15).
- Priority: gap 0 (finance, binary and temporal not thin; a second US P2P platform beside lending_club), use case 0 (the lender's decision is ours to write; the source names no task), source + (Prosper's export spec and the variable dictionary), shape + (113,937 loans, 81 mixed columns, dated listings over eight years), risk - (censored half of the loans, post-origination fields, a third-party copy; better data at Prosper behind an account).

Found as better data for `lending_club_loan_data_not_fully_paid`, `thomas_credit_scoring`, `myhom_loan_default` (application default) and `freddie_mac_single_family_lgd` (principal loss fields) by the data scout of the 2026-11-30 screening: Prosper Marketplace loans 2005-2014, about 114k loans x 81 columns in the common copy.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: USE-3 (the prediction point for the re-pulled listings), SPLIT-10 (the gap, settled by the equal-size run: +0.007, CI -0.008 to +0.021), USE-6 (a pair decided the other way, lending_club and bondora_p2p_loan_default); for the curator: issues 1-3 and H. Priority 3: gap 0, use case 0, source +, shape +, risk 0 (gap: finance, binary and temporal are not thin among the accepted definitions; use case: the investor's decision is ours, the source names no task; source: Prosper's Data Export Specification and the variable dictionary; shape: 30,996 loans, 51 mixed inputs, nine monthly windows; risk: the leaks the panel found are fixed, the open issues raise no outcome leak, and Prosper's own files are behind an account, not screened as a record).

## Review

**Outcome:** added. 30,996 funded Prosper loans listed in 2011-2012 (Prosper's Data Export of 2014-03-11, Udacity's copy). The target is a charge-off or default within the first 12 monthly payment cycles (7.2%), with 51 listing-time inputs, Prosper's own rating, score, estimates and rate among them. The split is nine monthly test windows April-December 2012, no gap, repeat borrowers filtered on `MemberKey`, and the metric `roc_auc`, the binary fallback. The AI recommends shipping, with the panel's changes applied. Validity: no outcome leak left (the funded amount replaced by the amount requested, the monthly payment recomputed); the 12-cycle target passes three censoring tests; at equal training size the newest labels add +0.007 ROC AUC (95% CI -0.008 to +0.021), so no gap. Value: untuned LightGBM 0.721 against `BorrowerRate` alone 0.691 (0.614 against 0.580 within a rating); 55-146 defaults per window. Quality: `LenderYield`, the rate minus 0.01, dropped. Weighed: the 12-cycle target holds about a third of lifetime defaults, only funded listings are in the data, and the shipped score sits +0.027 above a model trained on known outcomes only (all stated in the notes). Left for Andrej: the prediction point of re-pulled listings (issue 1), the pair with lending_club and bondora (issue 2), the pure-value warning on `ProsperScore` = 10 (issue 3) and the windows (H). Licence: none stated; the export is subject to Prosper's API terms (`meta_license_unknown`, a note, not a decision). Not built.

**Main points:** Keep the listing's creation as the prediction point for the 4.2% of loans whose credit was re-pulled before funding (issue 1)? Keep Prosper's own rating, score, estimates and rate as inputs, while lending_club and bondora_p2p_loan_default leave their platforms' out (issue 2)? Accept the `dataset check` warning on `ProsperScore` = 10 as a graded score (issue 3)? Sign off the horizon: monthly windows with no gap, or the domain practitioner's 12-month gap on a history from July 2009 (issue H). Metric box: `roc_auc` as the binary fallback; the domain practitioner prefers `log_loss` (0.2305 against 0.2462 for the training base rate) and accepts the fallback, which lending_club and bondora use too.

**Record judgment:** valid, a lending task on a platform's own export with its specification. Filled where the record was empty: `required_split` `Temporal (NON-IID)` and the tag `Non-IID (Temporal)`, the definition's regime. The collection tag `Target: Varying Delay` stays: it describes the source's `LoanStatus`, not our 12-cycle target. `year` (2014), `original_source` (`Company`, the schema's `Other`), `problem_type`, `domain` and `collection_period` agree with the definition and the source. Better data stays as the screening found it: Prosper's own loan-level files, behind an account.

**Horizon:**

* **Verdict:** keep one-month windows, nine of them (April-December 2012), with no gap (medium confidence: the month is our assumed refit cadence, the source names none).
* **Length:** one month. Prosper's Data Export is a nightly snapshot with no release cadence, so the window is the refit cadence of an investor scoring each listing as it is posted, not a forecasting horizon; the month is our assumption[^h12]. Quarters would give three windows and no source either.
* **Gap:** none. The label is known 12 monthly cycles after origination, which follows the listing by a median of 7 days; the target fixes this delay. A model refit at a window's start would not yet know the outcomes of the year's loans before it, but the fixed horizon selects no loan by its outcome[^h10]. A 12-month gap would leave 6.7-32.5% of the rows for training, under the floor[^h14]. LightGBM, nine windows, 10 seeds, ROC AUC gain over training only on the loans with a known outcome (paired bootstrap over test rows):

  | Training set | Gain | 95% CI |
  |---|---|---|
  | Newest earlier loans, same size | +0.007 | -0.008 to +0.021 |
  | Random earlier loans, same size | +0.003 | -0.009 to +0.014 |
  | All earlier loans (shipped) | +0.027 | +0.015 to +0.039 |

  The first row is what the labels a refit would not have add. The last row is mostly training size: the shipped score sits that much above a model trained on known outcomes only (the fit reason states it).
* **Consistency:** follows lt_vehicle_loan_default_prediction (gap 0, +0.0018 at equal size). bondora_p2p_loan_default, the other 12-month P2P default task, has a 12-month gap; three measured facts set it apart:

  | | bondora_p2p_loan_default | prosper_loan_data |
  |---|---|---|
  | Newest labels, same size | +0.04 to +0.09 per window | +0.007 |
  | Later loan after a borrower's earlier default | defaults at 89-99%, no borrower id | 6 earlier defaults among test borrowers, all filtered on `MemberKey` |
  | History | 2009-2023, training default rate about twice the test rate | 2011-2012, one rate regime |
  | 12-month gap above the floor | yes (51.7-75.4%) | no (6.7-32.5%) |
* **Time frame:** the source's listings run November 2005 to March 2014. Ours: the history starts 2011-01-01, when Prosper began setting rates at listing instead of by auction, and ends 2012-12-31, the last whole quarter whose loans all have 12 months of follow-up at the snapshot (December 2012 listings: at least 12 months, median 15); from 2013-01-20 the file also repeats 871 listings with another score; the test windows are the nine newest months, and April to December 2012 are the only months that train on at least half the loans (March 2012: 46.8%)[^h15].
* **Unknown:** whether all January 2013 listings have 12 months of follow-up was not checked; if they do, the newest test month could move one month later.
* **Panel:** the domain practitioner recommends E, because an investor who refits has only loans whose outcome is known; the mediator, the advocate and the critic keep A, because E crosses the rate-regime break and the equal-size run finds no shortcut that a gap would remove.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | One month x 9, no gap (implemented) | Each month April-December 2012 tested on all earlier loans | 9: 1,017-1,920 loans and 55-146 defaults each; trains on 50.7% (April) to 96.7% | reaches the target of 9 splits; every window above the floor | the month is our assumption |
  | B | Two months x 4, no gap | May-June, July-August, September-October, November-December 2012 | 4: 2,472-3,775 loans, 141-277 defaults; trains on 56.8-92.0% | larger windows | 4 of 9 splits; no source cadence either |
  | C | Quarters x 3, no gap | Q2, Q3 and Q4 2012 | 3: 4,271-5,595 loans, 251-383 defaults; trains on 51.6-86.2% | fits a quarterly refit | 3 of 9 splits; no source names a quarter |
  | D | One month with a 12-month gap | Each test month trains only on loans whose outcome was known | none valid: trains on 6.7-32.5% | the deployed model's labels | under the half floor in every window; the measurement shows no gain to remove |
  | E | One month with a 12-month gap, history from July 2009 | history from 2009-07-01 (the first month with Prosper's rating, score and loss estimate); `BorrowerRate`, `BorrowerAPR`, `EstimatedEffectiveYield` and `EstimatedReturn` set missing before 2011; each test month trains only on loans whose outcome was known | 9, the same months; trains on 9,106 (April) to 17,166 (December) loans, 56% of the shipped training rows on average | the deployed model's labels; the domain practitioner's choice; the design of bondora_p2p_loan_default | crosses the rate-regime break of December 2010; ROC AUC 0.705 against 0.721; training share of all rows not measured |

* **Recommendation:** A: the windows are small enough to refit monthly and large enough to score, and the equal-size measurement shows no shortcut a gap would remove. E gets the deployed model's labels but crosses the rate-regime break. **Decision:** sign off A, or change to B, C, D or E?

**Notes for the AI:** A is `Temporal(on="ListingCreationDate", splits=TemporalSplits(window=1, unit="months", n_windows=9), exclude_test_entities_on="MemberKey")`. B: `window=2, n_windows=4`; C: `window=3, n_windows=3`. D needs a gap of 12 months and an exception below 30%, which the rule does not allow. E: `HISTORY_START = "2009-07-01"`; set the four rate fields missing for listings before 2011-01-01; add a 12-month gap to the temporal splits; run `dataset windows` for the training shares (the 50% floor); rewrite the history bullet of `curation_comments` and `fit`/`fit_reason`. On any change rewrite `splits_comment` and `task_summary.split` and re-run `dataset check`, `dataset windows` and the task probe.

[^h12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor predicts, the refit cadence); the curator signs off the horizon and the test windows of every new temporal dataset.
[^h10]: **SPLIT-10** (Should; amended 2026-11-04 and 2026-11-05, Lennart, on lt_vehicle_loan_default_prediction): a label known only after a delay calls for a gap; a fixed outcome horizon removes the selection by the outcome, and the notes give what the newest labels add at equal training size.
[^h14]: **SPLIT-14** (Must): at least 3 windows, each training on at least half of the data; a window under half is the curator's exception, down to 30%.
[^h15]: **SPLIT-15** (Must for the newest window, Should for the others): walking back from the newest period needs a reason; here no earlier month keeps half the data. **SPLIT-20** (Should): cut the history at a break in the rules (the end of the rate auctions in December 2010).

**Andrej (2026-12-12, discuss):** Can no gap be justified here? Would all labels be available at the prediction point without a gap?

**Answer (AI, 2026-12-12):** No: at each test month's start 68-90% of the shipped training loans had no 12-cycle label yet, and the only design that keeps the gap and three or more windows is the history from July 2009 with five test months under the half floor, so take that (c)?

* **Problem:**
  - A loan's 12-cycle label is known only when its 12th monthly cycle has passed, 12 months after origination, which follows the listing by a median of 7 days (95% within 33 days, up to 329); a default can show earlier, but a loan that did not default is known only then, so every loan originated in the 12 months before a test month trains with a label a refit at that month's start would not have had[^hg1].
  - Keeping only the labels visible at the window's start (matured loans plus loans already charged off) is no way out: it keeps the early defaulters and drops their unmatured peers, so the training default rate rises to 11-20% against 7-8%, a selection by the outcome[^hg2]; the leak-free filter is the same date for every loan, origination plus 12 months.
  - The equal-size run (+0.007, CI -0.008 to +0.021) shows only that LightGBM finds no shortcut in the newest labels; it does not make the shipped score a deployed model's, which trains on 3.1-10 times as many loans as had a known outcome and scores +0.027 above them, and the rule no longer accepts a null gain as the reason for no gap[^hg1].
* **Experiments:**
  - The shipped windows, counted against the outcome-independent known date (origination plus 12 months):

    | Test month | Training loans | Label not yet known | Share not known | Defaults in training | Of them not yet known | Of those already charged off |
    |---|---|---|---|---|---|---|
    | Apr 2012 | 15,710 | 14,135 | 90.0% | 1,208 | 1,098 | 251 |
    | Jun 2012 | 18,832 | 15,741 | 83.6% | 1,446 | 1,213 | 262 |
    | Aug 2012 | 22,517 | 17,630 | 78.3% | 1,726 | 1,353 | 291 |
    | Oct 2012 | 26,275 | 19,255 | 73.3% | 1,974 | 1,424 | 341 |
    | Dec 2012 | 29,668 | 20,092 | 67.7% | 2,171 | 1,437 | 379 |

  - The options: training share = training loans over all loans of the frame, as `dataset check` counts it (after the repeat-borrower filter); untuned LightGBM, 300 trees, 5 seeds, mean ROC AUC (higher is better) over the nine months April-December 2012 and over the five months August-December 2012; test months hold 1,017-1,920 loans:

    | Design | Training share per month, Apr-Dec 2012 | Months at 30% or more | Months at 50% or more | ROC AUC, 9 months | ROC AUC, Aug-Dec |
    |---|---|---|---|---|---|
    | a, no gap, 2011-2012 (implemented) | 50.7-95.7% | 9 | 9 | 0.722 | 0.725 |
    | b, known by origination + 12 months, 2011-2012 | 5.1-30.9% | 1 (Dec) | 0 | 0.692 | 0.696 |
    | c, as b, history from July 2009, auction-era rates blanked | 23.5-44.4% | 5 (Aug-Dec) | 0 | 0.705 | 0.702 |
    | c without the filter (2009 history, no gap; a check, not an option) | 60.1-96.3% | 9 | 9 | 0.723 | 0.721 |
    | d, labels as visible at the window's start | 5.9-32.1% | 1 (Dec) | 0 | 0.686 | 0.688 |
    | e, 6-cycle target, known by origination + 6 months | 22.4-59.6% | 7 (Jun-Dec) | 2 (Nov, Dec) | 0.709 | 0.698 |

  - c's months at 30% or more are August 32.1%, September 34.9%, October 37.7%, November 41.0% and December 44.4% (July 29.9%); the 2009-2010 loans add 7,708 rows and train at a default rate of 6.1-6.9% against 5.4-7.7% in the test months; the check row shows that the longer history with blanked rates costs nothing without the gap, so c's cost against a is the gap.
  - e defaults at 1.2%: its test months hold 3-33 defaults (Nov 2012: 4), too few for a ranking score, and it changes the target.
* **Background:** the windows end in December 2012 because January 2013 listings reach 12 months of follow-up at the snapshot for 98.2% and February for 94.8%, and repeated listings start on 2013-01-20; a later end would add at most one month.
* **Consistency:** bondora_p2p_loan_default, the other 12-month P2P default task, has a 12-month gap with every window above half; lending_club dropped its gap for the floor and lt_vehicle_loan_default_prediction kept gap 0 under the fixed-horizon clause, both decided before the rule's rewrite, which keeps the gap and takes the floor exception instead[^hg3].
* **Unknown:** whether Prosper's rating, score and loss estimate of 2009-2010 came from the same models as in 2011-2012 (Prosper recalibrated its estimates within 2012 already); the rule's rewrite is still a draft.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | No gap, nine months (implemented) | each month April-December 2012 trains on every earlier 2011-2012 loan | 9 windows above half; 0.722 | 68-90% of each training side unknown at the month's start; departs from the gap rule |
  | b | Known-date filter, 2011-2012 history | a loan trains only once origination plus 12 months precedes the month | the deployed model's labels; no regime break | only December 2012 reaches 30%; no 3 windows, so not shippable as a temporal task |
  | c | Known-date filter, history from July 2009 | history from 2009-07-01; `BorrowerRate`, `BorrowerAPR`, `EstimatedEffectiveYield`, `EstimatedReturn` and `MonthlyLoanPayment` missing before 2011; test months August-December 2012 | the deployed model's labels; the only design with 3 or more windows at 30%; bondora's design | five windows at 32.1-44.4%, all a floor exception; 5 of 9 splits; crosses the rate-regime break; 0.702 against 0.725 on the same months |
  | d | Labels as visible at the month's start | matured loans plus loans already charged off | uses every label the platform shows | selects early defaulters (training default rate 11-20%); one window at 30% |
  | e | Six-cycle target | default within 6 cycles, known 6 months after origination | 7 windows at 30%, 2 at half | a new target with 1.2% defaults and 3-33 per test month; holds even fewer lifetime defaults |

  Effort: c is a `label_known_on` date (origination plus 12 months, kept as a split column), the history start, the blanked fields and five cutoffs; no framework code.

* **Recommendation:** c: it is the one design that trains as deployed and still gives three or more windows, at the cost of the floor exception, the 2009-2010 history across the auction break (its rates blanked, measured harmless without the gap) and 0.02 ROC AUC; a would need an exception to the gap rule, which the rewritten rule no longer offers for a null gain. **Decision:** c, or keep a, b, d or e?

**Notes for the AI:** on c: `HISTORY_START = "2009-07-01"`; in `_clean` keep `LoanOriginationDate` as a datetime split column `LabelKnownDate` = origination + 12 months (`pd.DateOffset(months=12)`), set `BorrowerRate`, `BorrowerAPR`, `EstimatedEffectiveYield`, `EstimatedReturn` and the recomputed `MonthlyLoanPayment` missing for listings before 2011-01-01 (after the payment is computed); `temporal = Temporal(on="ListingCreationDate", splits=TemporalSplits(window=1, unit="months", cutoffs=("2012-12-01", "2012-11-01", "2012-10-01", "2012-09-01", "2012-08-01")), label_known_on="LabelKnownDate", exclude_test_entities_on="MemberKey")`; accept `splits_train_under_half` (32.1-44.4%) and `splits_dimensions_off_protocol` (5 of 9) only after the curator's CC line; rewrite the history bullet, the Prosper-assessment note (2009-2010 rows), `splits_comment` (gap, exception, SPLIT-20 break and the blanked fields), `task_summary.row`/`split`/`changes`/`fit_reason` (the fit reason's unknown-label sentence goes), the counts (38,704 loans, the default rate), and re-run `dataset check`, `dataset windows` and the leak and task probes.

[^hg1]: **SPLIT-10** (Must, as rewritten by Andrej, 2026-12-04, in draft): train as deployed; a refit at a window's start learns only from rows whose target is known by then; the gap is the target's delay, also when the release ships final labels and whatever a measurement shows; no gap only where the delay is shorter than the time column's step; where the gap breaks the floor, later or fewer windows first, then the curator's floor exception.
[^hg2]: **SPLIT-9** (Must): a training row that is in train because its outcome came early must not be there (hotel_booking_demand).
[^hg3]: **SPLIT-14** (Must): at least 3 windows, each training on at least half the rows; under half is the curator's exception, down to 30%. **SPLIT-15** (Must for the newest window): the newest month stays a test window; fewer than the 9 target splits is accepted with the reason. **SPLIT-20** (Should): cut the history at a break in the rules; c crosses the end of the rate auctions (December 2010).

**Andrej (2026-12-12, discuss):** What else can we do with this data to construct a temporal leakage free task?

**Answer (AI, 2026-12-12):** Keep the 12-cycle target and the nine test months, but train on the whole history from November 2005 with the known-date filter and the auction-era rates blanked: every window then keeps more than half the rows with the gap, at 0.010 ROC AUC and a departure from the regime-break rule, so take that (c)?

* **Problem:**
  - Of the other designs the export allows, only a longer history fixes the floor without changing the task: the 2005-2009 history adds 29,084 loans, all with a 12-cycle label known long before 2012, so each training side holds 56-68% of the rows with the gap where the July 2009 history held 32-44%[^hh1].
  - The other targets do not help: Prosper charges a loan off only from the 5th cycle (cycle 1: 24 loans, cycles 2-4: 1), and the export has no payment history by cycle (the `LP_` fields are totals at the snapshot), so an early target has 25 defaults in 60,323 loans at 3 cycles and 3-14 per test month at 6; a lifetime target on matured 36-month loans trains only on loans originated before March 2008; Prosper's rate or rating as a target is the company's own model output[^hh2].
  - The price of the longer history: it crosses Prosper's lending halt of October 2008 to July 2009 and the end of the rate auctions in December 2010, the 2005-2008 loans lack Prosper's rating, score and estimates (and their rates are blanked), and they defaulted at 11-17% against 7-8% in 2011-2012[^hh3].
* **Experiments:**
  - Each design with its own frame; training share = training loans after the repeat-borrower filter over all loans of the frame, as `dataset check` counts it; untuned LightGBM, 300 trees, 5 seeds; score = mean over the test months at 30% or more (ROC AUC, higher is better, unless named):

    | Design | Loans | Test months | Training share | Months at 30% or more | Months at 50% or more | Test loans (defaults) per month | Score |
    |---|---|---|---|---|---|---|---|
    | a, 12-cycle, no gap, 2011-2012 (implemented) | 30,996 | Apr-Dec 2012 | 50.7-95.7% | 9 | 9 | 1,017-1,920 (55-146) | 0.722 |
    | b, 12-cycle, known-date filter, history from July 2009 (the last turn's c) | 38,704 | Aug-Dec 2012 | 32.1-44.4% | 5 | 0 | 1,017-1,920 (55-143) | 0.702 |
    | c, 12-cycle, known-date filter, history from November 2005 | 67,788 | Apr-Dec 2012 | 56.1-68.1% | 9 | 9 | 1,017-1,920 (55-146) | 0.712 |
    | c without the filter (a check) | 67,788 | Apr-Dec 2012 | 77.0-97.7% | 9 | 9 | 1,017-1,920 (55-146) | 0.720 |
    | d, as b, listings to February 2013 | 40,819 | Aug 2012-Feb 2013 | 30.4-48.9% | 7 | 0 | 1,017-1,920 (39-143) | 0.684 |
    | e, 6-cycle default, known 6 months after origination, listings to August 2013 | 47,881 | Oct 2012-Aug 2013 | 31.5-65.0% | 11 | 5 | 1,019-3,198 (3-14) | 0.647 |
    | f, lifetime default of 36-month loans listed to March 2011, known at term end | 37,693 | Jul 2010-Mar 2011 | 32.0-51.3% | 9 | 1 | 44-498 (12-96) | 0.651 |
    | f from July 2009 only | 8,610 | none | 0% | 0 | 0 | 44-498 (12-96) | none |
    | g, 12-cycle, 2005-2008 platform alone | 29,056 | Apr-Oct 2008 | 30.7-50.9% | 7 | 1 | 180-1,623 (22-202) | 0.683 |
    | h, Prosper's borrower rate from the profile, no gap | 74,582 | Jun 2013-Feb 2014 | 52.0-93.9% | 9 | 9 | 2,636-5,280 | R² 0.690 |
    | h's target from Prosper's rating, term and date alone (a check) | 74,582 | Jun 2013-Feb 2014 | 52.0-93.9% | 9 | 9 | 2,636-5,280 | R² 0.941 |

  - c against the check row: the gap costs 0.008, the longer history nothing; c's 12 months of 2012 all keep half (January 53.5%).
  - Default rate by listing year in c's frame:

    | Year | Loans | Default within 12 cycles |
    |---|---|---|
    | 2006 | 6,213 | 16.9% |
    | 2007 | 11,557 | 14.6% |
    | 2008 | 11,263 | 11.3% |
    | 2009 (from July) | 2,206 | 5.4% |
    | 2010 | 5,530 | 6.0% |
    | 2011 | 11,442 | 7.6% |
    | 2012 | 19,554 | 7.0% |

* **Background:** listings after 2012 add little: 12 months of follow-up at the snapshot covers 98.2% of January and 94.8% of February 2013 listings, and from 2013-01-20 827 listings appear twice with another `ProsperScore` (the only differing column; which score the investor saw is unknown), so d drops them; d's two new months default at 3.6-4.1%, an unchecked mix of trend and late charge-offs.
* **Consistency:** bondora_p2p_loan_default keeps a 12-month gap with every window above half on one platform era; no accepted definition was checked for a history kept across a break in the platform's rules to meet the floor.
* **Unknown:** whether the 2005-2008 bureau fields mean the same as in 2011-2012 (Prosper's export specification lists one set of fields, but the bureau's score model may have changed); a model trained on c learns a training default rate of about 11% against 5.4-7.9% in the test months, which ROC AUC ignores and a calibrated metric would not.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | No gap, 2011-2012 (implemented) | nine months Apr-Dec 2012, every earlier 2011-2012 loan trains | 0.722; one rate regime | 68-90% of each training side unknown at the month's start |
  | b | Known-date filter, history from July 2009 | the last turn's c: five months Aug-Dec 2012 | the deployed model's labels; one break crossed | all five windows under half (32.1-44.4%); 5 of 9 splits; 0.702 |
  | c | Known-date filter, history from November 2005 | 67,788 loans; rates blanked before 2011; nine months Apr-Dec 2012 | the deployed model's labels; nine windows at 56.1-68.1%, no floor exception; the target and test months unchanged | crosses the 2008-2009 halt and the 2010 auction end; 2005-2008 loans lack Prosper's assessment and default at 11-17%; 0.712 |
  | d | As b, listings to February 2013 | seven months Aug 2012-Feb 2013; repeated listings dropped | two more windows | all seven under half; drops 827 re-scored listings; 0.684 |
  | e | Six-cycle default | target known 6 months after origination | a short gap; 11 windows | 3-14 defaults per test month; a target with 0.9% defaults that misses most lifetime defaults |
  | f | Lifetime default of matured 36-month loans | target known at term end; Jul 2010-Mar 2011 | the investor's full outcome | trains only on loans from before March 2008; one window at half; 0.651 |
  | g | The 2005-2008 platform alone | 12-cycle target on the auction era | one regime | an era of credit grades and auctions that no longer exists; one window at half; 0.683 |
  | h | Pricing: Prosper's rate from the profile | target known at listing, no gap | no label delay | the target is Prosper's own model output, a lookup of its rating (R² 0.94); a new task |

  Effort: c is b's code with `HISTORY_START = "2005-11-01"`; no framework code.

* **Recommendation:** c: it is the only design that trains as deployed and keeps the nine test months above half without an exception, and the target, test months and test labels stay those of a; its costs are 0.010 ROC AUC and the departure from the regime-break rule, which serves the gap and floor rules here; b remains if you reject the 2005-2010 history. **Decision:** c, or keep a, b, d, e, f, g or h?

**Notes for the AI:** on c: the last turn's notes with `HISTORY_START = "2005-11-01"`; cutoffs `n_windows=9` monthly April-December 2012 as now; `label_known_on` origination plus 12 months; blank `BorrowerRate`, `BorrowerAPR`, `EstimatedEffectiveYield`, `EstimatedReturn` and `MonthlyLoanPayment` before 2011-01-01; record the SPLIT-20 departure as an exception only after the curator's CC line (the fact: the gap and the floor need the 2005-2010 labels); rewrite the history bullet (the 2008-2009 halt, the auction era, `CreditGrade` before July 2009), the counts (67,788 loans, 9.9%), `splits_comment` and `task_summary` (row, split, changes, `fit_reason`), and re-run `dataset check`, `dataset windows` and the probes; check whether `CreditGrade` should stay as a pre-2009 feature (empty in every test month).

[^hh1]: **SPLIT-10** (Must, as rewritten by Andrej, 2026-12-04, in draft): train as deployed, the gap is the target's delay; where the gap breaks the floor, later or fewer windows first, then the curator's floor exception. **SPLIT-14** (Must): at least 3 windows, each training on at least half the rows; under half is the curator's exception, down to 30%.
[^hh2]: **USE-5** (Must): predict what the actor acts on; an investor acts on a loan's default, not on its first months. **SEL-3** (Must): the target is an observed outcome or an expert annotation, not a model's output (cns_tumor_methylation_classification).
[^hh3]: **SPLIT-20** (Should): cut the history at a break in the rules and say why; c keeps two breaks because the gap and the floor, both Must, need the earlier labels.

**Issues for Andrej:**

1. **Keep the listing's creation as the prediction point and time key for the 4.2% of loans whose credit was re-pulled before funding?**

   * **Problem:**
     - For 1,238-1,331 loans (4.2%) Prosper pulled the borrower's credit 30-324 days after the listing was created, a median of 8 days before the loan funded, so their bureau fields (and probably Prosper's rating and score, which this file cannot show) describe the borrower at funding, while the time key dates them at the listing.
     - The pull is never after origination, so no repayment information enters; the question is only which moment the task names as the prediction point[^p1].
     - The definition now says the credit profile is from the latest pull before funding; whether such a row should also be dated at that pull is open.
   * **Effect on the task:** a re-pulled loan is dated 30-324 days before its credit profile, so a loan listed in the month before a test month can train with a profile pulled inside that test month; no outcome crosses, since every pull precedes origination.
   * **Experiments:** the credit pull against the listing's creation, on the 30,996 kept loans (claim and column auditors):

     | Pull timing | Loans | Share | Default rate |
     |---|---|---|---|
     | Within a day of the listing | 26,324-26,326 | 85% | about 7% |
     | More than a day before the listing | 3,341 | 10.8% | 10.0% |
     | 30-324 days after the listing, before funding | 1,238-1,331 | 4.2% | 4.3% |
   * **Unknown:** whether Prosper re-showed a re-pulled listing to investors with the new profile; Prosper's documentation would settle it[^p2].
   * **Panel:** the advocate: an investor can fund until the listing closes, so the live listing carries the re-pulled profile, and no test label reaches training through it; the critic: that is an inference nobody tested, so the prediction point must be named for what the data is.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Listing as investors see it before funding (implemented) | time key `ListingCreationDate` unchanged; the notes and `known` name the latest pull before funding | no row or column lost; the investor can fund until the listing closes | 4.2% of rows dated before their inputs; the re-shown listing is an untested inference |
     | B | Later-of time key | the time key becomes the later of `ListingCreationDate` and `DateCreditPulled` | no row is dated before its inputs | the time key is no longer one event; moves about 1,300 loans to later months |
     | C | Drop the re-pulled loans | the 1,238-1,331 loans leave the task | the remaining rows match the listing's moment | drops a group with its own default rate that the investor meets |

     Effort: B is a derived column in `_clean` and a re-run of the window counts.
   * **Recommendation:** A, keep with the note: every input still precedes the loan's outcome and the investor decides until the listing closes; B is cheap if you want every row dated at or after its inputs. **Decision:** A, B or C?

   **Notes for the AI:** on B, before dropping `DateCreditPulled` add `df["ListingCreationDate"] = df[["ListingCreationDate", "DateCreditPulled"]].max(axis=1)` (parse the pull date first), rename the time column in the notes if its meaning changes, re-check the window sizes and the 50% floor (`dataset windows`), rewrite the `DateCreditPulled` bullet and `task_summary.known`/`split`, and re-run `dataset check`, the leak and task probes. On C, filter the rows with a pull more than 30 days after the listing, update the counts in the notes and task summary (30,996, 7.2%, the window sizes) and re-run the same checks.

   [^p1]: **USE-3** (Must): name the prediction point, when the model is used and what is known then; a value that did not exist at that point is a leak.
   [^p2]: **EV-2** (Must): an inference ranks below a measurement or a source statement; no panel member tested whether a re-pulled listing was re-shown.

2. **Keep Prosper's own rating, score, loss and return estimates and rate as inputs, while lending_club and bondora_p2p_loan_default leave their platforms' out?**

   * **Problem:**
     - Three peer-to-peer lending datasets are in the benchmark; Prosper keeps the platform's assessment as inputs, lending_club leaves LendingClub's grade and rate out with no curator line of its own, and bondora leaves Bondora's out and cites lending_club.
     - The panel reads it as a difference of actor, not an inconsistency: Prosper's task is the investor funding a listing at the rate Prosper set, who sees the rating and estimates, while lending_club's source is a loan-granting dataset, the platform's decision before it grades[^c1].
     - The question is whether to record that fact in a curator line, or to make the three datasets one framing.
   * **Effect on the task:** with the assessment the task is "beat Prosper's price"; without it, "price the loan before Prosper does"; the inputs move ROC AUC by 0.014, so neither framing is trivial.
   * **Experiments:** untuned LightGBM, mean ROC AUC over the nine test months (higher is better):

     | Inputs | ROC AUC |
     |---|---|
     | All 51 inputs (shipped) | 0.721 |
     | Without Prosper's assessment and rates | 0.707 |
     | `BorrowerRate` alone | 0.691 |
     | `EstimatedLoss` alone | 0.688 |
     | `ProsperScore` alone | 0.661 |
     | Within a Prosper rating: LightGBM against `BorrowerRate` | 0.614 against 0.580 |

   * **Background:** Prosper's dictionary says the rating and score were "assigned at the time the listing was created"; since 2011 the rate is set at listing. 871 rows of 2013-2014 repeat a listing with another score, outside the kept years, so a re-assignment within 2011-2012 is untested. Bondora's model fields may have been rewritten after issue, a separate reason there.
   * **Consistency:** follows the rule that a company's own estimate known at the prediction point is an input, as on `wisconsin_local_government_property_insurance_fund` and `spanish_motor_insurance_2015_2018`, where the premium stays[^c3]; it departs from lending_club and bondora, decided the other way without a recorded fact[^c2].
   * **Panel:** the advocate, the critic and the domain practitioner all call it an actor difference and keep the inputs; nobody argues to drop them.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, a CC line naming the investor (implemented) | inputs stay; a CC line records the actor fact: no source task, the investor sees the rating on the listing; lending_club's source fixes the platform's decision | follows the rule; the fact is in the sources | the benchmark holds two framings of one question |
     | B | Treat Prosper like lending_club | drop the rating, score, estimates and rates; the use case moves before Prosper's assessment | one framing across the three platforms | drops inputs the investor sees; 0.707 instead of 0.721 |
     | C | Reopen lending_club and bondora | add their grades and rates back where known at issue | one framing, the rule's default | lending_club is shipped and its source's task is the platform's decision; bondora's estimates may be rewritten after issue |
     | D | Amend the rule | state when a platform's own assessment counts as known: when the source's actor sees it | settles the family once | a rule change for three datasets |

   * **Recommendation:** A: the rule keeps a company's estimate the actor sees, and the sources set the three actors apart; the score's re-assignment within the kept years stays recorded as untested. **Decision:** A, B, C or D?

   **Notes for the AI:** on A, add `CC (<date>, Andrej): Prosper's rating, score, estimates and rate stay as inputs (review issue 2, A): the actor is the investor funding a listing at the rate Prosper set, who sees them on the listing ("assigned at the time the listing was created"); lending_club's source is a loan-granting dataset whose task is the platform's own decision before it grades, and bondora's model fields may be rewritten after issue. Re-assignment of the score in 2011-2012 is untested.` On B, drop `ProsperRating`, `ProsperScore`, `EstimatedLoss`, `EstimatedEffectiveYield`, `EstimatedReturn`, `BorrowerRate`, `BorrowerAPR` and the recomputed `MonthlyLoanPayment` (or keep the payment from the amount and term only), rewrite the use case, `known` and the assessment bullet, re-run `dataset check` and the probes. C and D open new review issues on lending_club and bondora, or a draft rule in `use_case.md` for USE-6.

   [^c1]: **USE-6** (Must): anything known at the prediction point is a legitimate input, including a number the company itself computed; dropping it changes the task. **LEAK-37** (Must; applies USE-6): such an input is not a leak.
   [^c2]: Principles, "Consistent judgement": a pair of similar datasets decided the other way needs the fact that sets them apart, recorded by the curator.
   [^c3]: Andrej, 2026-11-09: the premium kept as an input on both insurance datasets.

3. **Accept the `dataset check` warning on the pure value of `ProsperScore` = 10 as a graded score?**

   * **Problem:**
     - `dataset_pure_feature_value` fires on `ProsperScore` = 10, which defaults at 0.49% (1,437 loans): a graded score working, not a recorded outcome, since score 10 within rating AA defaults at 0.3% against 1.2-1.7% for scores 8-9[^w1].
     - An accepted warning needs its reason in the definition, which the curator gives.
   * **Experiments:** default rate by `ProsperScore` within the ratings (claim auditor):

     | Group | Default rate |
     |---|---|
     | Score 10, all ratings | 0.49% |
     | Rating AA, all scores | 0.67% |
     | Score 10 within AA | 0.3% |
     | Scores 8-9 within AA | 1.2-1.7% |
     | Score 1 | 15.4% |

   * **Unknown:** whether Prosper re-assigned scores after listing within 2011-2012; the only evidence of re-assignment, 871 repeated listings, lies in 2013-2014, outside the kept years.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave open (implemented) | no `accepted_check_warnings` entry for the score | nothing accepted unseen | the check keeps warning; the build waits for it |
     | B | Accept as a graded score | `accepted_check_warnings` gets the graded-score reason | the reason is measured within every rating | re-assignment of the score in the kept years stays untested |
     | C | Drop `ProsperScore` | the score leaves the inputs | no doubt about the score's timing | drops an input the investor sees on the listing; the score is graded, not an outcome |

   * **Recommendation:** B: the score is graded within every rating, not a recorded outcome. **Decision:** A, B or C?

   **Notes for the AI:** on B, add to `dataset.py` after the task summary block:

     ```python
     accepted_check_warnings = {
         "dataset_pure_feature_value": (
             "ProsperScore = 10 defaults at 0.49% (1,437 loans): Prosper's graded risk score, assigned at listing; "
             "within rating AA score 10 defaults at 0.3% against 1.2-1.7% for scores 8-9. Re-assignment of the score "
             "after listing is untested for 2011-2012 (the 871 repeated listings lie in 2013-2014)."
         ),
     }
     ```

     then re-run `dataset check` (the `meta_license_unknown` warning remains, a note for the curator, not part of this issue). On C, also drop `ProsperScore` in `_clean`, update the assessment bullet and `known`, and re-run the task probe.

   [^w1]: **LEAK-37** (Must; applies USE-6): an input the actor knows at the prediction point is not a leak, even one the company computed itself.

**Review panel:** ship after changes (mediator). Claim audit: 27 claims, 22 hold, 2 refuted (the credit pull as a copy of the listing's time, the credit profile at listing), 3 partly refuted (the late-2012 fall as a mix shift, the 2010 Q4 rate spread, the 97.9% cycle coverage (a whole-file figure)), all corrected; untested: the score's re-assignment in 2011-2012. Column audit: two inputs set after the listing (`MonthlyLoanPayment`, the funded `LoanOriginalAmount`) and a copy (`LenderYield`), all fixed. Split audit: right, with notes. Blind review: include with changes; main concern a label without a fixed horizon, answered by the 12-cycle target its task text did not state. Task gamer: no exploit above +0.003; its main flag, training labels a refit would not have (+0.042), mixes training size with label maturity and is answered by the equal-size run. Debate: agreed on the fixes, the 12-cycle target, Prosper's assessment as inputs and no gap (settled by the mediator's equal-size run, +0.007, CI -0.008 to +0.021); disputed: the prediction point for re-pulled listings (issue 1); the consistency pair with lending_club and bondora goes to the curator (issue 2).

<details><summary>Claim audit</summary>

**Claim auditor: prosper_loan_data (2026-11-30)**

I tested on the raw CSV, filtered the same way as `_clean`, and on the participant kit for the metric.

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | File 113,937 x 81, listings 2005-11 to 2014-03, 56,576 Current | curation_comments | shape, date range, status count | holds | 113,937 x 81; 2005-11-09 to 2014-03-10; 56,576 Current | PROV-15 |
| 2 | The `LoanMonthsSinceOrigination >= 12` filter does not select on the outcome | `_clean`; implied by "the fixed horizon selects no loan by its outcome" | rows of 2011-2012 the filter drops, by status; LMSO compared with months to the snapshot, by status | holds | drops 2 of 30,998 rows, both Current. LMSO counts to the snapshot for closed loans too (offset 0.28 for every status), not to the close | SPLIT-9 |
| 3 | Cycle set for 99.9% of charged-off and 97.9% of defaulted loans | curation_comments | share with the cycle set, on the kept rows | partly: kept rows give 99.9% / **90.5%** (the 97.9% is the whole-file figure) | 67 Defaulted and 4 Chargedoff kept loans lack it (the 71). All have a ClosedDate; 35 become Yes through months-to-close | USE-5 |
| 4 | Charged-off cycle = months from origination to ClosedDate (median diff 0.0) | curation_comments | cycle minus months-to-close | holds | median 0.002, IQR -0.02 to 0.85. A few outliers down to -35 (closed long after) | - |
| 5 | Within-12-month defaults are recorded by the snapshot; the fall in late-2012 default rate is not censoring | splits_comment | default rate split by charge-off cycle (cycle 1-9, which censoring cannot touch, vs cycle 10-12); statuses of late cohorts | holds | early (cycle 1-9) defaults fall the most (4.4-5.5% → 3.2-3.7%), late (10-12) stay at 2.3-2.6%; censoring would remove late ones first. Dec 2012 LMSO 12-15. Builder's 851/866 not re-run | SPLIT-14 |
| 6 | The late-2012 drop (7.2-7.9% → 5.4-6.1%) is a mix shift | splits_comment ("The late-2012 loans are safer") | logistic on EstimatedLoss + BorrowerRate + ProsperScore, fit before 2012-04; observed/predicted per month | **partly refuted** | predicted falls only 7.1-7.6% → 6.4-7.2%; observed/predicted Sep-Dec 2012 = 0.81, 0.88, 0.92, 0.82 (Apr-Aug 0.88-1.09). The mix explains roughly half the fall. Sep/Oct 2011 show a similar residual dip (0.77/0.84) | SPLIT-14 (wording) |
| 7 | Rate auctions until Dec 2010: distinct rates 219-365 vs 54-69; within-rating spread 0.026-0.036 vs 0.005-0.012 | curation_comments | distinct BorrowerRate per quarter; median SD within rating x term | holds for counts; spread **refuted for 2010Q4** | distinct 280/365/296/301/249/219 (2009Q3-2010Q4) vs 69/54/57 (2011Q1-Q3; **121 in 2011Q4**). Median SD 2010Q4 = **0.009**, already at the 2011 level. The 2011-01-01 start is still conservative | CLEAN |
| 8 | No lending Oct 2008-Jul 2009; CreditGrade only before Jul 2009 | curation_comments | listings per month; CreditGrade after 2009-07 | holds (approx.) | 180 listings Oct 2008, 14 Apr and 14 May 2009, none Nov-Mar, 181 Jul 2009; CreditGrade non-null after 2009-08: 0 | - |
| 9 | Dec 2012 is the last whole quarter with 12 months of follow-up | curation_comments | LMSO of Dec 2012 listings | holds | min 12, median 15 | SPLIT-9 |
| 10 | `DateCreditPulled` is "the credit pull for the listing, a second copy of its time" | curation_comments (drop list) | DateCreditPulled minus ListingCreationDate on kept rows | **refuted for ~15% of rows** | 26,326 within a day; 3,341 (10.8%) more than a day before; **1,238-1,287 (4.2%) more than 30 days after** (up to 324 days). Those loans originate a median 61 days after the listing (max 329), and the pull falls a median 8 days before origination; never after origination. They default at 4.3% vs 7.0% | USE-3 / LEAK timing |
| 11 | Credit-profile fields are "when the listing was created" | task_summary.known | implied by 10 | **refuted for the 4.2%** | for those loans the bureau fields come from a re-pull 1-11 months after the listing was posted, before funding. Prosper's rating and score are probably re-assigned with it (not testable on this file) | USE-3 |
| 12 | Earlier Prosper loans (`TotalProsperLoans` and six more) are as of the listing, missing = 0 | curation_comments | TotalProsperLoans vs the count of the member's earlier listings in the file (all years) | holds | equal on 30,995 of 30,996 rows. For the 10,076 loans whose borrower takes a later loan, TPL == earlier count in 100%, never earlier + later. No future loan is counted | LEAK |
| 13 | ProsperScore = 10 → 99.5% No is real signal, not a leak (warning dataset_pure_feature_value) | builder report; the check warning, not accepted yet | default rate by rating x score | holds (plausible) | score 10: 0.49% default (1,437 rows) vs AA overall 0.67%; within AA 0.3% vs 1.2-1.7% for scores 8-9; graded within every rating. The source repeats 827 listings that differ **only in ProsperScore** (all 2013-14), so the score can be revised after listing; none in the kept window, so untestable here | LEAK-10 |
| 14 | CreditScoreRangeUpper = lower + 19 | curation_comments | difference | holds | 113,346 rows +19, 591 both missing | - |
| 15 | IncomeRange "Not employed" = EmploymentStatus "Not employed" (649 each) | builder report; curation_comments | cross-tab | holds on kept rows (500, the same rows); the **649 is from a subset**: the whole file has 806 vs 835 | - |
| 16 | 871 rows repeat 827 listings, differing only in ProsperScore, all 2013-2014 | curation_comments | duplicate keys | holds | 1,698 rows in 827 listings (871 extra); the only differing column is ProsperScore; earliest 2013-01-20 | DUP |
| 17 | DebtToIncomeRatio capped at 10.01 | curation_comments | max | holds | max 10.01 (272 rows) | - |
| 18 | LoanOriginalAmount is funded, below the listed amount for 2.6% | curation_comments | PercentFunded < 1 | holds | 2.64%. The file has no requested-amount column to restore it | USE-3 |
| 19 | ListingNumber sequential (a copy of time) | curation_comments | Spearman with time | holds | 0.99999 | - |
| 20 | CurrentlyInGroup 3.4%, Recommendations 1.7% | curation_comments | shares | holds | 3.36%, 1.74% | - |
| 21 | 30,996 loans, 7.2% default | task_summary | count | holds | 30,996, 7.18% | - |
| 22 | Windows: 1,017-1,920 loans, 55-146 defaults; oldest trains on 50.7% | splits_comment | the kit's splits | holds | test 1,017-1,920, positives 55-146; oldest train 15,710 (50.7%) | SPLIT-14 |
| 23 | Gap would leave 1,575 (10%) and 9,576 (32%) | splits_comment | the builder's measurement script read; numbers matched | holds | 1,575/15,710; 9,576/29,668. "Known" = origination + 12 months before the window start: correct | SPLIT-10 |
| 24 | LightGBM 0.721 / 0.707 / 0.695; BorrowerRate 0.691 | curation_comments, splits_comment | the builder's measurement script read (not re-fit) | holds as computed | the script trains on the shipped feature set with MemberKey excluded and applies the same test-member filter | - |
| 25 | Repeat-borrower filter: 6 earlier loans defaulted; 4.9-8.6% vs 5.3-8.2% | splits_comment | the builder's measurement | holds | matches it | SPLIT-9 |
| 26 | Metric roc_auc fallback; no source metric | `metric`, README | one more web search; dummy prediction scored on every fold | holds | no competition or task for this file. The papers that use Prosper (screening, survival) are not a task definition. Dummy scores 0.5 on all 9 folds; every fold has 55 or more positives | MET-1, MET-2, MET-8 |
| 27 | Implied: no row repeats across the split | leak probe | probe output | holds (probe) | 0 exact cross-split copies; 1-NN 0.893 vs chance 0.867 | LEAK |

**Refuted and untested, ranked**

1. **The credit profile is not always from the listing's time (claims 10-11; USE-3, Should).**
   - 1,238-1,287 kept loans (4.2%) had their credit pulled 30-324 days after `ListingCreationDate`, a median 8 days before origination. Their bureau fields, and probably their rating and score, describe the borrower at funding, not at the posting the time key dates.
   - The comment "a second copy of its time" is false for about 15% of rows (10.8% pulled earlier, 4.2% later).
   - It is not a leak of the outcome: every pull is before origination, so before any repayment. The defect is the timing of the prediction point and the time key. These loans also default less (4.3% vs 7.0%).
   - Options, mildest first:
     - (A) Keep as is and correct the comment. Say that 4.2% of listings were re-pulled before funding, so their profile is from the re-pull, and that the investor deciding then sees the re-pulled listing.
     - (B) Use the later of `ListingCreationDate` and `DateCreditPulled` as the decision time and time key.
     - (C) Drop the 4.2%.
   - Recommendation: (A), plus raising (B) with the curator. The investor funds a listing up to origination, so the latest pull before funding is visible to the investor.
2. **"The late-2012 loans are safer" explains only part of the fall (claim 6; SPLIT-14 wording, Weigh).**
   - Prosper's own estimates predict about half of the drop. Observed/predicted is 0.81-0.92 in Sep-Dec 2012.
   - Censoring is still ruled out: early-cycle defaults fall the most.
   - Remedy: reword to "partly safer loans (estimated loss 9.0-9.7% → 8.2-8.3%), partly lower default than Prosper's estimates predict (a similar dip in Sep/Oct 2011)". No change to the split.
3. **The rate-regime facts are stated loosely (claim 7; wording).**
   - The within-rating spread was already 0.009 in 2010Q4. Distinct rates rise to 121 in 2011Q4.
   - The 2011-01-01 start stands, but the "0.026-0.036 (2009 Q3 to 2010 Q4)" range is wrong for Q4.
   - Remedy: "0.024-0.038 (2009 Q3 to 2010 Q3), 0.009 from 2010 Q4".
4. **"97.9% of defaulted loans" (claim 3; wording).** It is 90.5% on the kept rows (67 of 702 lack the cycle). The fallback via ClosedDate covers them. Remedy: quote the kept-row figure.
5. **Untested: whether ProsperScore is revised after listing for 2011-2012 loans (claim 13).**
   - The only evidence that it can change is the 2013-14 duplicates.
   - The pattern inside each rating is plausible. Score 10 defaults at 0.5% vs 0.7% for AA overall, not 0%.
   - Accept the pure-value warning with the reason "a graded risk score; score 10 within AA 0.3% vs 1.2-1.7%".
6. Minor: the builder report's "649 each" for Not employed is the count of a subset. The definition does not quote it, so nothing to change.

Sources of the metric search: [Screening peers softly (Iyer et al.)](https://khwaja.scholars.harvard.edu/resource/screeningpeerssoftlykhwajapdf), [Weibull racing survival on Prosper data (arXiv 1911.01827)](https://arxiv.org/pdf/1911.01827). Neither defines a task or metric for this file.

</details>

<details><summary>Column audit</summary>

**Column audit: prosper_loan_data (column-auditor, 2026-11-30)**

Prediction point (definition): an investor decides on a Prosper listing when it is posted (2011-2012, Prosper sets the
rate at listing). Inputs read: `dataset.py`, the record, the builder report, the probe outputs, Prosper's Data Export
Specification v1.2.7 (PDF), Udacity's dictionary wording quoted in the
definition.
Cleaned frame: 30,996 rows, 52 features + `MemberKey` (split only) + `Default`.

**Files**

The release is Udacity's single course file `prosperLoanData.csv`; `_load_raw` reads it. Prosper's own Data Export
(Listing, Loan, Bid, LoanPerformance objects, unfunded listings, `AmountRequested`, `VerificationStage`,
`BorrowerMaximumRate`) needs a Prosper account and is not public; the record already names it ("better data at Prosper
behind an account"). No file left out without a reason.

**Problems, ranked**

1. **`MonthlyLoanPayment` is overwritten after the outcome (LEAK-10, Must; remedy LEAK-7).** 198 kept loans have a
   payment of 0 (impossible at listing): 194 `Completed`, 3 `Defaulted`, 1 `FinalPaymentInProgress`; default rate 1.0%
   against 7.2%. They sit in 2011-01/02 (50) and in every test month (144 rows, 11-23 a month; **0 of 144 default**),
   none from 2011-04 to 2012-02: a field zeroed for loans paid off at some point of the export, not a listing value.
   124 more loans are more than 1% below the amortized payment (median -6.6%; 97 `Completed`, default 2.4%): the
   payment was re-set after prepayment. The stored value equals the amortization of `LoanOriginalAmount`,
   `BorrowerRate`, `Term` within 1% for 98.96% of loans (median relative difference 1e-5). Size: small (a variant with
   the payment recomputed, together with the requested amount of problem 3, scores mean ROC AUC 0.7266 against 0.7264
   shipped, LightGBM 300 trees x 3 seeds on the nine test months), but the mechanism is certain and the size does not
   decide (LEAK-5). Mildest remedy: recompute `MonthlyLoanPayment` from amount, rate and term for every row (or drop
   it as a function of those three).

2. **`DateCreditPulled` is not "a second copy of its time" (claim refuted); 4.3% of loans carry a credit profile pulled
   after the listing was created (question for the curator, USE-3 / LEAK-10).** Pull minus listing creation:
   26,324 loans within a day; 3,341 pulled 1-30+ days before the listing (default 10.0%); 1,331 pulled 1-324 days
   after it (default 4.3%; their listing-to-origination time is median 60 days against 7 overall; the pull is never
   after origination). The lag carries signal: added as a feature it lifts mean ROC AUC 0.7264 -> 0.7319 (+0.0055).
   The shipped frame does not contain the lag (dropping the column is right, its post-creation part is set after the
   prediction point), but for those 1,331 loans the bureau fields (and possibly the rating, score and rate, if
   Prosper re-priced on the re-pull; untestable here) are values from after the listing was created, still before
   funding. Remedy: correct the curation note (the pull is the listing's own pull for 85%, an earlier one for 11%, a
   re-pull for 4.3%); the curator decides whether the prediction point is "listing created" (then those rows are a
   small late-pull mismatch, note it) or "listing live to investors" (then they fit). No drop proposed.

3. **`LoanOriginalAmount` is the funded amount, and its precision marks partial funding (LEAK-10 / LEAK-7, Should).**
   817 kept loans (2.6%) funded 70-99.99% of the request (default 8.1% vs 7.2%). A funded amount that is not a
   multiple of $25 identifies 92.5% of them (75% of such amounts are partial fundings; funded amounts of partial loans
   are round thousands 0.7% of the time vs 75% for full ones): the crowd's funding result, set when the listing
   closes, is legible in the feature. The definition notes this and keeps it. The exact fix is cheap: the requested
   amount `LoanOriginalAmount / PercentFunded` (an integer for 98.3% of rows, a round thousand for 49% of the partial
   ones) is known at listing; measured gain of the funded amount over the requested: none (0.7264 vs 0.7266). Mildest
   remedy: ship the requested amount (with the payment of problem 1 recomputed from it) and drop the note; keeping the
   note is defensible given no measured gain.

4. **`LenderYield` is an exact copy of `BorrowerRate` (CLEAN-5, Should).** `LenderYield - BorrowerRate = -0.0100` in
   all 30,996 rows (the 1% servicing fee). Remedy: drop `LenderYield`. Related, no action: `EstimatedReturn =
   EstimatedEffectiveYield - EstimatedLoss` exactly (max difference 6e-17); a derived column of two, not a copy of one
   (CLEAN-5 does not apply), but the curation note's list of "Prosper's own assessment" fields should say so.

5. **Recording conventions drift within the history (note only, as recorded).** `ListingCategory` "Other" falls from
   22-26% (2011) to 8-10% (2012, categories added); `EmploymentStatus` "Full-time" fades from 13-16% to 3% beside
   "Employed" (both coded throughout, no break); `CurrentlyInGroup` 5.9% -> 1.5% (already noted);
   `ScorexChangeAtTimeOfListing` mean +21 (2011-01) -> about -16 (2012). No column starts or stops being recorded:
   monthly missing shares are flat (`DebtToIncomeRatio` 7.8-14.9%, `IncomeRange` 0.7-2.5%,
   `ScorexChangeAtTimeOfListing` 54-78%, the share without an earlier Prosper loan).

Tested and fine (no finding):
* **Earlier Prosper loans are as of listing.** `TotalProsperLoans` equals the borrower's loans in the file originated
  before the listing in 30,995 of 30,996 rows; for the 10,076 rows whose borrower takes a later loan in the file it
  never counts it. `ProsperPrincipalBorrowed` equals the sum of the earlier amounts in 99.6%. `TotalProsperPaymentsBilled`
  tracks the months from the earlier loans' origination to this listing (median |diff| 0.7) not to the snapshot (3.1).
  Missing = none holds (every missing row has no earlier loan), so `fillna(0)` is right (CLEAN-10).
* **No profile looked up later for the whole borrower.** Across the 4,048 borrowers with 2+ kept loans the bureau
  fields change between loans (`CreditScoreRangeLower` one value for only 17% of them, `RevolvingCreditBalance` 2%,
  `EmploymentStatusDuration` 0.2%); `IsBorrowerHomeowner` is constant within kept borrowers but varies for 13% of
  borrowers with listings over 2+ years in the full file.
* **Prosper's rating, score, estimates and rate** are listing fields (spec: rating/score "at the time the listing was
  created"; rate "the rate the borrower pays if the loan were to close at this point in time"); after 2010 the rate
  takes a median of 3 values per month x rating x term. Legitimate inputs (USE-6, LEAK-37). `ProsperScore` 1-10 as in
  the spec; its monotone default rate (15.4% at 1, 0.5% at 10) is the score working, not a leak (the check warning).
* Ordinal orders match the dictionary (`ProsperRating` HR..AA; `IncomeRange` $0..$100,000+); "Not employed" ->
  missing removes exactly the 500 rows with `EmploymentStatus` "Not employed" and income 0. The dtype probe flags only
  `IncomeRange` open_end, already ordinal.

**Column table**

| column | meaning (spec / dictionary) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| ListingCreationDate | listing creation date | yes (the time) | datetime | fine (time basis) | - |
| Term | loan length, months (12/36/60) | yes | int | fine | - |
| BorrowerAPR | APR incl. fees | yes (set at listing since 2011) | float | fine | USE-6 |
| BorrowerRate | borrower interest rate | yes | float | fine | USE-6 |
| LenderYield | rate minus 1% servicing | yes | float; = BorrowerRate - 0.01 in every row | cleaning: drop (copy) | CLEAN-5 |
| EstimatedEffectiveYield | rate - servicing - est. uncollected interest + late fees | yes | float | fine (recalibrated in late 2012, noted) | USE-6 |
| EstimatedLoss | estimated annualized loss | yes | float | fine | USE-6 |
| EstimatedReturn | estimated annualized return | yes | float; = EEY - EstimatedLoss exactly | fine; say so in the note | CLEAN-5 n/a |
| ProsperRating | Prosper rating at listing | yes | ordinal HR<E<D<C<B<A<AA | fine | USE-6 |
| ProsperScore | custom risk score 1-10 at listing | yes | float 1-10 | fine | USE-6 |
| ListingCategory | purpose code 0-20 | yes | decoded categorical; "Other" 25% -> 9% in 2012 | fine, drift noted | CLEAN-12 |
| BorrowerState | state at listing | yes | categorical, 48 | fine | - |
| Occupation | stated occupation | yes | categorical, 66 | fine | - |
| EmploymentStatus | employment status | yes | categorical, 7; Full-time fading beside Employed | fine, note | - |
| EmploymentStatusDuration | months in status | yes | float, 4 missing | fine | - |
| IsBorrowerHomeowner | verified homeowner at listing | yes | bool | fine (varies over a borrower's history) | - |
| CurrentlyInGroup | in a group at listing | yes | bool | fine (noted remnant) | - |
| CreditScoreRangeLower | bureau score band, recent inquiry | yes for 95.7%; re-pulled after creation for 4.3% | float 600-880 | question (problem 2) | USE-3 |
| FirstRecordedCreditLine | first credit line date | yes | datetime (declared) | fine | - |
| CurrentCreditLines | current credit lines | as CreditScoreRangeLower | float | as problem 2 | - |
| OpenCreditLines | open credit lines | as above | float | as problem 2 | - |
| TotalCreditLinespast7years | lines in 7 years | as above | float | as problem 2 | - |
| OpenRevolvingAccounts | open revolving accounts | as above | int | as problem 2 | - |
| OpenRevolvingMonthlyPayment | revolving payment | as above | float | as problem 2 | - |
| InquiriesLast6Months | inquiries 6 months | as above | float; never > TotalInquiries | as problem 2 | - |
| TotalInquiries | inquiries | as above | float | as problem 2 | - |
| CurrentDelinquencies | current delinquencies | as above | float | as problem 2 | - |
| AmountDelinquent | amount delinquent | as above | float | as problem 2 | - |
| DelinquenciesLast7Years | delinquencies 7 years | as above | float | as problem 2 | - |
| PublicRecordsLast10Years | public records 10 years | as above | float | as problem 2 | - |
| PublicRecordsLast12Months | public records 12 months | as above | float (rare-rate info, noted by check) | as problem 2 | - |
| RevolvingCreditBalance | revolving balance | as above | float | as problem 2 | - |
| BankcardUtilization | bankcard utilization | as above | float, max 2.23 (unusual, stays) | as problem 2 | CLEAN-11 |
| AvailableBankcardCredit | available bankcard credit | as above | float | as problem 2 | - |
| TotalTrades | trades | as above | float | as problem 2 | - |
| TradesNeverDelinquentShare | share of trades never delinquent | as above | float 0-1 | as problem 2 | - |
| TradesOpenedLast6Months | trades opened 6 months | as above | float | as problem 2 | - |
| DebtToIncomeRatio | DTI at listing, null if unavailable, capped 10.01 | yes | float, 11% missing (flat by month), cap noted | fine | - |
| IncomeRange | stated income band | yes | ordinal; "Not employed" -> missing (500 rows) | fine | CLEAN-14 |
| IncomeVerifiable | borrower has income documents | yes | bool | fine | - |
| StatedMonthlyIncome | stated monthly income | yes | float; max 1.75M (unusual, stays) | fine | CLEAN-11 |
| TotalProsperLoans | Prosper loans prior to listing | yes (tested) | float; null -> 0 | fine | CLEAN-10 |
| TotalProsperPaymentsBilled | payments billed prior to listing | yes (tested) | float; null -> 0 | fine | CLEAN-10 |
| OnTimeProsperPayments | on-time payments | yes (tracks billed) | float; null -> 0 | fine | LEAK-34 |
| ProsperPaymentsLessThanOneMonthLate | payments <31 days late | yes | float; null -> 0 | fine | LEAK-34 |
| ProsperPaymentsOneMonthPlusLate | payments 31+ days late | yes | float; null -> 0 | fine | LEAK-34 |
| ProsperPrincipalBorrowed | principal borrowed prior to listing | yes (tested, 99.6% exact) | float; null -> 0 | fine | CLEAN-10 |
| ProsperPrincipalOutstanding | balance at listing creation | yes (spec) | float; null -> 0 | fine | CLEAN-10 |
| ScorexChangeAtTimeOfListing | score change since last Prosper loan | yes | float; missing = no prior loan (70%) | fine | - |
| LoanOriginalAmount | funded amount | at close for 2.6% (partial funding legible in precision) | int | leak, weak: ship requested amount | LEAK-10, LEAK-7 |
| MonthlyLoanPayment | monthly payment | **no** for ~1%: zeroed (198) or re-set (124) after payoff | float | leak: recompute from amount, rate, term | LEAK-10, LEAK-7 |
| Recommendations | recommendations at listing creation (dictionary) | yes | int | fine (noted remnant) | - |
| MemberKey | borrower id | - | string; split only, then dropped | fine | LEAK-33 |
| Default | target | - | Yes/No | - | - |

Dropped columns checked: all `LP_*`, `ClosedDate`, `LoanCurrentDaysDelinquent`, `LoanFirstDefaultedCycleNumber`,
`LoanMonthsSinceOrigination`, origination date/quarter, funding fields, identifiers, `CreditGrade`, `ProsperRating
(numeric)`, `CreditScoreRangeUpper` are correctly dropped; `DateCreditPulled` correctly dropped but for a wrong stated
reason (problem 2).

</details>

<details><summary>Split audit</summary>

**Split audit: prosper_loan_data (split-auditor, 2026-11-30)**

**Verdict: right, with notes.** The leaf, the time column, the windows, the floor, the repeat-borrower filter and the missing gap all hold up when I check them on the data. No gap is needed because of SPLIT-10's fixed-horizon clause, and the definition should say so (note 1). One claim in the splits comment is half wrong: Prosper's own risk mix does not explain the late-2012 fall in the default rate (note 2). Neither note changes the split.

LightGBM runs used 300 trees, 4 threads.

**Tree walk (SPLIT-36)**
The record says `Dated Event Log`, and the use case scores listings posted later than the data, so the link is LOG.meets.
- ORDER.order: yes. `ListingCreationDate` is recorded.
- ORDER.windows: yes. Nine monthly windows keep at least 50% of the rows for training.
- ORDER.small: no. The table holds 30,996 rows and 9 windows.

That reaches **L-ORDER.windows**. The definition names the same leaf, and the temporal split matches it. No exception is needed (see note 1).

**Checks with numbers**
| Check | Result |
|---|---|
| Time column = prediction point (USE-3) | Yes. `ListingCreationDate` is when the listing is posted. Since 2011 Prosper sets the rate at listing, so the rate and rating are known then. Origination follows a median of 7 days later (90% within 21 days, 99% within 89). The listing time copies (`ListingNumber`, `DateCreditPulled`) are dropped. |
| Inputs issued ahead of the time column | None. |
| Floor (SPLIT-14) | The oldest window, April 2012, trains on 51.6% of all rows, or 50.7% after the borrower filter. The other windows train on 56.8% to 96.7%. No window is under half. March 2012 would train on 46.8%. |
| Least test window | December 2012: 1,017 loans and 55 defaults. Every window has at least 33 scored units and at least one positive. |
| Window count (SPLIT-15) | 9 windows, which meets the target of 9. Every window is a month walking back from the newest. The reason the splits comment should state: no month before April 2012 keeps 50%, so windows in 2011 or spread over two years are not possible. |
| Newest period complete | December 2012 holds 32.9 listings a day, against 58.0 in October and 48.5 in November (57% of October). This is not a release cut. The file runs to March 2014, and January and February 2013 are just as low (35.1 and 39.5 a day) before March 2013 recovers to 55.2. It is a real dip in Prosper's volume. |
| Censoring of the 12-month label at the release end | None found. Charge-offs close at their cycle: the median of close-date months minus cycle is about 0 in every month. The latest December 2012 default closed on 2014-01-17, seven weeks before the 2014-03-11 snapshot. A label built from close dates matches the cycle label month by month (Dec 5.51% vs 5.41%, Nov 5.91% vs 5.91%). The builder's pseudo-snapshot test agrees: 98.3% of 2011 defaults were visible within 15 months. |
| Unmatured training labels (SPLIT-9/10) | The 12-month outcome is fixed and final for every row, so no row is in training because its outcome came early. The equal-size test is in note 1. |
| Own-entity link (SPLIT-9) | `exclude_test_entities_on="MemberKey"` drops 286 to 468 training loans (1.2% to 1.9%). The link is weak: only 6 earlier loans over the nine months defaulted within 12 months. The filter costs nothing and matches lending_club. |
| Season | April to December 2012 is tested; January to March is not. January to March 2012 would train on 36.9% to 46.8%, so only the curator's 30% exception could add them. I don't recommend it, because the count of 9 is already reached. |

**Problems, ranked**
1. **The no-gap reasoning cites the wrong clause and the wrong number (SPLIT-10, SPLIT-12; Should, wording only).** The splits comment says "No gap (SPLIT-10, the tensions row ...)" and weighs 0.695 for a 12-month gap against 0.721 without one. That difference is mostly training size, because the gap keeps only 7% to 32% of the rows. What actually removes the need for a gap is the fixed 12-month horizon: every row's label is final at release, so the newest training rows are not the early resolvers. That makes no gap an application of SPLIT-10's fixed-horizon clause, as in lt_vehicle_loan_default_prediction. lending_club differs: it predicts the final status, so it needed an exception (`L-ORDER.exception`). The clause asks the notes to state what the newest labels add at equal training size. Measured per window, with the same number of rows (1,575 to 9,576), mean of 3 seeds:

   | Training side, equal size | Mean ROC AUC over 9 windows | Range of the difference per window |
   |---|---|---|
   | Only labels known at the window start (origination + 12 months before it) | 0.6940 | baseline |
   | Random sample of all earlier loans | 0.6925 (-0.0015) | -0.033 to +0.023 |
   | Newest earlier loans | 0.6996 (+0.0055) | -0.040 to +0.044 |
   | All earlier loans (as shipped) | 0.7206 | |

   The newest labels add nothing measurable beyond noise. **Remedy:** reword the paragraph to name the fixed-horizon clause, replace 0.695 vs 0.721 with the equal-size figures, and keep the train shares a gap would leave as context. The leaf stays `L-ORDER.windows`.

2. **The splits comment says the late-2012 loans are safer; on Prosper's own risk measures that explains about a quarter of the drop (claim partly refuted; EV-6).** Default rates are 7.41% in April to August 2012 and 5.86% in September to December. Applying the April to August rate of each risk band to the September to December loans:

   | Risk measure used | Expected Sep-Dec 2012 rate | Observed |
   |---|---|---|
   | Rating (`ProsperRating`) | 7.02% | 5.86% |
   | `EstimatedLoss` deciles | 7.03% | 5.86% |

   So the mix accounts for about 0.4 points and about 1.2 points happen within the same risk bands. Within ratings, D falls from 9.2% to 6.1%, E from 11.2% to 8.3% and C from 6.1% to 4.8%. September and October 2011 also ran below their `EstimatedLoss` expectation (6.2% and 6.4% against 7.9% and 7.4%), so part of it may be seasonal. Censoring is ruled out (see the table above). The drop is real, and testing it is exactly what the windows are for. **Remedy:** reword the sentence, e.g. "the rate falls within rating bands too; Prosper's estimated loss accounts for about 0.4 of the 1.5 points". This is not a split change.

3. **Minor wording.** The comment says the oldest window trains on 1,575 loans with a 12-month gap, "10% of its training side". That number counts loans by origination + 12 months; cut by listing date, a 12-month gap leaves 6.7% of all rows for April and 32.5% for December. Both readings fail the floor either way. The record's collection tag `Target: Varying Delay` describes the source's `LoanStatus`; the shipped target has a fixed 12-month delay, which the curator may want to tag instead.

**Horizon (for the record's `**Horizon:**` block)**
- **Verdict:** keep 1-month windows × 9 (April to December 2012), no gap, expanding training sides from January 2011.
- **Window length and refit cadence:** one month. The source is silent: Prosper's Data Export is a nightly snapshot with no release cadence (lending_club's quarter came from its quarterly release, which Prosper lacks). The investor scores each listing as it is posted, within the 14-day listing period, so the window is the refit cadence and not a forecasting horizon. The month is **our assumption**.
- **Gap and label delay:** the label is known 12 monthly cycles after origination, which is a median of 7 days after listing, plus the charge-off closing. The delay comes from the task's definition, so it is **stated**. Gap 0 is an application of the fixed-horizon clause, as measured in problem 1. A 6-month gap keeps only October to December at 51.6% to 62.2% of the rows and still does not cover the 12-month delay. A 12-month gap keeps 6.7% to 32.5%, under the floor.
- **Period covered:** the history starts in January 2011, when Prosper started setting rates itself (stated, measured by the builder). It ends in December 2012, the last month whose loans all have 12 months of follow-up at the 2014-03-11 snapshot (stated). The test windows are the nine newest months that keep at least 50% of the rows for training.

| Option | Windows | Train share | Test window size | Note |
|---|---|---|---|---|
| **1 month × 9, gap 0 (implemented)** | Apr to Dec 2012 | 51.6% to 96.7% (50.7% after the borrower filter) | 1,017 to 1,920 loans, 55 to 146 defaults | reaches the target of 9 |
| 2 months × 4, gap 0 | May-Jun, Jul-Aug, Sep-Oct, Nov-Dec 2012 | 56.8% to 92.0% | 2,472 to 3,775 loans, 141 to 277 defaults | 4 of 9 windows, no gain in test rows (SPLIT-17 not triggered) |
| 3 months × 3, gap 0 | Q2, Q3, Q4 2012 | 51.6% to 86.2% | 4,271 to 5,595 loans, 251 to 383 defaults | 3 of 9 windows; fits a quarterly refit, which no source names |
| 1 month, 12-month gap | none valid | 6.7% to 32.5% | as implemented | breaks the floor (SPLIT-14) |

**Recommendation:** keep the implemented row, and ask the curator to sign off on the month as the assumed refit cadence.

**Precedents**
- lending_club: the same use case, the same borrower filter. Its no-gap was an exception because it predicts the final status; here the fixed horizon makes no gap an application. That difference is consistent and should be stated (problem 1).
- lt_vehicle_loan_default_prediction: a fixed horizon with gap 0 as an application, with its gain given at equal size. This definition follows it once the equal-size figures are added.
- alfa_battle_2_0_task_2: its borrower filter removed a strong shortcut (95% default after an earlier default). Here the link is weak, so the filter is a precaution and costs nothing.

**Attacks that found nothing**
- No release-end cut, in either row volume or label censoring.
- No time column set before the prediction point.
- No input issued ahead of the time column.
- No early-outcome selection on any training side.
- No unseen categories in the chosen windows: 0.0 on every one. Only January 2012 and December 2011, which are not chosen, show an unseen `Term`.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: prosper_loan_data (2026-11-30)**

Actor: a credit analyst at an investor buying whole or fractional Prosper loans (notes), deciding listing by listing
whether to fund at the rate Prosper set. Second actor: Prosper's own credit-risk team.

Measurements: untuned
LightGBM (300 trees, the builder's settings), the nine shipped monthly windows Apr-Dec 2012, the shipped
repeat-borrower filter, mean over windows.

**Fit: approximate (agree with the shipped `fit`)**

The inputs are what I see on a Prosper listing in 2011-2012 and one row is one funding decision. Two gaps keep it
from direct. First, the training side holds 12-month outcomes I would not yet have when I refit (no gap). Second,
default within 12 cycles covers only about a third of the losses I take. `fit_reason` already names both (USE-8).

**The five questions, as the investor**

1. **Inputs at the moment.** Yes. The bureau profile pulled for the listing, stated income and employment, Prosper
   history, amount, term, purpose, Prosper Rating, Prosper Score, estimated loss and return, and the rate are all on
   the listing page when I decide. The post-listing fields are correctly dropped (`LP_*`, funding counts,
   `PercentFunded`, origination date).
   - Missing inputs I would always have: the listing's free-text description and the borrower's answers to investor
     questions. These are minor because the export does not carry them.
   - One input I would not have: `LoanOriginalAmount` is the funded amount, so for 2.6% of loans it was set at close.
     Partially funded loans default at 8.1% against 7.2% for fully funded ones, mixed within grade (HR 20.6% vs 12.7%,
     C 2.8% vs 5.9%; about 70-200 loans per cell). The signal is weak. The clean fix is cheap: the requested amount is
     `LoanOriginalAmount / PercentFunded`, and `MonthlyLoanPayment` scales with it.
   - Keeping Prosper's rating, score, estimates and rate is right for this actor (USE-6). They are the price I am
     offered, and my model's job is to find where that price is wrong. lending_club and bondora_p2p_loan_default leave
     the platform's grade out because their actor is the platform before it prices the loan. That is a different
     actor, so there is no inconsistency. Prosper's credit-risk team (actor 2) would want those fields out, which is
     the bondora setup.
2. **Target.** A proxy (USE-5). I act on expected return: rate minus probability of default times loss given default,
   with the timing of the loss. On unsecured consumer loans the loss given default is close to 100% of the
   outstanding principal, so early charge-offs cost me the most. Default within 12 cycles therefore targets the
   costliest defaults, but not most of them. On matured 36-month loans listed Jul 2009-Dec 2010 (7,630 loans, 16.4%
   lifetime default), only **35.4%** of lifetime defaults fell in the first 12 cycles, and 72.9% by cycle 24. A
   12-month PD is the standard horizon and the only one this snapshot supports for 2011-2012, so I accept it. The
   README should state the 35% so nobody reads the target as "the loan goes bad". I want a probability, not a class.
3. **Row and test data.** One row is one note decision. Each test month is the next month's new listings, which is
   what I face. The repeat-borrower filter removes training loans I would actually have (a borrower's earlier loans
   are visible to me, and their history is already a feature). It changes 1.2-1.9% of the training side, so it is
   harmless, but it is a benchmark convention, not part of my setting.
   - Only funded listings are in the data. I decide before funding is known, so I also see listings that never fund.
     Those have no outcome, and loans I can actually buy are funded by definition, so this selection is shared with
     my setting.
4. **Would I use it, and what would make me trust it?** Yes, as a screen over Prosper's price, if it beats the rate
   *within* a grade. Within-grade ROC AUC (mean over Prosper Ratings and windows):

   | Score | Overall ROC AUC | Within-grade ROC AUC |
   |---|---|---|
   | LightGBM, as shipped | 0.721 | 0.614 |
   | `BorrowerRate` alone | 0.691 | 0.580 |

   The model's edge over Prosper's price is real but modest, which matches what P2P investors report. Distrust comes
   from the training labels (gap 1 below) and from Prosper's mid-2012 recalibration of its estimates (builder: PSI up
   to 1.6).
5. **Metric.** **Partly.** ROC AUC ranks loans, but my decision needs a calibrated PD to compare against the yield
   (expected return = yield − PD × LGD), and I need it per loan at whatever cut-off my cash allows. The overall AUC
   credits a model for re-learning Prosper's grade: 0.721 overall against 0.614 within grade.
   - My choice is **`log_loss`**, a strictly proper rule (MET-8): it scores both the PD level and the ranking, which
     is what an expected-return decision consumes. Shipped model 0.2305 against 0.2462 for the training base rate.
   - No source fixes a threshold, cost or k, so no threshold metric applies (MET-6, MET-7).
   - Imbalance (7.2%) is no reason for average precision (MET-9). I fund many loans, not only the top few.
   - `roc_auc` as the binary fallback is defensible under MET-8 and MET-1. I would accept it, with `log_loss` as my
     preference.

**Gaps, ranked by how much they change the task**

1. **No gap: training labels I would not have** (draft issues 3 and 2 together). When I refit at the start of April
   2012, I know the 12-month outcome only of loans that originated before April 2011. As shipped, the model trains on
   2011-2012 loans with labels that matured up to a year after the window starts. Measured:

   | Training design | ROC AUC | Log loss | Training rows |
   |---|---|---|---|
   | Shipped: all earlier loans, no gap, 2011 start | 0.721 | 0.2305 | 22,639 mean |
   | 12-month gap, 2011 start (builder) | 0.695 | n/a | 10-32% of the training side |
   | **12-month gap, history from 2009-07, auction-era rate fields blanked** | **0.705** | **0.2364** | 12,744 mean, 56% of shipped (9,106 oldest window, 17,166 newest) |
   | Naive "as known at window start" (immature loans labelled 0), 2011 / 2009 start | 0.613 / 0.609 | 0.597 (2011) | n/a |

   - Prosper Rating, Score and EstimatedLoss are present for 100% of loans from 2009Q3, so the July 2009 start keeps
     every assessment input. Only the auction-era rate fields need blanking (the builder's reason for the 2011 start:
     the rate was set at listing close).
   - The naive labelling is not what a practitioner does. I would drop immature loans, which is the gap design.
   - A practitioner's model is the gap design. It is also bondora_p2p_loan_default's (gap=12, a P2P platform, a
     12-month default, fit direct).
   - Options for the curator:
     - (A) As shipped: no gap, fit approximate naming it.
     - (B) gap=12 with history from 2009-07-01 and `BorrowerRate`, `BorrowerAPR`, `LenderYield`,
       `EstimatedEffectiveYield` and `EstimatedReturn` blanked before 2011. The fit could then move toward direct,
       and the task mirrors bondora. Whether the oldest window (9,106 training loans) passes the training-share floor
       is the split auditor's call.
     - (C) gap=12 on the 2011 history: below the floor (builder).
   - **Recommendation: B.**
2. **Horizon** (draft issue 1). 12 months covers 35% of lifetime defaults on 36-month loans. The alternatives are
   worse: 24 months keeps only about 16k loans of 2011Q1-2012Q1, and the full term means auction-era loans only.
   Recommendation: keep 12 months as shipped, and add the 35% figure to the target note.
3. **Metric:** as in question 5. `log_loss` preferred, `roc_auc` acceptable.
4. **`LoanOriginalAmount` set at close for 2.6%** (draft issue 6). Weak effect. Option: replace it with the requested
   amount (amount / `PercentFunded`) and rescale `MonthlyLoanPayment`; or keep as shipped with the note. I would make
   the replacement: it costs one line and removes the only input I would not see.
5. **Prosper's assessment as inputs** (draft issue 4). Keep as shipped (USE-6). This is the investor's use case, and
   the lending_club and bondora omission serves a different actor. The README could say this in one sentence so the
   difference does not read as inconsistency.
6. **Window length** (draft issue 5). Monthly as shipped. An investor's model is refreshed at least monthly, and
   quarterly windows give only 3 splits. No change.
7. **Repeat-borrower filter** (draft issue 6). Harmless (1.2-1.9% of training). It removes loans I would have, but
   the convention matches lending_club. No change.

**What an expert in the domain would change**

- Train only on loans whose 12-month outcome is known at the refit, and extend history back to July 2009 to afford
  this (gap 1, option B).
- Feed the requested amount, not the funded amount.
- Judge models by calibrated PD (`log_loss`) and by lift within Prosper's grades, not by overall ranking alone.
- State in the README that the 12-month label captures about a third of lifetime defaults.

**Sources**

- `dataset.py` and the builder report.
- Prosper Data Export Specification v1.2.7, as quoted in `dataset.py`: rating and score "assigned at the time the
  listing was created", and `LoanFirstDefaultedCycleNumber`.
- Sibling definitions `lending_club/dataset.py` and `bondora_p2p_loan_default/dataset.py`.
- Knowledge files: `use_case.md` (USE-1, USE-3, USE-5, USE-6, USE-8, USE-10) and `metrics.md` (MET-1, MET-6 to
  MET-9).
- My own measurements (LightGBM on the nine shipped windows).
- Domain practice: P2P note investors price by expected return against the platform's grade, unsecured consumer
  loans lose nearly all outstanding principal at charge-off, and 12 months is the usual PD horizon. These are general
  practice; no web page was fetched for this review.

</details>

<details><summary>Blind review</summary>

**Blind review: prosper_loan_data (target `Default`)**

**Verdict: include with changes.** It is a real, useful credit-risk task with honest listing-time features and modest signal. But the label has no fixed horizon: loans from late 2012 were watched for far less time than loans from early 2011. Under a temporal split, that turns part of the test into "not yet defaulted" rather than "did not default".

**The task as I understand it**

The data are Prosper peer-to-peer loans listed from 2011-01-01 to 2012-12-31: 30,996 rows, 52 features and a binary `Default` (2,226 Yes, 7.2%). The prediction is made by an investor or by Prosper's underwriting team when a listing goes live. The decision is whether to fund the loan, or at what rate and grade to price it. Every feature I can match to the source dictionary is a listing-time or credit-pull field ("at the time the listing was created" / "at the time the credit profile was pulled"). The post-origination columns (`LP_*`, `LoanCurrentDaysDelinquent`, `LoanMonthsSinceOrigination`, `ClosedDate`, `LoanFirstDefaultedCycleNumber`, `Investors`, `PercentFunded`) have all been dropped. This is a real use.

**Concerns, most serious first**

**1. The label has no fixed horizon (right-censoring), and the temporal split makes it worse**
- The source is a single snapshot (the Udacity/Kaggle export, March 2014). `LoanStatus` is defined there as "The current status of the loan: Cancelled, Chargedoff, Completed, Current, Defaulted, FinalPaymentInProgress, PastDue". The 30,996 rows match roughly all Prosper originations in 2011 and 2012, so loans that were still `Current` must be in the data as `No`.
- How much time a loan had to default depends on when it was listed. A 36-month loan from 2011Q1 was nearly finished by the snapshot. A 36- or 60-month loan from 2012Q4 had about 15 months.
- Default rate by quarter and term (computed from the data):

| quarter | 12 m | 36 m | 60 m |
|---|---|---|---|
| 2011Q1 | 0.078 | 0.074 | 0.012 |
| 2012Q1 | 0.027 | 0.075 | 0.083 |
| 2012Q3 | 0.037 | 0.071 | 0.067 |
| 2012Q4 | 0.026 | 0.068 | 0.048 |

- The 60-month rate drops from 8.3% (2012Q1) to 4.8% (2012Q4). Across the 9 test windows I rebuilt, the test default rate falls from 7–9% to 5.7–6.0% in the last two. The last windows are the ones scored on the least mature labels.
- I could not see how `Default` was derived (whether from Chargedoff+Defaulted, with or without PastDue, with or without Current).
- **Change:** give the label a fixed horizon. The source has `LoanFirstDefaultedCycleNumber` and `LoanOriginationDate`, so "charged off / defaulted within 12 (or 18) payment cycles" can be built, and only loans with at least that much exposure before the snapshot kept. The other option is to restrict to 36-month loans and stop at listings old enough to have matured. Either way, document the definition in task.md.

**2. `MonthlyLoanPayment == 0` looks like an outcome artefact**
- 198 rows have a monthly payment of 0 on loans of $2,000–$15,000 at 5.7–32% rates. That is impossible at listing time. Their default rate is 1.0% (2/198), against 7.2% overall.
- My guess is that the field was recomputed after payoff or cancellation, which would make it a small post-outcome leak.
- **Change:** set 0 to missing, or recompute the payment from amount, rate and term, which is the payment actually known at listing.

**3. Repeat borrowers span train and test**
- There is no borrower key. Matching on first credit line, state, occupation and stated income gives 2,561 groups covering 5,224 rows (17%). Their listings are a median of 297 days apart, and the later row usually has `TotalProsperLoans` raised by one.
- The labels are not copies (183 groups have mixed labels), so this is mild. But the earlier loan's label can be resolved after the later listing date, which is lookahead under a temporal split.
- **Change:** accept it and note it, or, if the source `MemberKey` is available, group by borrower inside the temporal split.

**4. Redundant and derived columns**
- `LenderYield = BorrowerRate − 0.01` on every row. `EstimatedReturn = EstimatedEffectiveYield − EstimatedLoss` on every row.
- `BorrowerAPR`, `ProsperRating`, `ProsperScore` and `EstimatedLoss` are Prosper's own risk outputs. They are legitimate inputs, because the investor sees them, but the benchmark is then "improve on Prosper's model". That is a fair task.
- **Change (optional):** drop `LenderYield` and `EstimatedReturn`. They are exact linear copies.

**5. Small preparation points**
- `IncomeRange` is NaN for exactly the 500 "Not employed" rows. The source category "Not employed" was turned into missing. That is harmless but loses its meaning, so keep it as a level.
- `DebtToIncomeRatio` is NaN on 3,397 rows, which match `IncomeVerifiable == False` (3,390). These rows default at 12.7% against 6.5%, so the missingness is informative and should stay. 36 rows sit at the cap of 10.01.
- 529 rows have `StatedMonthlyIncome == 0`, and one is about $1.75M a month. Those are plausible self-reports, so leave them.
- The dtypes are sensible: categoricals, bools, and datetimes for `ListingCreationDate` and `FirstRecordedCreditLine`. Methods need to handle the datetime columns, for example `FirstRecordedCreditLine` as an age at listing.
- No weight column is declared, so there is nothing to judge there.

**Signal and difficulty**

Temporal windows (expanding train, 2-month test windows), test AUC:

| test window start | n test | positives | LightGBM | LightGBM without date | `EstimatedLoss` alone |
|---|---|---|---|---|---|
| 2011-07 | 1,932 | 172 | 0.698 | 0.676 | 0.662 |
| 2011-11 | 2,634 | 213 | 0.724 | 0.711 | 0.682 |
| 2012-03 | 3,125 | 244 | 0.724 | 0.707 | 0.694 |
| 2012-07 | 3,775 | 277 | 0.736 | 0.729 | 0.683 |
| 2012-09 | 3,619 | 216 | 0.766 | 0.761 | 0.711 |
| 2012-11 | 2,472 | 141 | 0.687 | 0.690 | 0.670 |

- Random 5-fold AUC is 0.733.
- The task has signal, is not trivial, and the learned models beat Prosper's own estimate by about 0.03–0.05 AUC.
- Each test window has about 140–280 positives, enough to score but noisy at the window level.

**What I could not check**

- How `Default` was built from `LoanStatus`, and the snapshot date. Neither appears in task.md.
- The Kaggle page did not render (JavaScript), so I could not confirm the mirror's description or licence. The Prosper PDF specification could not be read as text on this machine. Field definitions come from the widely used "Prosper Loan Data – Variable Definitions" sheet. The licence and redistribution terms of the Prosper export are unverified.
- Whether `ProsperScore` was ever recomputed after listing. The full Udacity file is known to hold duplicated listings that differ only in `ProsperScore`. Here there are no duplicate rows (0 exact duplicates; one shared timestamp).
- The true borrower identity, since `MemberKey` is absent.

</details>

<details><summary>Task gamer</summary>

**Task gamer report: prosper_loan_data (Default within 12 payment cycles, temporal, 9 monthly test windows Apr-Dec 2012)**

**Verdict:** I found no participant exploit worth more than about 0.003 AUC on average. The one real leak, a later loan by the same borrower, is strong per row but reaches few test rows. The larger issue is in the split: the shipped training sets use about 12 months of labels that were not yet known at the test windows' prediction point, and that adds about 0.04 AUC over a model that could actually be deployed.

Honest baseline: untuned LightGBM on `features()`, 0.7170 mean AUC. Per split r0..r8 (Dec..Apr 2012): 0.679 0.664 0.766 0.767 0.699 0.720 0.708 0.740 0.710. Adding a random column gives 0.7178, so the noise is about ±0.001 on the mean and ±0.01–0.02 per split.

**Exploits, ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Training rows whose 12-cycle label was not known at the test window's start. The shipped split has no gap, so the last ~12 months of training labels came from the future. | 0.6754 (train only on rows listed ≥13 months before test start); 0.6529 (≥16 months, allowing for charge-off lag) | 0.7170 (shipped split) | +0.042 mean (−0.010 to +0.111) vs the 13-month cut; +0.064 mean (+0.023 to +0.119) vs the 16-month cut | No | Add an embargo of ≥13 months between train end and test start (the data covers 2011-01..2012-12, so this leaves few windows). Or accept it and state that the task scores a model trained on matured labels. |
| 2 | A later listing by the same borrower exists in `data.parquet`. The borrower is rebuilt from `FirstRecordedCreditLine`+`BorrowerState`+`Occupation`+`IsBorrowerHomeowner`. Matched test rows get their score set to 0. | 0.7170 | 0.7199 (override); 0.7194 (as features in LightGBM) | +0.003 mean (−0.004 to +0.011; +0.011 on Apr/May 2012, 0 on Dec 2012) | No: the later loan comes after the prediction point | Give the model only train + test-window rows (or only rows dated ≤ the window end). If the harness already does this, the exploit is gone: limited to rows inside the same test window, it gains nothing (0.7115). |
| – | Looking rows up in the published source (Udacity `prosperLoanData.csv`: `LoanStatus`, `LoanFirstDefaultedCycleNumber`). All 30,996 rows match exactly on `ListingCreationDate`+`LoanOriginalAmount`. | – | – | – | – | Not a task flaw (public source) |

**Flaws that hurt an honest model**

| # | Flaw | Effect |
|---|---|---|
| A | 35 rows are labelled `Yes` but have `LoanStatus = Defaulted` and no `LoanFirstDefaultedCycleNumber`. Whether they defaulted within 12 cycles cannot be determined; every other `Yes` has a cycle ≤ 12. | Label noise on 1.6% of the positives. Too small to measure. |
| B | Strong train/test drift. A classifier tells train rows from test rows with AUC 0.83–0.92, driven by `EstimatedReturn`/`EstimatedLoss`/rates (Prosper re-priced its grades) and `BorrowerState`. | No training subset helped: the last 3,000 training rows score 0.6796 and the first 3,000 score 0.6800. This is real temporal drift, not a fixable flaw. |

**Mechanisms**

**1. Immature training labels.** The target is a default at payment cycle ≤ 12. It comes from `LoanFirstDefaultedCycleNumber` in the March 2014 snapshot: cycle 1–12 gives Yes, and every Yes except the 35 in A has a cycle ≤ 12. For the December 2012 test window, the shipped training set includes loans listed up to 30 Nov 2012. Their 12-cycle outcome was not known until late 2013 or 2014. A lender scoring December 2012 listings would only have full labels for loans listed before about November 2011 (13 months), or before about August 2011 once charge-off lag is allowed for.

Training only on those mature rows drops the mean AUC from 0.717 to 0.675 (13 months) or 0.653 (16 months). The drop is largest for the earliest windows (Apr/May 2012: −0.07 to −0.12), where only 2–4k mature rows remain. Most of the gain comes from data volume, not recency: the first 3,000 and the last 3,000 training rows score the same (0.680). Even so, those rows are information a deployed model does not have.

Mildest fix: an embargo gap, or documenting that the score assumes matured labels. A deployed model would also know the early defaults among recent loans; I did not build that partial-label variant.

**2. Later loan of the same borrower.** Borrowers who default cannot take a new Prosper loan. In the source, a member's first loan that is followed by a later loan in the data defaulted 0.35% of the time, against 8.4% for single-loan members. The kit has no member id, but the key `FirstRecordedCreditLine|BorrowerState|Occupation|IsBorrowerHomeowner` recovers 3,697 rows that have a later listing, and those rows default at 0.62% (versus 0.33% with the true MemberKey).

The later row's prior-Prosper columns (`OnTimeProsperPayments`, `ProsperPaymentsOneMonthPlusLate`, `TotalProsperPaymentsBilled`) also describe how the earlier loan was paid. The gain is small for one reason: the data stops at December 2012 and the test windows are the last nine months, so few test rows have a later loan in the file (0 in Dec, 66 in Apr 2012). The per-split gain grows with the distance to the end of the data: +0.011 in Apr/May 2012, 0 in Dec 2012.

Mildest fix: the harness exposes no row dated after the test window.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Format-only features (decimal count, last digit, whole-number share, missing flags, number of missing cells, ms/second/hour of the timestamp, day of `FirstRecordedCreditLine`) | 0.6175 alone. The signal is legitimate: rate decimals encode the grade, and missing DTI/income marks unverifiable income (default rate 5.1% with 0 missing, 15.3% with 3 missing). Added to the full model: 0.7174 (+0.0004, noise). |
| Row position | 0.500 (the file is sorted by date only) |
| Next-row label agreement | 0.8664 vs 0.8667 expected by chance |
| Hour + day of week of the listing | 0.5073 |
| Each feature alone (looking for a post-listing column) | Best is `EstimatedEffectiveYield`/rates at 0.687, then `EstimatedLoss` 0.683 and `ProsperRating` 0.676. These are Prosper's listing-time pricing. No single feature comes close to the full model (0.717). The prior-Prosper-loan columns and `ScorexChangeAtTimeOfListing` are listing-time by the export spec. |
| Payment or outcome columns (`LP_*`, `LoanStatus`, `ClosedDate`, `LoanCurrentDaysDelinquent`, `LoanMonthsSinceOrigination`, `LoanFirstDefaultedCycleNumber`) | Not in the kit: removed. |
| Dropping `ListingCreationDate` | 0.7134 vs 0.7170 (noise) |
| Label censoring in the late test windows | The Dec 2012 loans have ≥12 months on book. The rate of defaults at cycles 10–12 in Oct–Dec 2012 (2.2–2.6%) matches earlier months, so the falling Yes rate (5.4% in Dec vs ~7.5%) looks like a real tightening (cycle ≤9 defaults also fall), not missing labels. |
| Copies across the split | Repeat borrowers are the only copies. Their earlier loans in training feed legitimate prior-history columns. Only later loans leak (#2). |
| Web search for Prosper "leak"/"magic feature" threads | Only the generic warning to drop post-origination payment columns, and those are already out of the kit. No competition-style magic feature exists for this file (it is an EDA dataset). |

**What I could not check**

- A deployed model with partial labels for recent loans (early defaults known before the test start, the rest censored). This would sit between 0.675 and 0.717.
- Whether the benchmark harness passes all of `data.parquet` or only the split's rows to a model. This decides whether exploit #2 exists at all.
- Whether `LoanOriginalAmount`/`MonthlyLoanPayment` (fixed at origination, a few days after listing) differ from the amount requested at listing. The source has no listing-amount column to compare against.

</details>

<details><summary>Precedent check</summary>

**Precedent checker: prosper_loan_data (2026-11-30)**

Read: the definition and record, the builder's report, the decision register (6,406 decisions, 98 flags;
read the SPLIT-9, SPLIT-10, SPLIT-14, USE-6 and LEAK-38 flags and their cases), principles.md (Tensions,
Consistent judgement, Exceptions), splits.md (SPLIT-9/10/14/15/20), split_tree.md (ORDER.windows / ORDER.exception),
use_case.md USE-6, leak_checks.md LEAK-10/38, evidence.md EV-4. Siblings: `lending_club` (record + v2), `bondora_p2p_loan_default`
(v2 in progress, still `TODO(verify)`), `lt_vehicle_loan_default_prediction`, `alfa_battle_2_0_task_2`,
`home_credit_default_risk`, `give_me_some_credit`, `loan_data`, `p2p_loan`, `lending_club_loan_data_not_fully_paid`
(the last three `No`, duplicates of lending_club; nothing to compare beyond that), the builder's per-window numbers.

**Summary**

| # | Decision | Verdict | Closest precedents |
|---|---|---|---|
| 1 | 12-month fixed horizon instead of final status | consistent, with a stated reason | bondora (same batch, 12 months), cirrhosis (5-year label, Lennart 2026-10-14), lt_vehicle (first-EMI); lending_club's matured-only final status departs only because Prosper's matured loans are auction-era |
| 2 | History from 2011-01-01 | consistent | SPLIT-20 (a break in the rules); aeolus; lending_club's 14 late fields and bondora's STOPPED_2018 (same mechanism, fields instead of rows) |
| 3 | No gap | consistent **as an application** of SPLIT-10 (lt_vehicle, Lennart 2026-11-05), not as lending_club's exception; one required number missing | lt_vehicle (application, L-ORDER.windows); lending_club / alfa (exceptions, L-ORDER.exception); bondora (gap 12) |
| 4 | Prosper's rating, score, estimates and rates kept | follows USE-6 (Must); **a pair decided the other way** (lending_club, bondora) → consistency check drafted | lending_club (grade/rate left out, no CC line), bondora (left out, cites lending_club), wisconsin premium and spanish_motor Premium kept (Andrej 2026-11-09), brazilian_ecommerce |
| 5 | Monthly windows, last nine of 2012 | consistent | SPLIT-15 (walking back needs a reason: here the only 9 months above the floor), bondora monthly; lending_club quarterly from its quarterly files |
| 6 | Repeat-borrower filter on `MemberKey` | consistent in outcome; reason worded on the wrong precedent | lending_club / alfa (strong link, filtered); lt_vehicle (weak link, not filtered) |
| 7 | `LoanOriginalAmount` (funded amount) kept with a note | **departs without a distinguishing fact** from bondora (same batch: funded `Amount` dropped, applied amount kept) → consistency check drafted | bondora; LEAK-1/LEAK-10 (timing known late, so not LEAK-38) |
| 8 | No licence | consistent if it stays a one-line note | EV-4 cases (Lennart 2026-09-23, 2026-10-21: numerai_v5_2, aeolus, corporate_credit_rating_cat, african_credit_scoring_challenge) |

No drift by one curator is involved (all siblings' relevant calls are Lennart's or Andrej's, consistent over time). The
register flags SPLIT-10 `amendment_due` (exceptions on 11 datasets) and SPLIT-9 `amendment_due` (3): decision 3, framed
as an application, adds no exception; framed as builder issue 3 frames it ("lending_club precedent; gap below
floor"), it would be the 12th and push the amendment further.

**Per decision**

**1. Target: default within the first 12 monthly cycles**

- **Consistent, stated reason.** Fixed-horizon labels on censored follow-up are the family's pattern:
  `bondora_p2p_loan_default` (same batch: default within 12 months of issue, from the source's own PD definition "within
  one year horizon"), `cirrhosis_patient_survival_prediction` (5-year binary, CC 2026-10-14, Lennart),
  `lt_vehicle_loan_default_prediction` (first-EMI default, a fixed horizon, Lennart 2026-11-05), `give_me_some_credit`
  (90+ days within two years, the source's).
- `lending_club` chose final status over matured loans only (CC 2026-10-01, Lennart: 36-month loans to 2015). The fact
  that sets Prosper apart is written down: matured loans exist only for listings before 2011, i.e. in the auction era
  (decision 2), and a 24-month horizon keeps 2011Q1-2012Q1 only. Target treatment is decided case by case, so no rule
  is departed from.

**2. History starts 2011-01-01**

- **Consistent.** SPLIT-20 asks to check the history for breaks "a change of rules or of the data collection" and keep
  a recent stretch; the end of the rate auctions (distinct rates 219-365 → 54-69 per quarter) is such a break, and before
  2011 the rate was the auction's result, known only at close (a LEAK-1 problem for an investor at listing as well).
  lending_club (issue 3 B, Andrej 2026-11-11) and bondora (`STOPPED_2018`) handle regime changes by dropping fields;
  here the change is in the meaning of fields shown in every row, so dropping rows is the matching remedy. No prompt.

**3. No gap**

- **Consistent as an application of SPLIT-10's fixed-horizon clause**, exactly lt_vehicle's case (CC 2026-11-05,
  Lennart, issue 5 B: "gap 0 is an application of SPLIT-10, not an exception ... a fixed outcome horizon removes the
  selection by the outcome but not the delay"; its leaf is `L-ORDER.windows`, as prosper declares). lending_club
  (2026-10-21) and alfa_battle_2_0_task_2 (2026-10-21) are exceptions because they have no fixed horizon (final status
  / no label dates); they sit on `L-ORDER.exception`. Prosper has the fixed horizon and the selection test (851 of 866,
  98.3%), so it belongs with lt_vehicle, and its floor problem (a 12-month gap leaves 10-32%) is a second, independent
  reason, not the one to lead with.
- **Missing number the rule and the precedent require.** SPLIT-10: "A fixed horizon does not remove the delay itself
  ... the notes give what they add at equal training size"; lt_vehicle gave +0.0018 at equal size against +0.017 raw
  ("about 90% is training size"). Prosper's 0.721 vs 0.695 compares 15,710-29,668 training loans with 1,575-9,576
  (the builder's `n_train` vs `n_known`), so it measures training size, not the unmatured labels. Needed: the
  same LightGBM on `n_known` loans drawn from all earlier loans (or from the newest earlier loans) against the `n_known`
  known-outcome loans, per window.
- **Builder issue 3 should be re-framed** from "tensions row; lending_club precedent; gap below floor" to "application
  (lt_vehicle), floor as a further fact", with options (a) application (implemented), (b) a 12-month gap with a SPLIT-14
  exception down to 30% (not reachable: oldest windows 10%), (c) record as an exception like lending_club. No
  consistency prompt needed if framed as an application.

**4. Prosper's own assessment kept as inputs**

- **Follows USE-6 (Must)**: "Anything known at the prediction point is a legitimate input, including a number the
  company itself computed ... dropping it changes the task." Same direction: brazilian_ecommerce (promised date),
  `wisconsin_local_government_property_insurance_fund` (the fund's current premium as input, Andrej 2026-11-09),
  `spanish_motor_insurance_2015_2018` (`Premium` kept, Andrej 2026-11-09).
- **But a pair decided the other way on the same question:** `lending_club` leaves out grade, sub-grade, rate and
  instalment for a use case "before the company sets its own grade" (v2 `use_case` and a code comment from the v1 era;
  no CC line or review issue on it, record grep), and `bondora_p2p_loan_default` (same batch, unreviewed) leaves out
  Bondora's rating, PD, expected loss and rate "as lending_club leaves out LendingClub's grade and rate". Three P2P
  platforms, the same question, two prediction points. Facts that can set them apart: lending_club's data is
  Sanz-Guerrero & Arroyo's *loan-granting* dataset (`LC_loans_granting_model_dataset.csv`), whose task is the
  platform's own decision; Bondora's screening notes the model fields may be "calculated by the current model"
  (rewritten after issue, a timing reason); Prosper has no source task and the dictionary says the rating and score were
  "assigned at the time the listing was created". One fact weakens Prosper's: 871 duplicate rows (2013-2014, outside
  the history) differ only in `ProsperScore`, so the score was re-assigned for some listings; worth one check that no
  2011-2012 listing shows a later score.
- Measured stake is small (0.721 with vs 0.707 without), so neither choice makes the task trivial; this is a framing
  and consistency call. Prompt below (A).

**5. Monthly windows, April-December 2012**

- **Consistent.** No source cadence (as lending_club and bondora); monthly matches bondora's choice in the same batch;
  lending_club's quarters rest on its quarterly files, a fact Prosper lacks (its export is nightly). SPLIT-15 prefers
  other years/seasons over walking back, but walking back is allowed with a reason "a history too short for others":
  here April 2012 is the first month above the 50% floor (15,710 / 30,996 = 50.7% after the filter), so the nine
  windows are all eligible months and also SPLIT-33's target of 9. The splits comment should say that the choice is
  forced by the floor (it says the numbers but not that no other months were open). The quarterly alternative (3
  windows) is SPLIT-12's sign-off, not a consistency question.

**6. Repeat-borrower filter**

- **Consistent in outcome** with lending_club (Andrej 2026-11-11, issue 2 B) and alfa_battle_2_0_task_2, which filter;
  lt_vehicle did not filter (Andrej 2026-11-27, issue 9 B: weak link on a rebuilt key, 30.6% vs 26.8%, +0.0009 as a
  feature). SPLIT-9 says a weak link "is not" a shortcut but does not forbid removing it.
- **The stated reason leans on the wrong precedent:** "as lending_club does" — lending_club filtered because the link
  was strong (60-78% default after an earlier default); here it is weak (6 earlier defaults over nine months; 4.9-8.6%
  vs 5.3-8.2%). The honest reason is "a true id makes the filter exact and it costs 1.2-1.9%"; SPLIT-9 also asks for the
  feature-noise number lt_vehicle gave. Builder issue 6 already covers it; no consistency prompt.

**7. `LoanOriginalAmount` (funded amount) kept**

- **Departs from bondora without a written fact.** bondora (same batch) drops `Amount` ("the amount funded after
  listing, below the applied amount for up to 39% of a year's loans") and keeps the applied amount. Prosper keeps the
  funded amount (and `MonthlyLoanPayment`, set from it) though for 2.6% of loans it was set when the listing closed,
  after the investor's decision. Its timing is known to be late, so LEAK-38 (undocumented timing, owner's competition
  data) does not cover it; it is a LEAK-1 / LEAK-10 question (Must), where "few rows" is no reason.
- The apparent distinguishing fact (no requested-amount column in the file) may not hold: `PercentFunded` is
  funded / requested, so the listed amount is `LoanOriginalAmount / PercentFunded` (not checked on the data: run it on
  it and check the result is a round listing amount). Prompt below (B).

**8. Licence**

- **Consistent** if it stays a one-line note: EV-4 and selection.md say a licence or redistribution restriction "is no
  reason and no marker", and Lennart (2026-10-21) turned licence issues on numerai_v5_2, aeolus and others into notes and
  release-checklist items. The spec's "Row level display and publication of LoanPerformance is explicitly forbidden"
  concerns the `LP_*` fields, all dropped. It should not become a review issue.

**Consistency checks drafted (record's review, issue shape)**

**A. (for builder issue 4)**

**Consistency check (AI, 2026-11-30):** Prosper keeps the platform's rating, score, loss estimate and rate as inputs,
while lending_club and bondora_p2p_loan_default leave their platforms' out: what sets Prosper apart?

* **Problem:**
  - Three peer-to-peer platforms predict the same default, but Prosper's task is set at the investor's listing and the
    other two before the platform's own assessment.
  - lending_club's choice has no curator line of its own, and bondora's cites it.
  - The rating and estimates move ROC AUC from 0.707 to 0.721 on the nine months, so the choice frames the task rather
    than making it trivial.
* **Background:** lending_club's file is a published loan-granting dataset, whose task is the platform's own decision;
  Prosper's file has no source task, and its dictionary says the rating and score were "assigned at the time the listing
  was created" (871 later duplicate rows differ only in the score, outside the kept years).
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Exception recorded with its fact (implemented) | keep the inputs; a CC line names the fact: no source task, the listing shows the rating to the investor, whose decision this is; lending_club's source fixes the platform's decision | follows the rule that a company's own estimate known at the prediction point is an input; the fact is in the sources | the benchmark holds both framings of one question; bondora must state its own fact |
  | b | Treat Prosper like lending_club | drop the rating, score, estimates and rates; the use case moves to before Prosper's assessment | one framing across the three platforms | drops inputs known to the actor the data was published for; 0.707 instead of 0.721 |
  | c | Reopen lending_club and bondora to match Prosper | add their grades and rates back where known at issue | one framing, the rule's default | lending_club is shipped and its source's task is the platform's decision; bondora's estimates may be rewritten after issue |
  | d | Amend the rule | state when a platform's own assessment counts as known: by the actor the source names | settles the family once | a rule change for three datasets |

* **Recommendation:** a: the rule keeps the platform's estimate when the actor sees it, and the source facts set the
  three apart; check first that no 2011-2012 listing carries a re-assigned score.
  **Decision:** a, b, c or d?

**B. (new issue, or a part of builder issue 6)**

**Consistency check (AI, 2026-11-30):** Prosper keeps the funded loan amount, which bondora_p2p_loan_default drops as set after listing: what sets Prosper apart?

* **Problem:**
  - For 2.6% of the kept loans the funded amount is below the listed one, so it was set when the listing closed, after
    the investor decided.
  - bondora, in the same batch, drops its funded amount for the same reason and keeps the applied amount.
  - The listed amount can likely be rebuilt as the funded amount divided by the funded share, a field the definition
    drops (not yet checked on the data).
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Keep with the note (implemented) | the funded amount and the payment set from it stay | no change; few loans differ | a value set after the prediction point; unlike bondora; few rows is no reason under a validity rule |
  | b | Rebuild the listed amount | the listed amount from the funded amount and the funded share replaces both columns, the payment recomputed at the listing's rate or dropped | what the investor saw; matches bondora | needs a check that the rebuilt amounts are the round amounts borrowers list |
  | c | Drop the amount and the payment | the loan size leaves the features | simple; nothing after listing | loses an input the investor sees |

* **Recommendation:** b if the rebuilt amounts check out, else c.
  **Decision:** a, b or c?

Rule footnotes for both turns: A: USE-6 (Must), USE-1/USE-3 (the prediction point decides what is known), principles
"Consistent judgement" case 2. B: LEAK-1 / LEAK-10 (Must), LEAK-38 (Should, does not apply: timing known), principles
"Consistent judgement" case 1.

**Notes for the editor**

- Issue 3: rewrite as an application (lt_vehicle), and add the equal-training-size number before the curator sees it;
  without it the issue is not decidable under SPLIT-10's wording.
- Issue 5: add one sentence that the nine months are the only months above the floor (SPLIT-15's reason for walking
  back).
- Issue 6: replace "as lending_club does" by the real reason; lending_club's link was strong, this one is weak.
- Licence stays a note (no issue).
- `bondora_p2p_loan_default` is being built in parallel: decisions 3 (gap 12 there, application/none here), 4 and 7
  should be read together by whoever reviews the batch; the differences in 3 have a fact (bondora's floor allows a gap,
  Prosper's does not), in 4 and 7 they need one.

</details>

<details><summary>Advocate</summary>

**Advocate opening brief: prosper_loan_data (2026-11-30)**

Position: **ship, after three small definition fixes** (point 4) and wording fixes (point 7). The task, target, split and metric hold up. No panel finding calls for exclusion or a split change. No new runs; every number is from the phase-A reports.

**1. The no-gap split applies SPLIT-10's fixed-horizon clause, and the equal-size test shows the unmatured labels add nothing measurable (SPLIT-10, Should; SPLIT-9, Must)**
- **Evidence.** Every row's label is "default within 12 cycles", final at the 2014-03-11 snapshot. So no training row is there because its outcome came early (split auditor; claim 2: the `LoanMonthsSinceOrigination >= 12` filter drops 2 rows, both Current). Split auditor, equal training size (1,575-9,576 rows), mean of 3 seeds over 9 windows:

  | Training side | Mean ROC AUC |
  |---|---|
  | Labels known at the window's start | 0.6940 |
  | Random earlier loans | 0.6925 |
  | Newest earlier loans | 0.6996 (+0.0055; per window -0.040 to +0.044) |

- **The task gamer's +0.042 is training size, not leaked recency.** Its 13-month cut leaves 2-4k rows in the early windows. Its own control shows the same thing: the first 3,000 and the last 3,000 training rows both score 0.680. The SPLIT-9 shortcut through the borrower's own entity is removed by the `MemberKey` filter, and the link is weak anyway (6 earlier defaults in nine months).
- **Precedent.** lt_vehicle_loan_default_prediction: fixed horizon, gap 0 recorded as an application, gain given at equal size (Lennart, 2026-11-05). This is the same leaf, `L-ORDER.windows`. It also adds no 12th SPLIT-10 exception.
- **Why this outranks the objection.** SPLIT-10 as amended says "the measurements decide". A gap is set where a measurement shows a shortcut or an outcome selection, and the measurements show neither. A 12-month gap on this history leaves 6.7-32.5% for training, which breaks the SPLIT-14 floor.
- **Fix (wording only).** The splits comment should cite the fixed-horizon clause and give the equal-size figures instead of the confounded 0.695 vs 0.721.
- **On the domain practitioner's option B** (history from 2009-07, a 12-month gap, auction-era rate fields blanked): I do not oppose offering it to the curator. But it trains across the regime break that SPLIT-20 asks us to cut (claim 7: 219-365 distinct rates per quarter vs 54-69). Five of the strongest inputs would be blanked for most of the training rows. It reaches 0.705, against an equal-size control that shows no harm from leaving the gap out. Its floor has not been measured. So option B is a weighing alternative, not a fix for a broken rule.

**2. The target has a fixed 12-month horizon, and censoring was tested three ways and ruled out (USE-5, Must; SPLIT-14 evidence)**
- **The blind reviewer's main concern does not apply.** Its clean-room task.md did not state the 12-cycle target, so its "no fixed horizon, right-censoring" concern was written without it. The target is `LoanFirstDefaultedCycleNumber <= 12` on loans with at least 12 months on book.
- **Censoring tests, all negative:**
  - Claim auditor: early defaults (cycles 1-9) fall the most, 4.4-5.5% to 3.2-3.7%. Late defaults (cycles 10-12) stay at 2.3-2.6%. Censoring would remove the late ones first.
  - Split auditor: a label built from close dates matches the cycle label month by month (Dec 5.51% vs 5.41%). The latest December 2012 default closed seven weeks before the snapshot.
  - Builder: 98.3% of 2011 defaults were visible within the margin.
- **Precedent.** A fixed-horizon label on censored follow-up is the family pattern (bondora 12 months, cirrhosis 5-year, lt_vehicle, give_me_some_credit). lending_club differs on a written fact: Prosper's matured loans are auction-era only.
- **Concession (keep with a note, USE-8).** 12 cycles capture 35.4% of lifetime defaults on matured 36-month loans (domain practitioner). That figure belongs in the target note. The 24-month and full-term alternatives keep far fewer loans or only auction-era loans.

**3. Keeping Prosper's rating, score, estimates and rate follows USE-6 (Must) for this actor**
- **Evidence.**
  - The spec says rating and score are "assigned at the time the listing was created", and the rate is set at listing since 2011.
  - The investor decides on the listing page, which shows them (column auditor, domain practitioner).
  - The model still adds signal beyond them: 0.721 vs 0.707 without them. Within grade it scores 0.614 vs 0.580 for `BorrowerRate`.
  - The 2013-14 duplicates that differ in `ProsperScore` are outside the kept years. Within ratings the score is graded (score 10: 0.3% default within AA vs 1.2-1.7% for scores 8-9; claim 13), so the pure-value warning is a working score, not a leak.
- **The lending_club and bondora difference is a different actor, not an inconsistency.** lending_club's source is a loan-granting dataset (the platform's own decision before it grades). The domain practitioner says the same. USE-6 is a Must. Leaving the inputs out would need a fact this source lacks.
- **Remedy.** Precedent checker's option (a): a CC line naming the actor fact. No change to the data.

**4. The real leaks are small and fixable in the definition; the remedy ladder keeps the dataset (LEAK-10, Must; LEAK-7, Should; CLEAN-5, Should)**
- **`MonthlyLoanPayment` is overwritten after payoff.** It is 0 for 198 loans (0 of 144 test-month rows default) and re-set for 124. I concede this is a LEAK-10 violation. LEAK-5 says size does not excuse it.
- **`LoanOriginalAmount` is the funded amount.** For 2.6% of loans it was set at close, and partial funding shows in its precision. bondora drops its funded amount in the same batch.
- **Fixes, the mildest that resolve them:**
  - Ship the requested amount, `LoanOriginalAmount / PercentFunded`. It is an integer for 98.3% of rows (column auditor).
  - Recompute `MonthlyLoanPayment` by amortization from that amount, `BorrowerRate` and `Term`. This matches the stored value within 1% for 98.96% of loans.
  - Drop `LenderYield`, which equals `BorrowerRate - 0.01` in all 30,996 rows (CLEAN-5).
- **Measured effect.** 0.7266 with the fixes vs 0.7264 shipped. The task's signal does not depend on the leaked values. This is "fix the leak and keep the task", the Tensions row on a real task against a leak.

**5. The 4.2% credit re-pulls are a timing note, not a leak (USE-3, Must, holds)**
- **Evidence.** For 1,238-1,331 loans, `DateCreditPulled` falls 30-324 days after `ListingCreationDate`. It is never after origination, and a median of 8 days before it (claim auditor; column auditor). No repayment information can enter.
- **The investor sees the re-pulled profile.** They can fund the listing until it closes, so for these loans the live listing carries the re-pulled profile when the investor decides.
- **Remedy (claim auditor's option A).** Correct the false "a second copy of its time" sentence. State the 85% / 11% / 4.2% split. Option B, a later-of time key, can go to the curator as an option. Dropping the column is already right: its post-creation part is after the time key, and it adds +0.0055 as a feature.

**6. The task is worth benchmarking, every fold can be scored, and gaming finds nothing material (TP, MET-1, MET-2, MET-8)**
- **Signal.** Untuned LightGBM scores 0.721 against 0.691 for the best single feature, `BorrowerRate`, and beats it in 7 of 9 months. Leak probe: 1-NN 0.893 vs chance 0.867, distance AUC 0.504, 0 cross-split copies.
- **Scorable folds.** Every window has 1,017-1,920 loans and 55-146 defaults. A dummy scores 0.5 on all 9.
- **Gaming.** The task gamer's best participant exploit is +0.003. It needs later rows in the harness and is 0 in December. Format features add +0.0004.
- **Metric.** No source metric exists (claim 26), so `roc_auc` is the binary fallback (MET-2). The domain practitioner calls it "defensible" and prefers `log_loss`. That is a MET-8 weighing for the curator, not a defect.

**7. The rest is wording, licence or notes, none a reason to hold the dataset (EV-4; principles, validity before quality)**
- **Late-2012 rate fall.** The mix explains only part of it: 0.4 of 1.5 points (split auditor), about half (claim auditor). Reword. Testing this drift is what the windows are for.
- **Rate-spread figures.** 2010Q4 was already at 0.009. The 2011 start still stands.
- **Cycle coverage.** Quote 90.5% on the kept rows; the `ClosedDate` fallback covers the 71 loans without a cycle.
- **Repeat-borrower filter.** Restate its reason: an exact id that costs 1.2-1.9%, not "as lending_club does".
- **Monthly windows.** The only nine months above the floor, so walking back is forced (SPLIT-15). The curator signs off on the month (SPLIT-12).
- **Licence.** None stated. The forbidden `LP_*` fields are dropped. This is a one-line note, per EV-4 and the numerai_v5_2 / aeolus precedents (Lennart, 2026-10-21).
- **Unmeasured harness assumption.** The later-loan exploit assumes the harness passes rows dated after the test window. That is a harness question, not a dataset question.

**Advocate rebuttal: prosper_loan_data (2026-11-30)**

The critic and I reach the same verdict: **ship after changes**. Its seven points match my points 2, 4, 5 and 7, and it does not argue against my points 3 or 6. I concede six points in full and one in part (point 3, on changing the time key). I ran no new checks.

| Critic point | Response | What follows |
|---|---|---|
| 1 `MonthlyLoanPayment` set after payoff (LEAK-10) | Concede. My point 4 makes the same claim. | Recompute the payment from the requested amount, `BorrowerRate` and `Term` (LEAK-7). The mechanism is certain, so the size does not matter (LEAK-5). |
| 2 `LoanOriginalAmount` is the funded amount (LEAK-10) | Concede. | Ship `LoanOriginalAmount / PercentFunded` and drop the note. This removes the departure from bondora that precedent check B flagged. |
| 3 Prediction point misstated for 4% of rows (USE-3) | Concede the notes. Dispute that the time key should change as a fix. | See below. |
| 4 The target covers about a third of lifetime losses (USE-5) | Concede. | Add 35.4% to the target note. Quote 90.5% on the kept rows. Say that 35 positives rest on the close date. |
| 5 The no-gap reasoning cites the wrong clause and number (SPLIT-10) | Agree; it is my point 1. | Rewrite the paragraph as an application of the fixed-horizon clause, with the equal-size figures. The bondora fact is weighed below. |
| 6 `LenderYield` is an exact copy of `BorrowerRate` (CLEAN-5) | Concede. | Drop `LenderYield`. Note that `EstimatedReturn` is a difference of two other columns. |
| 7 Refuted or misattributed facts in the notes (EV-2) | Concede all four. | Correct each in place. |

**Point 3: correct the notes, do not change the time key by default**
- **Agreed changes.** The drop reason ("a second copy of its time") is false and goes. `known` should say the investor decides on the listing as shown before funding, with the latest credit pull. Both are wording changes that USE-3 asks for.
- **Disputed: changing the time key to the later of listing creation and credit pull.** I keep this as the claim auditor's option B for the curator, not a required fix.
  - Every pull falls before origination, so no outcome information enters (claim auditor 10; column auditor 2). LEAK-10 is not triggered.
  - The cost of the current key is that 4.2% of rows are dated a median of about 60 days early. That can move a loan into an earlier month's training or test set. Its inputs are still its own profile, pulled before its own outcome. No test row's label reaches a training row through it, so SPLIT-9 is not touched.
  - The remedy ladder therefore stops at "keep with a documented note".

**The new bondora fact: it does not change my position on Prosper's split, but it should go to the curator**
- **The two equal-size tests used the same design and got different results.** Bondora's "gap 0, equal size, oldest dropped" keeps the newest earlier loans. Prosper's split auditor ran the same arm, "newest earlier loans" at equal size.

  | Dataset | Gain of the newest labels at equal size |
  |---|---|
  | Bondora | +0.04 to +0.09 per window |
  | Prosper | mean +0.0055 over 9 windows x 3 seeds; per window -0.040 to +0.044; random earlier loans -0.0015 |

- **Bondora does not contradict Prosper's measurement.** It is a different platform with different facts, and SPLIT-10 (amended 2026-11-05) says "the measurements decide", per dataset.
- **The facts that set Prosper apart, all measured:**
  - **A weak own-borrower link.** Prosper drops the test month's borrowers by the true `MemberKey`. Only 6 earlier loans of test borrowers defaulted within 12 months over all nine windows. Test loans after an earlier loan default at 4.9-8.6%, against 5.3-8.2% without one (split auditor). Bondora's link is 89-99% against 3-6%, alfa_battle's kind of link.
  - **No recency gain despite strong drift.** A classifier tells Prosper's training rows from its test rows at AUC 0.83-0.92. Even so, the oldest and newest 3,000 training rows score the same, 0.680 vs 0.680 (task gamer).
- **Bondora's own split auditor mis-cites Prosper.** It says Prosper "measured gap 0 at +0.026 AUC". That is the confounded 0.721 vs 0.695 comparison, which changes training size along with label maturity. The equal-size figure is +0.0055.
- **I concede two things:**
  - **Prosper's test is noisier.** Its equal-size sets are small (1,575 rows in the oldest window), and per-window differences reach ±0.04. Single bondora windows are larger than Prosper's mean, but bondora's mean (about +0.06) lies outside the range Prosper measured.
  - **The fixed-horizon argument does not make unmatured labels harmless in general.** Bondora shows they can matter, so the no-gap call rests on Prosper's measurement, not on the clause alone.
- **What follows:**
  - Keep gap 0 as an application (SPLIT-10), stated with the equal-size table.
  - Raise a cross item with both siblings: two 12-month P2P default tasks, gap 12 vs gap 0, each backed by its own equal-size measurement.
  - Give the curator option B (history from 2009-07, a 12-month gap, auction-era rate fields blanked) as the alternative.
  - If the mediator wants the noise settled first, the decisive check is to re-run the newest-earlier-loans arm with more seeds and report a per-window confidence interval. If Prosper's mean gain came out near bondora's (+0.04 or more), I would concede the gap.

</details>

<details><summary>Critic</summary>

**Critic, opening brief: prosper_loan_data (2026-11-30)**

**Position: ship after changes.** The task is real: an investor funding a Prosper listing at the rate Prosper set. The
split holds up, and so does the 12-cycle target. But two inputs carry values set after the listing, which is a Must
(LEAK-10). Several notes also state facts that the audits refuted. None of this calls for exclusion. Every remedy below
is a one-line definition fix or a corrected note. I ran no new checks; every number comes from the phase-A reports.

I drop the blind reviewer's main concern, "the label has no fixed horizon". Its task.md did not give the 12-cycle
definition. With that definition, the censoring test passes three times: claim auditor 5, the split auditor's censoring
row, and the task gamer's "label censoring" attack. Its point on `MonthlyLoanPayment == 0` stands and is point 1.

**1. `MonthlyLoanPayment` is overwritten after payoff (LEAK-10, Must; LEAK-5/LEAK-6; remedy LEAK-7)**

- **Problem:** 198 kept loans store a payment of 0, which is impossible at listing. 194 of them are `Completed`. 124
  more sit more than 1% below their amortised payment (median -6.6%), mostly `Completed`: the payment was re-set after
  prepayment. For 98.96% of loans, the stored value equals the amortisation of amount, rate and term within 1%. (Column
  auditor problem 1.)
- **Effect:** 144 zero-payment rows fall in the test months, and **0 of them default**. A value of 0 means "paid off".
  That is a consequence of the outcome, which LEAK-10 puts out. It was found independently by the blind reviewer
  (concern 2: 2 of 198 default, 1.0% against 7.2%).
- **Size does not decide:** the measured gain is small (0.7264 against 0.7266). But LEAK-5 bars arguing "not a leak"
  from model scores, and LEAK-6 says "a confirmed leak goes even when small". The mechanism here is certain.
- **Remedy:** recompute `MonthlyLoanPayment` from amount, rate and term for every row, or drop it, since it is a
  function of those three.

**2. `LoanOriginalAmount` is the funded amount, set when the listing closes (LEAK-10, Must; consistency with bondora)**

- **Problem:** 817 kept loans (2.6%) were funded at 70-99.99% of their request. For them, the amount was fixed after
  the investor decides.
- **The funding result can be read off the feature:** a funded amount that is not a multiple of $25 identifies 92.5%
  of the partial fundings. Partial fundings default at 8.1% against 7.2% (column auditor problem 3, domain
  practitioner Q1).
- **Why the kept note does not hold:** the definition keeps the amount with "the two differ for few loans". LEAK-10 is
  a Must, and "few rows" is not an exception to it. bondora_p2p_loan_default, in the same batch, drops its funded
  amount for exactly this reason and keeps the applied amount. The precedent checker (decision 7) found no fact that
  sets Prosper apart.
- **The fix is cheap and exact:** requested amount = `LoanOriginalAmount / PercentFunded`. It is an integer for 98.3%
  of rows and a round thousand for 49% of the partial fundings. It costs nothing (0.7266 against 0.7264).
- **Remedy:** replace the funded amount with the requested amount, and compute the payment of point 1 from it. Drop
  the note.

**3. The prediction point is misstated for 15% of rows: `DateCreditPulled` is not "a copy of its time" (USE-3, Must)**

- **Problem:** the claim auditor (claims 10-11) and the column auditor (problem 2) both refute it independently.
  - 85% of loans were pulled within a day of the listing.
  - 10.8% were pulled more than a day before it.
  - 4.2-4.3% (1,238-1,331 loans) were pulled 30-324 days after the listing, a median of 8 days before origination.
- **Effect:** for those loans, the bureau fields (and probably the rating, score and rate, which cannot be tested
  here) describe the borrower at funding, not at the `ListingCreationDate` that the time key and `known` name.
  - These loans default at 4.3% against 7.0%.
  - The pull lag adds +0.0055 AUC as a feature, so the re-pull marks a distinct group of loans.
- **Not an outcome leak:** every pull is before origination. Dropping the column is right.
- **What is wrong:** the stated prediction point ("when the listing was created") and the drop reason are false for
  these rows.
- **Remedy (USE-3 asks for the prediction point to be named correctly):**
  - Correct the drop reason.
  - Restate `known` and the use case as "the listing as investors see it before funding, with the latest credit
    pull".
  - Ask the curator whether the time key should be the later of listing creation and credit pull (claim auditor
    option B). Without that change, 4% of rows carry a time stamp earlier than their inputs.

**4. The target covers about a third of the losses, and the notes do not say so (USE-5, Must, met as `approximate` with a note)**

- **Problem:** on matured 36-month loans of July 2009 to December 2010, only **35.4%** of lifetime defaults fell in
  the first 12 cycles, and 72.9% fell by cycle 24 (domain practitioner Q2).
- **Effect:** `fit_reason` says a loan "can still default after its first year". Without the size, a reader takes
  `Default` as "the loan goes bad".
- **Label construction:** 35 of the 71 kept loans with no cycle number become `Yes` through months-to-close. That is
  1.6% of the positives (task gamer flaw A; claim auditor 3). The "97.9% of defaulted loans have a cycle" figure is a
  whole-file number; on the kept rows it is 90.5%.
- **Remedy:** keep the 12-month target, which is the only horizon that 2011-2012 supports. Add the 35% to the
  `predicted` or target note. Quote the kept-row figure of 90.5%, and say that 35 positives rest on the close date.

**5. The no-gap reasoning cites the wrong clause and the wrong number (SPLIT-10, Should)**

- **Problem:** the splits comment frames no gap as "the tensions row", which is lending_club's exception. It supports
  this with 0.695 against 0.721, but that comparison is a difference in training size (1,575-9,576 rows against
  15,710-29,668).
- **What SPLIT-10 asks for:** the fixed-horizon clause makes no gap an application, as on lt_vehicle. That clause
  requires "what they add at equal training size". The split auditor measured it (problem 1): newest earlier loans
  0.6996, random 0.6925, known-only 0.6940. The newest labels add nothing beyond noise.
- **The task gamer's +0.042 does not count against this:** that figure is the same training-size effect (its own
  first-3,000 against last-3,000 test: 0.680 against 0.680).
- **On the alternative:** the domain practitioner's option B (a 12-month gap with history from 2009-07 and the
  auction-era rate fields blanked) scores 0.705 on 56% of the rows. Under SPLIT-10 as amended, measurements decide, and
  they show no shortcut. So I do not ask for a gap.
- **Remedy:** rewrite the paragraph as an application of the fixed-horizon clause, give the equal-size figures, and
  keep the floor as a second fact (precedent checker decision 3). Without this, the decision is not one SPLIT-10
  allows as written.

**6. `LenderYield` is an exact copy of `BorrowerRate` (CLEAN-5, Should)**

- **Problem:** `LenderYield - BorrowerRate = -0.0100` in all 30,996 rows (column auditor problem 4; blind reviewer
  concern 4). CLEAN-5 drops exact copies.
- **Related:** `EstimatedReturn = EstimatedEffectiveYield - EstimatedLoss` exactly. That is a derived column, so
  CLEAN-5 does not apply.
- **Remedy:** drop `LenderYield`. In the note on Prosper's own assessment, say that `EstimatedReturn` is the
  difference of the other two. This is a quality point and no reason to hold the dataset.

**7. The notes state other refuted or misattributed facts (EV-2; writing)**

The curator would read these as checked facts. Fix each in place:

- **"The late-2012 loans are safer":** Prosper's own risk measures explain only about a quarter to a half of the drop.
  - Expected September-December rate: 7.0% by rating or estimated loss; observed 5.86%.
  - Observed/predicted 0.81-0.92 (split auditor 2, claim auditor 6).
  - Reword as "partly a safer mix, partly lower default within each band (a similar dip in September/October 2011)".
- **Rate spread "0.026-0.036 (2009 Q3 to 2010 Q4)":** it was 0.009 already in 2010 Q4, and distinct rates reach 121
  in 2011 Q4 (claim auditor 7). The 2011-01-01 start stands, but correct the range.
- **Repeat-borrower filter "as lending_club does":** lending_club's link was strong; this one is weak (6 earlier
  defaults over nine months). State the real reason: an exact id, at a cost of 1.2-1.9% (precedent checker decision 6,
  SPLIT-9).
- **Window choice:** add that April-December 2012 are the only months above the 50% floor. That is SPLIT-15's reason
  for walking back.

**Not argued**

- **Prosper's rating, score and estimates as inputs:** USE-6 (Must) keeps them for the investor's use case. The
  lending_club/bondora difference is an actor difference. It belongs in the precedent checker's consistency check A
  for the curator, not in a critic's point.
- **Metric:** roc_auc is the MET-8 fallback. The practitioner accepts it, and the source fixes no cost or threshold.
- **Licence:** a note under EV-4.
- **Later-loan exploit:** the task gamer measures +0.003, and it exists only if the harness exposes rows after the
  window.

**Judgment record (critic's ask):**

- **Verdict:** ship after changes.
- **Validity:**
  - LEAK-10 is triggered twice (points 1-2): fix both by recomputing from the listing values.
  - USE-3: the prediction point is misstated for 4% of rows (point 3): correct the notes, and the curator decides the
    time key.
  - USE-5 holds as approximate, once the 35% note is added (point 4).
  - SPLIT-10: an application, once the equal-size figures are added (point 5).
- **Quality:** CLEAN-5, drop `LenderYield` (point 6).
- **Wording:** point 7.

**Critic, rebuttal: prosper_loan_data (2026-11-30)**

The advocate and I now agree on the verdict, "ship after changes", and on most of the changes. I concede points 1, 2,
3, 4, 6 and 7 in substance. I dispute part of point 5. The bondora fact does not move me off the no-gap split, but it
should reach the curator as a cross-dataset fact. I ran no new checks.

**Advocate 1: no gap as an application of SPLIT-10's fixed-horizon clause. Conceded, with one addition.**

**Position unchanged.** SPLIT-10 says "the measurements decide", on the dataset at hand. Prosper's own equal-size test
is the decisive measurement for Prosper (EV-1, EV-2):

| Training side, equal size | Mean ROC AUC |
|---|---|
| Labels known at the window's start | 0.6940 |
| Random earlier loans | 0.6925 |
| Newest earlier loans | 0.6996 |

A rule decides from a measurement on the dataset, not from a sibling's.

**The bondora result does not carry over.** Bondora found +0.04 to +0.09 at equal size. Three measured facts set it
apart from Prosper:

1. **The own-borrower link runs the other way.**
   - On Bondora, a test loan defaults at 89-99% after its predecessor defaulted. The borrower keeps borrowing after a
     default.
   - On Prosper, a defaulted borrower does not get a new loan. A member's first loan that is followed by a later one
     defaulted 0.35% of the time, against 8.4% for single-loan members (task gamer, mechanism 2).
   - Only 6 earlier loans of test borrowers defaulted over all nine windows (split auditor; builder).
   - The `MemberKey` filter removes even that. Bondora has no id, so only its gap can remove the link.
2. **The book shifts much less.**
   - Bondora's training history runs from 2009 and defaults at 22.7-28.3%, against 9.8-15.3% in its test windows. Its
     equal-size control drops the oldest rows, so "newest labels" there also means "labels from the current book".
   - Prosper's history is two years in one regime: it starts at the end of the auctions (SPLIT-20), and default rates
     run 5.4-7.9%.
   - Prosper's control draws the newest loans and the known loans from the same 2011-2012 book. Recency there has much
     less to add.
3. **Prosper's estimate is noisy, but its interval excludes bondora's size.**
   - Prosper's mean is +0.0055. Per window it runs from -0.040 to +0.044 (3 seeds).
   - Nine windows with that spread put the mean within roughly +/-0.02. Bondora's +0.04 to +0.09 is outside it.

**What I add.** The splits comment should give Prosper's equal-size figures with their per-window range. It should
also name the two facts that set Prosper apart from bondora: borrowers who defaulted take no new loan, and the history
is one regime. Without them the batch shows two 12-month P2P targets, one with gap 12 and one with gap 0, and no
stated reason for the difference.

**Cross item for the curator.** I ask for a cross item covering both datasets (bondora split auditor problem 2), with
this question: "Does a fixed horizon make unmatured labels harmless, or only where the equal-size test shows it?" The
two measurements answer it differently on the two datasets, and that is consistent with SPLIT-10.

**Option B stays off the table as a fix.** I agree with the advocate. The domain practitioner's option B (gap 12, history
from 2009-07) crosses the auction break that SPLIT-20 asks us to cut. With no measured shortcut, SPLIT-10 does not
require it.

**Advocate 2: fixed 12-month target, censoring ruled out. Conceded.**

This matches my point 4. One small item the advocate's list leaves out:

- 35 of the positives rest on the `ClosedDate` fallback, not on a cycle number. That is 1.6% (task gamer flaw A;
  claim auditor 3).
- Say this in the note next to the kept-row figure of 90.5%. It costs one clause.

**Advocate 3: Prosper's assessment as inputs (USE-6). Conceded.**

- I did not argue against it.
- The CC line naming the actor fact is option (a) of the precedent checker's consistency check A. That is the
  curator's call.
- One check belongs with that CC line: the score could have been re-assigned after listing, which is untested for
  2011-2012 (claim auditor 5). Record it as untested, not as ruled out.

**Advocate 4: the leaks, fixed in the definition. Agreed.**

- The remedies match my points 1, 2 and 6: requested amount, the payment recomputed from it, `LenderYield` dropped.
- One reading I do not accept: that 0.7266 against 0.7264 shows the leak did not matter. LEAK-5 and LEAK-6 decide
  this one, not the score.
- The advocate concedes that point, so this is not a dispute.
- The definition's "Kept: ... the two differ for few loans" note must go with the fix.

**Advocate 5: the 4.2% credit re-pulls are "a timing note, not a leak; USE-3 holds". Partly disputed.**

**Agreed:**
- It is not an outcome leak. Every pull is before origination.
- Dropping `DateCreditPulled` is right.
- The false sentence "a second copy of its time" must be corrected.
- Option B (a later-of time key) goes to the curator.

**Disputed: "USE-3 holds" as the definition stands.**
- USE-3 asks the definition to name the prediction point and what is known then. The shipped `known` field says "the
  borrower's credit-bureau profile when the listing was created", and the time key is `ListingCreationDate`.
- For 1,238-1,331 loans both are false. Their profile is from a pull made 30-324 days later, and these loans default at
  4.3% against 7.0% (claim auditor 10-11; column auditor 2).
- The advocate saves USE-3 by moving the prediction point: "the live listing carries the re-pulled profile when the
  investor decides". That inference may be right, but no panel member tested it, and Prosper's spec does not say it
  (EV-2: an inference ranks last).
- So the prediction point needs restating in the definition. Correcting the drop reason alone is not enough.

**Remedy (mild, as before):**
- Restate `known` and the use case as "the listing as investors see it before funding, with its latest credit pull".
- Note the 85% / 11% / 4.2% split of pull timing.
- Give the curator option B, the later of listing and pull as the time key, so that no row is dated before its inputs.

**Advocate 6: value, scorable folds, gaming, metric. Conceded.**

- I raised nothing on value.
- `roc_auc` is the MET-8 fallback. `log_loss` is a weighing for the curator, not a defect.

**Advocate 7: wording, licence, notes. Conceded.**

This matches my point 7: the late-2012 fall, the rate-spread figures, the 90.5% kept-row figure, the reason for the
repeat-borrower filter, and the windows forced by the floor. The licence stays a one-line note.

**Remaining disputes for the mediator**

1. **USE-3, the statement of the prediction point.**
   - My position: `known` and the use case must be restated for the re-pulled 4%.
   - The advocate's position: correcting the drop reason is enough.
   - What would settle it: the curator's choice of the prediction point (listing created, or listing live before
     funding). Option B of the time key follows from that choice.
2. **Gap: not a dispute on Prosper's split.** Both sides keep gap 0 as an application. I ask that the splits comment
   state the facts that set Prosper apart from bondora, and that a cross item put both measurements before the curator.

</details>

<details><summary>Mediator</summary>

**Mediator: prosper_loan_data (2026-11-30)**

I read every phase-A report, both briefs and both rebuttals, `dataset.py`, the record, the bondora split audit, and the
lending_club and bondora definitions. I ran one decisive experiment (4 threads).

**Judgment record**

```text
Verdict: ship after changes.
Validity: USE-1 holds (an investor funding a listing at Prosper's rate); USE-3 triggered: the drop reason and `known`
  are worded wrong for the 4.2% of loans whose credit was re-pulled. The wording is fixed now; the prediction point and
  the time key go to the curator (issue 1). USE-5 holds as approximate; the note adds that 12 cycles hold 35.4% of
  lifetime defaults. USE-6 holds: Prosper's rating, score, estimates and rate stay. LEAK-10 triggered twice and fixed:
  the funded `LoanOriginalAmount` is replaced by the requested amount, and `MonthlyLoanPayment` is recomputed from it.
  SPLIT-9 holds (`MemberKey` filter, weak link). SPLIT-10 holds as an application of the fixed-horizon clause,
  measured: at equal size the newest labels add +0.007 AUC (95% CI -0.008 to +0.021). SPLIT-14 holds (50.7% for the
  oldest window).
Value: TP holds, a real modest signal (LightGBM 0.721 against `BorrowerRate` alone at 0.691; within grade 0.614
  against 0.580); every window can be scored (55 to 146 defaults).
Quality: CLEAN-5, drop `LenderYield`, an exact copy of `BorrowerRate` minus 0.01.
Weighed: source + (Prosper's own export and spec), size + (30,996 loans), gap + (a second US P2P platform), use case 0.
For the curator: issue 1, the prediction point for re-pulled listings (USE-3); issue 2, a consistency check on
  Prosper's own assessment as inputs (USE-6, against lending_club and bondora); issue 3, sign-off on the monthly
  windows (SPLIT-12); cross item: the gap, gap 0 here against gap 12 on bondora.
```

**The decisive experiment: do the newest labels add anything at equal size? (SPLIT-10)**

Both sides asked for this test. The advocate said it would concede the gap if the mean gain reached about +0.04.

The setup repeats split auditor section G exactly:
- the same `_clean`, features, `MemberKey` filter and LightGBM settings (300 trees);
- per window, the "known" training set: loans whose origination plus 12 months falls before the window start. Its size
  `n` is the equal size for the other arms;
- the "newest" arm: the newest `n` earlier loans; the "random" arm: `n` earlier loans drawn at random.

What changed from the split auditor's run:
- 10 seeds instead of 3. The random draw changes with each seed.
- A paired bootstrap over test rows (2,000 draws) of the difference in seed-mean ROC AUC, per window and for the mean
  over the nine windows.

| Window | n equal | Test loans (defaults) | Known | Random | Newest | All earlier (shipped) | Newest − known [95% CI] |
|---|---|---|---|---|---|---|
| 2012-04 | 1,575 | 1,624 (125) | 0.675 | 0.666 | 0.703 | 0.688 | +0.028 [-0.024, +0.082] |
| 2012-05 | 2,328 | 1,657 (112) | 0.703 | 0.681 | 0.658 | 0.714 | -0.046 [-0.099, +0.005] |
| 2012-06 | 3,091 | 1,853 (146) | 0.694 | 0.691 | 0.683 | 0.730 | -0.011 [-0.050, +0.030] |
| 2012-07 | 4,001 | 1,855 (134) | 0.685 | 0.708 | 0.707 | 0.749 | +0.023 [-0.023, +0.064] |
| 2012-08 | 4,887 | 1,920 (143) | 0.692 | 0.705 | 0.710 | 0.714 | +0.018 [-0.017, +0.056] |
| 2012-09 | 5,975 | 1,820 (106) | 0.734 | 0.734 | 0.746 | 0.771 | +0.012 [-0.030, +0.054] |
| 2012-10 | 7,020 | 1,799 (110) | 0.718 | 0.738 | 0.765 | 0.755 | +0.047 [+0.009, +0.084] |
| 2012-11 | 8,259 | 1,455 (86) | 0.684 | 0.690 | 0.679 | 0.693 | -0.004 [-0.051, +0.041] |
| 2012-12 | 9,576 | 1,017 (55) | 0.670 | 0.666 | 0.664 | 0.684 | -0.006 [-0.062, +0.048] |

| Mean over the nine windows | Difference | 95% CI | Share of bootstrap draws at +0.04 or more |
|---|---|---|---|
| Newest − known | **+0.0068** | -0.0082 to +0.0212 | 0.000 |
| Random − known | +0.0029 | -0.0087 to +0.0139 | 0.000 |
| Newest − random (recency alone) | +0.0039 | -0.0052 to +0.0126 | 0.000 |
| All earlier − known (size plus recency) | +0.0271 | +0.0150 to +0.0390 | 0.02 |

**Settled:**
- The newest labels add about +0.007, and the interval excludes bondora's +0.04 to +0.09. Only one of nine windows,
  October 2012, has an interval above 0.
- The 3-seed figure (+0.0055) stands. The advocate's condition for conceding a gap (+0.04) is not met.
- No gap is an application of SPLIT-10's fixed-horizon clause.
- The shipped score sits +0.027 above a model trained on known labels only. That gap comes almost entirely from
  training size. `fit_reason` already states it, and it needs no change.

**Caveat:** the bootstrap covers model seeds and test rows. It does not cover the choice of the deterministic "known"
and "newest" sets.

**Changes to make now (no decision needed)**

1. **Replace the funded amount with the requested amount (LEAK-10, Must; LEAK-7).**
   - Set `LoanOriginalAmount` to `LoanOriginalAmount / PercentFunded`, rounded to whole dollars. Compute it before
     `PercentFunded` is dropped. It is an integer for 98.3% of rows.
   - Drop the "Kept: the investor sees the amount requested, and the two differ for few loans" note. Add a note on the
     derivation.
   - Why: for 2.6% of loans the funded amount was set at close, and amounts that are not multiples of $25 identify
     92.5% of the partial fundings.
   - Consistent with bondora, which drops its funded `Amount`. Both sides conceded this point.
2. **Recompute `MonthlyLoanPayment` by amortization (LEAK-10, Must; LEAK-5 and LEAK-6: the size does not excuse it).**
   - Use the requested amount, `BorrowerRate / 12` and `Term`.
   - Why: 198 stored zeros (0 of the 144 in test months default) and 124 values re-set after prepayment.
   - The stored value matches the amortization within 1% for 98.96% of loans.
   - With fixes 1 and 2 together: 0.7266 against 0.7264 as shipped (column auditor).
3. **Drop `LenderYield` (CLEAN-5, Should).** It equals `BorrowerRate - 0.0100` in all 30,996 rows. In the note on
   Prosper's own assessment, say that `EstimatedReturn = EstimatedEffectiveYield - EstimatedLoss`. Remove
   `LenderYield` from that note's list.
4. **Rewrite the no-gap paragraph as an application of SPLIT-10's fixed-horizon clause (Should).**
   - Use the equal-size table above: +0.007, CI -0.008 to +0.021, the per-window range, and random − known +0.003.
   - Drop the confounded 0.695 against 0.721 and the "tensions row" framing.
   - Keep, as context, that a 12-month gap would leave 6.7-32.5% of the rows, which is under the SPLIT-14 floor.
   - State the facts that set Prosper apart from bondora, both measured:
     - A borrower who defaulted takes no new Prosper loan. Only 6 earlier loans of test borrowers defaulted, and the
       `MemberKey` filter removes them. On bondora, a borrower's later loan defaults at 89-99% when the earlier loan
       defaulted.
     - Prosper's history is one rate regime (2011-2012, default rate 5.4-9.5% a month). Bondora's runs from 2009, at
       22.7-28.3% on its training sides against 9.8-15.3% in its test windows.
5. **Name the prediction point correctly in the wording (USE-3, Must). Both sides agree on this part.**
   - Replace "`DateCreditPulled` (the credit pull for the listing, a second copy of its time)" with the measured split:
     85% of pulls fall within a day of the listing, 10.8% before it, and 4.2% (1,238-1,331 loans) 30-324 days after it.
     The re-pulls fall a median of 8 days before origination and never after it. Those loans default at 4.3%.
   - Reword `known` so it no longer says "when the listing was created". It should say the credit profile is from the
     latest pull before funding.
   - Which prediction point and time key to use is issue 1.
6. **Correct the target note (USE-5, Must, met as approximate; USE-8).**
   - Add: the first 12 cycles hold 35.4% of lifetime defaults on matured 36-month loans of 2009-07 to 2010, and 72.9%
     by cycle 24.
   - The cycle is set for 90.5% of the defaulted loans kept, not 97.9% (the whole-file figure).
   - 35 positives (1.6%) come from the `ClosedDate` fallback.
7. **Correct facts the audits refuted (EV-2):**
   - **The late-2012 fall.**
     - Prosper's rating or `EstimatedLoss` explains about 0.4 of the 1.5 points (expected 7.0% against 5.86% observed).
     - A logistic model on Prosper's estimates explains about half.
     - Default falls within the rating bands too: D 9.2% → 6.1%, E 11.2% → 8.3%. A similar dip came in September and
       October 2011.
     - Censoring is ruled out.
   - **The rate spread.** It was 0.024-0.038 from 2009 Q3 to 2010 Q3, and 0.009 already in 2010 Q4. Distinct rates
     reach 121 in 2011 Q4. The 2011 start stands.
   - **The reason for the repeat-borrower filter.** Replace "as lending_club does" with: an exact id, a weak link (6
     earlier defaults; 4.9-8.6% against 5.3-8.2%), at a cost of 1.2-1.9% of the training rows (SPLIT-9).
   - **The window choice.** April to December 2012 are the only months above the 50% floor; March 2012 trains on
     46.8%. That is SPLIT-15's reason for walking back.
8. **Accept the `dataset_pure_feature_value` warning on `ProsperScore` = 10, with its reason (LEAK-37, USE-6).**
   - The score is graded: score 10 defaults at 0.49% overall, and within AA at 0.3% against 1.2-1.7% for scores 8-9.
   - Re-assignment of the score after listing is untested for 2011-2012. The only evidence, the duplicates, lies
     outside the kept years. Say "untested", not "ruled out".
   - `meta_license_unknown` stays a one-line note (EV-4).

**Issues for the curator, ranked**

**1. Prediction point for the 4.2% of re-pulled listings (USE-3, Must; P3/P4)**

- **Problem:**
  - The time key is `ListingCreationDate`.
  - For 1,238-1,331 loans, the bureau fields come from a pull made 30-324 days later. Prosper's rating and score
    probably came with it, which cannot be tested here.
  - These loans originate a median of 60 days after the listing, against 7 days overall, and default at 4.3% against
    7.0%.
  - It is not an outcome leak: every pull is before origination.
- **Effect:** under the "listing created" prediction point, these rows carry inputs dated after their time key. A row
  can then fall in an earlier month's training or test set than its inputs.
- **Advocate (keep with a note):**
  - The investor can fund until the listing closes, so the live listing shows the re-pulled profile.
  - No label of a test row reaches training through this.
  - The remedy ladder stops at a note.
- **Critic (restate):**
  - "The live listing shows the re-pulled profile" is an inference that no one tested, and the spec does not say it
    (EV-2, rank 5).
  - The prediction point has to be named for what the data is.
- **My ruling:** the wording fix (change 5) is needed either way, and it ends the dispute over `known`. What is left is
  a choice the rules leave open: which moment is the prediction point.
- **Options:**
  - (a) The listing as investors see it before funding. Time key unchanged, with a note (implemented).
  - (b) The time key becomes the later of `ListingCreationDate` and `DateCreditPulled`, so no row is dated before its
    inputs.
  - (c) Drop the 4.2%.
- **What would settle it:** Prosper's documentation on whether a re-pulled listing is re-shown to investors.
- **Recommendation:** (a). (b) is cheap if the curator wants every row dated at or after its inputs.

**2. Consistency check: Prosper's own assessment as inputs, against lending_club and bondora (USE-6, Must; principles, "Consistent judgement" case 2)**

- **Problem:**
  - Three P2P platforms are in the benchmark.
  - Prosper keeps the platform's rating, score, estimates and rate (0.721 with them, 0.707 without).
  - lending_club leaves them out, with no CC line of its own. Bondora leaves them out and cites lending_club.
- **Effect:** the benchmark holds two framings of one question.
- **Evidence:**
  - Every panel member agrees the inputs stay for Prosper's actor, the investor, who sees them on the listing.
  - The spec says the rating and score were "assigned at the time the listing was created".
  - lending_club's source is a loan-granting dataset, so its actor is the platform deciding before it grades.
  - Bondora's estimates may have been rewritten after issue.
  - Advocate, critic and domain practitioner all call this an actor difference, not an inconsistency.
- **Decision needed:**
  - (a) A CC line naming the actor fact (recommended).
  - (b) Treat Prosper like lending_club.
  - (c) Reopen lending_club and bondora.
  - (d) Amend USE-6: a platform's estimate counts as known when the source's actor sees it.

**3. Sign-off on the windows (SPLIT-12, Should; every new temporal dataset)**

- **Implemented:** monthly windows × 9, April to December 2012, gap 0.
- **Why a month:** an assumed refit cadence. Prosper's export is nightly and states no cadence.
- **Alternative:** quarterly × 3. It has no source either.
- **Panel view:** split auditor, domain practitioner, advocate and critic all recommend monthly.
- **Decision needed:** sign off.

**Not issues**

- **The domain practitioner's option B** (history from 2009-07, a 12-month gap, the auction-era rate fields blanked;
  0.705 on 56% of the rows):
  - It would cross the rate-regime break that SPLIT-20 asks us to cut.
  - SPLIT-10 asks for a gap only when a measured shortcut or selection exists, and the experiment shows none.
  - Neither debater asks for it.
- **The metric:** the domain practitioner prefers `log_loss`. `roc_auc` is the MET-8 fallback, which the practitioner
  also accepts, and lending_club and bondora use the same fallback.
- **Licence:** a note (EV-4).

**Disputed points and how they were settled**

| Point | Advocate | Critic | Settled by | Outcome |
|---|---|---|---|---|
| Gap | gap 0 as an application; would concede at +0.04 | gap 0, plus stating the facts that set Prosper apart from bondora | experiment (EV-1): +0.007 [-0.008, +0.021] | gap 0 as an application (change 4); the critic's addition goes in |
| USE-3 wording | correct the drop reason only | restate `known` and the use case | USE-3 (Must) asks for the prediction point to be named truly; a wording fix needs no decision | `known` reworded (change 5); the prediction point and time key go to the curator (issue 1) |
| Funded amount, payment, `LenderYield`, notes | conceded | raised | LEAK-10 (Must), CLEAN-5, EV-2 | changes 1-3, 6, 7 |

**Task-gamer exploits mapped to rules**

The definition has no `Potential leak, kept on purpose:` note and no accepted warning yet, so "known" below means
stated somewhere in the definition's notes.

| # | Exploit (gain) | Rule | Known or new | Ruling |
|---|---|---|---|---|
| 1 | Immature training labels: shipped against a 13-month cut, +0.042 (16-month cut: +0.064) | SPLIT-10 (applies SPLIT-9), LEAK-12 | Known: `fit_reason` and the splits comment state it, with 0.695 vs 0.721 (+0.026). The gamer's and the note's figures differ from each other, but both mix training size with label maturity. | The equal-size measurement is the valid size: +0.007, CI excludes +0.04. The gamer's own control agrees (the first and last 3,000 training rows both score 0.680). Change 4 replaces the note's figure. No further issue. |
| 2 | A later loan by the same borrower in `data.parquet`, matched on a rebuilt key: +0.003 (0 in December, +0.011 in April and May) | LEAK-44 (Should); SPLIT-9 | New to the notes. The `MemberKey` filter and the expanding temporal split already keep later records out of training for earlier test rows. | A harness question, not a dataset issue: limited to train rows and test-window rows, the gain is nil (0.7115). Whether the harness passes rows dated after the window is unverified (the gamer could not check it): the definition needs no change, and the harness owner should confirm it. |
| 3 | Lookup in the public Udacity file | none (public source) | New | Not a task flaw. No action. |
| A | 35 positives labelled through `ClosedDate`, with no cycle number | USE-5, LEAK-4 | Known: the fallback is in the code and the notes, but the count is not | Change 6 adds the count. |
| B | Strong drift between training and test (adversarial AUC 0.83-0.92) | SPLIT-15, SPLIT-20 (the task as it is) | Partly known: the PSI note covers it | Real temporal drift; no fix. Training on newer rows does not help (0.680 vs 0.680). |
| – | Format features: +0.0004 | none | – | Noise, legitimate (rate decimals encode the grade). |

**Agreed facts**

- 30,996 funded loans listed 2011-2012, 7.18% default within 12 cycles, from the 2014-03-11 snapshot. The
  `LoanMonthsSinceOrigination >= 12` filter drops 2 Current loans.
- No censoring at the release end, by three independent tests:
  - early-cycle defaults fall the most;
  - a label built from close dates matches the cycle label;
  - 98.3% of the 2011 defaults closed within the margin December 2012 has.
- Rates are set at listing from 2011 (219-365 distinct rates per quarter before, 54-69 after). The rating, score and
  estimates are listing fields.
- Leaf `L-ORDER.windows`. Nine monthly windows, 1,017-1,920 loans and 55-146 defaults each. The oldest window trains on
  50.7%. A 12-month gap would leave 6.7-32.5%.
- The repeat-borrower link is weak (6 earlier defaults). Borrowers who defaulted take no new loan (0.35% against 8.4%).
- `MonthlyLoanPayment` was zeroed or re-set after payoff for about 1% of loans. `LoanOriginalAmount` is the funded
  amount. `LenderYield = BorrowerRate - 0.01`.
- 12 cycles hold 35.4% of lifetime defaults. A 24-month horizon or the full term would keep far fewer loans, or only
  auction-era loans.
- LightGBM scores 0.721, `BorrowerRate` alone 0.691; within grade 0.614 against 0.580. Leak probe: 0 copies across the
  split. Gaming: at most +0.003.

**Consistency with precedent**

**Followed:**
- lt_vehicle_loan_default_prediction: a fixed horizon, gap 0 as an application, with its gain stated at equal size.
  Here the gain is +0.007, against +0.0018 there.
- The fixed-horizon family: bondora, cirrhosis, give_me_some_credit.
- SPLIT-20 regime cuts (aeolus).
- EV-4 licence notes.
- bondora on the funded amount: it is dropped there, and the requested amount is shipped here (change 1).

**Departs, with its fact:**
- lending_club's no-gap is an exception: its final-status target has no fixed horizon and no outcome dates. Prosper
  has the fixed horizon, so it adds no 12th SPLIT-10 exception.
- lending_club's repeat-borrower filter removed a strong link (60-78%); here the filter is a cost-free precaution on
  an exact id (alfa_battle filtered too; lt_vehicle did not, a weak link on a rebuilt key).

**A pair decided the other way:** Prosper's own assessment as inputs, against lending_club and bondora. This is
issue 2. The fact is the actor, and it needs a CC line.

**Cross item (bondora_p2p_loan_default, lending_club): two 12-month P2P default tasks, gap 12 on bondora and gap 0 on
Prosper.** Each side rests on its own equal-size measurement:

| | bondora | Prosper |
|---|---|---|
| Gain of the newest labels at equal size | +0.04 to +0.09 per window | +0.007 [-0.008, +0.021] |
| Own-borrower link | 89-99% after an earlier default, no id | 6 earlier defaults, filtered on `MemberKey` |
| History | 2009-2023, the training default rate twice the test rate | one regime, 2011-2012 |
| Gap 12 within the floor? | yes (51.7-75.4%) | no (6.7-32.5%) |

- This is consistent with SPLIT-10 ("the measurements decide"). The cross item asks the curator to confirm that
  reading: a fixed horizon makes unmatured labels harmless only where the equal-size test shows it.
- One correction is due in bondora's split audit: it cites Prosper's gain as "+0.026 AUC". That is the confounded
  comparison; the equal-size figure is +0.007.
- On the platform's own assessment, the same cross item can carry issue 2's question for all three datasets.
  lending_club keeps its no-gap exception (no fixed horizon) whatever is decided here.

</details>
