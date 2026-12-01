---
report_format: data-foundry-report-v2
unique_name: sarcoma_methylation_classification
container_format: 2
checksum: v2:b2104e02c4aa5cb7b206f816687f65a7197724aed4e9219706b897f248059ba0
build: null
build_stale: false
data:
  n_rows: 1077
  n_features: 405845
  dtypes:
    category: 4
    float32: 405842
  n_test_dataset_rows: null
task:
  target: methylation_class
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: iid
  stratify_on: methylation_class
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'IID over patients, stratified on the class: one tumour per patient, and
    the classifier types new patients'' tumours. The larger hidden group is the referring
    centre (`Supplier`, 31 centres and studies, dropped): removing all tumours of
    a test tumour''s centre from training raises its log loss to 0.80 against 0.235
    for removing as many random tumours of the same classes (about +0.57, from +0.09
    to +1.5 by centre; the comparison scores only tumours whose class keeps a training
    tumour, so it is approximate). Grouping by centre gives 0.86 against 0.18 under
    IID, but leaves about 74 test tumours per fold whose class has no training tumour,
    as 18 classes take 90% or more of their cases from one centre; so the split stays
    IID and the scores hold for a new patient of a known centre more than for a new
    lab. The array slide sits inside the centre: 740 of the 1,077 tumours share an
    array slide (Sentrix chip) with a tumour of their class, which a new patient''s
    tumour never does. Removing a test fold''s slide mates from training costs 0.019
    more log loss than removing as many random tumours of the same classes (logistic
    regression; 0.057 for 5 nearest neighbours; 6 folds each), so the scores are slightly
    optimistic. Grouping by slide would leave about 13 test tumours per fold whose
    class has no training tumour.'
  n_train:
    min: 718
    max: 718
  n_test:
    min: 359
    max: 359
bundle_checks:
  ok: true
  errors: []
  warnings:
  - task_stratify_high_cardinality
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted: {}
decisions:
- 'Target: four chondrosarcoma subgroups shipped as the source''s two class families'
- 'Probes: GEO''s matrices minus the paper''s SNP and non-unique probe lists'
- Array type follows the class
---

# sarcoma_methylation_classification

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `methylation_class`, scored with `log_loss` on IID splits. 1,077 rows and 405,845 features. Source: Other (2020).

Not built yet. The current definition gives checksum `v2:b2104e02c4aa5cb7b206f816687f65a7197724aed4e9219706b897f248059ba0`.

## In brief

**Question.** Which methylation class, the tumour type a DNA-methylation classifier assigns, does a bone or soft-tissue tumour belong to, judged from its methylation profile and where it grew?

**Use case.** A pathologist uploads a sarcoma's methylation array to a classifier at diagnosis and uses the class to confirm, refine or revise the histological diagnosis; the source runs such a classifier, and in its validation 29 of 59 cases where the two disagreed were revised in favour of the class.

**One row.** One tumour of the source's reference set: 1,077 cases, one per patient, the dated ones profiled from 2013 to 2019 on two array types and sent by 31 centres and studies, 28 of them non-tumour control tissue.

**Predicted.** Its methylation class, one of 63: 60 tumour classes, most of them one WHO tumour type (chordoma the largest with 59 cases, ten classes of 7), and 3 kinds of control tissue.

**Known at prediction time.** The methylation levels of 405,842 CpG sites in the tumour's DNA, the tumour's site (and its tissue: bone, soft tissue, skin, viscera, intracranial), and whether it is a primary tumour, a recurrence or a metastasis.

**What the test data stands for.** Random patients, so the test data stands for new patients' tumours, mostly from centres the training data has seen: without its centre in training a tumour scores about 0.8 log loss against 0.24. A split by centre would leave about 74 test tumours per fold with no training tumour of their class.

**Our changes to the source.** Four chondrosarcoma subgroups that only the clustering separates are merged into the source's two class families; the histological diagnosis, the referring centre and the DNA material are not inputs.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are what the classifier sees at diagnosis, but the reference cases are prototypical (a quarter of the later validation cases reached no class, and 'no match' cannot be scored here), some classes were designated by clustering these same profiles, and the array type follows the class (31 of 63 classes on one type only).

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/sarcoma_methylation_classification.md`](../../../../curation/records/sarcoma_methylation_classification.md)
- The original source: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE140686>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/sarcoma_methylation_classification/`. To get them:

```text
We download GEO's processed matrices of GSE140686 (minfi `preprocessIllumina` per sample, 2019-11-19; the
450k matrix 1.6 GB, the EPIC matrix 3.3 GB), the paper's Supplementary Data 1 (the class of each reference
case) and 2 (the class table), and the four probe lists the paper's filter counts come from (the training
code of the Heidelberg brain tumour classifier, github.com/mwsill/mnp_training, pinned to commit ece7262).
We leave out the IDATs (`GSE140686_RAW.tar`, 18 GB) and the signal-intensity matrices (10 GB).

mkdir -p local-data-warehouse/sarcoma_methylation_classification/filter
cd local-data-warehouse/sarcoma_methylation_classification
GEO=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE140nnn/GSE140686/suppl
wget $GEO/GSE140686_GPL13534_matrix_processed.txt.gz $GEO/GSE140686_GPL21145_matrix_processed.txt.gz
ESM=https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-20603-4/MediaObjects
wget $ESM/41467_2020_20603_MOESM4_ESM.xlsx $ESM/41467_2020_20603_MOESM5_ESM.xlsx
MNP=https://raw.githubusercontent.com/mwsill/mnp_training/ece7262015b896d31078d8125091c83c06158d59/filter
for f in xy_11551probes.vh20151030.txt snp_7998probes.vh20151030.txt amb_3965probes.vh20151030.txt \
    epicV1B2_32260probes.vh20160325.txt; do wget -P filter $MNP/$f; done
```

