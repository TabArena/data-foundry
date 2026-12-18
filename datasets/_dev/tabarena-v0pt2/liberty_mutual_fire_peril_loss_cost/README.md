---
report_format: data-foundry-report-v2
unique_name: liberty_mutual_fire_peril_loss_cost
container_format: 2
checksum: v2:b56ff5046b0e246817d8b4af02a8a8e5d581a41aa3c1d1a0daae983f6042cef6
build:
  uuid: 01a27283-50e4-72ed-969c-05b4bbc26357
  checksum: v2:b56ff5046b0e246817d8b4af02a8a8e5d581a41aa3c1d1a0daae983f6042cef6
  built_at: '2026-12-14T03:08:13+00:00'
  path: liberty_mutual_fire_peril_loss_cost/01a27283-50e4-72ed-969c-05b4bbc26357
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
  n_rows: 452061
  n_features: 299
  dtypes:
    category: 10
    float64: 291
  n_test_dataset_rows: null
task:
  target: log1p_transformed_loss_ratio
  problem_type: regression
  metric: normalized_weighted_gini
  metric_origin: source
  scoring_columns:
  - var11_weight
  split_regime: iid
  stratify_on: null
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 1
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Default splits: random policies, as the competition split them ("The train
    and test sets are split randomly",

    data page), tagged as forced from temporal: an underwriter prices next term''s
    policies, but the release has

    no dates and no risk id. The file holds consecutive terms of the same risks: 22.3%
    of the rows are equal to

    another in every column but `var15`, an age that steps by exactly 1 between them
    in 36,708 of the steps;

    47.5% when `var11` (the sum insured) may differ too, 63.9% when `var13` also may.
    On the shipped folds

    16.8-16.9%, 39.1-39.3% and 53.5-53.7% of the test rows have their risk in training
    on these three keys, and

    6.2-6.3%, 18.1-18.2% and 24.9% a later term of it (5.2% only later terms, on the
    first key). The risk

    carries nothing of the outcome: a risk''s loss in training ranks its test terms
    at AUC 0.500-0.524 on every

    key, only 6 to 14 of the 1,188 losses share their risk with another loss, and
    taking a test risk''s terms out

    of training costs no more than dropping as many random rows (paired on each fold).
    So the later terms in

    training are no measurable shortcut and stay (SPLIT-9; as in lending_club and
    avito_demand_prediction_1m).

    We read the risk as no group new data would lack: an insurer prices renewals of
    its own risks (SPLIT-30).

    Holding out whole risks on the first key would be partial (43.0-43.1% of the test
    rows keep their risk in

    training on the third) and would test every renewal as a new risk. With the policy
    year, the split would be

    temporal (train on earlier terms, test on the next); the year should be taken
    if a release has it. Shipped

    forced on the curator''s call (Andrej, 2026-11-02): a forced IID split ships only
    when no leak is found across

    the random split, as here (the shared risk carries no outcome); how_much_did_it_rain''s
    `No` named a measured

    leak.'
  n_train:
    min: 301374
    max: 301374
  n_test:
    min: 150687
    max: 150687
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  accepted:
    task_metric_weight_without_sample_weight: 'var11, the size of the risk set at
      underwriting, is a feature: the metric''s weight is a function of the features,
      so MET-15 needs no training weight (2026-11-06).'
    task_target_value_dominant: 'Zero-inflated by nature: the target is 0 for the
      450,873 policies (99.74%) without a fire loss; not a cap or a placeholder.'
decisions:
- id dropped
- dummy dropped
- var11 behaves like the size of the risk
- Exact copies
- Terms of one risk
---

# liberty_mutual_fire_peril_loss_cost

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log1p_transformed_loss_ratio`, scored with `normalized_weighted_gini` on IID splits. 452,061 rows and 299 features. Source: Kaggle (2014).

Built as `01a27283-50e4-72ed-969c-05b4bbc26357` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How large will a business policy's fire loss be, relative to its total insured value, on the scale Liberty Mutual transformed it to?

**Use case.** Liberty Mutual, when it underwrites a commercial policy's fire cover, identifies the policyholder's risk exposure to tailor the coverage to the business's operation (the competition's description).

**One row.** One business-insurance policy of Liberty Mutual with fire cover, perhaps one location of an account (452,061 policies, the competition's labelled half; the period and the length of the policy term are not stated).

**Predicted.** The policy's fire loss as a ratio to its total insured value, transformed by the host in a way it did not disclose, shipped as its log1p and scored on the published scale; 99.74% of the policies had no loss.

**Known at prediction time.** 17 anonymised policy characteristics, among them a size measure the host uses as the score's weight, and the crime, geodemographic and weather variables of the policy's location.

**What the test data stands for.** Random policies, as the competition split them. The file has no dates but holds several terms of many risks, so 17% to 54% of a test fold has its risk in training in another term, as when a renewal is priced; a risk's other terms carry nothing of its outcome.

**Our changes to the source.** We drop the row id, a nuisance column the host added and a weather column that is constant, code the host's missing level as missing, add the higher level of var4's hierarchical code, and ship the target as its log1p.

> **Use case fit: approximate (a stand-in with a known gap).** The decision is Liberty Mutual's own, but the transform of the target is not disclosed (58% of the losses exceed 1, so it is not a plain ratio of loss to insured value) and the features are anonymised; without dates, random policies stand in for the next term's policies.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/liberty_mutual_fire_peril_loss_cost.md`](../../../../curation/records/liberty_mutual_fire_peril_loss_cost.md)
- The original source: <https://www.kaggle.com/competitions/liberty-mutual-fire-peril>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/liberty_mutual_fire_peril_loss_cost/`. To get them:

