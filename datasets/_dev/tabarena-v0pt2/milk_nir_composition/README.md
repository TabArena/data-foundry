---
report_format: data-foundry-report-v2
unique_name: milk_nir_composition
container_format: 2
checksum: v2:8582362edae86e9066fbcb59ad00dab9d4f7314b3a79f91cde22490291aebfb3
build: null
build_stale: false
data:
  n_rows: 1224
  n_features: 261
  dtypes:
    category: 1
    datetime64[ns]: 2
    float64: 258
    int64: 1
  n_test_dataset_rows: null
task:
  target: fat_percent
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: milking_end
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
  special_features:
    nir_transmittance: spectrum, a group of 256 columns (near_infrared, raw, nm 960
      to 1689.3); numbers a model can read; recommended encoding spectrum-as-is-r1
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 3
  time_horizon_unit: days
  time_gap: 3
  time_gap_unit: days
  reason: 'Five test windows, each one measurement week of the trial: weeks 8 (from
    2017-07-25), 7 (from 2017-07-11), 6 (from 2017-06-27), 5 (from 2017-06-13) and
    4 (from 2017-06-08). The trial did not sample continuously: it took eight bursts
    of samples, one per measurement week, with no milking in the deposit between them;
    weeks 2 to 8 each lasted 22 to 46 hours (two or three calendar days), week 1 85
    hours (2017-05-24 to 05-28), and 1.3 to 12.9 days lie between the end of one burst
    and the start of the next. A window runs three days from its start and holds one
    burst whole (162, 168, 84, 166 and 59 milkings). Each trains on every milking
    more than three days before the window starts (1,062, 894, 810, 644 and 585 milkings:
    86.8%, 73.0%, 66.2%, 52.6% and 47.8% of the rows), the calibration maintenance
    the source asks for ("how to maintain them in time", data paper section 1; the
    research article: "By adding new samples to the calibration set ... the models
    can be made robust"). The test weeks start 5 to 14 days apart, so the calibration
    is refitted about every week or fortnight; on a farm the references come from
    milk recording every 4 to 6 weeks. A three-day gap stands for the laboratory''s
    delay ("within no more than three days"); weeks 4 to 8 start 4 to 13 days after
    the last milking of the week before them, so the gap removes no row. Weeks 1 to
    3 (585 milkings) only train. Week 4 trains on under half the rows (47.8%), the
    curator''s exception to the half-data floor (SPLIT-14), granted by Andrej (2026-12-02,
    kept 2026-12-03): the source''s own real-time evaluation trained on week 1 alone
    (308 of 1,165 samples, 26.4%) and tested the seven later weeks, so a few-to-many
    calibration is the source''s own setting. Week 3 is not tested (the curator''s
    decision of 2026-12-03): it began 1.3 days after week 2 ended, so with the three-day
    gap its whole burst trains on week 1 alone (25.8%, under the 30% floor), and a
    window from its second day (30.6%) would cut the burst and test it only in part.
    The source''s protocol itself (train on week 1, test weeks 2 to 8) is one split,
    under the 30% floor. An IID split of the 1,224 milkings would get 30 splits (SPLIT-15);
    five windows of one burst each are what the trial''s sampling bursts give with
    the laboratory''s delay kept and no window under 30%: windows per day or per session
    inside a week share the week''s training side (a week''s days lie within the three-day
    gap of one another), and week 2 would train on 18.2 to 24.6%. The cows recur across
    the windows, as on a farm: 98.5% of a window''s test milkings on average (98.9%
    pooled) are of a cow seen in training, all of them in the windows of weeks 4,
    5 and 8; four cows that calved during the trial appear only in weeks 6 to 8 and
    are new to the model in their first test window.'
  n_train:
    min: 585
    max: 1062
  n_test:
    min: 59
    max: 168
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_train_under_half: 'Granted by the curator (Andrej, 2026-12-02, kept 2026-12-03):
      week 4 (from 2017-06-08) trains on 47.8% of the milkings, beside weeks 5 to
      8 on 52.6 to 86.8%; the source''s own real-time evaluation trained on week 1
      alone (26.4%) and tested the later weeks, so a few-to-many calibration is the
      source''s setting, and the window adds the earliest whole-burst calibration
      update above the 30% floor.'
    splits_dimensions_off_protocol: '5 of the 30 splits an IID split would get (Andrej,
      2026-12-03): the trial sampled in eight bursts, one per measurement week, with
      no milking between them; with one burst per window, the laboratory''s three-day
      delay as the gap and no window under 30%, they give five training sides; windows
      per day or session inside a week share the week''s training side, and earlier
      whole bursts would train on under 30%.'
decisions:
- Spectrum rebuilt with each milking's own references
- Samples of fresh cows kept
---

# milk_nir_composition

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `fat_percent`, scored with `rmse` on temporal splits by `milking_end`. 1,224 rows and 261 features. Source: Other (2023).

Not built yet. The current definition gives checksum `v2:8582362edae86e9066fbcb59ad00dab9d4f7314b3a79f91cde22490291aebfb3`.

## In brief

**Question.** What is the fat content of a cow's milk from one milking, read by an on-farm near-infrared sensor on a milking robot, in the weeks after the sensor was calibrated?

**Use case.** A dairy farm's milking robot reads each milking with a near-infrared sensor and predicts its fat content at once, to monitor each cow's health and milk quality without waiting for a laboratory; the calibration is updated as new laboratory references arrive.

**One row.** One milking of one of 41 Holstein cows on the Hooibeekhoeve experimental farm (Geel, Belgium), May to July 2017, sampled when a feeding trial took a laboratory sample (22% of the milkings).

**Predicted.** The milk's fat content in percent by weight, from the laboratory's mid-infrared reference analysis.

**Known at prediction time.** At the end of the sensor's cycle, up to 144 seconds after the milking: the milk sample's near-infrared transmittance spectrum (256 pixels, nominally 960 to 1690 nm) referenced with that milking's own dark and white readings, the cow, the milk yield, the time since the previous milking, and the times of this and the previous milking.

**What the test data stands for.** Each test window is one later week of measurements, the trial's sampling burst of that week (five windows: weeks 4 to 8); the model trains on every milking more than three days earlier, as a calibration maintained with the references received so far.

**Our changes to the source.** We rebuild the spectrum from the sensor's raw counts with each milking's own references, as the deposit's normalised spectrum used the whole week's readings, later milkings included. We leave out the raw instrument readings themselves and the other laboratory values of the same sample.

