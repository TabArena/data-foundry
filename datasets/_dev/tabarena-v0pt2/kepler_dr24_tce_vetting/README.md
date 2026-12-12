---
report_format: data-foundry-report-v2
unique_name: kepler_dr24_tce_vetting
container_format: 2
checksum: v2:4dbd22c098f0ff33a472a6e8b8d2932f2ba876303d57d2ae339848097ac08a4a
build: null
build_stale: false
raw_files:
  q1_q17_dr24_tce.csv: 7303abe76f10e9cb46cff8ff06b38141d35f64be45881caacf4788c6978d39c0
  kic10_dr24_stars.csv: d2e1e97472c81e9ac606a062bd18afaeb6dcebdeced01dfbc6e8b50f58f91bae
  q1_q17_dr25_tce_bootstrap.csv: 779c36adf596962e2e5ddee148f882582c1753196dc067d7649b53c38a4eb0d8
  koi_q1_q12_koi.csv: dcf8d1169187546962fa1163f5f62ee8f5a5713d2308936aaf19d367153f6dbd
  koi_q1_q16_koi.csv: ea92f579a23c54f6808ae2f12944b8a57cb5000d5ed4e3b508a3f9a9d6144a66
  koi_q1_q17_dr24_koi.csv: ce10997776de2b41610a2c228866bb6e443522e49f1b58044ce67d8558a7e0dd
  koi_cumulative.csv: 95e6549270f831557189094469db0c312b6d07845edc77faf4609bd66b6d35cc
data:
  n_rows: 4988
  n_features: 82
  dtypes:
    category: 2
    float64: 76
    int64: 6
  n_test_dataset_rows: null
task:
  target: disposition
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: disposition
  time_on: null
  group_on: kepid
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 4040
    test_groups_per_fold:
      min: 1341
      max: 1351
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'The source scores the random forest out-of-bag on random TCEs (KSCI-19091
    section 8.1), which leaves the other TCEs of an eclipsing binary in training;
    Shallue and Vanderburg 2018 split TCEs at random too. Whole stars are held out
    here. Twins across stars (the same period within 0.01% and epoch within 2 hours
    on another star, one contaminating signal) crossed the star split: on the 15,737
    labelled TCEs, 16.2% of the test TCEs had a twin in training and holding out whole
    families of twins raised the log loss from 0.260 to 0.340 (untuned LightGBM, grouped
    3-fold). Since 2026-12-12 the false positives in a family across stars are dropped
    (the eclipsing-binary contaminator match set them or may have), and so are the
    false positives no KOI backs; the 138 TCEs still in a family across stars are
    planet candidates and non-transiting TCEs whose twins are not shipped but for
    16, so about 0.1% of the test TCEs have a twin in training and the star split
    needs no family grouping. Every test fold of the 9 splits holds at least 90 TCEs
    of each class.'
  n_train:
    min: 3308
    max: 3341
  n_test:
    min: 1647
    max: 1680
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    task_group_labels_mismatch: 'The label is per TCE: 29 of the 648 stars with two
      or more shipped TCEs carry two classes. A star''s TCEs often share one class:
      most multi-TCE stars are multi-planet systems of candidates, an eclipsing binary
      leaves several TCEs at related periods (470 shipped TCEs have a sibling within
      1% in period), and the non-transiting labels left after the 2026-12-09 drop
      are few (319).'
decisions: []
---

# kepler_dr24_tce_vetting

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `disposition`, scored with `log_loss` on grouped splits by `kepid`. 4,988 rows and 82 features. Source: GOV Website (2015).

Not built yet. The current definition gives checksum `v2:4dbd22c098f0ff33a472a6e8b8d2932f2ba876303d57d2ae339848097ac08a4a`.

## In brief

**Question.** Is a periodic dip that Kepler's pipeline found in a star's light a planet candidate, an astrophysical false positive such as an eclipsing binary, or an instrumental or noise artefact?

**Use case.** The Kepler vetting team triages the threshold-crossing events of a pipeline run from the pipeline's fit and diagnostic statistics, so that only planet candidates go on to follow-up and occurrence-rate studies (McCauliff et al. 2015; the DR24 Autovetter, Catanzarite 2015).

**One row.** One threshold-crossing event of the Q1-Q17 DR24 run (data of 2009-2013): its transit fit, the star's pre-mission catalogue parameters, the light-curve, centroid and bootstrap statistics and summaries of the star's other events; 4,988 labelled events on 4,040 stars.

**Predicted.** The Autovetter's training label: planet candidate, astrophysical false positive or non-transiting phenomenon, set by the human vetting team; the events whose label a rule on the same statistics set, or may have set, are left out.

**Known at prediction time.** Everything the pipeline reports for the event when the run is delivered, the star's parameters from the pre-mission Kepler Input Catalog, and summaries of the star's other events of the run, which we compute over all its events, labelled or not; a model reads one event at a time.

**What the test data stands for.** Whole stars are held out with all their events, so the test data stands for events on stars whose signals were never vetted.

