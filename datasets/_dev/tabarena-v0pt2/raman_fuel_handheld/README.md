---
report_format: data-foundry-report-v2
unique_name: raman_fuel_handheld
container_format: 2
checksum: v2:58ee21a6ade9c9b5ffbc772334e2025ed5ad9b8c211225245b6bee4d119f7b80
build:
  uuid: 01a2310d-a220-72bd-8a0e-107d2d4a92eb
  checksum: v2:bc0611452c28f1b35bf1602c45d6e4174b8e582d090415a77605b50f5f4d70c6
  built_at: '2026-12-01T10:01:48+00:00'
  path: raman_fuel_handheld/01a2310d-a220-72bd-8a0e-107d2d4a92eb
  data_foundry_version: 0.0.5
  git_sha: 987c9de9bef182e010bc45aa676a4c3d8643685e-dirty
  libraries:
    python: 3.13.15
    pandas: 2.3.3
    numpy: 2.5.5
    pyarrow: 24.0.0
    scikit-learn: 1.7.2
    polars: 2.2.0
build_stale: true
raw_files:
  handheld/test.parquet: d99f2a9640b11bf7d27cb429e9edc43c4529fecbd75aa2ade78001ecc9ee627c
  handheld/train.parquet: 983f6100a61005674af187fff32cf7631dd3ba610804341982df0d8f32a9c120
  handheld/val.parquet: 04ea932ccf5fb6c34c5f955ff1cdde9e8692dcbe2cb49ac449842993ad33af62
data:
  n_rows: 179
  n_features: 1900
  dtypes:
    float64: 1901
    int64: 1
  n_test_dataset_rows: null
task:
  target: research_octane_number
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: sample
  group_labels: per_group
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 178
    test_groups_per_fold:
      min: 59
      max: 60
  special_features:
    handheld_spectrum: spectrum, a group of 1,900 columns (raman, processed, cm-1
      400 to 2300); numbers a model can read; recommended encoding spectrum-as-is-r1
splits:
  n_repeats: 20
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Twenty repeats of three folds over the 178 sample groups, the leaf''s own
    shape for a repeated experiment:

    the one sample measured twice is held out with both of its rows, and every other
    group is one gasoline.


    Why not the releases'' folders: the benchmark they come from prescribes a group-aware
    80/20 train and test

    split over three seeds, and the three folders are one such draw (143 and 36, the
    143 split again into 107

    and 36). That design differs from the leaf this task reaches, so the leaf decides.
    It is also the easier

    test side: trained on the folders'' train and validation rows and scored on their
    test rows, a random

    forest reaches RMSE 0.421 and a ridge 0.623, against 0.845 and 1.011 over twenty
    random draws of the same

    size. The reason is structural - all 15 samples without the additive panel sit
    in train and validation,

    and they hold both octane extremes (89.4 and 104.8), so the folders'' test side
    spans only 95.1 to 102.2,

    which a random draw would give with probability 0.029.


    Potential leak, kept on purpose (LEAK-42, verdict natural): commercial gasolines
    of one grade resemble

    each other, so a test row often has a close relative in training. Its three tests:
    the link is real but

    between distinct samples of one grade, which differ in water content (135 against
    110 mg/kg), density and

    aromatics, all resolvable by the reference methods; the octane agreement that
    follows is what sharing a

    refinery grade predicts; and there is no order. The random split therefore stays,
    and the share is stated

    instead. Of the test rows, 6.2% lie within 1.5 times the true repeat pair''s distance
    and score RMSE 0.372,

    9.1% at 1.5 to 2 times score 0.391, 15.3% at 2 to 3 times score 0.483, 32.3% at
    3 to 5 times score 0.628

    and the 37.1% beyond 5 times score 1.385; a nearest-neighbour lookup reaches R2
    0.986 on the closest tenth

    and 0.680 over all. Holding near-identical clusters out whole would cost little
    - a random forest 0.909 to

    0.930 at twice the repeat distance and 0.924 at three times - but a similarity
    threshold is not a group

    key, so it is a measurement and not a design.'
  n_train:
    min: 118
    max: 120
  n_test:
    min: 59
    max: 61
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - groups_not_clustered
  accepted: {}
decisions: []
---

# raman_fuel_handheld

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `research_octane_number`, scored with `rmse` on grouped splits by `sample`. 179 rows and 1,900 features. Source: HuggingFace (2025).

