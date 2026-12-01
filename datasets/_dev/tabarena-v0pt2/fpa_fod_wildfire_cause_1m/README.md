---
report_format: data-foundry-report-v2
unique_name: fpa_fod_wildfire_cause_1m
container_format: 2
checksum: v2:5f5082289e95778e491a0a381ebbb6e67b811f814f085e8ff8976d7b7d065364
build: null
build_stale: false
data:
  n_rows: 1879544
  n_features: 12
  dtypes:
    category: 9
    datetime64[ns]: 1
    float64: 3
  n_test_dataset_rows: null
task:
  target: nwcg_general_cause
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: nwcg_general_cause
  time_on: discovery_date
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
  reason: 'A calendar year is the test window, and each trains on the fires discovered
    before it, from 1992 on, as for a model refit once a year after the season. A
    year covers every season, so no window is one atypical fire season. No gap: the
    cause is recorded in the fire report, closed after containment, and 10 to 15 training
    fires per window (0.001%) were contained only after the window began; when each
    cause was determined is not recorded. The reporting systems changed in 2020-2021
    (curation notes): the test years are 99.9% interagency records (InFORM), the training
    sides 3% (2022) to 8% (2024). Recent history scores better: untuned LightGBM (300k
    sampled training fires) gives log loss 1.363 / 1.461 / 1.353 (2024 / 2023 / 2022)
    on the full history and 1.302 / 1.378 / 1.339 on the fires since 2016, and a regularized
    LightGBM gains 0.055 on average from the last 10 years only; the date is a feature
    and the recent years are on the train side, so a participant may weight them.
    A history from 2020 only would leave the 2022 window 88,503 training fires of
    its 229,751 (38.5%), and a later start (2005, 2010, 2015) is open to the curator.'
  n_train:
    min: 1738296
    max: 1832837
  n_test:
    min: 44931
    max: 49610
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: nwcg_general_cause
bundle_checks:
  ok: true
  errors: []
  warnings:
  - time_newest_period_short
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  accepted: {}
decisions:
- '''Other causes'' is left out with the undetermined fires'
- The states behind 'Other causes' since 2021
---

# fpa_fod_wildfire_cause_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `nwcg_general_cause`, scored with `log_loss` on temporal splits by `discovery_date`. 1,879,544 rows and 12 features. Source: GOV Website (2026).

Not built yet. The current definition gives checksum `v2:5f5082289e95778e491a0a381ebbb6e67b811f814f085e8ff8976d7b7d065364`.

## In brief

**Question.** What started this US wildfire, judged from what is known when it is discovered?

**Use case.** For example, when a wildfire is reported, the responsible agency's fire-prevention staff estimate its likely cause from the first report, to decide whether to send a fire investigator (arson, equipment, power lines, railroads) and, for fires whose cause is never found, to attribute a probable cause when planning prevention.

**One row.** One US wildfire of 1992-2024 from the federal, state and local fire reports the Forest Service compiles (7th edition, 2.66 million fires), with a named cause: 1,879,544 fires.

**Predicted.** The general cause the fire report finally records, one of 11 named causes of the national standard (lightning, debris burning, arson, equipment, and so on).

**Known at prediction time.** The day and, for most fires, the hour of discovery; the point of origin, state and county; the owner of the land there; and the agency, unit and reporting system that filed the report.

**What the test data stands for.** Each of the calendar years 2022, 2023 and 2024 is a test window (44,931 to 49,610 fires); training is all earlier fires from 1992 on, as for a model refit once a year, of which a benchmark fits on a million.

**Our changes to the source.** We leave out the undetermined fires (15.0% of 2021's fires, 28.8% of 2023's) and those coded 'Other causes', a recording habit of a few states since 2021 and 25-35% of the labelled test fires, so the score covers about half of each year's fires; we drop what is known only later (containment, final size, the fire's name, large-fire report ids).

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are known at discovery and the test years follow the training years, but the actor is ours, the undetermined fires the use case serves most are left out, the source holds no lightning or weather inputs, and the test years come from one interagency system (InFORM) while 92-97% of the training fires come from older systems.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/fpa_fod_wildfire_cause.md`](../../../../curation/records/fpa_fod_wildfire_cause.md)
- The original source: <https://doi.org/10.2737/RDS-2013-0009.7>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/fpa_fod_wildfire_cause/`. To get them:

```text
The 7th edition (Short 2026, https://doi.org/10.2737/RDS-2013-0009.7) ships as sqlite, gpkg, gdb and accdb files in the USFS Research Data Archive, which answered HTTP 403 to this machine on 2026-11-08 and 2026-11-09. We read the same table from the USFS map service that serves it (layer Fire_FPA_FOD_7th_Fires, 2,661,383 records), every attribute without the geometry, in 1,331 pages of 2,000 records by OBJECTID; `_prepare_raw_files` joins the pages into fpa_fod_7th_fires.parquet and checks the record count. The service serves the current edition, so the count check fails once it moves to an 8th.

mkdir -p local-data-warehouse/fpa_fod_wildfire_cause/pages && cd local-data-warehouse/fpa_fod_wildfire_cause
L=https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_FireOccurrenceCurrentEdition_01/MapServer/0
curl -sS -o layer_metadata.xml "$L/metadata"
for start in $(seq 1 2000 2661383); do
  curl -sS -G "$L/query" --data-urlencode "where=objectid>=$start AND objectid<$((start + 2000))" --data-urlencode "outFields=*" --data-urlencode "returnGeometry=false" --data-urlencode "orderByFields=objectid" --data-urlencode "f=json" | gzip > "pages/page_$(printf %08d $start).json.gz"
done
```

On first use, `_prepare_raw_files` writes `fpa_fod_7th_fires.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/fpa_fod_wildfire_cause_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/fpa_fod_wildfire_cause_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://doi.org/10.2737/RDS-2013-0009.7 |
| year | 2026 |
| domain | environmental science & climate |
| license | Public Domain |
| data_tags | Non-IID, Temporal, Spatial |
| reference | short2026fpafod |
| rows x columns | 1,879,544 x 13 |
| task.target | nwcg_general_cause |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | nwcg_general_cause |
| task.time_on | discovery_date |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | No source scores the cause with one metric. The FPA FOD papers (Short 2014, ESSD 6:1-27; Pourmohamad et al. 2024, ESSD 16:3045) define no prediction task; the Kaggle mirror of the 3rd edition (rtatman/188-million-us-wildfires) asks the question without a metric. Pourmohamad et al. 2025 (Earth's Future, doi:10.1029/2024EF005187, abstract and model record read) infer 12 causes in the western US and report several accuracies (overall above 70%, human against natural 93%, among human causes 55%), and a 2026 BIO Web of Conferences paper reports cross-validated accuracy on four broad classes (abstract only): accuracies without a threshold or costs, several side by side (MET-5, MET-6). Fallback: multiclass log loss. |

<details>
<summary>Feature types: 9 categorical, 0 string, 1 datetime</summary>

- categorical (9): `source_system_type`, `source_system`, `nwcg_reporting_agency`, `nwcg_reporting_unit_id`, `source_reporting_unit`, `owner_descr`, `state`, `fips_code`, `nwcg_general_cause`
- string (0): none
- datetime (1): `discovery_date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{short2026fpafod,
  author = {Short, Karen C.},
  title = {Spatial wildfire occurrence data for the United States, 1992-2024 [{FPA\_FOD\_20260615}]},
  year = {2026},
  edition = {7th},
  publisher = {Forest Service Research Data Archive},
  address = {Fort Collins, CO},
  doi = {10.2737/RDS-2013-0009.7},
  howpublished = {\url{https://doi.org/10.2737/RDS-2013-0009.7}},
}
```

</details>

## Sample rows

The first 5 of 1,879,544 rows of the final frame (the oldest rows: the frame is sorted by `discovery_date`); 12 of 13 columns, the target first. Cells are cut at 40 characters.

| nwcg_general_cause | source_system_type | source_system | nwcg_reporting_agency | nwcg_reporting_unit_id | source_reporting_unit | discovery_date | latitude | longitude | owner_descr | state | fips_code |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Arson/incendiarism | NONFED | ST-MSMSS | ST/C&L | USMSMSS | MSMSS | 1992-01-01 00:00:00 | 31.7677 | -89.6268 | nan | MS | 28031 |
| Arson/incendiarism | NONFED | ST-MSMSS | ST/C&L | USMSMSS | MSMSS | 1992-01-01 00:00:00 | 33.1051 | -89.7804 | nan | MS | 28007 |
| Railroad operations and maintenance | NONFED | ST-FLFLS | ST/C&L | USFLFLS | FLFLS12 | 1992-01-01 00:00:00 | 28.46 | -81.58 | nan | FL | 12095 |
| Railroad operations and maintenance | NONFED | ST-FLFLS | ST/C&L | USFLFLS | FLFLS18 | 1992-01-01 00:00:00 | 25.95 | -80.45 | nan | FL | 12086 |
| Misuse of fire by a minor | NONFED | ST-MSMSS | ST/C&L | USMSMSS | MSMSS | 1992-01-01 00:00:00 | 31.4011 | -90.5759 | nan | MS | 28085 |

## Curation notes

We start with the 7th edition of the Fire Program Analysis fire-occurrence database (FPA FOD, Short 2026; 2,661,383 fires of 1992-2024), every attribute of the USFS map-service layer that serves it.

- The prediction point is the discovery of the fire: the model knows what the first fire report holds (date and hour, the point of origin, state, county and land owner, and the agency, unit and system that report it). The target is the general cause the closed report records, in the NWCG cause standard of August 2020, to which Short mapped the older systems' codes.
- We leave out the 689,382 fires whose cause is "Missing data/not specified/undetermined" (25.9%): the pool the use case would score, not a class.
- We leave out the 91,803 fires coded "Other causes", the standard's residual ("any wildfire that does not fit into the identified general or specific cause", BLM glossary). Until 2020 it holds under 1% of each year's fires; from 2021, when the interagency systems (IRWIN, then InFORM) replace the federal and state ones, it holds 18-28%, most of it in a few states (share of each state's fires in 2021-2024: Colorado 26-69%, Michigan 49-95%, Indiana 49-70%, Kansas 77-78% in 2021-2022 and 0-2% after): a recording convention of those states' reports, read off the state and the year (decision tables; LEAK-13). LEAK-25 as amended on 2026-11-02 (noaa_storm_events_damage) keeps such a class only when it is not read off the recording context, and that fails here (next sentence). Kept as a class, it would be 25-35% of the labelled fires of each test window, against 0.6% of the training years before 2021. On the three test years, an untuned LightGBM on the state and the date alone ranks the class with ROC AUC 0.77-0.80, about as well as on every input (0.78-0.82; one seed per year).
- We drop the 654 named fires whose record comes only from the ICS-209 situation reports or the MTBS perimeters (source systems IA-ICS209, IA-MTBS): such a record exists because the fire grew large, and its cause is named for 652 lightning fires and 2 power-line fires out of 4,258 (LEAK-10, LEAK-13).
- We drop two other encodings of the cause (LEAK-10): NWCG_CAUSE_CLASSIFICATION (Human or Natural, "Natural" exactly where the target is) and NWCG_CAUSE_AGE_CATEGORY ("Minor" for every fire of "Misuse of fire by a minor").
- We drop what is known only after discovery (LEAK-10): the containment date, day and time, the final size and its class, the fire's name (it can spell the cause: 2,287 of the 2,512 names with "LIGHTNING" are Natural), the fire code for cost tracking, the complex, and the ICS-209 and MTBS ids and name, which exist only for fires that grew large.
- We drop the record ids (FOD_ID, FPA_ID, OBJECTID, GLOBALID, the local report and incident numbers) and the copies of kept columns: the fire year and day of year (the date), the two unit names (their codes), and the county name and number (the five-digit FIPS code).
- The discovery time, local "HHMM", becomes `discovery_hour`, the hour with the minutes as a fraction. It is missing for 31% of the records, by reporting system and state (federal systems 0.3%, nonfederal 43%, interagency 22%: IRWIN 68%, InFORM 10%, where Texas reports 63% without a time and most states none), and falls with the system change (30-60% in the 1990s, 4-16% since 2020). In the test years it differs by cause, from 2.8% (Natural) to 21.5% (Smoking) and 0% for firearms (human against natural ROC AUC 0.545, 0.592 within state). Its missingness is no shortcut to the cause: with the hour replaced by a missing-value flag, untuned LightGBM scores no better than without the column (log loss 1.456 against 1.438 in 2024, 1.478 against 1.428 in 2022, 1.512 against 1.502 in 2023).
- The land owner "MISSING/NOT SPECIFIED" is set missing (CLEAN-10): 1,077,672 records, 60% of the nonfederal records and 1.4% of the federal ones, 37-64% of each year's fires before 2021 and about 0% after (at most 0.1% for any cause in the test years); two "Private" become "PRIVATE".
- The point is the fire's point of origin (NAD 83), "at least as precise as a Public Land Survey System section"; its precision follows the reporting system (Florida's records hold 2 decimals), not the cause within a system (the number format alone: macro ROC AUC 0.509). The county is the five-digit FIPS code from the report (missing for 60% of federal records). In federal records its missingness differs by cause, from 13% (firearms) to 90% (misuse by a minor), 79% for arson and debris burning against 48-52% for natural, power-line and recreation fires, most likely by agency and region; in the test years it is missing for 0-7% of the fires and for no cause more than another. Kept as published, no missing-value flag.
- The reporting fields stay (system type, system, NWCG agency and unit, source unit): the report is filed by them, so they are known at discovery (USE-6). They carry each system's recording conventions (the older systems of Georgia, Mississippi and South Carolina never code power lines, fireworks or firearms), and the test years are one system (InFORM): untuned LightGBM scores better without them in all three test years (log loss 1.403 against 1.432 in 2024, 1.490 against 1.615 in 2023, 1.378 against 1.433 in 2022; one seed, 300k training fires), but a logistic regression scores worse without them (2022: 1.4151 with all fields, 1.4491 without the two system fields, 1.4501 without all five; 200k training fires), so the untuned model's gain is its instability, not a proxy (open to the curator).
- Note: `source_reporting_unit` is the source system's own unit code; 20 codes (111,013 records) stand for different units in different systems (numeric fire-department codes of Missouri and Colorado), which the state and the NWCG unit tell apart. Kept as published.
- Note: the Idaho National Guard's training range (unit USIDIDNG) reports 710 fires since 2020, all "Firearms and explosives use", 561 of the 1,355 of that class in the test years: a property of the place, known at discovery, kept.
- Note: the class shares drift (power lines and equipment rise since 2019, arson falls). The fires without a determined cause or with "Other causes" are 49.1%, 48.4% and 46.7% of the 2022, 2023 and 2024 records, no rise at the end that would mark causes still being investigated (LEAK-24). The undetermined share alone rises, 15.0% (2021), 22.2%, 28.8%, 28.7% (2024), as states such as Kansas stop coding "Other causes"; within 2024 it shows no fall-off at the end (by quarter 23.5%, 30.8%, 31.4%, 28.3%, Q4 below Q3), so no censoring signature. A second edition to compare against was not obtained.
- Note: 22,320 kept fires (1.2%) share every input with another fire, mostly separate fires at one survey-section point on one day (a lightning storm, fires along a railroad), with different names; 597 such groups hold two causes. Kept (LEAK-18): copies share their date, so they never fall on both sides of a split.
- Note: counts computed over all rows, test rows included, help a little: fires at the same point (+0.016 to +0.021 log loss) and fires of the same unit on the same day (+0.002 to +0.013), near the noise of 0.006-0.011 (task gamer, LightGBM). A participant uses past-only counts, and same-day counts only of the fires reported so far.
- Row budget: every train side holds 1,738,296 to 1,832,837 fires, above TabArena v0.2's budget of 1M training rows, so the dataset ships only as this `_1m` version (Lennart, 2026-10-21). Each test window keeps all of its 44,931 to 49,610 fires (under 500k), and the train sides keep every earlier fire; a benchmark sub-samples them. Until 2026-12-01 the definition drew a random 1M of all earlier fires itself, so that the train sides covered all 30 to 32 earlier years; the framework now leaves the train sample to the benchmark, whose default takes the newest fires (an open review issue).

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 year, walking back from the newest data, newest first; train is all earlier data. The test windows by `discovery_date`, as listed: 2024-01-01 to 2024-12-31 (46,707 test, 1,832,837 train rows); 2023-01-01 to 2023-12-31 (44,931 test, 1,787,906 train rows); 2022-01-01 to 2022-12-30 (49,610 test, 1,738,296 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

A calendar year is the test window, and each trains on the fires discovered before it, from 1992 on, as for a model refit once a year after the season. A year covers every season, so no window is one atypical fire season. No gap: the cause is recorded in the fire report, closed after containment, and 10 to 15 training fires per window (0.001%) were contained only after the window began; when each cause was determined is not recorded. The reporting systems changed in 2020-2021 (curation notes): the test years are 99.9% interagency records (InFORM), the training sides 3% (2022) to 8% (2024). Recent history scores better: untuned LightGBM (300k sampled training fires) gives log loss 1.363 / 1.461 / 1.353 (2024 / 2023 / 2022) on the full history and 1.302 / 1.378 / 1.339 on the fires since 2016, and a regularized LightGBM gains 0.055 on average from the last 10 years only; the date is a feature and the recent years are on the train side, so a participant may weight them. A history from 2020 only would leave the 2022 window 88,503 training fires of its 229,751 (38.5%), and a later start (2005, 2010, 2015) is open to the curator.

3 repeat(s) x 1 fold(s) with seed 4267; train 1,738,296 to 1,832,837 rows, test 44,931 to 49,610 rows. Prediction horizon: 1 years. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1832837 | 46707 | 1992-01-01 00:00:00 | 2023-12-31 00:00:00 | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |
| 1 | 0 | 1787906 | 44931 | 1992-01-01 00:00:00 | 2022-12-30 00:00:00 | 2023-01-01 00:00:00 | 2023-12-31 00:00:00 |
| 2 | 0 | 1738296 | 49610 | 1992-01-01 00:00:00 | 2021-12-31 00:00:00 | 2022-01-01 00:00:00 | 2022-12-30 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows fpa_fod_wildfire_cause_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2024 - Dec 2024 | 46707 | 0.975 | Arson/incendiarism 9.1%, Debris and open burning 38.3%, Equipment and vehicle u… | Arson/incendiarism 18.5%, Debris and open burning 32.4%, Equipment and vehicle … | 9.215 | source_system_type (9.22), source_system (8.83), owner_descr (2.97) | 0.0368 |
| 1 | Jan 2023 - Dec 2023 | 44931 | 0.951 | Arson/incendiarism 10.1%, Debris and open burning 41.8%, Equipment and vehicle … | Arson/incendiarism 18.2%, Debris and open burning 32.4%, Equipment and vehicle … | 10.48 | source_system_type (10.48), source_system (9.48), owner_descr (3.47) | 0.0169 |
| 2 | Jan 2022 - Dec 2022 | 49610 | 0.925 | Arson/incendiarism 10.5%, Debris and open burning 44.3%, Equipment and vehicle … | Arson/incendiarism 19.0%, Debris and open burning 31.9%, Equipment and vehicle … | 10.368 | source_system (10.37), source_system_type (10.31), owner_descr (3.32) | 0.0059 |

## Decisions

### 1. 'Other causes' is left out with the undetermined fires

From 2021, when the records come from the interagency systems, 'Other causes' jumps from under 1% of the fires to 18-28%, concentrated in a few states whose reports it absorbs (Colorado, Michigan, Indiana, Kansas): a recording convention, not a cause (LEAK-13, LEAK-25).

| fire_year | fires | undetermined | Other causes | interagency system (IRWIN, InFORM) |
|---|---|---|---|---|
| 2012 | 74479 | 0.271 | 0.007 | 0.017 |
| 2013 | 67059 | 0.295 | 0.007 | 0.016 |
| 2014 | 70997 | 0.28 | 0.007 | 0.012 |
| 2015 | 78272 | 0.327 | 0.007 | 0.018 |
| 2016 | 82793 | 0.277 | 0.008 | 0.015 |
| 2017 | 83030 | 0.331 | 0.006 | 0.013 |
| 2018 | 81733 | 0.391 | 0.006 | 0.012 |
| 2019 | 64712 | 0.363 | 0.007 | 0.017 |
| 2020 | 74530 | 0.392 | 0.006 | 0.275 |
| 2021 | 77142 | 0.15 | 0.284 | 0.907 |
| 2022 | 97437 | 0.222 | 0.269 | 0.999 |
| 2023 | 87084 | 0.288 | 0.196 | 1 |
| 2024 | 87708 | 0.287 | 0.18 | 1 |

### 2. The states behind 'Other causes' since 2021

A handful of states account for most of the class in 2021-2024, at shares no earlier year shows.

| state | fires 2021-2024 | Other causes | share |
|---|---|---|---|
| CO | 26608 | 16008 | 0.602 |
| MI | 17598 | 12739 | 0.724 |
| IN | 17803 | 11794 | 0.662 |
| KS | 16959 | 9000 | 0.531 |
| NC | 21811 | 4218 | 0.193 |
| MO | 8463 | 4100 | 0.484 |
| AL | 6368 | 1987 | 0.312 |
| WI | 7577 | 1782 | 0.235 |

## Bundle checks

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `time_newest_period_short`: The newest 30 days hold 49 rows a day against a median of 159 over the 30-day spans before (31%). (hint: Check whether the release cut the newest period before its outcomes were complete (a scrape that keeps only ended cases, a download before late reports): compare its target rate with earlier periods, and cut the data where follow-up is complete; or accept it with the reason (a seasonal low, a real decline).)
- **info** `dataset_duplicate_rows`: 12,186 exact duplicate row(s) (0.6% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 600 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

## Data checks

### Feature summary

<details>
<summary>Show the table (13 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| owner_descr | category | 676021 | 35.97 | 15 | PRIVATE, USFS, BIA, BLM, STATE OR PRIVATE, STATE, NPS, OTHER FEDERAL, TRIBAL, F… |
| fips_code | category | 522352 | 27.79 | 3036 | 04005, 06065, 34029, 16049, 06037, 13175, 41029, 41035, 41019, 06019 |
| source_system_type | category | 0 | 0 | 3 | NONFED, FED, INTERAGCY |
| source_system | category | 0 | 0 | 37 | ST-NASF, DOI-WFMI, FS-FIRESTAT, IA-INFORM, ST-GAGAS, ST-NCNCS, ST-CACDF, ST-ALA… |
| nwcg_reporting_agency | category | 0 | 0 | 11 | ST/C&L, FS, BIA, BLM, NPS, FWS, TRIBE, BOR, IA, DOE |
| nwcg_reporting_unit_id | category | 0 | 0 | 2062 | USGAGAS, USNCNCS, USTXTXS, USFLFLS, USALALS, USMSMSS, USSCSCS, USNYNYX, USWIWIS… |
| source_reporting_unit | category | 0 | 0 | 6166 | GAGAS, NCNCS, FLFLS, SCSCS, MSMSS, TXTXS, TXPRI, TXVFD, MNMNS, WVDOF |
| nwcg_general_cause | category | 0 | 0 | 11 | Debris and open burning, Natural, Arson/incendiarism, Equipment and vehicle use… |
| state | category | 0 | 0 | 55 | GA, CA, TX, NC, FL, OR, AZ, MS, AL, SC |
| discovery_date | datetime64\[ns\] | 0 | 0 | 12052 | 2011-02-19 00:00:00, 2006-03-05 00:00:00, 1994-03-19 00:00:00, 2005-03-12 00:00… |
| discovery_hour | float64 | 561728 | 29.89 | 1440 | 14.0, 15.0, 13.0, 16.0, 17.0, 12.0, 15.5, 14.5, 13.5, 18.0 |
| latitude | float64 | 0 | 0 | 1.02949e+06 | 47.8666, 33.3353, 41.0665, 47.8833, 35.3, 35.6833, 33.3517, 47.9917, 35.3333, 3… |
| longitude | float64 | 0 | 0 | 1.13567e+06 | -123.6845, -110.4518, -110.4507, -95.0002, -81.9, -82.0, -79.75, -123.7012, -82… |

</details>

### Target distribution

<details>
<summary>Show the table (11 rows)</summary>

| nwcg_general_cause | count | pct |
|---|---|---|
| Debris and open burning | 611386 | 32.53 |
| Natural | 355757 | 18.93 |
| Arson/incendiarism | 339463 | 18.06 |
| Equipment and vehicle use | 216803 | 11.53 |
| Recreation and ceremony | 112151 | 5.97 |
| Misuse of fire by a minor | 69469 | 3.7 |
| Smoking | 67658 | 3.6 |
| Power generation/transmission/distribution | 42073 | 2.24 |
| Railroad operations and maintenance | 38968 | 2.07 |
| Fireworks | 21350 | 1.14 |
| Firearms and explosives use | 4466 | 0.24 |

</details>

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| latitude | 187954 | 37.3574 | 5.81372 | 13.4658 | 69.4525 |
| longitude | 187954 | -95.7813 | 15.8087 | -173.386 | 144.852 |
| discovery_hour | 131739 | 14.5531 | 4.09577 | 0 | 23.9833 |

### Categorical features

<details>
<summary>Show the table (48 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| discovery_date | 1 | 2011-02-19 00:00:00 | 98 | 0.05 |
| discovery_date | 2 | 2006-03-05 00:00:00 | 96 | 0.05 |
| discovery_date | 3 | 1994-03-19 00:00:00 | 91 | 0.05 |
| discovery_date | 4 | 2005-03-12 00:00:00 | 89 | 0.05 |
| discovery_date | 5 | 1996-02-25 00:00:00 | 87 | 0.05 |
| fips_code | 1 | &lt;NA> | 52242 | 27.8 |
| fips_code | 2 | 04005 | 1090 | 0.58 |
| fips_code | 3 | 06065 | 840 | 0.45 |
| fips_code | 4 | 34029 | 601 | 0.32 |
| fips_code | 5 | 16049 | 569 | 0.3 |
| nwcg_general_cause | 1 | Debris and open burning | 61102 | 32.51 |
| nwcg_general_cause | 2 | Natural | 35697 | 18.99 |
| nwcg_general_cause | 3 | Arson/incendiarism | 33887 | 18.03 |
| nwcg_general_cause | 4 | Equipment and vehicle use | 21680 | 11.53 |
| nwcg_general_cause | 5 | Recreation and ceremony | 11152 | 5.93 |
| nwcg_reporting_agency | 1 | ST/C&L | 136769 | 72.77 |
| nwcg_reporting_agency | 2 | FS | 24479 | 13.02 |
| nwcg_reporting_agency | 3 | BIA | 12504 | 6.65 |
| nwcg_reporting_agency | 4 | BLM | 10089 | 5.37 |
| nwcg_reporting_agency | 5 | NPS | 2112 | 1.12 |
| nwcg_reporting_unit_id | 1 | USGAGAS | 18398 | 9.79 |
| nwcg_reporting_unit_id | 2 | USNCNCS | 11352 | 6.04 |
| nwcg_reporting_unit_id | 3 | USTXTXS | 10017 | 5.33 |
| nwcg_reporting_unit_id | 4 | USFLFLS | 8963 | 4.77 |
| nwcg_reporting_unit_id | 5 | USALALS | 6438 | 3.43 |
| owner_descr | 1 | &lt;NA> | 67460 | 35.89 |
| owner_descr | 2 | PRIVATE | 62928 | 33.48 |
| owner_descr | 3 | USFS | 21277 | 11.32 |
| owner_descr | 4 | BIA | 11125 | 5.92 |
| owner_descr | 5 | BLM | 7368 | 3.92 |
| source_reporting_unit | 1 | GAGAS | 11960 | 6.36 |
| source_reporting_unit | 2 | NCNCS | 5294 | 2.82 |
| source_reporting_unit | 3 | FLFLS | 4818 | 2.56 |
| source_reporting_unit | 4 | SCSCS | 3716 | 1.98 |
| source_reporting_unit | 5 | MSMSS | 3275 | 1.74 |
| source_system | 1 | ST-NASF | 71245 | 37.91 |
| source_system | 2 | DOI-WFMI | 23067 | 12.27 |
| source_system | 3 | FS-FIRESTAT | 22360 | 11.9 |
| source_system | 4 | IA-INFORM | 18002 | 9.58 |
| source_system | 5 | ST-GAGAS | 6298 | 3.35 |
| source_system_type | 1 | NONFED | 121382 | 64.58 |
| source_system_type | 2 | FED | 46903 | 24.95 |
| source_system_type | 3 | INTERAGCY | 19669 | 10.46 |
| state | 1 | GA | 18562 | 9.88 |
| state | 2 | CA | 16169 | 8.6 |
| state | 3 | TX | 13630 | 7.25 |
| state | 4 | NC | 11785 | 6.27 |
| state | 5 | FL | 9657 | 5.14 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
