---
report_format: data-foundry-report-v2
unique_name: tcga_pancancer_tumor_type
container_format: 2
checksum: v2:1c0750adabd8370e86e2a1c559c1bd46bc3bc6a5cda3dbdd84394248fc3ce0e8
build: null
build_stale: false
data:
  n_rows: 9724
  n_features: 58383
  dtypes:
    category: 1
    float64: 58383
  n_test_dataset_rows: null
task:
  target: cancer_type
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: iid
  stratify_on: cancer_type
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'IID over patients, stratified on the cancer type, one row per patient,
    on the forced random leaf L-PLACE.random (curator''s decision, 2026-12-02, Andrej):
    the use case types tumours from hospitals and laboratories the data does not hold,
    which the sites and sequencing centres cannot stand for (group basis). Each of
    the 695 tissue source sites sent tumours of one type only, and the site shows
    in the profile (two sites of one type told apart at ROC AUC 0.54 to 0.96, median
    0.73, over 20 types). Holding out whole sites (the leukaemia''s single site split
    by patient) raises a linear model''s log loss (PCA on 2,000 genes, 3 folds) from
    0.144 to 0.195 and from 0.137 to 0.233 (two seeds). The sequencing plates are
    a second such batch: 145 of the 247 plates hold one type (49% of the rows), and
    two plates of one type from one site are told apart at a median ROC AUC of 0.77.
    The scores are optimistic for a lab whose samples come from hospitals not in the
    training data. A split by site is not shipped: one site holds the whole leukaemia
    class and 71 of the 78 adrenocortical carcinomas, so a fold would train on none
    or 7 of them.'
  n_train:
    min: 6482
    max: 6483
  n_test:
    min: 3241
    max: 3242
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted: {}
decisions:
- 'Rows: primary tumours, the source''s quality flags out, one profile per patient'
- The flagged primary-tumour files by cancer type
- Five cancer types were sequenced away from UNC
- Genes constant over the shipped rows are dropped
---

# tcga_pancancer_tumor_type

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `cancer_type`, scored with `log_loss` on IID splits. 9,724 rows and 58,383 features. Source: GOV Website (2018).

Not built yet. The current definition gives checksum `v2:1c0750adabd8370e86e2a1c559c1bd46bc3bc6a5cda3dbdd84394248fc3ce0e8`.

## In brief

**Question.** Which of 32 cancer types is a tumour, judged from the gene expression of a tumour sample?

**Use case.** A pathologist or oncologist facing a cancer of unknown primary has the biopsy RNA-sequenced and uses the profile to name the most likely cancer type, which sets a site-specific treatment; the source names such cancers as a potential clinical use of its classification (Hoadley et al. 2018, Discussion).

**One row.** The primary tumour of one patient of The Cancer Genome Atlas: 9,724 adult patients of 33 cancer types, collected through 695 hospital sites, one RNA-seq profile each (period not stated in the files).

**Predicted.** The TCGA project the tumour was enrolled in: its cancer type as the contributing hospital's pathology diagnosed it (colon and rectum as one colorectal class), a mix of organ and histology, from 1,084 breast carcinomas down to 34 bile-duct cancers.

**Known at prediction time.** The expression of 58,383 genes in the tumour sample (TPM from RNA sequencing), nothing clinical.

**What the test data stands for.** Random patients, although the use case meets tumours from hospitals and laboratories the data does not hold: each hospital sent one cancer type and four types were sequenced at a centre of their own, so whole sites or centres cannot be held out and the scores are optimistic for a lab whose samples come from elsewhere.

**Our changes to the source.** We read the GDC's per-sample files instead of the published pan-cancer matrix, which was batch-corrected over all samples, drop the samples the source's quality review flagged and keep one profile per patient.

> **Use case fit: approximate (a stand-in with a known gap).** Untreated, pathology-confirmed primaries of high tumour content stand in for metastases of unknown origin: classifiers trained on TCGA primaries reach about 97% top-1 accuracy on them and 73-87% in clinical series. The classes are TCGA projects, some split by histology; each site sent one type and five types were sequenced away from UNC, batch marks a new lab's sample lacks.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/tcga_pancancer_tumor_type.md`](../../../../curation/records/tcga_pancancer_tumor_type.md)
- The original source: <https://gdc.cancer.gov/about-data/publications/pancanatlas>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/tcga_pancancer_tumor_type/`. To get them:

```text
The open-access STAR-Counts files of the GDC (Data Release 46.0, 2026-08-10; listed on 2026-11-08) and the
PanCanAtlas sample quality annotations (GDC PanCanAtlas publication page).

mkdir -p local-data-warehouse/tcga_pancancer_tumor_type && cd local-data-warehouse/tcga_pancancer_tumor_type
# 1. The listing of the 11,505 open STAR-Counts files of the 33 TCGA projects, the API's `data.hits` of every
#    page (size 1000, from 0 to 11000) concatenated into one JSON list:
curl -X POST https://api.gdc.cancer.gov/files -H "Content-Type: application/json" -d '{"filters": {"op": "and", "content": [{"op": "in", "content": {"field": "cases.project.program.name", "value": ["TCGA"]}}, {"op": "in", "content": {"field": "data_type", "value": ["Gene Expression Quantification"]}}, {"op": "in", "content": {"field": "analysis.workflow_type", "value": ["STAR - Counts"]}}, {"op": "in", "content": {"field": "access", "value": ["open"]}}]}, "fields": "file_id,file_name,file_size,md5sum,cases.submitter_id,cases.case_id,cases.project.project_id,cases.samples.submitter_id,cases.samples.sample_type,cases.samples.portions.analytes.aliquots.submitter_id", "format": "JSON", "size": 1000, "from": 0, "sort": "file_id:asc"}'
#    -> gdc_files_star_counts_tcga.json
# 2. The 10,308 primary-tumour files (sample type "Primary Tumor" or "Primary Blood Derived Cancer -
#    Peripheral Blood"; 43.7 GB), from a gdc-client manifest of their id, file name, md5 and size:
gdc-client download -m gdc_manifest_primary.txt -d star_counts
# 3. The PanCanAtlas sample quality annotations (md5 05ddd2270fb1fb24fbdc2fe9bf7384e5):
wget -O merged_sample_quality_annotations.tsv https://api.gdc.cancer.gov/data/1a7d7be8-675d-4e60-a105-19d4121bdebf
```

