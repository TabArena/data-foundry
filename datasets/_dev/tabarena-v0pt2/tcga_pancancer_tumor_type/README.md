---
report_format: data-foundry-report-v2
unique_name: tcga_pancancer_tumor_type
container_format: 2
checksum: v2:b5b33d27cf4a37a38fc413b5466f11589fa65a242af58d547dcde6bcdf71a77f
build: null
build_stale: false
data:
  n_rows: 7846
  n_features: 58314
  dtypes:
    category: 2
    float64: 58314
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
    n_groups: 618
    test_groups_per_fold:
      min: 206
      max: 206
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
    cancer of unknown primary from any hospital, and the data holds 618 sites ([PLACE.several]).
    Each site sent tumours of one type only, and the site shows in the profile (two
    sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types),
    so random patients would test sites the model trained on. Every site is a group
    (the leukaemia, the one type from a single site, left with the other types sequenced
    only at BCGSC). The folds are drawn over the 618 groups (one label each), stratified
    on the type: 206 test sites and 2,041 to 3,135 test tumours a fold, no test site
    in training, and every class in every training and test side; the adrenocortical
    carcinomas, 71 of 78 at one site, train on 3 to 7 tumours in the fold that holds
    that site out, the bile-duct cancers on as few as 9 and the 62 clear-cell kidney
    tumours on 27 to 53. On the first repeat of the 28 types (before the glioblastomas
    and the 50 bp kidney tumours left), holding out sites instead of random patients
    raised a linear model''s log loss (PCA of the 5,000 most variable genes) from
    0.193 to 0.244 and LightGBM''s (2,000 genes) from 0.143 to 0.299. Not held out:
    the sequencing centre, since every test tumour''s centre is in training (curation
    notes), so the scores stay optimistic for another laboratory; and the plates,
    which span sites (92 to 100% of the test tumours share a plate with training;
    111 of the 198 plates hold one type, 3,336 rows). Holding plates out empties classes
    (measured on the 28 types, 8,596 rows): plate and site together are infeasible
    (one connected component of 8,191 rows), folds grouped by plate leave 4 to 6 classes
    out of a fold''s training or test side (log loss 1.45 linear, 1.38 LightGBM),
    and the site folds with the test plates purged from training keep 441 to 687 training
    rows (log loss 15.5 / 15.6). The type call does not lean on the plates: removing
    the training rows that share a test row''s plate raised log loss by about 0.016,
    and its errors go to a class training on the row''s plate no more often than with
    plates permuted (p 0.31 and 0.27), so the plates are kept with a note (curator''s
    decision, 2026-12-09).'
  n_train:
    min: 4711
    max: 5805
  n_test:
    min: 2041
    max: 3135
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
- The four cancer types sequenced only at BCGSC and the glioblastomas are dropped
- The clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped
- The split holds out whole hospital sites
- Genes constant over the shipped rows are dropped
---

# tcga_pancancer_tumor_type

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `cancer_type`, scored with `log_loss` on grouped splits by `site_group`. 7,846 rows and 58,314 features. Source: GOV Website (2018).

Not built yet. The current definition gives checksum `v2:b5b33d27cf4a37a38fc413b5466f11589fa65a242af58d547dcde6bcdf71a77f`.

## In brief

**Question.** Which of 27 cancer types is a tumour, judged from the gene expression of a tumour sample?

**Use case.** A pathologist or oncologist facing a cancer of unknown primary has the biopsy RNA-sequenced and uses the profile to name the most likely cancer type, which sets a site-specific treatment; the source names such cancers as a potential clinical use of its classification (Hoadley et al. 2018, Discussion).

**One row.** The primary tumour of one patient of The Cancer Genome Atlas: 7,846 adult patients of 28 TCGA projects, collected through 618 hospital sites, one RNA-seq profile each (period not stated in the files).

**Predicted.** The TCGA project the tumour was enrolled in: its cancer type as the contributing hospital's pathology diagnosed it (colon and rectum as one colorectal class), a mix of organ and histology, from 1,084 breast carcinomas down to 34 bile-duct cancers.

**Known at prediction time.** The expression of 58,314 genes in the tumour sample (TPM from RNA sequencing), nothing clinical.

**What the test data stands for.** Whole hospital sites are held out, so the test tumours come from hospitals the model has not seen. The sequencing centre is not held out: every test tumour's centre and library type are in training, so the scores stay optimistic for another laboratory.

**Our changes to the source.** We read the GDC's per-sample files instead of the published pan-cancer matrix, batch-corrected over all samples, drop the samples the source's quality review flagged, keep one profile per patient, and drop the tumours whose sequencing route or runs mark their class: the oesophageal, stomach, ovarian and leukaemia tumours (one centre alone), the glioblastomas, and the clear-cell and papillary kidney tumours of the 2011 50 bp runs.

> **Use case fit: approximate (a stand-in with a known gap).** Untreated, pathology-confirmed primaries of high tumour content stand in for metastases of unknown origin: classifiers trained on TCGA primaries reach about 97% top-1 accuracy on them and 73-87% in clinical series. The classes are TCGA projects, some split by histology, with the glioblastomas and most clear-cell kidney tumours gone with their sequencing routes; sites are held out, the laboratory is not.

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
The open-access STAR-Counts files of the GDC (Data Release 46.0, 2026-08-10; listed on 2026-11-08), the
PanCanAtlas sample quality annotations (GDC PanCanAtlas publication page) and the read groups of the RNA-seq
alignments (GDC API, listed on 2026-12-07).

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
# 4. The read groups of the 11,505 RNA-seq alignments of the 33 TCGA projects (listed on 2026-12-07; their
#    metadata is open, the BAM files are not), for the read length of each aliquot; the `data.hits` of every
#    page (size 1000, from 0 to 11000) concatenated into one JSON list:
curl -X POST https://api.gdc.cancer.gov/files -H "Content-Type: application/json" -d '{"filters": {"op": "and", "content": [{"op": "in", "content": {"field": "cases.project.program.name", "value": ["TCGA"]}}, {"op": "in", "content": {"field": "data_type", "value": ["Aligned Reads"]}}, {"op": "in", "content": {"field": "experimental_strategy", "value": ["RNA-Seq"]}}, {"op": "in", "content": {"field": "analysis.workflow_type", "value": ["STAR 2-Pass Genome"]}}]}, "fields": "file_id,cases.samples.portions.analytes.aliquots.submitter_id,analysis.metadata.read_groups.read_group_name,analysis.metadata.read_groups.read_length,analysis.metadata.read_groups.is_paired_end", "format": "JSON", "size": 1000, "from": 0, "sort": "file_id:asc"}'
#    -> gdc_read_groups_tcga_rnaseq.json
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
| rows x columns | 7,846 x 58,316 |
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

The first 5 of 7,846 rows of the final frame (random rows: the frame is shuffled); 12 of 58,316 columns, the target first. Cells are cut at 40 characters.

