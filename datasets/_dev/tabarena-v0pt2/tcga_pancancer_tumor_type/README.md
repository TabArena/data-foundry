---
report_format: data-foundry-report-v2
unique_name: tcga_pancancer_tumor_type
container_format: 2
checksum: v2:2cb26933e294fde4a210fbfe49ca986834a12f22f3fcc206fad709947d2d0158
build: null
build_stale: false
data:
  n_rows: 7840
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
      min: 205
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
    the split tree (curator''s decisions, 2026-12-03 and 2026-12-12, Andrej): the
    use case types a cancer of unknown primary from any hospital, and the data holds
    618 sites ([PLACE.several]). A tissue source site is one institution''s submissions
    to one TCGA study, so what the folds hold out are site-and-study batches. Sixteen
    institution-and-type pairs sit on two site codes (738 rows, 9.4%): thirteen because
    an institution that submitted to both the colon and the rectum study now carries
    one colorectal label on two codes, and four because the institution holds two
    codes inside one study (Memorial Sloan Kettering and Baylor in sarcoma, Johns
    Hopkins in thyroid, Baylor in endometrial), for which the code is not one institution''s
    submissions to one study. For 7.0% of test instances the institution is therefore
    in training under the row''s own label (0.0 to 14.8% a fold; colorectal 71.9%,
    sarcoma 31.4%, thyroid 8.5%, endometrial 0.5%, the other 23 classes 0.0%); within
    class those rows score no better (linear -0.008, LightGBM +0.096). The 618 codes
    come from 191 institutions, and for 67 to 88% of a fold''s test tumours (mean
    79.5%) the institution is in training under another type, so a new hospital stays
    partly untested. Each site holds one type because the types are separate studies,
    and the site shows in the profile (two sites of one type told apart at a median
    ROC AUC of 0.77, quartiles 0.65 to 0.85 over 1,144 pairs, 0.51 with the labels
    shuffled), so random patients would put a test tumour''s submission batch into
    training with its label. The use case sets this task apart from `sarcoma`, cut
    from the same GDC collection, which keeps random patients: its use case is a reference
    centre typing its own patients, and its site cost is mostly class mix (Memorial
    Sloan Kettering holds 40 of its 50 dedifferentiated liposarcomas), not the site
    read from the profile; here the use case is a tumour from any hospital, and the
    single-class codes are why random patients would be optimistic. Every site is
    a group (the leukaemia, the one type from a single site, left with the other types
    sequenced only at BCGSC). Site OR, which holds 71 of the 78 adrenocortical carcinomas
    and no other type, trains in every split (curator''s decision, 2026-12-12): held
    out like any site it left the class 3 to 7 training tumours in a third of the
    splits, where those rows carried 17 to 59% of LightGBM''s fold log loss and 8
    to 17% of a linear model''s. The folds are drawn over the other 617 groups (one
    label each), stratified on the type: 205 or 206 test sites and 2,109 to 3,188
    test tumours a fold, no test site in training, and every class in every training
    and test side; adrenocortical trains on 73 to 77 tumours and is tested on 1 to
    5 (its 7 tumours from 4 other sites), the bile-duct cancers train on as few as
    7 and the 62 clear-cell kidney tumours on 28 to 53. What that costs is measured:
    the 34 cholangiocarcinomas are 0.44% of the test rows and carry 6.0% of a linear
    model''s fold log loss and 11.6% of LightGBM''s, up to 14.9% and 33.4% in the
    worst fold, since site W5 holds 17 of the 34 and the folds that hold it out leave
    10 training rows against 24 test rows (class accuracy 0.33 to 0.38 there, against
    0.50 to 0.71 where the class trains on 27 to 31). With random patients instead
    of sites the same class carries 6.1 to 6.3% (linear) and 7.7 to 9.3% (LightGBM)
    of a fold''s loss, worst fold 8.6 to 10.8%, so the level is the class and the
    site split adds the dispersion. The nine smallest classes together are 6.9% of
    the test rows and carry 21.3% of a linear model''s fold loss and 34.6% of LightGBM''s
    (25.9% and 61.1% in the worst fold); flooring the predicted probabilities at 1e-4,
    as a submission would, moves those shares by about half a point. W5 is held out
    like any other site, unlike site OR above (curator''s decision, 2026-12-16, review
    issue 17). On the shipped 7,840 rows, repeats 0-2 (9 splits; log loss, mean and
    range), holding out sites costs little against random patients (stratified 3-fold):
    a linear model (PCA of the 5,000 most variable genes) scores 0.091 (0.073 to 0.106)
    with random patients and 0.109 (0.098 to 0.121) with the sites held out, LightGBM
    (2,000 genes) 0.135 (0.106 to 0.168) and 0.171 (0.135 to 0.218), ranges overlapping.
    Not held out: the sequencing centre, since every test tumour''s centre is in training
    but the one total-RNA re-sequenced lung adenocarcinoma, which is a test row in
    20 of the 60 splits (curation notes), so the scores stay optimistic for another
    laboratory; and the plates, which span sites (91.4 to 100.0% of the test tumours
    share a plate with training; 109 of the 196 plates hold one type, 3,330 rows).
    Holding plates out empties classes (measured on the 28 types, 8,596 rows): plate
    and site together are infeasible (one connected component of 8,191 rows), folds
    grouped by plate leave 4 to 6 classes out of a fold''s training or test side (log
    loss 1.45 linear, 1.38 LightGBM), and the site folds with the test plates purged
    from training keep 201 to 542 training rows and empty 6 to 10 of the 27 classes
    (log loss 9.9 to 15.4). The type call leans on the plates a little: purging each
    test row''s plate from training raises a linear model''s log loss from 0.104 to
    0.119, and against a matched control the plate-mates are worth about 0.05 log
    loss and 1.2 accuracy points beyond as many random same-class training rows, while
    the errors go to a class training on the row''s plate no more often than with
    plates permuted (p 0.31 and 0.27); no split can hold the plates out, so they are
    kept with a note (curator''s decision, 2026-12-09).'
  n_train:
    min: 4652
    max: 5731
  n_test:
    min: 2109
    max: 3188
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 'The 71 adrenocortical carcinomas of site OR train in
      every split and are never tested: with that site held out the class trained
      on 3 to 7 tumours, while a deployed model trains on all 78; the class is tested
      on its 7 tumours from the 4 other sites, 1 to 5 per split (Andrej, 2026-12-12,
      review issue 12).'
decisions:
- 'Rows: primary tumours, the source''s quality flags out, one profile per patient'
- The flagged primary-tumour files by cancer type
- The four cancer types sequenced only at BCGSC and the glioblastomas are dropped
- The clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped
- The split holds out whole tissue source sites (site-and-study batches)
- Genes constant over the shipped rows are dropped
---

# tcga_pancancer_tumor_type

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `cancer_type`, scored with `log_loss` on grouped splits by `site_group`. 7,840 rows and 58,314 features. Source: GOV Website (2018).

Not built yet. The current definition gives checksum `v2:2cb26933e294fde4a210fbfe49ca986834a12f22f3fcc206fad709947d2d0158`.

## In brief

**Question.** Which of 27 cancer types is a tumour, judged from the gene expression of a tumour sample?

**Use case.** A pathologist or oncologist facing a cancer of unknown primary has the biopsy RNA-sequenced and uses the profile to name the most likely cancer type, which sets a site-specific treatment; the source names such cancers as a potential clinical use of its classification (Hoadley et al. 2018, Discussion).

**One row.** The primary tumour of one patient of The Cancer Genome Atlas: 7,840 adult patients of 28 TCGA projects, submitted through 618 tissue source sites, one RNA-seq profile each (period not stated in the files).

**Predicted.** The TCGA project the tumour was enrolled in: the study the submitting hospital placed the case in from its own pathology report and that study's eligibility, which central review then rejects rather than relabels (colon and rectum as one colorectal class), a mix of organ and histology, from 1,083 breast carcinomas down to 34 bile-duct cancers.

**Known at prediction time.** The expression of 58,314 genes in the tumour sample (TPM from RNA sequencing), no clinical field; the patient's sex is readable from the sex-chromosome genes.

