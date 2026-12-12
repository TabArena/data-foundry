---
report_format: data-foundry-report-v2
unique_name: kepler_dr24_tce_vetting
container_format: 2
checksum: v2:0b0d9e4a3502634a72a5e95519447337019fd203ead343b1f18c0e582291303e
build: null
build_stale: false
raw_files:
  q1_q17_dr24_tce.csv: 7303abe76f10e9cb46cff8ff06b38141d35f64be45881caacf4788c6978d39c0
  kic10_dr24_stars.csv: d2e1e97472c81e9ac606a062bd18afaeb6dcebdeced01dfbc6e8b50f58f91bae
  koi_q1_q12_koi.csv: dcf8d1169187546962fa1163f5f62ee8f5a5713d2308936aaf19d367153f6dbd
  koi_q1_q16_koi.csv: ea92f579a23c54f6808ae2f12944b8a57cb5000d5ed4e3b508a3f9a9d6144a66
  koi_q1_q17_dr24_koi.csv: ce10997776de2b41610a2c228866bb6e443522e49f1b58044ce67d8558a7e0dd
  koi_cumulative.csv: 95e6549270f831557189094469db0c312b6d07845edc77faf4609bd66b6d35cc
data:
  n_rows: 4527
  n_features: 82
  dtypes:
    category: 2
    float64: 76
    int64: 6
  n_test_dataset_rows: null
task:
  target: disposition
  problem_type: binary_classification
  metric: log_loss
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: disposition
  time_on: koi_number
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 754
  time_horizon_unit: steps
  time_gap: null
  time_gap_unit: null
  reason: 'Three forward windows on the KOI number (curator''s decision, 2026-12-12),
    in place of the star-grouped folds shipped until then: the KOI number orders the
    TCEs by when they became KOIs (curation notes, "Split by KOI order"), the relation
    along it was measured not flat, and the use case''s actor, the vetting team at
    the DR24 delivery, holds the labels of the earlier campaigns and classifies the
    later KOIs. The order key, `koi_number`, orders and splits the rows and is no
    model input. The windows hold 754 rows each and tile the newest half of the order,
    newest first: KOI 4,022 to 6,250, 2,761 to 4,021 and 2,039 to 2,760, training
    on 3,773, 3,019 and 2,265 rows (83.3%, 66.7% and 50.0% of the 4,527); they hold
    234, 221 and 98 false positives (31%, 29% and 13%) against 520, 533 and 656 planet
    candidates. A test star''s other TCEs leave its window''s training side (`exclude_test_entities_on="kepid"`);
    since the KOI number belongs to the host star, a star''s TCEs share it nearly
    always, and the filter removes no row at these cuts. No gap: every label of the
    training side was set by the Q1-Q12 and Q1-Q16 vetting before the labels were
    built, and the order dates the KOI, not the label. Target count: SPLIT-33 gives
    9 splits for two thirds of the 4,527 rows; the curator''s decision fixed three
    windows over the newest half, so 3 are reached (nine windows of about 250 rows
    would meet the training floor and the least test window). Untuned LightGBM (400
    trees, learning rate 0.05) scores binary log loss 0.247 on the windows (0.359,
    0.251 and 0.130, newest first) and 0.251 on 3 star-grouped folds x 3 seeds of
    the same rows; LightGBM with its defaults 0.169 (0.238, 0.175, 0.094) against
    0.166, logistic regression 0.237 against 0.186, a depth-3 tree 0.225 against 0.198
    (ROC AUC 0.918 against 0.974 for the defaults), the training prior 0.572 against
    0.510. 2, 1 and 0 of the 754 test TCEs have a cross-star ephemeris twin in training.'
  n_train:
    min: 2265
    max: 3773
  n_test:
    min: 754
    max: 754
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_feature_rare_rate_shift
  accepted:
    splits_dimensions_off_protocol: '3 windows against SPLIT-33''s 9: the curator''s
      decision of 2026-12-12 (the split by KOI order) fixed three forward windows
      over the newest half of the KOI order; the splits comment names the target and
      the count.'
decisions: []
---

# kepler_dr24_tce_vetting

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `disposition`, scored with `log_loss` on temporal splits by `koi_number`. 4,527 rows and 82 features. Source: GOV Website (2015).

Not built yet. The current definition gives checksum `v2:0b0d9e4a3502634a72a5e95519447337019fd203ead343b1f18c0e582291303e`.

## In brief

**Question.** Is a periodic dip that Kepler's pipeline found in a star's light, and that the vetting team made a Kepler Object of Interest (KOI), a planet candidate or an astrophysical false positive such as an eclipsing binary?

**Use case.** The Kepler vetting team decides which KOIs are planet candidates from the pipeline's fit and diagnostic statistics, so that only candidates go on to follow-up and occurrence-rate studies, and a model trained on the KOIs vetted so far classifies the next ones (McCauliff et al. 2015; the DR24 Autovetter, Catanzarite 2015).

**One row.** One threshold-crossing event of the Q1-Q17 DR24 run (data of 2009-2013) that matches a KOI: its transit fit, the star's pre-mission catalogue parameters, the light-curve, centroid and bootstrap statistics and summaries of the star's other events; 4,527 events on 3,599 stars.

**Predicted.** The Autovetter's training label, planet candidate or astrophysical false positive, set by the human vetting team on the KOIs of the Q1-Q12 and Q1-Q16 catalogues; the events whose label a rule set or may have set are left out.

**Known at prediction time.** Everything the pipeline reports for the event when the run is delivered, the star's parameters from the pre-mission Kepler Input Catalog, and summaries of the star's other events of the run, which we compute over all its events, labelled or not.

**What the test data stands for.** Forward windows on the KOI number, issued in sequence as events became KOIs: each window tests later KOIs on a model trained on the earlier ones, and a test star's other events leave training.

**Our changes to the source.** We dropped the Autovetter's outputs, the count of the star's vetted objects and the run's stellar parameters with the columns computed from them, added the star's pre-mission catalogue parameters and summaries of its other events, turned placeholders into missing values, dropped the non-transiting class and left out every label a rule set or may have set.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what the vetters had, with the star's parameters from before the mission, but the labels come from the earlier, brighter Q1-Q12 and Q1-Q16 vetting: 79% of the shipped events are planet candidates, against 23% of all labelled events. The non-transiting class, the noise a run is mostly made of, is not shipped, and most of the Autovetter's eclipsing-binary and contamination statistics are not in the table.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/kepler_dr24_tce_vetting.md`](../../../../curation/records/kepler_dr24_tce_vetting.md)
- The original source: <https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr24_tce>
- A part of the data (Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run): <https://archive.stsci.edu/kepler/kic10/search.php>
- A part of the data (KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to find the false positives no KOI of the label download backs, and the KOI number that orders the rows)): <https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/kepler_dr24_tce_vetting/`. To get them:

```text
The full table from the NASA Exoplanet Archive's TAP service (all 158 columns, 20,367 rows):

mkdir -p local-data-warehouse/kepler_dr24_tce_vetting && curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/q1_q17_dr24_tce.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+q1_q17_dr24_tce&format=csv"

The Kepler Input Catalog values of the run's 12,669 stars from MAST's KIC search (2026-12-09), by Kepler id
in 32 requests of up to 400 ids each, concatenated under one header (the search writes a header and a row of
type names; keep both once), saved as kic10_dr24_stars.csv:

curl -sS "https://archive.stsci.edu/kepler/kic10/search.php?action=Search&kic_kepler_id=<ids, comma-separated>&outputformat=CSV&selectedColumnsCsv=kic_kepler_id,kic_teff,kic_logg,kic_feh,kic_radius,kic_kepmag&max_records=500"

The star, KOI name, period and epoch of every KOI in the archive's four KOI tables (2026-12-12; Q1-Q12 5,855 rows,
Q1-Q16 7,348, Q1-Q17 DR24 7,470, cumulative 9,564; the cumulative table is updated, the others are closed),
one file each:

for t in q1_q12_koi q1_q16_koi q1_q17_dr24_koi cumulative; do curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/koi_${t}.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid,kepoi_name,koi_period,koi_time0bk+from+${t}&format=csv"; done
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `q1_q17_dr24_tce.csv` | GOV Website publication | 22,537,047 |  | `7303abe76f10e9cb` |
| `kic10_dr24_stars.csv` | Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run | 469,935 |  | `d2e1e97472c81e9a` |
| `koi_q1_q12_koi.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to find the false positives no KOI of the label download backs, and the KOI number that orders the rows) | 244,108 |  | `dcf8d11691875469` |
| `koi_q1_q16_koi.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to find the false positives no KOI of the label download backs, and the KOI number that orders the rows) | 305,340 |  | `ea92f579a23c54f6` |
| `koi_q1_q17_dr24_koi.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to find the false positives no KOI of the label download backs, and the KOI number that orders the rows) | 312,145 |  | `ce10997776de2b41` |
| `koi_cumulative.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to find the false positives no KOI of the label download backs, and the KOI number that orders the rows) | 396,973 |  | `95e6549270f83155` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/kepler_dr24_tce_vetting   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/kepler_dr24_tce_vetting   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr24_tce |
| year | 2015 |
| domain | physics & astronomy |
| license | No licence stated; the NASA Exoplanet Archive asks for its acknowledgement and a citation of Christiansen et al. 2025 |
| data_tags | Non-IID, Temporal |
| reference | catanzarite2015autovetter |
| part: Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run | GOV Website (2011): https://archive.stsci.edu/kepler/kic10/search.php; license: No licence stated; MAST asks for an acknowledgement |
| part: KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to find the false positives no KOI of the label download backs, and the KOI number that orders the rows) | GOV Website (2015): https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html; license: No licence stated; the NASA Exoplanet Archive asks for its acknowledgement and a citation of Christiansen et al. 2025 |
| rows x columns | 4,527 x 84 |
| task.target | disposition |
| task.problem_type | binary_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | disposition |
| task.time_on | koi_number |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | McCauliff et al. 2015 (ApJ 806, 6, section 5) and the DR24 Autovetter document (KSCI-19091 section 8, tables 2-4) report a confusion matrix and error rates on the maximum-posterior class, without one chosen or a cost of each confusion (MET-6, MET-7); Shallue and Vanderburg 2018 score the binary planet-or-not framing by ROC AUC, a ranking. The vetting decision acts on the probability that a KOI is a planet candidate (the Autovetter's posteriors, the reliability later catalogues state per candidate), so binary log loss (curator's decision, 2026-12-12, with the split by KOI order), as the three-class task was scored before it. |

<details>
<summary>Feature types: 2 categorical, 0 string, 0 datetime</summary>

- categorical (2): `tce_quarters`, `disposition`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@techreport{catanzarite2015autovetter,
  title = {Autovetter Planet Candidate Catalog for {Q1-Q17} Data Release 24},
  author = {Catanzarite, Joseph H.},
  institution = {NASA Ames Research Center},
  number = {KSCI-19091-001},
  year = {2015},
  doi = {10.26133/NEA23},
  url = {https://exoplanetarchive.ipac.caltech.edu/docs/KSCI-19091-001.pdf}
}
```

</details>

## Sample rows

The first 5 of 4,527 rows of the final frame (the oldest rows: the frame is sorted by `koi_number`); 12 of 84 columns, the target first. Cells are cut at 40 characters.

| disposition | ra | dec | tce_plnt_num | tce_num_transits | tce_max_sngle_ev | tce_max_mult_ev | tce_fwm_sra_err | tce_fwm_sra | tce_fwm_sdec_err | tce_fwm_sdec | tce_fwm_srao_err |
|---|---|---|---|---|---|---|---|---|---|---|---|
| planet candidate | 286.808 | 49.3164 | 1 | 431 | 649.3 | 7826 | 4.49e-08 | 19.1206 | 4.94e-07 | 49.3164 | 0.00158 |
| planet candidate | 292.247 | 47.9695 | 1 | 611 | 296.2 | 3946 | 6.09e-08 | 19.4832 | 6.81e-07 | 47.9693 | 0.0022 |
| planet candidate | 297.709 | 48.0809 | 1 | 215 | 327.6 | 2376 | 3.12e-07 | 19.8473 | 1.79e-06 | 48.0816 | 0.0113 |
| planet candidate | 289.74 | 44.6474 | 1 | 280 | 49.95 | 386.7 | 8.53e-07 | 19.316 | 8.88e-06 | 44.6474 | 0.0328 |
| planet candidate | 285.615 | 50.1358 | 1 | 335 | 26.55 | 311.1 | 1.16e-06 | 19.041 | 1.22e-05 | 50.1357 | 0.0403 |

## Curation notes

We start with the Q1-Q17 DR24 threshold-crossing-event (TCE) table of the NASA Exoplanet Archive
(`q1_q17_dr24_tce`, 20,367 TCEs on 12,669 stars, 158 columns, last updated 2015-01-15), the one file of the
release, read whole, with more files: the pre-mission Kepler Input Catalog values of its stars (MAST) and the
archive's four KOI tables (star, name, period and epoch of every KOI), which find the false positives no KOI
of the label download backs and give the KOI number that orders the rows. The column meanings are the
archive's (API_tce_columns.html), except that `tce_fwm_stat` and `tce_bin_oedp_stat` are not percentages
(0.0025 to 7.4e6 and 0 to 35,350) and `tce_rminmes` is abs(minMES)/MES; the labels and how they were built are
the Autovetter document (Catanzarite 2015, KSCI-19091-001, sections 3 and 6).

- Prediction point: the pipeline run is delivered (Data Validation has reported every TCE of the run with its
  fits and diagnostics), and the vetting team decides which KOIs are planet candidates. Every feature kept
  is a pipeline output of that run, a pre-mission catalogue value of the star, or computed from them.
