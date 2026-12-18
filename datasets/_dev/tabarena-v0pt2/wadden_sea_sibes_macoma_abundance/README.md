---
report_format: data-foundry-report-v2
unique_name: wadden_sea_sibes_macoma_abundance
container_format: 2
checksum: v2:7df28dcb18bdc31ec77b542cae94d6532b9b31e1bf91cabed76723426a7f153c
build:
  uuid: 01a27287-0feb-7bad-a27d-00256d141cd0
  checksum: v2:7df28dcb18bdc31ec77b542cae94d6532b9b31e1bf91cabed76723426a7f153c
  built_at: '2026-12-14T03:09:44+00:00'
  path: wadden_sea_sibes_macoma_abundance/01a27287-0feb-7bad-a27d-00256d141cd0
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
  n_rows: 59044
  n_features: 8
  dtypes:
    category: 4
    datetime64[ns]: 1
    float64: 6
  n_test_dataset_rows: null
task:
  target: log1p_macoma_per_m2
  problem_type: regression
  metric: mean_group_normalized_rmse
  metric_origin: context
  scoring_columns:
  - survey_year
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: station
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 5092
    test_groups_per_fold:
      min: 1697
      max: 1698
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Default grouped splits on the station: every sample of a station, in all
    years, stays on one side, so a test station is a place without a fauna sample.
    Its neighbouring stations and the other stations of the same survey year are in
    training, as for a map drawn between the stations of a survey. The moment is a
    map of a past survey drawn from the whole archive, so the later surveys are in
    training too; they add rows, not the test year''s outcome: trained only on the
    years up to its own, a test year scores R^2 0.317 on log1p, against 0.299 on as
    many random training rows (untuned LightGBM, one repeat). The test is somewhat
    stricter than a map: a test sample lies a median 500 m from the nearest training
    station of its year, a map pixel 195 m from the nearest station. Grouped rather
    than temporal: the use case maps a surveyed year between stations, not a future
    year (SPLIT-3); expanding yearly windows score R^2 0.16-0.33. Leak test across
    the split (CC 2026-11-02, Andrej): no test row has a feature copy in training;
    merging stations within 50, 100 or 250 m into one group moves R^2 from 0.377 by
    +0.000, -0.002 and -0.006, so no nearby station is a hidden copy; 6.8% of the
    test rows have a training sample of their year within 100 m, against 14.5% of
    map pixels; no input is built from another row''s outcome. Removing the test year''s
    training rows costs R^2 0.085, as many random rows 0.002 (9 of 9 splits): the
    score leans on the same survey''s other stations, which is the map''s own input,
    not a leak.'
  n_train:
    min: 39089
    max: 39598
  n_test:
    min: 19446
    max: 19955
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - dataset_conflicting_duplicate_rows
  accepted:
    task_target_value_dominant: '56.0% zeros: samples without a Baltic tellin (Andrej,
      2026-11-03: zero-inflated targets are natural for these tasks and a core challenge).'
decisions:
- 2008 samples without any fauna record dropped, later ones kept as zeros
- Samples with Tellinoidea dropped
---

# wadden_sea_sibes_macoma_abundance

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log1p_macoma_per_m2`, scored with `mean_group_normalized_rmse` on grouped splits by `station`. 59,044 rows and 8 features. Source: Other (2024).

Built as `01a27287-0feb-7bad-a27d-00256d141cd0` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How many Baltic tellins (Macoma balthica, a small clam) live per square metre at a place on the Dutch Wadden Sea mudflats that was not sampled, in a survey year already run?

**Use case.** An ecologist or a Wadden Sea manager draws the abundance map of a past survey: the density of this key shorebird prey over the intertidal flats between the survey's stations, which the source maps for habitat-directive, quality-status and impact assessments; no source names a decision taken on the map.

**One row.** One fauna sample (one core on foot, two cores bulked from a boat, a single boat core in 39 samples) at one SIBES survey station on one day, June to October 2008-2022 (59,044 samples at 5,092 stations of the NIOZ survey, most of them sampled in 13-15 of the 15 years).

**Predicted.** The number of Baltic tellins per square metre found in the sample, shipped on a log scale (log1p) and scored on the density itself. 56.0% of the samples hold none.

**Known at prediction time.** The position, its tidal basin and named flat, the survey's date, the sediment's median grain size and mud content interpolated from the nearest other stations of that year's survey, and the flat's elevation from Rijkswaterstaat's latest depth survey of the place.

**What the test data stands for.** Whole stations are held out with all their years, so a test station stands for a place between the stations of a survey already run; its neighbours about 500 m away, the same year's survey and the later surveys are in training, as for a map of a past survey drawn from the whole archive.

**Our changes to the source.** We built the zeros from the sample list, interpolated the sediment from neighbouring stations, joined the elevation from Rijkswaterstaat's depth surveys, dropped the 2008 samples without any fauna record (0.6%) and those with unidentified tellinoid spat (0.1%), and left out how a sample was taken (by boat or on foot, core area, grid or random station).

> **Use case fit: approximate (a stand-in with a known gap).** The decision the map serves is not named.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/wadden_sea_sibes_macoma_abundance.md`](../../../../curation/records/wadden_sea_sibes_macoma_abundance.md)
- The original source: <https://doi.org/10.25850/nioz/7b.b.ug>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/wadden_sea_sibes_macoma_abundance/`. To get them:

```text
We download version 6 (published 2024-12-21) of the SIBES dataset from the NIOZ data repository (doi:10.25850/nioz/7b.b.ug). The repository replaces the files with each yearly release (the newest three years stay embargoed), so a later download holds more years than these 2008-2022.
mkdir -p local-data-warehouse/wadden_sea_sibes_macoma_abundance && cd local-data-warehouse/wadden_sea_sibes_macoma_abundance
B=https://doi.nioz.nl/dataset/95a5d109-1c31-4f1c-b6af-e0ef3892d83b/resource
curl -L -o samples.csv $B/fb62c1db-4f16-4753-a5ce-6f48f3dcbf7c/download/samples.csv
curl -L -o biota.csv $B/21c5c418-0165-4361-b65b-a59877897677/download/biota.csv
curl -L -o species.csv $B/5de9ee94-8025-4dd7-b462-b4b937ae0068/download/species.csv
Version 6 has sha256 2d5faefe... (samples.csv), 8d762310... (biota.csv) and 067bcbf2... (species.csv); other sums mean a newer release.
The elevation comes from Rijkswaterstaat's vaklodingen (bathymetry and topography of the Dutch coast and Wadden Sea on a 20 m grid, one survey of each area every few years), as the 40 netCDF tiles that hold the stations, from Deltares' OpenEarth THREDDS server (release `vaklodingen_release20260303`, about 2.9 GB; no login). The netCDF files state "can be used freely for research purposes provided that the following source is acknowledged: Rijkswaterstaat"; data.overheid.nl lists Rijkswaterstaat's bathymetry under CC0 1.0.
mkdir -p vaklodingen && cd vaklodingen
V=https://opendap.deltares.nl/thredds/fileServer/opendap/rijkswaterstaat/vaklodingen
for t in 122_2120 122_2322 123_1716 123_1918 123_2120 123_2322 124_1514 124_1716 124_1918 124_2120 125_1514 125_1716 125_1918 126_1312 126_1514 126_1716 126_1918 127_1312 127_1514 127_1716 128_1312 128_1514 129_1312 129_1514 130_1312 131_1312 132_1110 132_1312 133_1110 133_1312 134_1110 134_1312 135_1110 135_1312 136_1312 136_1514 137_1514 137_1716 138_1514 138_1716; do curl -L -o vaklodingenKB$t.nc $V/vaklodingenKB$t.nc; done
The sha256 of the 40 sums (`sha256sum *.nc | sha256sum`) is 3935cf21...; the definition asserts the release id of every tile.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/wadden_sea_sibes_macoma_abundance   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/wadden_sea_sibes_macoma_abundance   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.25850/nioz/7b.b.ug |
| year | 2024 |
| domain | biology & life sciences |
| license | CC BY-SA 4.0 |
| data_tags | Non-IID, Grouped, Spatial, RetrospectiveFillIn |
| reference | bijleveld2024sibes,rijkswaterstaat2026vaklodingen |
| rows x columns | 59,044 x 11 |
| task.target | log1p_macoma_per_m2 |
| task.problem_type | regression |
| task.metric | mean_group_normalized_rmse |
| task.split_regime | grouped_non_iid |
| task.group_on | station |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `mean_group_normalized_rmse` (custom; takes value; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean over groups of RMSE within the group / standard deviation of the group's true values (ddof 0); groups whose true values do not vary are left out |
| reason | The use case is the map of one past survey, and Lyashevska et al. 2016 (Materials and Methods, Cross-validation) check such a map within one year, by several measures side by side with no single criterion (MET-5); the SIBES descriptor and data page define no metric. The original is RMSE on the density pooled over the 15 survey years, the fallback kept on 2026-11-02 (Andrej); pooled, 2014, the year of the dense spat patches, holds 75.5% of the squared deviation and decides the ranking. Each year's RMSE on the density over the spread of its true densities, averaged, keeps RMSE within a year (a fixed divisor ranks models as RMSE does) and gives each survey's map one vote (Andrej, 2026-11-10). |
| inputs | group: `survey_year` |
| target scale | ships on the `log1p` scale for modelling; scored on the original scale after the inverse of `log1p` |

**Scoring columns**

Kept in the frame for the metric; do not use them as features. Drop them from the inputs (`feature_columns(container)`), then pass the test rows' values to the scorer (`data_foundry.metrics.scorer(container)(y_test, y_pred, test_idx)`).

| column | role | how the metric uses it | model input |
|---|---|---|---|
| `survey_year` | group | mean_group_normalized_rmse: the survey year, the year of `date` as text (15 years, 2008-2022): the metric divides each year's RMSE on the density by the spread of its true densities and averages the 15; never a feature, and `date` stays a feature | never a feature |

<details>
<summary>Feature types: 4 categorical, 0 string, 1 datetime</summary>

- categorical (4): `station`, `tidal_basin`, `tidal_flat`, `survey_year`
- string (0): none
- datetime (1): `date (%Y-%m-%d)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{bijleveld2024sibes,
  title = {{SIBES} dataset, version 6},
  author = {Bijleveld, Allert Imre and Tacoma, Marten and Koolhaas, Anita},
  year = {2024},
  publisher = {NIOZ Royal Netherlands Institute for Sea Research},
  doi = {10.25850/nioz/7b.b.ug},
  howpublished = {\url{https://doi.org/10.25850/nioz/7b.b.ug}},
  note = {Data descriptor: Bijleveld et al. (2025), SIBES: Long-term and large-scale monitoring of intertidal macrozoobenthos and sediment in the Dutch Wadden Sea, Scientific Data 12:239, doi:10.1038/s41597-025-04540-9}
}
@misc{rijkswaterstaat2026vaklodingen,
  title = {Vaklodingen: bathymetry and topography measurements along the {D}utch coast},
  author = {{Rijkswaterstaat}},
  year = {2026},
  publisher = {Deltares OpenEarth},
  howpublished = {\url{https://opendap.deltares.nl/thredds/catalog/opendap/rijkswaterstaat/vaklodingen/catalog.html}},
  note = {Release vaklodingen\_release20260303}
}
```

</details>

## Sample rows

The first 5 of 59,044 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| log1p_macoma_per_m2 | station | date | tidal_basin | tidal_flat | longitude | latitude | interpolated_median_grain_size_um | interpolated_mud_percent | elevation_m_nap | survey_year |
|---|---|---|---|---|---|---|---|---|---|---|
| 5.44662 | 4881 | 2010-09-25 00:00:00 | Lower Ems | Groninger Wad | 6.61117 | 53.523 | 104.759 | 31.2178 | -0.36 | 2010 |
| 0 | 1869 | 2015-08-04 00:00:00 | Dollard | Dollard | 7.186 | 53.3158 | 121.699 | 21.5974 | -0.42 | 2015 |
| 4.75778 | 4332 | 2016-08-22 00:00:00 | Lauwers | Groninger Wad | 6.52583 | 53.4835 | 161.948 | 5.81476 | -0.15 | 2016 |
| 0 | 3318 | 2015-06-24 00:00:00 | Vlie | Groote Plaat | 5.25217 | 53.3295 | 226.723 | 1.99802 | -0.64 | 2015 |
| 0 | 254 | 2010-07-29 00:00:00 | Marsdiep | Balgzand | 4.91033 | 52.904 | 103.155 | 28.2788 | 0.21 | 2010 |

## Curation notes

We start with samples.csv and biota.csv of the SIBES dataset, version 6 (NIOZ, 2024-12-21): 59,463 core samples from 2008-2022 at 5,105 stations of the Dutch Wadden Sea flats.

- Prediction point: a place on the flats between the stations of a survey already run, for the source's map of that year (the model was used "to make predictions for sites where only environmental data are available", Lyashevska et al. 2016, Abstract). Known then are the position, tidal basin and flat, the survey's date (each area is sampled "during the same period each year", descriptor; a test sample given the day of the nearest training station of its year scores the same, R^2 within 0.001), the sediment from a map, as "the covariate must be known everywhere in the study area" (Lyashevska et al., Materials and Methods), and the elevation, the paper's third covariate, which the release does not hold.
- Sediment: the grain size and mud content measured in a jar at the visit, just before the fauna core, are replaced by values interpolated from the 8 nearest other stations of the same survey year, weighted by 1/distance^2 (below 50 m counted as 50 m). The measured values scored R^2 0.012-0.018 higher on log1p in three untuned model families (9 of 9 shipped folds), a gain a place without a sample cannot have (USE-3). The interpolated values (correlation 0.82 for mud, 0.88 for grain size with the measured ones) still help a smooth model (+0.035 R^2 for a spline ridge over no sediment), so they replace the columns rather than leave (LEAK-7, CLEAN-19), and they fill 2008, when sediment was taken on a 1000-m grid (measured in 747 of the 3,450 kept 2008 samples).
- Elevation (CC 2026-11-02, Andrej: "Join it if it is available"): `elevation_m_nap`, metres above NAP (about mean sea level), of the 20 m cell that holds the station in the latest Rijkswaterstaat vaklodingen survey whose date stamp (mostly a nominal 1 January of the survey year, from the source's file names) is on or before the sample's date (median 2.7 years earlier, 98.0% within 6 years; 5 samples have no earlier survey and stay missing). 19.3% of the samples take a survey stamped 1 January of their own year, which may have been made after the sample; that stays, as the bed is not set by the tellins and the map of a past survey is drawn from the whole archive, later surveys included (splits comment). Elevation sets how long a flat lies dry and is, with mud, a main factor of tellin habitat; a map maker has it for every place. It is a separate survey of the bed, not of the visit, so it exists at an unsampled place (USE-3). Untuned LightGBM R^2 on log1p 0.343 to 0.376 (+0.033, 9 of 9 shipped folds), a spline ridge 0.210 to 0.293, and RMSE on the density 872.8 to 863.9 (lower in 9 of 9).
- Target: Macoma balthica (sibes_id 59), the paper's species, in individuals per m2. biota.csv lists only taxa present, "Zero values can be obtained by combining the files 'biota.csv' and 'samples.csv'" (Bijleveld et al. 2025, Table 4): a zero is no tellin in the sample (56.0%). Shipped as log1p, scored on the density (`target_transform="log1p"`). Numbers, not biomass: numbers are the paper's quantity, and the release holds biomass per taxon and sample but no size classes, so the part a bird can eat cannot be built.
- 769 samples have no fauna record of any taxon: empty cores, or fauna never entered. The descriptor's Table 1 counts them among the processed samples (its yearly counts equal the samples.csv rows) and says an unprocessed sample "did not lead to an entry in the database". 342 are from 2008, 9.0% of that year against 0.2-1.5% in each later year, at stations empty on 2.8% of their 2009-2022 visits (0.77% for all samples of those years): dropped, located by the year, not by the core (LEAK-25). The 427 of 2009-2022 stay as zeros, by the Table 4 recipe.
- Dropped the 71 samples with Tellinoidea (sibes_id 339, 2015-2022): tellinoids below 3 mm are classified at the superfamily level, which "Includes ... Macoma balthica" (species.csv), so their Macoma count is a lower bound (CLEAN-15). All 71 go, not only the 29 without Macoma, so the rule reads another taxon's record, not the label. The 12 samples with Tellininae (3-5 mm) and no Macoma stay as zeros: "So far, only Macomangulus tenuis and Fabulina fabula were found" (species.csv).
- Six 2022 sample ids appear twice in samples.csv with two different sediment measurements (149.8 and 47.2 um in one) and one fauna record: one row kept, and neither measurement is a source of the interpolation.
- Dropped how the sample was taken, `sampling_type` (grid or random station), `platform` (boat or on foot) and `total_surface_m2` (the core area, set by the platform), and `sample_id`: an unsampled place has no visit (USE-3), and the density is already per m2. The other taxa of the sample are measured with the target and are not inputs.
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): what each sample measured at its visit, which a place between the stations lacks: the sediment measured in the jar (`median_grain_size`, `percentage_mud`, in 55,776 of the release's 59,463 samples; it enters only as the interpolation for other samples), how the sample was taken (`sampling_type`, `platform`, the core area `total_surface_m2`), and the rest of biota.csv for the sample, the 170 other taxa and the tellins' biomass (`afdm_m2`). They are known for the sampled stations when the map is fit, but not for a place it predicts. They would need a training-only role, which the format does not have yet (MET-14, LEAK-41, MET-16), so they stay out for now.
- Exposure (MET-14, MET-15, USE-3; 2026-11-06): the effort behind a count is the core area, planned by the platform (two boat cores of 0.0173 m2 together, one core of 0.0177 m2 on foot; CV 1.4% over the shipped rows), and, for samples with many individuals, a subsample fraction the lab picks after seeing the sample and does not release ("For the species and samples that contained many individuals, a subsample was selected and analyzed", descriptor). The source folds both into `abundance_m2`, "standardized for differences in sampled surface area and subsampling" (descriptor, Table 4), so the target is a density: 2,480 of the 25,974 positive counts per core (density x core area, 9.55%) are more than 0.02 from a whole number. The 608 below one tellin per core (on a 0.1 lattice, mostly in samples poor in fauna) are not explained by the area or the subsample correction, which can only raise a count; the descriptor documents fractional counts only for polychaete fragments, so their cause is unknown; they ship as published with this note, and NIOZ is not asked for now (CC 2026-11-08, Lennart). They are 1.0% of the rows, at small densities (median about 29 per m2), which the RMSE on the density does not feel. No count is released, so MET-14's check that the target times the core area rebuilds the count has nothing to rebuild; the source's density ships as it is. The map predicts the density of each place, an equal-area cell, so the task scores it unweighted and declares no sample weight (the equal-area clause of LEAK-41's time-on-risk row in the leak rules, 2026-11-08, with noaa_afsc_bottom_trawl_survey_cpue); the core area is no feature, as an unsampled place has no core (above), and a Poisson deviance on the count per core would not be a likelihood for counts that are not whole.
- Note: 117 station-days hold two samples, a grid and a random sample at the same coordinates (log1p correlation 0.53). With the interpolated sediment the two share every feature (the duplicate rows the checks report); both are kept, in one fold through the station.
- Note: for lack of funding, many 2017 and 2018 samples were processed years later (descriptor, Table 1: 2,831 and 2,274 processed then; version 6 holds 4,139 and 4,140), and Tellininae occur almost only in 2018. Bivalvia sp. ("Parts of individuals", 874 samples) is kept: no species list ties it to Macoma.
- Metric (Andrej, 2026-11-10, option C): the per-year normalised RMSE on the density, `mean_group_normalized_rmse` over the 15 survey years: each year's RMSE on the density (after the inverse of log1p) divided by the standard deviation of that year's true densities, averaged over the years, so each survey's map counts once. The original is RMSE on the density pooled over the years, the fallback kept on 2026-11-02 (CC, Andrej) since the source names no single criterion. Pooled, a few dense spat patches decide it (up to 99,780 per m2): 2014 holds 75.5% of the squared deviation of the density (the yearly standard deviation runs from 93 per m2 in 2008 to 2,899 in 2014) and the 10 densest samples 58.0%. Within a year a fixed divisor ranks models as RMSE does, so only the equal weight per year is ours; within a year a few cores still weigh most (a year's 10 densest samples hold a median 55% of its squared deviation, 25% to 82%). On 2026-11-09 (8 untuned models, the 9 shipped splits, 3 seeds) the pooled RMSE and the per-year score agreed only at Kendall tau 0.51 (0.36 to 0.71 per split): LightGBM fit by squared error on the density beat the constant pooled but not per year (a difference of +0.013, SE 0.015), and LightGBM with a Tweedie loss was first under both. Task probe on the new score (2026-11-10, untuned, fit on log1p, 5 of the 9 splits): random forest 0.962, LightGBM 0.967, linear 1.005, the dummy (the training mean of log1p, back-transformed) 1.046, where 1 is each year's own mean density; the random forest beats the dummy on 5 of 5 splits by 0.084 (SE 0.005); no flag. `survey_year`, the year of `date` as text, is the metric's group, a scoring column and never a feature; `date` stays a feature. Every fold holds every year, since whole stations are held out with all their years. On the pooled RMSE (before 2026-11-10): an untuned LightGBM fit on log1p explains R^2 0.33 of log1p but 0.01 of the density (9 shipped folds, before the elevation was joined). Back-transformed, it puts the mean density of a tidal basin in a year at a median 0.19 of the observed (143 basin-years with at least 100 test samples, one repeat), yet its RMSE is only 4% above that of a Tweedie fit on the density (879.7 against 847.1, the training mean 883.9; the Tweedie fit wins in 9 of 9 folds). RMSE kept (CC 2026-11-02, Andrej): the fallback, as the source names no single criterion; nantucket_sound_sea_duck_aerial_survey_counts takes the mean Poisson deviance as a stand-in for its source's one likelihood criterion.
- Note (CC 2026-11-06, Lennart): 39 samples are a single boat core of 0.00866 m2, which the data descriptor does not describe (from a boat "two cores ... combined area of 0.0173 m2", on foot "a single core of 0.0177 m2"): 20 in 2008, 9 in 2010 and 10 in 2009-2019, each at its own station (32 grid, 7 random). 79.5% hold no tellin, against 60.6% in the same stations' 452 other samples and 67.2% in the two-core boat samples of the same year and basin; one tellin in such a core is 115.5 per m2, against 57.7 in two, and halving the area of a random scatter at those rates gives 77.8% and 82.0% zeros. Kept (CLEAN-11: unusual, not wrong): the source standardised their density for the area, they are 0.07% of the rows, and the zeros a small core adds are the chance part of a zero that the next note names.
- Note: a core of 0.017 m2 can miss tellins where the habitat suits them ("even when environmental conditions are perfectly suitable, it is possible to encounter no animals in the core", Lyashevska et al. 2016, Introduction), so a zero mixes unsuitable habitat and chance.
- CC (2026-11-06, Lennart): decision D13 of the exposure study: the 39 single boat cores stay, with the note above, and the notes name the effort the density folds in (the core area and the subsample fraction, chosen after the sample is seen and not released). No earlier call covered them: the definition has kept them without a note since the review panel of 2026-11-01, which counted them and raised nothing; the exposure study of 2026-11-05 found that the descriptor does not describe them and measured their zeros (79.5% against 57.4% for two-core boat samples).
- CC (2026-11-10, Andrej): "Per-year normalised RMSE (C)": the score is `mean_group_normalized_rmse` over the survey years on the density, each survey's map one vote, in place of the pooled RMSE of 2026-11-02.
- CC (2026-11-09, Andrej): as implemented, "Go ahead" on the consistency check's (a): the elevation stays the latest vaklodingen survey stamped on or before the sample's date, though the map of a past survey could also take a later one. The reason: the survey nearest in time would move the elevation by a median 0.08 m (90th percentile 0.30 m, for the 49.7% of the samples it changes), about the median 0.07 m between two successive surveys of a cell, too little to move a settled join.
- Time basis: RetrospectiveFillIn: the use case fills in the map of a survey year already run, at places between its stations (the prediction point); the split holds out whole stations with all their years, 2008-2022. It cannot test a later survey year.

## Splits

Repeated 3-fold cross-validation keeping each group of `station` whole (shuffled group k-fold, a new draw per repeat): 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 59,044 rows (SPLIT-33).

Default grouped splits on the station: every sample of a station, in all years, stays on one side, so a test station is a place without a fauna sample. Its neighbouring stations and the other stations of the same survey year are in training, as for a map drawn between the stations of a survey. The moment is a map of a past survey drawn from the whole archive, so the later surveys are in training too; they add rows, not the test year's outcome: trained only on the years up to its own, a test year scores R^2 0.317 on log1p, against 0.299 on as many random training rows (untuned LightGBM, one repeat). The test is somewhat stricter than a map: a test sample lies a median 500 m from the nearest training station of its year, a map pixel 195 m from the nearest station. Grouped rather than temporal: the use case maps a surveyed year between stations, not a future year (SPLIT-3); expanding yearly windows score R^2 0.16-0.33. Leak test across the split (CC 2026-11-02, Andrej): no test row has a feature copy in training; merging stations within 50, 100 or 250 m into one group moves R^2 from 0.377 by +0.000, -0.002 and -0.006, so no nearby station is a hidden copy; 6.8% of the test rows have a training sample of their year within 100 m, against 14.5% of map pixels; no input is built from another row's outcome. Removing the test year's training rows costs R^2 0.085, as many random rows 0.002 (9 of 9 splits): the score leans on the same survey's other stations, which is the map's own input, not a leak.

3 repeat(s) x 3 fold(s) with seed 4267; train 39,089 to 39,598 rows, test 19,446 to 19,955 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 39450 | 19594 |
| 0 | 1 | 39205 | 19839 |
| 0 | 2 | 39433 | 19611 |
| 1 | 0 | 39089 | 19955 |
| 1 | 1 | 39598 | 19446 |
| 1 | 2 | 39401 | 19643 |
| 2 | 0 | 39534 | 19510 |
| 2 | 1 | 39357 | 19687 |
| 2 | 2 | 39197 | 19847 |

## Group structure

One group is a SIBES sampling station, a fixed position on the 500 m grid or a random station placed on a gridline at a random distance from a grid station, revisited every year (5,092 stations, most sampled 13-15 times in 2008-2022). Held out with all its years, a station stands for a place on the flats without a fauna sample, which is where the map is wanted: "the model was used to make predictions for sites where only environmental data are available" (Lyashevska et al. 2016, Abstract). Their leave-one-out cross-validation over the stations of one year is the analogue; holding a station out in every year is stricter, as a model cannot use the station's own record (R^2 0.343 against 0.378 when the station's other years stay in training, untuned LightGBM before the elevation was joined). Each sample is one prediction.

| field | value |
|---|---|
| group column | `station` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 5,092 |
| rows per group (min / median / max) | 1 / 13.0 / 28 |
| largest group | 0.0% of the rows |
| test groups per fold | 1,697 to 1,698 |
| groups of two or more rows with a single label | 13.5% |
| nearest neighbour in the same group | 31.4% of the rows (chance: 0.0%) |
| label variance explained by the group | 0.42 (shuffled groups: 0.09) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. 2008 samples without any fauna record dropped, later ones kept as zeros

A sample with no row in biota.csv is an empty core or a sample whose fauna was never entered. The descriptor's Table 1 counts every such sample among the processed ones, and an unprocessed sample leaves no entry. 2008 has 9.0% of them against 0.2-1.5% in each later year, so the year locates unrecorded samples without reading the core (LEAK-25); the later ones stay as zeros.

| year | samples | without_fauna_record | share_without_record | kept | macoma_zero_share_kept |
|---|---|---|---|---|---|
| 2008 | 3792 | 342 | 0.09 | 3450 | 0.695 |
| 2009 | 3988 | 61 | 0.015 | 3988 | 0.696 |
| 2010 | 3965 | 48 | 0.012 | 3965 | 0.609 |
| 2011 | 3844 | 29 | 0.008 | 3844 | 0.544 |
| 2012 | 3851 | 13 | 0.003 | 3851 | 0.481 |
| 2013 | 3839 | 22 | 0.006 | 3839 | 0.423 |
| 2014 | 4177 | 31 | 0.007 | 4177 | 0.431 |
| 2015 | 4138 | 23 | 0.006 | 4120 | 0.51 |
| 2016 | 4169 | 49 | 0.012 | 4152 | 0.567 |
| 2017 | 4139 | 62 | 0.015 | 4129 | 0.667 |
| 2018 | 4140 | 29 | 0.007 | 4128 | 0.495 |
| 2019 | 4207 | 21 | 0.005 | 4207 | 0.613 |
| 2020 | 2370 | 4 | 0.002 | 2369 | 0.515 |
| 2021 | 4417 | 15 | 0.003 | 4414 | 0.571 |
| 2022 | 4421 | 20 | 0.005 | 4411 | 0.575 |

### 2. Samples with Tellinoidea dropped

SIBES counts tellinoids below 3 mm at the superfamily level, Macoma balthica included (species.csv), so in these samples the Macoma count is a lower bound (CLEAN-15).

| year | with_tellinoidea | tellinoidea_without_macoma |
|---|---|---|
| 2015 | 18 | 9 |
| 2016 | 17 | 5 |
| 2017 | 10 | 6 |
| 2018 | 12 | 2 |
| 2020 | 1 | 0 |
| 2021 | 3 | 0 |
| 2022 | 10 | 7 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 57 exact duplicate row(s) (0.1% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `dataset_conflicting_duplicate_rows`: 60 row(s) (0.1%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `task_target_value_dominant`: 56.0% zeros: samples without a Baltic tellin (Andrej, 2026-11-03: zero-inflated targets are natural for these tasks and a core challenge).

## Data checks

### Feature summary

<details>
<summary>Show the table (11 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| station | category | 0 | 0 | 5092 | 452, 2748, 2403, 3175, 3929, 2639, 1524, 852, 812, 1075 |
| tidal_basin | category | 0 | 0 | 12 | Vlie, Borndiep, Marsdiep, Eierlandse Gat, Zoutkamperlaag, Lauwers, Lower Ems, P… |
| tidal_flat | category | 0 | 0 | 41 | Balgzand, Waardgronden, Simonszand, Groninger Wad, Vlakte van Oosterbierum, Zwa… |
| survey_year | category | 0 | 0 | 15 | 2021, 2022, 2019, 2014, 2016, 2017, 2018, 2015, 2009, 2010 |
| date | datetime64\[ns\] | 0 | 0 | 538 | 2012-06-19 00:00:00, 2021-07-02 00:00:00, 2021-07-01 00:00:00, 2017-06-26 00:00… |
| elevation_m_nap | float64 | 5 | 0.01 | 397 | -0.43, -0.63, -0.4, -0.25, -0.58, -0.56, -0.46, -0.45, -0.37, -0.27 |
| longitude | float64 | 0 | 0 | 743 | 5.0347, 4.9958, 5.0268, 5.0192, 5.0423, 5.0035, 4.988, 4.9027, 5.0113, 5.3918 |
| latitude | float64 | 0 | 0 | 509 | 53.4382, 53.2615, 53.4428, 53.4337, 53.411, 53.2705, 53.47, 53.4157, 53.257, 53… |
| interpolated_median_grain_size_um | float64 | 0 | 0 | 58927 | 120.9413, 196.5999, 109.2111, 145.6622, 169.4122, 162.4472, 151.9973, 235.667, … |
| interpolated_mud_percent | float64 | 0 | 0 | 58922 | 0.0, 0.5921, 3.8984, 3.7485, 3.5171, 9.8596, 5.0866, 30.3229, 2.6381, 5.7514 |
| log1p_macoma_per_m2 | float64 | 0 | 0 | 1176 | 0.0, 4.0732, 4.7578, 5.1604, 5.4466, 5.6689, 5.8506, 4.0533, 6.0044, 4.7377 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 56.01 | 0.484 | 0.29 | 6.631 | 0.79 | log1p | 135753 | 72854.6 | lognormal |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| longitude | 59044 | 5.67921 | 0.637799 | 4.80167 | 7.23433 |
| latitude | 59044 | 53.2999 | 0.151992 | 52.895 | 53.5333 |
| interpolated_median_grain_size_um | 59044 | 151.955 | 39.0753 | 22.1653 | 331.209 |
| interpolated_mud_percent | 59044 | 13.6083 | 12.7182 | 0 | 79.9669 |
| elevation_m_nap | 59039 | -0.409668 | 0.471758 | -10.96 | 1.44 |
| log1p_macoma_per_m2 | 59044 | 2.19746 | 2.57511 | 0 | 11.5107 |

### Categorical features

<details>
<summary>Show the table (25 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| date | 1 | 2012-06-19 00:00:00 | 324 | 0.55 |
| date | 2 | 2021-07-02 00:00:00 | 283 | 0.48 |
| date | 3 | 2021-07-01 00:00:00 | 277 | 0.47 |
| date | 4 | 2017-06-26 00:00:00 | 261 | 0.44 |
| date | 5 | 2021-07-08 00:00:00 | 259 | 0.44 |
| station | 1 | 452 | 28 | 0.05 |
| station | 2 | 2748 | 28 | 0.05 |
| station | 3 | 2403 | 28 | 0.05 |
| station | 4 | 3175 | 28 | 0.05 |
| station | 5 | 3929 | 26 | 0.04 |
| survey_year | 1 | 2021 | 4414 | 7.48 |
| survey_year | 2 | 2022 | 4411 | 7.47 |
| survey_year | 3 | 2019 | 4207 | 7.13 |
| survey_year | 4 | 2014 | 4177 | 7.07 |
| survey_year | 5 | 2016 | 4152 | 7.03 |
| tidal_basin | 1 | Vlie | 17853 | 30.24 |
| tidal_basin | 2 | Borndiep | 8670 | 14.68 |
| tidal_basin | 3 | Marsdiep | 7546 | 12.78 |
| tidal_basin | 4 | Eierlandse Gat | 5716 | 9.68 |
| tidal_basin | 5 | Zoutkamperlaag | 4763 | 8.07 |
| tidal_flat | 1 | Balgzand | 4131 | 7 |
| tidal_flat | 2 | Waardgronden | 3969 | 6.72 |
| tidal_flat | 3 | Simonszand | 3609 | 6.11 |
| tidal_flat | 4 | Groninger Wad | 2987 | 5.06 |
| tidal_flat | 5 | Vlakte van Oosterbierum | 2735 | 4.63 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27287-0feb-7bad-a27d-00256d141cd0 |
| checksum | v2:7df28dcb18bdc31ec77b542cae94d6532b9b31e1bf91cabed76723426a7f153c |
| built_at | 2026-12-14T03:09:44+00:00 |
| path | wadden_sea_sibes_macoma_abundance/01a27287-0feb-7bad-a27d-00256d141cd0 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
