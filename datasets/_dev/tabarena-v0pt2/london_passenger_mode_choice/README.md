---
report_format: data-foundry-report-v2
unique_name: london_passenger_mode_choice
container_format: 2
checksum: v2:d54bdde5e3fa89046a1d39e7dbcca997c53e0c73e96a9767e4a44a42ee5bbbe9
build: null
build_stale: false
raw_files:
  lpmc.dat: 033b9eda6742ffa40716bcc4c32bf05cf3a9787058fb8335b65468ac48455338
data:
  n_rows: 81086
  n_features: 23
  dtypes:
    category: 7
    datetime64[ns]: 1
    float64: 13
    int64: 3
  n_test_dataset_rows: null
task:
  target: travel_mode
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: travel_mode
  time_on: travel_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 6
  n_folds: 1
  random_state: 4267
  time_horizon: 3
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf L-ORDER.windows of the split tree (a survey; the use case predicts
    trips of later survey days; the

    travel date is recorded for every trip). The source tests a model trained on the
    first two survey years

    (April 2012 to March 2014) on the third (April 2014 to March 2015), "to emulate
    the use case of predicting

    future trips" (Hillel et al. 2018, 2.2). Windows of a survey year give two at
    most, the older on 33.9% of the

    trips, short of SPLIT-14''s three; so the windows are calendar quarters, the time
    unit the decision is made in

    being a day and the source silent on a refit cadence (assumed: a refit as each
    quarter''s diaries are

    processed). The six windows are every quarter that trains on half the trips or
    more; Oct-Dec and Jan-Mar

    are tested twice, Apr-Jun and Jul-Sep once, every training side holds every season,
    and the windows cover

    the source''s own test year. Six is below the target of nine (3 x 3 folds for
    about 54,000 training trips);

    shorter windows would reach nine (nine two-month windows all train on 52.4% to
    96.8%), so the quarter is an

    assumed cadence that the curator signs off. The window length sets the count,
    not the difficulty: a model

    trained on 12 months scores within 0.0025 log loss whether it predicts 0 or 4
    quarters ahead (LightGBM 0.6776

    to 0.6801, test quarters April 2014 to March 2015). No gap: the diary records
    the mode on the travel day. Each

    household is surveyed on one day (Hillel et al. 2018, 2.1.1; true of all 17,616
    households in the file), so

    a household''s and a person''s trips are always on one side. Protocol (LEAK-9):
    each test trip is predicted

    from the training rows and its own features only; no feature or model step may
    use other test rows (they

    reveal co-travellers and households), and a method that reads them is called out
    and not benchmarked.'
  n_train:
    min: 42520
    max: 76103
  n_test:
    min: 4983
    max: 7248
bundle_checks:
  ok: true
  errors: []
  warnings:
  - splits_dimensions_off_protocol
  - time_newest_period_short
  infos:
  - dataset_duplicate_rows
  accepted: {}
decisions: []
---

# london_passenger_mode_choice

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `travel_mode`, scored with `log_loss` on temporal splits by `travel_date`. 81,086 rows and 23 features. Source: Other (2018).

Not built yet. The current definition gives checksum `v2:d54bdde5e3fa89046a1d39e7dbcca997c53e0c73e96a9767e4a44a42ee5bbbe9`.

## In brief

**Question.** Which mode, walking, cycling, public transport or driving, does a London resident take for a trip, given who they are and the times and costs each mode would have had?

**Use case.** A transport planner at Transport for London simulates future trips under changes to the network and prices: each trip's mode is drawn from the model's probabilities, so the planner needs calibrated probabilities for trips of later survey days (Hillel et al. 2018).

**One row.** One trip of one person on their household's single survey day of the London Travel Demand Survey, April 2012 to March 2015 (81,086 trips of 31,954 people in 17,616 households).

**Predicted.** The mode the traveller used for the trip, as reported in the travel diary (four classes).

