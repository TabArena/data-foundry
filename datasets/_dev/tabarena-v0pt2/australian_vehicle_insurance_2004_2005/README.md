---
report_format: data-foundry-report-v2
unique_name: australian_vehicle_insurance_2004_2005
container_format: 2
checksum: v2:132aa935c8fe6fca32631c3e4a92a00d8341402fc3ca8d03a533a8504391c47d
build:
  uuid: 01a2727d-aeb5-7927-89e9-02e9ae9c2408
  checksum: v2:132aa935c8fe6fca32631c3e4a92a00d8341402fc3ca8d03a533a8504391c47d
  built_at: '2026-12-14T02:59:29+00:00'
  path: australian_vehicle_insurance_2004_2005/01a2727d-aeb5-7927-89e9-02e9ae9c2408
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
  n_rows: 67856
  n_features: 6
  dtypes:
    category: 5
    float64: 3
  n_test_dataset_rows: null
task:
  target: claim_cost_per_year
  problem_type: regression
  metric: normalized_weighted_gini
  metric_origin: context
  scoring_columns:
  - exposure
  sample_weight: exposure
  split_regime: iid
  stratify_on: null
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: null
  n_train:
    min: 45237
    max: 45238
  n_test:
    min: 22618
    max: 22619
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    task_target_value_dominant: 'Zero-inflated by nature: the claim cost per year
      is 0 for exactly the 63,232 policies without a claim (93.2%), the rows where
      the source''s claim indicator is 0; not a cap or a placeholder (claim audit,
      2026-11-01).'
    dataset_duplicate_rows: 'Distinct policies in coarse rating cells: with exposure
      out of the features, six rating factors remain and 51.5% of the rows share them
      with another policy. Grouping the split on the rating cell scores as the shipped
      split (LightGBM 0.062 against 0.062, GLM 0.126 against 0.133, inside the splits''
      SD of 0.017; re-run with gender, 2026-11-09).'
    dataset_conflicting_duplicate_rows: 'Policies with the same rating factors and
      different claim costs: claims are rare events of one risk profile, not label
      noise (the same split audit, 2026-11-09).'
decisions:
- The claim costs at 200 are kept as recorded
- 'The observed share of the year is the weight, not a feature: a write-off seems
  to end it'
- The 7 costs per year of a million dollars or more are kept
---

# australian_vehicle_insurance_2004_2005

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `claim_cost_per_year`, scored with `normalized_weighted_gini` on IID splits. 67,856 rows and 6 features. Source: Other (2008).

Built as `01a2727d-aeb5-7927-89e9-02e9ae9c2408` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What will a vehicle insurance policy cost the insurer in claims per year insured?

**Use case.** For example, an Australian car insurer prices a one-year policy at underwriting: it estimates the expected claim cost per year insured (the pure premium) from the rating factors, to set the premium. The source, a textbook on insurance GLMs, names no decision.

**One row.** One one-year vehicle policy taken out in Australia in 2004 or 2005, mostly cars but also trucks, buses and motor caravans, observed for up to a year (67,856 policies of an unnamed insurer).

**Predicted.** The claim cost per year insured, in dollars: the total cost of the policy's claims while the data observed it, divided by the years observed (1 to 365 days). 0 for the 93.2% without a claim; no claim is recorded below $200. Each policy counts in proportion to the time observed, in training and scoring.

**Known at prediction time.** The vehicle's value, body type and age band, the policyholder's or driver's gender (the sources differ), the driver's age band, and an area code A-F (the R packages do not say what it codes). Australian law allows an insurer to price on sex today, so gender stays.

**Known only when scoring.** How long the data observed each policy (1 to 365 days), recorded with its claims. A claim can cut it short, so it is no input: it is the rate's denominator and each policy's weight in training and scoring.

**What the test data stands for.** Random policies, so the test data stands for other policies of the same portfolio and period.

**Our changes to the source.** We divide the claim cost by the time observed and weight each policy by that time, as pricing actuaries do. We dropped the claim indicator and the claim count (parts of the target) and made the 53 vehicle values of 0 missing. The source has no metric, so we score by the exposure-weighted normalized Gini, which measures how well the predictions order the policies by their cost.

> **Use case fit: approximate (a stand-in with a known gap).** Real policies with the rating factors and claim costs of pricing, priced per year insured. Gaps: a random split of undated policies stands in for next year's; the label's construction is undocumented (paid or incurred, the $200 floor, repeated amounts, the cover).

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/australian_vehicle_insurance_2004_2005.md`](../../../../curation/records/australian_vehicle_insurance_2004_2005.md)
- The original source: <https://doi.org/10.1017/CBO9780511755408>
- A copy (R package insuranceData 1.0): <https://cran.r-project.org/package=insuranceData>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/australian_vehicle_insurance_2004_2005/`. To get them:

