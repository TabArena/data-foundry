---
report_format: data-foundry-report-v2
unique_name: pricing_game_2017_french_mtpl
container_format: 2
checksum: v2:ccf49aab0d5c9368bb73bf6a9e1667e5db731a11d98b28ac7d532edd8cc145a0
build:
  uuid: 01a27289-b3a7-7fe3-a596-35971019f95b
  checksum: v2:ccf49aab0d5c9368bb73bf6a9e1667e5db731a11d98b28ac7d532edd8cc145a0
  built_at: '2026-12-14T03:12:38+00:00'
  path: pricing_game_2017_french_mtpl/01a27289-b3a7-7fe3-a596-35971019f95b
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
  n_rows: 100000
  n_features: 27
  dtypes:
    category: 11
    float64: 8
    int64: 9
    string: 1
  n_test_dataset_rows: null
task:
  target: claim_amount
  problem_type: regression
  metric: mean_tweedie_deviance
  metric_origin: stand_in
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: id_client
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: all_rows
    n_groups: 91488
    test_groups_per_fold:
      min: 30496
      max: 30496
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Default splits, grouped by client (id_client): all policies of a client
    stay on one side, since a client''s other

    vehicles'' claims of the same year are not known when its premiums are set. Grouped
    and random folds score alike

    for untuned LightGBM with a Tweedie loss (Gini 0.258 against 0.262, 9 splits each).
    An untuned random forest

    (100 trees, leaves of at least 50 rows, a third of the features per split) scores
    0.276 on grouped and 0.324 on

    random folds (3 splits each, unpaired), but on the same random folds, removing
    the test clients'' other vehicles

    from its training rows, against removing as many other multi-vehicle rows, changes
    its Gini by -0.002 +- 0.003

    (6 splits), so the gap is not shown to come from a client''s other vehicles. The
    task is temporal by its use

    case, since the game''s players fit a tariff on Year 0 and priced Year 1 knowing
    each policy''s Year-0 claims, but

    CASdatasets holds the claims of Year 0 only, so held-out clients of the same year
    stand in for next year''s

    policies (ForcedGroupedFromTemporal; see the time basis). Its cost, measured on
    the AIcrowd copy of the portfolio (Gini,

    LightGBM Tweedie): 0.268 for this design, 0.277 for next year''s held-out policies
    and 0.305 for next year with

    the policy''s own past claims; the stand-in underrates the real task, it does
    not flatter it. Training on the

    test year gives every model, the constant included, that year''s claim level,
    which a tariff would forecast; on

    the AIcrowd copy the level drifts by 0% to 6% a year (mean cost per policy 119.3,
    119.0, 112.3 and 106.2 EUR in

    years 1 to 4; the organisers may have built the later years, so the drift may
    be theirs). A later claim year

    adds the claim history and should be recovered; AIcrowd''s later claim years,
    on noised features behind an

    account, give two windows only. Shipped forced on the curator''s call (Andrej,
    2026-11-02: "Forced group splits

    should be fine"). The leak test across the split finds none (untuned LightGBM,
    9 splits, Gini 0.223): no

    exact or near copies; the training side''s mean target of a test row''s household
    or vehicle proxy, department

    or commune of the same year changes the Gini by -0.005 to +0.003 (sd 0.004 to
    0.010), and removing the

    training rows of the test rows'' communes, against as many random rows, by +0.008
    +- 0.029.'
  n_train:
    min: 66631
    max: 66693
  n_test:
    min: 33307
    max: 33369
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - groups_not_clustered
  accepted:
    task_target_value_dominant: 'Zero-inflated by nature: the claim total is 0 for
      88.9% of the policies, those with no claim in the year (87.3%) or whose claims
      net to 0 or less after legal recourse (1.6%, negative totals set to 0); not
      a cap or a placeholder.'
decisions:
- Negative policy totals are set to 0
- Placeholder and impossible values are made missing
---

# pricing_game_2017_french_mtpl

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `claim_amount`, scored with `mean_tweedie_deviance` on grouped splits by `id_client`. 100,000 rows and 27 features. Source: Other (2017).

Built as `01a27289-b3a7-7fe3-a596-35971019f95b` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What will a French car insurance policy cost in claims over the year, from the policy, driver and vehicle factors known when its premium is set?

**Use case.** A motor insurer pricing its policies for the year: when the premium is set, it estimates each policy's claim cost to rank the risks and set the price. The 2017 actuarial pricing game posed this task: players priced 100,000 policies and competed for the clients in simulated markets.

**One row.** One car policy of an unnamed French insurer in Year 0 of the 2017 pricing game: one vehicle of a client, covered for the year (100,000 policies of 91,488 clients; the calendar year is not given, about 2010-11 by the vehicles on sale, an estimate).

**Predicted.** The total of the policy's claims in the year, in euros, over every guarantee of its cover (liability only for the Mini cover): 0 for 88.9% of the policies, those without a claim or whose claims net to 0 or less after legal recourse.

**Known at prediction time.** The bonus-malus, cover level, policy age and time since its last change, payment frequency, pay-as-you-drive and use, the commune and its department, both drivers' age and years of licence, the vehicle's age, engine, power, fuel, make, model, years on sale, top speed, type, value and weight, and how many vehicles the client insures. The drivers' sex is left out, as EU insurers may no longer price on it.

