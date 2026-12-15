---
report_format: data-foundry-report-v2
unique_name: spanish_motor_insurance_2015_2018
container_format: 2
checksum: v2:b9c5196c0d08c2da2dca55e91bc31ea8177c11ae015b08127fe9b086ee1fabcb
build:
  uuid: 01a27286-4b1b-74c1-8d13-02c344ffc491
  checksum: v2:b9c5196c0d08c2da2dca55e91bc31ea8177c11ae015b08127fe9b086ee1fabcb
  built_at: '2026-12-14T03:08:54+00:00'
  path: spanish_motor_insurance_2015_2018/01a27286-4b1b-74c1-8d13-02c344ffc491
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
  n_rows: 37090
  n_features: 18
  dtypes:
    category: 5
    datetime64[ns]: 1
    float64: 7
    int64: 6
  n_test_dataset_rows: null
task:
  target: log1p_cost_claims_year
  problem_type: regression
  metric: normalized_gini
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: period_start
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: months
  time_gap: 12
  time_gap_unit: months
  reason: 'A new-business price is refit on the policy-years whose claims are known
    and applied to the next contracts:

    5 test windows of one calendar month, December 2017 back to August 2017, newest
    first, each trained on the

    policy-years that had ended by the window''s start, that is those that started
    at least twelve months before

    it (53-73% of the rows; the newest window trains on November 2015 to November
    2016). A year''s claims are

    known only when it ends, hence the 12-month gap (SPLIT-10); July 2017 would train
    on less than half of the

    rows (45%, SPLIT-14). The 5,685 rows that start from December 2016 to July 2017
    fall in every window''s gap

    and are in no split. The test windows hold new contracts, apart from 12 first
    rows of contracts written earlier

    in 2017 or dated after the year''s start (763 to 973 a month, 261 to 371 with
    a claim); the other older

    contracts'' first years in the release start before December 2016 and train only,
    apart from 5 in the gap. TabPFN

    ranks the windows at 0.330, 0.277, 0.275, 0.135 and 0.086 (August to December),
    with no sign of run-off in the

    newest labels; they stay (SPLIT-21). Keeping every customer (design S of the review,
    2026-11-03) leaves the

    windows where they were and about doubles each window''s claims against the earlier
    one-policy design (117 to

    195). On that earlier design one window''s Gini had a bootstrap standard error
    of 0.08 to 0.11, and without the

    gap untuned LightGBM ranked the windows at a mean Gini of 0.141, against 0.116
    with it.


    Five windows, against the 9 an IID split of 37,090 first years would get: with
    one-month windows and the

    twelve-month gap, July 2017 would train on 45.4% of the rows (Andrej, 2026-11-03
    and 2026-11-19).'
  n_train:
    min: 19629
    max: 27043
  n_test:
    min: 763
    max: 973
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    task_target_value_dominant: '65% zeros: policy-years without a claim cost (Andrej,
      2026-11-03: zero-inflated targets are natural for these tasks and a core challenge).'
    splits_dimensions_off_protocol: 'Five windows, against the 9 an IID split of 37,090
      first years would get: with one-month windows and the twelve-month gap, July
      2017 would train on 45.4% of the rows (Andrej, 2026-11-03 and 2026-11-19).'
decisions:
- Only each policy's first year in the release is a task row
- Years that start in 2018 are dropped
- The calendar-year count of policies is replaced by the policies in force at the
  start
---

# spanish_motor_insurance_2015_2018

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log1p_cost_claims_year`, scored with `normalized_gini` on temporal splits by `period_start`. 37,090 rows and 18 features. Source: Other (2023).

Built as `01a27286-4b1b-74c1-8d13-02c344ffc491` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What will a Spanish motor policy cost the insurer in claims in its first year, from the vehicle, the driver and the quoted premium?

**Use case.** A Spanish motor insurer writing a new contract refines its quoted premium: it estimates the first year's claim cost from the rating factors and the quote, to rank the risk and set the premium. The data article names pricing mechanisms for new business among the uses.

**One row.** One policy's first year of cover in the release, at an unnamed Spanish non-life insurer: a new contract written from November 2015 to December 2017, or for an older contract its year renewed, almost all from November 2015 to November 2016 (37,090 policies; cars, vans, motorbikes and farm vehicles).

**Predicted.** The year's claim cost, payments plus reserves, in euros: 0 for 65% of the policies. Shipped as log1p, scored on the amount.

**Known at prediction time.** The vehicle (type, age, power, engine size, value, doors, fuel, size and weight), the driver's age and years licensed, a second driver, rural or urban area, the sales channel, the contract's age, the customer's other policies in force at the start and the year's premium.

**What the test data stands for.** Five monthly windows, August to December 2017, each trained on the policy-years that had ended by the window's start, so the test data stands for the new contracts of a coming month, priced from the claims the insurer already knows in full.

**Our changes to the source.** We keep only each policy's first year in the release (the later yearly rows hold a shrinking remnant of its claims) and replace the insurer's count of the customer's policies over the calendar year by the policies in force at the start. We drop renewals never in force, years starting in 2018 (claims stop then) and the columns read at the policy's end (claim history, lapses, seniority, payment method).

> **Use case fit: approximate (a stand-in with a known gap).** Real new contracts with the insurer's rating factors and premium. But the cover bought, the driver's claims history and the territory are missing; the carry-over of claims between years is undocumented; whether claims are booked across a customer's policies is unknown; 2,055 first years cut short by a lapse count as full; the sample's design is not described. The 2019 vehicle value is kept on purpose.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/spanish_motor_insurance_2015_2018.md`](../../../../curation/records/spanish_motor_insurance_2015_2018.md)
- The original source: <https://doi.org/10.17632/5cxyb5fp4f.2>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/spanish_motor_insurance_2015_2018/`. To get them:

```text
Version 2 of the Mendeley Data record (DOI 10.17632/5cxyb5fp4f.2, published 2024-07-30, CC BY 4.0) holds
three files: the portfolio (semicolon-separated CSV, 105,555 rows x 30 columns), the variable descriptions
and a sample of claims by type. The file links come from the record's API
(https://data.mendeley.com/public-api/datasets/5cxyb5fp4f/files?folder_id=root&version=2), which also gives
each file's SHA-256 (checked on 2026-11-01). Version 1 (10.17632/5cxyb5fp4f.1, 2023-08-10) has the same rows;
it holds "00/01/1900" in 3,416 cells of Distribution_channel, which version 2 sets to 0. A copy sits on
openICPSR (project 193182).

mkdir -p local-data-warehouse/spanish_motor_insurance_2015_2018 && cd local-data-warehouse/spanish_motor_insurance_2015_2018
wget -O "Motor vehicle insurance data.csv" https://data.mendeley.com/public-files/datasets/5cxyb5fp4f/files/e83f1f20-b93e-4971-97a4-5c9a2b7baeef/file_downloaded
wget -O "Descriptive of the variables.xlsx" https://data.mendeley.com/public-files/datasets/5cxyb5fp4f/files/965e3003-666a-4965-a7a2-ec5130ad1ad2/file_downloaded
wget -O "sample type claim.csv" https://data.mendeley.com/public-files/datasets/5cxyb5fp4f/files/f06af09a-39fa-41e2-9ac1-31a70535531e/file_downloaded
sha256sum "Motor vehicle insurance data.csv" "Descriptive of the variables.xlsx" "sample type claim.csv"
# 00061a64e355a7f9bbd06f1bcd3f0846b1f849955119a812acf2bc7781ee293a  Motor vehicle insurance data.csv
# 8b451e1898ca42e7092d4011c8e7071235fdc6e859a4e24070960580df433cc2  Descriptive of the variables.xlsx
# d35d967d66563ea291fd6d450cbfdf52f5118c5e7b3625b7b3a9bfa5a9361c3d  sample type claim.csv
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/spanish_motor_insurance_2015_2018   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/spanish_motor_insurance_2015_2018   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.17632/5cxyb5fp4f.2 |
| year | 2023 |
| domain | insurance |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | seguragisbert2025motor |
| rows x columns | 37,090 x 19 |
| task.target | log1p_cost_claims_year |
| task.problem_type | regression |
| task.metric | normalized_gini |
| task.split_regime | temporal_non_iid |
| task.time_on | period_start |

**Metric**

| field | value |
|---|---|
| name | `normalized_gini` (custom; takes value; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | G(y, p) / G(y, y), G = (sum of the cumulative share of the losses sorted by descending p - (n + 1) / 2) / n (tied p averaged over their orderings, so a constant p scores 0; the Kaggle code takes row order) |
| reason | The data article describes the data and reports no model and no evaluation (European Actuarial Journal 15:241-253, Secs. 1-7, read on the publisher's open-access page), and the Mendeley record defines no task and no metric, so the form is a curation decision (Andrej, 2026-11-09). In insurance pricing, models are compared by the Gini index of an ordered Lorenz curve of losses. The form declared here is the one the insurers' own Kaggle competitions took (Allstate 2011; Liberty Mutual 2014, with weights): the losses ordered by the prediction, each policy weighted 1. The 2022-2024 sibling (spanish_motor_insurance_coverage_level_2022_2024) is scored the same way on the curator's call of 2026-11-02, weighted there by the time on risk. Frees, Meyers and Cummings (2011, JASA 106:1085-1098) order the policies by the ratio of a score to the premium instead, a form weighed and not adopted. Under the declared form the premium alone scores 0.162 (notes). RMSE on the amount follows a few large claims (the largest cost is 260,853, 3.5% of all claim cost in the rows). The Gini ignores the price level, which pricing sets separately. |
| target scale | ships on the `log1p` scale for modelling; scored on the original scale after the inverse of `log1p` |

<details>
<summary>Feature types: 5 categorical, 0 string, 1 datetime</summary>

- categorical (5): `Distribution_channel`, `Type_risk`, `Area`, `Second_driver`, `Type_fuel`
- string (0): none
- datetime (1): `period_start`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{seguragisbert2025motor,
  title = {Dataset of an actual motor vehicle insurance portfolio},
  author = {Segura-Gisbert, Jorge and Lled{\'o}, Josep and Pav{\'i}a, Jose M.},
  journal = {European Actuarial Journal},
  volume = {15},
  pages = {241--253},
  year = {2025},
  doi = {10.1007/s13385-024-00398-0},
  note = {Data: Mendeley Data, version 2, doi:10.17632/5cxyb5fp4f.2; version 1 published 10 August 2023}
}
```

</details>

## Sample rows

The first 5 of 37,090 rows of the final frame (the oldest rows: the frame is sorted by `period_start`); 12 of 19 columns, the target first. Cells are cut at 40 characters.

