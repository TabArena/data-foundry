---
report_format: data-foundry-report-v2
unique_name: california_house_prices_2020
container_format: 2
checksum: v2:08afd671a3f70a4f67a747cd82fd74295284ec81d0122e5f7f1d6278f5da3416
build:
  uuid: 01a2727d-e3dc-7d3a-a92a-7b1d9343f3e7
  checksum: v2:08afd671a3f70a4f67a747cd82fd74295284ec81d0122e5f7f1d6278f5da3416
  built_at: '2026-12-14T02:59:46+00:00'
  path: california_house_prices_2020/01a2727d-e3dc-7d3a-a92a-7b1d9343f3e7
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
  n_rows: 38986
  n_features: 40
  dtypes:
    category: 1
    datetime64[ns]: 3
    float64: 18
    int64: 1
    string: 19
  n_test_dataset_rows: null
task:
  target: Sold Price
  problem_type: regression
  metric: rmsle
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: time_index
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 2165
  time_horizon_unit: steps
  time_gap: null
  time_gap_unit: null
  reason: 'Nine test windows in sale order, each a ninth of the newest half of the
    sales (2,165 rows), each trained on all earlier sales (Andrej, 2026-11-19): 50.0%,
    55.6%, 61.1%, 66.7%, 72.2%, 77.8%, 83.3%, 88.9% and 94.4% of the 38,986 rows,
    so no window trains on less than half of the data (SPLIT-14). We simulate deploying
    a model at one point in the sale order for the next stretch of sales. As the time_index
    gives the order but no dates, the windows are counts of sales, not calendar periods;
    2,165 sales span about two to three weeks of listings. The use case (a price estimate
    at listing) sets no window length and no source gives a refit cadence, so the
    windows follow the nine an IID split of this size would get; until 2026-11-19
    three windows of a sixth of the sales (6,497 rows) shipped, and before 2026-10-21
    quarters, whose oldest trained on 25% of the rows.

    The windows are cut in sale order, the time the label arrives, while a home is
    predicted at its listing: a test

    home listed before its window began meets training sales that closed after its
    listing (97-100% of each

    window''s test homes listed before the latest training listing, 2026-11-19; on
    the sixths a gap of a third or a

    whole window at equal training size changed the RMSLE by -0.001 to +0.005, in
    no consistent direction,

    2026-11-11). A home enters the data only once sold, so a cut on the listing date
    would make the newest listings

    the fast sellers.'
  n_train:
    min: 19501
    max: 36821
  n_test:
    min: 2165
    max: 2165
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted: {}
decisions: []
---

# california_house_prices_2020

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `Sold Price`, scored with `rmsle` on temporal splits by `time_index`. 38,986 rows and 40 features. Source: Kaggle (2021).

Built as `01a2727d-e3dc-7d3a-a92a-7b1d9343f3e7` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What price will a California home sell for, given its listing?

**Use case.** For example, when a home is listed, a buyer, an agent or a valuation website estimates the price it will sell for, to set or judge an offer.

**One row.** One sale of a home in California around 2020, as scraped from Zillow; Arizona homes, second copies of one sale, one price booked on several homes and homes whose listing predates their last sale are dropped.

**Predicted.** The sale price in US dollars, on a log scale.

**Known at prediction time.** The listing (list price, listing date, description), the home's facts (type, year built, size, lot, rooms, heating, cooling, parking, appliances), its previous sale, tax assessment, address, region, and nearby schools with ratings and distances. The sale order (`time_index`) orders the split but is no model input.

**What the test data stands for.** Nine test sets of 2,165 sales each in sale order (the newest half of the sales), with all earlier sales for training (50% to 94% of the sales). The order comes from the Kaggle row ID, as the data has no sale dates.

**Our changes to the source.** We drop 5,413 listings whose description states the sold price, one written after the sale ("closed escrow"), 2,480 whose listing describes an earlier sale, 111 second copies of a sale scraped twice (57 under one address, 54 under another spelling), and 14 sales that carry one price booked on several homes, and order and split the sales by the Kaggle ID, which follows the sale order.

> **Use case fit: approximate (a stand-in with a known gap).** The time axis is the order of the Kaggle IDs, checked on Redfin for some homes rather than given, and each test set is a count of sales rather than a calendar period. The listing facts are known before the sale.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/california_house_prices_2020.md`](../../../../curation/records/california_house_prices_2020.md)
- The original source: <https://www.kaggle.com/competitions/california-house-prices/data?select=train.csv>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/california_house_prices_2020/`. To get them:

