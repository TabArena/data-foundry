---
report_format: data-foundry-report-v2
unique_name: spanish_homeowners_motor_insurance_2010_2014
container_format: 2
checksum: v2:7424e074316f428f7fb084f6573b10ab64a697e1af589867e948abba8636b2c7
build:
  uuid: 01a27286-544c-701e-9e31-b0898e7c1e29
  checksum: v2:7424e074316f428f7fb084f6573b10ab64a697e1af589867e948abba8636b2c7
  built_at: '2026-12-14T03:09:06+00:00'
  path: spanish_homeowners_motor_insurance_2010_2014/01a27286-544c-701e-9e31-b0898e7c1e29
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
  n_rows: 122935
  n_features: 19
  dtypes:
    category: 5
    float64: 11
    int64: 4
  n_test_dataset_rows: null
task:
  target: log1p_home_claim_cost
  problem_type: regression
  metric: normalized_gini
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: policy_year
  time_unit: years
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
  reason: 'An insurer refits its renewal price on the years it has seen and applies
    it to the next year''s renewals: 3

    test windows of one year, 2014, 2013 and 2012, newest first, each trained on every
    earlier year (89%, 75% and

    57% of the rows). The test years hold 13,284, 17,044 and 22,505 customer-years,
    of which 240, 310 and 448 have

    a home claim cost. One window is noisy: a random prediction scores within a null
    SD of 0.066 to 0.101 of the

    Gini, so compare models on the mean of the 3 windows (TP-9). The test customers
    are all known: the same

    customers'' earlier years are in training (91% of the test rows), and their claims
    enter as inputs.


    No gap (an exception to SPLIT-10, serving SPLIT-14). At a renewal the previous
    year''s claims are not final.

    The sources do not say how `year` runs. Read as a calendar year, only the claims
    of the last weeks are

    missing: hiding the newest training year''s claims of the last 30 or 90 days gives
    untuned LightGBM a mean

    Gini of 0.226 and 0.203, against 0.219 as shipped. Read as a policy year from
    each customer''s renewal, the

    newest training year can overlap the test year by up to a year; the upper bound
    is a run without the newest

    training year, which moves the mean from 0.219 to 0.200 (2014 0.161 to 0.148,
    2013 0.315 to 0.244, about one

    null SD, 2012 0.182 to 0.207). Both effects are within the noise. A one-year gap,
    the smallest the yearly

    column allows, leaves 2012 a training side of 33%, so only two windows would meet
    SPLIT-14; the curator

    declined a SPLIT-10 amendment (CC on avito_demand_prediction, 2026-11-02).


    Three windows, against the 9 an IID split of 122,935 customer-years would get:
    the release has five policy

    years, and a 2011 window would train on 2010 alone, 32.8% of the rows (Andrej,
    2026-11-19).'
  n_train:
    min: 70102
    max: 109651
  n_test:
    min: 13284
    max: 22505
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted:
    task_time_on_few_unique: Yearly renewals over five policy years (2010-2014), so
      the three test windows train on two to four earlier years; the panel has no
      finer time (Andrej, 2026-11-02).
    task_target_value_dominant: 'Zero-inflated by nature: 98.2% of customer-years
      have no home claim cost, a real no-claim year and not a placeholder (Andrej,
      2026-11-02).'
    splits_dimensions_off_protocol: 'Three windows, against the 9 an IID split of
      122,935 customer-years would get: the release has five policy years, and a 2011
      window would train on 2010 alone, 32.8% of the rows (Andrej, 2026-11-19).'
decisions:
- The rating fields are one reading per customer, and kept
- 'Three yearly test windows: rows and home claims per year'
- The customer's earlier claims are inputs
---

# spanish_homeowners_motor_insurance_2010_2014

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log1p_home_claim_cost`, scored with `normalized_gini` on temporal splits by `policy_year` (one step is a year). 122,935 rows and 19 features. Source: Other (2021).

Built as `01a27286-544c-701e-9e31-b0898e7c1e29` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What will a Spanish customer who holds both a motor and a home policy at one insurer cost it in home claims in the coming year?

**Use case.** A Spanish insurer, at the yearly renewal of a customer who holds its motor and its home policy, estimates the coming year's home claim cost to set the home premium. The model paper prices the next period's home premium for such customers (Frees et al. 2021, Sec. 3.5, Table 8).

**One row.** One customer-year, 2010 to 2014, of a random sample of 40,284 private customers who held both policies in 2010, followed until they lapsed either policy: 122,935 rows, fewer each year (40,284 in 2010, 13,284 in 2014).

**Predicted.** The year's home claim cost in euros, 0 for 98.2% of the customer-years. Shipped as log1p, scored on the amount.

**Known at prediction time.** The customer's age and years with the insurer; the car's age, power and second driver; urban or rural; the payment method of each policy; the insured values of the contents and the building; apartment or house; and the customer's motor and home claims of the earlier years in the release. Gender is left out, as EU law requires today (Test-Achats).

**What the test data stands for.** Three yearly windows, 2014, 2013 and 2012, each trained on all earlier years, so the test data stands for next year's renewals of the customers still holding both policies.

**Our changes to the source.** We added the customer's claims of the previous year and the earlier years as inputs, and dropped the year's own outcomes (the home claim count, the motor claims, the claim type and the renewal at the year's end) and the customer's gender.

> **Use case fit: approximate (a stand-in with a known gap).** Real renewals of one insurer's bundle customers, but the rating fields were read once, at an unstated date; with no current premium the task ranks renewal risk; no customer enters after 2010, so the test years drift towards claim-free survivors (30.7% of claim years end in a lapse, 24.5% of claim-free years), while lapse rows claim more (2.21% against 1.65%), so lapse years stay.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/spanish_homeowners_motor_insurance_2010_2014.md`](../../../../curation/records/spanish_homeowners_motor_insurance_2010_2014.md)
- The original source: <https://doi.org/10.17632/vfchtm5y7j.1>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/spanish_homeowners_motor_insurance_2010_2014/`. To get them:

```text
Version 1 of the Mendeley Data record (DOI 10.17632/vfchtm5y7j.1, published 2021-06-03, CC BY 4.0) holds one
file, data_ex.csv (122,935 rows x 22 columns, the first an unnamed row number). The file link comes from the
record's API (https://data.mendeley.com/public-api/datasets/vfchtm5y7j/files?folder_id=root&version=1),
which also gives its SHA-256 (checked on 2026-11-02). The simulated data of the model paper (Zenodo
10.5281/zenodo.5425210) is a separate release and not used.

mkdir -p local-data-warehouse/spanish_homeowners_motor_insurance_2010_2014 && cd local-data-warehouse/spanish_homeowners_motor_insurance_2010_2014
wget -O data_ex.csv https://data.mendeley.com/public-files/datasets/vfchtm5y7j/files/6a105b8a-fd66-443a-9866-8e7ed11c63e1/file_downloaded
sha256sum data_ex.csv
# 904906d5bd00566bd60af40be7ea12b2cb253c2724799ffa761f77d574354eeb  data_ex.csv
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/spanish_homeowners_motor_insurance_2010_2014   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/spanish_homeowners_motor_insurance_2010_2014   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.17632/vfchtm5y7j.1 |
| year | 2021 |
| domain | insurance |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | guillen2021homeowners |
| rows x columns | 122,935 x 20 |
| task.target | log1p_home_claim_cost |
| task.problem_type | regression |
| task.metric | normalized_gini |
| task.split_regime | temporal_non_iid |
| task.time_on | policy_year |
| task.time_unit | years |

**Metric**

| field | value |
|---|---|
| name | `normalized_gini` (custom; takes value; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | G(y, p) / G(y, y), G = (sum of the cumulative share of the losses sorted by descending p - (n + 1) / 2) / n (tied p averaged over their orderings, so a constant p scores 0; the Kaggle code takes row order) |
| reason | The data article (Data in Brief 39:107639, Sec. 2) fits Tweedie and logistic models without a held-out evaluation, and the model paper (ESWA 185:115552, Secs. 3.3-3.5) estimates marginal Tweedie fits and their dependence and prices three risk profiles; neither scores predictions, and the Mendeley record defines no task. In insurance pricing, models are compared by the Gini index of an ordered Lorenz curve of losses: Frees, Meyers and Cummings (2011, JASA 106:1085-1098; Frees is an author of this release) order the policies by the relativity of a score to the premium, and Allstate's Kaggle competition (2011), whose rows were whole vehicle-years, the row Gini declared here. The release has no premium, so every row counts once, ordered by the prediction. RMSE on the amount follows a few large claims: the 20 largest of each test year hold 83% to 94% of its sum of squares, untuned LightGBM scores R^2 -0.07 to 0.00 on the amount while it ranks claims at ROC AUC 0.61 to 0.70, and even the true claim indicator times the claimants' mean explains 16% to 22% of the variance. A mean Tweedie deviance on the amount (power 1.5), the source's own model family, ranks the training-mean constant above every fitted model in every window, LightGBM with the Tweedie objective included (2014 / 2013 / 2012: 27.1 / 18.2 / 22.2 against 21.8 / 18.0 / 20.3), while under the Gini the same models score 0.11 to 0.32 against 0 for the constant. Decided for this table on its own evidence (MET-10, MET-11). The Gini's limits: it ignores the price level, which pricing sets separately, and the 20 largest claims carry 40% to 58% of each test year's loss, so a random prediction scores within a null SD of 0.066 to 0.101 in one window; compare models on the mean of the 3 windows. |
| target scale | ships on the `log1p` scale for modelling; scored on the original scale after the inverse of `log1p` |

<details>
<summary>Feature types: 5 categorical, 0 string, 0 datetime</summary>

- categorical (5): `Car_2ndDriver_M`, `metro_code`, `Policy_PaymentMethodA`, `Policy_PaymentMethodH`, `appartment`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{guillen2021homeowners,
  title = {Case study data for joint modeling of insurance claims and lapsation},
  author = {Guillen, Montserrat and Bolanc{\'e}, Catalina and Frees, Edward W. and Valdez, Emiliano A.},
  journal = {Data in Brief},
  volume = {39},
  pages = {107639},
  year = {2021},
  doi = {10.1016/j.dib.2021.107639},
  note = {Data: Mendeley Data, version 1, doi:10.17632/vfchtm5y7j.1, published 3 June 2021}
}
```

