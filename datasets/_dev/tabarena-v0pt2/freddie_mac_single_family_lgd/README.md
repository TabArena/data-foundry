---
report_format: data-foundry-report-v2
unique_name: freddie_mac_single_family_lgd
container_format: 2
checksum: v2:03325fd3b893d11d31fb76050407bed6a1b43fd79efd6e3072c6c7b1f95b8852
build: null
build_stale: false
raw_files:
  historical_data_1999.zip: cbfce3ef41da1e06fb6de07d07523e53076461913dd8cc4fdbac0700b87f1570
  historical_data_2000.zip: 6d9380887ccebefa70cfbc9f7a301535a3a7a6c2574fa884bcbb8bdefa8a392c
  historical_data_2001.zip: 2a1d4c69cffb666bd95dfbf7ebd89a72158ab01abf91119552e2e91853b26df1
  historical_data_2002.zip: 58a1ea4966cfff024e5f2b5522c7c225ce5822cc510fa8fb7d761b9e5a54d593
  historical_data_2003.zip: de896211b172c8954aa0b3023222cc967f6bdc1523c17c96e89b86ae008dddd8
  historical_data_2004.zip: cfdfb2ed6330583f5039587e1e0c5f1006645597352ef6c0e1220160b90d9bb8
  historical_data_2005.zip: ba6e0e0a4953c1fe0d3edf1c158afce4827b0fdcb68e8c5b8100b8085a760e07
  historical_data_2006.zip: d328ed906b54e3372cdb624194989d7540aa554adeda0ba05860e0533833fcd0
  historical_data_2007.zip: f79627751bd74beeda746d0b32c8e6a917f1cd3ceeb92a93cbec57387b0c1217
  historical_data_2008.zip: ebb1ad0c5bdec3eea37a14cc4de7e95e87fbddf21faf80298b350c4e65adab84
  historical_data_2009.zip: a866b5c50c505ec1e1250d031c2dcfaf99ef26455ce65afd5f01e36146645dbd
  historical_data_2010.zip: 32afdccca6c41b633c9f64e78f5c2e7bc0d6412f7abfc394640368a1374bbe35
  historical_data_2011.zip: 7609bfb36b5622d627e0134753dc5d05cf081ba82e44ca19663dd1ff6e79be2f
  historical_data_2012.zip: 9602a6737206eb314144eb8ca83baaeb2ac753b012c2250a1942c0b8d374caf4
  historical_data_2013.zip: d547012c770eb743e578f460c40aa21d2e76c6e6c433870580b254949c4cd94a
  historical_data_2014.zip: 217bd4af5bdf63d3665d6b7d43b47041e7059180295c5c43b838a2c8c96ce8e7
  historical_data_2015.zip: 1c9f0204410a78e5db07abd39614baeecfc29fd61509ec7e44a018c8a8436ed1
  historical_data_2016.zip: ccec3ff38049291424af12ac7f77b9b3b78eb9cb833674e44c30ba7af04bb5cc
  historical_data_2017.zip: b65713c579cba342085e404c446d8b254be0fa93d7f52668ac62935d2b975b2f
  historical_data_2018.zip: 072c5a8982f5dbeaa1c42cdf451025b9e342a05c436a1600603c4c4fb838568a
  historical_data_2019.zip: 29ce1edd46e3bf035e67c64b2ca1f9be4c76df0c52a5de2e0c6a98ef8957fcf5
  historical_data_2020.zip: 0ffc6e5920af9f342d7918de01bc0f1d76d3511a27b84d437b4f78f8d8c71d26
  historical_data_2021.zip: 8d92b139b126c594e21f5236b0092e4ee37fd7f5991d8d9ef2ea3304f30e592e
  historical_data_2022.zip: 54c6ebe95a16ea4265a3ce61b54243c235dc076374d7524906021bdb5a31b55e
  historical_data_2023.zip: 7a50c01f845f3d0b8726333a8be0b01883751ab67afccdd483d337dbc91ce5ec
  historical_data_2024.zip: 1c62444ef6682ccc39e098994e10860ce41d5eb11e6284db619ef1d9422b2eea
  historical_data_2025.zip: 1385e390d17114837d905202d42050ceb26c8670f12b70cbd0810f309af4c103
  historical_data_2026.zip: 507ea11df9186e991ea555bfd7174a374f32c5a24604e025e242a312a13fb03a
  hpi_at_3zip.xlsx: 1d9921e4d44f34d3e18c3ac43405d01ccc63b87fe20f174c07cfe4f0cb01ffc5
  hpi_at_state.csv: 1df21673c8bf7d9607711e7d05ff265daae4c8993f3c4ded5adfbd1a466501dd
data:
  n_rows: 587200
  n_features: 42
  dtypes:
    category: 21
    datetime64[ns]: 2
    float64: 16
    int64: 4
  n_test_dataset_rows: null
task:
  target: lgd
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: default_month
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'A credit-risk holder refits its LGD model once a year and estimates the
    loss of each loan that defaults in

    the next year, knowing the losses disclosed before the refit (PAN.when: after
    the panel; PAN.units: the same

    and new loans; PAN.calendar: shared months; the default month is recorded; L-ORDER.windows).
    One calendar

    year of default months per window, the refit cadence of an annual model review
    (assumed; the source gives

    none, for the curator''s sign-off, SPLIT-12). Each train side keeps only the defaults
    whose loss was disclosed

    (the zero-balance month plus three months) before the window starts, the deployed
    model''s own position

    (SPLIT-10); no further gap. The defaults of the last one to two years before a
    window therefore train only

    when they were disposed fast and cheaply: in the 2022 window the 2020-2021 defaults
    that train have a mean

    LGD of 0.13, against 0.27 for the same default months read in 2026; such rows
    are 0.3% to 9.6% of each train

    side. Nine consecutive years walking back from 2022, the newest year whose defaults
    are mostly resolved at the

    June 2026 cutoff (12.5% still open in the sample files), the count an IID split
    of these rows would get

    (SPLIT-15): 2014 to 2022 hold the end of the crisis wave, the calm years and the
    COVID forbearance years

    2020-2022. The windows hold 29,821 test rows (2014) down to 3,207 and 3,237 (2021,
    2022), and the newest have

    a lower mean LGD (0.26 to 0.28, against 0.49 on their train sides). An earlier
    window (2013, 2012) would keep

    73% and 63% of the rows before it but only 49% and 35% with the label known. 411
    defaults of 2013 or earlier

    whose loss was disclosed only after January 2022 train no window and are tested
    in none.'
  n_train:
    min: 358934
    max: 568339
  n_test:
    min: 3207
    max: 29821
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    splits_feature_missing_in_test: 'Accepted (Andrej, 2026-12-17, review issues 5
      A and 6 A): the disaster-delinquency and borrower-assistance-plan flags are
      not recorded before January 2014 (user guide) and missing there; ELTV is filled
      only from April 2017; the windows before them meet the columns in test only,
      and later windows learn them from earlier rows (as fremtpl2).'
