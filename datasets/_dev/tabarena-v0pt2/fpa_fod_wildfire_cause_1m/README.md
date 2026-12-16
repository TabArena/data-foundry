---
report_format: data-foundry-report-v2
unique_name: fpa_fod_wildfire_cause_1m
container_format: 2
checksum: v2:8ce2f2da8ea884ed3561c5158672ed88a972f0f3dd886decd3a52872b81b86af
build:
  uuid: 01a27e55-4c32-73a5-8382-0742b43d22ef
  checksum: v2:8ce2f2da8ea884ed3561c5158672ed88a972f0f3dd886decd3a52872b81b86af
  built_at: '2026-12-16T10:11:03+00:00'
  path: fpa_fod_wildfire_cause_1m/01a27e55-4c32-73a5-8382-0742b43d22ef
  data_foundry_version: 0.0.5
  git_sha: b646d5b9bf018570046122e6ffba031be29608fa
  libraries:
    python: 3.13.15
    pandas: 2.3.3
    numpy: 2.5.5
    pyarrow: 24.0.0
    scikit-learn: 1.7.2
    polars: 2.2.0
build_stale: false
data:
  n_rows: 1094292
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
  time_gap: 3
  time_gap_unit: months
  reason: 'The yearly windows, the 3-month gap and the known-cause filter stand for
    the discovery-time use; the retrospective attribution of the fires whose record
    names no cause has no delay of its own and is scored by the same per-fire model.
    A calendar year is the test window, and each trains on the fires discovered before
    it, from 2005 on, as for a model refit once a year after the season. A year covers
    every season, so no window is one atypical fire season; the 2022 window''s newest
    fire is dated 30 December, because the release holds no record dated 2022-12-31.
    A gap of 3 months and each fire''s own known date (SPLIT-10; curator, 2026-12-04,
    review issue 10, b, and 2026-12-12, review issue 11, b): each window trains on
    the fires discovered by 30 September of the year before whose cause the national
    record held before the window began (`cause_known_date`, the split''s filter,
    no input), as a refit on 1 January reads that record and learns only causes already
    reported. The cause is certified in the final fire report, approved after the
    fire is out (the National Park Service certifies it within ten days of the fire
    being declared out, RM-18); a fire whose investigation is open is filed as undetermined
    ("Under investigation", PMS 910) and so is left out until its cause is set. The
    release gives no approval or arrival date; NIFC''s InFORM layer gives both for
    the fires it serves (2019 on). For the certified (mostly federal) reports the
    known date is the approval, a median 67 to 78 days after discovery (55-59% within
    3 months, 79-82% within 6, 95-97.5% within 12, kept fires of 2020-2023). The state
    and local reports (72-77% of a year''s fires) have no approval step, and 90-97%
    were never edited after they arrived, so their cause is the one they were filed
    with; but they arrive in yearly bulk uploads of the state systems a median 8 to
    16 months after discovery (252 to 489 days for the fires of 2021-2023), so their
    known date is the creation of their InFORM record. A fire InFORM does not serve
    (all fires before 2019, the older systems'' records) counts as known 3 months
    after discovery, so the gap alone decides for it. Against the gap alone the filter
    removes 25,097, 34,150 and 25,893 fires (2022, 2023, 2024 windows), 64%, 71% and
    47% of the fires of the last nine months of each train side, more often debris
    burning and arson than those months'' fires and less often lightning. The filter
    is a selection on who reports, not a uniform haircut: state and local reports
    take 93-96% of every window''s removals against 75% of the eligible rows, Indiana
    loses 59.7% of its 2024-window training fires, Kansas 17.5% of its 2023 ones and
    Michigan 14.0%, and at equal training size the filter costs +0.020 (2024) and
    +0.029 (2022) log loss and nothing in 2023, a cost the state and local agencies
    carry alone. The three-month fallback decides for 5,108 of the 36,876 fires (13.8%)
    in the last nine months of the 2024 window''s train side. The training sides hold
    922,491, 960,911 and 1,014,087 fires, 84.3%, 87.8% and 92.6% of the kept fires,
    above SPLIT-14''s floor. The 2022 window''s 2021 fires came through IRWIN before
    InFORM, and the public copy of IRWIN (WFIGS) gives a few of them an earlier creation:
    counted with it, 746 more fires would train in 2022 (738 in 2023, 51 in 2024).
    The release''s causes are those of its extraction (the 2020 fires 15 to 27 months
    after discovery), so the training fires keep causes set later. The reporting systems
    changed in 2020-2021 (curation notes): the test years are 99.9% interagency records
    (InFORM), the training sides 2.7% (2022), 6.5% (2023) and 11.4% (2024). The windows
    are the three newest years because only these years are reported in the interagency
    system a deployed model meets; older years (2019, 2014) would test reporting systems
    and cause conventions no agency uses now. Recent history scores better, within
    the noise: untuned LightGBM (300k sampled training fires, one seed) gives log
    loss 1.363 / 1.461 / 1.353 (2024 / 2023 / 2022) on the full history and 1.302
    / 1.378 / 1.339 on the fires since 2016, differences of 0.014 to 0.083 against
    a 5-seed spread of this family of models of 0.016 to 0.101 on the whole train
    sides, and a regularized LightGBM gains 0.055 on average from the last 10 years
    only (measured before the train filter of 2026-12-12); the date is a feature and
    the recent years are on the train side, so a participant may weight them. The
    history starts in 2005, where the benchmark''s million-fire sample reaches back
    to anyway: the start rests on the 1990s collection break (SPLIT-20), and the scores
    only support it: all fires since 1992 trained a worse LightGBM (+0.012 log loss,
    one seed; second round, 3 seeds: medians +0.011 / +0.003 / +0.013, inside the
    5-seed spread of 0.016 to 0.101 measured for that configuration on the whole train
    sides) and linear model (+0.017), a 2010 start moved the second round''s medians
    +0.012 / -0.013 / +0.008 (2022 / 2023 / 2024), and a history from 2020 only would
    leave the 2022 window 57,500 training fires of its 229,751 (25.0%), under the
    training floor.'
  n_train:
    min: 922491
    max: 1014087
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
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  accepted:
    time_newest_period_short: 'The newest 30 days are December 2024, the season''s
      low: 48.6 kept fires a day against a median of 48.5 over the Decembers of 2005-2023
      (19.2 to 127.3), not fires missing at the release end (Andrej, 2026-12-12, review
      issue 11).'