**Our changes to the source.** We dropped the Autovetter's outputs, the count of the star's vetted objects and the run's stellar parameters with the columns computed from them (they carry the follow-up of vetted stars), added the star's pre-mission catalogue parameters, the number of its events and four summaries of its other events, turned placeholders into missing values, and left out every label a rule set or may have set.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what the vetters had, with the star's parameters from before the mission, but the labels come from earlier, brighter vetting campaigns, only the 1,069 false positives a KOI disposition backs and 319 non-transiting labels are left, and most of the Autovetter's eclipsing-binary and contamination statistics are not in the table.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/kepler_dr24_tce_vetting.md`](../../../../curation/records/kepler_dr24_tce_vetting.md)
- The original source: <https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr24_tce>
- A part of the data (Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run): <https://archive.stsci.edu/kepler/kic10/search.php>
- A part of the data (Q1-Q17 DR25 TCE table, the 9.3 pipeline's bootstrap (to find the bootstrap rule's labels)): <https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr25_tce>
- A part of the data (KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, period and epoch of every KOI (to find the false positives no KOI disposition backs)): <https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html>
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

The DR25 TCE table's ephemeris and bootstrap columns (34,032 rows, 2026-12-09):

curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/q1_q17_dr25_tce_bootstrap.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid,tce_plnt_num,tce_period,tce_time0bk,tce_duration,boot_fap,tce_max_mult_ev+from+q1_q17_dr25_tce&format=csv"

The star, period and epoch of every KOI in the archive's four KOI tables (2026-12-12; Q1-Q12 5,855 rows,
Q1-Q16 7,348, Q1-Q17 DR24 7,470, cumulative 9,564; the cumulative table is updated, the others are closed),
one file each:

for t in q1_q12_koi q1_q16_koi q1_q17_dr24_koi cumulative; do curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/koi_${t}.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid,kepoi_name,koi_period,koi_time0bk+from+${t}&format=csv"; done
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `q1_q17_dr24_tce.csv` | GOV Website publication | 22,537,047 |  | `7303abe76f10e9cb` |
| `kic10_dr24_stars.csv` | Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run | 469,935 |  | `d2e1e97472c81e9a` |
| `q1_q17_dr25_tce_bootstrap.csv` | Q1-Q17 DR25 TCE table, the 9.3 pipeline's bootstrap (to find the bootstrap rule's labels) | 1,670,292 |  | `779c36adf596962e` |
| `koi_q1_q12_koi.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, period and epoch of every KOI (to find the false positives no KOI disposition backs) | 244,108 |  | `dcf8d11691875469` |
| `koi_q1_q16_koi.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, period and epoch of every KOI (to find the false positives no KOI disposition backs) | 305,340 |  | `ea92f579a23c54f6` |
| `koi_q1_q17_dr24_koi.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, period and epoch of every KOI (to find the false positives no KOI disposition backs) | 312,145 |  | `ce10997776de2b41` |
| `koi_cumulative.csv` | KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, period and epoch of every KOI (to find the false positives no KOI disposition backs) | 396,973 |  | `95e6549270f83155` |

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
| data_tags | Non-IID, Grouped, RetrospectiveFillIn |
| reference | catanzarite2015autovetter |
| part: Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run | GOV Website (2011): https://archive.stsci.edu/kepler/kic10/search.php; license: No licence stated; MAST asks for an acknowledgement |
| part: Q1-Q17 DR25 TCE table, the 9.3 pipeline's bootstrap (to find the bootstrap rule's labels) | GOV Website (2017): https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr25_tce; license: No licence stated; the NASA Exoplanet Archive asks for its acknowledgement and a citation of Christiansen et al. 2025 |
| part: KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, period and epoch of every KOI (to find the false positives no KOI disposition backs) | GOV Website (2015): https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html; license: No licence stated; the NASA Exoplanet Archive asks for its acknowledgement and a citation of Christiansen et al. 2025 |
| rows x columns | 4,988 x 84 |
| task.target | disposition |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | disposition |
| task.group_on | kepid |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | McCauliff et al. 2015 (ApJ 806, 6, section 5) and the DR24 Autovetter document (KSCI-19091 section 8, tables 2-4) report a confusion matrix and the overall and per-class error rates of the random forest's out-of-bag predictions: several threshold metrics on the maximum-posterior class, without one chosen or a cost of each confusion (MET-6, MET-7). Shallue and Vanderburg 2018 score a binary planet-or-not framing of the same labels by ROC AUC, another task. So the fallback for three classes, log_loss on the class probabilities, which the Autovetter's posteriors also are (MET-8). |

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

The first 5 of 4,988 rows of the final frame (random rows: the frame is shuffled); 12 of 84 columns, the target first. Cells are cut at 40 characters.