**What the test data stands for.** All policies of a client stay on one side, so the test data stands for clients whose claims of the year are not known; pricing the next year from this one, as the game did, needs a second claim year.

**Our changes to the source.** We summed each policy's claims, set the 1,116 negative totals (legal recourse) to 0, made placeholder and impossible values missing (a licence of 111 years or taken before 16, a weight of 0 or 7,901 kg, the zeros of an absent second driver), joined make and model, added the client's vehicle count and the commune's department, kept the commune as text, and dropped the identifiers and the drivers' sex.

> **Use case fit: approximate (a stand-in with a known gap).** The features are the rating factors known when a premium is set, and the target is the policy's own claims. But the game priced the next year knowing each policy's claims of this one, and only one claim year is published, so held-out clients of the same year stand in; the insurer and how the policies were chosen are not stated.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/pricing_game_2017_french_mtpl.md`](../../../../curation/records/pricing_game_2017_french_mtpl.md)
- The original source: <https://actinfo.hypotheses.org/86>
- A copy (R package CASdatasets): <https://dutangc.github.io/CASdatasets/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/pricing_game_2017_french_mtpl/`. To get them:

```text
The third actuarial pricing game (Arthur Charpentier with the ACTINFO chair and the Institut des Actuaires,
announced on https://actinfo.hypotheses.org/86 on 10 January 2017) gave its players the Year-0 underwriting
file PG_2017_YEAR0.csv and claims file PG_2017_CLAIMS_YEAR0.csv in http://freakonometrics.free.fr/PG3/toolbox.zip,
which is gone (404 on 2026-11-01, not in the Wayback Machine). The rules are archived:
http://web.archive.org/web/20190919092227/http://freakonometrics.free.fr/PG3/3rdPricingGame.pdf.
The R package CASdatasets (Dutang and Charpentier; DOI 10.57745/P0KHAG) holds the two files as pg17trainpol
and pg17trainclaim (man/pricingame.Rd). We take them from the package's GitHub repository at the commit of
2026-06-10 (227fb56, master on 2026-11-01; the files date from 2024-05-27) and export them to CSV with
pyreadr; in R, write.csv(pg17trainpol, "pg17trainpol.csv", row.names = FALSE) gives the same values.

mkdir -p local-data-warehouse/pricing_game_2017_french_mtpl/rda && cd local-data-warehouse/pricing_game_2017_french_mtpl
for f in pg17trainpol pg17trainclaim; do wget -P rda https://raw.githubusercontent.com/dutangc/CASdatasets/227fb56b8734bdb7c0327a41180e01d2ddaeaf26/data/$f.rda; done
sha256sum rda/pg17train*.rda
# 2eba91dc2243339e5e8fe1c20e36c76d0c8a9c169bb49ce8e4e7ef77c48e492a  rda/pg17trainclaim.rda
# 7b0010b021215cf48cdeeccf1f10d44d2d9f9e4f5b60b28d3704cbf1af373a7b  rda/pg17trainpol.rda
uvx --from pyreadr==0.5.7 --with pandas==3.0.6 python -c "import pyreadr; [pyreadr.read_r(f'rda/{n}.rda')[n].to_csv(f'{n}.csv', index=False) for n in ('pg17trainpol', 'pg17trainclaim')]"
sha256sum pg17train*.csv
# 7597871a99636332cd02bd7d1d4104ce89b9f9dff07cc32fafe2358dd3bf6c8b  pg17trainclaim.csv
# 6029c702700f45e803e5c9a3cdd299e59084868e45f329268d3793a295427de5  pg17trainpol.csv
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/pricing_game_2017_french_mtpl   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/pricing_game_2017_french_mtpl   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://actinfo.hypotheses.org/86 |
| year | 2017 |
| domain | insurance |
| license | GPL (>= 2) |
| data_tags | Non-IID, Grouped, Spatial, ForcedGroupedFromTemporal |
| reference | Charpentier2017PricingGame |
| copy: R package CASdatasets | Other: https://dutangc.github.io/CASdatasets/; license: GPL (>= 2) |
| rows x columns | 100,000 x 29 |
| task.target | claim_amount |
| task.problem_type | regression |
| task.metric | mean_tweedie_deviance |
| task.split_regime | grouped_non_iid |
| task.group_on | id_client |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `mean_tweedie_deviance` (standard; takes value; lower is better) |
| origin | stand_in: a stand-in for the source's metric, which cannot be computed |
| original | each player's profit over Years 1 to 4 in simulated markets of 10 players: the premiums minus the losses of the clients it won, each client choosing among the three cheapest offers, a player whose losses pass 170% of its premiums going bankrupt (rules, objective (2)) |
| reference | http://web.archive.org/web/20190919092227/http://freakonometrics.free.fr/PG3/3rdPricingGame.pdf |
| definition | sum(w * 2 * (y^(2-q) / ((1-q)(2-q)) - y p^(1-q) / (1-q) + p^(2-q) / (2-q))) / sum(w) at power q (1 Poisson; 1 < q < 2 a compound Poisson-gamma cost, y >= 0; q >= 2 needs y > 0), w the optional weight input (1 without it); p below min_prediction counts as it |
| reason | The market needs the other players' premiums and the claims of Years 1 to 4, which the release does not hold, so the profit cannot be computed. A player wins the clients it prices lowest and goes bankrupt when its losses pass 170% of its premiums, so its profit rests on both the order and the level of its premiums. The mean Tweedie deviance at power 1.5 (a compound Poisson-gamma cost, the actuarial loss for a pure premium with many zero claims) scores both; a prediction below 0.1 EUR counts as 0.1 EUR (MET-13; the curator's call, Andrej, 2026-11-10): no minimum premium is published and the source records claim amounts down to 0.02 EUR, so no fact favours a higher floor, and the floor ranks only fits by squared error, through their near-zero outputs; in the task probe 0.1% (random forest) to 6.6% (linear) of a model's predictions sit at the floor. Closeness measured in simulated Year-1 markets under the game's Rule 2 on the shipped splits, models as players: across a mixed field of models a Poisson or Tweedie deviance follows the profit order at a Kendall tau of 0.58 to 0.79, the normalized Gini at 0.12 to 0.59 (means per market variant), as the Gini is blind to any monotone transform of the predictions: a steeper copy of the best model ties the top Gini (0.317) and earns less than a flat premium. Among six strong, comparable learners the Gini leads (0.91 against 0.69). Chosen over the Gini by the curator (Andrej, 2026-11-03). |
| params | {'power': 1.5, 'min_prediction': 0.1} |

<details>
<summary>Feature types: 9 categorical, 2 ordinal, 1 string, 0 datetime</summary>

- categorical (9): `pol_payd`, `pol_usage`, `pol_department`, `drv_drv2`, `vh_fuel`, `vh_make`, `vh_model`, `vh_type`, `id_client`
- ordinal (2): `pol_pay_freq (Yearly < Biannual < Quarterly < Monthly)`, `pol_coverage (Mini < Median1 < Median2 < Maxi)`
- string (1): `pol_insee_code`
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{Charpentier2017PricingGame,
  author = {Charpentier, Arthur},
  title = {Third Actuarial Pricing Game},
  year = {2017},
  howpublished = {\url{https://actinfo.hypotheses.org/86}},
  note = {With the ACTINFO chair of the Institut Louis Bachelier and the Institut des Actuaires; data released
    to the players on 10 January 2017; distributed as pg17trainpol and pg17trainclaim in the R package
    CASdatasets (Dutang and Charpentier), DOI 10.57745/P0KHAG}
}
```

