---
report_format: data-foundry-report-v2
unique_name: swan_sf_solar_flare
container_format: 2
checksum: v2:7250369211dd5717140c343157b56208139017e23eba9b2cc274287694c0347a
build: null
build_stale: false
raw_files:
  partition1_instances.tar.gz: dd1c4468597e79adb0c0a705be024358446bcbcb12fe06d7ca9f249bb8790693
  partition2_instances.tar.gz: a1d77ee09e1ac0d9403ebd893a5f92c56adfbd95c8bc3bc3568301238de566c2
  partition3_instances.tar.gz: 6b6c6547b4545ad05788c2fd690ade0ac363efeccdf1d539a850c37acb20c584
  partition4_instances.tar.gz: fa99fb92d4f28057af4649165cee34e5624a9f2666c01e6054cf0bd59609a2f8
  partition5_instances.tar.gz: de6b0126bd1eab2b0fb0314491443054bc0be5cf7a20785e719083151318d497
data:
  n_rows: 309907
  n_features: 128
  dtypes:
    category: 1
    datetime64[ns]: 1
    float64: 126
    int64: 1
  n_test_dataset_rows: null
task:
  target: m_or_x_flare_24h
  problem_type: binary_classification
  metric: log_loss
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: m_or_x_flare_24h
  time_on: obs_end
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 10
  n_folds: 1
  random_state: 4267
  time_horizon: 3
  time_horizon_unit: months
  time_gap: 24
  time_gap_unit: hours
  reason: 'Leaf L-ORDER.windows: a panel of active regions on one calendar, and the
    forecast centre predicts the next

    hours of the regions on the disk now, both regions it has watched and new ones.
    Few regions straddle a

    quarterly cut (a region''s instances span a median of about four days): 0.8% to
    5.0% of a window''s test rows,

    and none of the M or X rows in seven windows, come from a region with training
    rows, so the windows score

    mostly new regions. The gap of 24 hours: an

    instance''s label is the largest flare in the 24 hours after its observation window,
    so the last day before a

    window still has open labels at its start. The source fixes no refit cadence;
    three months is the curator''s

    choice (2026-12-09) after a refit check: a LightGBM refit at every month start
    from September 2013 to

    February 2016, without the date, scores the same pooled log loss for refits every
    1, 3, 6 or 12 months (0.0565

    to 0.0568) and a model 12 months old scores as a fresh one, so the cadence is
    set by what the windows can

    score. The ten quarterly windows hold 2, 7, 6, 6, 9, 9, 9, 14, 13 and 11 flaring
    regions with 6, 19, 21, 18,

    27, 35, 18, 22, 43 and 40 M or X flares (newest first; each flare labels about
    15 consecutive hourly rows):

    the newest window rests on 2 regions and 6 flares and six of the ten hold under
    25 flares, so a window''s score

    turns on a few regions and pooled scores over the ten windows, not per-window
    ones, separate the methods; the windows follow the decline of the solar cycle
    from its 2014 maximum (4.2% M or X

    rows in the oldest window, 1.0% in the newest). Windows are calendar cuts, not
    the source''s five partitions,

    which assign whole regions to one partition but overlap in time at their edges
    and would leave the newest

    test period (partition 5, March 2015 to August 2018) mostly, by calendar span,
    to the thin release after

    February 2016 (28% of its rows, 3 of its 23 flaring regions). A region that crosses
    a cut has its earlier

    instances in training, as the forecaster has seen them; its later instances are
    tested. The windows train on

    95.8%, 92.3%, 87.6%, 82.2%, 75.7%, 70.5%, 65.6%, 60.0%, 54.9% and 50.3% of the
    rows: ten windows against the

    nine an IID split of 309,907 rows would get, and a window before September 2013
    would train on under half of

    the rows. Protocol (LEAK-9): each test row is predicted from the training rows
    and its own features only; a

    method that reads other test rows (a region''s later rows hold its outcome in
    their flare counts, and all

    regions'' later rows in their whole-disk counts and `xr_max_12h`) is called out
    and not benchmarked.'
  n_train:
    min: 155759
    max: 297012
  n_test:
    min: 10990
    max: 20102
bundle_checks:
  ok: true
  errors: []
  warnings:
  - dataset_pure_feature_value
  infos:
  - splits_feature_rare_rate_shift
  accepted: {}
decisions:
- The history ends in February 2016
---

# swan_sf_solar_flare

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `m_or_x_flare_24h`, scored with `log_loss` on temporal splits by `obs_end`. 309,907 rows and 128 features. Source: Other (2020).

Not built yet. The current definition gives checksum `v2:7250369211dd5717140c343157b56208139017e23eba9b2cc274287694c0347a`.

## In brief

**Question.** Will a solar active region produce an M- or X-class flare in the next 24 hours, given the last 12 hours of its magnetic-field measurements?