```text
We use the train.csv of the Kaggle competition (the test half was never labelled publicly).

kaggle competitions download -c liberty-mutual-fire-peril -f train.csv.zip && unzip train.csv.zip && rm train.csv.zip
mkdir -p local-data-warehouse/liberty_mutual_fire_peril_loss_cost && mv train.csv local-data-warehouse/liberty_mutual_fire_peril_loss_cost/
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/liberty_mutual_fire_peril_loss_cost   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/liberty_mutual_fire_peril_loss_cost   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/competitions/liberty-mutual-fire-peril |
| year | 2014 |
| domain | insurance |
| license | Kaggle Competition Rules |
| data_tags | IID, Anonymized, Spatial, ForcedIIDFromTemporal |
| reference | LibertyMutual2014FirePerilLossCost |
| rows x columns | 452,061 x 301 |
| task.target | log1p_transformed_loss_ratio |
| task.problem_type | regression |
| task.metric | normalized_weighted_gini |
| task.split_regime | iid |

**Metric**

| field | value |
|---|---|
| name | `normalized_weighted_gini` (custom; takes value; higher is better) |
| origin | source: the source's metric |
| original | Normalized weighted Gini coefficient, weights var11 |
| reference | https://www.kaggle.com/competitions/liberty-mutual-fire-peril/overview/evaluation |
| definition | WG(y, p) / WG(y, y), WG = sum L_i R_(i-1) - sum L_(i-1) R_i over rows sorted by descending p, R the cumulative weight share, L the cumulative share of weight * y (tied p form one step, the mean over their orderings) |
| inputs | weight: `var11_weight` |
| target scale | ships on the `log1p` scale for modelling; scored on the original scale after the inverse of `log1p` |

**Scoring columns**

Kept in the frame for the metric; do not use them as features. Drop them from the inputs (`feature_columns(container)`), then pass the test rows' values to the scorer (`data_foundry.metrics.scorer(container)(y_test, y_pred, test_idx)`).

| column | role | how the metric uses it | model input |
|---|---|---|---|
| `var11_weight` | weight | normalized_weighted_gini: a copy of var11 (the square root of a round sum insured, set at underwriting), the weight of the competition's Gini; var11 itself stays a feature | never a feature |

The test-row values of `var11_weight` are for the scorer only: never read them when predicting a test row.

<details>
<summary>Feature types: 10 categorical, 0 string, 0 datetime</summary>

- categorical (10): `var1`, `var2`, `var3`, `var4`, `var5`, `var6`, `var7`, `var8`, `var9`, `var4_group`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{LibertyMutual2014FirePerilLossCost,
  author = {{Liberty Mutual Group}},
  title  = {Liberty Mutual Group - Fire Peril Loss Cost},
  year   = {2014},
  howpublished = {\url{https://www.kaggle.com/competitions/liberty-mutual-fire-peril}},
  note   = {Kaggle competition}
}
```

</details>

## Sample rows

The first 5 of 452,061 rows of the final frame (random rows: the frame is shuffled); 12 of 301 columns, the target first. Cells are cut at 40 characters.

| log1p_transformed_loss_ratio | var1 | var2 | var3 | var4 | var4_group | var5 | var6 | var7 | var8 | var9 | var10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | nan | nan | nan | E3 | E | nan | nan | 2 | 3 | A | 3.89895 |
| 0 | 2 | nan | nan | D3 | D | nan | nan | 1 | 5 | nan | 4.98662 |
| 0 | nan | nan | nan | C1 | C | nan | nan | 4 | 4 | A | 3.82445 |
| 0 | nan | nan | nan | M1 | M | nan | nan | 2 | 2 | A | 3.89895 |
| 0 | nan | nan | nan | D3 | D | nan | nan | 3 | 2 | A | 3.89895 |

## Curation notes

We start with train.csv from the Kaggle competition (452,061 policies; the test half was never labelled publicly).

