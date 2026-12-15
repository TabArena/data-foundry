---
report_format: data-foundry-report-v2
unique_name: sdss_dr17_star_galaxy_quasar_1m
container_format: 2
checksum: v2:313fc6cf390180f8120df605f60d160163935be6609a5b55097bfb2054ec566f
build:
  uuid: 01a2743c-94e1-717e-8a4a-093ceab5b66e
  checksum: v2:313fc6cf390180f8120df605f60d160163935be6609a5b55097bfb2054ec566f
  built_at: '2026-12-14T11:07:54+00:00'
  path: sdss_dr17_star_galaxy_quasar_1m/01a2743c-94e1-717e-8a4a-093ceab5b66e
  data_foundry_version: 0.0.5
  git_sha: 79cadd8535da539170dbbfbab664a5e2532bfed1
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
data:
  n_rows: 4249921
  n_features: 19
  dtypes:
    category: 3
    datetime64[ns]: 1
    float64: 17
  n_test_dataset_rows: null
task:
  target: ObjectType
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: ObjectType
  time_on: date
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Three windows, newest first, one per targeting era: 1 January 2019 to 24
    March 2020 (the end of eBOSS on 1

    March 2019, then eFEDS), the calendar year 2016 (eBOSS) and the calendar year
    2013 (BOSS) (2026-11-25,

    Andrej). Each trains on every spectrum taken before it, as the survey team would
    refit its classifier at the

    start of a window: it has each spectrum''s class within days, so no label waits,
    and a yearly window already

    ages each prediction by up to a year (Review issue 4, a, 2026-11-29, Lennart).
    A public user, who waits for

    the next data release (DR8, January 2011, to DR16, December 2019), would train
    on older spectra. Three is the target for this size: SPLIT-15 aims the number
    of

    windows at the splits an IID split would get, SPLIT-33''s count for two thirds
    of the 4,249,921 objects, one

    repeat of 3 folds. The eight yearly windows of `sdss_17` (2012 to 2018, 2019-2020)
    came from its 100,000 rows,

    whose target is 9. The windows are spread over the eras because the targeting
    programme sets the class mix:

    BOSS used all the dark time until June 2014, eBOSS half of it until 1 March 2019,
    and quasars are 15.6% of

    the 2013 spectra, 42.4% of 2016''s and 50.3% of 2019-2020''s.


    No gap: the user is the survey team, which has its reduced spectra, and so the
    classes, within days and

    plans the next plates from them. A public user waits for the next release, whose
    newest spectra are 0.5 to

    3.5 years old at a window''s start; a window''s length is not that gap. Measured
    on the eight yearly windows

    before the flagged spectra were dropped (LightGBM, mean log loss): no gap 0.450,
    a 6-month gap 0.495, 18

    months 0.590, the public release at each window''s start 0.635 (release cutoffs
    from the release papers, not

    checked).


    2020 holds only 8 plates (4,265 spectra kept, 5 nights) of one programme (eFEDS),
    observed before the

    observatory closed for COVID-19 on 24 March 2020: an atypical newest window, so
    it is merged with 2019 (48,261

    spectra kept, 72 plates), as in `sdss_17` (2026-11-12, Andrej).'
  n_train:
    min: 2769428
    max: 4197395
  n_test:
    min: 52526
    max: 447141
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: ObjectType
bundle_checks:
  ok: true
  errors: []
  warnings:
  - definition_summary_long
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted: {}
decisions: []
---

# sdss_dr17_star_galaxy_quasar_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `ObjectType`, scored with `log_loss` on temporal splits by `date`. 4,249,921 rows and 19 features. Source: Other (2021).

Built as `01a2743c-94e1-717e-8a4a-093ceab5b66e` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Is a sky object a galaxy, a star or a quasar, judging from its images alone?

**Use case.** For example, an astronomer classifies objects that have images but no spectrum, to choose targets for spectroscopy or to build catalogues.

**One row.** One object with a spectrum in the Sloan Digital Sky Survey's Data Release 17: every primary optical spectrum with a photometric object whose class the survey's pipeline does not flag, 4,249,921 objects observed from February 2000 to March 2020.

