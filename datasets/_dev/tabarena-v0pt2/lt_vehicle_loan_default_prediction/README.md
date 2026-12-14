---
report_format: data-foundry-report-v2
unique_name: lt_vehicle_loan_default_prediction
container_format: 2
checksum: v2:c20f493abb452e7af0c20fe95ab58c25d6be377f51546526660b05eef78018af
build:
  uuid: 01a27282-d821-7894-8e68-160b48868a97
  checksum: v2:c20f493abb452e7af0c20fe95ab58c25d6be377f51546526660b05eef78018af
  built_at: '2026-12-14T03:05:11+00:00'
  path: lt_vehicle_loan_default_prediction/01a27282-d821-7894-8e68-160b48868a97
  data_foundry_version: 0.0.5
  git_sha: 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
data:
  n_rows: 233154
  n_features: 38
  dtypes:
    category: 13
    datetime64[ns]: 2
    float64: 2
    int64: 22
  n_test_dataset_rows: null
task:
  target: loan_default
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: loan_default
  time_on: DisbursalDate
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 7
  time_horizon_unit: days
  time_gap: null
  time_gap_unit: null
  reason: 'Five adjacent seven-day test windows of issued loans, newest first, from
    2018-09-27 through 2018-10-31

    (exclusive final boundary 2018-11-01), each trained on every loan disbursed before
    its start, without a gap

    (Andrej, 2026-11-27). The source gives no horizon (its November test is unlabeled),
    so the window is the refit

    cadence we assume: a week, which holds each weekday once (volume varies 2.71 times
    and the default rate two

    points by weekday) and has a reason that does not follow the window count. Seven
    days leave 5 windows above the

    50% training floor, against the 9 splits an IID split of this size gets (SPLIT-15
    accepts fewer); ten days

    leave 3, fourteen days 2 (4 with a floor exception) and the source''s calendar
    month 1. The oldest train holds

    120,604 of 233,154 rows (51.73%) and the newest 195,642 (83.91%); the test windows
    hold 112,550 rows in all

    (11,466 to 37,512 per window, 2,550 to 9,860 defaults). The first instalment''s
    due date is not given.

    Inferred from the monthly instalment, it falls due at least about a month after
    disbursement, so 41.6-59.3% of

    each training side (the loans of its last 30 days) holds outcomes a refit at the
    window''s start would not yet

    know. Measured on the earlier nine four-day windows (2026-11-05), they add little,
    a small part of it through

    recent default rates of the dealer, branch, staff and postcode codes, with no
    row-level link (curation notes,

    "Zero gap"). A 30-day gap would leave 21-49% of the rows for training on these
    windows. Every test window

    starts the day after the newest training labels, and 56.7% of the test rows (63,762)
    fall in the 20-31 October

    month-end and festive surge, where defaults run above the earlier months. The
    newest cohorts stay untrimmed.'
  n_train:
    min: 120604
    max: 195642
  n_test:
    min: 11466
    max: 37512
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Signed off (Andrej, 2026-11-27): 5 weekly windows
      against the 9 an IID split gets. The source gives no horizon and a week is the
      length with a reason that does not follow the count; seven-day windows keep
      5 above the 50% floor (oldest train 51.73%), ten days 3, fourteen days 2 and
      a calendar month 1.'
decisions:
- Zero gap, newest cohorts kept
---

# lt_vehicle_loan_default_prediction

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `loan_default`, scored with `roc_auc` on temporal splits by `DisbursalDate`. 233,154 rows and 38 features. Source: Other (2019).

Built as `01a27282-d821-7894-8e68-160b48868a97` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will an issued vehicle loan default on its first monthly instalment due date?

**Use case.** When a vehicle loan is up for approval at sanction, just before disbursement, the lender scores the borrower's risk of defaulting on the first monthly instalment to decide whether to grant it: the organizer's underwriting problem, with rejection rates rising as underwriting tightened.

**One row.** One issued vehicle loan/customer record; 233,154 labeled records disbursed in August-October 2018.

**Predicted.** Whether the borrower defaulted on the first monthly instalment (EMI), the organizer's binary label (21.7% defaults); the release does not give the due date.

**Known at prediction time.** The release supplies loan terms/channel, borrower profile, document flags and bureau score/history. The dictionary dates certain account aggregates to disbursement; other bureau freeze dates and account scope remain unverified (D2), with no demonstrated leakage.

**What the test data stands for.** Five seven-day windows of later issued loans, September 27-October 31, 2018, each trained on all earlier disbursals with no gap. The outcomes of at least the last month's training loans were not yet known at a window's start; measured, they add little, a small part through recent default rates of the same dealer, branch, employee or postcode.

**Our changes to the source.** Exclude the forbidden customer identifier and constant mobile flag; repair birth-date chronology, numeric history durations and missing bureau scores. The previously inspected supplied November test is unlabeled. The generated seven-day prediction-horizon label means evaluation-window width here, not a supplied due-date lag.

