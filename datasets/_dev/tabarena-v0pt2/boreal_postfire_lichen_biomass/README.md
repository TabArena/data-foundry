---
report_format: data-foundry-report-v2
unique_name: boreal_postfire_lichen_biomass
container_format: 2
checksum: v2:931e7a129ef70bfa6b0765523275a33f9b97455b338475ba80817af3b53d3100
build:
  uuid: 01a2727d-d559-7cad-8aa7-1312a10bd067
  checksum: v2:931e7a129ef70bfa6b0765523275a33f9b97455b338475ba80817af3b53d3100
  built_at: '2026-12-14T02:59:39+00:00'
  path: boreal_postfire_lichen_biomass/01a2727d-d559-7cad-8aa7-1312a10bd067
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
  n_rows: 2010
  n_features: 7
  dtypes:
    category: 6
    float64: 4
    int64: 1
  n_test_dataset_rows: null
task:
  target: forage_lichen_biomass_kg_ha
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns:
  - plot_weight
  unit_weight:
    column: plot_weight
    unit: plot
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: burn_area
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 216
    test_groups_per_fold:
      min: 72
      max: 72
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped splits on the burn area: every plot of a burn scar or unburned
    area of the Northwest Territories (merged where two areas share a coordinate,
    only CG2 and F2) stays on one side with all its quadrats, and each Saskatchewan
    plot on its own, since SK plot names carry no burn key. 216 groups, 72 per test
    fold; test folds hold 299 to 1,028 rows, since the largest group holds 200. A
    test quadrat lies a median 22 km from the nearest training plot in NT and 3.4
    km in SK, against 95 km for a random point in the NT study hull, so stands far
    from any survey may still be harder than the folds show, SK most: SK plots of
    one burn can fall on both sides (94 of 190 lie inside a mapped burn of their fire
    year; burn-mates in training flatter the SK RMSE by about 5 kg/ha). Ridge falls
    below the training mean on 7 of 30 splits (untuned, the container''s inputs),
    because ecoprovince effects learned from a handful of burns do not reach a new
    burn; the random forest keeps its skill.'
  n_train:
    min: 982
    max: 1711
  n_test:
    min: 299
    max: 1028
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    dataset_duplicate_rows: '518 exact copies, 506 of them at 0, all quadrats of one
      plot, since every input is a plot attribute. Each copy stays in one group, so
      no test row has a copy in training (LEAK-18: few features, natural repeats;
      Andrej, 2026-11-03; recounted 2026-11-09 on the site sheet''s coordinates, where
      sibling plots no longer share every input).'
    dataset_conflicting_duplicate_rows: 'Quadrats of one plot share their inputs and
      differ in lichen: 976 rows. 28.8% of the target''s variance lies within a plot,
      a floor no model can go below; no two plots share every input. Each input vector
      stays in one group (Andrej, 2026-11-03; recounted 2026-11-09).'
decisions:
- The target is the volume-based biomass; the cover-based one is dropped
- The NT plots take the site sheet's coordinates; three were wrong on the task sheet's
  grid
---

# boreal_postfire_lichen_biomass

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `forage_lichen_biomass_kg_ha`, scored with `rmse` on grouped splits by `burn_area`. 2,010 rows and 7 features. Source: Other (2021).

Built as `01a2727d-d559-7cad-8aa7-1312a10bd067` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How much caribou forage lichen (kg/ha) grows on the ground of a boreal stand of known type, location and time since the last stand-replacing fire, in a burn or unburned area that was not surveyed?

**Use case.** A caribou habitat biologist with the Northwest Territories government or Saskatchewan's Ministry of Environment revises a boreal caribou range plan: today every burn under 40 years counts as disturbed, while NWT monitoring found that forage lichens need 45 to 70 years to recover. From fire records and the forest inventory, the biologist estimates the forage of stands of a given type, ecoprovince and fire age in burns nobody surveyed.

**One row.** One ground quadrat of a survey plot (2,010 quadrats of 516 plots): five 1 x 1 m quadrats per plot in the Northwest Territories (2016-2018), two 2 x 2 m quadrats per plot in Saskatchewan (2015-2016).

**Predicted.** The live biomass of the forage Cladonia lichens in the quadrat, in kg/ha, as the authors estimated it from the lichens' measured cover and height with their allometric equation; 0 in 40% of the quadrats.

**Known at prediction time.** The years since the last stand-replacing fire, the stand type, the plot's coordinates and its ecoprovince, ecozone and jurisdiction, the same for every quadrat of a plot. The age is the survey's own, dated in the field where no fire is recorded, and the stand type the crew's class; a planner has the inventory's coarser values.

**What the test data stands for.** Whole burn scars or unburned areas of the Northwest Territories are held out, and each Saskatchewan plot on its own (its name carries no burn key), so a test quadrat stands for a stand in a burn with no survey; test quadrats lie a median 22 km (NT) and 3.4 km (SK) from the nearest training plot.

**Our changes to the source.** We stack the two regional surveys, take the NT plots' coordinates from the authors' site sheet (the lichen sheet rounds them to 0.01 degree, three of them wrongly), drop the authors' cover-based biomass, its presence flag and the quadrat labels, and split by burn area where the source fits models to all plots.

