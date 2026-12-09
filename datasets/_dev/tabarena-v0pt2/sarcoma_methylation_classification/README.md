---
report_format: data-foundry-report-v2
unique_name: sarcoma_methylation_classification
container_format: 2
checksum: v2:011d9bb7739f374635ef0e0032c4ff33c39bf2d5e303418ad215c0cdc9e89417
build: null
build_stale: false
data:
  n_rows: 1019
  n_features: 405844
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
  split_regime: grouped_non_iid
  stratify_on: diagnosis
  time_on: null
  group_on: centre
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 29
    test_groups_per_fold:
      min: 4
      max: 7
splits:
  n_repeats: 1
  n_folds: 5
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Referring centres held out (curator decision of 2026-12-04): one repeat
    of five splits. The test side of each split is a set of referring centres and
    studies (`Supplier`, 29 in the kept rows, `CENTRE_SETS`), with 164, 175, 175,
    178 and 171 tested tumours (863 in all, 19 to 30 of the 59 diagnoses per set);
    every other centre trains. The sets were searched so that every diagnosis tested
    in a set keeps a training tumour from a centre outside it. The 156 tumours of
    the 17 diagnoses one centre sent alone are never tested: while their centre is
    held out they sit the split out, and they train in the other four (accepted `splits_rows_never_tested`).


    Why: the centre goes with the diagnosis (Cramér''s V 0.63; the centre alone predicts
    the diagnosis at 31% accuracy against 6% from the shares) and shows in the profile:
    within one diagnosis, a logistic regression on 10,000 random probes tells one
    centre''s tumours from the others'' at a median ROC AUC of 0.92 (46 diagnosis-centre
    pairs, 21 diagnoses) against 0.47 with the centres permuted, and 0.82 within one
    diagnosis and array type (31 pairs) against 0.44. Models use it: on the same 863
    tumours, the logistic regression scores log loss 0.63 and 84% accuracy with the
    centre held out, against 0.12 and 98% under random folds. A plain grouped split
    by centre (`StratifiedGroupKFold`) would leave about 43 test tumours per fold
    whose diagnosis has no training tumour, or about 5 with the single-centre diagnoses
    kept in training, and folds of 44 to 385 tumours, as Heidelberg Neuropathology
    (174) and Jena Pathology (161) are single groups.


    Not tested: the 17 single-centre diagnoses on a new centre. One repeat of five
    fixed splits instead of SPLIT-33''s 10 x 3: the sets are fixed, so a repeat would
    copy them (accepted `splits_dimensions_off_protocol`). The array slide sits inside
    the centre, so the centre split holds out slide mates too.'
  n_train:
    min: 804
    max: 828
  n_test:
    min: 164
    max: 178
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 'The 156 tumours of the 17 diagnoses one centre sent
      alone train in four splits and sit out the fifth: with their centre held out
      their diagnosis would have no training tumour (Andrej, 2026-12-04).'
    splits_class_missing: 'Each test set is a few centres with their case mix: the
      five sets hold 25, 25, 30, 29 and 19 of the 59 diagnoses, and every tested diagnosis
      has training tumours from other centres (Andrej, 2026-12-04).'
    splits_dimensions_off_protocol: 'One repeat of five fixed centre sets instead
      of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-04).'
    task_stratify_high_cardinality: 59 diagnoses of 7 to 60 tumours; the centre sets
      fix the folds, so the stratification does not shape them (Andrej, 2026-12-09,
      review issue 5).
    groups_test_groups_few: Each test side holds 4 to 7 of the 29 referring centres,
      as five sets are what keeps every tested diagnosis in training; the five folds
      average the per-centre noise (Andrej, 2026-12-09, review issue 5).
decisions:
- 'Target: the diagnosis, not the methylation class'
- Diagnoses that span methylation classes
- 'Probes: GEO''s matrices minus the paper''s SNP and non-unique probe lists'
- Array type follows the class
---

# sarcoma_methylation_classification

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `diagnosis`, scored with `log_loss` on grouped splits by `centre`. 1,019 rows and 405,844 features. Source: Other (2020).

Not built yet. The current definition gives checksum `v2:011d9bb7739f374635ef0e0032c4ff33c39bf2d5e303418ad215c0cdc9e89417`.

## In brief

**Question.** Which tumour type, as pathology and molecular tests diagnosed it, is a bone or soft-tissue tumour, judged from its DNA methylation profile and where it grew?

