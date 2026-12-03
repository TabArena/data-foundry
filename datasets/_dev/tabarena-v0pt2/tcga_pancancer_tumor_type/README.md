---
report_format: data-foundry-report-v2
unique_name: tcga_pancancer_tumor_type
container_format: 2
checksum: v2:7b4ef4c77016eeb2945c9c06000b699625c1fa1ede30a4d86de9aa607d9ddaca
build: null
build_stale: false
data:
  n_rows: 9724
  n_features: 58383
  dtypes:
    category: 2
    float64: 58383
  n_test_dataset_rows: null
task:
  target: cancer_type
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: cancer_type
  time_on: null
  group_on: site_group
  group_labels: per_group
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 845
    test_groups_per_fold:
      min: 281
      max: 282
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of
    the split tree (curator''s decision, 2026-12-03, Andrej): the use case types a
    cancer of unknown primary from any hospital, and the data holds 695 sites ([PLACE.several]).
    Each site sent tumours of one type only, and the site shows in the profile (two
    sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types),
    so random patients would test sites the model trained on. The leukaemia''s 151
    patients came from one site, so each is a group of their own: they are the one
    class whose test tumours share their site with training. The folds are drawn over
    the 845 groups (one label each), stratified on the type: 281 or 282 test groups
    and 2,792 to 3,636 test tumours a fold, no other test site in training, and every
    class in every training side; the adrenocortical carcinomas, 71 of 78 at one site,
    train on 3 to 7 tumours in the fold that holds that site out, and the bile-duct
    cancers on as few as 7. On the first repeat, holding out sites instead of random
    patients raises a linear model''s log loss (PCA of the 5,000 most variable genes)
    from 0.194 to 0.241 and LightGBM''s (2,000 genes) from 0.150 to 0.290. Not held
    out: the sequencing centre, since four types were sequenced only at BCGSC (curation
    notes), so the scores stay optimistic for another laboratory; and the plates,
    which span sites (89 to 100% of the test tumours share a plate with training).'
  n_train:
    min: 6088
    max: 6932
  n_test:
    min: 2792
    max: 3636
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
- The split holds out whole hospital sites; the leukaemia's one site is split by patient
- Genes constant over the shipped rows are dropped
---

# tcga_pancancer_tumor_type

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `cancer_type`, scored with `log_loss` on grouped splits by `site_group`. 9,724 rows and 58,383 features. Source: GOV Website (2018).

Not built yet. The current definition gives checksum `v2:7b4ef4c77016eeb2945c9c06000b699625c1fa1ede30a4d86de9aa607d9ddaca`.

## In brief

**Question.** Which of 32 cancer types is a tumour, judged from the gene expression of a tumour sample?

**Use case.** A pathologist or oncologist facing a cancer of unknown primary has the biopsy RNA-sequenced and uses the profile to name the most likely cancer type, which sets a site-specific treatment; the source names such cancers as a potential clinical use of its classification (Hoadley et al. 2018, Discussion).

**One row.** The primary tumour of one patient of The Cancer Genome Atlas: 9,724 adult patients of 33 cancer types, collected through 695 hospital sites, one RNA-seq profile each (period not stated in the files).

**Predicted.** The TCGA project the tumour was enrolled in: its cancer type as the contributing hospital's pathology diagnosed it (colon and rectum as one colorectal class), a mix of organ and histology, from 1,084 breast carcinomas down to 34 bile-duct cancers.

**Known at prediction time.** The expression of 58,383 genes in the tumour sample (TPM from RNA sequencing), nothing clinical.

**What the test data stands for.** Whole hospital sites are held out (the leukaemia, all from one site, by patient), so the test tumours come from hospitals the model has not seen. The sequencing centre cannot be held out: four types were sequenced at a centre of their own, so the scores stay optimistic for another laboratory.

**Our changes to the source.** We read the GDC's per-sample files instead of the published pan-cancer matrix, which was batch-corrected over all samples, drop the samples the source's quality review flagged and keep one profile per patient.

> **Use case fit: approximate (a stand-in with a known gap).** Untreated, pathology-confirmed primaries of high tumour content stand in for metastases of unknown origin: classifiers trained on TCGA primaries reach about 97% top-1 accuracy on them and 73-87% in clinical series. The classes are TCGA projects, some split by histology; sites are held out, but five types were sequenced away from UNC, a batch mark a new lab's sample lacks.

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
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | hoadley2018cell |
| rows x columns | 9,724 x 58,385 |
| task.target | cancer_type |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | cancer_type |
| task.group_on | site_group |
| task.group_labels | per_group |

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

