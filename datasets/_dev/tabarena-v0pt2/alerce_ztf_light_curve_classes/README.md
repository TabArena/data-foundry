---
report_format: data-foundry-report-v2
unique_name: alerce_ztf_light_curve_classes
container_format: 2
checksum: v2:fe974c106d21dd9602a226e3bf4da0cb5c2fec691f197b5b6a87fb7699b63606
build: null
build_stale: false
raw_files:
  labeled_set_lc_classifier_SanchezSaez_2020.csv: 580a704dc61cd000df77ff19c2d1661be30014a0fee3f29d3b057d3ef9cb99e8
  features_for_lc_classifier_20200609.csv: 431808661f3f54faf41287defac441f3df02caa8856a70eaf000af9652d90718
data:
  n_rows: 123496
  n_features: 152
  dtypes:
    category: 2
    float64: 152
  n_test_dataset_rows: null
task:
  target: classALeRCE
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: classALeRCE
  time_on: null
  group_on: sky_object
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 117590
    test_groups_per_fold:
      min: 39195
      max: 39199
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: "Almost every group is a single id, so the split is a random draw of sources;\
    \ under a random split of ids\n9.5% of the objects would have their star's other\
    \ id in training, with the same class in 99.95% of the pairs.\nThe source's random\
    \ split of ids scores about 0.002 lower, from the twins (log loss 0.2099 against\
    \ 0.2116\ngrouped; LightGBM, 3 folds x 3 repeats).\n\n- Protocol: each test id\
    \ is predicted from the training rows and its own features; no model step reads\
    \ a\n  star's other test ids (`sky_object`, or `gal_l` and `gal_b`, which agree\
    \ to about 1e-4 degrees within a\n  star), as the broker scores each id alone\
    \ (no transductive learning). Averaging the predicted\n  probabilities of a star's\
    \ test ids would lower the log loss by 0.0062 (0.0054 to 0.0072 over the 9\n \
    \ splits; 0.278 to 0.212 on the 11,686 ids of stars with two or more ids; LightGBM,\
    \ 3 folds x 3 repeats);\n  star-level features carry none of it (0.0003). The\
    \ unlabelled stream has same-star pairs as often as the\n  labelled set (9.0%\
    \ of its ids against 9.5%); a stream id whose star is in the labelled set is 0.28%\
    \ of the\n  stream, so the grouped split keeps seen stars out of test, as deployment\
    \ does.\n- Young stellar objects cluster in star-forming regions: 656 of the 657\
    \ whose nearest labelled id of another\n  star lies within 1 arcminute share its\
    \ class. They help a test object under fill-in as they help an\n  unlabelled one\
    \ in the same region; a split by sky tile raises the YSO log loss from 0.52 to\
    \ 0.91."
  n_train:
    min: 82273
    max: 82370
  n_test:
    min: 41126
    max: 41223
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - groups_not_clustered
  accepted:
    task_group_labels_mismatch: 'Each ZTF id was cross-matched with the catalogues
      on its own, so the labels are per id: 3 of the 5,780 groups of two or more ids
      carry two classes (2 eclipsing binary against RR Lyrae, 1 AGN against blazar),
      real disagreements between catalogue entries, not one label per star by construction.'
decisions: []
---

# alerce_ztf_light_curve_classes

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `classALeRCE`, scored with `log_loss` on grouped splits by `sky_object`. 123,496 rows and 152 features. Source: Other (2020).

Not built yet. The current definition gives checksum `v2:fe974c106d21dd9602a226e3bf4da0cb5c2fec691f197b5b6a87fb7699b63606`.

## In brief

**Question.** Which of 15 classes of variable or transient source is a ZTF object, judging from its light-curve features?

**Use case.** The ALeRCE alert broker classifies every Zwicky Transient Facility source with at least six detections and updates the classes daily; astronomers select samples of variable stars, AGN and quasars from the class probabilities.

**One row.** One ZTF object of the broker's labelled set: a source whose class came from a cross-match with an external catalogue (123,496 objects, light curves up to 9 June 2020).

**Predicted.** The catalogue class: four supernova types, quasar, AGN, blazar, young stellar object, cataclysmic variable or nova, long-period variable, eclipsing binary, delta Scuti, RR Lyrae, Cepheid or other periodic.

**Known at prediction time.** The paper's 152 features: variability, period and supernova-model fits of the g and r light curves, non-detection statistics, ZTF and AllWISE colours, galactic coordinates, a star-galaxy score and the alerts' real-bogus score.

**What the test data stands for.** Sources the catalogues did not label, among those the survey observed in the same period; the ZTF ids of one star (overlapping fields) stay on one side.

**Our changes to the source.** We group the ids of one star, 1.5 arcseconds apart, so a star is never on both sides, and set the feature code's -999 placeholders and the star-galaxy score's 0.5 'not in the catalogue' code to missing.

> **Use case fit: approximate (a stand-in with a known gap).** These are the broker's own labels, features and model, but the labelled sources have longer light curves than the ones it classifies (median 25 g detections against 13; with at most 13, log loss 0.33 against 0.17) and another class mix (other periodic 1% against 32%). Sky position is not the gap (the galactic plane scores better), and the supernovae are scored on full light curves.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/alerce_ztf_light_curve_classes.md`](../../../../curation/records/alerce_ztf_light_curve_classes.md)
- The original source: <https://doi.org/10.5281/zenodo.4279623>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/alerce_ztf_light_curve_classes/`. To get them:

```text
We download the Zenodo record of the paper (one tar.gz of 1.12 GB, md5 f0c8c47fb530613718a3cf0c4678a3e4) and
unpack it. The definition reads the labelled set and the features file; it writes the features of the
labelled objects to `labelled_features.parquet` once (`_prepare_raw_files`).

mkdir -p local-data-warehouse/alerce_ztf_light_curve_classes && cd local-data-warehouse/alerce_ztf_light_curve_classes && wget -O files_for_lc_classifier_SanchezSaez2020.tar.gz "https://zenodo.org/api/records/4279623/files/files_for_lc_classifier_SanchezSaez2020.tar.gz/content" && tar xzf files_for_lc_classifier_SanchezSaez2020.tar.gz
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `labeled_set_lc_classifier_SanchezSaez_2020.csv` | Other publication | 10,248,754 |  | `580a704dc61cd000` |
| `features_for_lc_classifier_20200609.csv` | Other publication | 2,296,693,540 |  | `431808661f3f54fa` |

On first use, `_prepare_raw_files` writes `labelled_features.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/alerce_ztf_light_curve_classes   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/alerce_ztf_light_curve_classes   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.4279623 |
| year | 2020 |
| domain | physics & astronomy |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, RetrospectiveFillIn |
| reference | sanchezsaez2021alert |
| rows x columns | 123,496 x 154 |
| task.target | classALeRCE |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | classALeRCE |
| task.group_on | sky_object |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | Sanchez-Saez et al. (2021) report macro-averaged precision, recall and F1 side by side at both levels (abstract: macro precision 0.57 and recall 0.76 at the bottom level) and tune the random forests' hyper-parameters by macro recall in a 5-fold cross-validation. That tuning criterion is not taken: astronomers build samples by thresholding the class probabilities per query, so the probabilities are the output used (MET-8); the superluminous supernovae have 4 to 12 rows per test fold, so their recall moves in steps of 0.08 to 0.25 (MET-6). A class-balanced log loss, the probability score nearest that criterion, ranks nine models differently from log loss (Kendall tau 0.44, one repeat) but does not resolve them: on the 9 shipped splits log loss ranks six models (three LightGBM variants, logistic regression with and without class weights, a balanced random forest) the same on every split, while the class-balanced score flips 9 of their 15 pairs between splits (split-to-split Kendall tau 0.58, lowest 0.20), driven by the superluminous supernovae (per-class loss 2 to 11), and it rewards a model trained on a uniform class prior (class-weighted logistic regression is 6th of 6 on log loss and 2nd on the balanced score) (MET-4). Log loss weights the catalogues' class mix; re-weighted to the broker's predicted mix of the unlabelled sources, a fact of the selection rather than class balance, LightGBM scores 1.125 against 0.209. It is not carried by the large classes: eclipsing binaries, RR Lyrae and quasars, 78% of the rows, carry 39% of it; other periodic, blazars and AGN, 6% of the rows, 38%. So log loss (MET-4, MET-5, MET-6, MET-8). |

<details>
<summary>Feature types: 2 categorical, 0 string, 0 datetime</summary>

