---
report_format: data-foundry-report-v2
unique_name: tcga_pancancer_tumor_type
container_format: 2
checksum: v2:2be273c3475696a4cb7e81686c6ffb3a187110bca1448c9acf3df83c81815346
build: null
build_stale: false
data:
  n_rows: 8596
  n_features: 58345
  dtypes:
    category: 2
    float64: 58345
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
    n_groups: 634
    test_groups_per_fold:
      min: 211
      max: 212
splits:
  n_repeats: 20
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of
    the split tree (curator''s decision, 2026-12-03, Andrej): the use case types a
    cancer of unknown primary from any hospital, and the data holds 634 sites ([PLACE.several]).
    Each site sent tumours of one type only, and the site shows in the profile (two
    sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types),
    so random patients would test sites the model trained on. Every site is a group
    (the leukaemia, the one type from a single site, left with the other types sequenced
    only at BCGSC). The folds are drawn over the 634 groups (one label each), stratified
    on the type: 211 or 212 test sites and 2,284 to 3,248 test tumours a fold, no
    test site in training, and every class in every training side; the adrenocortical
    carcinomas, 71 of 78 at one site, train on 3 to 7 tumours in the fold that holds
    that site out, and the bile-duct cancers on as few as 7. On the first repeat,
    holding out sites instead of random patients raises a linear model''s log loss
    (PCA of the 5,000 most variable genes) from 0.193 to 0.244 and LightGBM''s (2,000
    genes) from 0.143 to 0.299. Not held out: the sequencing centre, since every test
    tumour''s centre is in training (curation notes), so the scores stay optimistic
    for another laboratory; and the plates, which span sites (93 to 100% of the test
    tumours share a plate with training).'
  n_train:
    min: 5348
    max: 6312
  n_test:
    min: 2284
    max: 3248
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
- The four cancer types sequenced only at BCGSC are dropped
- The split holds out whole hospital sites
- Genes constant over the shipped rows are dropped
---

# tcga_pancancer_tumor_type

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `cancer_type`, scored with `log_loss` on grouped splits by `site_group`. 8,596 rows and 58,345 features. Source: GOV Website (2018).

Not built yet. The current definition gives checksum `v2:2be273c3475696a4cb7e81686c6ffb3a187110bca1448c9acf3df83c81815346`.

## In brief

**Question.** Which of 28 cancer types is a tumour, judged from the gene expression of a tumour sample?

**Use case.** A pathologist or oncologist facing a cancer of unknown primary has the biopsy RNA-sequenced and uses the profile to name the most likely cancer type, which sets a site-specific treatment; the source names such cancers as a potential clinical use of its classification (Hoadley et al. 2018, Discussion).

**One row.** The primary tumour of one patient of The Cancer Genome Atlas: 8,596 adult patients of 29 TCGA projects, collected through 634 hospital sites, one RNA-seq profile each (period not stated in the files).

**Predicted.** The TCGA project the tumour was enrolled in: its cancer type as the contributing hospital's pathology diagnosed it (colon and rectum as one colorectal class), a mix of organ and histology, from 1,084 breast carcinomas down to 34 bile-duct cancers.

**Known at prediction time.** The expression of 58,345 genes in the tumour sample (TPM from RNA sequencing), nothing clinical.

**What the test data stands for.** Whole hospital sites are held out, so the test tumours come from hospitals the model has not seen. The sequencing centre is not held out: every test tumour's centre and library type are in training, so the scores stay optimistic for another laboratory.

**Our changes to the source.** We read the GDC's per-sample files instead of the published pan-cancer matrix, which was batch-corrected over all samples, drop the samples the source's quality review flagged, keep one profile per patient and drop the oesophageal, stomach, ovarian and leukaemia tumours, which one centre alone sequenced.

> **Use case fit: approximate (a stand-in with a known gap).** Untreated, pathology-confirmed primaries of high tumour content stand in for metastases of unknown origin: classifiers trained on TCGA primaries reach about 97% top-1 accuracy on them and 73-87% in clinical series. The classes are TCGA projects, some split by histology; sites are held out, but the glioblastomas went through their own sequencing route, a batch mark a new lab's sample lacks.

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
| rows x columns | 8,596 x 58,347 |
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

The first 5 of 8,596 rows of the final frame (random rows: the frame is shuffled); 12 of 58,347 columns, the target first. Cells are cut at 40 characters.

| cancer_type | TSPAN6_ENSG00000000003 | TNMD_ENSG00000000005 | DPM1_ENSG00000000419 | SCYL3_ENSG00000000457 | C1orf112_ENSG00000000460 | FGR_ENSG00000000938 | CFH_ENSG00000000971 | FUCA2_ENSG00000001036 | GCLC_ENSG00000001084 | NFYA_ENSG00000001167 | STPG1_ENSG00000001460 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Colorectal Adenocarcinoma | 95.4542 | 2.9594 | 67.4022 | 5.2355 | 2.8352 | 3.3903 | 6.2264 | 63.0748 | 14.3818 | 18.4819 | 2.3736 |
| Uveal Melanoma | 13.6243 | 0.0407 | 33.9519 | 4.4457 | 2.1608 | 0.4435 | 1.3383 | 61.871 | 5.2286 | 23.0963 | 2.6225 |
| Brain Lower Grade Glioma | 34.909 | 0.0336 | 30.8056 | 3.6878 | 2.1508 | 4.0459 | 1.8638 | 9.1177 | 26.2839 | 18.6806 | 0.5534 |
| Kidney Renal Clear Cell Carcinoma | 19.9061 | 0.3552 | 45.0047 | 4.6743 | 1.1305 | 20.9635 | 8.671 | 46.4158 | 6.8202 | 12.7922 | 3.7956 |
| Breast Invasive Carcinoma | 25.2977 | 1.9928 | 76.6154 | 3.5782 | 2.4437 | 9.9609 | 5.8089 | 42.7334 | 4.2867 | 18.6054 | 3.2255 |