> **Use case fit: approximate (a stand-in with a known gap).** The paper's own aim, a forecast of forage lichen for caribou management, but the label is an allometric estimate (one pooled equation; SK's live height taken as 0.76 of the total); rows are quadrats where the planner acts on stands; the survey is a stratified chronosequence with no NT burn younger than 29 years; and the age and stand type are field values, sharper than an inventory's.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/boreal_postfire_lichen_biomass.md`](../../../../curation/records/boreal_postfire_lichen_biomass.md)
- The original source: <https://doi.org/10.5061/dryad.t1g1jwt15>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/boreal_postfire_lichen_biomass/`. To get them:

```text
The data is the two Dryad deposits of Greuel et al. (2021), CC0: doi:10.5061/dryad.t1g1jwt15 (Northwest Territories, version 5 of 2026-05-18) and doi:10.5061/dryad.tb2rbnzzj (Saskatchewan, version of 2021-02-18). Dryad's per-file API answers 401 without a token, but the version download of its API redirects without a token to a zip of each version; the SHA-256 digests below equal those Dryad lists (checked 2026-11-01). The two lichen sheets are also on Zenodo, byte-identical (records 4499194 and 4552434); the NT site sheet is only on Dryad.
mkdir -p local-data-warehouse/boreal_postfire_lichen_biomass && cd local-data-warehouse/boreal_postfire_lichen_biomass
curl -L -o dryad_t1g1jwt15_v20260518.zip https://datadryad.org/api/v2/versions/442103/download
curl -L -o dryad_tb2rbnzzj_v20210218.zip https://datadryad.org/api/v2/versions/105865/download
unzip dryad_t1g1jwt15_v20260518.zip  # All_site_info_NT.xlsx, Destructive_biomass_sample_NT.xlsx, Lichen_data_NT.xlsx, Quadrat_cover_data_NT.xlsx
unzip dryad_tb2rbnzzj_v20210218.zip  # Destructive_biomass_sample_SK.xlsx, Lichen_data_SK.xlsx
sha256sum Lichen_data_NT.xlsx  # 03a3f3f497415fe1843d140aff621941ae2079db3437ef4186699f463d856b90
sha256sum Lichen_data_SK.xlsx  # 74ad1fe59d2a3364e0b78f552a8b0581e8f37cd085ddcf9b222c42bcd81292a6
sha256sum All_site_info_NT.xlsx  # 24493a7427adeecb04c694f515729d90c2a831d44ad2d8fccd453a781e7cdf6c
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/boreal_postfire_lichen_biomass   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/boreal_postfire_lichen_biomass   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5061/dryad.t1g1jwt15 |
| year | 2021 |
| domain | biology & life sciences |
| license | CC0 1.0 |
| data_tags | Non-IID, Grouped, Spatial, RetrospectiveFillIn |
| reference | greuel2021predicting |
| rows x columns | 2,010 x 11 |
| task.target | forage_lichen_biomass_kg_ha |
| task.problem_type | regression |
| task.metric | rmse |
| task.unit_weight | {'column': 'plot_weight', 'unit': 'plot'} |
| task.split_regime | grouped_non_iid |
| task.group_on | burn_area |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(sum(w * (y - p)^2) / sum(w)), w the weight input (finite, >= 0) |
| reason | The paper judges its combined hurdle model in sample by the R2 of a regression of observed on predicted biomass (0.18; Results, 'Combined predictions'), a squared correlation that ignores a bias of the predictions, and reports no held-out error; RMSE on kg/ha, the planner's unit, is kept (Andrej, 2026-11-03). Each plot counts once, since the planner acts on stands: a quadrat weighs 1 over its plot's number of quadrats (`plot_weight`: 0.2 for the five of an NT plot, 0.5 for the two of an SK plot), where unweighted the survey protocols would count an NT plot 2.5 times an SK plot (Lennart, 2026-11-08). |
| inputs | weight: `plot_weight` |

**Scoring columns**

Kept in the frame for the metric; do not use them as features. Drop them from the inputs (`feature_columns(container)`), then pass the test rows' values to the scorer (`data_foundry.metrics.scorer(container)(y_test, y_pred, test_idx)`).

| column | role | how the metric uses it | model input |
|---|---|---|---|
| `plot_weight` | weight | rmse: 1 over the number of quadrats of the row's plot (0.2 for the five of an NT plot, 0.5 for the two of an SK plot), so that each plot counts once in the RMSE; for scoring only, never a feature or a training weight | unit weight: weight a validation loss by it; never a feature |

The test-row values of `plot_weight` are for the scorer only: never read them when predicting a test row.

**Unit weight**

The score counts each `plot` once: `plot_weight` is 1 over the unit's number of rows, so the weights of a unit sum to 1. It is for scoring only, never a training weight or a feature. A model that picks its settings on a validation split weights the validation loss by `plot_weight` too (`validation_weight(container)` from `data_foundry.curation_container`) and keeps a unit's rows on one side of that split; `plot` is metadata, never a feature.

<details>
<summary>Feature types: 6 categorical, 0 string, 0 datetime</summary>

- categorical (6): `burn_area`, `plot`, `stand_type`, `jurisdiction`, `ecozone`, `ecoprovince`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{greuel2021predicting,
  title = {Predicting patterns of terrestrial lichen biomass recovery following boreal wildfires},
  author = {Greuel, Ruth J. and Degr{\'e}-Timmons, Genevi{\`e}ve {\'E}. and Baltzer, Jennifer L. and Johnstone, Jill F. and McIntire, Eliot J. B. and Day, Nicola J. and Hart, Sarah J. and McLoughlin, Philip D. and Schmiegelow, Fiona K. A. and Turetsky, Merritt R. and Truchon-Savard, Alexandre and van Telgen, Mario D. and Cumming, Steven G.},
  journal = {Ecosphere},
  volume = {12},
  number = {4},
  pages = {e03481},
  year = {2021},
  doi = {10.1002/ecs2.3481},
  note = {Data: \url{https://doi.org/10.5061/dryad.t1g1jwt15} (Northwest Territories) and \url{https://doi.org/10.5061/dryad.tb2rbnzzj} (Saskatchewan), CC0}
}
```