**Predicted.** The class the survey's spectroscopic pipeline assigned: galaxy (61.60%), star (20.73%) or quasar (17.68%).

**Known at prediction time.** The sky position, the brightness in five colour bands (u, g, r, i, z) from the survey's images, fitted to the object's shape and as a point source (PSF magnitudes), the imaging pipeline's call of extended or point source, the dust extinction in each band and the camera column. The date of the spectrum orders the split but is no model input: it arrives with the class.

**What the test data stands for.** Later spectra: three periods, one in each targeting programme, are each predicted by a model trained on every spectrum taken before it, as the survey team, which has each night's classes within days, would refit its classifier at the start of the period and use it on the objects observed next: January 2019 to March 2020 (the end of eBOSS, then eFEDS), the year 2016 (eBOSS) and the year 2013 (BOSS).

**Our changes to the source.** We drop the redshift, fitted with the class, the plate and fibre, which record how the object was chosen, and the spectra the pipeline flags as unreliable. We add the PSF magnitudes, the imaging's object type and the dust extinction. We split by the date of the spectrum, testing on three periods, 2019 and 2020 together, 2016 and 2013.

> **Use case fit: approximate (a stand-in with a known gap).** The features exist before a spectrum, but every row is an object the survey's targeting programmes already picked by its colours for a spectrum, so the mix of classes and colours is not that of the objects one would classify without one. Each programme picked its own kind of object, so the class mix of later years differs (quasars 13-16% of the spectra in 2010-2013, 31-51% from 2014).

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/sdss_dr17_star_galaxy_quasar.md`](../../../../curation/records/sdss_dr17_star_galaxy_quasar.md)
- The original source: <https://www.sdss4.org/dr17/>
- A copy (SkyServer's SQL search, which we query): <https://skyserver.sdss.org/dr17/SearchTools/sql>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/sdss_dr17_star_galaxy_quasar/`. To get them:

```text
We query SkyServer's public SQL search (no account) for every spectrum of `SpecObj` (DR17's primary spectra,
`sciencePrimary`) with its photometric object in `PhotoObj`: the query behind the Kaggle cut `sdss_17`,
without its `TOP 100000`. The service returns at most 500,000 rows per query, so we fetch 11 ranges of
nights (MJD), each under the limit; every file starts with a `#Table1` line and holds a header and its rows
(4,618,753 in all, 1,227 MB). The query adds to the Kaggle cut's 18 columns the five PSF magnitudes of
`PhotoObj`, its object type `type` and Galactic extinction `extinction_u` to `extinction_z`, and the spectrum's
quality flags `zWarning`.

