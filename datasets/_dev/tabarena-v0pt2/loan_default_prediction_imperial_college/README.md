---
report_format: data-foundry-report-v2
unique_name: loan_default_prediction_imperial_college
container_format: 2
checksum: v2:7f27856a63bc0173a43de192de22901a5aeaafb3be9712aa773a0f709373304d
build:
  uuid: 01a27283-5511-777d-b02a-9f4406254026
  checksum: v2:7f27856a63bc0173a43de192de22901a5aeaafb3be9712aa773a0f709373304d
  built_at: '2026-12-14T03:06:13+00:00'
  path: loan_default_prediction_imperial_college/01a27283-5511-777d-b02a-9f4406254026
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
  n_rows: 105471
  n_features: 638
  dtypes:
    category: 4
    float64: 579
    int64: 56
  n_test_dataset_rows: null
task:
  target: loss
  problem_type: regression
  metric: normalized_gini
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: time_index
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 5000
  time_horizon_unit: steps
  time_gap: 5800
  time_gap_unit: steps
  reason: 'The loans are in time order (`time_index`, the source''s id; the data page
    and the Kaggle admin, topic 6871), and the competition split by time too: its
    test file holds later loans, whose labels were never released. Nine windows match
    the 3 x 3 splits a random split of this size gets; each holds 461 to 527 loans
    with a loss. The window is a count of loans because the file has no dates, so
    the time a window spans is unknown.

    Gap (SPLIT-10): a loan''s loss is settled only after its term (the host: terms
    "vary by a factor from 1 to 3") and the workout, so a model refit at a window''s
    start would not yet know the outcomes of the newest loans. Without dates the delay
    cannot be sized, and 5,800 loans is a guess; against training up to the window,
    the gap changes the hurdle model''s Gini by -0.002 and its ROC AUC for a loss
    by -0.003 on average over the 9 windows (open question in the Review).

    Rows of one hidden entity recur from period to period: 68.0% to 72.4% of a window''s
    loans have the entity''s previous row, 61.2% to 63.5% inside the same window,
    6.1% to 8.3% in the gap and 0.3% to 0.7% on the training side. None has the entity''s
    next row on the training side, against 46.5% under a random 3-fold split.

    Protocol (LEAK-9): a test loan''s next row of the same entity is often in its
    own test window (found from f521 in 88.7% of the cases), and that row''s f615/f617
    record whether this loan defaulted (normalized Gini 0.63 against 0.20 for a model
    that reads them); each test loan is predicted from the training rows and its own
    features only, no feature or model step may use other test rows, and a method
    that reads another test row of the same entity is called out and not benchmarked.'
  n_train:
    min: 54671
    max: 94671
  n_test:
    min: 5000
    max: 5000
bundle_checks:
  ok: true
  errors: []
  warnings:
  - dataset_identifier_column
  infos:
  - dataset_duplicates_skipped
  - splits_feature_rare_rate_shift
  accepted:
    task_target_value_dominant: '90.7% zeros: loans with no loss (no default, or a
      default fully recovered) (Andrej, 2026-11-03: zero-inflated targets are natural
      for these tasks and a core challenge).'
    dataset_missing_value_sentinel: '-1 in f72, f586-f588, f648-f651 and f763 is the
      bottom of a relative change (-100%), not a missing code: no value lies below
      it, the values run from -0.99 up, each column has missing values of its own,
      and -1 predicts the loss differently from missing (f648: 14.4% against 8.5%;
      f72: 7.4% against 8.3%) (CLEAN-10; a value kept as in home_credit_default_risk).'
decisions:
- Running aggregates that include the loan's own period are dropped
- Columns filled in after the previous loan's outcome are dropped
---

# loan_default_prediction_imperial_college

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `loss`, scored with `normalized_gini` on temporal splits by `time_index`. 105,471 rows and 638 features. Source: Kaggle (2014).

Built as `01a27283-5511-777d-b02a-9f4406254026` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What share of a new loan's amount will the lender lose, 0 when the loan does not default or is fully recovered, from the anonymised information it has when the loan is granted?

**Use case.** For example, a lender or a loan investor ranks new loans by their expected loss when they are granted, to choose which enter a portfolio; the level of the loss, which a price needs, is set by a separate calibration. The competition's aim was "constructing an optimal portfolio of loans".

**One row.** One loan of an unnamed lender, in the order the loans were recorded, old to new (105,471 loans; no dates given; that this is the order they were granted is our reading). Running aggregates link many loans into chains of one hidden entity; what the entity is is not stated.

**Predicted.** The loss given default, a scaled number from 0 to 100 (the host), a percentage of the loan's amount in our reading; whole numbers, 0 for 90.7% of the loans (no default, or a default fully recovered), median 5 among the others.

**Known at prediction time.** Several hundred anonymised features of the borrower, the loan and the track record of the people involved, which the host calls ex-ante information; collateral, repayment type and region are named. Columns found to be filled in after the outcome are dropped.

**What the test data stands for.** The newest loans are held out: 9 windows of 5,000 loans in the order the loans were recorded, each trained on the loans before a gap of 5,800 loans, so the test stands for loans granted after the model was fitted, at a time when the outcomes of the most recent loans were not yet known.

**Our changes to the source.** We drop f527 and f528, the forum's golden features, which include the loan's own period, with seven related aggregates; 28 columns that record the loss of the entity's previous loan after the fact; three columns whose top values record the loan's own period; and constant and copied columns. Two columns beyond the float32 range ship as log10.