**Use case.** A space-weather forecast centre issues, every hour, the chance that each active region on the visible Sun produces a major (M or X) flare in the next day, to warn satellite, aviation and power-grid operators (the source's stated research-to-operations aim).

**One row.** One active region at one hour: a 12-hour observation window of its SDO/HMI vector-magnetogram parameters at a 12-minute cadence, summarised (Angryk et al. 2020, SWAN-SF; May 2010 to February 2016).

**Predicted.** Whether the largest GOES X-ray flare the catalogue assigns to the region in the 24 hours right after the window is M1.0 or stronger (about 2% of the instances).

**Known at prediction time.** For each of 24 magnetic-field parameters, its last value and its median, spread, skewness and kurtosis over the 12 hours; the region's B, C, M and X flares in those 12 hours; the Sun's peak X-ray flux in them; the region's distance from the disk centre; the number of steps without a reading (`n_missing_steps`); and the date.

**What the test data stands for.** Later quarters: ten test windows of three months, September 2013 to February 2016, each trained on every instance whose 24-hour outcome window closed before the test window starts.

**Our changes to the source.** Each 60-step multivariate series is summarised into one row by the statistics the source's authors use (Ahmadzadeh et al. 2021), plus the flare and X-ray history of the window; we split by time instead of the source's five partitions, and leave out the sparse release from March 2016 on.

> **Use case fit: approximate (a stand-in with a known gap).** The label is the flare the forecast is about and later quarters are scored on the past, but the parameters come from the definitive SHARP series, reprocessed after the region has crossed the disk (final identity and calibration); a forecaster has only the near-real-time series. On one window, a model trained and tested on that series scores no worse in log loss; the single-parameter baseline scores worse.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/swan_sf_solar_flare.md`](../../../../curation/records/swan_sf_solar_flare.md)
- The original source: <https://doi.org/10.1038/s41597-020-0548-x>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/swan_sf_solar_flare/`. To get them:

```text
We start with the five instance archives of SWAN-SF on Harvard Dataverse (doi:10.7910/DVN/EBCFKM, version 1.2).

mkdir -p local-data-warehouse/swan_sf_solar_flare && cd local-data-warehouse/swan_sf_solar_flare
# partition1_instances.tar.gz ... partition5_instances.tar.gz (5.7 GB, CC0); the file names come from the server
for id in 3642446 3642449 3642433 3642451 3642450; do
  curl -sSLOJ "https://dataverse.harvard.edu/api/access/datafile/$id"
done
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `partition1_instances.tar.gz` | Other publication | 1,273,859,189 |  | `dd1c4468597e79ad` |
| `partition2_instances.tar.gz` | Other publication | 1,512,325,420 |  | `a1d77ee09e1ac0d9` |
| `partition3_instances.tar.gz` | Other publication | 736,247,805 |  | `6b6c6547b4545ad0` |
| `partition4_instances.tar.gz` | Other publication | 885,390,803 |  | `fa99fb92d4f28057` |
| `partition5_instances.tar.gz` | Other publication | 1,301,114,492 |  | `de6b0126bd1eab2b` |

On first use, `_prepare_raw_files` writes `swan_sf_instances.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/swan_sf_solar_flare   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/swan_sf_solar_flare   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1038/s41597-020-0548-x |
| year | 2020 |
| domain | physics & astronomy |
| license | CC0 1.0 |
| data_tags | Non-IID, Temporal |
| reference | Angryk2020SWANSF |
| rows x columns | 309,907 x 129 |
| task.target | m_or_x_flare_24h |
| task.problem_type | binary_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | m_or_x_flare_24h |
| task.time_on | obs_end |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | The data paper (Angryk et al. 2020) names no score; the authors' benchmark paper (Ahmadzadeh et al. 2021) reports TSS and HSS2 of hard labels without a fixed threshold, and the field reports several, so the threshold metrics are rejected (MET-6). Operational flare forecasts are issued and verified as probabilities (Brier skill score and reliability; Barnes et al. 2016, Leka et al. 2019), and the M or X rate moves from 1.0% to 4.2% across the test windows with the solar cycle, so calibration is what the forecast's users act on. ROC AUC, the binary fallback, sits at 0.92 to 0.99 for every method, a single raw parameter included, and leaves calibration unscored; log loss of M or X against the rest scores the probabilities. |

<details>
<summary>Feature types: 1 categorical, 0 string, 1 datetime</summary>

- categorical (1): `m_or_x_flare_24h`
- string (0): none
- datetime (1): `obs_end`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{Angryk2020SWANSF,
  author  = {Angryk, Rafal A. and Martens, Petrus C. and Aydin, Berkay and Kempton, Dustin and
             Mahajan, Sushant S. and Basodi, Sunitha and Ahmadzadeh, Azim and Cai, Xumin and
             Filali Boubrahimi, Soukaina and Hamdi, Shah Muhammad and Schuh, Michael A. and
             Georgoulis, Manolis K.},
  title   = {Multivariate time series dataset for space weather data analytics},
  journal = {Scientific Data},
  volume  = {7},
  pages   = {227},
  year    = {2020},
  doi     = {10.1038/s41597-020-0548-x}
}
```

</details>

## Sample rows

The first 5 of 309,907 rows of the final frame (the oldest rows: the frame is sorted by `obs_end`); 12 of 129 columns, the target first. Cells are cut at 40 characters.

| m_or_x_flare_24h | obs_end | TOTUSJH_last | TOTUSJH_median | TOTUSJH_std | TOTUSJH_skew | TOTUSJH_kurtosis | TOTBSQ_last | TOTBSQ_median | TOTBSQ_std | TOTBSQ_skew | TOTBSQ_kurtosis |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 2010-05-01 11:48:00 | 111.337 | 136.816 | 12.7512 | -0.0426945 | -1.03568 | 8.08554e+08 | 1.23806e+09 | 2.57961e+08 | -0.0573973 | -1.48568 |
| No | 2010-05-01 11:48:00 | 43.0083 | 54.2468 | 5.93828 | -0.738664 | -0.584398 | 3.20374e+08 | 4.08162e+08 | 4.72429e+07 | -0.453372 | -1.16992 |
| No | 2010-05-01 11:48:00 | 26.1674 | 39.1489 | 6.9964 | -0.408524 | -0.901807 | 1.99693e+08 | 2.7676e+08 | 3.69882e+07 | -0.619113 | -0.885675 |
| No | 2010-05-01 12:48:00 | 24.1641 | 38.145 | 7.0557 | -0.178265 | -1.18322 | 1.76984e+08 | 2.68734e+08 | 4.07203e+07 | -0.356572 | -1.22816 |
| No | 2010-05-01 12:48:00 | 105.448 | 129.83 | 14.9895 | -0.114472 | -0.919852 | 7.63746e+08 | 1.12949e+09 | 2.66751e+08 | 0.104216 | -1.36216 |

## Curation notes

We start with the 331,185 instance files of `partition1_instances.tar.gz` to `partition5_instances.tar.gz`
(SWAN-SF, Harvard Dataverse doi:10.7910/DVN/EBCFKM, version 1.2).

- Prediction point: the end of an instance's 12-hour observation window (60 steps of 12 minutes; the end of
  the last 12-minute step); the label is the largest flare peaking in the 24 hours from that moment (latency
  0), and consecutive instances of a region start one hour apart (Ahmadzadeh et al. 2021, ApJS 254:23,
  section 2, and the file names). On 84 of the 6,083 M or X instances (1.4%) the label flare had already
  started by then; they are scored as operational forecasts score a flare in progress at the issue time.
- One row per instance, 309,907 after the history cut, 2.0% of them M or X. A fixed per-instance summary is
  the source's own practice: the SWAN-SF authors' benchmark paper (Ahmadzadeh et al. 2021) feeds its models the
  median, standard deviation, skewness, kurtosis and last value of the 24 magnetic-field parameters, and we
  take the same 120 columns (`<parameter>_<statistic>`; `_last` is the last reading that is not missing).
  The parameters are physical quantities integrated over the region (magnetic flux, electric current, current
  helicity, Lorentz force), not descriptors of the image's shape.
- `n_missing_steps`: the number of the 60 steps with no reading of any parameter (gaps in the series); alone
  it scores ROC AUC 0.509. The share of rows with a missing step rises from 5% to 9% a quarter up to 2013 to
  12% to 16% from 2014, with peaks in March and September (the satellite's eclipse seasons): a change in the
  recording, not tied to the label.
- Coverage: the release has no region farther than 70.7 degrees from the disk centre (`HC_ANGLE_last`), so
  limb regions are absent. A region with no strong-field pixel at the window's end has totals of 0 (0.6% of
  the rows), and its means are missing on 0.3% of the rows.
- Flare history: the region's B, C, M and X flares within the window (`B_flares_12h` ... `X_flares_12h`, the
  GOES catalogue matched by NOAA number), the Sun's peak 1-8 Angstrom flux in the window (`xr_max_12h`; the
  release's -99999 for no reading is missing), and the region's angle from the disk centre at the window's
  end (`HC_ANGLE_last`). The paper counts them among its 51 flare-predictive parameters; all are known at the
  prediction point.
- Potential leak, kept on purpose: the parameters are read from the definitive SHARP series (hmi.sharp_cea_720s;
  the paper: "we have used the definitive series ... The NRT series is useful for space weather forecasting in
  an operational context"), which is "processed after observing a HARP for its entire rotation". SHARP keywords
  use only the pixels inside the region's HARP and above the noise mask (Bobra et al. 2014), so the size of the
  box adds nothing; the later reads are the region's identity after its whole passage (regions that merge later
  can already be one HARP early on) and the final calibration. A forecaster reads the near-real-time series
  `hmi.sharp_cea_720s_nrt`, archived at JSOC from 2012-09-14: it covers every test window, not the training rows
  before it, and has no keywords for the six Lorentz-force parameters (TOTFX/Y/Z, EPSX/Y/Z). Its keywords before 2014 are a
  different product (20% to 40% zeros, `R_VALUE` missing), so the as-deployed series cannot cover the training
  years before 2014; from 2014 its values run about 20% higher than the definitive ones (median ratio 1.20,
  10th to 90th percentile 1.07 to 1.51), unevenly across regions. Measured on the six-month window from
  September 2014 (the windows used before 2026-12-09), on the 90% of test rows with at least 48 of 60
  near-real-time steps, the 18 other parameters rebuilt from each series, training on January to August 2014:
  trained and tested on near-real-time inputs, a tuned LightGBM (3 seeds) scores log loss 0.0716 against 0.0747
  on the definitive series (-4%), so a fitted model gains nothing from the definitive series; `TOTUSJH_last`
  fitted alone scores 0.0603 against 0.0512 (+18%), so the definitive series flatters the single-parameter
  baseline. A model trained on the definitive series and tested on near-real-time inputs loses through the
  level shift (+2.3% log loss for LightGBM, x3.8 for a logistic regression). Limits: one window, 8 months of
  training, the six Lorentz-force parameters still definitive.
- Left out: the location and coordinate columns (LAT/LON bounds, CRVAL, CRLN/CRLT), the quality flags
  (QUALITY, XR_QUAL, IS_TMFI, SPEI), the location-matched flare twins (`*_LOC`) and the flare-label strings.
  `harp` (the region's number) and `partition` are identifiers; the date stays as `obs_end`.
- Target (CLEAN-25): "Yes" when the label's GOES class is M or X (the folder `FL`, the source's binary schema
  "M- or X-class flares (>=M1.0) are considered flaring"), "No" for flare-quiet, B and C (folder `NF`). The
  threshold is M1.0 on the release's GOES classes, which carry the 0.7 scaling of the GOES-13/15 fluxes that
  NOAA removed in 2020 (the addenda's flux matches the class strings, median ratio 1.02; NOAA's unscaled
  GOES-15 flux is 1.41 times the addenda's), so it is about M1.4 on today's scale; we keep the source's
  schema.
- History: we keep the instances whose observation window ends before 2016-03-01 and leave out the 21,278
  later ones (6.4%). From March 2016 the release thins out in ways the Sun does not explain: March 2016 holds
  73 instances a day against 108 to 162 in the months before, and 6.1 regions a day against 6.6 to 8.6; then no
  instance from 2016-04-13 to 2016-06-12, from 2016-06-13 to 2016-10-01, from 2016-10-01 to 2017-03-16 and from
  2017-08-01 to 2017-08-27, and 3 to 40 regions a quarter until August 2018 against 120 to 190 from late 2011 to
  2015 (45 to 73 a quarter in 2010 and early 2011, near the solar minimum: part of a drop in regions can be the
  Sun's, the holes of months cannot). The 30 months hold 151 flaring instances from three regions, too few to
  score a test window of the use case's cadence (the decision table).
- Protocol (LEAK-9): later test rows carry a row's outcome. The label counts the region's flares that the
  region's rows 12 and 24 hours later hold in their flare counts; `harp` is not shipped, but the region can be
  rebuilt from the shipped columns (96.7% of rows link to the region's next hour on the magnetic totals and
  `HC_ANGLE_last`), so the later-rows probe's 0 flags (it finds no region key) do not mean there is no
  channel. Linking a region's later rows takes the log loss of a regularised LightGBM from 0.0595 to 0.0149
  on the ten windows, and reaches 78% of the positives (34% to 89% per window). Without linking, the flare
  counts and the flux (`xr_max_12h`, the same for every row at one time) of all regions' later rows leak at
  the whole-disk level: 0.0253. Each test row is predicted from the training
  rows and its own features only; no feature or model step may read other test rows, and a method that does is
  called out and not benchmarked.
- Note: one parameter nearly sets the ranking. The total unsigned current helicity at the window's end
  (`TOTUSJH_last`), chosen on every training side as the best single column, scores ROC AUC 0.915 to 0.989
  used as it is on the ten windows; fitted by a logistic regression on its log, it scores log loss 0.027 to
  0.096 (dummy 0.060 to 0.190). Tuned on the training side's last six months (24 configurations, 3 seeds;
  measured 2026-12-09 on the ten windows), a logistic regression on all features lowers the log loss on eight
  windows by 7% to 18% and is within 0.0012 on 2014-09 and 2014-12 (mean -0.0050, SD 0.0035 over the
  windows); a tuned LightGBM is ahead on seven and behind on 2014-12, 2013-09 and 2014-09 (by 31%, 12% and
  11%). Untuned LightGBM is behind the helicity on nine windows (by up to 115%) and CatBoost on all ten (by
  28% to 129%): their probabilities do not follow the event rate's shift across the cycle. On near-real-time
  inputs (the leak note) the helicity fitted alone does worse (+18% log loss) and a tuned LightGBM does not
  (-4%): the definitive series flatters the helicity, not a fitted model. Most of the score
  ranks regions against each other (large, complex regions flare); among the instances of the regions that
  flare in a window, LightGBM ranked the hours better than the helicity on three of the five six-month windows
  used before 2026-12-09 and worse on two.
- Note: the series' summaries keep what a sequence model reads. On the five six-month windows used before
  2026-12-09 and the 24 SHARP parameters alone (no flare history, no date), a 1D convolutional network on the 60
  steps (3 seeds, epochs chosen on the training side's last six months) scores log loss 0.039, 0.040, 0.051,
  0.056 and 0.101 (newest first) against 0.039, 0.041, 0.057, 0.060 and 0.089 for a regularised LightGBM on the
  120 statistics: ahead on four windows, by 0.0001 to 0.0064, behind on 2013-09 by 0.011, a mean difference
  under 0.0001. LightGBM on the 24 last values alone scores within 0.002 log loss and 0.005 ROC AUC of the 120
  statistics on every window, and the flare and X-ray history adds -0.001 to 0.004 ROC AUC (3 seeds per window).
- Note: `C_flares_12h = 0` holds 92% of the rows at 0.5% M or X against 2.0% overall: a region without a recent
  C flare rarely produces a major one, an expected effect of a feature known at the prediction point. The
  number format of the values alone scores ROC AUC 0.949 because it follows their size (the totals of large
  regions), not a recording difference between the classes.
- Note: the date `obs_end` is a model input, as the framework makes a time column of the prediction point.
  A forecaster would not give a flare model the calendar date: the solar cycle is not monotone and every test
  window lies past the training dates. On the ten windows a tuned LightGBM has a higher log loss with the
  date on five, by 0.0018 to 0.025 (2013-09), and a lower one on the other five by at most 0.004 (mean 0.0578
  against 0.0539); a LightGBM refit monthly from September 2013 to February 2016 has a 10% higher log loss
  with the date than without it. On the six-month windows used before 2026-12-09, LightGBM lost up to 0.012
  ROC AUC with the date and had a lower Brier skill score on all five, by up to 0.21 (2013-09).
- Files not read: `SWAN.tar.gz` holds the per-region series the instances were cut from (the same data);
  `addenda.tar.gz` the flare catalogues and GOES flux used to label them (no new rows).

## Splits

Expanding-window temporal splits: 10 test window(s) of 3 months, starting at 2015-12-01, 2015-09-01, 2015-06-01, 2015-03-01, 2014-12-01, 2014-09-01, 2014-06-01, 2014-03-01, 2013-12-01, 2013-09-01, newest first; train is all earlier data up to a gap of 24 hours. The test windows by `obs_end`, as listed: 2015-12-01 to 2016-02-29 (12,798 test, 297,012 train rows); 2015-09-01 to 2015-11-30 (10,990 test, 286,021 train rows); 2015-06-01 to 2015-08-31 (14,413 test, 271,591 train rows); 2015-03-01 to 2015-05-31 (16,837 test, 254,807 train rows); 2014-12-01 to 2015-02-28 (20,102 test, 234,492 train rows); 2014-09-01 to 2014-11-30 (16,225 test, 218,414 train rows); 2014-06-01 to 2014-08-31 (15,140 test, 203,263 train rows); 2014-03-01 to 2014-05-31 (17,262 test, 186,065 train rows); 2013-12-01 to 2014-02-28 (15,913 test, 169,995 train rows); 2013-09-01 to 2013-11-30 (14,329 test, 155,759 train rows).

Leaf L-ORDER.windows: a panel of active regions on one calendar, and the forecast centre predicts the next
hours of the regions on the disk now, both regions it has watched and new ones. Few regions straddle a
quarterly cut (a region's instances span a median of about four days): 0.8% to 5.0% of a window's test rows,
and none of the M or X rows in seven windows, come from a region with training rows, so the windows score
mostly new regions. The gap of 24 hours: an
instance's label is the largest flare in the 24 hours after its observation window, so the last day before a
window still has open labels at its start. The source fixes no refit cadence; three months is the curator's
choice (2026-12-09) after a refit check: a LightGBM refit at every month start from September 2013 to
February 2016, without the date, scores the same pooled log loss for refits every 1, 3, 6 or 12 months (0.0565
to 0.0568) and a model 12 months old scores as a fresh one, so the cadence is set by what the windows can
score. The ten quarterly windows hold 2, 7, 6, 6, 9, 9, 9, 14, 13 and 11 flaring regions with 6, 19, 21, 18,
27, 35, 18, 22, 43 and 40 M or X flares (newest first; each flare labels about 15 consecutive hourly rows):
the newest window rests on 2 regions and 6 flares and six of the ten hold under 25 flares, so a window's score
turns on a few regions and pooled scores over the ten windows, not per-window ones, separate the methods; the windows follow the decline of the solar cycle from its 2014 maximum (4.2% M or X
rows in the oldest window, 1.0% in the newest). Windows are calendar cuts, not the source's five partitions,
which assign whole regions to one partition but overlap in time at their edges and would leave the newest
test period (partition 5, March 2015 to August 2018) mostly, by calendar span, to the thin release after
February 2016 (28% of its rows, 3 of its 23 flaring regions). A region that crosses a cut has its earlier
instances in training, as the forecaster has seen them; its later instances are tested. The windows train on
95.8%, 92.3%, 87.6%, 82.2%, 75.7%, 70.5%, 65.6%, 60.0%, 54.9% and 50.3% of the rows: ten windows against the
nine an IID split of 309,907 rows would get, and a window before September 2013 would train on under half of
the rows. Protocol (LEAK-9): each test row is predicted from the training rows and its own features only; a
method that reads other test rows (a region's later rows hold its outcome in their flare counts, and all
regions' later rows in their whole-disk counts and `xr_max_12h`) is called out and not benchmarked.

10 repeat(s) x 1 fold(s) with seed 4267; train 155,759 to 297,012 rows, test 10,990 to 20,102 rows. Prediction horizon: 3 months. Gap between train and test: 24 hours.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 297012 | 12798 | 2010-05-01 11:48:00 | 2015-11-29 23:48:00 | 2015-12-01 00:00:00 | 2016-02-29 23:48:00 |
| 1 | 0 | 286021 | 10990 | 2010-05-01 11:48:00 | 2015-08-30 23:36:00 | 2015-09-01 00:00:00 | 2015-11-30 23:48:00 |
| 2 | 0 | 271591 | 14413 | 2010-05-01 11:48:00 | 2015-05-30 23:36:00 | 2015-06-01 00:00:00 | 2015-08-31 23:36:00 |
| 3 | 0 | 254807 | 16837 | 2010-05-01 11:48:00 | 2015-02-27 23:48:00 | 2015-03-01 00:00:00 | 2015-05-31 23:48:00 |
| 4 | 0 | 234492 | 20102 | 2010-05-01 11:48:00 | 2014-11-29 23:48:00 | 2014-12-01 00:00:00 | 2015-02-28 23:48:00 |
| 5 | 0 | 218414 | 16225 | 2010-05-01 11:48:00 | 2014-08-30 23:48:00 | 2014-09-01 00:00:00 | 2014-11-30 23:48:00 |
| 6 | 0 | 203263 | 15140 | 2010-05-01 11:48:00 | 2014-05-30 23:48:00 | 2014-06-01 00:00:00 | 2014-08-31 23:48:00 |
| 7 | 0 | 186065 | 17262 | 2010-05-01 11:48:00 | 2014-02-27 23:48:00 | 2014-03-01 00:12:00 | 2014-05-31 23:36:00 |
| 8 | 0 | 169995 | 15913 | 2010-05-01 11:48:00 | 2013-11-29 23:48:00 | 2013-12-01 00:00:00 | 2014-02-28 23:48:00 |
| 9 | 0 | 155759 | 14329 | 2010-05-01 11:48:00 | 2013-08-30 23:48:00 | 2013-09-01 00:00:00 | 2013-11-30 23:48:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows swan_sf_solar_flare`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2015 - Feb 2016 | 12798 | 0.958 | Yes 1.0% (about 131) | Yes 2.1% (about 6,089) | 0.24 | xr_max_12h (0.24), TOTFY_median (0.23), TOTFY_last (0.23) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 1 | Sep 2015 - Nov 2015 | 10990 | 0.923 | Yes 2.6% (about 290) | Yes 2.0% (about 5,663) | 0.106 | EPSY_median (0.11), EPSY_last (0.10), TOTFY_median (0.08) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 2 | Jun 2015 - Aug 2015 | 14413 | 0.876 | Yes 2.2% (about 317) | Yes 2.0% (about 5,432) | 0.141 | xr_max_12h (0.14), SHRGT45_median (0.10), MEANSHR_median (0.08) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 3 | Mar 2015 - May 2015 | 16837 | 0.822 | Yes 1.1% (about 190) | Yes 2.0% (about 5,058) | 0.132 | xr_max_12h (0.13), TOTFY_median (0.12), TOTFY_last (0.11) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 4 | Dec 2014 - Feb 2015 | 20102 | 0.757 | Yes 2.3% (about 463) | Yes 2.0% (about 4,643) | 0.652 | xr_max_12h (0.65), EPSY_median (0.07), TOTUSJZ_kurtosis (0.07) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 5 | Sep 2014 - Nov 2014 | 16225 | 0.705 | Yes 2.8% (about 452) | Yes 2.1% (about 4,641) | 1.388 | xr_max_12h (1.39), TOTFY_median (0.25), TOTFY_last (0.24) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 6 | Jun 2014 - Aug 2014 | 15140 | 0.656 | Yes 1.7% (about 263) | Yes 2.0% (about 4,055) | 0.221 | EPSY_median (0.22), EPSY_last (0.21), xr_max_12h (0.15) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 7 | Mar 2014 - May 2014 | 17262 | 0.6 | Yes 1.5% (about 267) | Yes 1.9% (about 3,591) | 1.058 | xr_max_12h (1.06), TOTUSJZ_skew (0.11), TOTUSJZ_kurtosis (0.10) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 8 | Dec 2013 - Feb 2014 | 15913 | 0.549 | Yes 4.1% (about 653) | Yes 1.8% (about 3,077) | 1.847 | xr_max_12h (1.85), EPSY_median (0.21), EPSY_last (0.20) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |
| 9 | Sep 2013 - Nov 2013 | 14329 | 0.503 | Yes 4.2% (about 604) | Yes 1.6% (about 2,516) | 0.433 | xr_max_12h (0.43), TOTFY_last (0.30), TOTFY_median (0.30) | 5: n_missing_steps, B_flares_12h, C_flares_12h, ... | nan |

## Decisions

### 1. The history ends in February 2016

From March 2016 on the release thins out and has holes of months; it holds three flaring regions in 30 months.

| half_year | rows | positive_rows | regions | flaring_regions |
|---|---|---|---|---|
| 2010 H1 | 3714 | 16 | 45 | 2 |
| 2010 H2 | 12489 | 48 | 131 | 2 |
| 2011 H1 | 18688 | 402 | 191 | 11 |
| 2011 H2 | 28177 | 627 | 258 | 16 |
| 2012 H1 | 26238 | 389 | 281 | 12 |
| 2012 H2 | 23996 | 589 | 259 | 11 |
| 2013 H1 | 29801 | 333 | 280 | 14 |
| 2013 H2 | 33091 | 798 | 314 | 17 |
| 2014 H1 | 32354 | 934 | 321 | 28 |
| 2014 H2 | 33643 | 835 | 309 | 17 |
| 2015 H1 | 34227 | 529 | 338 | 14 |
| 2015 H2 | 25549 | 476 | 251 | 11 |
| 2016 H1 | 11744 | 107 | 143 | 2 |
| 2016 H2 | 7 | 0 | 3 | 0 |
| 2017 H1 | 5821 | 53 | 46 | 1 |
| 2017 H2 | 7041 | 98 | 80 | 2 |
| 2018 H1 | 3820 | 0 | 37 | 0 |
| 2018 H2 | 785 | 0 | 8 | 0 |

## Bundle checks

0 error(s), 1 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `dataset_pure_feature_value`: 1 feature value(s) determine the class on their own: C_flares_12h = 0.0: 284,073 rows, 99.5% m_or_x_flare_24h=No (overall 98.0%, obs_end 2010-05-01 11:48:00-2016-02-29 23:48:00). (hint: Often a leak: a column derived from the outcome or recorded after it. Check the column's documentation; drop it if so, otherwise accept the warning with the reason.)
- **info** `splits_feature_rare_rate_shift`: 3 feature(s) mostly one value whose other values become much rarer or more common in a test window: `B_flares_12h` (r0f0 5.01% of the train rows other than 0.0, 9.01% of the test rows); `M_flares_12h` (r3f0 1.23% of the train rows other than 0.0, 0.58% of the test rows); `n_missing_steps` (r5f0 8.23% of the train rows other than 0.0, 17.89% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (129 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| m_or_x_flare_24h | category | 0 | 0 | 2 | No, Yes |
| obs_end | datetime64\[ns\] | 0 | 0 | 158491 | 2012-10-20 06:24:00, 2012-10-19 23:24:00, 2012-10-18 18:24:00, 2012-10-18 19:24… |
| MEANPOT_kurtosis | float64 | 1102 | 0.36 | 308742 | -1.1353, 0.4655, 4.4519, 1.7551, 0.1588, -0.9439, -0.4983, -1.4958, -0.6362, 0.… |
| EPSZ_kurtosis | float64 | 1102 | 0.36 | 308742 | 6.8537, 9.2199, -0.3321, -1.3658, -1.3833, -0.3321, 0.0426, -0.2821, -1.5478, -… |
| MEANSHR_kurtosis | float64 | 1102 | 0.36 | 308752 | -1.4574, 5.5949, -0.3907, -0.0282, -0.5698, 0.2864, -0.4873, 0.8718, 1.9904, 5.… |
| SHRGT45_kurtosis | float64 | 1102 | 0.36 | 308620 | 0.0, 10.5113, 1.526, 2.037, 6.5874, 0.4124, -0.4348, 11.0, 21.9333, -1.332 |
| MEANGAM_kurtosis | float64 | 1102 | 0.36 | 308742 | -1.0409, -0.6592, -0.0892, 0.935, 1.1297, 2.4469, -0.323, -0.8226, -0.6592, -1.… |
| MEANGBT_kurtosis | float64 | 1102 | 0.36 | 308743 | 1.5015, -0.6438, -0.4431, -0.29, 2.0325, 2.0325, -1.1862, -1.8829, -0.4417, -1.… |
| MEANGBZ_kurtosis | float64 | 1102 | 0.36 | 308742 | 8.1777, 1.4317, -0.4923, -1.0493, -0.717, -0.6592, -1.3228, -1.4758, -0.3059, 1… |
| MEANGBH_kurtosis | float64 | 1102 | 0.36 | 308739 | -1.6876, -0.9883, 0.0247, -0.6332, 0.1795, 2.8825, -0.2366, 0.1591, -0.2151, 0.… |
| MEANJZH_kurtosis | float64 | 1102 | 0.36 | 308739 | 3.3502, 1.1124, -0.3628, 6.1796, -0.391, -0.223, 1.9384, 0.158, 1.1422, -1.0673 |
| MEANJZD_kurtosis | float64 | 1102 | 0.36 | 308738 | 5.9733, -1.1944, -1.1728, 3.6783, 1.5432, 0.4587, -1.1485, -0.5162, -0.5162, -0… |
| MEANALP_kurtosis | float64 | 1102 | 0.36 | 308741 | 1.9187, 2.8769, 2.8769, -0.0692, 6.7099, -1.2056, 6.7099, -0.7592, 0.2314, 1.56… |
| EPSY_kurtosis | float64 | 1102 | 0.36 | 308745 | -0.1061, -0.3412, 1.1353, 0.0115, -1.2912, -0.936, -0.342, -0.936, -1.3505, -0.… |
| EPSX_kurtosis | float64 | 1102 | 0.36 | 308742 | 0.1034, 8.7327, 0.2304, 0.4888, -0.4696, -1.2914, -0.1217, 0.3493, 6.0573, -1.2… |
| MEANPOT_skew | float64 | 1085 | 0.35 | 308769 | -0.4562, 0.39, 0.2547, 0.2295, 0.1656, 1.4869, -0.6133, 0.228, 0.8426, -0.773 |
| EPSZ_skew | float64 | 1085 | 0.35 | 308765 | 2.3316, -2.2217, 0.8336, 0.0411, 0.427, -0.1868, 0.1582, 0.0577, 0.4303, -0.66 |
| MEANSHR_skew | float64 | 1085 | 0.35 | 308765 | -0.7179, -0.9729, 1.0944, 0.2566, 0.7502, 1.9519, 0.2566, 1.2622, 2.4373, 0.1586 |
| SHRGT45_skew | float64 | 1085 | 0.35 | 308634 | 0.0, 3.0411, 1.6791, 1.9227, 1.9275, -0.2728, 2.5242, 0.4607, -0.5801, 3.3166 |
| MEANGAM_skew | float64 | 1085 | 0.35 | 308765 | 0.4336, -1.4202, -0.9761, 0.1585, -0.3264, -1.3965, -0.5384, -0.5384, -0.2395, … |
| MEANGBT_skew | float64 | 1085 | 0.35 | 308767 | -1.1697, -0.7262, 1.087, 1.5954, 0.3516, -1.1186, 1.4777, -0.4346, 0.1449, 1.59… |
| MEANGBZ_skew | float64 | 1085 | 0.35 | 308769 | 2.2352, -0.7569, 0.7892, 0.2535, -0.8581, -0.8581, 0.3882, -0.3735, -0.5851, -0… |
| MEANGBH_skew | float64 | 1085 | 0.35 | 308764 | -1.19, 0.3325, -0.526, 0.2203, -0.6527, 0.6891, 0.9504, 0.74, -1.5837, 0.435 |
| MEANJZH_skew | float64 | 1085 | 0.35 | 308770 | -1.0269, 2.3685, 1.5825, -0.4352, -1.0269, 0.9311, -0.7177, -0.8034, 1.0209, 0.… |
| MEANJZD_skew | float64 | 1085 | 0.35 | 308763 | 2.3057, 0.863, 0.4224, 0.3442, -1.1681, 1.5256, -0.635, -0.9912, 1.5256, -0.6331 |
| MEANALP_skew | float64 | 1085 | 0.35 | 308765 | -1.4673, 2.5111, -0.2366, 0.9338, 0.9479, 0.5497, -0.2925, 0.009, 1.1661, 0.9479 |
| EPSY_skew | float64 | 1085 | 0.35 | 308766 | 0.7767, 0.0285, -0.6743, 0.3696, -2.4268, 0.7767, 0.5177, -0.0292, -0.6743, -0.… |
| EPSX_skew | float64 | 1085 | 0.35 | 308766 | 0.3061, -2.5601, -2.3698, -0.2873, -0.6941, -2.0269, 0.8751, 1.0963, 0.2157, 0.… |
| MEANPOT_std | float64 | 1065 | 0.34 | 308750 | 309.0897, 266.2778, 70.8536, 387.9243, 286.0879, 169.3275, 136.8145, 455.1654, … |
| EPSZ_std | float64 | 1065 | 0.34 | 308746 | 0.1443, 0.0498, 0.051, 0.0414, 0.0087, 0.0179, 0.0493, 0.053, 0.0264, 0.0083 |
| MEANSHR_std | float64 | 1065 | 0.34 | 308744 | 5.7378, 1.8439, 1.5632, 3.0244, 1.6174, 1.6099, 3.6296, 1.55, 1.7037, 1.3346 |
| SHRGT45_std | float64 | 1065 | 0.34 | 308545 | 0.0, 3.3072, 1.708, 0.4434, 4.2581, 1.2573, 0.619, 1.0169, 8.5755, 0.161 |
| MEANGAM_std | float64 | 1065 | 0.34 | 308747 | 6.027, 2.1029, 0.1876, 2.0099, 1.0401, 1.7008, 1.2244, 0.7778, 4.6595, 2.1074 |
| MEANGBT_std | float64 | 1065 | 0.34 | 308747 | 8.8526, 15.5274, 9.3382, 31.8019, 15.328, 9.004, 9.8387, 26.4816, 10.9103, 6.80… |
| MEANGBZ_std | float64 | 1065 | 0.34 | 308751 | 15.5516, 7.4398, 35.3576, 7.1263, 10.7472, 6.6115, 15.8801, 6.1079, 10.6747, 6.… |
| MEANGBH_std | float64 | 1065 | 0.34 | 308744 | 5.8404, 15.8776, 4.965, 8.5114, 7.1946, 2.5951, 2.4816, 5.484, 10.1648, 4.3939 |
| MEANJZH_std | float64 | 1065 | 0.34 | 308749 | 0.0258, 0.0038, 0.0277, 0.001, 0.0165, 0.0008, 0.0042, 0.0047, 0.0094, 0.0049 |
| MEANJZD_std | float64 | 1065 | 0.34 | 308748 | 0.502, 4.7635, 2.9152, 4.5075, 1.4657, 0.085, 0.1356, 0.6291, 1.536, 0.8862 |
| MEANALP_std | float64 | 1065 | 0.34 | 308749 | 0.0102, 0.1539, 0.1252, 0.0793, 0.0386, 0.0079, 0.0197, 0.0145, 0.0417, 0.0349 |
| EPSY_std | float64 | 1065 | 0.34 | 308747 | 0.0177, 0.1115, 0.065, 0.0214, 0.0643, 0.0328, 0.0184, 0.0347, 0.0052, 0.038 |
| EPSX_std | float64 | 1065 | 0.34 | 308747 | 0.0685, 0.0223, 0.0387, 0.0279, 0.0581, 0.107, 0.0168, 0.0524, 0.0218, 0.0335 |
| MEANPOT_last | float64 | 1016 | 0.33 | 308180 | 1649.7676, 1773.745, 1096.1146, 1914.1468, 1709.1937, 1282.5076, 1629.1338, 135… |
| MEANPOT_median | float64 | 1016 | 0.33 | 252810 | 1096.1146, 866.7023, 2208.4254, 11193.2329, 2095.6349, 1464.0782, 1569.5962, 24… |
| EPSZ_last | float64 | 1016 | 0.33 | 308180 | -0.5258, -0.639, -0.6734, -0.669, -0.6274, -0.5279, -0.6604, -0.6806, -0.6357, … |
| EPSZ_median | float64 | 1016 | 0.33 | 268710 | -0.3973, -0.6734, -0.2562, -0.6326, -0.6341, -0.1978, -0.7552, -0.5535, -0.5608… |
| MEANSHR_last | float64 | 1016 | 0.33 | 308180 | 16.6055, 20.2139, 19.3246, 21.9406, 24.6552, 20.7232, 22.6763, 20.269, 22.261, … |
| MEANSHR_median | float64 | 1016 | 0.33 | 269294 | 19.3246, 18.3103, 22.221, 21.3547, 25.3467, 22.8847, 24.2128, 18.811, 22.2649, … |
| SHRGT45_last | float64 | 1016 | 0.33 | 206116 | 0.0, 2.2222, 3.0303, 2.6316, 2.2727, 2.7027, 2.1277, 2.5, 2.1739, 1.7241 |
| SHRGT45_median | float64 | 1016 | 0.33 | 252545 | 0.0, 1.8182, 1.7857, 2.5, 2.439, 1.4706, 2.0833, 1.2658, 1.9608, 2.1739 |
| MEANGAM_last | float64 | 1016 | 0.33 | 308180 | 31.9966, 26.8369, 24.8413, 26.1631, 29.4601, 31.3034, 26.9598, 25.7296, 27.9269… |
| MEANGAM_median | float64 | 1016 | 0.33 | 275211 | 24.8413, 27.0724, 29.9769, 23.2171, 25.3019, 35.6646, 30.1314, 33.1704, 21.2015… |
| MEANGBT_last | float64 | 1016 | 0.33 | 308180 | 165.9305, 137.9807, 121.785, 135.0973, 121.4139, 140.8626, 128.0066, 103.0206, … |
| MEANGBT_median | float64 | 1016 | 0.33 | 259905 | 121.785, 116.2155, 90.6911, 149.4877, 109.328, 107.1937, 90.0535, 72.1615, 117.… |
| MEANGBZ_last | float64 | 1016 | 0.33 | 308180 | 169.3321, 135.2053, 122.6882, 136.1929, 122.44, 137.3757, 129.1497, 101.8335, 1… |
| MEANGBZ_median | float64 | 1016 | 0.33 | 258981 | 122.6882, 98.2255, 148.3717, 132.3015, 134.8687, 140.2238, 105.6902, 156.7868, … |
| MEANGBH_last | float64 | 1016 | 0.33 | 308180 | 80.4383, 59.5424, 34.7666, 48.4179, 43.6244, 58.7048, 50.278, 40.2763, 50.7784,… |
| MEANGBH_median | float64 | 1016 | 0.33 | 262311 | 34.7666, 68.073, 34.2098, 61.4473, 60.7422, 58.6998, 50.3343, 42.9718, 70.8306,… |
| MEANJZH_last | float64 | 1016 | 0.33 | 308180 | -0.0124, 0.0228, -0.0125, 0.0024, -0.0009, -0.0202, -0.0095, -0.0025, -0.0095, … |
| MEANJZH_median | float64 | 1016 | 0.33 | 258413 | -0.0125, 0.002, 0.0188, -0.0007, -0.0004, -0.004, 0.0046, -0.0108, 0.0085, 0.006 |
| MEANJZD_last | float64 | 1016 | 0.33 | 308180 | 1.1468, -3.0862, 2.1558, 0.0213, 0.1482, 2.6985, 1.3965, -0.1425, -1.4126, -0.2… |

(69 more rows not shown)

</details>

### Target distribution

| m_or_x_flare_24h | count | pct |
|---|---|---|
| No | 303824 | 98.04 |
| Yes | 6083 | 1.96 |

### Numeric features

<details>
<summary>Show the table (127 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| TOTUSJH_last | 309907 | 479.633 | 906.793 | 0 | 35104.9 |
| TOTUSJH_median | 309907 | 479.822 | 902.195 | 0 | 14124.9 |
| TOTUSJH_std | 309907 | 26.3913 | 55.4497 | 0 | 5293.22 |
| TOTUSJH_skew | 309907 | 0.24156 | 0.773148 | -6.24717 | 7.74597 |
| TOTUSJH_kurtosis | 309907 | 0.0594761 | 3.50064 | -2.03362 | 60 |
| TOTBSQ_last | 309907 | 6.44753e+09 | 1.38884e+10 | 0 | 2.54765e+11 |
| TOTBSQ_median | 309907 | 6.45374e+09 | 1.3888e+10 | 0 | 2.53621e+11 |
| TOTBSQ_std | 309907 | 2.56003e+08 | 4.58192e+08 | 0 | 2.09174e+10 |
| TOTBSQ_skew | 309907 | 0.0860341 | 0.690647 | -6.16698 | 7.74597 |
| TOTBSQ_kurtosis | 309907 | -0.416109 | 2.16812 | -2.05397 | 60 |
| TOTPOT_last | 309907 | 1.08378e+23 | 8.52611e+23 | 0 | 1.56819e+26 |
| TOTPOT_median | 309907 | 1.02512e+23 | 4.98107e+23 | 0 | 6.94021e+25 |
| TOTPOT_std | 309907 | 2.30477e+22 | 9.75728e+23 | 0 | 1.69495e+26 |
| TOTPOT_skew | 309907 | 0.205545 | 0.852468 | -4.1406 | 7.74597 |
| TOTPOT_kurtosis | 309907 | 0.0587521 | 4.35994 | -2.02714 | 60 |
| TOTUSJZ_last | 309907 | 9.8568e+12 | 1.76284e+13 | 0 | 6.87379e+14 |
| TOTUSJZ_median | 309907 | 9.83502e+12 | 1.74706e+13 | 0 | 2.36652e+14 |
| TOTUSJZ_std | 309907 | 6.47664e+11 | 1.57194e+12 | 0 | 1.49391e+14 |
| TOTUSJZ_skew | 309907 | 0.431395 | 1.08607 | -5.87098 | 7.74597 |
| TOTUSJZ_kurtosis | 309907 | 0.882565 | 6.58498 | -2.02314 | 60 |
| ABSNJZH_last | 309907 | 53.4066 | 146.324 | 0 | 2955.37 |
| ABSNJZH_median | 309907 | 53.1974 | 145.369 | 0 | 2829.56 |
| ABSNJZH_std | 309907 | 10.202 | 16.9634 | 0 | 334.5 |
| ABSNJZH_skew | 309907 | 0.348076 | 0.566325 | -6.00025 | 7.74597 |
| ABSNJZH_kurtosis | 309907 | -0.123681 | 1.52107 | -2.0023 | 60 |
| SAVNCPP_last | 309907 | 2.49239e+12 | 5.62707e+12 | 0 | 1.06859e+14 |
| SAVNCPP_median | 309907 | 2.47411e+12 | 5.55883e+12 | 0 | 1.01831e+14 |
| SAVNCPP_std | 309907 | 5.90049e+11 | 7.9749e+11 | 0 | 1.4904e+13 |
| SAVNCPP_skew | 309907 | 0.368414 | 0.535599 | -4.31398 | 7.74597 |
| SAVNCPP_kurtosis | 309907 | 0.0119119 | 1.80216 | -1.99627 | 60 |
| USFLUX_last | 309907 | 7.14495e+21 | 1.26655e+22 | 0 | 2.06916e+23 |
| USFLUX_median | 309907 | 7.13254e+21 | 1.26415e+22 | 0 | 2.05263e+23 |
| USFLUX_std | 309907 | 3.64772e+20 | 5.20261e+20 | 0 | 1.66259e+22 |
| USFLUX_skew | 309907 | 0.159861 | 0.731146 | -6.51861 | 7.74597 |
| USFLUX_kurtosis | 309907 | -0.222624 | 2.5574 | -2.0525 | 60 |
| TOTFZ_last | 309907 | -2.66601e+24 | 4.57372e+24 | -7.78079e+25 | 1.06878e+25 |
| TOTFZ_median | 309907 | -2.66217e+24 | 4.55993e+24 | -7.30579e+25 | 2.47709e+24 |
| TOTFZ_std | 309907 | 1.80365e+23 | 2.94838e+23 | 0 | 6.93898e+24 |
| TOTFZ_skew | 309907 | -0.0771668 | 0.639768 | -7.74597 | 7.7082 |
| TOTFZ_kurtosis | 309907 | -0.485592 | 1.68684 | -2.06164 | 60 |
| MEANPOT_last | 308891 | 19149.4 | 1.97832e+06 | 96.0573 | 5.38666e+08 |
| MEANPOT_median | 308891 | 12288.2 | 1.37307e+06 | 389.316 | 2.88184e+08 |
| MEANPOT_std | 308842 | 25933.3 | 1.65833e+06 | 5.14078 | 2.01069e+08 |
| MEANPOT_skew | 308822 | 0.120292 | 0.638646 | -6.09422 | 7.74597 |
| MEANPOT_kurtosis | 308805 | -0.31321 | 2.32327 | -5.957 | 60 |
| EPSZ_last | 308891 | -0.518634 | 0.173294 | -0.899784 | 0.604762 |
| EPSZ_median | 308891 | -0.517073 | 0.171735 | -0.914363 | 0.563754 |
| EPSZ_std | 308842 | 0.0190636 | 0.013824 | 0.000651307 | 0.508549 |
| EPSZ_skew | 308822 | 0.0857465 | 0.722529 | -6.38629 | 7.69164 |
| EPSZ_kurtosis | 308805 | -0.0937514 | 3.23549 | -5.01003 | 59.4266 |
| MEANSHR_last | 308891 | 26.4455 | 7.95759 | 5.98016 | 69.0983 |
| MEANSHR_median | 308891 | 26.5014 | 7.87827 | 10.9864 | 58.7481 |
| MEANSHR_std | 308842 | 1.04044 | 0.829394 | 0.112385 | 17.3834 |
| MEANSHR_skew | 308822 | 0.276658 | 1.01422 | -5.97936 | 7.66624 |
| MEANSHR_kurtosis | 308805 | 0.711511 | 6.06126 | -5.80559 | 59.1653 |
| SHRGT45_last | 308891 | 11.4982 | 14.4777 | 0 | 76.0936 |
| SHRGT45_median | 308891 | 11.4738 | 14.4495 | 0 | 75.4628 |
| SHRGT45_std | 308842 | 1.50591 | 1.4445 | 0 | 26.9807 |
| SHRGT45_skew | 308822 | 0.61803 | 1.11429 | -4.76307 | 7.74597 |
| SHRGT45_kurtosis | 308805 | 1.31669 | 6.86636 | -5.70206 | 60 |

(67 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| m_or_x_flare_24h | 1 | No | 303824 | 98.04 |
| m_or_x_flare_24h | 2 | Yes | 6083 | 1.96 |
| obs_end | 1 | 2012-10-20 06:24:00 | 9 | 0 |
| obs_end | 2 | 2012-10-19 23:24:00 | 9 | 0 |
| obs_end | 3 | 2012-10-18 18:24:00 | 9 | 0 |
| obs_end | 4 | 2012-10-18 19:24:00 | 9 | 0 |
| obs_end | 5 | 2012-10-18 20:24:00 | 9 | 0 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