mkdir -p local-data-warehouse/sdss_dr17_star_galaxy_quasar && cd local-data-warehouse/sdss_dr17_star_galaxy_quasar && COLS="p.objid,p.ra,p.dec,p.u,p.g,p.r,p.i,p.z,p.psfMag_u,p.psfMag_g,p.psfMag_r,p.psfMag_i,p.psfMag_z,p.type,p.extinction_u,p.extinction_g,p.extinction_r,p.extinction_i,p.extinction_z,p.run,p.rerun,p.camcol,p.field,s.specobjid,s.class,s.z AS redshift,s.zWarning,s.plate,s.mjd,s.fiberid" && for range in "51578 52710" "52721 53565" "53566 54573" "54574 55514" "55517 55854" "55855 56073" "56074 56384" "56385 56934" "56935 57712" "57713 58223" "58224 58932"; do set -- $range; sql="SELECT $COLS FROM PhotoObj AS p JOIN SpecObj AS s ON s.bestobjid = p.objid WHERE s.mjd BETWEEN $1 AND $2"; enc=$(python3 -c "import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1]))" "$sql"); curl -sS -f -m 900 -o "chunk_$1_$2.csv" "https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch?cmd=$enc&format=csv"; sleep 5; done && cd ../..
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/sdss_dr17_star_galaxy_quasar_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/sdss_dr17_star_galaxy_quasar_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.sdss4.org/dr17/ |
| year | 2021 |
| domain | physics & astronomy |
| license | Public Domain |
| data_tags | Non-IID, Temporal |
| reference | accetta2022seventeenth |
| copy: SkyServer's SQL search, which we query | Other: https://skyserver.sdss.org/dr17/SearchTools/sql; license: Public Domain |
| rows x columns | 4,249,921 x 21 |
| task.target | ObjectType |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | ObjectType |
| task.time_on | date |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | SDSS DR17 (Abdurro'uf et al. 2022) is a data release with no prediction task or metric; SkyServer's documentation defines none either, and the Kaggle cut `sdss_17` of the same query is a dataset page, not a competition. Our task (photometric classification, redshift, plate and fibre dropped) also differs from the SDSS pipeline's spectroscopic classification. |

<details>
<summary>Feature types: 3 categorical, 0 string, 1 datetime</summary>

- categorical (3): `cam_col`, `photo_type`, `ObjectType`
- string (0): none
- datetime (1): `date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{accetta2022seventeenth,
  title={The seventeenth data release of the Sloan Digital Sky Surveys: Complete release of MaNGA, MaStar, and APOGEE-2 data},
  author={Accetta, Katherine and Aerts, Conny and Aguirre, Victor Silva and Ahumada, Romina and Ajgaonkar, Nikhil and Ak, N Filiz and Alam, Shadab and Prieto, Carlos Allende and Almeida, Andres and Anders, Friedrich and others},
  journal={The Astrophysical Journal Supplement Series},
  volume={259},
  number={2},
  pages={35},
  year={2022},
  publisher={IOP Publishing}
}
```

</details>

## Sample rows

The first 5 of 4,249,921 rows of the final frame (the oldest rows: the frame is sorted by `date`); 12 of 21 columns, the target first. Cells are cut at 40 characters.

| ObjectType | alpha | delta | u | g | r | i | z | psfMag_u | psfMag_g | psfMag_r | psfMag_i |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GALAXY | 199.739 | -0.19831 | 17.2794 | 15.5046 | 14.6471 | 14.1916 | 13.7936 | 20.4809 | 18.7771 | 17.8404 | 17.4179 |
| GALAXY | 201.226 | 0.495166 | 18.0294 | 17.1543 | 16.8773 | 16.6159 | 16.5467 | 19.9895 | 19.1456 | 19.005 | 18.7564 |
| GALAXY | 200.094 | -0.402115 | 21.0088 | 18.9055 | 17.884 | 17.4159 | 16.9852 | 21.7325 | 19.5718 | 18.5257 | 18.0041 |
| GALAXY | 151.152 | -0.193221 | 18.3804 | 17.0203 | 16.3829 | 16.0337 | 15.7751 | 21.2473 | 19.8719 | 19.1627 | 18.8398 |
| GALAXY | 151.988 | 0.606991 | 19.2473 | 17.3075 | 16.2978 | 15.8649 | 15.5493 | 20.6478 | 18.6607 | 17.6781 | 17.2536 |

## Curation notes

We start with the 11 CSV files of SkyServer's SQL search for DR17 (`download_description`): 4,618,753
primary spectra of `SpecObj` joined to their photometric objects in `PhotoObj` on `bestobjid`, the 18 columns
of the Kaggle cut `sdss_17` (which is this query cut at 100,000 rows in database order; all its 99,999 objects
are here) and the PSF magnitudes, `type`, the extinctions and `zWarning`. The other 492,959 of DR17's 5,112,724 primary spectra have
no photometric object (`bestobjid` = 0): almost all are sky fibres and spectra without a target type, nearly
all flagged by `zWarning`, and they have no features to classify with. The files are the release as published; no other file is read. The nights the ranges leave out
(MJD 52711 to 52720, 55515 and 55516) hold no spectrum of the join: the row count of every range equals the
join's count per night.
- Larger than the row budget: the training sides hold 2,769,428 to 4,197,395 spectra, so the dataset ships as
  the `_1m` version: every window keeps all earlier spectra on its training side, a benchmark draws 1M of
  them before a fit, and each test window holds at most 500,000 spectra (none of the three is cut; 2013,
  the largest, holds 447,141).
- We renamed the columns to the Kaggle cut's names and the target to "ObjectType".
- We drop the 368,771 spectra (7.98%) whose class the source flags as unreliable, `zWarning` not 0 (the
  spectroscopic pipeline's own quality bitmask, sdss4.org/dr17/algorithms/bitmasks; Bolton et al. 2012), as
  that flag directs and as SDSS training sets do (2026-11-25, Andrej): 172,453 labelled galaxy, 81,158 star
  and 115,160 quasar, 6.2%, 8.4% and 13.3% of each class. 19,581 of them come from fibres that carried no
  light from the object, a class fitted to no object's light: 18,513 UNPLUGGED, "the fiber was unplugged or
  damaged, and the location of any spectrum is unknown" (17,948 labelled galaxy; median signal-to-noise 0),
  and 1,068 more NODATA, "No data for this fiber, e.g. because spectrograph was broken during this
  exposure", all labelled galaxy. About 91% of the rest are flagged only as SMALL_DELTA_CHI2, the best class
  template barely ahead of the next. A flagged class is unstable: of the same 91,063 spectra of December
  2011 to February 2012, 26.8% of the flagged ones changed class from DR12's pipeline (v5_7_0) to DR17's
  (v5_13_2), against 0.43% of the clean ones. The flagged share grows over time (3.7% of the spectra before
  2012, 15-22% of each test window from 2016), so the drop takes most from the newer windows and from the
  quasars, and it changes which objects are scored: the ones the pipeline could not decide leave. They leave
  before the position dedup, so an object whose flagged spectrum has a clean one at the same position keeps
  the clean one (2 positions). `sdss_17` keeps them only because its Kaggle file has no `zWarning`.
- We sort the spectra by night, plate and fibre, which name one spectrum: the service returns the rows of a
  query in no fixed order (a second fetch of the newest range held the same rows in another order), and the
  sort keeps the frame, and so the test-window draw, the same from fetch to fetch.
- We keep one spectrum per sky position ("alpha", "delta"), the earliest: 61 positions carry two spectra of one
  photometric object, taken 0 to 5,509 nights apart (median 2,536), and at 2 of them the two classes differ;
  the later spectrum would be a test row whose object the model saw with a label (4,249,921 objects remain).
- We dropped the identifiers ("obj_ID", "spec_obj_ID"), the imaging run, rerun (constant) and field, which
  name the image, not the object.
- We drop "redshift". The SDSS pipeline fits the class and the redshift in the same step, and stars are only
  fitted within +-1200 km/s (Bolton et al. 2012, Sec. 3.1), so a redshift near zero identifies stars almost
  perfectly. The task is photometric: classify an object from its position and u, g, r, i, z magnitudes, as
  in `sdss_17` (2026-11-11, Andrej), and from the PSF magnitudes below.
- We drop "plate" and "fiber_ID". A plate is one spectroscopic pointing designed for one targeting programme,
  so it encodes how the object was pre-selected from photometry rather than what it is, and a new object has
  no plate before it is targeted; the fibre is a slot on the plate (as `sdss_17`).
- We add the PSF magnitudes "psfMag_u" to "psfMag_z": the brightness of the object fitted as a point source,
  from the same images and the same catalogue as the model magnitudes, known before any spectrum. The
  difference of PSF and model magnitude is how SDSS separates stars from galaxies (the imaging pipeline's own
  star/galaxy `type` is a cut on it), and every photometric classifier of the literature reads it. `sdss_17`
  has no PSF magnitudes only because the Kaggle file held none; our own query has them, so the feature set
  now goes beyond `sdss_17`'s, for the same task. Measured by two reviewers in four tests on the windows
  (LightGBM, before the flagged spectra were dropped), they lower the log loss by 0.09 to 0.15.
- We add the imaging pipeline's object type, "photo_type" (`PhotoObj.type`, its codes decoded to the names
  of SkyServer's `PhotoType`: GALAXY, an extended object, 2,635,130; STAR, a point source, 1,614,692;
  UNKNOWN 99), and the Galactic extinction "extinction_u" to "extinction_z", from the same `PhotoObj` row as
  the magnitudes (2026-11-25, Andrej): a practitioner classifying an object without a spectrum reads both from
  the imaging catalogue, which holds them for every imaged object, at training and at prediction time. The
  type is a fixed rule of the imaging pipeline, a point source when the PSF magnitude is at most 0.145
  fainter than the cModel magnitude; no label went into it. It is GALAXY for 97.1% of the galaxies and STAR
  for 94.4% of the quasars and 94.3% of the stars, and the other shipped columns predict it at about 98%
  (LightGBM, the two newest windows). The extinction is the dust map's reddening at the object's position
  times a fixed coefficient per band, so the five columns are one number (correlation 1.000; u, g, i, z at
  1.855, 1.446, 0.743 and 0.553 times r; none missing); the position carries part of it. Measured on the two
  newest windows before they were added (LightGBM, log loss): the type lowered it by 0.004 to 0.005, the
  extinction by nothing; they are added because the practitioner has them, not for the score. Like the
  magnitudes, both are DR17's imaging catalogue, not the version an astronomer had at a window's start.
- We set the sentinel -9999 to missing: 149 objects carry it in one or more bands of either magnitude (99 to
  135 per band), 99 of them in all five.
- "u", "g", "r", "i", "z" are the model magnitudes of DR17's imaging catalogue. DR17 adds no imaging ("Data
  Release 17 does not include any new or updated SDSS imaging data", sdss4.org/dr17/imaging), and its
  catalogue magnitudes carry the DR13 recalibration of the zero points ("the DR13 hypercalibration has been
  applied to the catalogs"; Finkbeiner et al. 2016), so the photometry of an object observed in 2003 is as
  recalibrated in 2016, not as an astronomer had it then. The recalibration is of the whole imaging
  catalogue against an external survey, made without the spectra's classes, and it is the photometry a user
  of the catalogue classifies with today.
- Split by the year of the spectrum instead of at random, as `sdss_17` (2026-11-11, Andrej). Every row is a
  spectrum taken on a dated night (the raw "mjd", now the time column "date") through a plate drilled for
  one targeting programme, and the programmes changed what they observed: quasars are 2-10% of each year's
  spectra in 2000-2009, 13-16% in 2010-2013 and 31-51% from 2014 on. A classifier in use is trained on the
  spectra taken so far and labels objects the survey has not yet observed.
- We keep "MJD" out of the features and bring it back only as the time column "date": the date orders and
  splits the rows and is no model input (`Temporal(..., time_of="label")`), since the date of an object's
  spectrum arrives with its class (2026-11-12, Andrej).
- Re-observed objects, kept: 5.6-7.7% of the primary spectra of 2010-2020 (8-14% of the quasars) belong to an
  object that had an earlier spectrum in `SpecObjAll`, eBOSS and TDSS re-observations of known quasars and
  replacements of poorer spectra (counted on SkyServer among all primary spectra, before the flagged ones were
  dropped). The earlier spectrum is not in the data and the object appears once, so no copy crosses the
  split, but these objects were picked for a class the survey already had, unlike the use case's objects without a spectrum (part of the `Selection Bias`).
- We keep the sky position ("alpha", "delta") as `sdss_17` does: it is known from the images before any
  spectrum. Under the year windows it mostly records which targeting programme's footprint an object lies
  in, and the footprints move from year to year: adding it to the model magnitudes raised LightGBM's log
  loss in every window measured, by 0.013 to 0.066 (mean 0.033, five windows, before the PSF magnitudes
  were added and the flagged spectra dropped); alone it scores worse than the class shares. A method that
  learns to discount it under the drift does better, which is part of the task. "cam_col" changes the log
  loss by at most 0.001.
- Worth benchmarking, measured in one run (the task probe, the three windows, untuned, log loss): LightGBM
  0.232, random forest 0.252, logistic regression 0.346, the best single feature ("photo_type" in 2 windows,
  `psfMag_u` in the other) 0.520, the class shares 1.130; LightGBM beats the class shares in every window.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): features built from the other test rows of a
  window, the unlabelled objects observed in the same year in the same patch of sky, tell a model which
  programme observed the patch and lowered the mean log loss by 0.047 in a reviewer's test (before the flagged
  spectra were dropped). A deployed classifier choosing targets from the images does not know which objects
  get a spectrum that year. Each test object is predicted from the training rows and its own features only;
  no feature or model step may use other test rows, and a method that learns from the test window is called
  out and not benchmarked.