| cancer_type | TSPAN6_ENSG00000000003 | TNMD_ENSG00000000005 | DPM1_ENSG00000000419 | SCYL3_ENSG00000000457 | C1orf112_ENSG00000000460 | FGR_ENSG00000000938 | CFH_ENSG00000000971 | FUCA2_ENSG00000001036 | GCLC_ENSG00000001084 | NFYA_ENSG00000001167 | STPG1_ENSG00000001460 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Prostate Adenocarcinoma | 39.8115 | 0.0417 | 93.49 | 10.3783 | 4.6893 | 6.6949 | 6.4921 | 41.7745 | 31.892 | 47.0461 | 8.7835 |
| Breast Invasive Carcinoma | 87.9124 | 0.682 | 126.636 | 19.4169 | 5.3437 | 8.5628 | 21.1141 | 39.1546 | 14.2409 | 45.2884 | 5.113 |
| Breast Invasive Carcinoma | 72.2034 | 1.6278 | 93.7501 | 17.4957 | 9.374 | 6.2031 | 11.529 | 28.9469 | 16.6185 | 100.147 | 7.2501 |
| Cervical Squamous Cell Carcinoma and En… | 36.707 | 0 | 92.049 | 2.7564 | 5.0339 | 7.1357 | 40.722 | 88.2068 | 9.1318 | 26.684 | 7.7486 |
| Prostate Adenocarcinoma | 73.7327 | 0.2071 | 68.9567 | 9.5827 | 2.9445 | 11.2089 | 24.9877 | 53.7329 | 28.3525 | 33.7521 | 7.2289 |

## Curation notes

We start with the GDC's open-access STAR-Counts gene expression files of the 33 TCGA projects (one file per RNA aliquot, GENCODE v36, Data Release 46.0), with the PanCanAtlas sample quality annotations (`merged_sample_quality_annotations.tsv`).