decisions: []
---

# freddie_mac_single_family_lgd

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `lgd`, scored with `rmse` on temporal splits by `default_month`. 587,200 rows and 42 features. Source: Other (2026).

Not built yet. The current definition gives checksum `v2:03325fd3b893d11d31fb76050407bed6a1b43fd79efd6e3072c6c7b1f95b8852`.

## In brief

**Question.** When a US mortgage held by Freddie Mac goes 90 days past due, what share of its balance will be lost if the loan ends in a foreclosure or distressed sale?

**Use case.** When a loan defaults, the holder of its credit risk (Freddie Mac, or an investor in its risk-transfer deals) estimates the loss severity, the share of the balance lost if the loan is liquidated, for its reserve, capital and deal pricing; the chance of liquidation is a separate model (expected loss = probability of liquidation times severity).

**One row.** One fixed-rate single-family mortgage of Freddie Mac's Standard loan-level dataset (every loan it acquired from 1999) that went 90 days past due and was later disposed of in a credit event: a third-party sale, short sale or charge-off, REO sale or whole-loan sale.

**Predicted.** Loss severity: Freddie Mac's Actual Loss (balance plus delinquent interest and expenses, minus sale proceeds and recoveries) over the balance removed at disposition, winsorised to [-1, 2], months to years after the default.

**Known at prediction time.** The loan's terms and borrower at origination (credit score, LTV, debt-to-income, rate, purpose, property, state and area, seller) and its state in the default month: balance, age, rate, modification, deferral and assistance flags, servicer, from April 2017 Freddie Mac's estimated current LTV, and a current LTV updated with FHFA's house price index of the loan's ZIP area.

**What the test data stands for.** Each of the default years 2014 to 2022, trained on the earlier defaults whose losses were disclosed when the year began.

**Our changes to the source.** We build the task from the monthly records: the default month and the loan's state then, the target as Actual Loss over the removal balance, winsorised to [-1, 2]; we add a current LTV from FHFA's house price index; loans repurchased for defects, loans whose default month is the REO acquisition and defaults too recent to be resolved are left out.