## Splits

Expanding-window temporal splits: 3 test window(s) (2019-01-01 to the end of the data, 2016-01-01 to 2017-01-01, 2013-01-01 to 2014-01-01), newest first; train is all earlier data. The test windows by `date`, as listed: 2019-01-01 to 2020-03-24 (52,526 test, 4,197,395 train rows); 2016-01-02 to 2016-12-29 (179,009 test, 3,564,868 train rows); 2013-01-03 to 2013-12-31 (447,141 test, 2,769,428 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

Three windows, newest first, one per targeting era: 1 January 2019 to 24 March 2020 (the end of eBOSS on 1
March 2019, then eFEDS), the calendar year 2016 (eBOSS) and the calendar year 2013 (BOSS) (2026-11-25,
Andrej). Each trains on every spectrum taken before it, as the survey team would refit its classifier at the
start of a window: it has each spectrum's class within days, so no label waits, and a yearly window already
ages each prediction by up to a year (Review issue 4, a, 2026-11-29, Lennart). A public user, who waits for
the next data release (DR8, January 2011, to DR16, December 2019), would train on older spectra. Three is the target for this size: SPLIT-15 aims the number of
windows at the splits an IID split would get, SPLIT-33's count for two thirds of the 4,249,921 objects, one
repeat of 3 folds. The eight yearly windows of `sdss_17` (2012 to 2018, 2019-2020) came from its 100,000 rows,
whose target is 9. The windows are spread over the eras because the targeting programme sets the class mix:
BOSS used all the dark time until June 2014, eBOSS half of it until 1 March 2019, and quasars are 15.6% of
the 2013 spectra, 42.4% of 2016's and 50.3% of 2019-2020's.

No gap: the user is the survey team, which has its reduced spectra, and so the classes, within days and
plans the next plates from them. A public user waits for the next release, whose newest spectra are 0.5 to
3.5 years old at a window's start; a window's length is not that gap. Measured on the eight yearly windows
before the flagged spectra were dropped (LightGBM, mean log loss): no gap 0.450, a 6-month gap 0.495, 18
months 0.590, the public release at each window's start 0.635 (release cutoffs from the release papers, not
checked).