| disposition | ra | dec | kepid | tce_plnt_num | tce_num_transits | tce_max_sngle_ev | tce_max_mult_ev | tce_fwm_sra_err | tce_fwm_sra | tce_fwm_sdec_err | tce_fwm_sdec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| planet candidate | 296.623 | 49.9792 | 11773328 | 1 | 156 | 6.933 | 36.21 | 9.19e-06 | 19.7749 | 9.08e-05 | 49.9792 |
| astrophysical false positive | 288.032 | 46.8276 | 9943435 | 1 | 1718 | 7.463 | 26.2 | 1.43e-05 | 19.2022 | 0.000123 | 46.8265 |
| planet candidate | 296.683 | 42.9679 | 7380537 | 1 | 499 | 165.3 | 2112 | 1.29e-07 | 19.7789 | 1.32e-06 | 42.968 |
| planet candidate | 297.279 | 43.724 | 7977197 | 1 | 68 | 13.2 | 71.17 | 4.84e-06 | 19.8186 | 4.67e-05 | 43.7241 |
| astrophysical false positive | 296.059 | 39.6136 | 4579313 | 2 | 503 | 3.749 | 12.04 | 1.85e-05 | 19.7386 | 0.000238 | 39.6237 |

## Curation notes

We start with the Q1-Q17 DR24 threshold-crossing-event (TCE) table of the NASA Exoplanet Archive
(`q1_q17_dr24_tce`, 20,367 TCEs on 12,669 stars, 158 columns, last updated 2015-01-15), the one file of the
release, read whole, with two more files: the pre-mission Kepler Input Catalog values of its stars (MAST) and
the DR25 table's bootstrap false-alarm rates, used only to find the labels the bootstrap rule set. The
column meanings are the archive's (API_tce_columns.html); the labels and how they
were built are the Autovetter document (Catanzarite 2015, KSCI-19091-001, sections 3 and 6).

- Prediction point: the pipeline run is delivered (Data Validation has reported every TCE of the run with its
  fits and diagnostics), and the vetting team decides which TCEs become planet candidates. Every feature kept
  is a pipeline output of that run, a pre-mission catalogue value of the star, or computed from them.
- Target: `av_training_set` renamed `disposition`, with the classes in words. The training set holds 15,737
  TCEs (planet candidate 3,600, astrophysical false positive 9,596, non-transiting phenomenon 2,541); the
  4,630 `UNK` TCEs, which it does not hold, are dropped: they are the events the use case classifies, and
  carry no label. After the rule-made rows below, 4,988 TCEs on 4,040 stars ship (planet candidate 3,600,
  astrophysical false positive 1,069, non-transiting phenomenon 319; smallest class per test fold 90). Figures
  dated "before the rule-made drop" were measured on the 15,737, figures dated "before the 2026-12-09
  changes" on the 14,348 TCEs after the first drop, figures dated "before the twin drop" on the 12,488 TCEs
  shipped from 2026-12-09, figures dated "before the KOI drop" on the 10,097 TCEs left by the twin drop.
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
- Dropped, identifiers and constants: `kepid` is kept as the group (never a feature); the two links to the
  DV reports (`tce_datalink_dvr`, `tce_datalink_dvs`, paths that hold the star's id); the release name, the
  update date, the transit and limb-darkening model names and the eccentricity and periastron, which the fit
  holds at 0; 38 columns of the DR25 table that are empty for every DR24 row (trapezoid fit, weak-secondary
  test, albedo and temperature statistics, rolling-band counts, rogue flag).
- Dropped, `tce_time0` and `tce_time0_err`: the transit epoch in BJD, `tce_time0bk` plus 2,454,833 days
  rounded to 50 distinct values, and its error, a copy of `tce_time0bk_err`.
- Proxy missing values (CLEAN-10; counts among the 4,988 shipped TCEs): where the transit fit failed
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
  region, 541 without a DR25 match); 319 stay, all with both bootstraps under 1e-11 and outside the MES and RR
  Lyrae regions; 1,350 stars lose all their labelled TCEs. The eclipsing-binary contaminator match (1,437 false
  positives in the source) is the fourth rule; its rows go with the twins across stars below. The other
  labels are the vetting team's: TCERT's planet candidates and false positives of the Q1-Q12 and Q1-Q16
  catalogues (each event looked at by two or more vetters; the Q1-Q16 centroid tests were run by an
  automatic rule system and audited by vetters where it could not decide), the events TCERT's vetters called
  "not KOIs" in Q1-Q12, and the KOIs TCERT flagged not transit-like.
- Selection: the labelled TCEs are the brighter, earlier-vetted ones (median MES 21.2 for the shipped
  TCEs against 9.6 for the 4,630 unlabelled; a classifier tells the labelled from the unlabelled apart at ROC
  AUC 0.898, grouped by star, before the rule-made drop), and the
  Autovetter calls 78% of the unlabelled non-transiting. The test folds stand for the labelled population.
