---
report_format: data-foundry-report-v2
unique_name: ames_housing
container_format: 2
checksum: v2:c4c7ea8f52dbab91d0cedfc1c2f8bb61f12dcfdfb108f83258a344d3e20b1f72
build:
  uuid: 01a2727d-92ec-7195-8067-0390f3cd73c3
  checksum: v2:c4c7ea8f52dbab91d0cedfc1c2f8bb61f12dcfdfb108f83258a344d3e20b1f72
  built_at: '2026-12-14T02:59:24+00:00'
  path: ames_housing/01a2727d-92ec-7195-8067-0390f3cd73c3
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
  n_rows: 2837
  n_features: 78
  dtypes:
    category: 46
    datetime64[ns]: 1
    float64: 13
    int64: 19
  n_test_dataset_rows: null
task:
  target: log_SalePrice
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: Month Sold
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 13
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: months
  time_gap: null
  time_gap_unit: null
  reason: 'A price model refit every two months predicts the sales of the next two
    months: 13 test windows of two calendar months, from May-June 2010 back to May-June
    2008, newest first, each trained on all earlier sales. The windows stop where
    the training side would fall below half of the rows (a March-April 2008 window
    would train on 47% of them). An IID task of this size would get 10 x 3 splits;
    monthly windows would hold 19-109 sales, so we use two months (46-187 sales per
    window). Sales reach the file with a delay: the extract''s last full month, June
    2010, holds 82 sales against 97-112 in the Junes of 2006-2009, about 78% of a
    usual June. Its 73 normal sales show no price selection (mean residual -0.001
    of a 500-tree LightGBM), and June 2010 is only ever tested, never trained on.
    A one-month gap changes LightGBM''s RMSE by +0.0004 to +0.0010 and a two-month
    gap by +0.0016 to +0.0026 (500-tree LightGBM, 3 seeds, 13 windows), within noise.
    Exception to SPLIT-10 (2026-10-26, Lennart): no gap. The only visible recording
    shortfall is the extract''s last month, and its normal sales show no price selection;
    sales are dated by month, so the smallest possible gap is a whole month, longer
    than the delay. The windows train on every recorded sale before them, as a valuation
    model refit each month on all earlier sales would (P4).'
  n_train:
    min: 1421
    max: 2679
  n_test:
    min: 46
    max: 187
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_conflicting_duplicate_rows
  accepted:
    splits_dimensions_off_protocol: 'Thirteen windows against the 30 an IID split
      of 2,837 sales would get (SPLIT-33): the next five two-month windows, March-April
      2008 back to July-August 2007, would train on 46.8% down to 33.6% of the sales,
      below the floor of half the data, and monthly windows would hold only 19 to
      109 sales. The splits comment names the target, the count reached and what stops
      more (SPLIT-15; Lennart, 2026-11-26). Every window kept clears both floors;
      the curator keeps the 13 and the exception stays untaken (Andrej, 2026-11-27).'
decisions:
- 'Sales of July 2010 dropped: the extract cut the month'
- Two-month test windows
- The 3 partial sales over 4,000 sq ft dropped, the 2 market sales kept
- Sales that are not an ordinary sale of the house dropped
---

# ames_housing

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_SalePrice`, scored with `rmse` on temporal splits by `Month Sold`. 2,837 rows and 78 features. Source: Other (2011).

Built as `01a2727d-92ec-7195-8067-0390f3cd73c3` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What price will a house in Ames, Iowa sell for, given the type and condition of its sale?

**Use case.** For example, a valuation model refit every two months, as new sales arrive, estimates the price a house sells for, given the type and condition of the sale (a foreclosure, a short sale or a house not yet finished among them), from the assessor's record of the property.

**One row.** One sale of residential property in Ames, Iowa, January 2006 to June 2010, from the city assessor's office, without sales between family members, allocations of linked properties and purchases of adjoining land (2,837 sales).

**Predicted.** The price of the sale in US dollars, on a log scale, as recorded: foreclosures, short sales and sales of unfinished new houses are included at the price they reached.

**Known at prediction time.** The assessor's record of the property (neighbourhood, lot, building type, areas, rooms, quality and condition grades, year built and remodelled, basement, garage) and the sale's month, type and condition.

**What the test data stands for.** Each test window is two calendar months, 13 windows from May-June 2008 to May-June 2010; training is every earlier sale.

**Our changes to the source.** We use De Cock's full file instead of the Kaggle competition's random half, split by sale month instead of at random, drop the sales that are not an ordinary sale of this house (sales between family members, allocations, adjoining land, and his three partial sales of very large new houses), and write out the text codes.

> **Use case fit: direct (the rows, features and split mirror the use case).** The assessor's file of about 2010 describes the house at the sale: no remodel year postdates its sale except one new house (2008, sold 2007), set to missing. Whether a grade was revised after the sale cannot be checked. The windows follow time. De Cock kept only the latest sale of a home sold twice, so the older months miss about 100 sales.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/ames_housing.md`](../../../../curation/records/ames_housing.md)
- The original source: <https://doi.org/10.1080/10691898.2011.11889627>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/ames_housing/`. To get them:

```text
We download the text version of the data file published with De Cock (2011): AmesHousing.txt, tab-separated,
2,930 rows and 82 columns (sha256 6cfe6cb525ba437de428653a1040e2aed7d696640bf75203786a6d7a0e67cfcc). Its
documentation is https://jse.amstat.org/v19n3/decock/DataDocumentation.txt.

mkdir -p local-data-warehouse/ames_housing
wget -P local-data-warehouse/ames_housing https://jse.amstat.org/v19n3/decock/AmesHousing.txt

The Kaggle competition house-prices-advanced-regression-techniques and OpenML 42165 (its
train.csv), hold 1,460 of these sales with prices; see curation_comments.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/ames_housing   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/ames_housing   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1080/10691898.2011.11889627 |
| year | 2011 |
| domain | business & marketing |
| license | JSE data policy: free to use in teaching; use in papers, books or other published material needs the consent of the contributing author (https://jse.amstat.org/jse_users.htm) |
| data_tags | Non-IID, Temporal, Spatial |
| reference | decock2011ames |
| rows x columns | 2,837 x 79 |
| task.target | log_SalePrice |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | Month Sold |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSE between the logarithm of the predicted and the observed sale price |
| reference | https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/overview/evaluation |
| definition | RMSE on log_SalePrice (= RMSE of log predicted vs log observed SalePrice, RMSLE-like on the raw price). |

<details>
<summary>Feature types: 24 categorical, 22 ordinal, 0 string, 1 datetime</summary>

- categorical (24): `MS SubClass`, `MS Zoning`, `Street`, `Alley`, `Land Contour`, `Lot Config`, `Neighborhood`, `Condition 1`, `Condition 2`, `Bldg Type`, `House Style`, `Roof Style`, `Roof Matl`, `Exterior 1st`, `Exterior 2nd`, `Mas Vnr Type`, `Foundation`, `Heating`, `Central Air`, `Garage Type`, `Fence`, `Misc Feature`, `Sale Type`, `Sale Condition`
- ordinal (22): `Lot Shape (Regular < Slightly irregular < Moderately Irregular < Irregular)`, `Utilities (Electricity and Gas Only < Electricity, Gas, and Water (Septic Tank) < All public Utilities (E,G,W,& S))`, `Land Slope (Gentle slope < Moderate Slope < Severe Slope)`, `Exter Qual (Fair < Typical/Average < Good < Excellent)`, `Exter Cond (Poor < Fair < Typical/Average < Good < Excellent)`, `Heating QC (Poor < Fair < Typical/Average < Good < Excellent)`, `Kitchen Qual (Poor < Fair < Typical/Average < Good < Excellent)`, `Functional (Salvage only < Severely Damaged < Major Deductions 2 < Major Deductions 1 < Moderate Deductions < Minor Deductions 2 < Minor Deductions 1 < Typical Functionality)`, `Garage Qual (Poor < Fair < Typical/Average < Good < Excellent)`, `Garage Cond (Poor < Fair < Typical/Average < Good < Excellent)`, `Paved Drive (Dirt/Gravel < Partial Pavement < Paved)`, `Pool QC (Fair < Typical/Average < Good < Excellent)`, `Overall Qual (very poor < poor < fair < below average < average < above average < good < very good < excellent < very excellent)`, `Overall Cond (very poor < poor < fair < below average < average < above average < good < very good < excellent)`, `Bsmt Qual (No basement < Poor (<70 inches) < Fair (70-79 inches) < Typical (80-89 inches) < Good (90-99 inches) < Excellent (100+ inches))`, `Bsmt Cond (No basement < Poor - Severe cracking, settling, or wetness < Fair - dampness or some cracking or settling < Typical - slight dampness allowed < Good < Excellent)`, `Bsmt Exposure (No basement < No Exposure < Minimum Exposure < Average Exposure (split levels or foyers typically score average or above) < Good Exposure)`, `BsmtFin Type 1 (No basement < Unfinished < Low Quality < Average Rec Room < Below Average Living Quarters < Average Living Quarters < Good Living Quarters)`, `BsmtFin Type 2 (No basement < Unfinished < Low Quality < Average Rec Room < Below Average Living Quarters < Average Living Quarters < Good Living Quarters)`, `Electrical (60 AMP Fuse Box and mostly knob & tube wiring (poor) < 60 AMP Fuse Box and mostly Romex wiring (Fair) < Fuse Box over 60 AMP and all Romex wiring (Average) < Standard Circuit Breakers & Romex)`, `Fireplace Qu (Poor - Ben Franklin Stove < Fair - Prefabricated Fireplace in basement < Average - Prefabricated Fireplace in main living area or Masonry Fireplace in basement < Good - Masonry Fireplace in main level < Excellent - Exceptional Masonry Fireplace)`, `Garage Finish (No garage < Unfinished < Rough Finished < Finished)`
- string (0): none
- datetime (1): `Month Sold (%Y%m)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{decock2011ames,
  author = {De Cock, Dean},
  title = {Ames, Iowa: Alternative to the Boston Housing Data as an End of Semester Regression Project},
  journal = {Journal of Statistics Education},
  volume = {19},
  number = {3},
  year = {2011},
  doi = {10.1080/10691898.2011.11889627}
}
```

</details>

## Sample rows

The first 5 of 2,837 rows of the final frame (the oldest rows: the frame is sorted by `Month Sold`); 12 of 79 columns, the target first. Cells are cut at 40 characters.

| log_SalePrice | MS SubClass | MS Zoning | Lot Frontage | Lot Area | Street | Alley | Lot Shape | Land Contour | Utilities | Lot Config | Land Slope |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.2898 | 1-STORY 1945 & OLDER | Residential Low Density | 50 | 5220 | Paved | No alley access | Slightly irregular | Near Flat/Level | All public Utilities (E,G,W,& S) | Inside lot | Gentle slope |
| 12.4684 | 1-STORY 1946 & NEWER ALL STYLES | Residential Low Density | 78 | 11645 | Paved | No alley access | Regular | Near Flat/Level | All public Utilities (E,G,W,& S) | Inside lot | Gentle slope |
| 11.8458 | 1-STORY 1946 & NEWER ALL STYLES | Residential Low Density | 66 | 12778 | Paved | No alley access | Regular | Near Flat/Level | All public Utilities (E,G,W,& S) | Inside lot | Gentle slope |
| 12.4684 | SPLIT OR MULTI-LEVEL | Residential Low Density | 100 | 14330 | Paved | No alley access | Slightly irregular | Depression | All public Utilities (E,G,W,& S) | Corner lot | Gentle slope |
| 12.1063 | 1-STORY 1946 & NEWER ALL STYLES | Residential Low Density | 78 | 10140 | Paved | No alley access | Regular | Near Flat/Level | All public Utilities (E,G,W,& S) | Inside lot | Gentle slope |

## Curation notes

We start with AmesHousing.txt, the data file of De Cock (2011): 2,930 sales of residential property in Ames, Iowa, January 2006 to July 2010, from the Ames City Assessor's Office.

- Prediction point: a house sells, and a valuation model refit every two months on all earlier sales predicts the price of that recorded transaction from the assessor's record of the property and the sale's type and condition (Andrej, 2026-11-27). The sale's condition is also the row filter for the three non-ordinary codes below, so the field both screens rows and feeds the model, as on house_sales; foreclosures and short sales stay with their condition as a feature.
- Source: we use this file rather than the Kaggle competition (OpenML 42165; its record house_prices_nominal is now a `Duplicate` of this one, CC 2026-10-26), whose 1,460 labelled rows it holds: twice the labelled rows, values as published.
- Anomaly: De Cock kept only the latest sale of a home sold more than once (p. 4), so the older months miss about 100 sales.
- We drop the 8 sales of July 2010: the extract cut the month (decision table).
- We drop `Order` (the file's row number) and `PID` (the parcel number). Its block prefix, a location, adds nothing as a feature: LightGBM's RMSE changes by -0.0005 (SE 0.0005) with the block and -0.0001 (SE 0.0007) with the section (13 windows, 3 seeds).
- `Yr Sold` and `Mo Sold` become `Month Sold`, the month of the sale and the time column (the file gives no day).
- In 14 columns "NA" is a documented level for an absent item ("NA No Basement", ...). We write it out ("No basement", ...); empty fields are the missing values. Where the item exists (two houses with a detached garage), "NA" is missing.
- `MS SubClass` codes ("020", ...) become the documentation's labels. We strip the trailing blank of `Sale Type` "WD ". `Exterior 2nd` spells three materials unlike the documentation and `Exterior 1st` (`Brk Cmn`, `CmentBd`, `Wd Shng`, 225 rows); we use the documentation's codes `BrkComm`, `CemntBd`, `WdShing`.
- `Garage Yr Blt` = 2207 (a house built in 2006 and sold new in 2007) is a typo; we set it to missing.
- The 23 nominal and 21 text-coded ordinal variables are categorical; the rest is numeric. The text codes of the 43 other than `MS SubClass` become the documentation's labels too (`TA` "Typical/Average", `GLQ` "Good Living Quarters", `Gtl` "Gentle slope"; CLEAN-12, CC 2026-10-26), with five codes the file spells unlike the documentation matched by hand and the documentation's typos corrected (`CODE_LABELS`). The 21 graded columns stay unordered categories (CLEAN-14). Total and part areas are kept as published.
- The target is the natural log of `SalePrice`, renamed to `log_SalePrice`, the scale the competition scored on.
- CLEAN-11 as amended (Lennart, 2026-10-21: a row whose target the source names as not the task's quantity may leave, with the source's words): we drop De Cock's three "true outliers" (p. 4), partial sales of new houses over 4,000 sq ft that "likely don't represent actual market values" ($28-$40 per sq ft against a median of $150 for partial sales), and keep his two other houses over 4,000 sq ft (decision table). The three would only train, yet without them the task probe's linear model goes from RMSE 0.125 to 0.119 (13 windows). It was the third drop of target-outlier rows, after mercedes_benz_greener_manufacturing and qsar_tid_11, and prompted that amendment. With the non-market sales below, the drop rests on USE-5 as well.
- USE-5 (CC 2026-10-26): we drop the 82 sales that are not an ordinary sale of this house by the file's `Sale Condition`: 46 between family members (`Family`), 24 allocations of two linked properties with separate deeds, such as a condo and its garage unit (`Alloca`), and 12 purchases of adjoining land (`AdjLand`) (DataDocumentation.txt). The target is the price of the recorded transaction, as on house_sales, which drops its related-party sales and its sales of several parcels the same way (CC 2026-10-22 and 2026-10-26). The standard the first version cited for this (assessors' sales-ratio studies) does not support the line: it forbids forced sales for model calibration, which stay, and forbids excluding adjoining-owner sales for that reason alone; the 12 adjoining-land sales sell above the model, not below (mean residual +0.057, none below -0.3), so the drop of those 12 rests on the curator's call, kept on 2026-11-27, and not on the standard. The family and allocation sales are the ones that carried the large errors. 34 of them were test rows, where they carried large errors (RMSE 0.291 for Family and 0.228 for Alloca against 0.095 for normal sales, 500-tree LightGBM, 3 seeds, 13 windows). Foreclosures and short sales (`Abnorml`, 190) are sales on the market and stay (decision table).
- The records describe the house at the sale: no house built two or more years before its sale has a remodel year after it. One new house (built 2007, sold in June 2007) shows a remodel in 2008, a value from after the sale, and one house shows a remodel in 2001 before it was built in 2002, impossible by the documentation; both remodel years become missing. Whether the grades were revised after a sale cannot be checked from the file.
- Anomaly: `Year Remod/Add` starts at 1950: 337 of the 629 houses built before 1950 show 1950, where the documentation gives the construction year for no remodel. Kept as recorded.
- No duplicate rows. Two pairs of neighbouring parcels share every feature and sold in one month at different prices; kept.
- Not trivial (TP-4; the record's `Trivial` marker was removed, CC 2026-10-26): `Overall Qual` alone reaches R² 0.682 in the task probe (13 windows) and De Cock's two-variable model 0.766, against 0.911 for the probe's linear model and 0.900 for its LightGBM.
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 22 columns are
  ordered categories in the order of the source's codebook (`ORDINAL_LEVELS`); 2 of them decoded from the
  source's codes into its words (`CODE_LABELS`, 2026-11-01); 8 hold a state outside the scale, placed by the
  curator's rule (missing when the column has no other missing value, else the lowest level; a state that is
  simply not on the scale, such as Other, is missing); codes that mean unknown are missing (CLEAN-10).
- Codes decoded (2026-11-01, CLEAN-12, CLEAN-14; the curator's rule: a code whose codebook says in words what
  each level is carries the words, a score without them is a number): 2 ordered codes carry their codebook's
  words (`RATING_LABELS`), in the same order.

## Splits

Expanding-window temporal splits: 13 test window(s) of 2 months, walking back from the newest data, newest first; train is all earlier data. The test windows by `Month Sold`, as listed: 2010-05-01 to 2010-06-01 (158 test, 2,679 train rows); 2010-03-01 to 2010-04-01 (119 test, 2,560 train rows); 2010-01-01 to 2010-02-01 (51 test, 2,509 train rows); 2009-11-01 to 2009-12-01 (57 test, 2,452 train rows); 2009-09-01 to 2009-10-01 (96 test, 2,356 train rows); 2009-07-01 to 2009-08-01 (170 test, 2,186 train rows); 2009-05-01 to 2009-06-01 (170 test, 2,016 train rows); 2009-03-01 to 2009-04-01 (90 test, 1,926 train rows); 2009-01-01 to 2009-02-01 (46 test, 1,880 train rows); 2008-11-01 to 2008-12-01 (59 test, 1,821 train rows); 2008-09-01 to 2008-10-01 (64 test, 1,757 train rows); 2008-07-01 to 2008-08-01 (149 test, 1,608 train rows); 2008-05-01 to 2008-06-01 (187 test, 1,421 train rows).

A price model refit every two months predicts the sales of the next two months: 13 test windows of two calendar months, from May-June 2010 back to May-June 2008, newest first, each trained on all earlier sales. The windows stop where the training side would fall below half of the rows (a March-April 2008 window would train on 47% of them). An IID task of this size would get 10 x 3 splits; monthly windows would hold 19-109 sales, so we use two months (46-187 sales per window). Sales reach the file with a delay: the extract's last full month, June 2010, holds 82 sales against 97-112 in the Junes of 2006-2009, about 78% of a usual June. Its 73 normal sales show no price selection (mean residual -0.001 of a 500-tree LightGBM), and June 2010 is only ever tested, never trained on. A one-month gap changes LightGBM's RMSE by +0.0004 to +0.0010 and a two-month gap by +0.0016 to +0.0026 (500-tree LightGBM, 3 seeds, 13 windows), within noise. Exception to SPLIT-10 (2026-10-26, Lennart): no gap. The only visible recording shortfall is the extract's last month, and its normal sales show no price selection; sales are dated by month, so the smallest possible gap is a whole month, longer than the delay. The windows train on every recorded sale before them, as a valuation model refit each month on all earlier sales would (P4).

13 repeat(s) x 1 fold(s) with seed 4267; train 1,421 to 2,679 rows, test 46 to 187 rows. Prediction horizon: 2 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 13 splits</summary>

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 2679 | 158 | 2006-01-01 00:00:00 | 2010-04-01 00:00:00 | 2010-05-01 00:00:00 | 2010-06-01 00:00:00 |
| 1 | 0 | 2560 | 119 | 2006-01-01 00:00:00 | 2010-02-01 00:00:00 | 2010-03-01 00:00:00 | 2010-04-01 00:00:00 |
| 2 | 0 | 2509 | 51 | 2006-01-01 00:00:00 | 2009-12-01 00:00:00 | 2010-01-01 00:00:00 | 2010-02-01 00:00:00 |
| 3 | 0 | 2452 | 57 | 2006-01-01 00:00:00 | 2009-10-01 00:00:00 | 2009-11-01 00:00:00 | 2009-12-01 00:00:00 |
| 4 | 0 | 2356 | 96 | 2006-01-01 00:00:00 | 2009-08-01 00:00:00 | 2009-09-01 00:00:00 | 2009-10-01 00:00:00 |
| 5 | 0 | 2186 | 170 | 2006-01-01 00:00:00 | 2009-06-01 00:00:00 | 2009-07-01 00:00:00 | 2009-08-01 00:00:00 |
| 6 | 0 | 2016 | 170 | 2006-01-01 00:00:00 | 2009-04-01 00:00:00 | 2009-05-01 00:00:00 | 2009-06-01 00:00:00 |
| 7 | 0 | 1926 | 90 | 2006-01-01 00:00:00 | 2009-02-01 00:00:00 | 2009-03-01 00:00:00 | 2009-04-01 00:00:00 |
| 8 | 0 | 1880 | 46 | 2006-01-01 00:00:00 | 2008-12-01 00:00:00 | 2009-01-01 00:00:00 | 2009-02-01 00:00:00 |
| 9 | 0 | 1821 | 59 | 2006-01-01 00:00:00 | 2008-10-01 00:00:00 | 2008-11-01 00:00:00 | 2008-12-01 00:00:00 |
| 10 | 0 | 1757 | 64 | 2006-01-01 00:00:00 | 2008-08-01 00:00:00 | 2008-09-01 00:00:00 | 2008-10-01 00:00:00 |
| 11 | 0 | 1608 | 149 | 2006-01-01 00:00:00 | 2008-06-01 00:00:00 | 2008-07-01 00:00:00 | 2008-08-01 00:00:00 |
| 12 | 0 | 1421 | 187 | 2006-01-01 00:00:00 | 2008-04-01 00:00:00 | 2008-05-01 00:00:00 | 2008-06-01 00:00:00 |

</details>


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows ames_housing`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | May 2010 - Jun 2010 | 158 | 0.944 | mean 11.98, median 11.94, p10 11.51, p90 12.51 | mean 12.03, median 12, p10 11.58, p90 12.56 | 0.291 | Neighborhood (0.29), Condition 1 (0.18), Foundation (0.11) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 1 | Mar 2010 - Apr 2010 | 119 | 0.902 | mean 11.99, median 11.98, p10 11.55, p90 12.47 | mean 12.03, median 12, p10 11.58, p90 12.56 | 0.285 | Neighborhood (0.29), Kitchen Qual (0.19), Lot Shape (0.17) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 2 | Jan 2010 - Feb 2010 | 51 | 0.884 | mean 12.01, median 11.98, p10 11.54, p90 12.46 | mean 12.03, median 12, p10 11.59, p90 12.56 | 0.51 | Neighborhood (0.51), MS SubClass (0.48), Exterior 2nd (0.47) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0.0196 |
| 3 | Nov 2009 - Dec 2009 | 57 | 0.864 | mean 11.92, median 11.94, p10 11.42, p90 12.47 | mean 12.03, median 12, p10 11.59, p90 12.57 | 0.695 | MS SubClass (0.70), Neighborhood (0.52), Garage Area (0.32) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 4 | Sep 2009 - Oct 2009 | 96 | 0.83 | mean 12.01, median 11.95, p10 11.54, p90 12.55 | mean 12.03, median 12, p10 11.59, p90 12.57 | 0.446 | Neighborhood (0.45), MS SubClass (0.30), Exterior 2nd (0.26) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 5 | Jul 2009 - Aug 2009 | 170 | 0.771 | mean 12.05, median 11.99, p10 11.61, p90 12.56 | mean 12.03, median 12.01, p10 11.59, p90 12.57 | 0.247 | Neighborhood (0.25), Condition 1 (0.23), MS SubClass (0.15) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 6 | May 2009 - Jun 2009 | 170 | 0.711 | mean 12.03, median 12.03, p10 11.56, p90 12.51 | mean 12.03, median 12, p10 11.59, p90 12.57 | 0.274 | Neighborhood (0.27), Exterior 2nd (0.18), Sale Type (0.17) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 7 | Mar 2009 - Apr 2009 | 90 | 0.679 | mean 12.02, median 12.03, p10 11.6, p90 12.52 | mean 12.03, median 12, p10 11.59, p90 12.58 | 0.833 | Sale Type (0.83), Sale Condition (0.75), Neighborhood (0.51) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 8 | Jan 2009 - Feb 2009 | 46 | 0.663 | mean 12.06, median 12.08, p10 11.53, p90 12.6 | mean 12.03, median 12, p10 11.59, p90 12.57 | 1.147 | Neighborhood (1.15), MS SubClass (0.43), Exterior 2nd (0.41) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0.0217 |
| 9 | Nov 2008 - Dec 2008 | 59 | 0.642 | mean 12.03, median 12, p10 11.59, p90 12.46 | mean 12.03, median 12, p10 11.59, p90 12.57 | 0.693 | Neighborhood (0.69), MS SubClass (0.65), Year Remod/Add (0.49) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 10 | Sep 2008 - Oct 2008 | 64 | 0.619 | mean 12, median 11.97, p10 11.58, p90 12.51 | mean 12.03, median 12, p10 11.59, p90 12.57 | 0.735 | Neighborhood (0.74), Exterior 2nd (0.49), Exterior 1st (0.38) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0 |
| 11 | Jul 2008 - Aug 2008 | 149 | 0.567 | mean 12.05, median 12.09, p10 11.49, p90 12.6 | mean 12.03, median 12, p10 11.6, p90 12.57 | 0.188 | Year Built (0.19), Sale Type (0.18), Year Remod/Add (0.16) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0.0067 |
| 12 | May 2008 - Jun 2008 | 187 | 0.501 | mean 12.04, median 12, p10 11.63, p90 12.58 | mean 12.03, median 11.99, p10 11.59, p90 12.56 | 0.336 | Sale Type (0.34), Neighborhood (0.26), Sale Condition (0.22) | 7: Low Qual Fin SF, Bsmt Half Bath, Kitchen AbvGr, ... | 0.016 |