The first 5 of 9,724 rows of the final frame (random rows: the frame is shuffled); 12 of 58,385 columns, the target first. Cells are cut at 40 characters.

| cancer_type | TSPAN6_ENSG00000000003 | TNMD_ENSG00000000005 | DPM1_ENSG00000000419 | SCYL3_ENSG00000000457 | C1orf112_ENSG00000000460 | FGR_ENSG00000000938 | CFH_ENSG00000000971 | FUCA2_ENSG00000001036 | GCLC_ENSG00000001084 | NFYA_ENSG00000001167 | STPG1_ENSG00000001460 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ovarian Serous Cystadenocarcinoma | 58.9111 | 0.4309 | 202.423 | 3.1417 | 1.7291 | 1.4611 | 1.8699 | 26.8196 | 4.9219 | 13.4408 | 3.8743 |
| Thyroid Carcinoma | 61.6397 | 0.0897 | 74.8993 | 7.9781 | 1.7376 | 2.4146 | 52.6278 | 57.1879 | 26.4762 | 31.1811 | 5.6222 |
| Breast Invasive Carcinoma | 36.5391 | 3.0459 | 115.714 | 19.3335 | 6.7942 | 10.9889 | 24.8509 | 32.0388 | 10.4565 | 21.4699 | 5.9044 |
| Thyroid Carcinoma | 28.1002 | 0.516 | 68.8553 | 3.9901 | 1.4184 | 9.9885 | 44.8248 | 48.7555 | 7.9644 | 17.3872 | 4.2112 |
| Cervical Squamous Cell Carcinoma and En… | 81.7193 | 0.1485 | 107.302 | 5.2692 | 4.3682 | 3.4882 | 25.6032 | 103.19 | 12.3158 | 23.9786 | 4.0553 |

## Curation notes

We start with the GDC's open-access STAR-Counts gene expression files of the 33 TCGA projects (one file per RNA aliquot, GENCODE v36, Data Release 46.0), with the PanCanAtlas sample quality annotations (`merged_sample_quality_annotations.tsv`).