**Use case.** A pathologist at a centre whose tumours the classifier was not built from uploads a sarcoma's methylation array at diagnosis and uses its call to confirm, refine or revise the histological diagnosis; the source runs such a classifier as a free upload service, and in its validation 29 of 59 cases where the two disagreed were revised in favour of the classifier.

**One row.** One tumour of the source's reference set: 1,019 of its 1,077 cases, one per patient, the dated ones profiled from 2013 to 2019 on two array types and sent by 29 centres and studies, 28 of them non-tumour control tissue.

**Predicted.** Its diagnosis, one of 59: 56 tumour types (conventional chondrosarcoma the largest with 60 cases, nine of 7) and 3 kinds of control tissue.

**Known at prediction time.** The methylation levels of 405,842 CpG sites in the tumour's DNA and the tumour's site (and its tissue: bone, soft tissue, skin, viscera, intracranial).

**What the test data stands for.** Whole referring centres are held out, in five fixed sets of centres, so the test data stands for a centre the model has not seen; every tested diagnosis keeps a training tumour from another centre, and the 156 tumours of the 17 diagnoses one centre sent alone train but are never tested.

**Our changes to the source.** The target is the source's diagnosis instead of its methylation class, which is a cluster of these same profiles; 58 cases whose diagnosis names no type, may follow the class, or has fewer than seven cases are dropped; the methylation class, the referring centre, the DNA material and the manifestation (blank for every control) are not inputs.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are what the classifier sees at diagnosis, but the reference cases are resolved, prototypical diagnoses chosen to define the classes (a quarter of the later validation cases reached no class, and 'no match' cannot be scored here), the 17 diagnoses one centre sent alone are not tested on a new centre, and the array type follows the diagnosis (33 of 59 diagnoses on one type only).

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
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | koelsche2021sarcoma |
| rows x columns | 1,019 x 405,846 |
| task.target | diagnosis |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | diagnosis |
| task.group_on | centre |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The paper reports for its cross-validation 'an estimated error rate of 1.95% for raw scores and 0.65% for calibrated scores and a multi-class area under receiver operating characteristic curve of 0.99 and a Brier score of 0.05' (Methods, Classifier development): three metrics side by side, none named as the criterion (MET-5). The calibrated-score cut-off of 0.9 decides whether a case gets a class at all, not which one, so it fixes no threshold metric (MET-7). GEO and the classifier's site define none. |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `centre`, `site`, `site_tissue`, `diagnosis`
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

| diagnosis | centre | site | site_tissue | cg00000029 | cg00000109 | cg00000165 | cg00000236 | cg00000289 | cg00000292 | cg00000321 | cg00000363 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chondrosarcoma | Heidelberg Neuropathology | Bone, head and neck, skull base | Bone | 0.55298 | 0.676644 | 0.240976 | 0.587123 | 0.832642 | 0.860071 | 0.602916 | 0.190561 |
| Osteosarcoma (high-grade) | Heidelberg Pathology | nan | nan | 0.770684 | 0.891186 | 0.17034 | 0.785127 | 0.94682 | 0.50766 | 0.287328 | 0.220741 |
| Myxoid liposarcoma | Jena Pathology | Soft tissue, trunk, thorax, thoracic wa… | Soft tissue | 0.0971921 | 0.733922 | 0.200618 | 0.622043 | 0.700547 | 0.251703 | 0.153959 | 0.127725 |
| Solitary fibrous tumour | Nijmegen Pathology | Intracranial | Intracranial | 0.66167 | 0.64342 | 0.0800272 | 0.556863 | 0.948587 | 0.496443 | 0.172765 | 0.275744 |
| Solitary fibrous tumour | Heidelberg Neuropathology | Soft tissue, trunk, thorax, spine | Soft tissue | 0.189671 | 0.525472 | 0.105899 | 0.751444 | 0.731176 | 0.577671 | 0.471804 | 0.108258 |

## Curation notes

We start with GEO's processed beta matrices of GSE140686 (450k and EPIC) and the paper's Supplementary Data 1 (Koelsche et al. 2021), which gives the diagnosis and the methylation class of each of the 1,077 reference cases.