</details>

## Sample rows

The first 5 of 122,935 rows of the final frame (the oldest rows: the frame is sorted by `policy_year`); 12 of 20 columns, the target first. Cells are cut at 40 characters.

| log1p_home_claim_cost | Age_client | age_of_car_M | Car_power_M | Car_2ndDriver_M | num_policiesC | metro_code | Policy_PaymentMethodA | Policy_PaymentMethodH | Insuredcapital_content_re | Insuredcapital_continent_re | appartment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 85 | 11 | 110 | no | 1 | urban or metropolitan | annual | annual | 12.079 | 13.4653 | house |
| 0 | 66 | 7 | 147 | no | 1 | rural | annual | annual | 10.6817 | 11.3765 | apartment |
| 0 | 50 | 7 | 41 | no | 1 | urban or metropolitan | monthly | annual | 11.1402 | 11.8978 | apartment |
| 0 | 45 | 7 | 110 | no | 1 | rural | annual | annual | 11.2754 | 12.5483 | house |
| 0 | 43 | 12 | 120 | no | 1 | rural | annual | annual | 10.309 | 8.69968 | apartment |

## Curation notes

We start with data_ex.csv of Mendeley Data vfchtm5y7j, version 1 (Guillen, Bolancé, Frees and Valdez; described in Data in Brief 39:107639, 2021, read on the University of Barcelona's open copy; the model paper is Frees, Bolancé, Guillen and Valdez 2021, Expert Systems with Applications 185:115552, read on the ANU open copy).

- Prediction point: the customer's yearly renewal, when the insurer prices the coming year's home cover. The rating fields and the claims of the earlier years are known then; the year's claims and whether the customer renews at its end are not. The model paper (Sec. 3.5) prices the next period's home premium for such customers and argues that the premium should allow for the chance that the insured does not renew; its Table 8 compares the home premiums of three risk profiles with and without the dependence of claims and lapse.
- Rows: every customer-year of the release is a task row. The sample is "a representative sample of all customers who had homeowners and motor insurance ... In 2010" (data article, Specifications Table), followed until the customer lapses either policy ("If the customer does not renew one of those two policies or both, we do not have more information after this lapse occurs", Sec. 1). Every customer starts in year 1 and the years of each are consecutive (measured; the Specifications Table's "Some new policy holders enter the sample" does not hold in the file). The 10,988 customers still holding both policies after 2014 are 27% of the 2010 sample; lapsers keep every year they were in force, so nothing is selected on survival (USE-5); lapse rows have the higher home claim share (2.21% against 1.65% pooled; 2.01-2.69% against 1.51-1.77% by year), so nothing points to cutting lapse years. The test years hold the customers who renewed both policies until then: the book an insurer prices at that renewal, though one with no new customers after 2010, and one that drifts towards claim-free survivors (30.7% of the years with a home claim end in a lapse, 24.5% of the claim-free years). There is no current premium, so the task ranks renewal risk (USE-8, fit approximate).
- Time: `year` (1 to 5) becomes `policy_year`, 2010 to 2014 (Table 1 of the data article). Whether a year is a calendar year or a policy year from each renewal is not stated.
- Target `log1p_home_claim_cost`, log1p of `Claims2` ("the sum of claims cost in the homeowners insurance policy for the corresponding year", in euros), the scale a model of a skewed amount is fit on; the metric is computed on the amount (`target_transform="log1p"`, MET-3). 98.2% of the rows cost 0; no negative amount. The positive costs run from 2.06 to 27,280 euros (median 169). The yearly counts of customers with a home claim (660, 531, 448, 310, 240) and their mean costs match Table 1 of the data article.
- Why log1p and not the raw amount (MET-3): on the 3 shipped windows untuned LightGBM ranks the costs at a mean normalized Gini of 0.219 fit on log1p and 0.213 by a Tweedie loss on the amount (0.215 by squared error on the amount, on the same rows before the labels were mapped); fit on the amount by squared error it scores R^2 -0.041 on the amount, fit on log1p -0.003. The scale changes no ranking, so the default for a skewed amount holds (CLEAN-16): log1p, which keeps the models off the few largest claims (the 20 largest of each test year carry 40% to 58% of its total loss), with the metric on the amount (MET-3). Other families on log1p: ridge 0.280, a random forest 0.271 (a logistic model of the claim alone 0.272; apartment or house alone 0.177; a constant 0), each above apartment alone in every window.
- Only the claim part carries signal (the hurdle check of task_probes.md, 3 shipped windows): a claim is ranked at ROC AUC 0.68 to 0.69 (hurdle classifier), while a severity model on the claimants reaches R^2 -0.07 to -0.02 on log costs, and the true claim indicator times the claimants' training mean explains 16% to 22% of the variance of the amount. The hurdle model (claim probability times severity) ranks at a mean Gini of 0.203, the direct log1p model at 0.213.
- Dropped as the year's own outcomes (USE-3, LEAK-10): `NClaims2`, the year's home claim count (a part of the target: the cost is positive only where it is; 1,742 rows have a claim with no cost, kept as 0, claims closed without payment); `Types`, the joint code of a motor and a home claim in the year; `NClaims1` and `Claims1`, the year's motor claims (the data article's description gives `NClaims2` the motor wording; the counts show it is the home count); `Retention`, whether the customer renews at the year's end (0 exactly on each lapser's last row).
- Dropped: `gender` (1 male, 0 female, data article Sec. 1; male for 77.8% of the rows, one value per customer in all years). Sex leaves an insurance pricing task when the law of the country the data come from bars it today, as if the ban had always applied, and Spanish law bars it, as EU law has required for new contracts since 21 December 2012 (Test-Achats, CJEU C-236/09; the Tensions row on rating factors in principles.md, amended 2026-11-09, Andrej, which replaces the family stance of the CC below). This insurer is Spanish, so the ruling bound its new contracts from that date, within the release's years. Gender carried little, none of it above twice its standard error (3 shipped windows, the declared Gini, the score with it minus without on the mean of the 3 windows, paired bootstrap SE over the test rows): untuned LightGBM on log1p -0.001 (SE 0.017), the averaged prediction of 10 LightGBM runs with row and column subsampling +0.016 (SE 0.010), LightGBM with a Tweedie objective on the amount +0.017 (SE 0.012), a Tweedie GLM on the amount -0.002 (SE 0.003), ridge on log1p -0.004 (SE 0.003). Alone it ranks a home claim at ROC AUC 0.496 / 0.485 / 0.523 (2014 / 2013 / 2012): men claimed less often than women in 2014 and 2013, more often in 2012. The task probe without it: ridge 0.282 (0.279 with it), a random forest 0.243 (0.262), LightGBM 0.209 (0.214). The Exposure bullet's lapse test was re-run without it (2026-11-08); the other model scores of these notes, the metric reason and the splits comment were measured with it in, and their readings hold without it (on the Tweedie deviance the training-mean constant still beats each of three untuned Tweedie LightGBM setups in every window; fit on log1p, untuned LightGBM still scores R^2 -0.004 to -0.003 on the amount while it ranks claims at ROC AUC 0.64 to 0.69).
- Added: the customer's claims of the previous year (`prev_home_claims`, `prev_home_claim_cost`, `prev_motor_claims`, `prev_motor_claim_cost`) and the claim counts of all earlier years in the release (`past_home_claims`, `past_motor_claims`), all missing in 2010, whose history the release does not hold. A known customer's history is a legitimate input (USE-10, LEAK-34), and insurers reward a claim-free year at renewal (model paper, footnote 1). A home claim the year before raises the year's home claim share from 1.7% to 6.0% (2,477 rows); it is no carried-over remnant: of 98 years with a home cost after a year with one, 2 repeat the amount. The `past_*` counts span more years as the year grows (mean `past_home_claims` 0.029 in 2011, 0.121 in 2014); they are kept as the counts the insurer reads at each renewal, and in every training year the count covered that year's span. As per-year rates they scored lower (ridge 0.268 against 0.279, LightGBM 0.215 against 0.219; CLEAN-19).
- Note: how mature the labels are (Andrej, 2026-11-09): `Claims2` ("the sum of claims cost") and the previous-year costs built from it are as finally recorded (release of 2021), not stated as paid or incurred, with no valuation date. No claim date, closure date or status is given, so the share still open on 1 January of a test year cannot be counted; the insurer would lack the last weeks' home claims, reported soon after the event, and part of their costs (sized in the splits comment). Both sides come from one extract; 2014, the newest year, shows no shortfall (a home cost in 1.81% of its customer-years, 1.64% to 1.99% in 2010-2013).
- Note: every rating field holds one value per customer in all years (measured: no customer's value changes in any field; `Age_client` does not grow by a year), so the fields were read once, at a date the sources do not give. The Specifications Table says "A sample of customer in 2010 was selected", which suggests the selection in 2010; no field is described as the "last" value; and no age implies a read in 2015 (4 customers are 18 and 10 under 23, though these 10 also have seniority above age minus 18, so the floor is circumstantial). No field moves with the claims over time: each field's ROC AUC for a home claim is flat across 2010-2014 and across the years before a customer's lapse (appartment 0.63-0.65 in every year; no field moves by more than 0.045 by year, and at most 0.07, without a trend, by years before a lapse). The twelve shipped are kept (LEAK-10: the read date cannot be located row by row, and the part that can be traced shows no gain); `gender`, the thirteenth, is dropped (above). Revisit if the authors give the read date.
- `PolID` (the customer id, a group of rows; the model sees the customer's history through the added columns) and the file's unnamed row number (ordered by year, then customer) are dropped.
- The codes get the labels of the data article (Sec. 1): `Car_2ndDriver_M` (no, yes), `metro_code` (rural, urban or metropolitan), `Policy_PaymentMethodA` and `Policy_PaymentMethodH` (annual, monthly; of the motor and the home policy), `appartment` (apartment, house; "0 for houses or semi-attached houses", model paper Table 4); all categorical.
- Potential leak, kept on purpose: `Policy_PaymentMethodA`, the motor policy's payment method, read once at an unknown date (LEAK-37, LEAK-10). Against motor claims it shows the pattern for which spanish_motor_insurance_2015_2018 drops its last payment method: annual payment is 9.6 points rarer after a motor claim among customers who renew, 0.6 among those who lapsed in 2010, so a switch to monthly payment after a motor claim is possible. It stays because the target is the home claim, where the pattern is absent (5.9 against 8.1 points, the reverse order), and the pair adds no gain a late read could carry: dropping both payment fields moves the mean Gini by -0.013 (null SD of the 3-window mean 0.045), dropping A alone by +0.002, and the pair's gain on renewing minus lapse rows is -0.006 [-0.018, 0.006]; on customers who never had a motor claim the pair still adds +0.019 (leak check of 2026-11-02, nine tests). Revisit if a release gives the read date or a payment history.
- Note: `Insuredcapital_content_re` and `Insuredcapital_continent_re` (the insured values of the contents and the building) are on a log scale: they run from 2.4 to 14.4 and 5.7 to 15.4, and their exponentials have medians over rows of 31,647 and 104,457 euros. The sources do not say so (the model paper's Table 8 profiles use 3, 8 and 15); kept as recorded. 403 customers have equal values for the two, and 9.7% a content value above the building's.
- Exposure: no exposure column, and none is needed. A row is a customer-year, and the data article frames a lapse as not renewing at the year's end ("If the customer does not renew one of those two policies or both, we do not have more information after this lapse occurs", Sec. 1), so a lapse year is a whole year as far as the sources say. The release has no dates, so the share of years cut short cannot be measured, only bounded: if a lapse can fall within the year, at most the 29,296 lapse rows are cut short (23.8% of the rows; 17.3 / 22.1 / 24.3% of the test years 2014 / 2013 / 2012). The lapse rows show no sign of a cut, which would lower their cost: they claim more often, not less (2.21% against 1.65% of rows). The lapse at the year's end, the only marker a cut could have, scores a positive Gini alone (0.054 / 0.023 / 0.124 in 2014 / 2013 / 2012), so lapse years carry more of the loss; added as a feature it raises the mean Gini of the 3 windows a little (ridge 0.282 to 0.293, a Tweedie GLM 0.274 to 0.289, untuned LightGBM 0.210 to 0.223, the averaged prediction of 10 subsampled LightGBM runs 0.194 to 0.231; paired bootstrap SE of the gain 0.013 to 0.018; 2026-11-08, without `gender`). The single LightGBM run quoted here until 2026-11-08 showed a loss with `gender` in (0.209 to 0.187); with `gender` in, the three other models gain too (+0.012 to +0.016). The insured values of the contents and the building are sums insured, rating factors and not an amount at risk the cost grows with in proportion: the elasticity of the cost per row to the insured value is 0.13 (contents) and 0.15 (building), against 1 for an amount at risk (the coefficient of the log value in a log-link Tweedie fit; every 95% interval, also given the other rating fields, ends below 0.5). Across the quintiles of the contents value (median 13,126 to 66,766 euros) the home claim cost per row runs 8.16, 6.37, 6.77, 7.57 and 10.82 euros, and across the building's (35,868 to 258,136 euros) 8.03, 7.56, 7.18, 6.68 and 10.25. So they take neither an offset nor a weight and stay features (MET-14; scored unweighted per contract, MET-15; no LEAK-41 suspect). Their read date is unknown, so their timing is mixed: they are kept under LEAK-10's later-pull clause after the leak check of nine tests (the note above).
- Anomaly: `num_policiesC` is "the total number of policies held by the same customer in the insurance company" (Sec. 1) but holds only 0 (19%) and 1 (81%), though every customer holds at least two policies; its meaning is unclear. Kept as recorded.
- Anomaly: `age_of_car_M` ("the number of years since the vehicle was bought by the customer") is 0 for 8,050 of the 40,284 customers (20%), against 406 at 1 and 640 at 2. These customers are older (65 against 58 years) and longer with the insurer (15.3 against 9.1 years), with less powerful cars: not new cars, likely an unknown purchase date. For 161 customers the value exceeds their age minus 18, so the field likely counts the car's age rather than the years since this customer bought it. CLEAN-10 not triggered: the description does not let us infer a code; kept as recorded.
- Anomaly: `Client_Seniority` is at least 5.0 years for every customer, either by the sample's selection or because it was read at the end of the window (neither is stated), and for 76 customers it exceeds their age minus 18, so it likely counts from a household's or a policy's first contract. Kept as recorded.
- Anomaly: `Car_power_M` holds a few unusual powers (4 to 15 for 103 rows), in the range of licence-free microcars, so not impossible (CLEAN-11); kept as recorded. `metro_code` is "rural" for 84% of the rows, odd for a Spanish bundle book, and barely separates apartments (62% of the rural customers, 69% of the urban); the labels follow both papers and are kept.
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): the year's own outcomes dropped above, `NClaims2` (4,198 home claims on 3,931 customer-years, 1,742 of these years with no cost), `NClaims1` and `Claims1` (3,660 motor claims on 3,031 customer-years, and their cost), `Types` and `Retention` (29,296 customer-years end in a lapse). The insurer holds them for the years it has closed when it fits, but not for the year it prices at a renewal; the earlier years' claims ship as history (`prev_*`, `past_*`). They would need a training-only role, which the format does not have yet (MET-14, LEAK-41, MET-16), so they stay out for now.
- CC (2026-11-08, Lennart): `gender` leaves the features, on the stance Lennart set for australian_vehicle_insurance_2004_2005 ("A stance for the family; as if we were to simulate the case in europe always"): sex is no rating factor of any insurance pricing task of this collection, whatever the actor's jurisdiction, as under EU law (Test-Achats, CJEU C-236/09, in force for new contracts from 21 December 2012); the Tensions row on rating factors in principles.md says so. Supersedes Andrej's calls of 2026-11-02: the one that kept all 13 rating fields, `gender` among them, under LEAK-10's later-pull clause, and his ship of that day.
- Potential leak, kept on purpose (an evaluation channel, LEAK-9; the later-rows probe, 2026-11-30): a customer's next policy year carries this year's home claim cost as `prev_home_claim_cost`, the label exactly (the log of one plus it equals the target in 100.0% and 99.98% of the cases). In the 2013 and 2012 windows, 78% and 76% of the test rows have their next year in the shipped frame (the customer rebuilds from `Insuredcapital_continent_re` and `Client_Seniority`; the next year sits after the window, never in it); the 2014 window has none. A model fit on a split's two sides and given each test row alone cannot read it, so the score is honest. Protocol: each test row is predicted from the training rows and its own features only; no feature or model step may read rows outside the split's two sides, such as a lead of `prev_*` built over the whole frame.

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 time value, walking back from the newest data, newest first; train is all earlier data. The test windows by `policy_year`, as listed: 2014 (13,284 test, 109,651 train rows); 2013 (17,044 test, 92,607 train rows); 2012 (22,505 test, 70,102 train rows).

An insurer refits its renewal price on the years it has seen and applies it to the next year's renewals: 3
test windows of one year, 2014, 2013 and 2012, newest first, each trained on every earlier year (89%, 75% and
57% of the rows). The test years hold 13,284, 17,044 and 22,505 customer-years, of which 240, 310 and 448 have
a home claim cost. One window is noisy: a random prediction scores within a null SD of 0.066 to 0.101 of the
Gini, so compare models on the mean of the 3 windows (TP-9). The test customers are all known: the same
customers' earlier years are in training (91% of the test rows), and their claims enter as inputs.

No gap (an exception to SPLIT-10, serving SPLIT-14). At a renewal the previous year's claims are not final.
The sources do not say how `year` runs. Read as a calendar year, only the claims of the last weeks are
missing: hiding the newest training year's claims of the last 30 or 90 days gives untuned LightGBM a mean
Gini of 0.226 and 0.203, against 0.219 as shipped. Read as a policy year from each customer's renewal, the
newest training year can overlap the test year by up to a year; the upper bound is a run without the newest
training year, which moves the mean from 0.219 to 0.200 (2014 0.161 to 0.148, 2013 0.315 to 0.244, about one
null SD, 2012 0.182 to 0.207). Both effects are within the noise. A one-year gap, the smallest the yearly
column allows, leaves 2012 a training side of 33%, so only two windows would meet SPLIT-14; the curator
declined a SPLIT-10 amendment (CC on avito_demand_prediction, 2026-11-02).

Three windows, against the 9 an IID split of 122,935 customer-years would get: the release has five policy
years, and a 2011 window would train on 2010 alone, 32.8% of the rows (Andrej, 2026-11-19).

3 repeat(s) x 1 fold(s) with seed 4267; train 70,102 to 109,651 rows, test 13,284 to 22,505 rows. Prediction horizon: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 109651 | 13284 | 2010 | 2013 | 2014 | 2014 |
| 1 | 0 | 92607 | 17044 | 2010 | 2012 | 2013 | 2013 |
| 2 | 0 | 70102 | 22505 | 2010 | 2011 | 2012 | 2012 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows spanish_homeowners_motor_insurance_2010_2014`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2014 - 2014 (years) | 13284 | 0.892 | mean 0.09661, median 0, p10 0, p90 0 | mean 0.09186, median 0, p10 0, p90 0 | 0.045 | age_of_car_M (0.04), Age_client (0.03), Policy_PaymentMethodA (0.01) | 6: prev_home_claims, prev_home_claim_cost, prev_motor_claims, ... | 0 |
| 1 | 2013 - 2013 (years) | 17044 | 0.753 | mean 0.09545, median 0, p10 0, p90 0 | mean 0.09933, median 0, p10 0, p90 0 | 0.047 | age_of_car_M (0.05), Age_client (0.03), Policy_PaymentMethodA (0.01) | 6: prev_home_claims, prev_home_claim_cost, prev_motor_claims, ... | 0 |
| 2 | 2012 - 2012 (years) | 22505 | 0.57 | mean 0.1022, median 0, p10 0, p90 0 | mean 0.08761, median 0, p10 0, p90 0 | 0.029 | age_of_car_M (0.03), Age_client (0.02), Client_Seniority (0.00) | 6: prev_home_claims, prev_home_claim_cost, prev_motor_claims, ... | 0 |

## Decisions

### 1. The rating fields are one reading per customer, and kept

No customer's value changes over the years in any rating field, so each was read once, at a date the sources do not give. No field's link to a home claim moves over the years, as a field read after the claims would. Rows: all customer-years of the release.

| index | customers whose value changes | 2010 | 2011 | 2012 | 2013 | 2014 |
|---|---|---|---|---|---|---|
| Age_client | 0 | 0.5 | 0.471 | 0.51 | 0.465 | 0.481 |
| age_of_car_M | 0 | 0.489 | 0.512 | 0.486 | 0.502 | 0.5 |
| Car_power_M | 0 | 0.496 | 0.494 | 0.517 | 0.515 | 0.492 |
| Car_2ndDriver_M | 0 | 0.495 | 0.502 | 0.512 | 0.503 | 0.511 |
| num_policiesC | 0 | 0.509 | 0.501 | 0.522 | 0.504 | 0.495 |
| metro_code | 0 | 0.499 | 0.503 | 0.506 | 0.503 | 0.511 |
| Policy_PaymentMethodA | 0 | 0.465 | 0.463 | 0.482 | 0.484 | 0.456 |
| Policy_PaymentMethodH | 0 | 0.495 | 0.495 | 0.505 | 0.488 | 0.485 |
| Insuredcapital_content_re | 0 | 0.491 | 0.479 | 0.477 | 0.46 | 0.472 |
| Insuredcapital_continent_re | 0 | 0.439 | 0.43 | 0.428 | 0.436 | 0.45 |
| appartment | 0 | 0.634 | 0.635 | 0.648 | 0.642 | 0.637 |
| Client_Seniority | 0 | 0.518 | 0.5 | 0.523 | 0.5 | 0.515 |

### 2. Three yearly test windows: rows and home claims per year

Each test year holds a few hundred customers with a home claim cost; the customers who lapse leave after their year, so the yearly rows fall. Rows: all customer-years of the release.

| policy_year | rows | with_a_home_claim_cost | share | mean_cost_of_claimants | lapse_at_year_end |
|---|---|---|---|---|---|
| 2010 | 40284 | 660 | 0.0164 | 447.853 | 10466 |
| 2011 | 29818 | 531 | 0.0178 | 501.592 | 7313 |
| 2012 | 22505 | 448 | 0.0199 | 410.728 | 5461 |
| 2013 | 17044 | 310 | 0.0182 | 348.102 | 3760 |
| 2014 | 13284 | 240 | 0.0181 | 508.855 | 2296 |

### 3. The customer's earlier claims are inputs

A home claim in the previous year raises the year's home claim share about threefold; the insurer knows it at the renewal. Rows: the customer-years from 2011 on.

| previous_year | rows | share_with_a_home_claim_cost |
|---|---|---|
| home claim | 2477 | 0.0602 |
| none | 80174 | 0.0172 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `past_home_claims` (r0f0 4.92% of the train rows other than 0.0, 10.12% of the test rows); `past_motor_claims` (r2f0 2.55% of the train rows other than 0.0, 3.96% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `task_time_on_few_unique`: Yearly renewals over five policy years (2010-2014), so the three test windows train on two to four earlier years; the panel has no finer time (Andrej, 2026-11-02).
- `task_target_value_dominant`: Zero-inflated by nature: 98.2% of customer-years have no home claim cost, a real no-claim year and not a placeholder (Andrej, 2026-11-02).
- `splits_dimensions_off_protocol`: Three windows, against the 9 an IID split of 122,935 customer-years would get: the release has five policy years, and a 2011 window would train on 2010 alone, 32.8% of the rows (Andrej, 2026-11-19).

## Data checks

### Feature summary

<details>
<summary>Show the table (20 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Car_2ndDriver_M | category | 0 | 0 | 2 | no, yes |
| metro_code | category | 0 | 0 | 2 | rural, urban or metropolitan |
| Policy_PaymentMethodA | category | 0 | 0 | 2 | annual, monthly |
| Policy_PaymentMethodH | category | 0 | 0 | 2 | annual, monthly |
| appartment | category | 0 | 0 | 2 | apartment, house |
| prev_home_claims | float64 | 40284 | 32.77 | 4 | 0.0, 1.0, 2.0, 3.0 |
| prev_home_claim_cost | float64 | 40284 | 32.77 | 1195 | 0.0, 59.09, 63.46, 64.1, 64.56, 77.96, 69.72, 400.0, 134.1, 73.93 |
| prev_motor_claims | float64 | 40284 | 32.77 | 6 | 0.0, 1.0, 2.0, 3.0, 4.0, 6.0 |
| prev_motor_claim_cost | float64 | 40284 | 32.77 | 520 | 0.0, 882.0, 1764.0, 917.0, 184.0, 180.0, 36.93, 32.22, 2646.0, 83.6 |
| past_home_claims | float64 | 40284 | 32.77 | 6 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0 |
| past_motor_claims | float64 | 40284 | 32.77 | 8 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0 |
| Car_power_M | float64 | 0 | 0 | 281 | 90.0, 110.0, 75.0, 100.0, 60.0, 115.0, 105.0, 140.0, 150.0, 136.0 |
| Insuredcapital_content_re | float64 | 0 | 0 | 20041 | 10.309, 9.9035, 10.5967, 10.1267, 9.7982, 10.3385, 10.8198, 10.0859, 10.3682, 1… |
| Insuredcapital_continent_re | float64 | 0 | 0 | 25065 | 11.5129, 11.4076, 11.1563, 11.2898, 11.6953, 11.9184, 12.2061, 11.0021, 11.2253… |
| Client_Seniority | float64 | 0 | 0 | 6213 | 6.2505, 6.0835, 7.5866, 6.5024, 8.0849, 5.5852, 5.8371, 5.9986, 7.4196, 7.5044 |
| log1p_home_claim_cost | float64 | 0 | 0 | 1883 | 0.0, 4.0958, 4.166, 4.3166, 4.1534, 4.2587, 4.3689, 4.2985, 4.1759, 4.1254 |
| Age_client | int64 | 0 | 0 | 75 | 53, 55, 59, 54, 65, 58, 56, 57, 60, 61 |
| age_of_car_M | int64 | 0 | 0 | 40 | 0, 9, 10, 11, 8, 12, 7, 13, 14, 6 |
| num_policiesC | int64 | 0 | 0 | 2 | 1, 0 |
| policy_year | int64 | 0 | 0 | 5 | 2010, 2011, 2012, 2013, 2014 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 98.22 | 7.78 | 7.389 | 0.513 | 0.059 | log1p | 11817.3 | 14248.3 | exponential |

### Numeric features

<details>
<summary>Show the table (15 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Age_client | 122935 | 59.6659 | 12.9486 | 18 | 95 |
| age_of_car_M | 122935 | 8.84961 | 6.21419 | 0 | 68 |
| Car_power_M | 122935 | 111.532 | 44.4137 | 4 | 560 |
| num_policiesC | 122935 | 0.81055 | 0.391867 | 0 | 1 |
| Insuredcapital_content_re | 122935 | 10.3289 | 0.706365 | 2.4248 | 14.4458 |
| Insuredcapital_continent_re | 122935 | 11.4803 | 0.917154 | 5.73667 | 15.3646 |
| Client_Seniority | 122935 | 10.2652 | 5.07837 | 5.00205 | 44.7064 |
| prev_home_claims | 82651 | 0.0316512 | 0.185016 | 0 | 3 |
| prev_home_claim_cost | 82651 | 7.05005 | 179.057 | 0 | 27279.8 |
| prev_motor_claims | 82651 | 0.0252024 | 0.184535 | 0 | 6 |
| prev_motor_claim_cost | 82651 | 20.226 | 328.464 | 0 | 27841.1 |
| past_home_claims | 82651 | 0.0650567 | 0.279815 | 0 | 5 |
| past_motor_claims | 82651 | 0.0481059 | 0.277155 | 0 | 7 |
| policy_year | 122935 | 2011.46 | 1.35246 | 2010 | 2014 |
| log1p_home_claim_cost | 122935 | 0.0944372 | 0.715967 | 0 | 10.2139 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| Car_2ndDriver_M | 1 | no | 105909 | 86.15 |
| Car_2ndDriver_M | 2 | yes | 17026 | 13.85 |
| Policy_PaymentMethodA | 1 | annual | 94744 | 77.07 |
| Policy_PaymentMethodA | 2 | monthly | 28191 | 22.93 |
| Policy_PaymentMethodH | 1 | annual | 113802 | 92.57 |
| Policy_PaymentMethodH | 2 | monthly | 9133 | 7.43 |
| appartment | 1 | apartment | 77378 | 62.94 |
| appartment | 2 | house | 45557 | 37.06 |
| metro_code | 1 | rural | 102824 | 83.64 |
| metro_code | 2 | urban or metropolitan | 20111 | 16.36 |

## Build

| field | value |
|---|---|
| uuid | 01a27286-544c-701e-9e31-b0898e7c1e29 |
| checksum | v2:7424e074316f428f7fb084f6573b10ab64a697e1af589867e948abba8636b2c7 |
| built_at | 2026-12-14T03:09:06+00:00 |
| path | spanish_homeowners_motor_insurance_2010_2014/01a27286-544c-701e-9e31-b0898e7c1e29 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