On first use, `_prepare_raw_files` writes `reference_betas.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/sarcoma_methylation_classification   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/sarcoma_methylation_classification   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE140686 |
| year | 2020 |
| domain | medical & healthcare |
| license | No licence stated on GEO for GSE140686; the paper and its supplementary data are CC BY 4.0; the probe lists of mnp_training are MIT |
| data_tags | IID, Timeless |
| reference | koelsche2021sarcoma |
| rows x columns | 1,077 x 405,846 |
| task.target | methylation_class |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | iid |
| task.stratify_on | methylation_class |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The paper reports for its cross-validation 'an estimated error rate of 1.95% for raw scores and 0.65% for calibrated scores and a multi-class area under receiver operating characteristic curve of 0.99 and a Brier score of 0.05' (Methods, Classifier development): three metrics side by side, none named as the criterion (MET-5). The calibrated-score cut-off of 0.9 decides whether a case gets a class at all, not which one, so it fixes no threshold metric (MET-7). GEO and the classifier's site define none. |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `site`, `site_tissue`, `manifestation`, `methylation_class`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{koelsche2021sarcoma,
  title={Sarcoma classification by {DNA} methylation profiling},
  author={Koelsche, Christian and Schrimpf, Daniel and Stichel, Damian and Sill, Martin and Sahm, Felix and
          Reuss, David E. and Blattner, Mirjam and Worst, Barbara and Heilig, Christoph E. and Beck, Katja
          and others},
  journal={Nature Communications},
  volume={12},
  number={1},
  pages={498},
  year={2021},
  doi={10.1038/s41467-020-20603-4}
}
```

</details>

## Sample rows

The first 5 of 1,077 rows of the final frame (random rows: the frame is shuffled); 12 of 405,846 columns, the target first. Cells are cut at 40 characters.

| methylation_class | site | site_tissue | manifestation | cg00000029 | cg00000109 | cg00000165 | cg00000236 | cg00000289 | cg00000292 | cg00000321 | cg00000363 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| myxoid liposarcoma | Soft tissue, trunk, paraspinal | Soft tissue | Metastasis | 0.333741 | 0.696519 | 0.129435 | 0.602498 | 0.735984 | 0.28297 | 0.189232 | 0.133835 |
| myositis proliferans | Soft tissue, limbs, upper limbs, muscul… | Soft tissue | Primary | 0.22971 | 0.756598 | 0.233523 | 0.798985 | 0.916673 | 0.592549 | 0.185324 | 0.199202 |
| dermatofibrosarcoma protuberans | Soft tissue, limbs, lower limbs, subcut… | Soft tissue | Primary | 0.165382 | 0.82495 | 0.19028 | 0.763205 | 0.705953 | 0.504118 | 0.0960076 | 0.137322 |
| chordoma | Bone, spine | Bone | Primary | 0.776027 | 0.828872 | 0.135938 | 0.601592 | 0.653309 | 0.322295 | 0.140779 | 0.463433 |
| chondrosarcoma (family) | Bone, thorax, sternum | Bone | Primary | 0.557026 | 0.741746 | 0.384592 | 0.809027 | 0.869074 | 0.70474 | 0.479098 | 0.620526 |

## Curation notes

We start with GEO's processed beta matrices of GSE140686 (450k and EPIC) and the paper's Supplementary Data 1 (Koelsche et al. 2021), which gives the methylation class of each of the 1,077 reference cases.