On first use, `_prepare_raw_files` writes `tpm_primary.parquet`, `genes.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/tcga_pancancer_tumor_type   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/tcga_pancancer_tumor_type   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://gdc.cancer.gov/about-data/publications/pancanatlas |
| year | 2018 |
| domain | medical & healthcare |
| license | NCI Genomic Data Commons open-access tier (no login): under the NIH Genomic Data Sharing policy, users do not try to identify participants and acknowledge the GDC and the dataset in publications |
| data_tags | IID, Timeless, ForcedIIDFromGrouped |
| reference | hoadley2018cell |
| rows x columns | 9,724 x 58,384 |
| task.target | cancer_type |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | iid |
| task.stratify_on | cancer_type |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | Hoadley et al. (2018, Cell) cluster the tumours (consensus clustering of each platform, iCluster across platforms) and train no classifier of the cancer type, so the source scores no type prediction; the GDC and PanCanAtlas pages define no task. log_loss is the multiclass fallback. |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime</summary>

- categorical (1): `cancer_type`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{hoadley2018cell,
  title={Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer},
  author={Hoadley, Katherine A and Yau, Christina and Hinoue, Toshinori and Wolf, Denise M and Lazar, Alexander J and Drill, Esther and Shen, Ronglai and Taylor, Alison M and Cherniack, Andrew D and Thorsson, V{\'e}steinn and others},
  journal={Cell},
  volume={173},
  number={2},
  pages={291--304.e6},
  year={2018},
  doi={10.1016/j.cell.2018.03.022}
}
```

</details>

## Sample rows

The first 5 of 9,724 rows of the final frame (random rows: the frame is shuffled); 12 of 58,384 columns, the target first. Cells are cut at 40 characters.

| cancer_type | TSPAN6_ENSG00000000003 | TNMD_ENSG00000000005 | DPM1_ENSG00000000419 | SCYL3_ENSG00000000457 | C1orf112_ENSG00000000460 | FGR_ENSG00000000938 | CFH_ENSG00000000971 | FUCA2_ENSG00000001036 | GCLC_ENSG00000001084 | NFYA_ENSG00000001167 | STPG1_ENSG00000001460 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Uveal Melanoma | 22.1963 | 0 | 24.4993 | 2.8509 | 0.998 | 0.6626 | 4.5207 | 83.6354 | 6.2537 | 16.1927 | 9.0938 |
| Thyroid Carcinoma | 71.9284 | 0 | 93.3146 | 9.6317 | 3.1872 | 23.6072 | 36.0618 | 59.2457 | 12.9293 | 39.4678 | 7.2353 |
| Mesothelioma | 14.3659 | 0.0453 | 43.6784 | 1.5455 | 0.6836 | 4.7873 | 39.1192 | 46.5147 | 3.54 | 7.8297 | 3.8125 |
| Bladder Urothelial Carcinoma | 101.225 | 0 | 105.094 | 13.8695 | 3.8699 | 19.7847 | 105.772 | 57.1015 | 28.2579 | 41.3298 | 5.2839 |
| Head and Neck Squamous Cell Carcinoma | 16.899 | 0 | 107.837 | 5.2139 | 7.8365 | 1.2022 | 3.7907 | 34.7701 | 9.4922 | 13.7269 | 10.8408 |

## Curation notes

We start with the GDC's open-access STAR-Counts gene expression files of the 33 TCGA projects (one file per RNA aliquot, GENCODE v36, Data Release 46.0), with the PanCanAtlas sample quality annotations (`merged_sample_quality_annotations.tsv`).