## Curation notes

We start with the GDC's open-access STAR-Counts gene expression files of the 33 TCGA projects (one file per RNA aliquot, GENCODE v36, Data Release 46.0), with the PanCanAtlas sample quality annotations (`merged_sample_quality_annotations.tsv`).

- Prediction point: a tumour sample has been RNA-sequenced, and the model names its cancer type from the expression profile alone; no clinical field (sex, age, site of the biopsy) enters. The source names cancers of unknown primary as the clinical use of its classification (Hoadley et al. 2018, Discussion).
- Source: the data are the GDC's per-sample STAR-Counts files of Data Release 46.0 (`tpm_unstranded`, GENCODE v36); the task, the 33 TCGA cancer types of one primary tumour each, is that of Hoadley et al. (2018, Cell). The PanCanAtlas published the 33-type collection as one resource (Hoadley et al. 2018), hence the year; its RNA matrix (`EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv`) was batch-corrected with EB++ over all samples, sequencing centres and platforms included (STAR Methods, "RNA Data Batch Correction"), a transductive transform. We read the GDC's per-sample re-quantification instead: STAR alignment and counts of every aliquot on its own, released by the GDC in 2022.
- Rows: the GDC files of a primary tumour, TCGA sample type 01 (solid) or 03 (the leukaemia's blood): 10,308 files of 10,122 patients. Normals, metastases (most melanomas: SKCM keeps 103 primaries), recurrences and second primaries are not the task's sample, so the GDC's sample type filters the files (`PRIMARY_SAMPLE_TYPES`). This filter is why the melanoma class is small: most TCGA melanomas are metastases. The rows are a selection against the use case (`Selection Bias` on the record): untreated primaries of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis whose origin no one could find; the 394 metastatic files the filter drops are 368 melanomas and 26 others.
- Dropped, by the source's own quality flags in the PanCanAtlas annotations (decision table): 183 files marked `Do_not_use` (a prior malignancy or its treatment, a sample outside the study protocol such as pancreatic neuroendocrine tumours in PAAD, failed expression QC) and 221 more that the TCGA working groups' pathology review excluded (`AWG_excluded_because_of_pathology`: 73 prostate samples with degraded RNA, 39 lung tumours without a clear adenocarcinoma or squamous histology, sarcomas of another type, tumours that did not arise in the organ). Their label or their RNA is in doubt by the source's own review; 398 patients leave.
- One row per patient: 145 patients have two or three primary files (another vial, portion or sequencing run of the same tumour); copies of one tumour across the split would leak (LEAK-17), and the use case is one profile per tumour. We keep the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R, the newest plate (`one_file_per_patient`). 9,724 patients.
- Dropped, the four cancer types sequenced only at BCGSC (`BCGSC_ONLY`, decision table; curator's decision, 2026-12-03): 1,128 tumours, oesophageal 173, stomach 388, ovarian 416 and the leukaemia's 151. BCGSC sequenced every tumour of these types (but 5 ovarian ones) and no tumour of another type, so their sequencing route marks whole classes. Models recognise that route in tissues they never saw from BCGSC: a centre classifier trained on the other classes told held-out oesophageal and stomach tumours from their held-out UNC neighbours at ROC AUC 1.000 (a placebo split of UNC classes: median 0.48), and the type model's errors stayed on the centre's side (most errors of these classes went to another BCGSC class, the oesophageal squamous carcinomas to stomach rather than to the other squamous cancers). No tumour of the four types was sequenced elsewhere to align the route, and the source's EB++ correction is fitted on all rows (LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39). The leukaemia, the one type from a single site, leaves with them. 8,596 rows.
- Features: the TPM of every GENCODE v36 gene in the file (`tpm_unstranded`, which sums to one million in every file: a per-sample scale, LEAK-30 does not apply), named `<gene name>_<Ensembl id>`, as published, not logged or filtered (a log or a cut of near-zero genes is the model's choice, and the raw TPM loses nothing); STAR's four alignment counters are no genes. We drop the 2,315 genes that are zero in every shipped tumour (the 44 Y-chromosome copies of the pseudo-autosomal genes among them); no gene copies another, so 58,345 genes ship, 45% of the cells zero. Width is no reason to cut further (CLEAN-22). Every file writes the TPM with four decimals, alike at every sequencing centre (trailing zeros dropped: 90% of the non-zero values show 4 decimals, 9% 3, 0.9% 2, at each centre), so the leak probe's number-format score (macro ROC AUC 0.994) reads which genes are zero, not how a file was written: a zero / non-zero indicator of 2,000 random genes alone scored 0.998 under the site folds (measured with the four BCGSC types still in).
- Target: the TCGA project as the GDC names it, with colon (COAD) and rectum (READ) adenocarcinomas merged into one colorectal class (`CANCER_TYPES`): 28 classes, from 1,084 breast carcinomas down to 34 cholangiocarcinomas (48 lymphomas, 57 carcinosarcomas, 65 chromophobe kidney tumours). Colon and rectum are one class because the two are told apart mostly by the hospital site, not the tumour (pair ROC AUC 0.78 with random patients, 0.58 with sites held out; 6% of the rows carried 23 to 30% of a linear model's log loss), TCGA studied them as one colorectal cancer and the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal. The project is the cancer type the contributing hospital's pathology diagnosed at enrolment, so it mixes organ and histology: three kidney types, two lung types, two gliomas, cervical squamous carcinomas with endocervical adenocarcinomas.
- Potential leak, kept on purpose: the sequencing route differs by class (decision table). UNC sequenced the shipped types with poly-A libraries, the glioblastomas excepted; the four types BCGSC sequenced are dropped (above). The 284 glioblastomas come from the Broad Institute (155), one other centre (1) and a 2024 total-RNA re-sequencing at UNC (128, Ribo-Zero libraries on a NovaSeq, GDC read-group metadata). The source removed these centre and platform effects with EB++ over all samples (STAR Methods), which we do not use (LEAK-30), and no per-sample correction exists. The route shows: within the glioblastomas a linear model tells the two routes apart at ROC AUC 0.999, and trained on total-RNA glioblastomas only it called 6% of the Broad glioblastomas glioblastoma rather than lower-grade glioma (98% the other way round, 99% with both routes in training). As shipped both glioblastoma routes are in training, and none of the 7 total-RNA tumours of other types (5 ovarian, since dropped, and 2 lung) was called glioblastoma (probability at most 0.024). The route lives in the gene types a poly-A library captures badly: the small non-polyadenylated RNAs alone (snRNA, snoRNA, miRNA, rRNA and the like) tell the two glioblastoma routes apart at ROC AUC 0.994, the replication histones alone at 0.998.
- Tissue source site and plate: each of the 634 sites sent tumours of one type, and the site shows in the profile (two sites of one type told apart at a median ROC AUC of 0.73), so the split holds out whole sites (`site_group`, splits comment). The sequencing plates are a second such batch, which the site split does not hold out: 120 of the 209 plates hold one type (4,030 rows, 47%), the adrenocortical, bile-duct, carcinosarcoma and uveal melanoma tumours each sit on one plate, two plates of one type from one site are told apart at a median ROC AUC of 0.77, and plates span sites, so 93 to 100% of a test fold's tumours share their plate with a training tumour.
- Metric: the multiclass fallback `log_loss`. Macro ROC AUC saturates (0.998 to 0.999 for a linear model), log loss still spreads model families; for a pathologist, top-1 and top-3 accuracy are the readings the tissue-of-origin field reports, and both follow from the predicted probabilities.
- Note: `treehouse_pediatric_tumor_type` re-quantifies 9,806 TCGA datasets of the same tumours (TOIL/RSEM); only its paediatric cut ships, which shares 366 TCGA tumours with this task under other labels (record assessment of 2026-11-08), so the two are distinct tasks. The TCGA records with other targets on the same tumours (`tcga_lung_histology`, `tcga_kidney_cancers`, `tcga_coad_molecular_subtype`, `sarcoma`) are distinct tasks too.
- Time basis: UnseenGroup (Andrej, 2026-12-03; `ForcedIIDFromGrouped` before): the use case is a cancer of unknown primary from any hospital, so whole tissue source sites (the hospital that sent the tumour) are held out: 634 sites, each of one cancer type. The cancer type does not change once the pathology is read and the profiles were measured on banked specimens, so time plays no role. Not tested: another sequencing laboratory, since every test tumour's centre is in training (the four types sequenced only at BCGSC are dropped).

## Splits

Repeated 3-fold cross-validation over the groups of `site_group` (one label each), stratified on `cancer_type`: 20 repeat(s) x 3 folds, 60 splits, the repeats set by the 634 groups (SPLIT-33).

Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of the split tree (curator's decision, 2026-12-03, Andrej): the use case types a cancer of unknown primary from any hospital, and the data holds 634 sites ([PLACE.several]). Each site sent tumours of one type only, and the site shows in the profile (two sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types), so random patients would test sites the model trained on. Every site is a group (the leukaemia, the one type from a single site, left with the other types sequenced only at BCGSC). The folds are drawn over the 634 groups (one label each), stratified on the type: 211 or 212 test sites and 2,284 to 3,248 test tumours a fold, no test site in training, and every class in every training side; the adrenocortical carcinomas, 71 of 78 at one site, train on 3 to 7 tumours in the fold that holds that site out, and the bile-duct cancers on as few as 7. On the first repeat, holding out sites instead of random patients raises a linear model's log loss (PCA of the 5,000 most variable genes) from 0.193 to 0.244 and LightGBM's (2,000 genes) from 0.143 to 0.299. Not held out: the sequencing centre, since every test tumour's centre is in training (curation notes), so the scores stay optimistic for another laboratory; and the plates, which span sites (93 to 100% of the test tumours share a plate with training).

20 repeat(s) x 3 fold(s) with seed 4267; train 5,348 to 6,312 rows, test 2,284 to 3,248 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 60 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 5854 | 2742 |
| 0 | 1 | 5389 | 3207 |
| 0 | 2 | 5949 | 2647 |
| 1 | 0 | 5769 | 2827 |
| 1 | 1 | 5543 | 3053 |
| 1 | 2 | 5880 | 2716 |
| 2 | 0 | 5840 | 2756 |
| 2 | 1 | 5863 | 2733 |
| 2 | 2 | 5489 | 3107 |
| 3 | 0 | 5882 | 2714 |
| 3 | 1 | 5391 | 3205 |
| 3 | 2 | 5919 | 2677 |
| 4 | 0 | 5571 | 3025 |
| 4 | 1 | 6235 | 2361 |
| 4 | 2 | 5386 | 3210 |
| 5 | 0 | 5940 | 2656 |
| 5 | 1 | 5693 | 2903 |
| 5 | 2 | 5559 | 3037 |
| 6 | 0 | 5586 | 3010 |
| 6 | 1 | 5655 | 2941 |
| 6 | 2 | 5951 | 2645 |
| 7 | 0 | 5465 | 3131 |
| 7 | 1 | 5580 | 3016 |
| 7 | 2 | 6147 | 2449 |
| 8 | 0 | 5484 | 3112 |
| 8 | 1 | 6099 | 2497 |
| 8 | 2 | 5609 | 2987 |
| 9 | 0 | 5348 | 3248 |
| 9 | 1 | 5532 | 3064 |
| 9 | 2 | 6312 | 2284 |
| 10 | 0 | 5867 | 2729 |
| 10 | 1 | 5654 | 2942 |
| 10 | 2 | 5671 | 2925 |
| 11 | 0 | 6260 | 2336 |
| 11 | 1 | 5404 | 3192 |
| 11 | 2 | 5528 | 3068 |
| 12 | 0 | 5693 | 2903 |
| 12 | 1 | 5914 | 2682 |
| 12 | 2 | 5585 | 3011 |
| 13 | 0 | 6023 | 2573 |
| 13 | 1 | 5521 | 3075 |
| 13 | 2 | 5648 | 2948 |
| 14 | 0 | 5632 | 2964 |
| 14 | 1 | 5717 | 2879 |
| 14 | 2 | 5843 | 2753 |
| 15 | 0 | 6010 | 2586 |
| 15 | 1 | 5391 | 3205 |
| 15 | 2 | 5791 | 2805 |
| 16 | 0 | 5640 | 2956 |
| 16 | 1 | 6122 | 2474 |
| 16 | 2 | 5430 | 3166 |
| 17 | 0 | 6139 | 2457 |
| 17 | 1 | 5621 | 2975 |
| 17 | 2 | 5432 | 3164 |
| 18 | 0 | 5926 | 2670 |
| 18 | 1 | 5694 | 2902 |
| 18 | 2 | 5572 | 3024 |
| 19 | 0 | 5664 | 2932 |
| 19 | 1 | 5953 | 2643 |
| 19 | 2 | 5575 | 3021 |

</details>

## Group structure

One group is a tissue source site, the hospital that sent the tumour (TCGA barcode characters 6-7; 634
sites of 1 to 162 patients, each of one cancer type). The use case types a cancer of unknown primary from
any hospital, so whole sites are held out; each tumour is one prediction.

| field | value |
|---|---|
| group column | `site_group` |
| labels | per_group |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 634 |
| rows per group (min / median / max) | 1 / 5.0 / 162 |
| largest group | 1.9% of the rows |
| test groups per fold | 211 to 212 |
| groups of two or more rows with a single label | 100.0% |
| nearest neighbour in the same group | 16.3% of the rows (chance: 0.6%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.07) |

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
| one file per patient | 9724 | 9724 |
| oesophageal, stomach, ovarian and leukaemia tumours (sequenced only at BCGSC), … | 1128 | 1128 |
| shipped rows | 8596 | 8596 |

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

### 3. The four cancer types sequenced only at BCGSC are dropped

UNC sequenced 28 of the 33 types. BCGSC sequenced every oesophageal, stomach and leukaemia tumour and all but 5 ovarian tumours, and no tumour of another type; models recognise that route in tissues they never saw from BCGSC and it cannot be aligned, so the four types leave (curator's decision, 2026-12-03). The glioblastomas, from the Broad Institute and a 2024 total-RNA re-sequencing at UNC, stay: both routes are in training (curation notes).

| cancer type | BCGSC | Broad Institute | UNC | UNC, 2024 total-RNA re-sequencing | other | shipped |
|---|---|---|---|---|---|---|
| Acute Myeloid Leukemia | 151 | 0 | 0 | 0 | 0 | no (dropped) |
| Esophageal Carcinoma | 173 | 0 | 0 | 0 | 0 | no (dropped) |
| Glioblastoma Multiforme | 0 | 155 | 0 | 128 | 1 | yes |
| Lung Adenocarcinoma | 0 | 0 | 461 | 1 | 0 | yes |
| Lung Squamous Cell Carcinoma | 0 | 0 | 486 | 1 | 0 | yes |
| Ovarian Serous Cystadenocarcinoma | 411 | 0 | 0 | 5 | 0 | no (dropped) |
| Stomach Adenocarcinoma | 388 | 0 | 0 | 0 | 0 | no (dropped) |

### 4. The split holds out whole hospital sites

Each tissue source site sent one cancer type, and the site shows in the profile, so random patients would test sites the model trained on. Every class spans at least 4 sites. The fewest sites: chromophobe kidney 4, adrenocortical 5 (71 of 78 at one site), uveal melanoma 6.

| cancer type | rows | sites | largest_site |
|---|---|---|---|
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
| Kidney Renal Clear Cell Carcinoma | 515 | 20 | 130 |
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
| constant over the shipped rows or a copy, dropped | 2314 |
| features kept | 58346 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 501,550,812 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 501,550,812 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (58,347 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cancer_type | category | 0 | 0 | 28 | Breast Invasive Carcinoma, Colorectal Adenocarcinoma, Uterine Corpus Endometria… |
| site_group | category | 0 | 0 | 634 | site AA, site BH, site DD, site CV, site BP, site 06, site DX, site B0, site HT… |
| TSPAN6_ENSG00000000003 | float64 | 0 | 0 | 8575 | 36.5381, 7.5965, 23.621, 44.8978, 44.3362, 27.9815, 21.4297, 45.9302, 24.6208, … |
| TNMD_ENSG00000000005 | float64 | 0 | 0 | 4507 | 0.0, 0.0406, 0.0421, 0.0434, 0.0405, 0.0336, 0.0391, 0.0342, 0.039, 0.0447 |
| DPM1_ENSG00000000419 | float64 | 0 | 0 | 8563 | 96.857, 45.0352, 115.4859, 67.6642, 65.1995, 96.0336, 31.4148, 62.1198, 153.843… |
| SCYL3_ENSG00000000457 | float64 | 0 | 0 | 8298 | 6.4487, 4.2231, 4.8063, 3.767, 8.6113, 8.3877, 4.8813, 8.3722, 10.4437, 4.941 |
| C1orf112_ENSG00000000460 | float64 | 0 | 0 | 8225 | 3.2071, 2.5497, 2.1325, 2.3026, 1.8677, 0.8543, 1.8972, 1.8638, 1.953, 1.3022 |
| FGR_ENSG00000000938 | float64 | 0 | 0 | 8432 | 6.4739, 6.4701, 3.8985, 6.4624, 6.2552, 7.2266, 5.4497, 7.8866, 1.5922, 3.3041 |
| CFH_ENSG00000000971 | float64 | 0 | 0 | 8526 | 6.4246, 5.1395, 4.9225, 12.2727, 3.8014, 1.9163, 46.6579, 4.1734, 9.5905, 2.5866 |
| FUCA2_ENSG00000001036 | float64 | 0 | 0 | 8556 | 19.6427, 38.9761, 96.1465, 45.0091, 64.0874, 65.1908, 22.478, 48.1707, 60.7041,… |
| GCLC_ENSG00000001084 | float64 | 0 | 0 | 8491 | 15.3732, 12.4547, 8.7193, 3.6644, 19.0885, 14.7163, 15.0714, 3.3977, 4.8296, 11… |
| NFYA_ENSG00000001167 | float64 | 0 | 0 | 8529 | 16.1345, 26.1409, 10.7576, 46.0836, 33.5226, 16.1067, 26.434, 17.0448, 29.7037,… |
| STPG1_ENSG00000001460 | float64 | 0 | 0 | 8168 | 3.8892, 4.5875, 4.4091, 3.2773, 3.9967, 5.3779, 4.9251, 0.3705, 4.5605, 2.6506 |
| NIPAL3_ENSG00000001461 | float64 | 0 | 0 | 8503 | 13.7918, 12.8765, 8.0975, 8.7597, 16.6779, 17.9768, 15.694, 10.0459, 8.9656, 3.… |
| LAS1L_ENSG00000001497 | float64 | 0 | 0 | 8416 | 14.756, 12.3866, 13.2325, 23.905, 12.6628, 8.7992, 8.1768, 13.7067, 11.959, 6.7… |
| ENPP4_ENSG00000001561 | float64 | 0 | 0 | 8500 | 29.2305, 2.4263, 5.0241, 8.2434, 0.2796, 16.0359, 31.9447, 20.7181, 30.2037, 12… |
| SEMA3F_ENSG00000001617 | float64 | 0 | 0 | 8565 | 37.1089, 36.7767, 37.2977, 32.6849, 20.1338, 131.9063, 2.2846, 3.0071, 14.3277,… |
| CFTR_ENSG00000001626 | float64 | 0 | 0 | 5936 | 0.0, 0.0069, 0.0064, 0.0055, 0.0137, 0.0063, 0.007, 0.0154, 0.0051, 0.0056 |
| ANKIB1_ENSG00000001629 | float64 | 0 | 0 | 8531 | 22.2167, 11.1462, 12.3836, 9.5127, 5.1794, 20.9371, 25.933, 12.775, 52.4008, 19… |
| CYP51A1_ENSG00000001630 | float64 | 0 | 0 | 7864 | 0.0, 0.0165, 2.4339, 0.2285, 3.009, 1.2002, 0.6784, 0.7064, 0.0287, 0.0907 |
| KRIT1_ENSG00000001631 | float64 | 0 | 0 | 7885 | 2.4782, 2.184, 3.6816, 2.419, 2.7642, 3.8613, 3.3956, 2.1417, 2.75, 2.0694 |
| RAD52_ENSG00000002016 | float64 | 0 | 0 | 8328 | 7.6248, 5.8712, 5.7152, 7.1653, 5.9961, 7.8491, 4.3258, 4.3763, 7.438, 4.9403 |
| MYH16_ENSG00000002079 | float64 | 0 | 0 | 3507 | 0.0, 0.0447, 0.0796, 0.012, 0.054, 0.0396, 0.0686, 0.0746, 0.0382, 0.0247 |
| BAD_ENSG00000002330 | float64 | 0 | 0 | 8504 | 12.198, 13.3077, 22.3168, 21.9118, 17.9082, 16.3572, 31.909, 13.2953, 25.0346, … |
| LAP3_ENSG00000002549 | float64 | 0 | 0 | 8567 | 94.7298, 66.891, 78.9952, 20.1527, 56.8799, 36.2681, 102.5134, 58.6564, 67.5254… |
| CD99_ENSG00000002586 | float64 | 0 | 0 | 8584 | 33.6514, 79.3322, 88.2327, 147.1786, 119.254, 179.1019, 85.5985, 138.4623, 92.3… |
| HS3ST1_ENSG00000002587 | float64 | 0 | 0 | 8282 | 0.4401, 0.9772, 0.2286, 0.0, 4.4902, 1.2346, 1.7415, 1.6185, 0.4003, 0.8916 |
| AOC1_ENSG00000002726 | float64 | 0 | 0 | 7604 | 0.0, 0.0336, 0.0764, 0.0789, 0.2578, 0.0367, 0.0159, 0.0502, 0.0588, 0.018 |
| WNT16_ENSG00000002745 | float64 | 0 | 0 | 4383 | 0.0, 0.0213, 0.0392, 0.0412, 0.0167, 0.0208, 0.019, 0.0513, 0.1075, 0.0453 |
| HECW1_ENSG00000002746 | float64 | 0 | 0 | 5029 | 0.0, 0.0049, 0.0224, 0.1119, 0.0086, 0.0299, 0.0145, 0.004, 0.0044, 0.0148 |
| MAD1L1_ENSG00000002822 | float64 | 0 | 0 | 4401 | 0.0, 0.1005, 0.1801, 0.0656, 0.0834, 0.1096, 0.093, 0.137, 0.0469, 0.0961 |
| LASP1_ENSG00000002834 | float64 | 0 | 0 | 8572 | 24.2243, 142.1799, 81.788, 98.0522, 130.6133, 65.8939, 39.5427, 142.2419, 119.5… |
| SNX11_ENSG00000002919 | float64 | 0 | 0 | 8469 | 22.6716, 22.4636, 27.3557, 13.9742, 13.4759, 18.4114, 31.3544, 22.4866, 17.8061… |
| TMEM176A_ENSG00000002933 | float64 | 0 | 0 | 8559 | 39.0635, 51.2884, 3.77, 9.0688, 15.8249, 9.3449, 8.6547, 7.4316, 7.4537, 5.1809 |
| M6PR_ENSG00000003056 | float64 | 0 | 0 | 8567 | 63.5559, 52.6882, 67.7853, 37.4295, 34.6427, 30.4425, 77.0047, 68.6041, 53.61, … |
| KLHL13_ENSG00000003096 | float64 | 0 | 0 | 8198 | 0.0, 0.2844, 0.244, 0.1909, 0.3624, 0.4127, 0.5733, 0.4858, 0.334, 0.2616 |
| CYP26B1_ENSG00000003137 | float64 | 0 | 0 | 8132 | 0.0, 1.3161, 1.7942, 0.9794, 1.8895, 0.4987, 0.8629, 0.4414, 0.6688, 0.7893 |
| ICA1_ENSG00000003147 | float64 | 0 | 0 | 8496 | 23.3557, 0.7976, 41.7017, 6.0934, 3.8226, 2.0808, 1.2881, 2.224, 17.2816, 0.2881 |
| DBNDD1_ENSG00000003249 | float64 | 0 | 0 | 8528 | 25.6338, 15.632, 8.892, 26.9477, 14.8581, 23.8865, 17.4656, 22.8391, 23.2633, 3… |
| ALS2_ENSG00000003393 | float64 | 0 | 0 | 8373 | 7.4072, 7.5793, 8.8739, 8.0396, 6.7677, 11.861, 6.3646, 5.5788, 11.7039, 8.8715 |
| CASP10_ENSG00000003400 | float64 | 0 | 0 | 8391 | 2.9504, 3.8071, 4.1268, 2.0299, 12.7904, 15.0171, 4.6809, 8.9507, 3.8535, 17.51… |
| CFLAR_ENSG00000003402 | float64 | 0 | 0 | 8442 | 7.6329, 12.9175, 10.1016, 11.8923, 19.1319, 12.4972, 20.5562, 12.8334, 7.607, 5… |
| TFPI_ENSG00000003436 | float64 | 0 | 0 | 8356 | 1.4057, 1.0633, 2.0687, 0.7985, 1.7317, 2.3251, 1.7336, 2.1515, 0.7432, 7.0898 |
| NDUFAF7_ENSG00000003509 | float64 | 0 | 0 | 8317 | 10.2148, 7.1972, 10.4013, 9.8002, 9.295, 8.4171, 13.4558, 10.5981, 10.6739, 15.… |
| RBM5_ENSG00000003756 | float64 | 0 | 0 | 8486 | 15.2953, 15.2299, 11.8641, 24.0618, 13.8538, 28.2416, 14.2232, 13.4491, 26.9301… |
| MTMR7_ENSG00000003987 | float64 | 0 | 0 | 6763 | 0.0, 0.4079, 0.2608, 0.3979, 0.3003, 0.4965, 0.5539, 0.2909, 0.3444, 0.3538 |
| SLC7A2_ENSG00000003989 | float64 | 0 | 0 | 8436 | 0.0, 2.7215, 0.3577, 0.4436, 0.2182, 0.4168, 5.5143, 4.6358, 1.2519, 5.1345 |
| ARF5_ENSG00000004059 | float64 | 0 | 0 | 8583 | 157.1268, 91.7967, 138.0465, 187.2233, 120.8111, 120.4395, 105.9563, 101.0092, … |
| SARM1_ENSG00000004139 | float64 | 0 | 0 | 7830 | 0.7547, 0.9974, 0.9679, 0.4652, 3.0077, 1.7517, 0.235, 2.7517, 0.7408, 0.2153 |
| POLDIP2_ENSG00000004142 | float64 | 0 | 0 | 8570 | 104.0203, 133.1069, 112.2444, 139.4053, 169.9432, 164.6759, 290.7722, 168.979, … |
| PLXND1_ENSG00000004399 | float64 | 0 | 0 | 8555 | 29.9809, 13.2905, 68.6725, 23.2894, 18.2649, 14.0681, 14.2935, 7.4212, 53.3477,… |
| AK2_ENSG00000004455 | float64 | 0 | 0 | 8523 | 40.0558, 60.6851, 46.4929, 60.0419, 50.2789, 29.5909, 52.9781, 48.8854, 43.6921… |
| CD38_ENSG00000004468 | float64 | 0 | 0 | 8125 | 0.1752, 0.3236, 0.0495, 0.3888, 0.1904, 0.1364, 0.5868, 0.3395, 0.6441, 0.0 |
| FKBP4_ENSG00000004478 | float64 | 0 | 0 | 8580 | 57.8385, 34.6766, 59.0561, 71.772, 68.9408, 70.8328, 27.3246, 142.8975, 28.9751… |
| KDM1A_ENSG00000004487 | float64 | 0 | 0 | 8558 | 64.4916, 28.1491, 41.9469, 35.7783, 41.8631, 42.3325, 40.5288, 89.2552, 60.0161… |
| RBM6_ENSG00000004534 | float64 | 0 | 0 | 8533 | 17.0904, 16.1932, 13.2214, 30.4384, 29.1329, 31.5892, 27.9502, 22.2979, 14.3752… |
| CAMKK1_ENSG00000004660 | float64 | 0 | 0 | 8366 | 4.5242, 5.7965, 4.7457, 3.9852, 5.6906, 7.5535, 3.403, 1.6622, 2.5905, 4.3662 |
| RECQL_ENSG00000004700 | float64 | 0 | 0 | 8506 | 13.9983, 9.1791, 6.7967, 1.5629, 17.6212, 1.6399, 5.8921, 8.3815, 15.2077, 15.8… |
| VPS50_ENSG00000004766 | float64 | 0 | 0 | 8328 | 6.6535, 4.6478, 10.1718, 5.1555, 7.5967, 5.1284, 8.0434, 8.333, 8.965, 7.9813 |
| HSPB6_ENSG00000004776 | float64 | 0 | 0 | 8126 | 0.0, 1.3781, 0.2431, 1.9365, 0.1915, 5.6067, 0.2971, 0.328, 0.7163, 0.2022 |

(58,287 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (28 rows)</summary>

| cancer_type | count | pct |
|---|---|---|
| Breast Invasive Carcinoma | 1084 | 12.61 |
| Colorectal Adenocarcinoma | 597 | 6.95 |
| Uterine Corpus Endometrial Carcinoma | 528 | 6.14 |
| Kidney Renal Clear Cell Carcinoma | 515 | 5.99 |
| Head and Neck Squamous Cell Carcinoma | 514 | 5.98 |
| Brain Lower Grade Glioma | 514 | 5.98 |
| Thyroid Carcinoma | 500 | 5.82 |
| Lung Squamous Cell Carcinoma | 487 | 5.67 |
| Lung Adenocarcinoma | 462 | 5.37 |
| Prostate Adenocarcinoma | 405 | 4.71 |
| Bladder Urothelial Carcinoma | 396 | 4.61 |
| Liver Hepatocellular Carcinoma | 362 | 4.21 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 300 | 3.49 |
| Glioblastoma Multiforme | 284 | 3.3 |
| Kidney Renal Papillary Cell Carcinoma | 279 | 3.25 |
| Sarcoma | 223 | 2.59 |
| Pheochromocytoma and Paraganglioma | 178 | 2.07 |
| Pancreatic Adenocarcinoma | 151 | 1.76 |
| Testicular Germ Cell Tumors | 149 | 1.73 |
| Thymoma | 120 | 1.4 |
| Skin Cutaneous Melanoma | 103 | 1.2 |
| Mesothelioma | 83 | 0.97 |
| Uveal Melanoma | 80 | 0.93 |
| Adrenocortical Carcinoma | 78 | 0.91 |
| Kidney Chromophobe | 65 | 0.76 |
| Uterine Carcinosarcoma | 57 | 0.66 |
| Lymphoid Neoplasm Diffuse Large B-cell Lymphoma | 48 | 0.56 |
| Cholangiocarcinoma | 34 | 0.4 |

</details>

### Numeric features

<details>
<summary>Show the table (58,345 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| TSPAN6_ENSG00000000003 | 8596 | 52.3351 | 44.9064 | 0.3634 | 769.022 |
| TNMD_ENSG00000000005 | 8596 | 3.8743 | 83.7128 | 0 | 5573.01 |
| DPM1_ENSG00000000419 | 8596 | 98.2014 | 56.1922 | 1.5341 | 992.873 |
| SCYL3_ENSG00000000457 | 8596 | 7.38903 | 4.98034 | 0.1565 | 65.5865 |
| C1orf112_ENSG00000000460 | 8596 | 4.81515 | 4.25379 | 0.0166 | 85.8808 |
| FGR_ENSG00000000938 | 8596 | 11.2297 | 12.4535 | 0.0309 | 231.251 |
| CFH_ENSG00000000971 | 8596 | 47.1704 | 119.767 | 0.0983 | 2327.72 |
| FUCA2_ENSG00000001036 | 8596 | 58.2989 | 34.2964 | 1.2686 | 837.965 |
| GCLC_ENSG00000001084 | 8596 | 24.5721 | 41.1982 | 0.4816 | 862.468 |
| NFYA_ENSG00000001167 | 8596 | 31.6583 | 22.8363 | 1.5385 | 886.907 |
| STPG1_ENSG00000001460 | 8596 | 4.89975 | 3.50499 | 0.0165 | 71.4457 |
| NIPAL3_ENSG00000001461 | 8596 | 20.1941 | 21.0309 | 0.071 | 356.685 |
| LAS1L_ENSG00000001497 | 8596 | 14.9015 | 6.75833 | 0.9063 | 97.3651 |
| ENPP4_ENSG00000001561 | 8596 | 20.9731 | 20.8946 | 0 | 601.716 |
| SEMA3F_ENSG00000001617 | 8596 | 55.6365 | 58.9435 | 0.3391 | 1568.4 |
| CFTR_ENSG00000001626 | 8596 | 9.0486 | 31.8564 | 0 | 971.312 |
| ANKIB1_ENSG00000001629 | 8596 | 31.7818 | 24.9972 | 0.5141 | 894.359 |
| CYP51A1_ENSG00000001630 | 8596 | 2.76643 | 2.96192 | 0 | 57.5175 |
| KRIT1_ENSG00000001631 | 8596 | 3.61057 | 2.25342 | 0.0775 | 118.043 |
| RAD52_ENSG00000002016 | 8596 | 7.93011 | 5.66088 | 0.1141 | 99.4277 |
| MYH16_ENSG00000002079 | 8596 | 0.26439 | 1.29599 | 0 | 57.0366 |
| BAD_ENSG00000002330 | 8596 | 24.4285 | 14.4714 | 0.0489 | 284.295 |
| LAP3_ENSG00000002549 | 8596 | 98.1045 | 68.1 | 1.2358 | 741.581 |
| CD99_ENSG00000002586 | 8596 | 159.451 | 153.885 | 2.5223 | 2067.04 |
| HS3ST1_ENSG00000002587 | 8596 | 7.99846 | 13.6596 | 0 | 291.543 |
| AOC1_ENSG00000002726 | 8596 | 50.7396 | 175.604 | 0 | 7601.36 |
| WNT16_ENSG00000002745 | 8596 | 0.918791 | 7.19322 | 0 | 421.577 |
| HECW1_ENSG00000002746 | 8596 | 0.65581 | 1.99514 | 0 | 101.788 |
| MAD1L1_ENSG00000002822 | 8596 | 0.403173 | 1.26719 | 0 | 37.298 |
| LASP1_ENSG00000002834 | 8596 | 113.772 | 99.0034 | 2.3232 | 3170.83 |
| SNX11_ENSG00000002919 | 8596 | 23.059 | 11.4382 | 1.4027 | 268.313 |
| TMEM176A_ENSG00000002933 | 8596 | 120.138 | 210.253 | 0.1355 | 2093.11 |
| M6PR_ENSG00000003056 | 8596 | 62.2891 | 37.8135 | 0.5208 | 583.997 |
| KLHL13_ENSG00000003096 | 8596 | 6.41742 | 10.3327 | 0 | 244.549 |
| CYP26B1_ENSG00000003137 | 8596 | 6.80395 | 17.1008 | 0 | 570.556 |
| ICA1_ENSG00000003147 | 8596 | 21.5476 | 20.9902 | 0.0726 | 278.733 |
| DBNDD1_ENSG00000003249 | 8596 | 25.2708 | 26.0428 | 0.0147 | 348.64 |
| ALS2_ENSG00000003393 | 8596 | 9.43997 | 4.99478 | 0.4039 | 79.1642 |
| CASP10_ENSG00000003400 | 8596 | 8.49257 | 7.04975 | 0.0634 | 85.602 |
| CFLAR_ENSG00000003402 | 8596 | 14.6727 | 9.43114 | 0.7184 | 116.852 |
| TFPI_ENSG00000003436 | 8596 | 16.8087 | 33.2983 | 0.0167 | 491.533 |
| NDUFAF7_ENSG00000003509 | 8596 | 11.5842 | 5.17359 | 0.8593 | 85.3155 |
| RBM5_ENSG00000003756 | 8596 | 20.6935 | 11.6588 | 0.5962 | 127.886 |
| MTMR7_ENSG00000003987 | 8596 | 1.46667 | 3.11102 | 0 | 137.069 |
| SLC7A2_ENSG00000003989 | 8596 | 37.7507 | 96.5621 | 0 | 1986.93 |
| ARF5_ENSG00000004059 | 8596 | 186.672 | 84.7296 | 8.5193 | 1289.33 |
| SARM1_ENSG00000004139 | 8596 | 2.19185 | 2.07024 | 0 | 20.4898 |
| POLDIP2_ENSG00000004142 | 8596 | 164.237 | 67.1755 | 11.2282 | 967.338 |
| PLXND1_ENSG00000004399 | 8596 | 47.7555 | 41.9104 | 1.8103 | 474.762 |
| AK2_ENSG00000004455 | 8596 | 43.2199 | 19.2868 | 1.8344 | 379.289 |
| CD38_ENSG00000004468 | 8596 | 9.17609 | 19.4225 | 0 | 285.766 |
| FKBP4_ENSG00000004478 | 8596 | 108.477 | 106.709 | 3.777 | 2398.1 |
| KDM1A_ENSG00000004487 | 8596 | 66.2211 | 40.3241 | 1.7439 | 1196.3 |
| RBM6_ENSG00000004534 | 8596 | 34.9278 | 20.2692 | 1.2777 | 189.962 |
| CAMKK1_ENSG00000004660 | 8596 | 7.75084 | 8.94444 | 0.0546 | 176.012 |
| RECQL_ENSG00000004700 | 8596 | 19.1108 | 16.653 | 0.0363 | 625.851 |
| VPS50_ENSG00000004766 | 8596 | 8.97906 | 5.56577 | 0.3008 | 141.815 |
| HSPB6_ENSG00000004776 | 8596 | 16.3495 | 62.623 | 0 | 1703.76 |
| ARHGAP33_ENSG00000004777 | 8596 | 11.28 | 15.0828 | 0.0319 | 247.454 |
| NDUFAB1_ENSG00000004779 | 8596 | 121.145 | 66.7704 | 5.8267 | 940.01 |

(58,285 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| cancer_type | 1 | Breast Invasive Carcinoma | 1084 | 12.61 |
| cancer_type | 2 | Colorectal Adenocarcinoma | 597 | 6.95 |
| cancer_type | 3 | Uterine Corpus Endometrial Carcinoma | 528 | 6.14 |
| cancer_type | 4 | Kidney Renal Clear Cell Carcinoma | 515 | 5.99 |
| cancer_type | 5 | Head and Neck Squamous Cell Carcinoma | 514 | 5.98 |
| site_group | 1 | site AA | 162 | 1.88 |
| site_group | 2 | site BH | 149 | 1.73 |
| site_group | 3 | site DD | 145 | 1.69 |
| site_group | 4 | site CV | 135 | 1.57 |
| site_group | 5 | site BP | 130 | 1.51 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