**What the test data stands for.** Whole tissue source sites are held out. A site is usually one institution's submissions to one TCGA study, so a test tumour's submission batch is unseen, but its institution trains for about 80% of test tumours. The site holding 71 of the 78 adrenocortical carcinomas always trains. Nearly every test tumour's sequencing centre and library type are in training, so the scores stay optimistic for another laboratory.

**Our changes to the source.** We read the GDC's per-sample files instead of the published pan-cancer matrix, batch-corrected over all samples, drop the tumour samples the source's quality review flagged, keep one profile per patient, and drop the tumours whose sequencing route or runs mark their class: the oesophageal, stomach, ovarian and leukaemia tumours (one centre alone), the glioblastomas, and the clear-cell and papillary kidney tumours of the 2011 50 bp runs.

> **Use case fit: approximate (a stand-in with a known gap).** Untreated primaries, unflagged by the source's review, stand in for metastases of unknown origin: a classifier of TCGA and ICGC primaries reached 98.5% accuracy in cross-validation and 96.7% on TCGA metastases, but 87.0% and 72.5% on two clinical FFPE series, a gap of laboratory and specimen as much as selection. Stomach, oesophagus and ovary, common origins of such cancers, are no class here, so a model calls them another type.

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
| rows x columns | 7,840 x 58,316 |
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

The first 5 of 7,840 rows of the final frame (random rows: the frame is shuffled); 12 of 58,316 columns, the target first. Cells are cut at 40 characters.

| cancer_type | TSPAN6_ENSG00000000003 | TNMD_ENSG00000000005 | DPM1_ENSG00000000419 | SCYL3_ENSG00000000457 | C1orf112_ENSG00000000460 | FGR_ENSG00000000938 | CFH_ENSG00000000971 | FUCA2_ENSG00000001036 | GCLC_ENSG00000001084 | NFYA_ENSG00000001167 | STPG1_ENSG00000001460 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Colorectal Adenocarcinoma | 168.727 | 2.1025 | 207.72 | 11.1024 | 14.1215 | 1.8352 | 3.0948 | 92.9681 | 15.679 | 56.2202 | 2.0206 |
| Sarcoma | 70.5115 | 22.5165 | 124.261 | 10.7756 | 6.1842 | 2.7243 | 60.6234 | 114.434 | 8.2321 | 23.2781 | 2.7527 |
| Head and Neck Squamous Cell Carcinoma | 4.0695 | 0.1137 | 62.7031 | 3.011 | 2.6563 | 11.5116 | 29.5666 | 31.1597 | 16.9602 | 16.2923 | 3.549 |
| Breast Invasive Carcinoma | 51.9736 | 1.1815 | 91.0233 | 16.3735 | 4.1991 | 15.2113 | 47.326 | 34.7604 | 18.4269 | 41.1262 | 7.6965 |
| Prostate Adenocarcinoma | 61.7233 | 0.386 | 72.9143 | 11.853 | 2.0564 | 3.875 | 6.9066 | 55.122 | 21.2596 | 30.1066 | 5.648 |

## Curation notes

We start with the GDC's open-access STAR-Counts gene expression files of the 33 TCGA projects (one file per RNA aliquot, GENCODE v36, Data Release 46.0), with the PanCanAtlas sample quality annotations (`merged_sample_quality_annotations.tsv`).