</details>

## Sample rows

The first 5 of 100,000 rows of the final frame (random rows: the frame is shuffled); 12 of 29 columns, the target first. Cells are cut at 40 characters.

| claim_amount | id_client | pol_bonus | pol_coverage | pol_duration | pol_sit_duration | pol_pay_freq | pol_payd | pol_usage | pol_insee_code | drv_drv2 | drv_age1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | A00052359 | 0.5 | Maxi | 11 | 3 | Biannual | No | WorkPrivate | 44163 | No | 42 |
| 142.49 | A00025344 | 0.5 | Maxi | 2 | 2 | Yearly | No | Retired | 52121 | Yes | 69 |
| 0 | A00008850 | 0.68 | Median2 | 4 | 1 | Yearly | Yes | WorkPrivate | 74268 | No | 56 |
| 6756.67 | A00008612 | 0.5 | Maxi | 5 | 1 | Biannual | No | WorkPrivate | 25321 | Yes | 39 |
| 0 | A00008065 | 0.5 | Median2 | 25 | 4 | Biannual | No | Retired | 73008 | No | 73 |

## Curation notes

We start with pg17trainpol and pg17trainclaim of CASdatasets, the Year-0 underwriting and claims files of the third actuarial pricing game (2017).

- Prediction point: when a policy's premium for the year is set. The players priced each policy's annual premium before the year's claims were known (rules, p. 1), and every age and duration is counted "from the beginning of the current year" (rules, Sec. 4.7, 4.14).
- Year and source: the files went to the players on 10 January 2017 (rules, p. 1); the portfolio itself dates from about 2010-11, since no model launched in 2011 or later is in it while 2010 launches are, at a vehicle age of 1 (an estimate). The game's toolbox is gone; CASdatasets, co-authored by the game's organiser, matches what the rules state: 100,000 policies, the last client A00091488 (91,488 clients), at most 6 claims per vehicle in Year 0 (Sec. 4.31), all of Year 0; it holds 14,243 claims. pg17testyear1 to pg17testyear4 hold the same policies in Years 1 to 4 without claims, so only Year 0 has a target. The AIcrowd Insurance Pricing Game (2020-21) adds three claim years on noised features behind an account (the curation record); not used.
- Target `claim_amount`: the claims joined on id_client, id_vehicle and id_year (rules, Sec. 4.4) and summed per policy; 12,654 policies have a claim (at most 6). 1,263 claims are negative, "claims where our driver's liability is not engaged, so there's a legal recourse" (Sec. 4.33), and 589 are 0.
- What the total covers: every guarantee of the policy's cover, so liability alone only for Mini (8.6% of the policies, 2.0% of the claim cost); Maxi (64.5% of the policies, 83.4% of the cost) adds damage, theft and glass. 843 claims are exactly 1,236.00 EUR and 75 exactly 618.00 EUR, the flat amount of the French inter-insurer IRSA convention for material damage and its half; the negative claims are the other side of the convention, a recovery when the client was not liable (median -516, 99.7% above -1,236).
- Amount, not a claim indicator, unlike pricing_game_2016_french_fleet: these are euros with a full tail (largest total 141,828), the pure premium the game priced, where pg16's charges are scaled by one constant and stop at 8,565.
- 1,116 negative policy totals (-1,864 to -0.02) set to 0, as the AI suggested (record, 2026-10-30) and as frempl_french_motor_personal_line does; AIcrowd set the same totals to 0 on this portfolio. The reason: Tweedie and Poisson losses, the usual ones for a pure premium, need a non-negative target. The clip raises the total claim cost by 4.8% (Mini 12.5%, Maxi 4.3%). The total is clipped, not each claim: 213 policies mix positive and negative claims (80 net below 0). 88.9% of the targets are then 0.
- Raw amount, not log1p: the Tweedie deviance scores the expected claim cost in euros, its level included, and a log1p fit transformed back prices policies at about 1% of their cost (deviance skill -5.1, below a constant prediction). Under the normalized Gini the scale made no clear difference (untuned, 9 shipped splits: random forest 0.298 on the amount, 0.297 on log1p; LightGBM 0.248 and 0.251). frempl_french_motor_personal_line ships log1p with a Gini. **Exception to CLEAN-16 (2026-11-03, Andrej):** a metric that scores the level in euros, which a log1p fit loses.
- Metric floor: a prediction below 0.1 EUR counts as 0.1 EUR (`min_prediction`; Lennart, 2026-11-08, in place of Andrej's 1 EUR of 2026-11-03). The 0.1 EUR was first set by the collection's rule of 2026-11-06 (two orders below the smallest plausible mean, 16.8 EUR: the cheapest cell of cover x use x bonus-malus band x first driver's age band with at least 500 policies; Mini, WorkPrivate, bonus-malus above 0.5 up to 0.7, aged 26 to 40: 553 policies). Under MET-13 as amended on 2026-11-09 (the lowest value the actor acts on, with its fact) it stays on the curator's call (Andrej, 2026-11-10), and no fact favours a higher value: neither the game's rules nor CASdatasets give a minimum premium, and the source records claim amounts down to 0.02 EUR (8 of the 12,391 positive claims lie below 1 EUR). Between 0.1 and 1 EUR the random forest, the Tweedie-loss LightGBM and the constant keep their scores and order; the floor ranks only fits by squared error, through their near-zero outputs (ridge 66.33 against 61.61, squared-error LightGBM 102.83 against 74.94; repeat 0, folds 0 to 2). A model that never predicts below 1 EUR scores as at the old floor; the lower floor costs only a model that prices a claiming policy near zero. At the floor in the task probe (5 of 9 splits, without the drivers' sex, 2026-11-08): 6.6% of the linear model's predictions, 3.9% of LightGBM's and 0.1% of the random forest's; the random forest scores 62.30 against the constant's 63.10, the linear model 80.04 and LightGBM 88.84 (with the drivers' sex: 62.22, 81.97 and 90.30 at this floor, the last two 66.28 and 70.90 at the 1 EUR floor).
- Only the claim part carries signal (repeat 0): untuned LightGBM ranks claims at AUC 0.611, a severity model scores R^2 -0.036 on the claimants (-0.018 on log amounts), and the true claim indicator times the claimants' mean reaches R^2 0.158. The largest total, 141,828, is 1.2% of all claim cost; kept.
- `pol_bonus` is the bonus-malus at the start of the year: to Year 1 it rises by 24-25% for 1,230 policies with a Year-0 claim and 373 without (pg17testyear1), the French rule after a claim (Sec. 4.5); alone it ranks Year-0 claims at AUC 0.518.
- Made missing, rows kept: `drv_age2` and `drv_age_lic2`, 0 exactly for the 66,814 policies without a second driver ("When not, this age is 0", Sec. 4.15); a licence held longer than the driver has lived (111 years for 24 first and 768 second drivers, 2 other first drivers; the rules warn of "some outliers", Sec. 4.19); a licence that, by the driver's age, was taken before 16 (8 first drivers, at 5 to 15, and 2 second drivers, at 8 and 10; CLEAN-11, as caracas_cervical_cancer); `vh_weight` of 0 (3,744) and the 7,901 kg of one Peugeot 205 (the other 1,384 weigh 740 to 1,300 kg), and `vh_value` of 0 (2). `vh_cyl` of 0 stays: the 5 vehicles are electric (`vh_fuel` "Hybrid"). `vh_age` is missing for one policy, as published.
- Kept: 47 first and 6 second drivers licensed at 16 or 17 by their ages, which licences from abroad allow (UK 17, US 16); the ages are whole years and the dates behind them are not documented.
- `vh_model` is make plus model ("consider concatenating vh_make and vh_model", Sec. 4.25): 45 model names occur under more than one make (`308` is a Peugeot and a Mercedes), so 1,076 levels instead of 1,023 (CLEAN-12).
- `client_n_vehicles` added: the client's number of policies (1 for 91.4% of the clients, at most 9), the highest number of its `id_vehicle` (CLEAN-3, CLEAN-19). The insurer knows it when quoting, and the game matched clients by the sum of their policies' premiums (Rule 2). Untuned LightGBM on the log1p target, 3 folds by client: normalized Gini 0.263 with it, 0.256 without.
- `pol_department` added: the first two characters of `pol_insee_code`, which the rules name as the department (Sec. 4.12; 96 values, Corsica 2A and 2B; CLEAN-12). In the same untuned log1p probe, run while the commune was still a category, it lowered the Gini (0.256 to 0.243), as a 96-level category can in an untuned model; kept as the coarse geography an insurer zones by. `pol_insee_code` is text (CLEAN-14): 17,794 communes, median 2 policies, 6,775 with one.
- Dropped: `id_policy` (id_client and id_vehicle joined), `id_vehicle` ("their rank should not represent anything valuable", Sec. 4.2) and `id_year` (one value). `id_client` is the group column.
- Dtypes: the policy, driver and vehicle labels and the department categorical, the commune a string; `pol_coverage` an ordered category, Mini < Median1 < Median2 < Maxi, the order of the rules (Lennart, 2026-11-08); `pol_pay_freq` an ordered category by the number of payments a year, fewest first: Yearly < Biannual < Quarterly < Monthly (1, 2, 4, 12), the same order as in spanish_motor_insurance_coverage_level_2022_2024 and pricing_game_2016_french_fleet (Lennart, 2026-11-08); bonus-malus, ages, durations and the vehicle's measures numeric. One pair of policies, one client's two vehicles without a claim, is identical in every feature: kept.
- Exposure: no exposure column, and none is needed. Each policy is quoted a yearly premium (rules, Sec. 1 and 4.9) and is present once in every year's file (Sec. 4), so a row is a policy-year by design. The later years' files are the organiser's ageing of Year 0 (from Year 0 to Year 1 every policy's two durations rise by 1, and none changes cover, use or vehicle), so they cannot show that no Year-0 year was cut short. The shortest `pol_duration` is 1, so no policy was written during Year 0. The newest policies claim as often as their risk predicts: a claim model without the two durations (LightGBM, 5 folds by client) expects 1,184 claims at duration 1 and sees 1,198 (observed over expected 1.011, z 0.43), where part years would claim less; at the ratio's 95% lower bound (0.954), at most about 9% of them could be half years. The raw shares agree but mix in the risk profile (a claim in 13.7% of the policies at duration 1 against 12.3% from 6 on). Share cut short (MET-14): none can be located; for new policies, bounded by the test above; for older ones, not observable (no cancellation date). The target is the policy's claims of the year, scored unweighted, as the game priced each policy for the year (MET-14, MET-15). For the 4,152 pay-as-you-drive policies (`pol_payd`) the real exposure, the distance driven, is not released.
- Dropped: `drv_sex1` and `drv_sex2`, the two drivers' sex (the first driver's M for 60.2%; the second's missing without a second driver). The rules offer them ("can be used as discriminatory variable in this pricing game", Sec. 4.16), and in the data's year, about 2010-11, sex was still a legal rating factor in France. But sex leaves an insurance pricing task when the law of the country the data come from bars it today, as if the ban had always applied, and French law bars it, as EU law has required for new contracts since 21 December 2012 (Test-Achats, CJEU C-236/09; the Tensions row on rating factors in principles.md, amended 2026-11-09, Andrej, which replaces the family stance of the CC below). The model scores of these notes, the metric reason and the splits comment were measured with the two columns in, except the task probe's (re-run without them, 2026-11-08).
- Note: how mature the labels are (Andrej, 2026-11-09): whether the Year-0 claim amounts (a portfolio of about 2010-11, given to the players on 10 January 2017) are paid or incurred, and at what evaluation date, is not stated. pg17trainclaim.csv gives no claim date, closure date or status, so the share still open at a refit cannot be counted. The folds by client hold Year 0 alone, from one extract, so both sides carry the same maturity.
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): the claims of pg17trainclaim.csv one by one, 14,243 claims on 12,654 policies (1,416 with two or more), each with its amount, 1,263 of them negative (a legal recourse); the target sums them and clips the total at 0, and the count leaves with the sum. The insurer holds them for the policy-years it has closed when it fits, but not for a policy it prices for the year. They would need a training-only role, which the format does not have yet (MET-14, LEAK-41, MET-16), so they stay out for now.
- CC (2026-11-08, Lennart): the drivers' sex leaves the features, on the stance Lennart set in australian_vehicle_insurance_2004_2005's review ("A stance for the family; as if we were to simulate the case in europe always"): sex is no rating factor of any insurance pricing task of this collection, whatever the actor's jurisdiction, as under EU law (Test-Achats). Supersedes the note that kept `drv_sex1` and `drv_sex2` as legal in the data's year (AI, 2026-11-01), which shipped with Andrej's verdict of 2026-11-03. They carried almost nothing: in the task probe the random forest scores 62.30 without them and 62.22 with them, against the constant's 63.10 (the same 5 splits).
- CC (2026-11-10, Andrej): the task stays on Year 0 split by client, with a sentence on the yearly drift of the claim level in `splits_comment` ("Keep, with the drift sentence"); no rebuild on the AIcrowd years.
- CC (2026-11-10, Andrej): the metric floor stays at 0.1 EUR ("0.1 EUR"), its reason restated under MET-13 as amended on 2026-11-09 (Metric floor bullet).
- Time basis: ForcedGroupedFromTemporal (Andrej, 2026-11-16): every premium of Year 0 is set at the start of the policy year, with ages and durations counted from it; the target is the year's claims. One policy year is one period, too few for three windows (SPLIT-8), and CASdatasets holds Year 0 only, so held-out clients of the same year stand in for next year's policies, which the split cannot test (the splits comment gives the measured cost).

