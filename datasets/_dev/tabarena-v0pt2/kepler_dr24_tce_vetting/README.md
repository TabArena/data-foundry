---
report_format: data-foundry-report-v2
unique_name: kepler_dr24_tce_vetting
container_format: 2
checksum: v2:ce0d6ff3c11f660af579e7ef08dd0467b74475bbbb08ae18b8298602b90414a6
build: null
build_stale: false
raw_files:
  q1_q17_dr24_tce.csv: 7303abe76f10e9cb46cff8ff06b38141d35f64be45881caacf4788c6978d39c0
  kic10_dr24_stars.csv: d2e1e97472c81e9ac606a062bd18afaeb6dcebdeced01dfbc6e8b50f58f91bae
  q1_q17_dr25_tce_bootstrap.csv: 779c36adf596962e2e5ddee148f882582c1753196dc067d7649b53c38a4eb0d8
data:
  n_rows: 10097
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
    n_groups: 6552
    test_groups_per_fold:
      min: 2179
      max: 2189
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
    (the eclipsing-binary contaminator match set them or may have), so 0.1% of the
    test TCEs have a twin in training (3 star-grouped folds x 3 seeds) and the star
    split needs no family grouping.'
  n_train:
    min: 6677
    max: 6783
  n_test:
    min: 3314
    max: 3420
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    dataset_pure_feature_value: '`siblings_within_1pct_period` 1 or more: 5,450 of
      the 5,457 shipped TCEs with another TCE of the star within 1% in period are
      false positives. Two TCEs at one period are an eclipsing binary''s primary and
      secondary or their residuals, which the vetters call false positives; the summary
      is computed over all TCEs of the run, labelled or not, and is the Autovetter''s
      first attribute (curator''s decision on the sibling summaries, 2026-12-09).'
    task_group_labels_mismatch: 'The label is per TCE: 86 of the 2,748 stars with
      two or more shipped TCEs carry two classes. A star''s TCEs often share one class
      because an eclipsing binary leaves several TCEs at related periods (5,457 shipped
      TCEs have a sibling within 1% in period), and the non-transiting labels left
      after the 2026-12-09 drop are few (319).'
decisions: []
---

# kepler_dr24_tce_vetting

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `disposition`, scored with `log_loss` on grouped splits by `kepid`. 10,097 rows and 82 features. Source: GOV Website (2015).

Not built yet. The current definition gives checksum `v2:ce0d6ff3c11f660af579e7ef08dd0467b74475bbbb08ae18b8298602b90414a6`.

## In brief

**Question.** Is a periodic dip that Kepler's pipeline found in a star's light a planet candidate, an astrophysical false positive such as an eclipsing binary, or an instrumental or noise artefact?

**Use case.** The Kepler vetting team triages the threshold-crossing events of a pipeline run from the pipeline's fit and diagnostic statistics, so that only planet candidates go on to follow-up and occurrence-rate studies (McCauliff et al. 2015; the DR24 Autovetter, Catanzarite 2015).

**One row.** One threshold-crossing event of the Q1-Q17 DR24 run (data of 2009-2013): its transit fit, the star's pre-mission catalogue parameters, the light-curve, centroid and bootstrap statistics and summaries of the star's other events; 10,097 labelled events on 6,552 stars.

**Predicted.** The Autovetter's training label: planet candidate, astrophysical false positive or non-transiting phenomenon, set by the human vetting team; the events whose label a rule on the same statistics set, or may have set, are left out.

**Known at prediction time.** Everything the pipeline reports for the event when the run is delivered, the star's parameters from the pre-mission Kepler Input Catalog, and summaries of the star's other events of the run, which we compute over all its events, labelled or not; a model reads one event at a time.

**What the test data stands for.** Whole stars are held out with all their events, so the test data stands for events on stars whose signals were never vetted.

