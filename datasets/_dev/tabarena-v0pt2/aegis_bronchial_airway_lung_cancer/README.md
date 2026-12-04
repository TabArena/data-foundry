---
report_format: data-foundry-report-v2
unique_name: aegis_bronchial_airway_lung_cancer
container_format: 2
checksum: v2:dc9f74824a7e2ddb59042db1e9d28afdfb14e7be9f1ed2f56bc4f8581593d8a8
build: null
build_stale: false
data:
  n_rows: 639
  n_features: 32642
  dtypes:
    category: 2
    datetime64[ns]: 1
    float64: 32641
  n_test_dataset_rows: null
task:
  target: lung_cancer
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: lung_cancer
  time_on: scan_date
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: days
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf (SPLIT-36): Clinical Study -> later patients examined the same way
    -> an order rebuilt from the data (the

    scan date in each array''s CEL header; the series matrix dates nothing) -> windows
    of the use case''s size ->

    Temporal, rebuilt order. The scan date dates the lab''s processing, not the bronchoscopy:
    it stands in for the

    order in which the patients came, and it is no model input (`time_of="label"`),
    as a lab date the clinician

    does not hold. The two trials enrolled over overlapping years (AEGIS-1 January
    2009 to May 2013, AEGIS-2

    February 2010 to February 2015), but all AEGIS-1 arrays were scanned before all
    AEGIS-2 arrays (AEGIS-1 from

    2010-11-23 to 2013-01-23, AEGIS-2 from 2013-11-20 to 2013-12-10): the windows
    test the later-scanned trial

    on a later array batch, not later-enrolled patients. Each window tests AEGIS-2
    patients, trained on AEGIS-1

    (the oldest window on AEGIS-1 alone) and the AEGIS-2 patients scanned before it.

    Each window holds whole scan days: arrays of one scan day share a scan signature
    (within one class a model

    tells a day from the others at ROC AUC 0.84 to 1.00) and the benign share differs
    by day, so a cut inside a

    day would let a model read the day''s share from its training half (SPLIT-29;
    the curation notes). The newest

    half (from 320 patients on) starts inside 2013-11-20 (training share 46.6% at
    its start); whole days of at

    least 33 patients give five windows down to that day, one of them under half,
    the curator''s exception to

    SPLIT-14 (Andrej, 2026-12-03): 2013-12-10 (70 patients, 14 benign, trained on
    89.0%), 2013-12-04 and

    2013-12-06 (44, 11, 82.2%), 2013-11-27 (109, 18, 65.1%), 2013-11-26 (38, 10, 59.2%),
    2013-11-20 and

    2013-11-21 (80, 21, 46.6%). Two older windows of AEGIS-1 days (2013-01-22 and
    01-23 on 37.4%, 2013-01-17

    on 31.0%) fit the 30% limit but were dropped (Andrej, 2026-12-03): every model
    scored them near chance, as

    the earlier AEGIS-1 patients do not carry to them (the curation notes). Target:
    60 windows (SPLIT-33''s

    20-repeat tier for two thirds of 639 patients); 5 are reached. What stops more:
    whole scan days of at least

    33 patients, AEGIS-2''s five, and the two AEGIS-1 windows dropped; nine windows
    of 35 patients in the newest

    half would cut scan days in eight places.

    Horizon: one scan day, the length of the newest window. No gap: the order is the
    processing order of two

    completed trials (all AEGIS-2 arrays were scanned within 20 days), not the time
    a patient was seen, so no

    window''s start is a moment a model would be refit. The diagnosis''s delay of
    up to 12 months runs from the

    bronchoscopy and cannot be set on this order; the labels are those of cohorts
    whose follow-up had closed, as a

    model built on such a cohort would have them (SPLIT-10; review issue 8).'
  n_train:
    min: 298
    max: 569
  n_test:
    min: 38
    max: 109
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    splits_dimensions_off_protocol: '5 of the 60 windows an IID split of this size
      would get: windows of whole scan days with at least 33 AEGIS-2 patients fit
      five times; the two AEGIS-1 windows that fit the 30% limit score near chance
      for every model and are dropped; cutting scan days would put one scan batch
      on both sides (Andrej, 2026-12-02 and 2026-12-03).'
    splits_train_under_half: 'Signed off (Andrej, 2026-12-03): the window of 2013-11-20
      and 2013-11-21 trains on 46.6% of the patients (all of AEGIS-1), beside four
      on 59.2% to 89.0%; kept as the curator''s exception to SPLIT-14''s half-data
      floor, for a fifth window of whole scan days.'
decisions: []
---

# aegis_bronchial_airway_lung_cancer

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `lung_cancer`, scored with `roc_auc` on temporal splits by `scan_date`. 639 rows and 32,642 features. Source: GOV Website (2015).

Not built yet. The current definition gives checksum `v2:dc9f74824a7e2ddb59042db1e9d28afdfb14e7be9f1ed2f56bc4f8581593d8a8`.

## In brief

**Question.** Does a current or former smoker with a suspicious lung lesion have lung cancer, judging from gene activity in cells brushed from the airway during bronchoscopy?

**Use case.** When bronchoscopy for a suspicious lesion does not give a diagnosis, the pulmonologist uses an airway gene-expression classifier to choose between further invasive tests, such as a surgical biopsy, and a more conservative diagnostic approach (Silvestri et al. 2015).

**One row.** One patient of the AEGIS-1 and AEGIS-2 trials (639 current or former smokers who had a bronchoscopy for suspected lung cancer at 28 centres), with one microarray of the cells brushed from the mainstem bronchus.

**Predicted.** Whether the patient was diagnosed with lung cancer (76% were), from the bronchoscopy or within 12 months of follow-up.

**Known at prediction time.** The patient's sex and the activity of about 33,000 transcript clusters (gene-level microarray values, each array normalised on its own) in the brushed cells; not the age, smoking history or lesion size the clinician also has.

**What the test data stands for.** Forward in the order the arrays were scanned: the AEGIS-2 patients of five windows of scan days are tested, each window trained on every patient scanned before it. The two trials enrolled over overlapping years, so the windows test the later-scanned trial on a later array batch, not later-enrolled patients.

