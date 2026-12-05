---
report_format: data-foundry-report-v2
unique_name: raman_adenine_interlaboratory
container_format: 2
checksum: v2:0b893ff6b8aceb61c12326adb179035be6fe57df8571a48c61dd88b52b4a04ac
build:
  uuid: 01a231f4-cef3-7e3a-8328-f96ec752e0c4
  checksum: v2:ca37af9a8fa89870230c17d2b566f8b332143c424f2a493b611bdff8a115bd70
  built_at: '2026-12-01T14:14:18+00:00'
  path: raman_adenine_interlaboratory/01a231f4-cef3-7e3a-8328-f96ec752e0c4
  data_foundry_version: 0.0.5
  git_sha: 512f8b6c563c9d7a652eefdf0db67e8d7e6b95fe-dirty
  libraries:
    python: 3.13.15
    pandas: 2.3.3
    numpy: 2.5.5
    pyarrow: 24.0.0
    scikit-learn: 1.7.2
    polars: 2.2.0
build_stale: true
data:
  n_rows: 3512
  n_features: 536
  dtypes:
    category: 4
    float64: 181
    int64: 354
  n_test_dataset_rows: null
task:
  target: conc_in_range
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on:
  - labcode
  - sample
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 225
    test_groups_per_fold:
      min: 25
      max: 25
  special_features:
    raman_spectrum: spectrum, a group of 534 columns (raman, raw, cm-1 400 to 1999);
      numbers a model can read; recommended encoding spectrum-as-is-r1
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Ten repeats of three folds over the 15 laboratories, five of them in every
    test fold. A held-out

    laboratory arrives as the study''s participants did, with the kit of standards
    it was sent: its 234 blanks

    and its calibration standards are in the training side with their labels, and
    the score is its blind

    unknowns alone (the curator''s decision on review issue 6). A test fold holds
    320 to 450 scored rows, a

    training side 3,062 to 3,192 rows, and 1,175 of the 3,512 rows are ever scored.


    Why a laboratory is split across the sides, which the grouped check reports and
    the definition accepts:

    a bench that starts cold is not the situation this study put anyone in, and scoring
    a model on standards

    whose concentration the measuring bench prepared would score it on labels the
    actor already holds.

    Nothing a model sees about a scored row was measured on that row: the standards
    are separate solutions.


    Protocol (LEAK-9, an evaluation leak): each spectrum is predicted from the training
    rows and its own

    features only. No feature or model step may use other test rows of the held-out
    laboratory, their block

    structure, or statistics computed over them. A method that learns from the test
    block is called out and

    not benchmarked.'
  n_train:
    min: 3062
    max: 3192
  n_test:
    min: 320
    max: 450
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_rows_never_tested: The 2,337 rows that are never scored are exactly the
      blanks and the calibration standards, whose concentration the bench that measured
      them prepared and knows. They train in every fold, as a laboratory's own standards
      do, and scoring a model on them would score it on labels the actor already holds.
      The scored population is the study's 1,175 blind unknowns.
    dataset_spectrum: '179 of the 3,512 rows have a band their laboratory''s instrument
      did not reach, all of them in two laboratories, and they stay missing because
      the spectrum ships as the study published it. The gap carries nothing on its
      own: a model given only the missing-value pattern scores -0.007.'
decisions: []
---

# raman_adenine_interlaboratory

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `conc_in_range`, scored with `rmse` on grouped splits by `labcode`, `sample`. 3,512 rows and 536 features. Source: Other (2019).

