---
report_format: data-foundry-report-v2
unique_name: sarcoma_methylation_classification
container_format: 2
checksum: v2:9840419a9580dfccc8d52815e633f2fb5871eeb92dfea80c0289e79da145fbba
build: null
build_stale: false
data:
  n_rows: 1019
  n_features: 405845
  dtypes:
    category: 4
    float32: 405842
  n_test_dataset_rows: null
task:
  target: diagnosis
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: iid
  stratify_on: diagnosis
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
  reason: 'IID over patients, stratified on the diagnosis: one tumour per patient,
    and the classifier types new patients'' tumours. The larger hidden group is the
    referring centre (`Supplier`, 29 centres and studies in the kept rows, dropped).
    It goes with the diagnosis (Cramér''s V 0.63; the centre alone predicts the diagnosis
    at 31% accuracy against 6% from the shares), and it is visible in the profile:
    within one diagnosis, a logistic regression on 10,000 random probes tells one
    centre''s tumours from the others'' at a median ROC AUC of 0.92 (46 diagnosis-centre
    pairs, 21 diagnoses) against 0.47 with the centres permuted, and 0.82 within one
    diagnosis and array type (31 pairs) against 0.44. Holding out centres (5 sets
    of centres, every tested diagnosis keeping a training tumour from another centre;
    863 tumours of the 42 diagnoses with two or more centres) gives a log loss of
    0.63 and 84% accuracy, against 0.12 and 98% for random folds on the same tumours.
    Grouping by centre over all diagnoses would leave about 43 test tumours per fold
    (5 folds) whose diagnosis has no training tumour, as 17 diagnoses (156 tumours)
    come from one centre; the split stays random and the scores hold for a new patient
    of a known centre more than for a new lab. The array slide sits inside the centre:
    on the 1,077 cases and the methylation class, 740 tumours share an array slide
    (Sentrix chip) with a tumour of their class, and removing a test fold''s slide
    mates from training cost 0.019 more log loss than removing as many random tumours
    of the same classes (logistic regression; 0.057 for 5 nearest neighbours; 6 folds
    each).'
  n_train:
    min: 679
    max: 680
  n_test:
    min: 339
    max: 340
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
- 'Target: the diagnosis, not the methylation class'
- Diagnoses that span methylation classes
- 'Probes: GEO''s matrices minus the paper''s SNP and non-unique probe lists'
- Array type follows the class
---

# sarcoma_methylation_classification

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `diagnosis`, scored with `log_loss` on IID splits. 1,019 rows and 405,845 features. Source: Other (2020).

Not built yet. The current definition gives checksum `v2:9840419a9580dfccc8d52815e633f2fb5871eeb92dfea80c0289e79da145fbba`.

## In brief

**Question.** Which tumour type, as pathology and molecular tests diagnosed it, is a bone or soft-tissue tumour, judged from its DNA methylation profile and where it grew?

**Use case.** A pathologist uploads a sarcoma's methylation array to a classifier at diagnosis and uses its call to confirm, refine or revise the histological diagnosis; the source runs such a classifier, and in its validation 29 of 59 cases where the two disagreed were revised in favour of the classifier.

**One row.** One tumour of the source's reference set: 1,019 of its 1,077 cases, one per patient, the dated ones profiled from 2013 to 2019 on two array types and sent by 29 centres and studies, 28 of them non-tumour control tissue.

**Predicted.** Its diagnosis, one of 59: 56 tumour types (conventional chondrosarcoma the largest with 60 cases, nine of 7) and 3 kinds of control tissue.

**Known at prediction time.** The methylation levels of 405,842 CpG sites in the tumour's DNA, the tumour's site (and its tissue: bone, soft tissue, skin, viscera, intracranial), and whether it is a primary tumour, a recurrence or a metastasis.

**What the test data stands for.** Random patients, so the test data stands for new patients' tumours, mostly from centres the training data has seen: with its centre held out a tumour scores about 0.63 log loss against 0.12. A split by centre would leave about 43 test tumours per fold with no training tumour of their diagnosis.

**Our changes to the source.** The target is the source's diagnosis instead of its methylation class, which is a cluster of these same profiles; 58 cases whose diagnosis names no type, may follow the class, or has fewer than seven cases are dropped; the methylation class, the referring centre and the DNA material are not inputs.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are what the classifier sees at diagnosis, but the reference cases are prototypical (a quarter of the later validation cases reached no class, and 'no match' cannot be scored here), and the array type follows the diagnosis (33 of 59 diagnoses on one type only).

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
| rows x columns | 1,019 x 405,846 |
| task.target | diagnosis |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | iid |
| task.stratify_on | diagnosis |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The paper reports for its cross-validation 'an estimated error rate of 1.95% for raw scores and 0.65% for calibrated scores and a multi-class area under receiver operating characteristic curve of 0.99 and a Brier score of 0.05' (Methods, Classifier development): three metrics side by side, none named as the criterion (MET-5). The calibrated-score cut-off of 0.9 decides whether a case gets a class at all, not which one, so it fixes no threshold metric (MET-7). GEO and the classifier's site define none. |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `site`, `site_tissue`, `manifestation`, `diagnosis`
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

The first 5 of 1,019 rows of the final frame (random rows: the frame is shuffled); 12 of 405,846 columns, the target first. Cells are cut at 40 characters.