- Prediction point: a tumour sample has been RNA-sequenced, and the model names its cancer type from the expression profile alone; no clinical field (sex, age, site of the biopsy) enters. The source names cancers of unknown primary as the clinical use of its classification (Hoadley et al. 2018, Discussion).
- Source: the data are the GDC's per-sample STAR-Counts files of Data Release 46.0 (`tpm_unstranded`, GENCODE v36); the task, the 33 TCGA cancer types of one primary tumour each, is that of Hoadley et al. (2018, Cell). The PanCanAtlas published the 33-type collection as one resource (Hoadley et al. 2018), hence the year; its RNA matrix (`EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv`) was batch-corrected with EB++ over all samples, sequencing centres and platforms included (STAR Methods, "RNA Data Batch Correction"), a transductive transform. We read the GDC's per-sample re-quantification instead: STAR alignment and counts of every aliquot on its own, released by the GDC in 2022.
- Rows: the GDC files of a primary tumour, TCGA sample type 01 (solid) or 03 (the leukaemia's blood): 10,308 files of 10,122 patients. Normals, metastases (most melanomas: SKCM keeps 103 primaries), recurrences and second primaries are not the task's sample, so the GDC's sample type filters the files (`PRIMARY_SAMPLE_TYPES`). This filter is why the melanoma class is small: most TCGA melanomas are metastases. The rows are a selection against the use case (`Selection Bias` on the record): untreated primaries of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis whose origin no one could find; the 394 metastatic files the filter drops are 368 melanomas and 26 others.
- Dropped, by the source's own quality flags in the PanCanAtlas annotations (decision table): 183 files marked `Do_not_use` (a prior malignancy or its treatment, a sample outside the study protocol such as pancreatic neuroendocrine tumours in PAAD, failed expression QC) and 221 more that the TCGA working groups' pathology review excluded (`AWG_excluded_because_of_pathology`: 73 prostate samples with degraded RNA, 39 lung tumours without a clear adenocarcinoma or squamous histology, sarcomas of another type, tumours that did not arise in the organ). Their label or their RNA is in doubt by the source's own review; 398 patients leave.
- One row per patient: 145 patients have two or three primary files (another vial, portion or sequencing run of the same tumour); copies of one tumour across the split would leak (LEAK-17), and the use case is one profile per tumour. We keep the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R, the newest plate (`one_file_per_patient`). 9,724 rows.
- Features: the TPM of every GENCODE v36 gene in the file (`tpm_unstranded`, which sums to one million in every file: a per-sample scale, LEAK-30 does not apply), named `<gene name>_<Ensembl id>`, as published, not logged or filtered (a log or a cut of near-zero genes is the model's choice, and the raw TPM loses nothing); STAR's four alignment counters are no genes. We drop the 2,277 genes that are zero in every shipped tumour (the 44 Y-chromosome copies of the pseudo-autosomal genes among them); no gene copies another, so 58,383 genes ship, 44% of the cells zero. Width is no reason to cut further (CLEAN-22). Every file writes the TPM with four decimals, alike at every sequencing centre (trailing zeros dropped: 90% of the non-zero values show 4 decimals, 9% 3, 0.9% 2, at each centre), so the leak probe's number-format score (macro ROC AUC 0.993) reads which genes are zero, not how a file was written: a zero / non-zero indicator of 2,000 random genes alone scores 0.998 under the site folds.
- Target: the TCGA project as the GDC names it, with colon (COAD) and rectum (READ) adenocarcinomas merged into one colorectal class (`CANCER_TYPES`): 32 classes, from 1,084 breast carcinomas down to 34 cholangiocarcinomas (48 lymphomas, 57 carcinosarcomas, 65 chromophobe kidney tumours). Colon and rectum are one class because the two are told apart mostly by the hospital site, not the tumour (pair ROC AUC 0.78 with random patients, 0.58 with sites held out; 6% of the rows carried 23 to 30% of a linear model's log loss), TCGA studied them as one colorectal cancer and the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal. The project is the cancer type the contributing hospital's pathology diagnosed at enrolment, so it mixes organ and histology: three kidney types, two lung types, two gliomas, oesophageal adenocarcinomas with squamous carcinomas.
- Potential leak, kept on purpose: the sequencing route differs by class (decision table). UNC sequenced 28 types with poly-A libraries; BCGSC sequenced the oesophageal (173), stomach (388) and ovarian (411 of 416) tumours and the leukaemia (151); the 284 glioblastomas come from the Broad Institute (155), one other centre (1) and a 2024 total-RNA re-sequencing at UNC (128, Ribo-Zero libraries on a NovaSeq, GDC read-group metadata). The source removed these centre and platform effects with EB++ over all samples (STAR Methods), which we do not use (LEAK-30), and no per-sample correction exists. The route shows: within the glioblastomas a linear model tells the two routes apart at ROC AUC 0.999, and trained on total-RNA glioblastomas only it called 6% of the Broad glioblastomas glioblastoma rather than lower-grade glioma (98% the other way round, 99% with both routes in training). As shipped both glioblastoma routes are in training, and none of the 7 total-RNA tumours of other types (5 ovarian, 2 lung) was called glioblastoma (probability at most 0.024). The route lives in the gene types a poly-A library captures badly: the small non-polyadenylated RNAs alone (snRNA, snoRNA, miRNA, rRNA and the like) tell the two glioblastoma routes apart at ROC AUC 0.994, the replication histones alone at 0.998. For the four BCGSC types no such test exists, since no other type went through BCGSC: how much of their separation from their neighbours (stomach from colorectal, oesophageal from head-and-neck and lung squamous, ovarian from endometrial) is route stays unmeasured. Revisit if the GDC releases the same tumours from one centre.
- Tissue source site and plate: each of the 695 sites sent tumours of one type, and the site shows in the profile (two sites of one type told apart at a median ROC AUC of 0.73), so the split holds out whole sites (`site_group`, splits comment) and the leukaemia's one site is split by patient. The sequencing plates are a second such batch, which the site split does not hold out: 145 of the 247 plates hold one type (4,795 rows, 49%), the adrenocortical, bile-duct, carcinosarcoma and uveal melanoma tumours each sit on one plate, two plates of one type from one site are told apart at a median ROC AUC of 0.77 (the leukaemia's 0.996), and plates span sites, so 89 to 100% of a test fold's tumours share their plate with a training tumour.
- Metric: the multiclass fallback `log_loss`. Macro ROC AUC saturates (0.998 to 0.999 for a linear model), log loss still spreads model families; for a pathologist, top-1 and top-3 accuracy are the readings the tissue-of-origin field reports, and both follow from the predicted probabilities.
- Note: `treehouse_pediatric_tumor_type` re-quantifies 9,806 TCGA datasets of the same tumours (TOIL/RSEM); only its paediatric cut ships, which shares 366 TCGA tumours with this task under other labels (record assessment of 2026-11-08), so the two are distinct tasks. The TCGA records with other targets on the same tumours (`tcga_lung_histology`, `tcga_kidney_cancers`, `tcga_coad_molecular_subtype`, `sarcoma`) are distinct tasks too.
- Time basis: UnseenGroup (Andrej, 2026-12-03; `ForcedIIDFromGrouped` before): the use case is a cancer of unknown primary from any hospital, so whole tissue source sites (the hospital that sent the tumour) are held out: 695 sites, each of one cancer type. The leukaemia came from one site and is split by patient, so its test tumours share their site with training. The cancer type does not change once the pathology is read and the profiles were measured on banked specimens, so time plays no role. Not tested: another sequencing laboratory, since every test tumour's centre is in training and four types were sequenced only at BCGSC.

## Splits

Repeated 3-fold cross-validation over the groups of `site_group` (one label each), stratified on `cancer_type`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 845 groups (SPLIT-33).

Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of the split tree (curator's decision, 2026-12-03, Andrej): the use case types a cancer of unknown primary from any hospital, and the data holds 695 sites ([PLACE.several]). Each site sent tumours of one type only, and the site shows in the profile (two sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types), so random patients would test sites the model trained on. The leukaemia's 151 patients came from one site, so each is a group of their own: they are the one class whose test tumours share their site with training. The folds are drawn over the 845 groups (one label each), stratified on the type: 281 or 282 test groups and 2,792 to 3,636 test tumours a fold, no other test site in training, and every class in every training side; the adrenocortical carcinomas, 71 of 78 at one site, train on 3 to 7 tumours in the fold that holds that site out, and the bile-duct cancers on as few as 7. On the first repeat, holding out sites instead of random patients raises a linear model's log loss (PCA of the 5,000 most variable genes) from 0.194 to 0.241 and LightGBM's (2,000 genes) from 0.150 to 0.290. Not held out: the sequencing centre, since four types were sequenced only at BCGSC (curation notes), so the scores stay optimistic for another laboratory; and the plates, which span sites (89 to 100% of the test tumours share a plate with training).

10 repeat(s) x 3 fold(s) with seed 4267; train 6,088 to 6,932 rows, test 2,792 to 3,636 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 6533 | 3191 |
| 0 | 1 | 6416 | 3308 |
| 0 | 2 | 6499 | 3225 |
| 1 | 0 | 6625 | 3099 |
| 1 | 1 | 6499 | 3225 |
| 1 | 2 | 6324 | 3400 |
| 2 | 0 | 6401 | 3323 |
| 2 | 1 | 6372 | 3352 |
| 2 | 2 | 6675 | 3049 |
| 3 | 0 | 6223 | 3501 |
| 3 | 1 | 6766 | 2958 |
| 3 | 2 | 6459 | 3265 |
| 4 | 0 | 6932 | 2792 |
| 4 | 1 | 6368 | 3356 |
| 4 | 2 | 6148 | 3576 |
| 5 | 0 | 6434 | 3290 |
| 5 | 1 | 6373 | 3351 |
| 5 | 2 | 6641 | 3083 |
| 6 | 0 | 6674 | 3050 |
| 6 | 1 | 6447 | 3277 |
| 6 | 2 | 6327 | 3397 |
| 7 | 0 | 6234 | 3490 |
| 7 | 1 | 6853 | 2871 |
| 7 | 2 | 6361 | 3363 |
| 8 | 0 | 6724 | 3000 |
| 8 | 1 | 6214 | 3510 |
| 8 | 2 | 6510 | 3214 |
| 9 | 0 | 6691 | 3033 |
| 9 | 1 | 6669 | 3055 |
| 9 | 2 | 6088 | 3636 |

</details>

## Group structure

One group is a tissue source site, the hospital that sent the tumour (TCGA barcode characters 6-7; 694
sites of 1 to 162 patients, each of one cancer type), except for the leukaemia: its 151 patients all came
from a 695th site, so each is a group of its own and the class is split by patient (845 groups). The use
case types a cancer of unknown primary from any hospital, so whole sites are held out; each tumour is one
prediction.

| field | value |
|---|---|
| group column | `site_group` |
| labels | per_group |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 845 |
| rows per group (min / median / max) | 1 / 3.0 / 162 |
| largest group | 1.7% of the rows |
| test groups per fold | 281 to 282 |
| groups of two or more rows with a single label | 100.0% |
| nearest neighbour in the same group | 16.5% of the rows (chance: 0.5%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.09) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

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

### 4. The split holds out whole hospital sites; the leukaemia's one site is split by patient

Each tissue source site sent one cancer type, and the site shows in the profile, so random patients would test sites the model trained on. Every class but the leukaemia spans at least 4 sites; the leukaemia's 151 patients came from one site and are grouped by patient. The fewest sites: chromophobe kidney 4, adrenocortical 5 (71 of 78 at one site), uveal melanoma 6.

| cancer type | rows | sites | largest_site |
|---|---|---|---|
| Acute Myeloid Leukemia | 151 | 1 | 151 |
| Kidney Chromophobe | 65 | 4 | 24 |
| Adrenocortical Carcinoma | 78 | 5 | 71 |
| Uveal Melanoma | 80 | 6 | 33 |
| Lymphoid Neoplasm Diffuse Large B-cell Lymphoma | 48 | 8 | 11 |
| Cholangiocarcinoma | 34 | 9 | 17 |
| Uterine Carcinosarcoma | 57 | 11 | 14 |
| Mesothelioma | 83 | 13 | 15 |
| Glioblastoma Multiforme | 284 | 14 | 109 |
| Testicular Germ Cell Tumors | 149 | 15 | 79 |
| Skin Cutaneous Melanoma | 103 | 16 | 45 |
| Pheochromocytoma and Paraganglioma | 178 | 18 | 46 |
| Thymoma | 120 | 19 | 24 |
| Esophageal Carcinoma | 173 | 19 | 44 |
| Ovarian Serous Cystadenocarcinoma | 416 | 20 | 89 |
| Kidney Renal Clear Cell Carcinoma | 515 | 20 | 130 |
| Stomach Adenocarcinoma | 388 | 21 | 121 |
| Thyroid Carcinoma | 500 | 22 | 90 |
| Pancreatic Adenocarcinoma | 151 | 25 | 36 |
| Brain Lower Grade Glioma | 514 | 26 | 103 |
| Head and Neck Squamous Cell Carcinoma | 514 | 28 | 135 |
| Uterine Corpus Endometrial Carcinoma | 528 | 30 | 77 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 300 | 31 | 64 |
| Prostate Adenocarcinoma | 405 | 31 | 85 |
| Sarcoma | 223 | 33 | 109 |
| Kidney Renal Papillary Cell Carcinoma | 279 | 33 | 33 |
| Lung Adenocarcinoma | 462 | 33 | 83 |
| Bladder Urothelial Carcinoma | 396 | 35 | 50 |
| Lung Squamous Cell Carcinoma | 487 | 35 | 50 |
| Liver Hepatocellular Carcinoma | 362 | 37 | 145 |
| Colorectal Adenocarcinoma | 597 | 37 | 162 |
| Breast Invasive Carcinoma | 1084 | 40 | 149 |

### 5. Genes constant over the shipped rows are dropped

A gene with zero TPM in every shipped tumour carries nothing; no gene copies another exactly.

| step | columns |
|---|---|
| genes in a GENCODE v36 file | 60660 |
| constant over the shipped rows or a copy, dropped | 2276 |
| features kept | 58384 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 567,735,740 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 567,735,740 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (58,385 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cancer_type | category | 0 | 0 | 32 | Breast Invasive Carcinoma, Colorectal Adenocarcinoma, Uterine Corpus Endometria… |
| site_group | category | 0 | 0 | 845 | site AA, site BH, site DD, site CV, site BP, site BR, site 06, site DX, site B0… |
| TSPAN6_ENSG00000000003 | float64 | 0 | 0 | 9681 | 0.0, 0.0264, 44.0363, 3.1695, 14.9011, 24.3983, 23.7905, 35.7096, 45.6298, 53.0… |
| TNMD_ENSG00000000005 | float64 | 0 | 0 | 4817 | 0.0, 0.0406, 0.0434, 0.0336, 0.0421, 0.0342, 0.0391, 0.0447, 0.0364, 0.0413 |
| DPM1_ENSG00000000419 | float64 | 0 | 0 | 9682 | 101.1616, 91.0053, 47.7809, 54.8762, 73.7865, 82.5593, 59.9958, 64.7066, 96.033… |
| SCYL3_ENSG00000000457 | float64 | 0 | 0 | 9335 | 3.767, 5.5924, 7.7835, 6.4487, 6.7818, 4.8063, 8.6113, 3.7424, 7.9564, 3.2696 |
| C1orf112_ENSG00000000460 | float64 | 0 | 0 | 9259 | 1.953, 6.2058, 1.7392, 2.6236, 2.7522, 5.9808, 2.1636, 4.0413, 1.8638, 1.9876 |
| FGR_ENSG00000000938 | float64 | 0 | 0 | 9512 | 4.0015, 3.8985, 6.4701, 6.4739, 3.8489, 8.9579, 8.6643, 0.9415, 2.8656, 2.8744 |
| CFH_ENSG00000000971 | float64 | 0 | 0 | 9629 | 3.9093, 9.5905, 4.1734, 6.1731, 0.2565, 8.1143, 11.5801, 12.8298, 8.7705, 10.00… |
| FUCA2_ENSG00000001036 | float64 | 0 | 0 | 9668 | 60.7041, 52.039, 73.6876, 63.9709, 51.3145, 54.441, 96.1465, 75.7828, 27.717, 5… |
| GCLC_ENSG00000001084 | float64 | 0 | 0 | 9593 | 8.7193, 15.3732, 12.4547, 3.6644, 8.6525, 48.9905, 8.3255, 12.4426, 12.7493, 11… |
| NFYA_ENSG00000001167 | float64 | 0 | 0 | 9642 | 36.1489, 22.7168, 24.459, 21.3909, 25.3589, 22.2446, 29.6089, 31.4925, 32.6996,… |
| STPG1_ENSG00000001460 | float64 | 0 | 0 | 9163 | 3.8892, 4.7305, 4.9251, 3.6129, 4.3409, 3.6579, 3.9967, 6.9798, 4.4091, 2.6436 |
| NIPAL3_ENSG00000001461 | float64 | 0 | 0 | 9596 | 5.1417, 11.8805, 10.0459, 12.0998, 22.1223, 1.8796, 11.911, 12.8765, 9.5985, 12… |
| LAS1L_ENSG00000001497 | float64 | 0 | 0 | 9486 | 14.756, 8.6149, 12.3866, 10.683, 13.169, 14.5052, 12.2881, 8.6826, 12.6324, 9.5… |
| ENPP4_ENSG00000001561 | float64 | 0 | 0 | 9605 | 17.7759, 12.6276, 16.0359, 7.4804, 4.2978, 12.8959, 3.4092, 24.1093, 15.3733, 8… |
| SEMA3F_ENSG00000001617 | float64 | 0 | 0 | 9685 | 0.7461, 28.2531, 45.3062, 38.0061, 1.7735, 1.7876, 26.7923, 40.1176, 20.0311, 7… |
| CFTR_ENSG00000001626 | float64 | 0 | 0 | 6707 | 0.0, 0.0069, 0.0064, 0.0137, 0.0055, 0.007, 0.0051, 0.0073, 0.0154, 0.0063 |
| ANKIB1_ENSG00000001629 | float64 | 0 | 0 | 9637 | 22.2167, 16.685, 29.975, 49.0804, 31.9416, 32.6273, 22.3737, 6.6287, 24.9098, 4… |
| CYP51A1_ENSG00000001630 | float64 | 0 | 0 | 8815 | 0.0, 1.513, 0.7064, 0.8485, 2.4339, 1.2002, 1.5764, 0.2285, 1.5201, 0.0165 |
| KRIT1_ENSG00000001631 | float64 | 0 | 0 | 8871 | 2.4782, 3.3619, 3.4076, 3.8547, 2.1417, 2.7642, 3.6816, 3.8613, 3.8935, 2.6051 |
| RAD52_ENSG00000002016 | float64 | 0 | 0 | 9370 | 7.6248, 7.1653, 5.4136, 5.8712, 5.9961, 7.3251, 3.6481, 7.8491, 3.6402, 5.7152 |
| MYH16_ENSG00000002079 | float64 | 0 | 0 | 3977 | 0.0, 0.0746, 0.0403, 0.0447, 0.0396, 0.0796, 0.042, 0.012, 0.054, 0.0217 |
| BAD_ENSG00000002330 | float64 | 0 | 0 | 9608 | 12.198, 16.3572, 13.5944, 25.0346, 16.3173, 13.8915, 18.6225, 17.6585, 14.1577,… |
| LAP3_ENSG00000002549 | float64 | 0 | 0 | 9691 | 122.9316, 78.9952, 39.9314, 91.8169, 56.8395, 102.5134, 80.8884, 44.7512, 70.81… |
| CD99_ENSG00000002586 | float64 | 0 | 0 | 9710 | 147.1786, 119.254, 79.3322, 138.4623, 93.1644, 48.1958, 92.3113, 85.5985, 46.20… |
| HS3ST1_ENSG00000002587 | float64 | 0 | 0 | 9330 | 0.0, 0.9772, 4.3183, 1.7415, 0.2286, 2.7107, 1.2346, 0.4401, 1.6185, 4.4902 |
| AOC1_ENSG00000002726 | float64 | 0 | 0 | 8640 | 0.0, 0.0336, 0.0764, 0.2578, 0.0367, 0.0789, 0.018, 0.0903, 0.0186, 0.0159 |
| WNT16_ENSG00000002745 | float64 | 0 | 0 | 4842 | 0.0, 0.0213, 0.0167, 0.0453, 0.0208, 0.0559, 0.0412, 0.0392, 0.019, 0.0338 |
| HECW1_ENSG00000002746 | float64 | 0 | 0 | 5447 | 0.0, 0.0049, 0.0086, 0.0167, 0.0148, 0.0044, 0.1119, 0.0145, 0.0224, 0.0299 |
| MAD1L1_ENSG00000002822 | float64 | 0 | 0 | 4827 | 0.0, 0.1005, 0.1801, 0.0644, 0.137, 0.1126, 0.0961, 0.1096, 0.0469, 0.0834 |
| LASP1_ENSG00000002834 | float64 | 0 | 0 | 9693 | 130.6133, 120.276, 162.501, 80.3881, 98.0522, 90.9392, 120.0933, 52.385, 149.38… |
| SNX11_ENSG00000002919 | float64 | 0 | 0 | 9569 | 22.4636, 27.3557, 22.6716, 24.2915, 10.0999, 17.222, 22.4765, 32.7849, 23.1488,… |
| TMEM176A_ENSG00000002933 | float64 | 0 | 0 | 9682 | 3.4972, 16.9642, 51.2884, 39.0635, 12.2936, 47.6031, 15.8249, 15.1135, 2.2732, … |
| M6PR_ENSG00000003056 | float64 | 0 | 0 | 9687 | 55.5179, 9.5013, 42.6437, 43.6498, 19.8335, 34.6427, 63.0148, 63.5559, 14.5913,… |
| KLHL13_ENSG00000003096 | float64 | 0 | 0 | 9163 | 0.0, 0.2935, 0.2844, 0.244, 0.7788, 0.5733, 0.1603, 0.4127, 3.0926, 0.5083 |
| CYP26B1_ENSG00000003137 | float64 | 0 | 0 | 9073 | 0.0, 1.7942, 0.9794, 1.3161, 0.0182, 1.8201, 0.6246, 3.635, 1.0916, 0.6923 |
| ICA1_ENSG00000003147 | float64 | 0 | 0 | 9594 | 23.3557, 6.686, 0.7456, 4.8164, 8.8529, 4.9864, 13.7284, 10.6448, 0.519, 10.0847 |
| DBNDD1_ENSG00000003249 | float64 | 0 | 0 | 9641 | 16.2704, 11.6734, 0.6244, 3.6556, 5.9263, 28.4411, 12.0421, 10.454, 17.1342, 5.… |
| ALS2_ENSG00000003393 | float64 | 0 | 0 | 9428 | 7.5793, 6.7677, 7.4072, 8.8739, 8.0396, 8.6804, 11.0661, 7.4926, 11.7172, 9.362 |
| CASP10_ENSG00000003400 | float64 | 0 | 0 | 9477 | 2.9504, 1.4952, 3.8071, 2.0299, 4.1268, 2.976, 8.7446, 2.7255, 9.3752, 6.4939 |
| CFLAR_ENSG00000003402 | float64 | 0 | 0 | 9530 | 9.2709, 7.6329, 12.6494, 14.762, 21.275, 9.0802, 14.4477, 8.5885, 7.607, 9.4093 |
| TFPI_ENSG00000003436 | float64 | 0 | 0 | 9416 | 1.4057, 0.7985, 1.0633, 2.0687, 2.3251, 1.7317, 0.6016, 0.5347, 2.0144, 1.0843 |
| NDUFAF7_ENSG00000003509 | float64 | 0 | 0 | 9362 | 8.4171, 12.5394, 13.4558, 10.5981, 11.0221, 10.4013, 7.1972, 9.8002, 7.502, 10.… |
| RBM5_ENSG00000003756 | float64 | 0 | 0 | 9590 | 15.2953, 19.4927, 12.4097, 9.8181, 20.4832, 15.1925, 10.2973, 12.1453, 9.4139, … |
| MTMR7_ENSG00000003987 | float64 | 0 | 0 | 7499 | 0.0, 0.3979, 0.4079, 0.2608, 0.264, 0.2038, 0.4965, 0.5539, 0.4828, 0.6695 |
| SLC7A2_ENSG00000003989 | float64 | 0 | 0 | 9494 | 0.0, 2.7215, 0.4168, 0.4436, 1.6866, 0.3577, 0.2182, 0.3823, 5.1345, 2.6474 |
| ARF5_ENSG00000004059 | float64 | 0 | 0 | 9708 | 101.0092, 156.4837, 187.2233, 209.6977, 125.4633, 135.9858, 91.7967, 157.1268, … |
| SARM1_ENSG00000004139 | float64 | 0 | 0 | 8774 | 1.7517, 0.4652, 0.7547, 0.9974, 0.9679, 3.0077, 2.5183, 1.0235, 0.6577, 0.6266 |
| POLDIP2_ENSG00000004142 | float64 | 0 | 0 | 9694 | 169.9432, 112.2444, 154.5262, 164.6759, 132.1094, 201.1788, 111.34, 170.519, 15… |
| PLXND1_ENSG00000004399 | float64 | 0 | 0 | 9668 | 33.2304, 6.5374, 29.9809, 42.4404, 14.2935, 52.2899, 42.5564, 14.837, 18.0971, … |
| AK2_ENSG00000004455 | float64 | 0 | 0 | 9634 | 60.6851, 45.7917, 45.893, 56.0133, 43.6921, 32.1502, 53.2737, 19.7644, 27.2699,… |
| CD38_ENSG00000004468 | float64 | 0 | 0 | 9161 | 0.1752, 0.3236, 0.0495, 0.6583, 0.7153, 0.0, 0.6328, 0.2178, 0.6441, 0.3395 |
| FKBP4_ENSG00000004478 | float64 | 0 | 0 | 9704 | 34.43, 57.8385, 59.0561, 142.8975, 80.4286, 67.2819, 151.448, 71.772, 124.764, … |
| KDM1A_ENSG00000004487 | float64 | 0 | 0 | 9677 | 51.9613, 55.9199, 64.4916, 36.2378, 76.6583, 36.0144, 47.4056, 42.3325, 31.4273… |
| RBM6_ENSG00000004534 | float64 | 0 | 0 | 9642 | 25.0189, 17.3676, 25.0356, 30.9764, 17.0356, 32.4484, 35.5995, 31.039, 11.4218,… |
| CAMKK1_ENSG00000004660 | float64 | 0 | 0 | 9413 | 2.4317, 4.7457, 2.7127, 1.4195, 5.7965, 2.5026, 4.5242, 0.9889, 7.6001, 7.965 |
| RECQL_ENSG00000004700 | float64 | 0 | 0 | 9608 | 13.7992, 13.9983, 9.1791, 11.191, 22.2656, 16.6596, 7.0884, 6.4604, 15.2077, 1.… |
| VPS50_ENSG00000004766 | float64 | 0 | 0 | 9378 | 6.6535, 5.1555, 7.5967, 6.7848, 8.333, 5.3419, 8.0434, 4.6478, 5.1284, 4.6854 |
| HSPB6_ENSG00000004776 | float64 | 0 | 0 | 9183 | 0.0, 0.8924, 1.0151, 0.311, 1.9365, 0.1915, 1.3162, 0.7621, 0.7094, 0.5696 |

(58,325 more rows not shown)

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
| site_group | 1 | site AA | 162 | 1.67 |
| site_group | 2 | site BH | 149 | 1.53 |
| site_group | 3 | site DD | 145 | 1.49 |
| site_group | 4 | site CV | 135 | 1.39 |
| site_group | 5 | site BP | 130 | 1.34 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