## Splits

Repeated 3-fold cross-validation keeping each group of `id_client` whole (shuffled group k-fold, a new draw per repeat): 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 100,000 rows (SPLIT-33).

Default splits, grouped by client (id_client): all policies of a client stay on one side, since a client's other
vehicles' claims of the same year are not known when its premiums are set. Grouped and random folds score alike
for untuned LightGBM with a Tweedie loss (Gini 0.258 against 0.262, 9 splits each). An untuned random forest
(100 trees, leaves of at least 50 rows, a third of the features per split) scores 0.276 on grouped and 0.324 on
random folds (3 splits each, unpaired), but on the same random folds, removing the test clients' other vehicles
from its training rows, against removing as many other multi-vehicle rows, changes its Gini by -0.002 +- 0.003
(6 splits), so the gap is not shown to come from a client's other vehicles. The task is temporal by its use
case, since the game's players fit a tariff on Year 0 and priced Year 1 knowing each policy's Year-0 claims, but
CASdatasets holds the claims of Year 0 only, so held-out clients of the same year stand in for next year's
policies (ForcedGroupedFromTemporal; see the time basis). Its cost, measured on the AIcrowd copy of the portfolio (Gini,
LightGBM Tweedie): 0.268 for this design, 0.277 for next year's held-out policies and 0.305 for next year with
the policy's own past claims; the stand-in underrates the real task, it does not flatter it. Training on the
test year gives every model, the constant included, that year's claim level, which a tariff would forecast; on
the AIcrowd copy the level drifts by 0% to 6% a year (mean cost per policy 119.3, 119.0, 112.3 and 106.2 EUR in
years 1 to 4; the organisers may have built the later years, so the drift may be theirs). A later claim year
adds the claim history and should be recovered; AIcrowd's later claim years, on noised features behind an
account, give two windows only. Shipped forced on the curator's call (Andrej, 2026-11-02: "Forced group splits
should be fine"). The leak test across the split finds none (untuned LightGBM, 9 splits, Gini 0.223): no
exact or near copies; the training side's mean target of a test row's household or vehicle proxy, department
or commune of the same year changes the Gini by -0.005 to +0.003 (sd 0.004 to 0.010), and removing the
training rows of the test rows' communes, against as many random rows, by +0.008 +- 0.029.