> **Use case fit: direct (the rows, features and split mirror the use case).** The rows are the liquidated defaults a severity model is fitted on, the inputs are what the holder knows in the default month, the target is the agency's own loss and the split runs by default year; which defaults are liquidated is the separate liquidation model, not this task.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/freddie_mac_single_family_lgd.md`](../../../../curation/records/freddie_mac_single_family_lgd.md)
- The original source: <https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset>
- A part of the data (FHFA's quarterly all-transactions house price indexes (2026Q3 release), joined by area and quarter): <https://www.fhfa.gov/data/hpi/datasets>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/freddie_mac_single_family_lgd/`. To get them:

```text
Freddie Mac's Single-Family Loan-Level Dataset is downloaded from Clarity Data Intelligence after a free
registration and sign-in (https://capitalmarkets.freddiemac.com/clarity; the dataset page
https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset links to it). In Clarity, the Data Download
section of the Single-Family Loan-Level Dataset (https://claritydownload.fmapps.freddiemac.com/CRT/#/sflld)
lists the Standard Dataset's full files by origination year, historical_data_YYYY.zip, each holding one zip per
origination quarter (historical_data_YYYYQn.zip) with orig_YYYYQn.txt (origination) and perf_YYYYQn.txt
(monthly performance), pipe-delimited and without a header. Download every year, 1999 to 2026, into the
warehouse folder, without unzipping:

local-data-warehouse/freddie_mac_single_family_lgd/historical_data_1999.zip ... historical_data_2026.zip

The files used (downloaded 2026-12-16 and 2026-12-17) are release 48: the newest monthly reporting period is
June 2026 (the performance cutoff); originations from January 1999 to June 2026 (2026: Q1 and Q2 only). 28 zips,
43.65 GB (110 quarters, about 350 GB unzipped). sha256:

historical_data_1999.zip cbfce3ef41da1e06fb6de07d07523e53076461913dd8cc4fdbac0700b87f1570
historical_data_2000.zip 6d9380887ccebefa70cfbc9f7a301535a3a7a6c2574fa884bcbb8bdefa8a392c
historical_data_2001.zip 2a1d4c69cffb666bd95dfbf7ebd89a72158ab01abf91119552e2e91853b26df1
historical_data_2002.zip 58a1ea4966cfff024e5f2b5522c7c225ce5822cc510fa8fb7d761b9e5a54d593
historical_data_2003.zip de896211b172c8954aa0b3023222cc967f6bdc1523c17c96e89b86ae008dddd8
historical_data_2004.zip cfdfb2ed6330583f5039587e1e0c5f1006645597352ef6c0e1220160b90d9bb8
historical_data_2005.zip ba6e0e0a4953c1fe0d3edf1c158afce4827b0fdcb68e8c5b8100b8085a760e07
historical_data_2006.zip d328ed906b54e3372cdb624194989d7540aa554adeda0ba05860e0533833fcd0
historical_data_2007.zip f79627751bd74beeda746d0b32c8e6a917f1cd3ceeb92a93cbec57387b0c1217
historical_data_2008.zip ebb1ad0c5bdec3eea37a14cc4de7e95e87fbddf21faf80298b350c4e65adab84
historical_data_2009.zip a866b5c50c505ec1e1250d031c2dcfaf99ef26455ce65afd5f01e36146645dbd
historical_data_2010.zip 32afdccca6c41b633c9f64e78f5c2e7bc0d6412f7abfc394640368a1374bbe35
historical_data_2011.zip 7609bfb36b5622d627e0134753dc5d05cf081ba82e44ca19663dd1ff6e79be2f
historical_data_2012.zip 9602a6737206eb314144eb8ca83baaeb2ac753b012c2250a1942c0b8d374caf4
historical_data_2013.zip d547012c770eb743e578f460c40aa21d2e76c6e6c433870580b254949c4cd94a
historical_data_2014.zip 217bd4af5bdf63d3665d6b7d43b47041e7059180295c5c43b838a2c8c96ce8e7
historical_data_2015.zip 1c9f0204410a78e5db07abd39614baeecfc29fd61509ec7e44a018c8a8436ed1
historical_data_2016.zip ccec3ff38049291424af12ac7f77b9b3b78eb9cb833674e44c30ba7af04bb5cc
historical_data_2017.zip b65713c579cba342085e404c446d8b254be0fa93d7f52668ac62935d2b975b2f
historical_data_2018.zip 072c5a8982f5dbeaa1c42cdf451025b9e342a05c436a1600603c4c4fb838568a
historical_data_2019.zip 29ce1edd46e3bf035e67c64b2ca1f9be4c76df0c52a5de2e0c6a98ef8957fcf5
historical_data_2020.zip 0ffc6e5920af9f342d7918de01bc0f1d76d3511a27b84d437b4f78f8d8c71d26
historical_data_2021.zip 8d92b139b126c594e21f5236b0092e4ee37fd7f5991d8d9ef2ea3304f30e592e
historical_data_2022.zip 54c6ebe95a16ea4265a3ce61b54243c235dc076374d7524906021bdb5a31b55e
historical_data_2023.zip 7a50c01f845f3d0b8726333a8be0b01883751ab67afccdd483d337dbc91ce5ec
historical_data_2024.zip 1c62444ef6682ccc39e098994e10860ce41d5eb11e6284db619ef1d9422b2eea
historical_data_2025.zip 1385e390d17114837d905202d42050ceb26c8670f12b70cbd0810f309af4c103
historical_data_2026.zip 507ea11df9186e991ea555bfd7174a374f32c5a24604e025e242a312a13fb03a

FHFA's quarterly all-transactions house price indexes, from https://www.fhfa.gov/data/hpi/datasets (no
registration), into the same folder: the three-digit ZIP index
https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_at_3zip.xlsx and the state index
https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_at_state.csv. The files used (downloaded 2026-12-17)
run to 2026Q3; FHFA revises earlier quarters with each release, so a later download gives slightly different
values. sha256:

hpi_at_3zip.xlsx 1d9921e4d44f34d3e18c3ac43405d01ccc63b87fe20f174c07cfe4f0cb01ffc5 (3,217,809 bytes)
hpi_at_state.csv 1df21673c8bf7d9607711e7d05ff265daae4c8993f3c4ded5adfbd1a466501dd (188,900 bytes)

`_prepare_raw_files` unpacks one quarter at a time into `_parts/` (deleted after each quarter), writes
credit_event_loans.parquet and default_outcomes.parquet into the same folder once (about an hour on 48 CPUs),
and leaves the zips as they are.
```

<details>
<summary>The 30 raw files the sources name</summary>

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `historical_data_1999.zip` | Other publication | 903,388,227 |  | `cbfce3ef41da1e06` |
| `historical_data_2000.zip` | Other publication | 285,909,638 |  | `6d9380887ccebefa` |
| `historical_data_2001.zip` | Other publication | 1,387,249,168 |  | `2a1d4c69cffb666b` |
| `historical_data_2002.zip` | Other publication | 2,169,279,430 |  | `58a1ea4966cfff02` |
| `historical_data_2003.zip` | Other publication | 4,454,723,689 |  | `de896211b172c895` |
| `historical_data_2004.zip` | Other publication | 1,885,897,368 |  | `cfdfb2ed6330583f` |
| `historical_data_2005.zip` | Other publication | 1,795,383,165 |  | `ba6e0e0a4953c1fe` |
| `historical_data_2006.zip` | Other publication | 1,110,320,941 |  | `d328ed906b54e337` |
| `historical_data_2007.zip` | Other publication | 1,098,819,851 |  | `f79627751bd74bee` |
| `historical_data_2008.zip` | Other publication | 920,354,384 |  | `ebb1ad0c5bdec3ee` |
| `historical_data_2009.zip` | Other publication | 2,049,217,181 |  | `a866b5c50c505ec1` |
| `historical_data_2010.zip` | Other publication | 1,889,176,655 |  | `32afdccca6c41b63` |
| `historical_data_2011.zip` | Other publication | 1,521,033,073 |  | `7609bfb36b5622d6` |
| `historical_data_2012.zip` | Other publication | 2,838,516,899 |  | `9602a6737206eb31` |
| `historical_data_2013.zip` | Other publication | 2,488,282,633 |  | `d547012c770eb743` |
| `historical_data_2014.zip` | Other publication | 1,201,728,309 |  | `217bd4af5bdf63d3` |
| `historical_data_2015.zip` | Other publication | 1,611,275,536 |  | `1c9f0204410a78e5` |
| `historical_data_2016.zip` | Other publication | 1,837,378,647 |  | `ccec3ff380492914` |
| `historical_data_2017.zip` | Other publication | 1,255,648,231 |  | `b65713c579cba342` |
| `historical_data_2018.zip` | Other publication | 855,044,684 |  | `072c5a8982f5dbea` |
| `historical_data_2019.zip` | Other publication | 1,155,462,072 |  | `29ce1edd46e3bf03` |
| `historical_data_2020.zip` | Other publication | 3,382,545,364 |  | `0ffc6e5920af9f34` |
| `historical_data_2021.zip` | Other publication | 3,471,527,236 |  | `8d92b139b126c594` |
| `historical_data_2022.zip` | Other publication | 1,097,961,071 |  | `54c6ebe95a16ea42` |
| `historical_data_2023.zip` | Other publication | 447,361,578 |  | `7a50c01f845f3d0b` |
| `historical_data_2024.zip` | Other publication | 342,591,905 |  | `1c62444ef6682ccc` |
| `historical_data_2025.zip` | Other publication | 172,065,990 |  | `1385e390d1711483` |
| `historical_data_2026.zip` | Other publication | 24,660,080 |  | `507ea11df9186e99` |
| `hpi_at_3zip.xlsx` | FHFA's quarterly all-transactions house price indexes (2026Q3 release), joined by area and quarter | 3,217,809 |  | `1d9921e4d44f34d3` |
| `hpi_at_state.csv` | FHFA's quarterly all-transactions house price indexes (2026Q3 release), joined by area and quarter | 188,900 |  | `1df21673c8bf7d96` |

</details>

On first use, `_prepare_raw_files` writes `credit_event_loans.parquet`, `default_outcomes.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/freddie_mac_single_family_lgd   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/freddie_mac_single_family_lgd   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset |
| year | 2026 |
| domain | finance |
| license | Freddie Mac Terms and Conditions for the Single-Family Loan-Level Dataset (version effective November 2025): use for internal purposes and for academic or research purposes; research results and derived products may be made public only for noncommercial purposes and only if they cannot be used to derive or recreate any part of the dataset; no licensing, distributing or re-posting of the dataset or derived products to third parties without a separate licence and distribution agreement (https://capitalmarkets.freddiemac.com/crt/docs/pdfs/fre_terms_conditions_sflld.pdf). |
| data_tags | Non-IID, Temporal, Spatial |
| reference | freddiemac2013sflld |
| part: FHFA's quarterly all-transactions house price indexes (2026Q3 release), joined by area and quarter | Other (2026): https://www.fhfa.gov/data/hpi/datasets; license: None stated; FHFA's House Price Index is a work of a US federal agency (no copyright in the US, 17 U.S.C. 105). |
| rows x columns | 587,200 x 43 |
| task.target | lgd |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | default_month |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | Freddie Mac releases data and sets no task or metric. Baesens et al. 2026 (arXiv 2605.18147, LGD1) call R² the primary LGD metric and rank on it, on a target and predictions clipped to [0, 1]; our target keeps gains and losses above the balance up to [-1, 2] (MET-3), and within a fold R² ranks models as RMSE does, so the fallback rmse, unweighted: each liquidated loan counts once, as a default-weighted severity. |

<details>
<summary>Feature types: 21 categorical, 0 string, 2 datetime</summary>

- categorical (21): `first_time_homebuyer`, `msa`, `occupancy_status`, `channel`, `prepayment_penalty`, `property_state`, `property_type`, `postal_code`, `loan_purpose`, `seller_name`, `super_conforming`, `special_eligibility_program`, `harp_indicator`, `property_valuation_method`, `modification_flag_at_default`, `step_rate_indicator_at_default`, `payment_deferral_at_default`, `disaster_delinquency_at_default`, `borrower_assistance_plan_at_default`, `mi_cancellation_at_default`, `servicer_name_at_default`
- string (0): none
- datetime (2): `default_month`, `first_payment_date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{freddiemac2013sflld,
  title = {Single-Family Loan-Level Dataset},
  author = {{Freddie Mac}},
  year = {2026},
  howpublished = {\url{https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset}},
  note = {First released March 2013; loan-level Actual Loss from the July 2016 refresh; General User Guide, release 48}
}
```

</details>

## Sample rows

The first 5 of 587,200 rows of the final frame (the oldest rows: the frame is sorted by `default_month`); 12 of 43 columns, the target first. Cells are cut at 40 characters.

| lgd | credit_score | first_payment_date | first_time_homebuyer | msa | mi_pct | n_units | occupancy_status | original_cltv | original_dti | original_upb | original_ltv |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.434266 | 748 | 1999-03-01 00:00:00 | no | 40140 | 25 | 1 | primary residence | 97 | 28 | 83000 | 97 |
| -0.0865985 | nan | 1999-03-01 00:00:00 | no | 35644 | 25 | 2 | primary residence | 90 | 38 | 212000 | 90 |
| 0.231968 | 660 | 1999-03-01 00:00:00 | yes | 28140 | 25 | 1 | primary residence | 95 | 41 | 43000 | 95 |
| 0.515829 | 599 | 1999-04-01 00:00:00 | no | 47644 | 0 | 1 | primary residence | 74 | 37 | 50000 | 74 |
| 0.422514 | 714 | 1999-02-01 00:00:00 | no | nan | 0 | 1 | primary residence | 74 | 9 | 99000 | 74 |

## Curation notes

We start with the full Standard Dataset of Freddie Mac's Single-Family Loan-Level Dataset (release 48, performance cutoff June 2026): orig_YYYYQn.txt and perf_YYYYQn.txt for every origination quarter from 1999Q1 to 2026Q2, every fixed-rate loan Freddie Mac acquired (49,483,298 loans; the release's "approximately 56 million" counts the Non-Standard Dataset too), with every monthly record up to the loan's termination or the cutoff. 2,187,233 of them reached 90 days past due at least once.

- Prediction point: the default month, the month a loan's last spell of 90 or more days past due begins before its disposition (delinquency status 03 or more). The holder of the credit risk then estimates the loss for reserves, capital and the pricing of risk transfer (user guide: the data is to "help investors build more accurate credit performance models in support of ongoing credit risk-sharing initiatives"). Nothing from the months between the default and the disposition is a feature (LEAK-10).
- The default month is the start of the last spell: 144,015 of the 638,629 credit events with a spell (22.6%) had more than one 90-day spell (median 23 months between the first and the last), and the last one is the spell that led to the loss. In 578,932 of the 587,200 rows the delinquency status in the default month is 03; 8,268 enter the spell at 4 or more months past due (a gap in the monthly reports). 600 enter it at REO acquisition, with no 90-day month the holder saw before the property became REO, and are dropped as the loans without a spell are (review issue 4 B, Andrej 2026-12-17).
- Rows: the files hold 646,307 credit events (zero-balance codes 02, 03, 09, 15) and 129,956 defects (code 96). Dropped: 40,004 credit events with a defect settlement (Actual Loss null); 7,353 credit events without any 90-day spell (7,347 short sales or charge-offs, code 03; no default month the holder would see); 1,722 with Actual Loss null and no defect settlement (the user guide leaves it null for loans disposed within the three months before the cutoff); 306 whose balance removed at disposition is under $1,000 (the loss is then mostly expenses on a balance already paid down); 9,122 defaulting after December 2022 (below). 600 whose default month is the REO acquisition (above). 587,200 rows remain.
- Target: `lgd` = Actual Loss / Zero Balance Removal UPB, the user guide's Actual Loss = (Zero Balance Removal UPB + Net Sale Proceeds) + Delinquent Accrued Interest + Expenses + MI Recoveries + Non-MI Recoveries (recoveries negative), which the components rebuild to the cent on all 19,681 disclosed losses of the sample files; modification costs are not in it. As published it runs from -23.13 to 34.42 (mean 0.481, median 0.449, 4.0% below 0, 8.0% above 1), and the 1,205 rows outside [-2, 2], mostly small balances, carried most of the newest windows' squared error (70% in 2022). Winsorised to [-1, 2] (review issue 3 C, Andrej 2026-12-17; Baesens et al. 2026 clip to [0, 1], An & Cordell drop the extremes): 148 rows set to -1 and 1,175 to 2 (0.2%); mean 0.479, median 0.449, 3.9% below 0, 8.0% above 1. The numerator is Freddie Mac's Actual Loss as published, delinquent accrued interest and MI recoveries included (review issue 11 A), and the denominator the balance removed at disposition, Freddie Mac's own ratio and the published studies' "UPB at liquidation" (review issue 7 A). The removal UPB differs from the UPB in the default month by more than 1% on 4.1% of the rows.
- Population, open for the curator (USE-5): of the 2,187,233 loans that ever reached 90 days past due, 600,188 ended in a credit event with Actual Loss, 39,802 in a credit event later found defective, 1,722 in a credit event whose loss is not yet disclosed, 56,672 in a defect, 796,278 prepaid, 177,887 were sold as reperforming loans (code 16, no loss disclosed), and 514,684 had no zero balance at the cutoff (cured and active, or still delinquent). The holder does not know at default which loans will cure, so the task is loss severity given a credit event, the severity leg of expected loss = probability of liquidation x severity that the published studies on this release model (An & Cordell: liquidated loans, repurchases left out), with `fit="direct"` and no `Selection Bias`: the label exists only for liquidated loans (review issue 2 A, Andrej 2026-12-17).
- Newest default month kept: December 2022 (LAST_DEFAULT_MONTH). In the sample files of the same release, 12.5% of the defaults whose last spell began in 2022 were still 90 or more days past due at the cutoff, against 22% for 2023, 54% for 2024 and 96% for 2025; the resolved ones of those years lean to quick dispositions (the median time from default to disposition is 15 months for 2024 and 6 for 2025, against 17-25 months for 2017-2022; LEAK-24, SPLIT-9).
- Time: `default_month` orders and splits the rows and is a feature (the holder knows it). `loss_known_month`, the zero-balance month plus the three-month disclosure lag (FAQ: "Loss information is populated after a 90-day lag based on the Zero Balance Date"), is a split input only (`label_known_on`): each train side holds only the defaults whose loss was disclosed before its window begins.
- Note: Freddie Mac updates a disposed loan's loss in later releases when trailing expenses or recoveries arrive (user guide, "Actual Loss": they "will be updated in subsequent data refreshes"), and 40,004 credit events lose their loss to a defect found later (in the sample files, 56% of them more than 3 months after the disposition), so the newest losses may still move or drop out, and a model refit in the past saw the first-disclosed values; with one release at hand this cannot be sized.
- Features at default: the current UPB, delinquency status, loan age, remaining months, current interest rate, non-interest-bearing (deferred) UPB, cumulative modification cost, the modification, step-rate, payment-deferral, disaster-delinquency, borrower-assistance-plan and MI-cancellation flags, the servicer name, the estimated LTV (ELTV) from Freddie Mac's AVM, and the mark-to-market LTV (below).
- Mark-to-market LTV (`mtm_ltv_at_default`, added on Andrej's ask, 2026-12-17; the input every published severity model on this release uses and the panel's domain practitioner asked for): the current UPB in the default month over the property's value at origination (original UPB / original LTV) moved by FHFA's quarterly all-transactions house price index from the origination quarter (in the loan id) to the newest quarter released when the default month began (released about two months after the quarter's end, HPI_RELEASE_LAG_MONTHS); the index of the loan's three-digit ZIP area (FHFA substitutes the MSA or the state's non-metro index where a ZIP area has few sales), else its state. Missing on 1,370 rows (0.2%: no current UPB or original LTV); median 81.7, above 100 on 22.3% of the rows, peaking at a median 91.0 for 2012 defaults and falling to 51.9 for 2022; where ELTV is filled (34,434 rows) the two correlate at 0.83 (medians 67.0 and 65.3).
- Potential leak, kept on purpose: FHFA revises the earlier quarters of its index with every release, and the files are today's (2026Q3) release, so the index ratio of a past default month is a later estimate than the holder had; FHFA keeps no older releases. Archived copies of its state file (19 releases, 2014Q1-2021Q4) size the effect on 56,544 test rows: the release the holder had moves the ratio by a median 1.5% (99th percentile 3.2%) and the LTV by a median 1.0 point (99th percentile 2.9), today's release giving about 1 point more on average, against a spread of the feature of about 26 points; the state index stands for the ZIP index, whose old releases are not archived (record's review, issue 12).
- Recording breaks (`splits_feature_missing_in_test` for ELTV and the two flags, accepted with review issues 5 A and 6 A, Andrej 2026-12-17): ELTV is 999 (not available) on every monthly record up to March 2017 and filled from April 2017 (on 79% of the rows defaulting from then on), so it is missing on 94% of the rows and on 96% of the newest window's train side. The disaster-delinquency and borrower-assistance-plan flags are filled only from 2014 (user guide: "Only populated for January 2014 and following periods"); their empty values before January 2014 are "not recorded" and become missing (470,097 rows, 80%, all on train sides; LEAK-25), as the MI-cancellation 7 does before 2015. The MI-cancellation indicator is 7 (not applicable) on every record before 2015.
- Potential leak, kept on purpose (review issue 10 B, Andrej 2026-12-17): ELTV comes from Freddie Mac's AVM, whose enhancements "may also impact the estimated value of a property over time"; past months may be later estimates; one release cannot test it; compare the same loan-months in an older release to settle it.
- Left out: the monthly DDLPI (filled on 0.1% of the monthly records before 2019 and at most 2.5% after; the months past due are in the delinquency status); the bankruptcy cramdown costs (filled only from October 2025, at the disposition).
- Features at origination: every field of the origination file but the loan id, the pre-HARP loan id (an identifier; the HARP indicator stays; 25 of the 61,684 HARP loans among the credit events and defects have their pre-HARP loan among them too), the maturity date (the first payment date plus the term less one month on every loan), the amortization type and the interest-only indicator (FRM and N on every loan) and VantageScore 4.0 (reported only for loans originated in 2026).
- Proxy missing values from the user guide's codes become missing (9999 credit scores, 999 LTV, CLTV, DTI, MI percentage and ELTV, 99 units and borrowers, 9, 99 and 7 category codes, postal code 000, delinquency XX), and the category codes become the user guide's words (CLEAN-12); an empty monthly flag means not modified, no deferral, no plan. Coding changes in the origination fields: LTVs above 105% appear only for HARP refinances from 2010 (the DTI of HARP loans is 999), counts of 3 or more borrowers only from 2018, and the property valuation method only from 2017 originations (7 before).
- Files left out: the sample files (sample_YYYY.zip, 50,000 loans per origination year; the task was first built on them: 19,141 rows, 97-220 in the 2020-2022 windows), the Non-Standard Dataset (historical_data_excl_*, other products in another layout, last refreshed in release 30) and the CRT dashboards.
- Note: Baesens et al. 2026 (arXiv 2605.18147) use this release as LGD1 (16,002 loans, 20 features, LGD clipped to [0, 1], ranked on R²); their recipe is not public, so this is our own construction.
- Note: the terms (version of 2025-11-03) allow internal and noncommercial research use and bar redistributing the data or derived products, so only this definition ships, built from each user's own download.

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 year, walking back from the newest data, newest first; train is all earlier data. Each train side keeps only the rows whose label was known (by `loss_known_month`) before its window starts. The test windows by `default_month`, as listed: 2022-01-01 to 2022-12-01 (3,237 test, 568,339 train rows); 2021-01-01 to 2021-12-01 (3,207 test, 562,741 train rows); 2020-01-01 to 2020-12-01 (6,878 test, 553,941 train rows); 2019-01-01 to 2019-12-01 (9,430 test, 539,383 train rows); 2018-01-01 to 2018-12-01 (10,891 test, 523,461 train rows); 2017-01-01 to 2017-12-01 (13,665 test, 500,396 train rows); 2016-01-01 to 2016-12-01 (17,430 test, 463,385 train rows); 2015-01-01 to 2015-12-01 (22,544 test, 415,583 train rows); 2014-01-01 to 2014-12-01 (29,821 test, 358,934 train rows).

A credit-risk holder refits its LGD model once a year and estimates the loss of each loan that defaults in
the next year, knowing the losses disclosed before the refit (PAN.when: after the panel; PAN.units: the same
and new loans; PAN.calendar: shared months; the default month is recorded; L-ORDER.windows). One calendar
year of default months per window, the refit cadence of an annual model review (assumed; the source gives
none, for the curator's sign-off, SPLIT-12). Each train side keeps only the defaults whose loss was disclosed
(the zero-balance month plus three months) before the window starts, the deployed model's own position
(SPLIT-10); no further gap. The defaults of the last one to two years before a window therefore train only
when they were disposed fast and cheaply: in the 2022 window the 2020-2021 defaults that train have a mean
LGD of 0.13, against 0.27 for the same default months read in 2026; such rows are 0.3% to 9.6% of each train
side. Nine consecutive years walking back from 2022, the newest year whose defaults are mostly resolved at the
June 2026 cutoff (12.5% still open in the sample files), the count an IID split of these rows would get
(SPLIT-15): 2014 to 2022 hold the end of the crisis wave, the calm years and the COVID forbearance years
2020-2022. The windows hold 29,821 test rows (2014) down to 3,207 and 3,237 (2021, 2022), and the newest have
a lower mean LGD (0.26 to 0.28, against 0.49 on their train sides). An earlier window (2013, 2012) would keep
73% and 63% of the rows before it but only 49% and 35% with the label known. 411 defaults of 2013 or earlier
whose loss was disclosed only after January 2022 train no window and are tested in none.

9 repeat(s) x 1 fold(s) with seed 4267; train 358,934 to 568,339 rows, test 3,207 to 29,821 rows. Prediction horizon: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 568339 | 3237 | 1999-05-01 00:00:00 | 2021-08-01 00:00:00 | 2022-01-01 00:00:00 | 2022-12-01 00:00:00 |
| 1 | 0 | 562741 | 3207 | 1999-05-01 00:00:00 | 2020-07-01 00:00:00 | 2021-01-01 00:00:00 | 2021-12-01 00:00:00 |
| 2 | 0 | 553941 | 6878 | 1999-05-01 00:00:00 | 2019-08-01 00:00:00 | 2020-01-01 00:00:00 | 2020-12-01 00:00:00 |
| 3 | 0 | 539383 | 9430 | 1999-05-01 00:00:00 | 2018-07-01 00:00:00 | 2019-01-01 00:00:00 | 2019-12-01 00:00:00 |
| 4 | 0 | 523461 | 10891 | 1999-05-01 00:00:00 | 2017-08-01 00:00:00 | 2018-01-01 00:00:00 | 2018-12-01 00:00:00 |
| 5 | 0 | 500396 | 13665 | 1999-05-01 00:00:00 | 2016-08-01 00:00:00 | 2017-01-01 00:00:00 | 2017-12-01 00:00:00 |
| 6 | 0 | 463385 | 17430 | 1999-05-01 00:00:00 | 2015-08-01 00:00:00 | 2016-01-01 00:00:00 | 2016-12-01 00:00:00 |
| 7 | 0 | 415583 | 22544 | 1999-05-01 00:00:00 | 2014-08-01 00:00:00 | 2015-01-01 00:00:00 | 2015-12-01 00:00:00 |
| 8 | 0 | 358934 | 29821 | 1999-05-01 00:00:00 | 2013-08-01 00:00:00 | 2014-01-01 00:00:00 | 2014-12-01 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows freddie_mac_single_family_lgd`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2022 - Dec 2022 | 3237 | 0.968 | mean 0.2684, median 0.1325, p10 0.006205, p90 0.7898 | mean 0.4854, median 0.4562, p10 0.0347, p90 0.9484 | 9.43 | disaster_delinquency_at_default (9.43), borrower_assistance_plan_at_default (9.… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.1304 |
| 1 | Jan 2021 - Dec 2021 | 3207 | 0.958 | mean 0.2754, median 0.1093, p10 -0.02368, p90 0.8506 | mean 0.4869, median 0.4615, p10 0.0387, p90 0.9422 | 9.996 | disaster_delinquency_at_default (10.00), borrower_assistance_plan_at_default (9… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.0677 |
| 2 | Jan 2020 - Dec 2020 | 6878 | 0.943 | mean 0.2597, median 0.1105, p10 0.0008832, p90 0.7391 | mean 0.4903, median 0.4624, p10 0.03406, p90 0.9541 | 10.22 | disaster_delinquency_at_default (10.22), borrower_assistance_plan_at_default (9… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.0869 |
| 3 | Jan 2019 - Dec 2019 | 9430 | 0.919 | mean 0.3029, median 0.1684, p10 0.01032, p90 0.7909 | mean 0.4875, median 0.4619, p10 0.0372, p90 0.9406 | 9.667 | borrower_assistance_plan_at_default (9.67), disaster_delinquency_at_default (9.… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.1984 |
| 4 | Jan 2018 - Dec 2018 | 10891 | 0.891 | mean 0.3632, median 0.2515, p10 0.02189, p90 0.8796 | mean 0.4902, median 0.4637, p10 0.03726, p90 0.9417 | 10.138 | disaster_delinquency_at_default (10.14), borrower_assistance_plan_at_default (1… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.1189 |
| 5 | Jan 2017 - Dec 2017 | 13665 | 0.852 | mean 0.3887, median 0.3093, p10 0.0262, p90 0.8789 | mean 0.4918, median 0.4678, p10 0.03583, p90 0.9473 | 10.88 | disaster_delinquency_at_default (10.88), borrower_assistance_plan_at_default (1… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.0975 |
| 6 | Jan 2016 - Dec 2016 | 17430 | 0.789 | mean 0.4216, median 0.3545, p10 0.02922, p90 0.9174 | mean 0.4871, median 0.4694, p10 0.03148, p90 0.9331 | 12.102 | borrower_assistance_plan_at_default (12.10), disaster_delinquency_at_default (1… | 5: n_units, original_loan_term, delinquency_status_at_default, ... | 0.0771 |
| 7 | Jan 2015 - Dec 2015 | 22544 | 0.708 | mean 0.4464, median 0.3859, p10 0.04002, p90 0.9379 | mean 0.471, median 0.4544, p10 0.02343, p90 0.9056 | 14.64 | disaster_delinquency_at_default (14.64), borrower_assistance_plan_at_default (1… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 0.0558 |
| 8 | Jan 2014 - Dec 2014 | 29821 | 0.611 | mean 0.465, median 0.4107, p10 0.06724, p90 0.9315 | mean 0.4661, median 0.4501, p10 0.01894, p90 0.8969 | 18.419 | disaster_delinquency_at_default (18.42), borrower_assistance_plan_at_default (1… | 4: n_units, delinquency_status_at_default, non_interest_bearing_upb_at_default,… | 1 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 151 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)
- **info** `splits_rows_unused`: 411 row(s) (0.1%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 9 feature(s) mostly one value whose other values become much rarer or more common in a test window: `first_time_homebuyer` (r0f0 9.60% of the train rows other than no, 21.87% of the test rows); `harp_indicator` (r0f0 8.31% of the train rows other than not relief refinance, 16.81% of the test rows); `non_interest_bearing_upb_at_default` (r0f0 1.68% of the train rows other than 0.0, 16.90% of the test rows); `cumulative_modification_cost_at_default` (r0f0 9.76% of the train rows other than 0.0, 23.32% of the test rows); `disaster_delinquency_at_default` (r0f0 1.22% of the train rows other than no, 23.94% of the test rows); and 4 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_feature_missing_in_test`: Accepted (Andrej, 2026-12-17, review issues 5 A and 6 A): the disaster-delinquency and borrower-assistance-plan flags are not recorded before January 2014 (user guide) and missing there; ELTV is filled only from April 2017; the windows before them meet the columns in test only, and later windows learn them from earlier rows (as fremtpl2).

## Data checks

### Feature summary

<details>
<summary>Show the table (43 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| property_valuation_method | category | 586048 | 99.8 | 2 | appraisal, appraisal waiver (ACE) |
| special_eligibility_program | category | 585687 | 99.74 | 3 | Home Possible, HFA Advantage, Refi Possible |
| mi_cancellation_at_default | category | 582354 | 99.17 | 2 | not cancelled, cancelled |
| disaster_delinquency_at_default | category | 470097 | 80.06 | 2 | no, yes |
| borrower_assistance_plan_at_default | category | 470097 | 80.06 | 4 | none, forbearance, repayment, trial period |
| msa | category | 143963 | 24.52 | 456 | 16974, 38060, 12060, 45300, 40140, 33460, 47644, 29820, 36740, 19804 |
| first_time_homebuyer | category | 149 | 0.03 | 2 | no, yes |
| occupancy_status | category | 0 | 0 | 3 | primary residence, investment property, second home |
| channel | category | 16 | 0 | 4 | third party, not specified, retail, correspondent, broker |
| prepayment_penalty | category | 0 | 0 | 2 | no, yes |
| property_state | category | 0 | 0 | 54 | FL, CA, MI, IL, OH, AZ, GA, TX, IN, NC |
| property_type | category | 5 | 0 | 5 | single-family, planned unit development, condominium, manufactured housing, coo… |
| postal_code | category | 7 | 0 | 890 | 853, 891, 300, 481, 606, 600, 480, 850, 601, 852 |
| loan_purpose | category | 0 | 0 | 3 | refinance, cash out, refinance, no cash out, purchase |
| seller_name | category | 0 | 0 | 104 | WELLS FARGO BANK, N.A., OTHER, COUNTRYWIDE HOME LOANS, INC., ABN AMRO MORTGAGE … |
| super_conforming | category | 0 | 0 | 2 | no, yes |
| harp_indicator | category | 0 | 0 | 2 | not relief refinance, relief refinance |
| modification_flag_at_default | category | 0 | 0 | 3 | not modified, modified before, modified this month |
| step_rate_indicator_at_default | category | 0 | 0 | 3 | not modified, non-step modification, step modification |
| payment_deferral_at_default | category | 0 | 0 | 3 | none, before, this month |
| servicer_name_at_default | category | 0 | 0 | 81 | WELLS FARGO BANK, N.A., OTHER, BANK OF AMERICA, N.A., JPMORGAN CHASE BANK, N.A.… |
| first_payment_date | datetime64\[ns\] | 0 | 0 | 285 | 2005-10-01 00:00:00, 2007-06-01 00:00:00, 2007-07-01 00:00:00, 2005-11-01 00:00… |
| default_month | datetime64\[ns\] | 0 | 0 | 284 | 2009-10-01 00:00:00, 2009-11-01 00:00:00, 2009-09-01 00:00:00, 2009-12-01 00:00… |
| eltv_at_default | float64 | 552766 | 94.14 | 226 | 64.0, 70.0, 69.0, 66.0, 72.0, 68.0, 63.0, 71.0, 62.0, 60.0 |
| original_dti | float64 | 62440 | 10.63 | 65 | 41.0, 40.0, 39.0, 42.0, 38.0, 43.0, 44.0, 37.0, 36.0, 45.0 |
| mtm_ltv_at_default | float64 | 1370 | 0.23 | 2434 | 80.0, 90.0, 75.0, 79.5, 80.1, 78.2, 77.6, 79.9, 95.0, 79.8 |
| credit_score | float64 | 1139 | 0.19 | 412 | 680.0, 700.0, 681.0, 682.0, 683.0, 684.0, 687.0, 688.0, 686.0, 702.0 |
| mi_pct | float64 | 160 | 0.03 | 48 | 0.0, 25.0, 30.0, 12.0, 35.0, 17.0, 20.0, 6.0, 18.0, 27.0 |
| n_borrowers | float64 | 76 | 0.01 | 4 | 1.0, 2.0, 3.0, 4.0 |
| n_units | float64 | 28 | 0 | 4 | 1.0, 2.0, 3.0, 4.0 |
| original_cltv | float64 | 25 | 0 | 420 | 80.0, 95.0, 90.0, 100.0, 75.0, 70.0, 79.0, 85.0, 78.0, 74.0 |
| original_ltv | float64 | 16 | 0 | 389 | 80.0, 95.0, 90.0, 75.0, 70.0, 79.0, 100.0, 78.0, 85.0, 74.0 |
| original_interest_rate | float64 | 0 | 0 | 1010 | 5.875, 6.25, 6.375, 6.5, 6.0, 6.875, 5.75, 6.75, 6.125, 6.625 |
| current_upb_at_default | float64 | 0 | 0 | 566613 | 416000.0, 100000.0, 85000.0, 128000.0, 84000.0, 90000.0, 110000.0, 104000.0, 41… |
| remaining_months_at_default | float64 | 3 | 0 | 493 | 330.0, 327.0, 325.0, 321.0, 324.0, 332.0, 323.0, 328.0, 326.0, 319.0 |
| current_interest_rate_at_default | float64 | 0 | 0 | 1040 | 5.875, 6.25, 6.375, 6.5, 6.0, 5.75, 6.875, 6.75, 6.125, 6.625 |
| non_interest_bearing_upb_at_default | float64 | 0 | 0 | 9319 | 0.0, 700.0, 5900.0, 9000.0, 400.0, 6100.0, 8300.0, 12000.0, 10000.0, 1900.0 |
| cumulative_modification_cost_at_default | float64 | 0 | 0 | 58680 | 0.0, -9.6, -16.56, -26.12, -21.92, -16.2, -2.24, -35.8, -4.8, -4.16 |
| lgd | float64 | 0 | 0 | 582343 | 0.0, 2.0, -1.0, 1.0, -0.0098, 0.0027, 0.5732, 0.4842, 0.49, 0.6781 |
| original_upb | int64 | 0 | 0 | 674 | 100000, 417000, 200000, 120000, 140000, 80000, 90000, 160000, 150000, 60000 |
| original_loan_term | int64 | 0 | 0 | 217 | 360, 180, 240, 300, 120, 480, 336, 348, 324, 288 |
| delinquency_status_at_default | int64 | 0 | 0 | 75 | 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| loan_age_at_default | int64 | 0 | 0 | 275 | 30, 28, 33, 29, 26, 25, 24, 27, 32, 35 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 4.55 | 0.648 | nan | 0.126 | nan | log1p | 356502 | 1.08831e+07 | exponential |

### Numeric features

<details>
<summary>Show the table (20 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| credit_score | 586061 | 694.252 | 56.5412 | 300 | 850 |
| mi_pct | 587040 | 7.68004 | 12.1815 | 0 | 55 |
| n_units | 587172 | 1.03172 | 0.222238 | 1 | 4 |
| original_cltv | 587175 | 83.7351 | 19.0955 | 6 | 949 |
| original_dti | 524760 | 38.3853 | 11.4713 | 1 | 65 |
| original_upb | 587200 | 164664 | 93040.6 | 6000 | 1.05e+06 |
| original_ltv | 587184 | 81.5034 | 17.4116 | 6 | 949 |
| original_interest_rate | 587200 | 6.13678 | 0.889416 | 1.75 | 13.95 |
| original_loan_term | 587200 | 344.052 | 48.9944 | 30 | 669 |
| n_borrowers | 587124 | 1.39645 | 0.489216 | 1 | 4 |
| current_upb_at_default | 587200 | 154731 | 92116.2 | 1005.13 | 1.02579e+06 |
| delinquency_status_at_default | 587200 | 3.06357 | 1.07338 | 3 | 99 |
| loan_age_at_default | 587200 | 50.4622 | 35.339 | 0 | 283 |
| remaining_months_at_default | 587197 | 302.771 | 75.6921 | -20 | 497 |
| current_interest_rate_at_default | 587200 | 5.93507 | 1.12733 | 0.5 | 57.5 |
| non_interest_bearing_upb_at_default | 587200 | 853.119 | 8004.89 | 0 | 395787 |
| cumulative_modification_cost_at_default | 587200 | 971.172 | 5777.04 | -24615.2 | 215683 |
| eltv_at_default | 34434 | 67.3576 | 25.7148 | 1 | 416 |
| lgd | 587200 | 0.479472 | 0.35508 | -1 | 2 |
| mtm_ltv_at_default | 585830 | 84.1295 | 27.0366 | 0.1 | 861 |

</details>

### Categorical features

<details>
<summary>Show the table (87 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| borrower_assistance_plan_at_default | 1 | &lt;NA> | 470097 | 80.06 |
| borrower_assistance_plan_at_default | 2 | none | 110756 | 18.86 |
| borrower_assistance_plan_at_default | 3 | forbearance | 4689 | 0.8 |
| borrower_assistance_plan_at_default | 4 | repayment | 1017 | 0.17 |
| borrower_assistance_plan_at_default | 5 | trial period | 641 | 0.11 |
| channel | 1 | third party, not specified | 293531 | 49.99 |
| channel | 2 | retail | 259848 | 44.25 |
| channel | 3 | correspondent | 20812 | 3.54 |
| channel | 4 | broker | 12993 | 2.21 |
| channel | 5 | &lt;NA> | 16 | 0 |
| default_month | 1 | 2009-10-01 00:00:00 | 8837 | 1.5 |
| default_month | 2 | 2009-11-01 00:00:00 | 8535 | 1.45 |
| default_month | 3 | 2009-09-01 00:00:00 | 8444 | 1.44 |
| default_month | 4 | 2009-12-01 00:00:00 | 8277 | 1.41 |
| default_month | 5 | 2009-08-01 00:00:00 | 8227 | 1.4 |
| disaster_delinquency_at_default | 1 | &lt;NA> | 470097 | 80.06 |
| disaster_delinquency_at_default | 2 | no | 112253 | 19.12 |
| disaster_delinquency_at_default | 3 | yes | 4850 | 0.83 |
| first_payment_date | 1 | 2005-10-01 00:00:00 | 10083 | 1.72 |
| first_payment_date | 2 | 2007-06-01 00:00:00 | 10005 | 1.7 |
| first_payment_date | 3 | 2007-07-01 00:00:00 | 9983 | 1.7 |
| first_payment_date | 4 | 2005-11-01 00:00:00 | 9782 | 1.67 |
| first_payment_date | 5 | 2005-12-01 00:00:00 | 9460 | 1.61 |
| first_time_homebuyer | 1 | no | 529810 | 90.23 |
| first_time_homebuyer | 2 | yes | 57241 | 9.75 |
| first_time_homebuyer | 3 | &lt;NA> | 149 | 0.03 |
| harp_indicator | 1 | not relief refinance | 536049 | 91.29 |
| harp_indicator | 2 | relief refinance | 51151 | 8.71 |
| loan_purpose | 1 | refinance, cash out | 203179 | 34.6 |
| loan_purpose | 2 | refinance, no cash out | 193581 | 32.97 |
| loan_purpose | 3 | purchase | 190440 | 32.43 |
| mi_cancellation_at_default | 1 | &lt;NA> | 582354 | 99.17 |
| mi_cancellation_at_default | 2 | not cancelled | 4718 | 0.8 |
| mi_cancellation_at_default | 3 | cancelled | 128 | 0.02 |
| modification_flag_at_default | 1 | not modified | 513224 | 87.4 |
| modification_flag_at_default | 2 | modified before | 71299 | 12.14 |
| modification_flag_at_default | 3 | modified this month | 2677 | 0.46 |
| msa | 1 | &lt;NA> | 143963 | 24.52 |
| msa | 2 | 16974 | 20729 | 3.53 |
| msa | 3 | 38060 | 19746 | 3.36 |
| msa | 4 | 12060 | 15053 | 2.56 |
| msa | 5 | 45300 | 10590 | 1.8 |
| occupancy_status | 1 | primary residence | 522129 | 88.92 |
| occupancy_status | 2 | investment property | 43681 | 7.44 |
| occupancy_status | 3 | second home | 21390 | 3.64 |
| payment_deferral_at_default | 1 | none | 585587 | 99.73 |
| payment_deferral_at_default | 2 | before | 1562 | 0.27 |
| payment_deferral_at_default | 3 | this month | 51 | 0.01 |
| postal_code | 1 | 853 | 7368 | 1.25 |
| postal_code | 2 | 891 | 7253 | 1.24 |
| postal_code | 3 | 300 | 6847 | 1.17 |
| postal_code | 4 | 481 | 6646 | 1.13 |
| postal_code | 5 | 606 | 6214 | 1.06 |
| prepayment_penalty | 1 | no | 585725 | 99.75 |
| prepayment_penalty | 2 | yes | 1475 | 0.25 |
| property_state | 1 | FL | 68476 | 11.66 |
| property_state | 2 | CA | 48389 | 8.24 |
| property_state | 3 | MI | 39896 | 6.79 |
| property_state | 4 | IL | 36061 | 6.14 |
| property_state | 5 | OH | 32597 | 5.55 |

(27 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
