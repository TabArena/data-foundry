---
report_format: data-foundry-report-v2
unique_name: kepler_dr24_tce_vetting
container_format: 2
checksum: v2:45c58c324aae52f77fae31d089a669fe6fd86dcddcba7c238e3cd3c3885e742b
build: null
build_stale: false
raw_files:
  q1_q17_dr24_tce.csv: 7303abe76f10e9cb46cff8ff06b38141d35f64be45881caacf4788c6978d39c0
  kic10_dr24_stars.csv: d2e1e97472c81e9ac606a062bd18afaeb6dcebdeced01dfbc6e8b50f58f91bae
  q1_q17_dr25_tce_bootstrap.csv: 779c36adf596962e2e5ddee148f882582c1753196dc067d7649b53c38a4eb0d8
data:
  n_rows: 12488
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
    n_groups: 7712
    test_groups_per_fold:
      min: 2566
      max: 2579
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
    Shallue and Vanderburg 2018 split TCEs at random too. Twins across stars stay
    split as they fall: 3,063 labelled TCEs share their period (within 0.01%) and
    epoch (within 2 hours) with a labelled TCE on another star, the same contaminating
    signal, and 16.2% of the test TCEs have a twin in training, against 14.3% of the
    unlabelled TCEs the use case classifies; holding out whole families of twins gives
    a log loss of 0.340 against 0.260 (0.616 against 0.219 on the linked TCEs; untuned
    LightGBM, grouped 3-fold; all figures on the 15,737 labelled TCEs, before the
    TCEs whose class a rule fixed were dropped). On the 12,488 TCEs shipped since
    2026-12-09, with the sibling summaries, 12.1% of the test TCEs have a twin in
    training, and grouping by star and ephemeris family gives 0.1702 against 0.1699
    (untuned LightGBM, 3 star-grouped folds x 3 seeds).'
  n_train:
    min: 8304
    max: 8365
  n_test:
    min: 4123
    max: 4184
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    dataset_pure_feature_value: '`siblings_within_1pct_period` 1 to 3: 6,946 of the
      6,953 shipped TCEs with another TCE of the star within 1% in period are false
      positives. Two TCEs at one period are an eclipsing binary''s primary and secondary
      or their residuals, which the vetters call false positives; the summary is computed
      over all TCEs of the run, labelled or not, and is the Autovetter''s first attribute
      (curator''s decision on the sibling summaries, 2026-12-09).'
    task_group_labels_mismatch: 'The label is per TCE: 103 of the 3,671 stars with
      two or more shipped TCEs carry two classes. A star''s TCEs often share one class
      because an eclipsing binary leaves several TCEs at related periods (6,953 shipped
      TCEs have a sibling within 1% in period), and the non-transiting labels left
      after the 2026-12-09 drop are few (319).'
decisions: []
---

# kepler_dr24_tce_vetting

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `disposition`, scored with `log_loss` on grouped splits by `kepid`. 12,488 rows and 82 features. Source: GOV Website (2015).

Not built yet. The current definition gives checksum `v2:45c58c324aae52f77fae31d089a669fe6fd86dcddcba7c238e3cd3c3885e742b`.

## In brief

**Question.** Is a periodic dip that Kepler's pipeline found in a star's light a planet candidate, an astrophysical false positive such as an eclipsing binary, or an instrumental or noise artefact?

**Use case.** The Kepler vetting team triages the threshold-crossing events of a pipeline run from the pipeline's fit and diagnostic statistics, so that only planet candidates go on to follow-up and occurrence-rate studies (McCauliff et al. 2015; the DR24 Autovetter, Catanzarite 2015).

**One row.** One threshold-crossing event of the Q1-Q17 DR24 run (data of 2009-2013): its transit fit, the star's pre-mission catalogue parameters, the light-curve, centroid and bootstrap statistics and summaries of the star's other events; 12,488 labelled events on 7,712 stars.

**Predicted.** The Autovetter's training label: planet candidate, astrophysical false positive or non-transiting phenomenon, set by the human vetting team; the events whose label a rule on the same statistics set, or may have set, are left out.

**Known at prediction time.** Everything the pipeline reports for the event when the run is delivered, the star's parameters from the pre-mission Kepler Input Catalog, and summaries of the star's other events of the run, which we compute over all its events, labelled or not; a model reads one event at a time.

**What the test data stands for.** Whole stars are held out with all their events, so the test data stands for events on stars whose signals were never vetted.

**Our changes to the source.** We dropped the Autovetter's outputs, the count of the star's vetted objects and the run's stellar parameters with the columns computed from them (they carry the follow-up of vetted stars), added the star's pre-mission catalogue parameters, the number of its events and four summaries of its other events, turned placeholders into missing values, and left out every label a rule set or may have set.