- Prediction point: a tumour sample has been RNA-sequenced, and the model names its cancer type from the expression profile alone; no clinical field (sex, age, site of the biopsy) enters, though the patient's sex, known at that point anyway, is readable from XIST and the Y-chromosome genes. The source names cancers of unknown primary as the clinical use of its classification (Hoadley et al. 2018, Discussion).
- Source: the data are the GDC's per-sample STAR-Counts files of Data Release 46.0 (`tpm_unstranded`, GENCODE v36); the task, the 33 TCGA cancer types of one primary tumour each, and the sample quality flags are those of the PanCanAtlas (Hoadley et al. 2018, Cell). The PanCanAtlas published the 33-type collection as one resource (Hoadley et al. 2018), hence the year; its RNA matrix (`EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv`) was batch-corrected with EB++ over all samples, sequencing centres and platforms included (STAR Methods, "RNA Data Batch Correction"), a transductive transform. We read the GDC's per-sample re-quantification instead: STAR alignment and counts of every aliquot on its own, released by the GDC in 2022; the pipeline that produced the shipped values is the GDC's mRNA analysis pipeline (<https://docs.gdc.cancer.gov/Data/Bioinformatics_Pipelines/Expression_mRNA_Pipeline/>), not the PanCanAtlas page the `sources` link points at, which publishes the EB++ matrix.
- Rows: the GDC files of a primary tumour, TCGA sample type 01 (solid) or 03 (the leukaemia's blood): 10,308 files of 10,122 patients. Normals, metastases (most melanomas: SKCM keeps 103 primaries), recurrences and second primaries are not the task's sample, so the GDC's sample type filters the files (`PRIMARY_SAMPLE_TYPES`). This filter is why the melanoma class is small: most TCGA melanomas are metastases. The rows are a selection against the use case (`Selection Bias` on the record): untreated primaries of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review did not reject (the annotations flag the samples that review excluded; they record no per-sample confirmation), while the use case types a metastasis whose origin no one could find, and a biopsy of a metastasis also carries the host organ's expression, which a resected primary of high tumour content never does; the 394 metastatic files the filter drops are 368 melanomas and 26 others.
- Dropped, by the source's own quality flags in the PanCanAtlas annotations (decision table): 182 files marked `Do_not_use` (a prior malignancy or its treatment, a sample outside the study protocol such as pancreatic neuroendocrine tumours in PAAD, failed expression QC) and 225 more that the TCGA working groups' pathology review excluded (`AWG_excluded_because_of_pathology`: 88 prostate files with degraded RNA, 57 lung adenocarcinoma files without a clear adenocarcinoma or squamous histology, sarcomas of another type, tumours that did not arise in the organ). Their label or their RNA is in doubt by the source's own review; 397 patients leave. A flag on one RNA-seq aliquot drops every aliquot of the same tumour sample (barcode characters 1-15; curator's decision, 2026-12-12), so another vial, portion or re-sequencing of a flagged tumour does not ship in its place: per aliquot, 6 flagged tumours shipped through a second aliquot (a DCIS, a non-muscle-invasive bladder cancer, two prior malignancies and two lung tumours the pathology review could not call adenocarcinoma). Only the gene expression rows of the annotations count (`RNASeqV2`); the miRNA-seq rows flag their own libraries.
- One row per patient: 141 patients have two or three primary files (106 with two, 35 with three) (another vial, portion or sequencing run of the same tumour); copies of one tumour across the split would leak (LEAK-17), and the use case is one profile per tumour. We keep the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R, the newest plate (`one_file_per_patient`). 9,725 patients.
- Dropped, the four cancer types sequenced only at BCGSC (`BCGSC_ONLY`, decision table; curator's decision, 2026-12-03): 1,135 tumours, oesophageal 173, stomach 388, ovarian 423 and the leukaemia's 151. BCGSC sequenced every tumour of these types (but 5 ovarian ones) and no tumour of another type, so their sequencing route marks whole classes. Models recognise that route in tissues they never saw from BCGSC: a centre classifier trained on the other classes told held-out oesophageal and stomach tumours from their held-out UNC neighbours at ROC AUC 1.000 (a placebo split of UNC classes: median 0.48), and the type model's errors stayed on the centre's side (most errors of these classes went to another BCGSC class, the oesophageal squamous carcinomas to stomach rather than to the other squamous cancers). No tumour of the four types was sequenced elsewhere to align the route, and the source's EB++ correction is fitted on all rows (LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39). The leukaemia, the one type from a single site, leaves with them. 8,590 rows.
- Dropped, the glioblastomas (`OWN_ROUTE`, decision table; curator's decision, 2026-12-07): 284 tumours. None went through UNC's poly-A route of the lower-grade gliomas, their neighbour (512 of 514 at 48 bp paired-end): 155 came from the Broad Institute (76 bp paired-end), 128 from a 2024 total-RNA re-sequencing at UNC (Ribo-Zero libraries on a NovaSeq) and 1 from another centre. A logistic-regression signature of "not the standard route", learned on the other 26 types with neither glioma in training, told the Broad glioblastomas from the lower-grade gliomas at ROC AUC 0.9998 and the total-RNA ones at 0.996 (10 random site halves posing as the route: medians 0.49 and 0.58, none as far), and models use it: trained without the Broad glioblastomas, a linear model and LightGBM called 150 of the 155 lower-grade glioma, against 9 and 24 when as many random glioblastomas left training. The route cannot be aligned (no per-sample correction; the source's EB++ is fitted on all rows, LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39), as for the BCGSC types. The glioma grade call leaves with them. 8,306 rows.
- Dropped, the clear-cell and papillary kidney tumours of UNC's 2011 runs with 50 bp reads (`RUN_50BP_TYPES`, decision table; curator's decision, 2026-12-07): 466 tumours, 453 clear-cell and 13 papillary. The read length is that of the read groups of each aliquot's RNA-seq alignment on the GDC (`gdc_read_groups_tcga_rnaseq.json`, one length per file); the step runs after one file per patient. 453 of the 515 clear-cell tumours came from those runs, against 13 of the 279 papillary and none of the 65 chromophobe tumours. A signature of the 50 bp runs learned in breast, lung, head-and-neck and liver tumours told clear-cell from papillary and chromophobe tumours at ROC AUC 0.94 (10 random site halves: median 0.40, none as far), and models use it: trained without the 453, they called them papillary 73 (linear) and 88 (LightGBM) times, against 29 and 62 when as many random clear-cell tumours left training, and 31% of the 13 papillary tumours of those runs were misclassified (linear) against 7% of the papillary tumours at 48 bp. Dropping both sides of the pair removes the run batch from the kidney pair; 62 clear-cell tumours stay (54 at 48 bp, 7 at 45 bp, 1 at 76 bp). 7,840 rows. The drop leaves the three kidney classes in proportions no clinic meets, 62 clear-cell against 266 papillary and 65 chromophobe tumours, where clear cell is about 70% of renal cell carcinoma, so a model fitted here learns an inverted prior over the renal subtypes and the score on these rows rewards it. Three read lengths are each held by one class, and models do not use them (measured on 7,846 rows, 2026-12-12): the 7 clear-cell tumours at 45 bp (all on plate 1420) were wrong in 0 of 35 predictions of a linear model under the site folds (repeats 0-4), against 14.2% for the rest of the class, and a signature within the class told them apart at ROC AUC 0.79 against a placebo maximum of 0.80 (50 random sets of 7), within chance for 7 rows of one plate; the 12 lung adenocarcinomas at 49 bp were wrong 3.3% of the time (2 of 60) against 5.3%, signature 0.71 against a placebo maximum of 0.65. Both are kept.
- Features: the TPM of every GENCODE v36 gene in the file (`tpm_unstranded`, which sums to one million in every file: a per-sample scale, LEAK-30 does not apply), named `<gene name>_<Ensembl id>`, as published, not logged or filtered (a log or a cut of near-zero genes is the model's choice, and the raw TPM loses nothing); STAR's four alignment counters are no genes. We drop the 2,346 genes that are zero in every shipped tumour (the 44 Y-chromosome copies of the pseudo-autosomal genes among them); no gene copies another, so 58,314 genes ship, 46% of the cells zero. Width is no reason to cut further (CLEAN-22). Every file writes the TPM with four decimals, alike at every sequencing centre (trailing zeros dropped: 90% of the non-zero values show 4 decimals, 9% 3, 0.9% 2, at each centre), so the leak probe's number-format score (macro ROC AUC 0.994) reads which genes are zero, not how a file was written: a zero / non-zero indicator of 2,000 random genes alone scored 0.998 under the site folds (measured with the four BCGSC types still in).
- Target: the TCGA project as the GDC names it, with colon (COAD) and rectum (READ) adenocarcinomas merged into one colorectal class (`CANCER_TYPES`): 27 classes, from 1,083 breast carcinomas down to 34 cholangiocarcinomas (48 lymphomas, 57 carcinosarcomas, 62 clear-cell and 65 chromophobe kidney tumours). Colon and rectum are one class because TCGA studied them as one colorectal cancer and the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal. The pair was also hard to tell apart before the merge (6% of the rows carried 23 to 30% of a linear model's log loss; merged, the colorectal rows are 7.6% of the rows and carry 0.0 to 1.8% of a fold's loss, so the merge removed the pair's cost rather than hiding it); its pair ROC AUC (0.856 with random patients, 0.709 with institutions held out, 0.453 with site codes held out, measured on 7,846 rows) shows the institution training under the other label, not that only the site separates them. The project is the study the submitting hospital placed the case in, so it mixes organ and histology: three kidney types, two lung types, one glioma type (the lower-grade gliomas), cervical squamous carcinomas with endocervical adenocarcinomas.
- Read layout: the read layout of UNC's runs still differs by class. With the BCGSC types and the glioblastomas dropped (above), UNC sequenced every shipped tumour with poly-A libraries, but 1 lung adenocarcinoma of the 2024 total-RNA re-sequencing (TCGA-05-4245), so no shipped type has a sequencing route of its own. That row is on another TPM scale: its Ribo-Zero library puts 68.4% of its TPM on small non-coding RNAs (misc_RNA; 0.2% on average in the poly-A lung adenocarcinomas) and about a quarter on protein-coding genes (86%), so its protein-coding genes read about 3.5 times lower than in the rest of its class; kept, as one row of 459 cannot carry its class and its label is not in doubt (curator's decision, 2026-12-12). The figures that decision was given (misc_RNA 52%, protein-coding 36%, about 2.6 times lower) are the mean of this row and TCGA-21-1070, the second total-RNA row, which the same round dropped. Six further shipped rows read on the same scale without any field marking them: five breast carcinomas (TCGA-AC-A3OD, TCGA-A7-A13G, TCGA-AC-A2QH, TCGA-A7-A26F, TCGA-A7-A26I) and one more lung adenocarcinoma (TCGA-44-3917), all under UNC's ordinary centre code 07 rather than the 2024 re-sequencing code. The seven carry 65% to 84% of their TPM on non-polyadenylated small RNAs against a median of 2.0% over the 7,840 shipped rows, and they sit on six plates and five sites. All seven are kept: seven rows spread over classes of 1,083 and 459 cannot carry a class, and their labels are not in doubt (curator's decisions, 2026-12-12 and 2026-12-16, review issues 15 and 16). The runs differ in read length and layout: 76 bp single-end reads only in the endometrial and colorectal tumours (603 rows), 50 bp paired-end runs mostly in the breast and lung squamous tumours (1,010 of the 1,065 rows; the kidney ones of those runs are dropped, above); the source removed such effects with EB++ over all samples (STAR Methods), which we do not use (LEAK-30), and no per-sample correction exists. The route is written into the whole profile, not into one gene family: inside the colorectal and endometrial tumours the 76 bp single-end runs separate from the 48 bp paired-end runs at ROC AUC 1.00 from the 6,602 non-polyadenylated small RNAs alone, 1.00 from the 51,569 columns outside that block and 0.98 to 0.99 from the protein-coding genes alone, so no gene-set cut removes it (dropping the 6,732 non-polyadenylated and histone columns costs 0.007 linear log loss and leaves the route at 1.00). Kept with this note (curator's decision, 2026-12-09): 355 of the 528 endometrial and 248 of the 597 colorectal tumours were sequenced 76 bp single-end, and no tumour of another type was. The route is recognised across classes: within either class single-end and paired-end separate at ROC AUC 1.00, and a signature learned in the colorectal tumours separates the endometrial tumours from the carcinosarcomas at 0.92 and from the cervical tumours at 0.86 (0 of 10 placebos as far). Models use it little: trained without one class's single-end tumours, that class's recall falls by 0.01 to 0.04, and the colorectal tumours lost go to the endometrial class, the other single-end type, not to a tissue neighbour. We keep them because the route is TCGA-wide (UNC sequenced every shipped type centrally), so it crosses the sites and the site split cannot hold it out; models use it little and not between neighbouring classes; the 50 bp batches are kept the same way (below); and dropping the single-end tumours would cost 603 rows (67% of the endometrial, 42% of the colorectal tumours). The 50 bp batches of the lung squamous (213) and breast (797) tumours are recognisable within the class (ROC AUC 0.98 and 0.99), but training without them moves their recall by at most 0.03, in either direction (lung squamous 0.87 / 0.90 linear, 0.88 / 0.87 LightGBM, without / with them); for the lung pair (213 squamous tumours at 50 bp against 4 adenocarcinomas) only this model-use test was run, not the cross-class signature test that decided the kidney batch (above).
- Tissue source site and plate: a tissue source site (barcode characters 6-7) is one institution's submissions to one TCGA study, not a hospital: the GDC's code table maps the 618 shipped codes to 191 institutions, 99 of which sent more than one type (6,489 of 7,840 rows; Pittsburgh 19 codes over 18 types). Sixteen institution-and-type pairs sit on two site codes (738 rows, 9.4%): thirteen because an institution that submitted to both the colon and the rectum study now carries one colorectal label on two codes, and four because the institution holds two codes inside one study (Memorial Sloan Kettering and Baylor in sarcoma, Johns Hopkins in thyroid, Baylor in endometrial), for which the code is not one institution's submissions to one study. For 7.0% of test instances the institution is therefore in training under the row's own label (0.0 to 14.8% a fold; colorectal 71.9%, sarcoma 31.4%, thyroid 8.5%, endometrial 0.5%, the other 23 classes 0.0%); within class those rows score no better (linear -0.008, LightGBM +0.096). So each site holds one type by construction, as the types are separate studies, and the site shows in the profile (two sites of one type told apart at a median ROC AUC of 0.77; among a test tumour's 5 nearest training tumours 32% share its site, against 1.7% by chance), so the split holds out whole sites (`site_group`, splits comment). The sequencing plates are a second such batch, which the site split does not hold out: 109 of the 196 plates hold one type (3,330 rows, 42.5%), the adrenocortical, bile-duct, carcinosarcoma and uveal melanoma tumours each sit on one plate, two plates of one type from one site are told apart at a median ROC AUC of 0.70 (0.49 with the labels shuffled; 131 pairs), below the site batch's 0.77, and plates span sites, so 91.4 to 100.0% of a test fold's tumours share their plate with a training tumour. Kept with this note (curator's decision, 2026-12-09): the type call's errors do not follow plates, 9.4% (linear) and 8.7% (LightGBM) of errors go to a class that trains on the test row's plate, against 8.6% and 7.5% with plates permuted (p 0.31 and 0.27; measured on the 28 types, 8,596 rows). On the shipped rows, purging each test row's own plate from the training side raises a linear model's log loss from 0.104 to 0.119, and an ablation that removes a test row's same-class plate-mates (76 to 85% of the training side, every class kept at a floor of 10 rows) gives 0.340 against 0.215 with the full training side and 0.284 when as many random same-class rows are removed instead, so the plate link is worth about 0.05 log loss and 1.2 accuracy points beyond the rows themselves, outside the control's spread in two of three folds. A plate signature carried to another type separates its plates at a median ROC AUC of 0.70, and for the classes held on one or two plates a signature learned from the plate's other types ranks the class against its neighbours at 0.92 (mesothelioma, on two plates), 0.85 (uveal melanoma), 0.72 (carcinosarcoma) and 0.63 (bile duct, inside the placebo spread). Every split that holds plates out empties classes (splits comment).
- Metric: the multiclass fallback `log_loss`. Macro ROC AUC saturates (0.998 to 0.999 for a linear model), log loss still spreads model families; for a pathologist, top-1 and top-3 accuracy are the readings the tissue-of-origin field reports, and both follow from the predicted probabilities.
- Note: `treehouse_pediatric_tumor_type` re-quantifies 9,806 TCGA datasets of the same tumours (TOIL/RSEM); only its paediatric cut ships, whose paediatric cut ships 331 TCGA tumours under other labels, an overlap with these 7,840 rows that is smaller again and was not measured (record assessment of 2026-11-08), so the two are distinct tasks. The TCGA records with other targets on the same tumours (`tcga_lung_histology`, `tcga_kidney_cancers`, `tcga_coad_molecular_subtype`, `sarcoma`) are distinct tasks too.
- Time basis: UnseenGroup (Andrej, 2026-12-03; `ForcedIIDFromGrouped` before): the use case is a cancer of unknown primary from any hospital, so whole tissue source sites are held out. A site is one institution's submissions to one TCGA study (618 sites of 191 institutions), with 16 institution-and-type pairs on two codes (738 rows, 9.4%), four of them inside one study, and each holds one cancer type because the types are separate studies, so random patients would put a test tumour's submission batch into training with its label. The institution itself trains for about 80% of test tumours, under another type, so a new hospital stays partly untested. The cancer type does not change once the pathology is read and the profiles were measured on banked specimens, so time plays no role. Not tested: another sequencing laboratory, since every test tumour's centre is in training but the one total-RNA re-sequenced lung adenocarcinoma (the four types sequenced only at BCGSC and the glioblastomas, sequenced on a route of their own, are dropped).

## Splits

Custom splits (`_make_splits`): 20 repeat(s) x 3 folds, 60 splits.

Repeated 3-fold cross-validation over the groups of `site_group` (one label each) but `site OR`, stratified on `cancer_type`: 20 repeat(s) x 3 folds, 60 splits, the repeats set by the 618 groups (SPLIT-33); the 71 tumours of `site OR` train in every split.

Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of the split tree (curator's decisions, 2026-12-03 and 2026-12-12, Andrej): the use case types a cancer of unknown primary from any hospital, and the data holds 618 sites ([PLACE.several]). A tissue source site is one institution's submissions to one TCGA study, so what the folds hold out are site-and-study batches. Sixteen institution-and-type pairs sit on two site codes (738 rows, 9.4%): thirteen because an institution that submitted to both the colon and the rectum study now carries one colorectal label on two codes, and four because the institution holds two codes inside one study (Memorial Sloan Kettering and Baylor in sarcoma, Johns Hopkins in thyroid, Baylor in endometrial), for which the code is not one institution's submissions to one study. For 7.0% of test instances the institution is therefore in training under the row's own label (0.0 to 14.8% a fold; colorectal 71.9%, sarcoma 31.4%, thyroid 8.5%, endometrial 0.5%, the other 23 classes 0.0%); within class those rows score no better (linear -0.008, LightGBM +0.096). The 618 codes come from 191 institutions, and for 67 to 88% of a fold's test tumours (mean 79.5%) the institution is in training under another type, so a new hospital stays partly untested. Each site holds one type because the types are separate studies, and the site shows in the profile (two sites of one type told apart at a median ROC AUC of 0.77, quartiles 0.65 to 0.85 over 1,144 pairs, 0.51 with the labels shuffled), so random patients would put a test tumour's submission batch into training with its label. The use case sets this task apart from `sarcoma`, cut from the same GDC collection, which keeps random patients: its use case is a reference centre typing its own patients, and its site cost is mostly class mix (Memorial Sloan Kettering holds 40 of its 50 dedifferentiated liposarcomas), not the site read from the profile; here the use case is a tumour from any hospital, and the single-class codes are why random patients would be optimistic. Every site is a group (the leukaemia, the one type from a single site, left with the other types sequenced only at BCGSC). Site OR, which holds 71 of the 78 adrenocortical carcinomas and no other type, trains in every split (curator's decision, 2026-12-12): held out like any site it left the class 3 to 7 training tumours in a third of the splits, where those rows carried 17 to 59% of LightGBM's fold log loss and 8 to 17% of a linear model's. The folds are drawn over the other 617 groups (one label each), stratified on the type: 205 or 206 test sites and 2,109 to 3,188 test tumours a fold, no test site in training, and every class in every training and test side; adrenocortical trains on 73 to 77 tumours and is tested on 1 to 5 (its 7 tumours from 4 other sites), the bile-duct cancers train on as few as 7 and the 62 clear-cell kidney tumours on 28 to 53. What that costs is measured: the 34 cholangiocarcinomas are 0.44% of the test rows and carry 6.0% of a linear model's fold log loss and 11.6% of LightGBM's, up to 14.9% and 33.4% in the worst fold, since site W5 holds 17 of the 34 and the folds that hold it out leave 10 training rows against 24 test rows (class accuracy 0.33 to 0.38 there, against 0.50 to 0.71 where the class trains on 27 to 31). With random patients instead of sites the same class carries 6.1 to 6.3% (linear) and 7.7 to 9.3% (LightGBM) of a fold's loss, worst fold 8.6 to 10.8%, so the level is the class and the site split adds the dispersion. The nine smallest classes together are 6.9% of the test rows and carry 21.3% of a linear model's fold loss and 34.6% of LightGBM's (25.9% and 61.1% in the worst fold); flooring the predicted probabilities at 1e-4, as a submission would, moves those shares by about half a point. W5 is held out like any other site, unlike site OR above (curator's decision, 2026-12-16, review issue 17). On the shipped 7,840 rows, repeats 0-2 (9 splits; log loss, mean and range), holding out sites costs little against random patients (stratified 3-fold): a linear model (PCA of the 5,000 most variable genes) scores 0.091 (0.073 to 0.106) with random patients and 0.109 (0.098 to 0.121) with the sites held out, LightGBM (2,000 genes) 0.135 (0.106 to 0.168) and 0.171 (0.135 to 0.218), ranges overlapping. Not held out: the sequencing centre, since every test tumour's centre is in training but the one total-RNA re-sequenced lung adenocarcinoma, which is a test row in 20 of the 60 splits (curation notes), so the scores stay optimistic for another laboratory; and the plates, which span sites (91.4 to 100.0% of the test tumours share a plate with training; 109 of the 196 plates hold one type, 3,330 rows). Holding plates out empties classes (measured on the 28 types, 8,596 rows): plate and site together are infeasible (one connected component of 8,191 rows), folds grouped by plate leave 4 to 6 classes out of a fold's training or test side (log loss 1.45 linear, 1.38 LightGBM), and the site folds with the test plates purged from training keep 201 to 542 training rows and empty 6 to 10 of the 27 classes (log loss 9.9 to 15.4). The type call leans on the plates a little: purging each test row's plate from training raises a linear model's log loss from 0.104 to 0.119, and against a matched control the plate-mates are worth about 0.05 log loss and 1.2 accuracy points beyond as many random same-class training rows, while the errors go to a class training on the row's plate no more often than with plates permuted (p 0.31 and 0.27); no split can hold the plates out, so they are kept with a note (curator's decision, 2026-12-09).

20 repeat(s) x 3 fold(s) with seed 4267; train 4,652 to 5,731 rows, test 2,109 to 3,188 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 60 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 5560 | 2280 |
| 0 | 1 | 5400 | 2440 |
| 0 | 2 | 4791 | 3049 |
| 1 | 0 | 5679 | 2161 |
| 1 | 1 | 4652 | 3188 |
| 1 | 2 | 5420 | 2420 |
| 2 | 0 | 5176 | 2664 |
| 2 | 1 | 5096 | 2744 |
| 2 | 2 | 5479 | 2361 |
| 3 | 0 | 5438 | 2402 |
| 3 | 1 | 5388 | 2452 |
| 3 | 2 | 4925 | 2915 |
| 4 | 0 | 5238 | 2602 |
| 4 | 1 | 5218 | 2622 |
| 4 | 2 | 5295 | 2545 |
| 5 | 0 | 5542 | 2298 |
| 5 | 1 | 5362 | 2478 |
| 5 | 2 | 4847 | 2993 |
| 6 | 0 | 5182 | 2658 |
| 6 | 1 | 5662 | 2178 |
| 6 | 2 | 4907 | 2933 |
| 7 | 0 | 5101 | 2739 |
| 7 | 1 | 5326 | 2514 |
| 7 | 2 | 5324 | 2516 |
| 8 | 0 | 5475 | 2365 |
| 8 | 1 | 5194 | 2646 |
| 8 | 2 | 5082 | 2758 |
| 9 | 0 | 5205 | 2635 |
| 9 | 1 | 5294 | 2546 |
| 9 | 2 | 5252 | 2588 |
| 10 | 0 | 5096 | 2744 |
| 10 | 1 | 5316 | 2524 |
| 10 | 2 | 5339 | 2501 |
| 11 | 0 | 5305 | 2535 |
| 11 | 1 | 4997 | 2843 |
| 11 | 2 | 5449 | 2391 |
| 12 | 0 | 5206 | 2634 |
| 12 | 1 | 5193 | 2647 |
| 12 | 2 | 5352 | 2488 |
| 13 | 0 | 5355 | 2485 |
| 13 | 1 | 5291 | 2549 |
| 13 | 2 | 5105 | 2735 |
| 14 | 0 | 5459 | 2381 |
| 14 | 1 | 4823 | 3017 |
| 14 | 2 | 5469 | 2371 |
| 15 | 0 | 5033 | 2807 |
| 15 | 1 | 5067 | 2773 |
| 15 | 2 | 5651 | 2189 |
| 16 | 0 | 5729 | 2111 |
| 16 | 1 | 5112 | 2728 |
| 16 | 2 | 4910 | 2930 |
| 17 | 0 | 5190 | 2650 |
| 17 | 1 | 5448 | 2392 |
| 17 | 2 | 5113 | 2727 |
| 18 | 0 | 5191 | 2649 |
| 18 | 1 | 4829 | 3011 |
| 18 | 2 | 5731 | 2109 |
| 19 | 0 | 5568 | 2272 |
| 19 | 1 | 5434 | 2406 |
| 19 | 2 | 4749 | 3091 |

</details>

## Group structure

One group is a tissue source site (TCGA barcode characters 6-7): one institution's submissions to one TCGA
study, 618 sites of 1 to 162 patients from 191 institutions, each of one cancer type. The use case types a
cancer of unknown primary from any hospital, so whole sites are held out, and the institution is in
training for about 80% of test tumours, under another type; the site that holds 71 of the 78
adrenocortical carcinomas trains in every split. Each tumour is one prediction.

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
| test groups per fold | 205 to 206 |
| groups of two or more rows with a single label | 100.0% |
| nearest neighbour in the same group | 14.5% of the rows (chance: 0.6%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.08) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. Rows: primary tumours, the source's quality flags out, one profile per patient

The task's sample is a primary tumour. The PanCanAtlas annotations mark aliquots not to use (a prior malignancy or treatment, outside the study protocol, failed expression QC) and the aliquots the TCGA working groups' pathology review excluded (another type, no tumour, degraded RNA); both leave. A patient with several files keeps one: the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R and the newest plate.

| step | files | patients |
|---|---|---|
| primary-tumour files on the GDC (sample type 01, and 03 for the leukaemia) | 10308 | 10122 |
| marked Do_not_use by the PanCanAtlas, dropped | 182 |  |
| excluded by the working groups' pathology review, dropped | 225 |  |
| after also dropping the working groups' pathology exclusions | 9901 | 9725 |
| one file per patient | 9725 | 9725 |
| oesophageal, stomach, ovarian and leukaemia tumours (sequenced only at BCGSC), … | 1135 | 1135 |
| glioblastomas (none on the lower-grade gliomas' sequencing route), dropped | 284 | 284 |
| clear-cell and papillary kidney tumours of the 2011 runs with 50 bp reads, drop… | 466 | 466 |
| shipped rows | 7840 | 7840 |

### 2. The flagged primary-tumour files by cancer type

Most pathology exclusions are prostate samples with degraded RNA and lung tumours without a clear adenocarcinoma or squamous histology.

| cancer type | PanCanAtlas Do_not_use | excluded by the working group's pathology review | kept (before one per patient) |
|---|---|---|---|
| Adrenocortical Carcinoma | 1 | 0 | 78 |
| Bladder Urothelial Carcinoma | 6 | 7 | 399 |
| Breast Invasive Carcinoma | 13 | 0 | 1098 |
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
| Lung Adenocarcinoma | 7 | 57 | 476 |
| Lung Squamous Cell Carcinoma | 16 | 0 | 495 |
| Mesothelioma | 0 | 4 | 83 |
| Ovarian Serous Cystadenocarcinoma | 3 | 0 | 423 |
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
| Lung Adenocarcinoma | 0 | 0 | 458 | 1 | 0 | yes |
| Ovarian Serous Cystadenocarcinoma | 418 | 0 | 0 | 5 | 0 | no (dropped) |
| Stomach Adenocarcinoma | 388 | 0 | 0 | 0 | 0 | no (dropped) |

### 4. The clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped

Most clear-cell kidney tumours were sequenced in UNC's 2011 runs with 50 bp reads, few papillary and no chromophobe ones (read length from the GDC read groups of each aliquot's alignment). A signature of the 50 bp runs learned outside the kidney tells clear-cell from papillary and chromophobe tumours, and models use it on that pair, so the tumours of those runs leave on both sides of the pair (curator's decision, 2026-12-07).

| cancer type | 45 bp reads | 48 bp reads | 50 bp reads | 76 bp reads | dropped |
|---|---|---|---|---|---|
| Kidney Chromophobe | 0 | 64 | 0 | 1 | 0 |
| Kidney Renal Clear Cell Carcinoma | 7 | 54 | 453 | 1 | 453 |
| Kidney Renal Papillary Cell Carcinoma | 0 | 266 | 13 | 0 | 13 |

### 5. The split holds out whole tissue source sites (site-and-study batches)

A tissue source site is one institution's submissions to one TCGA study, with 16 institution-and-type pairs on two codes (738 rows), four of them inside one study, so each holds one cancer type, and the site shows in the profile: random patients would put a test tumour's submission batch into training with its label. The institution itself trains for about 80% of test tumours. Every class spans at least 4 sites. The fewest sites: chromophobe kidney 4, adrenocortical 5 (71 of 78 at site OR, which trains in every split), uveal melanoma 6.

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
| Lung Adenocarcinoma | 459 | 33 | 83 |
| Bladder Urothelial Carcinoma | 395 | 35 | 50 |
| Lung Squamous Cell Carcinoma | 486 | 35 | 50 |
| Liver Hepatocellular Carcinoma | 362 | 37 | 145 |
| Colorectal Adenocarcinoma | 597 | 37 | 162 |
| Breast Invasive Carcinoma | 1083 | 40 | 149 |

### 6. Genes constant over the shipped rows are dropped

A gene with zero TPM in every shipped tumour carries nothing; no gene copies another exactly.

| step | columns |
|---|---|
| genes in a GENCODE v36 file | 60660 |
| constant over the shipped rows or a copy, dropped | 2346 |
| features kept | 58314 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 457,197,440 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 457,197,440 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: The 71 adrenocortical carcinomas of site OR train in every split and are never tested: with that site held out the class trained on 3 to 7 tumours, while a deployed model trains on all 78; the class is tested on its 7 tumours from the 4 other sites, 1 to 5 per split (Andrej, 2026-12-12, review issue 12).

## Data checks

### Feature summary

<details>
<summary>Show the table (58,316 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| cancer_type | category | 0 | 0 | 27 | Breast Invasive Carcinoma, Colorectal Adenocarcinoma, Uterine Corpus Endometria… |
| site_group | category | 0 | 0 | 618 | site AA, site BH, site DD, site CV, site DX, site HT, site A2, site E2, site DJ… |
| TSPAN6_ENSG00000000003 | float64 | 0 | 0 | 7822 | 17.7825, 30.2733, 36.5381, 44.3362, 14.9011, 22.1001, 3.1695, 24.2761, 23.7145,… |
| TNMD_ENSG00000000005 | float64 | 0 | 0 | 3990 | 0.0, 0.0406, 0.0421, 0.0434, 0.0447, 0.0342, 0.039, 0.0391, 0.0768, 0.0467 |
| DPM1_ENSG00000000419 | float64 | 0 | 0 | 7813 | 87.3807, 91.0053, 92.2222, 67.6642, 114.0108, 36.2534, 153.843, 96.4317, 88.847… |
| SCYL3_ENSG00000000457 | float64 | 0 | 0 | 7604 | 4.8063, 8.6113, 4.2231, 8.3877, 6.2699, 3.0638, 5.1505, 2.8518, 4.6628, 1.7359 |
| C1orf112_ENSG00000000460 | float64 | 0 | 0 | 7546 | 1.3022, 1.8972, 1.7392, 3.2071, 2.5497, 2.1636, 1.8638, 4.0413, 1.9876, 2.1325 |
| FGR_ENSG00000000938 | float64 | 0 | 0 | 7699 | 6.4701, 3.8985, 6.4739, 18.3931, 14.5246, 5.7341, 8.0136, 0.9415, 4.1382, 9.4151 |
| CFH_ENSG00000000971 | float64 | 0 | 0 | 7779 | 1.9334, 9.0145, 9.6786, 19.3118, 3.8014, 4.219, 2.3594, 4.2361, 8.7694, 7.0097 |
| FUCA2_ENSG00000001036 | float64 | 0 | 0 | 7804 | 60.7041, 64.5395, 22.478, 38.7013, 54.441, 23.9529, 59.6242, 25.7858, 28.3513, … |
| GCLC_ENSG00000001084 | float64 | 0 | 0 | 7755 | 15.3732, 12.4547, 19.1839, 11.237, 10.5781, 17.9618, 6.4877, 12.4426, 15.0128, … |
| NFYA_ENSG00000001167 | float64 | 0 | 0 | 7780 | 34.8769, 22.7429, 21.8562, 19.1994, 24.459, 29.531, 29.7037, 30.8178, 37.5743, … |
| STPG1_ENSG00000001460 | float64 | 0 | 0 | 7484 | 4.9251, 6.9798, 2.4599, 3.9967, 4.5605, 3.8892, 3.6129, 3.6324, 3.2773, 4.7305 |
| NIPAL3_ENSG00000001461 | float64 | 0 | 0 | 7761 | 2.1095, 8.9656, 13.5861, 5.1502, 8.6189, 8.3394, 15.7395, 20.2242, 29.1829, 14.… |
| LAS1L_ENSG00000001497 | float64 | 0 | 0 | 7690 | 12.3866, 14.756, 17.8828, 11.2519, 13.8465, 20.2208, 9.5657, 20.2874, 12.7967, … |
| ENPP4_ENSG00000001561 | float64 | 0 | 0 | 7757 | 2.7286, 14.4056, 15.5061, 2.9295, 27.1765, 6.3503, 20.8318, 8.1864, 4.8074, 1.1… |
| SEMA3F_ENSG00000001617 | float64 | 0 | 0 | 7817 | 20.0311, 2.2846, 1.8841, 32.6849, 36.7767, 3.0071, 40.1176, 59.7204, 1.1815, 26… |
| CFTR_ENSG00000001626 | float64 | 0 | 0 | 5455 | 0.0, 0.0069, 0.0064, 0.0055, 0.0137, 0.0063, 0.0051, 0.007, 0.0154, 0.0152 |
| ANKIB1_ENSG00000001629 | float64 | 0 | 0 | 7785 | 22.2167, 40.9061, 6.6287, 11.1462, 12.775, 19.9513, 52.4008, 34.031, 5.1794, 32… |
| CYP51A1_ENSG00000001630 | float64 | 0 | 0 | 7216 | 0.0, 0.0165, 0.2285, 2.4339, 1.5201, 1.3621, 0.0907, 0.2433, 0.0292, 2.1048 |
| KRIT1_ENSG00000001631 | float64 | 0 | 0 | 7256 | 2.4782, 2.9598, 3.0935, 2.0694, 3.7096, 2.7642, 2.4686, 3.4357, 2.409, 2.9023 |
| RAD52_ENSG00000002016 | float64 | 0 | 0 | 7612 | 7.6248, 7.1653, 5.9961, 5.7152, 3.5683, 4.8851, 5.0639, 5.7672, 7.3141, 4.8652 |
| MYH16_ENSG00000002079 | float64 | 0 | 0 | 3321 | 0.0, 0.0796, 0.0447, 0.012, 0.054, 0.0247, 0.0678, 0.0403, 0.0141, 0.042 |
| BAD_ENSG00000002330 | float64 | 0 | 0 | 7768 | 12.198, 30.8037, 12.4937, 21.6048, 20.0586, 20.5504, 18.0921, 10.8621, 18.7669,… |
| LAP3_ENSG00000002549 | float64 | 0 | 0 | 7815 | 34.7203, 122.9316, 70.8196, 73.793, 88.6881, 71.9625, 36.2681, 21.4454, 91.8169… |
| CD99_ENSG00000002586 | float64 | 0 | 0 | 7832 | 85.5985, 79.3322, 138.4623, 92.3113, 93.1644, 48.1958, 119.254, 33.6514, 233.83… |
| HS3ST1_ENSG00000002587 | float64 | 0 | 0 | 7569 | 4.4902, 1.2346, 0.9772, 0.4401, 0.0, 1.6185, 1.7415, 0.2286, 0.601, 0.3741 |
| AOC1_ENSG00000002726 | float64 | 0 | 0 | 6977 | 0.0, 0.0336, 0.0764, 0.0789, 0.0367, 0.0159, 0.2578, 0.0903, 0.1103, 0.018 |
| WNT16_ENSG00000002745 | float64 | 0 | 0 | 4121 | 0.0, 0.0208, 0.019, 0.0213, 0.0513, 0.0167, 0.0412, 0.0453, 0.0392, 0.0388 |
| HECW1_ENSG00000002746 | float64 | 0 | 0 | 4663 | 0.0, 0.0049, 0.0224, 0.0145, 0.0086, 0.0148, 0.0299, 0.0044, 0.004, 0.005 |
| MAD1L1_ENSG00000002822 | float64 | 0 | 0 | 4105 | 0.0, 0.1005, 0.0961, 0.0469, 0.0656, 0.1801, 0.093, 0.0834, 0.1629, 0.1115 |
| LASP1_ENSG00000002834 | float64 | 0 | 0 | 7823 | 178.5489, 120.276, 141.7001, 142.2419, 78.1016, 149.3801, 24.2243, 80.3881, 39.… |
| SNX11_ENSG00000002919 | float64 | 0 | 0 | 7725 | 22.4636, 22.6716, 27.3557, 21.1688, 24.5761, 19.764, 18.1457, 13.2168, 19.0733,… |
| TMEM176A_ENSG00000002933 | float64 | 0 | 0 | 7805 | 15.8249, 34.5451, 3.0644, 5.7998, 9.3449, 7.4316, 5.2884, 11.3389, 4.2789, 7.55… |
| M6PR_ENSG00000003056 | float64 | 0 | 0 | 7815 | 52.8853, 68.6041, 56.0534, 9.5013, 34.6427, 37.4295, 5.5045, 53.61, 46.7376, 63… |
| KLHL13_ENSG00000003096 | float64 | 0 | 0 | 7465 | 0.0, 0.244, 0.2844, 0.5733, 0.3256, 0.1535, 0.7788, 0.6115, 0.5083, 0.2134 |
| CYP26B1_ENSG00000003137 | float64 | 0 | 0 | 7456 | 0.0, 1.3161, 0.5168, 1.7942, 1.2116, 1.6025, 0.6418, 1.1551, 0.5968, 1.1533 |
| ICA1_ENSG00000003147 | float64 | 0 | 0 | 7757 | 23.3557, 8.4848, 0.7573, 41.0511, 5.0694, 0.4854, 26.1262, 1.3094, 1.3423, 25.5… |
| DBNDD1_ENSG00000003249 | float64 | 0 | 0 | 7782 | 3.6556, 9.683, 7.0363, 33.8246, 3.2943, 2.0643, 19.0641, 23.8865, 3.537, 14.8581 |
| ALS2_ENSG00000003393 | float64 | 0 | 0 | 7650 | 7.5793, 8.8739, 6.7677, 8.0396, 7.6872, 9.362, 5.7242, 5.0607, 5.0974, 4.5347 |
| CASP10_ENSG00000003400 | float64 | 0 | 0 | 7661 | 4.1268, 2.0299, 3.8071, 10.298, 18.0966, 2.3972, 3.206, 2.6565, 2.6864, 2.2196 |
| CFLAR_ENSG00000003402 | float64 | 0 | 0 | 7708 | 11.2377, 11.0942, 11.8129, 5.1299, 16.6928, 9.1597, 8.8623, 7.7885, 11.3802, 21… |
| TFPI_ENSG00000003436 | float64 | 0 | 0 | 7613 | 2.0687, 0.7985, 1.4057, 1.0633, 1.7317, 2.3251, 0.6971, 2.0606, 1.1307, 3.6499 |
| NDUFAF7_ENSG00000003509 | float64 | 0 | 0 | 7607 | 10.2148, 7.1972, 10.5981, 8.4171, 10.4013, 9.295, 11.1706, 8.9286, 11.1494, 10.… |
| RBM5_ENSG00000003756 | float64 | 0 | 0 | 7749 | 39.4556, 15.3828, 10.2037, 24.7409, 9.8242, 22.2673, 18.6524, 12.0777, 26.6596,… |
| MTMR7_ENSG00000003987 | float64 | 0 | 0 | 6210 | 0.0, 0.3979, 0.4079, 0.2608, 0.4965, 0.2909, 0.4828, 0.3003, 0.5539, 0.367 |
| SLC7A2_ENSG00000003989 | float64 | 0 | 0 | 7698 | 0.2182, 0.0, 0.3577, 0.4168, 2.7215, 0.4436, 7.9802, 9.3345, 3.2596, 0.4236 |
| ARF5_ENSG00000004059 | float64 | 0 | 0 | 7830 | 209.6977, 182.2768, 101.0092, 91.7967, 187.2233, 157.1268, 138.0465, 178.5987, … |
| SARM1_ENSG00000004139 | float64 | 0 | 0 | 7155 | 1.7517, 0.4652, 0.7547, 0.9679, 1.0185, 1.1878, 1.5157, 0.5475, 0.2153, 1.0544 |
| POLDIP2_ENSG00000004142 | float64 | 0 | 0 | 7816 | 133.7901, 169.9432, 111.34, 133.1069, 154.0067, 160.8422, 148.823, 112.3761, 10… |
| PLXND1_ENSG00000004399 | float64 | 0 | 0 | 7808 | 33.2304, 14.2935, 32.5326, 68.6725, 23.2894, 27.2782, 15.6924, 13.2905, 28.4158… |
| AK2_ENSG00000004455 | float64 | 0 | 0 | 7781 | 36.7805, 35.6698, 34.3132, 48.8854, 54.2578, 39.59, 21.7088, 30.564, 35.6839, 2… |
| CD38_ENSG00000004468 | float64 | 0 | 0 | 7419 | 0.0495, 0.2836, 0.6328, 0.3236, 0.3219, 0.1904, 0.3927, 0.5219, 0.1752, 0.8116 |
| FKBP4_ENSG00000004478 | float64 | 0 | 0 | 7826 | 80.4286, 28.9751, 59.0561, 105.8039, 70.8328, 78.0511, 142.8975, 34.43, 57.8385… |
| KDM1A_ENSG00000004487 | float64 | 0 | 0 | 7811 | 47.2255, 52.4481, 61.206, 47.4056, 35.6932, 64.4916, 53.1375, 58.029, 39.7969, … |
| RBM6_ENSG00000004534 | float64 | 0 | 0 | 7789 | 12.4907, 25.0356, 30.4384, 18.6862, 22.2979, 28.3465, 33.3869, 27.9502, 35.5995… |
| CAMKK1_ENSG00000004660 | float64 | 0 | 0 | 7663 | 4.5242, 5.7965, 4.7457, 9.5552, 3.0637, 0.3109, 7.1567, 5.4678, 10.343, 3.9833 |
| RECQL_ENSG00000004700 | float64 | 0 | 0 | 7759 | 1.1676, 36.6797, 7.0884, 8.3152, 13.4188, 4.4923, 16.2849, 11.3618, 2.1476, 1.5… |
| VPS50_ENSG00000004766 | float64 | 0 | 0 | 7614 | 6.6535, 8.333, 10.1718, 5.1555, 8.0434, 7.5967, 5.1284, 8.2469, 4.4228, 7.9222 |
| HSPB6_ENSG00000004776 | float64 | 0 | 0 | 7439 | 0.0, 0.5026, 0.1804, 0.2483, 0.7094, 0.311, 0.5696, 0.2267, 5.6067, 1.3781 |

(58,256 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (27 rows)</summary>

| cancer_type | count | pct |
|---|---|---|
| Breast Invasive Carcinoma | 1083 | 13.81 |
| Colorectal Adenocarcinoma | 597 | 7.61 |
| Uterine Corpus Endometrial Carcinoma | 528 | 6.73 |
| Head and Neck Squamous Cell Carcinoma | 514 | 6.56 |
| Brain Lower Grade Glioma | 514 | 6.56 |
| Thyroid Carcinoma | 500 | 6.38 |
| Lung Squamous Cell Carcinoma | 486 | 6.2 |
| Lung Adenocarcinoma | 459 | 5.85 |
| Prostate Adenocarcinoma | 405 | 5.17 |
| Bladder Urothelial Carcinoma | 395 | 5.04 |
| Liver Hepatocellular Carcinoma | 362 | 4.62 |
| Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma | 300 | 3.83 |
| Kidney Renal Papillary Cell Carcinoma | 266 | 3.39 |
| Sarcoma | 223 | 2.84 |
| Pheochromocytoma and Paraganglioma | 178 | 2.27 |
| Pancreatic Adenocarcinoma | 151 | 1.93 |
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
| TSPAN6_ENSG00000000003 | 7840 | 53.035 | 45.9068 | 0.3634 | 769.022 |
| TNMD_ENSG00000000005 | 7840 | 3.77658 | 86.9461 | 0 | 5573.01 |
| DPM1_ENSG00000000419 | 7840 | 101.211 | 57.2611 | 1.5341 | 992.873 |
| SCYL3_ENSG00000000457 | 7840 | 7.56667 | 5.1261 | 0.1565 | 65.5865 |
| C1orf112_ENSG00000000460 | 7840 | 4.97364 | 4.35178 | 0.0166 | 85.8808 |
| FGR_ENSG00000000938 | 7840 | 10.7512 | 12.5424 | 0.0309 | 231.251 |
| CFH_ENSG00000000971 | 7840 | 48.7215 | 124.612 | 0.0983 | 2327.72 |
| FUCA2_ENSG00000001036 | 7840 | 58.5706 | 35.1378 | 1.2686 | 837.965 |
| GCLC_ENSG00000001084 | 7840 | 25.6412 | 42.9321 | 0.4816 | 862.468 |
| NFYA_ENSG00000001167 | 7840 | 32.6675 | 23.492 | 1.5385 | 886.907 |
| STPG1_ENSG00000001460 | 7840 | 5.05956 | 3.57654 | 0.0165 | 71.4457 |
| NIPAL3_ENSG00000001461 | 7840 | 20.3094 | 21.7145 | 0.071 | 356.685 |
| LAS1L_ENSG00000001497 | 7840 | 15.2432 | 6.78744 | 1.6766 | 97.3651 |
| ENPP4_ENSG00000001561 | 7840 | 20.4338 | 20.8604 | 0 | 601.716 |
| SEMA3F_ENSG00000001617 | 7840 | 56.0148 | 59.955 | 0.3796 | 1568.4 |
| CFTR_ENSG00000001626 | 7840 | 9.62706 | 32.693 | 0 | 971.312 |
| ANKIB1_ENSG00000001629 | 7840 | 30.0276 | 20.8685 | 0.5141 | 287.847 |
| CYP51A1_ENSG00000001630 | 7840 | 2.7421 | 2.92489 | 0 | 57.5175 |
| KRIT1_ENSG00000001631 | 7840 | 3.56307 | 1.68762 | 0.0775 | 33.926 |
| RAD52_ENSG00000002016 | 7840 | 7.79012 | 5.58339 | 0.1141 | 99.4277 |
| MYH16_ENSG00000002079 | 7840 | 0.266113 | 1.34798 | 0 | 57.0366 |
| BAD_ENSG00000002330 | 7840 | 24.5625 | 14.661 | 0.3769 | 284.295 |
| LAP3_ENSG00000002549 | 7840 | 96.1805 | 67.6382 | 1.2358 | 741.581 |
| CD99_ENSG00000002586 | 7840 | 155.734 | 148.748 | 2.5223 | 2067.04 |
| HS3ST1_ENSG00000002587 | 7840 | 8.0068 | 13.7173 | 0 | 226.995 |
| AOC1_ENSG00000002726 | 7840 | 39.9488 | 155.554 | 0 | 7601.36 |
| WNT16_ENSG00000002745 | 7840 | 0.903876 | 7.41128 | 0 | 421.577 |
| HECW1_ENSG00000002746 | 7840 | 0.63428 | 2.00751 | 0 | 101.788 |
| MAD1L1_ENSG00000002822 | 7840 | 0.401212 | 1.31186 | 0 | 37.298 |
| LASP1_ENSG00000002834 | 7840 | 115.401 | 102.516 | 2.3232 | 3170.83 |
| SNX11_ENSG00000002919 | 7840 | 23.0987 | 11.5229 | 1.4027 | 268.313 |
| TMEM176A_ENSG00000002933 | 7840 | 100.534 | 188.158 | 0.1355 | 2093.11 |
| M6PR_ENSG00000003056 | 7840 | 61.8669 | 38.3326 | 0.5208 | 583.997 |
| KLHL13_ENSG00000003096 | 7840 | 6.23087 | 10.462 | 0 | 244.549 |
| CYP26B1_ENSG00000003137 | 7840 | 7.01177 | 17.624 | 0 | 570.556 |
| ICA1_ENSG00000003147 | 7840 | 22.893 | 21.4464 | 0.0726 | 278.733 |
| DBNDD1_ENSG00000003249 | 7840 | 25.8659 | 26.5906 | 0.0147 | 348.64 |
| ALS2_ENSG00000003393 | 7840 | 9.24906 | 4.91013 | 0.4039 | 79.1642 |
| CASP10_ENSG00000003400 | 7840 | 8.33767 | 7.06309 | 0.0634 | 85.602 |
| CFLAR_ENSG00000003402 | 7840 | 14.0056 | 8.56884 | 0.7184 | 116.852 |
| TFPI_ENSG00000003436 | 7840 | 14.3005 | 30.2547 | 0.0167 | 491.533 |
| NDUFAF7_ENSG00000003509 | 7840 | 11.6187 | 5.27394 | 0.8593 | 85.3155 |
| RBM5_ENSG00000003756 | 7840 | 20.846 | 11.6292 | 0.5962 | 127.886 |
| MTMR7_ENSG00000003987 | 7840 | 1.48622 | 3.22589 | 0 | 137.069 |
| SLC7A2_ENSG00000003989 | 7840 | 39.1997 | 100.192 | 0 | 1986.93 |
| ARF5_ENSG00000004059 | 7840 | 190.535 | 84.3526 | 8.5193 | 1289.33 |
| SARM1_ENSG00000004139 | 7840 | 2.09216 | 2.03449 | 0 | 20.4898 |
| POLDIP2_ENSG00000004142 | 7840 | 166.755 | 68.0334 | 11.2282 | 967.338 |
| PLXND1_ENSG00000004399 | 7840 | 44.9649 | 39.3529 | 1.8103 | 474.762 |
| AK2_ENSG00000004455 | 7840 | 42.9002 | 19.1472 | 1.8344 | 231.255 |
| CD38_ENSG00000004468 | 7840 | 9.35038 | 19.9512 | 0 | 285.766 |
| FKBP4_ENSG00000004478 | 7840 | 114.485 | 109.665 | 3.777 | 2398.1 |
| KDM1A_ENSG00000004487 | 7840 | 68.096 | 40.5569 | 1.7439 | 1196.3 |
| RBM6_ENSG00000004534 | 7840 | 35.4029 | 20.1713 | 1.2777 | 189.962 |
| CAMKK1_ENSG00000004660 | 7840 | 7.81853 | 9.18108 | 0.0546 | 176.012 |
| RECQL_ENSG00000004700 | 7840 | 18.7243 | 16.8669 | 0.0363 | 625.851 |
| VPS50_ENSG00000004766 | 7840 | 8.87451 | 5.62658 | 0.3008 | 141.815 |
| HSPB6_ENSG00000004776 | 7840 | 16.8296 | 65.2239 | 0 | 1703.76 |
| ARHGAP33_ENSG00000004777 | 7840 | 11.0047 | 14.6104 | 0.0319 | 247.454 |
| NDUFAB1_ENSG00000004779 | 7840 | 123.375 | 68.1182 | 5.8267 | 940.01 |

(58,254 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| cancer_type | 1 | Breast Invasive Carcinoma | 1083 | 13.81 |
| cancer_type | 2 | Colorectal Adenocarcinoma | 597 | 7.61 |
| cancer_type | 3 | Uterine Corpus Endometrial Carcinoma | 528 | 6.73 |
| cancer_type | 4 | Head and Neck Squamous Cell Carcinoma | 514 | 6.56 |
| cancer_type | 5 | Brain Lower Grade Glioma | 514 | 6.56 |
| site_group | 1 | site AA | 162 | 2.07 |
| site_group | 2 | site BH | 149 | 1.9 |
| site_group | 3 | site DD | 145 | 1.85 |
| site_group | 4 | site CV | 135 | 1.72 |
| site_group | 5 | site DX | 109 | 1.39 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