2020 holds only 8 plates (4,265 spectra kept, 5 nights) of one programme (eFEDS), observed before the
observatory closed for COVID-19 on 24 March 2020: an atypical newest window, so it is merged with 2019 (48,261
spectra kept, 72 plates), as in `sdss_17` (2026-11-12, Andrej).

3 repeat(s) x 1 fold(s) with seed 4267; train 2,769,428 to 4,197,395 rows, test 52,526 to 447,141 rows. Prediction horizon: 1 years. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows. The time column `date` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 4197395 | 52526 | 2000-02-04 00:00:00 | 2018-12-20 00:00:00 | 2019-01-01 00:00:00 | 2020-03-24 00:00:00 |
| 1 | 0 | 3564868 | 179009 | 2000-02-04 00:00:00 | 2015-12-22 00:00:00 | 2016-01-02 00:00:00 | 2016-12-29 00:00:00 |
| 2 | 0 | 2769428 | 447141 | 2000-02-04 00:00:00 | 2012-12-23 00:00:00 | 2013-01-03 00:00:00 | 2013-12-31 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows sdss_dr17_star_galaxy_quasar_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Jan 2019 - Mar 2020 | 52526 | 0.988 | GALAXY 33.9%, QSO 49.8%, STAR 16.3% | GALAXY 62.2%, QSO 17.4%, STAR 20.4% | 1.288 | i (1.29), z (1.25), delta (1.03) | 0 |
| 1 | Jan 2016 - Dec 2016 | 179009 | 0.839 | GALAXY 42.6%, QSO 42.2%, STAR 15.2% | GALAXY 64.5%, QSO 13.3%, STAR 22.2% | 2.133 | i (2.13), z (2.09), r (1.66) | 0 |
| 2 | Jan 2013 - Dec 2013 | 447141 | 0.652 | GALAXY 72.2%, QSO 15.8%, STAR 12.0% | GALAXY 66.8%, QSO 9.4%, STAR 23.8% | 2.463 | delta (2.46), g (0.78), r (0.77) | 0 |