3 repeat(s) x 3 fold(s) with seed 4267; train 66,631 to 66,693 rows, test 33,307 to 33,369 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 66688 | 33312 |
| 0 | 1 | 66674 | 33326 |
| 0 | 2 | 66638 | 33362 |
| 1 | 0 | 66673 | 33327 |
| 1 | 1 | 66672 | 33328 |
| 1 | 2 | 66655 | 33345 |
| 2 | 0 | 66631 | 33369 |
| 2 | 1 | 66693 | 33307 |
| 2 | 2 | 66676 | 33324 |

## Group structure

One group is a client (id_client); its rows are its insured vehicles, one policy each (91,488 clients, 91.4% with one vehicle, at most 9). The game priced each policy but matched clients: "We match clients (and not policies) and insurance companies (players). Consider a client with policies I = {i1, i2, ..., ik}, then this client computes" the sum of its policies' premiums (3rdPricingGame.pdf, Rule 2). When a year's premiums are set, the claims of the client's other vehicles in that year are not known, so all of a client's policies stay on one side. Each policy is one prediction; the features of all the client's vehicles are known (context all_rows), and their count is the feature `client_n_vehicles`.

| field | value |
|---|---|
| group column | `id_client` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | all_rows |

| statistic | value |
|---|---|
| groups | 91,488 |
| rows per group (min / median / max) | 1 / 1.0 / 9 |
| largest group | 0.0% of the rows |
| test groups per fold | 30,496 |
| groups of two or more rows with a single label | 81.4% |
| nearest neighbour in the same group | 0.1% of the rows (chance: 0.0%) |
| label variance explained by the group | 0.94 (shuffled groups: 0.92) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. Negative policy totals are set to 0