- Prediction point: Liberty Mutual underwrites a commercial policy's fire cover, before the term. The host ships every feature in its test file, so it treats them as known then. The features are anonymised, but three checks pass. The weather block is the location's climate, not the term's weather: it stays the same in 94.6-96.9% of the consecutive terms of a risk, and the crime and geodemographic blocks never change (LEAK-10). `var13` changes at 23.1% of the terms with a loss against 28.3% of those without, so it is not updated after a loss (LEAK-38). The newest term of a risk has a loss as often as its earlier terms (0.261% against 0.292%, Fisher p 0.47), so recent losses are not missing (LEAK-24).
- The target is the host's "transformed ratio of loss to total insured value" (data page), shipped as its log1p, `log1p_transformed_loss_ratio`, and scored on the published scale (`target_transform="log1p"`, MET-3), as in allstate_claim_prediction_challenge_1m. The transform is not disclosed, and 58% of the losses exceed 1, so the published value is not a plain ratio of loss to insured value (USE-5). The release records no term length, so the share of terms cut short is unknown and cannot be given; no feature carries a cut (`var17` is no share of a year, `var11` does not fall at loss terms), and the target is a ratio over the insured value, so it stays per contract (MET-14). 450,873 policies (99.74%) are exactly 0, the 1,188 losses run from 0.006 to 25.9 (skew 1.90 on the published scale, -0.16 on the log scale), none is negative or missing. A regularised LightGBM trained on the log1p scores 0.314 / 0.306 / 0.320 on the shipped folds, against 0.300 / 0.317 / 0.276 trained on the published scale (ahead on 2 of 3 folds, 0.313 against 0.298 on average).
- Note: how mature the labels are (Andrej, 2026-11-09): the data page says neither whether the loss in the target is paid or incurred nor when it was valued (the competition ran in 2014; the release holds no dates). No claim date, closure date or status is published, so the share still open at a refit cannot be counted. Both sides of the random split come from one extract, so they carry the same maturity.
- We drop `id`: Kaggle randomised it ("We randomized the id column", forum thread 10026), and the loss rate is 0.25-0.28% in every id decile.
- We drop `dummy`, a "Nuisance variable used to control the model, but not working as a predictor" (data page): it is `B` exactly where `var9` is `Z` (forum thread 10101), which `var9` keeps.
- The level `Z` of `var1` to `var9` becomes missing ("Level "Z" in these variable represents a missing value", data page). These nine are categorical, as the data page lists them; the rest is numeric.
- We add `var4_group`, the letter of `var4`: the data page says its levels "are in a hierarchical structure", the letter the higher level, and competitors split `var4` that way (forum thread 10194, "I split var4 into two values") (CLEAN-19).
- We drop `weatherVar115`, 0 wherever present.
- `var11` is the metric's weight ("var11 is the weight used in the weighted gini score calculation", data page) and stays a feature, and a copy, `var11_weight`, ships as the scoring column the metric reads (MET-2 as reworded on 2026-11-05: the scoring columns are the complete set of a metric's extra data). As a feature: the data page lists it among the "policy characteristics", the host ships it in the test file, and it behaves like the size of the risk (the decision "var11 behaves like the size of the risk"), known for train and test rows alike at underwriting (MET-2 as amended on the curator's call, Andrej, 2026-11-02). On the shipped folds `var11` as a feature gains +0.0004 (L2 on log1p) and +0.0032 (weighted by `var11`), within the fold standard deviation of about 0.04; 1/`var11` alone scores 0.071 (0.038 to 0.119), through risk selection (USE-6); `var11` is indexed by a median 1-2% a term and does not change more often going into a loss term (63.7% against 62.4% of the steps, Fisher p 0.70): a planned amount, not a realized one (LEAK-41).
- The host "normalized" the blocks (data page): 213 of 289 numeric columns have a mean between 0.9 and 1.1. The constant is not these records' mean (177 of the 213 lie more than 10 standard errors from 1 on this half), so it comes from outside these records and carries nothing of a test row (LEAK-30); the unscaled values were never published.
- We keep the exact copies: 28,965 rows (6.4%) equal another row in every column but `id` and `dummy` (16,981 extra copies). They are of two kinds: 11,433 extra copies have `var15` missing, so they may be terms whose age is not recorded, and 5,548 share a `var15`, so they are not terms but perhaps locations of one account. Every one of the 49 groups with a loss also holds a copy without one, and only 2 of the 1,188 losses have a copy with a loss: distinct policies the features cannot tell apart, with genuinely different outcomes (LEAK-19, LEAK-20; the decision "Exact copies"). 4.8-4.9% of the rows of a test fold have a copy in training.
- Note: `var13` alone ranks the shipped test folds at a weighted Gini of 0.221-0.260 (ties averaged), the regularised LightGBM on the log1p target at 0.306-0.320, higher on every fold (TP-4: not trivial); the forum knew it ("target = -var13", thread 9706). Its loss rate falls from 0.41% to 0.04% over its range, like an underwriting grade, so it stays (LEAK-38).
- Note: a test fold holds about 400 losses, so the weighted Gini of one model moves by a fold standard deviation of 0.042-0.045 (9 random or grouped folds; 0.035-0.072 within one repeat of 3 folds); differences between methods below that are fold noise (EV-8).
- Anomaly: the location blocks are coarse: 2,588 distinct geodemographic vectors, 327 crime and 24,531 weather vectors.
- Time basis: ForcedIIDFromTemporal: an underwriter prices next term's policies, but the release has no dates and no risk id, so policies are split at random as the competition split them; a risk's other terms in training carry nothing of its outcome (`splits_comment`). A dated release would allow a split by term. Not taken as stationary (Andrej, 2026-11-18): A partly physical peril, but a commercial market product with an undisclosed transformed loss ratio, an unknown period and a volatile neighbour; mixed at best.

## Splits

Repeated 3-fold cross-validation over the rows: 1 repeat(s) x 3 folds, 3 splits, the repeats set by the 452,061 rows (SPLIT-33).

Default splits: random policies, as the competition split them ("The train and test sets are split randomly",
data page), tagged as forced from temporal: an underwriter prices next term's policies, but the release has
no dates and no risk id. The file holds consecutive terms of the same risks: 22.3% of the rows are equal to
another in every column but `var15`, an age that steps by exactly 1 between them in 36,708 of the steps;
47.5% when `var11` (the sum insured) may differ too, 63.9% when `var13` also may. On the shipped folds
16.8-16.9%, 39.1-39.3% and 53.5-53.7% of the test rows have their risk in training on these three keys, and
6.2-6.3%, 18.1-18.2% and 24.9% a later term of it (5.2% only later terms, on the first key). The risk
carries nothing of the outcome: a risk's loss in training ranks its test terms at AUC 0.500-0.524 on every
key, only 6 to 14 of the 1,188 losses share their risk with another loss, and taking a test risk's terms out
of training costs no more than dropping as many random rows (paired on each fold). So the later terms in
training are no measurable shortcut and stay (SPLIT-9; as in lending_club and avito_demand_prediction_1m).
We read the risk as no group new data would lack: an insurer prices renewals of its own risks (SPLIT-30).
Holding out whole risks on the first key would be partial (43.0-43.1% of the test rows keep their risk in
training on the third) and would test every renewal as a new risk. With the policy year, the split would be
temporal (train on earlier terms, test on the next); the year should be taken if a release has it. Shipped
forced on the curator's call (Andrej, 2026-11-02): a forced IID split ships only when no leak is found across
the random split, as here (the shared risk carries no outcome); how_much_did_it_rain's `No` named a measured
leak.

1 repeat(s) x 3 fold(s) with seed 4267; train 301,374 rows, test 150,687 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 301374 | 150687 |
| 0 | 1 | 301374 | 150687 |
| 0 | 2 | 301374 | 150687 |

## Decisions

### 1. id dropped

Kaggle randomised the id (forum thread 10026), and the loss rate is flat over its deciles.

| id decile | loss rate (%) |
|---|---|
| 1 | 0.252 |
| 2 | 0.265 |
| 3 | 0.252 |
| 4 | 0.261 |
| 5 | 0.283 |
| 6 | 0.272 |
| 7 | 0.257 |
| 8 | 0.25 |
| 9 | 0.257 |
| 10 | 0.279 |

### 2. dummy dropped

The host calls dummy a nuisance variable; it is B exactly where var9 is Z (missing), which var9 keeps.

| dummy | A | B | Z |
|---|---|---|---|
| A | 294385 | 34491 | 0 |
| B | 0 | 0 | 123185 |

### 3. var11 behaves like the size of the risk

Larger var11 means more policies with a loss but a smaller ratio of loss to insured value among them, as a sum insured would; it is the metric's weight and a policy characteristic.

| var11 decile | policies | loss rate (%) | median target of the losses |
|---|---|---|---|
| (499.999, 560.955] | 45211 | 0.161 | 3.808 |
| (560.955, 639.429] | 45206 | 0.159 | 3.863 |
| (639.429, 721.472] | 45205 | 0.166 | 3.457 |
| (721.472, 820.266] | 45985 | 0.228 | 2.515 |
| (820.266, 940.213] | 44429 | 0.254 | 1.739 |
| (940.213, 1098.501] | 45202 | 0.208 | 1.737 |
| (1098.501, 1328.157] | 45207 | 0.243 | 1.61 |
| (1328.157, 1733.648] | 45207 | 0.305 | 0.866 |
| (1733.648, 2532.01] | 45204 | 0.369 | 1.095 |
| (2532.01, 14104.378] | 45205 | 0.533 | 0.448 |

### 4. Exact copies

Rows equal in every column of the file but id and dummy; every group with a loss also holds a copy without one.

| index | rows |
|---|---|
| rows that share all features with another row | 28965 |
| groups of such rows | 11984 |
| extra copies (all but one per group) | 16981 |
| groups with a loss | 49 |
| groups with a loss and a zero | 49 |
| losses whose group holds another loss | 2 |
| losses in all | 1188 |

### 5. Terms of one risk

Rows equal in every column but var15, which then mostly steps by 1: consecutive terms of the same risk, kept in a random split (splits_comment); losses rarely recur on a risk.

| index | rows |
|---|---|
| rows equal to another row in every column but var15 | 100820 |
| share of all rows (%) | 22.3 |
| risks (groups of such rows) | 42738 |
| steps of var15 between a risk's rows (sorted) equal to 1 | 36708 |
| steps equal to 0 | 5548 |
| other steps | 1573 |
| losses in such rows | 250 |
| losses whose risk holds another loss | 6 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 136,070,361 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)