## Decisions

### 1. Sales of July 2010 dropped: the extract cut the month

The file ends in July 2010 with 8 sales, against 101-122 in July of every earlier year.

| Yr Sold | sales in July |
|---|---|
| 2006 | 122 |
| 2007 | 108 |
| 2008 | 101 |
| 2009 | 110 |
| 2010 | 8 |

### 2. Two-month test windows

The convention asks for as many windows as an IID task gets splits (30), at least half of the rows for training and about 50 test rows per window. Monthly windows hold as few as 19 sales in winter; two-month windows hold at least 46.

| window (months) | windows | fewest test rows | median test rows | most test rows |
|---|---|---|---|---|
| 1 | 26 | 19 | 47 | 109 |
| 2 | 13 | 46 | 96 | 187 |
| 3 | 8 | 88 | 146 | 230 |

### 3. The 3 partial sales over 4,000 sq ft dropped, the 2 market sales kept

De Cock (p. 4) names the five houses over 4,000 sq ft: three are "true outliers (Partial Sales that likely don't represent actual market values)" and two are "very large houses priced relatively appropriately". The three sold at $28-$40 per sq ft, against a median of $150 for partial sales; the record describes the finished house, the price does not. All five sold before the oldest test window, so they would only train.

| Gr Liv Area | Neighborhood | Yr Sold | Mo Sold | Sale Condition | SalePrice | price per sq ft | kept |
|---|---|---|---|---|---|---|---|
| 4316 | NoRidge | 2007 | 1 | Normal | 755000 | 174.9 | True |
| 4476 | NoRidge | 2007 | 7 | Abnorml | 745000 | 166.4 | True |
| 5095 | Edwards | 2007 | 10 | Partial | 183850 | 36.1 | False |
| 4676 | Edwards | 2007 | 10 | Partial | 184750 | 39.5 | False |
| 5642 | Edwards | 2008 | 1 | Partial | 160000 | 28.4 | False |