Built as `01a2310d-a220-72bd-8a0e-107d2d4a92eb` on 2026-12-01, but `dataset.py` has changed since: it now gives checksum `v2:58ee21a6ade9c9b5ffbc772334e2025ed5ad9b8c211225245b6bee4d119f7b80`, so the build is stale. See [Build](#build).

## In brief

**Question.** What is a gasoline's research octane number, from its Raman spectrum?

**Use case.** An inspector or a laboratory rates a gasoline's octane from a handheld spectrometer instead of sending it to a CFR engine, which is the source's own question: "the feasibility of fast and simple near-pump RON determination". The engine test takes hours on a dedicated single-cylinder rig; a spectrum takes seconds.

**One row.** One commercial gasoline sample, measured once on the handheld spectrometer.

**Predicted.** Its research octane number, measured on a CFR engine by ASTM D2699. The engine number is the reference the spectrum stands in for, so it exists for the sample before the prediction is scored.

**Known at prediction time.** The sample's Raman spectrum on the handheld instrument, 1,900 bands. Nothing else.

**What the test data stands for.** A gasoline the instrument has not measured before.

**Our changes to the source.** The eleven other laboratory properties are dropped: none is known when the spectrum is taken. The benchtop release of the same samples is a separate dataset. The one gasoline measured twice is held out with both of its rows.

> **Use case fit: direct (the rows, features and split mirror the use case).** The source's own question, on the source's own samples and on the instrument it asks about: a handheld Raman spectrum in, the engine octane number out. The gap is the sample set, 130 refinery samples spanning RON 95 to 102.2 with the rest from filling stations, narrower than the fuels an inspector meets.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/raman_fuel_handheld.md`](../../../../curation/records/raman_fuel_handheld.md)
- The original source (the handheld spectra): <https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/raman_fuel_handheld/`. To get them:

```text
The release is on Hugging Face as three parquet files, by the authors of the two studies.

mkdir -p local-data-warehouse/raman_fuel_handheld/handheld
cd local-data-warehouse/raman_fuel_handheld
for f in train val test; do
  curl -L -o handheld/$f.parquet             "https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld/resolve/main/$f.parquet"
done
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `handheld/test.parquet` | the handheld spectra | 1,608,146 |  | `d99f2a9640b11bf7` |
| `handheld/train.parquet` | the handheld spectra | 2,336,398 |  | `983f6100a6100567` |
| `handheld/val.parquet` | the handheld spectra | 1,619,897 |  | `04ea932ccf5fb6c3` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/raman_fuel_handheld   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/raman_fuel_handheld   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | HuggingFace: https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld |
| year | 2025 |
| domain | chemistry & material science |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, Timeless |
| reference | voigt2019fuel,legner2019fuel |
| rows x columns | 179 x 1,902 |
| task.target | research_octane_number |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | grouped_non_iid |
| task.group_on | sample |
| task.group_labels | per_group |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | Voigt et al. 2019 report two criteria for the same models and name neither as the one that decides: "The goodness of the method is expressed both in terms of computational residual mean squared errors and the common experimental reproducibility and repeatability limits", with "40-50% of the samples are predicted within 0.2 and 80-90% with 0.7 RON" (abstract). The share within the ASTM D2699 limits would be a metric of our own with a threshold the source does not fix as its criterion (MET-6, MET-7), and Legner et al. 2019 scores a data-fusion model, not this one. The Hugging Face cards name no metric; the benchmark the release was found through scores its regression tasks with the root mean squared error, which agrees but is not the source. So the regression fallback, which is also the paper's own computational criterion (MET-5). |

<details>
<summary>Feature types: 0 categorical, 0 string, 0 datetime, spectrum `handheld_spectrum`</summary>

- categorical (0): none
- string (0): none
- datetime (0): none
- special feature `handheld_spectrum`: spectrum, a group of 1,900 columns (raman, processed, cm-1 400 to 2300); numbers a model can read; recommended encoding spectrum-as-is-r1; columns `handheld_400.0` to `handheld_2300.0`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{voigt2019fuel,
  title={Using fieldable spectrometers and chemometric methods to determine {RON} of gasoline from
         petrol stations: A comparison of low-field {1H} {NMR} at 80 {MHz}, handheld {RAMAN} and
         benchtop {NIR}},
  author={Voigt, Melanie and Legner, Robin and Haefner, Simon and Friesen, Anatoli and Wirtz,
          Alexander and Jaeger, Martin},
  journal={Fuel},
  volume={236},
  pages={829--835},
  year={2019},
  doi={10.1016/j.fuel.2018.09.006}
}
@article{legner2019fuel,
  title={Using Compact Proton Nuclear Magnetic Resonance at 80 {MHz} and Vibrational Spectroscopies
         and Data Fusion for Research Octane Number and Gasoline Additive Determination},
  author={Legner, Robin and Voigt, Melanie and Wirtz, Alexander and Friesen, Anatoli and Haefner,
          Simon and Jaeger, Martin},
  journal={Energy \& Fuels},
  volume={34},
  number={1},
  pages={103--110},
  year={2019},
  doi={10.1021/acs.energyfuels.9b02944}
}
```

</details>

## Sample rows

The first 5 of 179 rows of the final frame (random rows: the frame is shuffled); 12 of 1,902 columns, the target first. Cells are cut at 40 characters.

| research_octane_number | handheld_400.0 | handheld_401.0 | handheld_402.0 | handheld_403.0 | handheld_404.0 | handheld_405.0 | handheld_406.0 | handheld_407.0 | handheld_408.0 | handheld_409.0 | handheld_410.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 96.5 | 342.25 | 343.35 | 343.75 | 339 | 322.4 | 301.45 | 280.65 | 263.2 | 254.05 | 248 | 241.95 |
| 95.7 | 262.8 | 282.4 | 300.9 | 314 | 319.4 | 322.2 | 322.8 | 313.5 | 289.3 | 260.4 | 233.5 |
| 95.9 | 121.1 | 150.7 | 179.9 | 206 | 227.7 | 247.7 | 264.4 | 266.3 | 245.8 | 218 | 190.4 |
| 99.6 | 198.133 | 205.2 | 211.867 | 217.333 | 221.233 | 224.6 | 226.767 | 224.367 | 215.9 | 205.567 | 195.533 |
| 99.1 | 334.167 | 343.4 | 353.267 | 366.567 | 384.067 | 402.733 | 418.233 | 420.233 | 404.633 | 383.6 | 364.1 |

## Curation notes

We start with the three parquet files of the Hugging Face release: 179 commercial gasolines measured on a
handheld instrument (1,901 bands, 400 to 2,300 cm-1, 785 nm), each with twelve laboratory properties.
Every file is read.

- Prediction point: a gasoline sample has been measured on the handheld spectrometer and its octane
  number is not known. Only its spectrum is known. The answer is one number, the research octane number
  the CFR engine would give.
- One instrument, which is the one the use case names (the curator's decision on review issue 4). The
  same 179 samples were also measured on a benchtop FT-Raman spectrometer and released separately; that
  release is its own dataset, as the benchmark these releases come from keeps them, and not a second
  block of columns here. The earlier definition carried both, which described a laboratory holding two
  instruments rather than the fieldable device the source's own question is about ("the feasibility of
  fast and simple near-pump RON determination"). Measured, the benchtop was the stronger of the two
  wherever the spectra are preprocessed (PLS on a standard normal variate: 0.660 against 1.027; an honest
  stack: 0.529 against 0.906) and the weaker untuned on raw bands (a random forest 1.045 against 0.934),
  but which instrument the benchmark carries is a question about the actor and not about the score.
- The release ships the samples in the authors' train, validation and test folders; those folders are not
  a split of ours, and the reason is in `splits_comment`: the design they come from differs from the leaf
  this task reaches, so the leaf decides, and measured, their test side is easier than a random one of
  the same size.
- One sample was measured twice (SPLIT-24). Rows 42 and 96 of the concatenated frame agree on all twelve
  properties, including the research octane number 102.2, the motor octane number 89.2, the density 752.9
  and the benzene content 0.12. That is what identifies them: the only pair of 15,931 agreeing on every
  one of the twelve, the motor octane number among them, which is measured on just 22 of the 179 samples.
  The spectra do not settle it on their own, and on this instrument they argue against it: 32 distinct
  pairs are closer on the handheld axis than the known repeat, because the handheld's single-measurement
  noise is a third of its between-sample spread. On the benchtop axis the pair is the closest of all
  15,931 (0.125 against a median of 6.55), though only 1.26 times closer than the next pair. They stay
  as two rows, as the source published them, and `sample` holds them together so no split puts one in
  training and the other in test (LEAK-19 drops exact copies; these are not exact).
- The eleven other properties are dropped. None of them is known when the spectrum is taken: each is a
  laboratory measurement of the same sample, so each would stand in for the engine test the task replaces.
  The motor octane number is measured on 22 of the 179 samples and the other ten on 164, too few to ship
  as a second target (CLEAN-18); the research octane number is measured on all 179.
- The spectrum ships as the release publishes it and is declared as one (`special_features`, CLEAN-26),
  state `processed`, which the card does not say and the values do: 16.34% of its cells (55,589 of
  340,279) read exactly 100.0, every row's 10th percentile is exactly 100.0, 169 of the 179 rows have
  their minimum exactly 100.0 and only 45 cells of the block fall below it, which is a flat baseline with
  a clip, and every value times three lands on a 0.01 grid, so each row is a three-acquisition mean
  quantised to 0.05. The state is not cosmetic: it governs which published preprocessing candidates the
  benchmark runs, and an already-baselined spectrum must not enter the raw pool. The bands are renamed
  from the bare wavenumber to `handheld_<cm-1>` so the build reads the axis from the names; no value
  changes.
- What the task is worth on this instrument, untuned, on the 60 shipped splits: a random forest reaches
  RMSE 0.911 against the mean predictor's 2.478, on 100% of the splits, LightGBM 1.015, a linear model
  1.464 and the best single band 1.437. The probe raises no flag. The families separate by 0.449 (paired
  standard error 0.039), where the earlier definition, which carried both instruments, had them 0.008
  apart with a `no_spread` flag; a review issue was written about that spread and it does not arise here.
- A claim worth restoring. The first review said "most of the octane signal sits in a few bands around
  1,050 to 1,070 cm-1" and that a single band reaches r2 0.645, and the review panel refuted both. It
  refuted them on the benchtop axis, where the best band is 522.55 cm-1 at 0.612. On this instrument the
  original claim holds: the single-feature probe reaches r2 0.650, and the bands it picks are 868 to 883
  and 1,052 to 1,070 cm-1 on every one of the 30 probed splits.
- No test row has an exact copy in its training side on any of the 60 splits. A nearest-neighbour lookup
  reaches R2 0.986 on the closest tenth of the test rows and 0.432 over all, which is the look-alike
  structure `splits_comment` describes rather than a copy.
- The sample column is the grouping key and never a model input: the container's feature list drops the
  group column, so the documented way of fitting this task never sees it. The ids are numbered by first
  appearance (`sort=False`). Sorted, which is what the grouping does by default, they carried the target:
  the key is the twelve properties and its first column is the research octane number, so the id was that
  number's rank, with a Spearman correlation of 0.9995 and not one exception over the 179 rows. A method
  that read the column could interpolate the training labels against it and reach RMSE 0.178 against an
  honest 0.529, better on 60 of 60 splits. Numbered by first appearance the correlation is 0.0393 and
  about half the steps run the wrong way (86 of 178), which is what an id that means nothing looks like.
  The change moved every fold, since the build orders rows by a hash over every column (the curator's
  decision on review issue 3).
- One handheld band is dropped: `702.0` is the one band where all 179 rows sit exactly on the block's
  100.0 baseline, where 701 and 703 to 705 do so for 176 to 178 rows. It is a constant band, which the
  spectrum rule lets us drop, and not a fill: a fill at an inner position would keep the column and set
  its values missing. Dropping it leaves the other 1,900 bands whole. It is the only constant band in
  either spectrum.
- The group probe finds no structure to the grouping, which is expected and not a reason to drop it: 178
  of the 179 rows are a group of their own, so there is nothing for the probe to see. The one group of two
  is what the key exists for.
- 179 samples is a tiny table (TP-9), and the octane numbers span 89.4 to 104.8 with a mean of 97.8.
- A companion task on the same rows, named and not shipped: the ethanol content, measured on 164 of the
  179 samples. It is the property a field instrument is asked for after the octane number, and the benchmark
  this dataset comes from scores all twelve properties as twelve tasks. A later round can take it; here it
  is a laboratory measurement of the sample, so it is neither a second target nor an input (CLEAN-18).
- Time basis: Timeless: a closed set of commercial gasolines measured once by one laboratory: the octane number is a property of the fuel, not of when it was measured, and no row carries a date. The model meets a new gasoline of the kind the data holds, and one sample was measured twice, so whole samples are held out with both of their measurements. The split cannot test another spectrometer, another laboratory or a fuel outside the source's range.

## Splits

Repeated 3-fold cross-validation over the groups of `sample` (one label each): 20 repeat(s) x 3 folds, 60 splits, the repeats set by the 178 groups (SPLIT-33).

Twenty repeats of three folds over the 178 sample groups, the leaf's own shape for a repeated experiment:
the one sample measured twice is held out with both of its rows, and every other group is one gasoline.

Why not the releases' folders: the benchmark they come from prescribes a group-aware 80/20 train and test
split over three seeds, and the three folders are one such draw (143 and 36, the 143 split again into 107
and 36). That design differs from the leaf this task reaches, so the leaf decides. It is also the easier
test side: trained on the folders' train and validation rows and scored on their test rows, a random
forest reaches RMSE 0.421 and a ridge 0.623, against 0.845 and 1.011 over twenty random draws of the same
size. The reason is structural - all 15 samples without the additive panel sit in train and validation,
and they hold both octane extremes (89.4 and 104.8), so the folders' test side spans only 95.1 to 102.2,
which a random draw would give with probability 0.029.

Potential leak, kept on purpose (LEAK-42, verdict natural): commercial gasolines of one grade resemble
each other, so a test row often has a close relative in training. Its three tests: the link is real but
between distinct samples of one grade, which differ in water content (135 against 110 mg/kg), density and
aromatics, all resolvable by the reference methods; the octane agreement that follows is what sharing a
refinery grade predicts; and there is no order. The random split therefore stays, and the share is stated
instead. Of the test rows, 6.2% lie within 1.5 times the true repeat pair's distance and score RMSE 0.372,
9.1% at 1.5 to 2 times score 0.391, 15.3% at 2 to 3 times score 0.483, 32.3% at 3 to 5 times score 0.628
and the 37.1% beyond 5 times score 1.385; a nearest-neighbour lookup reaches R2 0.986 on the closest tenth
and 0.680 over all. Holding near-identical clusters out whole would cost little - a random forest 0.909 to
0.930 at twice the repeat distance and 0.924 at three times - but a similarity threshold is not a group
key, so it is a measurement and not a design.

20 repeat(s) x 3 fold(s) with seed 4267; train 118 to 120 rows, test 59 to 61 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 60 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 119 | 60 |
| 0 | 1 | 119 | 60 |
| 0 | 2 | 120 | 59 |
| 1 | 0 | 118 | 61 |
| 1 | 1 | 120 | 59 |
| 1 | 2 | 120 | 59 |
| 2 | 0 | 119 | 60 |
| 2 | 1 | 120 | 59 |
| 2 | 2 | 119 | 60 |
| 3 | 0 | 119 | 60 |
| 3 | 1 | 119 | 60 |
| 3 | 2 | 120 | 59 |
| 4 | 0 | 119 | 60 |
| 4 | 1 | 119 | 60 |
| 4 | 2 | 120 | 59 |
| 5 | 0 | 119 | 60 |
| 5 | 1 | 119 | 60 |
| 5 | 2 | 120 | 59 |
| 6 | 0 | 119 | 60 |
| 6 | 1 | 119 | 60 |
| 6 | 2 | 120 | 59 |
| 7 | 0 | 118 | 61 |
| 7 | 1 | 120 | 59 |
| 7 | 2 | 120 | 59 |
| 8 | 0 | 119 | 60 |
| 8 | 1 | 120 | 59 |
| 8 | 2 | 119 | 60 |
| 9 | 0 | 119 | 60 |
| 9 | 1 | 119 | 60 |
| 9 | 2 | 120 | 59 |
| 10 | 0 | 118 | 61 |
| 10 | 1 | 120 | 59 |
| 10 | 2 | 120 | 59 |
| 11 | 0 | 118 | 61 |
| 11 | 1 | 120 | 59 |
| 11 | 2 | 120 | 59 |
| 12 | 0 | 119 | 60 |
| 12 | 1 | 120 | 59 |
| 12 | 2 | 119 | 60 |
| 13 | 0 | 118 | 61 |
| 13 | 1 | 120 | 59 |
| 13 | 2 | 120 | 59 |
| 14 | 0 | 118 | 61 |
| 14 | 1 | 120 | 59 |
| 14 | 2 | 120 | 59 |
| 15 | 0 | 118 | 61 |
| 15 | 1 | 120 | 59 |
| 15 | 2 | 120 | 59 |
| 16 | 0 | 118 | 61 |
| 16 | 1 | 120 | 59 |
| 16 | 2 | 120 | 59 |
| 17 | 0 | 119 | 60 |
| 17 | 1 | 119 | 60 |
| 17 | 2 | 120 | 59 |
| 18 | 0 | 119 | 60 |
| 18 | 1 | 120 | 59 |
| 18 | 2 | 119 | 60 |
| 19 | 0 | 119 | 60 |
| 19 | 1 | 120 | 59 |
| 19 | 2 | 119 | 60 |

</details>

## Group structure

One group is one gasoline sample. 178 of the 179 rows are a group of their own; the two measurements
of the sample at research octane number 102.2 (rows 42 and 96) form the one group of two, so a split
cannot train on one of them and test the other. Each spectrum is predicted on its own, from itself and
the training rows, as a laboratory rates one sample at a time.

| field | value |
|---|---|
| group column | `sample` |
| labels | per_group |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 178 |
| rows per group (min / median / max) | 1 / 1.0 / 2 |
| largest group | 1.1% of the rows |
| test groups per fold | 59 to 60 |
| groups of two or more rows with a single label | 100.0% |
| nearest neighbour in the same group | 0.6% of the rows (chance: 0.0%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.99) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `groups_not_clustered`: Rows are no closer to their own group than chance (0.6% of nearest neighbours vs 0.0%), and the group explains no more of the label than shuffled groups (1.00 vs 0.99). (hint: The grouping may not be needed: compare IID and grouped scores with `data-foundry probe group`.)

## Data checks

### Feature summary

<details>
<summary>Show the table (1,902 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| research_octane_number | float64 | 0 | 0 | 58 | 96.5, 96.1, 102.2, 102.0, 96.4, 96.6, 95.7, 96.3, 102.1, 95.9 |
| handheld_400.0 | float64 | 0 | 0 | 176 | 219.0, 100.0, 254.9, 342.25, 334.1667, 206.0, 121.1, 262.8, 792.3667, 260.9 |
| handheld_401.0 | float64 | 0 | 0 | 176 | 179.2, 206.3, 238.5, 343.35, 343.4, 282.4, 150.7, 205.2, 781.4667, 278.8 |
| handheld_402.0 | float64 | 0 | 0 | 178 | 144.9, 343.75, 179.9, 211.8667, 353.2667, 224.5, 331.3, 201.6, 773.8333, 296.66… |
| handheld_403.0 | float64 | 0 | 0 | 174 | 100.0, 172.8, 255.5, 255.1, 339.0, 314.0, 326.9, 198.6, 779.8333, 313.6333 |
| handheld_404.0 | float64 | 0 | 0 | 176 | 280.1, 176.3, 358.2, 322.4, 384.0667, 200.1, 227.7, 319.4, 802.8333, 329.6 |
| handheld_405.0 | float64 | 0 | 0 | 179 | 301.45, 322.2, 247.7, 224.6, 402.7333, 169.7, 296.1, 168.3, 830.9333, 345.0667 |
| handheld_406.0 | float64 | 0 | 0 | 178 | 222.9, 280.65, 264.4, 226.7667, 418.2333, 141.2, 272.4, 152.3, 854.1667, 357.2 |
| handheld_407.0 | float64 | 0 | 0 | 176 | 257.3, 355.15, 508.8, 263.2, 420.2333, 313.5, 266.3, 224.3667, 856.3, 355.6 |
| handheld_408.0 | float64 | 0 | 0 | 177 | 224.4, 201.8, 289.3, 215.9, 245.8, 165.3, 246.5, 160.8, 404.6333, 336.0333 |
| handheld_409.0 | float64 | 0 | 0 | 177 | 218.0, 269.8, 248.0, 205.5667, 260.4, 213.8, 269.2, 183.3, 383.6, 310.8667 |
| handheld_410.0 | float64 | 0 | 0 | 179 | 241.95, 233.5, 190.4, 195.5333, 364.1, 261.2, 301.2, 205.0, 763.8, 286.4 |
| handheld_411.0 | float64 | 0 | 0 | 178 | 260.2, 235.6, 165.1, 187.1333, 352.4, 291.4, 330.8, 216.1, 735.5667, 266.1333 |
| handheld_412.0 | float64 | 0 | 0 | 179 | 228.25, 218.2, 143.5, 181.0, 351.2667, 282.2, 344.0, 203.2, 714.1333, 251.6667 |
| handheld_413.0 | float64 | 0 | 0 | 173 | 181.7, 135.2, 175.4, 173.4, 203.6, 165.5, 353.3333, 327.8, 259.0, 224.4 |
| handheld_414.0 | float64 | 0 | 0 | 178 | 173.4, 212.9, 105.2, 170.7667, 352.5, 236.0, 301.7, 160.5, 679.2667, 228.3333 |
| handheld_415.0 | float64 | 0 | 0 | 177 | 145.8, 122.7, 206.2, 168.3667, 231.6, 338.1333, 221.1, 276.4, 99.1, 225.2667 |
| handheld_416.0 | float64 | 0 | 0 | 171 | 100.0, 146.7, 202.25, 124.9, 196.2, 206.7, 112.3, 259.2, 169.3333, 225.3 |
| handheld_417.0 | float64 | 0 | 0 | 174 | 147.0, 306.4, 297.5, 100.0, 262.4, 131.8, 236.4, 256.8, 722.2667, 153.1 |
| handheld_418.0 | float64 | 0 | 0 | 176 | 228.8, 199.3, 228.2, 196.85, 227.7333, 247.8, 149.8, 212.6, 160.3, 746.9 |
| handheld_419.0 | float64 | 0 | 0 | 175 | 100.0, 212.8, 201.75, 169.6, 201.6667, 258.0, 157.7, 172.9, 766.2667, 263.3667 |
| handheld_420.0 | float64 | 0 | 0 | 175 | 217.7, 207.8, 191.8, 149.3, 160.6, 223.9, 226.9, 198.3, 778.0333, 268.5333 |
| handheld_421.0 | float64 | 0 | 0 | 174 | 228.3, 202.5, 130.05, 197.9, 213.1, 135.4, 279.6, 228.2, 787.3667, 272.6333 |
| handheld_422.0 | float64 | 0 | 0 | 177 | 293.7, 205.8, 253.6, 141.4, 123.3, 278.3, 291.9, 257.2, 182.6667, 277.3 |
| handheld_423.0 | float64 | 0 | 0 | 177 | 420.45, 100.0, 270.1, 144.7333, 122.3, 281.7, 304.1, 273.4, 177.0667, 284.6667 |
| handheld_424.0 | float64 | 0 | 0 | 179 | 350.1, 289.1, 139.7, 165.2667, 169.8667, 278.3, 314.9, 259.0, 820.6333, 295.9667 |
| handheld_425.0 | float64 | 0 | 0 | 175 | 243.5, 448.0, 193.3, 213.9, 162.3, 191.6, 308.8, 323.1, 233.5, 308.6667 |
| handheld_426.0 | float64 | 0 | 0 | 177 | 238.3, 265.7, 186.4, 328.1, 156.6, 266.1, 330.4, 220.4667, 848.8667, 322.8667 |
| handheld_427.0 | float64 | 0 | 0 | 175 | 299.0, 220.0, 100.0, 194.5, 159.6667, 259.9667, 421.1, 189.7, 868.6333, 343.8 |
| handheld_428.0 | float64 | 0 | 0 | 177 | 246.4, 277.3, 217.1, 356.1, 175.8667, 240.8, 351.2, 315.3333, 895.8333, 374.7333 |
| handheld_429.0 | float64 | 0 | 0 | 177 | 245.5, 215.0, 226.4, 366.1, 196.3667, 222.2, 372.9, 375.7333, 925.6667, 408.9333 |
| handheld_430.0 | float64 | 0 | 0 | 177 | 240.3, 291.0, 234.2, 376.7, 218.0, 203.4, 397.7, 433.1, 957.7333, 442.6667 |
| handheld_431.0 | float64 | 0 | 0 | 178 | 235.1, 590.3, 391.4, 475.0333, 243.5667, 184.9, 420.2, 202.9, 1000.1667, 473.53… |
| handheld_432.0 | float64 | 0 | 0 | 178 | 333.1, 675.45, 413.0, 223.8, 275.0667, 494.0667, 428.7, 212.7, 1058.0333, 166.9 |
| handheld_433.0 | float64 | 0 | 0 | 179 | 774.5, 436.9, 208.7, 505.7, 308.5333, 149.1, 411.3, 223.9, 1120.7667, 525.5667 |
| handheld_434.0 | float64 | 0 | 0 | 177 | 326.9, 352.6, 196.5, 458.0, 341.4333, 132.0, 385.0, 518.4, 1182.1, 552.7 |
| handheld_435.0 | float64 | 0 | 0 | 176 | 202.0, 249.5, 254.1, 464.1, 537.8333, 371.7, 120.6, 963.45, 1235.5667, 588.3 |
| handheld_436.0 | float64 | 0 | 0 | 178 | 273.2, 1022.85, 237.4, 567.4, 397.9, 122.7, 350.6, 269.7, 1277.2333, 636.5333 |
| handheld_437.0 | float64 | 0 | 0 | 178 | 415.5, 1069.5, 282.8, 600.2333, 422.9333, 129.7, 366.5, 292.1, 1315.1667, 688.8 |
| handheld_438.0 | float64 | 0 | 0 | 176 | 325.7, 740.4, 670.2, 390.9, 451.0667, 136.4, 391.3, 1115.1, 313.9, 1353.3 |
| handheld_439.0 | float64 | 0 | 0 | 178 | 275.3, 1164.05, 385.6, 352.9, 493.7667, 669.8333, 415.0, 328.6, 1393.1333, 137.9 |
| handheld_440.0 | float64 | 0 | 0 | 179 | 1222.5, 413.5, 353.6, 709.7, 557.8333, 127.6, 430.0, 327.3, 1435.5667, 828.9 |
| handheld_441.0 | float64 | 0 | 0 | 177 | 364.6, 414.0, 345.4, 452.5, 628.8333, 113.0, 429.7, 750.8333, 1478.8, 868.2333 |
| handheld_442.0 | float64 | 0 | 0 | 179 | 1348.1, 490.3, 339.8, 794.1333, 700.0333, 100.0, 424.2, 314.6, 1522.0333, 910.3… |
| handheld_443.0 | float64 | 0 | 0 | 179 | 1414.65, 518.5, 350.3, 847.0, 770.5667, 101.6, 419.1, 321.9, 1565.3333, 965.7667 |
| handheld_444.0 | float64 | 0 | 0 | 178 | 311.9, 1490.8, 535.5, 913.6, 840.1, 134.9, 417.7, 358.1, 1608.7667, 1040.3667 |
| handheld_445.0 | float64 | 0 | 0 | 179 | 1571.05, 538.2, 583.6, 984.7667, 909.4667, 179.4, 422.6, 404.5, 1652.1667, 1121… |
| handheld_446.0 | float64 | 0 | 0 | 179 | 1651.7, 546.4, 627.6, 1056.6333, 982.3, 222.9, 429.8, 450.6, 1695.7667, 1200.43… |
| handheld_447.0 | float64 | 0 | 0 | 176 | 445.3, 575.4, 385.3, 1732.3, 1070.5, 561.3, 660.0, 1130.9667, 1740.4, 1272.0667 |
| handheld_448.0 | float64 | 0 | 0 | 178 | 541.9, 1813.05, 687.9, 1208.6333, 1180.4333, 258.4, 449.4, 516.9, 1786.3667, 13… |
| handheld_449.0 | float64 | 0 | 0 | 178 | 616.3, 1893.8, 715.4, 1287.5333, 1297.3667, 253.6, 467.1, 538.7, 1832.8667, 139… |
| handheld_450.0 | float64 | 0 | 0 | 177 | 607.9, 602.2, 1974.55, 1369.5667, 644.7, 249.9, 486.8, 559.8, 742.1, 1880.8333 |
| handheld_451.0 | float64 | 0 | 0 | 178 | 655.4, 2056.35, 767.0, 1464.4667, 1533.5667, 257.0, 506.7, 577.4, 1934.9333, 14… |
| handheld_452.0 | float64 | 0 | 0 | 179 | 2140.95, 684.7, 791.2, 1577.0, 1653.7333, 285.9, 527.1, 587.9, 1997.5, 1549.1667 |
| handheld_453.0 | float64 | 0 | 0 | 179 | 2226.65, 698.5, 813.9, 1694.9667, 1774.1333, 322.4, 548.2, 596.1, 2062.5, 1597.0 |
| handheld_454.0 | float64 | 0 | 0 | 178 | 573.5, 2312.05, 826.3, 1808.1667, 1890.2667, 358.1, 569.4, 605.3, 2123.9, 1642.… |
| handheld_455.0 | float64 | 0 | 0 | 179 | 2388.95, 736.4, 817.3, 1900.5, 1988.4, 385.9, 589.3, 621.6, 2169.5667, 1680.9667 |
| handheld_456.0 | float64 | 0 | 0 | 177 | 770.0, 778.9, 2442.6, 1965.3333, 800.8, 398.6, 602.7, 651.6, 2062.7333, 1708.7 |
| handheld_457.0 | float64 | 0 | 0 | 178 | 721.9, 2487.1, 785.6, 2021.4667, 2129.5, 406.2, 606.3, 686.4, 2212.9667, 1733.1… |
| handheld_458.0 | float64 | 0 | 0 | 179 | 2530.75, 840.9, 778.8, 2075.8333, 2192.8667, 413.7, 606.7, 722.0, 2230.5333, 17… |

(1,842 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.625 | 0.553 | 6.127 | 0.001 | log | 4948.1 | 29815.9 | exponential |

### Numeric features

<details>
<summary>Show the table (1,902 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| research_octane_number | 179 | 97.7612 | 2.47534 | 89.4 | 104.8 |
| handheld_400.0 | 179 | 344.077 | 212.108 | 100 | 1190.43 |
| handheld_401.0 | 179 | 350.128 | 213.14 | 102 | 1223.17 |
| handheld_402.0 | 179 | 355.532 | 214.699 | 100.8 | 1252.9 |
| handheld_403.0 | 179 | 359.992 | 215.648 | 100 | 1270.1 |
| handheld_404.0 | 179 | 362.48 | 214.068 | 114.2 | 1271.7 |
| handheld_405.0 | 179 | 363.653 | 211.345 | 116.1 | 1268.5 |
| handheld_406.0 | 179 | 364.025 | 209.044 | 111.3 | 1264.77 |
| handheld_407.0 | 179 | 361.719 | 206.207 | 117.8 | 1259.83 |
| handheld_408.0 | 179 | 354.498 | 201.446 | 122.5 | 1253.27 |
| handheld_409.0 | 179 | 344.168 | 196.004 | 113.1 | 1246.17 |
| handheld_410.0 | 179 | 333.098 | 191.675 | 104.1 | 1238.17 |
| handheld_411.0 | 179 | 321.839 | 188.023 | 100 | 1226.47 |
| handheld_412.0 | 179 | 310.457 | 183.928 | 101.333 | 1209.7 |
| handheld_413.0 | 179 | 299.019 | 180.609 | 87.3667 | 1191.43 |
| handheld_414.0 | 179 | 287.987 | 178.899 | 75.1667 | 1174.63 |
| handheld_415.0 | 179 | 279.667 | 178.797 | 66.4 | 1164.8 |
| handheld_416.0 | 179 | 277.723 | 179.683 | 55.1333 | 1164.7 |
| handheld_417.0 | 179 | 281.054 | 181.649 | 45.8 | 1167.8 |
| handheld_418.0 | 179 | 285.898 | 184.852 | 37.5333 | 1171.67 |
| handheld_419.0 | 179 | 291.543 | 188.603 | 33.6667 | 1178.57 |
| handheld_420.0 | 179 | 298.363 | 191.764 | 36.1333 | 1189.63 |
| handheld_421.0 | 179 | 305.377 | 195.134 | 40.6667 | 1202.1 |
| handheld_422.0 | 179 | 312.476 | 199.533 | 46.9333 | 1215 |
| handheld_423.0 | 179 | 320.567 | 204.357 | 60.4333 | 1229.47 |
| handheld_424.0 | 179 | 331.135 | 208.679 | 81.9667 | 1246.13 |
| handheld_425.0 | 179 | 344.01 | 213.179 | 103.867 | 1263.63 |
| handheld_426.0 | 179 | 357.875 | 218.974 | 102.7 | 1282.2 |
| handheld_427.0 | 179 | 373.86 | 226.183 | 100 | 1305.77 |
| handheld_428.0 | 179 | 394.041 | 234.623 | 101.2 | 1336.73 |
| handheld_429.0 | 179 | 416.733 | 244.747 | 107 | 1370.03 |
| handheld_430.0 | 179 | 440.092 | 256.451 | 114.4 | 1402.9 |
| handheld_431.0 | 179 | 464.563 | 269.088 | 118.6 | 1432.9 |
| handheld_432.0 | 179 | 491.226 | 282.04 | 125.8 | 1492.4 |
| handheld_433.0 | 179 | 518.74 | 295.348 | 132.4 | 1532.4 |
| handheld_434.0 | 179 | 546.345 | 309.807 | 131.2 | 1562.65 |
| handheld_435.0 | 179 | 574.091 | 324.294 | 117.8 | 1592.2 |
| handheld_436.0 | 179 | 602.204 | 336.301 | 122.1 | 1619.3 |
| handheld_437.0 | 179 | 630.735 | 346.466 | 129.7 | 1640 |
| handheld_438.0 | 179 | 659.359 | 357.005 | 136.4 | 1658.35 |
| handheld_439.0 | 179 | 687.682 | 368.43 | 137.9 | 1676.05 |
| handheld_440.0 | 179 | 714.985 | 380.648 | 127.6 | 1685.65 |
| handheld_441.0 | 179 | 741.086 | 393.795 | 113 | 1693.7 |
| handheld_442.0 | 179 | 767.284 | 408.259 | 100 | 1724.8 |
| handheld_443.0 | 179 | 796.842 | 425.319 | 101.6 | 1813.9 |
| handheld_444.0 | 179 | 836.232 | 445.511 | 134.9 | 1898.7 |
| handheld_445.0 | 179 | 880.671 | 470.077 | 179.4 | 1972.8 |
| handheld_446.0 | 179 | 926.896 | 495.994 | 222.9 | 2054.85 |
| handheld_447.0 | 179 | 974.32 | 521.867 | 253.9 | 2177.75 |
| handheld_448.0 | 179 | 1023.52 | 546.926 | 258.4 | 2271.75 |
| handheld_449.0 | 179 | 1073.85 | 573.424 | 253.6 | 2353.7 |
| handheld_450.0 | 179 | 1124.47 | 601.387 | 249.9 | 2446 |
| handheld_451.0 | 179 | 1174.95 | 629.901 | 257 | 2559.7 |
| handheld_452.0 | 179 | 1224.64 | 657.461 | 285.9 | 2660.65 |
| handheld_453.0 | 179 | 1273.56 | 683.508 | 322.4 | 2732.8 |
| handheld_454.0 | 179 | 1321.59 | 709.303 | 358.1 | 2816.4 |
| handheld_455.0 | 179 | 1366.22 | 733.618 | 385.9 | 2909.15 |
| handheld_456.0 | 179 | 1405.21 | 753.836 | 398.6 | 2981 |
| handheld_457.0 | 179 | 1441.26 | 771.729 | 406.2 | 3044.6 |
| handheld_458.0 | 179 | 1476.75 | 789.543 | 413.7 | 3106.9 |

(1,842 more rows not shown)

</details>

### Categorical features

No categorical/object features to summarize.

## Build

| field | value |
|---|---|
| uuid | 01a2310d-a220-72bd-8a0e-107d2d4a92eb |
| checksum | v2:bc0611452c28f1b35bf1602c45d6e4174b8e582d090415a77605b50f5f4d70c6 |
| built_at | 2026-12-01T10:01:48+00:00 |
| path | raman_fuel_handheld/01a2310d-a220-72bd-8a0e-107d2d4a92eb |
| data_foundry_version | 0.0.5 |
| git_sha | 987c9de9bef182e010bc45aa676a4c3d8643685e-dirty |
| libraries | {'python': '3.13.15', 'pandas': '2.3.3', 'numpy': '2.5.5', 'pyarrow': '24.0.0', 'scikit-learn': '1.7.2', 'polars': '2.2.0'} |
| stale | yes: the definition now gives checksum `v2:58ee21a6ade9c9b5ffbc772334e2025ed5ad9b8c211225245b6bee4d119f7b80` |
