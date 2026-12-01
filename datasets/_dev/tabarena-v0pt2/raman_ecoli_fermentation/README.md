---
report_format: data-foundry-report-v2
unique_name: raman_ecoli_fermentation
container_format: 2
checksum: v2:fad8b537f3343b511303037354a355e3b91cf182c3f5cbd8e796702c686af4b2
build:
  uuid: 01a230ca-fbeb-762e-90be-1fb23f17019b
  checksum: v2:83ed3e58dc6ccfa21a4277b4d7b6570c1d6139c5e372b0b37be795974548ef72
  built_at: '2026-12-01T08:49:00+00:00'
  path: raman_ecoli_fermentation/01a230ca-fbeb-762e-90be-1fb23f17019b
  data_foundry_version: 0.0.5
  git_sha: 18eaeb9215951b80f21b5476cebea951dc4fbf7e
  libraries:
    python: 3.13.15
    pandas: 2.3.3
    numpy: 2.5.5
    pyarrow: 24.0.0
    scikit-learn: 1.7.2
    polars: 2.2.0
build_stale: true
data:
  n_rows: 373
  n_features: 1870
  dtypes:
    category: 1
    float64: 1
    int64: 1870
  n_test_dataset_rows: null
task:
  target: glucose_g_per_l
  problem_type: regression
  metric: mae
  metric_origin: source
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: cultivation
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 24
    test_groups_per_fold:
      min: 8
      max: 8
  special_features:
    raman_spectrum: spectrum, a group of 1,870 columns (raman, raw, cm-1 390.63 to
      3384.7); numbers a model can read; recommended encoding spectrum-as-is-r1
splits:
  n_repeats: 20
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Twenty repeats of three folds over the 24 cultivations, eight held out
    per fold, with every sample of a

    cultivation and both replicate spectra of every sample on one side. That is the
    count the repeat rule

    asks for at this size, and every repeat draws a different training side, which
    the released files could

    not do: three files, one held out per fold, gave three distinct training sides
    for all 60 folds.


    Why the cultivation and not the released file (the curator''s decision, review
    issue 4). The release ships

    its rows in acquisition order and the 24 cultivations are consecutive blocks of
    it, nine, seven and eight

    per file, matching the division the paper states; the test file''s eight are the
    paper''s own eight test

    cultivations. A cultivation is the item this task repeats, so holding whole ones
    out is the split the data

    was collected for. What was given up with the files is the comparison with the
    paper''s reported error,

    which is computed on its test cultivations held out together.


    What the hold-out does not test, under either key: for 21 of the 24 cultivations
    the nearest run in

    another file tracks it hour by hour to a median of 0.044 g/L, below the error
    an honestly preprocessed

    model makes, so a held-out cultivation is in most cases another run of a setup
    the training side already

    holds. The source''s own use case is a high-throughput platform reading its own
    at-line samples, so this is

    the application rather than a defect, but a score here should be read as such.'
  n_train:
    min: 239
    max: 257
  n_test:
    min: 116
    max: 134
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    groups_test_groups_few: 'Eight cultivations per test fold, where the check asks
      for twenty. Twenty-four is every cultivation the study ran, so no fold shape
      over this data clears the floor: three folds give eight test groups and eight
      folds give three. Three folds is the shape that keeps a test fold well above
      the row floor (116 to 134 rows against 33, where one cultivation alone holds
      14 to 18) and keeps the glucose floor''s share near its overall 51.5%, where
      it runs 0.22 to 0.71 per cultivation. The signal across held-out cultivations
      is real and was measured on this grouping: ridge reaches R2 0.778, LightGBM
      0.741, a random forest 0.707 and a 5-nearest-neighbour 0.628 against a baseline
      of 0, and holding a cultivation out costs 0.023 of R2 against a random split
      of the same rows.'
    task_target_value_dominant: The 192 zeros (51.5%) are the analyser's measuring
      range, not a placeholder. The paper names the glucose kit (Cedex Bio HT, GLC3B)
      and the kit's method sheet puts its lower limit at 0.020 g/L; no value in the
      release falls between 0 and that, and a glucose-limited fed-batch spends half
      its samples at the floor by design. The values above the floor are a tail, not
      a gap (0.0279, 0.0381, 0.0081, 0.0360, 0.0174 g/L apart), so the floor is argued
      from the method, not from the shape. The rows stay because the floor is a real
      state of the culture and the quantity the feeding strategy acts on (curation
      notes).
decisions: []
---

# raman_ecoli_fermentation

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `glucose_g_per_l`, scored with `mae` on grouped splits by `cultivation`. 373 rows and 1,870 features. Source: Other (2025).