> **Use case fit: approximate (a stand-in with a known gap).** The rows are issued loans only: the model is trained and scored on the loans L&T approved, not every applicant. The label, a missed first EMI on its due date (21.7%), is an early-delinquency proxy for credit loss. The training side holds outcomes of at least the last month, which a refit at the window's start would not yet know. Some bureau freeze dates remain unverified, with no demonstrated leakage.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/lt_vehicle_loan_default_prediction.md`](../../../../curation/records/lt_vehicle_loan_default_prediction.md)
- The original source: <https://www.analyticsvidhya.com/datahack/contest/ltfs-datascience-finhack-an-online-hackathon/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/lt_vehicle_loan_default_prediction/`. To get them:

```text
Original organizer archive, retained intact; extract train.csv and Data Dictionary.xlsx without modification.
export DATA_FOUNDRY_WAREHOUSE="$PWD/local-data-warehouse"
mkdir -p local-data-warehouse/lt_vehicle_loan_default_prediction
curl -fL https://datahack-prod.s3.amazonaws.com/train_file/train_aox2Jxw.zip -o local-data-warehouse/lt_vehicle_loan_default_prediction/train_aox2Jxw.zip
unzip -n local-data-warehouse/lt_vehicle_loan_default_prediction/train_aox2Jxw.zip 'train.csv' 'Data Dictionary.xlsx' -d local-data-warehouse/lt_vehicle_loan_default_prediction
Archive SHA-256: 2fabf846906252bee90017b0eaa77469215f01ee65dcc24af47d8a93d3be2e00.
train.csv SHA-256: f515a34e7f72446b520b128f4ccfab7cf7761860b44e789765eb640a4e6383d6.
The original unlabeled test_bqCt9Pv.csv was inspected previously for provenance only, not joined or scored;
it was not available for fresh rereading in the 2026-10-27 qualification.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/lt_vehicle_loan_default_prediction   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/lt_vehicle_loan_default_prediction   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.analyticsvidhya.com/datahack/contest/ltfs-datascience-finhack-an-online-hackathon/ |
| year | 2019 |
| domain | finance |
| license | Not stated in the inspected organizer task and dictionary; resolve terms before release. |
| data_tags | Non-IID, Temporal, Spatial, Anonymized |
| reference | ltfs2019finhack |
| rows x columns | 233,154 x 39 |
| task.target | loan_default |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | loan_default |
| task.time_on | DisbursalDate |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | area under the ROC curve |
| reference | https://www.analyticsvidhya.com/datahack/contest/ltfs-datascience-finhack-an-online-hackathon/ |
| definition | ROC AUC between predicted default probabilities and the original observed first-EMI outcome. |

<details>
<summary>Feature types: 13 categorical, 0 string, 2 datetime</summary>

- categorical (13): `branch_id`, `supplier_id`, `manufacturer_id`, `Employment.Type`, `State_ID`, `Employee_code_ID`, `Aadhar_flag`, `PAN_flag`, `VoterID_flag`, `Driving_flag`, `Passport_flag`, `PERFORM_CNS.SCORE.DESCRIPTION`, `loan_default`
- string (0): none
- datetime (2): `Date.of.Birth`, `DisbursalDate`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{ltfs2019finhack,
  author = {{L\&T Financial Services} and {Analytics Vidhya}},
  title = {LTFS Data Science FinHack: Vehicle Loan Default Prediction},
  year = {2019},
  howpublished = {\url{https://www.analyticsvidhya.com/datahack/contest/ltfs-datascience-finhack-an-online-hackathon/}}
}
```

</details>

## Sample rows

The first 5 of 233,154 rows of the final frame (the oldest rows: the frame is sorted by `DisbursalDate`); 12 of 39 columns, the target first. Cells are cut at 40 characters.

| loan_default | disbursed_amount | asset_cost | ltv | branch_id | supplier_id | manufacturer_id | Current_pincode_ID | Date.of.Birth | Employment.Type | DisbursalDate | State_ID |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 42894 | 61420 | 71.64 | 14 | 23995 | 45 | 826 | 1982-01-01 00:00:00 | Salaried | 2018-08-01 00:00:00 | 15 |
| No | 60713 | 98753 | 62.78 | 136 | 15129 | 48 | 3726 | 1980-06-01 00:00:00 | Self employed | 2018-08-01 00:00:00 | 8 |
| No | 52878 | 79860 | 68.62 | 29 | 15406 | 48 | 5870 | 1985-03-15 00:00:00 | Self employed | 2018-08-01 00:00:00 | 3 |
| No | 42194 | 57809 | 74.9 | 77 | 22772 | 49 | 2296 | 1984-05-16 00:00:00 | Salaried | 2018-08-01 00:00:00 | 4 |
| Yes | 41330 | 72560 | 60.64 | 152 | 14606 | 45 | 5173 | 1975-01-01 00:00:00 | Self employed | 2018-08-01 00:00:00 | 3 |