decisions:
- '''Other causes'' is left out with the undetermined fires'
- The states behind 'Other causes' since 2021
---

# fpa_fod_wildfire_cause_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `nwcg_general_cause`, scored with `log_loss` on temporal splits by `discovery_date`. 1,094,292 rows and 12 features. Source: GOV Website (2026).

Built as `01a27e55-4c32-73a5-8382-0742b43d22ef` on 2026-12-16. See [Build](#build).

## In brief

**Question.** What started this US wildfire, judged from what is known when it is discovered?

**Use case.** When a wildfire is reported, the reporting unit's prevention staff estimate its likely cause from the first report, for example to decide whether to send an investigator. The same model is applied later to the fires whose record names no cause, to plan prevention by unit and season (burn restrictions, arson patrols, power-line work); the split tests the discovery-time use.

**One row.** One US wildfire of 2005-2024 from the federal, state and local fire reports the Forest Service compiles (7th edition, 2.66 million fires of 1992-2024), with a named cause: 1,094,292 fires.

**Predicted.** The general cause the fire's record carries at the 7th edition's extraction: one of 11 of the 12 named general causes of the NWCG standard of August 2020, since we leave out its residual 'Other causes' (Natural, which is lightning and other natural ignitions; debris and open burning; arson; equipment and vehicle use, and so on).

**Known at prediction time.** The day and, for most fires, the hour of discovery; the point of origin, state and county; the owner of the land there; the agency and unit that filed the report; and the database the record was drawn from, which for every fire reported today is the one interagency system.

**What the test data stands for.** Each of the calendar years 2022, 2023 and 2024 is a test window (44,931 to 49,610 fires); training is the fires from 2005 to 30 September of the year before whose cause the national record held before the window (922,491 to 1,014,087), as for a model refit once a year that learns only causes already reported, of which a benchmark fits on at most a million.

**Our changes to the source.** We leave out the undetermined fires (15.0% of 2021's fires, 28.8% of 2023's) and those coded 'Other causes', a recording habit of a few states since 2021 and 25-35% of the labelled test fires, so the score covers about half of each year's fires; we drop what is known only later (containment, final size, the fire's name, large-fire report ids).

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are known at discovery and the test years follow the training years, but the actor is ours, the undetermined fires that prevention planning attributes and an investigator's triage would also see are left out, the source holds no lightning or weather inputs, and the test years come from one interagency system (InFORM) while 88.6% to 97.3% of the training fires come from older systems.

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

The split also reads when each fire's cause reached the national record, from NIFC's public InFORM layer (INFORM_LAYER), read on 2026-12-04: its wildfires of 2019-2025 in pages of 2,000 by OBJECTID (616,403 records, 309 pages) into inform/page_<offset>.json. The layer changes as reports are approved and uploaded, so the 2026-12-04 snapshot is the one the counts rest on. `_prepare_raw_files` keeps, per fire identifier, the earliest final-report approval and record creation in inform_fire_reports.parquet.

mkdir -p inform && I=https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/InFORM_FireOccurrence_Public/FeatureServer/0
for offset in $(seq 0 2000 616000); do
  curl -sS -G "$I/query" --data-urlencode "where=IncidentTypeCategory='WF' AND CalendarYear>=2019 AND CalendarYear<=2025" --data-urlencode "outFields=OBJECTID,UniqueFireIdentifier,FinalFireReportApprovedDate,CreatedOnDateTime" --data-urlencode "returnGeometry=false" --data-urlencode "orderByFields=OBJECTID" --data-urlencode "resultOffset=$offset" --data-urlencode "resultRecordCount=2000" --data-urlencode "f=json" > "inform/page_$(printf %07d $offset).json"
done
```

On first use, `_prepare_raw_files` writes `fpa_fod_7th_fires.parquet`, `inform_fire_reports.parquet` into the same folder.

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
| rows x columns | 1,094,292 x 13 |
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

The first 5 of 1,094,292 rows of the final frame (the oldest rows: the frame is sorted by `discovery_date`); 12 of 13 columns, the target first. Cells are cut at 40 characters.

| nwcg_general_cause | source_system_type | source_system | nwcg_reporting_agency | nwcg_reporting_unit_id | source_reporting_unit | discovery_date | latitude | longitude | owner_descr | state | fips_code |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Misuse of fire by a minor | NONFED | ST-NASF | ST/C&L | USNYNYX | NY5278 | 2005-01-01 00:00:00 | 40.8962 | -73.3371 | nan | NY | 36103 |
| Natural | NONFED | ST-NASF | ST/C&L | USNYNYX | NY2401 | 2005-01-01 00:00:00 | 40.5628 | -74.1331 | nan | NY | 36085 |
| Misuse of fire by a minor | NONFED | ST-NASF | ST/C&L | USGAGAS | GA MCRAE | 2005-01-01 00:00:00 | 32.3796 | -83.0106 | PRIVATE | GA | 13175 |
| Debris and open burning | NONFED | ST-NASF | ST/C&L | USSCSCS | SCSCS | 2005-01-01 00:00:00 | 33.3883 | -81.7242 | nan | SC | 45003 |
| Railroad operations and maintenance | NONFED | ST-NASF | ST/C&L | USNCNCS | NCNCS | 2005-01-01 00:00:00 | 35.8031 | -76.7574 | PRIVATE | NC | 37187 |

## Curation notes

We start with the 7th edition of the Fire Program Analysis fire-occurrence database (FPA FOD, Short 2026; 2,661,383 fires of 1992-2024), every attribute of the USFS map-service layer that serves it.

- We keep the fires discovered from 2005 on and leave out the 784,802 named-cause fires of 1992-2004. A benchmark's million-fire train sample reaches back only to 2004-2005 anyway, and the older records leave the hour of discovery unrecorded far more often (30-60% in the 1990s against 4-16% since 2021); the land owner is unrecorded for 37-64% of the raw records of each year until 2021 and about 0% after, so no start year above the training floor separates the years that record it. The start rests on that collection break (SPLIT-20); the scores support it only: trained on all fires since 1992, LightGBM scored 0.012 and a linear model 0.017 worse in log loss than on the newest million (first round, one seed), and in the second round (3 seeds) the 1992 start's medians were +0.011 / +0.003 / +0.013 (one seed blew up to 1.5144) and a 2010 start +0.012 / -0.013 / +0.008 (2022 / 2023 / 2024). Every one of those differences is inside the seed-to-seed spread of that LightGBM configuration (300 rounds, learning rate 0.08, 63 leaves, 0.8 row and column sampling): on the whole shipped train sides over 5 seeds it is 0.031 (2022), 0.101 (2023, one seed at 1.5054) and 0.016 (2024), standard deviations 0.012, 0.042 and 0.006. The start rests on the collection break, not on these scores.
- The prediction point is the discovery of the fire: the model knows what the first fire report holds (date and hour, the point of origin, state, county and land owner, and the agency, unit and system that report it). The target is the general cause the closed report records, in the NWCG cause standard of August 2020, to which Short mapped the older systems' codes.
- The target is the cause the record carries at the 7th edition's extraction (FPA_FOD_20260615), not a value fixed once: the archive warns that "the data are dynamic and may change over time", every edition re-issues all years, and a cause filed as undetermined is re-coded when its investigation closes. In the modern system the value is settled by the extraction (109 of the interagency system's 321,611 wildfire records of 2022-2024 were modified after 2026-06-15), but whether the 7th edition re-coded earlier years against the 6th is not checked: the 6th edition's archive page answers 403 and its map service is not started.
- Note: a fire enters the release only with a discovery date, a final fire size and a point at least as precise as a Public Land Survey System section, so every row is a closed report and its point is the origin as the closed report gives it; at the first call a dispatcher holds a reported location an origin examination can move.
- We leave out the 689,382 fires whose general cause is "Missing data/not specified/undetermined" (25.9%): the pool the use case would score, not a class. It is two pools: 418,586 fires the release classifies `Human` with no general cause (24.1% of 2020's fires, 2.4% of 2021's) and 270,796 with no cause information at all (15.0% of 2020's fires, 18.6%, 24.6% and 23.8% of the test years); no fire in it is classified `Natural`.
- We leave out the 91,803 fires coded "Other causes", the standard's residual ("any wildfire that does not fit into the identified general or specific cause", BLM glossary). Until 2020 it holds under 1% of each year's fires, because the older systems' residual code ("9-Miscellaneous" in the NASF list, about 20% of the database's fires of 1992-2017 by NWCG's standard summary) was mapped into the undetermined pool instead, where it is the 418,586 fires classified `Human` with no general cause (24.1% of 2020's fires against 2.4% of 2021's). From 2021, when the interagency systems (IRWIN, then InFORM) replace the federal and state ones and the code is filed as reported, it holds 18-28%, most of it in a few states (share of each state's fires in 2021-2024: Colorado 26-69%, Michigan 49-95%, Indiana 49-70%, Kansas 77-78% in 2021-2022 and 0-2% after): a recording convention of those states' reports on top of the standard's arrival, read off the state and the year (decision tables; LEAK-13). The two buckets together are 30.5% of 2018's fires, 24.7% of 2020's, 30.8% of 2021's and 30.5%, 23.7% and 23.0% of the test years, so leaving the class out is what keeps the training and test populations comparable across the break. LEAK-25 as amended on 2026-11-02 (noaa_storm_events_damage) keeps such a class only when it is not read off the recording context, and that fails here (next sentence). Kept as a class, it would be 25-35% of the labelled fires of each test window, against about 1% of the labelled fires of the training years before 2021 (at most 1.1% in 2015-2020). On the three test years, an untuned LightGBM on the state and the date alone ranks the class with ROC AUC 0.805, 0.767 and 0.799 (2022, 2023, 2024), matching or beating the same model on every input (0.807, 0.790, 0.668; one seed per year).
- We drop the 654 named fires whose record comes only from the ICS-209 situation reports or the MTBS perimeters (source systems IA-ICS209, IA-MTBS): such a record exists because the fire grew large, and its cause is named for 652 lightning fires and 2 power-line fires out of 4,258 (LEAK-10, LEAK-13).
- We drop two other encodings of the cause (LEAK-10): NWCG_CAUSE_CLASSIFICATION (Human or Natural, "Natural" exactly where the target is) and NWCG_CAUSE_AGE_CATEGORY ("Minor" for every fire of "Misuse of fire by a minor").
- We drop what is known only after discovery (LEAK-10): the containment date, day and time, the final size and its class, the fire's name (it can spell the cause: 2,287 of the 2,512 names with "LIGHTNING" are Natural), the fire code for cost tracking, the complex, and the ICS-209 and MTBS ids and name, which exist only for fires that grew large.
- We drop the record ids (FOD_ID, FPA_ID, OBJECTID, GLOBALID, the local report and incident numbers) and the copies of kept columns: the fire year and day of year (the date), the two unit names (their codes), and the county name and number (the five-digit FIPS code).
- The discovery time, local "HHMM", becomes `discovery_hour`, the hour with the minutes as a fraction. It is missing for 31% of the records (21.5% of the kept fires), by reporting system and state (federal systems 0.3%, nonfederal 43%, interagency 22%: IRWIN 68%, InFORM 10%, where Texas reports 63% without a time, 5 of the 55 states and territories have no record without one and the median state is at 3.1%), and falls with the system change (30-60% in the 1990s, 35.3% in 2020, 4.4-14.8% since 2021). In the test years it differs by cause, from 2.8% (Natural) to 21.5% (Smoking) and 0% for firearms (human against natural ROC AUC 0.545, 0.592 within state). Its missingness is no shortcut to the cause: once the reporting unit is in the model, the weighted Cramer's V of the hour's missingness with the class is 0.090 (2022-2024 rows, the 59 largest units), and a model on format and missingness features alone scores 1.85973 against 1.83804 for the training class shares alone.
- The land owner "MISSING/NOT SPECIFIED" is set missing (CLEAN-10): 1,077,672 records (294,260 of the kept fires), 60% of the nonfederal records and 1.4% of the federal ones, 16.7-43.2% of each year's kept fires in 2005-2020 (37-64% of all of each year's raw records in 1992-2020) and about 0% after (at most 0.3% for any cause in the test years, 0.26% in 2024); two "Private" become "PRIVATE".
- Class-dependent recording (record marker `Class-dependent Recording`; LEAK-13): what is recorded differs by cause in three kept columns and in the class that was removed. The hour of discovery is missing at rates that run from 0.0% (firearms and explosives use) to 30.6% (power generation) within the 2022 window and 0.0% to 27.9% (fireworks) within the 2024 one, against the 2.8% to 21.5% the pooled note above quotes; the county code is missing only in training, at 13% (firearms) to 90% (misuse by a minor) of the federal records; and the land owner was unrecorded for 16.7-43.2% of each year's kept fires before 2021 and about 0% after. How much the recording alone gives away: once the reporting unit is in the model, the weighted Cramer's V with the class is 0.083 for the coordinates' decimals, 0.090 for the hour's missingness and 0.057 for the owner's missingness (2022-2024 rows, the 59 largest units), and a model on format and missingness features alone scores 1.85973 against the training class shares' 1.83804, while adding format features to the honest baseline is worth -0.0005. What was done: the residual class "Other causes", which a few states' reporting habit puts in the record, is removed; the hour, the county and the owner are kept as recorded, each with the note above.
- The point is the fire's point of origin (NAD 83), "at least as precise as a Public Land Survey System section"; its precision follows the reporting system, not the cause within a system (the number format alone: macro ROC AUC 0.506). The county is the five-digit FIPS code from the report (missing for 60% of federal records). In federal records its missingness differs by cause, from 13% (firearms) to 90% (misuse by a minor), 79% for arson and debris burning against 48-52% for natural, power-line and recreation fires, most likely by agency and region; in the test years no kept fire lacks it (0 of 141,248), so the gap exists only in training (11-13% of each train side, 0% of each test window; review issue 9). Nothing is filled where the model is scored, since no test fire lacks a code; filling the training gap from the nearest fire with a code gains a mean -0.005 log loss (-0.017 to +0.000 over 3 windows and 2 seeds). Kept as published, no missing-value flag.
- The reporting fields stay (system type, system, NWCG agency and unit, source unit): the report is filed by them, so they are known at discovery (USE-6). They carry each system's recording conventions (the older systems of Georgia, Mississippi and South Carolina code no firearms fire, and Georgia's codes no power-line or fireworks fire either; South Carolina's code 521 power-line and 138 fireworks fires, Mississippi's 16 fireworks fires), and the test years are one system (InFORM): untuned LightGBM scores better without them in all three test years (log loss 1.403 against 1.432 in 2024, 1.490 against 1.615 in 2023, 1.378 against 1.433 in 2022; one seed, 300k training fires; second round: -0.023 in 2022 and -0.019 in 2024 without them). The linear evidence depends on the specification: a logistic regression on the first encoding scored worse without them (2022: 1.4151 with all fields, 1.4491 without the two system fields, 1.4501 without all five; 200k training fires), while with the date and hour encoded and one-hot units (minimum frequency 20) it prefers dropping them in 2022 (1.3180 against 1.3313) and keeping them in 2024 (1.3295 against 1.3420; both measured before the train filter of 2026-12-12, on train sides the definition no longer builds, while the three LightGBM measurements were re-run on the shipped rows). So the curator's bar for dropping them (they hurt every model, or leak) is met in 2022, not in 2024; they are known at discovery and stay (USE-6; curator, 2026-12-03, review issue 3).
- Note: `source_reporting_unit` is the source system's own unit code, not unique across systems: 205 codes occur in more than one state (313,185 kept fires, 29%), 337 carry more than one unit name and 18 map to more than one NWCG unit; the state and the NWCG unit tell them apart. Kept as published, except for the spelling: `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` are stripped of stray spaces and upper-cased in cleaning, so that one unit is one level (CLEAN-1; Andrej, 2026-12-16, review issue 14). 22 levels collapse (12, 10 and 1), 4,718 rows (0.43%) sit in a non-canonical spelling and 189 of them in a test window; on the raw table from 2005 on no collapsed group carries more than one unit name, so the fix reunites a unit with itself and merges nothing that was separate. Left as published, 1,062 scored fires could not pool their own unit's history and 35 had no training row under their spelling at all.
- Note: the Idaho National Guard's training range (unit USIDIDNG) reports 710 fires since 2020, all "Firearms and explosives use", 561 of the 1,355 of that class in the test years: a property of the place, known at discovery, kept.
- Note: the class shares drift (power lines and equipment rise since 2019, arson falls). Smoking falls in 2021-2024 because the state systems coded it more (Colorado: 19.7% of the nonfederal fires against 2.2% of the interagency ones, 2019-2021) and stays flat at 2.1% within InFORM; equipment rises within InFORM too (12.8% to 16.2%), a real drift. The fires without a determined cause or with "Other causes" are 49.1%, 48.4% and 46.7% of the 2022, 2023 and 2024 records, no rise at the end that would mark causes still being investigated (LEAK-24). The undetermined share alone rises, 15.0% (2021), 22.2%, 28.8%, 28.7% (2024), as states such as Kansas stop coding "Other causes"; within 2024 it shows no fall-off at the end (by quarter 23.5%, 30.8%, 31.4%, 28.3%, Q4 below Q3), so no censoring signature. A second edition to compare against was not obtained.
- Note: 2,030 surplus fires in 1,585 groups share every input and the cause with another fire: 93% of the groups (1,475) differ in final size, fire name or local report id, so they are separate fires at one survey-section point on one day (a lightning storm, fires along a railroad); of the 110 groups equal in all three, 95% have no name and no local id in any row, so only 5 groups (7 surplus fires) agree on a name or id present, and no test-year group (51) agrees in all three. Some points repeat as placeholders (the most repeated point holds 89 kept fires). Kept (LEAK-18): copies share their date, so they never fall on both sides of a split.
- Protocol (LEAK-9): counts computed over the test rows help. A point count over all rows gains +0.002 (2022) and -0.007 (2024) log loss; the gain comes from counts of the other test-window fires of the same day (unit, 0.1- and 1-degree cell, state, nation), including fires discovered later that day or without an hour, of the next 7 days, and later fires at the same point: 0.0115 log loss per split over an honest model with past-only counts (third round, fixed protocol). A participant uses past-only counts, and same-day counts only of the fires discovered at an earlier hour that day, and may not read the other test rows. A participant also trains on the rows the fold's training side gives, not on every earlier row in the frame: the rows each fold withholds are worth -0.0367 log loss on the 3-split mean, and they are another fold's test rows.
- Row budget: with the 3-month gap and each fire's known date the train sides hold 922,491 (2022), 960,911 (2023) and 1,014,087 (2024) fires; the newest is above TabArena v0.2's budget of 1M training rows, so the dataset ships only as this `_1m` version (Lennart, 2026-10-21). Each test window keeps all of its 44,931 to 49,610 fires (under 500k). The frame holds 1,094,292 of the 1,094,742 fires with a named cause since 2005: the known-cause filter leaves 450 fires of 2020-2021 in no window (38 of 2020 and 412 of 2021, whose cause reached the national record in 2024 (384), 2025 (38) or 2026 (28); Nebraska 248 and North Dakota 110, debris burning 230 and natural 91), and a row no split uses is not kept. The shares the train sides hold (84.3%, 87.8%, 92.6%) are the same on either count. A benchmark sub-samples the train sides, by default the newest million (all of 2022's and 2023's, all but the 14,087 oldest of 2024's). Until 2026-12-01 the definition drew a random 1M of all earlier fires since 1992 itself; the framework now leaves the train sample to the benchmark.

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 year, walking back from the newest data, newest first; train is all earlier data up to a gap of 3 months. Each train side keeps only the rows whose label was known (by `cause_known_date`) before its window starts. The test windows by `discovery_date`, as listed: 2024-01-01 to 2024-12-31 (46,707 test, 1,014,087 train rows); 2023-01-01 to 2023-12-31 (44,931 test, 960,911 train rows); 2022-01-01 to 2022-12-30 (49,610 test, 922,491 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

The yearly windows, the 3-month gap and the known-cause filter stand for the discovery-time use; the retrospective attribution of the fires whose record names no cause has no delay of its own and is scored by the same per-fire model. A calendar year is the test window, and each trains on the fires discovered before it, from 2005 on, as for a model refit once a year after the season. A year covers every season, so no window is one atypical fire season; the 2022 window's newest fire is dated 30 December, because the release holds no record dated 2022-12-31. A gap of 3 months and each fire's own known date (SPLIT-10; curator, 2026-12-04, review issue 10, b, and 2026-12-12, review issue 11, b): each window trains on the fires discovered by 30 September of the year before whose cause the national record held before the window began (`cause_known_date`, the split's filter, no input), as a refit on 1 January reads that record and learns only causes already reported. The cause is certified in the final fire report, approved after the fire is out (the National Park Service certifies it within ten days of the fire being declared out, RM-18); a fire whose investigation is open is filed as undetermined ("Under investigation", PMS 910) and so is left out until its cause is set. The release gives no approval or arrival date; NIFC's InFORM layer gives both for the fires it serves (2019 on). For the certified (mostly federal) reports the known date is the approval, a median 67 to 78 days after discovery (55-59% within 3 months, 79-82% within 6, 95-97.5% within 12, kept fires of 2020-2023). The state and local reports (72-77% of a year's fires) have no approval step, and 90-97% were never edited after they arrived, so their cause is the one they were filed with; but they arrive in yearly bulk uploads of the state systems a median 8 to 16 months after discovery (252 to 489 days for the fires of 2021-2023), so their known date is the creation of their InFORM record. A fire InFORM does not serve (all fires before 2019, the older systems' records) counts as known 3 months after discovery, so the gap alone decides for it. Against the gap alone the filter removes 25,097, 34,150 and 25,893 fires (2022, 2023, 2024 windows), 64%, 71% and 47% of the fires of the last nine months of each train side, more often debris burning and arson than those months' fires and less often lightning. The filter is a selection on who reports, not a uniform haircut: state and local reports take 93-96% of every window's removals against 75% of the eligible rows, Indiana loses 59.7% of its 2024-window training fires, Kansas 17.5% of its 2023 ones and Michigan 14.0%, and at equal training size the filter costs +0.020 (2024) and +0.029 (2022) log loss and nothing in 2023, a cost the state and local agencies carry alone. The three-month fallback decides for 5,108 of the 36,876 fires (13.8%) in the last nine months of the 2024 window's train side. The training sides hold 922,491, 960,911 and 1,014,087 fires, 84.3%, 87.8% and 92.6% of the kept fires, above SPLIT-14's floor. The 2022 window's 2021 fires came through IRWIN before InFORM, and the public copy of IRWIN (WFIGS) gives a few of them an earlier creation: counted with it, 746 more fires would train in 2022 (738 in 2023, 51 in 2024). The release's causes are those of its extraction (the 2020 fires 15 to 27 months after discovery), so the training fires keep causes set later. The reporting systems changed in 2020-2021 (curation notes): the test years are 99.9% interagency records (InFORM), the training sides 2.7% (2022), 6.5% (2023) and 11.4% (2024). The windows are the three newest years because only these years are reported in the interagency system a deployed model meets; older years (2019, 2014) would test reporting systems and cause conventions no agency uses now. Recent history scores better, within the noise: untuned LightGBM (300k sampled training fires, one seed) gives log loss 1.363 / 1.461 / 1.353 (2024 / 2023 / 2022) on the full history and 1.302 / 1.378 / 1.339 on the fires since 2016, differences of 0.014 to 0.083 against a 5-seed spread of this family of models of 0.016 to 0.101 on the whole train sides, and a regularized LightGBM gains 0.055 on average from the last 10 years only (measured before the train filter of 2026-12-12); the date is a feature and the recent years are on the train side, so a participant may weight them. The history starts in 2005, where the benchmark's million-fire sample reaches back to anyway: the start rests on the 1990s collection break (SPLIT-20), and the scores only support it: all fires since 1992 trained a worse LightGBM (+0.012 log loss, one seed; second round, 3 seeds: medians +0.011 / +0.003 / +0.013, inside the 5-seed spread of 0.016 to 0.101 measured for that configuration on the whole train sides) and linear model (+0.017), a 2010 start moved the second round's medians +0.012 / -0.013 / +0.008 (2022 / 2023 / 2024), and a history from 2020 only would leave the 2022 window 57,500 training fires of its 229,751 (25.0%), under the training floor.

3 repeat(s) x 1 fold(s) with seed 4267; train 922,491 to 1,014,087 rows, test 44,931 to 49,610 rows. Prediction horizon: 1 years. Gap between train and test: 3 months. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1014087 | 46707 | 2005-01-01 00:00:00 | 2023-09-30 00:00:00 | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |
| 1 | 0 | 960911 | 44931 | 2005-01-01 00:00:00 | 2022-09-30 00:00:00 | 2023-01-01 00:00:00 | 2023-12-31 00:00:00 |
| 2 | 0 | 922491 | 49610 | 2005-01-01 00:00:00 | 2021-09-30 00:00:00 | 2022-01-01 00:00:00 | 2022-12-30 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows fpa_fod_wildfire_cause_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2024 - Dec 2024 | 46707 | 0.927 | Arson/incendiarism 9.2%, Debris and open burning 37.8%, Equipment and vehicle u… | Arson/incendiarism 16.0%, Debris and open burning 34.7%, Equipment and vehicle … | 9.008 | source_system (9.01), source_system_type (8.65), owner_descr (2.28) | 0.0458 |
| 1 | Jan 2023 - Dec 2023 | 44931 | 0.878 | Arson/incendiarism 10.0%, Debris and open burning 41.2%, Equipment and vehicle … | Arson/incendiarism 16.1%, Debris and open burning 34.6%, Equipment and vehicle … | 10.251 | source_system (10.25), source_system_type (9.82), owner_descr (2.65) | 0.0172 |
| 2 | Jan 2022 - Dec 2022 | 49610 | 0.843 | Arson/incendiarism 10.9%, Debris and open burning 43.9%, Equipment and vehicle … | Arson/incendiarism 16.0%, Debris and open burning 34.2%, Equipment and vehicle … | 12.047 | source_system (12.05), source_system_type (10.66), owner_descr (2.73) | 0.0561 |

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

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 2,030 exact duplicate row(s) (0.2% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 108 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `time_newest_period_short`: The newest 30 days are December 2024, the season's low: 48.6 kept fires a day against a median of 48.5 over the Decembers of 2005-2023 (19.2 to 127.3), not fires missing at the release end (Andrej, 2026-12-12, review issue 11).

## Data checks

### Feature summary

<details>
<summary>Show the table (13 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| owner_descr | category | 294260 | 26.89 | 15 | PRIVATE, USFS, BIA, STATE OR PRIVATE, BLM, STATE, TRIBAL, NPS, MUNICIPAL/LOCAL,… |
| fips_code | category | 121674 | 11.12 | 3031 | 04005, 06065, 06037, 06019, 06071, 41017, 16049, 40089, 06073, 40127 |
| source_system_type | category | 0 | 0 | 3 | NONFED, FED, INTERAGCY |
| source_system | category | 0 | 0 | 21 | ST-NASF, IA-INFORM, DOI-WFMI, FS-FIRESTAT, ST-TXTXS, ST-CACDF, IA-IRWIN, ST-ALA… |
| nwcg_reporting_agency | category | 0 | 0 | 11 | ST/C&L, FS, BIA, BLM, NPS, FWS, TRIBE, BOR, DOE, DOD |
| nwcg_reporting_unit_id | category | 0 | 0 | 1797 | USTXTXS, USGAGAS, USNCNCS, USFLFLS, USNYNYX, USSCSCS, USTXPRI, USALALS, USMSMSS… |
| source_reporting_unit | category | 0 | 0 | 5349 | NCNCS, GAGAS, FLFLS, SCSCS, TXTXS, TXPRI, TXVFD, KYKYS, WIWIS, VAVAS |
| nwcg_general_cause | category | 0 | 0 | 11 | Debris and open burning, Natural, Arson/incendiarism, Equipment and vehicle use… |
| state | category | 0 | 0 | 54 | TX, GA, CA, NC, FL, NY, OR, SC, AZ, CO |
| discovery_date | datetime64\[ns\] | 0 | 0 | 7304 | 2005-03-12 00:00:00, 2006-03-04 00:00:00, 2006-03-05 00:00:00, 2011-02-19 00:00… |
| discovery_hour | float64 | 234997 | 21.47 | 1440 | 15.0, 14.0, 16.0, 13.0, 17.0, 12.0, 14.5, 15.5, 18.0, 13.5 |
| latitude | float64 | 0 | 0 | 834182 | 33.3517, 33.3003, 47.8753, 47.8725, 47.9689, 47.8672, 33.75, 47.8755, 47.8747, … |
| longitude | float64 | 0 | 0 | 892004 | -110.4511, -94.9164, -110.4342, -79.7667, -97.12, -94.9997, -119.7861, -92.0, -… |

</details>

### Target distribution

<details>
<summary>Show the table (11 rows)</summary>

| nwcg_general_cause | count | pct |
|---|---|---|
| Debris and open burning | 389152 | 35.56 |
| Natural | 194277 | 17.75 |
| Arson/incendiarism | 168813 | 15.43 |
| Equipment and vehicle use | 137431 | 12.56 |
| Recreation and ceremony | 68853 | 6.29 |
| Power generation/transmission/distribution | 36837 | 3.37 |
| Smoking | 34326 | 3.14 |
| Misuse of fire by a minor | 32445 | 2.96 |
| Fireworks | 15397 | 1.41 |
| Railroad operations and maintenance | 12529 | 1.14 |
| Firearms and explosives use | 4232 | 0.39 |

</details>

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| latitude | 109429 | 37.5304 | 5.78048 | 13.3525 | 69.4681 |
| longitude | 109429 | -95.4348 | 15.528 | -168.87 | 144.722 |
| discovery_hour | 85852 | 14.595 | 4.13961 | 0 | 23.9833 |

### Categorical features

<details>
<summary>Show the table (48 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| discovery_date | 1 | 2005-03-12 00:00:00 | 98 | 0.09 |
| discovery_date | 2 | 2006-03-04 00:00:00 | 92 | 0.08 |
| discovery_date | 3 | 2006-03-05 00:00:00 | 92 | 0.08 |
| discovery_date | 4 | 2011-02-19 00:00:00 | 87 | 0.08 |
| discovery_date | 5 | 2006-03-08 00:00:00 | 80 | 0.07 |
| fips_code | 1 | &lt;NA> | 12228 | 11.17 |
| fips_code | 2 | 04005 | 707 | 0.65 |
| fips_code | 3 | 06065 | 622 | 0.57 |
| fips_code | 4 | 06037 | 456 | 0.42 |
| fips_code | 5 | 06019 | 414 | 0.38 |
| nwcg_general_cause | 1 | Debris and open burning | 38849 | 35.5 |
| nwcg_general_cause | 2 | Natural | 19375 | 17.71 |
| nwcg_general_cause | 3 | Arson/incendiarism | 16961 | 15.5 |
| nwcg_general_cause | 4 | Equipment and vehicle use | 13706 | 12.53 |
| nwcg_general_cause | 5 | Recreation and ceremony | 6970 | 6.37 |
| nwcg_reporting_agency | 1 | ST/C&L | 82962 | 75.81 |
| nwcg_reporting_agency | 2 | FS | 11847 | 10.83 |
| nwcg_reporting_agency | 3 | BIA | 7094 | 6.48 |
| nwcg_reporting_agency | 4 | BLM | 5373 | 4.91 |
| nwcg_reporting_agency | 5 | NPS | 983 | 0.9 |
| nwcg_reporting_unit_id | 1 | USTXTXS | 8528 | 7.79 |
| nwcg_reporting_unit_id | 2 | USGAGAS | 8508 | 7.77 |
| nwcg_reporting_unit_id | 3 | USNCNCS | 6084 | 5.56 |
| nwcg_reporting_unit_id | 4 | USFLFLS | 4399 | 4.02 |
| nwcg_reporting_unit_id | 5 | USNYNYX | 3557 | 3.25 |
| owner_descr | 1 | PRIVATE | 47142 | 43.08 |
| owner_descr | 2 | &lt;NA> | 29377 | 26.85 |
| owner_descr | 3 | USFS | 10321 | 9.43 |
| owner_descr | 4 | BIA | 5879 | 5.37 |
| owner_descr | 5 | STATE OR PRIVATE | 4129 | 3.77 |
| source_reporting_unit | 1 | NCNCS | 5384 | 4.92 |
| source_reporting_unit | 2 | GAGAS | 4921 | 4.5 |
| source_reporting_unit | 3 | FLFLS | 4399 | 4.02 |
| source_reporting_unit | 4 | SCSCS | 3453 | 3.16 |
| source_reporting_unit | 5 | TXTXS | 3094 | 2.83 |
| source_system | 1 | ST-NASF | 57543 | 52.58 |
| source_system | 2 | IA-INFORM | 18012 | 16.46 |
| source_system | 3 | DOI-WFMI | 11726 | 10.72 |
| source_system | 4 | FS-FIRESTAT | 9668 | 8.83 |
| source_system | 5 | ST-TXTXS | 4212 | 3.85 |
| source_system_type | 1 | NONFED | 67709 | 61.87 |
| source_system_type | 2 | FED | 22128 | 20.22 |
| source_system_type | 3 | INTERAGCY | 19592 | 17.9 |
| state | 1 | TX | 11880 | 10.86 |
| state | 2 | GA | 8588 | 7.85 |
| state | 3 | CA | 8175 | 7.47 |
| state | 4 | NC | 6313 | 5.77 |
| state | 5 | FL | 4720 | 4.31 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27e55-4c32-73a5-8382-0742b43d22ef |
| checksum | v2:8ce2f2da8ea884ed3561c5158672ed88a972f0f3dd886decd3a52872b81b86af |
| built_at | 2026-12-16T10:11:03+00:00 |
| path | fpa_fod_wildfire_cause_1m/01a27e55-4c32-73a5-8382-0742b43d22ef |
| data_foundry_version | 0.0.5 |
| git_sha | b646d5b9bf018570046122e6ffba031be29608fa |
| libraries | {'python': '3.13.15', 'pandas': '2.3.3', 'numpy': '2.5.5', 'pyarrow': '24.0.0', 'scikit-learn': '1.7.2', 'polars': '2.2.0'} |