## Bundle checks

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `definition_summary_long`: `task_summary` field(s) over 70 words: {'split': 71}. (hint: Keep each field to one or two plain sentences; the evidence belongs in `curation_comments`.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 89,248,341 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 89,248,341 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (21 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| photo_type | category | 0 | 0 | 3 | GALAXY, STAR, UNKNOWN |
| cam_col | category | 0 | 0 | 6 | 4, 3, 2, 5, 1, 6 |
| ObjectType | category | 0 | 0 | 3 | GALAXY, STAR, QSO |
| date | datetime64\[ns\] | 0 | 0 | 2242 | 2013-10-02 00:00:00, 2012-03-17 00:00:00, 2012-03-23 00:00:00, 2012-12-08 00:00… |
| alpha | float64 | 0 | 0 | 4.24992e+06 | 220.5462, 218.8828, 181.7524, 215.5618, 119.6333, 16.4628, 329.6022, 143.544, 2… |
| delta | float64 | 0 | 0 | 4.24992e+06 | 10.4578, 36.1554, 47.9614, 49.9581, 40.4849, 1.1722, 27.006, 30.115, 66.0167, 3… |
| u | float64 | 135 | 0 | 958126 | 24.6347, 24.6347, 24.6347, 24.6347, 24.6346, 24.6347, 24.6347, 24.6346, 24.6346… |
| g | float64 | 129 | 0 | 860703 | 25.1144, 25.1144, 25.1144, 21.4728, 22.0039, 22.0472, 21.856, 21.992, 21.04, 21… |
| r | float64 | 99 | 0 | 768743 | 24.802, 24.802, 24.802, 20.969, 21.9405, 20.4437, 20.5416, 20.2427, 20.7347, 20… |
| i | float64 | 114 | 0 | 744699 | 24.3618, 24.3618, 19.3677, 19.5422, 19.5103, 19.8461, 19.5935, 24.3618, 20.0554… |
| z | float64 | 122 | 0 | 772426 | 22.8269, 22.8269, 22.8269, 22.8269, 18.9476, 16.7733, 18.6225, 18.973, 19.0208,… |
| psfMag_u | float64 | 135 | 0 | 848723 | 24.6346, 24.6346, 24.6344, 24.6349, 24.6344, 24.6345, 24.6344, 24.6345, 24.6344… |
| psfMag_g | float64 | 129 | 0 | 831519 | 25.1143, 22.7674, 25.1144, 22.6859, 22.7741, 25.1144, 23.048, 25.1144, 22.7286,… |
| psfMag_r | float64 | 99 | 0 | 745952 | 24.8021, 24.8021, 24.8019, 20.7808, 21.0937, 24.8022, 21.4087, 21.5553, 21.2632… |
| psfMag_i | float64 | 114 | 0 | 697137 | 24.3619, 20.8326, 24.3618, 20.8939, 20.5496, 20.617, 20.4582, 20.5466, 19.9195,… |
| psfMag_z | float64 | 122 | 0 | 704178 | 22.8269, 22.8268, 22.8269, 22.8268, 22.827, 22.8268, 22.8269, 22.827, 22.8269, … |
| extinction_u | float64 | 0 | 0 | 3.02402e+06 | 0.1662, 0.1508, 0.1062, 0.1326, 0.1064, 0.168, 0.1261, 0.1202, 0.1606, 0.1264 |
| extinction_g | float64 | 0 | 0 | 3.13986e+06 | 0.1159, 0.1295, 0.1111, 0.1097, 0.1462, 0.1072, 0.1309, 0.1393, 0.1471, 0.112 |
| extinction_r | float64 | 0 | 0 | 3.27853e+06 | 0.1011, 0.1017, 0.1012, 0.1432, 0.1077, 0.1184, 0.1426, 0.1097, 0.1471, 0.1052 |
| extinction_i | float64 | 0 | 0 | 3.33758e+06 | 0.0393, 0.1103, 0.1093, 0.1015, 0.0321, 0.1031, 0.1046, 0.0384, 0.1051, 0.1239 |
| extinction_z | float64 | 0 | 0 | 3.26351e+06 | 0.0314, 0.0278, 0.0239, 0.0146, 0.0396, 0.0489, 0.0543, 0.0331, 0.0166, 0.0236 |

</details>

### Target distribution

| ObjectType | count | pct |
|---|---|---|
| GALAXY | 2617765 | 61.6 |
| STAR | 880980 | 20.73 |
| QSO | 751176 | 17.68 |

### Numeric features

<details>
<summary>Show the table (17 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| alpha | 424992 | 173.836 | 93.861 | 0.000562778 | 360 |
| delta | 424992 | 24.0982 | 19.1227 | -19.6415 | 84.7604 |
| u | 424984 | 21.9663 | 2.2729 | 12.0552 | 31.143 |
| g | 424985 | 20.4853 | 2.03659 | 10.683 | 30.9249 |
| r | 424988 | 19.4803 | 1.83223 | 10.0811 | 31.4247 |
| i | 424987 | 18.9146 | 1.72087 | 9.974 | 30.0887 |
| z | 424986 | 18.5991 | 1.72557 | 10.6118 | 29.3837 |
| psfMag_u | 424984 | 22.3251 | 1.96677 | 11.7392 | 31.0988 |
| psfMag_g | 424985 | 21.1149 | 1.92555 | 10.6023 | 30.072 |
| psfMag_r | 424988 | 20.173 | 1.67362 | 10.0226 | 26.8303 |
| psfMag_i | 424987 | 19.6193 | 1.50647 | 9.90551 | 24.7799 |
| psfMag_z | 424986 | 19.2665 | 1.46803 | 10.4186 | 24.4311 |
| extinction_u | 424992 | 0.177138 | 0.252451 | 0.0111473 | 28.0208 |
| extinction_g | 424992 | 0.138025 | 0.196708 | 0.00868591 | 21.8336 |
| extinction_r | 424992 | 0.0954847 | 0.136082 | 0.00600887 | 15.1044 |
| extinction_i | 424992 | 0.0709554 | 0.101123 | 0.00446523 | 11.2242 |
| extinction_z | 424992 | 0.0527778 | 0.0752173 | 0.00332132 | 8.34874 |

</details>

### Categorical features

<details>
<summary>Show the table (16 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ObjectType | 1 | GALAXY | 262077 | 61.67 |
| ObjectType | 2 | STAR | 87902 | 20.68 |
| ObjectType | 3 | QSO | 75013 | 17.65 |
| cam_col | 1 | 4 | 82274 | 19.36 |
| cam_col | 2 | 3 | 81576 | 19.19 |
| cam_col | 3 | 2 | 74904 | 17.62 |
| cam_col | 4 | 5 | 74105 | 17.44 |
| cam_col | 5 | 1 | 58857 | 13.85 |
| date | 1 | 2013-10-02 00:00:00 | 764 | 0.18 |
| date | 2 | 2012-03-17 00:00:00 | 740 | 0.17 |
| date | 3 | 2012-03-23 00:00:00 | 735 | 0.17 |
| date | 4 | 2012-12-08 00:00:00 | 728 | 0.17 |
| date | 5 | 2012-12-13 00:00:00 | 724 | 0.17 |
| photo_type | 1 | GALAXY | 263581 | 62.02 |
| photo_type | 2 | STAR | 161407 | 37.98 |
| photo_type | 3 | UNKNOWN | 4 | 0 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2743c-94e1-717e-8a4a-093ceab5b66e |
| checksum | v2:313fc6cf390180f8120df605f60d160163935be6609a5b55097bfb2054ec566f |
| built_at | 2026-12-14T11:07:54+00:00 |
| path | sdss_dr17_star_galaxy_quasar_1m/01a2743c-94e1-717e-8a4a-093ceab5b66e |
| data_foundry_version | 0.0.5 |
| git_sha | 79cadd8535da539170dbbfbab664a5e2532bfed1 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