> **Use case fit: approximate (a stand-in with a known gap).** The features are anonymised, so when each was recorded is inferred from the data: 33 columns found to be filled in after an outcome (the golden features, 28 with the previous loan's loss, three with the own period) are dropped, others may remain; the file order stands in for dates, and the gap of 5,800 loans is a guess at the time a loss takes to settle.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/loan_default_prediction_imperial_college.md`](../../../../curation/records/loan_default_prediction_imperial_college.md)
- The original source: <https://www.kaggle.com/competitions/loan-default-prediction>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/loan_default_prediction_imperial_college/`. To get them:

```text
We use train_v2.csv from the Kaggle research competition loan-default-prediction ("Loan Default Prediction -
Imperial College London", 2014), the only file with labels: the labels of test_v2.csv were never released.
The _v2 files are the host's re-release without the 9 columns removed for leakage on 2014-01-29 (topic 6962).

kaggle competitions download -c loan-default-prediction -f train_v2.csv.zip && unzip train_v2.csv.zip && rm train_v2.csv.zip
mkdir -p local-data-warehouse/loan_default_prediction_imperial_college && mv train_v2.csv local-data-warehouse/loan_default_prediction_imperial_college/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/loan_default_prediction_imperial_college   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/loan_default_prediction_imperial_college   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/competitions/loan-default-prediction |
| year | 2014 |
| domain | finance |
| license | Kaggle Competition Rules |
| data_tags | Non-IID, Temporal, Anonymized |
| reference | ImperialCollegeLondon2014LoanDefaultPrediction |
| rows x columns | 105,471 x 639 |
| task.target | loss |
| task.problem_type | regression |
| task.metric | normalized_gini |
| task.split_regime | temporal_non_iid |
| task.time_on | time_index |

**Metric**

| field | value |
|---|---|
| name | `normalized_gini` (custom; takes value; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | G(y, p) / G(y, y), G = (sum of the cumulative share of the losses sorted by descending p - (n + 1) / 2) / n (tied p averaged over their orderings, so a constant p scores 0; the Kaggle code takes row order) |
| reason | The competition scored the MAE (mean absolute error) of the loss (Kaggle API: "Mean Absolute Error"), which loses its meaning once the golden features are dropped (MET-2, MET-4): without them 0-0.06% of a window's loans have a default probability above 1/2, so MAE's optimum is a loss of 0 for nearly every loan, and predicting 0 scores MAE 0.800 on the 9 windows against 1.466 for a hurdle model (0.543 with the golden features). The normalized Gini scores the ranking by expected loss that a lender acts on when it chooses which loans enter a portfolio, the competition's aim; credit and insurance practice compare risk models by this Gini. It is 0 for a constant and 0.196 (0.146 to 0.230) for the hurdle model. RMSE, the fallback, also scores the level of the loss and separates the hurdle model from LightGBM on the loss at least as well as the Gini (paired bootstrap z 2.2-2.8 against 1.1-2.1 on 3 windows), but the largest 1% of the errors hold 71-82% of its sum of squares and the hurdle model's R^2 is 0.006. The Gini also leans on the tail, though less: the 1% of loans with the largest losses hold 38-46% of a window's loss sum. The Gini ignores the level, which a price needs and a separate calibration sets. |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `f6`, `f776`, `f777`, `f778`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{ImperialCollegeLondon2014LoanDefaultPrediction,
  author = {{Imperial College London} and Kaggle},
  title  = {Loan Default Prediction - Imperial College London},
  year   = {2014},
  howpublished = {\url{https://www.kaggle.com/competitions/loan-default-prediction}},
  note   = {Kaggle competition}
}
```

</details>

## Sample rows

The first 5 of 105,471 rows of the final frame (the oldest rows: the frame is sorted by `time_index`); 12 of 639 columns, the target first. Cells are cut at 40 characters.

| loss | time_index | f1 | f2 | f3 | f4 | f5 | f6 | f7 | f8 | f9 | f10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 126 | 10 | 0.686842 | 1100 | 3 | 13699 | 7201 | 4949 | 126.75 | 126.03 |
| 0 | 2 | 121 | 10 | 0.782776 | 1100 | 3 | 84645 | 240 | 1625 | 123.52 | 121.35 |
| 0 | 3 | 126 | 10 | 0.50008 | 1100 | 3 | 83607 | 1800 | 1527 | 127.76 | 126.49 |
| 0 | 4 | 134 | 10 | 0.439874 | 1100 | 3 | 82642 | 7542 | 1730 | 132.94 | 133.58 |
| 0 | 5 | 109 | 9 | 0.502749 | 2900 | 4 | 79124 | 89 | 491 | 122.72 | 112.77 |

## Curation notes

We start with train_v2.csv from the Kaggle research competition "Loan Default Prediction - Imperial College London" (2014-01-17 to 2014-03-14), data of an unnamed lender that the data page calls standardized, de-trended and anonymized (as read in screening).

- Prediction point: when the loan is granted. The host: "each row containing the header fact corresponds to ex-ante information available on either the individual getting the loan, based on his personal features, on his history, etc or on the loan" (Arnaud de Servigny, topic 6862). The data contradict that label for three groups of columns, dropped below.
- Target `loss`, as the source ships it: "loss = loss given default = scaled number between 0 and 100" (Will Cukierski, topic 6862), in our reading the share of a notional of 100 that was lost (see the exposure bullet); "a few loans where there has been full recovery are with a zero loss" (topic 6862), so a 0 is either no default or a default fully recovered. 95,688 zeros (90.7%) and 9,783 losses of 1 to 100 (whole numbers, median 5); no missing values. The host: "There is no after and before. These transactions are all completed." (topic 6871), so no label is pending. Zero inflation is the task (Andrej, 2026-10-30: "We want to add any relevant predictive task, independent if it is zero inflated or not").
- Dropped, LEAK-10 (an aggregate that may include the row's own outcome): f527 and f528, topic 7115's "golden features". Rows of one hidden entity link from period to period: f521 rises by 1 and the row's f274 - f271 equals the earlier row's f527 (73,319 links). f274 holds the entity's hidden value x of the previous period: the next row's f274 equals the earlier row's x (within 0.5) on 97.3% of the links. f527 averages in x of the loan's own period, in which x changes for 99.99% of the loans with a loss against 33.1% of the others; f528 moves with the own period's x too (Spearman 0.75 with its change, 0.44 with the previous period's). Their changes from the earlier row separate losses at ROC AUC 0.973 (f528) and 0.931 (f527). With them go, as one block, the six related aggregates the curator dropped (f529-f531, f534, f535, f537; Andrej, CC 2026-11-01) and f533, which behaves like them; two label-free tests do not show the seven carrying the own period. **Exception to LEAK-10 (2026-11-03, Andrej):** the block stays out, unlike online_shoppers `PageValues` and account_debt_south_africa, because they are aggregates of the same hidden x as two measured leaks (f527, f528), and with anonymised fields a test without labels is indirect. Confirmed by Andrej on 2026-11-09: no measurement since the exception changes it.
- Dropped, LEAK-10 (filled in after the fact): f221 and 26 related columns (f211, f212, f214-f217, f222, f224, f251, f252, f254, f261, f262, f264, f271-f275, f277, f538, f539, f568, f569, f577, f578) and f278, which give away the loss of the entity's previous loan. A loan granted 1-10 loans earlier cannot have run its term, yet on those 8,083 links f221's level gives its loss at ROC AUC 0.993, as on links over 1,000 loans apart (0.998), and f278's change keeps 0.72-0.75 at short gaps (`_decisions`, second table). So they were filled in once the earlier loan's outcome was known, as `WheelType` in kick. Their copies f225-f227, f255-f257 and f265-f267 go as copies.
- Dropped, LEAK-10: f468, f471 and f536, whose top values record the loan's own period. Among the loss-free linked rows in their top 0.1%, x changed in the own period in 31 of 36, 34 of 34 and 27 of 27 cases against 33.3% overall, while the previous period changed at its base rate; of 953 column tails under the same test only these and f13 stand out.
- Potential leak, kept on purpose (LEAK-38, LEAK-32): f615 and f617 record that the entity's previous loan defaulted, not the size of its settled loss: they give that loan's loss at ROC AUC 0.65-0.68 when it was granted 1-10 loans earlier and 0.91-0.95 when over 1,000 loans earlier, turn non-zero for 28% (1-10 loans back) to 66-78% (1,001-5,800) of the previous loans that end with a loss against 0.2% of the others, and among those flagged do not follow the size of the loss (rank correlation 0.01-0.06). 98.96% of the 73,319 links lie within the 5,800-loan gap (median 165 loans), so under that gap the loan they describe is unsettled at the grant; whether its default was on file then the file cannot tell (it has no clock). Read with the row alone they add nothing on the row's own loss: a gain of 0.000 in ROC AUC in every distance bin once the other features are in, and +0.008 (SE 0.007, 9 windows) in normalized Gini, within noise. Their one leak, through the entity's next test row, is an evaluation leak (the next bullet). f13's low values go with a change of x in the own period (in 100%, 94%, 89%, 76%, 62% and 52% of the loss-free linked rows at f13 = 2 to 7, against 33%, in every quintile of the period counter f521, the link gap and the maturity f4), but as a smooth gradient: over all rows its label-free ROC AUC for an own-period change is 0.658, next to ordinary columns (f68 0.657, f596 0.650), and it does not scale with the size of the change (Spearman -0.09 in its low values, 0.59 in f536's top tail), so it reads as a predictor of the period's event, not a field written from it. The changes of f519, f520, f523 and f526 lean to the own period (label-free 0.613 against 0.532), and dropping them changes nothing. Revisit if the host's field list becomes public.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): the entity's next row is found from shipped columns (the nearest later row whose f521 is one higher) in 88.7% of the cases, and 61-64% of a window's loans have it in the same test window. Its f615/f617 record whether this loan defaulted: a model that reads them lifts the normalized Gini from 0.20 to 0.63 (+0.430, SE 0.016, 9 of 9 windows; hurdle LightGBM, 3 seeds), and other columns read the same way still give a loss at ROC AUC up to 0.67 (f213), so no drop closes the channel. Each test loan is predicted from the training rows and its own features only; no feature or model step may use other test rows, and a method that reads another test row of the same entity is called out and not benchmarked (LEAK-9 as amended 2026-11-05, as for spanish_motor_insurance_coverage_level_2022_2024).
- CC (2026-11-10, Andrej): f615 and f617 stay, with the LEAK-9 protocol line against reading other test rows ("Agree.").
- Not in the file: the host removed 9 columns that "consist of an aggregation of historical data that incorporate some ex-post information" (f11, f12, f462, f463, f473, f474, f602, f603, f605; Will Cukierski, topic 6962), and called any leakage left "fair game".
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): the columns dropped above as written in or after a loan's own period, f527 and f528 (they average in the hidden value of that period), f468, f471 and f536 (their top values record it), and f221 with its 26 related columns and f278 (28 columns, filled in once the entity's previous loan was settled), with their 9 exact copies. The lender holds these values for its past loans when it fits, but not for a loan at its grant. They would need a training-only role, which the format does not have yet (MET-14, LEAK-41, MET-16), so they stay out for now. The seven aggregates of the exception are not among them: two tests without labels read them as known at the grant.
- Dropped (CLEAN-5): 11 columns with at most one value besides missing (f33-f35, f37, f38, f678, f700-f702, f736, f764; f678 is 0 in every row but one, which is missing) and 81 exact copies of an earlier column (the first in file order kept; `_constant_and_copied_columns`). With the leak drops, 637 of the 769 feature columns remain, with `time_index`.
- 19 columns hold integers too long for int64 (up to 9e41), which pandas reads as text; they are cast to float64 without loss, and f466, read as uint64, is cast too (its 14,405 distinct values kept). f391 and f627 pass the largest float32 (3.4e38) in 53,049 and 58,304 rows, so they ship as `f391_log10` and `f627_log10` (log10 of values that are all positive), as `rdkit_Ipc_log10` does for the same reason (Lennart, 2026-10-21); a tree model sees the same order.
- `id` is the time order and ships as `time_index`: the data page says "the observations are still listed in order from old to new in the training set" (quoted in topic 6871), and the Kaggle admin "The train/test split is done by time. All of the test set loans occurred after all of the training set loans." (topic 6871). Along the 73,319 links of one entity's periods the id rises in 99.97% (22 fall back). That the order is the order of granting is our reading.
- Dtypes: f776, f777 and f778 are categorical, the three factor columns the host names (collateral full or partial, gradual or bullet repayment, the region where the loan was granted; topic 6978, the forum's collection of host posts). f6, the host's "person instructing the loan has the historical relationship", is categorical too: 1,079 unordered codes (0 to 88,565), equal along entity links in 24.2% of the cases against 0.5% for random pairs (CLEAN-14). f2, f4 and f5, which the host says "can be seen as categorical" (a size cluster, maturity ranges, a ranking on ease of transaction), stay numeric: ordered ranges. Every other column stays as shipped, numeric (no semantic context).
- Missing values stay missing (523 columns, up to 17.9% of the rows). -1 at the bottom of nine columns (f72, f586-f588, f648-f651, f763; 7-12% of the rows) is no missing code: those columns have missing values of their own and continuous values from -0.99 up, so -1 reads as a change of -100%; and -1 predicts the loss differently from missing (f648: a loss in 14.4% of the rows at -1 against 8.5% at missing; f72: 7.4% against 8.3%), so making it missing would merge two states (CLEAN-10). No two rows share a feature vector.
- Note: the host says "Each observation is a single loan" (Will Cukierski, topic 6862), yet the links put 88% of the rows into 19,453 chains of one hidden entity (32,152 with the single rows); what the entity is is not stated (the host names the track record of the people involved in the lending). A loss does not end a chain: 70.3% of the loans with a loss have a later row, and a chain's last row has a loss as often as its other rows (9.42% against 9.38%), so the features do not summarise a window that ends at the outcome, as in iranian_churn (retired 2026-10-01).
- Note: the data page's standardisation and de-trending, and the host's "Several of the factors displayed integrate some clustering of the corresponding features per range of maturity" (topic 6978), may be statistics over all rows of train and test; with anonymised fields this is the known risk of the `Anonymized` tag (LEAK-32), no action. Probe 16 finds no clear sign: 83 columns lie in [0, 1], but most hold many rows at both ends (a median of 138 rows at 1), like shares rather than min-max scaling, and one column (f775) has mean 0 and SD 1.
- On the shipped columns no change from the entity's earlier row passes ROC AUC 0.595 for the row's own loss, and none of the 203,203 pairwise differences passes 0.647 (on 15,000 rows; the best single column 0.633).
- Metric, the normalized Gini of the loss, declared from context in place of the competition's MAE (Kaggle API: "Mean Absolute Error"; MET-2, MET-4's overrule clause; MET-11's `context`, amended for an overruled source metric, CC 2026-11-03, Andrej). The leaderboard was won with the golden features we drop, which give 9.6-11.3% of a window's loans a default probability above 1/2, so a loss is the median of their outcome, MAE's optimum. Without them 0-0.06% pass 1/2 and MAE's optimum is 0 for nearly every loan: on the 9 windows predicting 0 scores MAE 0.800, LightGBM with the MAE objective 0.800 (it predicts 0), a hurdle model P(loss) x E[loss | loss] 1.466, and the same model with the golden features 0.543. The Gini scores the ranking by expected loss that the portfolio choice acts on (the host: "You are indeed looking to flag the worst of the population", topic 6978): 0 for any constant, 0.196 (0.146 to 0.230) for the hurdle model, 0.132 for LightGBM on the loss, 0.978 with the golden features. RMSE, the fallback, scores the level too and separates the hurdle model from LightGBM on the loss at least as well as the Gini (paired bootstrap z 2.2-2.8 against 1.1-2.1 on 3 windows), but the largest 1% of the errors hold 71-82% of its sum of squares and the hurdle model's R^2 is 0.006 (-0.000 to 0.014; above the training mean on 8 of 9 windows). The Gini ignores the level of the loss, which a price needs; a separate calibration sets it. Untuned LightGBM, 400 trees.
- Note: the task probes flag no_signal, drift_baseline and unstable, all on R^2 (untuned LightGBM -0.012, the best family, linear, -0.002, on 5 windows), which a few large losses drive. The zero-inflated check (task_probes.md, as for forest_fires) finds both stages learnable, unlike forest_fires: on the 9 windows a loss is ranked at ROC AUC 0.69-0.73 and its size among the loans with a loss at R^2 0.45-0.61 on log1p, and an oracle that knows which loans have a loss reaches R^2 0.30-0.40; the hurdle model's normalized Gini is above 0 on 9 of 9 windows (TP-2: a small but real signal, kept). Each window holds 461 to 527 losses, and the newest window's mean loss (0.813) is no lower than the others' (0.730-0.846), so no sign of losses still open.
- Exposure (MET-14, MET-15; 2026-11-06, reworded 2026-11-08): the host ships the target as "loss = loss given default = scaled number between 0 and 100" (topic 6862); that it is a share of 100 of the loan's amount, rather than of the exposure at default, is our reading. On that reading the target is a lifetime loss rate per 100 of the amount, folded in by the source, and scoring per loan equals a portfolio of equal notional slices. Either way the decision ranks loans one by one, the source's MAE is unweighted, and no amount is released (`f2` is a size-cluster code, not an amount), so no weight is declared. The planned term varies by a factor of 1 to 3 (the host) and ships only as the maturity-range code `f4`; the decision ranks loans by their lifetime loss, so no per-year rate is needed (MET-14). An annual rate over the realized life of a loan would bring back the cut-time leak (LEAK-41), so the lifetime rate stays.

## Splits

Expanding-window temporal splits: 9 test window(s) of 5000 rows, walking back from the newest data, newest first; train is all earlier data up to a gap of 5800 rows. The test windows by `time_index`, as listed: 100472 to 105471 (5,000 test, 94,671 train rows); 95472 to 100471 (5,000 test, 89,671 train rows); 90472 to 95471 (5,000 test, 84,671 train rows); 85472 to 90471 (5,000 test, 79,671 train rows); 80472 to 85471 (5,000 test, 74,671 train rows); 75472 to 80471 (5,000 test, 69,671 train rows); 70472 to 75471 (5,000 test, 64,671 train rows); 65472 to 70471 (5,000 test, 59,671 train rows); 60472 to 65471 (5,000 test, 54,671 train rows).

The loans are in time order (`time_index`, the source's id; the data page and the Kaggle admin, topic 6871), and the competition split by time too: its test file holds later loans, whose labels were never released. Nine windows match the 3 x 3 splits a random split of this size gets; each holds 461 to 527 loans with a loss. The window is a count of loans because the file has no dates, so the time a window spans is unknown.
Gap (SPLIT-10): a loan's loss is settled only after its term (the host: terms "vary by a factor from 1 to 3") and the workout, so a model refit at a window's start would not yet know the outcomes of the newest loans. Without dates the delay cannot be sized, and 5,800 loans is a guess; against training up to the window, the gap changes the hurdle model's Gini by -0.002 and its ROC AUC for a loss by -0.003 on average over the 9 windows (open question in the Review).
Rows of one hidden entity recur from period to period: 68.0% to 72.4% of a window's loans have the entity's previous row, 61.2% to 63.5% inside the same window, 6.1% to 8.3% in the gap and 0.3% to 0.7% on the training side. None has the entity's next row on the training side, against 46.5% under a random 3-fold split.
Protocol (LEAK-9): a test loan's next row of the same entity is often in its own test window (found from f521 in 88.7% of the cases), and that row's f615/f617 record whether this loan defaulted (normalized Gini 0.63 against 0.20 for a model that reads them); each test loan is predicted from the training rows and its own features only, no feature or model step may use other test rows, and a method that reads another test row of the same entity is called out and not benchmarked.

9 repeat(s) x 1 fold(s) with seed 4267; train 54,671 to 94,671 rows, test 5,000 rows. Prediction horizon: 5000 steps. Gap between train and test: 5800 steps.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 94671 | 5000 | 1 | 94671 | 100472 | 105471 |
| 1 | 0 | 89671 | 5000 | 1 | 89671 | 95472 | 100471 |
| 2 | 0 | 84671 | 5000 | 1 | 84671 | 90472 | 95471 |
| 3 | 0 | 79671 | 5000 | 1 | 79671 | 85472 | 90471 |
| 4 | 0 | 74671 | 5000 | 1 | 74671 | 80472 | 85471 |
| 5 | 0 | 69671 | 5000 | 1 | 69671 | 75472 | 80471 |
| 6 | 0 | 64671 | 5000 | 1 | 64671 | 70472 | 75471 |
| 7 | 0 | 59671 | 5000 | 1 | 59671 | 65472 | 70471 |
| 8 | 0 | 54671 | 5000 | 1 | 54671 | 60472 | 65471 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows loan_default_prediction_imperial_college`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 100472 - 105471 | 5000 | 0.898 | mean 0.8126, median 0, p10 0, p90 1 | mean 0.8086, median 0, p10 0, p90 0 | 1.529 | f778 (1.53), f403 (0.27), f594 (0.24) | 4: f615, f617, f723, ... | 0.0038 |
| 1 | 95472 - 100471 | 5000 | 0.85 | mean 0.7782, median 0, p10 0, p90 0 | mean 0.7727, median 0, p10 0, p90 0 | 1.693 | f778 (1.69), f5 (0.46), f403 (0.33) | 4: f615, f617, f723, ... | 0.0044 |
| 2 | 90472 - 95471 | 5000 | 0.803 | mean 0.8312, median 0, p10 0, p90 1 | mean 0.7857, median 0, p10 0, p90 0 | 1.314 | f778 (1.31), f5 (0.75), f403 (0.47) | 3: f617, f723, f724 | 0.0038 |
| 3 | 85472 - 90471 | 5000 | 0.755 | mean 0.8156, median 0, p10 0, p90 0 | mean 0.7903, median 0, p10 0, p90 0 | 1.132 | f778 (1.13), f5 (0.68), f403 (0.26) | 3: f617, f723, f724 | 0.015 |
| 4 | 80472 - 85471 | 5000 | 0.708 | mean 0.7298, median 0, p10 0, p90 0 | mean 0.7512, median 0, p10 0, p90 0 | 1.266 | f778 (1.27), f5 (0.54), f679 (0.27) | 3: f617, f723, f724 | 0.0058 |
| 5 | 75472 - 80471 | 5000 | 0.661 | mean 0.8458, median 0, p10 0, p90 0 | mean 0.8272, median 0, p10 0, p90 0 | 1.419 | f778 (1.42), f5 (0.72), f403 (0.19) | 4: f615, f617, f723, ... | 0.0064 |
| 6 | 70472 - 75471 | 5000 | 0.613 | mean 0.7586, median 0, p10 0, p90 0 | mean 0.7675, median 0, p10 0, p90 0 | 1.053 | f778 (1.05), f5 (0.91), f655 (0.22) | 4: f615, f617, f723, ... | 0.008 |
| 7 | 65472 - 70471 | 5000 | 0.566 | mean 0.8368, median 0, p10 0, p90 0 | mean 0.7953, median 0, p10 0, p90 0 | 1.409 | f778 (1.41), f5 (0.43), f679 (0.41) | 4: f615, f617, f723, ... | 0.0118 |
| 8 | 60472 - 65471 | 5000 | 0.518 | mean 0.7916, median 0, p10 0, p90 0 | mean 0.7752, median 0, p10 0, p90 0 | 2.279 | f778 (2.28), f9 (0.72), f727 (0.71) | 5: f604, f615, f617, ... | 0.0138 |

## Decisions

### 1. Running aggregates that include the loan's own period are dropped

On 73,319 links between a row and the same entity's row one period earlier, the change of each column from the earlier row, against the change of the hidden value x in the row's own period and in the previous one (f274 is x of the previous period, the lagged control). f527 and f528 follow the own period and give the loss away. f529-f531, f534, f535 and f537 go by the curator's call and f533 with them as one block, though their changes behave like those of the shipped columns (which reach ROC AUC 0.595 at most for the row's own loss).

| column | Spearman with the own period's change of x | Spearman with the previous period's change of x | ROC AUC of the change for a loss |
|---|---|---|---|
| f527 | 0.587 | 0.507 | 0.931 |
| f528 | 0.751 | 0.44 | 0.973 |
| f529 | 0.207 | 0.233 | 0.607 |
| f530 | 0.146 | 0.165 | 0.567 |
| f531 | 0.021 | 0.012 | 0.504 |
| f533 | 0.051 | 0.104 | 0.52 |
| f534 | 0.155 | 0.175 | 0.569 |
| f535 | 0.196 | 0.222 | 0.596 |
| f537 | 0.155 | 0.175 | 0.569 |
| f274 | 0.082 | 1 | 0.539 |

### 2. Columns filled in after the previous loan's outcome are dropped

ROC AUC for the loss of the entity's previous loan, by how many loans earlier it was granted. A loan granted 1-10 loans earlier cannot have run its term, yet f221's level gives its loss away there as well as far back: f221 and 26 related columns, and f278 (whose change keeps its signal at short gaps), were filled in after the fact and are dropped. f615 and f617 gain their signal with distance, as history that arrives over time would, and stay with a note.

| rows between the loans | links | f221 level | f221 change | f278 level | f278 change | f615 level | f615 change | f617 level | f617 change |
|---|---|---|---|---|---|---|---|---|---|
| 1-10 | 8083 | 0.993 | 0.995 | 0.577 | 0.739 | 0.654 | 0.676 | 0.659 | 0.655 |
| 11-100 | 23153 | 0.995 | 0.996 | 0.571 | 0.723 | 0.677 | 0.702 | 0.683 | 0.681 |
| 101-1,000 | 31425 | 0.996 | 0.996 | 0.577 | 0.752 | 0.764 | 0.791 | 0.777 | 0.762 |
| over 1,000 | 10636 | 0.998 | 0.999 | 0.595 | 0.86 | 0.909 | 0.943 | 0.945 | 0.913 |

## Bundle checks

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `dataset_identifier_column`: 1 integer column(s) hold one value per row, densely numbered like a running id: ['time_index']. (hint: A running id often encodes the order of collection (time) or the origin (a prefix per source), which a model then learns. Drop it, declare it `NonFeature(column, 'identifier')` in the parent, or, where it is the rebuilt order the split cuts on, declare it `Temporal(..., time_of='label')`.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 67,395,969 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `f724` (r0f0 0.43% of the train rows other than 0.0, 0.20% of the test rows); `f723` (r2f0 2.47% of the train rows other than 0.0, 1.02% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `task_target_value_dominant`: 90.7% zeros: loans with no loss (no default, or a default fully recovered) (Andrej, 2026-11-03: zero-inflated targets are natural for these tasks and a core challenge).
- `dataset_missing_value_sentinel`: -1 in f72, f586-f588, f648-f651 and f763 is the bottom of a relative change (-100%), not a missing code: no value lies below it, the values run from -0.99 up, each column has missing values of its own, and -1 predicts the loss differently from missing (f648: 14.4% against 8.5%; f72: 7.4% against 8.3%) (CLEAN-10; a value kept as in home_credit_default_risk).

## Data checks

### Feature summary

<details>
<summary>Show the table (639 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| f6 | category | 0 | 0 | 1079 | 13699, 3793, 76831, 76957, 76973, 8563, 2496, 79202, 9290, 14234 |
| f776 | category | 0 | 0 | 2 | 0, 1 |
| f777 | category | 0 | 0 | 2 | 0, 1 |
| f778 | category | 0 | 0 | 64 | 513, 1079, 393, 394, 15, 2, 1083, 23, 36, 21 |
| f662 | float64 | 18833 | 17.86 | 10002 | 72.0, 70.0, 78.0, 73.5, 77.0, 66.0, 75.0, 64.0, 63.0, 74.0 |
| f663 | float64 | 18833 | 17.86 | 9904 | 70.0, 65.0, 55.0, 75.0, 60.0, 80.0, 85.0, 72.0, 78.0, 68.0 |
| f159 | float64 | 18736 | 17.76 | 234 | 1.27, 1.31, 1.37, 1.22, 1.43, 1.41, 1.34, 1.25, 1.29, 1.39 |
| f160 | float64 | 18736 | 17.76 | 297 | 1.77, 1.44, 1.57, 1.72, 1.51, 1.54, 1.47, 1.61, 1.69, 1.41 |
| f169 | float64 | 18417 | 17.46 | 177 | 1.31, 1.34, 1.37, 1.27, 1.41, 1.43, 1.22, 1.29, 1.36, 1.44 |
| f170 | float64 | 18417 | 17.46 | 221 | 1.77, 1.57, 1.61, 1.51, 1.54, 1.72, 1.44, 1.65, 1.58, 1.69 |
| f618 | float64 | 18407 | 17.45 | 1231 | 0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.07, 0.06, 1.0, 0.08 |
| f619 | float64 | 18407 | 17.45 | 980 | 0.0, 0.01, 0.02, 0.03, 0.11, 0.04, 0.05, 0.06, 0.07, 0.08 |
| f330 | float64 | 18067 | 17.13 | 240 | 0.0, 0.9, 1.06, 0.74, 1.14, -0.88, 0.98, 1.09, 1.22, 0.95 |
| f331 | float64 | 18067 | 17.13 | 113 | 1.0, 1.12, 1.04, 1.24, 1.03, 1.01, 1.34, 1.08, 1.15, 1.1 |
| f179 | float64 | 17162 | 16.27 | 155 | 1.37, 1.34, 1.31, 1.43, 1.39, 1.41, 1.44, 1.36, 1.27, 1.4 |
| f180 | float64 | 17162 | 16.27 | 205 | 1.77, 1.69, 1.61, 1.57, 1.72, 1.65, 1.54, 1.58, 1.51, 1.64 |
| f422 | float64 | 14235 | 13.5 | 328 | 0.0, -0.89, 0.89, 1.05, -1.05, -0.74, 0.74, 1.14, -1.14, -0.8 |
| f653 | float64 | 13205 | 12.52 | 166 | 65.0, 70.0, 60.0, 55.0, 75.0, 80.0, 85.0, 62.0, 68.0, 72.0 |
| f189 | float64 | 12234 | 11.6 | 281 | 1.06, 1.14, 1.17, 1.09, 1.12, 1.22, 0.9, 1.27, 1.2, 0.99 |
| f190 | float64 | 12234 | 11.6 | 242 | 1.34, 1.24, 1.31, 1.44, 1.38, 1.28, 1.21, 1.41, 1.18, 1.12 |
| f340 | float64 | 11911 | 11.29 | 312 | 0.0, 0.89, 1.14, 1.21, 1.05, 1.27, 1.31, 1.35, 1.26, 1.25 |
| f341 | float64 | 11911 | 11.29 | 199 | 1.11, 1.0, 1.34, 1.24, 1.43, 1.51, 1.57, 1.63, 1.5, 1.23 |
| f664 | float64 | 11282 | 10.7 | 23674 | 70.0, 65.0, 75.0, 72.0, 74.0, 60.0, 67.0, 64.0, 68.0, 62.0 |
| f665 | float64 | 11282 | 10.7 | 6725 | 70.0, 60.0, 65.0, 75.0, 100.0, 72.0, 85.0, 67.0, 64.0, 68.0 |
| f666 | float64 | 11282 | 10.7 | 165 | 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0 |
| f667 | float64 | 11282 | 10.7 | 64825 | 4900.0, 4225.0, 3600.0, 5625.0, 5184.0, 7225.0, 4489.0, 4096.0, 4624.0, 3844.0 |
| f668 | float64 | 11282 | 10.7 | 76244 | 343000.0, 274625.0, 216000.0, 421875.0, 373248.0, 614125.0, 300763.0, 262144.0,… |
| f669 | float64 | 11282 | 10.7 | 34869 | 0.0, 1.0, 1.5, 0.5, 2.0, 2.5, 0.9428, 1.4142, 0.4714, 2.0548 |
| f726 | float64 | 11282 | 10.7 | 76394 | 24010000.0, 17850625.0, 12960000.0, 31640625.0, 26873856.0, 52200625.0, 2015112… |
| f640 | float64 | 9700 | 9.2 | 38778 | 90.037, 85.767, 91.381, 90.33, 94.084, 95.66, 91.758, 92.24, 90.473, 89.6 |
| f199 | float64 | 9068 | 8.6 | 300 | 1.06, 0.9, 0.95, 0.94, 0.98, 1.02, 1.09, 0.99, 0.0, 1.14 |
| f200 | float64 | 9068 | 8.6 | 165 | 1.0, 1.04, 1.12, 1.08, 1.11, 1.01, 1.15, 1.21, 1.24, 1.03 |
| f72 | float64 | 9002 | 8.54 | 2033 | -1.0, 0.01, -0.01, 0.0, 0.02, -0.02, 0.03, -0.03, 0.04, -0.04 |
| f650 | float64 | 9003 | 8.54 | 1251 | -1.0, 0.02, 0.01, -0.01, 0.04, 0.0, -0.02, 0.03, 0.05, 0.06 |
| f651 | float64 | 9003 | 8.54 | 2340 | -1.0, 0.0, -0.01, 0.02, 0.01, -0.02, -0.04, 0.04, -0.03, 0.03 |
| f586 | float64 | 8965 | 8.5 | 2527 | -1.0, 0.0, 0.02, 0.01, 0.03, -0.01, -0.02, -0.03, 0.04, -0.04 |
| f587 | float64 | 8965 | 8.5 | 2532 | -1.0, 0.0, -0.01, 0.01, 0.02, -0.02, 0.03, -0.03, -0.04, 0.04 |
| f649 | float64 | 8716 | 8.26 | 3658 | -1.0, 0.0, 0.11, 0.01, -0.02, -0.8, -0.59, -0.83, -0.82, -0.78 |
| f648 | float64 | 8657 | 8.21 | 2138 | -1.0, -0.69, -0.97, -0.51, -0.68, -0.73, -0.53, -0.76, -0.43, -0.48 |
| f588 | float64 | 8432 | 7.99 | 924 | -1.0, 0.07, 0.05, 0.09, 0.06, 0.08, 0.04, 0.03, 0.1, 0.02 |
| f620 | float64 | 8180 | 7.76 | 285 | 0.0, -0.01, 0.01, -0.02, 0.02, -0.03, 0.03, -0.04, -0.05, 0.04 |
| f621 | float64 | 8180 | 7.76 | 269 | 0.0, -0.01, 0.01, -0.02, -0.03, 0.02, -0.04, 0.03, -0.05, 0.04 |
| f672 | float64 | 7343 | 6.96 | 2381 | -0.83, -0.85, -0.82, -0.84, -0.78, -0.79, -0.86, -0.77, -0.81, -0.76 |
| f673 | float64 | 7343 | 6.96 | 3113 | -0.9, -0.92, -0.93, -0.89, -0.91, -0.94, -0.95, -0.87, -0.84, -0.88 |
| f209 | float64 | 6861 | 6.51 | 398 | 1.44, 1.49, 1.42, 1.35, 1.43, 1.39, 1.48, 1.45, 1.47, 1.31 |
| f210 | float64 | 6861 | 6.51 | 453 | 1.11, 1.0, 1.63, 1.78, 1.69, 1.77, 1.57, 1.82, 1.86, 1.88 |
| f679 | float64 | 6393 | 6.06 | 7 | 1.0, 3.0, 2.0, 7.0, 6.0, 4.0, 5.0 |
| f149 | float64 | 2859 | 2.71 | 337 | 0.0, 0.95, 0.96, 0.89, 0.91, 0.92, 0.9, 0.94, 0.93, 0.97 |
| f150 | float64 | 2859 | 2.71 | 296 | 1.3, 1.28, 1.29, 1.31, 1.26, 1.32, 1.27, 1.24, 1.23, 1.25 |
| f32 | float64 | 2572 | 2.44 | 2254 | 1.0, 0.0, 0.9905, 0.9333, 0.9524, 0.9515, 0.9907, 0.9619, 0.9903, 0.9806 |
| f142 | float64 | 2561 | 2.43 | 1617 | 6.5, 5.0, 7.0, 5.5, 4.0, 6.0, 4.5, 8.0, 3.5, 7.5 |
| f143 | float64 | 2561 | 2.43 | 2031 | 1.1, 2.0, 2.9, 1.01, 2.1, 1.91, 1.19, 1.02, 2.99, 1.92 |
| f151 | float64 | 2561 | 2.43 | 101 | 0.01, 0.0, 0.02, 0.04, 0.13, 0.07, 0.51, 0.26, 0.5, 0.25 |
| f152 | float64 | 2561 | 2.43 | 8 | 0.0, 0.9, 0.01, 0.09, 0.1, 0.99, 0.91, 1.0 |
| f161 | float64 | 2561 | 2.43 | 101 | 0.01, 0.0, 0.02, 0.04, 0.13, 0.07, 0.51, 0.26, 0.5, 0.25 |
| f162 | float64 | 2561 | 2.43 | 8 | 0.0, 0.9, 0.01, 0.09, 0.1, 0.99, 0.91, 1.0 |
| f171 | float64 | 2561 | 2.43 | 98 | 0.01, 0.0, 0.04, 0.02, 0.13, 0.07, 0.51, 0.26, 0.5, 0.25 |
| f172 | float64 | 2561 | 2.43 | 8 | 0.0, 0.9, 0.09, 0.01, 0.1, 0.99, 0.91, 1.0 |
| f181 | float64 | 2561 | 2.43 | 101 | 0.01, 0.0, 0.02, 0.04, 0.51, 0.13, 0.26, 0.07, 0.5, 0.03 |
| f182 | float64 | 2561 | 2.43 | 8 | 0.0, 0.9, 0.01, 0.09, 0.1, 0.99, 0.91, 1.0 |

(579 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 90.72 | 11.49 | 3.728 | 18.672 | 0.359 | log1p | 61870.7 | 100137 | exponential |

### Numeric features

<details>
<summary>Show the table (635 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| time_index | 105471 | 52736 | 30447 | 1 | 105471 |
| f1 | 105471 | 134.603 | 14.7255 | 103 | 176 |
| f2 | 105471 | 8.24688 | 1.69154 | 1 | 11 |
| f3 | 105471 | 0.499066 | 0.288752 | 6.392e-06 | 0.999994 |
| f4 | 105471 | 2678.49 | 1401.01 | 1100 | 7900 |
| f5 | 105471 | 7.35453 | 5.15111 | 1 | 17 |
| f7 | 105289 | 2974.34 | 2546.55 | 1 | 9968 |
| f8 | 105370 | 2436.36 | 2262.95 | 1 | 11541 |
| f9 | 105471 | 134.555 | 13.8247 | 106.82 | 172.95 |
| f10 | 105471 | 134.597 | 14.504 | 103.14 | 175.27 |
| f13 | 105471 | 11.349 | 3.66902 | 2 | 40 |
| f14 | 105371 | 0.69612 | 0.242829 | 0 | 1 |
| f15 | 105423 | 0.67814 | 0.241969 | 0 | 1 |
| f16 | 105471 | 4.01039e+06 | 6.62324e+06 | 0 | 7.03787e+07 |
| f17 | 105312 | 0.673572 | 0.232733 | 0 | 1 |
| f18 | 105448 | 0.649476 | 0.246958 | 0 | 1 |
| f19 | 105448 | 0.510736 | 0.173126 | 0 | 1 |
| f20 | 105011 | 0.685829 | 0.241082 | 0 | 1 |
| f21 | 103631 | 0.746194 | 0.237795 | 0 | 1 |
| f22 | 103773 | 0.726551 | 0.233876 | 0 | 1 |
| f23 | 104773 | 3.0144e+09 | 2.07015e+09 | 162360 | 1.56305e+10 |
| f24 | 105471 | 82.1798 | 28.3161 | 0 | 126 |
| f25 | 105471 | 63.4206 | 32.4313 | 0 | 184 |
| f26 | 104773 | 1.10893e+06 | 301596 | 123 | 2.60366e+06 |
| f27 | 105471 | 92.1343 | 36.9045 | 0 | 218.73 |
| f28 | 105471 | 86.4907 | 30.8302 | 0 | 160.49 |
| f29 | 105471 | 103.851 | 40.9688 | 0 | 220.63 |
| f30 | 105471 | 91.6729 | 32.6811 | 0 | 159.9 |
| f31 | 104773 | 90.0456 | 12.5355 | 1 | 126 |
| f32 | 102899 | 0.860795 | 0.212336 | 0 | 1 |
| f36 | 105471 | 17.4226 | 18.5489 | 2 | 168 |
| f39 | 105417 | 0.645473 | 0.192933 | 0 | 0.9558 |
| f40 | 105417 | 0.649092 | 0.233258 | 0 | 0.99172 |
| f41 | 105469 | 0.632909 | 0.177917 | 0 | 0.9712 |
| f42 | 105469 | 17.4079 | 18.5554 | 1 | 169 |
| f43 | 105237 | 0.142717 | 0.110504 | 0 | 0.490415 |
| f44 | 104508 | -0.446277 | 1.15617 | -22.6419 | 28.2738 |
| f45 | 103393 | 0.747155 | 0.168028 | 0 | 1 |
| f46 | 103393 | 0.746675 | 0.221406 | 0 | 1 |
| f47 | 104618 | 0.748623 | 0.131878 | 0 | 1 |
| f48 | 104618 | 16.8602 | 18.3555 | 1 | 163 |
| f49 | 105373 | 0.674923 | 0.18244 | 0 | 0.97 |
| f50 | 105373 | 0.677904 | 0.227202 | 0 | 1 |
| f51 | 105469 | 0.664566 | 0.162575 | 0 | 0.9808 |
| f52 | 105469 | 17.3994 | 18.5479 | 1 | 169 |
| f53 | 105251 | 0.145125 | 0.114112 | 0 | 0.5 |
| f54 | 104521 | -0.544037 | 1.08307 | -22.6419 | 24.5206 |
| f55 | 105417 | 0.505741 | 0.137272 | 0.0029 | 0.92155 |
| f56 | 105417 | 0.510232 | 0.163767 | 0 | 0.99 |
| f57 | 105469 | 0.489982 | 0.124159 | 0.00755 | 0.9615 |
| f59 | 103592 | 0.726821 | 0.167586 | 0 | 0.97545 |
| f60 | 103592 | 0.726919 | 0.218119 | 0 | 1 |
| f61 | 104671 | 0.727258 | 0.133843 | 0 | 0.9712 |
| f62 | 104671 | 16.9111 | 18.4678 | 1 | 169 |
| f63 | 104317 | 0.861579 | 0.148715 | 0 | 1 |
| f64 | 104317 | 0.859762 | 0.199914 | 0 | 1 |
| f65 | 105313 | 0.864042 | 0.115068 | 0 | 1 |
| f66 | 104822 | 0.124324 | 0.113523 | 0 | 0.5 |
| f67 | 105471 | 8.06402 | 3.11902 | 0 | 26.3747 |
| f68 | 105471 | 10.821 | 3.65632 | 0 | 30 |

(575 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (14 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| f6 | 1 | 13699 | 1384 | 1.31 |
| f6 | 2 | 3793 | 1375 | 1.3 |
| f6 | 3 | 76831 | 1373 | 1.3 |
| f6 | 4 | 76957 | 1339 | 1.27 |
| f6 | 5 | 76973 | 1271 | 1.21 |
| f776 | 1 | 0 | 72749 | 68.98 |
| f776 | 2 | 1 | 32722 | 31.02 |
| f777 | 1 | 0 | 71420 | 67.72 |
| f777 | 2 | 1 | 34051 | 32.28 |
| f778 | 1 | 513 | 5750 | 5.45 |
| f778 | 2 | 1079 | 5618 | 5.33 |
| f778 | 3 | 393 | 5139 | 4.87 |
| f778 | 4 | 394 | 4237 | 4.02 |
| f778 | 5 | 15 | 2527 | 2.4 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27283-5511-777d-b02a-9f4406254026 |
| checksum | v2:7f27856a63bc0173a43de192de22901a5aeaafb3be9712aa773a0f709373304d |
| built_at | 2026-12-14T03:06:13+00:00 |
| path | loan_default_prediction_imperial_college/01a27283-5511-777d-b02a-9f4406254026 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