Built as `01a230ca-fbeb-762e-90be-1fb23f17019b` on 2026-12-01, but `dataset.py` has changed since: it now gives checksum `v2:fad8b537f3343b511303037354a355e3b91cf182c3f5cbd8e796702c686af4b2`, so the build is stale. See [Build](#build).

## In brief

**Question.** How much glucose is in a fed-batch E. coli culture, from an at-line Raman spectrum of its supernatant?

**Use case.** A high-throughput bioprocess facility reads each at-line sample's glucose instead of waiting for the enzymatic analyser, and writes the reading back to the database, where the feeding strategy uses it: 'the predictions are written to the database to allow other models to use them for adjusting feeding strategies' (Lange et al. 2025, Sec. 2.3).

**One row.** One Raman spectrum of the cell-free supernatant of one at-line sample, measured for ten seconds.

**Predicted.** The sample's glucose concentration in g/L, as the Cedex Bio HT analyser measures it on the same sample. The analyser result arrives after the spectrum, which is why the spectrum is worth reading.

**Known at prediction time.** The spectrum. Nothing else: no cultivation id, no time, no setup.

**What the test data stands for.** A cultivation the model has not seen, run in the same facility on the same platform. For 21 of the 24 it is another run of a setup the training side already holds (curation notes).

**Our changes to the source.** Acetate, the second reference the analyser gives, is dropped: one target ships. The six samples the release leaves without a glucose value are dropped with it.

> **Use case fit: direct (the rows, features and split mirror the use case).** The source's own question on the source's own samples: an at-line spectrum in, the analyser's glucose out, for the feeding decision the paper names. The gap is that most held-out runs have a near-twin in training, so the hold-out mostly tests another run of a known setup.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/raman_ecoli_fermentation.md`](../../../../curation/records/raman_ecoli_fermentation.md)
- The original source: <https://doi.org/10.1002/bit.70006>
- A copy (the fermentation spectra on the measuring instrument's own grid, which this definition reads): <https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/raman_ecoli_fermentation/`. To get them:

```text
The spectra are on Hugging Face from the authors, as three CSV files named after the source's three
experiment groups.

mkdir -p local-data-warehouse/raman_ecoli_fermentation/hf
cd local-data-warehouse/raman_ecoli_fermentation/hf
for f in train val test; do
  curl -L -o $f.csv             "https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation/resolve/main/$f.csv"
done
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/raman_ecoli_fermentation   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/raman_ecoli_fermentation   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1002/bit.70006 |
| year | 2025 |
| domain | biology & life sciences |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, Timeless |
| reference | lange2025raman |
| copy: the fermentation spectra on the measuring instrument's own grid, which this definition reads | HuggingFace (2025): https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation; license: CC BY 4.0 |
| rows x columns | 373 x 1,872 |
| task.target | glucose_g_per_l |
| task.problem_type | regression |
| task.metric | mae |
| task.split_regime | grouped_non_iid |
| task.group_on | cultivation |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `mae` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | MAE |
| reference | https://doi.org/10.1002/bit.70006 |
| definition | mean(\|y - p\|) |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime, spectrum `raman_spectrum`</summary>

- categorical (1): `cultivation`
- string (0): none
- datetime (0): none
- special feature `raman_spectrum`: spectrum, a group of 1,870 columns (raman, raw, cm-1 390.63 to 3384.7); numbers a model can read; recommended encoding spectrum-as-is-r1; columns `raman_390.63` to `raman_3384.7`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{lange2025raman,
  title={A Setup for Automatic {Raman} Measurements in High-Throughput Experimentation},
  author={Lange, Christoph and Seidel, Simon and Altmann, Jonas and Stors, Lucas and Kemmer, Annina
          and Cai, Linda and Born, Stefan and Neubauer, Peter and Cruz Bournazou, Mariano Nicolas},
  journal={Biotechnology and Bioengineering},
  volume={122},
  number={10},
  pages={2751--2769},
  year={2025},
  doi={10.1002/bit.70006}
}
```

</details>

## Sample rows

The first 5 of 373 rows of the final frame (random rows: the frame is shuffled); 12 of 1,872 columns, the target first. Cells are cut at 40 characters.

| glucose_g_per_l | raman_390.63 | raman_392.92 | raman_395.2 | raman_397.48 | raman_399.77 | raman_402.05 | raman_404.32 | raman_406.6 | raman_408.88 | raman_411.16 | raman_413.43 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 10286 | 10283 | 10191 | 10299 | 10345 | 10322 | 10352 | 10307 | 10355 | 10358 | 10264 |
| 2.46105 | 12717 | 12622 | 12626 | 12584 | 12625 | 12672 | 12714 | 12738 | 12789 | 12768 | 12680 |
| 0 | 12229 | 12101 | 12023 | 12092 | 12031 | 12083 | 12131 | 12120 | 12320 | 12035 | 12071 |
| 3.45728 | 8343 | 8360 | 8303 | 8314 | 8329 | 8364 | 8413 | 8450 | 8397 | 8345 | 8319 |
| 0 | 10887 | 10859 | 10817 | 10852 | 10937 | 10794 | 10883 | 10999 | 10967 | 10921 | 10922 |

## Curation notes

We start with the three CSV files of the Hugging Face release: 379 at-line Raman spectra of cell-free
supernatant from 24 E. coli fed-batch cultivations, 1,870 bands from 390.63 to 3,384.7 cm-1, with the
Cedex Bio HT analyser's glucose and acetate. Every file is read.

- Prediction point: an at-line sample has been drawn from a cultivation and measured on the Raman probe;
  the analyser has not reported yet. Only the spectrum is known. The answer is the glucose concentration
  in g/L.
- Which copy is the data (PROV-8). The paper's repository (git.tu-berlin.de, `raman-kiwi-experiments`)
  holds the same validation and test samples as this release, by their reference values, but its training
  file has 2,400 rows against this release's 139, and its axis is 838 bands from 300.78 to 1,941.12 cm-1
  against 1,870 from 390.63 to 3,384.7. The difference of 2,261 rows is exactly the "2,261 extra spectra
  from eight spectrometers" the paper adds to its training set. Its axis is not coarser, which an earlier
  note claimed: 799 of its 838 positions sit exactly on the release's grid, so it is the same grid
  interpolated onto a narrower range. What sets the copies apart is the normalisation. The paper says it
  harmonised the eight spectrometers' spectra by interpolating them to one length and applying a standard
  normal variate (Sec. 2.6.4), and the repository file carries that: every row has mean 0 and standard
  deviation 1, where the release is raw integer counts. The repository file is therefore the paper's
  model-training matrix, not
  the fermentation measurement: it is harmonised across instruments and padded with a second dataset,
  which our records carry separately. This definition reads the Hugging Face release, the fermentation
  samples on the measuring instrument's own grid, and declares the repository as a copy.
- The replicate pair. Two ten-second spectra were taken of each sample, and they share the sample's
  reference values: of the 373 rows with both references, 186 reference pairs occur exactly twice and one
  occurs once, so the reference pair identifies the sample (SPLIT-24). The replicates are not separated by
  the split, because the cultivation that holds them is coarser than the sample.
- The group is the cultivation, recovered from the published row order (SPLIT-24; the curator's decision).
  The release ships its rows in acquisition order: the two spectra of a sample are adjacent in all 186
  pairs, the samples are the hourly draws of one cultivation, and each cultivation opens at a
  fresh-medium glucose maximum of 2.73 to 4.14 g/L and is drawn down to the analyser's floor. A new
  cultivation is therefore the first sample whose glucose rises back to a fresh-medium level, and the
  cut-off is not delicate: the lowest level a run starts at is 2.732 g/L and the largest rise inside a
  run reaches 0.477, so any threshold in that gap gives the same blocks. The result is checked against
  the source before it is used and the definition stops if it disagrees: nine, seven and eight
  cultivations in the three files, which is the division the paper states (Sec. 2.6.4, where it says
  three random groups of eight), and the test file's eight are the paper's own test cultivations.
- What the recovery does not rest on. The segmentation is read from the reference values and the paper's
  counts, not from the spectra, and that is on purpose, since the cultivation is not visible in the
  spectrum: a clustering of the spectra reaches an adjusted Rand index of 0.039 against the 24 runs. An
  earlier note claimed a spectral seam at the boundaries (a step of 0.0053 against 0.0004 within a
  block); it does not hold. Measured on four scalings of the shipped bands, the mean step between
  consecutive rows at a boundary against within a block is 0.72x on raw counts, 0.85x normalised to a
  constant row sum, 0.65x scaled to a maximum of one and 2.09x after a standard normal variate, so the
  boundary is not a seam a spectrum shows. That is consistent with the clustering, and it is why the key
  rests on the trajectory and the paper's counts instead.
- What the hold-out does not test. For 21 of the 24 cultivations the nearest run in another file tracks
  it hour by hour to a median of 0.044 g/L (minimum 0.008, maximum 0.284), below the error an honestly
  preprocessed model makes; 3 of the 24 have no such near-twin. So a held-out cultivation is in most
  cases another run of a setup the training side already holds, not a new process. No grouping that can
  be shipped removes this, because the link runs between replicate runs rather than within one. The
  source's own use case is a high-throughput platform reading its own at-line samples, so this is the
  application rather than a defect (SPLIT-1), but a score on this task should be read as such.
- One target ships (CLEAN-18). Glucose is the quantity the feeding strategy acts on and is measured on
  373 of the 379 rows; acetate is dropped. Six rows have no glucose value, which is three samples with
  both of their spectra; they are dropped after the cultivation is built, so dropping them cannot move a
  block boundary.
- The spectrum ships as the release publishes it and is declared as one (`special_features`, CLEAN-26),
  state `raw`: the card names no baseline correction, normalisation or derivative. The bands are renamed
  from the bare wavenumber to `raman_<cm-1>` so the build reads the axis from the names; no value changes.
- The cultivation is the grouping key and never a model input. The released file leaves the inputs with
  it: it is bench provenance rather than a property of the sample, no new cultivation arrives with one,
  and the cultivation id names its file, so nothing is lost.
- The signal across held-out cultivations is real, which is what the few-groups warning asks for.
  Holding a cultivation out costs 0.023 of R2 against a random split of the same rows (LightGBM 0.735,
  SD 0.030, against 0.758, SD 0.063), and across held-out cultivations ridge reaches 0.778, LightGBM
  0.741, a random forest 0.707 and a 5-nearest-neighbour 0.628 against a baseline of 0. A cultivation the
  model has not seen is therefore not a different problem. On the released files, the earlier key, the
  same comparison gave a gap of 0.042 and ridge 0.780.
- What the task is worth on these splits (untuned, 30 of the 60): a selected linear model reaches MAE
  0.336 against the probe's mean-predictor dummy at 1.191, better on 100% of the splits, with no flag;
  LightGBM 0.451, a random forest 0.471 and the best single band 0.579. The bands the single-feature
  probe picks are in the C-H stretch region, 2877 to 2937 cm-1, on every split. No test row has an exact
  copy in its training side on any of the 60 splits.
- Half the target is a floor, and it is censored, not zero-inflated. 192 of the 373 glucose values are
  exactly 0.0 (51.5%), spread evenly over the three released files (49.1%, 50.8%, 54.0%) and running
  0.22 to 0.71 per cultivation. The reason is the
  method's range, not the shape of the values: the steps above the floor are 0.0279, 0.0381, 0.0081,
  0.0360 and 0.0174 g/L, which is a tail and not a gap, so an earlier note argued this wrongly. The paper
  names the analyser's glucose kit (Cedex Bio HT, GLC3B, Sec. 2.6.1) and states no limit of
  quantification; the kit's own method sheet puts the lower limit at 0.020 g/L, and no value in the
  release falls between 0 and that. A glucose-limited fed-batch spends half its samples at the floor by
  design. The zeros are a real state of the culture, not missing data, so the rows stay; what the
  curator decides is whether the task keeps a target that is at its floor half the time (the review's
  issue on the target). Acetate, the other reference, is at 0 on 2 of the 373 rows and runs to 1.592 g/L.
- 373 rows over 187 samples in 24 cultivations is a tiny table (TP-5); glucose runs from 0 to 4.14 g/L.
- What the task is worth, measured on the shipped grouped folds with the representations the spectrum rule
  registers for this technique. Ridge RMSE: raw counts 0.597, a standard normal variate with a
  Savitzky-Golay first derivative 0.388, and the same restricted to the fingerprint region 390-1800 cm-1
  0.288. On the second of those a ridge reaches MAE 0.276, which is the paper's own 0.27 from a tuned
  network trained on 2,261 extra spectra from eight other instruments. A selected linear model on the raw
  bands reaches MAE 0.3202 against the median dummy's 1.0433, so the raw columns carry about 69% of the
  dummy's loss and the preprocessed ones close the rest of the gap to the source.
- The scored unit is the spectrum, which is the source's own. The paper evaluates on "unseen spectra" and
  its test matrix holds 122 rows, one per spectrum (Sec. 2.6.4), and the deployed service sends every
  collected spectrum to the estimator and writes a prediction per spectrum (Sec. 2.3); how many spectra a
  sample gets is a setting, which the paper puts at two of ten seconds (Sec. 3.2). So the reported error
  here is comparable with the paper's. Two consequences worth knowing: averaging a sample's two
  predictions inside the test side gains 6.3% of the error, and about 58% of the best model's squared
  error is the difference between the two predictions of one sample (mean absolute difference 0.332 g/L
  against a best root mean squared error of 0.388). The twin of a row is also partly findable from the
  spectra alone, a nearest-neighbour match inside one file recovering 42 to 51% of twins against about 1%
  by chance, so this is an ensemble any entrant can build, not a leak.
- Potential leak, kept on purpose: a participant who leaves the shipped table for the public release can
  match a held-out run to the training run whose measured trajectory is closest and read off that run's
  glucose at the same hour. Measured against an honestly preprocessed model, that reaches a mean absolute
  error of 0.0959 against 0.1442, a third better, without reading a single test label. It needs the
  cultivation and the hour, which the shipped table does not carry: its row order is shuffled, the runs
  are not recoverable from the spectra (a clustering reaches an adjusted Rand index of 0.039 against the
  24 runs) and neither is the starting medium (0.298 against a 0.375 majority). No grouping we can ship
  removes it.
- Two detector artefacts ship as ordinary bands, because the spectrum ships as the source publishes it.
  `raman_1712.93` is a single-channel spike, 1.387 to 2.632 times its neighbours (mean 1.657) in all 373
  spectra, with 334 distinct values; `raman_3384.7`, the last position, runs 1.000 to 4.092 times its
  neighbour (mean 2.688) with 338 distinct values. Neither is constant, a copy or a fill, which are the
  cases the spectrum rule lets us drop, and both vary with the sample. Dropping them leaves the score
  unchanged.
- Time basis: Timeless: the glucose in a sample is a property of that sample, not of when it was drawn, and the task reads the current concentration from the current spectrum rather than forecasting one. No timestamp and no run id ship, but the published row order is the acquisition order: the two spectra of a sample are adjacent, the samples are the hourly draws of one cultivation, and the 24 cultivations appear as 24 blocks. That order runs inside each cultivation and is not a calendar, so the basis stays `Timeless`; the model meets a new cultivation, and whole cultivations are held out with all their samples and both replicate spectra of each. The split cannot test a later campaign, another facility or another instrument.

## Splits

Repeated 3-fold cross-validation keeping each group of `cultivation` whole (shuffled group k-fold, a new draw per repeat): 20 repeat(s) x 3 folds, 60 splits, the repeats set by the 373 rows (SPLIT-33).

Twenty repeats of three folds over the 24 cultivations, eight held out per fold, with every sample of a
cultivation and both replicate spectra of every sample on one side. That is the count the repeat rule
asks for at this size, and every repeat draws a different training side, which the released files could
not do: three files, one held out per fold, gave three distinct training sides for all 60 folds.

Why the cultivation and not the released file (the curator's decision, review issue 4). The release ships
its rows in acquisition order and the 24 cultivations are consecutive blocks of it, nine, seven and eight
per file, matching the division the paper states; the test file's eight are the paper's own eight test
cultivations. A cultivation is the item this task repeats, so holding whole ones out is the split the data
was collected for. What was given up with the files is the comparison with the paper's reported error,
which is computed on its test cultivations held out together.

What the hold-out does not test, under either key: for 21 of the 24 cultivations the nearest run in
another file tracks it hour by hour to a median of 0.044 g/L, below the error an honestly preprocessed
model makes, so a held-out cultivation is in most cases another run of a setup the training side already
holds. The source's own use case is a high-throughput platform reading its own at-line samples, so this is
the application rather than a defect, but a score here should be read as such.

20 repeat(s) x 3 fold(s) with seed 4267; train 239 to 257 rows, test 116 to 134 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 60 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 246 | 127 |
| 0 | 1 | 253 | 120 |
| 0 | 2 | 247 | 126 |
| 1 | 0 | 250 | 123 |
| 1 | 1 | 243 | 130 |
| 1 | 2 | 253 | 120 |
| 2 | 0 | 247 | 126 |
| 2 | 1 | 247 | 126 |
| 2 | 2 | 252 | 121 |
| 3 | 0 | 247 | 126 |
| 3 | 1 | 248 | 125 |
| 3 | 2 | 251 | 122 |
| 4 | 0 | 251 | 122 |
| 4 | 1 | 250 | 123 |
| 4 | 2 | 245 | 128 |
| 5 | 0 | 256 | 117 |
| 5 | 1 | 239 | 134 |
| 5 | 2 | 251 | 122 |
| 6 | 0 | 252 | 121 |
| 6 | 1 | 245 | 128 |
| 6 | 2 | 249 | 124 |
| 7 | 0 | 248 | 125 |
| 7 | 1 | 257 | 116 |
| 7 | 2 | 241 | 132 |
| 8 | 0 | 253 | 120 |
| 8 | 1 | 247 | 126 |
| 8 | 2 | 246 | 127 |
| 9 | 0 | 252 | 121 |
| 9 | 1 | 253 | 120 |
| 9 | 2 | 241 | 132 |
| 10 | 0 | 249 | 124 |
| 10 | 1 | 252 | 121 |
| 10 | 2 | 245 | 128 |
| 11 | 0 | 245 | 128 |
| 11 | 1 | 246 | 127 |
| 11 | 2 | 255 | 118 |
| 12 | 0 | 245 | 128 |
| 12 | 1 | 252 | 121 |
| 12 | 2 | 249 | 124 |
| 13 | 0 | 249 | 124 |
| 13 | 1 | 250 | 123 |
| 13 | 2 | 247 | 126 |
| 14 | 0 | 252 | 121 |
| 14 | 1 | 249 | 124 |
| 14 | 2 | 245 | 128 |
| 15 | 0 | 252 | 121 |
| 15 | 1 | 247 | 126 |
| 15 | 2 | 247 | 126 |
| 16 | 0 | 249 | 124 |
| 16 | 1 | 247 | 126 |
| 16 | 2 | 250 | 123 |
| 17 | 0 | 252 | 121 |
| 17 | 1 | 249 | 124 |
| 17 | 2 | 245 | 128 |
| 18 | 0 | 250 | 123 |
| 18 | 1 | 247 | 126 |
| 18 | 2 | 249 | 124 |
| 19 | 0 | 241 | 132 |
| 19 | 1 | 249 | 124 |
| 19 | 2 | 256 | 117 |

</details>

## Group structure

One group is one cultivation, recovered from the published order of each released file: 24 of them,
nine, seven and eight per file, of 7 to 10 hourly samples each. Holding one out tests a cultivation
the model has not seen and keeps both replicate spectra of every one of its samples out with it; for
21 of the 24 a run of the same setup stays in training, so what it mostly tests is another run rather
than a new process. Each spectrum is predicted on its own, which is the source's own unit: the paper
evaluates on unseen spectra and the deployed service writes one prediction per spectrum.

| field | value |
|---|---|
| group column | `cultivation` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 24 |
| rows per group (min / median / max) | 13 / 16.0 / 18 |
| largest group | 4.8% of the rows |
| test groups per fold | 8 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 19.8% of the rows (chance: 4.0%) |
| label variance explained by the group | 0.05 (shuffled groups: 0.05) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `groups_test_groups_few`: Eight cultivations per test fold, where the check asks for twenty. Twenty-four is every cultivation the study ran, so no fold shape over this data clears the floor: three folds give eight test groups and eight folds give three. Three folds is the shape that keeps a test fold well above the row floor (116 to 134 rows against 33, where one cultivation alone holds 14 to 18) and keeps the glucose floor's share near its overall 51.5%, where it runs 0.22 to 0.71 per cultivation. The signal across held-out cultivations is real and was measured on this grouping: ridge reaches R2 0.778, LightGBM 0.741, a random forest 0.707 and a 5-nearest-neighbour 0.628 against a baseline of 0, and holding a cultivation out costs 0.023 of R2 against a random split of the same rows.
- `task_target_value_dominant`: The 192 zeros (51.5%) are the analyser's measuring range, not a placeholder. The paper names the glucose kit (Cedex Bio HT, GLC3B) and the kit's method sheet puts its lower limit at 0.020 g/L; no value in the release falls between 0 and that, and a glucose-limited fed-batch spends half its samples at the floor by design. The values above the floor are a tail, not a gap (0.0279, 0.0381, 0.0081, 0.0360, 0.0174 g/L apart), so the floor is argued from the method, not from the shape. The rows stay because the floor is a real state of the culture and the quantity the feeding strategy acts on (curation notes).

## Data checks

### Feature summary

<details>
<summary>Show the table (1,872 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cultivation | category | 0 | 0 | 24 | test 07, val 03, val 06, train 07, val 02, test 00, test 03, test 02, val 04, v… |
| glucose_g_per_l | float64 | 0 | 0 | 92 | 0.0, 2.4611, 3.4573, 2.298, 2.0109, 1.6102, 0.5596, 0.351, 3.0581, 0.0279 |
| raman_390.63 | int64 | 0 | 0 | 342 | 12585, 12595, 12579, 12705, 8486, 12632, 12580, 12788, 8528, 12796 |
| raman_392.92 | int64 | 0 | 0 | 342 | 12562, 12529, 12778, 12152, 8715, 12614, 13190, 8453, 12441, 12700 |
| raman_395.2 | int64 | 0 | 0 | 340 | 12460, 12826, 12536, 12676, 12438, 8303, 12742, 12637, 12511, 12625 |
| raman_397.48 | int64 | 0 | 0 | 344 | 8642, 12570, 12608, 12618, 9814, 8654, 12693, 8533, 12800, 12532 |
| raman_399.77 | int64 | 0 | 0 | 347 | 12703, 12480, 12695, 8295, 12960, 12615, 12651, 12875, 12680, 12533 |
| raman_402.05 | int64 | 0 | 0 | 346 | 12549, 12672, 12171, 8391, 12599, 12962, 12622, 12719, 12628, 12751 |
| raman_404.32 | int64 | 0 | 0 | 346 | 12736, 12769, 12542, 12607, 12839, 12547, 12837, 12774, 8655, 12535 |
| raman_406.6 | int64 | 0 | 0 | 346 | 12820, 12776, 12901, 12929, 12479, 12561, 13051, 12713, 13046, 8750 |
| raman_408.88 | int64 | 0 | 0 | 346 | 12762, 12541, 12614, 8706, 12873, 12736, 12932, 12488, 12923, 12838 |
| raman_411.16 | int64 | 0 | 0 | 351 | 12473, 12193, 12846, 12785, 12813, 12573, 12771, 12615, 12805, 12763 |
| raman_413.43 | int64 | 0 | 0 | 339 | 13002, 9729, 12946, 10446, 12475, 10416, 12719, 12032, 12551, 12857 |
| raman_415.71 | int64 | 0 | 0 | 350 | 12826, 12193, 12903, 12772, 12759, 12543, 13086, 12822, 12795, 12733 |
| raman_417.98 | int64 | 0 | 0 | 348 | 12742, 12750, 12221, 13029, 12668, 10988, 12658, 12977, 12713, 12784 |
| raman_420.25 | int64 | 0 | 0 | 351 | 12977, 12883, 12577, 8651, 12753, 12692, 12762, 11090, 12590, 12775 |
| raman_422.52 | int64 | 0 | 0 | 341 | 12878, 12849, 12860, 12880, 12875, 7955, 9042, 12794, 12762, 12835 |
| raman_424.79 | int64 | 0 | 0 | 353 | 12893, 12895, 12833, 10520, 12701, 12604, 12622, 12566, 12894, 12881 |
| raman_427.06 | int64 | 0 | 0 | 347 | 10892, 12949, 12531, 12727, 12662, 12450, 12828, 12757, 12584, 12820 |
| raman_429.33 | int64 | 0 | 0 | 348 | 12894, 11023, 12993, 12941, 12790, 12627, 12881, 13195, 12670, 12838 |
| raman_431.6 | int64 | 0 | 0 | 351 | 12726, 8616, 12917, 12877, 11023, 12509, 12429, 12893, 12860, 12702 |
| raman_433.87 | int64 | 0 | 0 | 357 | 12813, 12504, 12739, 12660, 12788, 12559, 9723, 12829, 12460, 12964 |
| raman_436.13 | int64 | 0 | 0 | 347 | 8764, 8500, 12857, 12794, 12833, 12762, 12733, 12998, 12582, 12800 |
| raman_438.4 | int64 | 0 | 0 | 353 | 12473, 12583, 12563, 8798, 13076, 13088, 12134, 12643, 12629, 12612 |
| raman_440.66 | int64 | 0 | 0 | 352 | 12982, 12849, 12481, 12785, 12517, 8767, 12996, 12693, 12008, 12971 |
| raman_442.92 | int64 | 0 | 0 | 340 | 12655, 12477, 12975, 12697, 12837, 12778, 12127, 12798, 12516, 12739 |
| raman_445.18 | int64 | 0 | 0 | 344 | 12593, 12454, 11933, 12745, 12739, 12645, 12591, 12650, 12673, 12960 |
| raman_447.44 | int64 | 0 | 0 | 348 | 12293, 12552, 8557, 8513, 12507, 11877, 12493, 12468, 12640, 12502 |
| raman_449.7 | int64 | 0 | 0 | 350 | 12422, 12496, 12370, 12292, 12655, 12521, 12412, 10114, 12460, 12513 |
| raman_451.96 | int64 | 0 | 0 | 347 | 12226, 12516, 12325, 12336, 12305, 12284, 8525, 12300, 12354, 12429 |
| raman_454.22 | int64 | 0 | 0 | 342 | 12446, 12280, 12422, 12401, 12232, 12439, 12272, 12659, 12492, 12429 |
| raman_456.48 | int64 | 0 | 0 | 345 | 12176, 12347, 12309, 11951, 12154, 12288, 12232, 12252, 12071, 11923 |
| raman_458.73 | int64 | 0 | 0 | 350 | 12164, 11965, 12330, 12063, 11942, 12271, 12086, 8159, 12277, 9385 |
| raman_460.99 | int64 | 0 | 0 | 352 | 12030, 8209, 10611, 12320, 12018, 11960, 12068, 12129, 8328, 11837 |
| raman_463.24 | int64 | 0 | 0 | 350 | 9336, 12102, 12309, 12032, 12094, 11900, 11856, 12190, 11973, 12172 |
| raman_465.49 | int64 | 0 | 0 | 347 | 12095, 12092, 12097, 12288, 11876, 11956, 12058, 11833, 11868, 11931 |
| raman_467.75 | int64 | 0 | 0 | 344 | 11773, 11876, 11887, 12038, 11893, 11467, 11938, 11962, 12131, 8181 |
| raman_470.0 | int64 | 0 | 0 | 341 | 11823, 11718, 11747, 11937, 11916, 11867, 11737, 11591, 11738, 11692 |
| raman_472.25 | int64 | 0 | 0 | 341 | 11639, 11686, 11539, 11632, 11573, 11718, 11828, 10933, 11177, 11746 |
| raman_474.5 | int64 | 0 | 0 | 344 | 11679, 11702, 7828, 11961, 11916, 11632, 11669, 11856, 11800, 11987 |
| raman_476.74 | int64 | 0 | 0 | 344 | 11734, 9119, 11725, 11301, 8139, 11479, 8287, 11510, 11834, 11683 |
| raman_478.99 | int64 | 0 | 0 | 343 | 11660, 8158, 11594, 11947, 11709, 11555, 9162, 12127, 11472, 11769 |
| raman_481.24 | int64 | 0 | 0 | 348 | 11701, 11653, 11661, 11631, 11502, 11206, 9209, 11593, 11800, 11784 |
| raman_483.48 | int64 | 0 | 0 | 350 | 11550, 11646, 11406, 11725, 11663, 11623, 11379, 7288, 11669, 8032 |
| raman_485.73 | int64 | 0 | 0 | 350 | 11697, 11811, 11524, 11495, 11444, 11659, 11591, 7189, 11631, 11711 |
| raman_487.97 | int64 | 0 | 0 | 350 | 11277, 11429, 11545, 9042, 11697, 11505, 8606, 11483, 11481, 11328 |
| raman_490.21 | int64 | 0 | 0 | 346 | 11531, 11540, 11549, 11603, 11461, 11564, 11718, 11367, 11443, 11928 |
| raman_492.45 | int64 | 0 | 0 | 347 | 11440, 11255, 11428, 11704, 11392, 11528, 7637, 11075, 7863, 11437 |
| raman_494.69 | int64 | 0 | 0 | 352 | 11407, 10800, 11422, 11318, 11155, 11381, 7614, 11392, 11314, 11173 |
| raman_496.93 | int64 | 0 | 0 | 353 | 11455, 11438, 11172, 11134, 11353, 11025, 11083, 11420, 11278, 11189 |
| raman_499.17 | int64 | 0 | 0 | 355 | 11135, 11313, 11279, 11033, 11735, 11196, 11210, 11206, 11106, 11284 |
| raman_501.41 | int64 | 0 | 0 | 346 | 10851, 11027, 10901, 8383, 10929, 11002, 11301, 11096, 11405, 7926 |
| raman_503.65 | int64 | 0 | 0 | 345 | 11384, 10941, 10972, 10877, 8944, 10767, 10991, 9440, 10873, 7590 |
| raman_505.88 | int64 | 0 | 0 | 340 | 10921, 10854, 10993, 10893, 10698, 10882, 10699, 10763, 10930, 10784 |
| raman_508.12 | int64 | 0 | 0 | 346 | 10893, 10723, 10757, 10882, 10784, 10902, 10821, 10818, 10683, 10728 |
| raman_510.35 | int64 | 0 | 0 | 345 | 10812, 10753, 10672, 10781, 8479, 10063, 10886, 10622, 10717, 10592 |
| raman_512.58 | int64 | 0 | 0 | 349 | 10643, 10597, 10883, 10744, 10767, 10801, 10708, 10220, 10811, 10823 |
| raman_514.82 | int64 | 0 | 0 | 342 | 10897, 10686, 10729, 10922, 10860, 10934, 10728, 10662, 10744, 11009 |
| raman_517.05 | int64 | 0 | 0 | 343 | 10550, 10907, 10826, 10530, 10714, 10757, 9379, 10079, 10684, 10660 |
| raman_519.28 | int64 | 0 | 0 | 346 | 10625, 10487, 10597, 10556, 10655, 10762, 3420, 10350, 10712, 10892 |

(1,812 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 51.47 | 0.781 | 0.507 | 1.731 | 0.374 | log1p | 640.8 | 7.47567e+13 | exponential |

### Numeric features

<details>
<summary>Show the table (1,871 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| raman_390.63 | 373 | 11131.9 | 2229.39 | 2382 | 13497 |
| raman_392.92 | 373 | 11081.6 | 2233.44 | 2367 | 13362 |
| raman_395.2 | 373 | 11039.9 | 2233.73 | 2293 | 13265 |
| raman_397.48 | 373 | 11036.6 | 2232.95 | 2300 | 13377 |
| raman_399.77 | 373 | 11078.7 | 2232.69 | 2305 | 13386 |
| raman_402.05 | 373 | 11095.6 | 2238.51 | 2351 | 13469 |
| raman_404.32 | 373 | 11151.4 | 2240.57 | 2426 | 13409 |
| raman_406.6 | 373 | 11126.5 | 2244.57 | 2366 | 13571 |
| raman_408.88 | 373 | 11168.1 | 2251.99 | 2355 | 13517 |
| raman_411.16 | 373 | 11111.9 | 2251.05 | 2322 | 13448 |
| raman_413.43 | 373 | 11131.7 | 2255.9 | 2300 | 13541 |
| raman_415.71 | 373 | 11179.4 | 2259.97 | 2375 | 13652 |
| raman_417.98 | 373 | 11160.1 | 2257.92 | 2353 | 13678 |
| raman_420.25 | 373 | 11150.2 | 2272.07 | 2325 | 13598 |
| raman_422.52 | 373 | 11198 | 2268.72 | 2371 | 13644 |
| raman_424.79 | 373 | 11178 | 2267.81 | 2347 | 13562 |
| raman_427.06 | 373 | 11154.5 | 2259.87 | 2344 | 13570 |
| raman_429.33 | 373 | 11217.7 | 2270.49 | 2451 | 13690 |
| raman_431.6 | 373 | 11107.5 | 2262.3 | 2281 | 13517 |
| raman_433.87 | 373 | 11107.3 | 2260.51 | 2352 | 13601 |
| raman_436.13 | 373 | 11157.5 | 2261.4 | 2377 | 13600 |
| raman_438.4 | 373 | 11106.2 | 2255.12 | 2346 | 13510 |
| raman_440.66 | 373 | 11117.6 | 2250.3 | 2367 | 13562 |
| raman_442.92 | 373 | 11121.7 | 2239.35 | 2420 | 13544 |
| raman_445.18 | 373 | 11039.6 | 2230.14 | 2348 | 13464 |
| raman_447.44 | 373 | 10928 | 2212.22 | 2278 | 13389 |
| raman_449.7 | 373 | 10911.3 | 2200.2 | 2364 | 13323 |
| raman_451.96 | 373 | 10840 | 2180.42 | 2298 | 13192 |
| raman_454.22 | 373 | 10833.8 | 2173.83 | 2352 | 13229 |
| raman_456.48 | 373 | 10692 | 2147.07 | 2256 | 12927 |
| raman_458.73 | 373 | 10657.1 | 2127.93 | 2320 | 12991 |
| raman_460.99 | 373 | 10589.2 | 2119.97 | 2270 | 12784 |
| raman_463.24 | 373 | 10558.6 | 2109.53 | 2296 | 12831 |
| raman_465.49 | 373 | 10529.6 | 2096.68 | 2285 | 12785 |
| raman_467.75 | 373 | 10438.8 | 2082.37 | 2258 | 12621 |
| raman_470.0 | 373 | 10383 | 2072.39 | 2222 | 12653 |
| raman_472.25 | 373 | 10351.6 | 2055.55 | 2260 | 12467 |
| raman_474.5 | 373 | 10373.3 | 2048.2 | 2310 | 12558 |
| raman_476.74 | 373 | 10270.7 | 2037.52 | 2264 | 12370 |
| raman_478.99 | 373 | 10268.1 | 2026.31 | 2273 | 12336 |
| raman_481.24 | 373 | 10239.7 | 2021.12 | 2276 | 12281 |
| raman_483.48 | 373 | 10159.8 | 2017.8 | 2247 | 12345 |
| raman_485.73 | 373 | 10176.6 | 2014.2 | 2269 | 12365 |
| raman_487.97 | 373 | 10110.4 | 1999.22 | 2275 | 12243 |
| raman_490.21 | 373 | 10096 | 1987.05 | 2293 | 12238 |
| raman_492.45 | 373 | 9988.57 | 1977.64 | 2195 | 12085 |
| raman_494.69 | 373 | 9909.58 | 1959.42 | 2180 | 11976 |
| raman_496.93 | 373 | 9896.87 | 1944.54 | 2204 | 11975 |
| raman_499.17 | 373 | 9860.68 | 1925.27 | 2205 | 12023 |
| raman_501.41 | 373 | 9714.86 | 1902.29 | 2092 | 11832 |
| raman_503.65 | 373 | 9620.21 | 1878.8 | 2034 | 11752 |
| raman_505.88 | 373 | 9576.83 | 1866.61 | 2040 | 11542 |
| raman_508.12 | 373 | 9525.47 | 1852.35 | 2005 | 11619 |
| raman_510.35 | 373 | 9483.49 | 1842.96 | 1952 | 11496 |
| raman_512.58 | 373 | 9485.21 | 1843.74 | 1998 | 11575 |
| raman_514.82 | 373 | 9554.41 | 1827.2 | 2055 | 11676 |
| raman_517.05 | 373 | 9361.84 | 1819.21 | 1906 | 11476 |
| raman_519.28 | 373 | 9399.19 | 1813.4 | 1931 | 11364 |
| raman_521.51 | 373 | 9294.61 | 1796.83 | 1883 | 11283 |
| raman_523.73 | 373 | 9293.46 | 1788.08 | 1953 | 11207 |

(1,811 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| cultivation | 1 | test 07 | 18 | 4.83 |
| cultivation | 2 | val 03 | 18 | 4.83 |
| cultivation | 3 | val 06 | 18 | 4.83 |
| cultivation | 4 | train 07 | 18 | 4.83 |
| cultivation | 5 | val 02 | 18 | 4.83 |

## Build

| field | value |
|---|---|
| uuid | 01a230ca-fbeb-762e-90be-1fb23f17019b |
| checksum | v2:83ed3e58dc6ccfa21a4277b4d7b6570c1d6139c5e372b0b37be795974548ef72 |
| built_at | 2026-12-01T08:49:00+00:00 |
| path | raman_ecoli_fermentation/01a230ca-fbeb-762e-90be-1fb23f17019b |
| data_foundry_version | 0.0.5 |
| git_sha | 18eaeb9215951b80f21b5476cebea951dc4fbf7e |
| libraries | {'python': '3.13.15', 'pandas': '2.3.3', 'numpy': '2.5.5', 'pyarrow': '24.0.0', 'scikit-learn': '1.7.2', 'polars': '2.2.0'} |
| stale | yes: the definition now gives checksum `v2:fad8b537f3343b511303037354a355e3b91cf182c3f5cbd8e796702c686af4b2` |
