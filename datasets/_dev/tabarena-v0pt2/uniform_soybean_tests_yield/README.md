---
report_format: data-foundry-report-v2
unique_name: uniform_soybean_tests_yield
container_format: 2
checksum: v2:83e518c09ad66ca1d647683eac42890fda2d36625c4fdf1efe2d115c88444b8b
build: null
build_stale: false
data:
  n_rows: 92814
  n_features: 1504
  dtypes:
    category: 4
    float64: 1500
    int64: 1
  n_test_dataset_rows: null
task:
  target: yield_bu_acre
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: year
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 7
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Expanding-window temporal splits by year: 7 test windows of one season
    each (2015 back to 2009), each trained on every earlier season (2003 up to the
    year before), newest first; the training sides hold 50.7% to 93.1% of the records.
    The windows roll back while training keeps at least half of the records (the 2008
    window would train on 41.2%), against the 9 folds an IID task of this size would
    get; the cutoffs are explicit since the library''s share for a unique time value
    counts seasons, not records. A held-out season is a set of environments no model
    has seen: its weather, its locations'' conditions that year, and about half of
    its lines (44-52% of a test season''s records are of lines tested in an earlier
    season). The challenge''s random split put every test location-year and line in
    training, where the same LightGBM scores RMSE 7.13 against 14.31 on held-out seasons,
    the weather then naming the environment. A split grouped by location-year scores
    12.35-12.52 for LightGBM, about 1 bu/acre better than held-out seasons for every
    model tried, because the later seasons (the yield trend) and the same season''s
    other locations are then in training, which a new season does not have; so it
    was not chosen. No gap: a season''s yields are published in the annual UST report
    before the next season is harvested, and the time unit is the season.'
  n_train:
    min: 47067
    max: 86455
  n_test:
    min: 5730
    max: 7303
bundle_checks:
  ok: true
  errors: []
  warnings:
  - splits_dimensions_off_protocol
  infos:
  - dataset_duplicates_skipped
  - splits_feature_rare_rate_shift
  - meta_time_horizon_unit
  accepted: {}
decisions:
- Held-out seasons instead of the challenge's random split
- Exact copies dropped, records that share every feature kept
---

# uniform_soybean_tests_yield

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `yield_bu_acre`, scored with `rmse` on temporal splits by `year`. 92,814 rows and 1,504 features. Source: Other (2021).

Not built yet. The current definition gives checksum `v2:83e518c09ad66ca1d647683eac42890fda2d36625c4fdf1efe2d115c88444b8b`.

## In brief

**Question.** What seed yield, in bushels per acre, does a soybean line give at a trial location in a season not yet in the data, given the maturity group of its test, its pedigree group and the location's daily weather from April to October?

**Use case.** A soybean breeder or the Uniform Soybean Tests coordinator predicts each entry's yield at the locations of a season not yet in the data, from the line, the site and that season's weather taken as a given condition, to choose which lines to advance and where to test them; the model is fit on the earlier seasons' trials.

**One row.** One line in one test of the USDA Uniform Soybean Tests at one location in one year, 2003-2015 (US and Canada, maturity groups 00 to VIII; the 93,028 records the MLCAS2021 challenge released with yields).

**Predicted.** The line's seed yield at that location and year in bushels per acre: its entry mean at the location, as the UST report prints it.

**Known at prediction time.** The year, the location and its state or province, the maturity group of the test, an anonymized line id and its pedigree cluster, and seven daily weather variables at the location from 1 April to 31 October, taken as a given condition of the season.

**What the test data stands for.** Whole seasons are held out: each test year is predicted by a model trained on all earlier years, so the test stands for a new season's trials, about half of them with lines never tested before.

**Our changes to the source.** The challenge's random split is replaced by held-out years, so a model predicts environments it has not seen instead of reading each environment's level off the other lines of it in training.

> **Use case fit: approximate (a stand-in with a known gap).** Four gaps, largest first: the breeder acts on a line's yield relative to its test's other entries and checks, but the target is the absolute yield and RMSE scores mostly each new location-year's level; the season's weather, known only at harvest, enters as a given condition, not a forecast; no test id or check flag (a location-year pools 2 to 4 maturity-group tests); no soil, planting date or management.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/uniform_soybean_tests_yield.md`](../../../../curation/records/uniform_soybean_tests_yield.md)
- The original source: <https://doi.org/10.1371/journal.pone.0252402>
- A copy (a participant's CyVerse copy of the MLCAS2021 challenge zip): <https://data.cyverse.org/dav-anon/iplant/home/evanmc/Dataset_Competition_Zip_File.zip>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/uniform_soybean_tests_yield/`. To get them:

```text
The MLCAS2021 Crop Yield Prediction Challenge (https://eval.ai/web/challenges/challenge-page/1251/overview)
linked its data as one zip on Google Drive (https://drive.google.com/file/d/1DoyextA0q4mxumMAhBvqZbfZriIM9A-Y),
which answers 404 since at least 2026-11-09; the paper's Drive folder
(https://drive.google.com/drive/folders/1BLK56s_9z_O1DKJVGq10eKa-U5AykNY0) shows no files. We download a copy
of the challenge zip that a participant of the University of Arizona's 2021 course INFO 529 put on CyVerse
on 2021-10-23 (its Makefile fetches it: https://github.com/evan-mcginnis/INFO529-midterm); its files are dated
2021-08-30, before the challenge opened, and their shapes match the challenge page (93,028 training and
10,337 test records, 214 x 7 weather, 5,839 genotype clusters). The copy matches the authors' own files on
GitHub (https://github.com/tryambakganguly/Yield-Prediction-Temporal-Attention, folder `data_subset/`):
`clusterID_genotype.npy` is byte-equal to `k_means_clusters_20.npy`; the 103,365 genotype ids of the training
and test inputs, and their (genotype, state) pairs, are the same multisets as `genotype_id_all_data.npy` and
`state_list_all_data.csv`; 1,870 of the 2,000 rows of the authors' subset match a training record with
identical 214-day weather, and the other 130 have their year, location and maturity group in the test inputs.
mkdir -p local-data-warehouse/uniform_soybean_tests_yield && cd local-data-warehouse/uniform_soybean_tests_yield
curl -O https://data.cyverse.org/dav-anon/iplant/home/evanmc/Dataset_Competition_Zip_File.zip  # sha256 e2cecf6793776eb265fab8367317fdf5d81a6c131ab14498c2af7f66dfd867e6
unzip Dataset_Competition_Zip_File.zip  # Dataset_Competition/{Training,Test Inputs}/*.npy, clusterID_genotype.npy
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/uniform_soybean_tests_yield   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/uniform_soybean_tests_yield   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1371/journal.pone.0252402 |
| year | 2021 |
| domain | biology & life sciences |
| license | MLCAS2021 challenge terms: academic use; no commercial use without the organisers' permission |
| data_tags | Non-IID, Temporal, Spatial |
| reference | shook2021crop |
| copy: a participant's CyVerse copy of the MLCAS2021 challenge zip | Other (2021): https://data.cyverse.org/dav-anon/iplant/home/evanmc/Dataset_Competition_Zip_File.zip; license: MLCAS2021 challenge terms: academic use; no commercial use without the organisers' permission |
| rows x columns | 92,814 x 1,505 |
| task.target | yield_bu_acre |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | year |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSE of the predicted yearly yield of each test record (bu/acre) |
| reference | https://eval.ai/web/challenges/challenge-page/1251/evaluation |
| definition | sqrt(mean((y - p)^2)) |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `state`, `location`, `genotype`, `genotype_cluster`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{shook2021crop,
  title = {Crop yield prediction integrating genotype and weather variables using deep learning},
  author = {Shook, Johnathon and Gangopadhyay, Tryambak and Wu, Linjiang and Ganapathysubramanian, Baskar and Sarkar, Soumik and Singh, Asheesh K.},
  journal = {PLOS ONE},
  volume = {16},
  number = {6},
  pages = {e0252402},
  year = {2021},
  doi = {10.1371/journal.pone.0252402}
}
```

</details>

## Sample rows

The first 5 of 92,814 rows of the final frame (the oldest rows: the frame is sorted by `year`); 12 of 1,505 columns, the target first. Cells are cut at 40 characters.

| yield_bu_acre | maturity_group | genotype | state | year | location | genotype_cluster | ADNI_d001 | ADNI_d002 | ADNI_d003 | ADNI_d004 | ADNI_d005 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 34.3 | 0 | g3178 | NE | 2003 | loc015 | c15 | 334.63 | 341.58 | 345 | 71.75 | 282.92 |
| 49.2 | 1 | g2583 | IA | 2003 | loc002 | c13 | 343.71 | 348.46 | 174.63 | 0.88 | 375.54 |
| 46.6 | 1 | g1107 | IA | 2003 | loc002 | c07 | 343.71 | 348.46 | 174.63 | 0.88 | 375.54 |
| 26.6 | -1 | g1773 | MN | 2003 | loc042 | c13 | 5.54 | 4.42 | 0 | 151.5 | 243.04 |
| 37.9 | 0 | g5596 | ND | 2003 | loc031 | c15 | 2.38 | 0.21 | 0 | 107.42 | 252.5 |

## Curation notes

We start with the training files of the MLCAS2021 Crop Yield Prediction Challenge (EvalAI 1251): `inputs_others_train.npy` (maturity group, genotype id, state, year, location), `inputs_weather_train.npy` (214 days x 7 variables) and `yield_train.npy` for 93,028 records, plus `clusterID_genotype.npy`.