- Prediction point: a bone or soft-tissue tumour has been profiled on a methylation array at diagnosis, and the model assigns its methylation class from the profile, the site and the manifestation. The histological diagnosis is not an input.
- Rows: the 1,077 reference cases (485 on 450k, 592 on EPIC), one per patient ("All samples of the reference and validation set are from individual/different patients", Methods); GEO's sample names are Supplementary Data 1's `ID` for all 1,077. GEO's 428 validation cases are left out: their labels are institutional diagnoses and the classifier's own calls (Supplementary Data 3).
- Target: the methylation class. The classes come from "Unsupervised clustering, respecting the minimal number of seven cases per group" of examined, molecularly tested cases; Supplementary Data 2 places 48 tumour classes as one WHO entity, 8 as a subgroup, 3 as combining entities, 3 as not WHO entities. The four subgroups of conventional chondrosarcoma (60 cases, one histology) are told apart by the clustering alone, and the paper's cross-validation errors "predominantly occurred" among them and three classes with BCOR alterations; they ship as the source's two class families (18 and 42 cases), whose scores the classifier adds up (SEL-4). The other subgroup and non-WHO classes stay, each defined outside the clustering too (a BCOR or CIC fusion, a MYOD1 or DICER1 mutation, retained H3K27 trimethylation, a histological subtype). 63 classes; the ten of 7 cases (2 or 3 per test fold) are 6.5% of the test rows and carry 12% of a random forest's log loss (3 folds) and 20% of a logistic regression's (9 folds). The classes of 9 cases or fewer are 15.8% of the rows and carry 27% to 40% of the loss, above the 22% kept for sarcoma (TP-8).
- Controls: the three classes of non-tumour tissue (blood 10, skeletal muscle 8, reactive tissue 10) stay, as the classifier has them for samples with too little tumour; the blood controls are EDTA blood, not tissue. The clinical columns recognise them: all 28 lack `manifestation`, and a missing manifestation with one of three sites flags the 28 and 4 tumours; every reactive-tissue control is a missing manifestation with site `Soft tissue, trunk, paraspinal` (10 of 10). Format features built on this (missing values, exact 0 and 1 betas) moved a logistic regression's log loss from 0.1119 to 0.1116, inside the noise (LEAK-13).
- Features: GEO's beta values, processed per sample (minfi `preprocessIllumina`); the paper's later correction for array and material over all samples (limma `removeBatchEffect`) is not in them, so no value depends on another case's (LEAK-30 does not apply). GEO holds the same 408,768 CpG probes for both arrays, none on X or Y, against the paper's 428,230; we drop the 2,926 on the paper's filter lists (1,681 near a common SNP, a germline genotype; 1,283 that do not map uniquely; 38 on both), which leaves 405,842. No probe is constant or a copy of another, no two tumours are identical, and the closest pairs (Pearson 0.98 to 0.99) are blood controls. Stored as float32 (7 significant digits; the arrays measure about 3).
- Missing and exact values: 18,544 betas in 7,255 probes are missing (at most 232 in a tumour), mostly on one array type, and stay missing; their pattern alone scores macro ROC AUC 0.81 against 0.996 for the betas. Exact betas of 0 and 1 (0.47%, where background correction sets a channel to zero) are more frequent on 450k and frozen samples, and their pattern alone scores 0.75 to 0.84 (the leak probes' number format). Every case went through the same processing, so both follow the array, the material and the value, not a recording by class (LEAK-13); kept.
- Clinical columns: `site`, `site_tissue` and `manifestation` ship as categories, known when the tumour is sent. `site` is Supplementary Data 1's site with its parts stripped of spaces and joined by ", " and four misspellings fixed (`Soft tisse`, `abomen`, `thracic wall`, `pevic girdle`), which leaves 186 places for the 197 spellings, 88 missing; `Blood` is the 10 blood controls. Four femurs are listed under upper limbs (`Bone, limbs, upper limbs, femur`) and stay as written. `site_tissue` is its first part (bone, soft tissue, skin, visceral, intracranial, lymph node, blood). `manifestation` is primary, recurrence or metastasis, missing for the 28 controls and 28 tumours. Dropped: `Diagnosis` (the histology that, with the clustering, set the class), `Supplier` (31 centres and studies; 18 classes take 90% or more from one), `Batch` (the array date), `DNA` (its `EDTA blood` is the blood control class, and it disagrees with GEO's material for 51 cases), the tumour cell content (estimated from the profile by a model), `IDAT` and `Colour`.
- Potential leak, kept on purpose: the betas give the array type away (ROC AUC 1.00, logistic regression, 3 folds), and 31 of the 63 classes are on one array type only (313 cases). The shortcut is small: EPIC tumours of the two-array classes put 0.044 of their probability on EPIC-only classes, 450k tumours 0.024 (9 folds). Revisit with the IDATs. The record carries `Class-dependent Recording` for it.
- Anomaly: Supplementary Data 2's group sizes differ by one case from Supplementary Data 1's counts for three classes (malignant peripheral nerve sheath tumour 27 against 26, solitary fibrous tumour 27 against 26, mesenchymal chondrosarcoma 9 against 8); the shipped classes are Supplementary Data 1's.
- Note: 40 arrays (35 + 5) are also in the Heidelberg CNS tumour series (cns_tumor_methylation_classification), with the same Sentrix IDs: 35 in GSE90496 (`REFERENCE_SAMPLE` 717, 721, 722, 725, 727, 729, 730, 731, 741, 744, 748, 755, 756, 759, 788, 798, 800 to 807, 811, 814, 820, 971, 973, 976, 977, 979 to 982) and 5 in GSE109379 (580, 600, 750, 939, 972): 10 schwannomas, 9 solitary fibrous tumours, 8 chordomas, 9 melanomas and 4 Ewing sarcomas, all from Heidelberg and Tübingen neuropathology. The tasks differ (PROV-7); dropping them here would cut melanoma from 12 cases to 3.
- Time basis: Timeless: the methylation class of a profiled tumour does not change once it is assigned; the reference cases are banked tumours of 1,077 patients, sent by 31 centres and studies and profiled from 2013 to 2019 (an array date the definition drops), so when a tumour was profiled plays no role. Not tested: tumours from a centre the reference set does not hold, or profiled on a later array.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `methylation_class`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 1,077 rows (SPLIT-33).

IID over patients, stratified on the class: one tumour per patient, and the classifier types new patients' tumours. The larger hidden group is the referring centre (`Supplier`, 31 centres and studies, dropped): removing all tumours of a test tumour's centre from training raises its log loss to 0.80 against 0.235 for removing as many random tumours of the same classes (about +0.57, from +0.09 to +1.5 by centre; the comparison scores only tumours whose class keeps a training tumour, so it is approximate). Grouping by centre gives 0.86 against 0.18 under IID, but leaves about 74 test tumours per fold whose class has no training tumour, as 18 classes take 90% or more of their cases from one centre; so the split stays IID and the scores hold for a new patient of a known centre more than for a new lab. The array slide sits inside the centre: 740 of the 1,077 tumours share an array slide (Sentrix chip) with a tumour of their class, which a new patient's tumour never does. Removing a test fold's slide mates from training costs 0.019 more log loss than removing as many random tumours of the same classes (logistic regression; 0.057 for 5 nearest neighbours; 6 folds each), so the scores are slightly optimistic. Grouping by slide would leave about 13 test tumours per fold whose class has no training tumour.

