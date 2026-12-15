---
report_format: data-foundry-report-v2
unique_name: aeolus_rebuilt_1m
container_format: 2
checksum: v2:23184ab222d587f7ab1e41fe1b73ac7ff2f188dcf15266da38f72c15538addb0
build:
  uuid: 01a2727e-8d6e-71a8-8bd3-4b3dddf51fdd
  checksum: v2:23184ab222d587f7ab1e41fe1b73ac7ff2f188dcf15266da38f72c15538addb0
  built_at: '2026-12-14T03:01:28+00:00'
  path: aeolus_rebuilt_1m/01a2727e-8d6e-71a8-8bd3-4b3dddf51fdd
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
  n_rows: 13690703
  n_features: 43
  dtypes:
    category: 8
    datetime64[ns]: 1
    float64: 28
    int64: 7
  n_test_dataset_rows: null
task:
  target: ARR_DEL15
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: ARR_DEL15
  time_on: FL_DATE
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 14
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: days
  reason: 'No source states a refit cadence: the authors split 1-15 June 2024 chronologically
    6:2:2 (Sec. 4.1), so they test about three days after nine, one stretch and no
    season, and we depart from it. Two weeks keep a window under the 500k-row test
    cap and spread a single storm or outage over fourteen days, while the cutoffs
    choose the seasons (one week would let one event carry a window: on 19 July 2024,
    the CrowdStrike outage, 58.3% of the flights were late; a calendar month holds
    more than 500k flights). The three windows are fortnights of 2024 chosen by season
    (CC 2026-11-10), newest first: 2024-12-18 to 12-31, the newest, in the holiday
    peak (25.9% of the operated flights late); 2024-07-03 to 07-16, the summer peak
    (26.9% late, and the largest shift of the weather inputs against the train side,
    PSI 2.43 on the temperatures); and 2024-03-13 to 03-26, a spring fortnight near
    the average (21.3% late against 20.7% of all flights). By month the late share
    is highest in June and July (25 to 30%) and lowest in October and November (13
    to 16%). Every fortnight from 17 January 2024 on keeps half the flights for training
    and none of 2023 does, so each train side holds the same season of 2023 once.
    We leave out 17-30 July, which holds the CrowdStrike outage: one airline''s five-day
    outage would make a third of the score. Train is every flight from 2023 on dated
    at least two days before the window (a one-day gap): a flight''s arrival delay
    is known only once it has landed, and the previous evening''s flights land after
    midnight. The 17,947 flights of 2024-12-17, the gap before the newest window,
    lie in no split, so the frame leaves them out.'
  n_train:
    min: 7987461
    max: 13426458
  n_test:
    min: 264245
    max: 278071
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: ARR_DEL15
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_feature_rare_rate_shift
  accepted: {}
decisions:
- Each airport's weather comes from its nearest observing station
- Scheduled local times are converted to UTC with each airport's time zone
- The weather is the reading of the full hour before the scheduled departure
- Cancelled and diverted flights are not rows
- The aircraft's previous flight, as known at the prediction point
---

# aeolus_rebuilt_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `ARR_DEL15`, scored with `roc_auc` on temporal splits by `FL_DATE`. 13,690,703 rows and 43 features. Source: GOV Website (2026).

Built as `01a2727e-8d6e-71a8-8bd3-4b3dddf51fdd` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a US domestic flight arrive 15 minutes or more late?

**Use case.** Shortly before departure, an airline, an airport or a travel app estimates which of the coming flights will arrive late, from the schedule, where the aircraft is, the current weather and the traffic at both airports.

**One row.** One US domestic flight of 2023-2024 that operated (left and arrived where scheduled).

**Predicted.** Whether it arrives at least 15 minutes after its scheduled arrival (the US DOT definition); about one flight in five does.

**Known at prediction time.** At the full hour before the scheduled departure: the date, airline, flight number, route, distance, scheduled times, the airports' locations and weather for that hour, where the aircraft's previous flight is, and the airports' traffic (flights scheduled in the coming hour, flights that left or landed in the hour before, with their delays).

**What the test data stands for.** Each test window is two weeks of 2024: the holiday peak (18-31 December), the summer peak (3-16 July) and a spring fortnight (13-26 March); training is every flight from 2023 on dated at least two days before the window, of which a benchmark fits on a random million of the newest year.

**Our changes to the source.** Rebuilt from the DOT's flight records and Meteostat's station weather instead of the Aeolus release: the weather is read at the right hour, March 2024 and the flights of 43 airports the release dropped are back, and the aircraft's previous flight is added.

> **Use case fit: approximate (a stand-in with a known gap).** Cancelled and diverted flights (1.6%; 1.2 to 2.0% of a test window) are not rows: the test data holds only flights that operated, which is not known an hour before departure. The aircraft is the one that flew; a swap decided after the prediction point is kept (notes).

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/aeolus_rebuilt.md`](../../../../curation/records/aeolus_rebuilt.md)
- The original source: <https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGJ>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/aeolus_rebuilt/`. To get them:

```text
Four public origins, downloaded on 2026-10-26 into local-data-warehouse/aeolus_rebuilt/ (0.8 GB). No login.

1. BTS, Reporting Carrier On-Time Performance (1987-present): the monthly files of December 2022 to December
2024 (25 zips; the server dates them 2023-03-16 to 2025-03-14).

mkdir -p local-data-warehouse/aeolus_rebuilt/bts && cd local-data-warehouse/aeolus_rebuilt/bts
for ym in 2022_12 2023_{1..12} 2024_{1..12}; do
    curl -fO "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_${ym}.zip"
done
cd ..

2. BTS, Master Coordinate (Aviation Support Tables: the position of every airport sequence id): on
https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FLL choose "Download", tick all fields and save the zip as
T_MASTER_CORD.zip (it holds T_MASTER_CORD.csv). The form posts back to the same page; a scripted download has to
send its __VIEWSTATE fields.

3. NOAA, the station history of the Integrated Surface Database (the observing stations' positions):
curl -fO https://www.ncei.noaa.gov/pub/data/noaa/isd-history.csv

4. Meteostat: the station database, then the hourly dumps of 2022 to 2025 of the stations the definition maps
to the airports (nearest qualifying station, README decision 1):
curl -fO https://data.meteostat.net/stations.db
for year in 2022 2023 2024 2025; do mkdir -p meteostat/hourly/$year; for station in $STATIONS; do
    curl -f -o meteostat/hourly/$year/$station.csv.gz https://data.meteostat.net/hourly/$year/$station.csv.gz
done; done
with STATIONS =
    4P0GT 56FNV 70026 70133 70200 70219 70261 70273 70296 70321 70326 70350 70361 70367 70371 70381 70386
    70387 70395 70454 70580 72201 72202 72203 72204 72205 72206 72207 72208 72211 72214 72216 72218 72219
    72221 72223 72226 72228 72231 72234 72235 72240 72241 72243 72247 72248 72250 72251 72252 72253 72255
    72256 72258 72259 72261 72263 72265 72266 72267 72268 72270 72274 72278 72288 72290 72295 72297 72302
    72306 72308 72310 72312 72314 72315 72317 72323 72324 72326 72327 72334 72335 72344 72351 72353 72355
    72356 72363 72365 72384 72386 72389 72392 72394 72399 72401 72403 72405 72406 72407 72408 72411 72414
    72421 72422 72423 72425 72428 72429 72432 72434 72435 72438 72439 72440 72445 72446 72450 72451 72464
    72466 72476 72480 72488 72492 72493 72494 72502 72503 72505 72507 72508 72509 72510 72513 72515 72517
    72518 72519 72520 72521 72524 72526 72528 72529 72530 72532 72533 72534 72535 72536 72537 72539 72543
    72544 72545 72546 72548 72549 72550 72551 72552 72557 72562 72564 72565 72566 72569 72572 72574 72577
    72578 72592 72597 72606 72607 72617 72628 72635 72637 72639 72640 72641 72643 72644 72645 72648 72651
    72655 72658 72659 72662 72665 72666 72670 72672 72677 72681 72691 72693 72698 72713 72744 72745 72747
    72753 72755 72763 72764 72772 72773 72774 72775 72779 72781 72782 72783 72785 72793 74486 74493 74521
    74545 74745 74754 74756 74757 74783 74787 74791 78514 78526 78543 78547 8RXA6 91165 91182 91190 91212
    91232 91285 91765 A13Z0 A4QYJ KACV0 KASE0 KATW0 KAZO0 KBLI0 KBMI0 KBQK0 KBRD0 KBTR0 KBZN0 KCDC0 KCHO0
    KCIU0 KCKB0 KCLL0 KCMI0 KCNY0 KCSG0 KCWA0 KDEC0 KDHN0 KEAR0 KEAU0 KECP0 KEGE0 KELM0 KEWN0 KFAY0 KFLG0
    KGCK0 KGFK0 KGRK0 KGTR0 KGUC0 KHDN0 KHGR0 KHIB0 KHOB0 KHPN0 KHRL0 KHXD0 KHYA0 KHYS0 KIAG0 KIDA0 KIMT0
    KITH0 KIWA0 KJLN0 KJMS0 KJQF0 KJST0 KLBE0 KLBL0 KLCK0 KLFT0 KMBS0 KMCW0 KMFE0 KMGW0 KMHK0 KMLU0 KMOT0
    KMTJ0 KMVY0 KNYL0 KOAJ0 KOWB0 KPAE0 KPBG0 KPGD0 KPGV0 KPHF0 KPIB0 KPIE0 KPLN0 KPRC0 KPSC0 KPSM0 KPSP0
    KPUW0 KPVU0 KRDM0 KRHI0 KRSW0 KSAF0 KSBP0 KSFB0 KSGU0 KSJC0 KSMF0 KSNA0 KSRQ0 KSTS0 KSUN0 KSWO0 KTTN0
    KTVC0 KTWF0 KTXK0 KTYR0 KUNV0 KVEL0 KVLD0 KWYS0 KXNA0 LJ957 M44D9 O5PFW OQRHP OZNF7 PASC0 PHKO0 SC9N0
    TJPS0 TRGWI

`_prepare_raw_files` reads every file under meteostat/hourly/ (more stations do no harm) and writes
flights.parquet and weather.parquet next to them.

SHA-256 (first 16 hex digits): T_MASTER_CORD.zip 5ca8c8a826c3397b, stations.db e77981135762ade8,
isd-history.csv 1994747ab4af1b97; BTS 2022_12 93ef0f6ede001547, 2023_1 327924faa362d360, 2023_2
bfa6eb7bebb53f10, 2023_3 1a61dce7c50e5c4f, 2023_4 adf3ecf6e3763a55, 2023_5 aec2e926b11e55f8, 2023_6
67dc6b993ba2e7c2, 2023_7 b1b73635dcb2add3, 2023_8 d374aa3ec2b844d4, 2023_9 4e7bc3f76857accd, 2023_10
a92cc51c6bb1e7fc, 2023_11 9ad54595568704a1, 2023_12 c8391a3f06749b6e, 2024_1 fe089b45523f9d4a, 2024_2
8463683d100504a9, 2024_3 e2c5021406f480e8, 2024_4 d8b1e88626a7375d, 2024_5 03e4ae26c2d1247d, 2024_6
4f329439fd6892aa, 2024_7 4d992fee134137b3, 2024_8 58d651379af90cc4, 2024_9 c0df7503b0050ca4, 2024_10
a417136d6c166373, 2024_11 26b6e89e7c1f6616, 2024_12 a324577aa76d1f0a.
```