| log1p_cost_claims_year | period_start | Distribution_channel | Premium | Type_risk | Area | Second_driver | Power | Cylinder_capacity | Value_vehicle | N_doors | Type_fuel |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.34739 | 2015-11-02 00:00:00 | agent | 299.53 | passenger car | rural | no | 100 | 1598 | 17490 | 5 | petrol |
| 0 | 2015-11-02 00:00:00 | agent | 254.83 | passenger car | urban | no | 75 | 1390 | 12070 | 3 | petrol |
| 4.56539 | 2015-11-02 00:00:00 | agent | 334.54 | passenger car | urban | no | 110 | 2688 | 42800 | 2 | petrol |
| 3.99912 | 2015-11-02 00:00:00 | agent | 268.26 | passenger car | rural | no | 155 | 2198 | 30790 | 5 | diesel |
| 0 | 2015-11-02 00:00:00 | agent | 298.64 | passenger car | rural | no | 102 | 1595 | 20230 | 3 | petrol |

## Curation notes

We start with "Motor vehicle insurance data.csv" of Mendeley Data 5cxyb5fp4f, version 2 (Lledó and Pavía; described by Segura-Gisbert, Lledó and Pavía 2025, European Actuarial Journal 15:241-253, read through the publisher's open-access page, CC BY 4.0).

- Prediction point: the start of a policy's year of cover, when the insurer prices it: for a new contract the day it is written, for an older contract its renewal. The vehicle, the driver and the year's premium are known then; the year's claims are not. Sec. 3: "Each row represents an insurance policy that is automatically renewed annually"; the rows of a policy are consecutive years (each starts on the previous row's next renewal).
- Year: version 1 of the Mendeley record was published on 10 August 2023 with the same rows; version 2 (30 July 2024) sets 3,416 cells of Distribution_channel that read "00/01/1900" to 0.
- Years without cover are dropped (USE-7): 5,069 first rows of complete years (12.0%) are an older contract's renewal that never came into force, with `Date_lapse` on the year's start (4,971) or before it (98). Each is its policy's last row, no day of it is at risk, and it holds 14 claims (0.3%). The rule reads the dates, not the label (LEAK-25), as spanish_motor_insurance_coverage_level_2022_2024 drops its years without time at risk.
- Only each policy's first row in the release is kept (37,090 of the 58,990 complete years with cover). The later rows hold almost no new claim: after a year without claims, 0.9% of the next years have one (133 of 14,980), against 33% of the first rows of older contracts and 38% of new contracts; after a year with claims, the count is below the previous year's in 99.9% of the next years (6,911 of 6,920). 96.5% of the later rows' claim cost sits on rows that follow a year with claims, and the previous year's claim count alone ranks the later rows at a normalized Gini of 0.86. So a later row's cost is a shrinking remnant of the first year's claims (likely the same claims still open, with that year's payments and reserves), not the year's new risk; the source does not explain it, and the 2022-2024 release of the same group shows 17.4% after a claim-free year, so the defect is this release's. The first rows behave like a year's claims: for older contracts the claim share stays at 32-35% in every renewal month from November 2015 to November 2016. (USE-5, PROV-13: the authors offer "the pre-cleaned raw data", Sec. 1, which might show the claims by year. A future version could ask them for it and bring back the renewal years and the customers with several policies; for simplicity this version ships the task as built and sends no request; Andrej, 2026-11-03.)
- Years that start in 2018 are dropped (35,815 rows, 11,343 of them first rows): the data "includes claims up to 2018" and "the most recent claims exhibit a run-off with pending developments" (Sec. 3), so a year renewed in 2018 is cut short; the claim share of first rows falls from 28-39% for new contracts written in each month of 2017 to 0.5% for those written in October and November 2018 (LEAK-24, the record's suggested call).
- `Policies_in_force` ("policies held by the insured in the insurance entity during the reference period") is replaced by `other_policies_at_start`, the customer's other policies in the sample with a year of cover running on the row's start (a customer is a birth date and a licence date; no customer id is published): 0 for 34,591 rows, 1 for 2,244, 2 to 6 for 255 (Andrej, 2026-11-03: design S, keeping every first year). The calendar-year count also counts the policies a customer adds later in the year: in the five test windows those customers claim at 48.9% in their first year against 31.4% for customers with one policy, so a count that sees them reads the future (LEAK-10). A first year claims at 36.4% with no other policy running at its start, 21.3% with one and 16.1% with two or more. Note: a policy's claims move with those of the same customer's other policies running at the same time (among 2,493 first rows with such a policy in the sample, 80% claim when that policy claims and 6% when it does not; 1,519 of 1,532 such pairs insure different vehicles), and the release cannot tell claims booked across a customer's policies from customers who claim together (EV-1); a future version could ask the authors (PROV-13). Customers with several policies were first left out (25,665 rows); the count known at the start keeps all 37,090 without a feature from after it.
- Note: the customer's earlier policy-years at the insurer are no feature (CC 2026-11-09 below). At the quote the insurer knows how a returning customer's earlier policies went, but the table gives only `other_policies_at_start`. Under the same customer key (a birth date and a licence date), 442 of the 4,362 test rows (10.1%) have a year of another policy that ended, at its renewal or a lapse, on or before the row's start. They claim in 26.9% of the cases after an earlier claim (182 rows) and 11.5% after claim-free years (260), against 38.0% for the test rows without such a year (3,920); among customers with another policy running at the start the shares are 28.6% (140), 11.3% (177) and 28.0% (254), so the history adds to `other_policies_at_start`. The claim flag reads only the other policies' first years, as a later row holds a remnant of the first year's claims, and a claim booked across a customer's policies would read as history (above). No column ships: the release starts in November 2015 and the gap is 12 months, so the training sides hold such a history in 15, 18, 24, 32 and 44 rows (the windows of August to December 2017), against 72 to 103 test rows per window, too few for a model to learn from (counted on the raw file with this definition's filters, 2026-11-09).
- Target `log1p_cost_claims_year`, log1p of `Cost_claims_year` ("Total cost of claims for the insurance policy during the current year"; Sec. 3: "The Cost_claims_year variable includes both payments and reserves"), the scale a model of a skewed amount is fit on; the metric is computed on the amount (`target_transform="log1p"`, MET-3), as in frempl_french_motor_personal_line and spanish_motor_insurance_coverage_level_2022_2024. No negative amounts; the smallest positive cost is 40.05. 64.6% of the rows cost 0, exactly those with `N_claims_year` 0.
- Why log1p and not the raw amount (MET-3): untuned LightGBM ranks the 5 shipped windows at a mean Gini of 0.116 fit on log1p, about the 0.121 of a Tweedie loss on the amount (the actuarial loss) and above the 0.073 of squared error on the amount. The Gini is computed on the amount either way.
- Only the claim part carries signal (the hurdle check of task_probes.md, 5 shipped windows): a claim is ranked at ROC AUC 0.56 to 0.62, while a severity model on the claimants reaches R^2 -0.12 to -0.04 on log costs and below 0 on the costs, and the true claim indicator times the claimants' mean explains 8% to 19% of the variance of the amount. A hurdle model (claim probability times severity) ranks at a mean Gini of 0.115, the direct log1p model at 0.116.
- Exposure (MET-14, MET-15): no exposure column ships, and the target stays the year's claim cost per contract. Every first year has a planned term of exactly one calendar year, known when it is priced (`Date_next_renewal` falls one calendar year after the year's start in all 37,090 rows), so every contract has the same amount at risk at the prediction point. 2,055 of the 37,090 first years (5.5%; 233 of the 4,362 test rows) are cut short by a lapse inside the year, at a median of half the year, 1,632 of them half-yearly payers who stopped paying. The cut is known only when the policy ends: `Date_lapse` stays out of the features (LEAK-10) and only finds the years without cover. `Premium` is the written annual premium, not prorated (among the cut years it does not move with the share of the year in force, Spearman -0.03, and with the rating factors and the payment method held equal a cut year carries 3.5% more premium, standard error 0.8%, not about half), so no feature set after the quote carries the cut. The features known at the quote predict it through risk selection (ROC AUC 0.71, 0.68 without `Premium`: with the rating factors held equal, half-yearly payers pay about 20% more, and 12.9% of their first years are cut short against 1.7% of annual payers'), which LEAK-41 and USE-6 allow. Per contract the cut years claim like full years (a claim in 35.4% of each, 0.78 claims against 0.81), per year at risk 1.9 times as often (1.53 claims a year against 0.81); the per-contract cost carries the claims of the contracts that lapse, as the annual contract the insurer prices does, so it is scored unweighted, with no weight or offset (exposure study, 2026-11-05). The mean share of the year in force is 0.992 for annual payers and 0.936 for half-yearly payers, so a price per year in force differs from the per-contract one by at most about 6% between the two groups. The target stays per contract under MET-14's per-contract clause, amended for this case (Lennart, 2026-11-08; its wording is settled together with australian_vehicle_insurance_2004_2005's decision on the same clause).
- Dropped as parts of the target: `N_claims_year` (the year's claim count, 0 exactly where the cost is 0).
- Dropped as measured after the prediction point (LEAK-10): `N_claims_history` ("throughout the entire duration of the insurance policy"; it also counts the customer's other policies: for new contracts it exceeds the sum of the policy's rows for 58% of multi-policy customers and 6% of single-policy ones) and `R_Claims_history` (it over the policy's whole years in force), one value for every row of a policy; `Lapse` (the customer's lapses "in the current year of maturity") and `Date_lapse` (the contract's termination date, one value for every row of a policy, used only to find the years without cover); `Max_policies` and `Max_products` (the most policies or products the customer "has ever had", one value for every row of a policy). As published, these columns lift an untuned LightGBM from a normalized Gini of 0.13 to 0.84 (the 5 shipped windows).
- `Seniority` dropped, not rebuilt. It is one value for every row of a policy: for customers with one policy, the years from the contract's start to the policy's last next renewal (to the nearest year for 92% of them), so it counts the years the policy will still run. Subtracting the rows still to come gives the seniority at each row's start, but the rebuild leaks where the rule fails: among new contracts of single-policy customers, the 442 rows the rebuild puts at 1 instead of 0 have a claim in 65%, against 32% for the 8,344 at 0. The contract's age at the year's start (`contract_years`) stays.
- `Payment` dropped (LEAK-10): the "Last payment method of the reference policy" (variable sheet), one value for every row of a policy, so it may be read after the year, and it shows a pattern that cannot be traced: among policies that renewed, 40% of the first years with a claim are paid half-yearly, against 26% of those without one (a switch after a claim, or half-yearly payers without a claim lapsing more often). That dropping it changes no score is no reason to keep a late value (zillow_prize, melbourne_housing_market).
- The dates become ages at the year's start, in completed years by the calendar (a renewal on the contract's anniversary counts the full year): `driver_age` (from `Date_birth`), `years_licensed` (from `Date_driving_licence`), `contract_years` (from `Date_start_contract`) and `vehicle_age` (the year's calendar year minus `Year_matriculation`). `Date_last_renewal` is the time column `period_start`. `Date_next_renewal` (one year later), `ID` (the "combination of policyholder and product", in the data article's words; one row per policy now) and the raw dates are dropped.
- Impossible values made missing (CLEAN-11): a driving licence dated after the year's start (22 rows, their `years_licensed`) and a contract dated after it (26 rows, their `contract_years`; 14 of them start in 2017). Those 14 and 14 first rows in the release of contracts written 2 to 6 months earlier in 2017 are the 28 first rows from December 2016 on that are not new contracts; the 12 of them in the test windows (3 dated after the start, 9 written earlier) stay, each the year priced at its start.
- A block without vehicle data (CLEAN-10): 30 rows (29 motorbikes, 1 farm vehicle) have a power of 0 horsepower and no fuel type; the power is made missing and the fuel stays missing.
- The codes get the labels of the variable sheet: `Distribution_channel` (agent, broker), `Type_risk` (motorbike, van, passenger car, agricultural vehicle), `Area` (rural, urban; urban is over 30,000 inhabitants), `Second_driver` (no, yes) and `Type_fuel` (petrol, diesel); all categorical. `Length` is missing for every motorbike, 135 of the 139 farm vehicles, 180 cars and 62 vans; it stays missing. `N_doors` is 0 for motorbikes, as recorded.
- Note: `Premium`, the year's net premium (Sec. 3: "after deducting taxes but including both internal (administrative) and external (commercial) expenses"), is kept: the insurer's own price, set when the year starts (USE-6), and the natural core of the task, not a lookup (TP-4). The premium alone ranks the 5 windows at a mean Gini of 0.162; TabPFN (default settings, on a GPU) reaches 0.221 and beats it in all 5 windows (0.330, 0.277, 0.275, 0.135, 0.086 against 0.177, 0.244, 0.258, 0.076, 0.054, August to December 2017), untuned LightGBM 0.146. Within customers with one policy the premium still leads (0.234 against 0.162 for TabPFN): a model's gain comes from ranking customers by their other policies at the start. Shipped on the curator's call, to re-check `Trivial` on the first benchmark run (Andrej, 2026-11-03). It does not follow the year's claims: after a claim-free year the median change of the premium to the next year is +0.5% whether or not the new year has a claim, against +2.0% after a year with claims (all rows of the release).
- Potential leak, kept on purpose: `Value_vehicle` is the "Market value of the vehicle on 31/12/2019" (variable sheet), a valuation after every year in the data. It is a property of the vehicle, the same in every row of a policy, and not of the policy's claims: the vehicle's type, age, power, engine size, doors, fuel, size and weight explain 97% of the log value, and the rest does not rank the policies with a claim (ROC AUC 0.497; 0.492 for a cost over 2,000), so it does not move with the claims. Without it, untuned LightGBM ranks the 5 windows at 0.140, against 0.116 with it, inside one window's noise. We assume that a vehicle's value changes in proportion between the year's start and the valuation date, so the 2019 value ranks the vehicles as their value at the time would (Andrej, 2026-11-03). Revisit if the source gives the value at each renewal.
- Note: two rows are identical in every column (two policies, claim-free, written in February 2016, training side only): distinct policies (a fleet of identical vehicles, or two policies of one holder), kept (LEAK-18).
- Anomaly: 1,726 positive costs (8.8% of all positive costs in the release, 258 of the 264 at this amount in the claim-type sample are "negligence") are exactly 882, and 91 are 1,764: a flat amount, as the CICOS agreement between Spanish insurers sets (spanish_motor_insurance_coverage_level_2022_2024 has 882 in 2022). Kept as recorded.
- Anomaly: 77 of the 139 farm vehicles share one of four combinations of engine size, weight and value (27, 22, 15 and 13 rows), each across vehicles registered from 1978 to 1998 or later, and every farm vehicle has 0 doors: fill values, not measurements (CLEAN-10). Kept as recorded; farm vehicles are 0.5% of the rows.
- Anomaly: the claim share of new contracts' first years is 34-43% for those written from November 2015 to March 2016 and 24-34% for those of 2017, complete years both; a claim from the latest months may still be unreported (Sec. 3, run-off). Kept; the time column stays a feature.
- Note: the sample's design is not described ("A sample dataset has been created from a Spanish insurance company specialized in non-life insurance", Sec. 3), and claims include travel assistance and complaints (the claim-type sample: travel assistance 56% of 7,366 typed claims), which fits a claim share near a third.
- Note: how mature the labels are (Andrej, 2026-11-09): `Cost_claims_year` is incurred, "both payments and reserves", as of an undated extract that "includes claims up to 2018", where "the most recent claims exhibit a run-off with pending developments" (Sec. 3). No claim date, closure date or status is published, so the share still open at a window's start cannot be counted. The sides differ: the test years end in August to December 2018, at the release's edge, the training years by November 2017, so the test labels are the less developed (the claim-share anomaly above), though the scores show no run-off (splits_comment).
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): `N_claims_year`, the claim count behind each year's cost; `Lapse` and `Date_lapse`, which locate the 2,055 first years cut short by a lapse inside the year; and the claim types of the claim-type sample (`sample type claim.csv`, 7,366 typed claims, not joined). The insurer holds them for the policy-years it has closed when it fits, but not for a contract it prices. They would need a training-only role, which the format does not have yet (MET-14, LEAK-41, MET-16), so they stay out for now.
- CC (2026-11-06, Lennart): the exposure question resolved. The task stays per contract under the exposure rules adopted this day (MET-14's per-contract clause, MET-15): the decision prices a contract of one calendar year, known at the quote, and the premium is the written annual premium, so no feature set after the quote carries the cut, while the quote-time factors predict it through risk selection; no weight and no offset. The count of first years cut short by a lapse is 2,055 of 37,090 (1,632 of them half-yearly payers who stopped paying), not the 1,236 that `fit_reason` gave: that was the count of the one-policy design (25,665 rows), left in the text when design S kept every first year (Andrej, 2026-11-03). It confirms the per-contract target (Andrej, 2026-11-03); what keeps it per contract is the constant planned term, unlike fremtpl2 and bemtpl97, whose periods are realized lengths with no planned term.
- CC (2026-11-09, Andrej): C ("Option C: A, with the gap measured in the notes"): no column for the customer's earlier policy-years at the insurer; the note after `other_policies_at_start` measures the gap. The history is known at the quote, but the training sides hold it in 15 to 44 rows per window.
- CC (2026-11-09, Andrej): a curation decision on the metric (A, "We keep A because it was how the Kaggle competition looked like. But note this decision as a curation decision."): the Gini of the losses ordered by the prediction stays, each policy weighted 1, not the Gini against the premium (`ordered_lorenz_gini`). The source is a data article with no task and no metric, so the ground is the form of the insurers' Kaggle competitions (Allstate 2011, Liberty Mutual 2014) and the 2022-2024 sibling's call of 2026-11-02 (MET-11, a context metric names its basis); the use case now reads "to rank the risk and set the premium", as the sibling's, which is what this form scores (MET-1). Held as provisional until the metric decisions of wisconsin_local_government_property_insurance_fund and the sibling were taken; both were settled on 2026-11-09 with their metrics kept, so it stands.

## Splits

Expanding-window temporal splits: 5 test window(s) of 1 month, walking back from the newest data, newest first; train is all earlier data up to a gap of 12 months. The test windows by `period_start`, as listed: 2017-12-01 to 2017-12-31 (973 test, 27,043 train rows); 2017-11-01 to 2017-11-30 (922 test, 26,221 train rows); 2017-10-01 to 2017-10-31 (938 test, 23,882 train rows); 2017-09-01 to 2017-09-30 (763 test, 21,673 train rows); 2017-08-01 to 2017-08-31 (766 test, 19,629 train rows).

A new-business price is refit on the policy-years whose claims are known and applied to the next contracts:
5 test windows of one calendar month, December 2017 back to August 2017, newest first, each trained on the
policy-years that had ended by the window's start, that is those that started at least twelve months before
it (53-73% of the rows; the newest window trains on November 2015 to November 2016). A year's claims are
known only when it ends, hence the 12-month gap (SPLIT-10); July 2017 would train on less than half of the
rows (45%, SPLIT-14). The 5,685 rows that start from December 2016 to July 2017 fall in every window's gap
and are in no split. The test windows hold new contracts, apart from 12 first rows of contracts written earlier
in 2017 or dated after the year's start (763 to 973 a month, 261 to 371 with a claim); the other older
contracts' first years in the release start before December 2016 and train only, apart from 5 in the gap. TabPFN
ranks the windows at 0.330, 0.277, 0.275, 0.135 and 0.086 (August to December), with no sign of run-off in the
newest labels; they stay (SPLIT-21). Keeping every customer (design S of the review, 2026-11-03) leaves the
windows where they were and about doubles each window's claims against the earlier one-policy design (117 to
195). On that earlier design one window's Gini had a bootstrap standard error of 0.08 to 0.11, and without the
gap untuned LightGBM ranked the windows at a mean Gini of 0.141, against 0.116 with it.

Five windows, against the 9 an IID split of 37,090 first years would get: with one-month windows and the
twelve-month gap, July 2017 would train on 45.4% of the rows (Andrej, 2026-11-03 and 2026-11-19).

5 repeat(s) x 1 fold(s) with seed 4267; train 19,629 to 27,043 rows, test 763 to 973 rows. Prediction horizon: 1 months. Gap between train and test: 12 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 27043 | 973 | 2015-11-02 00:00:00 | 2016-11-30 00:00:00 | 2017-12-01 00:00:00 | 2017-12-31 00:00:00 |
| 1 | 0 | 26221 | 922 | 2015-11-02 00:00:00 | 2016-10-31 00:00:00 | 2017-11-01 00:00:00 | 2017-11-30 00:00:00 |
| 2 | 0 | 23882 | 938 | 2015-11-02 00:00:00 | 2016-09-30 00:00:00 | 2017-10-01 00:00:00 | 2017-10-31 00:00:00 |
| 3 | 0 | 21673 | 763 | 2015-11-02 00:00:00 | 2016-08-31 00:00:00 | 2017-09-01 00:00:00 | 2017-09-30 00:00:00 |
| 4 | 0 | 19629 | 766 | 2015-11-02 00:00:00 | 2016-07-31 00:00:00 | 2017-08-01 00:00:00 | 2017-08-31 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows spanish_motor_insurance_2015_2018`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2017 | 973 | 0.729 | mean 2.19, median 0, p10 0, p90 6.594 | mean 2.06, median 0, p10 0, p90 6.783 | 5.875 | contract_years (5.88), vehicle_age (0.08), Value_vehicle (0.07) | 1: other_policies_at_start | 0 |
| 1 | Nov 2017 | 922 | 0.707 | mean 2.085, median 0, p10 0, p90 6.588 | mean 2.043, median 0, p10 0, p90 6.783 | 6.117 | contract_years (6.12), vehicle_age (0.11), Value_vehicle (0.06) | 1: other_policies_at_start | 0 |
| 2 | Oct 2017 | 938 | 0.644 | mean 1.99, median 0, p10 0, p90 6.581 | mean 2.057, median 0, p10 0, p90 6.783 | 6.049 | contract_years (6.05), vehicle_age (0.10), Premium (0.05) | 1: other_policies_at_start | 0 |
| 3 | Sep 2017 | 763 | 0.584 | mean 1.993, median 0, p10 0, p90 6.704 | mean 2.05, median 0, p10 0, p90 6.783 | 6.06 | contract_years (6.06), vehicle_age (0.09), years_licensed (0.07) | 1: other_policies_at_start | 0 |
| 4 | Aug 2017 | 766 | 0.529 | mean 2.077, median 0, p10 0, p90 6.783 | mean 2.064, median 0, p10 0, p90 6.783 | 6.056 | contract_years (6.06), vehicle_age (0.11), Value_vehicle (0.05) | 1: other_policies_at_start | 0 |

## Decisions

### 1. Only each policy's first year in the release is a task row

Among the later rows of complete years, a year after a claim-free year almost never has a claim, and a year after one with claims has fewer claims than it in 99.9% of the rows: the later rows hold a remnant of the first year's claims. Rows: the later rows with a complete year and cover.

| previous year's claims (5 = 5 or more) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 14847 | 73 | 34 | 14 | 9 | 3 |
| 1 | 2737 | 5 | 3 | 1 | 0 | 0 |
| 2 | 833 | 876 | 0 | 0 | 0 | 0 |
| 3 | 262 | 320 | 481 | 0 | 0 | 0 |
| 4 | 68 | 103 | 179 | 192 | 0 | 0 |
| 5 | 41 | 57 | 152 | 194 | 196 | 220 |

### 2. Years that start in 2018 are dropped

Claims stop at the end of 2018, so the claim share falls for years that start in 2018; it also shows the gap between a policy's first row and its later rows in every quarter. Rows with cover.

| year starts in | first row, new contract | first row, older contract | later row |
|---|---|---|---|
| 2015Q4 | 0.42 | 0.334 | nan |
| 2016Q1 | 0.433 | 0.332 | nan |
| 2016Q2 | 0.402 | 0.335 | nan |
| 2016Q3 | 0.398 | 0.332 | nan |
| 2016Q4 | 0.393 | 0.325 | 0.153 |
| 2017Q1 | 0.364 | 0 | 0.152 |
| 2017Q2 | 0.317 | 0.222 | 0.148 |
| 2017Q3 | 0.34 | 0.25 | 0.135 |
| 2017Q4 | 0.364 | 0.5 | 0.128 |
| 2018Q1 | 0.317 | 0.281 | 0.121 |
| 2018Q2 | 0.241 | 0.1 | 0.08 |
| 2018Q3 | 0.118 | 0 | 0.04 |
| 2018Q4 | 0.005 | 0 | 0.01 |

### 3. The calendar-year count of policies is replaced by the policies in force at the start

The claims per row grow with the customer's policies in force over the calendar year while the cost per claimant stays flat; that count also sees the policies added later in the year, after a claim among them. The task keeps every first year and gives the customer's other policies in force at the row's start. Rows: the first rows of complete years with cover.

| policies in force (5 = 5 or more) | rows | share_with_a_claim | claims_per_row | cost_per_claimant |
|---|---|---|---|---|
| 1 | 25665 | 0.328 | 0.644 | 879.864 |
| 2 | 7846 | 0.387 | 0.951 | 908.068 |
| 3 | 2299 | 0.433 | 1.281 | 787.979 |
| 4 | 795 | 0.458 | 1.764 | 839.95 |
| 5 | 485 | 0.606 | 3.148 | 728.554 |

## Bundle checks

0 error(s), 0 warning(s), 4 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 2 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 1 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_rows_unused`: 5,685 row(s) (15.3%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `other_policies_at_start` (r0f0 4.75% of the train rows other than 0.0, 12.54% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `task_target_value_dominant`: 65% zeros: policy-years without a claim cost (Andrej, 2026-11-03: zero-inflated targets are natural for these tasks and a core challenge).
- `splits_dimensions_off_protocol`: Five windows, against the 9 an IID split of 37,090 first years would get: with one-month windows and the twelve-month gap, July 2017 would train on 45.4% of the rows (Andrej, 2026-11-03 and 2026-11-19).

## Data checks

### Feature summary

<details>
<summary>Show the table (19 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Type_fuel | category | 601 | 1.62 | 2 | diesel, petrol |
| Distribution_channel | category | 0 | 0 | 2 | agent, broker |
| Type_risk | category | 0 | 0 | 4 | passenger car, van, motorbike, agricultural vehicle |
| Area | category | 0 | 0 | 2 | rural, urban |
| Second_driver | category | 0 | 0 | 2 | no, yes |
| period_start | datetime64\[ns\] | 0 | 0 | 789 | 2016-07-01 00:00:00, 2016-10-01 00:00:00, 2016-03-01 00:00:00, 2016-04-01 00:00… |
| Length | float64 | 3581 | 9.65 | 1043 | 3.953, 4.315, 4.276, 3.822, 4.11, 4.03, 3.916, 3.85, 4.174, 3.995 |
| Power | float64 | 601 | 1.62 | 247 | 90.0, 110.0, 75.0, 100.0, 105.0, 60.0, 115.0, 70.0, 140.0, 120.0 |
| contract_years | float64 | 26 | 0.07 | 36 | 0.0, 1.0, 2.0, 3.0, 4.0, 6.0, 5.0, 7.0, 8.0, 9.0 |
| years_licensed | float64 | 22 | 0.06 | 60 | 10.0, 9.0, 11.0, 12.0, 15.0, 13.0, 8.0, 16.0, 26.0, 18.0 |
| Premium | float64 | 0 | 0 | 23253 | 43.93, 101.7, 75.25, 100.28, 101.69, 117.68, 121.92, 108.14, 109.96, 115.47 |
| Value_vehicle | float64 | 0 | 0 | 7883 | 18943.0, 28451.91, 19100.0, 12500.0, 11910.0, 20670.0, 42920.0, 20300.0, 12450.… |
| log1p_cost_claims_year | float64 | 0 | 0 | 8634 | 0.0, 6.7833, 3.9693, 3.972, 3.9308, 3.9336, 4.2211, 4.2232, 4.1793, 7.4759 |
| Cylinder_capacity | int64 | 0 | 0 | 682 | 1896, 1560, 1997, 1598, 1461, 1870, 1390, 1753, 1995, 49 |
| N_doors | int64 | 0 | 0 | 6 | 5, 3, 4, 0, 2, 6 |
| Weight | int64 | 0 | 0 | 1418 | 1205, 1320, 1290, 1165, 1250, 1090, 1200, 1300, 1155, 1430 |
| other_policies_at_start | int64 | 0 | 0 | 7 | 0, 1, 2, 3, 4, 6, 5 |
| driver_age | int64 | 0 | 0 | 62 | 39, 37, 48, 40, 38, 49, 45, 36, 43, 46 |
| vehicle_age | int64 | 0 | 0 | 65 | 11, 12, 10, 13, 9, 14, 15, 16, 8, 17 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 64.62 | 0.845 | 0.66 | 8.213 | 0.833 | log1p | 92577.4 | 62774.6 | lognormal |

### Numeric features

<details>
<summary>Show the table (13 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Premium | 37090 | 313.267 | 141.186 | 40.14 | 2797.51 |
| Power | 36489 | 94.4703 | 35.3709 | 4 | 560 |
| Cylinder_capacity | 37090 | 1624.58 | 601.355 | 49 | 6788 |
| Value_vehicle | 37090 | 18437.5 | 9198.76 | 270.46 | 220676 |
| N_doors | 37090 | 4.07172 | 1.50333 | 0 | 6 |
| Length | 33509 | 4.25434 | 0.395847 | 2.47 | 8.218 |
| Weight | 37090 | 1193.48 | 454.419 | 43 | 7300 |
| other_policies_at_start | 37090 | 0.0760582 | 0.305452 | 0 | 6 |
| contract_years | 37064 | 2.19315 | 3.6405 | 0 | 36 |
| driver_age | 37090 | 46.0066 | 12.7678 | 18 | 95 |
| years_licensed | 37068 | 23.4551 | 12.3761 | 0 | 61 |
| vehicle_age | 37090 | 11.5023 | 6.70672 | 0 | 67 |
| log1p_cost_claims_year | 37090 | 2.04131 | 2.86579 | 0 | 12.4717 |

</details>

### Categorical features

<details>
<summary>Show the table (18 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Area | 1 | rural | 26765 | 72.16 |
| Area | 2 | urban | 10325 | 27.84 |
| Distribution_channel | 1 | agent | 20016 | 53.97 |
| Distribution_channel | 2 | broker | 17074 | 46.03 |
| Second_driver | 1 | no | 32510 | 87.65 |
| Second_driver | 2 | yes | 4580 | 12.35 |
| Type_fuel | 1 | diesel | 22963 | 61.91 |
| Type_fuel | 2 | petrol | 13526 | 36.47 |
| Type_fuel | 3 | &lt;NA> | 601 | 1.62 |
| Type_risk | 1 | passenger car | 29150 | 78.59 |
| Type_risk | 2 | van | 4723 | 12.73 |
| Type_risk | 3 | motorbike | 2927 | 7.89 |
| Type_risk | 4 | agricultural vehicle | 290 | 0.78 |
| period_start | 1 | 2016-07-01 00:00:00 | 324 | 0.87 |
| period_start | 2 | 2016-10-01 00:00:00 | 275 | 0.74 |
| period_start | 3 | 2016-03-01 00:00:00 | 268 | 0.72 |
| period_start | 4 | 2016-04-01 00:00:00 | 268 | 0.72 |
| period_start | 5 | 2016-08-01 00:00:00 | 258 | 0.7 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27286-4b1b-74c1-8d13-02c344ffc491 |
| checksum | v2:b9c5196c0d08c2da2dca55e91bc31ea8177c11ae015b08127fe9b086ee1fabcb |
| built_at | 2026-12-14T03:08:54+00:00 |
| path | spanish_motor_insurance_2015_2018/01a27286-4b1b-74c1-8d13-02c344ffc491 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