A negative claim comes from a legal recourse (rules, Sec. 4.33). Tweedie and Poisson losses need a non-negative target, so a policy whose claims net below 0 counts as 0, as the AI suggested (record, 2026-10-30) and as frempl does; AIcrowd set these totals to 0 on the same portfolio. The total is clipped, not each claim; the clip raises the total claim cost by 4.8% (Mini 12.5%).

| policy total | no negative claim | some negative claim | All |
|---|---|---|---|
| negative | 0 | 1116 | 1116 |
| positive | 10969 | 133 | 11102 |
| zero | 436 | 0 | 436 |
| All | 11405 | 1249 | 12654 |

### 2. Placeholder and impossible values are made missing

The rules give 0 as the age of an absent second driver (Sec. 4.15); a licence of 111 years, longer than the driver's age or taken before 16, a weight or value of 0 and a Peugeot 205 of 7,901 kg cannot be.

| value | rows | made missing |
|---|---|---|
| drv_age2 and drv_age_lic2 = 0, no second driver | 66814 | yes |
| drv_age_lic1 = 111 | 24 | yes |
| drv_age_lic2 = 111 | 768 | yes |
| drv_age_lic1 above drv_age1, other values | 2 | yes |
| drv_age1 - drv_age_lic1 below 16 (licence before 16) | 8 | yes |
| drv_age2 - drv_age_lic2 below 16 (licence before 16) | 2 | yes |
| vh_weight = 0 | 3744 | yes |
| vh_weight = 7,901 kg (one Peugeot 205) | 1 | yes |
| vh_value = 0 | 2 | yes |
| vh_cyl = 0 | 5 | no (electric vehicles) |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 1 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `groups_not_clustered`: Rows are no closer to their own group than chance (0.1% of nearest neighbours vs 0.0%), and the group explains no more of the label than shuffled groups (0.94 vs 0.92). (hint: The grouping may not be needed: compare IID and grouped scores with `data-foundry probe group`.)