```text
We utilize the train.csv from the Kaggle competition. We use the following commands to download and organize the data:

kaggle competitions download -c california-house-prices -f train.csv && unzip train.csv.zip train.csv && rm train.csv.zip
mkdir -p local-data-warehouse/california_house_prices_2020 && mv train.csv local-data-warehouse/california_house_prices_2020
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/california_house_prices_2020   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/california_house_prices_2020   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Kaggle: https://www.kaggle.com/competitions/california-house-prices/data?select=train.csv |
| year | 2021 |
| domain | business & marketing |
| license | Custom Kaggle Competition Rules |
| data_tags | Non-IID, Temporal, Spatial |
| reference | d2lcourse2021california_house_prices |
| rows x columns | 38,986 x 42 |
| task.target | Sold Price |
| task.problem_type | regression |
| task.metric | rmsle |
| task.split_regime | temporal_non_iid |
| task.time_on | time_index |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `rmsle` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSLE (root mean squared logarithmic error) |
| reference | https://www.kaggle.com/competitions/california-house-prices (Evaluation; Kaggle API, per the record's 2026-10-21 assessment) |
| definition | RMSLE on the raw Sold Price, computed after the inverse of the shipped log1p(Sold Price) |
| target scale | ships on the `log1p` scale for modelling; scored on the original scale after the inverse of `log1p` |

<details>
<summary>Feature types: 1 categorical, 19 string, 3 datetime</summary>

- categorical (1): `Zip Region`
- string (19): `Summary`, `Type`, `Heating`, `Cooling`, `Parking`, `Region`, `Elementary School`, `Middle School`, `High School`, `Flooring`, `Heating features`, `Cooling features`, `Appliances included`, `Laundry features`, `Parking features`, `City`, `Address`, `Zip`, `Bedrooms_description`
- datetime (3): `Year built`, `Listed On (%Y-%m-%d)`, `Last Sold On (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{d2lcourse2021california_house_prices,
  author       = {d2lcourse},
  title        = {California House Prices},
  year         = {2021},
  howpublished = {\url{https://kaggle.com/competitions/california-house-prices}},
  note         = {Kaggle}
}
```

</details>

## Sample rows

The first 5 of 38,986 rows of the final frame (the oldest rows: the frame is sorted by `time_index`); 12 of 42 columns, the target first. Cells are cut at 40 characters.

| Sold Price | time_index | Address | Summary | Type | Year built | Heating | Cooling | Parking | Lot | Bedrooms | Bathrooms |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 13.1323 | 0 | 1727 W 67th St | HURRY, HURRY.......Great house 3 bed an… | SingleFamily | 1926-01-01 00:00:00 | Combination | Wall/Window Unit(s), Evaporative Coolin… | Detached Carport, Garage | 4047 | 3 | 2 |
| 11.8494 | 1 | 28093 Pine Ave | 'THE PERFECT CABIN TO FLIP! Strawberry … | SingleFamily | 1958-01-01 00:00:00 | Forced air |  | 0 spaces | 9147 | 2 | 3 |
| 14.3893 | 2 | 10750 Braddock Dr | Rare 2-story Gated 5 bedroom Modern Med… | SingleFamily | 1947-01-01 00:00:00 | Central | Central Air | Detached Carport, Driveway, Garage - Tw… | nan | 5 | 3 |
| 13.9768 | 3 | 7415 O Donovan Rd | Beautiful 200 acre ranch land with seve… | VacantLand | NaT |  |  | 0 spaces | nan | nan | nan |
| 14.2786 | 4 | 1926 Mellon Ave | Two newly built modern farm houses in s… | Unknown | 1926-01-01 00:00:00 | Central | Central Air | Driveway, Garage | nan | nan | nan |

## Curation notes

We follow some common preprocessing steps from Kaggle and enhance features as much as possible.

We found out that the data was web scraped from a real-estate website and that the houses are ordered by the time they were sold such that a house with a higher ID was sold later. We confirmed this by looking at the history of various houses on redfin.com that we found in the dataset and checking their order in the ID with the time they were sold. Houses with a higher ID were sold later.

- We log scale the target variable (log1p); the metric is the competition's RMSLE on the price, computed after the inverse (`target_transform="log1p"`).
- We do not have the exact dates but we know a higher ID means a later sale. We name the ID column accordingly to "time_index" and use it to order and split the rows. The data agree: sorted by ID, the latest listing date per ID decile rises from 2020-03-02 to 2020-12-30. We split on this sale order, not on "Listed On": a house is listed before it is sold, so a listing-date split could train on a house that sells after the test period starts.
- `time_index` orders and splits the rows and is no model input (`Temporal(..., time_of="label")`): it arrives with the target (2026-11-12, Andrej). A home is predicted at its listing, and the sale's place in the sale order is the listing plus the time on market, known only once the home sells; the listing date (`Listed On`) stays a feature.
- The descriptions did contain the last sold price with a standard phrase such as "This home last sold for $X in January 2020. The Zestimate for this house is $Y The Rent Zestimate for this home is $Z/mo.". In these cases $X is identical to the target variable. Given such a drastic data leakage, we remove all rows (5413) that contain this phrase in the description to ensure they are not different in other ways too.
- The website is Zillow, not Redfin as first assumed (2026-11-11): 5,314 descriptions carry Zillow's generated text for off-market homes ("The Zestimate for this house is $Y"), some "Note: This property is not currently for sale or for rent on Zillow.", and the column names are Zillow's fact labels ("Total interior livable area", "Appliances included", "Laundry features"); Redfin appears only in agents' own words (6 descriptions). The Kaggle host does not name the website. The sale order was checked on redfin.com, which shows the same sale histories.
- The one description written after the sale (Andrej, 2026-11-10 and 2026-11-11; LEAK-10): we drop the sale whose description says "Property has closed escrow for $1,500,000". Twelve more descriptions give a dollar amount within 0.5% of the sold price that is not the list price, but they are asking prices a buyer reads at the listing (a price cut, "buy it now", a probate auction's minimum overbid) or loose bounds ("under $500K"), and stay: a price known before the sale is a feature, and dropping a row because its text is close to its own label selects rows by the label. "sold for" is no rule: its 39 other descriptions speak of neighbours, earlier sales or "sold for land value".
- Note, sometime descriptions are missing and we intend that models/pipelines need to be able to handle this.
- When investigating the "Lot" column we found many cases where the lot size (given in sq ft) is incorrect compared to the official lot size on the internet. The parser seems to have had an issue because the website often incorrectly showed the sq ft but gave the unit as acres. We found cases that were wrong by checking the acres size of the houses and anything with more than 2000 acres was investigated and subsequently corrected.
- We parsed the bedrooms with a proxy following Kaggle and added an additional column containing only the semi-free text descriptions of the bedrooms.
- We fix the parser errors for two cases for total interior livable area that were clear outliers based on the real data on redfin.
- Garage and total space were in most cases the same values parsed from different fields. We keep Garage space and add an 'Extra Space' column that is the difference between total and garage space as an additional feature. This results in some cases with negative extra space that are most likely parser errors. We set them to nan. Note, we observed that that garage space number is in many cases a parsing error and does not reflect the real garage count.
- The data has a lot of spatial features that are already semi-resolved to distances. This could be further enhanced using the address information. We leave it to the pipeline to handle this, if at all.
- The dataset contains many text-like many categorical that are also high-cardinality, so perfect string data.
- We drop all entries from the State of Arizona (AZ) as they are only a small fraction (n=431 after our preprocessing). The dataset is specified to be for California house prices.
- We treat ZIP codes as strings. But we add a new categorical features that puts zip code in to approximate relevant buckets of regions.
- We fixed one entry that had a negative value for garage space, likely due to a typo. This error still exists on the website.
- We drop the 2,480 homes (6.0%) whose last sale is on or after their listing date: the listing describes an earlier sale, and 125 of them give the price we predict as the last sale price. They were 5-6% of each test window but about half its squared error (LightGBM RMSE 0.196 with them, 0.140 without). Listings older than 6 months before the sale stay (Lennart, 2026-10-14).
- After all the above preprocessing, 63 homes appear more than once (same address, ZIP code and year built; 130 rows). 51 pairs give the same sold price a median 61 Kaggle IDs apart: one sale scraped twice, of which we keep the newest entry. The other 28 rows are sales at another price (a resale, or another unit at an address without a unit number) and stay, as an earlier sale is history under the temporal split (Lennart, 2026-10-21: "we want to keep real repeats, as houses can be sold several times"). A missing year built counts as a match where the living area agrees (Andrej, 2026-11-12): 6 more pairs share the address, ZIP code, sold price and living area while one copy lacks the year (four units of 555 Fulton St, San Francisco, 750 Van Ness Ave #706 and 242 Robles Way), and we keep the newest entry of each; the older Robles Way copy, a 2018 listing, would leave anyway as a listing that predates its last sale, so the final data loses 5 sales, each of which was scored twice (both copies in one test window).
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 3 scores with no words per level are
  numbers (`SCORES`): `Elementary School Score`, `Middle School Score`, `High School Score`.
- One sale scraped under two spellings of its address (Andrej, 2026-11-11): 54 pairs share the description (over 50 characters), sold price, ZIP code, living area and year built while the address is spelled two ways ("270 Hames Rd SPACE 34" and "SPC 34", "1922-1924 Warren St" and "1922 Warren St", "1754 Lebec Oaks Rd" and "1754 Lebec Rd"), within 600 Kaggle IDs; we keep the newest entry, as for a sale scraped twice under one spelling. Four groups more than 1,000 IDs apart stay: separate units of one development at one price (900 S Dwight Ave).
- One transaction booked on several homes (Andrej, 2026-11-11; USE-5, CLEAN-11): we drop the 14 sales that share one sold price with another address of the same street and ZIP code, each sold for more than 1.5 times its list price, such as eight condos of 321 and 327 S Elm Dr, Beverly Hills, each listed at $1.9-3.9M and each "sold" for $35.8M: a building's price, not a home's. Eight of them carried 36% of the newest window's squared error. The other sales far from their list price (271 under half or over twice it) stay, as nothing shows they are errors.

## Splits

Expanding-window temporal splits: 9 test window(s) of 2165 rows, walking back from the newest data, newest first; train is all earlier data. The test windows by `time_index`, as listed: 39207 to 41536 (2,165 test, 36,821 train rows); 36903 to 39206 (2,165 test, 34,656 train rows); 34599 to 36902 (2,165 test, 32,491 train rows); 32280 to 34598 (2,165 test, 30,326 train rows); 29980 to 32279 (2,165 test, 28,161 train rows); 27685 to 29979 (2,165 test, 25,996 train rows); 25390 to 27684 (2,165 test, 23,831 train rows); 23086 to 25389 (2,165 test, 21,666 train rows); 20801 to 23085 (2,165 test, 19,501 train rows).

Nine test windows in sale order, each a ninth of the newest half of the sales (2,165 rows), each trained on all earlier sales (Andrej, 2026-11-19): 50.0%, 55.6%, 61.1%, 66.7%, 72.2%, 77.8%, 83.3%, 88.9% and 94.4% of the 38,986 rows, so no window trains on less than half of the data (SPLIT-14). We simulate deploying a model at one point in the sale order for the next stretch of sales. As the time_index gives the order but no dates, the windows are counts of sales, not calendar periods; 2,165 sales span about two to three weeks of listings. The use case (a price estimate at listing) sets no window length and no source gives a refit cadence, so the windows follow the nine an IID split of this size would get; until 2026-11-19 three windows of a sixth of the sales (6,497 rows) shipped, and before 2026-10-21 quarters, whose oldest trained on 25% of the rows.
The windows are cut in sale order, the time the label arrives, while a home is predicted at its listing: a test
home listed before its window began meets training sales that closed after its listing (97-100% of each
window's test homes listed before the latest training listing, 2026-11-19; on the sixths a gap of a third or a
whole window at equal training size changed the RMSLE by -0.001 to +0.005, in no consistent direction,
2026-11-11). A home enters the data only once sold, so a cut on the listing date would make the newest listings
the fast sellers.

9 repeat(s) x 1 fold(s) with seed 4267; train 19,501 to 36,821 rows, test 2,165 rows. Prediction horizon: 2165 steps. The time column `time_index` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 36821 | 2165 | 0 | 39206 | 39207 | 41536 |
| 1 | 0 | 34656 | 2165 | 0 | 36902 | 36903 | 39206 |
| 2 | 0 | 32491 | 2165 | 0 | 34598 | 34599 | 36902 |
| 3 | 0 | 30326 | 2165 | 0 | 32279 | 32280 | 34598 |
| 4 | 0 | 28161 | 2165 | 0 | 29979 | 29980 | 32279 |
| 5 | 0 | 25996 | 2165 | 0 | 27684 | 27685 | 29979 |
| 6 | 0 | 23831 | 2165 | 0 | 25389 | 25390 | 27684 |
| 7 | 0 | 21666 | 2165 | 0 | 23085 | 23086 | 25389 |
| 8 | 0 | 19501 | 2165 | 0 | 20800 | 20801 | 23085 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows california_house_prices_2020`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 39207 - 41536 | 2165 | 0.944 | mean 13.56, median 13.53, p10 12.57, p90 14.54 | mean 13.81, median 13.84, p10 12.85, p90 14.7 | 0.397 | Zip Region (0.40), Listed Price (0.16), Annual tax amount (0.09) | 1: Extra Space | 0 |
| 1 | 36903 - 39206 | 2165 | 0.889 | mean 13.62, median 13.61, p10 12.64, p90 14.56 | mean 13.82, median 13.86, p10 12.9, p90 14.71 | 0.251 | Zip Region (0.25), Listed Price (0.09), Annual tax amount (0.07) | 1: Extra Space | 0 |
| 2 | 34599 - 36902 | 2165 | 0.833 | mean 13.68, median 13.7, p10 12.68, p90 14.57 | mean 13.83, median 13.86, p10 12.9, p90 14.72 | 0.161 | Zip Region (0.16), Listed Price (0.05), Tax assessed value (0.03) | 1: Extra Space | 0 |
| 3 | 32280 - 34598 | 2165 | 0.778 | mean 13.73, median 13.75, p10 12.73, p90 14.65 | mean 13.83, median 13.86, p10 12.91, p90 14.71 | 0.121 | Zip Region (0.12), Listed Price (0.03), Elementary School Distance (0.02) | 1: Extra Space | 0 |
| 4 | 29980 - 32279 | 2165 | 0.722 | mean 13.79, median 13.83, p10 12.77, p90 14.72 | mean 13.84, median 13.87, p10 12.93, p90 14.72 | 0.075 | Zip Region (0.08), Elementary School Distance (0.02), Annual tax amount (0.02) | 1: Extra Space | 0 |
| 5 | 27685 - 29979 | 2165 | 0.667 | mean 13.76, median 13.8, p10 12.77, p90 14.68 | mean 13.84, median 13.87, p10 12.94, p90 14.71 | 0.063 | Zip Region (0.06), Elementary School Distance (0.02), Annual tax amount (0.02) | 1: Extra Space | 0 |
| 6 | 25390 - 27684 | 2165 | 0.611 | mean 13.82, median 13.86, p10 12.81, p90 14.69 | mean 13.86, median 13.88, p10 12.96, p90 14.73 | 0.062 | Zip Region (0.06), Lot (0.02), High School Distance (0.02) | 1: Extra Space | 0 |
| 7 | 23086 - 25389 | 2165 | 0.556 | mean 13.85, median 13.88, p10 12.9, p90 14.73 | mean 13.85, median 13.88, p10 12.96, p90 14.73 | 0.03 | Zip Region (0.03), Lot (0.02), High School Score (0.01) | 1: Extra Space | 0 |
| 8 | 20801 - 23085 | 2165 | 0.5 | mean 13.82, median 13.85, p10 12.87, p90 14.71 | mean 13.85, median 13.88, p10 12.96, p90 14.73 | 0.017 | High School Score (0.02), Zip Region (0.02), Elementary School Distance (0.01) | 1: Extra Space | 0 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `Extra Space` (r0f0 2.37% of the train rows other than 0.0, 3.95% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (42 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Zip Region | category | 0 | 0 | 5 | San Francisco Bay Area, Southern California / LA Area, Northern California, Cen… |
| Last Sold On | datetime64\[ns\] | 15481 | 39.71 | 5853 | 2017-06-30 00:00:00, 2015-02-27 00:00:00, 2017-05-26 00:00:00, 2017-12-29 00:00… |
| Year built | datetime64\[ns\] | 1009 | 2.59 | 156 | 1973-01-01 00:00:00, 2020-01-01 00:00:00, 1950-01-01 00:00:00, 1947-01-01 00:00… |
| Listed On | datetime64\[ns\] | 0 | 0 | 1143 | 2020-09-18 00:00:00, 2020-10-16 00:00:00, 2020-10-02 00:00:00, 2020-10-09 00:00… |
| Last Sold Price | float64 | 15481 | 39.71 | 3545 | 650000.0, 850000.0, 500000.0, 550000.0, 1200000.0, 1100000.0, 700000.0, 750000.… |
| Middle School Score | float64 | 13591 | 34.86 | 9 | 6.0, 3.0, 5.0, 7.0, 4.0, 8.0, 9.0, 2.0, 1.0 |
| Middle School Distance | float64 | 13590 | 34.86 | 210 | 0.6, 0.8, 0.7, 0.5, 0.9, 0.4, 1.0, 0.3, 1.1, 1.2 |
| Lot | float64 | 12230 | 31.37 | 7728 | 5000.0, 6098.0, 2500.0, 6534.0, 2495.0, 2996.0, 11325.6, 5998.0, 7405.0, 43560.0 |
| Full bathrooms | float64 | 5788 | 14.85 | 15 | 2.0, 1.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0 |
| High School Score | float64 | 4464 | 11.45 | 10 | 7.0, 6.0, 8.0, 5.0, 4.0, 3.0, 9.0, 2.0, 10.0, 1.0 |
| High School Distance | float64 | 4288 | 11 | 330 | 0.8, 0.7, 0.9, 0.6, 1.0, 0.5, 1.2, 1.1, 1.3, 0.4 |
| Elementary School Score | float64 | 3883 | 9.96 | 10 | 6.0, 7.0, 5.0, 4.0, 8.0, 9.0, 3.0, 2.0, 1.0, 10.0 |
| Elementary School Distance | float64 | 3761 | 9.65 | 235 | 0.3, 0.4, 0.2, 0.5, 0.6, 0.7, 0.1, 0.8, 0.9, 1.0 |
| Annual tax amount | float64 | 3539 | 9.08 | 17398 | 1204.0, 1395.0, 2307.0, 1266.0, 5340.0, 2506.0, 4235.0, 1976.0, 2323.0, 1467.0 |
| Bedrooms | float64 | 3404 | 8.73 | 28 | 3.0, 2.0, 4.0, 1.0, 5.0, 6.0, 0.0, 7.0, 8.0, 10.0 |
| Tax assessed value | float64 | 3141 | 8.06 | 29338 | 918000.0, 1224000.0, 867000.0, 1200000.0, 1248480.0, 1326000.0, 1196460.0, 6630… |
| Bathrooms | float64 | 2684 | 6.88 | 22 | 2.0, 3.0, 1.0, 4.0, 5.0, 6.0, 0.0, 7.0, 8.0, 9.0 |
| Total interior livable area | float64 | 2198 | 5.64 | 4377 | 1200.0, 1440.0, 1300.0, 1400.0, 1000.0, 1800.0, 1100.0, 1040.0, 1500.0, 1600.0 |
| Extra Space | float64 | 698 | 1.79 | 20 | 0.0, 2.0, 4.0, 1.0, 3.0, 6.0, 5.0, 10.0, 8.0, 20.0 |
| Garage spaces | float64 | 660 | 1.69 | 41 | 2.0, 0.0, 1.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 7.0 |
| Sold Price | float64 | 0 | 0 | 5119 | 13.9978, 13.9108, 14.0779, 14.0387, 13.653, 13.9553, 13.8643, 14.1156, 14.221, … |
| Listed Price | float64 | 0 | 0 | 4168 | 899000.0, 799000.0, 699000.0, 1495000.0, 995000.0, 1299000.0, 599000.0, 999000.… |
| time_index | int64 | 0 | 0 | 38986 | 41536, 0, 1, 2, 3, 4, 5, 6, 7, 8 |
| Bedrooms_description | string | 32952 | 84.52 | 219 | Walk-in Closet, Master Suite / Retreat, Walk-in Closet, Master Suite / Retreat,… |
| Cooling features | string | 18521 | 47.51 | 249 | Central, Central Air, Other, Wall/Window Unit(s), Wall, Central, Solar, See Rem… |
| Cooling | string | 17290 | 44.35 | 431 | Central Air, Central AC, Central, Ceiling Fan, Ceiling Fan, Central AC, Other, … |
| Middle School | string | 13590 | 34.86 | 475 | Hubert Howe Bancroft Middle School, Lick (James) Middle School, Mission Hill Mi… |
| Laundry features | string | 11353 | 29.12 | 1714 | Inside, In Garage, Laundry Closet, Laundry Room, Washer / Dryer, Washer / Dryer… |
| Appliances included | string | 10309 | 26.44 | 4479 | Dishwasher, Dryer, Garbage disposal, Microwave, Range / Oven, Refrigerator, Was… |
| Flooring | string | 9282 | 23.81 | 1157 | Wood, Hardwood, Tile, Wood, Laminate, Tile, Hardwood, Wood, Tile, Tile, Hardwoo… |
| Heating features | string | 6481 | 16.62 | 1008 | Central, Forced air, Gas, Forced air, Wall Furnace, Forced Air, Other, Central,… |
| Heating | string | 5813 | 14.91 | 1588 | Central, Central Forced Air, Central Forced Air - Gas, Forced Air, Wall Furnace… |
| High School | string | 4288 | 11 | 606 | Fairfax Senior High School, University Senior High School Charter, Harbor High … |
| Elementary School | string | 3761 | 9.65 | 1627 | Laurel Elementary School, Daniel Webster Elementary School, Sherman Elementary … |
| Parking features | string | 3662 | 9.39 | 4726 | Garage, Garage - Attached, Covered, Garage, Garage, Garage - Attached, Garage -… |
| Parking | string | 1276 | 3.27 | 4847 | Garage, Garage - Attached, Covered, 0 spaces, Garage, Garage, Garage - Attached… |
| Summary | string | 325 | 0.83 | 38493 | Neighboring The Ace Hotel, 939 S. Broadway is the epitome of effort lessliving … |
| Address | string | 0 | 0 | 38973 | 425 N El Camino Real, 400 Mariners Island Blvd, 1 Appian Way, 50 Horgan Ave, 15… |
| Type | string | 0 | 0 | 137 | SingleFamily, Condo, Townhouse, Unknown, MultiFamily, MobileManufactured, Vacan… |
| Region | string | 0 | 0 | 900 | Los Angeles, San Jose, San Francisco, San Mateo, Sunnyvale, Santa Clara, Santa … |
| City | string | 0 | 0 | 855 | Los Angeles, San Jose, San Francisco, Santa Clara, San Mateo, Sunnyvale, Santa … |
| Zip | string | 0 | 0 | 1132 | 95123, 95125, 95037, 90046, 94110, 95020, 95124, 90042, 95035, 90066 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.001 | -0.223 | 0.574 | 0.003 | log | 536660 | 3.05172e+13 | exponential |

### Numeric features

<details>
<summary>Show the table (19 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| time_index | 38986 | 20788.7 | 11961.7 | 0 | 41536 |
| Sold Price | 38986 | 13.7941 | 0.757411 | 11.5179 | 17.9099 |
| Lot | 26756 | 54199.5 | 811597 | 0 | 6.9696e+07 |
| Bedrooms | 35582 | 2.82567 | 1.30797 | 0 | 42 |
| Bathrooms | 36302 | 2.36499 | 1.19559 | 0 | 24 |
| Full bathrooms | 33198 | 2.08943 | 0.975889 | 1 | 17 |
| Total interior livable area | 36788 | 1833.34 | 1184.67 | 1 | 35970 |
| Garage spaces | 38326 | 1.4553 | 8.63379 | 0 | 1000 |
| Elementary School Score | 35103 | 5.75082 | 2.12328 | 1 | 10 |
| Elementary School Distance | 35225 | 1.07595 | 2.25872 | 0 | 57.2 |
| Middle School Score | 25395 | 5.3073 | 2.01084 | 1 | 9 |
| Middle School Distance | 25396 | 1.61518 | 2.38089 | 0 | 57.2 |
| High School Score | 34522 | 6.12236 | 2.00536 | 1 | 10 |
| High School Distance | 34698 | 2.2775 | 3.48511 | 0 | 73.9 |
| Tax assessed value | 35845 | 794318 | 1.13361e+06 | 0 | 4.59e+07 |
| Annual tax amount | 35447 | 10037.1 | 13609.2 | 0 | 552485 |
| Listed Price | 38986 | 1.37319e+06 | 2.80427e+06 | 0 | 4.02532e+08 |
| Last Sold Price | 23505 | 812357 | 1.15324e+06 | 0 | 9e+07 |
| Extra Space | 38288 | 0.089532 | 0.91546 | 0 | 100 |

</details>

### Categorical features

<details>
<summary>Show the table (115 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Address | 1 | 425 N El Camino Real | 3 | 0.01 |
| Address | 2 | 400 Mariners Island Blvd | 3 | 0.01 |
| Address | 3 | 1 Appian Way | 3 | 0.01 |
| Address | 4 | 50 Horgan Ave | 2 | 0.01 |
| Address | 5 | 1529 6th Ave | 2 | 0.01 |
| Appliances included | 1 | &lt;NA> | 10309 | 26.44 |
| Appliances included | 2 | Dishwasher, Dryer, Garbage disposal, Microwave, Range / Oven, Re... | 1581 | 4.06 |
| Appliances included | 3 | Dishwasher, Dryer, Freezer, Garbage disposal, Microwave, Range /... | 1087 | 2.79 |
| Appliances included | 4 | Dryer, Washer | 998 | 2.56 |
| Appliances included | 5 | Dishwasher | 756 | 1.94 |
| Bedrooms_description | 1 | &lt;NA> | 32952 | 84.52 |
| Bedrooms_description | 2 | Walk-in Closet | 925 | 2.37 |
| Bedrooms_description | 3 | Master Suite / Retreat, Walk-in Closet | 713 | 1.83 |
| Bedrooms_description | 4 | Master Suite / Retreat | 666 | 1.71 |
| Bedrooms_description | 5 | Ground Floor Bedroom | 479 | 1.23 |
| City | 1 | Los Angeles | 9324 | 23.92 |
| City | 2 | San Jose | 5207 | 13.36 |
| City | 3 | San Francisco | 4617 | 11.84 |
| City | 4 | Santa Clara | 829 | 2.13 |
| City | 5 | San Mateo | 825 | 2.12 |
| Cooling | 1 | &lt;NA> | 17290 | 44.35 |
| Cooling | 2 | Central Air | 7790 | 19.98 |
| Cooling | 3 | Central AC | 5049 | 12.95 |
| Cooling | 4 | Central | 1668 | 4.28 |
| Cooling | 5 | Ceiling Fan | 928 | 2.38 |
| Cooling features | 1 | &lt;NA> | 18521 | 47.51 |
| Cooling features | 2 | Central | 8877 | 22.77 |
| Cooling features | 3 | Central Air | 7126 | 18.28 |
| Cooling features | 4 | Other | 787 | 2.02 |
| Cooling features | 5 | Wall/Window Unit(s) | 639 | 1.64 |
| Elementary School | 1 | &lt;NA> | 3761 | 9.65 |
| Elementary School | 2 | Laurel Elementary School | 303 | 0.78 |
| Elementary School | 3 | Daniel Webster Elementary School | 288 | 0.74 |
| Elementary School | 4 | Sherman Elementary School | 282 | 0.72 |
| Elementary School | 5 | Kenter Canyon Elementary School | 281 | 0.72 |
| Flooring | 1 | &lt;NA> | 9282 | 23.81 |
| Flooring | 2 | Wood | 3832 | 9.83 |
| Flooring | 3 | Hardwood | 1837 | 4.71 |
| Flooring | 4 | Tile, Wood | 1615 | 4.14 |
| Flooring | 5 | Laminate | 1504 | 3.86 |
| Heating | 1 | Central | 8585 | 22.02 |
| Heating | 2 | &lt;NA> | 5813 | 14.91 |
| Heating | 3 | Central Forced Air | 4498 | 11.54 |
| Heating | 4 | Central Forced Air - Gas | 2893 | 7.42 |
| Heating | 5 | Forced Air | 2248 | 5.77 |
| Heating features | 1 | Central | 7825 | 20.07 |
| Heating features | 2 | Forced air, Gas | 6692 | 17.17 |
| Heating features | 3 | &lt;NA> | 6481 | 16.62 |
| Heating features | 4 | Forced air | 5048 | 12.95 |
| Heating features | 5 | Wall Furnace | 1190 | 3.05 |
| High School | 1 | &lt;NA> | 4288 | 11 |
| High School | 2 | Fairfax Senior High School | 1339 | 3.43 |
| High School | 3 | University Senior High School Charter | 1152 | 2.95 |
| High School | 4 | Harbor High School | 701 | 1.8 |
| High School | 5 | Independence High School | 655 | 1.68 |
| Last Sold On | 1 | &lt;NA> | 15481 | 39.71 |
| Last Sold On | 2 | 2017-06-30 00:00:00 | 26 | 0.07 |
| Last Sold On | 3 | 2015-02-27 00:00:00 | 25 | 0.06 |
| Last Sold On | 4 | 2017-05-26 00:00:00 | 25 | 0.06 |
| Last Sold On | 5 | 2017-12-29 00:00:00 | 25 | 0.06 |

(55 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-e3dc-7d3a-a92a-7b1d9343f3e7 |
| checksum | v2:08afd671a3f70a4f67a747cd82fd74295284ec81d0122e5f7f1d6278f5da3416 |
| built_at | 2026-12-14T02:59:46+00:00 |
| path | california_house_prices_2020/01a2727d-e3dc-7d3a-a92a-7b1d9343f3e7 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