**Our changes to the source.** We rebuild the values from the raw scanner files with frozen RMA (fRMA), one array at a time, instead of the source's RMA over each trial's arrays; keep each patient's first array; drop 102 control clusters (spike-ins, background) and 554 clusters that repeat another's probes; and order the patients by their array's scan date, for the split only.

> **Use case fit: approximate (a stand-in with a known gap).** The cells are brushed before the bronchoscopy's result, but the rows are all bronchoscopy patients, while the test is used when the bronchoscopy gives no diagnosis; that subgroup cannot be cut (its result is not released), so the score is on a broader, likely more cancer-heavy population. Age, which the source's classifier used, is not in the release.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/aegis_bronchial_airway_lung_cancer.md`](../../../../curation/records/aegis_bronchial_airway_lung_cancer.md)
- The original source: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE66499>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/aegis_bronchial_airway_lung_cancer/`. To get them:

````text
The series matrix of GEO GSE66499 (the sample characteristics; its RMA values are not used):

mkdir -p local-data-warehouse/aegis_bronchial_airway_lung_cancer && wget -P local-data-warehouse/aegis_bronchial_airway_lung_cancer https://ftp.ncbi.nlm.nih.gov/geo/series/GSE66nnn/GSE66499/matrix/GSE66499_series_matrix.txt.gz