| diagnosis | site | site_tissue | manifestation | cg00000029 | cg00000109 | cg00000165 | cg00000236 | cg00000289 | cg00000292 | cg00000321 | cg00000363 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Synovial sarcoma | Visceral, thorax, lung | Visceral | Metastasis | 0.153129 | 0.93982 | 0.0688713 | 0.856149 | 0.759232 | 0.134776 | 0.122848 | 0.0723694 |
| Chordoma | nan | nan | Primary | 0.124368 | 0.935416 | 0.0615179 | 0.73702 | 0.981623 | 0.491719 | 0.338563 | 0.0801727 |
| Leiomyosarcoma | Soft tissue, trunk, retroperitoneum | Soft tissue | Primary | 0.378984 | 0.885848 | 0.361725 | 0.896381 | 0.928473 | 0.802613 | 0.660585 | 0.649552 |
| Undifferentiated pleomorphic sarcoma | Soft tissue, limbs, upper limbs, should… | Soft tissue | Primary | 0.494218 | 0.870847 | 0.571697 | 0.804544 | 0.985272 | 0.735837 | 0.329532 | 0.238868 |
| Rhabdomyosarcoma (alveolar) | Soft tissue, head and neck, neck, lymph… | Soft tissue | Recurrence | 0.637612 | 0.922814 | 0.708454 | 0.829084 | 0.923904 | 0.386123 | 0.679738 | 0.0896633 |

## Curation notes

We start with GEO's processed beta matrices of GSE140686 (450k and EPIC) and the paper's Supplementary Data 1 (Koelsche et al. 2021), which gives the diagnosis and the methylation class of each of the 1,077 reference cases.