Accepted on purpose:

- `task_metric_weight_without_sample_weight`: var11, the size of the risk set at underwriting, is a feature: the metric's weight is a function of the features, so MET-15 needs no training weight (2026-11-06).
- `task_target_value_dominant`: Zero-inflated by nature: the target is 0 for the 450,873 policies (99.74%) without a fire loss; not a cap or a placeholder.

## Data checks

### Feature summary

<details>
<summary>Show the table (301 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| var2 | category | 447621 | 99.02 | 3 | B, C, A |
| var6 | category | 425211 | 94.06 | 3 | B, A, C |
| var5 | category | 415916 | 92 | 6 | B, D, C, A, F, E |
| var3 | category | 395034 | 87.39 | 6 | 3, 4, 2, 6, 5, 1 |
| var1 | category | 337965 | 74.76 | 5 | 3, 2, 4, 1, 5 |
| var9 | category | 123185 | 27.25 | 2 | A, B |
| var4 | category | 20302 | 4.49 | 42 | H1, D3, M1, O2, D1, G1, E3, C1, I1, A1 |
| var4_group | category | 20302 | 4.49 | 18 | H, D, M, O, R, E, G, J, C, I |
| var8 | category | 7455 | 1.65 | 6 | 2, 4, 3, 1, 6, 5 |
| var7 | category | 856 | 0.19 | 8 | 3, 4, 2, 5, 7, 6, 1, 8 |
| var16 | float64 | 361693 | 80.01 | 100 | 100.0, 0.0, 99.0, 98.0, 75.0, 50.0, 95.0, 1.0, 97.0, 96.0 |
| var12 | float64 | 355042 | 78.54 | 20046 | 3.0349, 2.9347, 2.9184, 3.0647, 2.9495, 2.7971, 3.2733, 2.9979, 3.1009, 3.147 |
| var14 | float64 | 290466 | 64.25 | 64 | 0.0, 0.8326, 1.0481, 1.1774, 1.2686, 1.3386, 1.442, 1.395, 1.5174, 1.5764 |
| crimeVar7 | float64 | 117363 | 25.96 | 319 | 0.7398, 0.5854, 1.2851, 0.9228, 1.0917, 0.8909, 0.6854, 1.1533, 1.3423, 0.7545 |
| crimeVar2 | float64 | 114553 | 25.34 | 321 | 0.6252, 0.4303, 1.3801, 1.0824, 0.9038, 0.7661, 0.5639, 1.3678, 1.4365, 0.6689 |
| crimeVar4 | float64 | 112798 | 24.95 | 318 | 0.6989, 0.6386, 1.2496, 0.7737, 1.0047, 0.945, 0.7391, 1.0334, 1.2768, 0.6581 |
| crimeVar5 | float64 | 110655 | 24.48 | 312 | 1.3226, 0.5674, 1.2584, 1.5982, 2.2021, 0.7758, 0.5727, 1.4567, 1.5427, 1.6799 |
| crimeVar1 | float64 | 109988 | 24.33 | 311 | 0.8687, 0.6691, 0.8941, 1.0051, 1.043, 1.2091, 0.9196, 0.9433, 1.0498, 1.5697 |
| crimeVar3 | float64 | 109988 | 24.33 | 235 | 0.6855, 0.3458, 1.0665, 0.8044, 1.1333, 0.9124, 1.0201, 0.7673, 0.7753, 1.1903 |
| crimeVar6 | float64 | 109988 | 24.33 | 110 | 1.037, 0.7515, 0.505, 1.0302, 1.5958, 0.9225, 1.3198, 1.2676, 0.4121, 1.0706 |
| crimeVar8 | float64 | 109988 | 24.33 | 300 | 1.233, 0.8991, 1.0223, 0.893, 1.7385, 1.4052, 0.5999, 1.1657, 0.564, 1.8283 |
| crimeVar9 | float64 | 109988 | 24.33 | 319 | 0.9859, 0.7296, 0.9534, 0.9543, 1.2799, 1.266, 0.793, 1.0129, 0.8532, 1.6282 |
| var15 | float64 | 98856 | 21.87 | 234 | 10.0, 11.0, 21.0, 20.0, 9.0, 31.0, 25.0, 30.0, 24.0, 23.0 |
| weatherVar209 | float64 | 32373 | 7.16 | 57 | 0.1918, 0.2877, 0.4794, 0.3836, 0.0959, 1.4383, 0.7671, 0.6712, 1.5342, 0.5753 |
| weatherVar210 | float64 | 32373 | 7.16 | 99 | 0.0, 0.8488, 0.1415, 0.7073, 3.2537, 0.2829, 0.4244, 6.366, 36.4984, 29.4251 |
| weatherVar211 | float64 | 32373 | 7.16 | 130 | 0.0, 1.6091, 0.1712, 1.4301, 6.4362, 2.1458, 2.5745, 1.2872, 2.8603, 0.8045 |
| weatherVar212 | float64 | 32373 | 7.16 | 438 | 0.0, 0.0362, 0.1017, 0.5425, 0.4069, 0.1808, 0.0339, 0.217, 0.3617, 0.0417 |
| weatherVar213 | float64 | 32373 | 7.16 | 1797 | 0.1231, 0.0327, 0.3598, 0.5207, 0.28, 0.721, 0.225, 0.5518, 0.692, 0.6928 |
| weatherVar214 | float64 | 32373 | 7.16 | 1675 | 0.0, 0.2042, 0.9473, 0.5116, 0.1978, 0.5091, 1.0289, 0.0014, 0.4882, 0.2501 |
| weatherVar215 | float64 | 32373 | 7.16 | 143 | 0.0, 1.5083, 0.7541, 0.1961, 0.5731, 0.4977, 1.0105, 0.905, 0.2112, 3.0165 |
| weatherVar216 | float64 | 32373 | 7.16 | 1422 | 0.1275, 0.4599, 0.3409, 0.7128, 0.2188, 0.2759, 0.9198, 0.8809, 0.1897, 0.5519 |
| weatherVar217 | float64 | 32373 | 7.16 | 2265 | 0.2607, 1.427, 0.5967, 0.2346, 3.1043, 0.1226, 0.0386, 2.5896, 0.1272, 0.2733 |
| weatherVar218 | float64 | 32373 | 7.16 | 59 | 0.0, 0.8923, 2.2651, 1.716, 3.432, 0.755, 1.3728, 0.961, 0.5491, 0.4118 |
| weatherVar219 | float64 | 32373 | 7.16 | 36 | 0.0, 1.6571, 1.1047, 3.5904, 3.038, 2.7618, 2.2095, 9.1141, 6.9046, 4.6951 |
| weatherVar220 | float64 | 32373 | 7.16 | 25 | 0.0, 3.3237, 1.1079, 7.7554, 14.4028, 6.6475, 36.5611, 5.5396, 9.9712, 12.187 |
| weatherVar221 | float64 | 32373 | 7.16 | 89 | 0.0, 2.1198, 1.0599, 1.4203, 0.2756, 0.8055, 0.6995, 0.8479, 1.5898, 0.2968 |
| weatherVar222 | float64 | 32373 | 7.16 | 14 | 0.0, 0.73, 1.4601, 2.1901, 4.3802, 3.6502, 7.3004, 2.9202, 5.1103, 6.5704 |
| weatherVar223 | float64 | 32373 | 7.16 | 7 | 0.0, 2.4713, 4.9426, 7.4138, 9.8851, 14.8277, 12.3564 |
| weatherVar224 | float64 | 32373 | 7.16 | 5 | 0.0, 9.0976, 27.2929, 18.1953, 36.3906 |
| weatherVar225 | float64 | 32373 | 7.16 | 28 | 0.4602, 0.2301, 0.0, 0.6904, 0.9205, 1.1506, 1.3807, 1.6109, 1.841, 2.0711 |
| weatherVar226 | float64 | 32373 | 7.16 | 1490 | 0.0, 0.3009, 1.4889, 0.402, 0.2257, 0.272, 0.0015, 3.7509, 1.6172, 1.5345 |
| weatherVar199 | float64 | 19386 | 4.29 | 212 | 0.1357, 0.3902, 0.0509, 0.5598, 0.6107, 1.4249, 0.1696, 0.0339, 0.0848, 0.3732 |
| weatherVar200 | float64 | 19386 | 4.29 | 48 | 0.0872, 4.4251, 0.9054, 0.6229, 0.5051, 1.293, 0.8049, 0.1644, 0.786, 0.1066 |
| weatherVar201 | float64 | 19386 | 4.29 | 132 | 0.0, 0.0395, 0.9887, 0.0791, 18.3902, 16.215, 0.2768, 6.8815, 11.1527, 0.3559 |
| weatherVar202 | float64 | 19386 | 4.29 | 65 | 0.0, 7.7316, 55.6228, 23.2782, 2.0302, 3.2261, 2.1693, 49.6712, 4.2273, 12.2926 |
| weatherVar203 | float64 | 19386 | 4.29 | 401 | 0.0, 0.0004, 0.0009, 0.0058, 0.0022, 0.0195, 0.0013, 0.0035, 0.0031, 0.5026 |
| weatherVar204 | float64 | 19386 | 4.29 | 90 | 0.8947, 0.945, 0.955, 1.0053, 0.9349, 0.9651, 1.0153, 1.0455, 0.9952, 0.9249 |
| weatherVar205 | float64 | 19386 | 4.29 | 2510 | 0.0197, 0.0378, 2.3631, 0.0545, 1.1124, 0.039, 0.0114, 0.9615, 0.0138, 2.5521 |
| weatherVar206 | float64 | 19386 | 4.29 | 59 | 0.0, 0.8275, 0.6436, 0.7356, 0.5517, 1.1953, 0.3678, 1.3792, 0.4597, 1.4712 |
| weatherVar207 | float64 | 19386 | 4.29 | 65 | 0.0, 0.1283, 0.2565, 0.3848, 0.6413, 0.7696, 0.5131, 1.1544, 0.8979, 1.411 |
| weatherVar208 | float64 | 19386 | 4.29 | 575 | 0.0, 0.0003, 0.0001, 0.0006, 0.0018, 0.058, 0.0012, 1.2593, 19.272, 0.0039 |
| weatherVar227 | float64 | 19355 | 4.28 | 196 | 0.2875, 0.1704, 0.4259, 0.2662, 0.0106, 3.62, 0.4898, 0.5856, 1.0753, 2.1294 |
| weatherVar228 | float64 | 19355 | 4.28 | 81 | 0.0, 0.4649, 0.9298, 4.1839, 3.2542, 5.1137, 1.3946, 1.8595, 2.3244, 48.3478 |
| weatherVar229 | float64 | 19355 | 4.28 | 114 | 0.0, 2.0287, 27.5082, 2.5789, 0.6877, 1.2035, 1.874, 1.7021, 4.642, 1.5301 |
| weatherVar230 | float64 | 19355 | 4.28 | 393 | 0.0, 1.5576, 1.732, 1.3663, 2.0852, 2.0579, 0.3763, 0.515, 0.4288, 0.1429 |
| weatherVar231 | float64 | 19355 | 4.28 | 612 | 0.0, 1.1174, 0.1584, 0.683, 3.829, 2.7849, 20.5399, 1.2076, 0.7239, 0.0341 |
| weatherVar232 | float64 | 19355 | 4.28 | 1620 | 1.2281, 1.2153, 1.1501, 1.0367, 0.9862, 1.2011, 0.6681, 1.0516, 0.9656, 1.1367 |
| weatherVar233 | float64 | 19355 | 4.28 | 2516 | 0.037, 0.1126, 2.0003, 0.0331, 0.653, 0.1523, 0.0111, 0.9128, 0.0355, 0.0043 |
| weatherVar234 | float64 | 19355 | 4.28 | 71 | 2.1951, 0.2677, 0.2142, 0.0, 0.4283, 0.8566, 0.6425, 1.4456, 0.3212, 0.1606 |
| weatherVar235 | float64 | 19355 | 4.28 | 72 | 0.6359, 0.1734, 0.0578, 0.4047, 0.2312, 0.4625, 0.3468, 0.0, 0.1156, 0.289 |

(241 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 99.74 | 28.872 | 25.143 | 0.004 | 0.001 | log1p | 2458.4 | 2961.5 | exponential |

### Numeric features

<details>
<summary>Show the table (291 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| log1p_transformed_loss_ratio | 452061 | 0.00271836 | 0.0644861 | 0 | 3.29287 |
| var10 | 452061 | 4.12797 | 0.310939 | 3.74248 | 5.67771 |
| var11 | 452061 | 1317.63 | 1087.73 | 500 | 14104.4 |
| var12 | 97019 | 3.09952 | 0.288517 | 0 | 4.21041 |
| var13 | 452061 | 1.3011 | 0.815758 | 0 | 2.89498 |
| var14 | 161595 | 0.224294 | 0.429743 | 0 | 2.16806 |
| var15 | 353205 | 31.1909 | 25.4452 | 0 | 440.5 |
| var16 | 90368 | 73.424 | 43.3307 | 0 | 100 |
| var17 | 452061 | 68.6702 | 37.236 | 0 | 100 |
| crimeVar1 | 342073 | 1.0302 | 0.456583 | 0.0833937 | 3.07759 |
| crimeVar2 | 337508 | 0.985531 | 0.415699 | 0.327155 | 2.97061 |
| crimeVar3 | 342073 | 0.986128 | 0.398162 | 0.0400401 | 5.93321 |
| crimeVar4 | 339263 | 0.981546 | 0.264466 | 0.400622 | 2.04127 |
| crimeVar5 | 341406 | 1.04748 | 0.507184 | 0.121572 | 2.39115 |
| crimeVar6 | 342073 | 0.999939 | 0.500096 | 0 | 5.2521 |
| crimeVar7 | 334698 | 0.988336 | 0.274174 | 0.493047 | 2.04353 |
| crimeVar8 | 342073 | 0.984406 | 0.413461 | 0.0105913 | 2.33141 |
| crimeVar9 | 342073 | 1.01113 | 0.362779 | 0.175763 | 2.64197 |
| geodemVar1 | 450065 | 1.09559 | 1.85851 | 0 | 8.54803 |
| geodemVar2 | 450065 | 0.98944 | 0.275966 | -0.0192761 | 2.49921 |
| geodemVar3 | 450065 | 1.00814 | 0.182111 | 0 | 1.94399 |
| geodemVar4 | 450065 | 1.00193 | 0.359635 | 0 | 2.51163 |
| geodemVar5 | 450065 | 1.24313 | 2.46245 | -2.36009 | 11.1117 |
| geodemVar6 | 450065 | 1.05673 | 1.80264 | -1.0111e-05 | 7.8106 |
| geodemVar7 | 450065 | 0.998336 | 0.236849 | 0.251186 | 2.6924 |
| geodemVar8 | 450065 | 1.1294 | 1.8468 | 0.000340284 | 8.06619 |
| geodemVar9 | 450065 | 1.00398 | 0.12221 | 0.406282 | 1.56294 |
| geodemVar10 | 450065 | 1.14683 | 1.9951 | 0.00032309 | 8.68801 |
| geodemVar11 | 450065 | 1.13761 | 1.95455 | 0.000320874 | 8.56362 |
| geodemVar12 | 450065 | 1.17848 | 2.0969 | 0 | 37.0419 |
| geodemVar13 | 450065 | 1.1377 | 1.93197 | 0 | 8.33057 |
| geodemVar14 | 450065 | 1.00647 | 0.652491 | 0 | 23.7674 |
| geodemVar15 | 450065 | 1.09676 | 1.75844 | 0 | 7.49362 |
| geodemVar16 | 450065 | 0.994626 | 0.0847495 | 0 | 1.19292 |
| geodemVar17 | 450065 | 1.11447 | 1.87011 | 0 | 8.14222 |
| geodemVar18 | 450065 | 1.27822 | 2.27336 | 0 | 72.2859 |
| geodemVar19 | 450065 | 1.00667 | 0.248069 | 0.358041 | 2.01477 |
| geodemVar20 | 450065 | 1.0912 | 1.81841 | 0 | 7.6531 |
| geodemVar21 | 450065 | 1.14404 | 2.13601 | 0.000224815 | 9.47038 |
| geodemVar22 | 450065 | 0.990965 | 0.227959 | 0 | 2.00594 |
| geodemVar23 | 450065 | 0.991773 | 0.3022 | 0 | 3.31812 |
| geodemVar24 | 450065 | 1.01089 | 0.121971 | 0 | 1.46826 |
| geodemVar25 | 450065 | 0.794881 | 2.38752 | 0 | 32.7898 |
| geodemVar26 | 450065 | 1.1352 | 2.00949 | 0 | 8.85236 |
| geodemVar27 | 450065 | 1.11851 | 1.92168 | 0.00013344 | 8.44023 |
| geodemVar28 | 450065 | 1.08811 | 1.78707 | 0 | 7.6118 |
| geodemVar29 | 450065 | 1.28966 | 3.51072 | -18.4148 | 92.5421 |
| geodemVar30 | 450065 | 1.00929 | 0.362649 | 0.244439 | 3.4458 |
| geodemVar31 | 450065 | 1.04743 | 1.37662 | -4.47442 | 10.4328 |
| geodemVar32 | 450065 | 1.1723 | 2.21593 | -1.81238 | 12.7372 |
| geodemVar33 | 450065 | 1.11873 | 1.79607 | 0 | 7.80726 |
| geodemVar34 | 450065 | 1.00173 | 0.273795 | 0 | 7.09239 |
| geodemVar35 | 450065 | 1.13843 | 2.11812 | 0.000167487 | 9.44157 |
| geodemVar36 | 450065 | 1.06447 | 1.93737 | 0 | 7.70697 |
| geodemVar37 | 450066 | 1.00265 | 0.258959 | 0.287788 | 3.00578 |
| weatherVar1 | 450201 | 0.943778 | 1.20895 | 0 | 9.09893 |
| weatherVar2 | 450201 | 0.998987 | 5.50181 | 0 | 284.444 |
| weatherVar3 | 450201 | 1.01306 | 0.126688 | 0.24472 | 1.38081 |
| weatherVar4 | 449989 | 0.975721 | 2.19679 | 0 | 63.0456 |
| weatherVar5 | 450201 | 0.946418 | 0.397183 | 0.0627853 | 3.03818 |

(231 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (46 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| var1 | 1 | &lt;NA> | 337965 | 74.76 |
| var1 | 2 | 3 | 57475 | 12.71 |
| var1 | 3 | 2 | 33100 | 7.32 |
| var1 | 4 | 4 | 21349 | 4.72 |
| var1 | 5 | 1 | 2126 | 0.47 |
| var2 | 1 | &lt;NA> | 447621 | 99.02 |
| var2 | 2 | B | 2509 | 0.56 |
| var2 | 3 | C | 1630 | 0.36 |
| var2 | 4 | A | 301 | 0.07 |
| var3 | 1 | &lt;NA> | 395034 | 87.39 |
| var3 | 2 | 3 | 22880 | 5.06 |
| var3 | 3 | 4 | 20217 | 4.47 |
| var3 | 4 | 2 | 6495 | 1.44 |
| var3 | 5 | 6 | 3436 | 0.76 |
| var4 | 1 | H1 | 116013 | 25.66 |
| var4 | 2 | D3 | 52282 | 11.57 |
| var4 | 3 | M1 | 42842 | 9.48 |
| var4 | 4 | O2 | 35230 | 7.79 |
| var4 | 5 | &lt;NA> | 20302 | 4.49 |
| var4_group | 1 | H | 123482 | 27.32 |
| var4_group | 2 | D | 73942 | 16.36 |
| var4_group | 3 | M | 42842 | 9.48 |
| var4_group | 4 | O | 37441 | 8.28 |
| var4_group | 5 | R | 26353 | 5.83 |
| var5 | 1 | &lt;NA> | 415916 | 92 |
| var5 | 2 | B | 23314 | 5.16 |
| var5 | 3 | D | 6357 | 1.41 |
| var5 | 4 | C | 4282 | 0.95 |
| var5 | 5 | A | 1122 | 0.25 |
| var6 | 1 | &lt;NA> | 425211 | 94.06 |
| var6 | 2 | B | 19667 | 4.35 |
| var6 | 3 | A | 4872 | 1.08 |
| var6 | 4 | C | 2311 | 0.51 |
| var7 | 1 | 3 | 121629 | 26.91 |
| var7 | 2 | 4 | 101414 | 22.43 |
| var7 | 3 | 2 | 88109 | 19.49 |
| var7 | 4 | 5 | 59004 | 13.05 |
| var7 | 5 | 7 | 34301 | 7.59 |
| var8 | 1 | 2 | 121411 | 26.86 |
| var8 | 2 | 4 | 106930 | 23.65 |
| var8 | 3 | 3 | 98453 | 21.78 |
| var8 | 4 | 1 | 97529 | 21.57 |
| var8 | 5 | 6 | 10866 | 2.4 |
| var9 | 1 | A | 294385 | 65.12 |
| var9 | 2 | &lt;NA> | 123185 | 27.25 |
| var9 | 3 | B | 34491 | 7.63 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27283-50e4-72ed-969c-05b4bbc26357 |
| checksum | v2:b56ff5046b0e246817d8b4af02a8a8e5d581a41aa3c1d1a0daae983f6042cef6 |
| built_at | 2026-12-14T03:08:13+00:00 |
| path | liberty_mutual_fire_peril_loss_cost/01a27283-50e4-72ed-969c-05b4bbc26357 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