## Curation notes

- Direct add/review recheck (2026-10-28): all source rows/labels, categorical network codes and exact nine temporal splits remain unchanged; Myunghwan's existing final ship and four task choices remain authoritative. Fresh full independent review found no new demonstrated timing or leakage mechanism requiring a scientific change.
- Birth-date precision caveat: 55,227 original records (23.6869%) have January 1 birth dates, unchanged by cleaning. The source establishes no sentinel or coarsening convention. Preserve the supplied dates; plausible age chronology does not verify exact day/month or biological accuracy.
- Final curator verdict (2026-10-28, Myunghwan): "ship for L&T." Accept the current first-instalment default task, source ROC AUC and nine temporal tests, preserving no end trim, retrospective finalized labels with zero added maturity gap, and evidence-conditioned bureau retention. Bureau timing, historical label availability and borrower linkage remain unverified; no build or repository integration is implied.
- Source follow-up (2026-10-28): reviewed the mirror's six vote-ranked topic metadata/comment responses and top three notebook sources via the authorized gateway. No concrete contrary source correction or leakage mechanism emerged. Original organizer-forum and mirror opening-post bodies remained unavailable; exhaustive forum coverage is not claimed.
We start with train.csv and Data Dictionary.xlsx from the original organizer's train_aox2Jxw.zip.