**Known at prediction time.** The trip's date, start time and purpose, the traveller's age, sex, licence, fare type and household car ownership, and the straight-line distance with each mode's journey-planner duration, interchanges, fares, fuel and congestion-charge cost.

**What the test data stands for.** Later trips: six quarters from October 2013 to March 2015, each tested on a model trained on every earlier survey day; a household's trips share one day, so it never sits on both sides.

**Our changes to the source.** We dropped the trip, household, person and trip-number ids and replaced the survey year and the date parts by one travel date.

> **Use case fit: direct (the rows, features and split mirror the use case).** The source built the data for this simulation and tests on a later survey year itself. The times and costs come from a journey planner queried years after the trips, as a planner's model would read them.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/london_passenger_mode_choice.md`](../../../../curation/records/london_passenger_mode_choice.md)
- The original source: <https://doi.org/10.1680/jsmic.17.00018>
- A copy (EPFL Transport and Mobility Laboratory, choice data (lpmc.dat)): <https://transp-or.epfl.ch/data/lpmc.dat>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/london_passenger_mode_choice/`. To get them:

```text
mkdir -p local-data-warehouse/london_passenger_mode_choice && cd local-data-warehouse/london_passenger_mode_choice
wget https://transp-or.epfl.ch/data/lpmc.dat
wget https://transp-or.epfl.ch/documents/technicalReports/CS_LPMC.pdf   # the codebook, not read by the code
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `lpmc.dat` | EPFL Transport and Mobility Laboratory, choice data (lpmc.dat) | 13,652,718 |  | `033b9eda6742ffa4` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/london_passenger_mode_choice   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/london_passenger_mode_choice   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1680/jsmic.17.00018 |
| year | 2018 |
| domain | social science |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | hillel2018recreating |
| copy: EPFL Transport and Mobility Laboratory, choice data (lpmc.dat) | Other: https://transp-or.epfl.ch/data/lpmc.dat; license: research use (the page: 'choice data sets that can be used for research'; cite Hillel et al. 2018) |
| rows x columns | 81,086 x 24 |
| task.target | travel_mode |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | travel_mode |
| task.time_on | travel_date |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | source: the source's metric |
| original | negative log-likelihood loss (NLL, cross-entropy), the paper's primary metric |
| reference | https://doi.org/10.1680/jsmic.17.00018 |
| definition | mean of -log p(true class) |

<details>
<summary>Feature types: 6 categorical, 1 ordinal, 0 string, 1 datetime</summary>

- categorical (6): `purpose`, `fueltype`, `faretype`, `female`, `driving_license`, `travel_mode`
- ordinal (1): `car_ownership (no cars < fewer cars than adults < one or more cars per adult)`
- string (0): none
- datetime (1): `travel_date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{hillel2018recreating,
  title = {Recreating passenger mode choice-sets for transport simulation: A case study of London, UK},
  author = {Hillel, Tim and Elshafie, Mohammed Z. E. B. and Jin, Ying},
  journal = {Proceedings of the Institution of Civil Engineers - Smart Infrastructure and Construction},
  volume = {171},
  number = {1},
  pages = {29--42},
  year = {2018},
  doi = {10.1680/jsmic.17.00018},
}
```

</details>

## Sample rows

The first 5 of 81,086 rows of the final frame (the oldest rows: the frame is sorted by `travel_date`); 12 of 24 columns, the target first. Cells are cut at 40 characters.

| travel_mode | purpose | fueltype | faretype | bus_scale | travel_date | start_time | age | female | driving_license | car_ownership | distance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| drive | non-home-based other | petrol car | free | 0 | 2012-04-01 00:00:00 | 11.4167 | 64 | 0 | 1 | fewer cars than adults | 7703 |
| public transport | home-based other | petrol car | full fare | 1 | 2012-04-01 00:00:00 | 14.5 | 54 | 1 | 0 | fewer cars than adults | 2395 |
| drive | home-based other | petrol car | child | 0 | 2012-04-01 00:00:00 | 13 | 11 | 1 | 0 | one or more cars per adult | 1828 |
| drive | home-based other | petrol car | free | 0 | 2012-04-01 00:00:00 | 18 | 65 | 1 | 1 | one or more cars per adult | 792 |
| walk | home-based other | petrol car | full fare | 1 | 2012-04-01 00:00:00 | 11 | 42 | 0 | 1 | one or more cars per adult | 1304 |

## Curation notes

We start with lpmc.dat (tab-separated, 81,086 trips, 32 columns, file of 2019-10-24) from the choice-data page
of EPFL's Transport and Mobility Laboratory, the processed London Travel Demand Survey (LTDS) data of Hillel et
al. (2018); the codebook is the case study CS_LPMC.pdf. It is the only data file of the release.

- Prediction point: a planner simulates a trip of a later day; the trip's origin, destination, date, start
  time and purpose and the traveller's profile are given, and each mode's level of service is read from a
  journey planner. The mode is what the diary reports for that trip.
- Dropped identifiers: `trip_id` (the row number), `household_id` (issued in survey-date order, Spearman
  0.99999 with the date, so a copy of the time), `person_n` and `trip_n` (the person within the household and
  the trip within the person; the codebook calls both ids).
- Time: `travel_year`, `travel_month` and `travel_date` (day of month) are combined into one date,
  `travel_date`, the split's time column and a feature (the planner knows the day it simulates). `survey_year`
  (April to March) and `day_of_week` follow from it and are dropped. `start_time` stays: hours from midnight
  (16:45 is 16.75).
- Codes decoded by the codebook (CLEAN-12, CLEAN-25): the target `travel_mode` (walk, cycle, public transport,
  drive; drive includes car passenger, taxi, van and motorbike, Hillel et al. 2018, 2.1.1), `purpose`,
  `fueltype`, `faretype`, and `car_ownership` as an ordered scale. `female` and `driving_license` are 0/1 flags
  (categorical); `bus_scale` stays a number (the share of the full bus fare paid: 0, 0.5, 1).
- Potential leak, kept on purpose (LEAK-10, read after the outcome): the level-of-service columns (`dur_*`,
  `pt_interchanges`, `cost_*`, `driving_traffic_percent`) are not observed: Google's directions API was
  queried for each trip's weekday and start time "two weeks after the request" (Hillel et al. 2018, 2.1.4),
  so they describe the network and timetables of the query date (the paper suggests about 2016-17), not of
  the trip's day, and the fares and costs come from a cost model run after June 2014: the congestion charge
  is 10.5 GBP, the Auto Pay rate from June 2014, on every charged trip, the 2012-13 trips included, and the
  full single bus fare is 1.50 on all 26,575 such trips. So one later tariff and network stand for all three
  years; the data does not show that they did not change. Kept because the values are a model output that
  does not depend on the chosen mode and are what a planner's model reads (as for sberbank's district read
  and house_sales). Effect: no window tests a response to a price or network change. Revisit if dated
  level-of-service data is found.
- Note: the source says the congestion charge is ignored on weekends, bank holidays and outside its hours
  (Hillel et al. 2018, 2.1.3.2), yet 1,028 of the 8,272 charges break that rule (981 Saturday trips, 34
  weekday trips starting at 22:00 or later, 13 trips between 25 December and 1 January), 1.3% of the rows,
  in every survey year. Not tied to the class (public transport is 67% of the wrong charges and 74% of all
  charges); kept as published (CLEAN-5).
- Note: `fueltype` is the household's vehicle: "average car" for every trip of a household without a car
  (61.7% of those by public transport) and for 1,537 trips of car-owning households (fuel unknown), so it
  overlaps with `car_ownership`.
- Duplicates: no two trips share every raw column, but 219 trips in 109 sets share every feature (110 exact
  duplicate rows once the ids are dropped). Each set is two or three people of one household with the same
  age, sex, licence and fares making the same trip on the same day (a shared trip), always by the same mode.
  Kept: they are distinct trips, and a household's trips are on one side of every split.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): test rows reveal co-travellers. 32.5% of the
  trips share date, start time and distance with another trip (household members travelling together; 99.7%
  of such groups share one mode), and the date with the traveller's profile rebuilds persons and households.
  A method that groups the unlabelled test rows this way lowers log loss from 0.638 to 0.607 (0.024 to 0.035
  per split, noise ±0.0025; tuned LightGBM, 6 splits); no label crosses the split. Each test trip is
  predicted from the training rows and its own features only; no feature or model step may use other test
  rows, and a method that reads them is called out and not benchmarked (as for
  spanish_motor_insurance_coverage_level_2022_2024 and loan_default_prediction_imperial_college).
- Note: 10 trips of travellers aged 16 carry a driving licence (a provisional licence is legal at 16); kept.
- Licence: the article is CC BY 4.0 and names the full dataset as its supplementary material; the EPFL
  file's own terms are "can be used for research"; the supplement's licence is unread (ICE blocks automated
  access).
- Not in the release: the LTDS expansion factors (the case study: "Expansion factors are provided for using
  the data for forecasting, though are not provided with the LPMC") and trips outside London or by other modes
  (under 0.5%, dropped by the source).

## Splits

Expanding-window temporal splits: 6 test window(s) of 3 months, walking back from the newest data, newest first; train is all earlier data. The test windows by `travel_date`, as listed: 2015-01-01 to 2015-03-31 (4,983 test, 76,103 train rows); 2014-10-01 to 2014-12-31 (7,134 test, 68,969 train rows); 2014-07-01 to 2014-09-30 (6,955 test, 62,014 train rows); 2014-04-01 to 2014-06-30 (7,248 test, 54,766 train rows); 2014-01-01 to 2014-03-31 (5,304 test, 49,462 train rows); 2013-10-01 to 2013-12-31 (6,942 test, 42,520 train rows).

Leaf L-ORDER.windows of the split tree (a survey; the use case predicts trips of later survey days; the
travel date is recorded for every trip). The source tests a model trained on the first two survey years
(April 2012 to March 2014) on the third (April 2014 to March 2015), "to emulate the use case of predicting
future trips" (Hillel et al. 2018, 2.2). Windows of a survey year give two at most, the older on 33.9% of the
trips, short of SPLIT-14's three; so the windows are calendar quarters, the time unit the decision is made in
being a day and the source silent on a refit cadence (assumed: a refit as each quarter's diaries are
processed). The six windows are every quarter that trains on half the trips or more; Oct-Dec and Jan-Mar
are tested twice, Apr-Jun and Jul-Sep once, every training side holds every season, and the windows cover
the source's own test year. Six is below the target of nine (3 x 3 folds for about 54,000 training trips);
shorter windows would reach nine (nine two-month windows all train on 52.4% to 96.8%), so the quarter is an
assumed cadence that the curator signs off. The window length sets the count, not the difficulty: a model
trained on 12 months scores within 0.0025 log loss whether it predicts 0 or 4 quarters ahead (LightGBM 0.6776
to 0.6801, test quarters April 2014 to March 2015). No gap: the diary records the mode on the travel day. Each
household is surveyed on one day (Hillel et al. 2018, 2.1.1; true of all 17,616 households in the file), so
a household's and a person's trips are always on one side. Protocol (LEAK-9): each test trip is predicted
from the training rows and its own features only; no feature or model step may use other test rows (they
reveal co-travellers and households), and a method that reads them is called out and not benchmarked.

6 repeat(s) x 1 fold(s) with seed 4267; train 42,520 to 76,103 rows, test 4,983 to 7,248 rows. Prediction horizon: 3 months.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 76103 | 4983 | 2012-04-01 00:00:00 | 2014-12-31 00:00:00 | 2015-01-01 00:00:00 | 2015-03-31 00:00:00 |
| 1 | 0 | 68969 | 7134 | 2012-04-01 00:00:00 | 2014-09-30 00:00:00 | 2014-10-01 00:00:00 | 2014-12-31 00:00:00 |
| 2 | 0 | 62014 | 6955 | 2012-04-01 00:00:00 | 2014-06-30 00:00:00 | 2014-07-01 00:00:00 | 2014-09-30 00:00:00 |
| 3 | 0 | 54766 | 7248 | 2012-04-01 00:00:00 | 2014-03-31 00:00:00 | 2014-04-01 00:00:00 | 2014-06-30 00:00:00 |
| 4 | 0 | 49462 | 5304 | 2012-04-01 00:00:00 | 2013-12-31 00:00:00 | 2014-01-01 00:00:00 | 2014-03-31 00:00:00 |
| 5 | 0 | 42520 | 6942 | 2012-04-01 00:00:00 | 2013-09-30 00:00:00 | 2013-10-01 00:00:00 | 2013-12-31 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows london_passenger_mode_choice`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2015 - Mar 2015 | 4983 | 0.939 | cycle 2.6%, drive 44.4%, public transport 34.9%, walk 18.1% | cycle 3.0%, drive 44.0%, public transport 35.5%, walk 17.5% | 0.015 | age (0.01), driving_traffic_percent (0.01), fueltype (0.01) | 1: cost_driving_ccharge | 0 |
| 1 | Oct 2014 - Dec 2014 | 7134 | 0.851 | cycle 3.3%, drive 41.7%, public transport 38.9%, walk 16.1% | cycle 3.0%, drive 43.9%, public transport 35.4%, walk 17.7% | 0.019 | purpose (0.02), cost_driving_fuel (0.01), dur_walking (0.01) |  | 0 |
| 2 | Jul 2014 - Sep 2014 | 6955 | 0.765 | cycle 3.7%, drive 41.2%, public transport 36.0%, walk 19.2% | cycle 2.9%, drive 44.6%, public transport 34.8%, walk 17.7% | 0.015 | purpose (0.02), age (0.01), car_ownership (0.01) |  | 0 |
| 3 | Apr 2014 - Jun 2014 | 7248 | 0.675 | cycle 3.3%, drive 44.5%, public transport 34.3%, walk 18.0% | cycle 2.6%, drive 45.1%, public transport 34.7%, walk 17.5% | 0.004 | car_ownership (0.00), driving_traffic_percent (0.00), distance (0.00) |  | 0 |
| 4 | Jan 2014 - Mar 2014 | 5304 | 0.61 | cycle 2.6%, drive 46.2%, public transport 34.4%, walk 16.8% | cycle 2.7%, drive 44.7%, public transport 35.1%, walk 17.5% | 0.016 | driving_traffic_percent (0.02), fueltype (0.01), age (0.01) | 1: cost_driving_ccharge | 0 |
| 5 | Oct 2013 - Dec 2013 | 6942 | 0.524 | cycle 2.1%, drive 44.9%, public transport 35.6%, walk 17.5% | cycle 3.0%, drive 44.6%, public transport 35.0%, walk 17.5% | 0.014 | fueltype (0.01), purpose (0.01), age (0.01) | 1: cost_driving_ccharge | 0 |

