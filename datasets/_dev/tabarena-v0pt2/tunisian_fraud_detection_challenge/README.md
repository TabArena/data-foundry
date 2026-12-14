---
report_format: data-foundry-report-v2
unique_name: tunisian_fraud_detection_challenge
container_format: 2
checksum: v2:37e97a4a071fa604b62487505c62a5847a9f7fb52ff53e0ae03843b5f9d10711
build:
  uuid: 01a27286-8578-7d0a-983f-5b0966104df5
  checksum: v2:37e97a4a071fa604b62487505c62a5847a9f7fb52ff53e0ae03843b5f9d10711
  built_at: '2026-12-14T03:09:10+00:00'
  path: tunisian_fraud_detection_challenge/01a27286-8578-7d0a-983f-5b0966104df5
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
  n_rows: 20930
  n_features: 100
  dtypes:
    category: 22
    datetime64[ns]: 1
    float64: 78
  n_test_dataset_rows: null
task:
  target: target
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: fiscal_year
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf (SPLIT-36): Panel data -> fill in the covered period -> the rows that
    lack the target lie later in time

    (audits close years after the fiscal year; the newest years'' adjustments are
    still open) -> Temporal · labels

    arrive later (the labels-arrive-later step, Andrej, 2026-11-20). No gap: an audit''s
    delay runs to years, and a

    gap that long would leave fewer than three windows in five fiscal years (gap 0,
    Lennart, 2026-11-05; confirmed

    under the new leaf, Andrej, 2026-11-20). Three one-calendar-year cohort windows,
    newest first: 2017, 2016, 2015 (fiscal year 2018 is cut, LEAK-24). Each

    model trains on every earlier fiscal cohort with its labels, which the retrospective
    analyst holds, and the

    scored cohort''s labels are withheld. The previous adjustment reads only strictly
    earlier years of the same

    taxpayer, so for every test row that has one (1,216, 2,210 and 2,776 rows) it
    comes from a training row, never

    from its own window. January 1 represents an annual accounting cohort, not a verified
    audit date. These windows

    test the ranking of a later fiscal cohort, not models refitted at historical year
    starts; audit-completion dates

    are unavailable, and the 2018 cut shows that labels arrive late, so when a previous
    label became known is not

    established. One year is the evaluation-window duration, not a promised one-year
    inspection or adjustment

    horizon. The source''s own test file spans every fiscal year 2013-2018 and its
    labels were never released, so

    its split cannot be followed (SPLIT-19); these windows are our own. Three windows,
    against the 9 an IID split

    of 20,930 taxpayer-years would get: the release has five fiscal years after the
    2018 cut, and a 2014 window

    would train on 2013 alone, 29.0% of the rows, under the 30% floor (Andrej, 2026-11-20).'
  n_train:
    min: 11833
    max: 19301
  n_test:
    min: 1629
    max: 4368
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: 'Three windows, against the 9 an IID split of
      20,930 taxpayer-years would get: the release has five fiscal years after the
      2018 cut, and a 2014 window would train on 2013 alone, 29.0% of the rows, under
      the 30% floor (Andrej, 2026-11-20).'
    task_time_on_few_unique: Only five genuine fiscal-year cohorts exist (2018 is
      cut); three outer windows meet the training floor. Validation must respect the
      available annual support; finer timestamps are unavailable.
    meta_time_horizon_mismatch: Every row is an annual cohort represented at January
      1; the one-year horizon denotes the calendar cohort, while observed timestamp
      span is one point. No daily sampling or audit-duration claim is made.
decisions: []
---

# tunisian_fraud_detection_challenge

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `target`, scored with `rmse` on temporal splits by `fiscal_year`. 20,930 rows and 100 features. Source: Zindi (2019).

Built as `01a27286-8578-7d0a-983f-5b0966104df5` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How well can a model estimate an archived taxpayer-year dossier's principal tax adjustment to identify records worth further investigation?

**Use case.** For example, a Tunisian tax-control analyst looks back over the archived annual dossiers of inspected taxpayers and ranks past fiscal years for further investigation by estimated logged adjustment. In-depth verifications cover several open years, so ranking past years is the decision itself. The scored adjustment is withheld; the taxpayer's adjustments of earlier years are held history.

**One row.** One taxpayer-year (taxpayer id removed) in the supplied Ministry of Finance challenge training release: 21,295 rows of fiscal years 2013–2018, of which the 20,930 of 2013–2017 ship (2018 is cut).

**Predicted.** The source-provided log(1 + principal tax adjustment) label. Penalties are not the target. Underlying currency denomination is unspecified.

**Known at prediction time.** Taxpayer legal/activity/obligation categories (looked up at extraction), filed VAT amounts and credits, customs/government-payment aggregates and third-party income/invoice cross-checks, as supplied in the contest dossier; plus the taxpayer's adjustment in its most recent earlier fiscal year in the data and the years since it. Refund revisions and historical extraction cutoffs remain unverified.

**What the test data stands for.** Train on every earlier fiscal year and test on 2017, 2016 and 2015 separately. 64-75% of test rows have an earlier year of the same taxpayer, whose label is always on the training side. This measures ranking a later fiscal cohort with the held history; it does not date audit completion or reproduce past operational refits.

**Our changes to the source.** Cut fiscal year 2018 (365 rows): its adjustments are about 3 times smaller, most likely inspections still open at the 2019 extract. Add the taxpayer's previous adjustment and the years since it; remove the identifiers, the duplicate fiscal year, twelve zero-with-block-missingness columns, two exact copies, the cessation status (looked up at extraction) and the VAT refund paid (its fill differs by outcome). Codes are categories.

> **Use case fit: approximate (a stand-in with a known gap).** Retrospective investigation of documented annual dossiers. Every row is an inspected taxpayer-year, so the uninspected filers a real screening ranks are never seen (selection). Audit dates are absent, so when a previous adjustment became known is not dated. Kept on purpose: the refund and regularisation fields (`TVA_MTORDTVA`, `TVA_MTDJRTVA`, `TVA_DEDREG`, `TVA_CRDBLQ`, `TVA_CRDRES`, `TVA_CRDRMP`, `TVA_CRDRMC`) and 22 registry fields looked up at extraction.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/tunisian_fraud_detection_challenge.md`](../../../../curation/records/tunisian_fraud_detection_challenge.md)
- The original source: <https://zindi.world/competitions/tunisian-fraud-detection>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/tunisian_fraud_detection_challenge/`. To get them:

```text
Obtain the authorized Train.csv and VariableDescription.csv from
https://zindi.world/competitions/tunisian-fraud-detection/data (login) and place them in
local-data-warehouse/tunisian_fraud_detection_challenge/. Expected SHA-256: Train.csv
8946058bd60847cf49eb372963d05f47022c1fb820ab323227304a88aa0faa02, VariableDescription.csv
763bfdfe8774643eb3342b3e2c0935801f81c545ea9908bb64174195092b81f8. The working copy was fetched on 2026-11-04
from a public participant mirror (github.com/MohamedNennouche/Tunisian-Fraud-Detection, SUPCOM_Train.csv saved
as Train.csv; MIRROR_SOURCE.txt beside the files says so); its identity with the Zindi file rests on Lennart's
statement that his Zindi download of 2026-11-04 is byte-identical. Only Train.csv supplies benchmark rows and labels. A separate private test-file inspection informs the predictor schema; no test rows or submission labels enter this definition.
The related Sup'Com challenge is a later rerun of this source family, not another independent dataset.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/tunisian_fraud_detection_challenge   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/tunisian_fraud_detection_challenge   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Zindi: https://zindi.world/competitions/tunisian-fraud-detection |
| year | 2019 |
| domain | finance |
| license | Zindi competition rules; redistribution restricted |
| data_tags | Non-IID, Temporal |
| reference | tunisian2019fraud |
| rows x columns | 20,930 x 101 |
| task.target | target |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | fiscal_year |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | Root Mean Square Error on the supplied target |
| reference | https://zindi.africa/competitions/tunisian-fraud-detection/discussions/436 |
| definition | sqrt(mean((y - p)^2)) |

<details>
<summary>Feature types: 22 categorical, 0 string, 1 datetime</summary>

- categorical (22): `BCT_CODBUR`, `CTR_CATEGO_X`, `FJU_CODFJU`, `ACT_CODACT`, `CTR_OBLDIR`, `CTR_OBLACP`, `CTR_OBLRES`, `CTR_OBLFOP`, `CTR_OBLTFP`, `CTR_OBLDCO`, `CTR_OBLTVA`, `CTR_OFODEC`, `CTR_OFODEP`, `CTR_OFODET`, `CTR_OBLAUT`, `CTR_OBLASS`, `CTR_ODTIMB`, `CTR_OBLTCL`, `CTR_OBLTHO`, `CTR_OBLDLI`, `CTR_OBLTVI`, `CTR_RATISS`
- string (0): none
- datetime (1): `fiscal_year`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{tunisian2019fraud,
  title={Tunisian Fraud Detection Challenge},
  author={{Tunisian Ministry of Finance} and {Zindi}},
  year={2019},
  url={https://zindi.world/competitions/tunisian-fraud-detection}
}
```

</details>

## Sample rows

The first 5 of 20,930 rows of the final frame (the oldest rows: the frame is sorted by `fiscal_year`); 12 of 101 columns, the target first. Cells are cut at 40 characters.

| target | BCT_CODBUR | CTR_CATEGO_X | FJU_CODFJU | ACT_CODACT | CTR_OBLDIR | CTR_OBLACP | CTR_OBLRES | CTR_OBLFOP | CTR_OBLTFP | CTR_OBLDCO | CTR_OBLTVA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15.7052 | 16 | P | 99 | 6282 | 4 | 2 | 2 | 2 | 2 | 1 | 2 |
| 0 | 193 | C | 99 | 1013 | 4 | 2 | 2 | 2 | 2 | 1 | 2 |
| 15.3139 | 172 | P | 99 | 6208 | 8 | 2 | 2 | 2 | 2 | 1 | 2 |
| 0 | 116 | C | 99 | 4204 | 4 | 2 | 2 | 2 | 2 | 1 | 2 |
| 17.4191 | 412 | M | 21 | 4405 | 4 | 2 | 2 | 2 | 2 | 1 | 2 |

## Curation notes