- Target: `av_training_set` renamed `disposition`, with the classes in words. The training set holds 15,737
  TCEs (planet candidate 3,600, astrophysical false positive 9,596, non-transiting phenomenon 2,541); the
  4,630 `UNK` TCEs, which it does not hold, are dropped: they are the events the use case classifies, and
  carry no label. Since 2026-12-12 the task is planet candidate against astrophysical false positive (the
  curator's decision on the split by KOI order): the non-transiting class and the rows without a KOI number
  go (below). After the rule-made rows below, 4,527 TCEs on 3,599 stars ship (planet candidate 3,591,
  astrophysical false positive 936; 98 to 234 false positives per test window). Figures dated "before the
  rule-made drop" were measured on the 15,737, figures dated "before the 2026-12-09 changes" on the 14,348 TCEs
  after the first drop, figures dated "before the twin drop" on the 12,488 TCEs shipped from 2026-12-09,
  figures dated "before the KOI drop" on the 10,097 TCEs left by the twin drop, and figures "among the 4,988
  shipped TCEs" on the three classes shipped before the KOI-order split (2026-12-12).
- How the labels were made (KSCI-19091 section 6): planet candidates and false positives from the
  cumulative KOI table (downloaded 2015-02-13, the Q1-Q12 and Q1-Q16 human vetting by TCERT), matched by
  ephemeris; 135 candidates with radius over 25 Earth radii relabelled false positive; 1,437 TCEs matched to
  eclipsing-binary contaminators added as false positives; 265 TCEs with a spurious 459-day period and 210
  matched to RR Lyrae contaminators added as non-transiting; TCEs that failed the 9.3 pipeline's bootstrap at
  a false-alarm probability of 1e-11, 1,790 TCEs TCERT had called "not KOIs" in Q1-Q12, 171 TCEs with both MES
  ratios under 0.5, and KOIs flagged not-transit-like without a secondary or centroid flag added as
  non-transiting; 74 "bad TCEs" left out.
- Dropped, the Autovetter's outputs (`av_vf_*`, `av_pp_*`, `av_pred_class`): a random forest fit on these
  labels (LEAK-10, LEAK-27); its predicted class agrees with the label for 97.3% of the rows (before the
  rule-made drop).
- Dropped, `tce_nkoi` ("Number of Associated KOIs"): the archive describes it as the number of TCEs on the
  target, but it equals that count for only 29% of rows and is 0 for 10,686 TCEs, none of them a planet
  candidate. It counts the star's KOIs, the objects the vetting team had promoted, the outcome the label is
  read from (LEAK-10; ROC AUC 0.885 alone for planet candidate against the rest). In its place
  `tce_count_on_star` is the number of TCEs the run found on the star (the documented meaning, and the
  Autovetter's third most important attribute, `numberOfPlanets`), counted over all 20,367 TCEs of the run
  before the unlabelled ones are dropped; it is the largest `tce_plnt_num` of the star for every row.
- Dropped, `tce_ioflag` ("on the list of interesting objects posted by the Kepler project for the Q1-17
  DR24 transit search"): set for 1,378 TCEs, none of them a planet candidate; the list and when it was posted
  are not documented, so we cannot place it before the vetting (LEAK-10).
- Dropped, identifiers and constants: `kepid` is kept for the split only (a test star's other TCEs leave
  training; never a feature); the two links to the
  DV reports (`tce_datalink_dvr`, `tce_datalink_dvs`, paths that hold the star's id); the release name, the
  update date, the transit and limb-darkening model names and the eccentricity and periastron, which the fit
  holds at 0; 38 columns of the DR25 table that are empty for every DR24 row (trapezoid fit, weak-secondary
  test, albedo and temperature statistics, rolling-band counts, rogue flag).
- Dropped, `tce_time0` and `tce_time0_err`: the transit epoch in BJD, `tce_time0bk` plus 2,454,833 days
  rounded to 50 distinct values, and its error, a copy of `tce_time0bk_err`.
- Proxy missing values (CLEAN-10; counts among the 4,988 shipped TCEs, before the KOI-order split): where
  the transit fit failed
  (1,059 TCEs of the run, 36 shipped;
  `tce_model_snr` = -1), its SNR, degrees of freedom and chi-square are -1, the SNR-to-MES ratio `tce_rsnrmes`
  is negative (the -1 SNR over the MES), every parameter uncertainty is 0, the odd-even depth statistic
  `tce_bin_oedp_stat` is 0 and `tce_num_transits` is 0 for 5 of them (0 nowhere else); all become missing,
  the fitted values stay as reported. The 39 zeros of `tce_bin_oedp_stat` on successful fits stay. The
  centroid statistics the pipeline did not compute (61 to 85 TCEs per block) carry a value of 0 with an
  error of -1, and the flux-weighted centroid statistic -1; both become missing. The four bootstrap statistics
  are -1 for 15 TCEs: missing. Where the weak-secondary test was not computed (`tce_mesmad` = -1 or
  `tce_minmes` = 0, 95 labelled TCEs of the run, none of them shipped now), `tce_minmes`, `tce_maxmes`,
  `tce_rminmes`, `tce_rmesmad` (otherwise negative, MES over -1) and `tce_mesmad` become missing.
- `tce_quarters` is read as text: a string of 17 zeroes and ones for the quarters whose data reached the
  search (CSV readers drop its leading zeroes as a number), shipped as a category (229 patterns in the
  run, 109 among the shipped TCEs; 68% hold all 17 quarters).
- Dropped, the stellar-parameter provenance codes (`tce_steff_prov`, `tce_slogg_prov`, `tce_smet_prov`,
  `tce_sradius_prov`; KIC, photometry, spectroscopy, asteroseismology, solar default): a star gets a
  spectroscopic or asteroseismic value through follow-up, and follow-up went to the KOI hosts, the outcome the
  label is read from (spectroscopy: 82% planet candidates against 23% overall; LEAK-10). Dropping them costs
  0.002 log loss (before the rule-made drop).
- Dropped, the run's stellar block (curator's decision, 2026-12-09): `tce_steff`, `tce_slogg`, `tce_smet`,
  `tce_sradius` and their errors, the limb-darkening coefficients `tce_ldm_coeff1` to `4` (from Teff, log g
  and [Fe/H]), and `tce_prad`, `tce_sma`, `tce_eqt` and their errors (the fit with the catalogue's radius,
  mass and Teff). The run's stellar catalogue adopted spectroscopic, asteroseismic and transit-fit values for
  stars the vetting had made KOIs, before the run but after and because of the vetting the labels come from
  (LEAK-10): 1,361 shipped TCEs sit on such a star (planet candidate 1,310, false positive 49,
  non-transiting 2), and the 18 columns tell them from the rest at ROC AUC 0.9998 (within each class 0.999
  to 1.000; untuned LightGBM, 3 star-grouped folds, on the 1,540 of the 12,488 TCEs before the twin drop).
  In their place the star's Teff, log g, [Fe/H] and radius from the Kepler Input Catalog (Brown et al.
  2011), built before launch for target selection (`kic_teff`, `kic_logg`, `kic_feh`, `kic_radius`; missing
  for the 217 shipped stars the KIC gives no parameters, 265 shipped TCEs), and `kic_planet_radius`, the
  fit's radius ratio `tce_ror` times the KIC radius in Earth radii. They are not the values the run used (the
  run refit every star: Teff differs by a median 220 K even where its provenance says KIC). In the same runs,
  the five KIC columns tell a follow-up star at ROC AUC
  0.721 (0.566 to 0.606 within a class, as the pre-mission Kepler magnitude alone, 0.61 to 0.65: follow-up
  went to bright stars); all shipped columns at 0.941 (within planet candidates 0.920), 0.920 without the KIC
  columns: the light-curve statistics follow the star's brightness and the vetting's choice of targets, not a
  value the follow-up
  changed. The rule-made drop below still reads the raw `tce_prad`.
- Dropped, the TCEs whose class a label rule fixed from a shipped column (curator's decision, 2026-12-01),
  on the raw values: `tce_prad` over 25 Earth radii, 1,193 TCEs (1,027 false positives, 166 non-transiting;
  the radius cut leaves no planet candidate there and relabelled 135), and a period of 455 to 465 days, 215
  (all non-transiting, the 459-day instrumental systematic); 1,389 TCEs together, and 803 stars lose all their
  labelled TCEs. Untuned LightGBM on 3 star-grouped folds x 3 seeds scores the rest at 0.286 log loss against
  0.281 for the full model on the same rows. `tce_count_on_star` still counts them, as it counts the
  unlabelled TCEs: 367 shipped TCEs sit on a star with a dropped one (3% planet candidates against 26%), but
  a count of the dropped siblings adds nothing over the shipped columns (0.2861 to 0.2858, the same runs).
- Dropped, the non-transiting labels that three label rules set from what the shipped columns show, and
  those that cannot be told apart from them (curator's decision, 2026-12-09: no sample whose label a
  deterministic rule set). Each rule added only the non-transiting label (KSCI-19091 sections 6.3 and 6.4), so
  the false positives and candidates in its region stay. Counted on the raw values among the 14,348 TCEs
  left after the first drop: both MES ratios under 0.5, 64 non-transiting (70 false positives stay); the
  ephemeris match to RR Lyrae (period 0.5668 days), the 266 non-transiting TCEs at 0.5660 to 0.5676 days (the
  source names 210 matched; the window's others cannot be told apart; 15 false positives stay); the bootstrap
  test at a false-alarm rate of 1e-11, which read the 9.3 pipeline's bootstrap, not the shipped `boot_fap`:
  the 9.3 values are known only through the DR25 table's TCE of the same star, period (within 0.1%) and epoch
  (within 6 hours), so a non-transiting TCE goes where the shipped `boot_fap` or its DR25 match is over 1e-11
  (1,028) or where it has no DR25 match (541, which cannot be told apart; where both are known the two
  bootstraps disagree on 101 of 616). Together 1,860 of the 2,179 non-transiting TCEs (1,319 in a rule's
  region, 541 without a DR25 match); 319 stayed, all with both bootstraps under 1e-11 and outside the MES and
  RR Lyrae regions; 1,350 stars lost all their labelled TCEs. Since 2026-12-12 the whole class goes (the
  split by KOI order, below), so the definition no longer reads the DR25 table and these masks are gone from
  `_clean`. The eclipsing-binary contaminator match (1,437 false
  positives in the source) is the fourth rule; its rows go with the twins across stars below. The other
  labels are the vetting team's: TCERT's planet candidates and false positives of the Q1-Q12 and Q1-Q16
  catalogues (each event looked at by two or more vetters; the Q1-Q16 centroid tests were run by an
  automatic rule system and audited by vetters where it could not decide), the events TCERT's vetters called
  "not KOIs" in Q1-Q12, and the KOIs TCERT flagged not transit-like.
- Selection: the labelled TCEs are the brighter, earlier-vetted ones (median MES 21.2 for the 4,988 shipped
  TCEs against 9.6 for the 4,630 unlabelled; a classifier tells the labelled from the unlabelled apart at ROC
  AUC 0.898, grouped by star, before the rule-made drop), and the
  Autovetter calls 78% of the unlabelled non-transiting. The test windows stand for the labelled KOIs; 877 of
  the 4,630 unlabelled TCEs are KOIs (median KOI number 6,791, past the newest shipped one, 6,250).
- The number format alone (decimals written) tells the classes apart at ROC AUC 0.957 (leak probe 17, on
  the 4,527 shipped rows; 0.963 on the 4,988 before the KOI-order split), but the archive writes four
  significant digits, so the decimals follow the value's magnitude: the format adds nothing over the values
  (log loss 0.2109 for the values alone against 0.2139 with the decimals added, three classes on the 4,988).
  No class-dependent recording.
- No exact copies: no two TCEs share their inputs (raw table and curated frame), and no star repeats a
  planet number.
- Dropped, the false positives with a twin on another star (curator's decision, 2026-12-12: no sample whose
  label a deterministic rule set). The source labelled false positive the TCEs whose period and epoch matched
  an eclipsing-binary contaminator, a bright star whose signal leaks onto its neighbours (1,437, KSCI-19091
  section 6.3), where TCERT had not; TCERT's own Q1-Q16 vetting also marked false positives by ephemeris
  match. Such a signal shows as twins: TCEs of the run on different stars with the period within 0.01% and
  the epoch within 2 hours. `_clean` links them over all 20,367 TCEs of the run, before any label filter,
  into families (connected components), and drops the labelled false positives in a family that spans two or
  more stars: 2,391 of the 12,488 TCEs shipped from 2026-12-09 (which of them the contaminator rule set and
  which TCERT set cannot be told apart), and 1,160 stars lose all their labelled TCEs. The twin test finds
  only contaminators that are themselves TCEs of the run, so contaminated false positives whose source star
  was not searched stay. 96 shipped TCEs still sit in a family across stars, all planet candidates (their
  twins are unlabelled or dropped), 14 of them with a shipped twin; 2, 1 and 0 of the 754 test TCEs of the
  three windows (newest first) have a twin in training. Before the drop,
  3,063 labelled TCEs had a labelled twin with 99.1% label agreement (before the rule-made drop). Untuned
  LightGBM, 3 star-grouped folds x 3 seeds: 0.1699 log loss before the drop, 0.1778 after (macro ROC AUC
  0.993 and 0.995).
- Dropped, the false positives that no KOI backs (curator's decision, 2026-12-12: no sample whose label a
  deterministic rule set or may have set). The source's false positives are TCERT's dispositions of KOIs,
  matched to the TCEs by ephemeris (KSCI-19091 section 6.1), plus the contaminator match; TCERT decided
  secondaries by hand and gave them no KOI number (Rowe et al. 2015 section 3.1; Mullally et al. 2015 section
  5.1). Yet of the 6,178 false positives left by the twin drop, 5,109 match no KOI of the archive's Q1-Q12,
  Q1-Q16, Q1-Q17 DR24 or cumulative tables (same star, period within 0.1%, epoch within 6 hours; the four
  tables are a source file, used only for this mask), and 4,987 of those have another TCE of the star within
  1% in period; 4,290 sit on stars with no Q1-Q12 or Q1-Q16 KOI at all. They are short (median period 1.6
  days), shallow (58 ppm) and weak (MES 10.8): periodic variability that leaves several TCEs at one period.
  No document gives their label source; the Autovetter document says it included "a sufficient number of
  examples of TCEs with periods close to those of other TCEs on the same target" (section 6.2), so their label
  most likely came from that relation, which the sibling summaries encode. The 5,109 go; the 3,600 planet
  candidates (3,591 match a KOI) and the 319 non-transiting TCEs stay as they were, and 2,512 stars lose all
  their labelled TCEs. Untuned LightGBM, 3 star-grouped folds x 3 seeds: 0.1778 log loss before the drop,
  0.3133 after (macro ROC AUC 0.995 and 0.985); the false positives left are the harder, KOI-level ones.
- Dropped, the false positives whose KOI did not exist when the labels were built (curator's decision,
  2026-12-12, the same reason). The labels come from the cumulative KOI table downloaded on 2015-02-13, after
  the Q1-Q12 and Q1-Q16 tables were closed (KSCI-19091 section 6.1), but the mask above read all four tables,
  and the cumulative table is still updated. Of the 1,069 false positives it kept, 145 match no Q1-Q12 or
  Q1-Q16 KOI by ephemeris; the archive's vetting dates (`koi_vet_date`) split them: 126 rest on KOIs first
  vetted on 2015-09-24 (the Q1-Q17 DR24 table: 121 KOIs numbered above 6,251 and 5 new planet numbers on older
  hosts), 7 on KOIs of 2018-08-16 (DR25, in the cumulative table only), and 12 on a KOI whose name is in an
  early table but whose ephemeris there missed the tolerance. A false positive now stays only if a KOI it
  matches, in any table, is named in the Q1-Q12 or Q1-Q16 table (vetted by 2014-12-18): 133 go, 936 stay. The
  145 looked like the 5,109 above: 87% have a TCE of the star within 1% in period (37% of the others), median
  period 2.47 against 4.15 days, median MES 19.8 against 29.6. The rows no longer depend on the date the
  cumulative table is downloaded.
- Split by KOI order, two classes (curator's decision, 2026-12-12). The KOI number (`kepoi_name`, issued in
  sequence when an event became a KOI; it belongs to the host star, whose later KOIs add a planet suffix)
  rises table by table: KOIs new in Q1-Q12 are numbered 1 to 4,914, new in Q1-Q16 4,920 to 6,251, new in DR24
  6,312 to 7,551 (one stray, 2,459, new in DR24), so it orders the KOIs by first detection; the archive's
  dated tables are the independent check. `koi_number` is the lowest KOI number a TCE matches (same star,
  period within 0.1%, epoch within 6 hours, in any of the four tables). It keys 3,591 of the 3,600 planet
  candidates and every false positive, but only 21 of the 319 non-transiting TCEs: the other 298 are TCERT's
  Q1-Q12 "not KOIs", which only their label source dates. Along the order the false-positive share among
  planet candidates and false positives rose from 15% to 42% (sextiles, before the KOI-date drop), and a
  LightGBM trained on earlier KOIs scored 0.040 log loss worse on the newest period than one trained on rows
  of that period (SD 0.012, above the noise floor of 0.0065): the relation is not flat. So the task holds out
  later KOIs, and the non-transiting class, which the order cannot place, goes with the 9 planet candidates
  that match no KOI: 4,527 TCEs ship. The non-transiting labels were the only ones outside the KOI vetting,
  and the shipped rows were 94% KOIs before (4,681 of 4,988): the task is now the KOI vetting decision, planet
  candidate or false positive. `koi_number` orders and splits the rows and is no model input
  (`Temporal(..., time_of="label")`): it says when an event became a KOI, which the vetting decided. Leak
  probe 13 on the shipped rows: the false-positive rate of the newest of 40 equal-count periods (KOI 5,841 to
  6,250) is 0.584 against a band of the 32 before (z +5.5), a rise the history shows too (drift, not
  censoring).
- Not the task of `kepler_koi_disposition` (PROV-7): that record's unit is a KOI of the archive's cumulative
  table (9,564 KOIs), with the KOI table's own columns (fits and stellar values of its latest delivery, mostly
  DR25), and its label is the archive's disposition, which for most KOIs is the fully automated DR25
  Robovetter's (Thompson et al. 2018) or a confirmation by follow-up. Here the unit is a TCE of the one DR24
  pipeline run with that run's Data Validation statistics, the star's pre-mission KIC values and summaries of
  its other TCEs, and the label is TCERT's human disposition of the Q1-Q12 and Q1-Q16 KOIs as the Autovetter's
  training set holds it, with every label a rule set or may have set dropped. The objects overlap: 4,512 of the
  4,527 shipped TCEs match a KOI of the cumulative table.
- Row context and sibling summaries (curator's decision, 2026-12-09): a model was to read one TCE at a time
  and not count a test star's shipped TCEs against `tce_count_on_star` or `tce_plnt_num` to learn how many
  went unlabelled or were dropped (825 of the 4,988 TCEs shipped before the KOI-order split sat on a star with
  a TCE we did not ship: 23.8% planet candidates against 81.8% on the other stars). The row context was a
  setting of the star grouping, which the temporal split replaces; the note below gives what the count is
  worth now. What a vetter reads off the
  star's other TCEs is shipped instead, computed in `_clean` over all 20,367 TCEs of the run, labelled or not,
  before any row is dropped: `sibling_nearest_period_log_ratio` (the log period ratio of the star's TCE
  nearest in period), `sibling_nearest_period_ratio_offset` (that ratio's distance to a whole number, as a
  share of the ratio), `sibling_nearest_mes_ratio` (that TCE's MES over this one's) and
  `siblings_within_1pct_period` (the star's TCEs within 1% in period); the number of the star's other TCEs is
  `tce_count_on_star` minus one. Missing (0 for the count) on the 2,692 TCEs of single-TCE stars among the
  4,988. Two TCEs at one period are an eclipsing binary's primary and secondary or its residuals, which the
  vetters call false positives: 343 of the 350 shipped TCEs with a sibling within 1% are false positives, all
  backed by a Q1-Q12 or Q1-Q16 KOI, 37% of the 936 false positives (463 of 470 among the 4,988, 5,450 of 5,457
  before the KOI drop; the Autovetter's first attribute is the same comparison). Measured on the 4,988 three
  classes, 3 star-grouped folds x 3 seeds, log loss without / with the summaries: untuned LightGBM 0.3731
  / 0.3133, logistic regression 0.256 / 0.214, a depth-3 tree 0.352 / 0.317; before the KOI drop LightGBM
  0.2922 / 0.1778, before the twin drop 0.2552 / 0.1699 (the unlabelled-sibling count then added nothing over
  them, 0.1697, and dropping `tce_count_on_star` changed nothing, 0.1698). The untuned LightGBM (400 trees,
  learning rate 0.05) is a weak reference: on the shipped rows it scores 0.288, LightGBM with its defaults
  0.211 and the task probe's random forest 0.197, so the depth-3 tree (0.317) is clearly behind the fitted
  models.
- Potential leak, kept on purpose: a participant who counts a star's rows in the shipped table against
  `tce_count_on_star` and `tce_plnt_num` gains 0.0058 log loss (LightGBM 300 trees, learning rate 0.05; 8 of
  9 splits in one rerun, 9 of 9 in another), 0.0023 with LightGBM's defaults (three classes, star split, 4,988
  rows). The star is named without `ra`/`dec`: keyed by `kepid` the gain was 0.0040 (defaults 0.0028), keyed by
  the four KIC values and the count 0.0031 (defaults 0.0032; the KIC values name exactly one star for 4,723 of
  the 4,988 rows). Under the KOI-order windows (two classes, 4,527 rows, the rows of a window's training and
  test sides counted, 3 windows x 3 seeds) it is worth more, since the non-transiting siblings now go too:
  keyed by the KIC values and the count (one star for 99.9% of the rows; `kepid` is not shipped) 0.0079 log
  loss (9 of 9 runs; defaults 0.0110, 6 of 9), keyed by `kepid` 0.0166 (defaults 0.0131, 9 of 9). Dropping
  `tce_count_on_star` and `tce_plnt_num` changes the score by -0.0014 to +0.0015 and does not close it: the
  star's row count alone still gains 0.0124 (defaults 0.0083). Every fix that removes it (shipping all 15,737
  labelled rows, sampling whole stars) brings back labels that review issues 1, 5, 6 and 8 dropped or cuts
  rows; review issue 12 asks whether the note stays.

## Splits

Expanding-window temporal splits: 3 test window(s) of 754 rows, walking back from the newest data, newest first; train is all earlier data. Each train side keeps no row of an entity of `kepid` that its window tests. The test windows by `koi_number`, as listed: 4022 to 6250 (754 test, 3,773 train rows); 2761 to 4021 (754 test, 3,019 train rows); 2039 to 2760 (754 test, 2,265 train rows).

Three forward windows on the KOI number (curator's decision, 2026-12-12), in place of the star-grouped folds shipped until then: the KOI number orders the TCEs by when they became KOIs (curation notes, "Split by KOI order"), the relation along it was measured not flat, and the use case's actor, the vetting team at the DR24 delivery, holds the labels of the earlier campaigns and classifies the later KOIs. The order key, `koi_number`, orders and splits the rows and is no model input. The windows hold 754 rows each and tile the newest half of the order, newest first: KOI 4,022 to 6,250, 2,761 to 4,021 and 2,039 to 2,760, training on 3,773, 3,019 and 2,265 rows (83.3%, 66.7% and 50.0% of the 4,527); they hold 234, 221 and 98 false positives (31%, 29% and 13%) against 520, 533 and 656 planet candidates. A test star's other TCEs leave its window's training side (`exclude_test_entities_on="kepid"`); since the KOI number belongs to the host star, a star's TCEs share it nearly always, and the filter removes no row at these cuts. No gap: every label of the training side was set by the Q1-Q12 and Q1-Q16 vetting before the labels were built, and the order dates the KOI, not the label. Target count: SPLIT-33 gives 9 splits for two thirds of the 4,527 rows; the curator's decision fixed three windows over the newest half, so 3 are reached (nine windows of about 250 rows would meet the training floor and the least test window). Untuned LightGBM (400 trees, learning rate 0.05) scores binary log loss 0.247 on the windows (0.359, 0.251 and 0.130, newest first) and 0.251 on 3 star-grouped folds x 3 seeds of the same rows; LightGBM with its defaults 0.169 (0.238, 0.175, 0.094) against 0.166, logistic regression 0.237 against 0.186, a depth-3 tree 0.225 against 0.198 (ROC AUC 0.918 against 0.974 for the defaults), the training prior 0.572 against 0.510. 2, 1 and 0 of the 754 test TCEs have a cross-star ephemeris twin in training.

3 repeat(s) x 1 fold(s) with seed 4267; train 2,265 to 3,773 rows, test 754 rows. Prediction horizon: 754 steps. The time column `koi_number` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 3773 | 754 | 1 | 4021 | 4022 | 6250 |
| 1 | 0 | 3019 | 754 | 1 | 2760 | 2761 | 4021 |
| 2 | 0 | 2265 | 754 | 1 | 2038 | 2039 | 2760 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows kepler_dr24_tce_vetting`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4022 - 6250 | 754 | 0.833 | planet candidate 69.0% (about 520) | planet candidate 81.4% (about 3,071) | 1.677 | boot_fap (1.68), tce_max_mult_ev (1.63), tce_rmesmad (1.61) | 2: tce_full_conv, siblings_within_1pct_period | 0.065 |
| 1 | 2761 - 4021 | 754 | 0.667 | planet candidate 70.7% (about 533) | planet candidate 84.1% (about 2,538) | 1.065 | tce_rmesmad (1.07), boot_fap (0.97), tce_max_mult_ev (0.94) | 2: tce_full_conv, siblings_within_1pct_period | 0.0782 |
| 2 | 2039 - 2760 | 754 | 0.5 | planet candidate 87.0% (about 656) | planet candidate 83.1% (about 1,882) | 1.913 | tce_max_mult_ev (1.91), tce_rmesmad (1.87), tce_model_snr (1.87) | 2: tce_full_conv, siblings_within_1pct_period | 0.0265 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `siblings_within_1pct_period` (r0f0 7.10% of the train rows other than 0.0, 10.88% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_dimensions_off_protocol`: 3 windows against SPLIT-33's 9: the curator's decision of 2026-12-12 (the split by KOI order) fixed three forward windows over the newest half of the KOI order; the splits comment names the target and the count.

## Data checks

### Feature summary

<details>
<summary>Show the table (84 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| tce_quarters | category | 0 | 0 | 106 | 11111111111111111, 00011111111111111, 11111101110111011, 11111011101110111, 111… |
| disposition | category | 0 | 0 | 2 | planet candidate, astrophysical false positive |
| sibling_nearest_period_log_ratio | float64 | 2485 | 54.89 | 1962 | 0.0, -0.6931, 1.0341, -2.5596, 2.5596, 0.9568, -1.0771, -1.0341, -1.3514, 1.3514 |
| sibling_nearest_period_ratio_offset | float64 | 2485 | 54.89 | 1500 | 0.0, 0.0283, 0.0723, 0.0117, 0.0702, 0.0, 0.3328, 0.2819, 0.0184, 0.031 |
| sibling_nearest_mes_ratio | float64 | 2485 | 54.89 | 2042 | 0.0109, 0.0811, 0.0148, 0.1786, 0.0683, 0.0211, 0.4174, 2.3956, 3.91, 0.0505 |
| kic_teff | float64 | 216 | 4.77 | 1724 | 5675.0, 5491.0, 5725.0, 5503.0, 5714.0, 5737.0, 5868.0, 5854.0, 5448.0, 5634.0 |
| kic_logg | float64 | 216 | 4.77 | 956 | 4.465, 4.511, 4.519, 4.587, 4.549, 4.539, 4.388, 4.475, 4.598, 4.566 |
| kic_feh | float64 | 216 | 4.77 | 1039 | -0.052, -0.191, -0.081, -0.12, -0.098, -0.125, -0.165, -0.145, -0.051, -0.046 |
| kic_radius | float64 | 216 | 4.77 | 1124 | 0.927, 0.888, 0.89, 1.015, 0.93, 0.748, 0.711, 0.906, 0.916, 0.764 |
| kic_planet_radius | float64 | 216 | 4.77 | 4311 | 20.539, 5.4096, 3.3469, 7.0717, 10.8455, 12.8879, 17.6015, 5.8426, 12.8495, 14.… |
| tce_dicco_mdec_err | float64 | 69 | 1.52 | 1126 | 0.0668, 0.067, 0.0669, 0.115, 0.128, 0.107, 0.0671, 0.109, 0.114, 0.0672 |
| tce_dicco_mdec | float64 | 69 | 1.52 | 4424 | 1.8042, 0.1933, -0.4167, -2.4787, 0.145, -0.0495, 0.1366, -0.2177, 0.1195, -0.1… |
| tce_dicco_mra_err | float64 | 69 | 1.52 | 1138 | 0.0668, 0.0669, 0.121, 0.067, 0.102, 0.114, 0.104, 0.101, 0.107, 0.113 |
| tce_dicco_mra | float64 | 69 | 1.52 | 4418 | 1.1754, -0.1308, -0.1371, 0.797, 0.3929, 0.021, 0.1283, 0.026, -0.5452, -1.0233 |
| tce_dicco_msky_err | float64 | 69 | 1.52 | 1170 | 0.0668, 0.0669, 0.067, 0.149, 0.136, 0.101, 0.113, 0.115, 0.102, 0.112 |
| tce_dicco_msky | float64 | 69 | 1.52 | 4386 | 1.2118, 0.3345, 0.131, 0.1333, 0.1221, 0.3626, 0.1594, 0.2564, 0.1881, 0.1735 |
| tce_dikco_mdec_err | float64 | 59 | 1.3 | 1118 | 0.147, 0.151, 0.148, 0.109, 0.121, 0.137, 0.134, 0.136, 0.159, 0.127 |
| tce_dikco_mdec | float64 | 59 | 1.3 | 4426 | -0.1298, 0.1514, -0.1165, -0.0743, -0.2703, -0.171, 0.1023, -1.5551, 0.3132, -0… |
| tce_dikco_mra_err | float64 | 59 | 1.3 | 1106 | 0.0678, 0.112, 0.104, 0.106, 0.108, 0.184, 0.136, 0.121, 0.103, 0.12 |
| tce_dikco_mra | float64 | 59 | 1.3 | 4427 | 0.4882, -0.192, -0.44, -0.418, 0.1435, -0.1259, -0.0977, -0.2069, -0.182, -0.17… |
| tce_dikco_msky_err | float64 | 59 | 1.3 | 1165 | 0.105, 0.134, 0.146, 0.115, 0.142, 0.0678, 0.116, 0.101, 0.108, 0.204 |
| tce_dikco_msky | float64 | 59 | 1.3 | 4394 | 0.3236, 0.1301, 0.3614, 5.4204, 0.2459, 0.8321, 0.3427, 0.3796, 0.9245, 0.3261 |
| tce_fwm_stat | float64 | 50 | 1.1 | 4428 | 10.791, 12.32, 2.2416, 12.93, 22.234, 18.223, 4.4818, 9.119, 10.275, 1.2303 |
| tce_fwm_sra_err | float64 | 47 | 1.04 | 1379 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| tce_fwm_sra | float64 | 47 | 1.04 | 4429 | 19.1799, 18.8834, 19.8222, 19.9102, 18.8806, 19.3354, 19.5788, 18.9961, 19.853,… |
| tce_fwm_sdec_err | float64 | 47 | 1.04 | 1378 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0002 |
| tce_fwm_sdec | float64 | 47 | 1.04 | 4477 | 44.1058, 46.9037, 48.5999, 46.8999, 42.0705, 40.4405, 51.3209, 41.1113, 46.8998… |
| tce_fwm_prao_err | float64 | 41 | 0.91 | 1546 | 0.0002, 0.0001, 0.0001, 0.0001, 0.0002, 0.0001, 0.0001, 0.0002, 0.0001, 0.0001 |
| tce_fwm_prao | float64 | 41 | 0.91 | 4155 | 0.0002, 0.0002, -0.0002, -0.0002, 0.0003, -0.0001, 0.0001, 0.0002, -0.0004, -0.… |
| tce_fwm_pdeco_err | float64 | 39 | 0.86 | 1572 | 0.0001, 0.0001, 0.0002, 0.0001, 0.0001, 0.0001, 0.0002, 0.0001, 0.0001, 0.0001 |
| tce_fwm_pdeco | float64 | 39 | 0.86 | 4177 | 0.0001, 0.0001, -0.0001, 0.0002, -0.0001, -0.0002, 0.0001, -0.0001, -0.0003, -0… |
| tce_fwm_srao_err | float64 | 30 | 0.66 | 1470 | 1.05, 1.16, 1.01, 1.08, 1.12, 1.17, 1.19, 1.02, 1.09, 1.03 |
| tce_fwm_srao | float64 | 30 | 0.66 | 4173 | 0.1134, 0.3874, -0.7306, 0.2108, -1.735, 1.025, -0.3125, 1.228, 1.633, 1.674 |
| tce_fwm_sdeco_err | float64 | 30 | 0.66 | 1454 | 1.06, 1.02, 1.01, 1.03, 1.18, 1.19, 1.23, 1.16, 1.08, 1.2 |
| tce_fwm_sdeco | float64 | 30 | 0.66 | 4148 | -1.205, 0.116, 0.5865, 0.1089, -0.401, 0.279, -0.1733, -1.132, 1.029, 1.04 |
| tce_bin_oedp_stat | float64 | 20 | 0.44 | 4038 | 0.0, 2.323, 1.12, 1.4, 1.694, 1.079, 0.1348, 1.088, 0.134, 1.232 |
| tce_model_snr | float64 | 20 | 0.44 | 3272 | 12.36, 13.26, 11.05, 14.3, 10.32, 20.55, 10.03, 11.93, 11.1, 14.53 |
| tce_model_dof | float64 | 20 | 0.44 | 3709 | 6414.0, 12410.0, 1546.0, 1784.0, 2866.0, 1999.0, 1508.0, 13860.0, 10040.0, 1922… |
| tce_model_chisq | float64 | 20 | 0.44 | 3710 | 3116.0, 1570.0, 1437.0, 2033.0, 3394.0, 2685.0, 2020.0, 1352.0, 1300.0, 3371.0 |
| tce_time0bk_err | float64 | 20 | 0.44 | 4498 | 0.0021, 0.0026, 0.0019, 0.0017, 0.0033, 0.0014, 0.0015, 0.0015, 0.0046, 0.0011 |
| tce_impact_err | float64 | 20 | 0.44 | 4148 | 0.1125, 16.09, 11.02, 17.09, 1.847, 1.999, 4.127, 1.069, 1.383, 1.233 |
| tce_duration_err | float64 | 20 | 0.44 | 3775 | 0.1271, 0.1993, 0.1143, 0.1889, 0.1913, 0.1108, 0.1765, 0.1327, 0.4314, 0.1342 |
| tce_ingress_err | float64 | 20 | 0.44 | 3783 | 1.159, 0.1873, 0.6862, 1.253, 1.073, 0.1144, 0.397, 0.2476, 0.6194, 0.1588 |
| tce_depth_err | float64 | 20 | 0.44 | 3472 | 14.72, 10.31, 11.12, 10.2, 11.36, 34.08, 11.46, 11.01, 10.85, 13.65 |
| tce_period_err | float64 | 20 | 0.44 | 4497 | 0.0, 0.0015, 0.0, 0.0001, 0.0, 0.0002, 0.0, 0.0001, 0.0001, 0.0 |
| tce_ror_err | float64 | 20 | 0.44 | 4507 | 0.0, 0.0001, 0.0004, 0.0013, 0.0009, 0.0002, 0.0001, 0.0001, 0.0, 0.0002 |
| tce_dor_err | float64 | 20 | 0.44 | 4506 | 15.4633, 3.2634, 3.1481, 29.5689, 8.0624, 12.772, 1.5819, 15.2052, 69.9213, 34.… |
| tce_incl_err | float64 | 20 | 0.44 | 4009 | 13.03, 11.26, 11.56, 14.33, 16.37, 13.21, 17.14, 11.91, 14.0, 12.24 |
| tce_rsnrmes | float64 | 20 | 0.44 | 1121 | 1.053, 1.042, 1.061, 1.038, 1.06, 1.052, 1.046, 1.054, 1.04, 1.058 |
| boot_fap | float64 | 13 | 0.29 | 3272 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| boot_mesthresh | float64 | 13 | 0.29 | 3619 | 7.2991, 7.3692, 7.361, 7.3849, 7.3794, 7.5611, 7.359, 7.5634, 7.409, 7.2887 |
| boot_mesmean | float64 | 13 | 0.29 | 4448 | -0.1057, -0.1105, -0.1097, -0.0102, -0.1682, -0.2111, -0.1319, -0.1562, -1.0058… |
| boot_messtd | float64 | 13 | 0.29 | 1931 | 1.0545, 1.0673, 1.053, 1.0601, 1.0549, 1.076, 1.0551, 1.0621, 1.0593, 1.058 |
| tce_num_transits | float64 | 1 | 0.02 | 979 | 7.0, 11.0, 31.0, 8.0, 4.0, 34.0, 16.0, 9.0, 67.0, 10.0 |
| ra | float64 | 0 | 0 | 3596 | 297.1151, 287.698, 287.8971, 297.8424, 291.1119, 295.7661, 286.54, 283.2128, 28… |
| dec | float64 | 0 | 0 | 3595 | 43.3546, 41.9091, 49.4373, 46.5743, 40.4961, 50.3365, 40.6378, 40.9193, 39.9788… |
| tce_max_sngle_ev | float64 | 0 | 0 | 3617 | 10.05, 10.41, 4.766, 6.471, 10.39, 11.4, 10.72, 11.77, 10.18, 11.5 |
| tce_max_mult_ev | float64 | 0 | 0 | 3231 | 10.7, 11.47, 12.2, 11.58, 10.72, 11.85, 13.23, 13.97, 11.69, 17.86 |
| tce_time0bk | float64 | 0 | 0 | 3835 | 132.133, 132.244, 131.629, 132.095, 132.247, 133.761, 131.65, 132.646, 132.368,… |
| tce_impact | float64 | 0 | 0 | 3316 | 0.9, 0.1, 0.7, 0.5, 1.0, 0.3, 0.9001, 0.8998, 0.7002, 0.8997 |

(24 more rows not shown)

</details>

### Target distribution

| disposition | count | pct |
|---|---|---|
| planet candidate | 3591 | 79.32 |
| astrophysical false positive | 936 | 20.68 |

### Numeric features

<details>
<summary>Show the table (82 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| ra | 4527 | 291.759 | 4.89038 | 279.856 | 301.721 |
| dec | 4527 | 43.9843 | 3.60065 | 36.5774 | 52.2203 |
| tce_plnt_num | 4527 | 1.31875 | 0.686824 | 1 | 6 |
| tce_num_transits | 4526 | 271.254 | 403.343 | 3 | 2654 |
| tce_max_sngle_ev | 4527 | 24.6363 | 104.368 | 2.525 | 4480 |
| tce_max_mult_ev | 4527 | 127.609 | 537.793 | 7.127 | 18290 |
| tce_fwm_sra_err | 4480 | 1.44185e-05 | 1.18989e-05 | 1.81e-08 | 0.000201 |
| tce_fwm_sra | 4480 | 19.4502 | 0.325879 | 18.657 | 20.1148 |
| tce_fwm_sdec_err | 4480 | 0.000155026 | 0.000127279 | 1.46e-07 | 0.00229 |
| tce_fwm_sdec | 4480 | 43.9808 | 3.60074 | 36.5769 | 52.2235 |
| tce_fwm_srao_err | 4497 | 0.559574 | 0.46924 | 0.000613 | 7.55 |
| tce_fwm_srao | 4497 | 0.193487 | 13.1153 | -296.6 | 336.1 |
| tce_fwm_sdeco_err | 4497 | 0.559387 | 0.459133 | 0.000525 | 8.24 |
| tce_fwm_sdeco | 4497 | 0.0396466 | 20.8344 | -274.6 | 1053 |
| tce_fwm_prao_err | 4486 | 0.00150157 | 0.0286412 | 7.25e-06 | 1.43 |
| tce_fwm_prao | 4486 | 0.000297888 | 0.0176403 | -0.2 | 1.003 |
| tce_fwm_pdeco_err | 4488 | 0.00196675 | 0.0382192 | 1.06e-05 | 1.84 |
| tce_fwm_pdeco | 4488 | 5.76474e-05 | 0.0146255 | -0.7425 | 0.2808 |
| tce_fwm_stat | 4477 | 4428.33 | 112789 | 0.002493 | 7.3685e+06 |
| tce_dicco_mdec_err | 4458 | 0.332923 | 0.30728 | 0.0667 | 3.61 |
| tce_dicco_mdec | 4458 | 0.000497806 | 1.89564 | -15.764 | 22.676 |
| tce_dicco_mra_err | 4458 | 0.319818 | 0.302548 | 0.0667 | 4.16 |
| tce_dicco_mra | 4458 | 0.0476073 | 1.82926 | -14.765 | 15.121 |
| tce_dicco_msky_err | 4458 | 0.367273 | 0.343008 | 0.0667 | 4.11 |
| tce_dicco_msky | 4458 | 1.25805 | 2.31492 | 0.00048785 | 22.707 |
| tce_dikco_mdec_err | 4468 | 0.325036 | 0.3085 | 0.0667 | 4.85 |
| tce_dikco_mdec | 4468 | -0.0321338 | 1.7983 | -13.892 | 20.752 |
| tce_dikco_mra_err | 4468 | 0.310987 | 0.289872 | 0.0667 | 4.12 |
| tce_dikco_mra | 4468 | 0.0260874 | 1.79624 | -14.806 | 13.734 |
| tce_dikco_msky_err | 4468 | 0.352066 | 0.328246 | 0.0667 | 4.3 |
| tce_dikco_msky | 4468 | 1.21121 | 2.23489 | 0.0040212 | 20.79 |
| tce_bin_oedp_stat | 4507 | 20.5362 | 624.452 | 0 | 31740 |
| tce_full_conv | 4527 | 0.995582 | 0.0663279 | 0 | 1 |
| tce_model_snr | 4507 | 106.598 | 356.534 | 2.221e-06 | 9386 |
| tce_model_dof | 4507 | 6101.71 | 6634.98 | 57.49 | 42940 |
| tce_model_chisq | 4507 | 5364.85 | 6978.23 | 52.15 | 231000 |
| tce_time0bk_err | 4507 | 2.32333 | 149.752 | 4.22887e-06 | 10045.3 |
| tce_time0bk | 4527 | 145.084 | 31.0355 | 131.505 | 491.067 |
| tce_impact_err | 4507 | 132.917 | 1285.51 | 0.0002582 | 38570 |
| tce_impact | 4527 | 0.52265 | 0.3044 | 3.397e-06 | 1 |
| tce_duration_err | 4507 | 38.5265 | 2455.49 | 0.0006177 | 164700 |
| tce_duration | 4527 | 4.14137 | 3.27362 | 0.5462 | 52.52 |
| tce_ingress_err | 4507 | 2.90305 | 53.8644 | 0.0007896 | 2849 |
| tce_ingress | 4527 | 0.529584 | 2.40138 | 0.000138 | 98.85 |
| tce_depth_err | 4507 | 63.4723 | 954.394 | 0.5023 | 39800 |
| tce_depth | 4527 | 2325.73 | 7865.42 | 2.224e-05 | 184600 |
| tce_period_err | 4507 | 0.0187744 | 0.894812 | 2.14546e-08 | 49.0387 |
| tce_period | 4527 | 27.533 | 53.4965 | 0.503198 | 550.858 |
| tce_ror_err | 4507 | 0.0109598 | 0.0302594 | 2.13098e-05 | 1.80384 |
| tce_ror | 4527 | 0.0324761 | 0.0403884 | 5.85635e-06 | 0.402503 |
| tce_dor_err | 4507 | 99.3827 | 593.868 | 0.00168328 | 29843 |
| tce_dor | 4527 | 34.7023 | 59.5638 | 1.02176 | 1371.88 |
| tce_incl_err | 4507 | 677.218 | 16468.5 | 0.0003624 | 1.062e+06 |
| tce_incl | 4527 | 86.682 | 5.85923 | 13.66 | 90 |
| tce_robstat | 4527 | 154.565 | 716.549 | 6.815 | 26620 |
| tce_dof2 | 4527 | 264.312 | 396.053 | 2 | 2621 |
| tce_dof1 | 4527 | 3449.07 | 5148.75 | 39 | 34090 |
| tce_chisq2 | 4527 | 5845.22 | 117465 | 0.3653 | 7e+06 |
| tce_chisq1 | 4527 | 64643 | 1.29039e+06 | 18.64 | 7.905e+07 |
| tce_mesmad | 4527 | 0.852537 | 2.78378 | 0.3554 | 184.4 |

(22 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| disposition | 1 | planet candidate | 3591 | 79.32 |
| disposition | 2 | astrophysical false positive | 936 | 20.68 |
| tce_quarters | 1 | 11111111111111111 | 3042 | 67.2 |
| tce_quarters | 2 | 00011111111111111 | 292 | 6.45 |
| tce_quarters | 3 | 11111101110111011 | 222 | 4.9 |
| tce_quarters | 4 | 11111011101110111 | 208 | 4.59 |
| tce_quarters | 5 | 11111110111011101 | 149 | 3.29 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