```text
The data ("Car", car.csv) was first published on the companion website of de Jong and Heller (2008),
http://www.acst.mq.edu.au/GLMsforInsuranceData, which no longer resolves (the Internet Archive was offline on
2026-11-01). We take the copy in the R package insuranceData 1.0 (CRAN, 2014-09-04), data set `dataCar`
(67,856 rows x 11 columns, the counts of the book's Table 1.1), and export it to CSV with pyreadr; in R,
write.csv(dataCar, "dataCar.csv", row.names = FALSE) gives the same values. CASdatasets' `ausprivauto0405`
holds the same rows (exposure, vehicle value, claim count and cost equal on every row) without the area.

mkdir -p local-data-warehouse/australian_vehicle_insurance_2004_2005 && cd local-data-warehouse/australian_vehicle_insurance_2004_2005
wget https://cran.r-project.org/src/contrib/insuranceData_1.0.tar.gz
sha256sum insuranceData_1.0.tar.gz
# dca49e4325d02a0ffe8b65b1026d3594f39572bfcd3463f1ba768d1d22823e73
tar xzf insuranceData_1.0.tar.gz insuranceData/data/dataCar.rda
uvx --from pyreadr==0.5.7 --with pandas==3.0.6 python -c "import pyreadr; pyreadr.read_r('insuranceData/data/dataCar.rda')['dataCar'].to_csv('dataCar.csv', index=False)"
rm -r insuranceData insuranceData_1.0.tar.gz
sha256sum dataCar.csv
# 16966b96a628814c876c0b8684c5c5c744f5a574891b04053de5d4971ed2700f
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/australian_vehicle_insurance_2004_2005   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/australian_vehicle_insurance_2004_2005   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1017/CBO9780511755408 |
| year | 2008 |
| domain | insurance |
| license | GPL-2 |
| data_tags | IID, ForcedIIDFromTemporal |
| reference | dejong2008generalized |
| copy: R package insuranceData 1.0 | Other: https://cran.r-project.org/package=insuranceData; license: GPL-2 |
| rows x columns | 67,856 x 8 |
| task.target | claim_cost_per_year |
| task.problem_type | regression |
| task.metric | normalized_weighted_gini |
| task.sample_weight | exposure |
| task.split_regime | iid |

**Metric**

| field | value |
|---|---|
| name | `normalized_weighted_gini` (custom; takes value; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | WG(y, p) / WG(y, y) over the claim cost per year y and the predicted cost per year p, w = exposure (years observed): rows sorted by descending p, R the cumulative share of exposure, L the cumulative share of claim cost (w*y), WG = sum L_i R_(i-1) - sum L_(i-1) R_i; tied p form one step (the mean over their orderings), so a constant scores 0 |
| reason | No source metric for this claim-cost regression was established: insuranceData and CASdatasets define no task, and the book (Sec. 10.4) selects its claim-amount model by AIC on all rows, with no held-out score; its ROC AUC (Sec. 7.6) scores claim occurrence, a classification, and is no support for this Gini. Pricing actuaries compare tariffs by a Gini of the loss cost per exposure: CAS Monograph 5 (Sec. 7.2.4) sorts the policies by predicted loss cost per exposure and accumulates exposure on the x-axis, and Frees, Meyers and Cummings (2011, JASA 106:1085-1098) order by relativity and accumulate premium. The weighted Gini on the rate is that CAS Gini of the cost per year insured, each policy weighted by its exposure, normalised by the Gini of the perfect order (as Liberty Mutual's Kaggle metric is). The curator chose a Gini for this table on 2026-11-02 (Andrej, 'Use Gini'), then unweighted on each policy's cost, the form Ye et al. (2022, Econometrics 10(2):19) scored this table by (Sec. 2.3, on a holdout third, Sec. 2.2, next to MAE, RMSE, a rebalanced RMSE and the total error; they recommend the Gini with a second measure where possible, Sec. 4.2: context, not one source metric); that form scores the cost of the observed part-year and hid the exposure leak, so the weighted Gini on the rate replaced it (2026-11-06, Lennart). Allstate scored its Claim Prediction Challenge (Kaggle, 2011) by the unweighted Gini on rows of one full vehicle-year each; the weight gives the part-years here (98.1% of the rows) their share of a year. The alternative, the claim frequency with an exposure-weighted Poisson deviance, was not chosen: it drops the claim size the insurer prices, and on the shipped splits the GLMs and a regularised LightGBM tie on it (-0.0003, 4 of 9), while the weighted Gini on the cost per year separates them (+0.016, 8 of 9) and orders the five models as the weighted Tweedie deviance does (2026-11-08, without gender). A constant scores 0, an honest Tweedie GLM 0.133 and an honest Tweedie LightGBM 0.062 (9 shipped splits, fitted with the sample weight, 2026-11-09); 1/exposure alone, which no model may read, 0.204. RMSE follows a few large values: on the cost the largest 46 (0.07% of the policies) hold 43% of the sum of squares and no model family probed beat the mean by more than R^2 0.002 on average; on the rate the 7 policies at 1M dollars or more a year hold 45% of the exposure-weighted sum of squares. The Gini ignores the price level, which pricing sets separately, and the spread of the relativities: any transform that keeps the order of the predictions scores the same. On the 9 shipped splits a Tweedie GLM with its log-relativities doubled keeps 0.133 but is worse than the weighted constant on the exposure-weighted Tweedie deviance (power 1.5) on 9 of 9, and so is the untuned Tweedie LightGBM (0.062). That deviance was not chosen for its resolution: the best honest model, the Tweedie GLM, gains 0.6% of the constant's deviance (0.64 of 105.46, SE 0.26, better on 8 of 9 splits), while the Gini separates the honest models (GLM minus LightGBM +0.071, SE 0.012, 9 of 9). |
| inputs | weight: `exposure` |

**Scoring columns**

Kept in the frame for the metric; do not use them as features. Drop them from the inputs (`feature_columns(container)`), then pass the test rows' values to the scorer (`data_foundry.metrics.scorer(container)(y_test, y_pred, test_idx)`).

| column | role | how the metric uses it | model input |
|---|---|---|---|
| `exposure` | weight | normalized_weighted_gini: years observed (days / 365.25, 1 to 365 days): the share of the policy's one-year term inside the data's observation period, realized and cut short by some claims (write-offs). The claim cost per year's denominator; each row's weight in the metric and in training; never a feature | training weight; never a feature |

The test-row values of `exposure` are for the scorer only: never read them when predicting a test row.

**Training weight**

Fit every model with `exposure` as each row's sample weight (`sample_weight(container)` from `data_foundry.curation_container`), and never use it as a feature. The metric weights the test rows by the same column, so a model fitted without it targets another quantity.

<details>
<summary>Feature types: 3 categorical, 2 ordinal, 0 string, 0 datetime</summary>

- categorical (3): `vehicle_body`, `gender`, `area`
- ordinal (2): `vehicle_age_band (1 < 2 < 3 < 4)`, `driver_age_band (1 < 2 < 3 < 4 < 5 < 6)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@book{dejong2008generalized,
  title = {Generalized Linear Models for Insurance Data},
  author = {de Jong, Piet and Heller, Gillian Z.},
  series = {International Series on Actuarial Science},
  publisher = {Cambridge University Press},
  address = {Cambridge},
  year = {2008},
  doi = {10.1017/CBO9780511755408}
}
```

</details>

## Sample rows

The first 5 of 67,856 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| claim_cost_per_year | vehicle_value | exposure | vehicle_body | vehicle_age_band | gender | area | driver_age_band |
|---|---|---|---|---|---|---|---|
| 0 | 4.45 | 0.0657084 | Station wagon | 1 | F | F | 2 |
| 14583.1 | 1.33 | 0.15332 | Sedan | 3 | M | B | 1 |
| 0 | 0.39 | 0.66256 | Sedan | 4 | M | E | 5 |
| 0 | 1.3 | 0.84052 | Sedan | 3 | F | C | 3 |
| 4503.39 | 1.37 | 0.930869 | Hatchback | 1 | M | A | 1 |

## Curation notes

We start with `dataCar` of the R package insuranceData 1.0, the "Car" data of de Jong and Heller (2008).

- Prediction point: when the policy is priced at underwriting (for example; the source names no use). The rating factors are known then, its claims are not. Every policy is a one-year contract; `exposure`, the share of that year the data observed, is known only at the end of the observation period and is cut short by some claims (the exposure note below), so it is the target's denominator and the weight, never a feature.
- Source: the book's companion website, now offline; the copy in insuranceData matches the book's Table 1.1 (claims by driver age band: 5,742 to 16,189 policies per band, 5,742 in the youngest and 6,547 in the oldest, 4,624 with a claim; Table 1.6, pp. 15-16, gives the same 67,856 policies and 4,624 with claims), and CASdatasets' `ausprivauto0405` agrees with it on every row (2026-11-01). What the book does with this table (read by the curator, 2026-11-02; printed pages): logistic regression for claim occurrence with exposure, the time at risk, in a modified link (Sec. 7.3-7.4, pp. 99-104), compared by ROC AUC, 0.662 with the exposure adjustment against 0.548 without, on the same data with no held-out split (Sec. 7.6, pp. 108-110); a zero-adjusted inverse Gaussian model of the claim amount with its zeros, selected by AIC (Sec. 10.4, pp. 145-148), log links on the raw amount, not a log-transformed target; Tweedie models (Sec. 8.3) and a multiple-claim model (Sec. 10.5) are explained without a fit to this table. The book does not say why some exposures end early, whether the costs are paid or incurred, or why no claim lies below 200.
- Target `claim_cost_per_year` = `claimcst0` / `exposure`, the claim cost per year insured in dollars (MET-14), on the identity scale as the cost target was (CLEAN-16: a rate scored by a Gini keeps the scale the curator chose), with `exposure` as the row weight of the metric and the training weight (`sample_weight`, MET-15) and never a feature (LEAK-41). `claimcst0` ("claim amount (0 if no claim)") leaves the frame as a part of the target, and `_clean` checks that claim_cost_per_year x exposure gives it back. It is 0 for exactly the 63,232 policies without a claim (93.2%). A fit weighted by exposure on this scale estimates E[cost | x] / E[exposure | x], the cost per year insured that breaks even (292.90 dollars a year for the whole portfolio); an unweighted fit estimates the mean of cost / exposure (755.26 dollars a year for the portfolio, 2.6 times as much). Dropped as parts of the target: `clm` (1 exactly where `claimcst0` > 0) and `numclaims` (above 0 on the same rows). `X_OBSTAT_` is one value on every row and is dropped too. The per-contract clause of MET-14 (amended 2026-11-08) does not apply: the data record each one-year contract only inside the extract's window (98.1% part-years, 0.469 of a year per contract on average), so the recorded cost is the window's part of the contract's. A model of the exposure from the rating factors, used as the score, scores 0.050 Gini on the cost per contract (above 0 on 8 of 9; the GLM 0.133) and -0.027 on the cost per year (below 0 on 8 of 9; 9 shipped splits, 2026-11-09).
- Every exposure is positive (one day at least), so the rate is defined on every row and no row goes (USE-7). The rate reaches 5.24 million dollars a year: one claim of 14,343 dollars on a policy observed one day. The 7 policies at 1M dollars or more a year are kept, each with one claim on 1 to 7 days observed: 1 day and 14,343 dollars (5.24M a year), 1 day and 8,605 (3.14M), 2 days and 16,307 (2.98M), 2 days and 13,819 (2.52M), 4 days and 20,891 (1.91M), 4 days and 17,604 (1.61M), 7 days and 25,594 (1.34M); together 1.26% of the claim cost. actuaRE 0.1.5's copy of this table (`dataCar`) builds the same rate (`Y = claimcst0 / exposure`) with the exposure as its weight and removes them (`Y < 1e6`), with the body types of less than 100 years of exposure (67,566 rows left). In the weighted metric and a weighted fit each counts by its cost, not by its rate. Under squared error they would weigh far more: 45% of the exposure-weighted sum of squares of the rate (92% unweighted).
- Anomaly: no claim cost lies below 200, and 705 of the 4,333 single-claim policies cost 200.00 to the cent (695 exactly, the rest float noise of the file); no policy with several claims does, and the two-claim policies start at 400 (10 of 271 at 400.00, one at 400.01), so each claim seems recorded at 200 at least. Kept as recorded, as Andrej's call on fremtpl2 of 2026-10-20 kept that table's fixed IRSA-IDA amounts as point masses: the floor is in the source's data. In the target it is a cost of 200 per claim over the time observed. Other point masses (353.77 for 219 claims, 389.95 for 94, 390 for 55) are kept as well.
- Exposure (LEAK-41, MET-14, MET-15; resolved 2026-11-06): `exposure` (days / 365.25, 1 to 365 days, a full year 0.9993; median 163 days, 1.9% full years, no 366-day row) is mostly the share of each one-year policy that fell inside the extract's observation period, fixed when the policy starts, but some claims cut it short. It is realized, not planned: at a quote it is one year for every policy. In claim occurrence: policies of 0.2 years or less have 145 to 147 more claims than the rate of longer ones predicts; at 7 days or less they claim 0.85 times per policy-year even without the claims of at least 80% of the vehicle's value (0.14-0.17 above 0.2 years); a free log-exposure coefficient is about 0.3 in a Tweedie GLM (0.28 to 0.31 by design), where proportional time gives 1. In size: the 193 claims of at least 80% of the vehicle's value (likely write-offs) have a median exposure of 0.37 against 0.65 for the other claims (Mann-Whitney p < 1e-20). The task uses it as the rate's denominator and each policy's weight, in the metric and in training, never as a feature: a column whose value the outcome can cut after the prediction point is never a model input, whatever it scores (LEAK-41). With the weight, dividing does not inflate short policies: each counts by its time observed. The old metric, the unweighted Gini of each policy's cost over its observed part-year, hid the leak: there exposure as a proportional offset only scored 0.1833 against 0.1824 as a free feature (9 shipped splits, Tweedie LightGBM, paired SE 0.0059), giving the write-offs a counterfactual uncut exposure lifted that Gini from 0.182 to 0.31 (18 of 18 runs), and exposure alone scored 0.168 of the best 0.205, though it is one year at every quote. The exposure study of 2026-11-05 (own 3x3 KFold) scored the claim counts by a Poisson deviance instead: 47% (GLM) to 82% (LightGBM) of a free model's gain over a constant rate is leak, and at a quote (exposure set to one year) the free LightGBM's mean deviance is 0.0068 worse than the offset model's, better on 0 of 9 folds. On the exposure-weighted Gini of the cost per year, a Tweedie GLM that reads the exposure scores 0.238 against 0.125 for an honest GLM, whose quotes see no exposure. The rating factors predict the exposure only weakly (LightGBM R^2 0.06; ROC AUC 0.62 for exposures of 0.2 years or less), so little of it can come back through them. Re-measured on this definition's 9 shipped splits (2026-11-09, with `gender`), every model fitted with the sample weight (LightGBM: learning rate 0.05, 15 leaves, 300 rounds; the GLM on the one-hot factors and the log vehicle value with its square): an honest Tweedie LightGBM scores 0.062 (SD 0.027) against 0 for the weighted constant (above it on 9 of 9), an L2 LightGBM on the identity scale 0.074 and a Tweedie GLM 0.133; with `exposure` added as a feature they score 0.148 (+0.086, SE 0.009), 0.173 (+0.099, SE 0.009) and 0.239 (+0.106, SE 0.011), higher on 9 of 9 splits each (a more regularised LightGBM, learning rate 0.03, 200 policies a leaf at least, rows and columns subsampled, 3 seeds: 0.082 Tweedie and 0.073 L2 honest, +0.109 and +0.113 with it). The weight alone (1/exposure as the prediction) scores 0.204, above every honest model; a model that reads the exposure together with the rating factors scores more (the Tweedie GLM with it, 0.239). Probe 22 (3 splits x 3 seeds, every fit weighted), in both arms: the rating factors predict the exposure at R^2 0.074 (Spearman 0.27, the vehicle value 70% of the gain); the exposure as a feature gains +0.112 (SD 0.04) over an honest L2 fit of 0.069 and +0.085 (SD 0.018) over an honest Tweedie fit of 0.077; in neither arm does a rating factor gain through it above noise (the largest, the driver age band in the Tweedie arm, +0.031 with SD 0.017, is known at the quote and stays). Revisit if a release gives the policy dates or why a policy ended.
- `veh_value` (in $10,000s, insuranceData; CASdatasets says thousands of AUD, which would make the median car worth $1,500, an error of that copy) is 0 for 53 policies, most of them station wagons, buses, trucks or motor caravans of the oldest band, while the next lowest value is 0.18 ($1,800): a vehicle value of $0 is no value, so these are made missing (CLEAN-10, CLEAN-11).
- The body codes are given the labels CASdatasets uses for the same rows (`HBACK` to Hatchback, `STNWG` to Station wagon, ...). The age bands of the vehicle (1 youngest to 4) and the driver (1 youngest to 6) are ordered categories, youngest first, with their codes as levels, since the band limits are published nowhere (CLEAN-14: bands of a quantity; CC 2026-11-08, Lennart). insuranceData names one end only ("1 (youngest), 2, 3, 4"), CASdatasets every level ("youngest cars" to "oldest cars").
- Columns renamed to plain names: `vehicle_value`, `vehicle_body`, `vehicle_age_band`, `driver_age_band`; `gender`, `area` and `exposure` keep theirs, and the target is `claim_cost_per_year`. `gender` is "gender" in insuranceData and the policyholder's in CASdatasets, so it is not called the driver's. `area` is a code A-F that insuranceData leaves undocumented and CASdatasets lacks (the book's Table 1.6, pp. 15-16, says it denotes the area of residence and leaves A-F unexplained; Ye et al. 2022 call it the driver's area of residence). The age band keeps its name: the book's Table 1.1 says "Driver's age category", while its Table 1.6 and CASdatasets call it the policyholder's age.
- `gender` (F 38,603, M 29,253) stays a rating factor. Sex leaves an insurance pricing task when the law of the country the data come from bars it today, as if the ban had always applied, and stays where that law allows it (the Tensions row on rating factors in principles.md, amended 2026-11-09, Andrej; CC below). Australian law allows it: the Sex Discrimination Act 1984 (Cth), s41(1), makes discrimination on the ground of the client's sex in the terms on which an insurance policy is offered lawful when it "is based on actuarial or statistical data from a source on which it is reasonable for the insurer to rely" and "is reasonable having regard to the data", the data to be shown to a client who asks in writing (compilation of 1 November 2025, read 2026-11-09). It carries little (9 shipped splits, every fit weighted, the score with it minus without on the same splits, SE over the splits): a Tweedie GLM 0.133 against 0.130 (+0.004, SE 0.001, higher with it on 7 of 9), the 300-round Tweedie LightGBM -0.004 (SE 0.004, 3 of 9), the L2 LightGBM -0.007 (SE 0.008, 6 of 9), and over 3 seeds a regularised Tweedie LightGBM -0.002 (SE 0.001, 2 of 9; seed SD 0.001) and a regularised L2 LightGBM +0.002 (SE 0.002, 6 of 9): a small gain for the GLM, none for boosting. It was dropped from 2026-11-08 to 2026-11-09 under the family stance (CC of 2026-11-08 below).
- 707 rows share every column with another row (378 extra copies, 0.6%), all without a claim. That is about three times chance: with the exposure shuffled among the no-claim rows, about 122 copies remain (105 to 132 over 20 runs). Among the 1,129 full-year rows without a claim 152 are copies (13.5%), against 0.35% of the no-claim rows of each other day count with 100 rows or more (2.0% at most); that cohort is rich in trucks and panel vans, likely fleet vehicles insured on the same dates. Kept (LEAK-18): on the earlier cost target (2026-11-01), dropping the copies moved the Gini by +0.0045, and 0.8% of the test rows had an exact feature copy in train then (leak probe, first split, with exposure a feature). Without exposure among the features, 34,974 rows (51.5%) share their six rating factors with another policy and 42-43% of the test rows have an exact copy of them in train (every shipped split): coarse rating cells of distinct policies, the portfolio a tariff prices, as in fremtpl2. On the rate, every fit weighted, splits grouped by those six factors score as the shipped ones and splits grouped by the full row with the exposure higher (Tweedie LightGBM 0.062 and 0.078, Tweedie GLM 0.126 and 0.139, against 0.062 and 0.133; 9 splits each, 2026-11-09; the GLM's -0.007 under the cell grouping is inside the splits' SD of 0.017).
- Note: how mature the labels are (Andrej, 2026-11-09): `claimcst0` is the policy's "claim amount" over the observed part of a 2004-05 year, and neither the book nor insuranceData says whether it is paid or incurred, or as of when it was valued (the source bullet). The release gives no claim date, closure date or status, so the share still open at a refit cannot be counted. Both sides of the random split come from one extract of one observation period, so they carry the same maturity.
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): `numclaims`, the number of claims behind each claim cost (4,937 claims on the 4,624 policies with a claim, 291 of them with 2 to 4), dropped above as a part of the target. The insurer holds it for its past policy-years when it fits its tariff, but not for a policy it prices. It would need a training-only role, which the format does not have yet (MET-14, LEAK-41, MET-16), so it stays out for now.
- CC (2026-11-06, Lennart): decision D8 of the exposure study of 2026-11-05: the target is the claim cost per year insured (`claimcst0` / `exposure`, in dollars, identity scale), `exposure` the weight scoring column, the `weight` input of `normalized_weighted_gini` and the task's `sample_weight`, and never a feature (LEAK-41, MET-14, MET-15); the metric stays a context Gini, now weighted on the rate; the 7 rows at 1M dollars or more a year are kept. Supersedes Andrej's call of 2026-11-02 (`exposure` kept as a feature with its note, the LEAK-10 case for time on risk cut short by the outcome) and changes the form of his Gini of the same day (unweighted on the cost, now weighted on the rate). What sets the case apart is a measurement made after the call: the deviance on the claim counts shows the leak the slice Gini hid (47 to 82% of a free model's gain over a constant rate is leak); on the weighted Gini of the cost per year a free GLM scores 0.238 against 0.125 for honest quotes, and on the shipped splits `exposure` as a feature lifts an honest LightGBM from 0.059 to 0.149 (9 of 9). The alternative, the claim frequency with an exposure-weighted deviance, was not chosen.
- CC (2026-11-08, Lennart): the two age bands ship as ordered categories, youngest first ("Ordered categories"): `vehicle_age_band` levels 1 to 4, `driver_age_band` levels 1 to 6, the codes kept as levels since the band limits are unpublished (CLEAN-14). Until then they shipped as integers, which no curator had decided.
- CC (2026-11-08, Lennart): `gender` leaves the features ("Option C: Drop gender, as bemtpl97", then, on the consistency check: "A stance for the family; as if we were to simulate the case in europe always"). Sex leaves the rating factors of every insurance pricing task of this collection, whatever the actor's jurisdiction, as under EU law (Test-Achats), and the Tensions row on rating factors in principles.md says so (amended 2026-11-08). Supersedes Andrej's ship of 2026-11-02, which kept `gender` among the six rating factors. Gender carried little: the Tweedie GLM scores 0.124 with it and 0.119 without (+0.004, SE 0.002, higher with it on 7 of 9 shipped splits), a regularised LightGBM 0.103 either way.
- CC (2026-11-08, Lennart): the target stays the claim cost per year insured, `exposure` its weight, scored by the weighted Gini (on the answer: "Keep the current target, the clause amended"); decision D8 of 2026-11-06 stands. MET-14's per-contract clause is amended in one change with spanish_motor_insurance_2015_2018: a per-contract target needs the data to record each contract to its end, and where an extract window cuts the policies at its edges the recorded amount is the window's, so the rate ships (the target bullet).
- CC (2026-11-09, Andrej): `gender` ships again as a rating factor (on the information audit: "If the EU bans it today, we treat it as if it also has been banned before. For non-banned countries, we use it."). Sex leaves an insurance pricing task when the law of the country the data come from bars it today, as if the ban had always applied, and stays where that law allows it; Australian law allows it (s41 of the Sex Discrimination Act 1984 (Cth), read 2026-11-09), and the Tensions row on rating factors in principles.md is amended so. Supersedes the CC of 2026-11-08 (Lennart) that dropped `gender` under the family stance; Andrej's ship of 2026-11-02, which kept `gender`, holds again on this point.
- Time basis: ForcedIIDFromTemporal: an insurer fits its tariff on past policy-years and prices the next year's policies, but the release has no date and no policy id. It looks like one observation period of about a year (exposure spread over 1-365 days, about 6,300 policies per 30 days at the short end falling to about 4,300 at the long end; 1.9% full years, no 366-day row), so a temporal test needs another year's extract. The exposure is cut at the extract window's edges as well as by some claims, and both sides of the random split share the one window; a temporal split on a dated release would cut it again at each cutoff and must check its training side for periods the cutoff ended (SPLIT-9, LEAK-41). The raw file order is not random (12.2% of adjacent rows share a day count, against 0.3% when the rows are permuted, and the mean exposure per tenth of the file runs from 0.42 to 0.53 against a chance SD of 0.0035; whether the order is time is unknown), but the claim indicator shows no serial dependence (lag-1 correlation 0.005), and training on the earlier quarters of the file to test the next shows no drop (on the rate, every fit weighted: Tweedie LightGBM 0.086 and Tweedie GLM 0.129 on average over the three such splits, against 0.066 and 0.117 for random splits of the same sizes; 2026-11-09). No policy is visibly split into two rows (116 pairs of identical rating factors sum to 365 days, against 105 on average for the sums from 330 to 400 days, 78 to 145) and the hidden-group probe finds no group. Shipped forced on the curator's call (Andrej, 2026-11-02): a forced IID split ships only when no leak is found across the random split, as here (no row shares its outcome across the split, no hidden group, no order dependence); how_much_did_it_rain's `No` named a measured leak. Not taken as stationary (Andrej, 2026-11-18): Insurance prices and claim costs drift, the use is decades after collection, and the file order holds unexplained structure; nothing gives a domain reason to take later policies as interchangeable.

## Splits

Repeated 3-fold cross-validation over the rows: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 67,856 rows (SPLIT-33).

3 repeat(s) x 3 fold(s) with seed 4267; train 45,237 to 45,238 rows, test 22,618 to 22,619 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 45237 | 22619 |
| 0 | 1 | 45237 | 22619 |
| 0 | 2 | 45238 | 22618 |
| 1 | 0 | 45237 | 22619 |
| 1 | 1 | 45237 | 22619 |
| 1 | 2 | 45238 | 22618 |
| 2 | 0 | 45237 | 22619 |
| 2 | 1 | 45237 | 22619 |
| 2 | 2 | 45238 | 22618 |

## Decisions

### 1. The claim costs at 200 are kept as recorded

No claim costs less than 200 and only single-claim policies cost exactly 200, while two-claim policies start at 400: each claim seems recorded at 200 at least. Kept as recorded, as the call on fremtpl2's fixed amounts did (CC 2026-10-20).

| claims | policies | lowest cost | cost of 200 per claim (to the cent) |
|---|---|---|---|
| 1 | 4333 | 200 | 705 |
| 2 | 271 | 400 | 10 |
| 3 | 18 | 1173.27 | 0 |
| 4 | 2 | 2356.41 | 0 |

### 2. The observed share of the year is the weight, not a feature: a write-off seems to end it

Claimants are observed longer than other policies (more time to claim), except those whose claim comes near the vehicle's value: their policy seems to end with the claim. A time on risk the outcome can cut short is never a model input (LEAK-41); it is the rate's denominator and each policy's weight in the metric and in training (MET-15). The Gini of each policy's cost did not show the leak; the deviance on the claim counts and the weighted Gini on the cost per year do (curation notes).

| claim cost / vehicle value | claims | median_exposure |
|---|---|---|
| <10% | 3158 | 0.654 |
| 10-30% | 800 | 0.658 |
| 30-50% | 270 | 0.601 |
| 50-80% | 197 | 0.537 |
| >=80% | 193 | 0.37 |
| no claim | 63232 | 0.427 |

### 3. The 7 costs per year of a million dollars or more are kept

Each is one claim on a policy observed 1 to 7 days, together 1.26% of the claim cost. actuaRE's copy removes them; here they stay, and the weighted metric and a weighted fit count each by its cost, not by its rate.

| days observed | claims | claim cost | cost per year | vehicle body |
|---|---|---|---|---|
| 1 | 1 | 14343.3 | 5238879 | Sedan |
| 1 | 1 | 8605.3 | 3143086 | Sedan |
| 2 | 1 | 16306.8 | 2978033 | Truck |
| 2 | 1 | 13818.6 | 2523627 | Sedan |
| 4 | 1 | 20890.6 | 1907571 | Station wagon |
| 4 | 1 | 17604.3 | 1607494 | Sedan |
| 7 | 1 | 25594.2 | 1335470 | Sedan |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `task_target_value_dominant`: Zero-inflated by nature: the claim cost per year is 0 for exactly the 63,232 policies without a claim (93.2%), the rows where the source's claim indicator is 0; not a cap or a placeholder (claim audit, 2026-11-01).
- `dataset_duplicate_rows`: Distinct policies in coarse rating cells: with exposure out of the features, six rating factors remain and 51.5% of the rows share them with another policy. Grouping the split on the rating cell scores as the shipped split (LightGBM 0.062 against 0.062, GLM 0.126 against 0.133, inside the splits' SD of 0.017; re-run with gender, 2026-11-09).
- `dataset_conflicting_duplicate_rows`: Policies with the same rating factors and different claim costs: claims are rare events of one risk profile, not label noise (the same split audit, 2026-11-09).

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| vehicle_body | category | 0 | 0 | 13 | Sedan, Hatchback, Station wagon, Utility, Truck, Hardtop, Coupe, Panel van, Min… |
| vehicle_age_band | category | 0 | 0 | 4 | 3, 4, 2, 1 |
| gender | category | 0 | 0 | 2 | F, M |
| area | category | 0 | 0 | 6 | C, A, B, D, E, F |
| driver_age_band | category | 0 | 0 | 6 | 4, 3, 2, 5, 6, 1 |
| vehicle_value | float64 | 53 | 0.08 | 985 | 1.36, 1.26, 0.71, 1.3, 1.5, 1.37, 1.74, 1.29, 1.22, 1.31 |
| exposure | float64 | 0 | 0 | 383 | 0.9993, 0.0027, 0.2546, 0.3368, 0.0849, 0.2136, 0.0821, 0.0794, 0.2519, 0.0301 |
| claim_cost_per_year | float64 | 0 | 0 | 4115 | 0.0, 200.137, 354.0123, 204.0503, 521.7857, 390.2171, 212.3547, 284.2412, 274.6… |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 93.19 | 113.057 | 3.67 | 9.74913e+08 | 3.668 | log1p | 95379.9 | 85912.7 | lognormal |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| vehicle_value | 67803 | 1.77841 | 1.20468 | 0.18 | 34.56 |
| exposure | 67856 | 0.468652 | 0.290025 | 0.00273785 | 0.999316 |
| claim_cost_per_year | 67856 | 755.259 | 31223.6 | 0 | 5.23888e+06 |

### Categorical features

<details>
<summary>Show the table (21 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| area | 1 | C | 20540 | 30.27 |
| area | 2 | A | 16312 | 24.04 |
| area | 3 | B | 13341 | 19.66 |
| area | 4 | D | 8173 | 12.04 |
| area | 5 | E | 5912 | 8.71 |
| driver_age_band | 1 | 4 | 16189 | 23.86 |
| driver_age_band | 2 | 3 | 15767 | 23.24 |
| driver_age_band | 3 | 2 | 12875 | 18.97 |
| driver_age_band | 4 | 5 | 10736 | 15.82 |
| driver_age_band | 5 | 6 | 6547 | 9.65 |
| gender | 1 | F | 38603 | 56.89 |
| gender | 2 | M | 29253 | 43.11 |
| vehicle_age_band | 1 | 3 | 20064 | 29.57 |
| vehicle_age_band | 2 | 4 | 18948 | 27.92 |
| vehicle_age_band | 3 | 2 | 16587 | 24.44 |
| vehicle_age_band | 4 | 1 | 12257 | 18.06 |
| vehicle_body | 1 | Sedan | 22233 | 32.76 |
| vehicle_body | 2 | Hatchback | 18915 | 27.88 |
| vehicle_body | 3 | Station wagon | 16261 | 23.96 |
| vehicle_body | 4 | Utility | 4586 | 6.76 |
| vehicle_body | 5 | Truck | 1750 | 2.58 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-aeb5-7927-89e9-02e9ae9c2408 |
| checksum | v2:132aa935c8fe6fca32631c3e4a92a00d8341402fc3ca8d03a533a8504391c47d |
| built_at | 2026-12-14T02:59:29+00:00 |
| path | australian_vehicle_insurance_2004_2005/01a2727d-aeb5-7927-89e9-02e9ae9c2408 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