On first use, `_prepare_raw_files` writes `flights.parquet`, `weather.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/aeolus_rebuilt_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/aeolus_rebuilt_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGJ |
| year | 2026 |
| domain | industry & manufacturing |
| license | BTS on-time data and the NOAA ISD station list: US government works (public domain); Meteostat weather and station data: CC BY 4.0 (https://dev.meteostat.net/license) |
| data_tags | Non-IID, Temporal, Spatial |
| reference | bts2026ontime,meteostat2026hourly,xu2025aeolus |
| rows x columns | 13,690,703 x 44 |
| task.target | ARR_DEL15 |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | ARR_DEL15 |
| task.time_on | FL_DATE |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Xu et al., Aeolus: A Multi-structural Flight Delay Dataset (NeurIPS 2025 D&B, arXiv:2510.26616, Sec. 4 and Appendix) report AUC and accuracy side by side for the delay classification, no single criterion (MET-5). roc_auc is the binary fallback (CC 2026-10-26). |

<details>
<summary>Feature types: 7 categorical, 1 ordinal, 0 string, 1 datetime</summary>

- categorical (7): `OP_CARRIER`, `OP_CARRIER_FL_NUM`, `ORIGIN`, `DEST`, `O_COCO`, `D_COCO`, `ARR_DEL15`
- ordinal (1): `INBOUND_STATUS (not departed < in the air < arrived)`
- string (0): none
- datetime (1): `FL_DATE`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{bts2026ontime,
  title        = {Airline On-Time Performance Data: Reporting Carrier On-Time Performance (1987-present)},
  author       = {{Bureau of Transportation Statistics}},
  howpublished = {\url{https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGJ}},
  year         = {2026},
  note         = {US Department of Transportation, TranStats; files of December 2022 to December 2024},
}
@misc{meteostat2026hourly,
  title        = {Meteostat Hourly Data},
  author       = {{Meteostat}},
  howpublished = {\url{https://dev.meteostat.net/data/timeseries/hourly}},
  year         = {2026},
  note         = {Station data dumps of 2022 to 2025, CC BY 4.0},
}
@inproceedings{xu2025aeolus,
  title     = {Aeolus: A Multi-structural Flight Delay Dataset},
  author    = {Xu, Lin and Yuan, Xinyun and Liang, Yuxuan and Yin, Suwan and Wu, Yuankai},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS 2025), Datasets and Benchmarks Track},
  year      = {2025},
  note      = {arXiv:2510.26616; the task this dataset rebuilds},
}
```

</details>

## Sample rows

The first 5 of 13,690,703 rows of the final frame (the oldest rows: the frame is sorted by `FL_DATE`); 12 of 44 columns, the target first. Cells are cut at 40 characters.

| ARR_DEL15 | FL_DATE | OP_CARRIER | OP_CARRIER_FL_NUM | ORIGIN | DEST | CRS_DEP_TIME_MIN | CRS_ARR_TIME_MIN | CRS_ELAPSED_TIME | DISTANCE | O_LATITUDE | O_LONGITUDE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 2023-01-01 00:00:00 | WN | 1011 | HOU | JAN | 1310 | 1380 | 70 | 359 | 29.6458 | -95.2772 |
| No | 2023-01-01 00:00:00 | G4 | 1409 | TYS | EWR | 610 | 725 | 115 | 631 | 35.8111 | -83.9942 |
| No | 2023-01-01 00:00:00 | YX | 3446 | EWR | MYR | 629 | 745 | 116 | 550 | 40.6925 | -74.1686 |
| No | 2023-01-01 00:00:00 | OH | 5226 | PHL | BUF | 835 | 917 | 82 | 279 | 39.8719 | -75.2406 |
| No | 2023-01-01 00:00:00 | WN | 3155 | MIA | BWI | 380 | 540 | 160 | 946 | 25.7953 | -80.29 |

## Curation notes

We start with the monthly files of the BTS Reporting Carrier On-Time Performance table for December 2022 to December 2024 (14,484,055 scheduled flights), the BTS Master Coordinate table, NOAA's ISD station history, and Meteostat's station database and hourly station dumps of 2022 to 2025. The task is the classification task of Aeolus (Xu et al., NeurIPS 2025), rebuilt from these origins instead of the authors' Kaggle release (aeolus_1m).