Built as `01a231f4-cef3-7e3a-8328-f96ec752e0c4` on 2026-12-01, but `dataset.py` has changed since: it now gives checksum `v2:0b893ff6b8aceb61c12326adb179035be6fe57df8571a48c61dd88b52b4a04ac`, so the build is stale. See [Build](#build).

## In brief

**Question.** How much adenine is in a solution, from its surface-enhanced Raman spectrum measured in a laboratory whose spectra the model has never seen?

**Use case.** A laboratory that wants to use surface-enhanced Raman spectroscopy quantitatively asks whether a calibration built elsewhere survives its own bench. The European interlaboratory study this data comes from was run to answer that: 'to define a methodology to assess the reproducibility and trueness of a quantitative SERS method and to compare different methods'. The decision is whether to trust a transferred calibration or to build one in house.

**One row.** One spectrum of one prepared adenine solution, measured in one laboratory on one piece of substrate or, for the colloidal substrates, from one colloid batch.

**Predicted.** The adenine concentration of the solution as a fraction of its substrate's calibration range, which is the scale the study compares methods on; 1.0 is the top standard of that substrate's series and a few unknowns sit just above it.

**Known at prediction time.** The spectrum, the substrate and the laser. A laboratory knows both about its own bench, and on this scale neither bounds the answer: a predictor given the substrate alone scores R2 0.000 against the range-normalised target, where against the raw concentration it scored 0.355.

**What the test data stands for.** A prepared solution the model has not seen, measured on a bench it has calibrated on: whole laboratories are held out, and a held-out bench's own standards train while its unknowns are scored.

**Our changes to the source.** All four substrate cuts are read as one dataset, over the source's own table rather than the benchmark's per-substrate files, and the concentration is divided by its substrate's calibration range. Dropped: the solution's identity and the method string, which hand over or copy the answer; the batch and the replicate letter, which name the repeat; and the blank/calibration/test label, which the split reads instead.

> **Use case fit: approximate (a stand-in with a known gap).** Adenine in buffer is a model analyte, so nobody acts on the number itself; what is real is the transfer question the study was built to ask, and holding whole laboratories out puts it to the test. The task is the study's own situation: a new bench calibrates on the standards it was sent and is scored on the 1,175 blind unknowns, as the participants were.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/raman_adenine_interlaboratory.md`](../../../../curation/records/raman_adenine_interlaboratory.md)
- The original source: <https://doi.org/10.5281/zenodo.3572359>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/raman_adenine_interlaboratory/`. To get them:

```text
The study's own table is on Zenodo, "isSupplementTo" the paper, as one CSV of every spectrum with its
laboratory, substrate, laser, solution, batch and replicate.

mkdir -p local-data-warehouse/raman_adenine_interlaboratory/zenodo
cd local-data-warehouse/raman_adenine_interlaboratory/zenodo
curl -L -o ILSdata.csv "https://zenodo.org/api/records/3572359/files/ILSdata.csv/content"
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/raman_adenine_interlaboratory   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/raman_adenine_interlaboratory   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.3572359 |
| year | 2019 |
| domain | chemistry & material science |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | fornasaro2020sers |
| rows x columns | 3,512 x 539 |
| task.target | conc_in_range |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | grouped_non_iid |
| task.group_on | ['labcode', 'sample'] |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSEP |
| reference | https://doi.org/10.1021/acs.analchem.9b05658 |
| definition | The study's own criterion: the root mean square error of prediction, which it names as the single acceptability criterion of a SERS method, with the standard error of prediction and the bias as the precision and trueness beside it (Comparison among Methods, Table 1). Table 3 reports all three normalised by each method's calibration range, so that methods covering different ranges compare; the non-normalised values are in the supporting information. What ships is that normalised scale: the target is the concentration as a fraction of its substrate's calibration range, so a plain root mean squared error on it is the study's own criterion (the curator's decision on review issue 5). |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime, spectrum `raman_spectrum`</summary>

- categorical (4): `labcode`, `sample`, `substrate`, `laser`
- string (0): none
- datetime (0): none
- special feature `raman_spectrum`: spectrum, a group of 534 columns (raman, raw, cm-1 400 to 1999); numbers a model can read; recommended encoding spectrum-as-is-r1; columns `raman_400` to `raman_1999`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{fornasaro2020sers,
  title={Surface Enhanced {Raman} Spectroscopy for Quantitative Analysis: Results of a Large-Scale
         European Multi-Instrument Interlaboratory Study},
  author={Fornasaro, Stefano and Alsamad, Fatima and Baia, Monica and others},
  journal={Analytical Chemistry},
  year={2020},
  doi={10.1021/acs.analchem.9b05658}
}
```

</details>

## Sample rows

The first 5 of 3,512 rows of the final frame (random rows: the frame is shuffled); 12 of 539 columns, the target first. Cells are cut at 40 characters.

| conc_in_range | labcode | substrate | laser | sample | raman_400 | raman_403 | raman_406 | raman_409 | raman_412 | raman_415 | raman_418 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | P11 | sAu | 785 | C0 | 74475 | 73320 | 72527 | 72134 | 71776 | 70612 | 69214 |
| 0.104444 | P06 | sAu | 785 | X1 | 996 | 995 | 994 | 992 | 991 | 989 | 988 |
| 0.666667 | P04 | sAu | 785 | C6 | 25952 | 25891 | 25798 | 25646 | 25518 | 25272 | 25105 |
| 0.311111 | P13 | sAg | 785 | X2 | 8503 | 8485 | 8463 | 8440 | 8425 | 8413 | 8399 |
| 0.311111 | P16 | sAu | 785 | X2 | 10925 | 10854 | 10767 | 10672 | 10617 | 10529 | 10481 |

## Curation notes

We start with `ILSdata.csv` from Zenodo 10.5281/zenodo.3572359: all 3,516 spectra of the European
interlaboratory SERS study, 534 bands from 400 to 1,999 cm-1, with the laboratory, substrate, laser,
solution, type, concentration, batch and replicate of each.

- Prediction point: a laboratory has measured a prepared adenine solution on its own bench and does not
  know the concentration. Known are the spectrum and the laboratory's own settings. The answer is the
  concentration.
- Which copy is the data (PROV-8). The benchmark publishes this study as four files, one per substrate
  (225, 630, 810 and 1,851 spectra, 3,516 together), and each carries only the concentration: the
  laboratory, the batch and the solution are gone. The task the study asks cannot be built from them. The
  source's own table carries all of it, so the definition reads Zenodo and the four files are not used.
- The record's name is historical. It was screened as the smallest of the four substrate cuts, and the
  record itself says the other three are aliases of it; this definition is the one dataset over all four
  that the record proposes. The name no longer describes the data and a rename is an issue for the
  curator.
- The split holds out whole laboratories (15 of them, SPLIT-1) and gives each held-out bench what the
  study gave it: its own blanks and its own calibration standards, labelled, in the training side, and a
  score on its blind unknowns alone (the curator's decision on review issue 6). That is the study's own
  situation, where each laboratory calibrated on the kit it was sent before predicting its unknowns, and
  it is also the question the study asked, since the training side still holds every other bench. The
  price is that a laboratory is deliberately split across the two sides, which the grouped check reports
  and the definition accepts, and that 1,175 of the 3,512 rows are scored.
- Two columns are dropped because each would hand over the answer or copy another column. `sample` names
  the solution (C0 to C9, X1 to X5); each laboratory prepared its own from a centrally shipped kit to a
  centrally fixed level, so the concentration is a function of the substrate and the solution together, 0
  of 60 pairs ambiguous, and the solution alone explains 50.6% of the target's variance. `method` is the
  substrate and the laser joined with an `@`. A third, `type`, separates blanks and calibration standards
  from the blind unknowns; it is no input either, but the split reads it, so it leaves the frame last.
- What stays as an input beside the spectrum: the substrate and the laser, the two facts a laboratory
  holds about its own bench. On the range-normalised target they carry no bound on the answer (below).
  Out go the replicate letter and the batch: on the colloidal rows, where `replica` is empty, `batch` is
  the replicate letter under another name, so both name the repeat rather than a property of the
  measurement (the curator's decision on review issue 7).
- The spectrum ships as the study published it and is declared as one (`special_features`, CLEAN-26),
  state `raw`. Bands a laboratory's instrument did not cover are missing in the source's table, and they
  stay missing: 179 of the 3,512 shipped rows (5.1%) have a gap, all of them in two laboratories (P15 at
  16.70% of its bands, P07 at 3.74%), and 355 of the 534 bands are complete for every row. Cutting the axis
  to those 355 would make every row whole and is a modelling choice the rule leaves to the curator, so it
  is an issue rather than a step here.
- Four spectra are each in the table twice. Every pair shares the laboratory, the substrate, the laser
  and the solution and differs only in the batch (P09, twice) or the replicate letter (P15, P18), so one
  measurement was filed under two labels rather than measured twice; the same spectrum cannot belong to
  two substrate batches. The copy is dropped and the first row kept (LEAK-19), which leaves 3,512. Both
  rows of every pair sit in one laboratory, so no split could have separated them.
- 3,512 spectra over 15 laboratories, 43 distinct concentrations from 0 to 9 micromoles per litre, 234 of
  them blanks. The unit is in the study's supporting information, not in its main text. What ships is not
  that scale: the target is the concentration divided by its substrate's calibration range, the top
  standard of that substrate's own series (cAu 0.9, cAg 1.8, sAu 4.5, sAg 9.0 micromoles per litre), so
  it runs 0 to 1.011 and a plain root mean squared error on it is the study's own reported criterion (the
  curator's decision on review issue 5). Five unknowns per substrate were prepared off the standards'
  grid and one of them sits just above the top standard, which is where the 1.011 comes from.
- The Zenodo record holds a second file, `Dataset.zip`, with the same 3,516 spectra on each instrument's
  own axis (median step 1.08 cm-1, out to 400-4,000 cm-1). The CSV is read instead because it is the
  study's own common grid over the region its protocol prescribes, faithful to 0.1-2% against an
  interpolation of the native axis (CLEAN-26 asks for the source's own common grid).
- The study rejected four of its 39 calibration curves on a system-suitability check, "because of very low
  quality of the linear fit (r2 lower than 0.6, p value for the F test higher than 0.01)": cAg@532,
  cAg@785 and cAu@785 from P14 and sAu@785 from P06. Three of them are in this table, 225 rows. Their
  spectra stay: what the study rejected was the fitted calibration, not the measurements, and its own
  count of analysed spectra still holds all 3,516 (CLEAN-11). The two cuts it rejected as data, P10's
  cAg@532 and cAu@785 for traces of parafilm, are already absent from the table.
- What is scored. Of the 3,512 rows, 2,103 are a laboratory's own calibration standards (C1 to C9) and
  234 are blanks, concentrations that bench prepared and therefore knows; 1,175 are the study's blind
  unknowns (X1 to X5), the only rows where the answer is unknown to the measuring laboratory. Those 1,175
  are what the task scores, and the other 2,337 train in every fold, their own laboratory's included. A
  test fold holds 320 to 450 scored rows and a training side 3,062 to 3,192.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): a held-out laboratory's rows are its whole
  designed series, 15 solutions in three batches, so a method that reads the other test rows can rank a
  spectrum inside its own block instead of reading a concentration. Measured against the best honest model
  (LightGBM on a Savitzky-Golay first derivative with a standard normal variate, RMSE 1.849): recovering
  the blocks from the shipped frame alone and ranking inside them reaches 1.658, better on 29 of 30
  splits, which is 0.086 of R2 against the 0.171 of R2 that separates an honest model from a predictor
  that knows only which block a row is in; scaling each block's columns over the training and test rows
  together reaches 1.704; averaging a prediction over the repeats of one solution reaches 1.724. The split
  cannot stop any of these; the protocol line in `splits_comment` does.
- The substrate and the laser are inputs, and the target's scale is why they can be. Each substrate was
  given its own concentration series, cAu to 0.90, cAg to 1.82, sAu to 4.50 and sAg to 9.00, four
  rescalings of one design, so against the raw concentration the pair bounds the answer before a band is
  read (LEAK-10): a predictor handed the substrate alone scores R2 0.355. Dividing the target by that very
  range removes the bound at its root, and the same predictor scores R2 0.000. What is left is what a
  laboratory really holds about its own bench (the curator's decision on review issue 5).
- What the task is worth, on the target and the scored population as they now stand (the decisions of
  2026-12-01). Untuned, on the 30 shipped splits, scored on the 1,175 blind unknowns: LightGBM R2 0.489
  (SD 0.121), a random forest 0.453, a linear model 0.292, the best single band 0.025, every family above
  the dummy on 100% of the splits and no probe flag. Holding a laboratory out costs 0.163 of R2 against a
  random split of the same rows (0.489 against 0.652), so the transfer is what the task measures. The
  representation ladder this technique registers, run with a ridge on the same splits: raw bands -0.379,
  a standard normal variate 0.369, that variate with a Savitzky-Golay first derivative 0.349. On this
  target the derivative adds nothing and no ridge rung reaches the untuned tree model, which is the
  opposite of what held on the pooled, un-normalised target. Per laboratory, scored against that
  laboratory's own mean rather than the global one, the ridge on raw bands reaches a median of 0.161 with
  10 of the 15 benches above zero, the best at 0.493 and the worst at -3.135.
- One probe number to disregard on this definition. The group probe's "learnability across groups" line
  (ridge -1.571, random forest -1.503, LightGBM -1.491, 5-nearest-neighbour -1.560) is an artifact of the
  warm start, not a measurement of it: the probe fills an out-of-fold prediction vector with zeros and
  then scores every row of the frame, and here 2,337 of the 3,512 rows are never in a test side, so they
  enter that score as a prediction of 0 against true values up to 1.011. Scored on the rows the task
  actually scores, the same ridge reaches -0.341 per fold and -0.297 pooled out of fold. The split gap
  the same probe reports is unaffected, since it compares like with like: 0.652 on a random split against
  0.489 grouped.
- Why the headline is lower than it was. On the raw concentration an honestly preprocessed model reached
  R2 0.601, and a predictor handed nothing but the substrate reached 0.355 of that, because the four
  substrates run to 0.9, 1.8, 4.5 and 9.0 micromoles per litre and the pooled variance is mostly between
  them. Dividing by the range removes that: the substrate alone is worth R2 -0.011 against the normalised
  target. What is left to explain is the concentration inside one working range, which is what the study
  compares methods on, so the smaller number is the harder and fairer one.
  Measured on the old target, per method inside the block: sAu@785 0.535, sAg@785 0.447, sAg@532 0.438,
  cAu@785 -0.346, cAg@785 -0.372, cAg@532 -1.653. The three colloidal methods, 853 of the 3,512 rows, are
  where this dataset is weak; the solid substrates carry it.
- Time basis: UnseenGroup: the use case is a laboratory that did not take part in building the model, which is a group the data does not contain, so whole laboratories are held out with all their spectra, batches and replicates. The concentration of a prepared solution does not change with time and no row carries a date; the three substrate batches are a bench property, not a calendar. The split cannot test a substrate or a laser the study did not cover, nor an unseen batch: the three colloid lots were made centrally and shipped to every laboratory, so each lot sits on both sides of every fold.

## Splits

Custom splits (`_make_splits`): 10 repeat(s) x 3 folds, 30 splits.

Ten repeats of three folds over the 15 laboratories, five of them in every test fold. A held-out
laboratory arrives as the study's participants did, with the kit of standards it was sent: its 234 blanks
and its calibration standards are in the training side with their labels, and the score is its blind
unknowns alone (the curator's decision on review issue 6). A test fold holds 320 to 450 scored rows, a
training side 3,062 to 3,192 rows, and 1,175 of the 3,512 rows are ever scored.

Why a laboratory is split across the sides, which the grouped check reports and the definition accepts:
a bench that starts cold is not the situation this study put anyone in, and scoring a model on standards
whose concentration the measuring bench prepared would score it on labels the actor already holds.
Nothing a model sees about a scored row was measured on that row: the standards are separate solutions.

Protocol (LEAK-9, an evaluation leak): each spectrum is predicted from the training rows and its own
features only. No feature or model step may use other test rows of the held-out laboratory, their block
structure, or statistics computed over them. A method that learns from the test block is called out and
not benchmarked.

10 repeat(s) x 3 fold(s) with seed 4267; train 3,062 to 3,192 rows, test 320 to 450 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 3147 | 365 |
| 0 | 1 | 3107 | 405 |
| 0 | 2 | 3107 | 405 |
| 1 | 0 | 3122 | 390 |
| 1 | 1 | 3092 | 420 |
| 1 | 2 | 3147 | 365 |
| 2 | 0 | 3137 | 375 |
| 2 | 1 | 3147 | 365 |
| 2 | 2 | 3077 | 435 |
| 3 | 0 | 3122 | 390 |
| 3 | 1 | 3102 | 410 |
| 3 | 2 | 3137 | 375 |
| 4 | 0 | 3102 | 410 |
| 4 | 1 | 3152 | 360 |
| 4 | 2 | 3107 | 405 |
| 5 | 0 | 3107 | 405 |
| 5 | 1 | 3122 | 390 |
| 5 | 2 | 3132 | 380 |
| 6 | 0 | 3137 | 375 |
| 6 | 1 | 3107 | 405 |
| 6 | 2 | 3117 | 395 |
| 7 | 0 | 3092 | 420 |
| 7 | 1 | 3162 | 350 |
| 7 | 2 | 3107 | 405 |
| 8 | 0 | 3087 | 425 |
| 8 | 1 | 3137 | 375 |
| 8 | 2 | 3137 | 375 |
| 9 | 0 | 3192 | 320 |
| 9 | 1 | 3062 | 450 |
| 9 | 2 | 3107 | 405 |

</details>

## Group structure

One group is one prepared solution at one laboratory: the 15 participants each prepared the same 15
solutions from the centrally shipped kit, so there are 225, and a group holds that solution's 6 to 21
measurements across the bench's substrates, lasers, batches and replicates. Holding whole solutions
out is what keeps a repeat of the very same prepared liquid off both sides, which is the leak the
study's design can produce; the laboratory alone is too coarse a key for that and says something the
split does not deliver.

The folds are drawn over the laboratories, five of the 15 per fold, and of a held-out laboratory's
groups only its five blind unknowns are scored: its blanks and calibration standards are groups of
their own and stay in the training side with their labels, as the study gave every participant a kit
to calibrate on. So what a model meets is a solution it has never seen, measured on a bench it has
calibrated on. Each spectrum is predicted on its own, as a laboratory reads one measurement at a
time.

| field | value |
|---|---|
| group column | `labcode`, `sample` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 225 |
| rows per group (min / median / max) | 6 / 15.0 / 21 |
| largest group | 0.6% of the rows |
| test groups per fold | 25 |
| groups of two or more rows with a single label | 42.7% |
| nearest neighbour in the same group | 27.8% of the rows (chance: 0.4%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.07) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_rows_never_tested`: The 2,337 rows that are never scored are exactly the blanks and the calibration standards, whose concentration the bench that measured them prepared and knows. They train in every fold, as a laboratory's own standards do, and scoring a model on them would score it on labels the actor already holds. The scored population is the study's 1,175 blind unknowns.
- `dataset_spectrum`: 179 of the 3,512 rows have a band their laboratory's instrument did not reach, all of them in two laboratories, and they stay missing because the spectrum ships as the study published it. The gap carries nothing on its own: a model given only the missing-value pattern scores -0.007.

## Data checks

### Feature summary

<details>
<summary>Show the table (539 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| labcode | category | 0 | 0 | 15 | P01, P04, P08, P18, P15, P09, P06, P16, P13, P14 |
| substrate | category | 0 | 0 | 4 | sAg, sAu, cAg, cAu |
| laser | category | 0 | 0 | 2 | 785, 532 |
| sample | category | 0 | 0 | 15 | X1, X2, C4, C8, X4, C1, C0, C9, C7, C3 |
| raman_1801 | float64 | 179 | 5.1 | 2956 | 975.0, 971.0, 964.0, 968.0, 980.0, 992.0, 976.0, 969.0, 989.0, 997.0 |
| raman_1804 | float64 | 179 | 5.1 | 2950 | 968.0, 974.0, 964.0, 992.0, 982.0, 987.0, 975.0, 972.0, 962.0, 970.0 |
| raman_1807 | float64 | 179 | 5.1 | 2987 | 968.0, 974.0, 982.0, 979.0, 1499.0, 976.0, 991.0, 971.0, 987.0, 986.0 |
| raman_1810 | float64 | 179 | 5.1 | 2961 | 974.0, 975.0, 1028.0, 970.0, 982.0, 968.0, 971.0, 1477.0, 1461.0, 977.0 |
| raman_1813 | float64 | 179 | 5.1 | 2927 | 975.0, 973.0, 982.0, 974.0, 987.0, 978.0, 1149.0, 964.0, 965.0, 985.0 |
| raman_1816 | float64 | 179 | 5.1 | 2922 | 973.0, 975.0, 967.0, 968.0, 981.0, 971.0, 977.0, 1203.0, 965.0, 991.0 |
| raman_1819 | float64 | 179 | 5.1 | 2970 | 973.0, 964.0, 974.0, 980.0, 968.0, 977.0, 960.0, 975.0, 970.0, 969.0 |
| raman_1822 | float64 | 179 | 5.1 | 2941 | 974.0, 970.0, 977.0, 990.0, 973.0, 967.0, 960.0, 978.0, 969.0, 2688.0 |
| raman_1825 | float64 | 179 | 5.1 | 2929 | 974.0, 977.0, 973.0, 1146.0, 1471.0, 990.0, 963.0, 967.0, 970.0, 960.0 |
| raman_1828 | float64 | 179 | 5.1 | 2938 | 978.0, 967.0, 966.0, 989.0, 961.0, 973.0, 958.0, 974.0, 976.0, 2424.0 |
| raman_1831 | float64 | 179 | 5.1 | 2944 | 974.0, 967.0, 976.0, 963.0, 989.0, 972.0, 966.0, 1177.0, 961.0, 6840.0 |
| raman_1834 | float64 | 179 | 5.1 | 2944 | 966.0, 973.0, 977.0, 974.0, 1492.0, 976.0, 972.0, 960.0, 970.0, 967.0 |
| raman_1837 | float64 | 179 | 5.1 | 2930 | 977.0, 966.0, 973.0, 988.0, 1551.0, 1175.0, 975.0, 984.0, 969.0, 968.0 |
| raman_1840 | float64 | 179 | 5.1 | 2939 | 977.0, 965.0, 973.0, 972.0, 966.0, 971.0, 6189.0, 968.0, 987.0, 983.0 |
| raman_1843 | float64 | 179 | 5.1 | 2961 | 973.0, 966.0, 972.0, 965.0, 968.0, 961.0, 983.0, 981.0, 960.0, 1525.0 |
| raman_1846 | float64 | 179 | 5.1 | 2935 | 972.0, 971.0, 1191.0, 973.0, 965.0, 967.0, 961.0, 981.0, 987.0, 5180.0 |
| raman_1849 | float64 | 179 | 5.1 | 2954 | 972.0, 975.0, 971.0, 997.0, 966.0, 962.0, 965.0, 973.0, 967.0, 2511.0 |
| raman_1852 | float64 | 179 | 5.1 | 2903 | 971.0, 973.0, 972.0, 968.0, 966.0, 987.0, 962.0, 1195.0, 961.0, 964.0 |
| raman_1855 | float64 | 179 | 5.1 | 2921 | 971.0, 972.0, 962.0, 964.0, 977.0, 961.0, 1434.0, 974.0, 967.0, 1501.0 |
| raman_1858 | float64 | 179 | 5.1 | 2942 | 971.0, 964.0, 967.0, 966.0, 975.0, 972.0, 962.0, 987.0, 973.0, 959.0 |
| raman_1861 | float64 | 179 | 5.1 | 2938 | 971.0, 972.0, 968.0, 973.0, 962.0, 967.0, 964.0, 966.0, 976.0, 987.0 |
| raman_1864 | float64 | 179 | 5.1 | 2925 | 965.0, 974.0, 967.0, 960.0, 968.0, 1187.0, 971.0, 970.0, 972.0, 973.0 |
| raman_1867 | float64 | 179 | 5.1 | 2922 | 967.0, 965.0, 985.0, 971.0, 973.0, 974.0, 969.0, 964.0, 960.0, 988.0 |
| raman_1870 | float64 | 179 | 5.1 | 2931 | 967.0, 971.0, 974.0, 973.0, 965.0, 961.0, 964.0, 969.0, 989.0, 978.0 |
| raman_1873 | float64 | 179 | 5.1 | 2944 | 961.0, 964.0, 965.0, 971.0, 973.0, 967.0, 989.0, 979.0, 975.0, 969.0 |
| raman_1876 | float64 | 179 | 5.1 | 2941 | 969.0, 961.0, 965.0, 981.0, 971.0, 967.0, 2534.0, 976.0, 962.0, 973.0 |
| raman_1879 | float64 | 179 | 5.1 | 2927 | 965.0, 967.0, 971.0, 970.0, 961.0, 976.0, 969.0, 1170.0, 974.0, 2471.0 |
| raman_1882 | float64 | 179 | 5.1 | 2940 | 971.0, 967.0, 969.0, 975.0, 964.0, 961.0, 5754.0, 970.0, 962.0, 974.0 |
| raman_1885 | float64 | 179 | 5.1 | 2920 | 970.0, 967.0, 975.0, 987.0, 973.0, 5399.0, 1306.0, 1426.0, 988.0, 969.0 |
| raman_1888 | float64 | 179 | 5.1 | 2946 | 970.0, 964.0, 977.0, 975.0, 973.0, 972.0, 1442.0, 965.0, 991.0, 961.0 |
| raman_1891 | float64 | 179 | 5.1 | 2911 | 970.0, 965.0, 987.0, 972.0, 975.0, 968.0, 981.0, 966.0, 1184.0, 1967.0 |
| raman_1894 | float64 | 179 | 5.1 | 2914 | 972.0, 965.0, 1020.0, 974.0, 966.0, 968.0, 997.0, 2653.0, 1088.0, 949.0 |
| raman_1897 | float64 | 179 | 5.1 | 2915 | 972.0, 966.0, 958.0, 965.0, 982.0, 997.0, 986.0, 980.0, 970.0, 964.0 |
| raman_1900 | float64 | 179 | 5.1 | 2942 | 970.0, 972.0, 966.0, 960.0, 976.0, 961.0, 964.0, 986.0, 974.0, 982.0 |
| raman_1903 | float64 | 179 | 5.1 | 2930 | 961.0, 960.0, 964.0, 966.0, 968.0, 972.0, 970.0, 967.0, 974.0, 982.0 |
| raman_1906 | float64 | 179 | 5.1 | 2940 | 964.0, 972.0, 961.0, 968.0, 986.0, 983.0, 970.0, 966.0, 975.0, 971.0 |
| raman_1909 | float64 | 179 | 5.1 | 2921 | 966.0, 964.0, 971.0, 975.0, 961.0, 967.0, 972.0, 970.0, 968.0, 977.0 |
| raman_1912 | float64 | 179 | 5.1 | 2930 | 971.0, 970.0, 964.0, 967.0, 976.0, 985.0, 987.0, 981.0, 968.0, 996.0 |
| raman_1915 | float64 | 179 | 5.1 | 2903 | 970.0, 971.0, 987.0, 963.0, 976.0, 980.0, 973.0, 2256.0, 985.0, 969.0 |
| raman_1918 | float64 | 179 | 5.1 | 2911 | 969.0, 970.0, 971.0, 980.0, 963.0, 984.0, 964.0, 987.0, 962.0, 957.0 |
| raman_1921 | float64 | 179 | 5.1 | 2905 | 971.0, 984.0, 969.0, 975.0, 963.0, 960.0, 972.0, 970.0, 962.0, 965.0 |
| raman_1924 | float64 | 179 | 5.1 | 2922 | 969.0, 971.0, 964.0, 1005.0, 986.0, 963.0, 960.0, 965.0, 962.0, 984.0 |
| raman_1927 | float64 | 179 | 5.1 | 2934 | 972.0, 971.0, 969.0, 965.0, 963.0, 976.0, 968.0, 960.0, 964.0, 984.0 |
| raman_1930 | float64 | 179 | 5.1 | 2934 | 963.0, 984.0, 965.0, 971.0, 972.0, 960.0, 966.0, 958.0, 969.0, 990.0 |
| raman_1933 | float64 | 179 | 5.1 | 2929 | 968.0, 972.0, 963.0, 965.0, 975.0, 969.0, 984.0, 979.0, 971.0, 961.0 |
| raman_1936 | float64 | 179 | 5.1 | 2920 | 984.0, 972.0, 963.0, 965.0, 968.0, 979.0, 1287.0, 967.0, 969.0, 954.0 |
| raman_1939 | float64 | 179 | 5.1 | 2916 | 967.0, 974.0, 969.0, 979.0, 963.0, 959.0, 968.0, 972.0, 1990.0, 980.0 |
| raman_1942 | float64 | 179 | 5.1 | 2906 | 969.0, 964.0, 972.0, 978.0, 1157.0, 967.0, 1996.0, 959.0, 989.0, 974.0 |
| raman_1945 | float64 | 179 | 5.1 | 2919 | 969.0, 963.0, 979.0, 971.0, 978.0, 974.0, 968.0, 973.0, 964.0, 967.0 |
| raman_1948 | float64 | 179 | 5.1 | 2917 | 969.0, 973.0, 967.0, 963.0, 959.0, 962.0, 979.0, 1465.0, 982.0, 966.0 |
| raman_1951 | float64 | 179 | 5.1 | 2906 | 968.0, 967.0, 969.0, 979.0, 1199.0, 963.0, 959.0, 973.0, 962.0, 972.0 |
| raman_1954 | float64 | 179 | 5.1 | 2905 | 969.0, 967.0, 968.0, 971.0, 993.0, 972.0, 983.0, 963.0, 973.0, 978.0 |
| raman_1957 | float64 | 179 | 5.1 | 2922 | 973.0, 967.0, 971.0, 963.0, 983.0, 969.0, 965.0, 959.0, 968.0, 976.0 |
| raman_1960 | float64 | 179 | 5.1 | 2911 | 969.0, 982.0, 961.0, 963.0, 958.0, 966.0, 959.0, 973.0, 968.0, 971.0 |
| raman_1963 | float64 | 179 | 5.1 | 2924 | 966.0, 962.0, 968.0, 969.0, 973.0, 972.0, 958.0, 982.0, 1392.0, 970.0 |
| raman_1966 | float64 | 179 | 5.1 | 2891 | 968.0, 970.0, 962.0, 2546.0, 973.0, 967.0, 958.0, 969.0, 960.0, 957.0 |

(479 more rows not shown)

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 6.66 | -0.007 | -0.254 | 0.101 | 0.047 | log1p | 2793.8 | 1.61619e+15 | exponential |

### Numeric features

<details>
<summary>Show the table (535 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| raman_400 | 3378 | 16595.3 | 21980.8 | 322 | 258465 |
| raman_403 | 3378 | 16515.8 | 21833.7 | 308 | 257810 |
| raman_406 | 3378 | 16439.1 | 21709.1 | 309 | 257521 |
| raman_409 | 3378 | 16366.7 | 21610.3 | 312 | 257626 |
| raman_412 | 3378 | 16311.9 | 21562.4 | 101 | 258135 |
| raman_415 | 3378 | 16250.7 | 21492.8 | 319 | 257968 |
| raman_418 | 3378 | 16176.5 | 21381.3 | 324 | 257088 |
| raman_421 | 3378 | 16104.3 | 21273.6 | 321 | 256575 |
| raman_424 | 3378 | 16033.8 | 21172 | 320 | 256535 |
| raman_427 | 3378 | 15972.8 | 21083.5 | 317 | 256530 |
| raman_430 | 3378 | 15918 | 21004.7 | 317 | 256532 |
| raman_433 | 3378 | 15864.9 | 20931.7 | 324 | 256455 |
| raman_436 | 3378 | 15807.8 | 20849.2 | 313 | 256428 |
| raman_439 | 3378 | 15748.5 | 20757.2 | 307 | 256482 |
| raman_442 | 3378 | 15690.9 | 20660.5 | 311 | 256545 |
| raman_445 | 3378 | 15625.5 | 20547.4 | 316 | 256600 |
| raman_448 | 3378 | 15550.1 | 20420.8 | 311 | 256456 |
| raman_451 | 3378 | 15472.1 | 20294.9 | 305 | 256458 |
| raman_454 | 3378 | 15393.5 | 20174 | 309 | 256618 |
| raman_457 | 3378 | 15329.5 | 20077.5 | 317 | 256623 |
| raman_460 | 3378 | 15277.4 | 19994.5 | 322 | 256332 |
| raman_463 | 3378 | 15226.3 | 19914.9 | 325 | 256184 |
| raman_466 | 3378 | 15180.1 | 19853.2 | 331 | 256044 |
| raman_469 | 3378 | 15140.6 | 19806.4 | 333 | 255775 |
| raman_472 | 3378 | 15102.6 | 19757.1 | 330 | 255455 |
| raman_475 | 3378 | 15058.7 | 19695.5 | 325 | 255183 |
| raman_478 | 3378 | 15020.5 | 19637.8 | 329 | 254811 |
| raman_481 | 3378 | 14989.3 | 19590.4 | 328 | 254374 |
| raman_484 | 3378 | 14953 | 19535.2 | 329 | 253739 |
| raman_487 | 3378 | 14901.6 | 19462.6 | 334 | 253275 |
| raman_490 | 3378 | 14857.7 | 19398 | 340 | 252797 |
| raman_493 | 3378 | 14825.5 | 19343.1 | 342 | 252427 |
| raman_496 | 3378 | 14788.4 | 19286.8 | 343 | 251920 |
| raman_499 | 3378 | 14758.2 | 19238.2 | 346 | 251661 |
| raman_502 | 3378 | 14742.2 | 19190.1 | 352 | 251168 |
| raman_505 | 3378 | 14732.8 | 19145.4 | 362 | 250044 |
| raman_508 | 3378 | 14733.2 | 19125.3 | 356 | 249646 |
| raman_511 | 3378 | 14749.9 | 19115.4 | 368 | 250201 |
| raman_514 | 3378 | 14811.3 | 19088.7 | 455 | 250260 |
| raman_517 | 3512 | 14757 | 18758.9 | 582 | 250047 |
| raman_520 | 3512 | 14841.5 | 18791.4 | 656 | 250095 |
| raman_523 | 3512 | 14784.7 | 18792.7 | 624 | 250001 |
| raman_526 | 3512 | 14670.8 | 18775.3 | 506 | 250047 |
| raman_529 | 3512 | 14633.1 | 18798.9 | 386 | 250441 |
| raman_532 | 3512 | 14670.1 | 18845.9 | 344 | 250450 |
| raman_535 | 3512 | 14738.7 | 18919.3 | 347 | 250416 |
| raman_538 | 3512 | 14805.6 | 19014.1 | 340 | 250531 |
| raman_541 | 3512 | 14854.7 | 19120.6 | 335 | 250804 |
| raman_544 | 3512 | 14894.6 | 19236.1 | 329 | 251139 |
| raman_547 | 3512 | 14968.1 | 19408.8 | 322 | 251289 |
| raman_550 | 3512 | 15126.1 | 19729.3 | 317 | 251669 |
| raman_553 | 3512 | 15341.6 | 20195.8 | 320 | 251804 |
| raman_556 | 3512 | 15515.3 | 20617.2 | 321 | 251669 |
| raman_559 | 3512 | 15569.2 | 20763.7 | 316 | 251687 |
| raman_562 | 3512 | 15493.2 | 20599.5 | 310 | 251462 |
| raman_565 | 3512 | 15326 | 20250 | 302 | 251022 |
| raman_568 | 3512 | 15115.9 | 19848.9 | 299 | 250855 |
| raman_571 | 3512 | 14891.5 | 19455.4 | 299 | 250476 |
| raman_574 | 3512 | 14686.5 | 19110.8 | 302 | 249857 |
| raman_577 | 3512 | 14530.6 | 18860.1 | 300 | 249658 |

(475 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (16 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| labcode | 1 | P01 | 315 | 8.97 |
| labcode | 2 | P04 | 315 | 8.97 |
| labcode | 3 | P08 | 315 | 8.97 |
| labcode | 4 | P18 | 314 | 8.94 |
| labcode | 5 | P15 | 269 | 7.66 |
| laser | 1 | 785 | 2202 | 62.7 |
| laser | 2 | 532 | 1310 | 37.3 |
| sample | 1 | X1 | 237 | 6.75 |
| sample | 2 | X2 | 237 | 6.75 |
| sample | 3 | C4 | 235 | 6.69 |
| sample | 4 | C8 | 235 | 6.69 |
| sample | 5 | X4 | 235 | 6.69 |
| substrate | 1 | sAg | 1849 | 52.65 |
| substrate | 2 | sAu | 810 | 23.06 |
| substrate | 3 | cAg | 629 | 17.91 |
| substrate | 4 | cAu | 224 | 6.38 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a231f4-cef3-7e3a-8328-f96ec752e0c4 |
| checksum | v2:ca37af9a8fa89870230c17d2b566f8b332143c424f2a493b611bdff8a115bd70 |
| built_at | 2026-12-01T14:14:18+00:00 |
| path | raman_adenine_interlaboratory/01a231f4-cef3-7e3a-8328-f96ec752e0c4 |
| data_foundry_version | 0.0.5 |
| git_sha | 512f8b6c563c9d7a652eefdf0db67e8d7e6b95fe-dirty |
| libraries | {'python': '3.13.15', 'pandas': '2.3.3', 'numpy': '2.5.5', 'pyarrow': '24.0.0', 'scikit-learn': '1.7.2', 'polars': '2.2.0'} |
| stale | yes: the definition now gives checksum `v2:0b893ff6b8aceb61c12326adb179035be6fe57df8571a48c61dd88b52b4a04ac` |