**Our changes to the source.** We dropped the Autovetter's outputs, the count of the star's vetted objects and the run's stellar parameters with the columns computed from them (they carry the follow-up of vetted stars), added the star's pre-mission catalogue parameters, the number of its events and four summaries of its other events, turned placeholders into missing values, and left out every label a rule set or may have set.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what the vetters had, with the star's parameters from before the mission, but the labels come from earlier, brighter vetting campaigns, the false positives that a contaminating star left on its neighbours are not in the data, only 319 non-transiting labels are left, and most of the Autovetter's eclipsing-binary and contamination statistics are not in the table.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/kepler_dr24_tce_vetting.md`](../../../../curation/records/kepler_dr24_tce_vetting.md)
- The original source: <https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr24_tce>
- A part of the data (Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run): <https://archive.stsci.edu/kepler/kic10/search.php>
- A part of the data (Q1-Q17 DR25 TCE table, the 9.3 pipeline's bootstrap (to find the bootstrap rule's labels)): <https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr25_tce>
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
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `q1_q17_dr24_tce.csv` | GOV Website publication | 22,537,047 |  | `7303abe76f10e9cb` |
| `kic10_dr24_stars.csv` | Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run | 469,935 |  | `d2e1e97472c81e9a` |
| `q1_q17_dr25_tce_bootstrap.csv` | Q1-Q17 DR25 TCE table, the 9.3 pipeline's bootstrap (to find the bootstrap rule's labels) | 1,670,292 |  | `779c36adf596962e` |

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
| rows x columns | 10,097 x 84 |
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

The first 5 of 10,097 rows of the final frame (random rows: the frame is shuffled); 12 of 84 columns, the target first. Cells are cut at 40 characters.

| disposition | ra | dec | kepid | tce_plnt_num | tce_num_transits | tce_max_sngle_ev | tce_max_mult_ev | tce_fwm_sra_err | tce_fwm_sra | tce_fwm_sdec_err | tce_fwm_sdec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| astrophysical false positive | 296.884 | 43.3053 | 7698937 | 2 | 978 | 4.426 | 16.52 | 5.01e-06 | 19.7923 | 5.52e-05 | 43.3052 |
| astrophysical false positive | 291.901 | 41.8278 | 6443122 | 2 | 526 | 4.136 | 12.85 | 1.85e-05 | 19.4601 | 0.000205 | 41.8278 |
| planet candidate | 297.795 | 40.4177 | 5299459 | 2 | 100 | 8.612 | 46.99 | 5.9e-06 | 19.853 | 6.1e-05 | 40.4175 |
| astrophysical false positive | 290.984 | 47.4287 | 10337323 | 2 | 396 | 4.436 | 9.272 | 3e-05 | 19.3989 | 0.000285 | 47.429 |
| astrophysical false positive | 294.259 | 46.2212 | 9594184 | 1 | 21 | 8.563 | 8.624 | 4.97e-05 | 19.6172 | 0.000334 | 46.2212 |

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
  carry no label. After the rule-made rows below, 10,097 TCEs on 6,552 stars ship (planet candidate 3,600,
  astrophysical false positive 6,178, non-transiting phenomenon 319). Figures dated "before the rule-made
  drop" were measured on the 15,737, figures dated "before the 2026-12-09 changes" on the 14,348 TCEs after
  the first drop, figures dated "before the twin drop" on the 12,488 TCEs shipped from 2026-12-09 to
  2026-12-12.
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
- Proxy missing values (CLEAN-10; counts among the 10,097 shipped TCEs): where the transit fit failed
  (1,059 TCEs of the run, 296 shipped;
  `tce_model_snr` = -1), its SNR, degrees of freedom and chi-square are -1, the SNR-to-MES ratio `tce_rsnrmes`
  is negative (the -1 SNR over the MES), every parameter uncertainty is 0, the odd-even depth statistic
  `tce_bin_oedp_stat` is 0 and `tce_num_transits` is 0 for 42 of them (0 nowhere else); all become missing,
  the fitted values stay as reported. The 338 zeros of `tce_bin_oedp_stat` on successful fits stay. The
  centroid statistics the pipeline did not compute (365 to 523 TCEs per block) carry a value of 0 with an
  error of -1, and the flux-weighted centroid statistic -1; both become missing. The four bootstrap statistics
  are -1 for 162 TCEs: missing. Where the weak-secondary test was not computed (`tce_mesmad` = -1 or
  `tce_minmes` = 0, 73 TCEs), `tce_minmes`, `tce_maxmes`, `tce_rminmes`, `tce_rmesmad` (otherwise
  negative, MES over -1) and `tce_mesmad` become missing.
- `tce_quarters` is read as text: a string of 17 zeroes and ones for the quarters whose data reached the
  search (CSV readers drop its leading zeroes as a number), shipped as a category (229 patterns in the
  run, 134 among the shipped TCEs; 72% hold all 17 quarters).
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
  (LEAK-10): 1,485 shipped TCEs sit on such a star (planet candidate 1,310, false positive 173,
  non-transiting 2), and the 18 columns tell them from the rest at ROC AUC 0.9998 (within each class 0.999
  to 1.000; untuned LightGBM, 3 star-grouped folds, on the 1,540 of the 12,488 TCEs before the twin drop).
  In their place the star's Teff, log g, [Fe/H] and radius from the Kepler Input Catalog (Brown et al.
  2011), built before launch for target selection (`kic_teff`, `kic_logg`, `kic_feh`, `kic_radius`; missing for the 532 shipped stars the KIC gives no parameters, 931
  shipped TCEs), and `kic_planet_radius`, the fit's radius ratio `tce_ror` times the KIC radius in Earth
  radii. They are not the values the run used (the run refit every star: Teff differs by a median 220 K even
  where its provenance says KIC). In the same runs, the five KIC columns tell a follow-up star at ROC AUC 0.721 (0.566 to 0.606 within a
  class, as the pre-mission Kepler magnitude alone, 0.61 to 0.65: follow-up went to bright stars); all
  shipped columns at 0.941 (within planet candidates 0.920), 0.920 without the KIC columns: the light-curve
  statistics follow the star's brightness and the vetting's choice of targets, not a value the follow-up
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
- Selection: the labelled TCEs are the brighter, earlier-vetted ones (median MES 13.3 for the shipped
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
- Row context and sibling summaries (curator's decision, 2026-12-09): a model reads one TCE at a time
  (`context="none"`), so it cannot count a test star's shipped TCEs against `tce_count_on_star` or
  `tce_plnt_num` and learn how many went unlabelled or were dropped (2,746 shipped TCEs sit on a star with a
  TCE we do not ship: 6.5% planet candidates against 46.5% on the other stars). What a vetter reads off the
  star's other TCEs is shipped instead, computed in `_clean` over all 20,367 TCEs of the run, labelled or not,
  before any row is dropped: `sibling_nearest_period_log_ratio` (the log period ratio of the star's TCE
  nearest in period), `sibling_nearest_period_ratio_offset` (that ratio's distance to a whole number, as a
  share of the ratio), `sibling_nearest_mes_ratio` (that TCE's MES over this one's) and
  `siblings_within_1pct_period` (the star's TCEs within 1% in period); the number of the star's other TCEs is
  `tce_count_on_star` minus one. Missing (0 for the count) on the 2,763 shipped TCEs of single-TCE stars. Two
  TCEs at one period are an eclipsing binary's primary and secondary or its residuals, which the vetters call
  false positives: 5,450 of the 5,457 shipped TCEs with a sibling within 1% are false positives (the
  Autovetter's first attribute is the same comparison; it is not among the label rules of KSCI-19091 section
  6). Untuned LightGBM, 3 star-grouped folds x 3 seeds: 0.2922 log loss without the summaries, 0.1778 with
  them (macro ROC AUC 0.972 and 0.995); before the twin drop 0.2552 and 0.1699, the unlabelled-sibling count
  added nothing over them (0.1697), and dropping `tce_count_on_star` changed nothing (0.1698).
- Time basis: RetrospectiveFillIn: one pipeline run (Q1-Q17 DR24, Kepler data of May 2009 to May 2013, table of 2015-01-15) whose 20,367 events the Autovetter classifies at once, 15,737 with training labels (10,097 shipped) and 4,630 without; the table dates no event, and 72% of the unlabelled events sit on stars with no labelled event. Not tested: a later run or another mission (DR25, K2, TESS), and the drift from the bright, early-vetted labelled events to the faint unlabelled ones. The labels come from two vetting campaigns (Q1-Q12 and Q1-Q16) that the table cannot key, so the rows have no temporal order (at most one window under the temporal-split rules); DR25 re-processes the same quarters.

## Splits

Repeated 3-fold cross-validation keeping each group of `kepid` whole (shuffled group k-fold, a new draw per repeat), stratified on `disposition`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 10,097 rows (SPLIT-33).

The source scores the random forest out-of-bag on random TCEs (KSCI-19091 section 8.1), which leaves the other TCEs of an eclipsing binary in training; Shallue and Vanderburg 2018 split TCEs at random too. Whole stars are held out here. Twins across stars (the same period within 0.01% and epoch within 2 hours on another star, one contaminating signal) crossed the star split: on the 15,737 labelled TCEs, 16.2% of the test TCEs had a twin in training and holding out whole families of twins raised the log loss from 0.260 to 0.340 (untuned LightGBM, grouped 3-fold). Since 2026-12-12 the false positives in a family across stars are dropped (the eclipsing-binary contaminator match set them or may have), so 0.1% of the test TCEs have a twin in training (3 star-grouped folds x 3 seeds) and the star split needs no family grouping.

3 repeat(s) x 3 fold(s) with seed 4267; train 6,677 to 6,783 rows, test 3,314 to 3,420 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 6763 | 3334 |
| 0 | 1 | 6677 | 3420 |
| 0 | 2 | 6754 | 3343 |
| 1 | 0 | 6691 | 3406 |
| 1 | 1 | 6783 | 3314 |
| 1 | 2 | 6720 | 3377 |
| 2 | 0 | 6768 | 3329 |
| 2 | 1 | 6716 | 3381 |
| 2 | 2 | 6710 | 3387 |

## Group structure

One group is a target star (its Kepler Input Catalog id): 6,552 stars hold the 10,097 shipped TCEs, 3,804 with one and 2,748 with 2 to 6. TCEs of one star share the star's parameters, light curve and pixels, and an eclipsing binary leaves its primary, its secondary and their residuals as several TCEs at related periods, which the Autovetter labels alike (KSCI-19091 section 6.2). 72% of the 4,630 TCEs the Autovetter classified without a label sit on stars with no labelled TCE, so the use case meets new stars. Each TCE is one prediction, made from its own row (`context="none"`): the pipeline has reported every TCE of the star by then, and the row carries their count, its detection order and summaries of the star's other TCEs computed over the whole run, so no model reads the other test rows of a star.

| field | value |
|---|---|
| group column | `kepid` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 6,552 |
| rows per group (min / median / max) | 1 / 1.0 / 6 |
| largest group | 0.1% of the rows |
| test groups per fold | 2,179 to 2,189 |
| groups of two or more rows with a single label | 96.9% |
| nearest neighbour in the same group | 14.9% of the rows (chance: 0.0%) |
| label variance explained by the group | 0.98 (shuffled groups: 0.65) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `dataset_pure_feature_value`: `siblings_within_1pct_period` 1 or more: 5,450 of the 5,457 shipped TCEs with another TCE of the star within 1% in period are false positives. Two TCEs at one period are an eclipsing binary's primary and secondary or their residuals, which the vetters call false positives; the summary is computed over all TCEs of the run, labelled or not, and is the Autovetter's first attribute (curator's decision on the sibling summaries, 2026-12-09).
- `task_group_labels_mismatch`: The label is per TCE: 86 of the 2,748 stars with two or more shipped TCEs carry two classes. A star's TCEs often share one class because an eclipsing binary leaves several TCEs at related periods (5,457 shipped TCEs have a sibling within 1% in period), and the non-transiting labels left after the 2026-12-09 drop are few (319).

## Data checks

### Feature summary

<details>
<summary>Show the table (84 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| tce_quarters | category | 0 | 0 | 134 | 11111111111111111, 11111011101110111, 11111101110111011, 00011111111111111, 111… |
| disposition | category | 0 | 0 | 3 | astrophysical false positive, planet candidate, non-transiting phenomenon |
| sibling_nearest_period_log_ratio | float64 | 2763 | 27.36 | 6880 | 0.0, -0.6931, 0.0, 0.0001, 0.0, 2.2449, 0.0, -0.4216, -0.0002, -0.7417 |
| sibling_nearest_period_ratio_offset | float64 | 2763 | 27.36 | 4783 | 0.0, 0.0001, 0.0003, 0.155, 0.0001, 0.0, 0.0, 0.0, 0.0, 0.0246 |
| sibling_nearest_mes_ratio | float64 | 2763 | 27.36 | 7323 | 1.0, 1.0029, 1.0435, 1.0277, 0.9313, 0.952, 0.8548, 1.3867, 1.3083, 1.1078 |
| kic_teff | float64 | 931 | 9.22 | 2937 | 5675.0, 7501.0, 5725.0, 5737.0, 5634.0, 5491.0, 5929.0, 5616.0, 5497.0, 5915.0 |
| kic_logg | float64 | 931 | 9.22 | 1417 | 4.549, 4.519, 4.465, 4.587, 4.439, 4.523, 4.598, 4.334, 4.539, 4.54 |
| kic_feh | float64 | 931 | 9.22 | 1199 | -0.063, -0.12, -0.139, -0.107, -0.11, -0.121, -0.088, -0.202, -0.074, -0.067 |
| kic_radius | float64 | 931 | 9.22 | 2113 | 0.927, 1.045, 0.888, 0.916, 0.865, 0.948, 0.906, 0.93, 0.881, 1.023 |
| kic_planet_radius | float64 | 931 | 9.22 | 9166 | 1.2005, 2.0412, 3.1805, 0.8829, 2.7163, 1.6253, 10.8183, 1.3125, 0.6461, 17.8543 |
| tce_fwm_stat | float64 | 537 | 5.32 | 9247 | 11.669, 10.239, 10.85, 10.184, 33.698, 11.851, 15.669, 13.2, 10.275, 5.9918 |
| tce_fwm_sra_err | float64 | 523 | 5.18 | 1843 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| tce_fwm_sra | float64 | 523 | 5.18 | 9404 | 19.5689, 19.1631, 19.3894, 19.1799, 18.8806, 19.9699, 19.7772, 19.6255, 19.4021… |
| tce_fwm_sdec_err | float64 | 523 | 5.18 | 1872 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0002, 0.0002, 0.0001, 0.0001, 0.0001 |
| tce_fwm_sdec | float64 | 523 | 5.18 | 9554 | 42.6999, 41.9147, 41.689, 38.7099, 41.9324, 47.9037, 46.5172, 44.8798, 44.1058,… |
| tce_fwm_pdeco_err | float64 | 521 | 5.16 | 2116 | 0.0001, 0.0, 0.0001, 0.0001, 0.0001, 0.0001, 0.0, 0.0, 0.0001, 0.0 |
| tce_fwm_pdeco | float64 | 521 | 5.16 | 8423 | 0.0001, 0.0001, 0.0, 0.0, 0.0002, 0.0, 0.0001, -0.0001, 0.0, -0.0001 |
| tce_fwm_prao_err | float64 | 516 | 5.11 | 2090 | 0.0001, 0.0001, 0.0, 0.0, 0.0, 0.0001, 0.0001, 0.0, 0.0002, 0.0001 |
| tce_fwm_prao | float64 | 516 | 5.11 | 8442 | 0.0, -0.0001, 0.0002, 0.0001, 0.0002, -0.0001, 0.0, 0.0001, 0.0001, 0.0 |
| tce_fwm_srao_err | float64 | 495 | 4.9 | 1921 | 1.02, 1.03, 1.04, 1.16, 1.05, 1.06, 1.09, 1.08, 1.17, 1.12 |
| tce_fwm_srao | float64 | 495 | 4.9 | 8203 | 1.302, 1.376, -1.135, 1.228, -0.2501, -0.1418, -0.2329, -0.317, 1.078, 0.272 |
| tce_fwm_sdeco_err | float64 | 495 | 4.9 | 1923 | 1.01, 1.02, 1.04, 1.08, 1.03, 1.06, 1.09, 1.17, 1.12, 1.07 |
| tce_fwm_sdeco | float64 | 495 | 4.9 | 8150 | 1.04, -1.074, -1.205, -1.486, -0.1613, 1.064, -1.053, 0.2425, -0.1421, 0.1089 |
| tce_dicco_mdec_err | float64 | 385 | 3.81 | 1350 | 0.0668, 0.067, 0.106, 0.115, 0.153, 0.13, 0.109, 0.107, 0.101, 0.18 |
| tce_dicco_mdec | float64 | 385 | 3.81 | 9574 | 0.1167, 0.1246, -1.2821, 0.1094, 0.2479, 0.0106, -0.1942, 0.1071, 1.245, 0.3991 |
| tce_dicco_mra_err | float64 | 385 | 3.81 | 1352 | 0.0668, 0.0669, 0.109, 0.104, 0.102, 0.121, 0.161, 0.114, 0.067, 0.107 |
| tce_dicco_mra | float64 | 385 | 3.81 | 9567 | -0.2097, 1.1754, -0.1943, 0.1693, -0.3141, -0.5611, -0.0777, 0.1923, -0.6241, -… |
| tce_dicco_msky_err | float64 | 385 | 3.81 | 1391 | 0.101, 0.0668, 0.0669, 0.108, 0.149, 0.131, 0.136, 0.113, 0.115, 0.111 |
| tce_dicco_msky | float64 | 385 | 3.81 | 9377 | 0.1546, 5.4767, 0.1374, 0.2106, 0.1386, 0.1535, 0.174, 1.2118, 0.2816, 0.3167 |
| tce_dikco_mdec_err | float64 | 365 | 3.61 | 1337 | 0.148, 0.203, 0.147, 0.101, 0.106, 0.109, 0.103, 0.151, 0.161, 0.105 |
| tce_dikco_mdec | float64 | 365 | 3.61 | 9555 | -0.1398, 0.1377, 0.1136, -0.1807, 0.2144, 0.1433, 1.1416, 0.1901, 0.2477, -0.21… |
| tce_dikco_mra_err | float64 | 365 | 3.61 | 1362 | 0.111, 0.104, 0.108, 0.126, 0.112, 0.109, 0.128, 0.106, 0.119, 0.116 |
| tce_dikco_mra | float64 | 365 | 3.61 | 9563 | -0.1191, 0.2493, 0.1979, 0.2212, -0.1218, -0.2132, -2.847, 0.1527, 0.4292, 0.27… |
| tce_dikco_msky_err | float64 | 365 | 3.61 | 1375 | 0.127, 0.101, 0.159, 0.105, 0.115, 0.146, 0.18, 0.108, 0.111, 0.107 |
| tce_dikco_msky | float64 | 365 | 3.61 | 9364 | 0.1607, 0.185, 0.9813, 0.1189, 0.2822, 0.2228, 0.1217, 0.1029, 0.1919, 0.3796 |
| tce_bin_oedp_stat | float64 | 296 | 2.93 | 8085 | 0.0, 1.338, 1.098, 0.1348, 1.079, 2.323, 1.12, 2.22, 1.33, 1.094 |
| tce_model_snr | float64 | 296 | 2.93 | 5466 | 10.28, 10.3, 10.24, 11.23, 10.42, 12.27, 10.74, 10.09, 11.86, 10.84 |
| tce_model_dof | float64 | 296 | 2.93 | 6354 | 24660.0, 29290.0, 19810.0, 24260.0, 11450.0, 17610.0, 17730.0, 20060.0, 6414.0,… |
| tce_model_chisq | float64 | 296 | 2.93 | 6135 | 23750.0, 23200.0, 20100.0, 30330.0, 13690.0, 11150.0, 24000.0, 20720.0, 32550.0… |
| tce_time0bk_err | float64 | 296 | 2.93 | 9768 | 0.0014, 0.0049, 0.0031, 0.0015, 0.0026, 0.0102, 0.0055, 0.0046, 0.0044, 0.0035 |
| tce_impact_err | float64 | 296 | 2.93 | 8312 | 2.019, 1.274, 1.573, 11.07, 2.188, 1.072, 1.105, 1.449, 1.558, 1.241 |
| tce_duration_err | float64 | 296 | 2.93 | 7535 | 1.104, 0.1854, 0.1367, 0.1271, 0.1648, 0.2732, 1.065, 0.1343, 0.1183, 0.1913 |
| tce_ingress_err | float64 | 296 | 2.93 | 6906 | 0.29, 0.1274, 0.2078, 0.197, 0.1371, 0.1507, 0.1352, 0.1019, 0.146, 0.1488 |
| tce_depth_err | float64 | 296 | 2.93 | 6695 | 14.72, 10.31, 13.07, 12.59, 3.009, 10.85, 13.93, 15.23, 10.79, 11.36 |
| tce_period_err | float64 | 296 | 2.93 | 9742 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0001, 0.0, 0.0, 0.0, 0.0 |
| tce_ror_err | float64 | 296 | 2.93 | 9800 | 0.0011, 0.062, 0.0044, 0.0082, 0.0374, 0.0027, 0.007, 0.0006, 0.0036, 0.001 |
| tce_dor_err | float64 | 296 | 2.93 | 9800 | 15.4633, 0.0779, 0.1841, 0.1736, 2.7876, 69.3365, 6.7422, 0.223, 36.6863, 2.2226 |
| tce_incl_err | float64 | 296 | 2.93 | 8093 | 110.3, 14.33, 17.14, 11.91, 11.26, 13.03, 25.65, 138.0, 11.03, 108.2 |
| tce_rsnrmes | float64 | 296 | 2.93 | 2794 | 1.042, 1.061, 1.054, 1.057, 1.06, 1.038, 1.046, 1.052, 1.053, 1.041 |
| boot_fap | float64 | 162 | 1.6 | 8279 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| boot_mesthresh | float64 | 162 | 1.6 | 8224 | 7.5016, 7.361, 7.494, 7.3692, 7.3794, 7.3696, 7.478, 7.2991, 7.3849, 7.3598 |
| boot_mesmean | float64 | 162 | 1.6 | 9653 | -0.109, -0.1002, -0.1057, -1.0387, 3.504, -1.3125, -0.101, -0.1082, -0.1048, -0… |
| boot_messtd | float64 | 162 | 1.6 | 4422 | 1.0545, 1.0673, 1.0499, 1.0992, 1.0549, 1.053, 1.0601, 1.0722, 1.1159, 1.0622 |
| tce_mesmad | float64 | 73 | 0.72 | 5885 | 0.6712, 0.6866, 0.7209, 0.6816, 0.6889, 0.6946, 0.726, 0.7088, 0.7349, 0.7029 |
| tce_minmes | float64 | 73 | 0.72 | 5478 | -2.955, -2.987, -10.53, -10.37, -3.376, -10.57, -11.37, -3.117, -2.99, -3.824 |
| tce_maxmes | float64 | 73 | 0.72 | 5674 | 0.0, 10.36, 2.819, 3.084, 10.89, 10.3, 10.65, 3.183, 2.97, 2.484 |
| tce_rmesmad | float64 | 73 | 0.72 | 7171 | 16.22, 13.79, 14.03, 13.94, 17.15, 19.52, 2.171, 17.87, 14.76, 2.15 |
| tce_rminmes | float64 | 73 | 0.72 | 6960 | 1.007, 1.063, 1.015, 1.002, 1.033, 0.1484, 0.1463, 1.027, 1.126, 1.097 |
| tce_num_transits | float64 | 42 | 0.42 | 2164 | 7.0, 4.0, 31.0, 8.0, 11.0, 9.0, 16.0, 34.0, 19.0, 27.0 |
| ra | float64 | 0 | 0 | 6538 | 300.1235, 297.1151, 294.7226, 291.1119, 299.4434, 281.4827, 283.003, 297.6839, … |

(24 more rows not shown)

</details>

### Target distribution

| disposition | count | pct |
|---|---|---|
| astrophysical false positive | 6178 | 61.19 |
| planet candidate | 3600 | 35.65 |
| non-transiting phenomenon | 319 | 3.16 |

### Numeric features

<details>
<summary>Show the table (82 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| ra | 10097 | 292.741 | 4.8962 | 279.856 | 301.721 |
| dec | 10097 | 43.6892 | 3.5329 | 36.5774 | 52.2203 |
| kepid | 10097 | 7.6141e+06 | 2.60919e+06 | 757450 | 1.28852e+07 |
| tce_plnt_num | 10097 | 1.61523 | 0.823714 | 1 | 8 |
| tce_num_transits | 10055 | 623.977 | 669 | 3 | 2678 |
| tce_max_sngle_ev | 10097 | 19.3949 | 83.3497 | 2.315 | 4480 |
| tce_max_mult_ev | 10097 | 91.5838 | 448.935 | 7.112 | 18290 |
| tce_fwm_sra_err | 9574 | 1.63677e-05 | 1.71036e-05 | 1.81e-08 | 0.000471 |
| tce_fwm_sra | 9574 | 19.5137 | 0.325879 | 18.657 | 20.1148 |
| tce_fwm_sdec_err | 9574 | 0.000177462 | 0.000220659 | 1.46e-07 | 0.00994 |
| tce_fwm_sdec | 9574 | 43.6916 | 3.53698 | 36.5769 | 52.2235 |
| tce_fwm_srao_err | 9602 | 0.655991 | 1.67093 | 0.000613 | 149 |
| tce_fwm_srao | 9602 | 0.229188 | 23.6197 | -605.7 | 1923 |
| tce_fwm_sdeco_err | 9602 | 0.651369 | 1.31715 | 0.000525 | 103 |
| tce_fwm_sdeco | 9602 | 0.0421966 | 17.2372 | -369.1 | 1053 |
| tce_fwm_prao_err | 9581 | 0.00128486 | 0.0270338 | 5.03e-06 | 1.43 |
| tce_fwm_prao | 9581 | 0.000180896 | 0.0128541 | -0.2572 | 1.003 |
| tce_fwm_pdeco_err | 9576 | 0.00171592 | 0.037045 | 4.36e-06 | 2.05 |
| tce_fwm_pdeco | 9576 | 8.61155e-05 | 0.0110576 | -0.7425 | 0.2808 |
| tce_fwm_stat | 9560 | 2681.81 | 79288.8 | 0.0016742 | 7.3685e+06 |
| tce_dicco_mdec_err | 9712 | 0.383725 | 0.50021 | 0.0667 | 26.9 |
| tce_dicco_mdec | 9712 | 0.041379 | 1.92964 | -15.764 | 44.647 |
| tce_dicco_mra_err | 9712 | 0.373523 | 0.441603 | 0.0667 | 15.4 |
| tce_dicco_mra | 9712 | 0.0137772 | 1.82614 | -21.891 | 37.618 |
| tce_dicco_msky_err | 9712 | 0.43363 | 0.586425 | 0.0667 | 30 |
| tce_dicco_msky | 9712 | 1.23491 | 2.35267 | 0.00048785 | 49.725 |
| tce_dikco_mdec_err | 9732 | 0.379343 | 0.529336 | 0.0667 | 27.5 |
| tce_dikco_mdec | 9732 | 0.0210492 | 2.15369 | -17.212 | 70.475 |
| tce_dikco_mra_err | 9732 | 0.369984 | 0.487051 | 0.0667 | 20.3 |
| tce_dikco_mra | 9732 | -0.00984229 | 1.97254 | -40.406 | 38.496 |
| tce_dikco_msky_err | 9732 | 0.42478 | 0.613306 | 0.0667 | 31.4 |
| tce_dikco_msky | 9732 | 1.26504 | 2.63236 | 0.0040212 | 79.689 |
| tce_bin_oedp_stat | 9801 | 15.9482 | 575.515 | 0 | 35350 |
| tce_full_conv | 10097 | 0.970585 | 0.168974 | 0 | 1 |
| tce_model_snr | 9801 | 70.2051 | 285.781 | 4.241e-08 | 9386 |
| tce_model_dof | 9801 | 15672.4 | 13185.3 | 57.49 | 59020 |
| tce_model_chisq | 9801 | 13433.8 | 12066 | 52.15 | 363200 |
| tce_time0bk_err | 9801 | 52.909 | 4140.44 | 4.22887e-06 | 407049 |
| tce_time0bk | 10097 | 139.032 | 23.389 | 131.503 | 556.441 |
| tce_impact_err | 9801 | 1609.46 | 124205 | 0.0002304 | 1.212e+07 |
| tce_impact | 10097 | 0.53452 | 0.324206 | 3.397e-06 | 1 |
| tce_duration_err | 9801 | 1780.96 | 117947 | 0.0006177 | 1.026e+07 |
| tce_duration | 10097 | 4.71958 | 4.07167 | 0.5037 | 57.66 |
| tce_ingress_err | 9801 | 2.02265 | 39.1019 | 0.0007896 | 2849 |
| tce_ingress | 10097 | 0.460145 | 1.89932 | 2.042e-05 | 98.85 |
| tce_depth_err | 9801 | 64.6814 | 1267.65 | 0.3123 | 100600 |
| tce_depth | 10097 | 1743.5 | 10243.4 | 8.17e-07 | 651100 |
| tce_period_err | 9801 | 0.776779 | 53.4891 | 2.14546e-08 | 4580.94 |
| tce_period | 10097 | 15.1472 | 40.4765 | 0.499972 | 550.858 |
| tce_ror_err | 9801 | 0.0173949 | 0.642479 | 1.1408e-05 | 62.0452 |
| tce_ror | 10097 | 0.0237714 | 0.0376973 | 1.14805e-06 | 0.41208 |
| tce_dor_err | 9801 | 506490 | 5.00716e+07 | 0.000357827 | 4.95708e+09 |
| tce_dor | 10097 | 18.4936 | 44.7988 | 1 | 1371.88 |
| tce_incl_err | 9801 | 6749.64 | 355349 | 0.0003497 | 3.457e+07 |
| tce_incl | 10097 | 77.6574 | 18.6544 | 5.431 | 90 |
| tce_robstat | 10097 | 116.17 | 700.686 | 6.815 | 32700 |
| tce_dof2 | 10097 | 599.509 | 653.259 | 2 | 2640 |
| tce_dof1 | 10097 | 7806.59 | 8492.33 | 39 | 34330 |
| tce_chisq2 | 10097 | 8150.26 | 126664 | 0.1424 | 7.373e+06 |
| tce_chisq1 | 10097 | 300216 | 1.7823e+07 | 18.64 | 1.775e+09 |

(22 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| disposition | 1 | astrophysical false positive | 6178 | 61.19 |
| disposition | 2 | planet candidate | 3600 | 35.65 |
| disposition | 3 | non-transiting phenomenon | 319 | 3.16 |
| tce_quarters | 1 | 11111111111111111 | 7265 | 71.95 |
| tce_quarters | 2 | 11111011101110111 | 683 | 6.76 |
| tce_quarters | 3 | 11111101110111011 | 465 | 4.61 |
| tce_quarters | 4 | 00011111111111111 | 413 | 4.09 |
| tce_quarters | 5 | 11110111011101110 | 245 | 2.43 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
