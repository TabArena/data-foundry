---
report_format: data-foundry-report-v2
unique_name: noaa_afsc_bottom_trawl_survey_cpue
container_format: 2
checksum: v2:2d9c79987704eb06f5c467e1c5d87bbac878f111f004c069bbbb8f0246fbb1e6
build:
  uuid: 01a27284-3edc-7f51-a1df-a2d51405f7f8
  checksum: v2:2d9c79987704eb06f5c467e1c5d87bbac878f111f004c069bbbb8f0246fbb1e6
  built_at: '2026-12-14T03:06:44+00:00'
  path: noaa_afsc_bottom_trawl_survey_cpue/01a27284-3edc-7f51-a1df-a2d51405f7f8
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
  n_rows: 391044
  n_features: 9
  dtypes:
    category: 4
    datetime64[ns]: 1
    float64: 5
    int64: 1
  n_test_dataset_rows: null
task:
  target: log1p_cpue_no_km2
  problem_type: regression
  metric: mean_group_normalized_rmse
  metric_origin: stand_in
  scoring_columns:
  - taxon_group
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Expanding-window temporal splits by survey year: nine test windows of two
    calendar years (2025-2026 back to

    2009-2010; the 2019-2020 window holds only 2019, as no survey ran in 2020), newest
    first, each trained on every

    earlier survey, without a gap (Andrej, 2026-11-02: "no need to do five years.
    Also no planning gap is

    required"). Two years is the survey cycle: since 2005 the Gulf of Alaska is surveyed
    in odd years and the

    Aleutians in even years, beside the yearly eastern Bering Sea shelf, so each window
    holds the EBS shelf, the GOA

    and, except 2019, the AI; the slope survey ended in 2016, and the northern Bering
    Sea runs in some years (2010,

    2017, 2019, 2021-2023, 2025). Nine windows, more than the three an IID split of
    this size would get (SPLIT-15);

    the oldest trains on 54% of the rows, and a tenth (2007-2008) would train on 49%.
    No gap, an exception to

    SPLIT-10: the 2022 review states no delay between a survey and its use, only the
    surveys it used (1982-2019,

    TM-459, p. 3), and FOSS held the hauls of the 2026 summer by 30 October 2026,
    so a model refit after each

    two-year survey cycle has every earlier survey when the next cycle starts; the
    cycle''s second year is predicted

    a season after the model''s newest data (42.6% of the test hauls). All rows of
    a haul share its date, so a haul''s

    taxa stay on one side. The source scored its models on hauls held out at random
    (Laman et al. 2017, p. 16;

    TM-459, p. 20); the windows ask how a model holds up on the next survey cycle
    instead, as the same team tests

    its models by retrospective forecasts (Barnes, Essington, Pirtle et al. 2022,
    Ecography e06189), and the 2022

    review "assessed the forecasting accuracy of the 2017 SDM approach" (TM-459, p.
    3). Most test hauls are at a

    station seen in training (all of the eastern Bering Sea grid; Gulf of Alaska stations
    are drawn anew for each

    survey).'
  n_train:
    min: 211119
    max: 373005
  n_test:
    min: 11624
    max: 25604
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    task_target_value_dominant: '52% zeros: hauls that caught none of the row''s taxon
      (Andrej, 2026-11-03: zero-inflated targets are natural for these tasks and a
      core challenge).'
decisions:
- 'The 11 taxa: where each is caught'
- The 2025 GOA hauls are placed in the strata of the 1984 design
- The performance code is dropped as a feature
- The tow's effort is dropped; the cut is claimed for walleye pollock and, to a lesser
  degree, Pacific cod
---

# noaa_afsc_bottom_trawl_survey_cpue

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log1p_cpue_no_km2`, scored with `mean_group_normalized_rmse` on temporal splits by `date`. 391,044 rows and 9 features. Source: GOV Website (2026).

Built as `01a27284-3edc-7f51-a1df-a2d51405f7f8` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How many fish of a given groundfish species per square kilometre does a summer bottom-trawl haul catch at a place in Alaskan waters in a given survey year, given the species, the place, its depth and that year's temperatures there?

**Use case.** At each five-year review of essential fish habitat, NOAA's Alaska Fisheries Science Center fits habitat models to its trawl surveys and maps, species by species, where each managed species is abundant; the maps decide which waters are described as its essential habitat.

**One row.** One standard haul of AFSC's summer bottom-trawl surveys (eastern and northern Bering Sea shelf, Bering Sea slope, Gulf of Alaska, Aleutian Islands), 1982-2026, and one of 11 groundfish taxa: each haul appears once per taxon; 52% of the rows are zero catches.

**Predicted.** The haul's catch of the row's taxon in numbers per square kilometre swept, zero when none was caught (shipped as log1p; scored after the inverse).

**Known at prediction time.** The prediction is for a species at a place in a given survey year, under that year's conditions. Known: the taxon, the survey region and design stratum, the position, the date, the depth, and that year's bottom and surface temperatures at the place, given by the readings taken during the haul; not the vessel or the hour.

**What the test data stands for.** Nine two-year windows of survey years (2025-2026 back to 2009-2010), each trained on every earlier survey and holding the eastern Bering Sea shelf, the Gulf of Alaska and, except 2019, the Aleutians; a model refit after each two-year survey cycle is tested on the next cycle.

**Our changes to the source.** We chose 11 taxa (three of them groups the survey does not tell apart reliably), made one row per haul and taxon with zero for no catch, put the Gulf of Alaska hauls of 2025 in the strata used before that year's redesign, and left out the tow's gear and effort (the label's denominator) and the vessel and hour.

> **Use case fit: approximate (a stand-in with a known gap).** The review fits one model per species, region and life stage, with habitat layers the tables do not ship (sediment, currents, slope), and maps raster cells from long-term mean temperatures; here one table holds 11 taxa with the taxon as a feature, scored at each haul's own readings in later survey years.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/noaa_afsc_bottom_trawl_survey_cpue.md`](../../../../curation/records/noaa_afsc_bottom_trawl_survey_cpue.md)
- The original source: <https://www.fisheries.noaa.gov/foss/f?p=215:28>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/noaa_afsc_bottom_trawl_survey_cpue/`. To get them:

```text
The FOSS (Fisheries One Stop Shop) REST tables of the AFSC Groundfish Assessment Program, paged 10,000 rows at
a time (needs curl and jq). Downloaded 2026-10-30 (HAUL, SPECIES), 2026-11-01 (CATCH of rex sole) and
2026-11-02 (CATCH of the other 16 species codes, one query per code: FOSS refuses `$in`); FOSS is
updated after every survey season, so a later download holds more years. The 2026 catches were not yet rated
at download: compare with a fresh download before a build (curation notes).

The survey strata: GAP's GeoPackage of survey strata from its R package akgfmaps (GPL >= 2; only the derived
stratum codes ship), at a pinned commit, downloaded 2026-11-01. Only the Gulf of Alaska strata of the 1984
design (layer `survey_strata`, `SURVEY_DEFINITION_ID` 47, `DESIGN_YEAR` 1984) are read.

mkdir -p local-data-warehouse/noaa_afsc_bottom_trawl_survey_cpue && cd local-data-warehouse/noaa_afsc_bottom_trawl_survey_cpue
fetch() {  # fetch <table> <file prefix> <q JSON>
    off=0; i=0
    while :; do
        f=$(printf "%s_%04d.json" "$2" "$i")
        curl -fsSG "https://apps-st.fisheries.noaa.gov/ods/foss/$1/" --data-urlencode "limit=10000" \
            --data-urlencode "offset=$off" --data-urlencode "q=$3" -o "$f"
        [ "$(jq .hasMore "$f")" = true ] || break
        off=$((off + $(jq '.items | length' "$f"))); i=$((i + 1))
    done
}
fetch afsc_groundfish_survey_haul haul '{"$orderby":{"hauljoin":"asc"}}'
for code in 21740 21720 20510 10120 10200 10180 10115 30020 10110 10111 10112 10260 10261 10262 10130 10140 \
        10129; do
    fetch afsc_groundfish_survey_catch "catch_$code" '{"species_code":'"$code"',"$orderby":{"hauljoin":"asc"}}'
done
fetch afsc_groundfish_survey_species species '{"$orderby":{"species_code":"asc"}}'
AKGFMAPS=https://raw.githubusercontent.com/afsc-gap-products/akgfmaps/1fcc7fa598e66a13cdca95be407e1f93c11f50d3
curl -fsSL -o afsc_bts_strata.gpkg "$AKGFMAPS/inst/extdata/afsc_bts_strata.gpkg"
echo "1319eb3485c9ee75be96dcbfa5cba44c9d43374d1a8e6a74b7dadfdd62e6fb27  afsc_bts_strata.gpkg" | sha256sum -c
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/noaa_afsc_bottom_trawl_survey_cpue   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/noaa_afsc_bottom_trawl_survey_cpue   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://www.fisheries.noaa.gov/foss/f?p=215:28 |
| year | 2026 |
| domain | biology & life sciences |
| license | Public Domain |
| data_tags | Non-IID, Temporal, Spatial |
| reference | afsc_gap_foss_2026 |
| rows x columns | 391,044 x 11 |
| task.target | log1p_cpue_no_km2 |
| task.problem_type | regression |
| task.metric | mean_group_normalized_rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | date |

**Metric**

| field | value |
|---|---|
| name | `mean_group_normalized_rmse` (custom; takes value; lower is better) |
| origin | stand_in: a stand-in for the source's metric, which cannot be computed |
| original | RMSE of predicted against observed numerical abundance at the trawl stations, cross-validated, by which the 2022 EFH review selects and weights its habitat models, one model and one RMSE per species and life stage (also reported: Spearman's rho, ROC AUC, Poisson deviance explained) |
| reference | https://repository.library.noaa.gov/view/noaa/48659 |
| definition | Per taxon, RMSE of the catch in numbers per km^2 swept over the test rows, after the inverse of log1p, divided by the standard deviation of the taxon's true catches in the window (ddof 0); the mean over the 11 taxa, lower is better (equal to the mean over taxa of sqrt(1 - R^2) on counts). A taxon whose catches do not vary in a window is left out; none is in the nine windows. |
| reason | One table holds 11 taxa, so the source's RMSE per species is 11 numbers; pooled into one RMSE, walleye pollock and rock sole hold 79-93% of the squared error and the score picks the model worst for the other maps. Each taxon's RMSE over its spread, averaged, keeps the source's RMSE within a taxon (a fixed divisor ranks models as RMSE does) and gives each species' map one vote. |
| inputs | group: `taxon_group` |
| target scale | ships on the `log1p` scale for modelling; scored on the original scale after the inverse of `log1p` |

**Scoring columns**

Kept in the frame for the metric; do not use them as features. Drop them from the inputs (`feature_columns(container)`), then pass the test rows' values to the scorer (`data_foundry.metrics.scorer(container)(y_test, y_pred, test_idx)`).

| column | role | how the metric uses it | model input |
|---|---|---|---|
| `taxon_group` | group | mean_group_normalized_rmse: a copy of the feature taxon (11 taxa): the metric divides each taxon's RMSE by the spread of its true catches in the window and averages the 11; taxon itself stays a feature | never a feature |

<details>
<summary>Feature types: 4 categorical, 0 string, 1 datetime</summary>

- categorical (4): `taxon`, `srvy`, `stratum`, `taxon_group`
- string (0): none
- datetime (1): `date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{afsc_gap_foss_2026,
  author = {{NOAA Fisheries Alaska Fisheries Science Center, Groundfish Assessment Program}},
  title = {Fisheries One Stop Shop public data: {RACE} division bottom trawl survey data query
           (tables {AFSC\_GROUNDFISH\_SURVEY\_HAUL}, {AFSC\_GROUNDFISH\_SURVEY\_CATCH},
           {AFSC\_GROUNDFISH\_SURVEY\_SPECIES})},
  year = {2026},
  howpublished = {\url{https://www.fisheries.noaa.gov/foss/f?p=215:28}},
  note = {Public domain; accessed 2026-10-30 to 2026-11-02}
}
```

</details>

## Sample rows

The first 5 of 391,044 rows of the final frame (the oldest rows: the frame is sorted by `date`). Cells are cut at 40 characters.

| log1p_cpue_no_km2 | taxon | srvy | stratum | latitude | bottom_temperature_c | surface_temperature_c | depth_m | date | longitude_east | taxon_group |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Hippoglossoides (flathead sole and Beri… | EBS | EBS-10 | 57.6717 | -0.6 | 1.1 | 38 | 1982-05-29 00:00:00 | 201.64 | Hippoglossoides (flathead sole and Beri… |
| 0 | walleye pollock | EBS | EBS-10 | 58.015 | 0.5 | 2.3 | 37 | 1982-05-29 00:00:00 | 201.683 | walleye pollock |
| 0 | shortspine thornyhead | EBS | EBS-10 | 58.015 | 0.5 | 2.3 | 37 | 1982-05-29 00:00:00 | 201.683 | shortspine thornyhead |
| 0 | shortspine thornyhead | EBS | EBS-10 | 56.685 | 0.7 | 2.8 | 40 | 1982-05-29 00:00:00 | 200.24 | shortspine thornyhead |
| 0 | Hippoglossoides (flathead sole and Beri… | EBS | EBS-10 | 58.015 | 0.5 | 2.3 | 37 | 1982-05-29 00:00:00 | 201.683 | Hippoglossoides (flathead sole and Beri… |

## Curation notes

We start with the FOSS tables HAUL (35,561 standard hauls, 1982-2026) and CATCH of 17 species codes (201,859 positive catches) from NOAA AFSC's Groundfish Assessment Program, and with GAP's survey strata (akgfmaps), for the Gulf of Alaska strata of the 1984 design. One row per haul and taxon: 391,044 rows.

- Prediction point: a species at a place in a given survey year, under that year's conditions. At an essential fish habitat (EFH) review, AFSC fits habitat models to the surveys up to about two years before the review (the 2017 review used 1982-2014, Laman et al. 2017, p. 5; the 2022 review 1982-2019, Laman et al. 2022, NOAA-TM-AFSC-459, p. 3), its maps stand until the next review, due "at least every 5 years" (50 CFR 600.815(a)(10), quoted in TM-459, p. 2), and the next review checks the earlier models against the surveys that followed (TM-459, p. 3). Known for the species, place and year: the taxon, the region and design stratum, the position, the date, the depth, and that year's bottom and surface temperatures there, given by the readings taken during the haul. The readings stand in for the year's temperature field, as in the same team's forecasts, which use year-specific bottom temperature kriged onto the tow locations and a 1-km grid (Barnes, Essington, Pirtle et al. 2022, Ecography e06189); the review's maps use long-term means instead ("Rasterized 38-year averages of habitat covariates", TM-459, p. 8). The readings gave no measured gain on rex sole alone: mean R^2 on log1p 0.695 with them and 0.702 without (untuned LightGBM, 3 seeds, the earlier three five-year windows), and a training-years climatology (the 10 nearest training hauls) in their place on the test hauls moves each window by -0.003 to +0.011. Position, depth and bottom temperature are the source's trawl-model covariates (TM-459, Table 3); region, stratum, date and surface temperature are ours. The review fits one model per species; here one table holds 11 taxa with the taxon as a feature (Andrej, 2026-11-02: "add species as a feature and use multiple species as samples"), in the way sat11_hand_algo_runtime ships instance and algorithm rows as an alternative to multi-target modelling.
- Taxa (Andrej, 2026-11-02, from the AI's proposal, with flathead sole grouped on its second suggestion: "I follow your suggestions"): walleye pollock, Pacific cod, sablefish, Pacific halibut, rex sole, Dover sole, Greenland turbot, shortspine thornyhead, Atheresthes (arrowtooth flounder 10110, unidentified Atheresthes 10111, Kamchatka flounder 10112), Lepidopsetta (unidentified rock sole 10260, northern 10261 and southern rock sole 10262) and Hippoglossoides (flathead sole 10130, Bering flounder 10140, unidentified Hippoglossoides 10129). Four criteria, none a model score: the survey identified the taxon reliably over 1982-2026; the bottom trawl samples it as the survey intends; it is a managed groundfish with an EFH map; it is caught in more than one region. The three groups join species the survey does not tell apart reliably, in time or by region. Code 10111 carries Atheresthes up to 1991 (2,563 of its 2,566 catches) and arrowtooth and Kamchatka flounder start in 1992 (Laman et al. 2017, p. 7); 10260 carries rock sole up to 1995 and northern and southern rock sole start in 1996; FOSS rates flathead sole moderate confidence in every eastern and northern Bering Sea catch of 1982-2025 (12,309 of 12,576; high in the Gulf, the Aleutians and on the slope), where it is told apart from Bering flounder (4,296 catches, all in the Bering Sea, moderate or unrated). As groups, their zeros are absences. Left out: Pacific ocean perch and Atka mackerel, schooling fish off the bottom whose catch sits in a few hauls (10 hauls hold 41% and 40% of each one's squared deviation, together 79% of the variance on counts of the 22 species screened); the Alaska, Aleutian and Bering skates (named to species from 1999); big skate and giant octopus (3.7% and 6.4% of hauls); the sculpins and yellow Irish lord (no fishery). The screen of 22 species counted presence over all years, test windows included (CLEAN-8); the criteria use the identification record and the survey's design, not those counts. Presence by taxon: 12.3% (Greenland turbot) to 82.4% (walleye pollock) of hauls; the table by region is in the decisions. Untuned LightGBM on the nine windows: mean R^2 on log1p per taxon 0.44 (Greenland turbot) to 0.76 (shortspine thornyhead). Identification otherwise: every catch of 1982-2025 of the other codes is rated high confidence, except arrowtooth and Kamchatka flounder (moderate in 31% and 57%, absorbed by the group) and 1.9% of southern rock sole. The 3,968 catches of 2026 are not yet rated.
- Zeros (52.0% of the rows; a zero-inflated target, not a cap or a placeholder): CATCH holds positive catches only (no row with zero weight), so a haul without a row for a taxon caught none of it, the source's own zero fill (gap_products documentation, "Access via API and R", sec. 10.2, "Create zero-filled data": missing CPUE set to 0 after joining HAUL and CATCH).
- Target: numbers per square kilometre swept (`cpue_nokm2`), as the 2022 review models numerical abundance (with an area-swept offset) instead of the 2017 memo's fourth-root CPUE (TM-459, pp. 16-17), shipped as `log1p_cpue_no_km2`; a group's catch is the sum over its codes. The 127 haul and taxon rows with a catch weighed but not counted (128 catches) have no numerical CPUE and leave (CLEAN-15).
- Hauls: all 35,561 are the survey's satisfactory hauls (every performance code is 0 or positive); the 2,659 with a positive code (satisfactory with a noted minor problem) stay, as the survey and the source use them. The code itself is dropped: recorded after the tow about the tow, and presence differs by it (rex sole on the slope 52.2% with code 0, 29.7% with a positive code; within strata 45.9% against 40.8%, so part of the gap is the tow, not the place; the decisions show the share for every taxon).
- Effort, the survey's exposure: the target is the catch per square kilometre swept (CPUE), into which the source folds the area swept (distance fished times net width), the rate per unit of effort (MET-14); `_clean` asserts that the CPUE times the haul's area swept rebuilds the count of every counted catch (201,731, to 1.6e-4). The planned effort is the standard tow, 30 minutes in the Bering Sea (median 0.50 to 0.52 h in each of its three surveys) and 15 minutes in the Gulf of Alaska from 1996 and the Aleutians from 1997 (median 0.27 h; 30 minutes before), so it reaches the models through the region and the date. The realized effort (`distance_fished_km`, `duration_hr`, `net_width_m`, `net_height_m`, `area_swept_km2`, the end position) is dropped whatever it scores: a place in a survey year has no tow (USE-3), and the area swept is the target's denominator (LEAK-41). The shipped features carry it only through the place and the year, the risk selection LEAK-41 allows: they predict the realized area swept over its region-year median at R^2 0.10 and tell the short tows apart at ROC AUC 0.75 (review panel, 2026-11-06). As free features these columns gain under an L2 fit on log1p 0.0028 of the metric in the exposure study of 2026-11-05 (1.9% of untuned LightGBM's skill over the taxon means) and 0.0004 in the panel's rerun (better in 3 of 5 windows in each), and under a Poisson fit -0.006 in the study (better in 1 of 5 windows) and +0.013 in the rerun (better in 4 of 5; per window -0.007 to +0.033); LEAK-41 decides on the worse, about 0.013. A model on 1/area swept beside the taxon scores 1.031-1.046 against 1.039-1.057 for the taxon alone, a gain of 0.007-0.013, and beside the taxon, region and year 1.016-1.034 against 1.027-1.041, a gain of 0.004-0.012, where the honest LightGBM scores 0.90-0.93 (untuned LightGBM on log1p, the five newest windows); the free effort columns gain more under Poisson in single windows (+0.033, +0.020), so this score bounds no leak here. The score is unweighted over the hauls, as the source's RMSE over stations (TM-459, p. 21): no area-swept weight, since the decision is per cell of an equal-area map (MET-15, as the remedy of the leak rules' Cases row on an amount at risk cut short by the outcome states for this case since 2026-11-08: the rate scored unweighted, no sample weight declared, the notes naming the cut's bias, which the tow-cut bullet does), and no design weight, since EFH is not a population estimate (MET-16). The hauls are not equal-area (the Aleutians have about 8 times the EBS shelf's hauls per km^2), and a stratum-area design weight ranks the models alike (Kendall tau 0.81-1.00 and the same winner in 4 of 4 windows; 7 untuned models, the four newest windows).
- The tow cut: short tows (under 0.75 of the median duration of their region and year; 1,699 of 35,561 hauls) are set against the mean of their stratum and year on log1p numbers per km^2 (the decision "The tow's effort is dropped"). Over all hauls walleye pollock's lie 0.36 above their cells, the other taxa's -0.36 to +0.08, and on the EBS shelf its tows under 0.4 h (831) average 8.33 log1p kg per km^2 against 7.35 at full length; where a short tow catches a taxon, the density is higher for 9 of 11 taxa by the plain means and for all 11 within their cells (pollock 0.55, the others 0.00 to 0.25). Against an area-only null (each short tow's count redrawn 20 times as a binomial thinning of a random full tow of its cell, by the ratio of their areas swept), pollock stands far above it (+0.357 against -0.070 over all hauls, 0.551 against 0.070 with a catch) and Pacific cod above it too, by about 4 and 9 standard deviations of the null, its gap largest on the EBS shelf and the slope, where pollock's is; with a catch, Pacific halibut, sablefish, shortspine thornyhead and rock sole also sit 2.4 to 3.9 standard deviations above it, while for Atheresthes, Dover sole, Greenland turbot, Hippoglossoides and rex sole the smaller area swept explains the gap. Over all hauls the flatfish fall below the null (Hippoglossoides -0.360 against -0.039), so short tows land at other places within a cell than full tows: a stop on a large catch is the likely reading for pollock and, to a lesser degree, Pacific cod, not isolated from where the tow was (the CC of 2026-11-08 below). Pooled, pollock's excess reads alike on both sides of the split (+0.35 to +0.40 on each training side, +0.30 over the nine test windows), but the +0.36 and the 831 EBS tows rest mostly on the EBS hauls of 1989-2008 (+0.71), training rows in every window; since 2009 the EBS shelf shows +0.07, and in the test years the excess is in the Aleutians (+0.39) and the Gulf of Alaska (+0.73). In the test years (2009 on) short tows are 3.4% of each taxon's rows and hold 14.0% of pollock's squared deviation from its mean on numbers per km^2, 10.1% of Greenland turbot's and 7.0% of shortspine thornyhead's (the other taxa 3% or less): their weight in the score, not the bias of a stop, as turbot's gap is within the area effect and short tows are commoner at depth (6.7% at 500 m and deeper, 3.3% at 0-50 m). No feature carries the cut (LEAK-10), the rows stay, since no model is trained or scored on rows selected by the realized effort (LEAK-41), and the unweighted CPUE keeps the bias of the cut tows, as NOAA's design-based index does, which averages the hauls' CPUE with equal weight in each stratum (gapindex, "Background equations").
- Dropped, the vessel and the time of day (`date_time` kept as the date): a place in a survey year has neither; they describe the sampling event.
- Dropped, identifiers and copies: `hauljoin` (the join key), `cruisejoin`, `cruise`, `haul`, `station` (the position columns hold the place), `survey`, `survey_name` and `survey_definition_id` (copies of `srvy`), `year` (the date's year).
- `stratum` is built as region plus stratum number (`EBS-31`): 18 of the 128 stratum numbers are used by two surveys for different areas.
- Anomaly, repaired: the Gulf of Alaska survey was restratified for 2025 (23 new stratum numbers, none shared with the 59 of 1990-2023), so the 431 GOA hauls of 2025, 10.2% of the newest test window, carried a stratum no training row has. They are placed in the strata of the 1984 design by their start position, with GAP's own polygons (akgfmaps `inst/extdata/afsc_bts_strata.gpkg`, layer `survey_strata`, survey definition 47, design year 1984: the same 59 numbers as FOSS; only the derived codes ship). Every 2025 haul falls inside one polygon; on the 10,878 earlier GOA hauls the join returns FOSS's stratum for 95.5% (the start position lies near a boundary for the rest). Measured on rex sole alone, with the earlier five-year windows, untuned LightGBM (3 seeds) on the newest window: R^2 on log1p 0.607 with the 2025 codes, 0.726 with the hauls placed, 0.715 without the column (on the 2025 GOA hauls -0.57, 0.51 and 0.48); the older windows score 0.723 and 0.634 with the column, 0.711 and 0.628 without. The older hauls are not mapped onto the 2025 design, which was built on survey densities that overlap the test windows.
- `longitude_east` is the start longitude in degrees east (0-360): the Aleutian survey crosses 180 degrees (2,567 hauls west of it), where the signed longitude jumps from +180 to -180.
- `depth_m`: in 1993-95 the depth is the headrope depth, without the net height (TM-459, p. 8), a median 1.25 m shallower at the EBS stations than from 1996 on. These are training rows in every window and stay as published.
- Missing bottom (4.5%) and surface (2.4%) temperatures stay missing.
- Note: the newest season is provisional. FOSS has not yet rated the 2026 catches (all 3,968 of the 11 taxa lack a `taxon_confidence`), though the 722 hauls of 2026 (44% of the newest window) match a full season (EBS 350 of 350 stations). Before a build, compare with a fresh download: if the 2026 rows change, build from the newer download or end the newest window at 2025. The lower EBS presence of rex sole in 2026 (0.169 against 0.209-0.293 in 2018-2025) alone is no reason to cut. Andrej kept 2026 with this check on 2026-11-09 (as implemented).
- Metric: the source's RMSE on numbers per km^2, taken per taxon and given one vote per species' map (Andrej, 2026-11-02, "Let's do RMSE", then "I follow your suggestions": the AI's option (c)). The review draws one EFH map per species: the places with a predicted chance of a catch of at least 5%, cut into the areas holding 95%, 75%, 50% and 25% of the species' predicted abundance (TM-459, pp. 27-28; EFH is "the area inhabited by 95% of a species' population", NMFS 2005, quoted p. 1). Pooled into one RMSE on counts, walleye pollock and rock sole held 79-93% of an untuned model's squared error in every window (pollock 34-84%), seven taxa under 1% each, and the pooled score picked LightGBM fit on raw counts, whose error per taxon is 1.72 times the taxon's spread (0.92 for LightGBM on log1p, 1.08 for each taxon's training mean). `mean_group_normalized_rmse` divides each taxon's RMSE by the spread of its true catches in the window: within a taxon a fixed divisor ranks models as RMSE does, so only the equal weight per taxon is ours. On the nine windows LightGBM on log1p scores 0.90-0.93 and beats the taxon means (1.01-1.23) in all nine; Poisson LightGBM scores 0.88-1.24 (two runs, five windows each). `taxon` stays a feature, and its copy `taxon_group` is the metric's group, a scoring column (MET-2 as reworded on 2026-11-05; CC below). Every taxon has a varying catch in every window, so none is left out. From 2017 on Greenland turbot is scored without the slope survey (ended 2016; 70% of its hauls caught the species) and on smaller EBS catches: its spread in a test window is 12-35 per km^2, against 162-543 before.
- Not shipped: the catch of other species in the same haul (unknown at a place nobody sampled, though the 2017 models used concurrent coral, sponge and sea-whip presence, p. 14), and the source's raster covariates (sediment, currents, tides, slope, ocean colour), which FOSS does not hold.
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): what each haul measured beyond the target, which a place nobody sampled lacks: the catch's count and weight (`count`, `weight_kg`, `cpue_kgkm2`) and its `taxon_confidence`, the tow's realized effort (`area_swept_km2`, `distance_fished_km`, `duration_hr`, `net_width_m`, `net_height_m` and the end position; the source fits the counts with an area-swept offset), the vessel, the time of day and the performance code (positive for 2,659 of the 35,561 hauls). AFSC holds them for its surveyed hauls when it fits, but not for a place it maps. They would need a training-only role (for the area swept, an offset or a weight in training alone), which the format does not have yet (MET-14, LEAK-41, MET-16), so they stay out for now.
- Note: the source fits each region and each life stage (by length) apart; FOSS's CATCH has no lengths, so the target counts all sizes, and one table holds all regions with `srvy` as a feature.
- Anomaly: the timestamps end in "Z" but are local times (Alaska time, AKDT, in GAP's column metadata; hauls run from 05:00 to 23:00); only the date is used. The EBS shelf survey has 350 stations from 2024 (376 before).
- CC (2026-11-06, Lennart): the effort and the group, resolved. `taxon` stays a feature and its copy `taxon_group` is the group the metric reads, a scoring column (MET-2 as reworded on 2026-11-05); the tow's effort stays out, the cut is claimed for walleye pollock only, and the score stays unweighted on the density (USE-3, LEAK-10, LEAK-41, MET-15). Supersedes the metric's reading of the feature `taxon` (Andrej, 2026-11-02, under MET-2 as amended then) and the note that the tow length responds to the catch, measured on pollock and read for every taxon: the exposure study of 2026-11-05 found the densities of short tows that catch a taxon higher for nearly every taxon, which a smaller area swept explains, while over all hauls only pollock's short tows stand well above their cells (+0.36 on log1p, the others -0.36 to +0.08). The scores do not change: the copy holds the same values.
- CC (2026-11-08, Lennart): the cut's species, resolved, "Pollock and, to a lesser degree, Pacific cod": the cut claimed for pollock and, to a lesser degree, Pacific cod; the stop is the likely reading, not isolated. Supersedes the claim of the CC of 2026-11-06 (Lennart) above that the cut shows for walleye pollock only: against an area-only null Pacific cod's short tows stand about 4 standard deviations above it over all hauls and 9 with a catch (the tow-cut bullet). Features, rows and scores do not change.
- CC (2026-11-08, Lennart): the leak rules' remedy, resolved, "A clause in the row's remedy": the leak rules' Cases row on an amount at risk cut short by the outcome (LEAK-10, LEAK-7, LEAK-41) states the case in its remedy: where the decision is per unit of an equal-area map, the rate is scored unweighted and no sample weight is declared (MET-15), the notes naming the cut's bias; this dataset (the area swept released and left out as a weight, the cut not located row by row) and wadden_sea_sibes_macoma_abundance are its cases. An application of MET-15, not an exception; nothing changes in the data or the score.
- CC (2026-11-09, Andrej): the window layout, resolved, "Go ahead" on the consistency check's (a): the nine two-year windows stay, each fitted once; the split text, the no-gap sentence of the splits comment and the record's exception to SPLIT-10 now name a refit after each two-year survey cycle, not after each season, since each window's second year (42.6% of the test hauls) is predicted without the season before it. Rows, split and score do not change.

## Splits

Expanding-window temporal splits: 9 test window(s) of 2 years, starting at 2025, 2023, 2021, 2019, 2017, 2015, 2013, 2011, 2009, newest first; train is all earlier data. The test windows by `date`, as listed: 2025-05-27 to 2026-08-04 (18,039 test, 373,005 train rows); 2023-05-21 to 2024-08-05 (18,386 test, 354,619 train rows); 2021-05-23 to 2022-08-20 (21,601 test, 333,018 train rows); 2019-05-23 to 2019-08-20 (11,624 test, 321,394 train rows); 2017-05-27 to 2018-08-08 (20,349 test, 301,045 train rows); 2015-05-26 to 2016-08-09 (23,243 test, 277,802 train rows); 2013-05-29 to 2014-08-08 (18,795 test, 259,007 train rows); 2011-05-22 to 2012-08-11 (22,284 test, 236,723 train rows); 2009-05-22 to 2010-08-11 (25,604 test, 211,119 train rows).

Expanding-window temporal splits by survey year: nine test windows of two calendar years (2025-2026 back to
2009-2010; the 2019-2020 window holds only 2019, as no survey ran in 2020), newest first, each trained on every
earlier survey, without a gap (Andrej, 2026-11-02: "no need to do five years. Also no planning gap is
required"). Two years is the survey cycle: since 2005 the Gulf of Alaska is surveyed in odd years and the
Aleutians in even years, beside the yearly eastern Bering Sea shelf, so each window holds the EBS shelf, the GOA
and, except 2019, the AI; the slope survey ended in 2016, and the northern Bering Sea runs in some years (2010,
2017, 2019, 2021-2023, 2025). Nine windows, more than the three an IID split of this size would get (SPLIT-15);
the oldest trains on 54% of the rows, and a tenth (2007-2008) would train on 49%. No gap, an exception to
SPLIT-10: the 2022 review states no delay between a survey and its use, only the surveys it used (1982-2019,
TM-459, p. 3), and FOSS held the hauls of the 2026 summer by 30 October 2026, so a model refit after each
two-year survey cycle has every earlier survey when the next cycle starts; the cycle's second year is predicted
a season after the model's newest data (42.6% of the test hauls). All rows of a haul share its date, so a haul's
taxa stay on one side. The source scored its models on hauls held out at random (Laman et al. 2017, p. 16;
TM-459, p. 20); the windows ask how a model holds up on the next survey cycle instead, as the same team tests
its models by retrospective forecasts (Barnes, Essington, Pirtle et al. 2022, Ecography e06189), and the 2022
review "assessed the forecasting accuracy of the 2017 SDM approach" (TM-459, p. 3). Most test hauls are at a
station seen in training (all of the eastern Bering Sea grid; Gulf of Alaska stations are drawn anew for each
survey).

9 repeat(s) x 1 fold(s) with seed 4267; train 211,119 to 373,005 rows, test 11,624 to 25,604 rows. Prediction horizon: 2 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 373005 | 18039 | 1982-05-29 00:00:00 | 2024-08-05 00:00:00 | 2025-05-27 00:00:00 | 2026-08-04 00:00:00 |
| 1 | 0 | 354619 | 18386 | 1982-05-29 00:00:00 | 2022-08-20 00:00:00 | 2023-05-21 00:00:00 | 2024-08-05 00:00:00 |
| 2 | 0 | 333018 | 21601 | 1982-05-29 00:00:00 | 2019-08-20 00:00:00 | 2021-05-23 00:00:00 | 2022-08-20 00:00:00 |
| 3 | 0 | 321394 | 11624 | 1982-05-29 00:00:00 | 2018-08-08 00:00:00 | 2019-05-23 00:00:00 | 2019-08-20 00:00:00 |
| 4 | 0 | 301045 | 20349 | 1982-05-29 00:00:00 | 2016-08-09 00:00:00 | 2017-05-27 00:00:00 | 2018-08-08 00:00:00 |
| 5 | 0 | 277802 | 23243 | 1982-05-29 00:00:00 | 2014-08-08 00:00:00 | 2015-05-26 00:00:00 | 2016-08-09 00:00:00 |
| 6 | 0 | 259007 | 18795 | 1982-05-29 00:00:00 | 2012-08-11 00:00:00 | 2013-05-29 00:00:00 | 2014-08-08 00:00:00 |
| 7 | 0 | 236723 | 22284 | 1982-05-29 00:00:00 | 2010-08-11 00:00:00 | 2011-05-22 00:00:00 | 2012-08-11 00:00:00 |
| 8 | 0 | 211119 | 25604 | 1982-05-29 00:00:00 | 2008-08-06 00:00:00 | 2009-05-22 00:00:00 | 2010-08-11 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows noaa_afsc_bottom_trawl_survey_cpue`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | May 2025 - Aug 2026 | 18039 | 0.954 | mean 3.048, median 0, p10 0, p90 8.127 | mean 3.148, median 0, p10 0, p90 8.287 | 0.297 | srvy (0.30), bottom_temperature_c (0.29), stratum (0.16) | 0 |
| 1 | May 2023 - Aug 2024 | 18386 | 0.907 | mean 3.136, median 0, p10 0, p90 8.205 | mean 3.104, median 0, p10 0, p90 8.252 | 0.252 | bottom_temperature_c (0.25), srvy (0.25), surface_temperature_c (0.15) | 0 |
| 2 | May 2021 - Aug 2022 | 21601 | 0.852 | mean 3.096, median 0, p10 0, p90 8.174 | mean 3.166, median 0, p10 0, p90 8.351 | 0.571 | srvy (0.57), stratum (0.31), bottom_temperature_c (0.22) | 0 |
| 3 | May 2019 - Aug 2019 | 11624 | 0.822 | mean 3.412, median 3.64, p10 0, p90 8.448 | mean 3.174, median 0, p10 0, p90 8.35 | 1.906 | surface_temperature_c (1.91), srvy (1.88), bottom_temperature_c (1.11) | 0 |
| 4 | May 2017 - Aug 2018 | 20349 | 0.77 | mean 3.155, median 0, p10 0, p90 8.225 | mean 3.122, median 0, p10 0, p90 8.29 | 0.507 | bottom_temperature_c (0.51), srvy (0.48), surface_temperature_c (0.28) | 0 |
| 5 | May 2015 - Aug 2016 | 23243 | 0.71 | mean 3.146, median 0, p10 0, p90 8.229 | mean 3.114, median 0, p10 0, p90 8.246 | 0.706 | surface_temperature_c (0.71), bottom_temperature_c (0.53), srvy (0.11) | 0 |
| 6 | May 2013 - Aug 2014 | 18795 | 0.662 | mean 3.101, median 0, p10 0, p90 8.239 | mean 3.136, median 0, p10 0, p90 8.326 | 0.37 | bottom_temperature_c (0.37), srvy (0.31), surface_temperature_c (0.19) | 0 |
| 7 | May 2011 - Aug 2012 | 22284 | 0.605 | mean 3.091, median 0, p10 0, p90 8.067 | mean 3.141, median 0, p10 0, p90 8.326 | 0.225 | surface_temperature_c (0.23), bottom_temperature_c (0.15), srvy (0.14) | 0 |
| 8 | May 2009 - Aug 2010 | 25604 | 0.54 | mean 2.957, median 0, p10 0, p90 8.015 | mean 3.189, median 0, p10 0, p90 8.386 | 0.543 | srvy (0.54), bottom_temperature_c (0.26), surface_temperature_c (0.21) | 0.0604 |

## Decisions

### 1. The 11 taxa: where each is caught

The share of hauls with a catch of each taxon by survey region: most zeros are habitat outcomes within a region, and every taxon is caught in more than one region (curation notes).

| taxon | AI | BSS | EBS | GOA | NBS |
|---|---|---|---|---|---|
| walleye pollock | 0.629 | 0.436 | 0.972 | 0.745 | 0.89 |
| Pacific cod | 0.672 | 0.238 | 0.96 | 0.633 | 0.706 |
| sablefish | 0.14 | 0.522 | 0.022 | 0.439 | 0 |
| Pacific halibut | 0.487 | 0.29 | 0.685 | 0.763 | 0.325 |
| rex sole | 0.387 | 0.491 | 0.195 | 0.668 | 0 |
| Dover sole | 0.096 | 0.14 | 0.01 | 0.497 | 0 |
| Greenland turbot | 0.069 | 0.701 | 0.194 | 0 | 0.032 |
| shortspine thornyhead | 0.208 | 0.636 | 0 | 0.255 | 0 |
| Atheresthes (arrowtooth and Kamchatka flounder) | 0.802 | 0.871 | 0.534 | 0.911 | 0.021 |
| Lepidopsetta (northern and southern rock sole) | 0.671 | 0.042 | 0.862 | 0.431 | 0.676 |
| Hippoglossoides (flathead sole and Bering flounder) | 0.329 | 0.496 | 0.856 | 0.554 | 0.655 |

### 2. The 2025 GOA hauls are placed in the strata of the 1984 design

GAP's polygons of the 1984 design, joined on the start position, hold every haul of the 2025 design; on the earlier GOA hauls the join returns FOSS's own stratum except where a tow starts near a boundary, so the column keeps one coding across the redesign.

| hauls of | hauls | inside a 1984 stratum | join gives FOSS's stratum |
|---|---|---|---|
| GOA 1990-2023 (1984 design) | 10878 | 0.999 | 0.955 |
| GOA 2025 (2025 design) | 431 | 1 | - |

### 3. The performance code is dropped as a feature

Share of hauls with a catch of each taxon by performance code: the code is recorded after the tow and the catch rate differs by it, so as a feature it would carry part of the outcome; the hauls themselves stay.

| taxon | code 0 | positive code |
|---|---|---|
| walleye pollock | 0.835 | 0.682 |
| Pacific cod | 0.789 | 0.652 |
| sablefish | 0.183 | 0.271 |
| Pacific halibut | 0.662 | 0.569 |
| rex sole | 0.379 | 0.408 |
| Dover sole | 0.179 | 0.24 |
| Greenland turbot | 0.126 | 0.093 |
| shortspine thornyhead | 0.128 | 0.236 |
| Atheresthes (arrowtooth and Kamchatka flounder) | 0.691 | 0.737 |
| Lepidopsetta (northern and southern rock sole) | 0.675 | 0.499 |
| Hippoglossoides (flathead sole and Bering flounder) | 0.676 | 0.406 |

### 4. The tow's effort is dropped; the cut is claimed for walleye pollock and, to a lesser degree, Pacific cod

Short tows (under 0.75 of the median duration of their region and year) against the mean of their stratum and year, in the cells that hold short and full tows: the share of hauls with a catch, and the log1p numbers per km^2 over all hauls and over the hauls with a catch. Short tows catch most taxa less often, and where they catch one its density is higher. Against a null that thins full tows of the same cell by the ratio of the areas swept, the smaller area explains the higher densities of five taxa, not of the other six; walleye pollock stands far above the null and Pacific cod above it, and a stop on a large catch is the likely reading for them, not isolated from where short tows land within a cell (curation notes).

| taxon | short tows | share with a catch | all hauls | hauls with a catch |
|---|---|---|---|---|
| walleye pollock | 1675 | -0.015 | 0.357 | 0.551 |
| Pacific cod | 1675 | -0.018 | 0.077 | 0.229 |
| sablefish | 1676 | -0.013 | -0.04 | 0.199 |
| Pacific halibut | 1676 | -0.051 | -0.102 | 0.249 |
| rex sole | 1675 | -0.054 | -0.276 | 0.093 |
| Dover sole | 1675 | -0.013 | -0.043 | 0.098 |
| Greenland turbot | 1676 | -0.026 | -0.092 | 0.168 |
| shortspine thornyhead | 1676 | -0.002 | 0.023 | 0.183 |
| Atheresthes (arrowtooth and Kamchatka flounder) | 1674 | -0.032 | -0.187 | 0.003 |
| Lepidopsetta (northern and southern rock sole) | 1674 | -0.022 | -0.061 | 0.124 |
| Hippoglossoides (flathead sole and Bering flounder) | 1676 | -0.063 | -0.36 | 0.049 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `task_target_value_dominant`: 52% zeros: hauls that caught none of the row's taxon (Andrej, 2026-11-03: zero-inflated targets are natural for these tasks and a core challenge).

## Data checks

### Feature summary

<details>
<summary>Show the table (11 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| taxon | category | 0 | 0 | 11 | shortspine thornyhead, Pacific halibut, Greenland turbot, sablefish, walleye po… |
| srvy | category | 0 | 0 | 5 | EBS, GOA, AI, BSS, NBS |
| stratum | category | 0 | 0 | 149 | EBS-31, EBS-61, EBS-10, EBS-41, EBS-20, EBS-42, EBS-50, EBS-43, GOA-11, GOA-31 |
| taxon_group | category | 0 | 0 | 11 | shortspine thornyhead, Pacific halibut, Greenland turbot, sablefish, walleye po… |
| date | datetime64\[ns\] | 0 | 0 | 2970 | 2007-06-26 00:00:00, 2005-06-11 00:00:00, 2003-07-07 00:00:00, 2005-06-21 00:00… |
| bottom_temperature_c | float64 | 17571 | 4.49 | 159 | 4.0, 4.1, 4.4, 4.2, 3.9, 4.3, 3.8, 4.6, 4.5, 3.7 |
| surface_temperature_c | float64 | 9436 | 2.41 | 185 | 7.0, 5.8, 7.4, 7.8, 5.6, 6.6, 5.4, 6.5, 5.5, 6.1 |
| latitude | float64 | 0 | 0 | 32588 | 57.3395, 58.326, 56.6602, 58.3272, 57.6828, 58.9893, 56.3458, 58.9878, 58.0068,… |
| longitude_east | float64 | 0 | 0 | 34667 | 195.9935, 199.666, 197.2322, 195.9962, 195.399, 194.7485, 195.4063, 192.834, 19… |
| log1p_cpue_no_km2 | float64 | 0 | 0 | 177490 | 0.0, 3.0914, 3.8248, 3.6536, 3.8522, 4.3582, 3.0873, 3.1585, 4.5752, 3.7871 |
| depth_m | int64 | 0 | 0 | 911 | 70, 68, 73, 71, 66, 75, 64, 95, 135, 77 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 51.99 | 0.527 | 0.182 | 12.645 | 1.02 | log1p | 1.14322e+06 | 3.37454e+06 | exponential |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| latitude | 391044 | 56.8702 | 2.79925 | 51.1863 | 65.3385 |
| bottom_temperature_c | 373473 | 3.82911 | 2.14279 | -2.1 | 15.3 |
| surface_temperature_c | 381608 | 7.7749 | 2.8469 | -1.1 | 18.1 |
| depth_m | 391044 | 136.809 | 126.846 | 9 | 1200 |
| longitude_east | 391044 | 194.767 | 11.2694 | 170.603 | 227.226 |
| log1p_cpue_no_km2 | 391044 | 3.14454 | 3.55598 | 0 | 14.045 |

### Categorical features

<details>
<summary>Show the table (25 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| date | 1 | 2007-06-26 00:00:00 | 341 | 0.09 |
| date | 2 | 2005-06-11 00:00:00 | 330 | 0.08 |
| date | 3 | 2003-07-07 00:00:00 | 319 | 0.08 |
| date | 4 | 2005-06-21 00:00:00 | 316 | 0.08 |
| date | 5 | 2007-07-05 00:00:00 | 308 | 0.08 |
| srvy | 1 | EBS | 178893 | 45.75 |
| srvy | 2 | GOA | 124337 | 31.8 |
| srvy | 3 | AI | 64669 | 16.54 |
| srvy | 4 | BSS | 12490 | 3.19 |
| srvy | 5 | NBS | 10655 | 2.72 |
| stratum | 1 | EBS-31 | 33259 | 8.51 |
| stratum | 2 | EBS-61 | 28841 | 7.38 |
| stratum | 3 | EBS-10 | 27998 | 7.16 |
| stratum | 4 | EBS-41 | 21185 | 5.42 |
| stratum | 5 | EBS-20 | 14780 | 3.78 |
| taxon | 1 | shortspine thornyhead | 35559 | 9.09 |
| taxon | 2 | Pacific halibut | 35558 | 9.09 |
| taxon | 3 | Greenland turbot | 35558 | 9.09 |
| taxon | 4 | sablefish | 35558 | 9.09 |
| taxon | 5 | walleye pollock | 35552 | 9.09 |
| taxon_group | 1 | shortspine thornyhead | 35559 | 9.09 |
| taxon_group | 2 | Pacific halibut | 35558 | 9.09 |
| taxon_group | 3 | Greenland turbot | 35558 | 9.09 |
| taxon_group | 4 | sablefish | 35558 | 9.09 |
| taxon_group | 5 | walleye pollock | 35552 | 9.09 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27284-3edc-7f51-a1df-a2d51405f7f8 |
| checksum | v2:2d9c79987704eb06f5c467e1c5d87bbac878f111f004c069bbbb8f0246fbb1e6 |
| built_at | 2026-12-14T03:06:44+00:00 |
| path | noaa_afsc_bottom_trawl_survey_cpue/01a27284-3edc-7f51-a1df-a2d51405f7f8 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