> **Use case fit: approximate (a stand-in with a known gap).** The features are what the vetters had, with the star's parameters from before the mission, but the labels come from earlier, brighter vetting campaigns, part of the false positives from ephemeris matches to contaminating stars, only 319 non-transiting labels are left, and most of the Autovetter's eclipsing-binary and contamination statistics are not in the table.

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
| rows x columns | 12,488 x 84 |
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

The first 5 of 12,488 rows of the final frame (random rows: the frame is shuffled); 12 of 84 columns, the target first. Cells are cut at 40 characters.

| disposition | ra | dec | kepid | tce_plnt_num | tce_num_transits | tce_max_sngle_ev | tce_max_mult_ev | tce_fwm_sra_err | tce_fwm_sra | tce_fwm_sdec_err | tce_fwm_sdec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| astrophysical false positive | 297.876 | 48.2474 | 10877999 | 3 | 345 | 11.15 | 30.89 | 1.39e-06 | 19.8584 | 1.35e-05 | 48.2474 |
| astrophysical false positive | 290.924 | 36.8283 | 1160891 | 2 | 1419 | 4.422 | 12.8 | 5.07e-06 | 19.395 | 5.38e-05 | 36.8281 |
| astrophysical false positive | 300.898 | 44.2895 | 8330102 | 3 | 586 | 4.109 | 11.24 | nan | nan | nan | nan |
| astrophysical false positive | 298.075 | 40.6861 | 5473171 | 3 | 2004 | 5.172 | 12.17 | 1.94e-05 | 19.8716 | 0.000349 | 40.686 |
| planet candidate | 285.254 | 46.5822 | 9758089 | 1 | 13 | 10.43 | 29.17 | 6.4e-06 | 19.0169 | 6.23e-05 | 46.5824 |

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
  carry no label. After the rule-made rows below, 12,488 TCEs on 7,712 stars ship (planet candidate 3,600,
  astrophysical false positive 8,569, non-transiting phenomenon 319). Figures dated "before the rule-made
  drop" were measured on the 15,737, figures dated "before the 2026-12-09 changes" on the 14,348 TCEs after
  the first drop.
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
- Proxy missing values (CLEAN-10; counts among the 12,488 shipped TCEs): where the transit fit failed
  (1,059 TCEs of the run, 407 shipped;
  `tce_model_snr` = -1), its SNR, degrees of freedom and chi-square are -1, the SNR-to-MES ratio `tce_rsnrmes`
  is negative (the -1 SNR over the MES), every parameter uncertainty is 0, the odd-even depth statistic
  `tce_bin_oedp_stat` is 0 and `tce_num_transits` is 0 for 59 of them (0 nowhere else); all become missing,
  the fitted values stay as reported. The 458 zeros of `tce_bin_oedp_stat` on successful fits stay. The
  centroid statistics the pipeline did not compute (557 to 745 TCEs per block) carry a value of 0 with an
  error of -1, and the flux-weighted centroid statistic -1; both become missing. The four bootstrap statistics
  are -1 for 227 TCEs: missing. Where the weak-secondary test was not computed (`tce_mesmad` = -1 or
  `tce_minmes` = 0, 95 TCEs), `tce_minmes`, `tce_maxmes`, `tce_rminmes`, `tce_rmesmad` (otherwise
  negative, MES over -1) and `tce_mesmad` become missing.