### 4. Sales that are not an ordinary sale of the house dropped

Sales between family members, allocations of two linked properties with separate deeds and purchases of adjoining land (DataDocumentation.txt) are not ordinary sales of this house and are dropped, by the curator's call; foreclosures and short sales (Abnorml) are recorded transactions and stay, their condition a feature. All sales before the July 2010 cut, by Sale Condition.

| Sale Condition | sales | in_test_windows | median_price | median_price_per_sq_ft | kept |
|---|---|---|---|---|---|
| Abnorml | 190 | 94 | 129450 | 100.9 | True |
| AdjLand | 12 | 2 | 110000 | 83.8 | False |
| Alloca | 24 | 15 | 149617 | 85.2 | False |
| Family | 46 | 17 | 144400 | 111.1 | False |
| Normal | 2405 | 1264 | 159000 | 119.4 | True |
| Partial | 245 | 58 | 250000 | 149.8 | True |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_conflicting_duplicate_rows`: 2 row(s) (0.1%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `splits_dimensions_off_protocol`: Thirteen windows against the 30 an IID split of 2,837 sales would get (SPLIT-33): the next five two-month windows, March-April 2008 back to July-August 2007, would train on 46.8% down to 33.6% of the sales, below the floor of half the data, and monthly windows would hold only 19 to 109 sales. The splits comment names the target, the count reached and what stops more (SPLIT-15; Lennart, 2026-11-26). Every window kept clears both floors; the curator keeps the 13 and the exception stays untaken (Andrej, 2026-11-27).

## Data checks

### Feature summary

<details>
<summary>Show the table (79 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Pool QC | category | 2826 | 99.61 | 4 | Excellent, Typical/Average, Fair, Good |
| Fireplace Qu | category | 1367 | 48.18 | 5 | Good - Masonry Fireplace in main level, Average - Prefabricated Fireplace in ma… |
| Garage Qual | category | 148 | 5.22 | 5 | Typical/Average, Fair, Good, Poor, Excellent |
| Garage Cond | category | 148 | 5.22 | 5 | Typical/Average, Fair, Poor, Good, Excellent |
| Mas Vnr Type | category | 22 | 0.78 | 5 | None, Brick Face, Stone, Brick Common, Cinder Block |
| Bsmt Exposure | category | 4 | 0.14 | 5 | No Exposure, Average Exposure (split levels or foyers typically score average o… |
| BsmtFin Type 2 | category | 2 | 0.07 | 7 | Unfinished, Average Rec Room, Low Quality, No basement, Below Average Living Qu… |
| Electrical | category | 2 | 0.07 | 4 | Standard Circuit Breakers & Romex, Fuse Box over 60 AMP and all Romex wiring (A… |
| Bsmt Qual | category | 1 | 0.04 | 6 | Typical (80-89 inches), Good (90-99 inches), Excellent (100+ inches), Fair (70-… |
| Bsmt Cond | category | 1 | 0.04 | 6 | Typical - slight dampness allowed, Good, Fair - dampness or some cracking or se… |
| BsmtFin Type 1 | category | 1 | 0.04 | 7 | Good Living Quarters, Unfinished, Average Living Quarters, Average Rec Room, Be… |
| Garage Finish | category | 1 | 0.04 | 4 | Unfinished, Rough Finished, Finished, No garage |
| MS SubClass | category | 0 | 0 | 16 | 1-STORY 1946 & NEWER ALL STYLES, 2-STORY 1946 & NEWER, 1-1/2 STORY FINISHED ALL… |
| MS Zoning | category | 0 | 0 | 7 | Residential Low Density, Residential Medium Density, Floating Village Residenti… |
| Street | category | 0 | 0 | 2 | Paved, Gravel |
| Alley | category | 0 | 0 | 3 | No alley access, Gravel, Paved |
| Lot Shape | category | 0 | 0 | 4 | Regular, Slightly irregular, Moderately Irregular, Irregular |
| Land Contour | category | 0 | 0 | 4 | Near Flat/Level, Hillside - Significant slope from side to side, Banked - Quick… |
| Utilities | category | 0 | 0 | 3 | All public Utilities (E,G,W,& S), Electricity, Gas, and Water (Septic Tank), El… |
| Lot Config | category | 0 | 0 | 5 | Inside lot, Corner lot, Cul-de-sac, Frontage on 2 sides of property, Frontage o… |
| Land Slope | category | 0 | 0 | 3 | Gentle slope, Moderate Slope, Severe Slope |
| Neighborhood | category | 0 | 0 | 28 | North Ames, College Creek, Old Town, Somerset, Edwards, Northridge Heights, Gil… |
| Condition 1 | category | 0 | 0 | 9 | Normal, Adjacent to feeder street, Adjacent to arterial street, Adjacent to Nor… |
| Condition 2 | category | 0 | 0 | 8 | Normal, Adjacent to feeder street, Adjacent to arterial street, Adjacent to pos… |
| Bldg Type | category | 0 | 0 | 5 | Single-family Detached, Townhouse End Unit, Townhouse Inside Unit, Duplex, Two-… |
| House Style | category | 0 | 0 | 8 | One story, Two story, One and one-half story: 2nd level finished, Split Level, … |
| Overall Qual | category | 0 | 0 | 10 | average, above average, good, very good, below average, excellent, fair, very e… |
| Overall Cond | category | 0 | 0 | 9 | average, above average, good, very good, below average, fair, excellent, poor, … |
| Roof Style | category | 0 | 0 | 6 | Gable, Hip, Gambrel (Barn), Flat, Mansard, Shed |
| Roof Matl | category | 0 | 0 | 7 | Standard (Composite) Shingle, Gravel & Tar, Wood Shakes, Wood Shingles, Membran… |
| Exterior 1st | category | 0 | 0 | 16 | Vinyl Siding, Metal Siding, Hard Board, Wood Siding, Plywood, Cement Board, Bri… |
| Exterior 2nd | category | 0 | 0 | 17 | Vinyl Siding, Metal Siding, Hard Board, Wood Siding, Plywood, Cement Board, Woo… |
| Exter Qual | category | 0 | 0 | 4 | Typical/Average, Good, Excellent, Fair |
| Exter Cond | category | 0 | 0 | 5 | Typical/Average, Good, Fair, Excellent, Poor |
| Foundation | category | 0 | 0 | 6 | Poured Concrete, Cinder Block, Brick & Tile, Slab, Stone, Wood |
| Heating | category | 0 | 0 | 6 | Gas forced warm air furnace, Gas hot water or steam heat, Gravity furnace, Wall… |
| Heating QC | category | 0 | 0 | 5 | Excellent, Typical/Average, Good, Fair, Poor |
| Central Air | category | 0 | 0 | 2 | Yes, No |
| Kitchen Qual | category | 0 | 0 | 5 | Typical/Average, Good, Excellent, Fair, Poor |
| Functional | category | 0 | 0 | 8 | Typical Functionality, Minor Deductions 2, Minor Deductions 1, Moderate Deducti… |
| Garage Type | category | 0 | 0 | 7 | Attached to home, Detached from home, Built-In (Garage part of house - typicall… |
| Paved Drive | category | 0 | 0 | 3 | Paved, Dirt/Gravel, Partial Pavement |
| Fence | category | 0 | 0 | 5 | No fence, Minimum Privacy, Good Privacy, Good Wood, Minimum Wood/Wire |
| Misc Feature | category | 0 | 0 | 5 | None, Shed (over 100 SF), 2nd Garage (if not described in garage section), Othe… |
| Sale Type | category | 0 | 0 | 10 | Warranty Deed - Conventional, Home just constructed and sold, Court Officer Dee… |
| Sale Condition | category | 0 | 0 | 3 | Normal Sale, Home was not completed when last assessed (associated with New Hom… |
| Month Sold | datetime64\[ns\] | 0 | 0 | 54 | 2006-07-01 00:00:00, 2009-07-01 00:00:00, 2007-07-01 00:00:00, 2007-06-01 00:00… |
| Lot Frontage | float64 | 480 | 16.92 | 127 | 60.0, 80.0, 70.0, 50.0, 75.0, 65.0, 85.0, 21.0, 24.0, 63.0 |
| Garage Yr Blt | float64 | 149 | 5.25 | 101 | 2005.0, 2007.0, 2006.0, 2004.0, 2003.0, 1977.0, 2008.0, 1998.0, 2000.0, 1999.0 |
| Mas Vnr Area | float64 | 22 | 0.78 | 434 | 0.0, 120.0, 176.0, 180.0, 200.0, 108.0, 16.0, 72.0, 144.0, 216.0 |
| Year Remod/Add | float64 | 2 | 0.07 | 61 | 1950.0, 2006.0, 2007.0, 2005.0, 2004.0, 2000.0, 2003.0, 2002.0, 2008.0, 1998.0 |
| Bsmt Full Bath | float64 | 2 | 0.07 | 3 | 0.0, 1.0, 2.0 |
| Bsmt Half Bath | float64 | 2 | 0.07 | 3 | 0.0, 1.0, 2.0 |
| BsmtFin SF 1 | float64 | 1 | 0.04 | 982 | 0.0, 24.0, 16.0, 300.0, 288.0, 600.0, 20.0, 384.0, 375.0, 624.0 |
| BsmtFin SF 2 | float64 | 1 | 0.04 | 271 | 0.0, 180.0, 294.0, 162.0, 539.0, 435.0, 144.0, 147.0, 182.0, 72.0 |
| Bsmt Unf SF | float64 | 1 | 0.04 | 1124 | 0.0, 384.0, 728.0, 600.0, 672.0, 100.0, 216.0, 572.0, 624.0, 300.0 |
| Total Bsmt SF | float64 | 1 | 0.04 | 1047 | 864.0, 0.0, 672.0, 912.0, 1040.0, 768.0, 816.0, 728.0, 780.0, 1008.0 |
| Garage Cars | float64 | 0 | 0 | 6 | 2.0, 1.0, 3.0, 0.0, 4.0, 5.0 |
| Garage Area | float64 | 0 | 0 | 597 | 0.0, 576.0, 440.0, 484.0, 240.0, 528.0, 480.0, 400.0, 264.0, 288.0 |
| log_SalePrice | float64 | 0 | 0 | 1003 | 11.8494, 11.813, 11.7753, 11.9512, 11.8845, 11.9829, 12.1281, 11.6082, 11.6527,… |

(19 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | -0.018 | -0.215 | 0.166 | 0.001 | log | 31908.7 | 2.39593e+14 | exponential |

### Numeric features

<details>
<summary>Show the table (32 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Lot Frontage | 2357 | 69.1006 | 22.7981 | 21 | 313 |
| Lot Area | 2837 | 10084.8 | 7795.94 | 1300 | 215245 |
| Year Built | 2837 | 1971.71 | 30.2106 | 1872 | 2010 |
| Year Remod/Add | 2835 | 1984.56 | 20.7983 | 1950 | 2010 |
| Mas Vnr Area | 2815 | 102 | 177.663 | 0 | 1600 |
| BsmtFin SF 1 | 2836 | 440.038 | 438.464 | 0 | 2288 |
| BsmtFin SF 2 | 2836 | 50.5032 | 170.452 | 0 | 1526 |
| Bsmt Unf SF | 2836 | 560.561 | 439.4 | 0 | 2336 |
| Total Bsmt SF | 2836 | 1051.1 | 420.604 | 0 | 3206 |
| 1st Flr SF | 2837 | 1155.77 | 378.419 | 334 | 3820 |
| 2nd Flr SF | 2837 | 336.176 | 427.901 | 0 | 2065 |
| Low Qual Fin SF | 2837 | 4.67642 | 46.3539 | 0 | 1064 |
| Gr Liv Area | 2837 | 1496.62 | 491.317 | 334 | 4476 |
| Bsmt Full Bath | 2835 | 0.429277 | 0.516 | 0 | 2 |
| Bsmt Half Bath | 2835 | 0.0599647 | 0.240417 | 0 | 2 |
| Full Bath | 2837 | 1.56609 | 0.549027 | 0 | 4 |
| Half Bath | 2837 | 0.381036 | 0.500035 | 0 | 2 |
| Bedroom AbvGr | 2837 | 2.84526 | 0.81917 | 0 | 8 |
| Kitchen AbvGr | 2837 | 1.03983 | 0.200931 | 0 | 3 |
| TotRms AbvGrd | 2837 | 6.4251 | 1.55634 | 2 | 14 |
| Fireplaces | 2837 | 0.600634 | 0.64409 | 0 | 4 |
| Garage Yr Blt | 2688 | 1978.31 | 25.0504 | 1895 | 2010 |
| Garage Cars | 2837 | 1.77088 | 0.756046 | 0 | 5 |
| Garage Area | 2837 | 473.892 | 213.164 | 0 | 1488 |
| Wood Deck SF | 2837 | 94.4145 | 126.615 | 0 | 1424 |
| Open Porch SF | 2837 | 47.54 | 65.4241 | 0 | 570 |
| Enclosed Porch | 2837 | 22.4751 | 63.5145 | 0 | 1012 |
| 3Ssn Porch | 2837 | 2.67748 | 25.5458 | 0 | 508 |
| Screen Porch | 2837 | 16.105 | 56.3937 | 0 | 576 |
| Pool Area | 2837 | 1.88756 | 32.2034 | 0 | 800 |
| Misc Val | 2837 | 43.4596 | 470.977 | 0 | 15500 |
| log_SalePrice | 2837 | 12.0264 | 0.407062 | 9.45634 | 13.5345 |

</details>

### Categorical features

<details>
<summary>Show the table (216 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Alley | 1 | No alley access | 2645 | 93.23 |
| Alley | 2 | Gravel | 115 | 4.05 |
| Alley | 3 | Paved | 77 | 2.71 |
| Bldg Type | 1 | Single-family Detached | 2360 | 83.19 |
| Bldg Type | 2 | Townhouse End Unit | 231 | 8.14 |
| Bldg Type | 3 | Townhouse Inside Unit | 99 | 3.49 |
| Bldg Type | 4 | Duplex | 88 | 3.1 |
| Bldg Type | 5 | Two-family Conversion; originally built as one-family dwelling | 59 | 2.08 |
| Bsmt Cond | 1 | Typical - slight dampness allowed | 2543 | 89.64 |
| Bsmt Cond | 2 | Good | 116 | 4.09 |
| Bsmt Cond | 3 | Fair - dampness or some cracking or settling | 99 | 3.49 |
| Bsmt Cond | 4 | No basement | 70 | 2.47 |
| Bsmt Cond | 5 | Poor - Severe cracking, settling, or wetness | 5 | 0.18 |
| Bsmt Exposure | 1 | No Exposure | 1854 | 65.35 |
| Bsmt Exposure | 2 | Average Exposure (split levels or foyers typically score average... | 407 | 14.35 |
| Bsmt Exposure | 3 | Good Exposure | 269 | 9.48 |
| Bsmt Exposure | 4 | Minimum Exposure | 233 | 8.21 |
| Bsmt Exposure | 5 | No basement | 70 | 2.47 |
| Bsmt Qual | 1 | Typical (80-89 inches) | 1241 | 43.74 |
| Bsmt Qual | 2 | Good (90-99 inches) | 1185 | 41.77 |
| Bsmt Qual | 3 | Excellent (100+ inches) | 254 | 8.95 |
| Bsmt Qual | 4 | Fair (70-79 inches) | 84 | 2.96 |
| Bsmt Qual | 5 | No basement | 70 | 2.47 |
| BsmtFin Type 1 | 1 | Good Living Quarters | 837 | 29.5 |
| BsmtFin Type 1 | 2 | Unfinished | 824 | 29.04 |
| BsmtFin Type 1 | 3 | Average Living Quarters | 419 | 14.77 |
| BsmtFin Type 1 | 4 | Average Rec Room | 275 | 9.69 |
| BsmtFin Type 1 | 5 | Below Average Living Quarters | 262 | 9.24 |
| BsmtFin Type 2 | 1 | Unfinished | 2420 | 85.3 |
| BsmtFin Type 2 | 2 | Average Rec Room | 106 | 3.74 |
| BsmtFin Type 2 | 3 | Low Quality | 86 | 3.03 |
| BsmtFin Type 2 | 4 | No basement | 70 | 2.47 |
| BsmtFin Type 2 | 5 | Below Average Living Quarters | 67 | 2.36 |
| Central Air | 1 | Yes | 2655 | 93.58 |
| Central Air | 2 | No | 182 | 6.42 |
| Condition 1 | 1 | Normal | 2447 | 86.25 |
| Condition 1 | 2 | Adjacent to feeder street | 154 | 5.43 |
| Condition 1 | 3 | Adjacent to arterial street | 88 | 3.1 |
| Condition 1 | 4 | Adjacent to North-South Railroad | 49 | 1.73 |
| Condition 1 | 5 | Near positive off-site feature--park, greenbelt, etc. | 38 | 1.34 |
| Condition 2 | 1 | Normal | 2808 | 98.98 |
| Condition 2 | 2 | Adjacent to feeder street | 13 | 0.46 |
| Condition 2 | 3 | Adjacent to arterial street | 5 | 0.18 |
| Condition 2 | 4 | Adjacent to positive off-site feature | 4 | 0.14 |
| Condition 2 | 5 | Near positive off-site feature--park, greenbelt, etc. | 3 | 0.11 |
| Electrical | 1 | Standard Circuit Breakers & Romex | 2603 | 91.75 |
| Electrical | 2 | Fuse Box over 60 AMP and all Romex wiring (Average) | 180 | 6.34 |
| Electrical | 3 | 60 AMP Fuse Box and mostly Romex wiring (Fair) | 45 | 1.59 |
| Electrical | 4 | 60 AMP Fuse Box and mostly knob & tube wiring (poor) | 7 | 0.25 |
| Electrical | 5 | &lt;NA> | 2 | 0.07 |
| Exter Cond | 1 | Typical/Average | 2474 | 87.2 |
| Exter Cond | 2 | Good | 288 | 10.15 |
| Exter Cond | 3 | Fair | 60 | 2.11 |
| Exter Cond | 4 | Excellent | 12 | 0.42 |
| Exter Cond | 5 | Poor | 3 | 0.11 |
| Exter Qual | 1 | Typical/Average | 1726 | 60.84 |
| Exter Qual | 2 | Good | 976 | 34.4 |
| Exter Qual | 3 | Excellent | 104 | 3.67 |
| Exter Qual | 4 | Fair | 31 | 1.09 |
| Exterior 1st | 1 | Vinyl Siding | 1010 | 35.6 |

(156 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-92ec-7195-8067-0390f3cd73c3 |
| checksum | v2:c4c7ea8f52dbab91d0cedfc1c2f8bb61f12dcfdfb108f83258a344d3e20b1f72 |
| built_at | 2026-12-14T02:59:24+00:00 |
| path | ames_housing/01a2727d-92ec-7195-8067-0390f3cd73c3 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