- categorical (2): `sky_object`, `classALeRCE`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{sanchezsaez2021alert,
  title={Alert Classification for the {ALeRCE} Broker System: The Light Curve Classifier},
  author={S{\'a}nchez-S{\'a}ez, P. and Reyes, I. and Valenzuela, C. and F{\"o}rster, F. and Eyheramendy, S. and Elorrieta, F. and Bauer, F. E. and Cabrera-Vives, G. and Est{\'e}vez, P. A. and Catelan, M. and others},
  journal={The Astronomical Journal},
  volume={161},
  number={3},
  pages={141},
  year={2021},
  doi={10.3847/1538-3881/abd5c1}
}
```

</details>

## Sample rows

The first 5 of 123,496 rows of the final frame (random rows: the frame is shuffled); 12 of 154 columns, the target first. Cells are cut at 40 characters.

| classALeRCE | Amplitude_1 | Amplitude_2 | AndersonDarling_1 | AndersonDarling_2 | Autocor_length_1 | Autocor_length_2 | Beyond1Std_1 | Beyond1Std_2 | Con_1 | Con_2 | Eta_e_1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RRL | 0.262504 | 0.198465 | 1 | 1 | 1 | 1 | 0.53125 | 0.277778 | 0 | 0 | 0.814688 |
| LPV | 0.249844 | 0.19746 | 0.999972 | 0.936166 | 2 | 2 | 0.142857 | 0.444444 | 0 | 0 | 0.0175029 |
| QSO | 0.133597 | nan | 0.993441 | nan | 1 | nan | 0.285714 | nan | 0 | nan | 0.442792 |
| YSO | nan | 0.36517 | nan | 0.598433 | nan | 1 | nan | 0.333333 | nan | 0 | nan |
| RRL | 0.743234 | 0.499269 | 0.925746 | 0.828768 | 1 | 1 | 0.285714 | 0.363636 | 0 | 0 | 0.858186 |

## Curation notes

We start with `labeled_set_lc_classifier_SanchezSaez_2020.csv` (123,496 objects, the labelled set of the
paper's Sec. 2.2) joined on `oid` to `features_for_lc_classifier_20200609.csv` from the Zenodo record of
Sanchez-Saez et al. (2021).

- Prediction point: a ZTF source with at least six detections in g or r, its light curve up to 9 June 2020,
  not yet labelled by any catalogue; the broker assigns it a class. The features are computed from the
  light curve and the alerts at that date; the label comes from an external catalogue (CRTS, LINEAR,
  ASAS-SN, Gaia DR2, MILLIQUAS, ROMABZCAT, Oh et al. 2015, SIMBAD, TNS, a CV list) and is never read by
  the feature code.
- Files: the features file holds 868,371 ZTF objects, the labelled ones among them (all 123,496 found, one
  row each). The third file, the classifier's probabilities for all 868,371 objects (the labelled ones
  included), is left out: it is the source model's output and carries no label.
- Features: the 152 the source's classifier uses (its training notebook drops 29 columns of the features
  file and the two `Mean` magnitudes, `SOURCE_UNUSED_COLUMNS`). Left out with them are the mean, minimum
  and first magnitudes (the paper leaves out the mean magnitude so the model does not learn the magnitude
  distribution of each class's catalogues; the notebook drops the minimum and first with it; the mean
  magnitude is not a column, but recoverable exactly as `Std / Meanvariance`, and tracked by `SPM_A`, as in
  the source's classifier), and the
  absolute MJD of the last non-detection, the number of detections and the light curve's time span, which
  the source drops as they depend on when ZTF found the source and on the date of the data cut. The
  counts and depths of the non-detections after the first detection (`n_non_det_after_fid` and kin) stay
  as in the source; they carry part of the same timing (Spearman 0.53 with the dropped `delta_mjd_fid`;
  dropping them costs 0.003 in log loss). `ra` and `dec` are dropped
  (the galactic coordinates `gal_l`, `gal_b` stay, as in the source); `source` and `id_source` name the
  catalogue that gave the label and are dropped.
- Missing values: the features file leaves a feature it could not compute empty (up to 39% of the objects
  per feature, 11 features never; one band is empty when the source has fewer than six detections there),
  and the source fills these with -999 only for its random forest; we keep them missing. The non-detection features use
  a limiting magnitude of -999 where none was recorded: 4 to 31 objects per column carry values near
  -1000 (or a median below -100 pulled down by one), set to missing (`NON_DETECTION_COLUMNS`); `sgscore1`
  is -999 for 3 objects, also set to missing. `sgscore1` is exactly 0.5 for 7,378 objects (6.0%, against
  0.12% in the band 0.49-0.51 around it): ZTF assigns 0.5 to a Pan-STARRS1 source that is not in the
  point-source catalogue (arXiv 2012.01544; bright variable stars often get it), not a
  50% star probability, so it is set to missing too; the missing flag keeps the information (long-period
  variables 38%, supernovae 22-31% apart from the superluminous ones (1 of 24), quasars and AGN under 2%).
- Same star, two ids: ZTF gives a star a separate object id in each overlapping field or read-out channel.
  6,034 pairs of labelled ids lie within 1.5 arcseconds (11,686 objects, 9.5%; 6,042 pairs within 5
  arcseconds, so the radius does not matter), 99.95% with the same class (3 pairs differ: 2 eclipsing
  binary against RR Lyrae, 1 AGN against blazar), and their galactic coordinates agree to about 1e-4
  degrees (median 0.2 arcseconds). `sky_object` groups them (connected components of the pairs), so a
  star is never on both sides of a split; both light curves stay, since the broker classifies each id. The
  other id in training helps a little: LightGBM's out-of-fold log loss is 0.2099 under a random split of
  ids against 0.2116 grouped by star (hessian floor 1, 3 folds x 3 repeats), and the 7,870 ids whose twin
  is in training under the random split score 0.253 against 0.272; the grouping keeps that out. Each test
  id is predicted from the training rows and its own features; no model step reads a star's other test ids
  (no transductive learning). That read would gain 0.0062 log loss (0.0054-0.0072 over the 9 splits; 0.278
  to 0.212 on the 11,686 ids of multi-id stars); the unlabelled stream holds same-star pairs as often as the
  labelled set (9.0% of its ids against 9.5%), and 0.28% of its ids lie next to a labelled id.
- Note: untuned LightGBM diverges on this task (log loss 3.0, accuracy 0.85 on one grouped fold): with 15
  classes, some tiny, its default minimum hessian per leaf (1e-3) lets leaves of nearly certain rows take
  extreme values. A floor of 1 (`min_sum_hessian_in_leaf=1`) gives 0.21 and accuracy 0.94, a learning rate
  of 0.03 with 500 trees 0.23. The probes run the default and read too low here; the experiments in these
  notes use the floor.
- Sky position: the galactic coordinates alone give a log loss of 1.21 against 1.73 for the class shares
  (quasars lie away from the galactic plane, the stars' catalogues cover their own parts of the sky); without
  them LightGBM scores 0.220 against 0.209. They are kept, as in the source.
- Class mix: the labelled set is the cross-matched catalogues' sources, not a draw of the 744,875 unlabelled
  sources of the same features file. It is not brighter (median r mean magnitude 16.6 against 16.2), but
  it lies away from the galactic plane (median |b| 30 against 7 degrees) and has longer light curves
  (median 25 g detections against 13); a classifier tells labelled from unlabelled sources apart at ROC
  AUC 0.95 on the 152 features (0.92 without the galactic coordinates). Its class shares (eclipsing
  binaries 31%, RR Lyrae 26%, quasars 21%, superluminous supernovae 24 objects) differ from the broker's
  predicted classes of the unlabelled sources (RR Lyrae 4%, quasars 3%, other periodic 32%, young stellar
  objects 11%). Light-curve length is the larger gap: on the labelled sources with at most 13 detections
  in each band (the stream's median), LightGBM scores log loss 0.33 against 0.17 on the rest, and delta
  Scuti recall falls to 0.08 against 0.73 (the period cannot be measured); the sources within 10 degrees of
  the galactic plane score better than the rest (0.147 against 0.222).
- The features are a vectorised light curve; the field's own classifier is a balanced random forest on
  them, still in production in the 2025 expansion of the classifier (arXiv 2503.19698, about 220,000
  labelled sources), and the paper's gradient boosting reached a higher macro F1 at the bottom level (0.71
  on one split against 0.61 for the balanced random forest on one split; 0.59 is its 20-split mean). No
  published comparison of a light-curve (sequence) model on this labelled set was found (searched
  2026-11-29). The nearest, by the ALeRCE team (ATAT, Cabrera-Vives et al. 2024, A&A 689, A289), puts a
  transformer on light curves plus tabular features at macro F1 82.9 against 79.4 for ALeRCE's balanced
  hierarchical random forest on 429 features, on the simulated ELAsTiCC set, not ZTF. Measured here: the
  alert light curves (detections up to 9 June 2020, from the ALeRCE API) of a class-stratified sample of
  15,462 labelled objects (every id of a class up to 1,500), 3 folds grouped by star x 2 seeds: LightGBM on
  the 152 features scores log loss 0.509 and balanced accuracy 0.742, a bidirectional GRU on the light curve
  0.795 / 0.625, a dilated 1D-CNN 0.907 / 0.570, and either network with the 152 features added 0.618-0.629
  / 0.669-0.675; the sequence models do better only on the rarest supernova classes (SNIbc, SLSN). The
  networks are untuned and see detections only (no non-detections, no AllWISE colours). Tabular models are
  competitive here, and beat the sequence models tested (SEL-12).
- Classes: the 15 of the paper's bottom level, as named there; the hierarchical top level (transient,
  stochastic, periodic) is another framing of the same labels and is not shipped.
- AGN and quasars: the paper's Appendix C.1 finds 2,420 labelled sources whose AGN or quasar class disagrees
  with SIMBAD (17% of the AGN, 6% of the quasars), from the catalogues' different cuts between the two.
  Confusion within the pair is 21.9% of the log loss (regularised LightGBM, one repeat); merging the two in
  scoring lowers nine models' log loss by 0.04 to 0.06 and changes no model's rank. The 15 classes stay, as
  in the source.
- Failed fits: the feature code's fits sometimes fail and leave extreme numbers: harmonic amplitudes up to
  2.2e13 mag (`Harmonics_mag_1_1` above 1e3 on 8.4% of the rows), `MHPS_ratio` up to 1e17, `GP_DRW_tau` up
  to 2.5e7 days. They are kept, as in the source's file and classifier; trees are unaffected, scaled or
  neural models need a clip.
- Time basis: RetrospectiveFillIn: the paper trains on the catalogue-labelled sources and classifies the 868,371 ZTF sources of the same period with features computed at the same data cut (9 June 2020; Sec. 5.3, the Zenodo classifications), so the test objects stand for unlabelled sources of that period, which are not later than the labelled ones (first-alert year 2020 for 1.2% of the unlabelled against 4.7% of the labelled). The daily-stream (forward) reading is not taken: every feature is read at the 9 June 2020 cut, so no row holds a source as of its first classification; forward against contemporaneous by the id's year scores 0.293 against 0.276 (2019) and 0.175 against 0.171 (2020), a partial reading on two years that mostly shifts the class mix. Not tested: sources ZTF finds later, with shorter light curves, and the unlabelled stream's class mix.

## Splits

Repeated 3-fold cross-validation keeping each group of `sky_object` whole (shuffled group k-fold, a new draw per repeat), stratified on `classALeRCE`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 123,496 rows (SPLIT-33).

Almost every group is a single id, so the split is a random draw of sources; under a random split of ids
9.5% of the objects would have their star's other id in training, with the same class in 99.95% of the pairs.
The source's random split of ids scores about 0.002 lower, from the twins (log loss 0.2099 against 0.2116
grouped; LightGBM, 3 folds x 3 repeats).

- Protocol: each test id is predicted from the training rows and its own features; no model step reads a
  star's other test ids (`sky_object`, or `gal_l` and `gal_b`, which agree to about 1e-4 degrees within a
  star), as the broker scores each id alone (no transductive learning). Averaging the predicted
  probabilities of a star's test ids would lower the log loss by 0.0062 (0.0054 to 0.0072 over the 9
  splits; 0.278 to 0.212 on the 11,686 ids of stars with two or more ids; LightGBM, 3 folds x 3 repeats);
  star-level features carry none of it (0.0003). The unlabelled stream has same-star pairs as often as the
  labelled set (9.0% of its ids against 9.5%); a stream id whose star is in the labelled set is 0.28% of the
  stream, so the grouped split keeps seen stars out of test, as deployment does.
- Young stellar objects cluster in star-forming regions: 656 of the 657 whose nearest labelled id of another
  star lies within 1 arcminute share its class. They help a test object under fill-in as they help an
  unlabelled one in the same region; a split by sky tile raises the YSO log loss from 0.52 to 0.91.

3 repeat(s) x 3 fold(s) with seed 4267; train 82,273 to 82,370 rows, test 41,126 to 41,223 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 82352 | 41144 |
| 0 | 1 | 82367 | 41129 |
| 0 | 2 | 82273 | 41223 |
| 1 | 0 | 82306 | 41190 |
| 1 | 1 | 82370 | 41126 |
| 1 | 2 | 82316 | 41180 |
| 2 | 0 | 82330 | 41166 |
| 2 | 1 | 82294 | 41202 |
| 2 | 2 | 82368 | 41128 |

## Group structure

One group is one star or galaxy on the sky: the ZTF object ids within 1.5 arcseconds of each other (connected components of such pairs), which ZTF issues separately in each overlapping field or read-out channel: 117,590 groups, 111,810 of one id and 5,780 of two to four ids (11,686 rows), 3 of them with two classes. The use case meets sources the catalogues did not label, so a test source's other light curve is never in training. One prediction reads one id, as the broker does: it scores each id from that id's own light curve, so a star's other test ids are no context. Sanchez-Saez et al. (2021, Sec. 4) split the ids at random (80/20, stratified), so our split is stricter.

| field | value |
|---|---|
| group column | `sky_object` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 117,590 |
| rows per group (min / median / max) | 1 / 1.0 / 4 |
| largest group | 0.0% of the rows |
| test groups per fold | 39,195 to 39,199 |
| groups of two or more rows with a single label | 99.9% |
| nearest neighbour in the same group | 0.0% of the rows (chance: 0.0%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.95) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `groups_not_clustered`: Rows are no closer to their own group than chance (0.0% of nearest neighbours vs 0.0%), and the group explains no more of the label than shuffled groups (1.00 vs 0.95). (hint: The grouping may not be needed: compare IID and grouped scores with `data-foundry probe group`.)

Accepted on purpose:

- `task_group_labels_mismatch`: Each ZTF id was cross-matched with the catalogues on its own, so the labels are per id: 3 of the 5,780 groups of two or more ids carry two classes (2 eclipsing binary against RR Lyrae, 1 AGN against blazar), real disagreements between catalogue entries, not one label per star by construction.

## Data checks

### Feature summary

<details>
<summary>Show the table (154 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| classALeRCE | category | 0 | 0 | 15 | E, RRL, QSO, LPV, AGN, YSO, SNIa, Blazar, Periodic-Other, CV/Nova |
| sky_object | category | 0 | 0 | 117590 | star_045410, star_047925, star_045679, star_005147, star_005452, star_076649, s… |
| dmag_first_det_fid_1 | float64 | 48380 | 39.18 | 75111 | 6.0423, 0.4358, 0.3151, 7.658, -1.038, 6.4871, -2.095, 3.7064, 0.8154, 4.518 |
| last_diffmaglim_before_fid_1 | float64 | 48380 | 39.18 | 26316 | 19.5818, 20.9141, 20.2912, 19.7959, 19.588, 20.9008, 20.8967, 19.523, 20.7371, … |
| dmag_non_det_fid_1 | float64 | 48362 | 39.16 | 75134 | 4.3317, 1.7501, 5.936, 1.7279, 5.4111, 2.444, 3.9402, 7.3462, 0.8804, 3.1845 |
| max_diffmaglim_before_fid_1 | float64 | 48357 | 39.16 | 20173 | 20.7099, 20.016, 20.9228, 20.9141, 20.8897, 20.8967, 20.9283, 20.8243, 20.8338,… |
| median_diffmaglim_before_fid_1 | float64 | 48362 | 39.16 | 34821 | 19.7959, 20.5865, 20.2473, 19.588, 20.3355, 19.7178, 18.5193, 20.5032, 20.2715,… |
| dmag_first_det_fid_2 | float64 | 38551 | 31.22 | 84938 | 4.5644, 7.3971, 4.1256, 5.5359, 3.6379, 5.0374, 0.4332, -1.6026, 4.5782, 1.6017 |
| last_diffmaglim_before_fid_2 | float64 | 38551 | 31.22 | 25183 | 19.034, 20.5201, 19.7012, 19.9957, 19.7321, 20.3235, 20.4629, 17.3663, 20.6133,… |
| dmag_non_det_fid_2 | float64 | 38537 | 31.21 | 84959 | 5.6325, 6.7016, 0.5859, 3.7952, 0.8662, 4.1778, 5.3082, 6.4606, 6.8113, 2.3214 |
| median_diffmaglim_before_fid_2 | float64 | 38537 | 31.21 | 33308 | 19.034, 20.2421, 20.355, 19.8666, 19.8758, 17.3663, 19.6708, 20.284, 19.7321, 2… |
| max_diffmaglim_before_fid_2 | float64 | 38524 | 31.19 | 18904 | 20.5702, 20.5538, 20.5069, 20.5902, 20.5817, 20.1783, 20.6473, 20.5777, 20.7656… |
| MHPS_high_2 | float64 | 32031 | 25.94 | 91465 | 0.001, 0.0, 45.5632, 0.0366, 0.0066, 0.0003, 0.0001, 0.0, 0.0436, 0.0015 |
| MHPS_ratio_2 | float64 | 32031 | 25.94 | 91465 | 10.5914, 179.9233, 1.2089, 0.1953, 18.6311, 13.9421, 15.6917, 125.0716, 21.6955… |
| r-W3 | float64 | 27797 | 22.51 | 95699 | 2.51, 7.7565, 11.3886, 4.7226, 4.146, 2.0944, 2.2887, 7.2539, 7.8613, 3.2561 |
| r-W2 | float64 | 27694 | 22.43 | 95802 | 1.198, 6.5935, 9.6176, 0.8266, 1.214, 1.5554, 1.8087, 6.6049, 5.1263, 2.1841 |
| SPM_chi_2 | float64 | 24776 | 20.06 | 98720 | 13.2597, 1660.2733, 1.3622, 103.0114, 32.0627, 129.5562, 376.0582, 4939.7912, 0… |
| delta_period_2 | float64 | 20773 | 16.82 | 88100 | 0.0, 0.0002, 0.0002, 0.0002, 0.0002, 0.0001, 0.0002, 0.0002, 0.0001, 0.0001 |
| MHPS_low_2 | float64 | 20271 | 16.41 | 103225 | 0.0106, 0.0001, 55.0798, 0.0071, 0.123, 0.0039, 0.0011, 0.0001, 0.9456, 0.0081 |
| Amplitude_2 | float64 | 20195 | 16.35 | 103301 | 0.1985, 0.1975, 0.3652, 0.4993, 0.3173, 0.3102, 0.3213, 1.014, 0.0461, 0.1901 |
| AndersonDarling_2 | float64 | 20195 | 16.35 | 83521 | 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0 |
| Autocor_length_2 | float64 | 20195 | 16.35 | 66 | 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0 |
| Beyond1Std_2 | float64 | 20195 | 16.35 | 3908 | 0.3333, 0.25, 0.5, 0.2857, 0.375, 0.4, 0.4286, 0.1667, 0.3, 0.3636 |
| Con_2 | float64 | 20195 | 16.35 | 1127 | 0.0, 0.0357, 0.0312, 0.0278, 0.0286, 0.0345, 0.0323, 0.0204, 0.0263, 0.0294 |
| Eta_e_2 | float64 | 20195 | 16.35 | 103301 | 0.8783, 0.0565, 1.3599, 4.655, 3.4278, 1.7227, 0.6147, 0.0019, 1.1071, 0.0148 |
| ExcessVar_2 | float64 | 20195 | 16.35 | 103301 | 0.0001, 0.0001, -0.0001, 0.0004, 0.0001, 0.0002, 0.0002, 0.0013, 0.0, 0.0001 |
| GP_DRW_sigma_2 | float64 | 20195 | 16.35 | 103202 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| GP_DRW_tau_2 | float64 | 20195 | 16.35 | 103274 | 1.0, 1.0, 1.0, 1.0, 1.4019, 12.136, 2.938, 178.5678, 1.6202, 0.436 |
| Gskew_2 | float64 | 20195 | 16.35 | 103301 | -0.3094, -0.2269, 0.01, 0.1007, -0.3134, -0.3026, 0.0022, -0.3906, -0.0388, 0.3… |
| IAR_phi_2 | float64 | 20195 | 16.35 | 95322 | 1.0, 0.0, 0.2361, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| LinearTrend_2 | float64 | 20195 | 16.35 | 103301 | 0.0018, 0.0009, 0.0001, 0.0008, 0.0001, -0.0006, 0.0, 0.0012, 0.0001, 0.0002 |
| MaxSlope_2 | float64 | 20195 | 16.35 | 103300 | 96.8053, 0.0372, 0.0543, 0.1239, 1.236, 0.0245, 1.3683, 304.4258, 0.0083, 0.0285 |
| Meanvariance_2 | float64 | 20195 | 16.35 | 103301 | 0.0093, 0.0102, 0.0091, 0.021, 0.0113, 0.0132, 0.0144, 0.0363, 0.0013, 0.0082 |
| MedianAbsDev_2 | float64 | 20195 | 16.35 | 103299 | 0.5599, 0.6031, 0.0836, 1.1566, 0.0168, 0.032, 0.1503, 0.0292, 0.0785, 0.0414 |
| MedianBRP_2 | float64 | 20195 | 16.35 | 5005 | 0.3333, 0.5, 0.0, 0.25, 0.2857, 0.4286, 0.375, 0.4, 0.6667, 0.2 |
| PairSlopeTrend_2 | float64 | 20195 | 16.35 | 50 | 0.0333, -0.0333, 0.1, -0.1, 0.0, 0.0667, -0.0667, 0.1667, -0.1667, 0.1333 |
| PercentAmplitude_2 | float64 | 20195 | 16.35 | 103301 | 0.0236, 0.0238, 0.0247, 0.0325, 0.0288, 0.0311, 0.0253, 0.0866, 0.0038, 0.0235 |
| Pvar_2 | float64 | 20195 | 16.35 | 24168 | 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0 |
| Q31_2 | float64 | 20195 | 16.35 | 103301 | 0.2256, 0.2348, 0.2435, 0.5947, 0.1647, 0.2714, 0.381, 0.6032, 0.0211, 0.1755 |
| Rcs_2 | float64 | 20195 | 16.35 | 103301 | 0.2762, 0.4458, 0.2021, 0.3814, 0.1647, 0.2578, 0.1924, 0.3426, 0.2637, 0.2349 |
| SF_ML_amplitude_2 | float64 | 20195 | 16.35 | 89474 | -0.5, 0.0, 15.0, 0.0511, 0.3684, 0.2127, 0.5564, 0.4453, 0.1965, 0.3218 |
| SF_ML_gamma_2 | float64 | 20195 | 16.35 | 87837 | -0.5, 0.0, 3.0, 0.3122, -0.1966, 1.0143, -0.1094, -0.0481, 0.1743, 0.1205 |
| Skew_2 | float64 | 20195 | 16.35 | 103301 | -0.9202, -0.6004, 0.0896, 0.0893, -1.0421, -0.8557, -0.053, -0.4672, -1.1745, 1… |
| SmallKurtosis_2 | float64 | 20195 | 16.35 | 103301 | -0.3538, -0.2177, 0.6524, -0.7335, 0.0877, 0.5616, -0.8728, -0.2288, 3.0104, 0.… |
| Std_2 | float64 | 20195 | 16.35 | 103301 | 0.1381, 0.1329, 0.1854, 0.3562, 0.1872, 0.1948, 0.2002, 0.5134, 0.0223, 0.124 |
| StetsonK_2 | float64 | 20195 | 16.35 | 103301 | 0.857, 0.8992, 0.8225, 0.8249, 0.8323, 0.8976, 0.8404, 0.6142, 0.72, 0.8341 |
| MHPS_high_1 | float64 | 19578 | 15.85 | 103918 | 0.0009, 0.0, 0.5784, 0.0042, 0.6234, 0.0199, 0.002, 2.4071, 0.0002, 0.0002 |
| MHPS_ratio_1 | float64 | 19578 | 15.85 | 103918 | 14.3312, 9.2516, 12.3443, 37.5692, 0.8738, 3.7893, 3.3052, 0.8097, 4.7251, 917.… |
| g-W3 | float64 | 17838 | 14.44 | 105658 | 2.6445, 9.7332, 7.7205, 4.8847, 7.8215, 4.2915, 2.209, 8.0507, 2.588, 10.6966 |
| g-W2 | float64 | 17732 | 14.36 | 105764 | 1.3325, 8.5702, 4.7835, 0.9887, 4.4075, 1.3595, 1.67, 4.9087, 2.108, 10.0476 |
| SPM_chi_1 | float64 | 13806 | 11.18 | 109690 | 80.0764, 49.1284, 0.7222, 57.8244, 58.905, 294.8843, 0.0866, 220.6698, 234.6661… |
| g-r_max_corr | float64 | 11726 | 9.5 | 111770 | 0.0634, 2.0886, 0.4135, -0.2672, 0.1109, 0.0325, -0.0471, 0.4914, 2.2695, 0.0444 |
| g-r_mean_corr | float64 | 11726 | 9.5 | 111770 | 0.1345, 1.9767, 0.3967, 0.1621, 0.136, 0.1455, 0.1147, 0.2994, 3.4427, 0.0349 |
| MHPS_low_1 | float64 | 10414 | 8.43 | 113082 | 0.0134, 0.0003, 7.1403, 0.1588, 0.5447, 0.0754, 0.0065, 1.9491, 0.0008, 0.151 |
| delta_period_1 | float64 | 9764 | 7.91 | 93206 | 0.0, 0.0002, 0.0002, 0.0002, 0.0002, 0.0001, 0.0001, 0.0002, 0.0001, 0.0002 |
| g-r_max | float64 | 9635 | 7.8 | 107641 | -0.0192, -0.1455, -0.074, 0.1574, 0.1007, 0.0459, -0.1152, -0.0156, -0.0478, -0… |
| g-r_mean | float64 | 9635 | 7.8 | 113854 | 0.0926, -0.141, 0.2667, -0.2609, 0.3877, 0.3547, -0.1047, 0.022, 0.5205, 0.7127 |
| W2-W3 | float64 | 9580 | 7.76 | 18342 | 2.76, 2.785, 2.83, 2.795, 2.99, 2.955, 2.875, 2.625, 2.805, 2.887 |
| W1-W2 | float64 | 9467 | 7.67 | 9523 | 0.0, -0.01, -0.02, -0.012, -0.023, -0.022, -0.035, -0.015, -0.025, -0.013 |
| Psi_CS_2 | float64 | 9240 | 7.48 | 112655 | 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5 |

(94 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (15 rows)</summary>

| classALeRCE | count | pct |
|---|---|---|
| E | 37901 | 30.69 |
| RRL | 32482 | 26.3 |
| QSO | 26168 | 21.19 |
| LPV | 14076 | 11.4 |
| AGN | 4667 | 3.78 |
| YSO | 1740 | 1.41 |
| SNIa | 1272 | 1.03 |
| Blazar | 1267 | 1.03 |
| Periodic-Other | 1256 | 1.02 |
| CV/Nova | 871 | 0.71 |
| DSCT | 732 | 0.59 |
| CEP | 618 | 0.5 |
| SNII | 328 | 0.27 |
| SNIbc | 94 | 0.08 |
| SLSN | 24 | 0.02 |

</details>

### Numeric features

<details>
<summary>Show the table (152 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Amplitude_1 | 114297 | 0.391072 | 0.418798 | 0.00603348 | 3.86568 |
| Amplitude_2 | 103301 | 0.327467 | 0.350448 | 0.00282214 | 3.66811 |
| AndersonDarling_1 | 114297 | 0.894863 | 0.209626 | 0.1051 | 1 |
| AndersonDarling_2 | 103301 | 0.887865 | 0.215795 | 0.105399 | 1 |
| Autocor_length_1 | 114297 | 2.10007 | 3.10611 | 1 | 87 |
| Autocor_length_2 | 103301 | 1.98055 | 3.07487 | 1 | 89 |
| Beyond1Std_1 | 114297 | 0.344505 | 0.114079 | 0 | 0.770833 |
| Beyond1Std_2 | 103301 | 0.33729 | 0.109663 | 0 | 0.82 |
| Con_1 | 114297 | 0.00156384 | 0.0085219 | 0 | 0.125 |
| Con_2 | 103301 | 0.0014713 | 0.00827464 | 0 | 0.12987 |
| Eta_e_1 | 114297 | 1.14986 | 1.44666 | 2.11835e-08 | 29.3811 |
| Eta_e_2 | 103301 | 1.26126 | 1.55061 | 4.69526e-07 | 30.2843 |
| ExcessVar_1 | 114297 | 0.000457554 | 0.00140687 | -0.00147816 | 0.0279425 |
| ExcessVar_2 | 103301 | 0.000348132 | 0.00105982 | -0.00123661 | 0.0293452 |
| GP_DRW_sigma_1 | 114297 | 0.15162 | 0.494212 | 1.44717e-40 | 17.4772 |
| GP_DRW_sigma_2 | 103301 | 0.110758 | 0.384284 | 1.83467e-40 | 18.3421 |
| GP_DRW_tau_1 | 114297 | 859.362 | 97044.8 | 8.45625e-20 | 2.48114e+07 |
| GP_DRW_tau_2 | 103301 | 466.457 | 44134.7 | 2.20944e-102 | 9.56132e+06 |
| Gskew_1 | 114297 | -0.0552942 | 0.568324 | -5.9019 | 5.52318 |
| Gskew_2 | 103301 | -0.024516 | 0.463756 | -5.21099 | 5.20673 |
| Harmonics_mag_1_1 | 120702 | 1.34066e+09 | 1.09446e+11 | 0.000676852 | 2.15358e+13 |
| Harmonics_mag_1_2 | 116655 | 4.49862e+08 | 3.07762e+10 | 0.0011473 | 4.9943e+12 |
| Harmonics_mag_2_1 | 120702 | 1.02895e+09 | 7.87738e+10 | 0.000196408 | 1.63655e+13 |
| Harmonics_mag_2_2 | 116655 | 3.74814e+08 | 2.70588e+10 | 0.000118592 | 5.49968e+12 |
| Harmonics_mag_3_1 | 120702 | 6.42187e+08 | 4.47025e+10 | 6.08252e-05 | 9.69368e+12 |
| Harmonics_mag_3_2 | 116655 | 2.30396e+08 | 1.84726e+10 | 0.000118356 | 4.3051e+12 |
| Harmonics_mag_4_1 | 120702 | 3.08076e+08 | 1.94143e+10 | 9.16183e-05 | 4.21925e+12 |
| Harmonics_mag_4_2 | 116655 | 1.66538e+08 | 1.33684e+10 | 8.69089e-05 | 2.54225e+12 |
| Harmonics_mag_5_1 | 120702 | 1.17702e+08 | 6.95791e+09 | 0.000162841 | 1.25991e+12 |
| Harmonics_mag_5_2 | 116655 | 1.02745e+08 | 9.0942e+09 | 0.000126105 | 1.44814e+12 |
| Harmonics_mag_6_1 | 120702 | 3.48862e+07 | 3.19583e+09 | 0.000186712 | 9.76897e+11 |
| Harmonics_mag_6_2 | 116655 | 3.52312e+07 | 3.34157e+09 | 0.000166227 | 6.0345e+11 |
| Harmonics_mag_7_1 | 120702 | 5.27244e+06 | 7.19553e+08 | 0.000146564 | 2.38007e+11 |
| Harmonics_mag_7_2 | 116655 | 5.08038e+06 | 4.9569e+08 | 8.52982e-05 | 9.59143e+10 |
| Harmonics_mse_1 | 120702 | 0.0165645 | 0.166553 | 0 | 8.57571 |
| Harmonics_mse_2 | 116655 | 0.00997245 | 0.115023 | 0 | 8.64534 |
| Harmonics_phase_2_1 | 120702 | 3.05896 | 1.94757 | 0 | 6.28319 |
| Harmonics_phase_2_2 | 116655 | 3.11898 | 2.02496 | 0 | 6.28319 |
| Harmonics_phase_3_1 | 120702 | 3.2691 | 2.06383 | 0 | 6.28319 |
| Harmonics_phase_3_2 | 116655 | 3.16743 | 2.15409 | 0 | 6.28319 |
| Harmonics_phase_4_1 | 120702 | 3.05782 | 1.97099 | 0 | 6.28319 |
| Harmonics_phase_4_2 | 116655 | 3.15587 | 1.95527 | 0 | 6.28319 |
| Harmonics_phase_5_1 | 120702 | 3.06428 | 2.04224 | 0 | 6.28319 |
| Harmonics_phase_5_2 | 116655 | 3.06171 | 2.12036 | 0 | 6.28319 |
| Harmonics_phase_6_1 | 120702 | 3.20326 | 1.85445 | 0 | 6.28319 |
| Harmonics_phase_6_2 | 116655 | 3.17618 | 1.9001 | 0 | 6.28319 |
| Harmonics_phase_7_1 | 120702 | 3.12098 | 2.01842 | 0 | 6.28319 |
| Harmonics_phase_7_2 | 116655 | 3.14318 | 2.05142 | 0 | 6.28319 |
| IAR_phi_1 | 114297 | 0.535683 | 0.432996 | 3.33366e-13 | 1 |
| IAR_phi_2 | 103301 | 0.511679 | 0.435828 | 3.33342e-13 | 1 |
| LinearTrend_1 | 114297 | 0.000282905 | 0.00474392 | -0.185466 | 0.259794 |
| LinearTrend_2 | 103301 | 0.00023126 | 0.00702489 | -1.87603 | 0.207163 |
| MHPS_high_1 | 103918 | 1.33817 | 10.742 | 6.64448e-20 | 1144.87 |
| MHPS_high_2 | 91465 | 0.787632 | 5.8068 | 4.39645e-19 | 468.44 |
| MHPS_low_1 | 113082 | 7.89223 | 67.217 | -0.0483421 | 10857.7 |
| MHPS_low_2 | 103225 | 4.02376 | 29.3683 | -0.0606427 | 3819.88 |
| MHPS_ratio_1 | 103918 | 3.71239e+11 | 9.80334e+13 | -1.21819e+11 | 3.14332e+16 |
| MHPS_ratio_2 | 91465 | 1.51573e+12 | 4.18067e+14 | -6.19005e+14 | 1.26062e+17 |
| MaxSlope_1 | 114297 | 25.7176 | 102.349 | 0.000238436 | 6265.11 |
| MaxSlope_2 | 103301 | 20.4325 | 89.8878 | 0.000216046 | 5903.28 |

(92 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| classALeRCE | 1 | E | 37901 | 30.69 |
| classALeRCE | 2 | RRL | 32482 | 26.3 |
| classALeRCE | 3 | QSO | 26168 | 21.19 |
| classALeRCE | 4 | LPV | 14076 | 11.4 |
| classALeRCE | 5 | AGN | 4667 | 3.78 |
| sky_object | 1 | star_045410 | 4 | 0 |
| sky_object | 2 | star_047925 | 4 | 0 |
| sky_object | 3 | star_045679 | 3 | 0 |
| sky_object | 4 | star_005147 | 3 | 0 |
| sky_object | 5 | star_005452 | 3 | 0 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