> **Use case fit: direct (the rows, features and split mirror the use case).** The rows are the sensor's own readings on a working farm in time order, with the cows the robot knows, and the test weeks follow the calibration weeks. The trial gave about 160 laboratory references a week, a farm about one per cow every 4 to 6 weeks; days in milk and parity, which a farm knows, are not in the deposit. One farm, one instrument, eight weeks.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/milk_nir_composition.md`](../../../../curation/records/milk_nir_composition.md)
- The original source: <https://doi.org/10.5281/zenodo.8263430>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/milk_nir_composition/`. To get them:

```text
mkdir -p local-data-warehouse/milk_nir_composition
wget -O local-data-warehouse/milk_nir_composition/data_table.csv \
  "https://zenodo.org/records/8263430/files/data_table.csv?download=1"
md5sum local-data-warehouse/milk_nir_composition/data_table.csv  # 7cd61315ad73fbdc6461ad85f59b6f90
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/milk_nir_composition   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/milk_nir_composition   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.8263430 |
| year | 2023 |
| domain | chemistry & material science |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | diazolivares2023milknir |
| rows x columns | 1,224 x 262 |
| task.target | fat_percent |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | milking_end |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSEP, the root-mean-square error of prediction of fat in % w/w on the test samples |
| reference | https://doi.org/10.1016/j.compag.2020.105734 |
| definition | sqrt(mean((y - y_hat)**2)) over the test milkings, fat in % w/w. The source selects PLS models by RMSECV and reports RMSEP, judged against ICAR's RMSEP limits for milk analysers (0.1% for laboratory systems). |

<details>
<summary>Feature types: 1 categorical, 0 string, 2 datetime, spectrum `nir_transmittance`</summary>

- categorical (1): `cow_id`
- string (0): none
- datetime (2): `milking_end`, `previous_milking`
- special feature `nir_transmittance`: spectrum, a group of 256 columns (near_infrared, raw, nm 960 to 1689.3); numbers a model can read; recommended encoding spectrum-as-is-r1; columns `nir_960.00` to `nir_1689.30`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@dataset{diazolivares2023milknir,
  author = {Diaz-Olivares, Jose A. and van Nuenen, Arnout and Gote, Martin J. and Fonseca Diaz, Valeria and
            Saeys, Wouter and Adriaens, Ines and Aernouts, Ben},
  title = {Near-infrared spectra dataset of milk composition in transmittance mode},
  year = {2023},
  version = {0.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.8263430},
  url = {https://doi.org/10.5281/zenodo.8263430}
}
```

</details>

## Sample rows

The first 5 of 1,224 rows of the final frame (the oldest rows: the frame is sorted by `milking_end`); 12 of 262 columns, the target first. Cells are cut at 40 characters.

| fat_percent | cow_id | milk_yield_liters | milking_interval_seconds | milking_end | previous_milking | nir_960.00 | nir_962.86 | nir_965.72 | nir_968.58 | nir_971.44 | nir_974.30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.79 | 57017 | 12.73 | 27256 | 2017-05-24 19:43:44 | 2017-05-24 12:03:21 | 6.01847 | 5.88524 | 5.73626 | 5.5745 | 5.42582 | 5.32692 |
| 4.7 | 53330 | 15 | 34359 | 2017-05-24 19:51:50 | 2017-05-24 10:13:12 | 4.81176 | 4.67846 | 4.52718 | 4.37383 | 4.23021 | 4.13524 |
| 3.35 | 59129 | 13.26 | 33081 | 2017-05-24 20:00:37 | 2017-05-24 10:41:14 | 5.72739 | 5.59565 | 5.44178 | 5.27775 | 5.12441 | 5.02565 |
| 2.69 | 53333 | 18.19 | 30596 | 2017-05-24 20:09:38 | 2017-05-24 11:31:33 | 6.48187 | 6.34926 | 6.19591 | 6.03035 | 5.87663 | 5.77416 |
| 4.6 | 57013 | 13.22 | 39668 | 2017-05-24 20:46:36 | 2017-05-24 09:37:25 | 5.22376 | 5.09689 | 4.9462 | 4.78808 | 4.64583 | 4.54958 |

## Curation notes

We start with `data_table.csv` (Zenodo record 8263430, version 0.0.1, 2023-08-18, md5 7cd61315...; 1,224 rows x 1,038 columns), described in the data paper Diaz-Olivares et al., Data in Brief 51 (2023) 109767 (doi 10.1016/j.dib.2023.109767).