## Bundle checks

0 error(s), 2 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `splits_dimensions_off_protocol`: 6 test window(s) with their own training side, against the 9 splits an IID split of 81,086 scored units would get (SPLIT-33). (hint: SPLIT-15 aims at that count and accepts fewer: the splits comment names the target, the count reached and what stops more windows (the use case's horizon or gap, the training floor, the least test window); then accept this warning with it.)
- **warning** `time_newest_period_short`: The newest 30 days hold 28 rows a day against a median of 77 over the 30-day spans before (36%). (hint: Check whether the release cut the newest period before its outcomes were complete (a scrape that keeps only ended cases, a download before late reports): compare its target rate with earlier periods, and cut the data where follow-up is complete; or accept it with the reason (a seasonal low, a real decline).)
- **info** `dataset_duplicate_rows`: 110 exact duplicate row(s) (0.1% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)

## Data checks

### Feature summary

<details>
<summary>Show the table (24 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| travel_mode | category | 0 | 0 | 4 | drive, public transport, walk, cycle |
| purpose | category | 0 | 0 | 5 | home-based other, home-based work, non-home-based other, home-based education, … |
| fueltype | category | 0 | 0 | 6 | petrol car, average car, diesel car, diesel LGV, hybrid car, petrol LGV |
| faretype | category | 0 | 0 | 5 | full fare, free, child, disabled, 16+ |
| female | category | 0 | 0 | 2 | 1, 0 |
| driving_license | category | 0 | 0 | 2 | 1, 0 |
| car_ownership | category | 0 | 0 | 3 | fewer cars than adults, no cars, one or more cars per adult |
| travel_date | datetime64\[ns\] | 0 | 0 | 1082 | 2013-11-22 00:00:00, 2012-07-03 00:00:00, 2013-01-29 00:00:00, 2014-02-08 00:00… |
| bus_scale | float64 | 0 | 0 | 3 | 1.0, 0.0, 0.5 |
| start_time | float64 | 0 | 0 | 965 | 15.0, 17.0, 14.0, 18.0, 16.0, 12.0, 8.0, 11.0, 13.0, 10.0 |
| dur_walking | float64 | 0 | 0 | 13997 | 0.2369, 0.3053, 0.3011, 0.2847, 0.2225, 0.3233, 0.3031, 0.2178, 0.3308, 0.2111 |
| dur_cycling | float64 | 0 | 0 | 5924 | 0.0956, 0.0753, 0.0744, 0.0894, 0.0931, 0.0889, 0.0892, 0.0903, 0.1086, 0.1019 |
| dur_pt_access | float64 | 0 | 0 | 1932 | 0.0, 0.0903, 0.1075, 0.0803, 0.1156, 0.1278, 0.1222, 0.1372, 0.0756, 0.0869 |
| dur_pt_rail | float64 | 0 | 0 | 82 | 0.0, 0.0333, 0.1, 0.05, 0.0833, 0.0667, 0.1167, 0.15, 0.1833, 0.1667 |
| dur_pt_bus | float64 | 0 | 0 | 3321 | 0.0, 0.0667, 0.05, 0.0833, 0.0333, 0.1, 0.1167, 0.1333, 0.1667, 0.15 |
| dur_pt_int | float64 | 0 | 0 | 1076 | 0.0, 0.1, 0.1167, 0.0833, 0.1333, 0.15, 0.1667, 0.2, 0.0667, 0.1833 |
| dur_driving | float64 | 0 | 0 | 4560 | 0.0928, 0.1275, 0.0922, 0.0847, 0.0703, 0.1208, 0.1047, 0.0764, 0.1178, 0.0733 |
| cost_transit | float64 | 0 | 0 | 184 | 1.5, 0.0, 3.0, 2.4, 0.75, 3.9, 2.9, 2.8, 4.3, 4.5 |
| cost_driving_fuel | float64 | 0 | 0 | 617 | 0.24, 0.21, 0.23, 0.22, 0.2, 0.25, 0.18, 0.19, 0.26, 0.28 |
| cost_driving_ccharge | float64 | 0 | 0 | 2 | 0.0, 10.5 |
| driving_traffic_percent | float64 | 0 | 0 | 50923 | 0.0, 0.3333, 0.25, 0.1667, 0.5, 0.2, 0.1429, 0.125, 0.4, 0.1111 |
| age | int64 | 0 | 0 | 91 | 35, 32, 30, 40, 42, 36, 34, 28, 33, 37 |
| distance | int64 | 0 | 0 | 13533 | 1309, 941, 808, 1195, 990, 588, 1047, 1344, 792, 809 |
| pt_interchanges | int64 | 0 | 0 | 5 | 0, 1, 2, 3, 4 |

</details>

### Target distribution

| travel_mode | count | pct |
|---|---|---|
| drive | 35808 | 44.16 |
| public transport | 28605 | 35.28 |
| walk | 14268 | 17.6 |
| cycle | 2405 | 2.97 |

### Numeric features

<details>
<summary>Show the table (16 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| bus_scale | 81086 | 0.645876 | 0.472069 | 0 | 1 |
| start_time | 81086 | 13.8348 | 4.4568 | 0 | 23.9333 |
| age | 81086 | 39.4621 | 19.2273 | 5 | 99 |
| distance | 81086 | 4605.26 | 4782.35 | 77 | 40941 |
| dur_walking | 81086 | 1.12907 | 1.11818 | 0.0252778 | 9.27833 |
| dur_cycling | 81086 | 0.362129 | 0.352031 | 0.00611111 | 3.05194 |
| dur_pt_access | 81086 | 0.160415 | 0.0917635 | 0 | 1.18889 |
| dur_pt_rail | 81086 | 0.0901284 | 0.177097 | 0 | 1.46667 |
| dur_pt_bus | 81086 | 0.171894 | 0.189836 | 0 | 2.14722 |
| dur_pt_int | 81086 | 0.0440324 | 0.0776979 | 0 | 0.865278 |
| pt_interchanges | 81086 | 0.369065 | 0.618988 | 0 | 4 |
| dur_driving | 81086 | 0.282131 | 0.252295 | 0.000277778 | 2.06083 |
| cost_transit | 81086 | 1.56321 | 1.5352 | 0 | 13.49 |
| cost_driving_fuel | 81086 | 0.832049 | 0.822737 | 0 | 10.09 |
| cost_driving_ccharge | 81086 | 1.07116 | 3.17804 | 0 | 10.5 |
| driving_traffic_percent | 81086 | 0.335693 | 0.200923 | 0 | 1.25 |

</details>

### Categorical features

<details>
<summary>Show the table (31 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| car_ownership | 1 | fewer cars than adults | 35229 | 43.45 |
| car_ownership | 2 | no cars | 23707 | 29.24 |
| car_ownership | 3 | one or more cars per adult | 22150 | 27.32 |
| driving_license | 1 | 1 | 50035 | 61.71 |
| driving_license | 2 | 0 | 31051 | 38.29 |
| faretype | 1 | full fare | 50839 | 62.7 |
| faretype | 2 | free | 20182 | 24.89 |
| faretype | 3 | child | 4352 | 5.37 |
| faretype | 4 | disabled | 3868 | 4.77 |
| faretype | 5 | 16+ | 1845 | 2.28 |
| female | 1 | 1 | 42690 | 52.65 |
| female | 2 | 0 | 38396 | 47.35 |
| fueltype | 1 | petrol car | 38951 | 48.04 |
| fueltype | 2 | average car | 25244 | 31.13 |
| fueltype | 3 | diesel car | 14771 | 18.22 |
| fueltype | 4 | diesel LGV | 1401 | 1.73 |
| fueltype | 5 | hybrid car | 550 | 0.68 |
| purpose | 1 | home-based other | 41315 | 50.95 |
| purpose | 2 | home-based work | 13505 | 16.66 |
| purpose | 3 | non-home-based other | 11221 | 13.84 |
| purpose | 4 | home-based education | 9204 | 11.35 |
| purpose | 5 | employer's business | 5841 | 7.2 |
| travel_date | 1 | 2013-11-22 00:00:00 | 205 | 0.25 |
| travel_date | 2 | 2012-07-03 00:00:00 | 199 | 0.25 |
| travel_date | 3 | 2013-01-29 00:00:00 | 176 | 0.22 |
| travel_date | 4 | 2014-02-08 00:00:00 | 175 | 0.22 |
| travel_date | 5 | 2013-09-17 00:00:00 | 168 | 0.21 |
| travel_mode | 1 | drive | 35808 | 44.16 |
| travel_mode | 2 | public transport | 28605 | 35.28 |
| travel_mode | 3 | walk | 14268 | 17.6 |
| travel_mode | 4 | cycle | 2405 | 2.97 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