Accepted on purpose:

- `task_target_value_dominant`: Zero-inflated by nature: the claim total is 0 for 88.9% of the policies, those with no claim in the year (87.3%) or whose claims net to 0 or less after legal recourse (1.6%, negative totals set to 0); not a cap or a placeholder.

## Data checks

### Feature summary

<details>
<summary>Show the table (29 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| id_client | category | 0 | 0 | 91488 | A00054291, A00072517, A00033051, A00026771, A00087320, A00004947, A00066128, A0… |
| pol_coverage | category | 0 | 0 | 4 | Maxi, Median2, Median1, Mini |
| pol_pay_freq | category | 0 | 0 | 4 | Yearly, Monthly, Biannual, Quarterly |
| pol_payd | category | 0 | 0 | 2 | No, Yes |
| pol_usage | category | 0 | 0 | 4 | WorkPrivate, Retired, Professional, AllTrips |
| drv_drv2 | category | 0 | 0 | 2 | No, Yes |
| vh_fuel | category | 0 | 0 | 3 | Diesel, Gasoline, Hybrid |
| vh_make | category | 0 | 0 | 101 | RENAULT, PEUGEOT, CITROEN, VOLKSWAGEN, FORD, OPEL, TOYOTA, MERCEDES BENZ, FIAT,… |
| vh_model | category | 0 | 0 | 1076 | RENAULT CLIO, PEUGEOT 206, RENAULT TWINGO, RENAULT SCENIC, RENAULT MEGANE, PEUG… |
| vh_type | category | 0 | 0 | 2 | Tourism, Commercial |
| pol_department | category | 0 | 0 | 96 | 59, 75, 69, 92, 33, 62, 94, 83, 78, 85 |
| drv_age_lic2 | float64 | 67584 | 67.58 | 73 | 20.0, 19.0, 18.0, 15.0, 21.0, 16.0, 14.0, 17.0, 22.0, 32.0 |
| drv_age2 | float64 | 66814 | 66.81 | 81 | 38.0, 40.0, 39.0, 37.0, 41.0, 36.0, 42.0, 34.0, 43.0, 44.0 |
| vh_weight | float64 | 3745 | 3.74 | 1064 | 950.0, 1320.0, 890.0, 790.0, 1010.0, 1080.0, 980.0, 823.0, 1260.0, 845.0 |
| drv_age_lic1 | float64 | 34 | 0.03 | 78 | 32.0, 33.0, 31.0, 35.0, 34.0, 30.0, 29.0, 37.0, 28.0, 36.0 |
| pol_bonus | float64 | 0 | 0 | 80 | 0.5, 0.54, 0.51, 0.57, 0.6, 0.64, 0.68, 0.72, 0.76, 0.62 |
| vh_age | float64 | 1 | 0 | 65 | 2.0, 1.0, 6.0, 3.0, 5.0, 4.0, 7.0, 8.0, 9.0, 10.0 |
| vh_value | float64 | 2 | 0 | 5924 | 11950.0, 13050.0, 20750.0, 18150.0, 8522.0, 11250.0, 15050.0, 12190.0, 18100.0,… |
| claim_amount | float64 | 0 | 0 | 8644 | 0.0, 1236.0, 1010.41, 106.14, 2683.76, 56.19, 130.11, 110.98, 618.0, 2453.28 |
| pol_duration | int64 | 0 | 0 | 41 | 1, 2, 3, 5, 4, 6, 7, 12, 11, 8 |
| pol_sit_duration | int64 | 0 | 0 | 25 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| drv_age1 | int64 | 0 | 0 | 84 | 55, 56, 54, 52, 53, 50, 57, 63, 51, 62 |
| vh_cyl | int64 | 0 | 0 | 614 | 1461, 1997, 1560, 1149, 1870, 1360, 1598, 1398, 1390, 1896 |
| vh_din | int64 | 0 | 0 | 229 | 90, 75, 60, 68, 109, 59, 70, 101, 66, 55 |
| vh_sale_begin | int64 | 0 | 0 | 63 | 13, 6, 9, 10, 11, 8, 12, 4, 7, 3 |
| vh_sale_end | int64 | 0 | 0 | 55 | 1, 6, 11, 5, 8, 2, 7, 4, 3, 9 |
| vh_speed | int64 | 0 | 0 | 185 | 170, 180, 155, 160, 175, 185, 150, 158, 190, 161 |
| client_n_vehicles | int64 | 0 | 0 | 6 | 1, 2, 3, 4, 5, 9 |
| pol_insee_code | string | 0 | 0 | 17794 | 31555, 67482, 06088, 75115, 44109, 59350, 75116, 34172, 29019, 33063 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 88.9 | 87.087 | 2.636 | 852517 | 4.181 | log1p | 177840 | 176901 | lognormal |

### Numeric features

<details>
<summary>Show the table (17 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| pol_bonus | 100000 | 0.537337 | 0.0980505 | 0.5 | 2.16 |
| pol_duration | 100000 | 11.0818 | 8.55313 | 1 | 41 |
| pol_sit_duration | 100000 | 2.73349 | 2.36429 | 1 | 25 |
| drv_age1 | 100000 | 54.6838 | 14.8718 | 19 | 103 |
| drv_age2 | 33186 | 46.9512 | 16.228 | 18 | 99 |
| drv_age_lic1 | 99966 | 32.4702 | 13.4119 | 1 | 79 |
| drv_age_lic2 | 32416 | 25.5185 | 14.3162 | 1 | 76 |
| vh_age | 99999 | 9.55196 | 7.02712 | 1 | 66 |
| vh_cyl | 100000 | 1645.88 | 461.93 | 0 | 6997 |
| vh_din | 100000 | 91.3924 | 34.3113 | 13 | 555 |
| vh_sale_begin | 100000 | 11.6537 | 7.78975 | 1 | 74 |
| vh_sale_end | 100000 | 8.67317 | 6.64375 | 1 | 55 |
| vh_speed | 100000 | 170.683 | 23.3678 | 25 | 310 |
| vh_value | 99998 | 18059.1 | 8662.98 | 648 | 155498 |
| vh_weight | 96255 | 1172.02 | 288.472 | 500 | 3500 |
| claim_amount | 100000 | 122.884 | 923.318 | 0 | 141828 |
| client_n_vehicles | 100000 | 1.18422 | 0.448247 | 1 | 9 |

</details>

### Categorical features

<details>
<summary>Show the table (46 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| drv_drv2 | 1 | No | 66814 | 66.81 |
| drv_drv2 | 2 | Yes | 33186 | 33.19 |
| id_client | 1 | A00054291 | 9 | 0.01 |
| id_client | 2 | A00072517 | 5 | 0 |
| id_client | 3 | A00033051 | 5 | 0 |
| id_client | 4 | A00026771 | 5 | 0 |
| id_client | 5 | A00087320 | 5 | 0 |
| pol_coverage | 1 | Maxi | 64515 | 64.52 |
| pol_coverage | 2 | Median2 | 17526 | 17.53 |
| pol_coverage | 3 | Median1 | 9342 | 9.34 |
| pol_coverage | 4 | Mini | 8617 | 8.62 |
| pol_department | 1 | 59 | 4473 | 4.47 |
| pol_department | 2 | 75 | 2729 | 2.73 |
| pol_department | 3 | 69 | 2391 | 2.39 |
| pol_department | 4 | 92 | 2363 | 2.36 |
| pol_department | 5 | 33 | 2239 | 2.24 |
| pol_insee_code | 1 | 31555 | 511 | 0.51 |
| pol_insee_code | 2 | 67482 | 478 | 0.48 |
| pol_insee_code | 3 | 06088 | 435 | 0.43 |
| pol_insee_code | 4 | 75115 | 379 | 0.38 |
| pol_insee_code | 5 | 44109 | 378 | 0.38 |
| pol_pay_freq | 1 | Yearly | 37733 | 37.73 |
| pol_pay_freq | 2 | Monthly | 30018 | 30.02 |
| pol_pay_freq | 3 | Biannual | 29702 | 29.7 |
| pol_pay_freq | 4 | Quarterly | 2547 | 2.55 |
| pol_payd | 1 | No | 95848 | 95.85 |
| pol_payd | 2 | Yes | 4152 | 4.15 |
| pol_usage | 1 | WorkPrivate | 66015 | 66.02 |
| pol_usage | 2 | Retired | 26679 | 26.68 |
| pol_usage | 3 | Professional | 7215 | 7.22 |
| pol_usage | 4 | AllTrips | 91 | 0.09 |
| vh_fuel | 1 | Diesel | 54872 | 54.87 |
| vh_fuel | 2 | Gasoline | 45048 | 45.05 |
| vh_fuel | 3 | Hybrid | 80 | 0.08 |
| vh_make | 1 | RENAULT | 26795 | 26.8 |
| vh_make | 2 | PEUGEOT | 19578 | 19.58 |
| vh_make | 3 | CITROEN | 15881 | 15.88 |
| vh_make | 4 | VOLKSWAGEN | 5299 | 5.3 |
| vh_make | 5 | FORD | 4487 | 4.49 |
| vh_model | 1 | RENAULT CLIO | 7287 | 7.29 |
| vh_model | 2 | PEUGEOT 206 | 4004 | 4 |
| vh_model | 3 | RENAULT TWINGO | 3708 | 3.71 |
| vh_model | 4 | RENAULT SCENIC | 3299 | 3.3 |
| vh_model | 5 | RENAULT MEGANE | 2728 | 2.73 |
| vh_type | 1 | Tourism | 90151 | 90.15 |
| vh_type | 2 | Commercial | 9849 | 9.85 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27289-b3a7-7fe3-a596-35971019f95b |
| checksum | v2:ccf49aab0d5c9368bb73bf6a9e1667e5db731a11d98b28ac7d532edd8cc145a0 |
| built_at | 2026-12-14T03:12:38+00:00 |
| path | pricing_game_2017_french_mtpl/01a27289-b3a7-7fe3-a596-35971019f95b |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