- Prediction point: a tumour sample has been RNA-sequenced, and the model names its cancer type from the expression profile alone; no clinical field (sex, age, site of the biopsy) enters. The source names cancers of unknown primary as the clinical use of its classification (Hoadley et al. 2018, Discussion).
- Source: the data are the GDC's per-sample STAR-Counts files of Data Release 46.0 (`tpm_unstranded`, GENCODE v36); the task, the 33 TCGA cancer types of one primary tumour each, is that of Hoadley et al. (2018, Cell). The PanCanAtlas published the 33-type collection as one resource (Hoadley et al. 2018), hence the year; its RNA matrix (`EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv`) was batch-corrected with EB++ over all samples, sequencing centres and platforms included (STAR Methods, "RNA Data Batch Correction"), a transductive transform. We read the GDC's per-sample re-quantification instead: STAR alignment and counts of every aliquot on its own, released by the GDC in 2022.
- Rows: the GDC files of a primary tumour, TCGA sample type 01 (solid) or 03 (the leukaemia's blood): 10,308 files of 10,122 patients. Normals, metastases (most melanomas: SKCM keeps 103 primaries), recurrences and second primaries are not the task's sample, so the GDC's sample type filters the files (`PRIMARY_SAMPLE_TYPES`). This filter is why the melanoma class is small: most TCGA melanomas are metastases. The rows are a selection against the use case (`Selection Bias` on the record): untreated primaries of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis whose origin no one could find; the 394 metastatic files the filter drops are 368 melanomas and 26 others.
- Dropped, by the source's own quality flags in the PanCanAtlas annotations (decision table): 183 files marked `Do_not_use` (a prior malignancy or its treatment, a sample outside the study protocol such as pancreatic neuroendocrine tumours in PAAD, failed expression QC) and 221 more that the TCGA working groups' pathology review excluded (`AWG_excluded_because_of_pathology`: 73 prostate samples with degraded RNA, 39 lung tumours without a clear adenocarcinoma or squamous histology, sarcomas of another type, tumours that did not arise in the organ). Their label or their RNA is in doubt by the source's own review; 398 patients leave.
- One row per patient: 145 patients have two or three primary files (another vial, portion or sequencing run of the same tumour); copies of one tumour across the split would leak (LEAK-17), and the use case is one profile per tumour. We keep the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R, the newest plate (`one_file_per_patient`). 9,724 patients.
- Dropped, the four cancer types sequenced only at BCGSC (`BCGSC_ONLY`, decision table; curator's decision, 2026-12-03): 1,128 tumours, oesophageal 173, stomach 388, ovarian 416 and the leukaemia's 151. BCGSC sequenced every tumour of these types (but 5 ovarian ones) and no tumour of another type, so their sequencing route marks whole classes. Models recognise that route in tissues they never saw from BCGSC: a centre classifier trained on the other classes told held-out oesophageal and stomach tumours from their held-out UNC neighbours at ROC AUC 1.000 (a placebo split of UNC classes: median 0.48), and the type model's errors stayed on the centre's side (most errors of these classes went to another BCGSC class, the oesophageal squamous carcinomas to stomach rather than to the other squamous cancers). No tumour of the four types was sequenced elsewhere to align the route, and the source's EB++ correction is fitted on all rows (LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39). The leukaemia, the one type from a single site, leaves with them. 8,596 rows.
- Dropped, the glioblastomas (`OWN_ROUTE`, decision table; curator's decision, 2026-12-07): 284 tumours. None went through UNC's poly-A route of the lower-grade gliomas, their neighbour (512 of 514 at 48 bp paired-end): 155 came from the Broad Institute (76 bp paired-end), 128 from a 2024 total-RNA re-sequencing at UNC (Ribo-Zero libraries on a NovaSeq) and 1 from another centre. A logistic-regression signature of "not the standard route", learned on the other 26 types with neither glioma in training, told the Broad glioblastomas from the lower-grade gliomas at ROC AUC 0.9998 and the total-RNA ones at 0.996 (10 random site halves posing as the route: medians 0.49 and 0.58, none as far), and models use it: trained without the Broad glioblastomas, a linear model and LightGBM called 150 of the 155 lower-grade glioma, against 9 and 24 when as many random glioblastomas left training. The route cannot be aligned (no per-sample correction; the source's EB++ is fitted on all rows, LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39), as for the BCGSC types. The glioma grade call leaves with them. 8,312 rows.
- Dropped, the clear-cell and papillary kidney tumours of UNC's 2011 runs with 50 bp reads (`RUN_50BP_TYPES`, decision table; curator's decision, 2026-12-07): 466 tumours, 453 clear-cell and 13 papillary. The read length is that of the read groups of each aliquot's RNA-seq alignment on the GDC (`gdc_read_groups_tcga_rnaseq.json`, one length per file); the step runs after one file per patient. 453 of the 515 clear-cell tumours came from those runs, against 13 of the 279 papillary and none of the 65 chromophobe tumours. A signature of the 50 bp runs learned in breast, lung, head-and-neck and liver tumours told clear-cell from papillary and chromophobe tumours at ROC AUC 0.94 (10 random site halves: median 0.40, none as far), and models use it: trained without the 453, they called them papillary 73 (linear) and 88 (LightGBM) times, against 29 and 62 when as many random clear-cell tumours left training, and 31% of the 13 papillary tumours of those runs were misclassified (linear) against 7% of the papillary tumours at 48 bp. Dropping both sides of the pair removes the run batch from the kidney pair; 62 clear-cell tumours stay (54 at 48 bp, 7 at 45 bp, 1 at 76 bp). 7,846 rows.
- Features: the TPM of every GENCODE v36 gene in the file (`tpm_unstranded`, which sums to one million in every file: a per-sample scale, LEAK-30 does not apply), named `<gene name>_<Ensembl id>`, as published, not logged or filtered (a log or a cut of near-zero genes is the model's choice, and the raw TPM loses nothing); STAR's four alignment counters are no genes. We drop the 2,346 genes that are zero in every shipped tumour (the 44 Y-chromosome copies of the pseudo-autosomal genes among them); no gene copies another, so 58,314 genes ship, 46% of the cells zero. Width is no reason to cut further (CLEAN-22). Every file writes the TPM with four decimals, alike at every sequencing centre (trailing zeros dropped: 90% of the non-zero values show 4 decimals, 9% 3, 0.9% 2, at each centre), so the leak probe's number-format score (macro ROC AUC 0.994) reads which genes are zero, not how a file was written: a zero / non-zero indicator of 2,000 random genes alone scored 0.998 under the site folds (measured with the four BCGSC types still in).
- Target: the TCGA project as the GDC names it, with colon (COAD) and rectum (READ) adenocarcinomas merged into one colorectal class (`CANCER_TYPES`): 27 classes, from 1,084 breast carcinomas down to 34 cholangiocarcinomas (48 lymphomas, 57 carcinosarcomas, 62 clear-cell and 65 chromophobe kidney tumours). Colon and rectum are one class because the two are told apart mostly by the hospital site, not the tumour (pair ROC AUC 0.78 with random patients, 0.58 with sites held out; 6% of the rows carried 23 to 30% of a linear model's log loss), TCGA studied them as one colorectal cancer and the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal. The project is the cancer type the contributing hospital's pathology diagnosed at enrolment, so it mixes organ and histology: three kidney types, two lung types, one glioma type (the lower-grade gliomas), cervical squamous carcinomas with endocervical adenocarcinomas.
- Potential leak, kept on purpose: the read layout of UNC's runs still differs by class. With the BCGSC types and the glioblastomas dropped (above), UNC sequenced every shipped tumour with poly-A libraries, but 2 lung tumours of the 2024 total-RNA re-sequencing, so no shipped type has a sequencing route of its own. The runs differ in read length and layout: 76 bp single-end reads only in the endometrial and colorectal tumours (603 rows), 50 bp paired-end runs mostly in the breast and lung squamous tumours (1,010 of the 1,065 rows; the kidney ones of those runs are dropped, above); the source removed such effects with EB++ over all samples (STAR Methods), which we do not use (LEAK-30), and no per-sample correction exists. The route marks live in the gene types a poly-A library captures badly: the small non-polyadenylated RNAs alone (snRNA, snoRNA, miRNA, rRNA and the like) told the two glioblastoma routes apart at ROC AUC 0.994, the replication histones alone at 0.998. Kept with this note (curator's decision, 2026-12-09): 355 of the 528 endometrial and 248 of the 597 colorectal tumours were sequenced 76 bp single-end, and no tumour of another type was. The route is recognised across classes: within either class single-end and paired-end separate at ROC AUC 1.00, and a signature learned in the colorectal tumours separates the endometrial tumours from the carcinosarcomas at 0.92 and from the cervical tumours at 0.86 (0 of 10 placebos as far). Models use it little: trained without one class's single-end tumours, that class's recall falls by 0.01 to 0.04, and the colorectal tumours lost go to the endometrial class, the other single-end type, not to a tissue neighbour. We keep them because the route is TCGA-wide (UNC sequenced every shipped type centrally), so it crosses the sites and the site split cannot hold it out; models use it little and not between neighbouring classes; the 50 bp batches are kept the same way (below); and dropping the single-end tumours would cost 603 rows (67% of the endometrial, 42% of the colorectal tumours). The 50 bp batches of the lung squamous (213) and breast (797) tumours are recognisable within the class (ROC AUC 0.98 and 0.99), but training without them moves their recall by at most 0.03, in either direction (lung squamous 0.87 / 0.90 linear, 0.88 / 0.87 LightGBM, without / with them); for the lung pair (213 squamous tumours at 50 bp against 4 adenocarcinomas) only this model-use test was run, not the cross-class signature test that decided the kidney batch (above).
- Tissue source site and plate: each of the 618 sites sent tumours of one type, and the site shows in the profile (two sites of one type told apart at a median ROC AUC of 0.73), so the split holds out whole sites (`site_group`, splits comment). The sequencing plates are a second such batch, which the site split does not hold out: 111 of the 198 plates hold one type (3,336 rows, 43%), the adrenocortical, bile-duct, carcinosarcoma and uveal melanoma tumours each sit on one plate, two plates of one type from one site are told apart at a median ROC AUC of 0.81 (0.55 with the plates shuffled; 153 pairs), and plates span sites, so 92 to 100% of a test fold's tumours share their plate with a training tumour. Kept with this note (curator's decision, 2026-12-09; measured on the 28 types, 8,596 rows, before the glioblastomas and the 50 bp kidney tumours left): the type call's errors do not follow plates, 9.4% (linear) and 8.7% (LightGBM) of errors go to a class that trains on the test row's plate, against 8.6% and 7.5% with plates permuted (p 0.31 and 0.27); removing the training rows that share a test row's plate (7,751 matched rows, classes kept) raises log loss only from 0.233 to 0.249 (linear) and from 0.170 to 0.187 (LightGBM), about 0.016. A plate signature carried to another type separates its plates at a median ROC AUC of 0.70, and for the classes held on one plate a signature learned from the plate's other types ranks the class against its neighbours at 0.92 (mesothelioma), 0.85 (uveal melanoma), 0.72 (carcinosarcoma) and 0.63 (bile duct, inside the placebo spread). Every split that holds plates out empties classes (splits comment).
- Metric: the multiclass fallback `log_loss`. Macro ROC AUC saturates (0.998 to 0.999 for a linear model), log loss still spreads model families; for a pathologist, top-1 and top-3 accuracy are the readings the tissue-of-origin field reports, and both follow from the predicted probabilities.
- Note: `treehouse_pediatric_tumor_type` re-quantifies 9,806 TCGA datasets of the same tumours (TOIL/RSEM); only its paediatric cut ships, which shares 366 TCGA tumours with this task under other labels (record assessment of 2026-11-08), so the two are distinct tasks. The TCGA records with other targets on the same tumours (`tcga_lung_histology`, `tcga_kidney_cancers`, `tcga_coad_molecular_subtype`, `sarcoma`) are distinct tasks too.
- Time basis: UnseenGroup (Andrej, 2026-12-03; `ForcedIIDFromGrouped` before): the use case is a cancer of unknown primary from any hospital, so whole tissue source sites (the hospital that sent the tumour) are held out: 618 sites, each of one cancer type. The cancer type does not change once the pathology is read and the profiles were measured on banked specimens, so time plays no role. Not tested: another sequencing laboratory, since every test tumour's centre is in training (the four types sequenced only at BCGSC and the glioblastomas, sequenced on a route of their own, are dropped).

## Splits

Repeated 3-fold cross-validation over the groups of `site_group` (one label each), stratified on `cancer_type`: 20 repeat(s) x 3 folds, 60 splits, the repeats set by the 618 groups (SPLIT-33).

Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of the split tree (curator's decision, 2026-12-03, Andrej): the use case types a cancer of unknown primary from any hospital, and the data holds 618 sites ([PLACE.several]). Each site sent tumours of one type only, and the site shows in the profile (two sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types), so random patients would test sites the model trained on. Every site is a group (the leukaemia, the one type from a single site, left with the other types sequenced only at BCGSC). The folds are drawn over the 618 groups (one label each), stratified on the type: 206 test sites and 2,041 to 3,135 test tumours a fold, no test site in training, and every class in every training and test side; the adrenocortical carcinomas, 71 of 78 at one site, train on 3 to 7 tumours in the fold that holds that site out, the bile-duct cancers on as few as 9 and the 62 clear-cell kidney tumours on 27 to 53. On the first repeat of the 28 types (before the glioblastomas and the 50 bp kidney tumours left), holding out sites instead of random patients raised a linear model's log loss (PCA of the 5,000 most variable genes) from 0.193 to 0.244 and LightGBM's (2,000 genes) from 0.143 to 0.299. Not held out: the sequencing centre, since every test tumour's centre is in training (curation notes), so the scores stay optimistic for another laboratory; and the plates, which span sites (92 to 100% of the test tumours share a plate with training; 111 of the 198 plates hold one type, 3,336 rows). Holding plates out empties classes (measured on the 28 types, 8,596 rows): plate and site together are infeasible (one connected component of 8,191 rows), folds grouped by plate leave 4 to 6 classes out of a fold's training or test side (log loss 1.45 linear, 1.38 LightGBM), and the site folds with the test plates purged from training keep 441 to 687 training rows (log loss 15.5 / 15.6). The type call does not lean on the plates: removing the training rows that share a test row's plate raised log loss by about 0.016, and its errors go to a class training on the row's plate no more often than with plates permuted (p 0.31 and 0.27), so the plates are kept with a note (curator's decision, 2026-12-09).

20 repeat(s) x 3 fold(s) with seed 4267; train 4,711 to 5,805 rows, test 2,041 to 3,135 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 60 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 5162 | 2684 |
| 0 | 1 | 5054 | 2792 |
| 0 | 2 | 5476 | 2370 |
| 1 | 0 | 5302 | 2544 |
| 1 | 1 | 5272 | 2574 |
| 1 | 2 | 5118 | 2728 |
| 2 | 0 | 5105 | 2741 |
| 2 | 1 | 5300 | 2546 |
| 2 | 2 | 5287 | 2559 |
| 3 | 0 | 5163 | 2683 |
| 3 | 1 | 5492 | 2354 |
| 3 | 2 | 5037 | 2809 |
| 4 | 0 | 5495 | 2351 |
| 4 | 1 | 5363 | 2483 |
| 4 | 2 | 4834 | 3012 |
| 5 | 0 | 5286 | 2560 |
| 5 | 1 | 5204 | 2642 |
| 5 | 2 | 5202 | 2644 |
| 6 | 0 | 5349 | 2497 |
| 6 | 1 | 5135 | 2711 |
| 6 | 2 | 5208 | 2638 |
| 7 | 0 | 5194 | 2652 |
| 7 | 1 | 5060 | 2786 |
| 7 | 2 | 5438 | 2408 |
| 8 | 0 | 5163 | 2683 |
| 8 | 1 | 5339 | 2507 |
| 8 | 2 | 5190 | 2656 |
| 9 | 0 | 5223 | 2623 |
| 9 | 1 | 5119 | 2727 |
| 9 | 2 | 5350 | 2496 |
| 10 | 0 | 5160 | 2686 |
| 10 | 1 | 4956 | 2890 |
| 10 | 2 | 5576 | 2270 |
| 11 | 0 | 4711 | 3135 |
| 11 | 1 | 5734 | 2112 |
| 11 | 2 | 5247 | 2599 |
| 12 | 0 | 5110 | 2736 |
| 12 | 1 | 4777 | 3069 |
| 12 | 2 | 5805 | 2041 |
| 13 | 0 | 5243 | 2603 |
| 13 | 1 | 5230 | 2616 |
| 13 | 2 | 5219 | 2627 |
| 14 | 0 | 5368 | 2478 |
| 14 | 1 | 5005 | 2841 |
| 14 | 2 | 5319 | 2527 |
| 15 | 0 | 5272 | 2574 |
| 15 | 1 | 5211 | 2635 |
| 15 | 2 | 5209 | 2637 |
| 16 | 0 | 5787 | 2059 |
| 16 | 1 | 5055 | 2791 |
| 16 | 2 | 4850 | 2996 |
| 17 | 0 | 5202 | 2644 |
| 17 | 1 | 5188 | 2658 |
| 17 | 2 | 5302 | 2544 |
| 18 | 0 | 5184 | 2662 |
| 18 | 1 | 5449 | 2397 |
| 18 | 2 | 5059 | 2787 |
| 19 | 0 | 5409 | 2437 |
| 19 | 1 | 5077 | 2769 |
| 19 | 2 | 5206 | 2640 |

</details>

## Group structure

One group is a tissue source site, the hospital that sent the tumour (TCGA barcode characters 6-7; 618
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
| groups | 618 |
| rows per group (min / median / max) | 1 / 5.0 / 162 |
| largest group | 2.1% of the rows |
| test groups per fold | 206 |
| groups of two or more rows with a single label | 100.0% |
| nearest neighbour in the same group | 14.6% of the rows (chance: 0.6%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.08) |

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
| glioblastomas (none on the lower-grade gliomas' sequencing route), dropped | 284 | 284 |
| clear-cell and papillary kidney tumours of the 2011 runs with 50 bp reads, drop… | 466 | 466 |
| shipped rows | 7846 | 7846 |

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

### 3. The four cancer types sequenced only at BCGSC and the glioblastomas are dropped

UNC sequenced 28 of the 33 types. BCGSC sequenced every oesophageal, stomach and leukaemia tumour and all but 5 ovarian tumours, and no tumour of another type; models recognise that route in tissues they never saw from BCGSC and it cannot be aligned, so the four types leave (curator's decision, 2026-12-03). No glioblastoma went through UNC's poly-A route of the lower-grade gliomas (Broad Institute 155, a 2024 total-RNA re-sequencing at UNC 128, one other); a route signature learned in the other types tells them from the lower-grade gliomas and models use it, so they leave too (curator's decision, 2026-12-07).

| cancer type | BCGSC | Broad Institute | UNC | UNC, 2024 total-RNA re-sequencing | other | shipped |
|---|---|---|---|---|---|---|
| Acute Myeloid Leukemia | 151 | 0 | 0 | 0 | 0 | no (dropped) |
| Esophageal Carcinoma | 173 | 0 | 0 | 0 | 0 | no (dropped) |
| Glioblastoma Multiforme | 0 | 155 | 0 | 128 | 1 | no (dropped) |
| Lung Adenocarcinoma | 0 | 0 | 461 | 1 | 0 | yes |
| Lung Squamous Cell Carcinoma | 0 | 0 | 486 | 1 | 0 | yes |
| Ovarian Serous Cystadenocarcinoma | 411 | 0 | 0 | 5 | 0 | no (dropped) |
| Stomach Adenocarcinoma | 388 | 0 | 0 | 0 | 0 | no (dropped) |

### 4. The clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped

Most clear-cell kidney tumours were sequenced in UNC's 2011 runs with 50 bp reads, few papillary and no chromophobe ones (read length from the GDC read groups of each aliquot's alignment). A signature of the 50 bp runs learned outside the kidney tells clear-cell from papillary and chromophobe tumours, and models use it on that pair, so the tumours of those runs leave on both sides of the pair (curator's decision, 2026-12-07).

| cancer type | 45 bp reads | 48 bp reads | 50 bp reads | 76 bp reads | dropped |
|---|---|---|---|---|---|
| Kidney Chromophobe | 0 | 64 | 0 | 1 | 0 |
| Kidney Renal Clear Cell Carcinoma | 7 | 54 | 453 | 1 | 453 |
| Kidney Renal Papillary Cell Carcinoma | 0 | 266 | 13 | 0 | 13 |

### 5. The split holds out whole hospital sites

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
| Testicular Germ Cell Tumors | 149 | 15 | 79 |
| Skin Cutaneous Melanoma | 103 | 16 | 45 |
| Kidney Renal Clear Cell Carcinoma | 62 | 18 | 12 |
| Pheochromocytoma and Paraganglioma | 178 | 18 | 46 |
| Thymoma | 120 | 19 | 24 |
| Thyroid Carcinoma | 500 | 22 | 90 |
| Pancreatic Adenocarcinoma | 151 | 25 | 36 |
| Brain Lower Grade Glioma | 514 | 26 | 103 |
| Head and Neck Squamous Cell Carcinoma | 514 | 28 | 135 |
| Uterine Corpus Endometrial Carcinoma | 528 | 30 | 77 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 300 | 31 | 64 |
| Prostate Adenocarcinoma | 405 | 31 | 85 |
| Sarcoma | 223 | 33 | 109 |
| Kidney Renal Papillary Cell Carcinoma | 266 | 33 | 33 |
| Lung Adenocarcinoma | 462 | 33 | 83 |
| Bladder Urothelial Carcinoma | 396 | 35 | 50 |
| Lung Squamous Cell Carcinoma | 487 | 35 | 50 |
| Liver Hepatocellular Carcinoma | 362 | 37 | 145 |
| Colorectal Adenocarcinoma | 597 | 37 | 162 |
| Breast Invasive Carcinoma | 1084 | 40 | 149 |

### 6. Genes constant over the shipped rows are dropped

A gene with zero TPM in every shipped tumour carries nothing; no gene copies another exactly.

| step | columns |
|---|---|
| genes in a GENCODE v36 file | 60660 |
| constant over the shipped rows or a copy, dropped | 2345 |
| features kept | 58315 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 457,547,336 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 457,547,336 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (58,316 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cancer_type | category | 0 | 0 | 27 | Breast Invasive Carcinoma, Colorectal Adenocarcinoma, Uterine Corpus Endometria… |
| site_group | category | 0 | 0 | 618 | site AA, site BH, site DD, site CV, site DX, site HT, site A2, site E2, site DJ… |
| TSPAN6_ENSG00000000003 | float64 | 0 | 0 | 7828 | 35.297, 44.4657, 22.1001, 23.7145, 44.8978, 30.2733, 44.3362, 21.4297, 7.5965, … |
| TNMD_ENSG00000000005 | float64 | 0 | 0 | 3991 | 0.0, 0.0406, 0.0421, 0.0434, 0.0447, 0.0342, 0.0391, 0.039, 0.0364, 0.0467 |
| DPM1_ENSG00000000419 | float64 | 0 | 0 | 7819 | 96.0336, 114.0108, 36.2534, 86.0747, 115.4859, 88.8471, 84.5736, 153.843, 47.78… |
| SCYL3_ENSG00000000457 | float64 | 0 | 0 | 7609 | 4.2231, 4.8063, 8.3877, 8.6113, 5.6452, 5.3093, 1.7212, 5.5887, 4.9552, 5.2913 |
| C1orf112_ENSG00000000460 | float64 | 0 | 0 | 7552 | 2.5497, 1.8972, 4.0413, 6.2058, 1.9876, 2.1636, 1.8677, 1.8638, 3.2071, 2.1325 |
| FGR_ENSG00000000938 | float64 | 0 | 0 | 7705 | 3.8985, 6.4701, 6.4739, 7.3831, 6.9446, 1.4889, 21.1725, 3.6424, 7.0591, 8.8212 |
| CFH_ENSG00000000971 | float64 | 0 | 0 | 7785 | 18.6769, 33.5935, 4.9225, 2.5866, 9.5905, 0.6245, 2.4253, 5.7535, 9.0145, 2.5494 |
| FUCA2_ENSG00000001036 | float64 | 0 | 0 | 7810 | 29.3271, 22.478, 38.7013, 28.3513, 62.5571, 60.7041, 38.9761, 72.1457, 57.2586,… |
| GCLC_ENSG00000001084 | float64 | 0 | 0 | 7761 | 15.3732, 12.4547, 15.6736, 17.0126, 10.6876, 4.8296, 15.824, 14.4118, 9.8036, 2… |
| NFYA_ENSG00000001167 | float64 | 0 | 0 | 7786 | 34.8769, 17.0448, 18.2923, 22.7168, 20.1775, 26.4746, 25.3589, 37.4213, 24.1396… |
| STPG1_ENSG00000001460 | float64 | 0 | 0 | 7490 | 6.9798, 4.5605, 3.6324, 4.3409, 6.5378, 2.4599, 4.4091, 4.7305, 4.9251, 3.8892 |
| NIPAL3_ENSG00000001461 | float64 | 0 | 0 | 7767 | 55.3852, 12.6398, 7.3598, 17.9768, 8.0975, 7.8483, 10.0033, 11.6518, 2.1095, 10… |
| LAS1L_ENSG00000001497 | float64 | 0 | 0 | 7695 | 14.756, 12.3866, 7.4176, 8.3582, 19.2379, 15.7133, 18.3565, 13.9659, 12.3301, 1… |
| ENPP4_ENSG00000001561 | float64 | 0 | 0 | 7763 | 27.1765, 1.377, 1.03, 3.3622, 0.0, 7.0804, 7.6097, 12.2791, 18.9465, 5.423 |
| SEMA3F_ENSG00000001617 | float64 | 0 | 0 | 7823 | 20.0311, 26.296, 28.2531, 12.8906, 26.7923, 37.1089, 32.6849, 36.7767, 40.1176,… |
| CFTR_ENSG00000001626 | float64 | 0 | 0 | 5459 | 0.0, 0.0069, 0.0064, 0.0055, 0.0137, 0.0154, 0.007, 0.0063, 0.0051, 0.0056 |
| ANKIB1_ENSG00000001629 | float64 | 0 | 0 | 7791 | 22.2167, 10.5302, 19.8326, 34.031, 25.2102, 12.3836, 36.9234, 22.3737, 53.7253,… |
| CYP51A1_ENSG00000001630 | float64 | 0 | 0 | 7222 | 0.0, 0.2285, 2.4339, 0.0165, 0.2433, 1.096, 1.7947, 1.2422, 0.6352, 2.2442 |
| KRIT1_ENSG00000001631 | float64 | 0 | 0 | 7262 | 2.4782, 3.114, 3.4338, 3.1005, 3.7013, 2.7642, 2.3076, 2.4686, 2.419, 3.4357 |
| RAD52_ENSG00000002016 | float64 | 0 | 0 | 7618 | 7.6248, 5.7152, 5.9961, 7.1653, 3.9063, 8.3692, 7.9375, 10.0558, 5.4437, 6.2586 |
| MYH16_ENSG00000002079 | float64 | 0 | 0 | 3325 | 0.0, 0.0796, 0.0447, 0.012, 0.054, 0.0678, 0.0247, 0.0403, 0.042, 0.0179 |
| BAD_ENSG00000002330 | float64 | 0 | 0 | 7774 | 12.198, 34.3808, 17.2108, 24.859, 20.0586, 19.8983, 10.8621, 13.2953, 24.3469, … |
| LAP3_ENSG00000002549 | float64 | 0 | 0 | 7820 | 46.3045, 21.4454, 34.7203, 80.8479, 36.2681, 106.2517, 94.7298, 20.1527, 71.962… |
| CD99_ENSG00000002586 | float64 | 0 | 0 | 7838 | 93.1644, 119.254, 85.5985, 92.3113, 33.6514, 138.4623, 79.3322, 48.1958, 67.513… |
| HS3ST1_ENSG00000002587 | float64 | 0 | 0 | 7574 | 1.2346, 0.2286, 0.4401, 1.6185, 0.0, 1.7415, 4.4902, 0.9772, 2.1832, 0.4979 |
| AOC1_ENSG00000002726 | float64 | 0 | 0 | 6981 | 0.0, 0.0336, 0.0367, 0.0764, 0.0789, 0.2578, 0.1103, 0.0581, 0.0173, 0.0159 |
| WNT16_ENSG00000002745 | float64 | 0 | 0 | 4124 | 0.0, 0.0213, 0.019, 0.0208, 0.0392, 0.0167, 0.0412, 0.0453, 0.0513, 0.0418 |
| HECW1_ENSG00000002746 | float64 | 0 | 0 | 4667 | 0.0, 0.0049, 0.0086, 0.0224, 0.0145, 0.004, 0.0148, 0.0299, 0.0044, 0.1119 |
| MAD1L1_ENSG00000002822 | float64 | 0 | 0 | 4109 | 0.0, 0.1005, 0.0834, 0.0469, 0.093, 0.0961, 0.1801, 0.0656, 0.1126, 0.0776 |
| LASP1_ENSG00000002834 | float64 | 0 | 0 | 7829 | 149.3801, 24.2243, 81.788, 91.7394, 39.5427, 59.9234, 80.3881, 64.0699, 119.506… |
| SNX11_ENSG00000002919 | float64 | 0 | 0 | 7731 | 27.3557, 22.4636, 22.6716, 31.4382, 17.7521, 24.775, 22.4081, 13.4759, 24.5213,… |
| TMEM176A_ENSG00000002933 | float64 | 0 | 0 | 7811 | 9.7064, 12.2936, 4.2789, 4.0889, 7.8811, 11.3389, 8.6401, 47.6031, 7.4537, 19.7… |
| M6PR_ENSG00000003056 | float64 | 0 | 0 | 7821 | 54.9245, 53.61, 41.2606, 9.5013, 37.4295, 65.1144, 46.7376, 42.6437, 63.5559, 3… |
| KLHL13_ENSG00000003096 | float64 | 0 | 0 | 7470 | 0.0, 0.244, 0.2844, 1.5169, 0.158, 0.2616, 0.2134, 0.5083, 0.1909, 0.1535 |
| CYP26B1_ENSG00000003137 | float64 | 0 | 0 | 7461 | 0.0, 1.3161, 1.2228, 0.4414, 0.9935, 1.1533, 1.192, 0.9967, 0.0601, 0.1712 |
| ICA1_ENSG00000003147 | float64 | 0 | 0 | 7763 | 23.3557, 47.1096, 14.9289, 41.7017, 16.3426, 10.6448, 0.4804, 5.4141, 4.932, 44… |
| DBNDD1_ENSG00000003249 | float64 | 0 | 0 | 7788 | 11.9193, 3.2193, 6.2545, 10.454, 9.3966, 6.2106, 10.3668, 12.2837, 3.6556, 2.06… |
| ALS2_ENSG00000003393 | float64 | 0 | 0 | 7655 | 7.5793, 8.0396, 8.8739, 6.7677, 3.9884, 9.5699, 10.9432, 4.7816, 8.0539, 8.9483 |
| CASP10_ENSG00000003400 | float64 | 0 | 0 | 7667 | 2.0299, 4.1268, 3.8071, 1.0727, 4.774, 17.5198, 5.1451, 8.2281, 3.0214, 7.9998 |
| CFLAR_ENSG00000003402 | float64 | 0 | 0 | 7714 | 8.1543, 14.7932, 8.4125, 12.6494, 9.18, 10.1016, 8.9671, 12.4654, 10.2915, 6.64… |
| TFPI_ENSG00000003436 | float64 | 0 | 0 | 7619 | 2.0687, 0.7985, 2.3251, 1.0633, 1.4057, 1.7317, 2.9773, 0.4619, 1.4905, 3.7781 |
| NDUFAF7_ENSG00000003509 | float64 | 0 | 0 | 7612 | 10.2148, 9.295, 10.5981, 7.1972, 8.4171, 10.4013, 7.5527, 12.8563, 6.5156, 10.0… |
| RBM5_ENSG00000003756 | float64 | 0 | 0 | 7755 | 16.8387, 26.6596, 15.1925, 13.2268, 19.2076, 24.7409, 15.2953, 26.424, 22.4804,… |
| MTMR7_ENSG00000003987 | float64 | 0 | 0 | 6214 | 0.0, 0.4079, 0.3979, 0.2608, 0.3003, 0.2909, 0.4965, 0.3538, 0.367, 0.4828 |
| SLC7A2_ENSG00000003989 | float64 | 0 | 0 | 7704 | 0.4436, 2.7215, 0.3577, 0.4168, 0.0, 0.2182, 0.3005, 0.6488, 0.2741, 0.3502 |
| ARF5_ENSG00000004059 | float64 | 0 | 0 | 7836 | 156.4837, 157.1268, 209.6977, 101.0092, 138.0465, 178.5987, 91.7967, 125.4633, … |
| SARM1_ENSG00000004139 | float64 | 0 | 0 | 7159 | 0.4652, 0.7547, 0.9679, 1.7517, 0.5416, 0.4686, 1.3741, 1.7604, 0.1162, 1.0038 |
| POLDIP2_ENSG00000004142 | float64 | 0 | 0 | 7822 | 160.8422, 139.4053, 122.0948, 132.1094, 154.0067, 199.1549, 158.0822, 196.4486,… |
| PLXND1_ENSG00000004399 | float64 | 0 | 0 | 7814 | 18.2649, 17.0552, 68.6725, 35.6087, 14.2935, 14.837, 29.9809, 21.7498, 52.2899,… |
| AK2_ENSG00000004455 | float64 | 0 | 0 | 7787 | 48.8854, 34.4391, 56.3535, 35.6839, 38.7414, 42.0748, 45.8431, 23.3016, 48.8386… |
| CD38_ENSG00000004468 | float64 | 0 | 0 | 7424 | 0.0495, 0.1364, 0.3219, 0.2836, 0.1752, 0.6328, 4.3288, 0.3888, 0.4249, 0.3151 |
| FKBP4_ENSG00000004478 | float64 | 0 | 0 | 7832 | 67.2819, 68.9408, 28.9751, 142.8975, 78.0511, 80.4286, 34.43, 70.8328, 124.764,… |
| KDM1A_ENSG00000004487 | float64 | 0 | 0 | 7817 | 35.6932, 58.029, 47.4056, 64.4916, 50.2775, 37.4101, 42.3325, 51.9613, 53.8511,… |
| RBM6_ENSG00000004534 | float64 | 0 | 0 | 7795 | 45.2229, 26.3631, 27.8934, 12.5711, 38.4089, 36.3095, 25.0356, 32.7271, 33.2482… |
| CAMKK1_ENSG00000004660 | float64 | 0 | 0 | 7668 | 4.7457, 5.7965, 4.5242, 2.3274, 3.3919, 7.453, 4.7838, 4.8292, 4.2008, 0.9889 |
| RECQL_ENSG00000004700 | float64 | 0 | 0 | 7765 | 20.5653, 0.9384, 7.86, 8.5749, 11.191, 12.2092, 7.7518, 1.6399, 9.3289, 12.5593 |
| VPS50_ENSG00000004766 | float64 | 0 | 0 | 7620 | 6.6535, 5.1555, 10.1718, 7.5967, 5.1284, 8.0434, 8.333, 4.0029, 5.9773, 6.8868 |
| HSPB6_ENSG00000004776 | float64 | 0 | 0 | 7441 | 0.0, 0.5026, 0.792, 0.2363, 0.5696, 0.2267, 0.2431, 5.6067, 1.3162, 0.2022 |

(58,256 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (27 rows)</summary>

| cancer_type | count | pct |
|---|---|---|
| Breast Invasive Carcinoma | 1084 | 13.82 |
| Colorectal Adenocarcinoma | 597 | 7.61 |
| Uterine Corpus Endometrial Carcinoma | 528 | 6.73 |
| Head and Neck Squamous Cell Carcinoma | 514 | 6.55 |
| Brain Lower Grade Glioma | 514 | 6.55 |
| Thyroid Carcinoma | 500 | 6.37 |
| Lung Squamous Cell Carcinoma | 487 | 6.21 |
| Lung Adenocarcinoma | 462 | 5.89 |
| Prostate Adenocarcinoma | 405 | 5.16 |
| Bladder Urothelial Carcinoma | 396 | 5.05 |
| Liver Hepatocellular Carcinoma | 362 | 4.61 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 300 | 3.82 |
| Kidney Renal Papillary Cell Carcinoma | 266 | 3.39 |
| Sarcoma | 223 | 2.84 |
| Pheochromocytoma and Paraganglioma | 178 | 2.27 |
| Pancreatic Adenocarcinoma | 151 | 1.92 |
| Testicular Germ Cell Tumors | 149 | 1.9 |
| Thymoma | 120 | 1.53 |
| Skin Cutaneous Melanoma | 103 | 1.31 |
| Mesothelioma | 83 | 1.06 |
| Uveal Melanoma | 80 | 1.02 |
| Adrenocortical Carcinoma | 78 | 0.99 |
| Kidney Chromophobe | 65 | 0.83 |
| Kidney Renal Clear Cell Carcinoma | 62 | 0.79 |
| Uterine Carcinosarcoma | 57 | 0.73 |
| Lymphoid Neoplasm Diffuse Large B-cell Lymphoma | 48 | 0.61 |
| Cholangiocarcinoma | 34 | 0.43 |

</details>

### Numeric features

<details>
<summary>Show the table (58,314 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| TSPAN6_ENSG00000000003 | 7846 | 53.0568 | 46.0143 | 0.3634 | 769.022 |
| TNMD_ENSG00000000005 | 7846 | 3.77398 | 86.9129 | 0 | 5573.01 |
| DPM1_ENSG00000000419 | 7846 | 101.199 | 57.247 | 1.5341 | 992.873 |
| SCYL3_ENSG00000000457 | 7846 | 7.56858 | 5.12528 | 0.1565 | 65.5865 |
| C1orf112_ENSG00000000460 | 7846 | 4.97519 | 4.3509 | 0.0166 | 85.8808 |
| FGR_ENSG00000000938 | 7846 | 10.7509 | 12.5386 | 0.0309 | 231.251 |
| CFH_ENSG00000000971 | 7846 | 48.7202 | 124.566 | 0.0983 | 2327.72 |
| FUCA2_ENSG00000001036 | 7846 | 58.5508 | 35.1328 | 1.2686 | 837.965 |
| GCLC_ENSG00000001084 | 7846 | 25.6406 | 42.9169 | 0.4816 | 862.468 |
| NFYA_ENSG00000001167 | 7846 | 32.6716 | 23.4855 | 1.5385 | 886.907 |
| STPG1_ENSG00000001460 | 7846 | 5.05847 | 3.57567 | 0.0165 | 71.4457 |
| NIPAL3_ENSG00000001461 | 7846 | 20.3058 | 21.707 | 0.071 | 356.685 |
| LAS1L_ENSG00000001497 | 7846 | 15.2372 | 6.78885 | 1.6766 | 97.3651 |
| ENPP4_ENSG00000001561 | 7846 | 20.4378 | 20.8612 | 0 | 601.716 |
| SEMA3F_ENSG00000001617 | 7846 | 55.9957 | 59.9399 | 0.3796 | 1568.4 |
| CFTR_ENSG00000001626 | 7846 | 9.62152 | 32.6811 | 0 | 971.312 |
| ANKIB1_ENSG00000001629 | 7846 | 30.0368 | 20.8646 | 0.5141 | 287.847 |
| CYP51A1_ENSG00000001630 | 7846 | 2.74221 | 2.92445 | 0 | 57.5175 |
| KRIT1_ENSG00000001631 | 7846 | 3.56343 | 1.68753 | 0.0775 | 33.926 |
| RAD52_ENSG00000002016 | 7846 | 7.79075 | 5.58442 | 0.1141 | 99.4277 |
| MYH16_ENSG00000002079 | 7846 | 0.266461 | 1.34769 | 0 | 57.0366 |
| BAD_ENSG00000002330 | 7846 | 24.5519 | 14.6618 | 0.3769 | 284.295 |
| LAP3_ENSG00000002549 | 7846 | 96.1843 | 67.6261 | 1.2358 | 741.581 |
| CD99_ENSG00000002586 | 7846 | 155.655 | 148.72 | 2.5223 | 2067.04 |
| HS3ST1_ENSG00000002587 | 7846 | 8.00478 | 13.7124 | 0 | 226.995 |
| AOC1_ENSG00000002726 | 7846 | 39.9241 | 155.497 | 0 | 7601.36 |
| WNT16_ENSG00000002745 | 7846 | 0.903552 | 7.40846 | 0 | 421.577 |
| HECW1_ENSG00000002746 | 7846 | 0.634333 | 2.00678 | 0 | 101.788 |
| MAD1L1_ENSG00000002822 | 7846 | 0.401625 | 1.3116 | 0 | 37.298 |
| LASP1_ENSG00000002834 | 7846 | 115.36 | 102.49 | 2.3232 | 3170.83 |
| SNX11_ENSG00000002919 | 7846 | 23.0925 | 11.5212 | 1.4027 | 268.313 |
| TMEM176A_ENSG00000002933 | 7846 | 100.47 | 188.101 | 0.1355 | 2093.11 |
| M6PR_ENSG00000003056 | 7846 | 61.8635 | 38.3209 | 0.5208 | 583.997 |
| KLHL13_ENSG00000003096 | 7846 | 6.22739 | 10.4588 | 0 | 244.549 |
| CYP26B1_ENSG00000003137 | 7846 | 7.00769 | 17.6179 | 0 | 570.556 |
| ICA1_ENSG00000003147 | 7846 | 22.8939 | 21.4429 | 0.0726 | 278.733 |
| DBNDD1_ENSG00000003249 | 7846 | 25.8501 | 26.5867 | 0.0147 | 348.64 |
| ALS2_ENSG00000003393 | 7846 | 9.24978 | 4.90865 | 0.4039 | 79.1642 |
| CASP10_ENSG00000003400 | 7846 | 8.34428 | 7.07267 | 0.0634 | 85.602 |
| CFLAR_ENSG00000003402 | 7846 | 14.0117 | 8.57135 | 0.7184 | 116.852 |
| TFPI_ENSG00000003436 | 7846 | 14.3088 | 30.2478 | 0.0167 | 491.533 |
| NDUFAF7_ENSG00000003509 | 7846 | 11.6186 | 5.2725 | 0.8593 | 85.3155 |
| RBM5_ENSG00000003756 | 7846 | 20.8436 | 11.6287 | 0.5962 | 127.886 |
| MTMR7_ENSG00000003987 | 7846 | 1.486 | 3.22481 | 0 | 137.069 |
| SLC7A2_ENSG00000003989 | 7846 | 39.1822 | 100.156 | 0 | 1986.93 |
| ARF5_ENSG00000004059 | 7846 | 190.434 | 84.4009 | 8.5193 | 1289.33 |
| SARM1_ENSG00000004139 | 7846 | 2.092 | 2.03414 | 0 | 20.4898 |
| POLDIP2_ENSG00000004142 | 7846 | 166.673 | 68.0731 | 11.2282 | 967.338 |
| PLXND1_ENSG00000004399 | 7846 | 44.9619 | 39.3399 | 1.8103 | 474.762 |
| AK2_ENSG00000004455 | 7846 | 42.8944 | 19.143 | 1.8344 | 231.255 |
| CD38_ENSG00000004468 | 7846 | 9.34825 | 19.9442 | 0 | 285.766 |
| FKBP4_ENSG00000004478 | 7846 | 114.442 | 109.637 | 3.777 | 2398.1 |
| KDM1A_ENSG00000004487 | 7846 | 68.0888 | 40.55 | 1.7439 | 1196.3 |
| RBM6_ENSG00000004534 | 7846 | 35.3981 | 20.1711 | 1.2777 | 189.962 |
| CAMKK1_ENSG00000004660 | 7846 | 7.81428 | 9.17891 | 0.0546 | 176.012 |
| RECQL_ENSG00000004700 | 7846 | 18.7319 | 16.8647 | 0.0363 | 625.851 |
| VPS50_ENSG00000004766 | 7846 | 8.87603 | 5.62576 | 0.3008 | 141.815 |
| HSPB6_ENSG00000004776 | 7846 | 16.817 | 65.2005 | 0 | 1703.76 |
| ARHGAP33_ENSG00000004777 | 7846 | 10.9979 | 14.6071 | 0.0319 | 247.454 |
| NDUFAB1_ENSG00000004779 | 7846 | 123.329 | 68.1137 | 5.8267 | 940.01 |

(58,254 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| cancer_type | 1 | Breast Invasive Carcinoma | 1084 | 13.82 |
| cancer_type | 2 | Colorectal Adenocarcinoma | 597 | 7.61 |
| cancer_type | 3 | Uterine Corpus Endometrial Carcinoma | 528 | 6.73 |
| cancer_type | 4 | Head and Neck Squamous Cell Carcinoma | 514 | 6.55 |
| cancer_type | 5 | Brain Lower Grade Glioma | 514 | 6.55 |
| site_group | 1 | site AA | 162 | 2.06 |
| site_group | 2 | site BH | 149 | 1.9 |
| site_group | 3 | site DD | 145 | 1.85 |
| site_group | 4 | site CV | 135 | 1.72 |
| site_group | 5 | site DX | 109 | 1.39 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