- Prediction point: the end of the sensor's cycle after a milking on the robot. The sensor reads the milk sample 39 to 107 seconds after the end of milking and that milking's dark and white references after it (54 to 122 and 71 to 144 seconds; the data paper says before), so every reading of a milking exists 144 seconds after it ends; the laboratory reference of that sample is still days away ("within no more than three days", data paper section 3.1). Known then: the spectrum, the cow, the milk yield, the interval since the previous milking and the clock times (USE-3, USE-6).
- Target: `Fat` (milk fat, % w/w; MCC Vlaanderen, CombiFoss FT+, ISO 9622), renamed `fat_percent`, unchanged. One target per task: protein and lactose, also published, are other framings of the same spectra (CLEAN-18) and not built. The screening read 402 fat values in the NIR benchmark of Reiter et al. 2026 (arXiv 2605.21544); the deposit has a fat value on all 1,224 rows, and no missing value in any column.
- Sampling: the sensor read only when the feeding trial took a laboratory sample, in eight bursts, one per measurement week (`SET`), with no milking in the deposit between bursts and none of one week inside another's span. Weeks 2 to 8 each lasted 22 to 46 hours over two or three calendar days (59 to 190 milkings), week 1 85 hours (2017-05-24 19:43 to 05-28 08:51, 316 milkings); 1.3 to 12.9 days lie between the end of one burst and the start of the next (weeks 5 to 8 about two weeks apart). A test window of three days from a burst's start holds that burst whole (splits comment).
- The other laboratory values of the same sample (`Prot`, `Lact`, `SCC`, `Urea`) are dropped: they come from the same reference analysis as the target and are not known when the sensor reads (LEAK-10).
- The spectrum, rebuilt from the deposit's raw counts: per pixel, (`Trans_Sample` - `Trans_Dark`) / (`Trans_White` - `Trans_Dark`) with the milking's own dark and white readings, the referencing against a Spectralon white and a black dark standard that the data paper describes for each sample ("with its corresponding white and dark reference") and the preprint names as the default ("a pair ... every time a milk sample spectrum was recorded"). The ratio is positive on every cell (0.0011 to 8.01; white - dark at least 185 counts), so nothing is clipped. The source reads these values as percent transmittance (Table 1's "%"; its absorbance of 4 to 5 at 1450 nm is log10(100/T)), so an absorbance taken from them is lower by a constant 2. State `raw`: referencing only, no smoothing, baseline, scatter correction or derivative. Declared as a spectrum (`special_features`, CLEAN-26).
- The axis: the columns are `nir_<nm>` on the source's nominal axis 960 + 2.86 (p - 1) nm for pixel p, from the data paper (Table 1 note b: 256 pixels of a Carl Zeiss 1.7-256 plane grating spectrometer with a cooled InGaAs array, "distributed across a wavelength range of 960 nm to 1690 nm, at a resolution of 2.86 nm per pixel"), pixel 1 at the short-wavelength end. The source publishes no per-pixel calibration of the array, so the axis is nominal; it puts the window the source removed for its very low transmittance (1360 to 1500 nm, the preprint's Methods) at the pixels whose median transmittance is below 0.03, 1360 to 1492 nm, within about one pixel.
- Not shipped: the deposit's `Trans_Tot`, "Normalized sample transmittance spectra" (Table 1). It is (sample - the week's mean dark) / (the week's mean white - the week's mean dark): to 5e-15 in weeks 2, 3, 7 and 8, and within 2.1e-3 in weeks 1, 4, 5 and 6, whose 46 samples without a reference were in the mean but are not in the deposit (`_decisions`). The data paper describes a pair at the start of each session and every 0.5 h, the preprint a pair with every sample; the deposit follows neither (PROV-13). Each test window is one week, so with `Trans_Tot` a test milking's spectrum depends on the other milkings of its window and on readings up to 45 hours later (85 hours in week 1), which the robot does not have when it predicts (LEAK-30). The references carry no label: ridge on a milking's dark, white or white - dark alone scores as the train mean (0.719 to 0.867 against 0.720 to 0.872). The rebuild's cost on the four windows of weeks 5 to 8 (absorbance, mean RMSE in % fat): ridge 0.0983 to 0.0996, PLS with 15 components 0.1095 to 0.1125, PLS with 30 components on the Savitzky-Golay first derivative 0.0977 to 0.1017 (2.7 standard errors of a bootstrap over cows). Two other causal rebuilds score alike and were not taken, being constructions of ours, not the source's: the mean of the pairs of the past 30 minutes (0.0997, 0.1097, 0.1028; a free window length, and the 46 missing samples' pairs are not in the deposit) and a hold of one pair per 0.5 h of a session, the documented procedure (0.0982, 0.1123, 0.1001; needs session boundaries we infer).
- Dropped as features: the raw instrument blocks `Trans_Dark`, `Trans_White` and `Trans_Sample` (768 columns in digital counts). They are known at the prediction point, and the shipped spectrum is built from each milking's own blocks; alone they predict no better than the train mean. Shipping them would let a method choose its own referencing (how often to take references, how to average them), which the data paper names as a research use; the source's on-farm models read the normalised spectrum. Left out by the curator's decision of 2026-12-02: the rebuilt spectrum trains the better or an equal model with every method measured (ridge, PLS, TabPFN).
- Dropped: `SET`, the trial's week number (1 to 8), which follows from the milking time, and the sensor's timestamps `Time_Dark`, `Time_Sample` and `Time_White` (39 to 144 seconds after the end of milking): their offset from the milking's end tracks the milk yield, which is shipped (r 0.83 for the sample's reading), and adds little beyond it (partial correlation with fat given the yield -0.08).
- Kept as features: `cow_id` (the robot identifies every cow; categorical, 41 cows; kept by the curator's decision of 2026-12-01, as a known input of the robot's own herd), `milk_yield_liters`, `milking_interval_seconds` ("Time difference since the last milking", kept as published; it is 245 to 1,118 seconds shorter than the difference of the two milking timestamps, about one milking's duration), `milking_end` (`Time_Milk`, "end of milking process") and `previous_milking` (`Time_PrevMilk`). The two times are Unix seconds, converted to the farm's wall clock (Europe/Brussels, CEST, UTC+2 for every row) and stored without a time zone.
- Note: 59 samples of five cows (55391, 55392, 55393, 55394, 59137) stay in the data (the curator's decision of 2026-12-01: the data paper's release and the robot's real herd). The related research article (Diaz-Olivares et al. 2020, bioRxiv 10.1101/2020.06.02.129742) removed "Fifty-nine of them [that] originated from four dairy cows that calved during the trial and from one individual animal that was less than five days in milk at the beginning of the experiment. To avoid the inclusion of colostrum samples", leaving 1,165 samples from 36 cows; the data paper releases all 1,224 and names only the 46 samples without a reference as removed. The deposit has no days in milk; without these five cows it gives the article's Table 3 exactly (week 1: 308 samples, weeks 2 to 8: 857), which identifies them. Their milk is not colostrum: its protein reaches at most 3.88% (colostrum's is far above 10%) and its lactose is normal (4.77% on average against 4.70%), so the article's removal also took the transition milk of the weeks after calving. They are the early-lactation milkings health monitoring is for: a fat-to-protein ratio above 1.4, a sign of ketosis, in 11.9% of their samples against 2.0% of the others; and they hold the largest fat value (7.6%, cow 55394, week 8; the article's range ends at 6.25%). As training rows they change nothing measurable (PLS 0.1053 trained with them against 0.1055 without, on the same test rows of the other cows); as test rows they hold 30% of week 8's squared error under ridge (four-window mean 0.0996 with them, 0.0985 without).
- Note: a window's score hinges on a few milkings. Cow 50435's milking of 2017-07-11 21:38 has a laboratory fat of 2.59%, against 4.3 to 5.5% for the cow's neighbouring milkings; it is 67% of week 7's squared error under ridge (four-window mean 0.0996 with it, 0.0838 without), very likely the preprint's fat test error of -1.573, a sample or laboratory mix-up. It stays, as the source kept it (CLEAN-11, PROV-13). The ranking of model families holds on every window.
- No duplicate rows and no duplicate spectra; no missing values.
- Metric: RMSE of fat in % w/w, the source's RMSEP. The related research article (Diaz-Olivares et al. 2020, Computers and Electronics in Agriculture 178:105734) selects its PLS models by the RMSE of cross-validation, reports the RMSEP of the test set (with R2 beside it), and judges the sensor against ICAR's accuracy limits for on-farm and laboratory milk analysers, stated in RMSEP (MET-5: one deliberate criterion). Its real-time models, trained on week 1 and tested on weeks 2 to 8 of the 1,165 samples it kept, reached RMSEP 0.0826% for fat, after removing the 1360 to 1500 nm window, preprocessing and selecting wavelengths (the preprint, Table 4; the journal version was not reachable here). On that protocol (308 and 857 samples) ridge on this spectrum scores 0.101; on the four windows of weeks 5 to 8 0.0996 (absorbance, their mean). The protocols differ, so neither number is a target for the other. Training on week 1 only, instead of on every earlier week, raises ridge's four-window mean to 0.121: the calibration maintenance the windows test.
- Encodings (2026-11-09, on the rebuilt spectrum and the four windows of weeks 5 to 8, untuned: LightGBM with 500 trees, learning rate 0.03, 15 leaves and 30% of the bins per tree; ridge with alpha by GCV on standardised bins; PLS with 15 components; the spectrum alone, mean RMSE in % fat): as it is, LightGBM 0.276, ridge 0.107, PLS 0.107; with ALS and SNV 0.219, 0.095, 0.097; with SNV 0.224, 0.095, 0.097; with the Savitzky-Golay first derivative 0.141, 0.105, 0.104. The derivative lowers LightGBM's error on 4 of 4 windows, SNV ridge's on 3 of 4). The recommended encoding stays the spectrum as it is (CLEAN-26); the benchmark compares the candidates on every vibrational dataset. The train-mean dummy scores 0.798, and the cow's training mean alone 0.575.

## Splits

Expanding-window temporal splits: 5 test window(s) of 3 days, starting at 2017-07-25, 2017-07-11, 2017-06-27, 2017-06-13, 2017-06-08, newest first; train is all earlier data up to a gap of 3 days. The test windows by `milking_end`, as listed: 2017-07-25 to 2017-07-27 (162 test, 1,062 train rows); 2017-07-11 to 2017-07-13 (168 test, 894 train rows); 2017-06-27 to 2017-06-28 (84 test, 810 train rows); 2017-06-13 to 2017-06-15 (166 test, 644 train rows); 2017-06-08 to 2017-06-09 (59 test, 585 train rows).

Five test windows, each one measurement week of the trial: weeks 8 (from 2017-07-25), 7 (from 2017-07-11), 6 (from 2017-06-27), 5 (from 2017-06-13) and 4 (from 2017-06-08). The trial did not sample continuously: it took eight bursts of samples, one per measurement week, with no milking in the deposit between them; weeks 2 to 8 each lasted 22 to 46 hours (two or three calendar days), week 1 85 hours (2017-05-24 to 05-28), and 1.3 to 12.9 days lie between the end of one burst and the start of the next. A window runs three days from its start and holds one burst whole (162, 168, 84, 166 and 59 milkings). Each trains on every milking more than three days before the window starts (1,062, 894, 810, 644 and 585 milkings: 86.8%, 73.0%, 66.2%, 52.6% and 47.8% of the rows), the calibration maintenance the source asks for ("how to maintain them in time", data paper section 1; the research article: "By adding new samples to the calibration set ... the models can be made robust"). The test weeks start 5 to 14 days apart, so the calibration is refitted about every week or fortnight; on a farm the references come from milk recording every 4 to 6 weeks. A three-day gap stands for the laboratory's delay ("within no more than three days"); weeks 4 to 8 start 4 to 13 days after the last milking of the week before them, so the gap removes no row. Weeks 1 to 3 (585 milkings) only train. Week 4 trains on under half the rows (47.8%), the curator's exception to the half-data floor (SPLIT-14), granted by Andrej (2026-12-02, kept 2026-12-03): the source's own real-time evaluation trained on week 1 alone (308 of 1,165 samples, 26.4%) and tested the seven later weeks, so a few-to-many calibration is the source's own setting. Week 3 is not tested (the curator's decision of 2026-12-03): it began 1.3 days after week 2 ended, so with the three-day gap its whole burst trains on week 1 alone (25.8%, under the 30% floor), and a window from its second day (30.6%) would cut the burst and test it only in part. The source's protocol itself (train on week 1, test weeks 2 to 8) is one split, under the 30% floor. An IID split of the 1,224 milkings would get 30 splits (SPLIT-15); five windows of one burst each are what the trial's sampling bursts give with the laboratory's delay kept and no window under 30%: windows per day or per session inside a week share the week's training side (a week's days lie within the three-day gap of one another), and week 2 would train on 18.2 to 24.6%. The cows recur across the windows, as on a farm: 98.5% of a window's test milkings on average (98.9% pooled) are of a cow seen in training, all of them in the windows of weeks 4, 5 and 8; four cows that calved during the trial appear only in weeks 6 to 8 and are new to the model in their first test window.

5 repeat(s) x 1 fold(s) with seed 4267; train 585 to 1,062 rows, test 59 to 168 rows. Prediction horizon: 3 days. Gap between train and test: 3 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1062 | 162 | 2017-05-24 19:43:44 | 2017-07-13 08:44:52 | 2017-07-25 13:52:55 | 2017-07-27 10:22:34 |
| 1 | 0 | 894 | 168 | 2017-05-24 19:43:44 | 2017-06-28 13:03:00 | 2017-07-11 11:49:10 | 2017-07-13 08:44:52 |
| 2 | 0 | 810 | 84 | 2017-05-24 19:43:44 | 2017-06-15 09:08:40 | 2017-06-27 13:06:31 | 2017-06-28 13:03:00 |
| 3 | 0 | 644 | 166 | 2017-05-24 19:43:44 | 2017-06-09 10:45:26 | 2017-06-13 12:06:47 | 2017-06-15 09:08:40 |
| 4 | 0 | 585 | 59 | 2017-05-24 19:43:44 | 2017-06-03 14:19:39 | 2017-06-08 12:50:14 | 2017-06-09 10:45:26 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows milk_nir_composition`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jul 2017 | Tue, Wed, Thu | 162 | 0.868 | mean 3.716, median 3.61, p10 2.742, p90 4.885 | mean 3.495, median 3.53, p10 2.41, p90 4.519 | 3.049 | nir_1423.32 (3.05), nir_1403.30 (2.40), nir_1420.46 (2.29) | 0 |
| 1 | Jul 2017 | Tue, Wed, Thu | 168 | 0.73 | mean 3.663, median 3.65, p10 2.677, p90 4.533 | mean 3.464, median 3.5, p10 2.35, p90 4.5 | 2.686 | nir_1423.32 (2.69), nir_1409.02 (2.51), nir_1429.04 (2.46) | 0.006 |
| 2 | Jun 2017 | Tue, Wed | 84 | 0.662 | mean 3.585, median 3.6, p10 2.45, p90 4.615 | mean 3.451, median 3.49, p10 2.349, p90 4.461 | 2.515 | nir_1411.88 (2.52), nir_1423.32 (2.40), nir_1420.46 (2.36) | 0.0714 |
| 3 | Jun 2017 | Tue, Wed, Thu | 166 | 0.526 | mean 3.472, median 3.52, p10 2.515, p90 4.335 | mean 3.446, median 3.485, p10 2.32, p90 4.507 | 1.625 | nir_1414.74 (1.63), nir_1426.18 (1.61), nir_1417.60 (1.50) | 0 |
| 4 | Jun 2017 | Thu, Fri | 59 | 0.478 | mean 3.343, median 3.4, p10 2.378, p90 4.056 | mean 3.457, median 3.5, p10 2.32, p90 4.52 | 3.201 | nir_1411.88 (3.20), nir_1423.32 (3.08), nir_1426.18 (2.95) | 0 |

## Decisions

### 1. Spectrum rebuilt with each milking's own references

The deposit's Trans_Tot is the week-mean referencing (to machine precision in the weeks it holds whole), so a test milking's spectrum would depend on later readings of its window; the shipped spectrum uses the milking's own dark and white. Largest absolute difference to Trans_Tot per week:

| week | milkings | max_diff_week_mean_reference | max_diff_own_pair |
|---|---|---|---|
| 1 | 316 | 0.00212417 | 0.0378261 |
| 2 | 190 | 5.32907e-15 | 0.0338224 |
| 3 | 79 | 5.32907e-15 | 0.0162497 |
| 4 | 59 | 0.000184638 | 0.0113572 |
| 5 | 166 | 0.000193993 | 0.0343651 |
| 6 | 84 | 0.00162489 | 0.022876 |
| 7 | 168 | 5.32907e-15 | 0.018606 |
| 8 | 162 | 5.32907e-15 | 0.0377214 |

### 2. Samples of fresh cows kept

The research article removed 59 samples of four cows that calved during the trial and one under five days in milk; the data paper releases them, their milk is not colostrum (protein at most 3.88%) and they are the early-lactation milkings health monitoring is for, so they stay. Without these five cows (59 samples here) the deposit gives the article's Table 3 exactly.

| Cow_ID | samples | weeks | fat_mean | fat_max | protein_max | fpr_above_1_4 |
|---|---|---|---|---|---|---|
| 55391 | 15 | 1,2 | 3.73 | 4.21 | 3.65 | 0 |
| 55392 | 15 | 6,7,8 | 3.34 | 4.29 | 3.5 | 1 |
| 55393 | 11 | 6,7,8 | 3.97 | 5.85 | 3.62 | 4 |
| 55394 | 4 | 7,8 | 4.73 | 7.6 | 3.5 | 1 |
| 59137 | 14 | 6,7,8 | 3.74 | 4.66 | 3.88 | 1 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_train_under_half`: Granted by the curator (Andrej, 2026-12-02, kept 2026-12-03): week 4 (from 2017-06-08) trains on 47.8% of the milkings, beside weeks 5 to 8 on 52.6 to 86.8%; the source's own real-time evaluation trained on week 1 alone (26.4%) and tested the later weeks, so a few-to-many calibration is the source's setting, and the window adds the earliest whole-burst calibration update above the 30% floor.
- `splits_dimensions_off_protocol`: 5 of the 30 splits an IID split would get (Andrej, 2026-12-03): the trial sampled in eight bursts, one per measurement week, with no milking between them; with one burst per window, the laboratory's three-day delay as the gap and no window under 30%, they give five training sides; windows per day or session inside a week share the week's training side, and earlier whole bursts would train on under 30%.

## Data checks

### Feature summary

<details>
<summary>Show the table (262 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cow_id | category | 0 | 0 | 41 | 59130, 57361, 50426, 57204, 53337, 57019, 59131, 53330, 57203, 59126 |
| milking_end | datetime64\[ns\] | 0 | 0 | 1224 | 2017-05-24 19:43:44, 2017-05-24 19:51:50, 2017-05-24 20:00:37, 2017-05-24 20:09… |
| previous_milking | datetime64\[ns\] | 0 | 0 | 1224 | 2017-05-24 12:03:21, 2017-05-24 10:13:12, 2017-05-24 10:41:14, 2017-05-24 11:31… |
| fat_percent | float64 | 0 | 0 | 333 | 3.75, 3.01, 4.0, 3.45, 3.65, 2.82, 3.74, 3.88, 3.79, 3.71 |
| milk_yield_liters | float64 | 0 | 0 | 753 | 13.15, 12.27, 12.33, 12.53, 12.0, 13.06, 11.22, 10.57, 10.98, 10.97 |
| nir_960.00 | float64 | 0 | 0 | 1212 | 5.1675, 4.748, 6.2034, 5.4139, 5.2199, 5.6276, 5.1617, 4.8181, 5.1668, 4.9275 |
| nir_962.86 | float64 | 0 | 0 | 1220 | 5.0909, 5.0395, 4.9274, 4.5088, 5.2977, 5.6466, 4.8686, 4.5297, 4.4205, 5.7423 |
| nir_965.72 | float64 | 0 | 0 | 1218 | 5.0441, 5.4527, 4.8934, 5.1653, 4.7135, 4.7186, 6.0919, 5.1551, 5.4938, 4.7261 |
| nir_968.58 | float64 | 0 | 0 | 1216 | 4.1508, 4.7835, 4.8978, 4.6976, 4.7879, 4.5598, 4.6917, 4.4324, 5.0028, 5.822 |
| nir_971.44 | float64 | 0 | 0 | 1215 | 4.7526, 5.5619, 4.6458, 4.8921, 4.5832, 4.629, 4.4146, 4.2941, 4.6735, 4.6127 |
| nir_974.30 | float64 | 0 | 0 | 1218 | 4.315, 4.8122, 4.4687, 4.6781, 4.6291, 4.6323, 4.3206, 4.0124, 3.9036, 5.181 |
| nir_977.16 | float64 | 0 | 0 | 1219 | 4.2665, 5.204, 5.1189, 6.1711, 5.0642, 5.6289, 5.0312, 4.271, 3.9665, 3.8621 |
| nir_980.02 | float64 | 0 | 0 | 1221 | 4.4948, 5.3859, 4.8684, 4.6878, 5.4919, 5.6073, 4.6843, 5.005, 4.2468, 3.9423 |
| nir_982.88 | float64 | 0 | 0 | 1218 | 4.1368, 4.3036, 4.3357, 4.8009, 4.102, 3.948, 4.6765, 4.9987, 4.2352, 3.9357 |
| nir_985.74 | float64 | 0 | 0 | 1219 | 4.7241, 4.7261, 3.8679, 4.7972, 4.5479, 5.4797, 5.6095, 4.6806, 5.0008, 4.2388 |
| nir_988.60 | float64 | 0 | 0 | 1219 | 5.009, 4.699, 5.3515, 4.592, 4.4397, 4.5117, 4.0008, 5.4045, 4.7055, 5.4891 |
| nir_991.46 | float64 | 0 | 0 | 1223 | 5.056, 4.7402, 5.52, 5.6492, 4.7237, 5.0415, 4.2764, 3.981, 3.8762, 4.3419 |
| nir_994.32 | float64 | 0 | 0 | 1214 | 4.7906, 5.1393, 4.6186, 4.5065, 4.1767, 5.5087, 4.7503, 4.7444, 4.4584, 4.654 |
| nir_997.18 | float64 | 0 | 0 | 1219 | 5.7406, 4.6756, 4.2941, 4.5871, 4.952, 4.8272, 5.5968, 5.7332, 4.8067, 5.125 |
| nir_1000.04 | float64 | 0 | 0 | 1219 | 4.6524, 5.2008, 4.5013, 4.1195, 4.1698, 4.8592, 5.1791, 5.7876, 4.2892, 4.3996 |
| nir_1002.90 | float64 | 0 | 0 | 1224 | 5.5127, 4.2906, 5.1807, 5.9407, 4.7072, 4.6728, 4.7878, 4.1795, 5.9421, 4.6221 |
| nir_1005.76 | float64 | 0 | 0 | 1223 | 4.1354, 4.9975, 5.7638, 5.9089, 4.9774, 5.2973, 4.5168, 4.2275, 4.1184, 4.6087 |
| nir_1008.62 | float64 | 0 | 0 | 1224 | 5.6434, 4.4131, 5.3022, 6.0685, 4.8303, 4.7977, 4.9175, 4.3025, 6.0698, 4.7513 |
| nir_1011.48 | float64 | 0 | 0 | 1224 | 5.7124, 4.4756, 5.366, 6.136, 4.8929, 4.8669, 4.985, 4.3688, 6.1403, 4.8194 |
| nir_1014.34 | float64 | 0 | 0 | 1222 | 5.752, 5.2, 6.1107, 5.1707, 5.4966, 4.7035, 4.4184, 4.3031, 5.5781, 5.9584 |
| nir_1017.20 | float64 | 0 | 0 | 1221 | 4.8457, 5.6473, 5.8232, 6.0244, 6.1781, 5.2393, 5.5649, 4.7684, 4.4855, 4.3675 |
| nir_1020.06 | float64 | 0 | 0 | 1218 | 4.4922, 5.0455, 5.0917, 4.9495, 5.4542, 5.0, 6.0903, 5.3078, 5.6362, 4.835 |
| nir_1022.92 | float64 | 0 | 0 | 1223 | 5.2047, 6.1488, 6.3182, 5.3715, 5.6999, 4.8996, 4.618, 4.4991, 5.0162, 5.4485 |
| nir_1025.78 | float64 | 0 | 0 | 1219 | 5.2824, 5.1941, 5.2636, 5.2301, 5.2552, 6.3806, 5.4371, 5.7621, 4.9611, 4.683 |
| nir_1028.64 | float64 | 0 | 0 | 1220 | 6.1752, 5.0094, 5.4562, 5.6953, 5.4972, 5.8271, 5.0208, 4.7417, 4.6166, 5.904 |
| nir_1031.50 | float64 | 0 | 0 | 1220 | 6.125, 5.6192, 5.6954, 5.135, 5.5932, 6.3313, 6.4997, 5.5532, 5.8837, 6.256 |
| nir_1034.36 | float64 | 0 | 0 | 1224 | 6.2298, 4.9602, 5.8584, 6.637, 5.3826, 5.3694, 5.5084, 4.863, 6.6445, 5.3342 |
| nir_1037.22 | float64 | 0 | 0 | 1223 | 5.4642, 5.7005, 6.6056, 5.657, 5.9854, 5.176, 4.9043, 4.7733, 6.0532, 5.7297 |
| nir_1040.08 | float64 | 0 | 0 | 1223 | 5.4401, 5.4596, 6.4661, 6.6455, 5.6962, 6.0254, 5.2129, 4.9439, 4.8179, 6.096 |
| nir_1042.94 | float64 | 0 | 0 | 1220 | 6.6647, 5.5764, 5.5641, 5.5646, 5.9636, 6.5046, 6.6816, 5.7345, 6.0651, 5.2515 |
| nir_1045.80 | float64 | 0 | 0 | 1223 | 4.7659, 6.7169, 5.766, 6.0993, 5.2856, 5.0197, 4.8901, 6.1677, 5.8378, 6.5342 |
| nir_1048.66 | float64 | 0 | 0 | 1221 | 5.4454, 5.628, 5.7157, 6.4861, 5.8449, 6.5591, 6.7423, 5.7928, 6.1241, 5.3093 |
| nir_1051.52 | float64 | 0 | 0 | 1222 | 5.482, 5.3872, 6.1427, 5.3303, 5.0674, 4.9375, 6.2116, 5.886, 5.4573, 5.815 |
| nir_1054.38 | float64 | 0 | 0 | 1223 | 5.7097, 6.5921, 5.8298, 6.1601, 5.3435, 5.083, 4.9543, 6.2229, 5.8997, 5.4716 |
| nir_1057.24 | float64 | 0 | 0 | 1221 | 5.5824, 6.9929, 5.5559, 6.5267, 5.8931, 6.5981, 6.7844, 5.8396, 6.1665, 5.8903 |
| nir_1060.10 | float64 | 0 | 0 | 1219 | 5.4424, 5.5902, 6.523, 6.7022, 5.5623, 5.8958, 6.6006, 6.7943, 5.8419, 6.1731 |
| nir_1062.96 | float64 | 0 | 0 | 1222 | 5.5, 5.9963, 6.081, 6.6018, 6.7936, 5.8451, 6.173, 5.3536, 5.0987, 4.971 |
| nir_1065.82 | float64 | 0 | 0 | 1219 | 6.2615, 6.0415, 5.7802, 6.624, 5.6176, 6.5863, 5.8349, 6.1619, 5.3425, 5.0936 |
| nir_1068.68 | float64 | 0 | 0 | 1221 | 5.8575, 6.4383, 5.4575, 5.8764, 6.5759, 6.7737, 5.8225, 6.1483, 5.3305, 5.082 |
| nir_1071.54 | float64 | 0 | 0 | 1224 | 6.4351, 5.1445, 6.0326, 6.8151, 5.5692, 5.5737, 5.7221, 5.0659, 6.834, 5.5436 |
| nir_1074.40 | float64 | 0 | 0 | 1223 | 5.6316, 5.84, 6.5334, 6.7338, 5.7816, 6.1087, 5.286, 5.0414, 6.4704, 6.1702 |
| nir_1077.26 | float64 | 0 | 0 | 1223 | 5.4655, 5.8109, 6.5009, 6.7051, 5.7549, 6.0802, 5.2581, 5.0173, 4.8861, 6.4157 |
| nir_1080.12 | float64 | 0 | 0 | 1222 | 5.1876, 5.5145, 5.7799, 6.468, 6.6777, 5.7218, 6.0453, 5.2262, 4.988, 4.8552 |
| nir_1082.98 | float64 | 0 | 0 | 1221 | 5.4743, 6.2995, 4.9183, 5.743, 6.4295, 6.6325, 5.6829, 6.0072, 5.1846, 4.9502 |
| nir_1085.84 | float64 | 0 | 0 | 1222 | 5.2596, 5.4647, 6.5991, 5.6468, 5.9705, 5.1473, 4.9144, 4.7811, 6.0288, 5.4858 |
| nir_1088.70 | float64 | 0 | 0 | 1220 | 5.2175, 6.2772, 4.6923, 5.4246, 5.9267, 4.8766, 4.7455, 5.9893, 5.6683, 5.2225 |
| nir_1091.56 | float64 | 0 | 0 | 1223 | 5.6961, 5.6237, 6.3027, 6.5108, 5.5647, 5.8844, 5.0633, 4.838, 4.7055, 5.215 |
| nir_1094.42 | float64 | 0 | 0 | 1222 | 5.2348, 5.3373, 5.584, 6.2613, 6.4725, 5.5267, 5.8447, 5.0241, 4.8, 4.668 |
| nir_1097.28 | float64 | 0 | 0 | 1221 | 6.0935, 5.9778, 5.0783, 6.4283, 5.4833, 5.8015, 4.9822, 4.7606, 4.6273, 5.8619 |
| nir_1100.14 | float64 | 0 | 0 | 1219 | 4.7651, 5.1395, 5.2612, 5.5014, 5.672, 5.4875, 6.1624, 6.3726, 5.4308, 5.7486 |
| nir_1103.00 | float64 | 0 | 0 | 1221 | 5.2954, 5.1771, 5.2191, 5.4338, 6.0992, 6.3136, 5.3701, 5.687, 4.8667, 4.6497 |
| nir_1105.86 | float64 | 0 | 0 | 1224 | 5.8979, 4.6081, 5.4782, 6.2511, 5.0334, 5.0511, 5.2029, 4.5506, 6.2811, 5.0218 |
| nir_1108.72 | float64 | 0 | 0 | 1223 | 5.6726, 5.2242, 5.8832, 6.0998, 5.1616, 5.4744, 4.6575, 4.4482, 4.3147, 5.5348 |
| nir_1111.58 | float64 | 0 | 0 | 1224 | 5.59, 4.3083, 5.1692, 5.9389, 4.7341, 4.7515, 4.8998, 4.2559, 5.9705, 4.7198 |
| nir_1114.44 | float64 | 0 | 0 | 1221 | 5.6871, 4.2035, 5.0448, 5.4626, 5.6823, 4.7525, 5.0579, 4.2531, 4.0526, 3.9234 |

(202 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.195 | -0.501 | 0.661 | 0.058 | log | 6027.5 | 520280 | exponential |

### Numeric features

<details>
<summary>Show the table (259 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| fat_percent | 1224 | 3.52466 | 0.812725 | 1.54 | 7.6 |
| milk_yield_liters | 1224 | 13.2467 | 3.37436 | 6.16 | 27.77 |
| milking_interval_seconds | 1224 | 31106.3 | 8298.76 | 1685 | 65175 |
| nir_960.00 | 1224 | 5.45259 | 0.571659 | 3.91767 | 7.67512 |
| nir_962.86 | 1224 | 5.32285 | 0.569323 | 3.79849 | 7.53542 |
| nir_965.72 | 1224 | 5.17511 | 0.567071 | 3.66074 | 7.3778 |
| nir_968.58 | 1224 | 5.01516 | 0.564592 | 3.514 | 7.21448 |
| nir_971.44 | 1224 | 4.86835 | 0.561265 | 3.3812 | 7.05302 |
| nir_974.30 | 1224 | 4.77173 | 0.559227 | 3.291 | 6.95373 |
| nir_977.16 | 1224 | 4.72298 | 0.558263 | 3.24656 | 6.90307 |
| nir_980.02 | 1224 | 4.6996 | 0.557435 | 3.2256 | 6.87347 |
| nir_982.88 | 1224 | 4.69324 | 0.557528 | 3.21829 | 6.86492 |
| nir_985.74 | 1224 | 4.69831 | 0.558014 | 3.22151 | 6.8687 |
| nir_988.60 | 1224 | 4.71334 | 0.558135 | 3.23632 | 6.87459 |
| nir_991.46 | 1224 | 4.74145 | 0.558867 | 3.25985 | 6.90336 |
| nir_994.32 | 1224 | 4.78051 | 0.56006 | 3.2944 | 6.93634 |
| nir_997.18 | 1224 | 4.82552 | 0.560765 | 3.33385 | 6.97528 |
| nir_1000.04 | 1224 | 4.87958 | 0.56209 | 3.38223 | 7.03123 |
| nir_1002.90 | 1224 | 4.93836 | 0.563624 | 3.43392 | 7.0858 |
| nir_1005.76 | 1224 | 4.99852 | 0.564711 | 3.48737 | 7.14544 |
| nir_1008.62 | 1224 | 5.06317 | 0.566295 | 3.5437 | 7.21313 |
| nir_1011.48 | 1224 | 5.12944 | 0.567931 | 3.60115 | 7.27944 |
| nir_1014.34 | 1224 | 5.19502 | 0.569127 | 3.66029 | 7.34427 |
| nir_1017.20 | 1224 | 5.26319 | 0.570646 | 3.72001 | 7.41042 |
| nir_1020.06 | 1224 | 5.33319 | 0.572103 | 3.78262 | 7.48306 |
| nir_1022.92 | 1224 | 5.3975 | 0.57266 | 3.84003 | 7.55108 |
| nir_1025.78 | 1224 | 5.46299 | 0.573747 | 3.89817 | 7.61607 |
| nir_1028.64 | 1224 | 5.524 | 0.574626 | 3.95288 | 7.67382 |
| nir_1031.50 | 1224 | 5.57908 | 0.574862 | 4.00367 | 7.72915 |
| nir_1034.36 | 1224 | 5.63304 | 0.575484 | 4.05247 | 7.782 |
| nir_1037.22 | 1224 | 5.68354 | 0.576017 | 4.09865 | 7.83413 |
| nir_1040.08 | 1224 | 5.72311 | 0.575398 | 4.13599 | 7.86732 |
| nir_1042.94 | 1224 | 5.76217 | 0.575591 | 4.17374 | 7.90771 |
| nir_1045.80 | 1224 | 5.79565 | 0.575696 | 4.20419 | 7.93968 |
| nir_1048.66 | 1224 | 5.81979 | 0.575268 | 4.22852 | 7.95893 |
| nir_1051.52 | 1224 | 5.84091 | 0.575264 | 4.24952 | 7.9784 |
| nir_1054.38 | 1224 | 5.8573 | 0.575493 | 4.26366 | 7.99623 |
| nir_1057.24 | 1224 | 5.86438 | 0.575259 | 4.27007 | 8.0032 |
| nir_1060.10 | 1224 | 5.87128 | 0.575888 | 4.27463 | 8.01119 |
| nir_1062.96 | 1224 | 5.8707 | 0.576476 | 4.27297 | 8.01173 |
| nir_1065.82 | 1224 | 5.86025 | 0.576466 | 4.26399 | 8.00053 |
| nir_1068.68 | 1224 | 5.8493 | 0.576996 | 4.25114 | 7.99309 |
| nir_1071.54 | 1224 | 5.83259 | 0.577388 | 4.2347 | 7.97881 |
| nir_1074.40 | 1224 | 5.80653 | 0.577045 | 4.20901 | 7.94675 |
| nir_1077.26 | 1224 | 5.77852 | 0.576926 | 4.1826 | 7.91911 |
| nir_1080.12 | 1224 | 5.74666 | 0.576784 | 4.15105 | 7.88895 |
| nir_1082.98 | 1224 | 5.70691 | 0.575768 | 4.11487 | 7.84843 |
| nir_1085.84 | 1224 | 5.66969 | 0.575491 | 4.0783 | 7.8151 |
| nir_1088.70 | 1224 | 5.6293 | 0.574898 | 4.03957 | 7.77188 |
| nir_1091.56 | 1224 | 5.58633 | 0.57397 | 3.99953 | 7.73112 |
| nir_1094.42 | 1224 | 5.54622 | 0.573486 | 3.9604 | 7.69058 |
| nir_1097.28 | 1224 | 5.50309 | 0.57298 | 3.91805 | 7.65008 |
| nir_1100.14 | 1224 | 5.44984 | 0.57201 | 3.86941 | 7.59461 |
| nir_1103.00 | 1224 | 5.3889 | 0.571669 | 3.80945 | 7.53558 |
| nir_1105.86 | 1224 | 5.30212 | 0.570775 | 3.7276 | 7.44746 |
| nir_1108.72 | 1224 | 5.17626 | 0.569127 | 3.60935 | 7.31958 |
| nir_1111.58 | 1224 | 5.00048 | 0.566701 | 3.44512 | 7.13705 |
| nir_1114.44 | 1224 | 4.76349 | 0.562283 | 3.22801 | 6.88874 |
| nir_1117.30 | 1224 | 4.47617 | 0.55488 | 2.97127 | 6.57896 |
| nir_1120.16 | 1224 | 4.17217 | 0.545063 | 2.70444 | 6.24408 |

(199 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (15 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| cow_id | 1 | 59130 | 55 | 4.49 |
| cow_id | 2 | 57361 | 49 | 4 |
| cow_id | 3 | 50426 | 45 | 3.68 |
| cow_id | 4 | 57204 | 42 | 3.43 |
| cow_id | 5 | 53337 | 42 | 3.43 |
| milking_end | 1 | 2017-05-24 19:43:44 | 1 | 0.08 |
| milking_end | 2 | 2017-05-24 19:51:50 | 1 | 0.08 |
| milking_end | 3 | 2017-05-24 20:00:37 | 1 | 0.08 |
| milking_end | 4 | 2017-05-24 20:09:38 | 1 | 0.08 |
| milking_end | 5 | 2017-05-24 20:46:36 | 1 | 0.08 |
| previous_milking | 1 | 2017-05-24 12:03:21 | 1 | 0.08 |
| previous_milking | 2 | 2017-05-24 10:13:12 | 1 | 0.08 |
| previous_milking | 3 | 2017-05-24 10:41:14 | 1 | 0.08 |
| previous_milking | 4 | 2017-05-24 11:31:33 | 1 | 0.08 |
| previous_milking | 5 | 2017-05-24 09:37:25 | 1 | 0.08 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