- Prediction point: a bone or soft-tissue tumour has been profiled on a methylation array at diagnosis, and the model assigns its diagnosis from the profile and the site. The methylation class is not an input.
- Rows: 1,019 of the 1,077 reference cases (458 on 450k, 561 on EPIC), one per patient ("All samples of the reference and validation set are from individual/different patients", Methods); GEO's sample names are Supplementary Data 1's `ID` for all 1,077. Dropped: the 14 diagnosed "not otherwise specified", which name no type; the 19 diagnosed with a BCOR or CIC alteration, all 19 of the two BCOR and CIC methylation classes, although their histology was round cell or Ewing-like sarcoma and the class notes give the alteration as present "most commonly" and "frequently", so their diagnosis may follow the class; and the 25 of the 8 diagnoses with fewer than seven cases, the source's own floor for a class. GEO's 428 validation cases are left out: their labels are institutional diagnoses and the classifier's own calls (Supplementary Data 3), on too few cases per diagnosis.
- Target: the diagnosis (Supplementary Data 1's `Diagnosis`), not the methylation class. Every methylation class is a cluster of these same profiles: "methylation data were analysed by unsupervised hierarchical clustering and t-Distributed Stochastic Neighbour Embedding (t-SNE) thereby identifying groups of tumours sharing methylation patterns (methylation classes)", on "the 20,000 most variably methylated CpG sites across the dataset", and "Unsupervised clustering, respecting the minimal number of seven cases per group, led to the designation of 62 tumour methylation classes" (Methods, Results; SEL-4). The diagnosis is that of the "comprehensively pre-characterized cases", from histology and, "whenever possible", tumour-specific molecular tests. For 62 of the 65 classes it matches Supplementary Data 2's histological diagnoses with the same counts; the 8 dedifferentiated chordomas are kept, as their diagnosis follows INI-1 loss shown for every case. Synonyms are joined (`Embryonal rhabdomyosarcoma` and `Rhabdomyosarcoma (embryonal)`, the two spellings of mesenchymal chondrosarcoma, `Epithelioid sarcoma, classic`, atypical lipomatous tumour into well-differentiated liposarcoma, the misspelt gastrointestinal stromal tumour) and the acute accent of Ewing's is an apostrophe. Against the methylation class, the diagnosis joins the four conventional-chondrosarcoma subgroups (60), malignant peripheral nerve sheath tumour and the MPNST-like sarcomas (33), and undifferentiated pleomorphic sarcoma from two classes (14); it splits the classes that combine entities where 7 or more remain (angioleiomyoma 9, myopericytoma 7, pleomorphic dermal sarcoma 9, myxofibrosarcoma 7). 59 diagnoses (56 tumour types, 3 controls); the nine of 7 cases (2 or 3 per test fold) are 6.2% of the rows, and the 23 of 9 cases or fewer 18% (TP-8; their share of the loss is not re-measured on the diagnosis).
- Controls: the three classes of non-tumour tissue (blood 10, skeletal muscle 8, reactive tissue 10) stay, as the classifier has them for samples with too little tumour; the blood controls are EDTA blood, not tissue. The source leaves `manifestation` blank for all 28 controls, as a control is no tumour, while a sample sent for typing arrives with it entered; with the controls' six sites the blank flagged the 28 and 1 tumour, and every reactive-tissue control was a blank with site `Soft tissue, trunk, paraspinal` (10 of 10). The column is dropped (curator decision of 2026-12-07; LEAK-13): it is filled in for the tumour classes only. Dropping it alone moved a logistic regression's log loss by +0.0002 (SE 0.0001) on the methylation class, inside the noise, as the betas recognise the controls too.
- Features: GEO's beta values, processed per sample (minfi `preprocessIllumina`); the paper's later correction for array and material over all samples (limma `removeBatchEffect`) is not in them, so no value depends on another case's (LEAK-30 does not apply). GEO holds the same 408,768 CpG probes for both arrays, none on X or Y, against the paper's 428,230; we drop the 2,926 on the paper's filter lists (1,681 near a common SNP, a germline genotype; 1,283 that do not map uniquely; 38 on both), which leaves 405,842. No probe is constant or a copy of another, no two tumours are identical, and the closest pairs (Pearson 0.98 to 0.99) are blood controls. Stored as float32 (7 significant digits; the arrays measure about 3).
- Missing and exact values (counted on the 1,077 cases): 18,544 betas in 7,255 probes are missing (at most 232 in a tumour), mostly on one array type, and stay missing; their pattern alone scores macro ROC AUC 0.81 against 0.996 for the betas. Exact betas of 0 and 1 (0.47%, where background correction sets a channel to zero) are more frequent on 450k and frozen samples, and their pattern alone scores 0.75 to 0.84 (the leak probes' number format). Every case went through the same processing, so both follow the array, the material and the value, not a recording by class (LEAK-13); kept.
- Clinical columns: `site` and `site_tissue` ship as categories, known when the tumour is sent. `site` is Supplementary Data 1's site with its parts stripped of spaces and joined by ", " and four misspellings fixed (`Soft tisse`, `abomen`, `thracic wall`, `pevic girdle`), which leaves 186 places for the 197 spellings of the 1,077 cases, 87 of the kept tumours missing; `Blood` is the 10 blood controls. Four femurs are listed under upper limbs (`Bone, limbs, upper limbs, femur`) and stay as written. `site_tissue` is its first part (bone, soft tissue, skin, visceral, intracranial, lymph node, blood). Dropped: `Manifestation` (primary, recurrence or metastasis; missing for the 28 controls and 23 tumours, see Controls), `Methylation Class Name` (the source's clusters of these profiles; the target is the diagnosis), `Batch` (the array date), `DNA` (its `EDTA blood` is the blood control class, and it disagrees with GEO's material for 51 cases), the tumour cell content (estimated from the profile by a model), `IDAT` and `Colour`. `Supplier` (29 centres and studies in the kept rows; 20 diagnoses take 90% or more from one) ships as `centre`, the group column of the split, never a feature.
- Potential leak, kept on purpose: the betas give the array type away (ROC AUC 1.00), and 33 of the 59 diagnoses are on one array type only (320 cases). On the five centre sets (logistic regression, 10,000 random probes, the tested tumours of the 26 two-array diagnoses), EPIC tumours put 0.126 of their probability on EPIC-only diagnoses, 450k tumours 0.039 (within-diagnosis gap 0.099, SE 0.038); 450k tumours put 0.066 on 450k-only diagnoses, EPIC tumours 0.018 (under random folds 0.042 against 0.012). The held-out centre sets differ from their training sides in array mix, so a model leaning on the array pays for it in the score. No harmonisation within a tumour removes the route: dropping the probes with a missing value, ranking each tumour's betas (log loss 0.632 to 0.590, a modelling gain) or the array as a feature leave it as it is; the source's correction over all samples (limma `removeBatchEffect`) would make each value depend on other cases, test cases included. Both arrays ship with no extra preprocessing. The record carries `Class-dependent Recording` for it.
- Anomaly: Supplementary Data 2's group sizes differ by one case from Supplementary Data 1's counts for three classes (malignant peripheral nerve sheath tumour 27 against 26, solitary fibrous tumour 27 against 26, mesenchymal chondrosarcoma 9 against 8); the counts here are Supplementary Data 1's.
- Note: 40 arrays (35 + 5) are also in the Heidelberg CNS tumour series (cns_tumor_methylation_classification), with the same Sentrix IDs: 35 in GSE90496 (`REFERENCE_SAMPLE` 717, 721, 722, 725, 727, 729, 730, 731, 741, 744, 748, 755, 756, 759, 788, 798, 800 to 807, 811, 814, 820, 971, 973, 976, 977, 979 to 982) and 5 in GSE109379 (580, 600, 750, 939, 972): 10 schwannomas, 9 solitary fibrous tumours, 8 chordomas, 9 melanomas and 4 Ewing sarcomas, all from Heidelberg and Tübingen neuropathology. The tasks differ (PROV-7); dropping them here would cut melanoma from 12 cases to 3.
- Time basis: UnseenGroup: the use case is a tumour sent by a centre the classifier was not built from, as the source's upload service receives them, so the split holds out whole referring centres in five fixed sets and trains on the others; the diagnosis of a profiled tumour does not change once it is made, so when it was profiled (2013 to 2019, an array date the definition drops) plays no role. It cannot test the 17 diagnoses that one centre sent alone, nor a tumour profiled on a later array.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 5 folds, 5 splits.

Referring centres held out (curator decision of 2026-12-04): one repeat of five splits. The test side of each split is a set of referring centres and studies (`Supplier`, 29 in the kept rows, `CENTRE_SETS`), with 164, 175, 175, 178 and 171 tested tumours (863 in all, 19 to 30 of the 59 diagnoses per set); every other centre trains. The sets were searched so that every diagnosis tested in a set keeps a training tumour from a centre outside it. The 156 tumours of the 17 diagnoses one centre sent alone are never tested: while their centre is held out they sit the split out, and they train in the other four (accepted `splits_rows_never_tested`).

Why: the centre goes with the diagnosis (Cramér's V 0.63; the centre alone predicts the diagnosis at 31% accuracy against 6% from the shares) and shows in the profile: within one diagnosis, a logistic regression on 10,000 random probes tells one centre's tumours from the others' at a median ROC AUC of 0.92 (46 diagnosis-centre pairs, 21 diagnoses) against 0.47 with the centres permuted, and 0.82 within one diagnosis and array type (31 pairs) against 0.44. Models use it: on the same 863 tumours, the logistic regression scores log loss 0.63 and 84% accuracy with the centre held out, against 0.12 and 98% under random folds. A plain grouped split by centre (`StratifiedGroupKFold`) would leave about 43 test tumours per fold whose diagnosis has no training tumour, or about 5 with the single-centre diagnoses kept in training, and folds of 44 to 385 tumours, as Heidelberg Neuropathology (174) and Jena Pathology (161) are single groups.

Not tested: the 17 single-centre diagnoses on a new centre. One repeat of five fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). The array slide sits inside the centre, so the centre split holds out slide mates too.

1 repeat(s) x 5 fold(s) with seed 4267; train 804 to 828 rows, test 164 to 178 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 828 | 164 |
| 0 | 1 | 804 | 175 |
| 0 | 2 | 827 | 175 |
| 0 | 3 | 805 | 178 |
| 0 | 4 | 812 | 171 |

## Group structure

One group is one referring centre or study (Supplementary Data 1's `Supplier`, 29 in the kept rows): the
centre that sent the tumour for profiling. The classifier is used by centres whose tumours it was not built
from, and the centre shows in the profile within a diagnosis, so whole centres are held out (in five fixed
sets, `CENTRE_SETS`); each tumour is scored, as a sample is diagnosed alone.

| field | value |
|---|---|
| group column | `centre` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 29 |
| rows per group (min / median / max) | 1 / 18.0 / 174 |
| largest group | 17.1% of the rows |
| test groups per fold | 4 to 7 |
| groups of two or more rows with a single label | 14.3% |
| nearest neighbour in the same group | 66.7% of the rows (chance: 9.1%) |
| label variance explained by the group | 0.20 (shuffled groups: 0.03) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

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

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 413,557,074 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 413,557,074 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: The 156 tumours of the 17 diagnoses one centre sent alone train in four splits and sit out the fifth: with their centre held out their diagnosis would have no training tumour (Andrej, 2026-12-04).
- `splits_class_missing`: Each test set is a few centres with their case mix: the five sets hold 25, 25, 30, 29 and 19 of the 59 diagnoses, and every tested diagnosis has training tumours from other centres (Andrej, 2026-12-04).
- `splits_dimensions_off_protocol`: One repeat of five fixed centre sets instead of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-04).
- `task_stratify_high_cardinality`: 59 diagnoses of 7 to 60 tumours; the centre sets fix the folds, so the stratification does not shape them (Andrej, 2026-12-09, review issue 5).
- `groups_test_groups_few`: Each test side holds 4 to 7 of the 29 referring centres, as five sets are what keeps every tested diagnosis in training; the five folds average the per-centre noise (Andrej, 2026-12-09, review issue 5).

## Data checks

### Feature summary

<details>
<summary>Show the table (405,846 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| site | category | 87 | 8.54 | 178 | Bone, head and neck, skull base, Soft tissue, limbs, lower limbs, thigh, Intrac… |
| site_tissue | category | 87 | 8.54 | 7 | Soft tissue, Bone, Visceral, Skin, Intracranial, Blood, Lymph node |
| diagnosis | category | 0 | 0 | 59 | Chondrosarcoma, Chordoma, Gastrointestinal stromal tumour, Osteosarcoma (high-g… |
| centre | category | 0 | 0 | 29 | Heidelberg Neuropathology, Jena Pathology, Nijmegen Pathology, Kiel Pathology, … |
| cg01550828 | float32 | 363 | 35.62 | 656 | 0.8462, 0.785, 0.3782, 0.7521, 0.8372, 0.8639, 0.4529, 0.3212, 0.4186, 0.2156 |
| cg06180910 | float32 | 343 | 33.66 | 675 | 1.0, 0.8684, 0.7395, 0.9185, 0.8273, 0.7621, 0.6886, 0.7297, 0.7764, 0.6951 |
| cg01014399 | float32 | 335 | 32.88 | 684 | 0.6124, 0.4585, 0.6631, 0.5946, 0.6535, 0.5538, 0.6789, 0.6313, 0.6027, 0.5421 |
| cg26199493 | float32 | 166 | 16.29 | 849 | 0.0, 0.055, 0.1397, 0.0401, 0.1399, 0.0572, 0.0747, 0.0647, 0.1003, 0.0717 |
| cg14282222 | float32 | 154 | 15.11 | 865 | 0.0997, 0.106, 0.0698, 0.0797, 0.102, 0.0413, 0.0695, 0.126, 0.0675, 0.0754 |
| cg04004561 | float32 | 145 | 14.23 | 873 | 1.0, 0.1466, 0.904, 0.2121, 0.783, 0.6586, 0.0858, 0.3038, 0.5555, 0.6613 |
| cg13246026 | float32 | 125 | 12.27 | 894 | 0.7754, 0.5386, 0.2386, 0.7648, 0.5242, 0.7033, 0.4101, 0.668, 0.8347, 0.533 |
| cg19611612 | float32 | 104 | 10.21 | 915 | 0.4593, 0.3656, 0.4477, 0.4176, 0.6355, 0.4931, 0.4956, 0.5653, 0.3533, 0.7022 |
| cg14481689 | float32 | 100 | 9.81 | 919 | 0.9324, 0.8833, 0.8352, 0.9297, 0.8687, 0.7164, 0.8729, 0.9236, 0.8544, 0.9047 |
| cg10681804 | float32 | 94 | 9.22 | 925 | 0.8874, 0.8493, 0.9089, 0.8744, 0.9145, 0.9379, 0.8949, 0.8914, 0.3896, 0.8922 |
| cg24778160 | float32 | 69 | 6.77 | 950 | 0.9021, 0.829, 0.6898, 0.881, 0.858, 0.5702, 0.8317, 0.7792, 0.8783, 0.8439 |
| cg26275662 | float32 | 69 | 6.77 | 943 | 1.0, 0.0, 0.6625, 0.5869, 0.7459, 0.3576, 0.6534, 0.6066, 0.606, 0.5881 |
| cg23037871 | float32 | 64 | 6.28 | 955 | 0.9049, 0.7421, 0.6132, 0.8847, 0.7687, 0.8376, 0.7447, 0.8903, 0.8457, 0.7783 |
| cg10721782 | float32 | 63 | 6.18 | 956 | 0.1492, 0.1816, 0.1096, 0.1227, 0.1399, 0.1082, 0.0955, 0.1168, 0.1372, 0.1615 |
| cg05677133 | float32 | 59 | 5.79 | 960 | 0.7961, 0.8585, 0.7111, 0.6127, 0.5908, 0.8144, 0.8847, 0.9179, 0.897, 0.8262 |
| cg11724562 | float32 | 55 | 5.4 | 963 | 0.9278, 0.9042, 0.9058, 0.9018, 0.8978, 0.8533, 0.9111, 0.868, 0.9218, 0.7693 |
| cg23873200 | float32 | 54 | 5.3 | 965 | 0.849, 0.8671, 0.7112, 0.6262, 0.8519, 0.8536, 0.8277, 0.8623, 0.8481, 0.9397 |
| cg10576280 | float32 | 53 | 5.2 | 965 | 0.0, 0.092, 0.9516, 0.0886, 0.1276, 0.1142, 0.0996, 0.0936, 0.0627, 0.0706 |
| cg14908122 | float32 | 52 | 5.1 | 967 | 0.9207, 0.909, 0.8692, 0.9226, 0.8839, 0.8721, 0.8921, 0.9256, 0.9267, 0.9407 |
| cg16700025 | float32 | 50 | 4.91 | 969 | 0.9253, 0.8691, 0.8732, 0.8824, 0.8744, 0.8744, 0.8832, 0.863, 0.8519, 0.8548 |
| cg24146518 | float32 | 49 | 4.81 | 970 | 0.4785, 0.1326, 0.5767, 0.4687, 0.0829, 0.0964, 0.2083, 0.612, 0.1845, 0.1522 |
| cg26870126 | float32 | 49 | 4.81 | 970 | 0.0993, 0.1762, 0.1972, 0.0788, 0.1079, 0.1152, 0.1446, 0.6715, 0.1316, 0.2279 |
| cg06716730 | float32 | 48 | 4.71 | 971 | 0.5207, 0.444, 0.1479, 0.1383, 0.1226, 0.1867, 0.1502, 0.4674, 0.5871, 0.3108 |
| cg18504511 | float32 | 48 | 4.71 | 969 | 1.0, 0.7751, 0.7786, 0.8519, 0.8913, 0.6563, 0.879, 0.6046, 0.7372, 0.6542 |
| cg16802592 | float32 | 47 | 4.61 | 972 | 0.2435, 0.2265, 0.6242, 0.222, 0.1397, 0.3731, 0.2669, 0.585, 0.1752, 0.457 |
| cg16429499 | float32 | 46 | 4.51 | 973 | 0.8086, 0.7411, 0.876, 0.9051, 0.7738, 0.8171, 0.782, 0.7494, 0.3799, 0.6671 |
| cg16541385 | float32 | 46 | 4.51 | 973 | 0.0944, 0.1313, 0.0926, 0.0993, 0.1314, 0.071, 0.095, 0.1285, 0.1199, 0.068 |
| cg05624478 | float32 | 44 | 4.32 | 975 | 0.1119, 0.1588, 0.0718, 0.1189, 0.1018, 0.1054, 0.1313, 0.1046, 0.1365, 0.196 |
| cg27165415 | float32 | 44 | 4.32 | 975 | 0.9204, 0.7679, 0.6472, 0.6672, 0.7626, 0.8512, 0.7359, 0.8206, 0.7948, 0.798 |
| cg01899540 | float32 | 43 | 4.22 | 975 | 0.8524, 0.9163, 0.8732, 0.8708, 0.8384, 0.8179, 0.8466, 0.7958, 0.8684, 0.8746 |
| cg05668342 | float32 | 43 | 4.22 | 976 | 0.618, 0.3178, 0.0937, 0.1507, 0.5752, 0.5107, 0.327, 0.3532, 0.1551, 0.6132 |
| cg10342890 | float32 | 43 | 4.22 | 976 | 0.9056, 0.6449, 0.8292, 0.86, 0.8689, 0.853, 0.8635, 0.9025, 0.8644, 0.7506 |
| cg14097171 | float32 | 43 | 4.22 | 976 | 0.055, 0.0516, 0.2364, 0.0756, 0.0553, 0.0544, 0.0676, 0.0814, 0.0448, 0.0675 |
| cg18859776 | float32 | 43 | 4.22 | 976 | 0.6668, 0.4722, 0.7215, 0.8666, 0.5639, 0.6912, 0.822, 0.6668, 0.8732, 0.6707 |
| cg20382601 | float32 | 43 | 4.22 | 964 | 1.0, 0.5077, 0.9501, 0.944, 0.4479, 0.963, 0.8851, 0.3776, 0.8241, 0.9066 |
| cg21132649 | float32 | 43 | 4.22 | 976 | 0.0794, 0.097, 0.0507, 0.0518, 0.0886, 0.0504, 0.0815, 0.0501, 0.0513, 0.208 |
| cg26043460 | float32 | 43 | 4.22 | 976 | 0.6649, 0.5803, 0.8081, 0.8406, 0.7849, 0.5837, 0.6406, 0.8547, 0.7734, 0.7834 |
| cg06960024 | float32 | 42 | 4.12 | 977 | 0.3261, 0.6455, 0.2911, 0.6377, 0.5027, 0.8737, 0.5298, 0.4224, 0.6999, 0.4439 |
| cg14546062 | float32 | 42 | 4.12 | 977 | 0.8959, 0.6624, 0.8083, 0.9164, 0.8469, 0.8395, 0.7646, 0.8536, 0.8186, 0.8865 |
| cg16122912 | float32 | 42 | 4.12 | 977 | 0.9017, 0.8716, 0.8617, 0.6964, 0.8778, 0.886, 0.8516, 0.9173, 0.8901, 0.8806 |
| cg19137818 | float32 | 42 | 4.12 | 977 | 0.1345, 0.2369, 0.1741, 0.6256, 0.1296, 0.1727, 0.1735, 0.1509, 0.1604, 0.3146 |
| cg24793052 | float32 | 42 | 4.12 | 977 | 0.1865, 0.2582, 0.0895, 0.1121, 0.1064, 0.097, 0.1764, 0.1891, 0.1018, 0.2661 |
| cg21370869 | float32 | 41 | 4.02 | 978 | 0.1071, 0.132, 0.0322, 0.1102, 0.1272, 0.0738, 0.1094, 0.1051, 0.1164, 0.1301 |
| cg22157494 | float32 | 41 | 4.02 | 978 | 0.164, 0.481, 0.1244, 0.2637, 0.1762, 0.7127, 0.2942, 0.7384, 0.6626, 0.5041 |
| cg11076994 | float32 | 40 | 3.93 | 979 | 0.1877, 0.1847, 0.0729, 0.0956, 0.1022, 0.1154, 0.0942, 0.1075, 0.1778, 0.1237 |
| cg11902934 | float32 | 38 | 3.73 | 980 | 0.8981, 0.9118, 0.8683, 0.619, 0.8716, 0.8983, 0.6176, 0.8958, 0.6973, 0.5687 |
| cg17130251 | float32 | 38 | 3.73 | 981 | 0.4705, 0.2735, 0.1031, 0.0786, 0.2998, 0.2984, 0.2403, 0.3721, 0.6026, 0.2455 |
| cg19561561 | float32 | 38 | 3.73 | 981 | 0.8151, 0.7735, 0.8772, 0.8521, 0.597, 0.8891, 0.878, 0.8569, 0.9312, 0.6557 |
| cg22274117 | float32 | 38 | 3.73 | 981 | 0.5057, 0.4508, 0.1577, 0.0958, 0.1191, 0.6966, 0.0912, 0.1006, 0.0828, 0.5364 |
| cg00030508 | float32 | 36 | 3.53 | 983 | 0.1392, 0.1425, 0.0876, 0.3564, 0.075, 0.0922, 0.1089, 0.1769, 0.1303, 0.1055 |
| cg03513964 | float32 | 36 | 3.53 | 983 | 0.4563, 0.1712, 0.0609, 0.1078, 0.0931, 0.1611, 0.1231, 0.1671, 0.1565, 0.1603 |
| cg04165933 | float32 | 36 | 3.53 | 983 | 0.6263, 0.4926, 0.9163, 0.8373, 0.8865, 0.6998, 0.8641, 0.8841, 0.8381, 0.7425 |
| cg23903723 | float32 | 36 | 3.53 | 866 | 0.0, 1.0, 0.5597, 0.0488, 0.4806, 0.1834, 0.5281, 0.6518, 0.5168, 0.3383 |
| cg25943481 | float32 | 36 | 3.53 | 983 | 0.9074, 0.6921, 0.4507, 0.2658, 0.247, 0.7124, 0.8895, 0.8902, 0.7681, 0.8785 |
| cg09860529 | float32 | 35 | 3.43 | 868 | 0.0, 0.9297, 0.918, 0.9126, 0.8442, 0.8723, 0.8798, 0.9026, 0.9123, 0.8345 |
| cg14473575 | float32 | 35 | 3.43 | 984 | 0.8595, 0.444, 0.0908, 0.1589, 0.1062, 0.7701, 0.2092, 0.2952, 0.3538, 0.5113 |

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
| cg00002660 | 1019 | 0.0776706 | 0.0286351 | 0.0217181 | 0.300555 |
| cg00002719 | 1019 | 0.0516382 | 0.131743 | 0 | 0.977044 |
| cg00002769 | 1019 | 0.744273 | 0.11692 | 0.186437 | 0.930296 |
| cg00002808 | 1019 | 0.835754 | 0.0817405 | 0.266631 | 0.95866 |
| cg00002809 | 1019 | 0.81338 | 0.0711602 | 0.343884 | 0.953297 |

(405,782 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (20 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| centre | 1 | Heidelberg Neuropathology | 174 | 17.08 |
| centre | 2 | Jena Pathology | 161 | 15.8 |
| centre | 3 | Nijmegen Pathology | 102 | 10.01 |
| centre | 4 | Kiel Pathology | 92 | 9.03 |
| centre | 5 | Heidelberg Pathology | 80 | 7.85 |
| diagnosis | 1 | Chondrosarcoma | 60 | 5.89 |
| diagnosis | 2 | Chordoma | 59 | 5.79 |
| diagnosis | 3 | Gastrointestinal stromal tumour | 48 | 4.71 |
| diagnosis | 4 | Osteosarcoma (high-grade) | 44 | 4.32 |
| diagnosis | 5 | Synovial sarcoma | 39 | 3.83 |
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