10 repeat(s) x 3 fold(s) with seed 4267; train 718 rows, test 359 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 718 | 359 |
| 0 | 1 | 718 | 359 |
| 0 | 2 | 718 | 359 |
| 1 | 0 | 718 | 359 |
| 1 | 1 | 718 | 359 |
| 1 | 2 | 718 | 359 |
| 2 | 0 | 718 | 359 |
| 2 | 1 | 718 | 359 |
| 2 | 2 | 718 | 359 |
| 3 | 0 | 718 | 359 |
| 3 | 1 | 718 | 359 |
| 3 | 2 | 718 | 359 |
| 4 | 0 | 718 | 359 |
| 4 | 1 | 718 | 359 |
| 4 | 2 | 718 | 359 |
| 5 | 0 | 718 | 359 |
| 5 | 1 | 718 | 359 |
| 5 | 2 | 718 | 359 |
| 6 | 0 | 718 | 359 |
| 6 | 1 | 718 | 359 |
| 6 | 2 | 718 | 359 |
| 7 | 0 | 718 | 359 |
| 7 | 1 | 718 | 359 |
| 7 | 2 | 718 | 359 |
| 8 | 0 | 718 | 359 |
| 8 | 1 | 718 | 359 |
| 8 | 2 | 718 | 359 |
| 9 | 0 | 718 | 359 |
| 9 | 1 | 718 | 359 |
| 9 | 2 | 718 | 359 |

</details>

## Decisions

### 1. Target: four chondrosarcoma subgroups shipped as the source's two class families

The four subgroups of conventional chondrosarcoma come from the clustering alone (category 2 of Supplementary Data 2; all 60 cases are histologically conventional chondrosarcoma), and the paper's cross-validation errors 'predominantly occurred' between them and among three classes with BCOR alterations. The classifier adds their scores up into two methylation class families, the IDH-mutant subgroups and the others, which ship as the classes (SEL-4).

| shipped as | source class | 450k | EPIC | category (Supplementary Data 2) |
|---|---|---|---|---|
| chondrosarcoma (IDH) (family) | chondrosarcoma (IDH group A) | 12 | 17 | category 2 |
| chondrosarcoma (IDH) (family) | chondrosarcoma (IDH group B) | 0 | 13 | category 2 |
| chondrosarcoma (family) | chondrosarcoma (group A) | 4 | 5 | category 2 |
| chondrosarcoma (family) | chondrosarcoma (group B) | 6 | 3 | category 2 |

### 2. Probes: GEO's matrices minus the paper's SNP and non-unique probe lists

GEO's two matrices hold the same 408,768 CpG probes, already without the X and Y probes and the 450k probes missing from EPIC; the paper also removed probes near a common SNP (the patient's genotype) and probes that do not map uniquely, with the lists of the Heidelberg classifier's training code.

| step | probes |
|---|---|
| in GEO's matrices (both arrays) | 408768 |
| dropped: on filter/snp_7998probes.vh20151030.txt | 1643 |
| dropped: on filter/amb_3965probes.vh20151030.txt | 1283 |
| kept | 405842 |

### 3. Array type follows the class

The array type is not a column, but the betas give it away, and half the classes were profiled on one array type only. A model can lean on the array; the curation notes give the size of that shortcut.

| shipped classes | classes | cases |
|---|---|---|
| all | 63 | 1077 |
| on the 450k array only | 9 | 80 |
| on the EPIC array only | 22 | 233 |