- CC (2026-10-31, Myunghwan): Accepted all remaining choices: the dataset for a later requested build, both annual-time warning reasons, and Temporal (NON-IID) metadata. Temporal evaluation is preferred as closer to scanning a new year (superseded 2026-11-05: the task is the retrospective ranking of past fiscal years, with the taxpayer's earlier adjustments as held history; CC below). Six annual markers (five since the 2018 cut of 2026-11-04) constrain inner validation; January 1 represents each fiscal cohort, not event dates. Preserve the accepted retrospective scope and unknown historical availability.
- CC (2026-10-31, Myunghwan): Retrospective prediction is acceptable: looking back can identify more records worth investigating. An analyst uses archived annual dossiers with the scored adjustment withheld and historical training labels already held. This does not claim that a model was fitted at the beginning of each fiscal year. The release has no extraction, inspection, notification or label-availability dates; original timing and revisions remain unverified. This settled the retrospective task framing; final inclusion was subsequently accepted on 2026-10-31.
- Train.csv has 21,295 unique taxpayer-years from 12,387 IDs over 2013–2018. Keep every label unchanged: log(1 + principal adjustment), as described in challenge discussion 448, including 5,402 zeros, no missing/negative labels and range 0–23.5913. Dictionary RES_MNTRED names the principal target; excluded penalty RES_MNTRET is not a predictor. Zero does not establish a completed negative inspection, legal intent or national prevalence. The underlying currency unit and cohort-selection mechanism are unknown.
- Source RMSE scores the supplied log labels. target_transform is identity because this recipe applies no transform; no inverse or second log is used. This score is not monetary RMSE, recovered revenue or net benefit per audit. The later Sup'Com release belongs to the same source family, not an independent dataset.
- Fiscal year 2018 is cut (LEAK-24; Lennart, 2026-11-04: "do the change"): its nonzero adjustments have a median 1.2 log units below 2013-2017 (about 3 times smaller, Mann-Whitney p = 6e-16), within every taxpayer category, and leak probe 13 puts it out of band (median z -6.7), while 2017 is in band (p = 0.8). It fits inspections still open at the 2019 extract. 2017 stays (review panel, 2026-11-04): zero share 0.249 (2013-2016: 0.236-0.265), nonzero median 15.72 against 15.80 (p = 0.36), and a gradient-boosting mean residual of +0.18, like 2016's, against -0.71 for 2018. Its smaller count (ratio 0.53 to 2016, after 0.95, 0.76 and 0.71) continues a steady fall, so probe 13's count z of -4.6, measured against a flat band, is row selection, not label censoring; the 2017 test cohort holds the inspections that closed fastest. 2013 is left-truncated (45% of its taxpayers have no other year; leave-one-year-out residual -0.41) and is only ever training data (SPLIT-20). Its three 2018-form VAT rate columns (`TVA_CA072018`, `TVA_CA132018`, `TVA_CA192018`) are constant without it and leave. The use case stays the retrospective ranking of inspected dossiers (Lennart: "okay let us keep it").
- Retrospective evaluation uses three annual tests, newest first: 2017/2016/2015 with train/test counts 19,301/1,629; 16,201/3,100; 11,833/4,368. Earlier windows fail the half-release training floor. January 1 represents fiscal-year cohorts, not actual event dates. Fiscal order tests transfer across accounting cohorts, not historical model-refit feasibility. No delay is invented from a model score; if a past operational refit is later claimed, outcome availability must be established and the protocol reassessed.
- Drop id and CTR_MATFIS as administrative identifiers (superseded 2026-11-05: CTR_MATFIS first builds the two history features, then leaves; LEAK-33), RES_ANNIMP as an exact fiscal-year copy, twelve zero-when-observed columns whose block-missingness survives elsewhere, TVA_ACHNDD as a copy of TVA_ACHSUS, and SND_MNTPAY_E as a copy of SND_MNTTAX_E. No row is filtered besides fiscal 2018; retained values and NaNs are not imputed, clipped or rescaled. No taxpayer/label aggregates are constructed (superseded 2026-11-05: the previous adjustment and the years since it, CC below).
- Tax office, taxpayer category, legal form, activity and obligation/status codes are categorical; obligations are not all binary. CTR_RATISS ("ratissage", a control sweep) codes 0/2 are not decoded; FJU_CODFJU 99 (48.8% of rows) is undocumented and kept as a level. Months 1–12 stay numeric. Customs/invoice block missingness is not universally no activity. SND_MNTAIR_I/A are undefined in the dictionary. TVA_CRDFIN is the closing VAT credit, although the dictionary repeats "Crédit Initial": it carries over to the next year's TVA_CRDINI in 89.9% of 6,180 consecutive-year pairs.
- Contest input check: a participant-maintained SupCom mirror has 7,517 test rows and all 120 raw non-target columns in training order; its training Git blob exactly matches the supplied Train.csv. All retained host predictors (100 inputs with fiscal_year after the 2018 cut, 98 since `CTR_CESSAT` and `TVA_RESTIT` left on 2026-11-05; the two history features added that day are ours) are present and none is wholly missing in test. Refund/regularization fields contain observed nonzero test values. Target alone is absent; this yields no further schema-based exclusion. Zero-when-observed removals describe the labeled benchmark release, not universal constants: TVA_CRDREP varies in the contest test file. The test covers every fiscal year 2013–2018, so our three annual holdouts are a separate cross-cohort evaluation, not the contest holdout. The original host test download was not authenticated. Test presence is an input contract, not evidence of historical as-of timing or freedom from outcome-derived revisions.
- Potential leak, kept on purpose: refund/regularization amounts and registry fields may reflect later revisions or verification. All 23 registry fields are invariant across 5,990 repeated taxpayers. The historical declaration form contains corresponding VAT items, some qualified for corrective declarations; statutory refund processes differ. All twelve raw process-field missing masks equal ordinary VAT-return availability (1,690 absent), also within zero/positive-label strata. That refutes an additional conditional blank mechanism, not revisions to observed values. The registry snapshot includes CTR_RATISS (control sweep; 233 rows, R² about 0.001); CTR_CESSAT (cessation status) left on 2026-11-05. A fill test (filing-time covariates, 5 folds grouped by taxpayer; review panel, 2026-11-04) finds TVA_MTDJRTVA and TVA_MTORDTVA miscalibrated alike for zero and positive labels (observed/predicted 4.03 against 3.61; 14.8 against 12.7 on 22 filled rows), while TVA_RESTIT's fill differs by label (1.30 against 1.03), the revisit trigger below, so it left on 2026-11-05; dropping all three refund fields costs +0.022 RMSE. Only the taxpayer id was replaced, so the columns keep their names (Lennart, 2026-11-04). Retain these host-released inputs under LEAK-38 while timing is untestable (superseded 2026-11-05 for the 22 registry fields that stay: looked up at extraction, their timing is known, so LEAK-10 decides, and they stay because no mechanism ties a registry change to the adjustment, unlike `CTR_CESSAT`; CC below). The refund and regularisation fields (`TVA_MTORDTVA`, `TVA_MTDJRTVA`, `TVA_DEDREG`, `TVA_CRDBLQ`, `TVA_CRDRES`, `TVA_CRDRMP`, `TVA_CRDRMC`) stay under LEAK-38 as amended on 2026-11-05 (host-released fields, anonymised or named, whose timing cannot be tested) and are named in `fit_reason` as kept (USE-8); revisit on original/as-of returns, audit/extract/notification dates or a measured same-outcome recording mechanism. A confirmed leak requires repair/drop regardless of ablation score.
- CC (2026-11-05, Lennart): drop `CTR_CESSAT` (LEAK-10, attributes looked up after the outcome leave whatever their size): every registry field is constant within a taxpayer, so the cessation status was looked up at extraction, and a firm that ceased later carries "ceased" on all its earlier years (ceased share 5.5% in 2013, 2.7% in 2017; ceased rows' mean target 10.06 against 11.88). Dropping it costs +0.015 RMSE (3 windows by 2 seeds), below the ±0.03 noise per split.
- CC (2026-11-05, Lennart): drop `TVA_RESTIT`, the VAT refund paid (LEAK-38's own clause, then LEAK-10; as kick and expresso_churn_prediction, 2026-10-22): a fill model on filing-time covariates (5 folds grouped by taxpayer) gives observed/predicted 1.30 on zero-adjustment rows against 1.03 on positive ones (95% interval of the gap 0.026-0.042), so whether a refund was paid depends on the outcome; a plausible mechanism is a refund paid after a verification that found nothing. `TVA_MTORDTVA` and `TVA_MTDJRTVA` stay under LEAK-38: miscalibrated alike for both labels.
- CC (2026-11-05, Lennart): the taxpayer's earlier adjustments are held history (USE-10, LEAK-34, as corporate_credit_rating's previous rating and ieee_fraud_detection's `uid`). `previous_target` is the target of the taxpayer's most recent earlier fiscal year in the data and `years_since_previous_target` the years since it (1-4); both are missing for 58.5% of rows (every 2013 row; 25.4%, 28.7% and 36.4% of the 2017, 2016 and 2015 test rows). `_clean` builds them from `CTR_MATFIS` over strictly earlier years, then drops the id (LEAK-33). On the shipped windows every test row with a previous label (1,216, 2,210 and 2,776) takes it from a training row, none from its own window. What sets this apart from lt_vehicle_loan_default_prediction, moved to the decision at disbursement on 2026-11-04: Tunisian in-depth verifications cover several open years (Ministère des Finances FAQ, https://www.finances.gov.tn/fr/faq?page=3), so ranking past years is the real decision, while a loan cannot be approved after the fact. LightGBM (the panel's settings, 3 windows by 2 seeds): mean RMSE 6.021 to 5.476 with the codes as numbers, as the panel ran it (5.996 to 5.462 on 2026-11-04, before `CTR_CESSAT` and `TVA_RESTIT` left), and 5.863 to 5.533 with the shipped categories; the dummy scores 7.056. Two doubts stay on record: the late 2018 labels (2018 is cut) show that a year's label can arrive after the next year is inspected, and the hole test (0.794 vs 0.803) that leans against one inspection settling several years is circumstantial (EV-6). Gap 0 stays under SPLIT-10 as amended: the late labels are recorded, and the earlier years' labels are held history in this framing.
- CC (2026-11-05, Lennart): the refund and regularisation fields stay under LEAK-38 as amended the same day, whose scope is host-released fields, anonymised or named, whose timing cannot be tested; they are named in `fit_reason` as kept (USE-8). The 22 registry fields that stay were looked up at extraction, so LEAK-10 decides, not LEAK-38: they stay because no mechanism ties a registry change to the adjustment, unlike `CTR_CESSAT`, dropped (choice a of the consistency check; a LEAK-10 Cases row in leak_checks.md).
- Retain seven excess full-row copies and twenty-one conflicting-label rows (nineteen before `CTR_CESSAT` and `TVA_RESTIT` left on 2026-11-05): they are distinct taxpayer-years with sparse financial profiles, within the same fiscal cohort. Thirty-one rows participate in conflicting feature groups. Since the two history features of 2026-11-05: five excess copies, eleven conflicting-label rows, twenty rows in nine conflicting feature groups. No full-feature copy including fiscal year crosses a cutoff; copies after removing time can be natural recurring profiles and are separately measured. Do not deduplicate different taxpayers or infer independent audit appointments. The shrinking latest cohort (2017, 1,629 rows) and missing-data coverage limit broad generalization.
- Taxpayer history across the cutoff (review panel, 2026-11-04; settled 2026-11-05, CC below): 64-75% of test rows have their taxpayer in training, and the 23 registry columns shipped then (22 since `CTR_CESSAT` left), invariant within a taxpayer, single out 59.6% of the 12,244 taxpayers on their own although CTR_MATFIS is dropped. Removing the test taxpayers' training rows costs +0.12 to +0.19 RMSE beyond a size-matched removal (3 windows, LightGBM); a participant who links taxpayers and uses their earlier labels gains 0.25-0.56. Consecutive-year labels agree on zero vs nonzero for 86% of pairs (62% if independent), and two years the same distance apart agree as much when the year between them is missing from the data as when it is present (0.794 vs 0.803 two years apart), which fits persistent taxpayer behaviour more than one inspection settling several years; no audit dates exist to settle it.
- The score: 56-60% of the squared error (HistGradientBoosting, test years 2015-2017) comes from the true zeros, 25% of rows, so RMSE on the log label mostly rewards telling whether an inspection finds anything, not the size of the adjustment.

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 year, starting at 2017, 2016, 2015, newest first; train is all earlier data. The test windows by `fiscal_year`, as listed: 2017-01-01 (1,629 test, 19,301 train rows); 2016-01-01 (3,100 test, 16,201 train rows); 2015-01-01 (4,368 test, 11,833 train rows).

Leaf (SPLIT-36): Panel data -> fill in the covered period -> the rows that lack the target lie later in time
(audits close years after the fiscal year; the newest years' adjustments are still open) -> Temporal · labels
arrive later (the labels-arrive-later step, Andrej, 2026-11-20). No gap: an audit's delay runs to years, and a
gap that long would leave fewer than three windows in five fiscal years (gap 0, Lennart, 2026-11-05; confirmed
under the new leaf, Andrej, 2026-11-20). Three one-calendar-year cohort windows, newest first: 2017, 2016, 2015 (fiscal year 2018 is cut, LEAK-24). Each
model trains on every earlier fiscal cohort with its labels, which the retrospective analyst holds, and the
scored cohort's labels are withheld. The previous adjustment reads only strictly earlier years of the same
taxpayer, so for every test row that has one (1,216, 2,210 and 2,776 rows) it comes from a training row, never
from its own window. January 1 represents an annual accounting cohort, not a verified audit date. These windows
test the ranking of a later fiscal cohort, not models refitted at historical year starts; audit-completion dates
are unavailable, and the 2018 cut shows that labels arrive late, so when a previous label became known is not
established. One year is the evaluation-window duration, not a promised one-year inspection or adjustment
horizon. The source's own test file spans every fiscal year 2013-2018 and its labels were never released, so
its split cannot be followed (SPLIT-19); these windows are our own. Three windows, against the 9 an IID split
of 20,930 taxpayer-years would get: the release has five fiscal years after the 2018 cut, and a 2014 window
would train on 2013 alone, 29.0% of the rows, under the 30% floor (Andrej, 2026-11-20).

3 repeat(s) x 1 fold(s) with seed 4267; train 11,833 to 19,301 rows, test 1,629 to 4,368 rows. Prediction horizon: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 19301 | 1629 | 2013-01-01 00:00:00 | 2016-01-01 00:00:00 | 2017-01-01 00:00:00 | 2017-01-01 00:00:00 |
| 1 | 0 | 16201 | 3100 | 2013-01-01 00:00:00 | 2015-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 |
| 2 | 0 | 11833 | 4368 | 2013-01-01 00:00:00 | 2014-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows tunisian_fraud_detection_challenge`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2017 | Sun | 1629 | 0.922 | mean 11.84, median 14.98, p10 0, p90 18.01 | mean 11.8, median 15, p10 0, p90 17.93 | 0.632 | years_since_previous_target (0.63), previous_target (0.56), TVA_CHAF12 (0.13) | 37: TVA_CHAFF7, TVA_CHAF10, TVA_CHAF15, ... | 0.0018 |
| 1 | Jan 2016 | Fri | 3100 | 0.774 | mean 12.07, median 15.1, p10 0, p90 18.02 | mean 11.75, median 14.98, p10 0, p90 17.91 | 0.784 | years_since_previous_target (0.78), previous_target (0.64), AX5_MNTMAR (0.10) | 37: TVA_CHAFF7, TVA_CHAF10, TVA_CHAF15, ... | 0.0023 |
| 2 | Jan 2015 | Thu | 4368 | 0.565 | mean 11.78, median 15.04, p10 0, p90 17.97 | mean 11.74, median 14.96, p10 0, p90 17.89 | 0.805 | previous_target (0.80), TVA_CHAF22 (0.18), AX5_MNTMAR (0.15) | 37: TVA_CHAFF7, TVA_CHAF10, TVA_CHAF15, ... | 0.0025 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 5 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 11 row(s) (0.1%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_feature_rare_rate_shift`: 11 feature(s) mostly one value whose other values become much rarer or more common in a test window: `CTR_OBLTFP` (r0f0 4.87% of the train rows other than 2, 7.80% of the test rows); `CTR_OBLTVA` (r0f0 3.71% of the train rows other than 2, 6.26% of the test rows); `TVA_CHAF22` (r0f0 6.40% of the train rows other than 0.0, 0.00% of the test rows); `TVA_MACHN` (r0f0 3.08% of the train rows other than 0.0, 0.26% of the test rows); `TVA_MCESQ` (r0f0 4.39% of the train rows other than 0.0, 0.97% of the test rows); and 6 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Three windows, against the 9 an IID split of 20,930 taxpayer-years would get: the release has five fiscal years after the 2018 cut, and a 2014 window would train on 2013 alone, 29.0% of the rows, under the 30% floor (Andrej, 2026-11-20).
- `task_time_on_few_unique`: Only five genuine fiscal-year cohorts exist (2018 is cut); three outer windows meet the training floor. Validation must respect the available annual support; finer timestamps are unavailable.
- `meta_time_horizon_mismatch`: Every row is an annual cohort represented at January 1; the one-year horizon denotes the calendar cohort, while observed timestamp span is one point. No daily sampling or audit-duration claim is made.

## Data checks

### Feature summary

<details>
<summary>Show the table (101 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| CTR_OFODEC | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OFODEP | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OFODET | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OBLAUT | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OBLASS | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_ODTIMB | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OBLTHO | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OBLDLI | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| CTR_OBLTVI | category | 10 | 0.05 | 2 | 1.0, 2.0 |
| BCT_CODBUR | category | 0 | 0 | 158 | 500, 700, 172, 193, 137, 197, 246, 113, 404, 92 |
| CTR_CATEGO_X | category | 0 | 0 | 4 | M, C, P, N |
| FJU_CODFJU | category | 0 | 0 | 16 | 99, 22, 21, 23, 20, 29, 13, 10, 14, 41 |
| ACT_CODACT | category | 0 | 0 | 525 | 4204, 4221, 6306, 4101, 3601, 3912, 6307, 6102, 6105, 4401 |
| CTR_OBLDIR | category | 0 | 0 | 7 | 4, 8, 6, 5, 1, 2, 9 |
| CTR_OBLACP | category | 0 | 0 | 2 | 2, 1 |
| CTR_OBLRES | category | 0 | 0 | 3 | 2, 1, 5 |
| CTR_OBLFOP | category | 0 | 0 | 4 | 2, 1, 3, 5 |
| CTR_OBLTFP | category | 0 | 0 | 3 | 2, 1, 3 |
| CTR_OBLDCO | category | 0 | 0 | 2 | 1, 2 |
| CTR_OBLTVA | category | 0 | 0 | 2 | 2, 3 |
| CTR_OBLTCL | category | 0 | 0 | 3 | 3, 1, 2 |
| CTR_RATISS | category | 0 | 0 | 2 | 0, 2 |
| fiscal_year | datetime64\[ns\] | 0 | 0 | 5 | 2013-01-01 00:00:00, 2014-01-01 00:00:00, 2015-01-01 00:00:00, 2016-01-01 00:00… |
| SND_MNTPRD_E | float64 | 19722 | 94.23 | 1208 | 673978648.0, 2271398950.0, 16797000.0, 3952711.0, 108869185.0, 1077471224.0, 47… |
| SND_MNTTAX_E | float64 | 19722 | 94.23 | 82 | 0.0, 23097900.0, 4161015.0, 1836279.0, 264755600.0, 88410.0, 24960000.0, 587931… |
| FAC_MNTPRI_F | float64 | 19136 | 91.43 | 1791 | 700000.0, 3200000.0, 307203750.0, 2220301774.0, 100609920.0, 31711587249.0, 270… |
| FAC_MFODEC_F | float64 | 19136 | 91.43 | 335 | 0.0, 225000.0, 3389011.0, 709186.0, 17421325.0, 843810.0, 7626497.0, 6906863.0,… |
| FAC_MNTDCO_F | float64 | 19136 | 91.43 | 11 | 0.0, 1995604.0, 18000.0, 18.0, 101210.0, 1000.0, 918000.0, 1.0, 54700.0, 152991… |
| FAC_MNTTVA_F | float64 | 19136 | 91.43 | 1755 | 0.0, 126000.0, 576000.0, 35964395.0, 2359440.0, 13579661439.0, 4140158.0, 39007… |
| FAC_MNTPRI_C | float64 | 18884 | 90.22 | 1953 | 7068360.0, 28279188.0, 50055588.0, 26132556.0, 8320980.0, 22716768.0, 57647808.… |
| FAC_MFODEC_C | float64 | 18884 | 90.22 | 480 | 0.0, 128786.0, 3371066.0, 2100.0, 221782.0, 220218.0, 150000.0, 15400.0, 4082.0… |
| FAC_MNTDCO_C | float64 | 18884 | 90.22 | 36 | 0.0, 1000.0, 2500.0, 18000.0, 1845053.0, 400.0, 357953.0, 1200.0, 1354.0, 16166… |
| FAC_MNTTVA_C | float64 | 18884 | 90.22 | 1918 | 0.0, 1272300.0, 10376424.0, 16193412.0, 17510544.0, 4265652.0, 9009792.0, 50902… |
| SND_MNTPRD_A | float64 | 18077 | 86.37 | 2032 | 1000000.0, 2000000.0, 3000000.0, 4000000.0, 6000000.0, 1500000.0, 8000000.0, 50… |
| SND_MNTTVA_A | float64 | 18077 | 86.37 | 257 | 0.0, 390092.0, 104777508.0, 102908.0, 258090.0, 1656653.0, 802546.0, 13033216.0… |
| SND_MNTDRC_A | float64 | 18077 | 86.37 | 11 | 0.0, 25320.0, 1613439012.0, 6074122.0, 257169454.0, 5416.0, 793188421.0, 220609… |
| SND_MNTTAX_A | float64 | 18077 | 86.37 | 587 | 10000.0, 20000.0, 30000.0, 40000.0, 50000.0, 60000.0, 0.0, 70000.0, 80000.0, 90… |
| SND_MNTPAY_A | float64 | 18077 | 86.37 | 622 | 10000.0, 20000.0, 30000.0, 40000.0, 50000.0, 60000.0, 0.0, 70000.0, 80000.0, 90… |
| SND_MNTAIR_A | float64 | 18077 | 86.37 | 21 | 0.0, 1741167.0, 107545.0, 180422.0, 14479443.0, 88435547.0, 392.0, 96216.0, 375… |
| SND_MNTPRD_I | float64 | 17285 | 82.58 | 3641 | 158490570.0, 15000000.0, 183450066.0, 79245285.0, 17547984798.0, 1366892288.0, … |
| SND_MNTTVA_I | float64 | 17285 | 82.58 | 3376 | 0.0, 9509434.0, 11007003.0, 19018868.0, 129885766.0, 1346299.0, 1263600.0, 1141… |
| SND_MNTDRC_I | float64 | 17285 | 82.58 | 687 | 0.0, 60.0, 10.0, 180.0, 120.0, 900.0, 20.0, 360.0, 240.0, 42.0 |
| SND_MNTTAX_I | float64 | 17285 | 82.58 | 3495 | 10000.0, 20000.0, 30000.0, 40000.0, 60000.0, 50000.0, 120000.0, 70000.0, 140000… |
| SND_MNTPAY_I | float64 | 17285 | 82.58 | 3509 | 10000.0, 20000.0, 30000.0, 40000.0, 60000.0, 50000.0, 120000.0, 70000.0, 140000… |
| SND_MNTAIR_I | float64 | 17285 | 82.58 | 1641 | 0.0, 894314324.0, 64315904.0, 29689476.0, 95684711.0, 322398.0, 24883082.0, 189… |
| ADB_MNTORD | float64 | 15573 | 74.41 | 5210 | 500000.0, 1000000.0, 2000000.0, 4500000.0, 350000.0, 150000.0, 708000.0, 600000… |
| previous_target | float64 | 12244 | 58.5 | 6087 | 0.0, 0.6931, 12.1007, 18.4547, 17.1116, 17.399, 15.0784, 14.2195, 12.1175, 15.2… |
| years_since_previous_target | float64 | 12244 | 58.5 | 4 | 1.0, 2.0, 3.0, 4.0 |
| AX1_BRTIMP | float64 | 5011 | 23.94 | 321 | 0.0, 38328780.0, 18435258.0, 24000000.0, 19874340.0, 168527004.0, 80935764.0, 2… |
| AX2_HONORA | float64 | 5011 | 23.94 | 4993 | 0.0, 24000.0, 4000000.0, 500000.0, 2800000.0, 2000000.0, 1500000.0, 2500000.0, … |
| AX2_LOYERS | float64 | 5011 | 23.94 | 1172 | 0.0, 1200000.0, 3600000.0, 2400000.0, 6000000.0, 28320000.0, 1800000.0, 1000000… |
| AX3_REVCAP | float64 | 5011 | 23.94 | 4544 | 0.0, 20.0, 500.0, 345.0, 370.0, 1120.0, 15.0, 875.0, 375.0, 1390.0 |
| AX5_MNTMAR | float64 | 5011 | 23.94 | 9113 | 0.0, 48000.0, 5000000.0, 3000000.0, 2000000.0, 10000000.0, 30000000.0, 3600000.… |
| TVA_CHAFF6 | float64 | 1681 | 8.03 | 3689 | 0.0, 1200000.0, 24000000.0, 200000.0, 12000000.0, 15000000.0, 2000000.0, 760000… |
| TVA_CHAFF7 | float64 | 1681 | 8.03 | 128 | 0.0, 4.0, 3.0, 8.0, 681160.0, 692134.0, 40309920.0, 692043.0, 20010665.0, 23757… |
| TVA_CHAF10 | float64 | 1681 | 8.03 | 13 | 0.0, 4.0, 60000.0, 96607.0, 10000000.0, 25262491.0, 292228.0, 3861224.0, 3.0, 1… |
| TVA_CHAF12 | float64 | 1681 | 8.03 | 5104 | 0.0, 1200000.0, 3.0, 12000000.0, 800000.0, 2400000.0, 8000000.0, 2000000.0, 600… |
| TVA_CHAF15 | float64 | 1681 | 8.03 | 194 | 0.0, 4.0, 1504053.0, 3510613.0, 53337767.0, 154313600.0, 4643050.0, 13575900.0,… |
| TVA_CHAF18 | float64 | 1681 | 8.03 | 9966 | 0.0, 3000000.0, 1200000.0, 12000000.0, 400000.0, 4500000.0, 4800000.0, 2400000.… |
| TVA_CHAF22 | float64 | 1681 | 8.03 | 1129 | 0.0, 3.0, 4.0, 90900.0, 13384924.0, 106783.0, 215783280.0, 183587756.0, 1338378… |

(41 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 25.33 | -0.943 | -1.107 | 50.224 | 1.511 | log1p | 117574 | 2.5473e+16 | exponential |

### Numeric features

<details>
<summary>Show the table (78 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| TVA_CHAFF6 | 19249 | 1.67725e+08 | 2.02435e+09 | 0 | 9.6909e+10 |
| TVA_CHAFF7 | 19249 | 149186 | 5.16886e+06 | 0 | 3.84798e+08 |
| TVA_CHAF10 | 19249 | 2824.57 | 223866 | 0 | 2.52625e+07 |
| TVA_CHAF12 | 19249 | 1.89252e+08 | 2.84193e+09 | 0 | 2.02945e+11 |
| TVA_CHAF15 | 19249 | 322866 | 1.15936e+07 | 0 | 1.32603e+09 |
| TVA_CHAF18 | 19249 | 1.88115e+09 | 2.07635e+10 | 0 | 1.05081e+12 |
| TVA_CHAF22 | 19249 | 1.564e+07 | 4.66198e+08 | 0 | 4.5062e+10 |
| TVA_CHAF29 | 19249 | 75.5965 | 7211.11 | 0 | 940981 |
| TVA_TOTDUE | 19249 | 3.78989e+08 | 3.7977e+09 | 0 | 1.89307e+11 |
| TVA_MOIDEB | 19249 | 1.19622 | 1.15991 | 1 | 12 |
| TVA_CRDINI | 19249 | 6.61815e+07 | 5.81806e+08 | 0 | 3.53917e+10 |
| TVA_BASIMB | 19249 | 2.61453e+06 | 6.46376e+07 | 0 | 4.80976e+09 |
| TVA_DEDIMB | 19249 | 470615 | 1.16348e+07 | 0 | 8.65758e+08 |
| TVA_BASEQL | 19249 | 2.19606e+08 | 4.87076e+09 | 0 | 2.33014e+11 |
| TVA_DEDEQL | 19249 | 3.4694e+07 | 7.77534e+08 | 0 | 3.89458e+10 |
| TVA_BASEQI | 19249 | 9.37649e+07 | 4.47164e+09 | 0 | 5.59485e+11 |
| TVA_DEDEQI | 19249 | 9.92393e+06 | 2.83776e+08 | 0 | 1.93781e+10 |
| TVA_BASAUL | 19249 | 1.25451e+09 | 1.13498e+10 | 0 | 5.92084e+11 |
| TVA_DEDAUL | 19249 | 1.96064e+08 | 1.65096e+09 | 0 | 6.83203e+10 |
| TVA_BASAUI | 19249 | 5.3568e+08 | 5.3645e+09 | 0 | 3.4663e+11 |
| TVA_DEDAUI | 19249 | 8.4506e+07 | 7.08534e+08 | 0 | 2.43599e+10 |
| TVA_BASRSM | 19249 | 4.22099e+07 | 7.59416e+08 | 0 | 7.96594e+10 |
| TVA_DEDRSM | 19249 | 1.7896e+07 | 2.80042e+08 | 0 | 2.62468e+10 |
| TVA_RSNRES | 19249 | 2.7015e+06 | 1.03104e+08 | 0 | 8.42081e+09 |
| TVA_TRSPOR | 19249 | 123828 | 2.51274e+06 | 0 | 1.39125e+08 |
| TVA_DEDREG | 19249 | 1.16758e+06 | 3.24109e+07 | 0 | 3.81212e+09 |
| TVA_MNTPAY | 19249 | 6.33378e+07 | 1.63133e+09 | 0 | 1.07067e+11 |
| TVA_MOIFIN | 19249 | 11.8515 | 0.990771 | 1 | 12 |
| TVA_CRDFIN | 19249 | 6.74914e+07 | 6.501e+08 | 0 | 4.25247e+10 |
| TVA_ACHSUS | 19249 | 688975 | 3.61966e+07 | 0 | 4.16131e+09 |
| TVA_ACHEXO | 19249 | 3.11294e+07 | 9.6136e+08 | 0 | 6.49565e+10 |
| TVA_CAFEXP | 19249 | 4.20192e+08 | 4.91122e+09 | 0 | 3.02716e+11 |
| TVA_CAFSUS | 19249 | 2.23063e+08 | 3.44008e+09 | 0 | 1.76045e+11 |
| TVA_CAFEXO | 19249 | 2.21494e+08 | 7.7061e+09 | 0 | 7.29589e+11 |
| TVA_AACHAB | 19249 | 86630.5 | 5.49761e+06 | 0 | 6.02712e+08 |
| TVA_CRDBLQ | 19249 | 680659 | 2.19289e+07 | 0 | 1.38098e+09 |
| TVA_CRDRES | 19249 | 417857 | 1.62347e+07 | 0 | 1.13419e+09 |
| TVA_CRDRMP | 19249 | 4.77887e+06 | 1.6909e+08 | 0 | 1.10249e+10 |
| TVA_CRDRMC | 19249 | 5.04159e+06 | 1.70326e+08 | 0 | 1.10249e+10 |
| TVA_MACHN | 19249 | 3.71232e+06 | 5.33035e+07 | 0 | 3.06541e+09 |
| TVA_MCESQ | 19249 | 2.54852e+07 | 4.508e+08 | 0 | 1.95285e+10 |
| TVA_MTVLSM | 19249 | 324018 | 1.37948e+07 | 0 | 1.38919e+09 |
| TVA_TXVLSM | 19249 | 55513.5 | 2.43253e+06 | 0 | 2.50055e+08 |
| TVA_MTALSM | 19249 | 239041 | 1.3037e+07 | 0 | 1.38919e+09 |
| TVA_TXALSM | 19249 | 42696.3 | 2.34656e+06 | 0 | 2.50055e+08 |
| TVA_MTORDTVA | 19249 | 2.15729e+06 | 1.46415e+08 | 0 | 1.90244e+10 |
| TVA_MTDJRTVA | 19249 | 5.52163e+06 | 2.49157e+08 | 0 | 2.9501e+10 |
| ADB_MNTORD | 5357 | 5.41812e+08 | 2.80993e+09 | 25523 | 6.81394e+10 |
| SND_MNTPRD_I | 3645 | 3.58235e+09 | 1.57755e+10 | 48889 | 6.78716e+11 |
| SND_MNTTVA_I | 3645 | 5.11293e+08 | 1.6154e+09 | 0 | 2.42519e+10 |
| SND_MNTDRC_I | 3645 | 4.64936e+07 | 7.30783e+08 | 0 | 2.25999e+10 |
| SND_MNTTAX_I | 3645 | 1.3371e+08 | 5.12771e+08 | 10000 | 1.34558e+10 |
| SND_MNTPAY_I | 3645 | 6.88289e+08 | 2.41171e+09 | 10000 | 4.78581e+10 |
| SND_MNTAIR_I | 3645 | 3.95982e+08 | 5.54275e+09 | 0 | 2.15355e+11 |
| SND_MNTPRD_E | 1208 | 1.66568e+09 | 4.52517e+09 | 43864 | 4.44084e+10 |
| SND_MNTTAX_E | 1208 | 5.2063e+06 | 4.08295e+07 | 0 | 8.26593e+08 |
| SND_MNTPRD_A | 2853 | 8.16307e+09 | 5.2808e+10 | 99113 | 1.10212e+12 |
| SND_MNTTVA_A | 2853 | 1.90224e+06 | 5.11501e+07 | 0 | 2.59164e+09 |
| SND_MNTDRC_A | 2853 | 1.70996e+06 | 5.34799e+07 | 0 | 2.20609e+09 |
| SND_MNTTAX_A | 2853 | 1.28882e+06 | 6.43549e+06 | 0 | 1.40754e+08 |

(18 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (77 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ACT_CODACT | 1 | 4204 | 1741 | 8.32 |
| ACT_CODACT | 2 | 4221 | 860 | 4.11 |
| ACT_CODACT | 3 | 6306 | 782 | 3.74 |
| ACT_CODACT | 4 | 4101 | 657 | 3.14 |
| ACT_CODACT | 5 | 3601 | 388 | 1.85 |
| BCT_CODBUR | 1 | 500 | 813 | 3.88 |
| BCT_CODBUR | 2 | 700 | 761 | 3.64 |
| BCT_CODBUR | 3 | 172 | 456 | 2.18 |
| BCT_CODBUR | 4 | 193 | 436 | 2.08 |
| BCT_CODBUR | 5 | 137 | 395 | 1.89 |
| CTR_CATEGO_X | 1 | M | 10712 | 51.18 |
| CTR_CATEGO_X | 2 | C | 5689 | 27.18 |
| CTR_CATEGO_X | 3 | P | 4521 | 21.6 |
| CTR_CATEGO_X | 4 | N | 8 | 0.04 |
| CTR_OBLACP | 1 | 2 | 20090 | 95.99 |
| CTR_OBLACP | 2 | 1 | 840 | 4.01 |
| CTR_OBLASS | 1 | 1.0 | 20919 | 99.95 |
| CTR_OBLASS | 2 | &lt;NA> | 10 | 0.05 |
| CTR_OBLASS | 3 | 2.0 | 1 | 0 |
| CTR_OBLAUT | 1 | 1.0 | 20497 | 97.93 |
| CTR_OBLAUT | 2 | 2.0 | 423 | 2.02 |
| CTR_OBLAUT | 3 | &lt;NA> | 10 | 0.05 |
| CTR_OBLDCO | 1 | 1 | 20822 | 99.48 |
| CTR_OBLDCO | 2 | 2 | 108 | 0.52 |
| CTR_OBLDIR | 1 | 4 | 18104 | 86.5 |
| CTR_OBLDIR | 2 | 8 | 1937 | 9.25 |
| CTR_OBLDIR | 3 | 6 | 817 | 3.9 |
| CTR_OBLDIR | 4 | 5 | 61 | 0.29 |
| CTR_OBLDIR | 5 | 1 | 8 | 0.04 |
| CTR_OBLDLI | 1 | 1.0 | 20129 | 96.17 |
| CTR_OBLDLI | 2 | 2.0 | 791 | 3.78 |
| CTR_OBLDLI | 3 | &lt;NA> | 10 | 0.05 |
| CTR_OBLFOP | 1 | 2 | 19413 | 92.75 |
| CTR_OBLFOP | 2 | 1 | 1504 | 7.19 |
| CTR_OBLFOP | 3 | 3 | 10 | 0.05 |
| CTR_OBLFOP | 4 | 5 | 3 | 0.01 |
| CTR_OBLRES | 1 | 2 | 20446 | 97.69 |
| CTR_OBLRES | 2 | 1 | 481 | 2.3 |
| CTR_OBLRES | 3 | 5 | 3 | 0.01 |
| CTR_OBLTCL | 1 | 3 | 20749 | 99.14 |
| CTR_OBLTCL | 2 | 1 | 179 | 0.86 |
| CTR_OBLTCL | 3 | 2 | 2 | 0.01 |
| CTR_OBLTFP | 1 | 2 | 19863 | 94.9 |
| CTR_OBLTFP | 2 | 1 | 1057 | 5.05 |
| CTR_OBLTFP | 3 | 3 | 10 | 0.05 |
| CTR_OBLTHO | 1 | 1.0 | 20643 | 98.63 |
| CTR_OBLTHO | 2 | 2.0 | 277 | 1.32 |
| CTR_OBLTHO | 3 | &lt;NA> | 10 | 0.05 |
| CTR_OBLTVA | 1 | 2 | 20111 | 96.09 |
| CTR_OBLTVA | 2 | 3 | 819 | 3.91 |
| CTR_OBLTVI | 1 | 1.0 | 20876 | 99.74 |
| CTR_OBLTVI | 2 | 2.0 | 44 | 0.21 |
| CTR_OBLTVI | 3 | &lt;NA> | 10 | 0.05 |
| CTR_ODTIMB | 1 | 1.0 | 11021 | 52.66 |
| CTR_ODTIMB | 2 | 2.0 | 9899 | 47.3 |
| CTR_ODTIMB | 3 | &lt;NA> | 10 | 0.05 |
| CTR_OFODEC | 1 | 1.0 | 19007 | 90.81 |
| CTR_OFODEC | 2 | 2.0 | 1913 | 9.14 |
| CTR_OFODEC | 3 | &lt;NA> | 10 | 0.05 |
| CTR_OFODEP | 1 | 1.0 | 20850 | 99.62 |

(17 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-8578-7d0a-983f-5b0966104df5 |
| checksum | v2:37e97a4a071fa604b62487505c62a5847a9f7fb52ff53e0ae03843b5f9d10711 |
| built_at | 2026-12-14T03:09:10+00:00 |
| path | tunisian_fraud_detection_challenge/01a27286-8578-7d0a-983f-5b0966104df5 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