- Prediction point: a bone or soft-tissue tumour has been profiled on a methylation array at diagnosis, and the model assigns its diagnosis from the profile, the site and the manifestation. The methylation class is not an input.
- Rows: 1,019 of the 1,077 reference cases (458 on 450k, 561 on EPIC), one per patient ("All samples of the reference and validation set are from individual/different patients", Methods); GEO's sample names are Supplementary Data 1's `ID` for all 1,077. Dropped: the 14 diagnosed "not otherwise specified", which name no type; the 19 diagnosed with a BCOR or CIC alteration, all 19 of the two BCOR and CIC methylation classes, although their histology was round cell or Ewing-like sarcoma and the class notes give the alteration as present "most commonly" and "frequently", so their diagnosis may follow the class; and the 25 of the 8 diagnoses with fewer than seven cases, the source's own floor for a class. GEO's 428 validation cases are left out: their labels are institutional diagnoses and the classifier's own calls (Supplementary Data 3), on too few cases per diagnosis.
- Target: the diagnosis (Supplementary Data 1's `Diagnosis`), not the methylation class. Every methylation class is a cluster of these same profiles: "methylation data were analysed by unsupervised hierarchical clustering and t-Distributed Stochastic Neighbour Embedding (t-SNE) thereby identifying groups of tumours sharing methylation patterns (methylation classes)", on "the 20,000 most variably methylated CpG sites across the dataset", and "Unsupervised clustering, respecting the minimal number of seven cases per group, led to the designation of 62 tumour methylation classes" (Methods, Results; SEL-4). The diagnosis is that of the "comprehensively pre-characterized cases", from histology and, "whenever possible", tumour-specific molecular tests. For 62 of the 65 classes it matches Supplementary Data 2's histological diagnoses with the same counts; the 8 dedifferentiated chordomas are kept, as their diagnosis follows INI-1 loss shown for every case. Synonyms are joined (`Embryonal rhabdomyosarcoma` and `Rhabdomyosarcoma (embryonal)`, the two spellings of mesenchymal chondrosarcoma, `Epithelioid sarcoma, classic`, atypical lipomatous tumour into well-differentiated liposarcoma, the misspelt gastrointestinal stromal tumour) and the acute accent of Ewing's is an apostrophe. Against the methylation class, the diagnosis joins the four conventional-chondrosarcoma subgroups (60), malignant peripheral nerve sheath tumour and the MPNST-like sarcomas (33), and undifferentiated pleomorphic sarcoma from two classes (14); it splits the classes that combine entities where 7 or more remain (angioleiomyoma 9, myopericytoma 7, pleomorphic dermal sarcoma 9, myxofibrosarcoma 7). 59 diagnoses (56 tumour types, 3 controls); the nine of 7 cases (2 or 3 per test fold) are 6.2% of the rows, and the 23 of 9 cases or fewer 18% (TP-8; their share of the loss is not re-measured on the diagnosis).
- Controls: the three classes of non-tumour tissue (blood 10, skeletal muscle 8, reactive tissue 10) stay, as the classifier has them for samples with too little tumour; the blood controls are EDTA blood, not tissue. The clinical columns recognise them: all 28 lack `manifestation`, and a missing manifestation with one of the controls' six sites flags the 28 and 1 tumour; every reactive-tissue control is a missing manifestation with site `Soft tissue, trunk, paraspinal` (10 of 10). Format features built on this (missing values, exact 0 and 1 betas) moved a logistic regression's log loss from 0.1119 to 0.1116 on the methylation class, inside the noise (LEAK-13).
- Features: GEO's beta values, processed per sample (minfi `preprocessIllumina`); the paper's later correction for array and material over all samples (limma `removeBatchEffect`) is not in them, so no value depends on another case's (LEAK-30 does not apply). GEO holds the same 408,768 CpG probes for both arrays, none on X or Y, against the paper's 428,230; we drop the 2,926 on the paper's filter lists (1,681 near a common SNP, a germline genotype; 1,283 that do not map uniquely; 38 on both), which leaves 405,842. No probe is constant or a copy of another, no two tumours are identical, and the closest pairs (Pearson 0.98 to 0.99) are blood controls. Stored as float32 (7 significant digits; the arrays measure about 3).
- Missing and exact values (counted on the 1,077 cases): 18,544 betas in 7,255 probes are missing (at most 232 in a tumour), mostly on one array type, and stay missing; their pattern alone scores macro ROC AUC 0.81 against 0.996 for the betas. Exact betas of 0 and 1 (0.47%, where background correction sets a channel to zero) are more frequent on 450k and frozen samples, and their pattern alone scores 0.75 to 0.84 (the leak probes' number format). Every case went through the same processing, so both follow the array, the material and the value, not a recording by class (LEAK-13); kept.
- Clinical columns: `site`, `site_tissue` and `manifestation` ship as categories, known when the tumour is sent. `site` is Supplementary Data 1's site with its parts stripped of spaces and joined by ", " and four misspellings fixed (`Soft tisse`, `abomen`, `thracic wall`, `pevic girdle`), which leaves 186 places for the 197 spellings of the 1,077 cases, 87 of the kept tumours missing; `Blood` is the 10 blood controls. Four femurs are listed under upper limbs (`Bone, limbs, upper limbs, femur`) and stay as written. `site_tissue` is its first part (bone, soft tissue, skin, visceral, intracranial, lymph node, blood). `manifestation` is primary, recurrence or metastasis, missing for the 28 controls and 23 tumours. Dropped: `Methylation Class Name` (the source's clusters of these profiles; the target is the diagnosis), `Supplier` (29 centres and studies in the kept rows; 20 diagnoses take 90% or more from one), `Batch` (the array date), `DNA` (its `EDTA blood` is the blood control class, and it disagrees with GEO's material for 51 cases), the tumour cell content (estimated from the profile by a model), `IDAT` and `Colour`.
- Potential leak, kept on purpose: the betas give the array type away (ROC AUC 1.00, logistic regression, 3 folds, on the 1,077 cases), and 33 of the 59 diagnoses are on one array type only (320 cases). The shortcut is small: EPIC tumours of the 26 two-array diagnoses put 0.042 of their probability on EPIC-only diagnoses, 450k tumours 0.012; 450k tumours put 0.016 on 450k-only diagnoses, EPIC tumours 0.005 (9 folds). Revisit with the IDATs. The record carries `Class-dependent Recording` for it.
- Anomaly: Supplementary Data 2's group sizes differ by one case from Supplementary Data 1's counts for three classes (malignant peripheral nerve sheath tumour 27 against 26, solitary fibrous tumour 27 against 26, mesenchymal chondrosarcoma 9 against 8); the counts here are Supplementary Data 1's.
- Note: 40 arrays (35 + 5) are also in the Heidelberg CNS tumour series (cns_tumor_methylation_classification), with the same Sentrix IDs: 35 in GSE90496 (`REFERENCE_SAMPLE` 717, 721, 722, 725, 727, 729, 730, 731, 741, 744, 748, 755, 756, 759, 788, 798, 800 to 807, 811, 814, 820, 971, 973, 976, 977, 979 to 982) and 5 in GSE109379 (580, 600, 750, 939, 972): 10 schwannomas, 9 solitary fibrous tumours, 8 chordomas, 9 melanomas and 4 Ewing sarcomas, all from Heidelberg and Tübingen neuropathology. The tasks differ (PROV-7); dropping them here would cut melanoma from 12 cases to 3.
- Time basis: Timeless: the diagnosis of a profiled tumour does not change once it is made; the reference cases are banked tumours of 1,019 patients, sent by 29 centres and studies and profiled from 2013 to 2019 (an array date the definition drops), so when a tumour was profiled plays no role. Not tested: tumours from a centre the reference set does not hold, or profiled on a later array.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `diagnosis`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 1,019 rows (SPLIT-33).

IID over patients, stratified on the diagnosis: one tumour per patient, and the classifier types new patients' tumours. The larger hidden group is the referring centre (`Supplier`, 29 centres and studies in the kept rows, dropped). It goes with the diagnosis (Cramér's V 0.63; the centre alone predicts the diagnosis at 31% accuracy against 6% from the shares), and it is visible in the profile: within one diagnosis, a logistic regression on 10,000 random probes tells one centre's tumours from the others' at a median ROC AUC of 0.92 (46 diagnosis-centre pairs, 21 diagnoses) against 0.47 with the centres permuted, and 0.82 within one diagnosis and array type (31 pairs) against 0.44. Holding out centres (5 sets of centres, every tested diagnosis keeping a training tumour from another centre; 863 tumours of the 42 diagnoses with two or more centres) gives a log loss of 0.63 and 84% accuracy, against 0.12 and 98% for random folds on the same tumours. Grouping by centre over all diagnoses would leave about 43 test tumours per fold (5 folds) whose diagnosis has no training tumour, as 17 diagnoses (156 tumours) come from one centre; the split stays random and the scores hold for a new patient of a known centre more than for a new lab. The array slide sits inside the centre: on the 1,077 cases and the methylation class, 740 tumours share an array slide (Sentrix chip) with a tumour of their class, and removing a test fold's slide mates from training cost 0.019 more log loss than removing as many random tumours of the same classes (logistic regression; 0.057 for 5 nearest neighbours; 6 folds each).

10 repeat(s) x 3 fold(s) with seed 4267; train 679 to 680 rows, test 339 to 340 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 679 | 340 |
| 0 | 1 | 679 | 340 |
| 0 | 2 | 680 | 339 |
| 1 | 0 | 679 | 340 |
| 1 | 1 | 679 | 340 |
| 1 | 2 | 680 | 339 |
| 2 | 0 | 679 | 340 |
| 2 | 1 | 679 | 340 |
| 2 | 2 | 680 | 339 |
| 3 | 0 | 679 | 340 |
| 3 | 1 | 679 | 340 |
| 3 | 2 | 680 | 339 |
| 4 | 0 | 679 | 340 |
| 4 | 1 | 679 | 340 |
| 4 | 2 | 680 | 339 |
| 5 | 0 | 679 | 340 |
| 5 | 1 | 679 | 340 |
| 5 | 2 | 680 | 339 |
| 6 | 0 | 679 | 340 |
| 6 | 1 | 679 | 340 |
| 6 | 2 | 680 | 339 |
| 7 | 0 | 679 | 340 |
| 7 | 1 | 679 | 340 |
| 7 | 2 | 680 | 339 |
| 8 | 0 | 679 | 340 |
| 8 | 1 | 679 | 340 |
| 8 | 2 | 680 | 339 |
| 9 | 0 | 679 | 340 |
| 9 | 1 | 679 | 340 |
| 9 | 2 | 680 | 339 |

</details>

## Decisions

### 1. Target: the diagnosis, not the methylation class

The source's methylation classes are clusters of these same profiles ('methylation data were analysed by unsupervised hierarchical clustering and t-SNE thereby identifying groups of tumours sharing methylation patterns', on the 20,000 most variable CpG sites), so a model would learn the clustering of its own inputs. Supplementary Data 1's diagnosis comes from the pathology and tumour-specific molecular tests of the 'comprehensively pre-characterized cases'; for 62 of the 65 classes it is the histology Supplementary Data 2 gives per class, case for case. Dropped: the diagnoses that name no type, the BCOR and CIC round cell tumours whose diagnosis may follow the class, and diagnoses with fewer than seven cases, the source's own floor for a class.

| step | cases | diagnoses |
|---|---|---|
| reference set (synonyms joined) | 1077 | 72 |
| dropped: not otherwise specified, or with BCOR or CIC alteration | 33 | 5 |
| dropped: fewer than 7 cases | 25 | 8 |
| kept | 1019 | 59 |

### 2. Diagnoses that span methylation classes

The diagnosis joins tumours the clustering split (the four conventional-chondrosarcoma subgroups, the MPNST-like sarcomas) and keeps tumours whose profile clustered with another type under their own diagnosis.

| diagnosis | methylation classes (cases) |
|---|---|
| Chondrosarcoma | chondrosarcoma (IDH group A) (29); chondrosarcoma (IDH group B) (13); chondrosa… |
| Chondrosarcoma (mesenchymal) | chondrosarcoma (mesenchymal) (8); sarcoma (RMS-like) (1) |
| Malignant peripheral nerve sheath tumour | malignant peripheral nerve sheath tumour (26); sarcoma (MPNST-like) (7) |
| Rhabdomyosarcoma (embryonal) | rhabdomyosarcoma (embryonal) (28); rhabdomyosarcoma (MYOD1) (2); sarcoma (RMS-l… |
| Undifferentiated pleomorphic sarcoma | undifferentiated sarcoma (12); leiomyosarcoma (2) |

### 3. Probes: GEO's matrices minus the paper's SNP and non-unique probe lists

GEO's two matrices hold the same 408,768 CpG probes, already without the X and Y probes and the 450k probes missing from EPIC; the paper also removed probes near a common SNP (the patient's genotype) and probes that do not map uniquely, with the lists of the Heidelberg classifier's training code.

| step | probes |
|---|---|
| in GEO's matrices (both arrays) | 408768 |
| dropped: on filter/snp_7998probes.vh20151030.txt | 1643 |
| dropped: on filter/amb_3965probes.vh20151030.txt | 1283 |
| kept | 405842 |

### 4. Array type follows the class

The array type is not a column, but the betas give it away, and many classes were profiled on one array type only. A model can lean on the array; the curation notes give the size of that shortcut.

| shipped classes | classes | cases |
|---|---|---|
| all | 59 | 1019 |
| on the 450k array only | 9 | 80 |
| on the EPIC array only | 24 | 240 |

## Bundle checks

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `task_stratify_high_cardinality`: `stratify_on='diagnosis'` has 59 distinct values. (hint: High-cardinality stratification produces near-deterministic splits; usually you want the target column.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 413,557,074 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 413,557,074 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (405,846 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| site | category | 87 | 8.54 | 178 | Bone, head and neck, skull base, Soft tissue, limbs, lower limbs, thigh, Intrac… |
| site_tissue | category | 87 | 8.54 | 7 | Soft tissue, Bone, Visceral, Skin, Intracranial, Blood, Lymph node |
| manifestation | category | 51 | 5 | 3 | Primary, Recurrence, Metastasis |
| diagnosis | category | 0 | 0 | 59 | Chondrosarcoma, Chordoma, Gastrointestinal stromal tumour, Osteosarcoma (high-g… |
| cg01550828 | float32 | 363 | 35.62 | 656 | 0.8799, 0.2355, 0.4442, 0.8683, 0.8677, 0.1568, 0.857, 0.8506, 0.5795, 0.5279 |
| cg06180910 | float32 | 343 | 33.66 | 675 | 1.0, 0.7051, 0.8118, 0.7372, 0.6951, 0.7883, 0.8256, 0.6712, 0.7609, 0.5247 |
| cg01014399 | float32 | 335 | 32.88 | 684 | 0.5959, 0.6911, 0.5296, 0.7338, 0.6609, 0.6706, 0.6535, 0.6013, 0.6756, 0.719 |
| cg26199493 | float32 | 166 | 16.29 | 849 | 0.0, 0.0524, 0.1291, 0.0408, 0.1358, 0.0675, 0.0448, 0.0425, 0.05, 0.0607 |
| cg14282222 | float32 | 154 | 15.11 | 865 | 0.0862, 0.1101, 0.0554, 0.1811, 0.0829, 0.1258, 0.1085, 0.0537, 0.2181, 0.102 |
| cg04004561 | float32 | 145 | 14.23 | 873 | 1.0, 0.4793, 0.9666, 0.8995, 0.9143, 0.6179, 0.8924, 0.1589, 0.1619, 0.724 |
| cg13246026 | float32 | 125 | 12.27 | 894 | 0.1622, 0.7535, 0.5812, 0.6145, 0.2225, 0.5651, 0.1876, 0.1819, 0.7982, 0.8651 |
| cg19611612 | float32 | 104 | 10.21 | 915 | 0.6754, 0.3387, 0.68, 0.3758, 0.6166, 0.5872, 0.3654, 0.4471, 0.6792, 0.7408 |
| cg14481689 | float32 | 100 | 9.81 | 919 | 0.9044, 0.9226, 0.8959, 0.9292, 0.8228, 0.9126, 0.8708, 0.8979, 0.8501, 0.949 |
| cg10681804 | float32 | 94 | 9.22 | 925 | 0.9533, 0.8878, 0.8964, 0.84, 0.3853, 0.1885, 0.921, 0.7845, 0.924, 0.9145 |
| cg24778160 | float32 | 69 | 6.77 | 950 | 0.8419, 0.5991, 0.9002, 0.8235, 0.8037, 0.6598, 0.7934, 0.5859, 0.8087, 0.8779 |
| cg26275662 | float32 | 69 | 6.77 | 943 | 1.0, 0.0, 0.5495, 0.5963, 0.5264, 0.716, 0.5943, 0.7831, 0.5973, 0.6164 |
| cg23037871 | float32 | 64 | 6.28 | 955 | 0.8307, 0.926, 0.7918, 0.5927, 0.6055, 0.7831, 0.5529, 0.1797, 0.8341, 0.8926 |
| cg10721782 | float32 | 63 | 6.18 | 956 | 0.0684, 0.0875, 0.3546, 0.1492, 0.0697, 0.1113, 0.0595, 0.1373, 0.1082, 0.1706 |
| cg05677133 | float32 | 59 | 5.79 | 960 | 0.834, 0.8412, 0.8369, 0.9452, 0.9289, 0.6897, 0.7586, 0.8515, 0.9169, 0.9132 |
| cg11724562 | float32 | 55 | 5.4 | 963 | 0.9278, 0.9367, 0.8962, 0.9199, 0.9428, 0.9063, 0.9157, 0.8972, 0.9539, 0.9073 |
| cg23873200 | float32 | 54 | 5.3 | 965 | 0.5328, 0.8441, 0.8424, 0.9012, 0.3118, 0.8086, 0.7655, 0.7518, 0.7858, 0.8719 |
| cg10576280 | float32 | 53 | 5.2 | 965 | 0.0, 0.0652, 0.1226, 0.0974, 0.0481, 0.0716, 0.6218, 0.0802, 0.1144, 0.0702 |
| cg14908122 | float32 | 52 | 5.1 | 967 | 0.8679, 0.9177, 0.9443, 0.9084, 0.8866, 0.8364, 0.8292, 0.87, 0.9157, 0.724 |
| cg16700025 | float32 | 50 | 4.91 | 969 | 0.2279, 0.8842, 0.8935, 0.872, 0.8838, 0.9159, 0.7805, 0.8648, 0.623, 0.9274 |
| cg24146518 | float32 | 49 | 4.81 | 970 | 0.42, 0.0801, 0.6582, 0.6287, 0.4206, 0.2406, 0.6819, 0.736, 0.1101, 0.1377 |
| cg26870126 | float32 | 49 | 4.81 | 970 | 0.2444, 0.1267, 0.2421, 0.6004, 0.5783, 0.1682, 0.1072, 0.1853, 0.2029, 0.0998 |
| cg06716730 | float32 | 48 | 4.71 | 971 | 0.1145, 0.121, 0.3238, 0.2885, 0.7488, 0.6941, 0.4893, 0.4255, 0.4405, 0.2153 |
| cg18504511 | float32 | 48 | 4.71 | 969 | 1.0, 0.8803, 0.8096, 0.7114, 0.7754, 0.7871, 0.7128, 0.4035, 0.9044, 0.9043 |
| cg16802592 | float32 | 47 | 4.61 | 972 | 0.0664, 0.1148, 0.0939, 0.1739, 0.0965, 0.1322, 0.0574, 0.3009, 0.0626, 0.5607 |
| cg16429499 | float32 | 46 | 4.51 | 973 | 0.8841, 0.888, 0.8599, 0.7094, 0.7805, 0.8549, 0.8377, 0.8935, 0.7423, 0.8494 |
| cg16541385 | float32 | 46 | 4.51 | 973 | 0.0737, 0.092, 0.0879, 0.1633, 0.0904, 0.1027, 0.0762, 0.1231, 0.087, 0.1836 |
| cg05624478 | float32 | 44 | 4.32 | 975 | 0.0757, 0.0972, 0.082, 0.1574, 0.082, 0.1241, 0.0774, 0.1298, 0.0892, 0.1392 |
| cg27165415 | float32 | 44 | 4.32 | 975 | 0.7819, 0.7912, 0.8212, 0.8322, 0.7609, 0.7729, 0.7095, 0.8368, 0.7651, 0.8623 |
| cg01899540 | float32 | 43 | 4.22 | 975 | 0.8524, 0.8619, 0.8432, 0.8303, 0.7771, 0.8914, 0.8088, 0.8248, 0.7713, 0.8297 |
| cg05668342 | float32 | 43 | 4.22 | 976 | 0.0895, 0.5571, 0.2811, 0.456, 0.1566, 0.452, 0.092, 0.177, 0.1977, 0.4474 |
| cg10342890 | float32 | 43 | 4.22 | 976 | 0.8821, 0.8833, 0.8803, 0.8206, 0.8037, 0.8347, 0.8273, 0.8668, 0.8356, 0.6581 |
| cg14097171 | float32 | 43 | 4.22 | 976 | 0.0372, 0.0785, 0.5105, 0.08, 0.0423, 0.0911, 0.0449, 0.0698, 0.0394, 0.0309 |
| cg18859776 | float32 | 43 | 4.22 | 976 | 0.7359, 0.5626, 0.857, 0.7553, 0.6436, 0.9029, 0.4803, 0.4676, 0.7356, 0.9602 |
| cg20382601 | float32 | 43 | 4.22 | 964 | 1.0, 0.9168, 0.681, 0.9073, 0.9614, 0.9428, 0.855, 0.9514, 0.9273, 0.9354 |
| cg21132649 | float32 | 43 | 4.22 | 976 | 0.0691, 0.0587, 0.0593, 0.0991, 0.0523, 0.0791, 0.0526, 0.0798, 0.0507, 0.1115 |
| cg26043460 | float32 | 43 | 4.22 | 976 | 0.8533, 0.297, 0.7617, 0.4972, 0.6451, 0.6601, 0.7435, 0.8563, 0.8375, 0.9112 |
| cg06960024 | float32 | 42 | 4.12 | 977 | 0.0988, 0.2204, 0.8103, 0.6704, 0.501, 0.7029, 0.0926, 0.2853, 0.7513, 0.281 |
| cg14546062 | float32 | 42 | 4.12 | 977 | 0.7455, 0.844, 0.827, 0.8346, 0.7881, 0.8363, 0.7598, 0.8572, 0.8157, 0.8791 |
| cg16122912 | float32 | 42 | 4.12 | 977 | 0.9296, 0.9005, 0.9342, 0.881, 0.8532, 0.8969, 0.8941, 0.8628, 0.9128, 0.9265 |
| cg19137818 | float32 | 42 | 4.12 | 977 | 0.0929, 0.0967, 0.2552, 0.2135, 0.3789, 0.2659, 0.0942, 0.2187, 0.2435, 0.4822 |
| cg24793052 | float32 | 42 | 4.12 | 977 | 0.0658, 0.1014, 0.071, 0.5392, 0.1233, 0.0966, 0.179, 0.1018, 0.133, 0.1064 |
| cg21370869 | float32 | 41 | 4.02 | 978 | 0.0792, 0.1021, 0.1244, 0.1345, 0.1251, 0.1338, 0.0998, 0.0818, 0.1067, 0.1262 |
| cg22157494 | float32 | 41 | 4.02 | 978 | 0.0656, 0.691, 0.8296, 0.5098, 0.272, 0.3887, 0.0623, 0.1868, 0.8022, 0.6795 |
| cg11076994 | float32 | 40 | 3.93 | 979 | 0.0791, 0.1596, 0.163, 0.1626, 0.4413, 0.1112, 0.0633, 0.1402, 0.1596, 0.0873 |
| cg11902934 | float32 | 38 | 3.73 | 980 | 0.8981, 0.5298, 0.7749, 0.8501, 0.4994, 0.3297, 0.882, 0.862, 0.9084, 0.8797 |
| cg17130251 | float32 | 38 | 3.73 | 981 | 0.3845, 0.1751, 0.4257, 0.2595, 0.3232, 0.229, 0.4006, 0.1646, 0.8056, 0.5126 |
| cg19561561 | float32 | 38 | 3.73 | 981 | 0.1279, 0.8441, 0.9182, 0.7383, 0.9069, 0.8974, 0.3903, 0.8781, 0.9054, 0.9502 |
| cg22274117 | float32 | 38 | 3.73 | 981 | 0.8667, 0.0758, 0.0919, 0.1342, 0.7892, 0.5598, 0.1285, 0.0945, 0.0558, 0.7166 |
| cg00030508 | float32 | 36 | 3.53 | 983 | 0.4449, 0.1471, 0.3264, 0.1905, 0.0764, 0.3312, 0.0649, 0.1125, 0.1, 0.1271 |
| cg03513964 | float32 | 36 | 3.53 | 983 | 0.0674, 0.0813, 0.4541, 0.1592, 0.2705, 0.4144, 0.0723, 0.0727, 0.1572, 0.1031 |
| cg04165933 | float32 | 36 | 3.53 | 983 | 0.9147, 0.6308, 0.5603, 0.8132, 0.8767, 0.7988, 0.8971, 0.902, 0.8845, 0.9256 |
| cg23903723 | float32 | 36 | 3.53 | 866 | 0.0, 1.0, 0.9891, 0.1279, 0.147, 0.2187, 0.1176, 0.1395, 0.1832, 0.199 |
| cg25943481 | float32 | 36 | 3.53 | 983 | 0.6848, 0.2827, 0.4287, 0.69, 0.6503, 0.8357, 0.875, 0.8862, 0.7738, 0.9277 |
| cg09860529 | float32 | 35 | 3.43 | 868 | 0.0, 0.9297, 0.7685, 0.8606, 0.8951, 0.8689, 0.9149, 0.8187, 0.8909, 0.8677 |
| cg14473575 | float32 | 35 | 3.43 | 984 | 0.0834, 0.1227, 0.3309, 0.2543, 0.1279, 0.6543, 0.0868, 0.1486, 0.1302, 0.2367 |

(405,786 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (59 rows)</summary>

| diagnosis | count | pct |
|---|---|---|
| Chondrosarcoma | 60 | 5.89 |
| Chordoma | 59 | 5.79 |
| Gastrointestinal stromal tumour | 48 | 4.71 |
| Osteosarcoma (high-grade) | 44 | 4.32 |
| Synovial sarcoma | 39 | 3.83 |
| Dermatofibrosarcoma protuberans | 37 | 3.63 |
| Ewing's sarcoma | 37 | 3.63 |
| Angiosarcoma | 37 | 3.63 |
| Rhabdomyosarcoma (alveolar) | 36 | 3.53 |
| Malignant peripheral nerve sheath tumour | 33 | 3.24 |
| Myxoid liposarcoma | 31 | 3.04 |
| Rhabdomyosarcoma (embryonal) | 31 | 3.04 |
| Schwannoma | 27 | 2.65 |
| Solitary fibrous tumour | 26 | 2.55 |
| Desmoplastic small round cell tumour | 26 | 2.55 |
| Epithelioid sarcoma | 18 | 1.77 |
| Malignant rhabdoid tumour | 17 | 1.67 |
| Leiomyosarcoma | 16 | 1.57 |
| Alveolar soft part sarcoma | 16 | 1.57 |
| Endometrial stromal sarcoma (low-grade) | 16 | 1.57 |
| Undifferentiated pleomorphic sarcoma | 14 | 1.37 |
| Infantile fibrosarcoma | 14 | 1.37 |
| Ossifying fibromyxoid tumour | 13 | 1.28 |
| Desmoid-type fibromatosis | 13 | 1.28 |
| Fibrous dysplasia | 12 | 1.18 |
| Melanoma | 12 | 1.18 |
| Well-differentiated liposarcoma | 12 | 1.18 |
| Clear cell sarcoma (kidney) | 11 | 1.08 |
| Langerhans cell histiocytosis | 11 | 1.08 |
| Nodular fasciitis | 10 | 0.98 |
| Lipoma | 10 | 0.98 |
| Extraskeletal myxoid chondrosarcoma | 10 | 0.98 |
| Control (blood) | 10 | 0.98 |
| Squamous cell carcinoma (cutaneous) | 10 | 0.98 |
| Control (reactive tissue) | 10 | 0.98 |
| Chondroblastoma | 10 | 0.98 |
| Angioleiomyoma | 9 | 0.88 |
| Chondrosarcoma (mesenchymal) | 9 | 0.88 |
| Giant cell tumour of bone | 9 | 0.88 |
| Neurofibroma | 9 | 0.88 |
| Dedifferentiated liposarcoma | 9 | 0.88 |
| Endometrial stromal sarcoma (high-grade) | 9 | 0.88 |
| Epithelioid haemangioendothelioma | 9 | 0.88 |
| Pleomorphic dermal sarcoma | 9 | 0.88 |
| Kaposi sarcoma | 8 | 0.79 |
| Chordoma (de-differentiated) | 8 | 0.79 |
| Control (muscle tissue) | 8 | 0.79 |
| Angiomatoid fibrous histiocytoma | 8 | 0.79 |
| Myositis ossificans | 8 | 0.79 |
| Low-grade fibromyxoid sarcoma | 8 | 0.79 |
| Chondrosarcoma (clear cell) | 7 | 0.69 |
| Clear cell sarcoma (soft tissue) | 7 | 0.69 |
| Myxofibrosarcoma | 7 | 0.69 |
| Myopericytoma | 7 | 0.69 |
| Leiomyoma | 7 | 0.69 |
| Inflammatory myofibroblastic tumour | 7 | 0.69 |
| Myositis proliferans | 7 | 0.69 |
| Osteoblastoma | 7 | 0.69 |
| Neurofibroma (plexiform) | 7 | 0.69 |

</details>

### Numeric features

<details>
<summary>Show the table (405,842 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| cg00000029 | 1019 | 0.368581 | 0.200934 | 0 | 0.932966 |
| cg00000109 | 1019 | 0.822795 | 0.105953 | 0.182489 | 1 |
| cg00000165 | 1019 | 0.293182 | 0.220479 | 0.0479579 | 0.943395 |
| cg00000236 | 1019 | 0.774215 | 0.111234 | 0.206664 | 0.946892 |
| cg00000289 | 1019 | 0.821328 | 0.119812 | 0.284388 | 1 |
| cg00000292 | 1019 | 0.5521 | 0.187574 | 0.0880693 | 0.897027 |
| cg00000321 | 1019 | 0.363144 | 0.182557 | 0.052791 | 0.864981 |
| cg00000363 | 1019 | 0.26264 | 0.174325 | 0.0626474 | 0.890687 |
| cg00000622 | 1019 | 0.0298062 | 0.0273079 | 0 | 0.2942 |
| cg00000658 | 1019 | 0.75451 | 0.0368276 | 0.633697 | 0.860769 |
| cg00000714 | 1019 | 0.131654 | 0.0458315 | 0.0452176 | 0.425863 |
| cg00000721 | 1019 | 0.875656 | 0.110469 | 0.13314 | 0.991592 |
| cg00000734 | 1019 | 0.125207 | 0.0346353 | 0.0443376 | 0.265294 |
| cg00000769 | 1019 | 0.0483484 | 0.0295952 | 0 | 0.14898 |
| cg00000884 | 1019 | 0.803909 | 0.075685 | 0.281371 | 0.944763 |
| cg00000905 | 1019 | 0.08222 | 0.0240934 | 0.0207797 | 0.262631 |
| cg00000924 | 1019 | 0.526888 | 0.140871 | 0.0717728 | 0.84425 |
| cg00000948 | 1019 | 0.886141 | 0.0499426 | 0.306717 | 0.972907 |
| cg00001099 | 1019 | 0.778192 | 0.164775 | 0.129487 | 0.993109 |
| cg00001245 | 1019 | 0.0375492 | 0.0268693 | 0 | 0.226497 |
| cg00001249 | 1019 | 0.626723 | 0.194589 | 0.0647331 | 0.934354 |
| cg00001269 | 1019 | 0.753611 | 0.158921 | 0.134908 | 0.934722 |
| cg00001364 | 1019 | 0.610387 | 0.207997 | 0.0717136 | 0.922619 |
| cg00001446 | 1019 | 0.737611 | 0.122873 | 0.194461 | 0.929885 |
| cg00001534 | 1019 | 0.846266 | 0.0982619 | 0.157072 | 0.984575 |
| cg00001582 | 1019 | 0.0747606 | 0.0153436 | 0.0306097 | 0.162064 |
| cg00001583 | 1019 | 0.167551 | 0.165741 | 0.0103466 | 0.894535 |
| cg00001594 | 1019 | 0.0538223 | 0.0327701 | 0 | 0.215472 |
| cg00001687 | 1019 | 0.92146 | 0.169226 | 0.124043 | 1 |
| cg00001747 | 1019 | 0.103388 | 0.167853 | 0 | 0.985749 |
| cg00001791 | 1019 | 0.789494 | 0.140381 | 0.197889 | 1 |
| cg00001793 | 1019 | 0.844375 | 0.148021 | 0.0545183 | 1 |
| cg00001809 | 1019 | 0.685536 | 0.139656 | 0.206816 | 0.907635 |
| cg00001854 | 1019 | 0.887779 | 0.0608485 | 0.363304 | 1 |
| cg00001874 | 1019 | 0.504227 | 0.1862 | 0.0804787 | 1 |
| cg00001930 | 1019 | 0.744353 | 0.14177 | 0.168375 | 0.947416 |
| cg00002028 | 1019 | 0.135909 | 0.0699416 | 0 | 0.476233 |
| cg00002033 | 1019 | 0.386564 | 0.25262 | 0.0258372 | 0.988115 |
| cg00002080 | 1010 | 0.696242 | 0.113035 | 0.172616 | 0.86677 |
| cg00002116 | 1019 | 0.0193408 | 0.0155448 | 0 | 0.146163 |
| cg00002145 | 1019 | 0.780459 | 0.085524 | 0.248945 | 0.926679 |
| cg00002190 | 1019 | 0.81981 | 0.0797815 | 0.311464 | 0.974249 |
| cg00002224 | 1019 | 0.228268 | 0.12319 | 0.0470049 | 0.750283 |
| cg00002236 | 1019 | 0.0738453 | 0.0197599 | 0.0255205 | 0.198983 |
| cg00002406 | 1019 | 0.0539307 | 0.0202078 | 0.0171594 | 0.196261 |
| cg00002426 | 1019 | 0.491821 | 0.195067 | 0.0514387 | 0.941028 |
| cg00002449 | 1019 | 0.773844 | 0.122151 | 0.15483 | 0.96254 |
| cg00002464 | 1019 | 0.138488 | 0.0633984 | 0.04867 | 0.6004 |
| cg00002473 | 1019 | 0.86589 | 0.117525 | 0.184333 | 1 |
| cg00002490 | 1019 | 0.0673631 | 0.0208306 | 0.0179106 | 0.171099 |
| cg00002531 | 1019 | 0.878335 | 0.0438601 | 0.373538 | 0.953017 |
| cg00002591 | 1019 | 0.854404 | 0.0795205 | 0.252231 | 0.94968 |
| cg00002593 | 1019 | 0.589934 | 0.217709 | 0.0892784 | 0.931525 |
| cg00002597 | 1019 | 0.822469 | 0.120185 | 0.179201 | 1 |
| cg00002646 | 1019 | 0.678825 | 0.220462 | 0.0862501 | 0.988588 |
| cg00002660 | 1019 | 0.0776707 | 0.0286351 | 0.0217181 | 0.300555 |
| cg00002719 | 1019 | 0.0516382 | 0.131743 | 0 | 0.977044 |
| cg00002769 | 1019 | 0.744273 | 0.11692 | 0.186437 | 0.930296 |
| cg00002808 | 1019 | 0.835754 | 0.0817405 | 0.266631 | 0.95866 |
| cg00002809 | 1019 | 0.81338 | 0.0711602 | 0.343884 | 0.953297 |

(405,782 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (19 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| diagnosis | 1 | Chondrosarcoma | 60 | 5.89 |
| diagnosis | 2 | Chordoma | 59 | 5.79 |
| diagnosis | 3 | Gastrointestinal stromal tumour | 48 | 4.71 |
| diagnosis | 4 | Osteosarcoma (high-grade) | 44 | 4.32 |
| diagnosis | 5 | Synovial sarcoma | 39 | 3.83 |
| manifestation | 1 | Primary | 837 | 82.14 |
| manifestation | 2 | Recurrence | 72 | 7.07 |
| manifestation | 3 | Metastasis | 59 | 5.79 |
| manifestation | 4 | &lt;NA> | 51 | 5 |
| site | 1 | &lt;NA> | 87 | 8.54 |
| site | 2 | Bone, head and neck, skull base | 60 | 5.89 |
| site | 3 | Soft tissue, limbs, lower limbs, thigh | 47 | 4.61 |
| site | 4 | Intracranial | 37 | 3.63 |
| site | 5 | Bone, limbs, lower limbs, femur | 35 | 3.43 |
| site_tissue | 1 | Soft tissue | 479 | 47.01 |
| site_tissue | 2 | Bone | 216 | 21.2 |
| site_tissue | 3 | Visceral | 131 | 12.86 |
| site_tissue | 4 | &lt;NA> | 87 | 8.54 |
| site_tissue | 5 | Skin | 49 | 4.81 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