- Prediction point: disbursement, for issued loans and original first-instalment default; no rejected-applicant generalization. Source ROC AUC is retained.
- UniqueID is excluded as the organizer forbids it. MobileNo_Avl_Flag is 1 in all 233,154 rows and is dropped. All rows remain; the 39 source candidate features become 38.
- Numeric codes for branch, supplier, manufacturer, state and employee are categories (the postcode a number since 2026-11-05, CC below), as are employment, bureau description and five document flags. Flags co-occur and stay separate.
- Birth dates use day-month-two-digit-year. Subtract 100 years only where parsing puts birth after disbursement (19,866 rows); resulting ages are 18.00-69.13 years. This chronology repair does not independently verify biological birth dates. Birth remains datetime, without using today's date.
- Six rows have CREDIT.HISTORY.LENGTH longer than recorded age in completed months (3-100 months); three exceed it by over 24 months. One also has AVERAGE.ACCT.AGE longer by 100 months. None uses the century repair. The dictionary does not settle account scope or which field is wrong; retain with this caveat rather than guessing a repair. This is not evidence of later-populated predictors.
- AVERAGE.ACCT.AGE and CREDIT.HISTORY.LENGTH are parsed losslessly from years/months to total months, retaining their names. Every labeled value matches the format.
- Bureau scores marked No Bureau History Available or Not Scored become missing; descriptions remain categorical. Codes 0, 11 and 14-18 encode status. Historical account zeros and 448 primary/61 secondary negative balances stay: no source rule establishes that they are missing or impossible.
- PERFORM_CNS.SCORE.DESCRIPTION stays an unordered category (CLEAN-14; Lennart, 2026-11-04): it holds the bureau's risk bands, A-Very Low Risk to M-Very High Risk, beside states outside the scale (No Bureau History Available and six Not Scored: ... reasons), a second dimension. The bands' order is in PERFORM_CNS.SCORE.
- The dictionary dates PRI/SEC account counts, balances and sanctioned/disbursed totals to disbursement, and NEW.ACCTS.IN.LAST.SIX.MONTHS to the preceding six months. The freeze dates and account scope of weakly anchored score, instalment, delinquency, inquiry and duration fields remain unverified (D2). No later-populated predictor or leakage is demonstrated; names and correlations cannot establish timing. The bureau record does not count this loan: all 116,950 rows without bureau history are 0 on every PRI field and 94.1% of them have no enquiries, and the overdue and delinquency fields score flat by disbursal month.
- Curator decision (2026-10-26, Myunghwan): retain the currently supplied bureau predictors, including fields with unverified snapshot timing/account scope. Retention is not verification of prediction-time availability. Reopen only for new concrete source or actual-data evidence demonstrating incompatible field timing or a leakage mechanism.
- No exact feature duplicates or conflicting feature-vector labels occur in the labeled source. UniqueID does not recur; this does not prove distinct real borrowers. No guessed customer grouping is introduced.
- Temporal evaluation (Andrej, 2026-11-27): five whole-week windows of seven days, 27 September to 31 October 2018, 112,550 test rows (11,466 to 37,512 per window, 2,550 to 9,860 defaults), each trained on every earlier loan (51.73% to 83.91% of the 233,154 rows). A week is the only length with a reason that does not follow the window count: it holds each weekday once, where volume varies 2.71 times and the default rate two points by weekday, and it is a cadence a lender can refit on. The source gives no horizon (its November test is unlabeled and the first instalment's due date is not given). Until 2026-11-27 the windows were nine of four days, the widest equal windows that fitted the nine; the count followed the length there, which the rule on window length no longer allows. Full-table constant detection approximates the pipeline at each refit.
- The generated "Prediction horizon: 7 days" denotes only evaluation-cohort width here; the first-instalment due-date lag is not supplied.
- Zero gap (the figures below were measured on the earlier nine four-day windows, 2026-11-05, and not measured again on the weekly windows of 2026-11-27; an application of SPLIT-10 as amended 2026-11-04 and reworded 2026-11-05, Lennart): the release gives no due date. Inferred from "monthly instalment", the first instalment falls due at least about a month after disbursement (1-2 months under fixed EMI dates), so a refit at a window's start would not yet know the outcomes of the loans disbursed in the 30 days before it, 40-60% of each training side. Measured on the nine windows: no gap scores 0.007-0.017 ROC AUC above a 30-day gap, depending on the learner (untuned LightGBM, three seeds: 0.0167, 0.009-0.033 per window). A random draw of the no-gap side at the gap side's size keeps 0.0018 to 0.0051 of it across four learners, 11-44% of the gap's cost; the rest is training size. A small part runs through recent labels of the same supplier, branch, employee or postcode: at equal pool size their last-30-day default rates add 0.0026 ROC AUC (0.0005-0.0051, positive in 9 of 9 windows) beyond the older rates on top of a gap model, at most about 0.005 in other encodings; it does not grow in the newest windows, and no borrower recurs. Not through the higher default level of late October: ROC AUC is per window, the true daily default rate ranks a window's loans at only 0.503-0.530, and without the codes and the disbursal-date features the equal-size gain is 0.0019. On these nine windows a 30-day gap would leave 20-53% of the rows for training (SPLIT-14); three two-day windows from 26 October would meet the 50% floor (50.39-56.27%) with three windows instead of nine (SPLIT-15), all in the month-end surge, and at a 45-day lag no three-window design meets it (best 38.8%). Gap 0 widens the margin between learners (gradient boosting over logistic 0.0035 with a 30-day gap, 0.0079 without; the sign changes in 3 of 9 windows); the mean order holds.
- CC (2026-11-05, Lennart): the recent default rates of the supplier, branch, employee and postcode codes are not a shortcut, and gap 0 stays with the nine windows (SPLIT-9 as amended 2026-11-05). They add +0.0026 ROC AUC at equal pool size (up to +0.0057 in other encodings), the size of the effect alfa_battle_2_0_task_2 removed, but by another mechanism: each code is shared by many borrowers and no borrower recurs, so no test row is linked to its own client's earlier label, and the effect does not grow at the release end. The scores sit 0.007-0.017 above an operational refit with a 30-day gap.
- CC (2026-11-05, Lennart): gap 0 is an application of SPLIT-10, not an exception (SPLIT-10 as reworded 2026-11-05). The single due date and the labels final at release remove the selection by the outcome, not the delay: the newest training labels were unknown at a window's start, and the "Zero gap" note gives what they add. Myunghwan's "Exception to SPLIT-10" of 2026-10-23 in the record is history.
- CC (2026-11-05, Lennart): `Current_pincode_ID` ships as a number (CLEAN-14's zip-prefix clause): the masking kept the geographic order (consecutive IDs share their most common state in 99.2% of cases, 10.3% shuffled). On the 9 windows, untuned LightGBM scores ROC AUC 0.6436 with the number against 0.6387 as a category (+0.0049, ahead 9 of 9); a label-free region from the code order (53 runs, about the states) or a second column added nothing. One column, not two (CLEAN-22).
- CC (2026-11-05, Lennart): the declared metric (ROC AUC on the default probabilities, the organizer's) is checked and stays as declared.
- The newest labeled cohorts stay without release-end trimming: October's default rate (23.5%) is above August's (21.6%) and September's (19.2%), the rise holds in every risk decile and with and without bureau history, and month-ends rise on mature September labels too, so the release end shows drift (month-end and festive season), not censoring. The organizer scored its November loans on the same label, so October's labels had matured.

## Splits

Expanding-window temporal splits: 5 test window(s) of 7 days, walking back from the newest data, newest first; train is all earlier data. The test windows by `DisbursalDate`, as listed: 2018-10-25 to 2018-10-31 (37,512 test, 195,642 train rows); 2018-10-18 to 2018-10-24 (29,625 test, 166,017 train rows); 2018-10-11 to 2018-10-17 (17,660 test, 148,357 train rows); 2018-10-04 to 2018-10-10 (11,466 test, 136,891 train rows); 2018-09-27 to 2018-10-03 (16,287 test, 120,604 train rows).

Five adjacent seven-day test windows of issued loans, newest first, from 2018-09-27 through 2018-10-31
(exclusive final boundary 2018-11-01), each trained on every loan disbursed before its start, without a gap
(Andrej, 2026-11-27). The source gives no horizon (its November test is unlabeled), so the window is the refit
cadence we assume: a week, which holds each weekday once (volume varies 2.71 times and the default rate two
points by weekday) and has a reason that does not follow the window count. Seven days leave 5 windows above the
50% training floor, against the 9 splits an IID split of this size gets (SPLIT-15 accepts fewer); ten days
leave 3, fourteen days 2 (4 with a floor exception) and the source's calendar month 1. The oldest train holds
120,604 of 233,154 rows (51.73%) and the newest 195,642 (83.91%); the test windows hold 112,550 rows in all
(11,466 to 37,512 per window, 2,550 to 9,860 defaults). The first instalment's due date is not given.
Inferred from the monthly instalment, it falls due at least about a month after disbursement, so 41.6-59.3% of
each training side (the loans of its last 30 days) holds outcomes a refit at the window's start would not yet
know. Measured on the earlier nine four-day windows (2026-11-05), they add little, a small part of it through
recent default rates of the dealer, branch, staff and postcode codes, with no row-level link (curation notes,
"Zero gap"). A 30-day gap would leave 21-49% of the rows for training on these windows. Every test window
starts the day after the newest training labels, and 56.7% of the test rows (63,762) fall in the 20-31 October
month-end and festive surge, where defaults run above the earlier months. The newest cohorts stay untrimmed.

5 repeat(s) x 1 fold(s) with seed 4267; train 120,604 to 195,642 rows, test 11,466 to 37,512 rows. Prediction horizon: 7 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 195642 | 37512 | 2018-08-01 00:00:00 | 2018-10-24 00:00:00 | 2018-10-25 00:00:00 | 2018-10-31 00:00:00 |
| 1 | 0 | 166017 | 29625 | 2018-08-01 00:00:00 | 2018-10-17 00:00:00 | 2018-10-18 00:00:00 | 2018-10-24 00:00:00 |
| 2 | 0 | 148357 | 17660 | 2018-08-01 00:00:00 | 2018-10-10 00:00:00 | 2018-10-11 00:00:00 | 2018-10-17 00:00:00 |
| 3 | 0 | 136891 | 11466 | 2018-08-01 00:00:00 | 2018-10-03 00:00:00 | 2018-10-04 00:00:00 | 2018-10-10 00:00:00 |
| 4 | 0 | 120604 | 16287 | 2018-08-01 00:00:00 | 2018-09-26 00:00:00 | 2018-09-27 00:00:00 | 2018-10-03 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows lt_vehicle_loan_default_prediction`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Oct 2018 |  | 37512 | 0.839 | Yes 26.1% (about 9,800) | Yes 20.6% (about 40,214) | 0.142 | asset_cost (0.14), branch_id (0.09), State_ID (0.06) | 8: SEC.NO.OF.ACCTS, SEC.ACTIVE.ACCTS, SEC.OVERDUE.ACCTS, ... | 0.0045 |
| 1 | Oct 2018 |  | 29625 | 0.712 | Yes 22.2% (about 6,578) | Yes 20.2% (about 33,569) | 0.144 | asset_cost (0.14), branch_id (0.12), State_ID (0.09) | 8: SEC.NO.OF.ACCTS, SEC.ACTIVE.ACCTS, SEC.OVERDUE.ACCTS, ... | 0.0106 |
| 2 | Oct 2018 |  | 17660 | 0.636 | Yes 21.1% (about 3,731) | Yes 20.4% (about 30,198) | 0.253 | asset_cost (0.25), branch_id (0.09), disbursed_amount (0.08) | 8: SEC.NO.OF.ACCTS, SEC.ACTIVE.ACCTS, SEC.OVERDUE.ACCTS, ... | 0.0126 |
| 3 | Oct 2018 | Mon, Tue, Wed, Thu, Fri, Sat | 11466 | 0.587 | Yes 22.2% (about 2,550) | Yes 20.1% (about 27,529) | 0.41 | asset_cost (0.41), branch_id (0.23), State_ID (0.22) | 8: SEC.NO.OF.ACCTS, SEC.ACTIVE.ACCTS, SEC.OVERDUE.ACCTS, ... | 0.0066 |
| 4 | Sep 2018 - Oct 2018 | Tue, Wed, Thu, Fri, Sat, Sun | 16287 | 0.517 | Yes 21.0% (about 3,428) | Yes 20.3% (about 24,507) | 0.226 | asset_cost (0.23), branch_id (0.09), State_ID (0.09) | 8: SEC.NO.OF.ACCTS, SEC.ACTIVE.ACCTS, SEC.OVERDUE.ACCTS, ... | 0.0083 |

## Decisions

### 1. Zero gap, newest cohorts kept

Each window trains on every earlier disbursal; the outcomes of its last month's loans add little, a small part of it through recent default rates of the dealer, branch, staff and postcode codes (curation notes, 'Zero gap'). October's default rate is above August's and September's, so the release end shows no censoring and is not trimmed.

| DisbursalDate | rows | defaults |
|---|---|---|
| 2018-08 | 68002 | 14666 |
| 2018-09 | 66788 | 12815 |
| 2018-10 | 98364 | 23130 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 8 feature(s) mostly one value whose other values become much rarer or more common in a test window: `SEC.NO.OF.ACCTS` (r0f0 2.81% of the train rows other than 0.0, 1.09% of the test rows); `SEC.ACTIVE.ACCTS` (r0f0 1.82% of the train rows other than 0.0, 0.66% of the test rows); `SEC.OVERDUE.ACCTS` (r0f0 0.62% of the train rows other than 0.0, 0.26% of the test rows); `SEC.CURRENT.BALANCE` (r0f0 1.60% of the train rows other than 0.0, 0.59% of the test rows); `SEC.SANCTIONED.AMOUNT` (r0f0 1.78% of the train rows other than 0.0, 0.65% of the test rows); and 3 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Signed off (Andrej, 2026-11-27): 5 weekly windows against the 9 an IID split gets. The source gives no horizon and a week is the length with a reason that does not follow the count; seven-day windows keep 5 above the 50% floor (oldest train 51.73%), ten days 3, fourteen days 2 and a calendar month 1.

## Data checks

### Feature summary

<details>
<summary>Show the table (39 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Employment.Type | category | 7661 | 3.29 | 2 | Self employed, Salaried |
| branch_id | category | 0 | 0 | 82 | 2, 67, 3, 5, 36, 136, 34, 16, 19, 1 |
| supplier_id | category | 0 | 0 | 2953 | 18317, 15694, 15663, 17980, 14234, 18166, 21980, 14375, 22727, 14145 |
| manufacturer_id | category | 0 | 0 | 11 | 86, 45, 51, 48, 49, 120, 67, 145, 153, 152 |
| State_ID | category | 0 | 0 | 22 | 4, 3, 6, 13, 9, 8, 5, 14, 1, 7 |
| Employee_code_ID | category | 0 | 0 | 3270 | 2546, 620, 255, 130, 2153, 956, 184, 1466, 1494, 64 |
| Aadhar_flag | category | 0 | 0 | 2 | 1, 0 |
| PAN_flag | category | 0 | 0 | 2 | 0, 1 |
| VoterID_flag | category | 0 | 0 | 2 | 0, 1 |
| Driving_flag | category | 0 | 0 | 2 | 0, 1 |
| Passport_flag | category | 0 | 0 | 2 | 0, 1 |
| PERFORM_CNS.SCORE.DESCRIPTION | category | 0 | 0 | 20 | No Bureau History Available, C-Very Low Risk, A-Very Low Risk, D-Very Low Risk,… |
| loan_default | category | 0 | 0 | 2 | No, Yes |
| Date.of.Birth | datetime64\[ns\] | 0 | 0 | 15433 | 1988-01-01 00:00:00, 1990-01-01 00:00:00, 1987-01-01 00:00:00, 1986-01-01 00:00… |
| DisbursalDate | datetime64\[ns\] | 0 | 0 | 84 | 2018-10-31 00:00:00, 2018-10-24 00:00:00, 2018-08-31 00:00:00, 2018-10-23 00:00… |
| PERFORM_CNS.SCORE | float64 | 129785 | 55.66 | 566 | 300.0, 738.0, 825.0, 763.0, 708.0, 737.0, 836.0, 749.0, 710.0, 680.0 |
| ltv | float64 | 0 | 0 | 6579 | 85.0, 84.99, 79.99, 80.0, 75.0, 79.9, 79.79, 74.93, 90.0, 74.99 |
| disbursed_amount | int64 | 0 | 0 | 24565 | 48349, 53303, 51303, 50303, 55259, 52303, 47349, 56259, 46349, 57259 |
| asset_cost | int64 | 0 | 0 | 46252 | 68000, 67000, 72000, 70000, 74000, 66000, 73000, 75000, 69000, 65000 |
| Current_pincode_ID | int64 | 0 | 0 | 6698 | 2578, 1446, 1515, 2989, 2943, 1509, 2782, 1794, 571, 3363 |
| PRI.NO.OF.ACCTS | int64 | 0 | 0 | 108 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| PRI.ACTIVE.ACCTS | int64 | 0 | 0 | 40 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| PRI.OVERDUE.ACCTS | int64 | 0 | 0 | 22 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| PRI.CURRENT.BALANCE | int64 | 0 | 0 | 71341 | 0, 800, 400, 30000, 50000, 100000, 40000, 25000, 20000, 60000 |
| PRI.SANCTIONED.AMOUNT | int64 | 0 | 0 | 44390 | 0, 50000, 30000, 100000, 25000, 40000, 20000, 60000, 200000, 15000 |
| PRI.DISBURSED.AMOUNT | int64 | 0 | 0 | 47909 | 0, 50000, 30000, 100000, 40000, 25000, 20000, 200000, 300000, 60000 |
| SEC.NO.OF.ACCTS | int64 | 0 | 0 | 37 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| SEC.ACTIVE.ACCTS | int64 | 0 | 0 | 23 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| SEC.OVERDUE.ACCTS | int64 | 0 | 0 | 9 | 0, 1, 2, 3, 4, 5, 6, 7, 8 |
| SEC.CURRENT.BALANCE | int64 | 0 | 0 | 3246 | 0, 800, 100, 400, 1200, 589, -1, 1, 1600, 1070 |
| SEC.SANCTIONED.AMOUNT | int64 | 0 | 0 | 2223 | 0, 50000, 100000, 30000, 40000, 200000, 15000, 25000, 10000, 300000 |
| SEC.DISBURSED.AMOUNT | int64 | 0 | 0 | 2553 | 0, 50000, 100000, 200000, 40000, 300000, 30000, 500000, 150000, 400000 |
| PRIMARY.INSTAL.AMT | int64 | 0 | 0 | 28067 | 0, 1620, 1500, 1600, 2000, 2500, 1149, 1250, 1700, 1350 |
| SEC.INSTAL.AMT | int64 | 0 | 0 | 1918 | 0, 2100, 1100, 1065, 1232, 5000, 1834, 1565, 833, 50000 |
| NEW.ACCTS.IN.LAST.SIX.MONTHS | int64 | 0 | 0 | 26 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| DELINQUENT.ACCTS.IN.LAST.SIX.MONTHS | int64 | 0 | 0 | 14 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 11 |
| AVERAGE.ACCT.AGE | int64 | 0 | 0 | 192 | 0, 6, 7, 11, 10, 12, 9, 8, 13, 5 |
| CREDIT.HISTORY.LENGTH | int64 | 0 | 0 | 294 | 0, 6, 25, 7, 24, 12, 13, 11, 8, 9 |
| NO.OF_INQUIRIES | int64 | 0 | 0 | 25 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |

</details>

### Target distribution

| loan_default | count | pct |
|---|---|---|
| No | 182543 | 78.29 |
| Yes | 50611 | 21.71 |

### Numeric features

<details>
<summary>Show the table (24 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| disbursed_amount | 233154 | 54357 | 12971.3 | 13320 | 990572 |
| asset_cost | 233154 | 75865.1 | 18944.8 | 37000 | 1.62899e+06 |
| ltv | 233154 | 74.7465 | 11.4566 | 10.03 | 95 |
| Current_pincode_ID | 233154 | 3396.88 | 2238.15 | 1 | 7345 |
| PERFORM_CNS.SCORE | 103369 | 650.902 | 153.422 | 300 | 890 |
| PRI.NO.OF.ACCTS | 233154 | 2.44064 | 5.21723 | 0 | 453 |
| PRI.ACTIVE.ACCTS | 233154 | 1.0399 | 1.9415 | 0 | 144 |
| PRI.OVERDUE.ACCTS | 233154 | 0.156549 | 0.548787 | 0 | 25 |
| PRI.CURRENT.BALANCE | 233154 | 165900 | 942274 | -6.6783e+06 | 9.65249e+07 |
| PRI.SANCTIONED.AMOUNT | 233154 | 218504 | 2.37479e+06 | 0 | 1e+09 |
| PRI.DISBURSED.AMOUNT | 233154 | 218066 | 2.37774e+06 | 0 | 1e+09 |
| SEC.NO.OF.ACCTS | 233154 | 0.0590811 | 0.626795 | 0 | 52 |
| SEC.ACTIVE.ACCTS | 233154 | 0.0277027 | 0.316057 | 0 | 36 |
| SEC.OVERDUE.ACCTS | 233154 | 0.00724414 | 0.111079 | 0 | 8 |
| SEC.CURRENT.BALANCE | 233154 | 5427.79 | 170237 | -574647 | 3.60329e+07 |
| SEC.SANCTIONED.AMOUNT | 233154 | 7295.92 | 183156 | 0 | 3e+07 |
| SEC.DISBURSED.AMOUNT | 233154 | 7180 | 182593 | 0 | 3e+07 |
| PRIMARY.INSTAL.AMT | 233154 | 13105.5 | 151368 | 0 | 2.56428e+07 |
| SEC.INSTAL.AMT | 233154 | 323.268 | 15553.7 | 0 | 4.1709e+06 |
| NEW.ACCTS.IN.LAST.SIX.MONTHS | 233154 | 0.381833 | 0.955107 | 0 | 35 |
| DELINQUENT.ACCTS.IN.LAST.SIX.MONTHS | 233154 | 0.0974806 | 0.384439 | 0 | 20 |
| AVERAGE.ACCT.AGE | 233154 | 8.91576 | 15.1064 | 0 | 369 |
| CREDIT.HISTORY.LENGTH | 233154 | 16.2524 | 28.5813 | 0 | 468 |
| NO.OF_INQUIRIES | 233154 | 0.206615 | 0.706498 | 0 | 36 |

</details>

### Categorical features

<details>
<summary>Show the table (55 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Aadhar_flag | 1 | 1 | 195924 | 84.03 |
| Aadhar_flag | 2 | 0 | 37230 | 15.97 |
| Date.of.Birth | 1 | 1988-01-01 00:00:00 | 2173 | 0.93 |
| Date.of.Birth | 2 | 1990-01-01 00:00:00 | 2170 | 0.93 |
| Date.of.Birth | 3 | 1987-01-01 00:00:00 | 2127 | 0.91 |
| Date.of.Birth | 4 | 1986-01-01 00:00:00 | 2063 | 0.88 |
| Date.of.Birth | 5 | 1985-01-01 00:00:00 | 2005 | 0.86 |
| DisbursalDate | 1 | 2018-10-31 00:00:00 | 8826 | 3.79 |
| DisbursalDate | 2 | 2018-10-24 00:00:00 | 6701 | 2.87 |
| DisbursalDate | 3 | 2018-08-31 00:00:00 | 6690 | 2.87 |
| DisbursalDate | 4 | 2018-10-23 00:00:00 | 6440 | 2.76 |
| DisbursalDate | 5 | 2018-10-26 00:00:00 | 6215 | 2.67 |
| Driving_flag | 1 | 0 | 227735 | 97.68 |
| Driving_flag | 2 | 1 | 5419 | 2.32 |
| Employee_code_ID | 1 | 2546 | 628 | 0.27 |
| Employee_code_ID | 2 | 620 | 502 | 0.22 |
| Employee_code_ID | 3 | 255 | 494 | 0.21 |
| Employee_code_ID | 4 | 130 | 408 | 0.17 |
| Employee_code_ID | 5 | 2153 | 401 | 0.17 |
| Employment.Type | 1 | Self employed | 127635 | 54.74 |
| Employment.Type | 2 | Salaried | 97858 | 41.97 |
| Employment.Type | 3 | &lt;NA> | 7661 | 3.29 |
| PAN_flag | 1 | 0 | 215533 | 92.44 |
| PAN_flag | 2 | 1 | 17621 | 7.56 |
| PERFORM_CNS.SCORE.DESCRIPTION | 1 | No Bureau History Available | 116950 | 50.16 |
| PERFORM_CNS.SCORE.DESCRIPTION | 2 | C-Very Low Risk | 16045 | 6.88 |
| PERFORM_CNS.SCORE.DESCRIPTION | 3 | A-Very Low Risk | 14124 | 6.06 |
| PERFORM_CNS.SCORE.DESCRIPTION | 4 | D-Very Low Risk | 11358 | 4.87 |
| PERFORM_CNS.SCORE.DESCRIPTION | 5 | B-Very Low Risk | 9201 | 3.95 |
| Passport_flag | 1 | 0 | 232658 | 99.79 |
| Passport_flag | 2 | 1 | 496 | 0.21 |
| State_ID | 1 | 4 | 44870 | 19.24 |
| State_ID | 2 | 3 | 34078 | 14.62 |
| State_ID | 3 | 6 | 33505 | 14.37 |
| State_ID | 4 | 13 | 17884 | 7.67 |
| State_ID | 5 | 9 | 16022 | 6.87 |
| VoterID_flag | 1 | 0 | 199360 | 85.51 |
| VoterID_flag | 2 | 1 | 33794 | 14.49 |
| branch_id | 1 | 2 | 13138 | 5.63 |
| branch_id | 2 | 67 | 11328 | 4.86 |
| branch_id | 3 | 3 | 9230 | 3.96 |
| branch_id | 4 | 5 | 9218 | 3.95 |
| branch_id | 5 | 36 | 8832 | 3.79 |
| loan_default | 1 | No | 182543 | 78.29 |
| loan_default | 2 | Yes | 50611 | 21.71 |
| manufacturer_id | 1 | 86 | 109534 | 46.98 |
| manufacturer_id | 2 | 45 | 56626 | 24.29 |
| manufacturer_id | 3 | 51 | 27204 | 11.67 |
| manufacturer_id | 4 | 48 | 16710 | 7.17 |
| manufacturer_id | 5 | 49 | 10220 | 4.38 |
| supplier_id | 1 | 18317 | 1432 | 0.61 |
| supplier_id | 2 | 15694 | 1300 | 0.56 |
| supplier_id | 3 | 15663 | 1275 | 0.55 |
| supplier_id | 4 | 17980 | 1268 | 0.54 |
| supplier_id | 5 | 14234 | 1258 | 0.54 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27282-d821-7894-8e68-160b48868a97 |
| checksum | v2:c20f493abb452e7af0c20fe95ab58c25d6be377f51546526660b05eef78018af |
| built_at | 2026-12-14T03:05:11+00:00 |
| path | lt_vehicle_loan_default_prediction/01a27282-d821-7894-8e68-160b48868a97 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