The CEL files (2.8 GB; their headers give each array's scan date, and they are the input of the fRMA values):

wget -P local-data-warehouse/aegis_bronchial_airway_lung_cancer https://ftp.ncbi.nlm.nih.gov/geo/series/GSE66nnn/GSE66499/suppl/GSE66499_RAW.tar

The array annotation pd.hugene.1.0.st.v1 3.14.1 (Bioconductor), for the type of each transcript cluster:

wget -P local-data-warehouse/aegis_bronchial_airway_lung_cancer https://bioconductor.org/packages/release/data/annotation/src/contrib/pd.hugene.1.0.st.v1_3.14.1.tar.gz

The fRMA values, `GSE66499_frma_core.tsv.gz`, are built from the CEL files with R 4.5 and Bioconductor (frma 1.62.0, oligo 1.74.0, pd.hugene.1.0.st.v1 3.14.1, hugene.1.0.st.v1frmavecs 1.1.0, data.table), for example from bioconda: `micromamba create -p renv -c conda-forge -c bioconda r-base=4.5 bioconductor-frma bioconductor-hugene.1.0.st.v1frmavecs bioconductor-oligo bioconductor-pd.hugene.1.0.st.v1 r-data.table`. Where the threaded build of preprocessCore 1.72.0 fails (`pthread_create() is 22` in the background step), reinstall it from its Bioconductor 3.22 source with `R CMD INSTALL --configure-args="--disable-threading"`; threads change the speed, not the values. Save the script below as frma_gse66499.R and run `renv/bin/Rscript frma_gse66499.R local-data-warehouse/aegis_bronchial_airway_lung_cancer <an empty scratch folder with 6 GB free>` (about an hour on one core). Each array is normalised alone, against the vectors frozen in hugene.1.0.st.v1frmavecs, so no array's values depend on any other array.

```r
args <- commandArgs(trailingOnly = TRUE)
raw_dir <- args[1]; scratch <- args[2]
suppressMessages({library(data.table); library(oligo); library(frma); library(hugene.1.0.st.v1frmavecs)})
cel_dir <- file.path(scratch, "cel"); dir.create(cel_dir, showWarnings = FALSE, recursive = TRUE)
untar(file.path(raw_dir, "GSE66499_RAW.tar"), exdir = cel_dir)
files <- sort(list.files(cel_dir, pattern = "[.]CEL[.]gz$", full.names = TRUE))
stopifnot(length(files) == 680)
data(hugene.1.0.st.v1frmavecs)
one <- function(f) {
  raw <- read.celfiles(f, pkgname = "pd.hugene.1.0.st.v1", verbose = FALSE)
  e <- exprs(frma(raw, target = "core", input.vecs = hugene.1.0.st.v1frmavecs, verbose = FALSE))
  colnames(e) <- sub("_.*", "", basename(f))
  e
}
vals <- signif(do.call(cbind, lapply(files, one)), 7)
fwrite(data.table(ID_REF = rownames(vals), vals), file.path(raw_dir, "GSE66499_frma_core.tsv.gz"), sep = "\t")
```
````

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/aegis_bronchial_airway_lung_cancer   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/aegis_bronchial_airway_lung_cancer   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE66499 |
| year | 2015 |
| domain | medical & healthcare |
| license | Public Domain |
| data_tags | Non-IID, Temporal |
| reference | silvestri2015bronchial |
| rows x columns | 639 x 32,644 |
| task.target | lung_cancer |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | lung_cancer |
| task.time_on | scan_date |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | ROC curve AUC |
| reference | https://pmc.ncbi.nlm.nih.gov/articles/PMC4434538/ (Whitney et al. 2015, Statistical methods) |
| definition | ROC AUC of the predicted probability of a lung cancer diagnosis, over all patients of a test fold |

<details>
<summary>Feature types: 2 categorical, 0 string, 0 datetime</summary>

- categorical (2): `sex`, `lung_cancer`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{silvestri2015bronchial,
  title={A Bronchial Genomic Classifier for the Diagnostic Evaluation of Lung Cancer},
  author={Silvestri, Gerard A. and Vachani, Anil and Whitney, Duncan and Elashoff, Michael and Porta Smith, Kate and Ferguson, J. Scott and Parsons, Ed and Mitra, Nandita and Brody, Jerome and Lenburg, Marc E. and Spira, Avrum and {AEGIS Study Team}},
  journal={New England Journal of Medicine},
  volume={373},
  number={3},
  pages={243--251},
  year={2015},
  doi={10.1056/NEJMoa1504601}
}
```

</details>

## Sample rows

The first 5 of 639 rows of the final frame (the oldest rows: the frame is sorted by `scan_date`); 12 of 32,644 columns, the target first. Cells are cut at 40 characters.

| lung_cancer | sex | scan_date | 7892501 | 7892502 | 7892503 | 7892504 | 7892505 | 7892506 | 7892507 | 7892508 | 7892509 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | Male | 2010-11-23 00:00:00 | 2.91541 | 5.02454 | 4.72577 | 10.7192 | 3.82074 | 4.1818 | 4.99828 | 5.93503 | 10.8599 |
| Yes | Female | 2010-11-23 00:00:00 | 3.58904 | 4.66053 | 4.13219 | 10.4587 | 2.64737 | 3.43261 | 5.46437 | 5.40179 | 10.7519 |
| Yes | Female | 2010-11-23 00:00:00 | 2.8164 | 4.2049 | 3.50297 | 9.97174 | 3.79452 | 5.28039 | 5.49765 | 6.23164 | 10.5871 |
| No | Male | 2010-11-23 00:00:00 | 2.60419 | 4.15933 | 3.47718 | 11.2532 | 3.97708 | 4.64902 | 5.94228 | 4.9499 | 9.73338 |
| Yes | Male | 2010-11-23 00:00:00 | 2.37038 | 4.83806 | 3.63517 | 11.1697 | 4.1806 | 4.78107 | 5.55995 | 5.45898 | 9.72712 |

## Curation notes

We start with GEO GSE66499 (Veracyte, public 2015-05-17): 680 arrays (Affymetrix Human Gene 1.0 ST, GPL6244) of 639 patients. The series matrix gives the sample characteristics tissue, gender and cancer_yes_no and the source's "RMA normalization" values of 33,297 transcript clusters; the raw scanner files (CEL files) give each array's scan date and the raw intensities, from which we build the values ourselves (below).

- The prediction point is the bronchoscopy: the airway cells are brushed from the mainstem bronchus during the procedure, before its result and before the final diagnosis, which came from the bronchoscopy or from up to 12 months of follow-up (Whitney et al. 2015). Every feature (the expression values and the sex) exists then.
- Patients and arrays: the titles (A1_0001_2 is AEGIS-1, patient 0001, second array) give 639 patients, AEGIS-1 298 (220 cancer, 78 benign) and AEGIS-2 341 (267, 74), as the series summary states. 23 patients have 2 to 4 arrays (41 extra arrays), 22 of them benign and all in AEGIS-1; their label and sex agree across arrays. The series describes "680 CEL files from 639 BEC specimens", and the CEL headers date them: in every such patient the scan date rises with the array number, the first arrays scanned from 2010-11-23 to 2011-06-21, the later ones from 2011-02-24 to 2011-08-19, beside other patients' first arrays: later hybridisations of the same specimen. They correlate 0.984 to 0.996 with each other (any two arrays of different patients: 0.953 to 0.990, 1st to 99th percentile). We keep each patient's first array (LEAK-17, USE-11): the test is run once per specimen, and all 680 rows would have given 22 benign patients two to four training rows each.
- The target is `cancer_yes_no` (Y or N) as words, `lung_cancer` Yes (487, 76.2%) or No (152). The diagnosis comes from the bronchoscopy or from follow-up until a final diagnosis or for 12 months (Whitney et al. 2015); the 639 patients are those who "met the criteria for inclusion" (Silvestri et al. 2015, abstract).
- Inputs: the 33,297 core-level transcript clusters of GPL6244 (named by their IDs), with our fRMA values and `sex` (the `gender` characteristic, Male or Female). The recorded sex agrees with the level of the ten most variable chromosome-Y clusters on all 680 arrays (male minimum 7.5, female maximum 6.0, log2), a check that the arrays and the records belong together. `tissue` (BEC specimen on every array) is dropped. The trial (AEGIS-1 or AEGIS-2) is not kept: a new patient belongs to neither, and the two trials ran over overlapping years (ClinicalTrials.gov: AEGIS-1, NCT01309087, January 2009 to May 2013; AEGIS-2, NCT00746759, February 2010 to February 2015).
- 102 control clusters leave by their type in pd.hugene.1.0.st.v1 (3.14.1): the 57 `control->affx` clusters (bacterial, poly-A and ERCC spike-ins, reagents added in the lab) and the 45 `control->bgp->antigenomic` background clusters. They measure the processing run, not the patient: the spike-ins alone score ROC AUC 0.621 (L2 logistic regression, 3 repeats of 3-fold CV), as much as the scan day alone (0.62), the background clusters 0.487. The normgene clusters (exon and intron controls) stay: they measure the sample.
- 227 clusters have no type in pd.hugene.1.0.st.v1 (no featureSet entry with a type): their meaning is unknown; they stay.
- 557 transcript clusters measure exactly the probes of another cluster (974 clusters in 417 sets of identical probes, 129 of the dropped copies on chromosome 6, 46 on chromosome Y; from the probe lists of pd.hugene.1.0.st.v1): the first of each set by ID is kept, the others leave by the annotation. The source's RMA gave the copies identical values; fRMA, whose frozen probe weights belong to each cluster, gives 451 of the 557 copies their twin's values and the other 106 slightly different ones (correlation with the twin: median 0.93). 3 of the 557 copies are copies of control clusters, which leave anyway, so these 3 stay; 554 leave here and 32,641 clusters ship.
- Not in the release: age, smoking history (pack-years, current or former), lesion size and the bronchoscopy's own result. The source's classifier combines age with gene-expression estimates of sex, smoking status and pack-years (Whitney et al. 2015), so a model here works without the one clinical input it used.
- The values (decided 2026-12-02, Andrej): fRMA (frozen RMA, McCall et al. 2010) of each CEL file on its own, with R's frma 1.62.0 and the vectors frozen for this array in hugene.1.0.st.v1frmavecs 1.1.0, at the transcript-cluster (core) level; the recipe is in the download notes. fRMA does RMA's background step per array, normalises each array's quantiles to a reference distribution frozen from other studies' arrays, and summarises the probes with probe effects and weights frozen the same way, so no array's values depend on another array of this release, and a new patient's array would be processed the same way. Run on several arrays together, frma's robust summary pools the arrays (four arrays processed together and one at a time differ by up to 0.52 log2), so every array was processed alone. The values sit on the frozen reference's scale, 0.57 log2 below the source's (array medians 6.45 to 6.65 against 6.98 to 7.38), and correlate with the source's RMA at 0.953 or more within an array (median 0.969). They are rounded to five decimals: the file writes seven significant digits, so a value of 10 or more would show one decimal fewer, a number format that follows the value.
- Why not the source's values: the series matrix holds RMA values, quantile-normalised and summarised over many arrays at once (LEAK-30). A numpy re-implementation of oligo's RMA reproduces them per cohort (mean absolute difference 0.036 log2 for AEGIS-2, 0.090 for AEGIS-1) far better than over all 680 arrays (0.143 for both), and worse when AEGIS-1 is split by its processing years (0.112 and 0.146): RMA ran once per cohort, so each test array helped set the values of the training arrays of its cohort. Every forward window below tests AEGIS-2 patients, whose arrays the source normalised together with the AEGIS-2 arrays that train it. The source's values scored a little higher on the forward windows (mean ROC AUC over the four AEGIS-2 windows of the split as first decided, all at the 50% training floor: L2 logistic regression 0.820 against 0.803 with fRMA, LightGBM 0.732 against 0.690) and a little lower on random patient folds (5 repeats of 3 folds: 0.742 against 0.764, and 0.659 against 0.686); a normalisation per cohort also removes the cohorts' offset (median 7.29 against 7.07 log2), so the measurement cannot separate a leak from a batch correction, which is why the values are rebuilt rather than measured as harmless.
- Class-dependent recording, the scan batches (the `Class-dependent Recording` marker; Andrej, 2026-12-02): the arrays were scanned on 19 days (CEL headers), all AEGIS-1 arrays (2010-11-23 to 2013-01-23) before all AEGIS-2 arrays (2013-11-20 to 2013-12-10), and the share benign of the kept arrays runs from 6% (2011-06-21, 18 arrays) to 65% (2010-12-06, 26 arrays) by scan day, a factor of 7.2 between scan periods (chi-square p 4e-7). What was recorded differently: the lab's spike-in clusters (57 `control->affx`) follow the scan batch, and so does the expression: within one class, logistic regression on the fRMA values tells a scan day from the other days at ROC AUC 0.84 to 1.00 (every class of a day with 10 or more of its arrays). How much it gives away: the spike-ins alone score 0.621 and the scan day alone, target-encoded on the training side, 0.62 on random patient folds (source values; L2 logistic regression, 3 repeats of 3 folds). Under the forward windows of the split nothing of it reaches the score (measured on the four AEGIS-2 windows of the split as first decided): every test window holds whole scan days that no training patient shares, the scan date alone scores 0.47 to 0.57, leaving out the 500 or 2,000 clusters that most separate scan days within class changes the mean ROC AUC by +0.005 and -0.004 (logistic regression; LightGBM -0.001 and -0.011), and the stationary-relation test, which trains on half of each test day's own patients, scores no higher than training on the days before (the newest three scan days, five seeds: pooled gap +0.012, SD 0.027, for LightGBM, -0.006, SD 0.025, for TabPFN v3.5). What was done: the 102 control clusters are dropped; the rest stays, as it measures the patients' cells too, and the split keeps each scan day on one side.
- The split (decided 2026-12-02, Andrej; five windows decided 2026-12-03, Andrej): forward in the scan order, five windows of whole scan days of AEGIS-2 patients, one of them on less than half of the patients (splits comment). Two windows of the last AEGIS-1 scan days (2013-01-17 to 2013-01-23, trained on 31.0% and 37.4%) were tried and dropped: every model scored them near chance (L2 logistic regression 0.492 and 0.577, 0.504 merged into one window of 100 patients), not for the training size, the window size or the test patients (a model trained on as many AEGIS-2 patients scores them 0.662 and 0.750), but because the earlier AEGIS-1 patients do not carry to them; the cause within AEGIS-1 is not pinned down. The source's two cohorts are not a training and a test set: the source trained its classifier on 299 other AEGIS-1 patients not in this deposit (Whitney et al. 2015) and validated it on both cohorts. Trained on AEGIS-1 and tested on AEGIS-2 with the source's values, L2 logistic regression scored ROC AUC 0.769 (0.799 on the AEGIS-2 patients of random folds), the other way 0.723 (0.691 on AEGIS-1's); LightGBM 0.638 and 0.652 (0.737 and 0.590).
- Metric: ROC AUC is the criterion the source's classifier was built by: Whitney et al. 2015 assess accuracy by the AUC, estimate it by cross-validation in training and keep the gene clusters that give "the best AUC" (Statistical methods, Results); Silvestri et al. 2015 report it for the locked classifier in each cohort (0.78 in AEGIS-1, 0.74 in AEGIS-2), beside sensitivity, specificity and negative predictive value at the classifier's own cut-off (the abstract; the NEJM full text was not read).
- No missing values, no duplicate rows. GEO places no restrictions on the use of its data (NCBI's disclaimer); the licence is written as Public Domain, as for `lung_cancer_epithelial_genexp`.
- The patients come from 28 centres, a plausible hidden group, but the release has no centre id, so a split by centre cannot be tested; its nearest proxies (scan day, scan month, cohort) showed no drop in score on the source's values (random 0.728, by scan day 0.734, by scan month 0.705, L2 logistic regression).
- Sibling: `lung_cancer_epithelial_genexp` (GSE4115, Spira et al. 2007) is the same task of the same research line on 187 other patients and another array (PROV-4: another cohort, its own dataset).

## Splits

Expanding-window temporal splits: 5 test window(s), each from its start to the next start, the newest to the end of the data (starts: 2013-12-10, 2013-12-04, 2013-11-27, 2013-11-26, 2013-11-20), newest first; train is all earlier data. The test windows by `scan_date`, as listed: 2013-12-10 (70 test, 569 train rows); 2013-12-04 to 2013-12-06 (44 test, 525 train rows); 2013-11-27 (109 test, 416 train rows); 2013-11-26 (38 test, 378 train rows); 2013-11-20 to 2013-11-21 (80 test, 298 train rows).

Leaf (SPLIT-36): Clinical Study -> later patients examined the same way -> an order rebuilt from the data (the
scan date in each array's CEL header; the series matrix dates nothing) -> windows of the use case's size ->
Temporal, rebuilt order. The scan date dates the lab's processing, not the bronchoscopy: it stands in for the
order in which the patients came, and it is no model input (`time_of="label"`), as a lab date the clinician
does not hold. The two trials enrolled over overlapping years (AEGIS-1 January 2009 to May 2013, AEGIS-2
February 2010 to February 2015), but all AEGIS-1 arrays were scanned before all AEGIS-2 arrays (AEGIS-1 from
2010-11-23 to 2013-01-23, AEGIS-2 from 2013-11-20 to 2013-12-10): the windows test the later-scanned trial
on a later array batch, not later-enrolled patients. Each window tests AEGIS-2 patients, trained on AEGIS-1
(the oldest window on AEGIS-1 alone) and the AEGIS-2 patients scanned before it.
Each window holds whole scan days: arrays of one scan day share a scan signature (within one class a model
tells a day from the others at ROC AUC 0.84 to 1.00) and the benign share differs by day, so a cut inside a
day would let a model read the day's share from its training half (SPLIT-29; the curation notes). The newest
half (from 320 patients on) starts inside 2013-11-20 (training share 46.6% at its start); whole days of at
least 33 patients give five windows down to that day, one of them under half, the curator's exception to
SPLIT-14 (Andrej, 2026-12-03): 2013-12-10 (70 patients, 14 benign, trained on 89.0%), 2013-12-04 and
2013-12-06 (44, 11, 82.2%), 2013-11-27 (109, 18, 65.1%), 2013-11-26 (38, 10, 59.2%), 2013-11-20 and
2013-11-21 (80, 21, 46.6%). Two older windows of AEGIS-1 days (2013-01-22 and 01-23 on 37.4%, 2013-01-17
on 31.0%) fit the 30% limit but were dropped (Andrej, 2026-12-03): every model scored them near chance, as
the earlier AEGIS-1 patients do not carry to them (the curation notes). Target: 60 windows (SPLIT-33's
20-repeat tier for two thirds of 639 patients); 5 are reached. What stops more: whole scan days of at least
33 patients, AEGIS-2's five, and the two AEGIS-1 windows dropped; nine windows of 35 patients in the newest
half would cut scan days in eight places.
Horizon: one scan day, the length of the newest window. No gap: the order is the processing order of two
completed trials (all AEGIS-2 arrays were scanned within 20 days), not the time a patient was seen, so no
window's start is a moment a model would be refit. The diagnosis's delay of up to 12 months runs from the
bronchoscopy and cannot be set on this order; the labels are those of cohorts whose follow-up had closed, as a
model built on such a cohort would have them (SPLIT-10; review issue 8).

5 repeat(s) x 1 fold(s) with seed 4267; train 298 to 569 rows, test 38 to 109 rows. Prediction horizon: 1 days. The time column `scan_date` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 569 | 70 | 2010-11-23 00:00:00 | 2013-12-06 00:00:00 | 2013-12-10 00:00:00 | 2013-12-10 00:00:00 |
| 1 | 0 | 525 | 44 | 2010-11-23 00:00:00 | 2013-11-27 00:00:00 | 2013-12-04 00:00:00 | 2013-12-06 00:00:00 |
| 2 | 0 | 416 | 109 | 2010-11-23 00:00:00 | 2013-11-26 00:00:00 | 2013-11-27 00:00:00 | 2013-11-27 00:00:00 |
| 3 | 0 | 378 | 38 | 2010-11-23 00:00:00 | 2013-11-21 00:00:00 | 2013-11-26 00:00:00 | 2013-11-26 00:00:00 |
| 4 | 0 | 298 | 80 | 2010-11-23 00:00:00 | 2013-01-23 00:00:00 | 2013-11-20 00:00:00 | 2013-11-21 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows aegis_bronchial_airway_lung_cancer`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Dec 2013 | Tue | 70 | 0.89 | Yes 80.0% (about 56) | Yes 75.7% (about 431) | 5.305 | 8097955 (5.30), 8013354 (4.69), 8013521 (4.58) | 0 |
| 1 | Dec 2013 | Wed, Fri | 44 | 0.822 | Yes 75.0% (about 33) | Yes 75.8% (about 398) | 6.738 | 7894352 (6.74), 8021440 (6.66), 7930919 (6.59) | 0 |
| 2 | Nov 2013 | Wed | 109 | 0.651 | Yes 83.5% (about 91) | Yes 73.8% (about 307) | 5.131 | 7957530 (5.13), 7895944 (4.74), 8098342 (4.68) | 0 |
| 3 | Nov 2013 | Tue | 38 | 0.592 | Yes 73.7% (about 28) | Yes 73.8% (about 279) | 7.443 | 7892720 (7.44), 7957530 (7.25), 7894504 (6.92) | 0 |
| 4 | Nov 2013 | Wed, Thu | 80 | 0.466 | Yes 73.8% (about 59) | Yes 73.8% (about 220) | 6.316 | 8165705 (6.32), 8049237 (6.14), 8139250 (5.51) | 0 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `splits_dimensions_off_protocol`: 5 of the 60 windows an IID split of this size would get: windows of whole scan days with at least 33 AEGIS-2 patients fit five times; the two AEGIS-1 windows that fit the 30% limit score near chance for every model and are dropped; cutting scan days would put one scan batch on both sides (Andrej, 2026-12-02 and 2026-12-03).
- `splits_train_under_half`: Signed off (Andrej, 2026-12-03): the window of 2013-11-20 and 2013-11-21 trains on 46.6% of the patients (all of AEGIS-1), beside four on 59.2% to 89.0%; kept as the curator's exception to SPLIT-14's half-data floor, for a fifth window of whole scan days.

## Data checks

### Feature summary

<details>
<summary>Show the table (32,644 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| sex | category | 0 | 0 | 2 | Male, Female |
| lung_cancer | category | 0 | 0 | 2 | Yes, No |
| scan_date | datetime64\[ns\] | 0 | 0 | 19 | 2013-11-27 00:00:00, 2013-12-10 00:00:00, 2011-08-19 00:00:00, 2013-01-16 00:00… |
| 7892501 | float64 | 0 | 0 | 639 | 2.9154, 3.589, 2.8164, 2.6042, 2.3704, 2.443, 2.5004, 3.7441, 2.8679, 2.5203 |
| 7892502 | float64 | 0 | 0 | 637 | 4.8101, 5.1414, 5.5493, 5.4012, 5.2723, 5.0537, 4.8169, 4.1681, 4.6029, 5.2723 |
| 7892503 | float64 | 0 | 0 | 638 | 3.7347, 4.2168, 4.0289, 3.8824, 5.1521, 3.8645, 4.0141, 4.1562, 3.6263, 4.6479 |
| 7892504 | float64 | 0 | 0 | 638 | 11.0767, 10.5064, 10.4063, 9.5911, 10.6147, 10.5027, 10.9136, 10.3194, 10.0636,… |
| 7892505 | float64 | 0 | 0 | 637 | 3.2418, 3.6958, 4.7796, 3.2431, 3.8904, 4.2048, 3.5344, 3.0538, 4.0365, 3.1925 |
| 7892506 | float64 | 0 | 0 | 637 | 4.1725, 4.5902, 5.4647, 4.98, 5.2976, 4.4637, 4.1547, 4.595, 4.8588, 5.1494 |
| 7892507 | float64 | 0 | 0 | 639 | 4.9983, 5.4644, 5.4977, 5.9423, 5.5599, 5.5602, 5.5247, 4.9499, 5.7825, 5.5605 |
| 7892508 | float64 | 0 | 0 | 637 | 6.8668, 6.9007, 6.2739, 6.0482, 4.8233, 7.1072, 6.3681, 5.5101, 6.1577, 6.707 |
| 7892509 | float64 | 0 | 0 | 636 | 10.7801, 10.5271, 10.6334, 10.0645, 10.6804, 10.538, 10.0122, 8.9916, 10.1167, … |
| 7892510 | float64 | 0 | 0 | 639 | 4.0961, 4.332, 3.82, 3.8047, 2.7321, 3.9258, 3.796, 3.3053, 4.2744, 3.9495 |
| 7892511 | float64 | 0 | 0 | 639 | 4.4081, 3.5194, 4.6752, 3.2641, 3.1305, 3.2933, 3.0194, 3.7133, 3.2204, 3.3793 |
| 7892512 | float64 | 0 | 0 | 637 | 8.7154, 8.4406, 8.5946, 8.0053, 8.225, 8.1815, 7.7767, 9.0034, 8.766, 8.2486 |
| 7892513 | float64 | 0 | 0 | 638 | 3.5844, 3.5274, 3.3786, 3.87, 4.0606, 3.1067, 4.1202, 3.4846, 3.3083, 3.8111 |
| 7892514 | float64 | 0 | 0 | 636 | 11.8277, 11.6902, 11.438, 11.1693, 11.535, 11.4867, 11.609, 11.1659, 11.5832, 1… |
| 7892515 | float64 | 0 | 0 | 639 | 10.6925, 10.548, 10.3802, 10.9282, 11.0099, 10.6842, 10.4417, 10.8219, 10.44, 1… |
| 7892516 | float64 | 0 | 0 | 639 | 4.2432, 4.4749, 4.3322, 3.4446, 4.4833, 3.7455, 3.6292, 3.8361, 4.6458, 3.4453 |
| 7892517 | float64 | 0 | 0 | 637 | 7.0726, 6.6755, 7.1981, 6.2216, 7.8115, 7.5368, 6.0553, 6.6048, 6.8193, 7.0107 |
| 7892518 | float64 | 0 | 0 | 636 | 2.7639, 2.7345, 2.7319, 2.8043, 2.9788, 2.7066, 2.7298, 2.9613, 2.7109, 2.8731 |
| 7892519 | float64 | 0 | 0 | 638 | 5.7624, 6.0105, 5.5337, 5.6499, 5.0232, 5.7155, 5.6823, 5.6395, 6.0774, 5.9675 |
| 7892520 | float64 | 0 | 0 | 637 | 10.0485, 9.5054, 9.8885, 9.9388, 10.1313, 10.4523, 9.8702, 10.1158, 10.152, 10.… |
| 7892521 | float64 | 0 | 0 | 638 | 7.8044, 7.9258, 7.1964, 7.5951, 7.2765, 7.7931, 7.7597, 7.5494, 7.7293, 7.3745 |
| 7892522 | float64 | 0 | 0 | 638 | 6.3976, 8.9265, 6.6703, 6.6864, 8.4758, 7.5094, 8.3378, 7.7614, 6.8799, 8.6815 |
| 7892524 | float64 | 0 | 0 | 637 | 7.5323, 7.7791, 6.6979, 7.2691, 7.9021, 7.2698, 7.0204, 6.8948, 7.9673, 7.4528 |
| 7892525 | float64 | 0 | 0 | 636 | 8.044, 7.9915, 8.0798, 7.6523, 7.8698, 7.1362, 7.7253, 8.1245, 8.0249, 7.9299 |
| 7892526 | float64 | 0 | 0 | 637 | 5.1572, 5.5958, 5.0102, 5.7932, 4.9725, 5.2553, 4.7888, 4.5719, 5.7039, 5.5001 |
| 7892527 | float64 | 0 | 0 | 638 | 8.8034, 9.2573, 8.7383, 8.8728, 9.4019, 8.9408, 8.5328, 8.8103, 8.8822, 9.0591 |
| 7892528 | float64 | 0 | 0 | 636 | 2.1388, 2.1867, 2.4294, 2.6875, 2.1637, 2.706, 2.6351, 2.0321, 2.3719, 2.6882 |
| 7892529 | float64 | 0 | 0 | 638 | 6.6095, 6.4448, 5.9032, 6.6063, 6.9501, 6.7504, 6.8741, 6.6548, 6.6849, 6.6996 |
| 7892530 | float64 | 0 | 0 | 639 | 8.8465, 9.1141, 8.5519, 9.2772, 9.3591, 8.4977, 8.9576, 9.1503, 8.6553, 8.3442 |
| 7892531 | float64 | 0 | 0 | 639 | 8.0929, 7.4625, 7.5064, 8.4059, 7.6435, 7.8209, 7.0428, 7.4504, 7.9578, 7.0662 |
| 7892532 | float64 | 0 | 0 | 638 | 4.317, 4.3211, 4.2568, 4.6919, 3.7662, 4.3914, 3.6805, 4.6797, 4.2421, 4.203 |
| 7892533 | float64 | 0 | 0 | 639 | 8.2999, 8.4863, 8.3138, 9.0263, 8.8744, 8.3371, 8.3317, 8.7548, 8.1861, 8.9123 |
| 7892534 | float64 | 0 | 0 | 639 | 6.1201, 5.7283, 6.0432, 5.3086, 4.8883, 5.5153, 5.3653, 5.5327, 5.5226, 5.6178 |
| 7892535 | float64 | 0 | 0 | 636 | 7.3657, 7.2682, 7.3913, 7.5612, 7.3392, 6.6451, 7.2692, 8.0381, 7.0597, 7.8284 |
| 7892536 | float64 | 0 | 0 | 634 | 10.645, 10.8128, 11.0011, 11.0839, 10.7291, 11.0233, 11.0937, 10.4542, 10.6624,… |
| 7892537 | float64 | 0 | 0 | 639 | 3.0513, 3.3542, 4.026, 3.0941, 3.9194, 4.0875, 3.464, 3.3436, 3.3553, 2.6766 |
| 7892538 | float64 | 0 | 0 | 638 | 5.206, 5.8375, 5.4295, 5.3403, 5.8969, 5.5766, 5.6508, 6.0274, 5.7706, 5.5093 |
| 7892539 | float64 | 0 | 0 | 639 | 4.6595, 4.8489, 3.4324, 3.0592, 4.0801, 3.4332, 4.1763, 3.1796, 4.9087, 3.4748 |
| 7892540 | float64 | 0 | 0 | 639 | 6.3751, 6.059, 6.3889, 5.3157, 5.7699, 5.7928, 5.7124, 5.6497, 4.5572, 5.7969 |
| 7892541 | float64 | 0 | 0 | 634 | 11.4229, 11.5184, 11.486, 11.2239, 11.1793, 11.1319, 11.4196, 11.2726, 11.3056,… |
| 7892542 | float64 | 0 | 0 | 639 | 10.5015, 10.183, 10.4192, 9.6341, 10.0467, 10.009, 10.324, 10.4322, 9.6137, 9.9… |
| 7892543 | float64 | 0 | 0 | 638 | 6.8583, 6.8012, 6.7504, 6.4988, 6.8043, 5.594, 6.6178, 6.9147, 7.0303, 6.7007 |
| 7892544 | float64 | 0 | 0 | 639 | 5.4913, 6.0788, 5.327, 5.9837, 6.329, 6.2262, 5.7275, 5.2458, 5.7729, 6.3162 |
| 7892545 | float64 | 0 | 0 | 636 | 6.5062, 6.6085, 6.6398, 6.2055, 6.6206, 6.0785, 6.6427, 6.9815, 6.4117, 6.3594 |
| 7892547 | float64 | 0 | 0 | 638 | 7.3623, 6.1188, 6.9174, 7.2625, 6.6818, 6.7856, 7.5492, 6.4656, 6.5756, 6.4563 |
| 7892548 | float64 | 0 | 0 | 637 | 7.7406, 7.9936, 7.7518, 7.3861, 8.3851, 7.7778, 7.6539, 7.8115, 8.151, 7.8828 |
| 7892549 | float64 | 0 | 0 | 638 | 5.5362, 5.4361, 5.8738, 5.7945, 5.7807, 6.8863, 5.4669, 7.0098, 6.4056, 6.5197 |
| 7892550 | float64 | 0 | 0 | 638 | 6.0434, 6.0564, 6.3909, 6.5902, 6.1448, 6.386, 6.3359, 6.7583, 6.1749, 6.4699 |
| 7892551 | float64 | 0 | 0 | 634 | 12.0579, 12.102, 12.2073, 12.2626, 12.1144, 12.2341, 12.0737, 12.1798, 12.2959,… |
| 7892552 | float64 | 0 | 0 | 638 | 5.0614, 5.1507, 5.2023, 6.1413, 5.0172, 4.4621, 4.619, 5.1977, 4.2934, 5.4574 |
| 7892553 | float64 | 0 | 0 | 638 | 3.3506, 3.0112, 3.5654, 3.5639, 2.605, 3.4118, 2.7873, 3.4328, 3.5573, 3.1287 |
| 7892554 | float64 | 0 | 0 | 636 | 4.4916, 4.625, 5.0251, 4.9197, 3.7586, 5.432, 4.98, 3.9787, 4.2493, 4.5571 |
| 7892555 | float64 | 0 | 0 | 636 | 8.2523, 8.1899, 7.7185, 7.0957, 8.2647, 7.4987, 6.9489, 6.9733, 7.6173, 7.745 |
| 7892556 | float64 | 0 | 0 | 633 | 12.56, 12.2859, 12.3276, 12.4555, 12.486, 12.2393, 12.5965, 12.1612, 12.575, 12… |
| 7892557 | float64 | 0 | 0 | 636 | 3.2294, 2.8003, 2.7091, 2.4031, 2.5457, 2.4929, 2.814, 2.6385, 2.6674, 2.1161 |
| 7892558 | float64 | 0 | 0 | 636 | 3.8806, 3.8284, 4.2445, 4.1939, 5.0095, 3.4747, 3.8587, 3.5591, 4.1456, 4.0216 |
| 7892559 | float64 | 0 | 0 | 636 | 6.5385, 6.5788, 7.3516, 6.9118, 6.5012, 6.6925, 7.3645, 6.5196, 7.0338, 7.0827 |

(32,584 more rows not shown)

</details>

### Target distribution

| lung_cancer | count | pct |
|---|---|---|
| Yes | 487 | 76.21 |
| No | 152 | 23.79 |

### Numeric features

<details>
<summary>Show the table (32,641 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| 7892501 | 639 | 3.11205 | 0.536499 | 2.12121 | 5.43096 |
| 7892502 | 639 | 4.9065 | 0.488722 | 3.51505 | 6.45774 |
| 7892503 | 639 | 4.34247 | 0.638811 | 2.86183 | 6.9574 |
| 7892504 | 639 | 10.5173 | 0.434919 | 9.36493 | 11.6187 |
| 7892505 | 639 | 3.66156 | 0.466887 | 2.56877 | 5.89717 |
| 7892506 | 639 | 4.68933 | 0.450993 | 3.32312 | 6.11535 |
| 7892507 | 639 | 5.22307 | 0.361502 | 4.11153 | 6.18092 |
| 7892508 | 639 | 6.04253 | 0.624947 | 4.13521 | 7.50957 |
| 7892509 | 639 | 10.4072 | 0.394182 | 8.99156 | 11.4456 |
| 7892510 | 639 | 3.88877 | 0.43054 | 2.73076 | 5.30488 |
| 7892511 | 639 | 4.06926 | 0.557836 | 2.52622 | 6.09713 |
| 7892512 | 639 | 8.45103 | 0.357452 | 7.37058 | 9.51267 |
| 7892513 | 639 | 3.53321 | 0.44697 | 2.44964 | 5.02519 |
| 7892514 | 639 | 11.5784 | 0.27244 | 8.70177 | 12.4069 |
| 7892515 | 639 | 10.419 | 0.299021 | 9.34702 | 11.3897 |
| 7892516 | 639 | 4.1141 | 0.643787 | 2.71287 | 6.08988 |
| 7892517 | 639 | 6.85266 | 0.393969 | 5.07797 | 8.08403 |
| 7892518 | 639 | 2.82263 | 0.262232 | 2.09582 | 3.78294 |
| 7892519 | 639 | 5.69802 | 0.348485 | 4.74183 | 7.40591 |
| 7892520 | 639 | 10.1614 | 0.445148 | 8.80927 | 11.4097 |
| 7892521 | 639 | 7.41196 | 0.35696 | 5.78536 | 8.48554 |
| 7892522 | 639 | 7.08717 | 0.822025 | 4.7456 | 9.31038 |
| 7892524 | 639 | 7.28181 | 0.441077 | 5.12952 | 8.92754 |
| 7892525 | 639 | 7.99042 | 0.303234 | 5.81164 | 9.05767 |
| 7892526 | 639 | 5.41769 | 0.538206 | 3.45652 | 7.16302 |
| 7892527 | 639 | 8.9549 | 0.385137 | 7.83366 | 10.3286 |
| 7892528 | 639 | 2.31037 | 0.180476 | 1.84258 | 3.12632 |
| 7892529 | 639 | 6.57649 | 0.418339 | 5.20638 | 8.03575 |
| 7892530 | 639 | 8.621 | 0.422256 | 5.54413 | 9.87101 |
| 7892531 | 639 | 7.24707 | 0.455116 | 5.56976 | 8.50289 |
| 7892532 | 639 | 4.19531 | 0.337564 | 2.94188 | 5.29129 |
| 7892533 | 639 | 7.8893 | 0.541023 | 6.09044 | 9.52944 |
| 7892534 | 639 | 5.74712 | 0.39652 | 4.57443 | 7.19317 |
| 7892535 | 639 | 7.27993 | 0.462042 | 5.59327 | 8.52376 |
| 7892536 | 639 | 10.7772 | 0.316909 | 9.32288 | 11.5981 |
| 7892537 | 639 | 3.7273 | 0.393189 | 2.51232 | 5.28442 |
| 7892538 | 639 | 5.78049 | 0.604378 | 2.77823 | 8.05348 |
| 7892539 | 639 | 4.181 | 0.559973 | 2.75009 | 5.89996 |
| 7892540 | 639 | 5.80088 | 0.492285 | 4.1028 | 7.03834 |
| 7892541 | 639 | 11.415 | 0.190682 | 10.7528 | 11.9322 |
| 7892542 | 639 | 10.2086 | 0.365658 | 8.95664 | 11.2151 |
| 7892543 | 639 | 6.43454 | 0.356181 | 5.24116 | 7.5222 |
| 7892544 | 639 | 5.77101 | 0.362278 | 4.20102 | 6.8469 |
| 7892545 | 639 | 6.45139 | 0.301518 | 5.24041 | 7.52571 |
| 7892547 | 639 | 7.02513 | 0.468877 | 5.50964 | 8.52218 |
| 7892548 | 639 | 7.84029 | 0.259498 | 6.90957 | 8.67574 |
| 7892549 | 639 | 6.07373 | 0.635557 | 4.36866 | 7.9745 |
| 7892550 | 639 | 6.45868 | 0.32018 | 5.34307 | 7.46096 |
| 7892551 | 639 | 12.127 | 0.146761 | 11.6463 | 12.4978 |
| 7892552 | 639 | 4.93076 | 0.471101 | 3.22915 | 6.46711 |
| 7892553 | 639 | 3.2631 | 0.464044 | 2.32076 | 4.75718 |
| 7892554 | 639 | 4.60276 | 0.523733 | 3.12713 | 6.20755 |
| 7892555 | 639 | 7.6672 | 0.486404 | 5.91113 | 8.92483 |
| 7892556 | 639 | 12.2729 | 0.272078 | 11.5403 | 12.8687 |
| 7892557 | 639 | 2.68454 | 0.338616 | 1.9936 | 3.70869 |
| 7892558 | 639 | 3.89748 | 0.403217 | 2.76389 | 5.55936 |
| 7892559 | 639 | 6.76639 | 0.350961 | 5.28124 | 7.74064 |
| 7892560 | 639 | 5.6622 | 0.459563 | 3.96768 | 7.34475 |
| 7892561 | 639 | 10.9261 | 0.23729 | 9.81427 | 11.5967 |
| 7892562 | 639 | 7.3873 | 0.28856 | 6.38196 | 8.27001 |

(32,581 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| lung_cancer | 1 | Yes | 487 | 76.21 |
| lung_cancer | 2 | No | 152 | 23.79 |
| scan_date | 1 | 2013-11-27 00:00:00 | 109 | 17.06 |
| scan_date | 2 | 2013-12-10 00:00:00 | 70 | 10.95 |
| scan_date | 3 | 2011-08-19 00:00:00 | 57 | 8.92 |
| scan_date | 4 | 2013-01-16 00:00:00 | 51 | 7.98 |
| scan_date | 5 | 2013-11-20 00:00:00 | 50 | 7.82 |
| sex | 1 | Male | 408 | 63.85 |
| sex | 2 | Female | 231 | 36.15 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