- Prediction point: a tumour sample has been RNA-sequenced, and the model names its cancer type from the expression profile alone; no clinical field (sex, age, site of the biopsy) enters. The source names cancers of unknown primary as the clinical use of its classification (Hoadley et al. 2018, Discussion).
- Source: the data are the GDC's per-sample STAR-Counts files of Data Release 46.0 (`tpm_unstranded`, GENCODE v36); the task, the 33 TCGA cancer types of one primary tumour each, is that of Hoadley et al. (2018, Cell). The PanCanAtlas published the 33-type collection as one resource (Hoadley et al. 2018), hence the year; its RNA matrix (`EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv`) was batch-corrected with EB++ over all samples, sequencing centres and platforms included (STAR Methods, "RNA Data Batch Correction"), a transductive transform. We read the GDC's per-sample re-quantification instead: STAR alignment and counts of every aliquot on its own, released by the GDC in 2022.
- Rows: the GDC files of a primary tumour, TCGA sample type 01 (solid) or 03 (the leukaemia's blood): 10,308 files of 10,122 patients. Normals, metastases (most melanomas: SKCM keeps 103 primaries), recurrences and second primaries are not the task's sample, so the GDC's sample type filters the files (`PRIMARY_SAMPLE_TYPES`). This filter is why the melanoma class is small: most TCGA melanomas are metastases. The rows are a selection against the use case (`Selection Bias` on the record): untreated primaries of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis whose origin no one could find; the 394 metastatic files the filter drops are 368 melanomas and 26 others.
- Dropped, by the source's own quality flags in the PanCanAtlas annotations (decision table): 183 files marked `Do_not_use` (a prior malignancy or its treatment, a sample outside the study protocol such as pancreatic neuroendocrine tumours in PAAD, failed expression QC) and 221 more that the TCGA working groups' pathology review excluded (`AWG_excluded_because_of_pathology`: 73 prostate samples with degraded RNA, 39 lung tumours without a clear adenocarcinoma or squamous histology, sarcomas of another type, tumours that did not arise in the organ). Their label or their RNA is in doubt by the source's own review; 398 patients leave.
- One row per patient: 145 patients have two or three primary files (another vial, portion or sequencing run of the same tumour); copies of one tumour across the split would leak (LEAK-17), and the use case is one profile per tumour. We keep the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R, the newest plate (`one_file_per_patient`). 9,724 rows.
- Features: the TPM of every GENCODE v36 gene in the file (`tpm_unstranded`, which sums to one million in every file: a per-sample scale, LEAK-30 does not apply), named `<gene name>_<Ensembl id>`, as published, not logged or filtered (a log or a cut of near-zero genes is the model's choice, and the raw TPM loses nothing); STAR's four alignment counters are no genes. We drop the 2,277 genes that are zero in every shipped tumour (the 44 Y-chromosome copies of the pseudo-autosomal genes among them); no gene copies another, so 58,383 genes ship, 44% of the cells zero. Width is no reason to cut further (CLEAN-22).
- Target: the TCGA project as the GDC names it, with colon (COAD) and rectum (READ) adenocarcinomas merged into one colorectal class (`CANCER_TYPES`): 32 classes, from 1,084 breast carcinomas down to 34 cholangiocarcinomas (48 lymphomas, 57 carcinosarcomas, 65 chromophobe kidney tumours). Colon and rectum are one class because the two are told apart mostly by the hospital site, not the tumour (pair ROC AUC 0.78 with random patients, 0.58 with sites held out; 6% of the rows carried 23 to 30% of a linear model's log loss), TCGA studied them as one colorectal cancer and the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal. The project is the cancer type the contributing hospital's pathology diagnosed at enrolment, so it mixes organ and histology: three kidney types, two lung types, two gliomas, oesophageal adenocarcinomas with squamous carcinomas.
- Potential leak, kept on purpose: the sequencing route differs by class (decision table). UNC sequenced 28 types with poly-A libraries; BCGSC sequenced the oesophageal (173), stomach (388) and ovarian (411 of 416) tumours and the leukaemia (151); the 284 glioblastomas come from the Broad Institute (155), one other centre (1) and a 2024 total-RNA re-sequencing at UNC (128, Ribo-Zero libraries on a NovaSeq, GDC read-group metadata). The source removed these centre and platform effects with EB++ over all samples (STAR Methods), which we do not use (LEAK-30), and no per-sample correction exists. The route shows: within the glioblastomas a linear model tells the two routes apart at ROC AUC 0.999, and trained on total-RNA glioblastomas only it called 6% of the Broad glioblastomas glioblastoma rather than lower-grade glioma (98% the other way round, 99% with both routes in training). As shipped both glioblastoma routes are in training, and none of the 7 total-RNA tumours of other types (5 ovarian, 2 lung) was called glioblastoma (probability at most 0.024). The route lives in the gene types a poly-A library captures badly: the small non-polyadenylated RNAs alone (snRNA, snoRNA, miRNA, rRNA and the like) tell the two glioblastoma routes apart at ROC AUC 0.994, the replication histones alone at 0.998. For the four BCGSC types no such test exists, since no other type went through BCGSC: how much of their separation from their neighbours (stomach from colorectal, oesophageal from head-and-neck and lung squamous, ovarian from endometrial) is route stays unmeasured. Revisit if the GDC releases the same tumours from one centre.
- Tissue source site and plate: kept IID with the cost in the splits comment; the sites hold one type each, so a site's handling is a weak second label within the training data. The sequencing plates do the same: 145 of the 247 plates hold one type (4,795 rows, 49%), the adrenocortical, bile-duct, carcinosarcoma and uveal melanoma tumours each sit on one plate, and two plates of one type from one site are told apart at a median ROC AUC of 0.77 (the leukaemia's 0.996).
- Metric: the multiclass fallback `log_loss`. Macro ROC AUC saturates (0.998 to 0.999 for a linear model), log loss still spreads model families; for a pathologist, top-1 and top-3 accuracy are the readings the tissue-of-origin field reports, and both follow from the predicted probabilities.
- Note: `treehouse_pediatric_tumor_type` re-quantifies 9,806 TCGA datasets of the same tumours (TOIL/RSEM); only its paediatric cut ships, which shares 366 TCGA tumours with this task under other labels (record assessment of 2026-11-08), so the two are distinct tasks. The TCGA records with other targets on the same tumours (`tcga_lung_histology`, `tcga_kidney_cancers`, `tcga_coad_molecular_subtype`, `sarcoma`) are distinct tasks too.
- Time basis: Timeless: the cancer type of a profiled primary tumour does not change once its pathology is read; the profiles were measured on banked specimens, so when a tumour was resected plays no role, and one profile per patient ships. It cannot test tumours from hospitals not in the data or profiles sequenced in another laboratory.
- Group basis: ForcedIIDFromGrouped (Andrej, 2026-12-02): the use case is a cancer of unknown primary from any hospital, sequenced in a clinical laboratory, so it holds out the tissue source site (the hospital that sent the tumour, aliquot barcode characters 6-7) and the sequencing centre. Neither can be held out with every class present: each of the 695 sites sent one cancer type, one site sent the whole leukaemia class and 71 of the 78 adrenocortical carcinomas, and the oesophageal, stomach, ovarian and leukaemia classes were sequenced only at BCGSC, the other types (glioblastoma aside) only at UNC; the site and centre are no features. Overlap left: a test tumour's sequencing centre is always in training, and so is its site for all but 2.5% of the test tumours (246 of 9,724 over three random folds; 159 of the 695 sites sent one patient). Holding out whole sites instead raises a linear model's log loss from 0.20 to 0.24 (splits comment).

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `cancer_type`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 9,724 rows (SPLIT-33).

IID over patients, stratified on the cancer type, one row per patient, on the forced random leaf L-PLACE.random (curator's decision, 2026-12-02, Andrej): the use case types tumours from hospitals and laboratories the data does not hold, which the sites and sequencing centres cannot stand for (group basis). Each of the 695 tissue source sites sent tumours of one type only, and the site shows in the profile (two sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types). Holding out whole sites (the leukaemia's single site split by patient) raises a linear model's log loss (PCA on 2,000 genes, 3 folds) from 0.144 to 0.195 and from 0.137 to 0.233 (two seeds). The sequencing plates are a second such batch: 145 of the 247 plates hold one type (49% of the rows), and two plates of one type from one site are told apart at a median ROC AUC of 0.77. The scores are optimistic for a lab whose samples come from hospitals not in the training data. A split by site is not shipped: one site holds the whole leukaemia class and 71 of the 78 adrenocortical carcinomas, so a fold would train on none or 7 of them.

3 repeat(s) x 3 fold(s) with seed 4267; train 6,482 to 6,483 rows, test 3,241 to 3,242 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 6482 | 3242 |
| 0 | 1 | 6483 | 3241 |
| 0 | 2 | 6483 | 3241 |
| 1 | 0 | 6482 | 3242 |
| 1 | 1 | 6483 | 3241 |
| 1 | 2 | 6483 | 3241 |
| 2 | 0 | 6482 | 3242 |
| 2 | 1 | 6483 | 3241 |
| 2 | 2 | 6483 | 3241 |

## Decisions

### 1. Rows: primary tumours, the source's quality flags out, one profile per patient

The task's sample is a primary tumour. The PanCanAtlas annotations mark aliquots not to use (a prior malignancy or treatment, outside the study protocol, failed expression QC) and the aliquots the TCGA working groups' pathology review excluded (another type, no tumour, degraded RNA); both leave. A patient with several files keeps one: the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R and the newest plate.

| step | files | patients |
|---|---|---|
| primary-tumour files on the GDC (sample type 01, and 03 for the leukaemia) | 10308 | 10122 |
| marked Do_not_use by the PanCanAtlas, dropped | 183 |  |
| excluded by the working groups' pathology review, dropped | 221 |  |
| after also dropping the working groups' pathology exclusions | 9904 | 9724 |
| one file per patient (shipped rows) | 9724 | 9724 |

### 2. The flagged primary-tumour files by cancer type

Most pathology exclusions are prostate samples with degraded RNA and lung tumours without a clear adenocarcinoma or squamous histology.

| cancer type | PanCanAtlas Do_not_use | excluded by the working group's pathology review | kept (before one per patient) |
|---|---|---|---|
| Adrenocortical Carcinoma | 1 | 0 | 78 |
| Bladder Urothelial Carcinoma | 4 | 7 | 401 |
| Breast Invasive Carcinoma | 12 | 0 | 1099 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 3 | 1 | 300 |
| Cholangiocarcinoma | 0 | 1 | 34 |
| Colon Adenocarcinoma | 17 | 0 | 464 |
| Esophageal Carcinoma | 2 | 9 | 173 |
| Head and Neck Squamous Cell Carcinoma | 6 | 0 | 514 |
| Kidney Chromophobe | 1 | 0 | 65 |
| Kidney Renal Clear Cell Carcinoma | 18 | 0 | 523 |
| Kidney Renal Papillary Cell Carcinoma | 5 | 6 | 279 |
| Brain Lower Grade Glioma | 2 | 0 | 514 |
| Liver Hepatocellular Carcinoma | 3 | 6 | 362 |
| Lung Adenocarcinoma | 5 | 53 | 482 |
| Lung Squamous Cell Carcinoma | 15 | 0 | 496 |
| Mesothelioma | 0 | 4 | 83 |
| Ovarian Serous Cystadenocarcinoma | 10 | 0 | 416 |
| Pancreatic Adenocarcinoma | 22 | 5 | 151 |
| Pheochromocytoma and Paraganglioma | 1 | 0 | 178 |
| Prostate Adenocarcinoma | 4 | 88 | 409 |
| Rectum Adenocarcinoma | 10 | 0 | 156 |
| Sarcoma | 5 | 31 | 223 |
| Stomach Adenocarcinoma | 14 | 10 | 388 |
| Testicular Germ Cell Tumors | 1 | 0 | 149 |
| Thyroid Carcinoma | 5 | 0 | 500 |
| Uterine Corpus Endometrial Carcinoma | 17 | 0 | 536 |

### 3. Five cancer types were sequenced away from UNC

UNC sequenced 28 of the 33 types. BCGSC sequenced the oesophageal, stomach and ovarian tumours and the leukaemia; the Broad Institute and a 2024 total-RNA re-sequencing at UNC hold the glioblastomas. A model can learn such a route instead of the tumour (curation notes).

| cancer type | BCGSC | Broad Institute | UNC | UNC, 2024 total-RNA re-sequencing | other |
|---|---|---|---|---|---|
| Acute Myeloid Leukemia | 151 | 0 | 0 | 0 | 0 |
| Esophageal Carcinoma | 173 | 0 | 0 | 0 | 0 |
| Glioblastoma Multiforme | 0 | 155 | 0 | 128 | 1 |
| Lung Adenocarcinoma | 0 | 0 | 461 | 1 | 0 |
| Lung Squamous Cell Carcinoma | 0 | 0 | 486 | 1 | 0 |
| Ovarian Serous Cystadenocarcinoma | 411 | 0 | 0 | 5 | 0 |
| Stomach Adenocarcinoma | 388 | 0 | 0 | 0 | 0 |

### 4. Genes constant over the shipped rows are dropped

A gene with zero TPM in every shipped tumour carries nothing; no gene copies another exactly.

| step | columns |
|---|---|
| genes in a GENCODE v36 file | 60660 |
| constant over the shipped rows or a copy, dropped | 2277 |
| features kept | 58383 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 567,726,016 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 567,726,016 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (58,384 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cancer_type | category | 0 | 0 | 32 | Breast Invasive Carcinoma, Colorectal Adenocarcinoma, Uterine Corpus Endometria… |
| TSPAN6_ENSG00000000003 | float64 | 0 | 0 | 9681 | 0.0, 0.0264, 45.6298, 53.0255, 13.3915, 45.9302, 4.255, 36.5381, 35.297, 57.4986 |
| TNMD_ENSG00000000005 | float64 | 0 | 0 | 4817 | 0.0, 0.0406, 0.0336, 0.0421, 0.0434, 0.0489, 0.0413, 0.0342, 0.0405, 0.039 |
| DPM1_ENSG00000000419 | float64 | 0 | 0 | 9682 | 92.2222, 93.0225, 86.0747, 87.3807, 120.0475, 91.0053, 96.0336, 65.1995, 84.573… |
| SCYL3_ENSG00000000457 | float64 | 0 | 0 | 9335 | 3.767, 5.5924, 8.6113, 3.7424, 6.7818, 7.7835, 7.4871, 7.9564, 4.8063, 3.2696 |
| C1orf112_ENSG00000000460 | float64 | 0 | 0 | 9259 | 4.5328, 1.8677, 0.8543, 2.5497, 1.8972, 2.1325, 1.8638, 6.2058, 1.7392, 1.953 |
| FGR_ENSG00000000938 | float64 | 0 | 0 | 9512 | 6.4739, 6.4701, 3.8489, 3.8985, 4.0015, 7.8866, 5.6869, 6.5596, 6.4595, 8.662 |
| CFH_ENSG00000000971 | float64 | 0 | 0 | 9629 | 9.9532, 18.6315, 8.7694, 1.9334, 12.8298, 12.2279, 22.4572, 7.1523, 18.9518, 8.… |
| FUCA2_ENSG00000001036 | float64 | 0 | 0 | 9668 | 38.4787, 57.8408, 12.0027, 32.0844, 38.9761, 18.1408, 59.6242, 44.0448, 50.1806… |
| GCLC_ENSG00000001084 | float64 | 0 | 0 | 9593 | 15.3732, 8.7193, 12.4547, 3.6644, 15.7175, 17.9618, 6.7702, 15.6736, 19.3785, 1… |
| NFYA_ENSG00000001167 | float64 | 0 | 0 | 9642 | 36.1489, 26.434, 21.7041, 24.1396, 14.4749, 26.1305, 24.0539, 47.3532, 22.2446,… |
| STPG1_ENSG00000001460 | float64 | 0 | 0 | 9163 | 3.8892, 4.5875, 5.3779, 3.5557, 4.5605, 0.3705, 4.7331, 2.2678, 2.8727, 3.6324 |
| NIPAL3_ENSG00000001461 | float64 | 0 | 0 | 9596 | 9.5985, 6.5182, 13.5861, 6.1276, 7.7286, 4.6245, 8.7979, 16.6779, 15.1367, 11.6… |
| LAS1L_ENSG00000001497 | float64 | 0 | 0 | 9486 | 12.3866, 14.756, 8.6149, 7.9381, 14.0708, 7.2767, 15.2551, 9.5115, 6.6579, 15.6… |
| ENPP4_ENSG00000001561 | float64 | 0 | 0 | 9605 | 17.7759, 10.1912, 0.194, 1.1069, 3.4092, 3.2568, 54.6206, 8.1864, 2.9295, 45.98… |
| SEMA3F_ENSG00000001617 | float64 | 0 | 0 | 9685 | 20.0311, 1.8841, 1.7876, 66.9301, 28.2531, 45.3062, 26.7923, 30.5415, 32.1725, … |
| CFTR_ENSG00000001626 | float64 | 0 | 0 | 6707 | 0.0, 0.0069, 0.0064, 0.0137, 0.007, 0.0055, 0.0063, 0.0154, 0.0073, 0.0051 |
| ANKIB1_ENSG00000001629 | float64 | 0 | 0 | 9637 | 22.2167, 9.5127, 5.1794, 27.3424, 9.4328, 25.5327, 6.6287, 25.933, 23.4565, 20.… |
| CYP51A1_ENSG00000001630 | float64 | 0 | 0 | 8815 | 0.0, 2.4339, 0.7064, 1.513, 0.2285, 1.2002, 0.8485, 1.5764, 0.0165, 1.5201 |
| KRIT1_ENSG00000001631 | float64 | 0 | 0 | 8871 | 2.4782, 3.3619, 2.2117, 1.9675, 3.114, 3.0365, 3.7096, 3.0674, 2.9544, 2.87 |
| RAD52_ENSG00000002016 | float64 | 0 | 0 | 9370 | 7.6248, 7.3251, 5.9961, 3.6481, 7.1653, 5.4136, 6.9599, 3.6402, 5.7152, 5.8712 |
| MYH16_ENSG00000002079 | float64 | 0 | 0 | 3977 | 0.0, 0.0396, 0.0447, 0.0403, 0.0796, 0.0746, 0.0217, 0.012, 0.042, 0.054 |
| BAD_ENSG00000002330 | float64 | 0 | 0 | 9608 | 12.198, 37.1821, 14.0938, 30.8037, 19.8621, 25.0429, 17.6585, 18.0921, 21.7335,… |
| LAP3_ENSG00000002549 | float64 | 0 | 0 | 9691 | 82.0055, 63.1277, 78.9952, 21.4454, 34.7203, 106.2517, 80.8884, 102.5134, 94.72… |
| CD99_ENSG00000002586 | float64 | 0 | 0 | 9710 | 93.1644, 33.6514, 48.1958, 88.2327, 147.1786, 122.6729, 179.1019, 104.3939, 46.… |
| HS3ST1_ENSG00000002587 | float64 | 0 | 0 | 9330 | 0.0, 0.2286, 1.2346, 4.4902, 0.9772, 4.3183, 1.7415, 0.4401, 2.7107, 1.6185 |
| AOC1_ENSG00000002726 | float64 | 0 | 0 | 8640 | 0.0, 0.0336, 0.0764, 0.0367, 0.2578, 0.0789, 0.0581, 0.0585, 0.0148, 0.0185 |
| WNT16_ENSG00000002745 | float64 | 0 | 0 | 4842 | 0.0, 0.0213, 0.0167, 0.019, 0.0208, 0.0392, 0.0559, 0.0412, 0.0453, 0.0338 |
| HECW1_ENSG00000002746 | float64 | 0 | 0 | 5447 | 0.0, 0.0049, 0.0086, 0.0167, 0.1119, 0.0044, 0.0224, 0.0299, 0.0148, 0.0145 |
| MAD1L1_ENSG00000002822 | float64 | 0 | 0 | 4827 | 0.0, 0.1005, 0.0644, 0.1801, 0.137, 0.0929, 0.0961, 0.0469, 0.0834, 0.1126 |
| LASP1_ENSG00000002834 | float64 | 0 | 0 | 9693 | 24.2243, 83.3976, 107.3216, 111.484, 65.8939, 52.385, 64.0699, 120.0933, 142.24… |
| SNX11_ENSG00000002919 | float64 | 0 | 0 | 9569 | 22.4636, 27.3557, 22.6716, 29.2232, 24.6738, 15.1785, 17.222, 19.7894, 17.5772,… |
| TMEM176A_ENSG00000002933 | float64 | 0 | 0 | 9682 | 5.1809, 38.618, 9.0688, 4.2789, 3.77, 69.8703, 7.4537, 9.3449, 3.4972, 7.5506 |
| M6PR_ENSG00000003056 | float64 | 0 | 0 | 9687 | 68.6041, 32.3216, 65.1144, 56.0534, 42.6437, 37.4295, 63.0148, 45.399, 67.7853,… |
| KLHL13_ENSG00000003096 | float64 | 0 | 0 | 9163 | 0.0, 0.2844, 0.2935, 0.244, 0.1827, 0.158, 0.3624, 0.4606, 0.2442, 0.2463 |
| CYP26B1_ENSG00000003137 | float64 | 0 | 0 | 9073 | 0.0, 1.3161, 0.0182, 1.7942, 0.9794, 1.2116, 0.7893, 1.1198, 0.5968, 0.8629 |
| ICA1_ENSG00000003147 | float64 | 0 | 0 | 9594 | 23.3557, 3.0672, 30.5936, 4.9025, 26.6948, 12.9017, 6.8831, 0.9874, 15.7052, 17… |
| DBNDD1_ENSG00000003249 | float64 | 0 | 0 | 9641 | 12.0421, 13.46, 26.0978, 12.2837, 4.9212, 6.2545, 22.8391, 5.7526, 11.6734, 11.… |
| ALS2_ENSG00000003393 | float64 | 0 | 0 | 9428 | 6.7677, 7.4072, 8.0396, 8.8739, 7.5793, 8.6804, 4.4335, 6.5875, 5.0872, 8.8068 |
| CASP10_ENSG00000003400 | float64 | 0 | 0 | 9477 | 2.9504, 2.0299, 4.1268, 3.8071, 1.4952, 17.0449, 1.4175, 1.8183, 4.7763, 20.6824 |
| CFLAR_ENSG00000003402 | float64 | 0 | 0 | 9530 | 12.6494, 9.2709, 7.6329, 6.3254, 15.3527, 6.4546, 15.7309, 14.762, 12.9175, 10.… |
| TFPI_ENSG00000003436 | float64 | 0 | 0 | 9416 | 0.7985, 1.4057, 0.5347, 1.0633, 1.7317, 0.6016, 2.0687, 2.3251, 2.8674, 1.337 |
| NDUFAF7_ENSG00000003509 | float64 | 0 | 0 | 9362 | 12.5394, 9.295, 7.502, 7.1972, 10.2148, 13.4558, 8.4171, 11.0221, 9.8002, 10.59… |
| RBM5_ENSG00000003756 | float64 | 0 | 0 | 9590 | 15.2953, 18.1181, 13.8538, 17.9213, 14.1902, 17.1896, 19.7563, 12.1146, 16.4401… |
| MTMR7_ENSG00000003987 | float64 | 0 | 0 | 7499 | 0.0, 0.3979, 0.4079, 0.2608, 0.2909, 0.3954, 0.5539, 0.3003, 0.1129, 0.3063 |
| SLC7A2_ENSG00000003989 | float64 | 0 | 0 | 9494 | 0.0, 0.4436, 0.3577, 0.2182, 1.6866, 2.7215, 0.3823, 0.4168, 0.3416, 0.2476 |
| ARF5_ENSG00000004059 | float64 | 0 | 0 | 9708 | 156.4837, 187.2233, 135.9858, 91.7967, 105.9563, 178.5987, 102.3338, 182.2768, … |
| SARM1_ENSG00000004139 | float64 | 0 | 0 | 8774 | 1.7517, 0.7547, 0.4652, 3.0077, 0.9974, 0.9679, 0.8467, 1.0618, 1.2089, 0.7185 |
| POLDIP2_ENSG00000004142 | float64 | 0 | 0 | 9694 | 158.0822, 133.1069, 111.34, 94.9306, 199.1549, 148.823, 201.1788, 142.9117, 78.… |
| PLXND1_ENSG00000004399 | float64 | 0 | 0 | 9668 | 15.3178, 12.9037, 33.5312, 14.7639, 65.0219, 35.6087, 8.6607, 23.4062, 13.2905,… |
| AK2_ENSG00000004455 | float64 | 0 | 0 | 9634 | 35.6698, 37.6101, 39.59, 28.0438, 41.5544, 38.7708, 48.8854, 41.8635, 60.6851, … |
| CD38_ENSG00000004468 | float64 | 0 | 0 | 9161 | 0.3236, 0.0495, 0.1752, 1.5305, 0.8116, 0.3151, 0.5219, 0.1361, 0.3395, 0.2269 |
| FKBP4_ENSG00000004478 | float64 | 0 | 0 | 9704 | 70.8328, 159.3699, 40.0823, 59.0561, 34.43, 34.6766, 71.772, 151.448, 67.2819, … |
| KDM1A_ENSG00000004487 | float64 | 0 | 0 | 9677 | 42.3325, 41.9469, 80.1923, 68.3493, 76.6583, 60.2483, 36.2378, 39.7969, 73.6991… |
| RBM6_ENSG00000004534 | float64 | 0 | 0 | 9642 | 28.6864, 38.7941, 23.1639, 19.6866, 14.3752, 38.0729, 20.1487, 22.0535, 39.128,… |
| CAMKK1_ENSG00000004660 | float64 | 0 | 0 | 9413 | 2.4317, 4.5242, 2.5026, 2.7127, 5.7965, 4.7457, 0.9889, 1.4195, 3.6025, 1.9216 |
| RECQL_ENSG00000004700 | float64 | 0 | 0 | 9608 | 13.9983, 13.7992, 9.1791, 9.3289, 9.6567, 11.3515, 17.6212, 15.673, 12.5416, 12… |
| VPS50_ENSG00000004766 | float64 | 0 | 0 | 9378 | 6.6535, 5.1284, 5.1555, 6.7848, 4.6854, 5.3419, 4.6478, 7.5967, 8.333, 10.1718 |
| HSPB6_ENSG00000004776 | float64 | 0 | 0 | 9183 | 0.0, 0.8924, 0.8504, 0.1915, 0.2267, 1.9365, 0.7163, 1.3781, 0.2971, 1.8803 |
| ARHGAP33_ENSG00000004777 | float64 | 0 | 0 | 9483 | 2.6742, 6.5679, 5.7548, 1.1626, 5.1124, 2.9748, 7.5751, 5.7074, 5.6184, 1.37 |

(58,324 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (32 rows)</summary>

| cancer_type | count | pct |
|---|---|---|
| Breast Invasive Carcinoma | 1084 | 11.15 |
| Colorectal Adenocarcinoma | 597 | 6.14 |
| Uterine Corpus Endometrial Carcinoma | 528 | 5.43 |
| Kidney Renal Clear Cell Carcinoma | 515 | 5.3 |
| Head and Neck Squamous Cell Carcinoma | 514 | 5.29 |
| Brain Lower Grade Glioma | 514 | 5.29 |
| Thyroid Carcinoma | 500 | 5.14 |
| Lung Squamous Cell Carcinoma | 487 | 5.01 |
| Lung Adenocarcinoma | 462 | 4.75 |
| Ovarian Serous Cystadenocarcinoma | 416 | 4.28 |
| Prostate Adenocarcinoma | 405 | 4.16 |
| Bladder Urothelial Carcinoma | 396 | 4.07 |
| Stomach Adenocarcinoma | 388 | 3.99 |
| Liver Hepatocellular Carcinoma | 362 | 3.72 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 300 | 3.09 |
| Glioblastoma Multiforme | 284 | 2.92 |
| Kidney Renal Papillary Cell Carcinoma | 279 | 2.87 |
| Sarcoma | 223 | 2.29 |
| Pheochromocytoma and Paraganglioma | 178 | 1.83 |
| Esophageal Carcinoma | 173 | 1.78 |
| Pancreatic Adenocarcinoma | 151 | 1.55 |
| Acute Myeloid Leukemia | 151 | 1.55 |
| Testicular Germ Cell Tumors | 149 | 1.53 |
| Thymoma | 120 | 1.23 |
| Skin Cutaneous Melanoma | 103 | 1.06 |
| Mesothelioma | 83 | 0.85 |
| Uveal Melanoma | 80 | 0.82 |
| Adrenocortical Carcinoma | 78 | 0.8 |
| Kidney Chromophobe | 65 | 0.67 |
| Uterine Carcinosarcoma | 57 | 0.59 |
| Lymphoid Neoplasm Diffuse Large B-cell Lymphoma | 48 | 0.49 |
| Cholangiocarcinoma | 34 | 0.35 |

</details>

### Numeric features

<details>
<summary>Show the table (58,383 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| TSPAN6_ENSG00000000003 | 9724 | 50.2686 | 43.8289 | 0 | 769.022 |
| TNMD_ENSG00000000005 | 9724 | 3.48885 | 78.7355 | 0 | 5573.01 |
| DPM1_ENSG00000000419 | 9724 | 100.121 | 56.0126 | 1.5341 | 992.873 |
| SCYL3_ENSG00000000457 | 9724 | 7.35864 | 4.82432 | 0.1565 | 65.5865 |
| C1orf112_ENSG00000000460 | 9724 | 4.97309 | 4.30087 | 0.0166 | 85.8808 |
| FGR_ENSG00000000938 | 9724 | 13.4761 | 35.2845 | 0.0309 | 957.542 |
| CFH_ENSG00000000971 | 9724 | 44.1433 | 113.255 | 0.0293 | 2327.72 |
| FUCA2_ENSG00000001036 | 9724 | 57.3786 | 33.6128 | 1.2686 | 837.965 |
| GCLC_ENSG00000001084 | 9724 | 23.8223 | 39.6994 | 0.4816 | 862.468 |
| NFYA_ENSG00000001167 | 9724 | 31.8099 | 23.0338 | 1.5385 | 886.907 |
| STPG1_ENSG00000001460 | 9724 | 4.77083 | 3.39594 | 0.0165 | 71.4457 |
| NIPAL3_ENSG00000001461 | 9724 | 19.5505 | 20.0314 | 0.071 | 356.685 |
| LAS1L_ENSG00000001497 | 9724 | 14.4512 | 6.70906 | 0.9063 | 97.3651 |
| ENPP4_ENSG00000001561 | 9724 | 20.5133 | 20.1988 | 0 | 601.716 |
| SEMA3F_ENSG00000001617 | 9724 | 55.2243 | 57.8935 | 0.0233 | 1568.4 |
| CFTR_ENSG00000001626 | 9724 | 9.14724 | 30.6928 | 0 | 971.312 |
| ANKIB1_ENSG00000001629 | 9724 | 31.8523 | 26.7539 | 0.5141 | 894.359 |
| CYP51A1_ENSG00000001630 | 9724 | 2.77559 | 3.27062 | 0 | 86.7332 |
| KRIT1_ENSG00000001631 | 9724 | 3.73623 | 2.903 | 0.0775 | 123.734 |
| RAD52_ENSG00000002016 | 9724 | 8.37467 | 6.66774 | 0.1141 | 99.4277 |
| MYH16_ENSG00000002079 | 9724 | 0.28059 | 1.27164 | 0 | 57.0366 |
| BAD_ENSG00000002330 | 9724 | 24.1814 | 14.3236 | 0.0489 | 284.295 |
| LAP3_ENSG00000002549 | 9724 | 96.7945 | 67.6158 | 1.2358 | 901.194 |
| CD99_ENSG00000002586 | 9724 | 152.594 | 147.924 | 2.5223 | 2067.04 |
| HS3ST1_ENSG00000002587 | 9724 | 7.94366 | 13.4304 | 0 | 291.543 |
| AOC1_ENSG00000002726 | 9724 | 52.1294 | 169.101 | 0 | 7601.36 |
| WNT16_ENSG00000002745 | 9724 | 0.874766 | 6.79187 | 0 | 421.577 |
| HECW1_ENSG00000002746 | 9724 | 0.621401 | 1.88695 | 0 | 101.788 |
| MAD1L1_ENSG00000002822 | 9724 | 0.415933 | 1.21628 | 0 | 37.298 |
| LASP1_ENSG00000002834 | 9724 | 113.949 | 97.9341 | 2.3232 | 3170.83 |
| SNX11_ENSG00000002919 | 9724 | 22.2083 | 11.2641 | 1.4027 | 268.313 |
| TMEM176A_ENSG00000002933 | 9724 | 114.549 | 200.863 | 0 | 2093.11 |
| M6PR_ENSG00000003056 | 9724 | 61.6372 | 37.2472 | 0.5208 | 583.997 |
| KLHL13_ENSG00000003096 | 9724 | 6.05003 | 9.93877 | 0 | 244.549 |
| CYP26B1_ENSG00000003137 | 9724 | 6.44584 | 16.3906 | 0 | 570.556 |
| ICA1_ENSG00000003147 | 9724 | 20.9845 | 20.2858 | 0.0726 | 278.733 |
| DBNDD1_ENSG00000003249 | 9724 | 24.7753 | 25.5059 | 0.0147 | 348.64 |
| ALS2_ENSG00000003393 | 9724 | 9.66714 | 6.34263 | 0.4039 | 135.944 |
| CASP10_ENSG00000003400 | 9724 | 9.4358 | 8.56319 | 0.0634 | 113.203 |
| CFLAR_ENSG00000003402 | 9724 | 15.0337 | 9.97761 | 0.7184 | 116.852 |
| TFPI_ENSG00000003436 | 9724 | 15.9477 | 31.8781 | 0.0167 | 491.533 |
| NDUFAF7_ENSG00000003509 | 9724 | 11.5798 | 5.11537 | 0.8593 | 85.3155 |
| RBM5_ENSG00000003756 | 9724 | 21.1379 | 14.0265 | 0.5962 | 162.064 |
| MTMR7_ENSG00000003987 | 9724 | 1.47376 | 3.01916 | 0 | 137.069 |
| SLC7A2_ENSG00000003989 | 9724 | 34.7039 | 91.5039 | 0 | 1986.93 |
| ARF5_ENSG00000004059 | 9724 | 181.041 | 86.0259 | 8.5193 | 1289.33 |
| SARM1_ENSG00000004139 | 9724 | 2.20928 | 2.05951 | 0 | 39.3675 |
| POLDIP2_ENSG00000004142 | 9724 | 157.912 | 68.9845 | 11.2282 | 1460.91 |
| PLXND1_ENSG00000004399 | 9724 | 48.5266 | 43.2013 | 1.8103 | 481.552 |
| AK2_ENSG00000004455 | 9724 | 43.533 | 20.4921 | 1.8344 | 379.289 |
| CD38_ENSG00000004468 | 9724 | 10.4458 | 25.9936 | 0 | 458.512 |
| FKBP4_ENSG00000004478 | 9724 | 105.386 | 102.529 | 3.7253 | 2398.1 |
| KDM1A_ENSG00000004487 | 9724 | 65.6881 | 40.2811 | 1.7439 | 1196.3 |
| RBM6_ENSG00000004534 | 9724 | 34.1953 | 20.6233 | 1.2777 | 189.962 |
| CAMKK1_ENSG00000004660 | 9724 | 7.34913 | 8.57813 | 0.0546 | 176.012 |
| RECQL_ENSG00000004700 | 9724 | 18.7797 | 16.2982 | 0.0363 | 625.851 |
| VPS50_ENSG00000004766 | 9724 | 8.90957 | 6.0334 | 0.3008 | 197.487 |
| HSPB6_ENSG00000004776 | 9724 | 21.513 | 100.474 | 0 | 2996.29 |
| ARHGAP33_ENSG00000004777 | 9724 | 11.5319 | 15.1908 | 0.0319 | 247.454 |
| NDUFAB1_ENSG00000004779 | 9724 | 119.822 | 65.4581 | 5.8267 | 940.01 |

(58,323 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| cancer_type | 1 | Breast Invasive Carcinoma | 1084 | 11.15 |
| cancer_type | 2 | Colorectal Adenocarcinoma | 597 | 6.14 |
| cancer_type | 3 | Uterine Corpus Endometrial Carcinoma | 528 | 5.43 |
| cancer_type | 4 | Kidney Renal Clear Cell Carcinoma | 515 | 5.3 |
| cancer_type | 5 | Head and Neck Squamous Cell Carcinoma | 514 | 5.29 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