</details>

## Sample rows

The first 5 of 2,010 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| forage_lichen_biomass_kg_ha | plot | years_since_fire | stand_type | latitude | longitude | jurisdiction | ecozone | ecoprovince | burn_area | plot_weight |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | F2-4B | 39 | Well-drained spruce | 62.6507 | -116.262 | NT | Taiga plains | Great Bear Plains | area_011 | 0.2 |
| 0 | F1-47B | 139 | Well-drained spruce | 60.7382 | -115.903 | NT | Taiga plains | Hay and Slave River Lowlands | area_014 | 0.2 |
| 135.808 | F14-2A | 36 | Jack pine | 63.2232 | -114.246 | NT | Taiga shield | Coppermine River and Tazin Lake Uplands | area_019 | 0.2 |
| 0 | CG1-18B | 65 | Conifer mix | 61.059 | -118.403 | NT | Taiga plains | Hay and Slave River Lowlands | area_010 | 0.2 |
| 0 | F10-2A | 36 | Deciduous | 62.9793 | -115.832 | NT | Taiga shield | Coppermine River and Tazin Lake Uplands | area_015 | 0.2 |

## Curation notes

We start with `Lichen_data_NT.xlsx` (1,630 quadrats) and `Lichen_data_SK.xlsx` (380 quadrats), the quadrat sheets of the two Dryad deposits of Greuel et al. (2021), and the NT deposit's site sheet `All_site_info_NT.xlsx`, from Dryad's version downloads (NT version 5 of 2026-05-18, SK version of 2021-02-18).
- Prediction point: a caribou habitat biologist revising a boreal caribou range plan wants the forage lichen of a stand in a burn nobody surveyed, from its location, ecoprovince, stand type and years since fire. A range needs 65% undisturbed habitat and every burn under 40 years counts as disturbed ([federal fact sheet](https://www.canada.ca/en/environment-climate-change/services/species-risk-public-registry/recovery-strategies/woodland-caribou-boreal-population-fact-sheet.html)), while NWT monitoring found that forage lichens need 45 to 70 years to recover ([CIMP](https://climatelibrary.ecc.gov.nt.ca/dataset/4bcc94fc-cb61-400e-858a-1bac4526ffcf)). The source names managers, not one actor: its goal is "accurately predicting the availability of lichen forage under current and future fire regimes" (Introduction), and its relationships "support the development of the first landscape level and regional level, spatial predictions of forage lichen biomass for several boreal and barren-ground caribou herds"; "Managers should consider these regional and stand-type differences when developing strategies for caribou habitat management" (Discussion). The paper was read from the publisher's PDF (Wayback Machine copy of 2021-07-16; Andrej read the HTML on 2026-11-03).
- The rows: Northwest Territories, "Lichen communities data collected in boreal forests from 2016-2018", "5, 1 m x 1 m quadrats at each plot"; Saskatchewan, "collected 2015-2016", "2, 2 m x 2 m quadrats at each plot" (the sheets' metadata). The sheets hold 326 NT and 190 SK plots, against the 346 and 221 of the Dryad abstracts. The 20 missing NT plots are in the deposit's `Quadrat_cover_data_NT.xlsx` (346 plots), so the authors left them out of the lichen sheet (already in its 2021 version); they stay out, since adding them back would need a target from our inferred formula. Anomaly: the 31 missing SK plots are explained neither in the files nor in the paper, whose analysis counts "n = 2014 samples across 567 sites" (Results, "Predicting lichen biomass accumulation"), close to the 2,010 quadrats here, so the missing plots may have had no quadrat data.
- Version: we ship the authors' 2022 revision of the NT sheet (Dryad version 4 of 2022-06-23, unchanged since). Against the 2021 file it drops five extra zero quadrats of plot CG2-5A, which had 10 rows, and adds the missing fifth quadrat of F6-7B (`F6-7B-6`, 0) and the constant `species` column; the other 1,629 quadrats are identical. The year stays 2021, the first publication.
- Target: `forage_lichen_biomass_kg_ha` is the published `kgha.volperm2`, "Biomass of live lichen species, estimated by standardize live lichen volume", the pooled forage groups (C. mitis and C. arbuscula, C. rangiferina and C. stygia, C. stellaris, C. uncialis). For NT it reproduces as 12.633 x the sum of percent cover x live depth over the four forage groups (median ratio 12.6333 over the 945 quadrats with forage cover in `Quadrat_cover_data_NT.xlsx`); SK has no cover sheet. One pooled allometry serves both regions: biomass = 0.013 x live volume (R^2 0.88 on 203 destructive samples; 12.633 is that slope in kg/ha per percent cover x cm), as "the allometric relations did not vary among ecoprovinces for the pooled Cladonia spp." (P = 0.66; Results, "Allometric equations"). SK crews measured total lichen height only; the authors took live height as 0.76 of it, "the mean ratio of live to total lichen biomass in the sorted SK samples" (Methods, "Lichen biomass allometry"), which the SK files cannot reproduce. The destructive samples (`Destructive_biomass_sample_*.xlsx`) are the allometry's calibration data, not task rows. Chosen over the cover-based `kgha.areaperm2` because the authors' presence flag `non_zero` equals volume biomass > 0 in all 2,010 quadrats, while cover biomass > 0 differs in 2 SK quadrats (plot 2015-054).
- Kept on kg/ha, not logged, for this task's own reasons (Andrej, 2026-11-03): the planner needs forage in kg/ha, and trained on log1p and back-transformed, every probed family falls below the training mean on RMSE in kg/ha (30 shipped splits, untuned; skill against the training mean, raw against log1p: random forest +0.097 against -0.045, small LightGBM +0.103 against -0.030, means; ridge's log1p model is worse on 27 of 30 splits).
- Dropped `kgha.areaperm2`: it is 61.934 kg/ha times the quadrat's percent cover in every row (NT on a 0.5% grid, SK on 0.1%), the same survey's measurement of the target's own cover, unknown for an unsurveyed stand (LEAK-10, a part of the target). Dropped `non_zero`, the indicator of a positive target (LEAK-10).
- Dropped the quadrat label (`quadrat`, `plot.quadrat`: positions 0, 6, 12, 18, 24 in NT, `nw` and `se` in SK), an identifier within a plot; `species`, constant (`Cladonia spp.`, NT only); `acronym` and `acronym1`, one-to-one recodings of `ecoprovince` (CLEAN-5). Kept `ecozone` and `jurisdiction` (the published `design`), coarser levels of the ecoprovince; `jurisdiction` also marks the protocol, 1 m2 quadrats in NT and 4 m2 in SK.
- Anomaly: plot F8-3A labels one quadrat `8` where every other plot has `6`; it is the plot's fifth quadrat, and the label is dropped anyway.
- Coordinates (Andrej, 2026-11-09): every NT plot takes the start of its belt transect from the authors' site sheet `All_site_info_NT.xlsx` (`Lat_start`, `Long_start`, 4 to 6 decimals, text with a decimal comma), where the lichen sheet gives a 0.01 degree grid; SK's own sheet gives 12 or 13 decimals. The start places the plot, not each quadrat along the transect. For 323 NT plots the grid point lies a median 0.30 km from the site sheet's start (90th percentile 0.51 km, at most 0.59 km), and on the grid 244 of the 326 plots shared their coordinate with another plot, mostly the A and B plots of one site; in the site sheet none do. The planner knows where the stand is (USE-6), and the authors published the starts in the same CC0 deposit.
- Repair (2026-11-01): three NT plots, 15 rows, were wrong on the grid by more than 0.01 degree (Decisions). CG3-31A carries CG2-35A's coordinate (62.22, -116.33), 162 km from its site-mates; the site sheet puts it at 60.77, -116.56 with them, so it also takes their ecoprovince, Hay and Slave River Lowlands for Great Bear Plains (the ecozone stays Taiga plains). F13-5A and F13-5B sit 7.8 and 7.9 km off, at 63.03, -114.35 against 63.00, -114.21. The grid, with these three set to the site sheet rounded to 0.01 degree, is kept only to link areas that share an exact recorded coordinate (the next bullets) and is not shipped; until 2026-11-09 it was also the shipped coordinate.
- Every input is constant within a plot, so the quadrats of a plot share one feature vector and differ only in the target; they stay as the source's rows (SPLIT-26). Each plot counts once in the score (Lennart, 2026-11-08): the RMSE weights a quadrat by 1 over its plot's number of quadrats (`plot_weight`: 0.2 for the five of an NT plot, 0.5 for the two of an SK plot, so 1 per plot), a scoring column for the metric only, no feature and no training weight. A model predicts one value per plot, so the weighted MSE splits into a fixed within-plot floor plus the squared error of the plot means with each of the 516 plots counted once, and the weighted RMSE ranks models exactly like that stand score (Kendall tau 1 on all 30 shipped splits; SPLIT-23). Unweighted, the per-quadrat RMSE declared until then counted an NT plot 2.5 times an SK plot (5 quadrats against 2; NT holds 81% of the quadrats but 63% of the plots), a weighting the survey protocols set while the planner acts on stands. The two scores mostly agree: Kendall tau 0.81 per split on average (the lowest split 0.00 or 0.21, depending on the run) and 0.86 for the ranking by the mean over the splits (8 untuned predictors: random forest, extra trees, two LightGBM, two ridge, knn and the training mean); that ranking swaps only two pairs, whose difference is noise (the training mean against ridge, paired t -0.45 over the 30 splits, and against knn, t -1.14). Tau depends on the model set: with a median and a zero predictor added it is 0.84 per split and 0.91 for the ranking. 28.8% of the target's variance lies within a plot, a floor no model can go below. Hence 518 exact duplicate rows (506 at 0), all quadrats of one plot, and the 976 rows the check counts as sharing their inputs with a row of another target (1,646 rows sit in an input group with more than one target). Since the site sheet's coordinates (2026-11-09) no two plots share every input; on the 0.01 degree grid sibling plots did, which added 14 copies and raised the share within identical inputs to 32.5%. No feature vector occurs in two groups, so the split keeps every copy on one side (LEAK-18: few features, natural repeats).
- Exposure (MET-14, MET-15; 2026-11-06): none. The lichen of a quadrat is an amount over a sampled area, which the source folds into the target: it ships the amount per unit area that MET-14 asks for (kg/ha). The sampled area, a 1 m2 quadrat in NT and a 4 m2 quadrat in SK, is a protocol constant set by `jurisdiction`, not realized, so LEAK-41 has nothing to remove; the planner decides per stand, not per sampled m2, so no exposure weight follows (MET-15). The score's `plot_weight` (above) is no exposure either: a design weight that gives each plot one vote, set by `jurisdiction`, a feature, so MET-15 asks for no training weight (2026-11-08).
- Zeros: 813 of 2,010 quadrats (40.4%; NT 40.7%, SK 39.5%) have a target of 0, the presence part of the authors' hurdle model ("to account both for the heterogeneous nature of lichen presence (zero-inflation)", Dryad abstract). 811 have no forage-lichen cover; 2 in plot 2015-054 have cover but volume 0 and stay 0, as the authors' presence flag has them.
- Note: `years_since_fire` (`TSSRF`, "Time since stand replacing fire") is the survey's stand age per plot, not a fire-map value. The 145 NT control plots (725 rows, 36%) lie in areas with "no recorded burn history" (Dryad NT methods) and carry ages of 33 to 241 years, so theirs were dated in the field: from four (SK) or five (NT) tree cores or disks per site, "the time since stand-replacing fire based on clusters of tree ages (<20-yr range)" and, "at sites without a clear cohort of similar-aged trees, and with no recorded fire history", "the ring count of the oldest sampled tree" (Methods, "Forest stand composition and structure"). The sites were chosen by fire-record age class (NT: 37-38 and 46-49 years after fire, and controls ">70 yr" with no recorded burn; Methods, "Site selection"); only 26 of 110 multi-plot NT sites share one age. A planner has an inventory age or "older than the fire record". Capping the age at assumed fire-record horizons (51 years in NT, 70 in SK, our assumption) costs 0.01 to 0.03 R^2 on the shipped splits (random forest 0.007, ridge 0.024, small LightGBM 0.032; SE 0.016 to 0.021). Kept: a stand age is known at the prediction point (USE-6), and the gap is named in the fit. `stand_type` is likewise the crew's class ("Stand types, Hart et al. 2019"), where a planner has the inventory's.
- Grouped by burn area. A group is an NT burn scar or unburned area, the plot-name prefix (`F1` of `F1-22A`; the codebook: "Plot location: Burn Scar or Unburned area -xxx"), merged with any area that shares an exact recorded coordinate on the lichen sheet's 0.01 degree grid: only CG2 and F2 join (CG2-4A and F2-22A/B share 62.64, -116.25 on the grid and lie 0.28 and 0.42 km apart in the site sheet). Each SK plot is its own group, since SK names ("Year -xxx") carry no burn key. 216 groups, 26 NT and 190 SK; the largest, CG2 with F2, holds 200 rows (10.0%). Burn areas hold 18.4% of the NT target's sum of squares. The use case predicts for burns nobody surveyed (SPLIT-1, SPLIT-4); under the former site split, 94.3% of NT test quadrats had another site of their own burn area in training.
- Note: SK burns are not recovered (Andrej, 2026-11-10). SK plots share burns that their names do not record: 71 of the 190 SK plots have another SK plot of the same fire year (the survey year in the name minus `TSSRF`) within 5 km, and 94 of the 190 lie inside a burn polygon of their fire year (1 year either way) in Natural Resources Canada's fire maps (the agencies' fire perimeters, NFDB, and the National Burned Area Composite, NBAC), 69 of them in 20 burns of 2 to 9 plots; with one group per plot, 88% of the SK test plots in such a burn have a burn-mate in training. The effect is small (2026-11-09; untuned random forest, LightGBM and ridge, 3 seeds, the 30 splits): burn-mates in training flatter the SK RMSE by about 5 kg/ha (2 kg/ha overall), against an SK RMSE of about 1,230 kg/ha with a fold-draw SE of about 40, and grouping by the mapped burns (shipped on 2026-11-09 only) moved no model in rank. The maps are not used: they reach only half of the SK plots (none of the 66 dated before 1945, where SK's mapped record starts), they would add about 2 GB of outside data and a shapefile reader to the build, and NFDB keeps only its current version online, so a later build could stop until the file names are updated.
- Note: a test quadrat lies a median 22 km from the nearest training plot in NT and 3.4 km in SK (median per split, mean over the 30 splits; 2.4 km in NT under the former site split), against 95 km for a random point in the NT study hull and 15.6 km in the SK hull. SK plot means (log1p) still correlate with other plots nearby (r = 0.73 under 1 km on 16 pairs, 0.42 at 2 to 5 km, about 0.2 out to 50 km), so SK stays the laxer region; between plots of different NT areas r peaks at 0.21 (5 to 10 km) and is about 0 beyond 10 km.
- Note: ridge loses its skill under this split (-0.085 against the training mean, below it on 8 of 30 splits, in the probes of 2026-11-01; +0.13 under the former site split), while the random forest keeps +0.097; on the container's inputs (without `plot`; 2026-11-09) ridge scores +0.008 and falls below the mean on 7 of 30, so its skill swings with the fold draw. Its ecoprovince effects, learned from a handful of burns (Great Bear Plains has 5 NT areas, with means from 270 to 3,453 kg/ha), do not reach a new burn: without the three region labels ridge scores +0.064. Each label is known for every stand and the source names ecoprovince as a predictor, so they stay.
- The source's model and metric: a hurdle model, a binomial GLM of presence on stand age, stand type and ecoprovince and a nonlinear mixed-effects logistic growth model of biomass given presence, chosen by AICc and ANOVA; the combined model is judged in sample by "the R2 of a linear regression between measured lichen biomass and predicted lichen biomass" (Methods, "Modeling site-level mean biomass"), "a relatively weak but significant fit (R2 = 0.18, P < 0.001)" (Results, "Combined predictions"). No held-out error is reported. That R^2 is a squared correlation, blind to a biased forecast, so it cannot rank models; the task scores `rmse` on kg/ha, the planner's unit (Andrej, 2026-11-03: "We can keep RMSE in this case"), with each plot counted once (Lennart, 2026-11-08). It is declared from the context, since the fallback takes no weight.
- Probes (2026-11-01, untuned, the 30 shipped splits): random forest skill +0.120 against the training mean (above it on 93% of the splits), LightGBM +0.033, linear -0.075 (it swings with the fold draw); no task-probe flag, no leak-probe flag (no feature alone above the mean, no exact feature copy across the split). A random split by quadrat would give LightGBM R^2 0.440 against 0.015 by burn area. On the RMSE with each plot counted once (2026-11-08), the random forest scores 1,159.8 kg/ha against the training mean's 1,250.0, better on 80% of the splits; still no task-probe flag. From 2026-11-09 the probes read the model inputs only, without `plot` (the probes before read it as a feature). On the site sheet's coordinates (2026-11-09, same folds) the random forest scores 1,164.3 against 1,250.0, better on 77% of the splits; no flag. Back on one group per SK plot (2026-11-10) the probes give these numbers again: task probe as above, no flag; group probe LightGBM R^2 0.408 on random folds against -0.035 on the burn-area folds; leak probes: no flag (no feature alone above the mean, no exact feature copy across the split).
- Coordinates of the NT plots (2026-11-09): on the same 30 splits, the site sheet's coordinates against the grid change the random forest's RMSE by +4.2 kg/ha (SE 3.3), LightGBM's by +3.9 (SE 8.9) and ridge's by -0.4 (SE 0.1): within noise.
- Note: held for training rows only, not shipped (Andrej, 2026-11-09): the authors measured these for the surveyed plots and quadrats, which a model could learn from, but a planner has none of them for a stand nobody surveyed. The cover-based biomass `kgha.areaperm2` (61.934 kg/ha times the quadrat's percent forage-lichen cover; Spearman 0.994 with the target in NT, 0.990 in SK) and the presence flag `non_zero` (equal to target > 0 in all 2,010 quadrats), both dropped in `_clean`. The NT ground covers of `Quadrat_cover_data_NT.xlsx` (11,627 rows: percent cover of 36 attributes such as feathermosses, litter, Sphagnum, ash and each forage-lichen group, with live and total depth for the lichens, in 1,718 quadrats of 346 plots, all 326 shipped NT plots among them; the forage-lichen covers and depths are the target's own inputs), never read. The destructive calibration samples of `Destructive_biomass_sample_NT.xlsx` and `Destructive_biomass_sample_SK.xlsx` (342 and 256 rows: 155 and 72 harvested bags from 93 and 61 plots, with cover, live and dead depth, volume and dry weight), the allometry's calibration data, never read. They would need a training-only role, which the format does not have yet (MET-14, LEAK-41 and MET-16 require the drop today).
- CC (2026-11-09, Andrej): B, "Site-sheet coordinates as features": every NT plot ships its transect start from `All_site_info_NT.xlsx`; the 0.01 degree grid only links CG2 and F2 and is not shipped.
- CC (2026-11-09, Andrej): B, "Burn id from the national fire polygons. Before finally adding this, ablate it and analyze the impact of this decision": the SK plots are grouped by the NFDB or NBAC burn of their fire year, implemented after the ablation; superseded on 2026-11-10 (next bullet).
- CC (2026-11-10, Andrej): (a), "Back to A, with the note": one group per SK plot again; the grouping by the fire maps of 2026-11-09 is removed, and its measured effect is in the notes ("SK burns are not recovered").
- Time basis: RetrospectiveFillIn: the plots were surveyed once, and the use case fills in lichen biomass in burns nobody surveyed; the split holds out whole burn areas. It cannot test a later survey.

## Splits

Repeated 3-fold cross-validation keeping each group of `burn_area` whole (shuffled group k-fold, a new draw per repeat): 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 2,010 rows (SPLIT-33).

Grouped splits on the burn area: every plot of a burn scar or unburned area of the Northwest Territories (merged where two areas share a coordinate, only CG2 and F2) stays on one side with all its quadrats, and each Saskatchewan plot on its own, since SK plot names carry no burn key. 216 groups, 72 per test fold; test folds hold 299 to 1,028 rows, since the largest group holds 200. A test quadrat lies a median 22 km from the nearest training plot in NT and 3.4 km in SK, against 95 km for a random point in the NT study hull, so stands far from any survey may still be harder than the folds show, SK most: SK plots of one burn can fall on both sides (94 of 190 lie inside a mapped burn of their fire year; burn-mates in training flatter the SK RMSE by about 5 kg/ha). Ridge falls below the training mean on 7 of 30 splits (untuned, the container's inputs), because ecoprovince effects learned from a handful of burns do not reach a new burn; the random forest keeps its skill.

10 repeat(s) x 3 fold(s) with seed 4267; train 982 to 1,711 rows, test 299 to 1,028 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1407 | 603 |
| 0 | 1 | 1267 | 743 |
| 0 | 2 | 1346 | 664 |
| 1 | 0 | 1711 | 299 |
| 1 | 1 | 1003 | 1007 |
| 1 | 2 | 1306 | 704 |
| 2 | 0 | 1029 | 981 |
| 2 | 1 | 1449 | 561 |
| 2 | 2 | 1542 | 468 |
| 3 | 0 | 1351 | 659 |
| 3 | 1 | 1485 | 525 |
| 3 | 2 | 1184 | 826 |
| 4 | 0 | 1475 | 535 |
| 4 | 1 | 1322 | 688 |
| 4 | 2 | 1223 | 787 |
| 5 | 0 | 1222 | 788 |
| 5 | 1 | 1383 | 627 |
| 5 | 2 | 1415 | 595 |
| 6 | 0 | 1122 | 888 |
| 6 | 1 | 1426 | 584 |
| 6 | 2 | 1472 | 538 |
| 7 | 0 | 1465 | 545 |
| 7 | 1 | 1309 | 701 |
| 7 | 2 | 1246 | 764 |
| 8 | 0 | 1221 | 789 |
| 8 | 1 | 1445 | 565 |
| 8 | 2 | 1354 | 656 |
| 9 | 0 | 1334 | 676 |
| 9 | 1 | 982 | 1028 |
| 9 | 2 | 1704 | 306 |

</details>

## Group structure

One group is a burn scar or unburned area of the Northwest Territories (the plot-name prefix, `F1` of `F1-22A`; the codebook's "Plot location: Burn Scar or Unburned area -xxx"), merged with any area that shares an exact coordinate on the lichen sheet's 0.01 degree grid (only CG2 and F2 join, 0.3 to 0.4 km apart), with all its plots and quadrats. Each Saskatchewan plot is its own group, as SK plot names carry no burn key. 216 groups: 26 NT of 10 to 200 quadrats and 190 SK of 2. The use case is a stand in a burn nobody surveyed: a range-plan biologist estimates forage across a caribou range, where most stands have no plot. Quadrats of one plot share every input, and plots of one area stand in the same burn scar or unburned area (18.4% of the NT target's sum of squares lies between areas), so all stay on one side. Stricter than the source, which fits its models to all plots. Each quadrat is one prediction.

| field | value |
|---|---|
| group column | `burn_area` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 216 |
| rows per group (min / median / max) | 2 / 2.0 / 200 |
| largest group | 10.0% of the rows |
| test groups per fold | 72 |
| groups of two or more rows with a single label | 26.4% |
| nearest neighbour in the same group | 100.0% of the rows (chance: 4.1%) |
| label variance explained by the group | 0.35 (shuffled groups: 0.10) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. The target is the volume-based biomass; the cover-based one is dropped

The authors' presence flag follows the volume estimate in every quadrat, and the cover estimate is a fixed multiple of the quadrat's percent cover, a part of the target.

| jurisdiction | quadrats | non_zero = (volume biomass > 0) | non_zero = (cover biomass > 0) | cover biomass / 61.934 on a 0.1% grid | Spearman volume vs cover biomass |
|---|---|---|---|---|---|
| NT | 1630 | 1630 | 1630 | 1630 | 0.994 |
| SK | 380 | 380 | 378 | 380 | 0.99 |

### 2. The NT plots take the site sheet's coordinates; three were wrong on the task sheet's grid

The authors' site sheet gives each NT plot's transect start to 4 to 6 decimals, where the task sheet rounds to 0.01 degree: for the other 323 plots the grid point lies a median 0.30 km from the start (at most 0.59 km). On the grid CG3-31A carries CG2-35A's coordinate, 162 km from its site-mates, and F13-5A and F13-5B sit about 8 km off. The grid, with these three corrected, only links areas that share a coordinate and is not shipped.

| plot | task sheet (grid) | task sheet ecoprovince | site sheet (shipped) | km apart | grid for the link only | shipped ecoprovince |
|---|---|---|---|---|---|---|
| CG3-31A | 62.22, -116.33 | Great Bear Plains | 60.765570, -116.561500 | 162.2 | 60.77, -116.56 | Hay and Slave River Lowlands |
| F13-5A | 63.03, -114.35 | Coppermine River and Tazin Lake Uplands | 63.003379, -114.206875 | 7.8 | 63.00, -114.21 | Coppermine River and Tazin Lake Uplands |
| F13-5B | 63.03, -114.35 | Coppermine River and Tazin Lake Uplands | 63.002660, -114.205656 | 7.9 | 63.00, -114.21 | Coppermine River and Tazin Lake Uplands |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `dataset_duplicate_rows`: 518 exact copies, 506 of them at 0, all quadrats of one plot, since every input is a plot attribute. Each copy stays in one group, so no test row has a copy in training (LEAK-18: few features, natural repeats; Andrej, 2026-11-03; recounted 2026-11-09 on the site sheet's coordinates, where sibling plots no longer share every input).
- `dataset_conflicting_duplicate_rows`: Quadrats of one plot share their inputs and differ in lichen: 976 rows. 28.8% of the target's variance lies within a plot, a floor no model can go below; no two plots share every input. Each input vector stays in one group (Andrej, 2026-11-03; recounted 2026-11-09).

## Data checks

### Feature summary

<details>
<summary>Show the table (11 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| plot | category | 0 | 0 | 516 | F9-9B, F9-9A, F6-16C, F6-1A, F6-1B, F6-1C, F6-20A, F6-20B, F6-21A, F6-21B |
| stand_type | category | 0 | 0 | 7 | Jack pine, Well-drained spruce, Conifer mix, Poorly-drained spruce, Deciduous-c… |
| jurisdiction | category | 0 | 0 | 2 | NT, SK |
| ecozone | category | 0 | 0 | 3 | Taiga plains, Taiga shield, Boreal shield |
| ecoprovince | category | 0 | 0 | 4 | Hay and Slave River Lowlands, Coppermine River and Tazin Lake Uplands, Athabasc… |
| burn_area | category | 0 | 0 | 216 | area_011, area_012, area_013, area_010, area_023, area_022, area_014, area_021,… |
| forage_lichen_biomass_kg_ha | float64 | 0 | 0 | 847 | 0.0, 9.475, 6.3167, 12.6333, 18.95, 15.7916, 8.4222, 25.2666, 11.5805, 35.7943 |
| latitude | float64 | 0 | 0 | 516 | 60.7174, 60.6993, 60.7862, 62.9805, 62.959, 62.6672, 63.0464, 63.0699, 61.1456,… |
| longitude | float64 | 0 | 0 | 516 | -115.1072, -116.4699, -116.5713, -115.8316, -116.1715, -116.1765, -114.1245, -1… |
| plot_weight | float64 | 0 | 0 | 2 | 0.2, 0.5 |
| years_since_fire | int64 | 0 | 0 | 137 | 40, 39, 42, 34, 35, 33, 43, 71, 41, 36 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 40.45 | 4.005 | 0.266 | 1.44724e+06 | 9.243 | log1p | 18618.3 | 17802.6 | lognormal |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| forage_lichen_biomass_kg_ha | 2010 | 522.126 | 1203.01 | 0 | 13126 |
| years_since_fire | 2010 | 72.8741 | 41.8146 | 1 | 241 |
| latitude | 2010 | 61.1058 | 2.2585 | 55.4786 | 65.8985 |
| longitude | 2010 | -114.266 | 5.42363 | -128.244 | -102.009 |
| plot_weight | 2010 | 0.256716 | 0.117495 | 0.2 | 0.5 |

### Categorical features

<details>
<summary>Show the table (24 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| burn_area | 1 | area_011 | 200 | 9.95 |
| burn_area | 2 | area_012 | 150 | 7.46 |
| burn_area | 3 | area_013 | 135 | 6.72 |
| burn_area | 4 | area_010 | 120 | 5.97 |
| burn_area | 5 | area_023 | 110 | 5.47 |
| ecoprovince | 1 | Hay and Slave River Lowlands | 730 | 36.32 |
| ecoprovince | 2 | Coppermine River and Tazin Lake Uplands | 620 | 30.85 |
| ecoprovince | 3 | Athabasca Plain and Churchill River Uplands | 380 | 18.91 |
| ecoprovince | 4 | Great Bear Plains | 280 | 13.93 |
| ecozone | 1 | Taiga plains | 1010 | 50.25 |
| ecozone | 2 | Taiga shield | 620 | 30.85 |
| ecozone | 3 | Boreal shield | 380 | 18.91 |
| jurisdiction | 1 | NT | 1630 | 81.09 |
| jurisdiction | 2 | SK | 380 | 18.91 |
| plot | 1 | F9-9B | 5 | 0.25 |
| plot | 2 | F9-9A | 5 | 0.25 |
| plot | 3 | F6-16C | 5 | 0.25 |
| plot | 4 | F6-1A | 5 | 0.25 |
| plot | 5 | F6-1B | 5 | 0.25 |
| stand_type | 1 | Jack pine | 640 | 31.84 |
| stand_type | 2 | Well-drained spruce | 581 | 28.91 |
| stand_type | 3 | Conifer mix | 295 | 14.68 |
| stand_type | 4 | Poorly-drained spruce | 243 | 12.09 |
| stand_type | 5 | Deciduous-conifer mix | 121 | 6.02 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-d559-7cad-8aa7-1312a10bd067 |
| checksum | v2:931e7a129ef70bfa6b0765523275a33f9b97455b338475ba80817af3b53d3100 |
| built_at | 2026-12-14T02:59:39+00:00 |
| path | boreal_postfire_lichen_biomass/01a2727d-d559-7cad-8aa7-1312a10bd067 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