- Prediction point: a season not yet in the data, before its trial results are compiled. The line, the maturity group of its test, its pedigree cluster, the location and the year are known before planting; the season's daily weather from 1 April to 31 October is taken as a given condition (the observed season or a scenario), not as a planting-time forecast. None of that season's yields is known, the checks and the other entries at the same location included. Nothing measured on the plot (protein, oil, lodging, height, maturity date) is in the release, and none would be allowed.
- Source: Shook et al. (2021) converted the 26 PDF reports of the 2003-2015 Uniform Soybean Tests to spreadsheets (Material and methods: "Files from 2003-2015 USTs were downloaded as PDFs"; "Records that did not have yield data ... were removed"), matched each location-year to "the nearest grid point from a gridded 30km product (Weather.com)" and released 103,365 records; the challenge split them into 93,028 training records and 10,337 test records whose yields were never published, so only the training records ship. The paper's GitHub page points to a Google Drive folder that shows no files, and the challenge's own zip link answers 404 (2026-11-09); the copy we download is named in the download instructions. It is the authors' data: its pedigree clusters are byte-equal to the authors' `data_subset/k_means_clusters_20.npy` on GitHub, its 103,365 genotype ids (and genotype-state pairs) are the same multisets as the authors' lists, and 1,870 of the 2,000 rows of the authors' subset match a training record with identical weather (the other 130 sit in the test inputs).
- Metric: RMSE in bu/acre, the challenge's leaderboard metric ("We will use Root Mean Square Error (RMSE) as the evaluation metric", EvalAI 1251, Evaluation; MET-4). The paper reports MAE, RMSE and R^2 side by side. What RMSE scores changes with our split: on held-out seasons it orders models by how well they guess each new location-year's level, which no feature predicts, and hardly by how they rank the lines within it. Over 13 untuned models (mean of the 6 windows 2010-2015), the order under RMSE follows the order under the error of the location-year means at Kendall tau 0.97, the order under the error within location-years at 0.33, and the order under the mean correlation within location-years at 0.38 (0.09 among the 9 competitive models); on 3 random folds of the records, as the challenge split, RMSE followed the error within location-years (tau 0.95-0.97). A location mean plus the yield trend, which cannot rank lines, ranks 3rd of 15 models and baselines under RMSE.
- Split: the paper and the challenge split the records at random (Material and methods: "Data were randomly split into training (80%), validation (10%) and test (10%) sets"), so every test environment and every test line was also in training (all 10,337 challenge test records have a location-year and a genotype seen in its training set). On random folds of our records, untuned LightGBM with the daily weather reaches RMSE 6.68 and the same model with a location-year id in place of the weather 6.71 (one fold of three): the weather then only names the environment, whose level the other lines give away; on the held-out seasons 2010-2015 the same model scores 13.7 to 15.4. The paper's own aim is to predict "performance (for example, seed yield) in unseen and new environments" (Introduction), so we hold out whole years (`splits_comment`).
- Note: on the held-out seasons, untuned models on all columns barely beat the training mean (task probes on the 7 windows: LightGBM RMSE 16.47 against the training mean's 16.67, ahead on 5 of 7 windows; random forest 16.81; the state alone 14.10), while simple models of the site and the line do better. The floor a method must beat (mean of the 6 windows 2010-2015): each location's mean over the earlier seasons 13.71, plus a linear yield trend 13.17, plus a shrunk effect of the line's earlier yields 13.04; with the 2009 window, 13.75, 13.31 and 13.13 over the 7 windows, and a ridge on monthly weather means in place of the trend 13.47, better only in 2009. That location mean plus a LightGBM of the residual on maturity group, pedigree cluster and year reaches 13.15; adding the weekly means of the weather raises it to 13.92 (worse on 5 of 6 windows). Beyond each location's mean and the yield trend, the weather adds nothing measurable for the models tried; on the record fields alone its effect depends on the model (a default LightGBM gains from the daily weather, 14.55 to 14.19, a regularised one loses, 14.04 to 14.76). A location-year's mean yield varies around its location's mean by 9.5 bu/acre (SD over the 1,117 location-years), and knowing each test environment's mean would leave 7.3-8.2: most of the error is the new season's level at a location. Measured with scratch scripts on the shipped windows (run of 2026-11-09), untuned, one seed.
- Weather: shipped as published, one column per variable and day (`ADNI_d001` is 1 April, `..._d214` is 31 October): average and maximum direct normal irradiance (ADNI, MDNI), average hourly precipitation in inches (AP; on a 0.01 in/h grid, so a day with less than about 0.12 inch reads 0, and 77.6% of the days do), average relative humidity in % (ARH), and maximum, minimum and average surface temperature in degrees Fahrenheit (MaxSur, MinSur, AvgSur; "surface temperature" as the source names it, which runs hotter than 2 m air temperature: 303 location-days above 110 F, some in Minnesota and North Dakota). The series is the same for every record of a location-year (1,040 distinct series for 1,117 location-years; locations near one grid point share one). The paper averaged it to weeks (30 time steps) and Rafi et al. (2026, README of github.com/itsMustafamr/Yield) to the season's mean and SD; both are model choices, so the daily values stay.
- Genotype: `genotype` is the release's anonymized line id (1 to 5,839, no names), kept as a category: a breeder knows which line a plot is, and 44-52% of a test year's records are of lines tested in an earlier year (LEAK-34: their earlier yields are known history). `genotype_cluster` is the challenge's K-means cluster (20 clusters) of a pedigree correlation matrix over all 5,839 lines, joined by id.
- Protocol (LEAK-9, an evaluation leak): a method may use only the rows of a window's train indices (with their labels) and of its test indices (without labels); rows outside both, the later seasons included, are never read, also not to build features such as whether a line is entered again later. Lines entered again in a later season are the ones breeders advanced: their rows sit 1.2 to 1.8 bu/acre above their location-year's mean, the others 0.7 to 1.3 below. A flag of later presence read from the whole table lowers RMSE by 0.07 to 0.17 (about 1%; nothing in the 2015 window, which has no later season) and raises the mean correlation within location-years by 0.02 to 0.05.
- Potential leak, kept on purpose: the pedigree clusters were fit once over all 5,839 lines, the lines of later years included. The clustering uses parentage only, never yields, and a breeder knows a new line's parents, so only the cluster boundaries carry anything of the later lines (LEAK-30, weak).
- Maturity group: the maturity group of the test the record comes from, a number: the integer part of the relative maturity the trials are organised by; -1 is maturity group 00, the earliest (Minnesota, North Dakota, Ontario, Quebec, Manitoba, and 64 records of two Arkansas locations in 2003-2004). 215 lines (11.7% of the records) appear in two adjacent groups, a line entered in two tests. Kept as a number, not an ordered category (CLEAN-14): the groups are equal steps of relative maturity, 00 one step below 0, so a value between two groups means something.
- State and location: `state` is the two- or three-letter code of the US state or Canadian province (quotes stripped), `location` the release's anonymized location id (159 ids, one state each, where the paper and the challenge count 150 locations), both categories.
- Duplicates: 214 records (0.23%, in 172 groups) are exact copies of another, the yield included, and are dropped (LEAK-19): the same line, maturity group, location and year with the same yield to 0.1 bu/acre, most likely one report row converted twice; about 45 such ties would be expected by chance among the 3,618 groups of records that share every feature. Those groups (7,586 rows after the drop: one line entered twice at one location in one year, most likely in two tests of the same maturity group) keep their different yields: they are separate entries. Every copy lies within one year, so none crosses a split.
- Anomaly: `AvgSur_d213` (30 October) equals the mean of days 212 and 214 in every row: the authors filled a missing value of that day from its neighbours (`Data_ts_214_days.py`: "Index(873) of Avg. Surface Temp is NA"). In 13,797 shipped records (14.9%; 178 of the 1,117 location-years; 13,843 of the 93,028 released records) the fill lies outside that day's minimum and maximum (`MinSur_d213`, `MaxSur_d213`), by up to 11.9 F, which an average cannot; those cells are set to missing (CLEAN-11), the others kept as released. Days with zero direct normal irradiance (2.2% of the days, in runs of at most 5) are kept as overcast days.
- Anomaly: yields run from 0.4 to 112.4 bu/acre; the 45 records below 5 bu/acre are kept as reported (crop failures are real outcomes of a trial).

## Splits

Expanding-window temporal splits: 7 test window(s) of 1 time value, starting at 2015, 2014, 2013, 2012, 2011, 2010, 2009, newest first; train is all earlier data. The test windows by `year`, as listed: 2015 (6,359 test, 86,455 train rows); 2014 (5,730 test, 80,725 train rows); 2013 (6,200 test, 74,525 train rows); 2012 (6,939 test, 67,586 train rows); 2011 (6,396 test, 61,190 train rows); 2010 (6,820 test, 54,370 train rows); 2009 (7,303 test, 47,067 train rows).

Expanding-window temporal splits by year: 7 test windows of one season each (2015 back to 2009), each trained on every earlier season (2003 up to the year before), newest first; the training sides hold 50.7% to 93.1% of the records. The windows roll back while training keeps at least half of the records (the 2008 window would train on 41.2%), against the 9 folds an IID task of this size would get; the cutoffs are explicit since the library's share for a unique time value counts seasons, not records. A held-out season is a set of environments no model has seen: its weather, its locations' conditions that year, and about half of its lines (44-52% of a test season's records are of lines tested in an earlier season). The challenge's random split put every test location-year and line in training, where the same LightGBM scores RMSE 7.13 against 14.31 on held-out seasons, the weather then naming the environment. A split grouped by location-year scores 12.35-12.52 for LightGBM, about 1 bu/acre better than held-out seasons for every model tried, because the later seasons (the yield trend) and the same season's other locations are then in training, which a new season does not have; so it was not chosen. No gap: a season's yields are published in the annual UST report before the next season is harvested, and the time unit is the season.

7 repeat(s) x 1 fold(s) with seed 4267; train 47,067 to 86,455 rows, test 5,730 to 7,303 rows. Prediction horizon: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 86455 | 6359 | 2003 | 2014 | 2015 | 2015 |
| 1 | 0 | 80725 | 5730 | 2003 | 2013 | 2014 | 2014 |
| 2 | 0 | 74525 | 6200 | 2003 | 2012 | 2013 | 2013 |
| 3 | 0 | 67586 | 6939 | 2003 | 2011 | 2012 | 2012 |
| 4 | 0 | 61190 | 6396 | 2003 | 2010 | 2011 | 2011 |
| 5 | 0 | 54370 | 6820 | 2003 | 2009 | 2010 | 2010 |
| 6 | 0 | 47067 | 7303 | 2003 | 2008 | 2009 | 2009 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows uniform_soybean_tests_yield`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2015 - 2015 | 6359 | 0.931 | mean 56.66, median 57.2, p10 36.28, p90 75.82 | mean 50.29, median 50.2, p10 29.8, p90 70.7 | 4.059 | MaxSur_d033 (4.06), MDNI_d202 (4.03), MinSur_d181 (3.87) |  | 0.5281 |
| 1 | 2014 - 2014 | 5730 | 0.87 | mean 56.5, median 55.9, p10 37.5, p90 75.5 | mean 49.71, median 49.7, p10 29.5, p90 69.9 | 6.505 | AvgSur_d108 (6.50), MinSur_d108 (5.73), AvgSur_d109 (5.56) |  | 0.5047 |
| 2 | 2013 - 2013 | 6200 | 0.803 | mean 56.32, median 57.2, p10 35.4, p90 74.8 | mean 49.02, median 48.8, p10 28.5, p90 69.4 | 5.726 | MaxSur_d138 (5.73), ARH_d017 (5.58), ARH_d214 (5.50) | 1: AP_d186 | 0.5563 |
| 3 | 2012 - 2012 | 6939 | 0.728 | mean 52.1, median 52, p10 30.7, p90 73.22 | mean 48.83, median 48.7, p10 28.4, p90 69.1 | 6.22 | MDNI_d040 (6.22), ADNI_d040 (5.46), AvgSur_d191 (4.94) | 1: AP_d186 | 0.5416 |
| 4 | 2011 - 2011 | 6396 | 0.659 | mean 52.13, median 52.7, p10 27.95, p90 72.9 | mean 48.6, median 48.5, p10 28.8, p90 68.3 | 4.243 | AvgSur_d204 (4.24), MaxSur_d213 (4.06), MinSur_d204 (4.01) | 2: AP_d136, AP_d186 | 0.4941 |
| 5 | 2010 - 2010 | 6820 | 0.586 | mean 50.07, median 50.1, p10 29.9, p90 69.4 | mean 48.48, median 48.4, p10 28.8, p90 68.7 | 4.953 | MaxSur_d187 (4.95), MDNI_d004 (4.68), MinSur_d039 (4.61) | 2: AP_d136, AP_d186 | 0.484 |
| 6 | 2009 - 2009 | 7303 | 0.507 | mean 54.67, median 55.2, p10 34.8, p90 74 | mean 47.45, median 47.4, p10 28, p90 67 | 7.42 | ARH_d213 (7.42), ADNI_d213 (7.18), ARH_d212 (6.28) | 5: AP_d015, AP_d136, AP_d170, ... | 0.5318 |

## Decisions

### 1. Held-out seasons instead of the challenge's random split

The challenge split at random, so every test location-year and line was in training and the weather only had to name the environment. A held-out season is new weather at the locations, with about half of its records from lines tested before.

| test season | test records | train share of records | records of lines tested earlier | records at locations seen earlier | location-years |
|---|---|---|---|---|---|
| 2009 | 7303 | 0.507 | 0.468 | 0.99 | 88 |
| 2010 | 6820 | 0.586 | 0.516 | 0.985 | 86 |
| 2011 | 6396 | 0.659 | 0.506 | 0.947 | 87 |
| 2012 | 6939 | 0.728 | 0.458 | 0.989 | 85 |
| 2013 | 6200 | 0.803 | 0.444 | 0.968 | 81 |
| 2014 | 5730 | 0.87 | 0.495 | 0.974 | 74 |
| 2015 | 6359 | 0.931 | 0.472 | 0.963 | 78 |

### 2. Exact copies dropped, records that share every feature kept

Copies with the same yield to 0.1 bu/acre are most likely one report row converted twice; records with the same features and different yields are separate plots (two tests at one location).

| records | count |
|---|---|
| records released with a yield | 93028 |
| exact copies dropped (yield included) | 214 |
| records shipped | 92814 |
| raw records sharing every feature with another | 7932 |
| shipped records sharing every feature with another (different yields kept) | 7586 |

## Bundle checks

0 error(s), 1 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **warning** `splits_dimensions_off_protocol`: 7 test window(s) with their own training side, against the 9 splits an IID split of 92,814 scored units would get (SPLIT-33). (hint: SPLIT-15 aims at that count and accepts fewer: the splits comment names the target, the count reached and what stops more windows (the use case's horizon or gap, the training floor, the least test window); then accept this warning with it.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 139,685,070 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `splits_feature_rare_rate_shift`: 4 feature(s) mostly one value whose other values become much rarer or more common in a test window: `AP_d186` (r2f0 8.66% of the train rows other than 0.0, 47.50% of the test rows); `AP_d136` (r4f0 9.86% of the train rows other than 0.0, 31.44% of the test rows); `AP_d015` (r6f0 8.88% of the train rows other than 0.0, 19.22% of the test rows); `AP_d213` (r6f0 8.26% of the train rows other than 0.0, 63.55% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)
- **info** `meta_time_horizon_unit`: `time_horizon_unit='years'` implies calendar time, but `time_on='year'` has dtype int64, so the horizon cannot be cross-checked. (hint: Declare what one step of the time column counts, `Temporal(..., time_unit=...)`, so the horizon can be cross-checked.)

## Data checks

### Feature summary

<details>
<summary>Show the table (1,505 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| genotype | category | 0 | 0 | 5838 | g0636, g2615, g3798, g5135, g3498, g2619, g2470, g2469, g4020, g1034 |
| state | category | 0 | 0 | 28 | NE, KS, IN, IL, MO, MN, AR, ONT, IA, SD |
| location | category | 0 | 0 | 159 | loc154, loc148, loc139, loc110, loc064, loc040, loc109, loc063, loc151, loc067 |
| genotype_cluster | category | 0 | 0 | 20 | c06, c09, c12, c00, c11, c18, c03, c10, c04, c15 |
| AvgSur_d213 | float64 | 13797 | 14.87 | 821 | 52.535, 53.855, 49.76, 59.315, 56.165, 44.095, 52.22, 48.595, 49.9, 60.185 |
| maturity_group | float64 | 0 | 0 | 10 | 4.0, 2.0, 3.0, 5.0, 1.0, 0.0, 6.0, 7.0, 8.0, -1.0 |
| ADNI_d001 | float64 | 0 | 0 | 907 | 0.0, 0.46, 329.71, 324.21, 0.04, 0.17, 1.04, 1.08, 0.38, 329.5 |
| ADNI_d002 | float64 | 0 | 0 | 897 | 0.0, 0.08, 0.25, 0.13, 351.33, 311.71, 11.0, 339.42, 357.92, 324.25 |
| ADNI_d003 | float64 | 0 | 0 | 880 | 0.0, 0.13, 336.63, 0.29, 0.21, 3.79, 0.04, 0.25, 4.08, 377.58 |
| ADNI_d004 | float64 | 0 | 0 | 890 | 0.0, 0.17, 0.04, 0.33, 348.25, 311.88, 2.5, 0.08, 214.25, 319.04 |
| ADNI_d005 | float64 | 0 | 0 | 926 | 0.0, 346.71, 355.63, 0.08, 358.17, 150.17, 319.04, 96.04, 161.63, 9.63 |
| ADNI_d006 | float64 | 0 | 0 | 909 | 0.0, 0.17, 0.04, 0.25, 346.88, 0.67, 1.38, 3.29, 337.63, 7.29 |
| ADNI_d007 | float64 | 0 | 0 | 894 | 0.0, 0.13, 0.04, 2.29, 0.21, 325.42, 29.38, 381.04, 303.46, 1.42 |
| ADNI_d008 | float64 | 0 | 0 | 922 | 0.0, 0.08, 375.04, 0.13, 0.21, 0.5, 261.92, 1.54, 353.5, 163.58 |
| ADNI_d009 | float64 | 0 | 0 | 930 | 0.0, 0.04, 0.08, 359.5, 198.67, 364.96, 345.13, 0.54, 345.17, 115.0 |
| ADNI_d010 | float64 | 0 | 0 | 901 | 0.0, 353.88, 308.71, 53.63, 357.33, 0.25, 0.04, 386.25, 279.67, 348.67 |
| ADNI_d011 | float64 | 0 | 0 | 888 | 0.0, 0.04, 0.25, 0.21, 0.63, 362.13, 0.08, 146.5, 0.67, 356.58 |
| ADNI_d012 | float64 | 0 | 0 | 894 | 0.0, 0.25, 0.21, 0.04, 0.29, 0.67, 357.21, 352.67, 312.54, 340.33 |
| ADNI_d013 | float64 | 0 | 0 | 890 | 0.0, 0.13, 0.29, 0.08, 0.17, 108.58, 0.04, 336.33, 0.96, 0.21 |
| ADNI_d014 | float64 | 0 | 0 | 906 | 0.0, 0.21, 0.17, 363.13, 0.25, 0.04, 367.79, 370.58, 369.5, 342.25 |
| ADNI_d015 | float64 | 0 | 0 | 908 | 0.0, 334.58, 0.29, 379.83, 329.13, 317.0, 374.21, 380.13, 141.29, 357.0 |
| ADNI_d016 | float64 | 0 | 0 | 904 | 0.0, 332.13, 237.83, 359.08, 363.92, 3.38, 368.88, 360.75, 318.96, 381.58 |
| ADNI_d017 | float64 | 0 | 0 | 949 | 0.0, 337.63, 225.38, 0.13, 339.83, 276.08, 337.29, 290.21, 139.5, 257.83 |
| ADNI_d018 | float64 | 0 | 0 | 918 | 0.0, 358.29, 344.58, 348.38, 351.33, 0.04, 7.29, 60.58, 224.13, 39.83 |
| ADNI_d019 | float64 | 0 | 0 | 912 | 0.0, 0.29, 0.08, 0.38, 20.13, 355.33, 0.21, 4.63, 28.58, 6.08 |
| ADNI_d020 | float64 | 0 | 0 | 926 | 0.0, 9.04, 2.08, 348.67, 98.96, 74.5, 271.71, 351.46, 348.54, 114.17 |
| ADNI_d021 | float64 | 0 | 0 | 944 | 0.0, 357.63, 226.17, 353.08, 328.17, 351.96, 351.75, 235.38, 342.5, 369.17 |
| ADNI_d022 | float64 | 0 | 0 | 921 | 0.0, 0.13, 340.08, 0.17, 12.33, 6.54, 368.54, 370.54, 340.33, 368.58 |
| ADNI_d023 | float64 | 0 | 0 | 944 | 0.0, 353.79, 104.67, 111.25, 387.0, 367.33, 340.58, 146.08, 88.5, 4.13 |
| ADNI_d024 | float64 | 0 | 0 | 914 | 0.0, 0.04, 0.25, 322.38, 0.38, 107.42, 0.17, 388.17, 33.46, 0.58 |
| ADNI_d025 | float64 | 0 | 0 | 899 | 0.0, 0.04, 0.25, 0.21, 257.75, 291.63, 25.83, 1.5, 197.13, 144.42 |
| ADNI_d026 | float64 | 0 | 0 | 944 | 0.0, 374.25, 0.5, 183.67, 142.04, 241.25, 252.67, 370.0, 317.13, 140.5 |
| ADNI_d027 | float64 | 0 | 0 | 953 | 0.0, 0.04, 296.79, 268.96, 344.54, 0.17, 369.58, 214.21, 78.88, 46.13 |
| ADNI_d028 | float64 | 0 | 0 | 917 | 0.0, 0.25, 0.13, 357.92, 0.04, 376.67, 345.83, 9.71, 0.67, 86.96 |
| ADNI_d029 | float64 | 0 | 0 | 913 | 0.0, 0.04, 354.29, 0.17, 0.08, 333.83, 10.38, 350.38, 0.5, 0.29 |
| ADNI_d030 | float64 | 0 | 0 | 907 | 0.0, 15.96, 66.38, 334.46, 0.08, 339.96, 246.54, 0.04, 343.71, 348.29 |
| ADNI_d031 | float64 | 0 | 0 | 924 | 0.0, 0.04, 0.25, 0.29, 0.46, 0.21, 363.08, 302.58, 21.63, 13.25 |
| ADNI_d032 | float64 | 0 | 0 | 934 | 0.0, 0.08, 0.25, 2.25, 358.92, 65.75, 0.58, 16.21, 318.54, 55.88 |
| ADNI_d033 | float64 | 0 | 0 | 948 | 0.0, 1.04, 274.79, 223.04, 113.92, 274.83, 368.83, 356.0, 351.83, 337.04 |
| ADNI_d034 | float64 | 0 | 0 | 924 | 0.0, 357.75, 1.96, 350.54, 95.75, 374.75, 279.38, 353.25, 0.38, 359.54 |
| ADNI_d035 | float64 | 0 | 0 | 933 | 0.0, 392.75, 0.25, 373.29, 364.0, 0.08, 336.88, 148.96, 76.29, 297.58 |
| ADNI_d036 | float64 | 0 | 0 | 952 | 0.0, 1.54, 361.92, 349.25, 205.54, 345.92, 341.83, 354.46, 273.21, 296.79 |
| ADNI_d037 | float64 | 0 | 0 | 962 | 0.0, 205.25, 355.08, 332.21, 327.58, 357.58, 364.92, 355.92, 304.67, 32.75 |
| ADNI_d038 | float64 | 0 | 0 | 955 | 0.0, 66.17, 178.88, 269.58, 336.71, 333.54, 1.25, 371.71, 0.08, 87.38 |
| ADNI_d039 | float64 | 0 | 0 | 983 | 95.71, 365.54, 0.29, 388.33, 54.46, 324.08, 328.33, 0.33, 0.58, 13.38 |
| ADNI_d040 | float64 | 0 | 0 | 964 | 0.0, 269.83, 353.88, 260.58, 10.13, 382.83, 271.17, 180.71, 344.67, 339.46 |
| ADNI_d041 | float64 | 0 | 0 | 935 | 0.0, 0.63, 368.79, 0.33, 0.25, 222.92, 326.29, 5.04, 249.46, 65.67 |
| ADNI_d042 | float64 | 0 | 0 | 921 | 0.0, 0.04, 0.17, 269.92, 391.13, 380.58, 335.25, 230.58, 3.71, 19.67 |
| ADNI_d043 | float64 | 0 | 0 | 920 | 0.0, 304.88, 0.13, 0.54, 0.79, 159.83, 341.0, 0.08, 230.0, 391.04 |
| ADNI_d044 | float64 | 0 | 0 | 919 | 0.0, 0.04, 5.17, 12.54, 0.83, 149.33, 363.04, 0.5, 6.29, 0.08 |
| ADNI_d045 | float64 | 0 | 0 | 941 | 0.0, 411.88, 307.13, 387.67, 109.42, 1.04, 18.88, 303.17, 0.17, 296.67 |
| ADNI_d046 | float64 | 0 | 0 | 974 | 0.0, 383.42, 124.96, 0.17, 53.13, 376.08, 0.54, 304.58, 378.96, 132.25 |
| ADNI_d047 | float64 | 0 | 0 | 953 | 0.0, 401.17, 387.71, 360.25, 354.88, 0.08, 385.46, 0.21, 360.08, 146.71 |
| ADNI_d048 | float64 | 0 | 0 | 933 | 0.0, 395.17, 103.58, 370.67, 361.17, 123.79, 0.42, 385.33, 390.33, 404.75 |
| ADNI_d049 | float64 | 0 | 0 | 961 | 357.71, 278.63, 397.08, 0.0, 261.54, 389.04, 377.92, 396.29, 350.29, 208.79 |
| ADNI_d050 | float64 | 0 | 0 | 946 | 0.0, 359.13, 0.04, 229.08, 214.71, 396.17, 330.38, 137.63, 348.17, 142.92 |
| ADNI_d051 | float64 | 0 | 0 | 969 | 0.0, 360.21, 371.67, 384.21, 152.25, 267.54, 391.33, 376.29, 339.21, 377.17 |
| ADNI_d052 | float64 | 0 | 0 | 959 | 0.0, 359.0, 343.0, 367.54, 245.42, 356.0, 125.92, 311.04, 242.33, 393.63 |
| ADNI_d053 | float64 | 0 | 0 | 955 | 0.0, 48.71, 375.54, 357.5, 197.33, 343.21, 356.63, 342.79, 288.79, 256.13 |
| ADNI_d054 | float64 | 0 | 0 | 961 | 0.0, 375.5, 220.83, 405.25, 170.63, 315.83, 341.33, 399.75, 350.96, 373.0 |

(1,445 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.066 | -1.336 | 254.613 | 0.136 | log | 914226 | 1.20124e+09 | exponential |

### Numeric features

<details>
<summary>Show the table (1,501 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| maturity_group | 92814 | 3.27723 | 2.17208 | -1 | 8 |
| year | 92814 | 2008.71 | 3.64817 | 2003 | 2015 |
| ADNI_d001 | 92814 | 204.009 | 133.199 | 0 | 380.38 |
| ADNI_d002 | 92814 | 210.211 | 132.48 | 0 | 381.67 |
| ADNI_d003 | 92814 | 194.159 | 136.587 | 0 | 385.67 |
| ADNI_d004 | 92814 | 214.545 | 140.269 | 0 | 381.75 |
| ADNI_d005 | 92814 | 222.222 | 131.24 | 0 | 389.38 |
| ADNI_d006 | 92814 | 185.969 | 135.843 | 0 | 394 |
| ADNI_d007 | 92814 | 172.24 | 139.286 | 0 | 391.75 |
| ADNI_d008 | 92814 | 196.387 | 140.434 | 0 | 399.54 |
| ADNI_d009 | 92814 | 219.505 | 134.171 | 0 | 401.54 |
| ADNI_d010 | 92814 | 209.869 | 140.413 | 0 | 401.21 |
| ADNI_d011 | 92814 | 205.467 | 142.053 | 0 | 400.96 |
| ADNI_d012 | 92814 | 207.528 | 141.149 | 0 | 400.33 |
| ADNI_d013 | 92814 | 205.441 | 143.512 | 0 | 402.42 |
| ADNI_d014 | 92814 | 224.716 | 142.751 | 0 | 395.79 |
| ADNI_d015 | 92814 | 240.857 | 136.358 | 0 | 405.96 |
| ADNI_d016 | 92814 | 227.656 | 135.772 | 0 | 400.08 |
| ADNI_d017 | 92814 | 230.047 | 133.795 | 0 | 409.33 |
| ADNI_d018 | 92814 | 202.942 | 137.818 | 0 | 407.88 |
| ADNI_d019 | 92814 | 178.665 | 138.896 | 0 | 407.88 |
| ADNI_d020 | 92814 | 200.623 | 132.047 | 0 | 411.92 |
| ADNI_d021 | 92814 | 214.21 | 132.319 | 0 | 421 |
| ADNI_d022 | 92814 | 223.66 | 142.065 | 0 | 427.29 |
| ADNI_d023 | 92814 | 230.592 | 136.481 | 0 | 435.96 |
| ADNI_d024 | 92814 | 192.024 | 140.814 | 0 | 424.88 |
| ADNI_d025 | 92814 | 180.974 | 137.333 | 0 | 433.63 |
| ADNI_d026 | 92814 | 205.345 | 135.645 | 0 | 432.88 |
| ADNI_d027 | 92814 | 219.038 | 134.698 | 0 | 423.21 |
| ADNI_d028 | 92814 | 227.468 | 143.426 | 0 | 428.58 |
| ADNI_d029 | 92814 | 222.857 | 144.027 | 0 | 428.21 |
| ADNI_d030 | 92814 | 203.81 | 141.825 | 0 | 430.71 |
| ADNI_d031 | 92814 | 177.158 | 132.844 | 0 | 425.75 |
| ADNI_d032 | 92814 | 214.414 | 136.757 | 0 | 427.92 |
| ADNI_d033 | 92814 | 245.818 | 133.725 | 0 | 436.58 |
| ADNI_d034 | 92814 | 232.762 | 136.555 | 0 | 430.42 |
| ADNI_d035 | 92814 | 224.763 | 135.135 | 0 | 417.88 |
| ADNI_d036 | 92814 | 227.954 | 132.647 | 0 | 424.38 |
| ADNI_d037 | 92814 | 235.945 | 125.07 | 0 | 437.29 |
| ADNI_d038 | 92814 | 218.877 | 124.509 | 0 | 435.79 |
| ADNI_d039 | 92814 | 223.867 | 126.274 | 0 | 435.42 |
| ADNI_d040 | 92814 | 206.25 | 131.323 | 0 | 434.58 |
| ADNI_d041 | 92814 | 212.031 | 139.713 | 0 | 442.08 |
| ADNI_d042 | 92814 | 226.014 | 145.071 | 0 | 449.92 |
| ADNI_d043 | 92814 | 208.278 | 139.448 | 0 | 432.83 |
| ADNI_d044 | 92814 | 199.028 | 147.514 | 0 | 439.75 |
| ADNI_d045 | 92814 | 198.32 | 130.002 | 0 | 427.17 |
| ADNI_d046 | 92814 | 219.716 | 133.227 | 0 | 451.38 |
| ADNI_d047 | 92814 | 242.203 | 137.117 | 0 | 433.75 |
| ADNI_d048 | 92814 | 250.831 | 134.432 | 0 | 431.54 |
| ADNI_d049 | 92814 | 240.56 | 132.74 | 0 | 423.08 |
| ADNI_d050 | 92814 | 237.973 | 137.331 | 0 | 456.5 |
| ADNI_d051 | 92814 | 251.464 | 126.699 | 0 | 460.71 |
| ADNI_d052 | 92814 | 247.238 | 130.183 | 0 | 431.38 |
| ADNI_d053 | 92814 | 237.481 | 132.34 | 0 | 454.88 |
| ADNI_d054 | 92814 | 228.407 | 130.917 | 0 | 432.83 |
| ADNI_d055 | 92814 | 233.66 | 132.572 | 0 | 442.71 |
| ADNI_d056 | 92814 | 222.507 | 132.406 | 0 | 449.29 |
| ADNI_d057 | 92814 | 227.787 | 127.804 | 0 | 429.04 |
| ADNI_d058 | 92814 | 240.912 | 126.338 | 0 | 433.96 |

(1,441 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (20 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| genotype | 1 | g0636 | 645 | 0.69 |
| genotype | 2 | g2615 | 559 | 0.6 |
| genotype | 3 | g3798 | 528 | 0.57 |
| genotype | 4 | g5135 | 419 | 0.45 |
| genotype | 5 | g3498 | 382 | 0.41 |
| genotype_cluster | 1 | c06 | 14347 | 15.46 |
| genotype_cluster | 2 | c09 | 9109 | 9.81 |
| genotype_cluster | 3 | c12 | 8098 | 8.72 |
| genotype_cluster | 4 | c00 | 6049 | 6.52 |
| genotype_cluster | 5 | c11 | 6023 | 6.49 |
| location | 1 | loc154 | 3752 | 4.04 |
| location | 2 | loc148 | 2934 | 3.16 |
| location | 3 | loc139 | 2226 | 2.4 |
| location | 4 | loc110 | 2170 | 2.34 |
| location | 5 | loc064 | 2076 | 2.24 |
| state | 1 | NE | 9211 | 9.92 |
| state | 2 | KS | 5754 | 6.2 |
| state | 3 | IN | 5707 | 6.15 |
| state | 4 | IL | 5576 | 6.01 |
| state | 5 | MO | 5382 | 5.8 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