- `tce_quarters` is read as text: a string of 17 zeroes and ones for the quarters whose data reached the
  search (CSV readers drop its leading zeroes as a number), shipped as a category (229 patterns in the
  run, 158 among the shipped TCEs; 71% hold all 17 quarters).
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
  (LEAK-10): 1,540 shipped TCEs sit on such a star (planet candidate 1,310, false positive 228,
  non-transiting 2), and the 18 columns tell them from the rest at ROC AUC 0.9998 (within each class 0.999
  to 1.000; untuned LightGBM, 3 star-grouped folds). In their place the star's Teff, log g, [Fe/H] and radius
  from the Kepler Input Catalog (Brown et al. 2011), built before launch for target selection (`kic_teff`,
  `kic_logg`, `kic_feh`, `kic_radius`; missing for the 611 stars the KIC gives no parameters, 1,141 shipped
  TCEs), and `kic_planet_radius`, the fit's radius ratio `tce_ror` times the KIC radius in Earth radii. They
  are not the values the run used (the run refit every star: Teff differs by a median 220 K even where its
  provenance says KIC). The five KIC columns tell a follow-up star at ROC AUC 0.721 (0.566 to 0.606 within a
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
  Lyrae regions; 1,350 stars lose all their labelled TCEs. Smallest class per test fold 85. The eclipsing-binary
  contaminator match (1,437 false positives in the source, the twins across stars below) is an open question
  to the curator. The other labels are the vetting team's: TCERT's planet candidates and false positives of
  the Q1-Q12
  and Q1-Q16 catalogues (each event looked at by two or more vetters; the Q1-Q16 centroid tests were run by an
  automatic rule system and audited by vetters where it could not decide), the events TCERT's vetters called
  "not KOIs" in Q1-Q12, and the KOIs TCERT flagged not transit-like.
- Selection: the labelled TCEs are the brighter, earlier-vetted ones (median MES 13.1 for the shipped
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
- Potential leak, kept on purpose (twins across stars): 3,063 labelled TCEs have a labelled twin on another
  star (period within 0.01%, epoch within 2 hours), a contaminating star's signal seen on its neighbours; twin
  labels agree for 99.1% of the pairs against 55.7% expected, and part of them are the ephemeris-match rule.
  16.2% of the test TCEs have a twin in training, about the share of the unlabelled TCEs the use case
  classifies (14.3%), and the vetters matched ephemerides across the run, so it stays (splits_comment;
  figures before the rule-made drop; on the 12,488 TCEs shipped since 2026-12-09, 2,529 have a twin over
  the run's TCEs and 12.1% of the test TCEs have a twin in training).
- Row context and sibling summaries (curator's decision, 2026-12-09): a model reads one TCE at a time
  (`context="none"`), so it cannot count a test star's shipped TCEs against `tce_count_on_star` or
  `tce_plnt_num` and learn how many went unlabelled or were dropped (2,293 shipped TCEs sit on a star with a
  TCE we do not ship: 7% planet candidates against 34% on the other stars). What a vetter reads off the
  star's other TCEs is shipped instead, computed in `_clean` over all 20,367 TCEs of the run, labelled or not,
  before any row is dropped: `sibling_nearest_period_log_ratio` (the log period ratio of the star's TCE
  nearest in period), `sibling_nearest_period_ratio_offset` (that ratio's distance to a whole number, as a
  share of the ratio), `sibling_nearest_mes_ratio` (that TCE's MES over this one's) and
  `siblings_within_1pct_period` (the star's TCEs within 1% in period); the number of the star's other TCEs is
  `tce_count_on_star` minus one. Missing (0 for the count) on the 3,561 shipped TCEs of single-TCE stars. Two
  TCEs at one period are an eclipsing binary's primary and secondary or its residuals, which the vetters call
  false positives: 6,946 of the 6,953 shipped TCEs with a sibling within 1% are false positives (the
  Autovetter's first attribute is the same comparison). Untuned LightGBM, 3 star-grouped folds x 3 seeds:
  0.2552 log loss without the summaries, 0.1699 with them (macro ROC AUC 0.993); the unlabelled-sibling count
  adds nothing over them (0.1697), and dropping `tce_count_on_star` changes nothing (0.1698).
- Time basis: RetrospectiveFillIn: one pipeline run (Q1-Q17 DR24, Kepler data of May 2009 to May 2013, table of 2015-01-15) whose 20,367 events the Autovetter classifies at once, 15,737 with training labels (12,488 shipped) and 4,630 without; the table dates no event, and 72% of the unlabelled events sit on stars with no labelled event. Not tested: a later run or another mission (DR25, K2, TESS), and the drift from the bright, early-vetted labelled events to the faint unlabelled ones. The labels come from two vetting campaigns (Q1-Q12 and Q1-Q16) that the table cannot key, so the rows have no temporal order (at most one window under the temporal-split rules); DR25 re-processes the same quarters.

## Splits

Repeated 3-fold cross-validation keeping each group of `kepid` whole (shuffled group k-fold, a new draw per repeat), stratified on `disposition`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 12,488 rows (SPLIT-33).

The source scores the random forest out-of-bag on random TCEs (KSCI-19091 section 8.1), which leaves the other TCEs of an eclipsing binary in training; Shallue and Vanderburg 2018 split TCEs at random too. Twins across stars stay split as they fall: 3,063 labelled TCEs share their period (within 0.01%) and epoch (within 2 hours) with a labelled TCE on another star, the same contaminating signal, and 16.2% of the test TCEs have a twin in training, against 14.3% of the unlabelled TCEs the use case classifies; holding out whole families of twins gives a log loss of 0.340 against 0.260 (0.616 against 0.219 on the linked TCEs; untuned LightGBM, grouped 3-fold; all figures on the 15,737 labelled TCEs, before the TCEs whose class a rule fixed were dropped). On the 12,488 TCEs shipped since 2026-12-09, with the sibling summaries, 12.1% of the test TCEs have a twin in training, and grouping by star and ephemeris family gives 0.1702 against 0.1699 (untuned LightGBM, 3 star-grouped folds x 3 seeds).

3 repeat(s) x 3 fold(s) with seed 4267; train 8,304 to 8,365 rows, test 4,123 to 4,184 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 8304 | 4184 |
| 0 | 1 | 8307 | 4181 |
| 0 | 2 | 8365 | 4123 |
| 1 | 0 | 8342 | 4146 |
| 1 | 1 | 8325 | 4163 |
| 1 | 2 | 8309 | 4179 |
| 2 | 0 | 8332 | 4156 |
| 2 | 1 | 8312 | 4176 |
| 2 | 2 | 8332 | 4156 |

## Group structure

One group is a target star (its Kepler Input Catalog id): 7,712 stars hold the 12,488 shipped TCEs, 4,041 with one and 3,671 with 2 to 8. TCEs of one star share the star's parameters, light curve and pixels, and an eclipsing binary leaves its primary, its secondary and their residuals as several TCEs at related periods, which the Autovetter labels alike (KSCI-19091 section 6.2). 72% of the 4,630 TCEs the Autovetter classified without a label sit on stars with no labelled TCE, so the use case meets new stars. Each TCE is one prediction, made from its own row (`context="none"`): the pipeline has reported every TCE of the star by then, and the row carries their count, its detection order and summaries of the star's other TCEs computed over the whole run, so no model reads the other test rows of a star.

| field | value |
|---|---|
| group column | `kepid` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 7,712 |
| rows per group (min / median / max) | 1 / 1.0 / 8 |
| largest group | 0.1% of the rows |
| test groups per fold | 2,566 to 2,579 |
| groups of two or more rows with a single label | 97.2% |
| nearest neighbour in the same group | 16.1% of the rows (chance: 0.0%) |
| label variance explained by the group | 0.98 (shuffled groups: 0.62) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `dataset_pure_feature_value`: `siblings_within_1pct_period` 1 to 3: 6,946 of the 6,953 shipped TCEs with another TCE of the star within 1% in period are false positives. Two TCEs at one period are an eclipsing binary's primary and secondary or their residuals, which the vetters call false positives; the summary is computed over all TCEs of the run, labelled or not, and is the Autovetter's first attribute (curator's decision on the sibling summaries, 2026-12-09).
- `task_group_labels_mismatch`: The label is per TCE: 103 of the 3,671 stars with two or more shipped TCEs carry two classes. A star's TCEs often share one class because an eclipsing binary leaves several TCEs at related periods (6,953 shipped TCEs have a sibling within 1% in period), and the non-transiting labels left after the 2026-12-09 drop are few (319).

## Data checks

### Feature summary

<details>
<summary>Show the table (84 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| tce_quarters | category | 0 | 0 | 158 | 11111111111111111, 11111011101110111, 11111101110111011, 00011111111111111, 111… |
| disposition | category | 0 | 0 | 3 | astrophysical false positive, planet candidate, non-transiting phenomenon |
| sibling_nearest_period_log_ratio | float64 | 3561 | 28.52 | 8365 | 0.0, -0.6931, 0.0, 0.0, 0.0, 0.0, 0.0001, 0.0, -0.0001, 0.0 |
| sibling_nearest_period_ratio_offset | float64 | 3561 | 28.52 | 5406 | 0.0, 0.0, 0.0001, 0.0, 0.0, 0.0164, 0.0, 0.0, 0.0, 0.0 |
| sibling_nearest_mes_ratio | float64 | 3561 | 28.52 | 8907 | 1.0, 0.973, 0.9545, 0.6627, 1.0435, 0.8548, 0.9349, 1.0277, 1.04, 1.0697 |
| kic_teff | float64 | 1141 | 9.14 | 3120 | 5737.0, 5675.0, 7501.0, 5544.0, 5497.0, 5864.0, 5583.0, 5915.0, 7451.0, 5679.0 |
| kic_logg | float64 | 1141 | 9.14 | 1483 | 4.549, 4.587, 4.519, 4.465, 4.57, 4.443, 4.54, 4.492, 4.598, 4.41 |
| kic_feh | float64 | 1141 | 9.14 | 1256 | -0.063, -0.121, -0.12, -0.145, -0.107, -0.088, -0.139, -0.074, -0.065, -0.073 |
| kic_radius | float64 | 1141 | 9.14 | 2220 | 0.927, 1.045, 0.871, 0.888, 0.962, 0.916, 0.948, 0.93, 0.865, 0.89 |
| kic_planet_radius | float64 | 1141 | 9.14 | 11347 | 9.547, 2.2601, 2.7285, 2.3607, 2.2627, 1.1274, 0.62, 4.6312, 1.3582, 3.3216 |
| tce_fwm_stat | float64 | 761 | 6.09 | 11292 | 10.85, 10.666, 11.851, 10.791, 20.286, 10.806, 10.239, 2.8857, 13.2, 11.669 |
| tce_fwm_sra_err | float64 | 745 | 5.97 | 1987 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| tce_fwm_sra | float64 | 745 | 5.97 | 11510 | 19.5689, 19.6239, 19.1799, 19.1631, 19.7653, 19.3894, 19.5711, 19.0968, 19.5369… |
| tce_fwm_sdec_err | float64 | 745 | 5.97 | 2015 | 0.0001, 0.0001, 0.0001, 0.0002, 0.0002, 0.0002, 0.0001, 0.0001, 0.0002, 0.0001 |
| tce_fwm_sdec | float64 | 745 | 5.97 | 11713 | 46.9202, 47.8109, 39.5981, 43.8448, 41.794, 41.689, 43.4161, 39.5758, 41.9147, … |
| tce_fwm_pdeco_err | float64 | 733 | 5.87 | 2263 | 0.0001, 0.0001, 0.0, 0.0001, 0.0, 0.0001, 0.0001, 0.0001, 0.0, 0.0 |
| tce_fwm_pdeco | float64 | 733 | 5.87 | 10109 | 0.0001, 0.0002, 0.0, 0.0, 0.0, 0.0002, -0.0001, -0.0003, 0.0001, 0.0 |
| tce_fwm_prao_err | float64 | 728 | 5.83 | 2232 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0, 0.0001, 0.0001, 0.0, 0.0, 0.0 |
| tce_fwm_prao | float64 | 728 | 5.83 | 10152 | 0.0002, -0.0001, 0.0, 0.0, -0.0001, 0.0, 0.0002, 0.0, 0.0, 0.0001 |
| tce_fwm_srao_err | float64 | 691 | 5.53 | 2052 | 1.02, 1.03, 1.04, 1.05, 1.08, 1.17, 1.06, 1.16, 1.09, 1.19 |
| tce_fwm_srao | float64 | 691 | 5.53 | 9848 | -0.1742, -1.135, 1.056, -1.072, 1.376, 1.302, 0.1187, 1.665, 0.1066, 0.2795 |
| tce_fwm_sdeco_err | float64 | 691 | 5.53 | 2061 | 1.01, 1.02, 1.04, 1.06, 1.16, 1.08, 1.03, 1.12, 1.14, 1.23 |
| tce_fwm_sdeco | float64 | 691 | 5.53 | 9817 | 1.04, -1.074, -0.1613, -1.804, 1.053, 1.064, -1.486, -0.401, 1.068, -1.205 |
| tce_dicco_mdec_err | float64 | 584 | 4.68 | 1381 | 0.0668, 0.106, 0.067, 0.115, 0.153, 0.0669, 0.146, 0.13, 0.107, 0.109 |
| tce_dicco_mdec | float64 | 584 | 4.68 | 11712 | 0.1246, 0.1167, -0.3713, -0.0316, -0.191, 0.0399, 0.3991, 0.1098, 0.3169, 0.5071 |
| tce_dicco_mra_err | float64 | 584 | 4.68 | 1386 | 0.0668, 0.104, 0.109, 0.0669, 0.067, 0.121, 0.114, 0.102, 0.161, 0.107 |
| tce_dicco_mra | float64 | 584 | 4.68 | 11698 | 0.1693, -0.2097, 1.1754, 0.0534, -0.1943, 0.0653, 0.0264, -0.1672, -1.0263, -0.… |
| tce_dicco_msky_err | float64 | 584 | 4.68 | 1429 | 0.0668, 0.101, 0.0669, 0.136, 0.108, 0.112, 0.142, 0.115, 0.067, 0.131 |
| tce_dicco_msky | float64 | 584 | 4.68 | 11436 | 0.4779, 0.1374, 0.1386, 0.1546, 0.1384, 0.2106, 1.2118, 0.496, 0.1388, 5.4767 |
| tce_dikco_mdec_err | float64 | 557 | 4.46 | 1379 | 0.147, 0.148, 0.203, 0.105, 0.109, 0.101, 0.106, 0.161, 0.151, 0.111 |
| tce_dikco_mdec | float64 | 557 | 4.46 | 11678 | 0.1136, 0.1377, -0.1398, -0.1807, -0.3197, 0.1864, -0.2225, -2.2786, -0.2462, -… |
| tce_dikco_mra_err | float64 | 557 | 4.46 | 1395 | 0.104, 0.111, 0.126, 0.109, 0.103, 0.108, 0.106, 0.112, 0.119, 0.128 |
| tce_dikco_mra | float64 | 557 | 4.46 | 11687 | 0.2212, -0.4424, -0.1218, 0.1979, -0.1085, -0.2132, 0.2493, -0.1191, -0.1143, -… |
| tce_dikco_msky_err | float64 | 557 | 4.46 | 1407 | 0.101, 0.127, 0.159, 0.108, 0.105, 0.134, 0.148, 0.146, 0.111, 0.18 |
| tce_dikco_msky | float64 | 557 | 4.46 | 11433 | 1.0871, 0.176, 0.1217, 0.2661, 0.1359, 0.1189, 0.2494, 1.849, 0.1029, 0.2402 |
| tce_bin_oedp_stat | float64 | 407 | 3.26 | 9779 | 0.0, 1.338, 1.098, 0.1817, 1.272, 1.079, 2.323, 1.637, 0.1511, 0.1348 |
| tce_model_snr | float64 | 407 | 3.26 | 6333 | 10.28, 10.24, 10.47, 10.3, 10.45, 10.74, 11.02, 10.4, 11.23, 12.27 |
| tce_model_dof | float64 | 407 | 3.26 | 6992 | 19920.0, 16600.0, 24260.0, 26650.0, 19630.0, 38340.0, 20060.0, 28330.0, 27210.0… |
| tce_model_chisq | float64 | 407 | 3.26 | 6699 | 23200.0, 32550.0, 21120.0, 20100.0, 23750.0, 30330.0, 10050.0, 29030.0, 23820.0… |
| tce_time0bk_err | float64 | 407 | 3.26 | 12027 | 0.0036, 0.0019, 0.0035, 0.0014, 0.0047, 0.0015, 0.0031, 0.0033, 0.0102, 0.0044 |
| tce_impact_err | float64 | 407 | 3.26 | 9889 | 2.019, 1.274, 1.072, 11.07, 3.075, 12.58, 1.573, 1.007, 1.047, 1.558 |
| tce_duration_err | float64 | 407 | 3.26 | 8787 | 1.063, 0.1271, 0.1648, 1.104, 0.132, 0.1367, 0.1854, 0.1171, 0.1343, 0.1993 |
| tce_ingress_err | float64 | 407 | 3.26 | 7984 | 0.1371, 0.1274, 0.2078, 0.1352, 0.1025, 0.146, 0.1833, 0.151, 0.1079, 0.197 |
| tce_depth_err | float64 | 407 | 3.26 | 7717 | 14.72, 12.59, 10.31, 11.12, 13.07, 10.85, 10.54, 11.88, 10.44, 12.68 |
| tce_period_err | float64 | 407 | 3.26 | 12000 | 0.0, 0.0001, 0.0, 0.0, 0.0, 0.0, 0.0001, 0.0, 0.0, 0.0 |
| tce_ror_err | float64 | 407 | 3.26 | 12080 | 0.0011, 0.0429, 0.0151, 0.0005, 0.0176, 0.0021, 0.0008, 0.0027, 0.002, 0.0008 |
| tce_dor_err | float64 | 407 | 3.26 | 12080 | 15.4633, 68.2853, 98.3781, 0.9422, 287.029, 0.0312, 0.0253, 7.7704, 6.271, 0.01… |
| tce_incl_err | float64 | 407 | 3.26 | 9624 | 110.3, 118.7, 106.3, 114.1, 12.24, 17.14, 12.5, 171.0, 11.05, 126.7 |
| tce_rsnrmes | float64 | 407 | 3.26 | 3429 | 1.051, 1.054, 1.038, 1.06, 1.061, 1.042, 1.057, 1.053, 1.046, 1.041 |
| boot_fap | float64 | 227 | 1.82 | 10354 | 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 |
| boot_mesthresh | float64 | 227 | 1.82 | 9851 | 7.494, 7.5016, 7.5611, 7.4704, 7.178, 7.3794, 7.3692, 7.3696, 7.3314, 7.5853 |
| boot_mesmean | float64 | 227 | 1.82 | 11822 | -0.109, -0.1328, -3.1367, -1.3378, -1.3632, -0.1002, -1.3125, -0.6825, -1.0387,… |
| boot_messtd | float64 | 227 | 1.82 | 4882 | 1.0864, 1.0593, 1.0797, 1.0959, 1.0992, 1.053, 1.0673, 1.0726, 1.0522, 1.0545 |
| tce_mesmad | float64 | 95 | 0.76 | 6762 | 0.7517, 0.6712, 1.009, 0.7209, 0.6943, 1.064, 0.7029, 0.6889, 0.6816, 0.7987 |
| tce_minmes | float64 | 95 | 0.76 | 6251 | -2.955, -10.37, -10.53, -10.57, -10.88, -3.2, -2.987, -11.37, -2.701, -10.47 |
| tce_maxmes | float64 | 95 | 0.76 | 6546 | 0.0, 10.36, 11.19, 10.57, 2.484, 2.819, 12.09, 3.084, 10.89, 10.3 |
| tce_rmesmad | float64 | 95 | 0.76 | 8200 | 13.79, 16.35, 16.22, 2.15, 18.16, 14.12, 13.94, 10.38, 1.889, 11.33 |
| tce_rminmes | float64 | 95 | 0.76 | 7963 | 1.007, 1.033, 1.097, 1.063, 0.1484, 1.015, 1.011, 0.1557, 1.086, 1.027 |
| tce_num_transits | float64 | 59 | 0.47 | 2415 | 7.0, 31.0, 4.0, 11.0, 111.0, 34.0, 8.0, 9.0, 16.0, 44.0 |
| ra | float64 | 0 | 0 | 7690 | 297.6839, 300.1235, 297.6218, 298.5297, 297.1151, 294.3385, 294.7226, 291.1119,… |

(24 more rows not shown)

</details>

### Target distribution

| disposition | count | pct |
|---|---|---|
| astrophysical false positive | 8569 | 68.62 |
| planet candidate | 3600 | 28.83 |
| non-transiting phenomenon | 319 | 2.55 |

### Numeric features

<details>
<summary>Show the table (82 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| ra | 12488 | 292.876 | 4.84544 | 279.856 | 301.721 |
| dec | 12488 | 43.6179 | 3.54286 | 36.5774 | 52.336 |
| kepid | 12488 | 7.55879e+06 | 2.62327e+06 | 757450 | 1.29351e+07 |
| tce_plnt_num | 12488 | 1.59161 | 0.808143 | 1 | 8 |
| tce_num_transits | 12429 | 724.023 | 724.81 | 3 | 2678 |
| tce_max_sngle_ev | 12488 | 19.3293 | 80.9789 | 2.315 | 4480 |
| tce_max_mult_ev | 12488 | 91.0174 | 451.403 | 7.103 | 18290 |
| tce_fwm_sra_err | 11743 | 1.71279e-05 | 3.05309e-05 | 1.3e-08 | 0.0027 |
| tce_fwm_sra | 11743 | 19.523 | 0.322574 | 18.657 | 20.1148 |
| tce_fwm_sdec_err | 11743 | 0.000185777 | 0.000300066 | 1.46e-07 | 0.0216 |
| tce_fwm_sdec | 11743 | 43.6199 | 3.54837 | 36.5769 | 52.3379 |
| tce_fwm_srao_err | 11797 | 0.682835 | 1.8608 | 0.000449 | 149 |
| tce_fwm_srao | 11797 | 0.0348254 | 25.5676 | -862.5 | 1923 |
| tce_fwm_sdeco_err | 11797 | 0.678876 | 1.43645 | 0.000525 | 103 |
| tce_fwm_sdeco | 11797 | 0.138913 | 20.0598 | -370.3 | 1053 |
| tce_fwm_prao_err | 11760 | 0.00153185 | 0.0333944 | 5.03e-06 | 2.31 |
| tce_fwm_prao | 11760 | 0.000124594 | 0.016748 | -0.598 | 1.003 |
| tce_fwm_pdeco_err | 11755 | 0.00207107 | 0.0455321 | 4.36e-06 | 3.1 |
| tce_fwm_pdeco | 11755 | 6.41832e-05 | 0.0149704 | -0.7425 | 0.4567 |
| tce_fwm_stat | 11727 | 5707.18 | 89231.2 | 0.00090204 | 7.3685e+06 |
| tce_dicco_mdec_err | 11904 | 0.401804 | 0.488966 | 0.0667 | 26.9 |
| tce_dicco_mdec | 11904 | 0.0330567 | 2.34627 | -75.918 | 44.647 |
| tce_dicco_mra_err | 11904 | 0.391311 | 0.439721 | 0.0667 | 15.4 |
| tce_dicco_mra | 11904 | -0.0170654 | 2.17626 | -21.891 | 45.261 |
| tce_dicco_msky_err | 11904 | 0.453163 | 0.571224 | 0.0667 | 30 |
| tce_dicco_msky | 11904 | 1.56475 | 2.79174 | 0.00048785 | 88.386 |
| tce_dikco_mdec_err | 11931 | 0.396932 | 0.528133 | 0.0667 | 27.5 |
| tce_dikco_mdec | 11931 | 0.00763107 | 2.52309 | -76.605 | 70.475 |
| tce_dikco_mra_err | 11931 | 0.387958 | 0.497788 | 0.0667 | 20.3 |
| tce_dikco_mra | 11931 | -0.0320577 | 2.3094 | -40.406 | 46.598 |
| tce_dikco_msky_err | 11931 | 0.444461 | 0.622372 | 0.0667 | 31.4 |
| tce_dikco_msky | 11931 | 1.60662 | 3.01975 | 0.0040212 | 89.664 |
| tce_bin_oedp_stat | 12081 | 17.6808 | 585.429 | 0 | 35350 |
| tce_full_conv | 12488 | 0.967168 | 0.178203 | 0 | 1 |
| tce_model_snr | 12081 | 67.1834 | 284.493 | 4.241e-08 | 9386 |
| tce_model_dof | 12081 | 16993.7 | 13367.1 | 57.49 | 59020 |
| tce_model_chisq | 12081 | 14847.5 | 16794.3 | 52.15 | 642200 |
| tce_time0bk_err | 12081 | 44.3194 | 3731.71 | 4.22887e-06 | 407049 |
| tce_time0bk | 12488 | 138.057 | 21.5324 | 131.503 | 556.441 |
| tce_impact_err | 12081 | 1348.91 | 111876 | 0.0001305 | 1.212e+07 |
| tce_impact | 12488 | 0.533969 | 0.326378 | 3.397e-06 | 1 |
| tce_duration_err | 12081 | 1479.98 | 106268 | 0.0006177 | 1.026e+07 |
| tce_duration | 12488 | 4.54127 | 4.11964 | 0.5037 | 57.66 |
| tce_ingress_err | 12081 | 2.62552 | 48.5643 | 0.0007896 | 2849 |
| tce_ingress | 12488 | 0.492582 | 2.41485 | 1.366e-05 | 98.85 |
| tce_depth_err | 12081 | 71.3623 | 1257.65 | 0.3123 | 100600 |
| tce_depth | 12488 | 1769.49 | 11471.9 | 8.17e-07 | 651100 |
| tce_period_err | 12081 | 0.635738 | 48.1811 | 2.14546e-08 | 4580.94 |
| tce_period | 12488 | 13.1716 | 37.4449 | 0.499972 | 550.858 |
| tce_ror_err | 12081 | 0.0158421 | 0.578789 | 1.1408e-05 | 62.0452 |
| tce_ror | 12488 | 0.0231141 | 0.0375195 | 1.14805e-06 | 0.41208 |
| tce_dor_err | 12081 | 410907 | 4.50998e+07 | 0.000357827 | 4.95708e+09 |
| tce_dor | 12488 | 16.0668 | 41.1585 | 1 | 1371.88 |
| tce_incl_err | 12081 | 6476.19 | 320927 | 0.0003497 | 3.457e+07 |
| tce_incl | 12488 | 76.9317 | 18.8208 | 5.431 | 90 |
| tce_robstat | 12488 | 114.945 | 694.445 | 6.815 | 32700 |
| tce_dof2 | 12488 | 696.977 | 709.285 | 2 | 2640 |
| tce_dof1 | 12488 | 9073.67 | 9220.66 | 39 | 34330 |
| tce_chisq2 | 12488 | 13920.4 | 214736 | 0.1424 | 1.231e+07 |
| tce_chisq1 | 12488 | 265014 | 1.60329e+07 | 18.64 | 1.775e+09 |

(22 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| disposition | 1 | astrophysical false positive | 8569 | 68.62 |
| disposition | 2 | planet candidate | 3600 | 28.83 |
| disposition | 3 | non-transiting phenomenon | 319 | 2.55 |
| tce_quarters | 1 | 11111111111111111 | 8912 | 71.36 |
| tce_quarters | 2 | 11111011101110111 | 857 | 6.86 |
| tce_quarters | 3 | 11111101110111011 | 590 | 4.72 |
| tce_quarters | 4 | 00011111111111111 | 554 | 4.44 |
| tce_quarters | 5 | 11110111011101110 | 284 | 2.27 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