- The number format alone (decimals written) tells the classes apart at ROC AUC 0.929 (leak probe 17,
  before the rule-made drop), but
  the archive writes four significant digits, so the decimals follow the value's magnitude: the values with
  the significant digits added score as the values alone (macro ROC AUC 0.973 both, LightGBM grouped
  3-fold). No class-dependent recording.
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
  was not searched stay. 138 shipped TCEs still sit in a family across stars (96 planet candidates, 42
  non-transiting; their twins are unlabelled or dropped), 16 of them with a shipped twin; 0.1% of the test
  TCEs have a twin in training (3 star-grouped folds x 3 seeds). Before the drop, 3,063 labelled TCEs had a
  labelled twin with 99.1% label agreement (before the rule-made drop). Untuned LightGBM, 3 star-grouped
  folds x 3 seeds: 0.1699 log loss before the drop, 0.1778 after (macro ROC AUC 0.993 and 0.995).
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
- Row context and sibling summaries (curator's decision, 2026-12-09): a model reads one TCE at a time
  (`context="none"`), so it cannot count a test star's shipped TCEs against `tce_count_on_star` or
  `tce_plnt_num` and learn how many went unlabelled or were dropped (825 shipped TCEs sit on a star with a
  TCE we do not ship: 23.8% planet candidates against 81.8% on the other stars). What a vetter reads off the
  star's other TCEs is shipped instead, computed in `_clean` over all 20,367 TCEs of the run, labelled or not,
  before any row is dropped: `sibling_nearest_period_log_ratio` (the log period ratio of the star's TCE
  nearest in period), `sibling_nearest_period_ratio_offset` (that ratio's distance to a whole number, as a
  share of the ratio), `sibling_nearest_mes_ratio` (that TCE's MES over this one's) and
  `siblings_within_1pct_period` (the star's TCEs within 1% in period); the number of the star's other TCEs is
  `tce_count_on_star` minus one. Missing (0 for the count) on the 2,692 shipped TCEs of single-TCE stars. Two
  TCEs at one period are an eclipsing binary's primary and secondary or its residuals, which the vetters call
  false positives: 463 of the 470 shipped TCEs with a sibling within 1% are false positives, all backed by a
  KOI disposition (5,450 of 5,457 before the KOI drop; the Autovetter's first attribute is the same
  comparison). 3 star-grouped folds x 3 seeds, log loss without / with the summaries: untuned LightGBM 0.3731
  / 0.3133, logistic regression 0.256 / 0.214, a depth-3 tree 0.352 / 0.317; before the KOI drop LightGBM
  0.2922 / 0.1778, before the twin drop 0.2552 / 0.1699 (the unlabelled-sibling count then added nothing over
  them, 0.1697, and dropping `tce_count_on_star` changed nothing, 0.1698).
- Time basis: RetrospectiveFillIn: one pipeline run (Q1-Q17 DR24, Kepler data of May 2009 to May 2013, table of 2015-01-15) whose 20,367 events the Autovetter classifies at once, 15,737 with training labels (4,988 shipped) and 4,630 without; the table dates no event, and 72% of the unlabelled events sit on stars with no labelled event. Not tested: a later run or another mission (DR25, K2, TESS), and the drift from the bright, early-vetted labelled events to the faint unlabelled ones. The labels come from two vetting campaigns (Q1-Q12 and Q1-Q16) that the table cannot key, so the rows have no temporal order (at most one window under the temporal-split rules); DR25 re-processes the same quarters.

## Splits

Repeated 3-fold cross-validation keeping each group of `kepid` whole (shuffled group k-fold, a new draw per repeat), stratified on `disposition`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 4,988 rows (SPLIT-33).

The source scores the random forest out-of-bag on random TCEs (KSCI-19091 section 8.1), which leaves the other TCEs of an eclipsing binary in training; Shallue and Vanderburg 2018 split TCEs at random too. Whole stars are held out here. Twins across stars (the same period within 0.01% and epoch within 2 hours on another star, one contaminating signal) crossed the star split: on the 15,737 labelled TCEs, 16.2% of the test TCEs had a twin in training and holding out whole families of twins raised the log loss from 0.260 to 0.340 (untuned LightGBM, grouped 3-fold). Since 2026-12-12 the false positives in a family across stars are dropped (the eclipsing-binary contaminator match set them or may have), and so are the false positives no KOI backs; the 138 TCEs still in a family across stars are planet candidates and non-transiting TCEs whose twins are not shipped but for 16, so about 0.1% of the test TCEs have a twin in training and the star split needs no family grouping. Every test fold of the 9 splits holds at least 90 TCEs of each class.

3 repeat(s) x 3 fold(s) with seed 4267; train 3,308 to 3,341 rows, test 1,647 to 1,680 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 3338 | 1650 |
| 0 | 1 | 3330 | 1658 |
| 0 | 2 | 3308 | 1680 |
| 1 | 0 | 3339 | 1649 |
| 1 | 1 | 3324 | 1664 |
| 1 | 2 | 3313 | 1675 |
| 2 | 0 | 3315 | 1673 |
| 2 | 1 | 3320 | 1668 |
| 2 | 2 | 3341 | 1647 |

## Group structure

One group is a target star (its Kepler Input Catalog id): 4,040 stars hold the 4,988 shipped TCEs, 3,392 with one and 648 with 2 to 6. TCEs of one star share the star's parameters, light curve and pixels, and an eclipsing binary leaves its primary, its secondary and their residuals as several TCEs at related periods, which the Autovetter labels alike (KSCI-19091 section 6.2). 72% of the 4,630 TCEs the Autovetter classified without a label sit on stars with no labelled TCE, so the use case meets new stars. Each TCE is one prediction, made from its own row (`context="none"`): the pipeline has reported every TCE of the star by then, and the row carries their count, its detection order and summaries of the star's other TCEs computed over the whole run, so no model reads the other test rows of a star.

| field | value |
|---|---|
| group column | `kepid` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 4,040 |
| rows per group (min / median / max) | 1 / 1.0 / 6 |
| largest group | 0.1% of the rows |
| test groups per fold | 1,341 to 1,351 |
| groups of two or more rows with a single label | 95.5% |
| nearest neighbour in the same group | 5.4% of the rows (chance: 0.0%) |
| label variance explained by the group | 0.99 (shuffled groups: 0.81) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `task_group_labels_mismatch`: The label is per TCE: 29 of the 648 stars with two or more shipped TCEs carry two classes. A star's TCEs often share one class: most multi-TCE stars are multi-planet systems of candidates, an eclipsing binary leaves several TCEs at related periods (470 shipped TCEs have a sibling within 1% in period), and the non-transiting labels left after the 2026-12-09 drop are few (319).

## Data checks

### Feature summary

<details>
<summary>Show the table (84 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| tce_quarters | category | 0 | 0 | 109 | 11111111111111111, 00011111111111111, 11111011101110111, 11111101110111011, 111… |
| disposition | category | 0 | 0 | 3 | planet candidate, astrophysical false positive, non-transiting phenomenon |
| sibling_nearest_period_log_ratio | float64 | 2692 | 53.97 | 2192 | 0.0, -0.6931, -0.8667, 0.7661, 0.4156, 0.6372, -1.3532, 0.0, 0.7971, 0.8481 |
| sibling_nearest_period_ratio_offset | float64 | 2692 | 53.97 | 1719 | 0.0, 0.1931, 0.116, 0.0166, 0.1839, 0.3171, 0.1705, 0.2613, 0.2416, 0.1403 |
| sibling_nearest_mes_ratio | float64 | 2692 | 53.97 | 2295 | 1.0, 1.0952, 4.1573, 2.7376, 2.532, 0.4395, 1.0252, 0.3004, 0.9317, 2.5264 |
| kic_teff | float64 | 265 | 5.31 | 1938 | 5675.0, 5491.0, 5503.0, 5725.0, 5714.0, 5737.0, 5868.0, 5634.0, 5812.0, 5615.0 |
| kic_logg | float64 | 265 | 5.31 | 1058 | 4.587, 4.519, 4.511, 4.465, 4.549, 4.539, 4.475, 4.388, 4.566, 4.334 |
| kic_feh | float64 | 265 | 5.31 | 1084 | -0.052, -0.191, -0.081, -0.165, -0.12, -0.098, -0.046, -0.068, -0.051, -0.145 |
| kic_radius | float64 | 265 | 5.31 | 1293 | 0.927, 0.888, 1.015, 0.916, 0.89, 0.906, 0.748, 0.82, 0.948, 0.935 |
| kic_planet_radius | float64 | 265 | 5.31 | 4723 | 2.9434, 0.9595, 10.3633, 3.37, 1.0323, 2.1249, 12.5381, 1.386, 1.3645, 11.7989 |
| tce_dicco_mdec_err | float64 | 85 | 1.7 | 1158 | 0.0668, 0.067, 0.0669, 0.115, 0.0672, 0.107, 0.0671, 0.128, 0.109, 0.0674 |
| tce_dicco_mdec | float64 | 85 | 1.7 | 4862 | 0.4054, 1.8042, -0.1954, -0.2299, 0.1366, -0.2262, 0.145, -0.4385, -0.2177, 0.1… |
| tce_dicco_mra_err | float64 | 85 | 1.7 | 1170 | 0.0668, 0.0669, 0.067, 0.121, 0.114, 0.102, 0.101, 0.104, 0.107, 0.109 |
| tce_dicco_mra | float64 | 85 | 1.7 | 4859 | 1.1754, 0.1283, -0.266, -0.0777, -0.1943, -0.1371, 0.2839, 0.3394, 0.392, 0.5449 |
| tce_dicco_msky_err | float64 | 85 | 1.7 | 1198 | 0.0668, 0.0669, 0.067, 0.149, 0.136, 0.101, 0.102, 0.113, 0.0671, 0.115 |
| tce_dicco_msky | float64 | 85 | 1.7 | 4821 | 1.2118, 0.2086, 0.3345, 0.1707, 0.2817, 0.4851, 0.3346, 1.1681, 0.3726, 0.131 |
| tce_fwm_stat | float64 | 81 | 1.62 | 4834 | 10.791, 11.669, 1.6763, 17.7, 13.016, 23.195, 9.119, 16.206, 11.819, 5.7354 |
| tce_fwm_sra_err | float64 | 79 | 1.58 | 1438 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| tce_fwm_sra | float64 | 79 | 1.58 | 4855 | 19.1799, 19.3187, 19.6518, 19.7393, 19.5286, 19.1495, 19.0258, 19.7101, 19.7499… |
| tce_fwm_sdec_err | float64 | 79 | 1.58 | 1448 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0002 |
| tce_fwm_sdec | float64 | 79 | 1.58 | 4906 | 46.9037, 48.5999, 44.1058, 46.7412, 38.9472, 47.1743, 46.6604, 49.2088, 38.863,… |
| tce_dikco_mdec_err | float64 | 75 | 1.5 | 1158 | 0.148, 0.147, 0.151, 0.109, 0.11, 0.16, 0.0677, 0.136, 0.137, 0.203 |
| tce_dikco_mdec | float64 | 75 | 1.5 | 4867 | 0.1377, -0.2944, 0.2631, 0.1514, 0.2561, 0.1023, -1.2612, -0.3521, -0.3197, 0.0… |
| tce_dikco_mra_err | float64 | 75 | 1.5 | 1138 | 0.0678, 0.104, 0.112, 0.106, 0.108, 0.0677, 0.136, 0.103, 0.121, 0.126 |
| tce_dikco_mra | float64 | 75 | 1.5 | 4869 | 0.0915, -0.1376, -1.1004, -0.2069, -0.1571, 0.2208, 0.083, 1.1071, 0.4718, 0.24… |
| tce_dikco_msky_err | float64 | 75 | 1.5 | 1197 | 0.105, 0.134, 0.142, 0.101, 0.0678, 0.146, 0.115, 0.116, 0.108, 0.127 |
| tce_dikco_msky | float64 | 75 | 1.5 | 4828 | 0.1919, 0.185, 0.3261, 0.1783, 2.4576, 0.1265, 0.5442, 0.9245, 0.228, 5.4204 |
| tce_fwm_prao_err | float64 | 72 | 1.44 | 1681 | 0.0001, 0.0001, 0.0002, 0.0001, 0.0002, 0.0001, 0.0001, 0.0001, 0.0002, 0.0001 |
| tce_fwm_prao | float64 | 72 | 1.44 | 4554 | 0.0002, 0.0001, -0.0002, 0.0001, 0.0001, -0.0001, -0.0001, -0.0001, -0.0002, -0… |
| tce_fwm_pdeco_err | float64 | 70 | 1.4 | 1720 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001 |
| tce_fwm_pdeco | float64 | 70 | 1.4 | 4559 | 0.0001, 0.0002, 0.0001, -0.0001, -0.0001, 0.0002, -0.0016, 0.0003, 0.0002, -0.0… |
| tce_fwm_srao_err | float64 | 61 | 1.22 | 1533 | 1.05, 1.12, 1.02, 1.01, 1.16, 1.08, 1.17, 1.18, 1.19, 1.03 |
| tce_fwm_srao | float64 | 61 | 1.22 | 4544 | 1.228, 0.1134, -1.258, 0.272, 0.2108, 1.376, -0.2501, 1.252, -0.8725, 0.1082 |
| tce_fwm_sdeco_err | float64 | 61 | 1.22 | 1513 | 1.06, 1.02, 1.01, 1.23, 1.03, 1.19, 1.16, 1.07, 1.08, 1.12 |
| tce_fwm_sdeco | float64 | 61 | 1.22 | 4515 | -1.205, -1.486, -0.139, -0.6346, 0.5865, -0.1733, -1.232, -0.2035, 1.029, -0.103 |
| tce_bin_oedp_stat | float64 | 36 | 0.72 | 4411 | 0.0, 1.4, 1.694, 0.1348, 1.079, 2.323, 1.12, 1.553, 0.2928, 0.1114 |
| tce_model_snr | float64 | 36 | 0.72 | 3486 | 12.36, 10.93, 14.3, 11.23, 10.28, 10.24, 11.05, 10.3, 11.93, 10.32 |
| tce_model_dof | float64 | 36 | 0.72 | 4061 | 6414.0, 1546.0, 12410.0, 13860.0, 4411.0, 1999.0, 2662.0, 1922.0, 2866.0, 10040… |
| tce_model_chisq | float64 | 36 | 0.72 | 4067 | 1570.0, 3116.0, 3443.0, 1937.0, 13670.0, 1433.0, 2315.0, 10050.0, 1352.0, 2020.0 |
| tce_time0bk_err | float64 | 36 | 0.72 | 4942 | 0.0033, 0.0015, 0.0014, 0.0021, 0.0015, 0.0026, 0.0017, 0.0046, 0.0019, 0.0033 |
| tce_impact_err | float64 | 36 | 0.72 | 4523 | 0.1125, 2.291, 0.6246, 17.09, 18.09, 2.243, 1.233, 4.127, 1.654, 1.206 |
| tce_duration_err | float64 | 36 | 0.72 | 4135 | 0.1271, 0.1108, 0.1765, 0.1342, 0.1889, 0.1125, 0.1183, 0.1237, 0.1913, 0.2238 |
| tce_ingress_err | float64 | 36 | 0.72 | 4082 | 0.1478, 1.253, 1.159, 0.1013, 0.1546, 1.017, 0.1588, 1.073, 0.6862, 1.219 |
| tce_depth_err | float64 | 36 | 0.72 | 3822 | 14.72, 10.31, 11.12, 10.2, 13.65, 34.08, 11.36, 11.97, 11.46, 13.07 |
| tce_period_err | float64 | 36 | 0.72 | 4938 | 0.0, 0.0, 0.0001, 0.0, 0.0, 0.0015, 0.0002, 0.0, 0.0001, 0.0 |
| tce_ror_err | float64 | 36 | 0.72 | 4952 | 0.0058, 0.0062, 0.0004, 0.0037, 0.0092, 0.0539, 0.0003, 0.0139, 0.0131, 0.0056 |
| tce_dor_err | float64 | 36 | 0.72 | 4951 | 15.4633, 50.1311, 12.2039, 1.7393, 102.8363, 0.5095, 6.9533, 250.5793, 198.8163… |
| tce_incl_err | float64 | 36 | 0.72 | 4374 | 13.03, 17.14, 11.26, 14.0, 16.51, 11.91, 25.01, 13.21, 11.56, 12.24 |
| tce_rsnrmes | float64 | 36 | 0.72 | 1299 | 1.053, 1.042, 1.061, 1.038, 1.06, 1.054, 1.046, 1.052, 1.047, 1.04 |
| boot_fap | float64 | 15 | 0.3 | 3672 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| boot_mesthresh | float64 | 15 | 0.3 | 4005 | 7.3692, 7.2991, 7.361, 7.3598, 7.5853, 7.409, 7.3794, 7.5224, 7.359, 7.4964 |
| boot_mesmean | float64 | 15 | 0.3 | 4893 | -0.1057, -0.2018, -0.1895, -0.0469, -0.1003, -0.09, -0.2203, -0.277, -0.1425, -… |
| boot_messtd | float64 | 15 | 0.3 | 2148 | 1.0545, 1.0549, 1.053, 1.0673, 1.0601, 1.0593, 1.1159, 1.076, 1.0643, 1.0595 |
| tce_num_transits | float64 | 5 | 0.1 | 1133 | 7.0, 11.0, 8.0, 31.0, 34.0, 4.0, 9.0, 16.0, 19.0, 67.0 |
| ra | float64 | 0 | 0 | 4037 | 297.1151, 297.8424, 298.252, 289.0775, 283.2128, 286.54, 291.1119, 285.9999, 28… |
| dec | float64 | 0 | 0 | 4036 | 41.9091, 43.3546, 46.0052, 40.4961, 50.3365, 39.9788, 44.2842, 46.5743, 47.208,… |
| tce_max_sngle_ev | float64 | 0 | 0 | 3908 | 10.41, 10.05, 4.766, 10.89, 6.471, 11.4, 10.18, 10.39, 11.1, 11.77 |
| tce_max_mult_ev | float64 | 0 | 0 | 3458 | 12.2, 11.85, 10.73, 11.47, 10.72, 10.7, 13.23, 12.96, 11.28, 11.24 |
| tce_time0bk | float64 | 0 | 0 | 4074 | 132.133, 131.629, 131.669, 132.353, 131.757, 131.667, 131.848, 132.244, 131.794… |
| tce_impact | float64 | 0 | 0 | 3561 | 0.1, 0.9, 0.7, 0.5, 0.3, 1.0, 0.9001, 0.8998, 0.8997, 0.7002 |

(24 more rows not shown)

</details>

### Target distribution

| disposition | count | pct |
|---|---|---|
| planet candidate | 3600 | 72.17 |
| astrophysical false positive | 1069 | 21.43 |
| non-transiting phenomenon | 319 | 6.4 |

### Numeric features

<details>
<summary>Show the table (82 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| ra | 4988 | 291.9 | 4.88921 | 279.856 | 301.721 |
| dec | 4988 | 43.9429 | 3.60428 | 36.5774 | 52.2203 |
| kepid | 4988 | 7.78949e+06 | 2.63964e+06 | 757450 | 1.28852e+07 |
| tce_plnt_num | 4988 | 1.30453 | 0.671756 | 1 | 6 |
| tce_num_transits | 4983 | 316.199 | 453.916 | 3 | 2654 |
| tce_max_sngle_ev | 4988 | 26.1579 | 108.529 | 2.525 | 4480 |
| tce_max_mult_ev | 4988 | 136.762 | 583.753 | 7.127 | 18290 |
| tce_fwm_sra_err | 4909 | 1.49165e-05 | 1.24489e-05 | 1.81e-08 | 0.000201 |
| tce_fwm_sra | 4909 | 19.4597 | 0.325914 | 18.657 | 20.1148 |
| tce_fwm_sdec_err | 4909 | 0.000160627 | 0.000133535 | 1.46e-07 | 0.00229 |
| tce_fwm_sdec | 4909 | 43.9322 | 3.60171 | 36.5769 | 52.2235 |
| tce_fwm_srao_err | 4927 | 0.583526 | 0.567118 | 0.000613 | 20.5 |
| tce_fwm_srao | 4927 | 0.21892 | 13.2046 | -296.6 | 336.1 |
| tce_fwm_sdeco_err | 4927 | 0.581668 | 0.508076 | 0.000525 | 12 |
| tce_fwm_sdeco | 4927 | 0.0371439 | 20.3102 | -274.6 | 1053 |
| tce_fwm_prao_err | 4916 | 0.00153125 | 0.0281099 | 5.4e-06 | 1.43 |
| tce_fwm_prao | 4916 | 0.000311381 | 0.0169441 | -0.2 | 1.003 |
| tce_fwm_pdeco_err | 4918 | 0.00201227 | 0.0375115 | 6.7e-06 | 1.84 |
| tce_fwm_pdeco | 4918 | 6.77977e-05 | 0.0142912 | -0.7425 | 0.2808 |
| tce_fwm_stat | 4907 | 4270.14 | 108157 | 0.002493 | 7.3685e+06 |
| tce_dicco_mdec_err | 4903 | 0.338245 | 0.311277 | 0.0667 | 3.61 |
| tce_dicco_mdec | 4903 | -0.00698098 | 1.89535 | -15.764 | 22.676 |
| tce_dicco_mra_err | 4903 | 0.324771 | 0.306634 | 0.0667 | 4.16 |
| tce_dicco_mra | 4903 | 0.0427816 | 1.83613 | -15.65 | 15.121 |
| tce_dicco_msky_err | 4903 | 0.373247 | 0.347209 | 0.0667 | 4.11 |
| tce_dicco_msky | 4903 | 1.26041 | 2.31876 | 0.00048785 | 22.707 |
| tce_dikco_mdec_err | 4913 | 0.33088 | 0.312912 | 0.0667 | 4.85 |
| tce_dikco_mdec | 4913 | -0.0373053 | 1.81016 | -13.892 | 20.752 |
| tce_dikco_mra_err | 4913 | 0.316223 | 0.295108 | 0.0667 | 4.12 |
| tce_dikco_mra | 4913 | 0.0210055 | 1.80433 | -14.806 | 13.734 |
| tce_dikco_msky_err | 4913 | 0.358968 | 0.334552 | 0.0667 | 4.3 |
| tce_dikco_msky | 4913 | 1.21915 | 2.24666 | 0.0040212 | 20.79 |
| tce_bin_oedp_stat | 4952 | 25.9869 | 779.111 | 0 | 35350 |
| tce_full_conv | 4988 | 0.992783 | 0.0846562 | 0 | 1 |
| tce_model_snr | 4952 | 108.141 | 375.482 | 2.221e-06 | 9386 |
| tce_model_dof | 4952 | 7817.88 | 9272.92 | 57.49 | 59020 |
| tce_model_chisq | 4952 | 6863.73 | 9351.27 | 52.15 | 231000 |
| tce_time0bk_err | 4952 | 2.13184 | 142.869 | 4.22887e-06 | 10045.3 |
| tce_time0bk | 4988 | 144.126 | 29.8241 | 131.505 | 491.067 |
| tce_impact_err | 4952 | 137.344 | 1260.46 | 0.0002582 | 38570 |
| tce_impact | 4988 | 0.520801 | 0.307688 | 3.397e-06 | 1 |
| tce_duration_err | 4952 | 38.1425 | 2349.04 | 0.0006177 | 164700 |
| tce_duration | 4988 | 4.37583 | 3.72019 | 0.5462 | 57.66 |
| tce_ingress_err | 4952 | 2.75002 | 51.4242 | 0.0007896 | 2849 |
| tce_ingress | 4988 | 0.544643 | 2.37272 | 9.539e-05 | 98.85 |
| tce_depth_err | 4952 | 62.5323 | 927.391 | 0.3345 | 39800 |
| tce_depth | 4988 | 2651.49 | 13757.4 | 2.224e-05 | 651100 |
| tce_period_err | 4952 | 0.0172158 | 0.853692 | 2.14546e-08 | 49.0387 |
| tce_period | 4988 | 25.6379 | 51.8276 | 0.503198 | 550.858 |
| tce_ror_err | 4952 | 0.0105034 | 0.0290481 | 2.13098e-05 | 1.80384 |
| tce_ror | 4988 | 0.032044 | 0.0429372 | 5.85635e-06 | 0.41208 |
| tce_dor_err | 4952 | 91.7582 | 567.281 | 0.000612071 | 29843 |
| tce_dor | 4988 | 32.051 | 57.454 | 1.00001 | 1371.88 |
| tce_incl_err | 4952 | 931.899 | 16903.9 | 0.0003624 | 1.062e+06 |
| tce_incl | 4988 | 85.6111 | 8.65768 | 13.66 | 90 |
| tce_robstat | 4988 | 168.983 | 883.103 | 6.815 | 32700 |
| tce_dof2 | 4988 | 307.65 | 444.888 | 2 | 2621 |
| tce_dof1 | 4988 | 4012.47 | 5783.59 | 39 | 34090 |
| tce_chisq2 | 4988 | 7206.64 | 118778 | 0.3653 | 7e+06 |
| tce_chisq1 | 4988 | 100899 | 1.68373e+06 | 18.64 | 7.905e+07 |

(22 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| disposition | 1 | planet candidate | 3600 | 72.17 |
| disposition | 2 | astrophysical false positive | 1069 | 21.43 |
| disposition | 3 | non-transiting phenomenon | 319 | 6.4 |
| tce_quarters | 1 | 11111111111111111 | 3372 | 67.6 |
| tce_quarters | 2 | 00011111111111111 | 299 | 5.99 |
| tce_quarters | 3 | 11111011101110111 | 254 | 5.09 |
| tce_quarters | 4 | 11111101110111011 | 248 | 4.97 |
| tce_quarters | 5 | 11111110111011101 | 159 | 3.19 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