- Prediction point: the full UTC hour at or before the scheduled departure, 0 to 59 minutes before it (median 27). A row holds the schedule, the weather readings of that hour and the aircraft's previous flight as far as it had got by then.
- History: flights from 2023-01-01 on, as in aeolus_1m (`HISTORY_START`); the December 2022 file only gives the previous flight of the first days.
- Rows: flights that operated. 184,258 of the 13,926,960 flights of 2023-2024 were cancelled (1.3%) and 34,051 diverted (0.2%); BTS leaves their arrival delay empty, the paper's cohort has none (LEAK-22), and when a cancellation was decided is not recorded (fourth decision). One operated flight without an arrival delay is dropped.
- Target: `ARR_DEL15`, an arrival 15 minutes or more after the schedule (US DOT; equal to BTS ArrDel15 on every operated flight). The paper's classification task uses more than 15 minutes.
- Not read (`BTS_COLUMNS`): what is recorded at or after the departure (actual times, taxi and air times, delay causes, gate returns, diversions), copies (state, city, market, time blocks, groups) and constants. The tail number only links the aircraft's flights: as an id it would add nothing BTS describes.
- Times: BTS clock times are local. Each airport's IANA time zone is its station's in Meteostat (timezonefinder on the BTS coordinates gives the same offsets for all 359 airports); departure plus scheduled block time then matches the local arrival clock on all but 0.03% of the flights (second decision). Scheduled times also ship as local minutes after midnight (`CRS_DEP_TIME_MIN`, `CRS_ARR_TIME_MIN`; BTS's 2400 is 1440).
- Weather: each airport's nearest station with hourly observations through 2023-2024 (first decision; 353 of 359 within 2.5 km, at most 10.6 km), read at the prediction point's hour at both airports: 8 Meteostat parameters, the condition code as a category. ISD-Lite, the source of most readings, takes each value from the ten minutes up to the full hour (ISD-Lite Technical Document, 2006: "observation minute greater than or equal to ten minutes before the top of the hour up to and including the top of the hour"), so no reading is from after the prediction point. A wind direction of 0 is calm, 360 north. Peak gust and snow depth are empty and not kept. The 2025 files give the readings of the 2024-12-31 flights whose hour falls in 2025 in UTC.
- Note: Meteostat fills missing observations with model forecasts for the hour: 0.2% of the origin temperatures, 5.9% of the precipitation, 41% of the cloud cover and 97% of the condition codes (third decision). A forecast for an hour is issued before it, so it is known at the prediction point; the issue times are not in the files. Kept as Meteostat publishes them, as Aeolus did (CC 2026-10-26). Remark for users: part of the weather inputs, most of the condition code and cloud cover, are the output of a weather model, not observations, so a score on these columns depends on that model; a study of the weather's value should read them apart from the observed temperature and precipitation.
- Impossible weather becomes missing (`MIN_TEMPERATURE_C`, `MAX_WIND_KMH`, a humidity of 0%): 4 readings of -60.6 C at Sarasota, 45 mean winds of 121-232 km/h, most in clear or fair weather, and 11 humidities of 0% at Lihue and Jackson Hole. Precipitation up to 96.5 mm in an hour (Gulf and Florida storms) stays.
- Aircraft's previous flight: the tail number's flight scheduled to leave just before this one (`INBOUND_*`). Its scheduled times are known; its actual departure and arrival delays only when they happened by the prediction point, else missing, and `INBOUND_STATUS` says how far it had got (`none` when it did not end at this origin). The five columns add 0.15 to 0.17 ROC AUC per window (0.647-0.654 without them, 0.800-0.827 with them; untuned LightGBM, 1M training rows; measured on the windows before 2026-11-10, the newest six weeks of 2024).
- Airports' state at the prediction point (`AIRPORT_STATE`, nine columns; the row form of the release's flight network, added on 2026-11-27): the flights scheduled to leave and to land at the origin in the hour starting at the prediction point, those scheduled to land at the destination in this flight's scheduled arrival hour, and, for the hour before the prediction point, the departures from the origin and the arrivals at the destination that had happened (a departure by its actual time, an arrival by its actual landing), with their mean delay and their share late (15 minutes or more; missing when none). A cancelled flight counts as scheduled but never departed, a diverted one as departed but not arrived at its destination, and the flight itself is not counted. All times are UTC. Checked against a plain filter of the flight files for 400 random flights (3,600 values, no difference). Gain: 0.0073, 0.0064 and 0.0047 ROC AUC on the windows of 18 December, 3 July and 13 March (mean 0.0061; untuned LightGBM, 1M training rows, 0.834-0.835 without the columns and 0.838-0.842 with them). The gain sits in the four delay and late-share columns (alone 0.62-0.67 ROC AUC, 0.001 to 0.004 each on top of the others); the counts add under 0.001. Leak probe: the same columns read one hour later, with the actual times up to one hour after the prediction point, score higher (all nine 0.840-0.846, the delay columns alone 0.625-0.684 against 0.619-0.668), so the honest version holds nothing from after the prediction point.
- Potential leak, kept on purpose: BTS records the aircraft that flew. When an aircraft was swapped, the row carries the swap: for 0.9% of the flights the recorded previous flight was scheduled to land after this departure (79-98% late), for 2.1% it ended elsewhere (42% late). Whether a swap was decided before the prediction point is not recorded. On the windows before 2026-11-10 (the newest six weeks of 2024) these rows are 2.6-3.4% of a window; setting their five columns to `none` and missing costs 0.0002 to 0.0013 ROC AUC, and scoring without them gives 0.007 to 0.011 less. Revisit if a source of planned tail assignments turns up.
- Proxy missing values: scheduled block times below 15 minutes (5 rows) become missing. 52 others that are more than twice or less than half their route's median stay as BTS records them.
- Coordinates: the BTS master coordinate of the airport sequence id the flight uses (Guam and Pago Pago with their true signs).
- `OP_CARRIER_FL_NUM` is categorical (the paper's Table 9), as in aeolus_1m; one operated flight has none.
- Note: compared with the Aeolus release, the rebuild adds March 2024 (585,413 operated flights) and the 192,954 flights of 43 airports the release left out (mostly Allegiant and SkyWest), and reads the weather in the hour before departure, not 3.5 to 11 hours earlier. With aeolus_1m's inputs (the schedule and three weather values per airport), the weather adds 0.043-0.051 ROC AUC per window here against 0.032-0.039 in aeolus_1m (the destination's alone 0.010-0.014 against 0.014-0.015; untuned LightGBM on the two datasets' windows before 2026-11-10, the newest six weeks of 2024).
- Task probes (200k newest training rows, the three windows before 2026-11-10): no flags; ROC AUC LightGBM 0.819, random forest 0.808, linear 0.760, the best single feature (`INBOUND_ARR_DELAY`) 0.729. Leak probes (50k rows): no exact copies across the split; `INBOUND_ARR_DELAY` alone 0.734 against 0.790 for all features, the core of the task (a late aircraft makes a late flight); its missing indicator 0.683, which marks a previous flight that had not landed by the prediction point, known then. Every test airport is in training (known entities, SPLIT-13).
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 1 column is ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`); 1 hold a state outside the scale, placed
  by the curator's rule (missing when the column has no other missing value, else the lowest level; a state that
  is simply not on the scale, such as Other, is missing); codes that mean unknown are missing (CLEAN-10).
- The row budget: The BTS files hold 13,708,650 operated flights from 2023 on with an arrival delay (13,926,960 scheduled). Each test window keeps at most 500k of its rows (v2 split protocol; all of them here), and each train side holds every earlier flight, so the container holds every flight a split uses: 13,690,703, all but the 17,947 of 2024-12-17, the gap before the newest window. The container records the 1M train budget, and a benchmark sub-samples each train side to 1M flights before a fit (`subsample_train`; by default a random 1M of the newest year before the window).

## Splits

Expanding-window temporal splits: 3 test window(s) of 14 days, starting at 2024-12-18, 2024-07-03, 2024-03-13, newest first; train is all earlier data up to a gap of 1 days. The test windows by `FL_DATE`, as listed: 2024-12-18 to 2024-12-31 (264,245 test, 13,426,458 train rows); 2024-07-03 to 2024-07-16 (278,071 test, 10,166,861 train rows); 2024-03-13 to 2024-03-26 (267,477 test, 7,987,461 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

No source states a refit cadence: the authors split 1-15 June 2024 chronologically 6:2:2 (Sec. 4.1), so they test about three days after nine, one stretch and no season, and we depart from it. Two weeks keep a window under the 500k-row test cap and spread a single storm or outage over fourteen days, while the cutoffs choose the seasons (one week would let one event carry a window: on 19 July 2024, the CrowdStrike outage, 58.3% of the flights were late; a calendar month holds more than 500k flights). The three windows are fortnights of 2024 chosen by season (CC 2026-11-10), newest first: 2024-12-18 to 12-31, the newest, in the holiday peak (25.9% of the operated flights late); 2024-07-03 to 07-16, the summer peak (26.9% late, and the largest shift of the weather inputs against the train side, PSI 2.43 on the temperatures); and 2024-03-13 to 03-26, a spring fortnight near the average (21.3% late against 20.7% of all flights). By month the late share is highest in June and July (25 to 30%) and lowest in October and November (13 to 16%). Every fortnight from 17 January 2024 on keeps half the flights for training and none of 2023 does, so each train side holds the same season of 2023 once. We leave out 17-30 July, which holds the CrowdStrike outage: one airline's five-day outage would make a third of the score. Train is every flight from 2023 on dated at least two days before the window (a one-day gap): a flight's arrival delay is known only once it has landed, and the previous evening's flights land after midnight. The 17,947 flights of 2024-12-17, the gap before the newest window, lie in no split, so the frame leaves them out.

3 repeat(s) x 1 fold(s) with seed 4267; train 7,987,461 to 13,426,458 rows, test 264,245 to 278,071 rows. Prediction horizon: 14 days. Gap between train and test: 1 days. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 13426458 | 264245 | 2023-01-01 00:00:00 | 2024-12-16 00:00:00 | 2024-12-18 00:00:00 | 2024-12-31 00:00:00 |
| 1 | 0 | 10166861 | 278071 | 2023-01-01 00:00:00 | 2024-07-01 00:00:00 | 2024-07-03 00:00:00 | 2024-07-16 00:00:00 |
| 2 | 0 | 7987461 | 267477 | 2023-01-01 00:00:00 | 2024-03-11 00:00:00 | 2024-03-13 00:00:00 | 2024-03-26 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows aeolus_rebuilt_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2024 | 264245 | 0.981 | Yes 25.9% (about 68,572) | Yes 20.5% (about 2,746,382) | 1.099 | O_TEMP (1.10), D_TEMP (1.08), D_PRES (0.39) | 2: O_PRCP, D_PRCP | 0.0001 |
| 1 | Jul 2024 | 278071 | 0.743 | Yes 27.0% (about 74,940) | Yes 20.5% (about 2,082,173) | 2.429 | D_TEMP (2.43), O_TEMP (2.40), O_PRES (0.41) | 2: O_PRCP, D_PRCP | 0.0004 |
| 2 | Mar 2024 | 267477 | 0.583 | Yes 21.7% (about 57,989) | Yes 20.9% (about 1,673,373) | 0.319 | O_TEMP (0.32), D_TEMP (0.32), O_WSPD (0.08) | 2: O_PRCP, D_PRCP | 0.0003 |

## Decisions

### 1. Each airport's weather comes from its nearest observing station

Each of the 359 airports gets the Meteostat station nearest to its BTS master coordinate among the stations with hourly ISD-Lite or METAR temperatures from before 2023 to after 2024, by the station's NOAA ISD position where it has an ISD id (Meteostat's own positions of WMO stations can be 30 km off, as for Atlanta). 353 of the 359 stations are within 2.5 km and 325 carry the airport's own ICAO code; the first table lists the others and the stations only Meteostat positions, the second every airport.

| airport | station | station name | station position from | km | flight ends |
|---|---|---|---|---|---|
| SGU | KSGU0 | ST GEORGE MUNICIPAL ARPT | NOAA ISD | 10.65 | 11204 |
| LAW | 72355 | HENRY POST AAF AIRPORT | NOAA ISD | 9.27 | 4055 |
| BMI | KBMI0 | CENTRAL ILLINOIS REGIONAL AIRPORT | NOAA ISD | 2.96 | 6967 |
| MIA | 72202 | MIAMI INTERNATIONAL AIRPORT | NOAA ISD | 2.82 | 417551 |
| DTW | 72537 | DETROIT METRO WAYNE COUNTY AIRPORT | NOAA ISD | 2.76 | 508283 |
| ORD | 72530 | CHICAGO O'HARE INTERNATIONAL AIRPORT | NOAA ISD | 2.73 | 1060506 |
| ONT | 8RXA6 | Ontario International Airport | Meteostat | 2.26 | 99887 |
| BLV | 4P0GT | Belleville Airport | Meteostat | 1.38 | 4082 |
| LIT | OQRHP | Little Rock (Adams Field) | Meteostat | 1.09 | 48042 |
| HOU | SC9N0 | Houston Hobby Airport | Meteostat | 1.06 | 221593 |
| MRY | M44D9 | Monterey Regional Airport | Meteostat | 0.64 | 17076 |
| BTR | KBTR0 | Baton Rouge Metropolitan Airport | Meteostat | 0.61 | 18186 |
| SWF | O5PFW | Newburgh / Stewart | Meteostat | 0.61 | 1771 |
| LAR | LJ957 | Laramie Regional Airport | Meteostat | 0.54 | 2395 |
| PNS | OZNF7 | Pensacola International Airport | Meteostat | 0.53 | 48896 |
| DVL | A4QYJ | Devils Lake Municipal Airport | Meteostat | 0.5 | 2541 |
| MHT | 56FNV | Manchester Airport | Meteostat | 0.35 | 23383 |
| ALW | A13Z0 | Walla Walla Regional Airport | Meteostat | 0.27 | 1707 |
| XWA | TRGWI | Williston Basin International Airport | Meteostat | 0.13 | 7133 |

<details>
<summary>All 359 airports</summary>

| airport | station | station name | station position from | km | flight ends |
|---|---|---|---|---|---|
| ABE | 72517 | LEHIGH VALLEY INTERNATIONAL AIRPORT | NOAA ISD | 0.71 | 17242 |
| ABI | 72266 | ABILENE REGIONAL AIRPORT | NOAA ISD | 0.04 | 6163 |
| ABQ | 72365 | ALBUQUERQUE INTL SUNPORT AIRPORT | NOAA ISD | 0.7 | 94329 |
| ABR | 72659 | ABERDEEN REGIONAL AIRPORT | NOAA ISD | 0.73 | 2862 |
| ABY | 72216 | SW GEORGIA REGIONAL ARPT | NOAA ISD | 0.16 | 3128 |
| ACK | 74493 | NANTUCKET MEM | NOAA ISD | 0.05 | 6244 |
| ACT | 72256 | WACO REGIONAL AIRPORT | NOAA ISD | 0.68 | 4204 |
| ACV | KACV0 | ARCATA AIRPORT | NOAA ISD | 0.28 | 6636 |
| ACY | 72407 | ATLANTIC CITY INTERNATIONAL AIRPORT | NOAA ISD | 1.07 | 11907 |
| ADK | 70454 | ADAK NAS | NOAA ISD | 0.52 | 381 |
| ADQ | 70350 | KODIAK AIRPORT | NOAA ISD | 0.38 | 3105 |
| AEX | 74754 | ALEXANDRIA INT | NOAA ISD | 1.17 | 7400 |
| AGS | 72218 | AUGUSTA REGIONAL AT BUSH FIELD AP | NOAA ISD | 0.56 | 15071 |
| AKN | 70326 | KING SALMON AIRPORT | NOAA ISD | 0.85 | 781 |
| ALB | 72518 | ALBANY INTERNATIONAL AIRPORT | NOAA ISD | 0.34 | 47057 |
| ALO | 72548 | WATERLOO MUNICIPAL AIRPORT | NOAA ISD | 0.48 | 142 |
| ALW | A13Z0 | Walla Walla Regional Airport | Meteostat | 0.27 | 1707 |
| AMA | 72363 | AMARILLO RICK HUSBAND INTL AIRPORT | NOAA ISD | 1.02 | 20398 |
| ANC | 70273 | TED STEVENS ANCHORAGE INTL | NOAA ISD | 1.71 | 71628 |
| APN | 72639 | ALPENA COUNTY REGIONAL AIRPORT | NOAA ISD | 0.77 | 2088 |
| ASE | KASE0 | ASPEN-PITKIN COUNTY ARPT | NOAA ISD | 0.92 | 26609 |
| ATL | 72219 | HARTSFIELD-JACKSON ATLANTA INTL AP | NOAA ISD | 1.51 | 1341222 |
| ATW | KATW0 | OUTAGAMIE CO RGNL AIRPORT | NOAA ISD | 1.01 | 21965 |
| AUS | 74745 | AUSTIN-BERGSTROM INTL AIRPORT | NOAA ISD | 1.59 | 351590 |
| AVL | 72315 | ASHEVILLE REGIONAL AIRPORT | NOAA ISD | 0.58 | 45474 |
| AVP | 72513 | WILKES-BARRE/SCRANTON INTL AIRPORT | NOAA ISD | 0.59 | 7159 |
| AZA | KIWA0 | WILLIAMS GATEWAY AIRPORT | NOAA ISD | 1.37 | 22476 |
| AZO | KAZO0 | KLMAZO/BTL CREEK INTL ARPT | NOAA ISD | 0.86 | 3690 |
| BDL | 72508 | BRADLEY INTERNATIONAL AIRPORT | NOAA ISD | 0.31 | 86659 |
| BET | 70219 | BETHEL AIRPORT | NOAA ISD | 0.84 | 2838 |
| BFF | 72566 | WESTERN NE REGIONAL/HEILIG FIELD AP | NOAA ISD | 0.46 | 2393 |
| BFL | 72384 | MEADOWS FIELD AIRPORT | NOAA ISD | 0.25 | 10485 |
| BGM | 72515 | GREATER BINGHAMTON/E A LINK FIELD AP | NOAA ISD | 0.15 | 1968 |
| BGR | 72607 | BANGOR INTERNATIONAL ARPT | NOAA ISD | 1.28 | 18000 |
| BHM | 72228 | BIRMINGHAM INTERNATIONAL AIRPORT | NOAA ISD | 0.68 | 65427 |
| BIH | 72480 | BISHOP AIRPORT | NOAA ISD | 0.47 | 992 |
| BIL | 72677 | BILLINGS LOGAN INTERNATIONAL AIRPORT | NOAA ISD | 0.2 | 15099 |
| BIS | 72764 | BISMARCK MUNICIPAL AIRPORT | NOAA ISD | 1.38 | 14742 |
| BJI | 72755 | BEMIDJI-BELTRAMI CO ARPT | NOAA ISD | 1.21 | 2836 |
| BLI | KBLI0 | BELLINGHAM INTL AIRPORT | NOAA ISD | 0.74 | 10270 |
| BLV | 4P0GT | Belleville Airport | Meteostat | 1.38 | 4082 |
| BMI | KBMI0 | CENTRAL ILLINOIS REGIONAL AIRPORT | NOAA ISD | 2.96 | 6967 |
| BNA | 72327 | NASHVILLE INTERNATIONAL AIRPORT | NOAA ISD | 1.74 | 387908 |
| BOI | 72681 | BOISE AIR TERMINAL/GOWEN FD AIRPORT | NOAA ISD | 1.5 | 87354 |
| BOS | 72509 | GEN E L LOGAN INTERNATIONAL AIRPORT | NOAA ISD | 0.37 | 557349 |
| BPT | 72241 | SOUTHEAST TEXAS REGIONAL AIRPORT | NOAA ISD | 0.51 | 2787 |
| BQK | KBQK0 | BRUNSWICK GOLDEN ISLES APT | NOAA ISD | 0.04 | 3032 |
| BQN | 78514 | RAFAEL HERNANDEZ AIRPORT | NOAA ISD | 0.06 | 10464 |
| BRD | KBRD0 | BRAINERD LAKES RGNL ARPT | NOAA ISD | 0.56 | 2506 |
| BRO | 72250 | BROWNSVILLE/S PADRE ISLAND INTL AP | NOAA ISD | 1.04 | 6448 |
| BRW | 70026 | W POST-WILL ROGERS MEMORIAL AIRPORT | NOAA ISD | 1.09 | 1399 |
| BTM | 72774 | BERT MOONEY | NOAA ISD | 1.17 | 2705 |
| BTR | KBTR0 | Baton Rouge Metropolitan Airport | Meteostat | 0.61 | 18186 |
| BTV | 72617 | BURLINGTON INTERNATIONAL AIRPORT | NOAA ISD | 0.51 | 31094 |
| BUF | 72528 | BUFFALO NIAGARA INTERNATIONAL AIRPOR | NOAA ISD | 0.45 | 84055 |
| BUR | 72288 | BURBANK-GLENDALE-PASA ARPT | NOAA ISD | 0.59 | 118807 |
| BWI | 72406 | BALTIMORE-WASHINGTON INTL AIRPORT | NOAA ISD | 1.34 | 384557 |
| BZN | KBZN0 | GALLATIN FIELD AIRPORT | NOAA ISD | 1.5 | 39057 |
| CAE | 72310 | COLUMBIA METROPOLITAN AIRPORT | NOAA ISD | 0.37 | 25432 |
| CAK | 72521 | AKRON-CANTON REGIONAL AIRPORT | NOAA ISD | 0.34 | 13374 |
| CDC | KCDC0 | CEDAR CITY REGIONAL ARPT | NOAA ISD | 0.71 | 2469 |
| CDV | 70296 | M.K.(MUDHOLE) SMITH ARPT | NOAA ISD | 1.89 | 2801 |
| CHA | 72324 | LOVELL FIELD AIRPORT | NOAA ISD | 0.36 | 25073 |
| CHO | KCHO0 | CHARLOTTESVILLE ALBEMARLE ARPT | NOAA ISD | 0.39 | 11920 |
| CHS | 72208 | CHARLESTON AFB/INTERNATIONAL AIRPORT | NOAA ISD | 0.06 | 98879 |
| CID | 72545 | EASTERN IOWA REGIONAL AIRPORT | NOAA ISD | 1.19 | 29752 |
| CIU | KCIU0 | CHIPPEWA COUNTY INTL ARPT | NOAA ISD | 0.43 | 2844 |
| CKB | KCKB0 | HARRISON/MARION RGNL ARPT | NOAA ISD | 0.56 | 824 |
| CLE | 72524 | CLEVELAND-HOPKINS INTERNATIONAL AP | NOAA ISD | 0.45 | 162601 |
| CLL | KCLL0 | EASTERWOOD FIELD AIRPORT | NOAA ISD | 0.33 | 4295 |
| CLT | 72314 | CHARLOTTE/DOUGLAS INTERNATIONAL AP | NOAA ISD | 1.13 | 813894 |
| CMH | 72428 | PORT COLUMBUS INTERNATIONAL AIRPORT | NOAA ISD | 1.46 | 164928 |
| CMI | KCMI0 | UNIVERSI OF IL WILLARD APT | NOAA ISD | 0.75 | 5476 |
| CMX | 72744 | HOUGHTON COUNTY MEMO ARPT | NOAA ISD | 0.45 | 2712 |
| CNY | KCNY0 | CANYONLANDS FIELD AIRPORT | NOAA ISD | 1.18 | 1309 |
| COD | 72670 | YELLOWSTONE REGIONAL ARPT | NOAA ISD | 0.66 | 1315 |
| COS | 72466 | CITY OF COLORADO SPRINGS MUNICIPAL AP | NOAA ISD | 1.08 | 47749 |
| COU | 72445 | COLUMBIA REGIONAL AIRPORT | NOAA ISD | 0.26 | 6289 |
| CPR | 72569 | NATRONA COUNTY INTERNATIONAL AP | NOAA ISD | 1.21 | 6155 |
| CRP | 72251 | CORPUS CHRISTI INTERNATIONAL AIRPORT | NOAA ISD | 1.04 | 14970 |
| CRW | 72414 | YEAGER AIRPORT | NOAA ISD | 0.46 | 13580 |
| CSG | KCSG0 | COLUMBUS METRO AIRPORT | NOAA ISD | 0.29 | 3855 |
| CVG | 72421 | CINCINNATI/NORTHERN KENTUCKY INTL AP | NOAA ISD | 0.65 | 159447 |
| CWA | KCWA0 | CENTRAL WISCONSIN AIRPORT | NOAA ISD | 0.61 | 3393 |
| CYS | 72564 | CHEYENNE AIRPORT | NOAA ISD | 0.35 | 2037 |
| DAB | 74787 | DAYTONA BEACH INTERNATIONAL AIRPORT | NOAA ISD | 1.51 | 11213 |
| DAL | 72258 | DALLAS LOVE FIELD AIRPORT | NOAA ISD | 1.64 | 290065 |
| DAY | 72429 | J.M.COX DAYTON INTERNATIONAL AIRPORT | NOAA ISD | 0.42 | 29039 |
| DCA | 72405 | RONALD REAGAN WASHINGTON NATL AP | NOAA ISD | 0.54 | 549744 |
| DDC | 72451 | DODGE CITY REGIONAL AIRPORT | NOAA ISD | 0.93 | 2406 |
| DEC | KDEC0 | DECATUR AIRPORT | NOAA ISD | 0.67 | 3449 |
| DEN | 72565 | DENVER INTERNATIONAL AIRPORT | NOAA ISD | 2.19 | 1176125 |
| DFW | 72259 | DALLAS/FT WORTH INTERNATIONAL AP | NOAA ISD | 1.47 | 1172848 |
| DHN | KDHN0 | DOTHAN REGIONAL AIRPORT | NOAA ISD | 0.7 | 2971 |
| DIK | 72763 | DICKINSON THEODORE ROOSEVELT RGNL ARPT | NOAA ISD | 0.57 | 2513 |
| DLG | 70321 | DILLINGHAM AIRPORT | NOAA ISD | 0.88 | 492 |
| DLH | 72745 | DULUTH INTERNATIONAL AIRPORT | NOAA ISD | 0.53 | 8122 |
| DRO | 74521 | DURA-LA PLATA CO AIRPORT | NOAA ISD | 1.11 | 14298 |
| DRT | 72261 | DEL RIO INTL | NOAA ISD | 1.27 | 354 |
| DSM | 72546 | DES MOINES INTERNATIONAL AIRPORT | NOAA ISD | 0.4 | 58945 |
| DTW | 72537 | DETROIT METRO WAYNE COUNTY AIRPORT | NOAA ISD | 2.76 | 508283 |
| DVL | A4QYJ | Devils Lake Municipal Airport | Meteostat | 0.5 | 2541 |
| EAR | KEAR0 | KEARNEY MUNICIPAL AIRPORT | NOAA ISD | 0.88 | 203 |
| EAT | 72782 | PANGBORN MEMORIAL AIRPORT | NOAA ISD | 0.49 | 0 |
| EAU | KEAU0 | CHIPPEWA VALLEY RGNL ARPT | NOAA ISD | 0.33 | 59 |
| ECP | KECP0 | NORTHWEST FLORIDA BEACHES INTL ARPT | NOAA ISD | 1.27 | 29896 |
| EGE | KEGE0 | EAGLE CO REGIONAL AIRPORT | NOAA ISD | 0.81 | 13314 |
| EKO | 70580 | ELKO REGIONAL AIRPORT | NOAA ISD | 0.47 | 1458 |
| ELM | KELM0 | ELMIRA/CORNING RGNL ARPT | NOAA ISD | 0.98 | 3965 |
| ELP | 72270 | EL PASO INTERNATIONAL AIRPORT | NOAA ISD | 0.53 | 68332 |
| ERI | 72526 | ERIE INTL/T. RIDGE FIELD AIRPORT | NOAA ISD | 0.75 | 440 |
| ESC | 72648 | DELTA COUNTY AIRPORT | NOAA ISD | 1.4 | 2650 |
| EUG | 72693 | MAHLON SWEET FIELD AIRPORT | NOAA ISD | 1.0 | 28959 |
| EVV | 72432 | EVANSVILLE REGIONAL AIRPORT | NOAA ISD | 1.57 | 7930 |
| EWN | KEWN0 | CRAVEN COUNTY REG AIRPORT | NOAA ISD | 0.7 | 291 |
| EWR | 72502 | NEWARK LIBERTY INTERNATIONAL AP | NOAA ISD | 1.06 | 519077 |
| EYW | 72201 | KEY WEST INTERNATIONAL AIRPORT | NOAA ISD | 0.52 | 28910 |
| FAI | 70261 | FAIRBANKS INTERNATIONAL | NOAA ISD | 1.64 | 12896 |
| FAR | 72753 | HECTOR INTERNATIONAL AIRPORT | NOAA ISD | 0.48 | 25575 |
| FAT | 72389 | FRESNO YOSEMITE INTERNATIONAL AIRPORT | NOAA ISD | 0.38 | 45552 |
| FAY | KFAY0 | FAYETT RGNL/GRANNIS FLD AP | NOAA ISD | 0.13 | 5639 |
| FCA | 72779 | GLACIER PARK INTERNATIONAL AIRPORT | NOAA ISD | 0.93 | 14567 |
| FLG | KFLG0 | FLAGSTAFF PULLIAM AIRPORT | NOAA ISD | 0.5 | 6878 |
| FLL | 74783 | FT LAUD/HOLLYWOOD INTL APT | NOAA ISD | 1.47 | 355928 |
| FNT | 72637 | BISHOP INTERNATIONAL AIRPORT | NOAA ISD | 0.46 | 8468 |
| FOD | 72549 | FORT DODGE REGIONAL APRT | NOAA ISD | 0.74 | 2427 |
| FSD | 72651 | JOE FOSS FIELD AIRPORT | NOAA ISD | 1.07 | 27288 |
| FSM | 72344 | FORT SMITH REGIONAL AIRPORT | NOAA ISD | 0.42 | 4402 |
| FWA | 72533 | FORT WAYNE INTERNATIONAL AIRPORT | NOAA ISD | 1.14 | 17748 |
| GCC | 72665 | GILLETTE-CAMPBELL CO. ARPT | NOAA ISD | 1.01 | 2685 |
| GCK | KGCK0 | GARDEN CITY REGIONAL ARPT | NOAA ISD | 0.61 | 2820 |
| GEG | 72785 | SPOKANE INTERNATIONAL AIRPORT | NOAA ISD | 0.63 | 67655 |
| GFK | KGFK0 | GRAND FORKS INTERNATIONAL AIRPORT | NOAA ISD | 0.83 | 5065 |
| GGG | 72247 | EAST TEXAS REGIONAL ARPT | NOAA ISD | 0.83 | 2841 |
| GJT | 72476 | GRAND JUNCTION REGIONAL AIRPORT | NOAA ISD | 1.78 | 14059 |
| GNV | 74756 | GAINESVILLE REGIONAL AIRPORT | NOAA ISD | 0.47 | 11516 |
| GPT | 74757 | GULFPORT-BILOXI INTL ARPT | NOAA ISD | 1.18 | 12371 |
| GRB | 72645 | AUSTIN STRAUBEL INTERNATIONAL AP | NOAA ISD | 0.78 | 16026 |
| GRI | 72552 | CENTRAL NEBRASKA REGIONAL AIRPORT | NOAA ISD | 0.77 | 3688 |
| GRK | KGRK0 | ROBERT GRAY AFF AIRPORT | NOAA ISD | 0.39 | 6629 |
| GRR | 72635 | GERALD R FORD INTERNATIONAL AIRPORT | NOAA ISD | 0.13 | 68491 |
| GSO | 72317 | PIEDMONT TRIAD INTERNATIONAL AIRPORT | NOAA ISD | 0.52 | 44932 |
| GSP | 72312 | GREENVILLE-SPARTANBURG INTL AIRPORT | NOAA ISD | 1.28 | 58670 |
| GST | 70367 | GUSTAVUS | NOAA ISD | 1.59 | 318 |
| GTF | 72775 | GREAT FALLS INTERNATIONAL AIRPORT | NOAA ISD | 1.4 | 9955 |
| GTR | KGTR0 | GOLDEN TRIANGLE RGNL APT | NOAA ISD | 0.8 | 3041 |
| GUC | KGUC0 | GUNSN-CRSTED BUTTE RGL APT | NOAA ISD | 0.46 | 3053 |
| GUM | 91212 | GUAM INTERNATIONAL AIRPORT | NOAA ISD | 0.32 | 2931 |
| HDN | KHDN0 | YAMPA VALLEY AIRPORT | NOAA ISD | 0.02 | 9523 |
| HGR | KHGR0 | HGRTWN RGNL-R.HNSON FLD AP | NOAA ISD | 0.42 | 997 |
| HHH | KHXD0 | HILTON HEAD AIRPORT | NOAA ISD | 0.86 | 7170 |
| HIB | KHIB0 | CHISHOLM-HIBBING AIRPORT | NOAA ISD | 0.9 | 2627 |
| HLN | 72772 | HELENA REGIONAL AIRPORT | NOAA ISD | 0.52 | 5980 |
| HNL | 91182 | HONOLULU INTERNATIONAL AIRPORT | NOAA ISD | 2.06 | 243765 |
| HOB | KHOB0 | LEA COUNTY REGIONAL AIRPORT | NOAA ISD | 0.73 | 874 |
| HOU | SC9N0 | Houston Hobby Airport | Meteostat | 1.06 | 221593 |
| HPN | KHPN0 | WESTCHESTER COUNTY AIRPORT | NOAA ISD | 0.59 | 49446 |
| HRL | KHRL0 | VALLEY INTERNATIONAL ARPT | NOAA ISD | 0.32 | 15965 |
| HSV | 72323 | HUNTSVILLE INTL/C.T.JONES FIELD AIRPORT | NOAA ISD | 1.26 | 33068 |
| HTS | 72425 | TRI-STATE/M.J.FERGUS | NOAA ISD | 0.61 | 1617 |
| HYA | KHYA0 | BRNSBL MUNI-BMAN/POL FD AP | NOAA ISD | 0.9 | 902 |
| HYS | KHYS0 | HAYS REGIONAL AIRPORT | NOAA ISD | 1.01 | 2745 |
| IAD | 72403 | WASHINGTON DULLES INTERNATIONAL AP | NOAA ISD | 1.79 | 202442 |
| IAG | KIAG0 | NIAGARA FALLS INTL AIRPORT | NOAA ISD | 0.64 | 1409 |
| IAH | 72243 | G BUSH INTERCONTINENTAL AP/HOUSTON AP | NOAA ISD | 1.89 | 446960 |
| ICT | 72450 | WICHITA EISENHOWER NATIONAL | NOAA ISD | 0.35 | 37289 |
| IDA | KIDA0 | IDAHO FALLS REGIONAL ARPT | NOAA ISD | 0.75 | 13156 |
| ILM | 72302 | WILMINGTON INTL | NOAA ISD | 0.43 | 30389 |
| IMT | KIMT0 | FORD AIRPORT | NOAA ISD | 0.6 | 2852 |
| IND | 72438 | INDIANAPOLIS INTERNATIONAL AIRPORT | NOAA ISD | 1.39 | 182661 |
| INL | 72747 | FALLS INTERNATIONAL AIRPORT | NOAA ISD | 0.86 | 2520 |
| ISP | 72505 | LONG ISLAND MAC ART | NOAA ISD | 0.26 | 18601 |
| ITH | KITH0 | ITHACA TOMPKINS REGIONAL AIRPORT | NOAA ISD | 1.16 | 2980 |
| ITO | 91285 | HILO INTERNATIONAL AIRPORT | NOAA ISD | 0.16 | 27701 |
| JAC | 72577 | JACKSON HOLE AIRPORT | NOAA ISD | 0.89 | 21203 |
| JAN | 72235 | JACKSON INTERNATIONAL AIRPORT | NOAA ISD | 1.01 | 27920 |
| JAX | 72206 | JACKSONVILLE INTERNATIONAL AIRPORT | NOAA ISD | 0.6 | 115438 |
| JFK | 74486 | JOHN F KENNEDY INTERNATIONAL AIRPORT | NOAA ISD | 1.24 | 500518 |
| JLN | KJLN0 | JOPLIN REGIONAL AIRPORT | NOAA ISD | 0.36 | 2439 |
| JMS | KJMS0 | JAMESTOWN REGIONAL AIRPORT | NOAA ISD | 0.74 | 2440 |
| JNU | 70381 | JUNEAU INTERNATIONAL | NOAA ISD | 1.31 | 18452 |
| JST | KJST0 | J MURTHA JTWN-CMBRA CO APT | NOAA ISD | 0.32 | 2838 |
| KOA | PHKO0 | KONA INTL AT KEAHOLE ARPT | NOAA ISD | 0.27 | 66547 |
| KTN | 70395 | KETCHIKAN INTL AIRPORT | NOAA ISD | 0.87 | 9807 |
| LAN | 72539 | CAPITAL CITY AIRPORT | NOAA ISD | 1.17 | 5121 |
| LAR | LJ957 | Laramie Regional Airport | Meteostat | 0.54 | 2395 |
| LAS | 72386 | MCCARRAN INTERNATIONAL AIRPORT | NOAA ISD | 1.32 | 750611 |
| LAW | 72355 | HENRY POST AAF AIRPORT | NOAA ISD | 9.27 | 4055 |
| LAX | 72295 | LOS ANGELES INTERNATIONAL AIRPORT | NOAA ISD | 2.01 | 768690 |
| LBB | 72267 | LUBBOCK INTERNATIONAL AIRPORT | NOAA ISD | 0.35 | 23476 |
| LBE | KLBE0 | ARNOLD PALMER REGIONAL APT | NOAA ISD | 1.41 | 2210 |
| LBF | 72562 | NORTH PLATTE RGNL AP LEE BIRD FD AP | NOAA ISD | 1.31 | 2511 |
| LBL | KLBL0 | LIBERAL MUNICIPAL AIRPORT | NOAA ISD | 0.92 | 2301 |
| LCH | 72240 | LAKE CHARLES REGIONAL AIRPORT | NOAA ISD | 0.45 | 4192 |
| LCK | KLCK0 | RICKENBACKER INTL AIRPORT | NOAA ISD | 0.56 | 3794 |
| LEX | 72422 | BLUE GRASS AIRPORT | NOAA ISD | 0.36 | 33630 |
| LFT | KLFT0 | LAFAYETTE REGIONAL AIRPORT | NOAA ISD | 0.7 | 12124 |
| LGA | 72503 | LA GUARDIA AIRPORT | NOAA ISD | 0.66 | 633569 |
| LGB | 72297 | LONG BEACH / DAUGHERTY FIELD / AIRPORT | NOAA ISD | 0.81 | 67768 |
| LIH | 91165 | LIHUE AIRPORT | NOAA ISD | 0.43 | 63477 |
| LIT | OQRHP | Little Rock (Adams Field) | Meteostat | 1.09 | 48042 |
| LNK | 72551 | LINCOLN MUNICIPAL AIRPORT | NOAA ISD | 0.58 | 5398 |
| LRD | 72252 | LAREDO INTERNATIONAL AIRPORT | NOAA ISD | 1.35 | 6137 |
| LSE | 72643 | LA CROSSE MUNICIPAL AIRPORT | NOAA ISD | 0.29 | 1500 |
| LWS | 72783 | LEWISTON-NEZ PERCE COUNTY AIRPORT | NOAA ISD | 0.07 | 3782 |
| MAF | 72265 | MIDLAND INTERNATIONAL AIRPORT | NOAA ISD | 0.9 | 34264 |
| MBS | KMBS0 | MBS INTERNATIONAL AIRPORT | NOAA ISD | 0.57 | 7528 |
| MCI | 72446 | KANSAS CITY INTERNATIONAL AIRPORT | NOAA ISD | 1.47 | 194109 |
| MCO | 72205 | ORLANDO INTERNATIONAL AIRPORT | NOAA ISD | 1.95 | 635513 |
| MCW | KMCW0 | MASON CITY MUNICIPAL ARPT | NOAA ISD | 0.59 | 2406 |
| MDT | 72399 | HARRISBURG INTERNATIONAL AIRPORT | NOAA ISD | 0.87 | 21562 |
| MDW | 72534 | CHICAGO MIDWAY INTL ARPT | NOAA ISD | 0.29 | 324126 |
| MEI | 72234 | KEY FIELD AIRPORT | NOAA ISD | 0.29 | 2560 |
| MEM | 72334 | MEMPHIS INTERNATIONAL AIRPORT | NOAA ISD | 1.72 | 89917 |
| MFE | KMFE0 | MC ALLEN MILLER INTL ARPT | NOAA ISD | 0.73 | 15133 |
| MFR | 72597 | ROGUE VALLEY INTL-MEDFORD AIRPORT | NOAA ISD | 0.3 | 17980 |
| MGM | 72226 | MONTGOMERY RGNL (DANNELLY FD) AP | NOAA ISD | 1.23 | 9757 |
| MGW | KMGW0 | MGTN RGNL-W L B HART FD AP | NOAA ISD | 0.77 | 73 |
| MHK | KMHK0 | MANHATTAN REGIONAL AIRPORT | NOAA ISD | 0.91 | 3569 |
| MHT | 56FNV | Manchester Airport | Meteostat | 0.35 | 23383 |
| MIA | 72202 | MIAMI INTERNATIONAL AIRPORT | NOAA ISD | 2.82 | 417551 |
| MKE | 72640 | GENERAL MITCHELL INTERNATIONAL AP | NOAA ISD | 1.11 | 107945 |
| MLB | 72204 | MELBOURNE INTL AP | NOAA ISD | 0.96 | 10863 |
| MLI | 72544 | QUAD CITY INTERNATIONAL AIRPORT | NOAA ISD | 1.35 | 14766 |
| MLU | KMLU0 | MONROE REGIONAL AIRPORT | NOAA ISD | 0.83 | 7554 |
| MOB | 72223 | MOBILE REGIONAL AIRPORT | NOAA ISD | 0.49 | 10186 |
| MOT | KMOT0 | MINOT INTERNATIONAL ARPT | NOAA ISD | 0.93 | 8629 |
| MQT | 72628 | SAWYER INTERNATIONAL APT | NOAA ISD | 0.29 | 2851 |
| MRY | M44D9 | Monterey Regional Airport | Meteostat | 0.64 | 17076 |
| MSN | 72641 | DANE CO REGIONAL-TRUAX FIELD AIRPORT | NOAA ISD | 0.62 | 43930 |
| MSO | 72773 | MISSOULA INTERNATIONAL AIRPORT | NOAA ISD | 0.58 | 15817 |
| MSP | 72658 | MINNEAPOLIS-ST PAUL INTERNATIONAL AP | NOAA ISD | 0.81 | 491499 |
| MSY | 72231 | LOUIS ARMSTRONG NEW ORLEANS INTL AP | NOAA ISD | 1.89 | 196746 |
| MTJ | KMTJ0 | MONTROSE REGIONAL AIRPORT | NOAA ISD | 0.62 | 10929 |
| MVY | KMVY0 | MARTHAS VINEYARD AIRPORT | NOAA ISD | 0.18 | 4246 |
| MYR | 74791 | MYRTLE BEACH INTL AIRPORT | NOAA ISD | 0.57 | 59772 |
| OAJ | KOAJ0 | ALBERT J ELLIS AIRPORT | NOAA ISD | 0.61 | 5830 |
| OAK | 72493 | METRO OAKLAND INTL AIRPORT | NOAA ISD | 1.11 | 173028 |
| OGG | 91190 | KAHULUI AIRPORT | NOAA ISD | 1.16 | 111724 |
| OKC | 72353 | WILL ROGERS WORLD AIRPORT | NOAA ISD | 0.57 | 87146 |
| OMA | 72550 | EPPLEY AIRFIELD AIRPORT | NOAA ISD | 1.19 | 91511 |
| OME | 70200 | NOME AIRPORT | NOAA ISD | 0.23 | 1719 |
| ONT | 8RXA6 | Ontario International Airport | Meteostat | 2.26 | 99887 |
| ORD | 72530 | CHICAGO O'HARE INTERNATIONAL AIRPORT | NOAA ISD | 2.73 | 1060506 |
| ORF | 72308 | NORFOLK INTERNATIONAL AIRPORT | NOAA ISD | 1.26 | 82823 |
| ORH | 72510 | WORCESTER RGNL | NOAA ISD | 0.47 | 5590 |
| OTH | 72691 | NORTH BEND MUNICIPAL ARPT | NOAA ISD | 0.5 | 1370 |
| OTZ | 70133 | RALPH WIEN MEMORIAL AIRPORT | NOAA ISD | 0.42 | 1674 |
| OWB | KOWB0 | OWENSBORO-DAVIESS COUNTY AIRPORT | NOAA ISD | 1.24 | 85 |
| PAE | KPAE0 | SNOHOMISH CO (PAINE FD) AP | NOAA ISD | 1.76 | 3543 |
| PAH | 72435 | BARKLEY REGIONAL AIRPORT | NOAA ISD | 0.48 | 0 |
| PBG | KPBG0 | PLATTSBURGH INTL | NOAA ISD | 0.02 | 1734 |
| PBI | 72203 | PALM BEACH INTERNATIONAL AIRPORT | NOAA ISD | 0.4 | 111008 |
| PDX | 72698 | PORTLAND INTERNATIONAL AIRPORT | NOAA ISD | 1.25 | 233571 |
| PGD | KPGD0 | CHARLOTTE COUNTY AIRPORT | NOAA ISD | 0.32 | 24199 |
| PGV | KPGV0 | PITT-GREENVILLE AIRPORT | NOAA ISD | 0.3 | 225 |
| PHF | KPHF0 | NWPT NEWS/WIMBURG INTL APT | NOAA ISD | 0.08 | 4 |
| PHL | 72408 | PHILADELPHIA INTERNATIONAL AIRPORT | NOAA ISD | 1.16 | 374872 |
| PHX | 72278 | PHOENIX SKY HARBOR INTL AIRPORT | NOAA ISD | 0.99 | 734229 |
| PIA | 72532 | GREATER PEORIA REGIONAL AIRPORT | NOAA ISD | 0.85 | 13822 |
| PIB | KPIB0 | HATTIESBURG-LAUREL RGNL AP | NOAA ISD | 0.37 | 2450 |
| PIE | KPIE0 | ST PETE-CLWTR INTL AIRPORT | NOAA ISD | 0.49 | 31428 |
| PIH | 72578 | POCATELLO REGIONAL AIRPORT | NOAA ISD | 2.25 | 2364 |
| PIT | 72520 | PITTSBURGH INTERNATIONAL AIRPORT | NOAA ISD | 1.74 | 169245 |
| PLN | KPLN0 | PELLSTON REGIONAL ARPT OF EMMET COUNTY ARPT | NOAA ISD | 0.81 | 3097 |
| PNS | OZNF7 | Pensacola International Airport | Meteostat | 0.53 | 48896 |
| PPG | 91765 | TAFUNA/PAGO PAGO INTERNATIONAL AP | NOAA ISD | 0.42 | 495 |
| PQI | 72713 | NERN MAINE RGNL ARPT AT PRESQUE IS AIRPORT | NOAA ISD | 0.77 | 233 |
| PRC | KPRC0 | ERNEST A. LOVE FIELD ARPT | NOAA ISD | 0.69 | 2874 |
| PSC | KPSC0 | TRI-CITIES AIRPORT | NOAA ISD | 0.59 | 21068 |
| PSE | TJPS0 | MERCEDITA AIRPORT | NOAA ISD | 1.82 | 3985 |
| PSG | 70386 | JAMES A JOHNSON AIRPORT | NOAA ISD | 0.76 | 2826 |
| PSM | KPSM0 | PEASE INTERNATIONAL TRADEPORT AIRPORT | NOAA ISD | 0.75 | 1384 |
| PSP | KPSP0 | PALM SPRINGS INTL AIRPORT | NOAA ISD | 0.89 | 54782 |
| PUB | 72464 | PUEBLO MEMORIAL AIRPORT | NOAA ISD | 0.7 | 50 |
| PUW | KPUW0 | PULLMAN/MOSCOW RGNL ARPT | NOAA ISD | 0.42 | 0 |
| PVD | 72507 | THEODORE F GREEN STATE AIRPORT | NOAA ISD | 0.36 | 57550 |
| PVU | KPVU0 | PROVO MUNICIPAL AIRPORT | NOAA ISD | 0.03 | 8300 |
| PWM | 72606 | PORTLAND INTERNATIONAL JETPORT AP | NOAA ISD | 0.54 | 44133 |
| RAP | 72662 | RAPID CITY REGIONAL AIRPORT | NOAA ISD | 0.27 | 18321 |
| RDD | 72592 | REDDING MUNICIPAL AIRPORT | NOAA ISD | 0.79 | 5946 |
| RDM | KRDM0 | ROBERTS FLD | NOAA ISD | 0.94 | 23352 |
| RDU | 72306 | RALEIGH-DURHAM INTERNATIONAL AP | NOAA ISD | 1.66 | 237445 |
| RFD | 72543 | GREATER ROCKFORD AIRPORT | NOAA ISD | 0.43 | 3081 |
| RHI | KRHI0 | RHINELANDER-ONEIDA CO ARPT | NOAA ISD | 1.19 | 3071 |
| RIC | 72401 | RICHMOND INTERNATIONAL AIRPORT | NOAA ISD | 0.8 | 72906 |
| RIW | 72672 | RIVERTON REGIONAL AIRPORT | NOAA ISD | 1.06 | 2065 |
| RKS | 72574 | RCK SRINGS-SWETWTER CO APT | NOAA ISD | 1.03 | 2071 |
| RNO | 72488 | RENO/TAHOE INTERNATIONAL AIRPORT | NOAA ISD | 0.98 | 80265 |
| ROA | 72411 | ROANOKE REGIONAL/WOODRUM FIELD AP | NOAA ISD | 0.96 | 11198 |
| ROC | 72529 | GREATER ROCHESTER INTERNATIONAL AP | NOAA ISD | 0.35 | 49032 |
| ROW | 72268 | ROSWELL INTERNATIONAL AIR CENTER AP | NOAA ISD | 2.14 | 3543 |
| RST | 72644 | ROCHESTER INTERNATIONAL AIRPORT | NOAA ISD | 0.8 | 5291 |
| RSW | KRSW0 | SW FLORIDA INTN AIRPORT | NOAA ISD | 0.27 | 133033 |
| SAF | KSAF0 | SANTA FE MUNICIPAL AIRPORT | NOAA ISD | 0.91 | 9215 |
| SAN | 72290 | SAN DIEGO INTERNATIONAL AIRPORT | NOAA ISD | 0.63 | 365969 |
| SAT | 72253 | SAN ANTONIO INTERNATIONAL AIRPORT | NOAA ISD | 1.82 | 160382 |
| SAV | 72207 | SAVANNAH/HILTON HEAD INTL AIRPORT | NOAA ISD | 0.39 | 71966 |
| SBA | 72392 | SANTA BARBARA MUNICIPAL AIRPORT | NOAA ISD | 0.24 | 28830 |
| SBN | 72535 | SOUTH BEND REGIONAL AIRPORT | NOAA ISD | 0.18 | 24648 |
| SBP | KSBP0 | SAN LUIS CO REGIONAL ARPT | NOAA ISD | 0.16 | 19890 |
| SCC | PASC0 | DEADHORSE AIRPORT | NOAA ISD | 0.69 | 1910 |
| SCE | KUNV0 | UNIVERSITY PARK AIRPORT | NOAA ISD | 0.21 | 3638 |
| SCK | 72492 | STOCKTON METROPOLITAN AIRPORT | NOAA ISD | 1.21 | 2090 |
| SDF | 72423 | LOUISVILLE INTL-STANDIFORD FIELD AP | NOAA ISD | 0.57 | 93703 |
| SEA | 72793 | SEATTLE-TACOMA INTERNATIONAL AIRPORT | NOAA ISD | 0.58 | 647682 |
| SFB | KSFB0 | ORLANDO SANFORD AIRPORT | NOAA ISD | 0.93 | 36701 |
| SFO | 72494 | SAN FRANCISCO INTERNATIONAL AIRPORT | NOAA ISD | 0.85 | 533641 |
| SGF | 72440 | SPRINGFIELD-BRANSON REGIONAL AIRPORT | NOAA ISD | 0.63 | 32809 |
| SGU | KSGU0 | ST GEORGE MUNICIPAL ARPT | NOAA ISD | 10.65 | 11204 |
| SHR | 72666 | SHERIDAN COUNTY AIRPORT | NOAA ISD | 1.13 | 2696 |
| SHV | 72248 | SHREVEPORT REGIONAL AIRPORT | NOAA ISD | 0.21 | 16289 |
| SIT | 70371 | SITKA ROCKY GUTIERREZ ARPT | NOAA ISD | 0.36 | 5515 |
| SJC | KSJC0 | N Y. MINETA SN JO INTL APT | NOAA ISD | 0.61 | 203006 |
| SJT | 72263 | SAN ANGELO REGIONAL/MATHS FIELD AP | NOAA ISD | 0.66 | 4328 |
| SJU | 78526 | LUIS MUNOZ MARIN INTERNATIONAL AP | NOAA ISD | 1.17 | 134054 |
| SLC | 72572 | SALT LAKE CITY INTERNATIONAL AIRPORT | NOAA ISD | 2.21 | 441167 |
| SLN | 74545 | SALINA MUNICIPAL AIRPORT | NOAA ISD | 1.37 | 2821 |
| SMF | KSMF0 | SACRAMENTO INTL AIRPORT | NOAA ISD | 0.71 | 214110 |
| SMX | 72394 | SANTA MARIA PUB/CAPT G A HANCOCK AP | NOAA ISD | 0.87 | 421 |
| SNA | KSNA0 | J. WAYNE APT-ORANGE CO APT | NOAA ISD | 0.51 | 174543 |
| SPI | 72439 | ABRAHAM LINCOLN CAPITAL AIRPORT | NOAA ISD | 0.52 | 994 |
| SPN | 91232 | SAIPAN/ISLEY (CGS) | NOAA ISD | 0.49 | 1498 |
| SPS | 72351 | SHEPPARD AFB/WICHITA FALLS MUNI AP | NOAA ISD | 1.1 | 2826 |
| SRQ | KSRQ0 | SARASOTA/BRADENTON INTL AP | NOAA ISD | 0.75 | 61999 |
| STC | 72655 | ST CLOUD REGIONAL AIRPORT | NOAA ISD | 0.63 | 522 |
| STL | 72434 | LAMBERT-ST LOUIS INTERNATIONAL AP | NOAA ISD | 0.46 | 252097 |
| STS | KSTS0 | SONOMA COUNTY AIRPORT | NOAA ISD | 0.65 | 14018 |
| STT | 78543 | CYRIL E KING AIRPORT | NOAA ISD | 0.72 | 20099 |
| STX | 78547 | CHRISTIANSTED/ALEX. | NOAA ISD | 1.18 | 4552 |
| SUN | KSUN0 | FRIEDMAN MEMORIAL AIRPORT | NOAA ISD | 0.56 | 7222 |
| SUX | 72557 | SIOUX GATEWAY/COL BUD DAY FIELD AP | NOAA ISD | 1.14 | 2833 |
| SWF | O5PFW | Newburgh / Stewart | Meteostat | 0.61 | 1771 |
| SWO | KSWO0 | STILLWATER REGIONAL ARPT | NOAA ISD | 0.29 | 2850 |
| SYR | 72519 | SYRACUSE HANCOCK INTERNATIONAL AP | NOAA ISD | 0.19 | 52362 |
| TLH | 72214 | TALLAHASSEE REGIONAL AIRPORT | NOAA ISD | 0.3 | 21681 |
| TOL | 72536 | TOLEDO EXPRESS AIRPORT | NOAA ISD | 0.23 | 1523 |
| TPA | 72211 | TAMPA INTERNATIONAL AIRPORT | NOAA ISD | 1.54 | 307377 |
| TRI | 72335 | TRI CITIES RGNL | NOAA ISD | 0.4 | 9911 |
| TTN | KTTN0 | TRENTON MERCER AIRPORT | NOAA ISD | 0.23 | 7800 |
| TUL | 72356 | TULSA INTERNATIONAL AIRPORT | NOAA ISD | 0.91 | 65996 |
| TUS | 72274 | TUCSON INTERNATIONAL AIRPORT | NOAA ISD | 2.26 | 71174 |
| TVC | KTVC0 | CHERRY CAPITAL AIRPORT | NOAA ISD | 1.14 | 15850 |
| TWF | KTWF0 | JSIN FLD-MAGIC VLY RGN APT | NOAA ISD | 0.99 | 2365 |
| TXK | KTXK0 | TEXARKANA REGIONAL AIRPORT-WEBB FIELD | NOAA ISD | 0.39 | 3518 |
| TYR | KTYR0 | TYLER POUNDS REGIONAL ARPT | NOAA ISD | 0.61 | 4191 |
| TYS | 72326 | MC GHEE TYSON AIRPORT | NOAA ISD | 1.06 | 59584 |
| USA | KJQF0 | CONCORD REGIONAL AIRPORT | NOAA ISD | 0.32 | 2869 |
| VCT | 72255 | VICTORIA REGIONAL AIRPORT | NOAA ISD | 1.41 | 2485 |
| VEL | KVEL0 | VERNAL AIRPORT | NOAA ISD | 0.78 | 1282 |
| VLD | KVLD0 | VALDOSTA REGIONAL AIRPORT | NOAA ISD | 0.63 | 3154 |
| VPS | 72221 | EGLIN AFB AIRPORT | NOAA ISD | 0.79 | 37416 |
| WRG | 70387 | WRANGELL AIRPORT | NOAA ISD | 1.66 | 2823 |
| WYS | KWYS0 | YELLOWSTONE AIRPORT | NOAA ISD | 0.6 | 1193 |
| XNA | KXNA0 | NW ARKANSAS REGIONAL ARPT | NOAA ISD | 1.0 | 50450 |
| XWA | TRGWI | Williston Basin International Airport | Meteostat | 0.13 | 7133 |
| YAK | 70361 | YAKUTAT AIRPORT | NOAA ISD | 1.14 | 2773 |
| YKM | 72781 | YAKIMA AIR TERMINAL/MCALSR FIELD AP | NOAA ISD | 0.83 | 0 |
| YUM | KNYL0 | YUMA MCAS | NOAA ISD | 1.26 | 6641 |

</details>

### 2. Scheduled local times are converted to UTC with each airport's time zone

BTS gives local clock times. With the IANA time zone of each airport's station, the scheduled departure and arrival clock times give BTS's scheduled elapsed time on nearly every flight; the rest cross the date line (Guam to Honolulu) or a change of daylight saving time.

| origin time zone | origin airports | flights | share agreeing |
|---|---|---|---|
| America/New_York | 101 | 5306000 | 0.99985 |
| America/Chicago | 115 | 3556192 | 0.99989 |
| America/Los_Angeles | 37 | 2408967 | 0.99959 |
| America/Denver | 41 | 1064212 | 0.99972 |
| America/Phoenix | 6 | 421994 | 0.99959 |
| America/Detroit | 13 | 316736 | 0.99982 |
| Pacific/Honolulu | 5 | 256731 | 0.99924 |
| America/Indiana/Indianapolis | 3 | 112461 | 0.99993 |
| America/Puerto_Rico | 3 | 74095 | 0.99972 |
| America/Juneau | 17 | 71017 | 0.9998 |
| America/Boise | 5 | 56231 | 1 |
| America/Kentucky/Louisville | 1 | 46835 | 0.99994 |
| America/St_Thomas | 1 | 9980 | 1 |
| America/Tortola | 1 | 2272 | 1 |
| Pacific/Guam | 1 | 1466 | 0.51091 |
| America/Menominee | 1 | 1430 | 1 |
| America/Nome | 1 | 838 | 1 |
| Pacific/Saipan | 1 | 749 | 1 |
| Pacific/Pago_Pago | 1 | 249 | 1 |
| America/Adak | 1 | 192 | 1 |

### 3. The weather is the reading of the full hour before the scheduled departure

The prediction point is the full UTC hour at or before the scheduled departure; both airports' readings are of that hour, so none comes after it. The departure follows the reading by 0 to 59 minutes (median 27); in the Aeolus release it was 3.5 to 11 hours. Meteostat fills gaps in the observations with model data (its forecasts for the hour); the weather condition code and part of the cloud cover come mostly from them. The table is for the origin readings.

| parameter | present | observed (ISD-Lite, METAR) | model or forecast fill |
|---|---|---|---|
| temp | 0.9997 | 0.9981 | 0.0019 |
| rhum | 0.9997 | 0.998 | 0.002 |
| prcp | 0.9443 | 0.9405 | 0.0594 |
| wdir | 0.9996 | 0.9807 | 0.0193 |
| wspd | 0.9997 | 0.9955 | 0.0045 |
| pres | 0.9997 | 0.9979 | 0.0021 |
| cldc | 0.9989 | 0.5939 | 0.4057 |
| coco | 0.9967 | 0.0317 | 0.9651 |

### 4. Cancelled and diverted flights are not rows

BTS leaves the arrival delay empty for cancelled and diverted flights, the release has none, and their timing is not recorded. They cluster on storm days: the July window has the most.

| window | scheduled flights | cancelled | diverted | late share of operated | late share, cancelled and diverted counted late |
|---|---|---|---|---|---|
| 2024-12-18 to 2024-12-31 | 268117 | 2836 | 1036 | 0.2586 | 0.2694 |
| 2024-07-03 to 2024-07-16 | 283618 | 4399 | 1148 | 0.2691 | 0.2834 |
| 2024-03-13 to 2024-03-26 | 270626 | 2584 | 565 | 0.2125 | 0.2217 |

### 5. The aircraft's previous flight, as known at the prediction point

The tail number links each flight to the aircraft's flight scheduled just before it. Its actual departure and arrival count only when they happened by the prediction point. Flights whose aircraft was scheduled to land after this departure, or whose previous flight ended elsewhere, were re-planned: the recorded aircraft may come from a swap made after the prediction point (notes).

| previous flight at the prediction point | scheduled to land after this departure | flights | late share | share of flights |
|---|---|---|---|---|
| arrived | False | 11580021 | 0.134 | 0.8447 |
| in the air | False | 1585576 | 0.5868 | 0.1157 |
| none | False | 281817 | 0.422 | 0.0206 |
| not departed | False | 134861 | 0.8661 | 0.0098 |
| in the air | True | 99672 | 0.9795 | 0.0073 |
| not departed | True | 21897 | 0.8086 | 0.0016 |
| arrived | True | 4806 | 0.7898 | 0.0004 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 602,390,932 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 602,390,932 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `O_PRCP` (r0f0 5.61% of the train rows other than 0.0, 9.83% of the test rows); `D_PRCP` (r0f0 5.54% of the train rows other than 0.0, 9.62% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (44 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| INBOUND_STATUS | category | 281465 | 2.06 | 3 | arrived, in the air, not departed |
| O_COCO | category | 45256 | 0.33 | 22 | fair, cloudy, clear, overcast, light rain, fog, rain, heavy rain, heavy rain sh… |
| D_COCO | category | 45395 | 0.33 | 22 | fair, cloudy, clear, overcast, light rain, fog, rain, heavy rain, heavy rain sh… |
| OP_CARRIER | category | 0 | 0 | 15 | WN, DL, AA, UA, OO, YX, NK, B6, MQ, AS |
| OP_CARRIER_FL_NUM | category | 1 | 0 | 6919 | 777, 555, 354, 540, 519, 706, 323, 371, 322, 352 |
| ORIGIN | category | 0 | 0 | 355 | ATL, DEN, DFW, ORD, CLT, LAX, LAS, PHX, SEA, MCO |
| DEST | category | 0 | 0 | 355 | ATL, DFW, DEN, ORD, CLT, LAX, LAS, PHX, SEA, LGA |
| ARR_DEL15 | category | 0 | 0 | 2 | No, Yes |
| FL_DATE | datetime64\[ns\] | 0 | 0 | 730 | 2024-10-06 00:00:00, 2024-08-01 00:00:00, 2024-10-21 00:00:00, 2024-11-30 00:00… |
| INBOUND_ARR_DELAY | float64 | 2.12202e+06 | 15.5 | 1881 | -11.0, -12.0, -10.0, -13.0, -9.0, -14.0, -8.0, -15.0, -7.0, -16.0 |
| D_ARR_DELAY_PAST_HOUR | float64 | 1.6611e+06 | 12.13 | 58425 | -9.0, -11.0, -8.0, -10.0, -12.0, -7.0, -13.0, -6.0, -5.0, -14.0 |
| D_ARR_LATE_PAST_HOUR | float64 | 1.6611e+06 | 12.13 | 1671 | 0.0, 0.3333, 0.25, 0.5, 0.2, 0.1667, 1.0, 0.1429, 0.125, 0.1111 |
| O_DEP_DELAY_PAST_HOUR | float64 | 887458 | 6.48 | 74660 | -5.0, -4.0, -3.0, -6.0, -2.0, -1.0, -7.0, 0.0, -8.0, 1.0 |
| O_DEP_LATE_PAST_HOUR | float64 | 887458 | 6.48 | 1847 | 0.0, 0.3333, 0.25, 0.5, 0.2, 0.1667, 0.1429, 0.125, 0.1111, 0.1 |
| O_PRCP | float64 | 762254 | 5.57 | 323 | 0.0, 0.3, 0.5, 0.8, 1.0, 1.3, 0.2, 1.5, 1.8, 2.0 |
| D_PRCP | float64 | 763126 | 5.57 | 327 | 0.0, 0.3, 0.5, 0.8, 1.0, 1.3, 0.2, 1.5, 1.8, 2.0 |
| INBOUND_DEP_DELAY | float64 | 438108 | 3.2 | 1904 | -5.0, -4.0, -3.0, -6.0, -2.0, -1.0, -7.0, 0.0, -8.0, -9.0 |
| INBOUND_TURN_MIN | float64 | 281465 | 2.06 | 18802 | 50.0, 45.0, 40.0, 55.0, 60.0, 35.0, 70.0, 65.0, 30.0, 56.0 |
| INBOUND_MIN_SINCE_SCHED_DEP | float64 | 281465 | 2.06 | 16168 | 120.0, 180.0, 150.0, 105.0, 135.0, 165.0, 110.0, 240.0, 115.0, 90.0 |
| O_CLDC | float64 | 14899 | 0.11 | 9 | 2.0, 8.0, 4.0, 0.0, 6.0, 7.0, 5.0, 3.0, 1.0 |
| D_CLDC | float64 | 14662 | 0.11 | 9 | 2.0, 8.0, 4.0, 0.0, 6.0, 7.0, 5.0, 3.0, 1.0 |
| O_WDIR | float64 | 5488 | 0.04 | 361 | 0.0, 170.0, 180.0, 190.0, 200.0, 210.0, 160.0, 220.0, 230.0, 260.0 |
| D_WDIR | float64 | 5557 | 0.04 | 361 | 0.0, 180.0, 170.0, 190.0, 200.0, 210.0, 220.0, 260.0, 230.0, 160.0 |
| O_TEMP | float64 | 3820 | 0.03 | 721 | 25.0, 24.4, 22.8, 23.3, 26.1, 23.9, 25.6, 20.0, 21.7, 26.7 |
| O_RHUM | float64 | 3840 | 0.03 | 100 | 90.0, 93.0, 70.0, 72.0, 84.0, 82.0, 68.0, 87.0, 76.0, 74.0 |
| O_WSPD | float64 | 3947 | 0.03 | 222 | 11.2, 9.4, 13.0, 7.6, 0.0, 14.8, 5.4, 16.6, 18.4, 20.5 |
| O_PRES | float64 | 4586 | 0.03 | 876 | 1015.0, 1014.0, 1016.0, 1013.0, 1017.0, 1018.0, 1012.0, 1019.0, 1015.2, 1015.4 |
| D_TEMP | float64 | 3867 | 0.03 | 725 | 25.0, 22.8, 24.4, 23.3, 23.9, 20.0, 25.6, 21.7, 21.1, 22.2 |
| D_RHUM | float64 | 3899 | 0.03 | 100 | 90.0, 93.0, 70.0, 84.0, 76.0, 68.0, 72.0, 82.0, 87.0, 74.0 |
| D_WSPD | float64 | 3982 | 0.03 | 220 | 11.2, 9.4, 13.0, 7.6, 0.0, 14.8, 5.4, 16.6, 18.4, 20.5 |
| D_PRES | float64 | 4601 | 0.03 | 877 | 1015.0, 1016.0, 1014.0, 1017.0, 1013.0, 1018.0, 1012.0, 1019.0, 1015.2, 1014.8 |
| CRS_ELAPSED_TIME | float64 | 3 | 0 | 638 | 90.0, 85.0, 80.0, 75.0, 95.0, 70.0, 110.0, 115.0, 105.0, 120.0 |
| DISTANCE | float64 | 0 | 0 | 1650 | 337.0, 399.0, 296.0, 594.0, 404.0, 862.0, 867.0, 391.0, 328.0, 733.0 |
| O_LATITUDE | float64 | 0 | 0 | 358 | 33.6367, 39.8617, 32.8972, 41.9769, 35.2136, 33.9425, 36.08, 33.4342, 47.45, 28… |
| O_LONGITUDE | float64 | 0 | 0 | 360 | -84.4278, -104.6731, -97.0378, -87.9081, -80.9492, -118.4081, -115.1522, -112.0… |
| D_LATITUDE | float64 | 0 | 0 | 358 | 33.6367, 32.8972, 39.8617, 41.9769, 35.2136, 33.9425, 36.08, 33.4342, 47.45, 40… |
| D_LONGITUDE | float64 | 0 | 0 | 360 | -84.4278, -97.0378, -104.6731, -87.9081, -80.9492, -118.4081, -115.1522, -112.0… |
| CRS_DEP_TIME_MIN | int64 | 0 | 0 | 1397 | 360, 420, 480, 540, 390, 600, 450, 510, 660, 375 |
| CRS_ARR_TIME_MIN | int64 | 0 | 0 | 1438 | 1439, 1320, 1200, 1090, 1310, 1260, 1000, 1030, 1180, 1125 |
| O_SCHED_DEPS_HOUR | int64 | 0 | 0 | 100 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| O_SCHED_ARRS_HOUR | int64 | 0 | 0 | 110 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| D_SCHED_ARRS_HOUR | int64 | 0 | 0 | 109 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| O_DEPS_PAST_HOUR | int64 | 0 | 0 | 99 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| D_ARRS_PAST_HOUR | int64 | 0 | 0 | 97 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |

</details>

### Target distribution

| ARR_DEL15 | count | pct |
|---|---|---|
| No | 10855797 | 79.29 |
| Yes | 2834906 | 20.71 |

### Numeric features

<details>
<summary>Show the table (35 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| CRS_DEP_TIME_MIN | 1.36907e+06 | 807.756 | 298.04 | 1 | 1439 |
| CRS_ARR_TIME_MIN | 1.36907e+06 | 904.691 | 313.856 | 1 | 1439 |
| CRS_ELAPSED_TIME | 1.36907e+06 | 146.175 | 72.6074 | 20 | 710 |
| DISTANCE | 1.36907e+06 | 832.738 | 597.004 | 11 | 5095 |
| O_LATITUDE | 1.36907e+06 | 36.5995 | 5.99497 | -14.33 | 71.2847 |
| O_LONGITUDE | 1.36907e+06 | -94.8587 | 18.6584 | -176.643 | 145.73 |
| D_LATITUDE | 1.36907e+06 | 36.6011 | 5.99543 | -14.33 | 71.2847 |
| D_LONGITUDE | 1.36907e+06 | -94.8618 | 18.6683 | -176.643 | 145.73 |
| O_TEMP | 1.36867e+06 | 17.9426 | 9.98007 | -42.8 | 50.6 |
| O_RHUM | 1.36867e+06 | 60.5378 | 22.066 | 2 | 100 |
| O_PRCP | 1.2928e+06 | 0.0966825 | 0.861996 | 0 | 73.2 |
| O_WDIR | 1.36851e+06 | 174.097 | 109.205 | 0 | 360 |
| O_WSPD | 1.36866e+06 | 13.9903 | 8.48001 | 0 | 98.3 |
| O_PRES | 1.36858e+06 | 1015.74 | 6.65083 | 960.3 | 1058.2 |
| O_CLDC | 1.36761e+06 | 4.28466 | 2.76144 | 0 | 8 |
| D_TEMP | 1.36866e+06 | 17.9691 | 9.94427 | -44.4 | 48.9 |
| D_RHUM | 1.36866e+06 | 60.4268 | 21.9718 | 2 | 100 |
| D_PRCP | 1.29226e+06 | 0.0983359 | 0.892737 | 0 | 96.5 |
| D_WDIR | 1.36851e+06 | 174.833 | 109.351 | 0 | 360 |
| D_WSPD | 1.36865e+06 | 13.9653 | 8.46031 | 0 | 111.2 |
| D_PRES | 1.36859e+06 | 1015.73 | 6.65265 | 960.5 | 1059.5 |
| D_CLDC | 1.36753e+06 | 4.26194 | 2.77053 | 0 | 8 |
| INBOUND_TURN_MIN | 1.34082e+06 | 247.241 | 1396.64 | -368 | 365375 |
| INBOUND_MIN_SINCE_SCHED_DEP | 1.34082e+06 | 366.307 | 1402.17 | -59 | 365395 |
| INBOUND_DEP_DELAY | 1.32513e+06 | 9.63898 | 43.7877 | -62 | 3250 |
| INBOUND_ARR_DELAY | 1.15703e+06 | -0.530711 | 42.7095 | -90 | 3208 |
| O_SCHED_DEPS_HOUR | 1.36907e+06 | 22.3757 | 19.8859 | 0 | 99 |
| O_SCHED_ARRS_HOUR | 1.36907e+06 | 18.8143 | 18.828 | 0 | 113 |
| D_SCHED_ARRS_HOUR | 1.36907e+06 | 21.7527 | 20.3906 | 0 | 112 |
| O_DEPS_PAST_HOUR | 1.36907e+06 | 18.8905 | 17.1144 | 0 | 98 |
| O_DEP_DELAY_PAST_HOUR | 1.28062e+06 | 10.4571 | 25.9286 | -42 | 1722 |
| O_DEP_LATE_PAST_HOUR | 1.28062e+06 | 0.189755 | 0.205607 | 0 | 1 |
| D_ARRS_PAST_HOUR | 1.36907e+06 | 16.3433 | 16.9837 | 0 | 94 |
| D_ARR_DELAY_PAST_HOUR | 1.20281e+06 | 4.08947 | 35.914 | -74 | 2679 |
| D_ARR_LATE_PAST_HOUR | 1.20281e+06 | 0.171889 | 0.214062 | 0 | 1 |

</details>

### Categorical features

<details>
<summary>Show the table (41 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ARR_DEL15 | 1 | No | 1085288 | 79.27 |
| ARR_DEL15 | 2 | Yes | 283782 | 20.73 |
| DEST | 1 | ATL | 67099 | 4.9 |
| DEST | 2 | DFW | 58908 | 4.3 |
| DEST | 3 | DEN | 58683 | 4.29 |
| DEST | 4 | ORD | 53015 | 3.87 |
| DEST | 5 | CLT | 40822 | 2.98 |
| D_COCO | 1 | fair | 442385 | 32.31 |
| D_COCO | 2 | cloudy | 413504 | 30.2 |
| D_COCO | 3 | clear | 171167 | 12.5 |
| D_COCO | 4 | overcast | 152916 | 11.17 |
| D_COCO | 5 | light rain | 58508 | 4.27 |
| FL_DATE | 1 | 2024-10-06 00:00:00 | 2198 | 0.16 |
| FL_DATE | 2 | 2024-08-01 00:00:00 | 2191 | 0.16 |
| FL_DATE | 3 | 2024-10-21 00:00:00 | 2190 | 0.16 |
| FL_DATE | 4 | 2024-11-30 00:00:00 | 2172 | 0.16 |
| FL_DATE | 5 | 2024-11-27 00:00:00 | 2172 | 0.16 |
| INBOUND_STATUS | 1 | arrived | 1157031 | 84.51 |
| INBOUND_STATUS | 2 | in the air | 168099 | 12.28 |
| INBOUND_STATUS | 3 | &lt;NA> | 28254 | 2.06 |
| INBOUND_STATUS | 4 | not departed | 15686 | 1.15 |
| OP_CARRIER | 1 | WN | 282755 | 20.65 |
| OP_CARRIER | 2 | DL | 196772 | 14.37 |
| OP_CARRIER | 3 | AA | 189917 | 13.87 |
| OP_CARRIER | 4 | UA | 146255 | 10.68 |
| OP_CARRIER | 5 | OO | 138809 | 10.14 |
| OP_CARRIER_FL_NUM | 1 | 777 | 655 | 0.05 |
| OP_CARRIER_FL_NUM | 2 | 555 | 652 | 0.05 |
| OP_CARRIER_FL_NUM | 3 | 354 | 599 | 0.04 |
| OP_CARRIER_FL_NUM | 4 | 540 | 595 | 0.04 |
| OP_CARRIER_FL_NUM | 5 | 519 | 571 | 0.04 |
| ORIGIN | 1 | ATL | 67538 | 4.93 |
| ORIGIN | 2 | DEN | 58831 | 4.3 |
| ORIGIN | 3 | DFW | 58587 | 4.28 |
| ORIGIN | 4 | ORD | 52552 | 3.84 |
| ORIGIN | 5 | CLT | 40702 | 2.97 |
| O_COCO | 1 | fair | 441306 | 32.23 |
| O_COCO | 2 | cloudy | 416235 | 30.4 |
| O_COCO | 3 | clear | 166519 | 12.16 |
| O_COCO | 4 | overcast | 151725 | 11.08 |
| O_COCO | 5 | light rain | 59287 | 4.33 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727e-8d6e-71a8-8bd3-4b3dddf51fdd |
| checksum | v2:23184ab222d587f7ab1e41fe1b73ac7ff2f188dcf15266da38f72c15538addb0 |
| built_at | 2026-12-14T03:01:28+00:00 |
| path | aeolus_rebuilt_1m/01a2727e-8d6e-71a8-8bd3-4b3dddf51fdd |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