## Bundle checks

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `task_stratify_high_cardinality`: `stratify_on='methylation_class'` has 63 distinct values. (hint: High-cardinality stratification produces near-deterministic splits; usually you want the target column.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 437,096,142 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 437,096,142 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (405,846 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| site | category | 88 | 8.17 | 186 | Bone, head and neck, skull base, Intracranial, Soft tissue, limbs, lower limbs,… |
| site_tissue | category | 88 | 8.17 | 7 | Soft tissue, Bone, Visceral, Intracranial, Skin, Blood, Lymph node |
| manifestation | category | 56 | 5.2 | 3 | Primary, Recurrence, Metastasis |
| methylation_class | category | 0 | 0 | 63 | chordoma, gastrointestinal stromal tumour, osteosarcoma (high grade), chondrosa… |
| cg01550828 | float32 | 387 | 35.93 | 690 | 0.2121, 0.6122, 0.7799, 0.2371, 0.7925, 0.6204, 0.1975, 0.4066, 0.9065, 0.4496 |
| cg06180910 | float32 | 369 | 34.26 | 707 | 1.0, 0.3954, 0.7241, 0.8152, 0.5025, 0.8544, 0.7333, 0.8128, 0.862, 0.8233 |
| cg01014399 | float32 | 364 | 33.8 | 713 | 0.6328, 0.5598, 0.499, 0.6045, 0.6071, 0.5911, 0.4902, 0.686, 0.6988, 0.5779 |
| cg26199493 | float32 | 179 | 16.62 | 894 | 0.0, 0.0376, 0.0537, 0.084, 0.0445, 0.049, 0.0375, 0.022, 0.0513, 0.0688 |
| cg14282222 | float32 | 164 | 15.23 | 913 | 0.1762, 0.1331, 0.0996, 0.0965, 0.1913, 0.0743, 0.0454, 0.0978, 0.0311, 0.1119 |
| cg04004561 | float32 | 158 | 14.67 | 918 | 1.0, 0.3877, 0.4525, 0.8795, 0.2566, 0.7325, 0.7927, 0.3361, 0.5384, 0.9143 |
| cg13246026 | float32 | 136 | 12.63 | 941 | 0.2664, 0.6076, 0.2146, 0.781, 0.6758, 0.7257, 0.8318, 0.5543, 0.7487, 0.2228 |
| cg19611612 | float32 | 112 | 10.4 | 965 | 0.5219, 0.413, 0.4935, 0.2164, 0.3634, 0.3942, 0.663, 0.4239, 0.4121, 0.5198 |
| cg14481689 | float32 | 109 | 10.12 | 968 | 0.8664, 0.8339, 0.8233, 0.9118, 0.8872, 0.9006, 0.9048, 0.8522, 0.893, 0.8837 |
| cg10681804 | float32 | 101 | 9.38 | 976 | 0.9131, 0.8579, 0.9123, 0.9051, 0.9216, 0.8914, 0.911, 0.9273, 0.9239, 0.4507 |
| cg24778160 | float32 | 77 | 7.15 | 1000 | 0.7442, 0.7981, 0.7664, 0.7821, 0.8322, 0.5544, 0.8758, 0.6986, 0.7608, 0.6549 |
| cg23037871 | float32 | 73 | 6.78 | 1004 | 0.241, 0.7757, 0.8119, 0.8581, 0.7975, 0.8254, 0.8692, 0.7037, 0.8327, 0.1885 |
| cg26275662 | float32 | 72 | 6.69 | 997 | 1.0, 0.0, 0.6791, 0.6185, 0.555, 0.4888, 0.7313, 0.384, 0.539, 0.3716 |
| cg10721782 | float32 | 68 | 6.31 | 1009 | 0.1383, 0.1546, 0.119, 0.3766, 0.3717, 0.0983, 0.0986, 0.1086, 0.0902, 0.1551 |
| cg10576280 | float32 | 64 | 5.94 | 1012 | 0.0, 0.8328, 0.7881, 0.1132, 0.3127, 0.0871, 0.0935, 0.9221, 0.0712, 0.0831 |
| cg05677133 | float32 | 62 | 5.76 | 1015 | 0.7894, 0.8436, 0.6606, 0.6019, 0.826, 0.811, 0.5483, 0.8652, 0.8254, 0.8766 |
| cg11724562 | float32 | 62 | 5.76 | 1014 | 0.9278, 0.9265, 0.8733, 0.898, 0.922, 0.8262, 0.9063, 0.9236, 0.868, 0.887 |
| cg23873200 | float32 | 55 | 5.11 | 1022 | 0.6863, 0.8214, 0.7686, 0.8293, 0.905, 0.8592, 0.8265, 0.8437, 0.8118, 0.8444 |
| cg24146518 | float32 | 54 | 5.01 | 1023 | 0.6872, 0.2331, 0.1926, 0.0607, 0.5261, 0.0984, 0.1007, 0.2807, 0.1638, 0.4704 |
| cg26870126 | float32 | 54 | 5.01 | 1023 | 0.1137, 0.1612, 0.0845, 0.074, 0.513, 0.1058, 0.1329, 0.2217, 0.2458, 0.1996 |
| cg14908122 | float32 | 53 | 4.92 | 1024 | 0.8687, 0.842, 0.8928, 0.9025, 0.864, 0.8894, 0.9308, 0.8814, 0.8244, 0.6455 |
| cg16700025 | float32 | 53 | 4.92 | 1024 | 0.8392, 0.8567, 0.8825, 0.8689, 0.8432, 0.8854, 0.6624, 0.8975, 0.8988, 0.8484 |
| cg18504511 | float32 | 53 | 4.92 | 1022 | 1.0, 0.3263, 0.6786, 0.8251, 0.7507, 0.8522, 0.7654, 0.7321, 0.7604, 0.7797 |
| cg16802592 | float32 | 50 | 4.64 | 1027 | 0.7471, 0.371, 0.2126, 0.0974, 0.5112, 0.1648, 0.5216, 0.6899, 0.1157, 0.0771 |
| cg06716730 | float32 | 49 | 4.55 | 1028 | 0.3229, 0.2884, 0.1107, 0.1834, 0.1943, 0.168, 0.2283, 0.3434, 0.345, 0.3297 |
| cg27165415 | float32 | 48 | 4.46 | 1029 | 0.6042, 0.6816, 0.6041, 0.4749, 0.8683, 0.843, 0.7666, 0.8172, 0.8298, 0.7412 |
| cg01899540 | float32 | 47 | 4.36 | 1029 | 0.8524, 0.8182, 0.8204, 0.7924, 0.8491, 0.8723, 0.8413, 0.7946, 0.8285, 0.8209 |
| cg05668342 | float32 | 47 | 4.36 | 1030 | 0.129, 0.3079, 0.1471, 0.7523, 0.6442, 0.1987, 0.1447, 0.6879, 0.204, 0.0982 |
| cg10342890 | float32 | 47 | 4.36 | 1030 | 0.5565, 0.8084, 0.8425, 0.6565, 0.8543, 0.8513, 0.8967, 0.87, 0.838, 0.856 |
| cg14097171 | float32 | 47 | 4.36 | 1030 | 0.0747, 0.0672, 0.0612, 0.0495, 0.2739, 0.0724, 0.0572, 0.0711, 0.0727, 0.0445 |
| cg16429499 | float32 | 47 | 4.36 | 1030 | 0.8457, 0.7181, 0.7284, 0.7248, 0.7333, 0.4845, 0.9213, 0.8776, 0.8322, 0.6715 |
| cg20382601 | float32 | 47 | 4.36 | 1018 | 1.0, 0.9382, 0.9191, 0.9391, 0.4019, 0.8882, 0.5851, 0.8771, 0.9252, 0.7476 |
| cg21370869 | float32 | 47 | 4.36 | 1030 | 0.1239, 0.1442, 0.0787, 0.0667, 0.1512, 0.1085, 0.1025, 0.101, 0.1245, 0.1214 |
| cg06960024 | float32 | 46 | 4.27 | 1031 | 0.4007, 0.6423, 0.6813, 0.1916, 0.6255, 0.1642, 0.5926, 0.8221, 0.3775, 0.1308 |
| cg14546062 | float32 | 46 | 4.27 | 1031 | 0.7597, 0.8388, 0.6036, 0.8717, 0.8421, 0.8546, 0.645, 0.8423, 0.8219, 0.7117 |
| cg16541385 | float32 | 46 | 4.27 | 1031 | 0.1532, 0.145, 0.115, 0.0929, 0.1637, 0.1076, 0.0689, 0.0951, 0.1072, 0.1094 |
| cg19137818 | float32 | 46 | 4.27 | 1031 | 0.1486, 0.2288, 0.133, 0.1261, 0.4999, 0.1436, 0.1809, 0.2853, 0.2073, 0.5241 |
| cg21132649 | float32 | 46 | 4.27 | 1031 | 0.0925, 0.0706, 0.06, 0.061, 0.1638, 0.0745, 0.0643, 0.0613, 0.0501, 0.0671 |
| cg05624478 | float32 | 45 | 4.18 | 1032 | 0.1665, 0.1668, 0.1126, 0.1007, 0.1281, 0.1288, 0.0783, 0.115, 0.1247, 0.1157 |
| cg16122912 | float32 | 45 | 4.18 | 1032 | 0.8718, 0.8896, 0.8026, 0.8625, 0.9053, 0.8645, 0.9121, 0.8857, 0.913, 0.8888 |
| cg18859776 | float32 | 44 | 4.09 | 1033 | 0.4464, 0.6914, 0.5971, 0.6257, 0.7252, 0.5688, 0.9118, 0.8943, 0.7167, 0.6773 |
| cg24793052 | float32 | 44 | 4.09 | 1033 | 0.1692, 0.1987, 0.1518, 0.1025, 0.2276, 0.1905, 0.1271, 0.1152, 0.1307, 0.1231 |
| cg11076994 | float32 | 43 | 3.99 | 1034 | 0.1358, 0.1543, 0.1263, 0.4744, 0.2676, 0.1217, 0.0674, 0.1235, 0.147, 0.3471 |
| cg26043460 | float32 | 43 | 3.99 | 1034 | 0.7926, 0.6482, 0.8113, 0.5008, 0.679, 0.8949, 0.8565, 0.5059, 0.8023, 0.709 |
| cg11902934 | float32 | 42 | 3.9 | 1034 | 0.8981, 0.657, 0.8965, 0.8718, 0.5904, 0.8643, 0.4363, 0.9035, 0.7109, 0.5687 |
| cg22157494 | float32 | 42 | 3.9 | 1035 | 0.1382, 0.3604, 0.189, 0.3398, 0.3919, 0.1385, 0.3417, 0.445, 0.3627, 0.5688 |
| cg22274117 | float32 | 41 | 3.81 | 1036 | 0.081, 0.0885, 0.0714, 0.0735, 0.1876, 0.1056, 0.6373, 0.7186, 0.0957, 0.738 |
| cg00030508 | float32 | 40 | 3.71 | 1037 | 0.0889, 0.1317, 0.08, 0.0778, 0.4543, 0.1245, 0.0712, 0.127, 0.1329, 0.0735 |
| cg00941588 | float32 | 39 | 3.62 | 1038 | 0.4504, 0.3445, 0.3439, 0.5058, 0.3982, 0.3724, 0.1883, 0.6111, 0.4529, 0.3703 |
| cg10500653 | float32 | 39 | 3.62 | 1038 | 0.1489, 0.2543, 0.0733, 0.2451, 0.1468, 0.181, 0.2288, 0.1259, 0.2894, 0.4953 |
| cg17130251 | float32 | 39 | 3.62 | 1038 | 0.0904, 0.1485, 0.1187, 0.15, 0.2736, 0.1318, 0.1936, 0.4337, 0.1753, 0.4033 |
| cg19561561 | float32 | 39 | 3.62 | 1038 | 0.873, 0.7993, 0.8298, 0.8908, 0.845, 0.8032, 0.9505, 0.8972, 0.8837, 0.7427 |
| cg23903723 | float32 | 38 | 3.53 | 917 | 0.0, 1.0, 0.1475, 0.4478, 0.192, 0.338, 0.1936, 0.4315, 0.2275, 0.1699 |
| cg03513964 | float32 | 37 | 3.44 | 1040 | 0.1474, 0.1068, 0.0803, 0.1194, 0.4858, 0.0985, 0.1102, 0.2152, 0.1187, 0.1022 |
| cg04165933 | float32 | 37 | 3.44 | 1040 | 0.85, 0.8726, 0.8725, 0.8007, 0.8055, 0.6114, 0.8839, 0.9243, 0.8725, 0.6958 |
| cg09860529 | float32 | 37 | 3.44 | 914 | 0.0, 0.9297, 0.9028, 0.8842, 0.8544, 0.8101, 0.9025, 0.9175, 0.9026, 0.9196 |

(405,786 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (63 rows)</summary>

| methylation_class | count | pct |
|---|---|---|
| chordoma | 59 | 5.48 |
| gastrointestinal stromal tumour | 48 | 4.46 |
| osteosarcoma (high grade) | 44 | 4.09 |
| chondrosarcoma (IDH) (family) | 42 | 3.9 |
| synovial sarcoma | 39 | 3.62 |
| angiosarcoma | 37 | 3.44 |
| Ewing's sarcoma | 37 | 3.44 |
| dermatofibrosarcoma protuberans | 37 | 3.44 |
| rhabdomyosarcoma (alveolar) | 36 | 3.34 |
| myxoid liposarcoma | 31 | 2.88 |
| rhabdomyosarcoma (embryonal) | 28 | 2.6 |
| schwannoma | 27 | 2.51 |
| solitary fibrous tumour | 26 | 2.41 |
| malignant peripheral nerve sheath tumour | 26 | 2.41 |
| desmoplastic small round cell tumour | 26 | 2.41 |
| undifferentiated sarcoma | 26 | 2.41 |
| well- / dedifferentiated liposarcoma | 21 | 1.95 |
| epithelioid sarcoma | 18 | 1.67 |
| chondrosarcoma (family) | 18 | 1.67 |
| leiomyosarcoma | 18 | 1.67 |
| malignant rhabdoid tumour | 17 | 1.58 |
| sarcoma (RMS-like) | 17 | 1.58 |
| angioleiomyoma / myopericytoma | 16 | 1.49 |
| alveolar soft part sarcoma | 16 | 1.49 |
| endometrial stromal sarcoma (low grade) | 16 | 1.49 |
| infantile fibrosarcoma | 14 | 1.3 |
| atypical fibroxanthoma / pleomorphic dermal sarcoma | 14 | 1.3 |
| desmoid-type fibromatosis | 13 | 1.21 |
| ossifying fibromyxoid tumour | 13 | 1.21 |
| melanoma (cutaneous) | 12 | 1.11 |
| fibrous dysplasia | 12 | 1.11 |
| small blue round cell tumour with CIC alteration | 11 | 1.02 |
| Langerhans cell histiocytosis | 11 | 1.02 |
| clear cell sarcoma of the kidney | 11 | 1.02 |
| lipoma | 10 | 0.93 |
| control (blood) | 10 | 0.93 |
| extraskeletal myxoid chondrosarcoma | 10 | 0.93 |
| squamous cell carcinoma (cutaneous) | 10 | 0.93 |
| nodular fasciitis | 10 | 0.93 |
| chondroblastoma | 10 | 0.93 |
| control (reactive tissue) | 10 | 0.93 |
| endometrial stromal sarcoma (high grade) | 9 | 0.84 |
| epithelioid haemangioendothelioma | 9 | 0.84 |
| neurofibroma | 9 | 0.84 |
| giant cell tumour of bone | 9 | 0.84 |
| Kaposi sarcoma | 8 | 0.74 |
| chondrosarcoma (mesenchymal) | 8 | 0.74 |
| angiomatoid fibrous histiocytoma | 8 | 0.74 |
| low-grade fibromyxoid sarcoma | 8 | 0.74 |
| chordoma (dedifferentiated) | 8 | 0.74 |
| control (muscle tissue) | 8 | 0.74 |
| myositis ossificans | 8 | 0.74 |
| small blue round cell tumour with BCOR alteration | 8 | 0.74 |
| clear cell sarcoma of soft parts | 7 | 0.65 |
| chondrosarcoma (clear cell) | 7 | 0.65 |
| neurofibroma (plexiform) | 7 | 0.65 |
| myositis proliferans | 7 | 0.65 |
| leiomyoma | 7 | 0.65 |
| inflammatory myofibroblastic tumour | 7 | 0.65 |
| sarcoma (MPNST-like) | 7 | 0.65 |

(3 more rows not shown)

</details>

### Numeric features

<details>
<summary>Show the table (405,842 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| cg00000029 | 1077 | 0.367364 | 0.200547 | 0 | 0.932966 |
| cg00000109 | 1077 | 0.825109 | 0.104197 | 0.182489 | 1 |
| cg00000165 | 1077 | 0.297031 | 0.222884 | 0.0479579 | 0.943395 |
| cg00000236 | 1077 | 0.773553 | 0.114842 | 0.133711 | 0.946892 |
| cg00000289 | 1077 | 0.820663 | 0.119854 | 0.284388 | 1 |
| cg00000292 | 1077 | 0.553234 | 0.188977 | 0.0880693 | 0.927276 |
| cg00000321 | 1077 | 0.366689 | 0.18483 | 0.052791 | 0.864981 |
| cg00000363 | 1077 | 0.264632 | 0.175521 | 0.0626474 | 0.890687 |
| cg00000622 | 1077 | 0.0296461 | 0.0277699 | 0 | 0.2942 |
| cg00000658 | 1077 | 0.75514 | 0.0374016 | 0.590094 | 0.860769 |
| cg00000714 | 1077 | 0.131689 | 0.046397 | 0.0452176 | 0.425863 |
| cg00000721 | 1077 | 0.872981 | 0.117345 | 0.13314 | 0.991592 |
| cg00000734 | 1077 | 0.12491 | 0.0346258 | 0.0443376 | 0.265294 |
| cg00000769 | 1077 | 0.0484853 | 0.0298681 | 0 | 0.14898 |
| cg00000884 | 1077 | 0.803102 | 0.0756885 | 0.281371 | 0.944763 |
| cg00000905 | 1077 | 0.0821038 | 0.0250376 | 0.0207797 | 0.262631 |
| cg00000924 | 1077 | 0.52505 | 0.141881 | 0.0717728 | 0.84425 |
| cg00000948 | 1077 | 0.885769 | 0.0497662 | 0.306717 | 0.972907 |
| cg00001099 | 1077 | 0.77369 | 0.170179 | 0.0862968 | 0.993109 |
| cg00001245 | 1077 | 0.0378449 | 0.0285742 | 0 | 0.358883 |
| cg00001249 | 1077 | 0.616215 | 0.20047 | 0.0647331 | 0.934354 |
| cg00001269 | 1077 | 0.750798 | 0.160815 | 0.134908 | 0.934722 |
| cg00001364 | 1077 | 0.605065 | 0.211464 | 0.0717136 | 0.922619 |
| cg00001446 | 1077 | 0.737819 | 0.123877 | 0.194461 | 0.929885 |
| cg00001534 | 1077 | 0.845872 | 0.0982001 | 0.157072 | 0.984575 |
| cg00001582 | 1077 | 0.0748093 | 0.015519 | 0.0306097 | 0.162064 |
| cg00001583 | 1077 | 0.169463 | 0.16833 | 0.00203447 | 0.894535 |
| cg00001594 | 1077 | 0.0535676 | 0.0328907 | 0 | 0.215472 |
| cg00001687 | 1077 | 0.91645 | 0.175411 | 0.124043 | 1 |
| cg00001747 | 1077 | 0.107261 | 0.174066 | 0 | 0.985749 |
| cg00001791 | 1077 | 0.787202 | 0.141923 | 0.197889 | 1 |
| cg00001793 | 1077 | 0.842678 | 0.150143 | 0.0545183 | 1 |
| cg00001809 | 1077 | 0.687407 | 0.138704 | 0.206816 | 0.907635 |
| cg00001854 | 1077 | 0.886648 | 0.0626357 | 0.363304 | 1 |
| cg00001874 | 1077 | 0.49806 | 0.188432 | 0.0804787 | 1 |
| cg00001930 | 1077 | 0.741754 | 0.144052 | 0.168375 | 0.947416 |
| cg00002028 | 1077 | 0.134629 | 0.0699734 | 0 | 0.476233 |
| cg00002033 | 1077 | 0.379582 | 0.252787 | 0.0258372 | 0.988115 |
| cg00002080 | 1068 | 0.695903 | 0.114662 | 0.172616 | 0.86677 |
| cg00002116 | 1077 | 0.0193214 | 0.0157885 | 0 | 0.146163 |
| cg00002145 | 1077 | 0.781071 | 0.0848677 | 0.248945 | 0.926679 |
| cg00002190 | 1077 | 0.817791 | 0.0833155 | 0.311464 | 0.974249 |
| cg00002224 | 1077 | 0.224007 | 0.122002 | 0.0422411 | 0.750283 |
| cg00002236 | 1077 | 0.0737216 | 0.0200224 | 0.0255205 | 0.200832 |
| cg00002406 | 1077 | 0.0539913 | 0.0204708 | 0.0171594 | 0.196261 |
| cg00002426 | 1077 | 0.48773 | 0.198578 | 0.0514387 | 0.941028 |
| cg00002449 | 1077 | 0.773639 | 0.122372 | 0.15483 | 0.96254 |
| cg00002464 | 1077 | 0.137994 | 0.06251 | 0.04867 | 0.6004 |
| cg00002473 | 1077 | 0.864336 | 0.118552 | 0.184333 | 1 |
| cg00002490 | 1077 | 0.0674235 | 0.0208183 | 0.0176417 | 0.171099 |
| cg00002531 | 1077 | 0.87774 | 0.044014 | 0.373538 | 0.953017 |
| cg00002591 | 1077 | 0.855569 | 0.0776806 | 0.252231 | 0.94968 |
| cg00002593 | 1077 | 0.584513 | 0.219563 | 0.0892784 | 0.931525 |
| cg00002597 | 1077 | 0.815091 | 0.131999 | 0.0827271 | 1 |
| cg00002646 | 1077 | 0.682936 | 0.218218 | 0.0862501 | 0.988588 |
| cg00002660 | 1077 | 0.0777241 | 0.0293741 | 0.0217181 | 0.300555 |
| cg00002719 | 1077 | 0.051513 | 0.131133 | 0 | 0.977044 |
| cg00002769 | 1077 | 0.740185 | 0.128573 | 0.14183 | 0.930296 |
| cg00002808 | 1077 | 0.835529 | 0.0840473 | 0.215692 | 0.95866 |
| cg00002809 | 1077 | 0.812528 | 0.0718353 | 0.343884 | 0.953297 |

(405,782 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (19 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| manifestation | 1 | Primary | 876 | 81.34 |
| manifestation | 2 | Recurrence | 78 | 7.24 |
| manifestation | 3 | Metastasis | 67 | 6.22 |
| manifestation | 4 | &lt;NA> | 56 | 5.2 |
| methylation_class | 1 | chordoma | 59 | 5.48 |
| methylation_class | 2 | gastrointestinal stromal tumour | 48 | 4.46 |
| methylation_class | 3 | osteosarcoma (high grade) | 44 | 4.09 |
| methylation_class | 4 | chondrosarcoma (IDH) (family) | 42 | 3.9 |
| methylation_class | 5 | synovial sarcoma | 39 | 3.62 |
| site | 1 | &lt;NA> | 88 | 8.17 |
| site | 2 | Bone, head and neck, skull base | 60 | 5.57 |
| site | 3 | Intracranial | 51 | 4.74 |
| site | 4 | Soft tissue, limbs, lower limbs, thigh | 49 | 4.55 |
| site | 5 | Bone, limbs, lower limbs, femur | 37 | 3.44 |
| site_tissue | 1 | Soft tissue | 506 | 46.98 |
| site_tissue | 2 | Bone | 220 | 20.43 |
| site_tissue | 3 | Visceral | 134 | 12.44 |
| site_tissue | 4 | &lt;NA> | 88 | 8.17 |
| site_tissue | 5 | Intracranial | 63 | 5.85 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
