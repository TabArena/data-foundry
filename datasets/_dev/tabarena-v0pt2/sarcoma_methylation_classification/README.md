---
report_format: data-foundry-report-v2
unique_name: sarcoma_methylation_classification
container_format: 2
checksum: v2:20ed391ccd02da017e07c971545b8d82166d453300990c6199c05df7dd61ecae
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
      min: 3
      max: 9
splits:
  n_repeats: 1
  n_folds: 5
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Referring centres held out (curator decisions of 2026-12-04 and 2026-12-13):
    one repeat of five splits. The test side of each split is a set of referring centres
    and studies (`Supplier`, 29 in the kept rows, `CENTRE_SETS`; INFORM, PTT2.0 and
    MNP2.0 are multi-hospital trial cohorts, the others single institutes), and every
    other centre trains. A tumour is scored only where its diagnosis keeps at least
    five training tumours in that split (`MIN_TRAIN_PER_DX`), and the sets were searched
    for the tumours a split can score under that minimum: 711 of the 1,019 are scored,
    141 to 145 per set, 24, 21, 23, 19 and 24 of the 59 diagnoses; no assignment of
    the centres can score more under that minimum, with five sets or any other number,
    as only 711 tumours have five tumours of their diagnosis from centres other than
    their own. The other 308 train in the four splits that do not hold out their centre
    and are never tested: the 156 of the 17 diagnoses one centre sent alone, and 152
    whose diagnosis keeps fewer than five training tumours while their centre is out
    (accepted `splits_rows_never_tested`). The sets shipped until 2026-12-13 asked
    for one training tumour per tested diagnosis and scored 863 tumours, 163 of them
    (79 on a single training tumour) below five; a logistic regression scored 0.649
    log loss on those 863, against 0.317 on the 711 that stay. The five splits are
    five populations rather than five draws of one: the same model scores 0.183, 0.137,
    0.074, 0.174 and 0.064 on them, the largest sender among a set''s scored tumours
    carries 57% to 83% of that set''s loss, three senders carry 58% of the whole score,
    three diagnoses 51%, and a single scored tumour 5.1%, so the spread between the
    splits is case mix and not an estimate of the error. The ranking of the model
    families is the same in all five, which is what a benchmark needs. The scoring
    rule is public, so a participant can move the probability mass off the diagnoses
    a split cannot score and renormalise: worth 0.006 log loss of the best family''s
    0.127 (SE 0.0015), about 5% of the score, and the same for every participant.
    Closing it would mean not publishing the rule, which is worse.


    Why: the centre goes with the diagnosis (Cramér''s V 0.63; the centre alone predicts
    the diagnosis at 31% accuracy against 6% from the shares) and shows in the profile:
    within one diagnosis, a multinomial logistic regression on 10,000 random probes
    (C=0.05, missing values filled with the training mean, no scaling) tells one centre''s
    tumours from the others'' at a median ROC AUC of 0.78 (46 diagnosis-centre pairs,
    21 diagnoses) against 0.46 with the centres permuted, and 0.68 within one diagnosis
    and array type (31 pairs) against 0.45. Models use it: on the 711 scored tumours
    the logistic regression scores log loss 0.307 and 94.7% accuracy with the centre
    held out, against 0.094 and 98.5% under random folds (10,000 random probes, C=0.05,
    three seeds for the random folds); the sets of 2026-12-04 gave 0.317 on the same
    rows, so the minimum of five costs the design none of the shift it measures. A
    plain grouped split by centre (`StratifiedGroupKFold`) would leave about 43 test
    tumours per fold whose diagnosis has no training tumour, or about 12 with the
    single-centre diagnoses kept in training, and folds of 29 to 481 tumours over
    three seeds, as Heidelberg Neuropathology (174) and Jena Pathology (161) are single
    groups. Every model figure in these notes is a fit on 10,000 random probes with
    the missing values filled from the training side and no scaling — a multinomial
    logistic regression at C=0.05 where the text says logistic regression, and the
    named family where it names one; that sample draws no clinical column, so `site`
    and `site_tissue` are in none of them.


    Not tested: the 17 diagnoses one centre sent alone, on a new centre, and the tumours
    of 19 more whose diagnosis keeps fewer than five training tumours while their
    centre is out; Essen Dermatology, Friedrichshafen Dermatopathology and Würzburg
    Department of Developmental Biochemistry score no tumour in any split. The control
    tissues are effectively untested: 4 of the 28 control samples are ever scored,
    all of them blood, as skeletal muscle and reactive tissue are two of the 17 diagnoses
    one centre sent alone. The never-tested tumours are the harder ones: under stratified
    random folds the 308 score 0.153 log loss against 0.074 for the 711 the sets score,
    and the hardness sits in the 152 whose diagnosis is thin (0.209) rather than in
    the 156 of the diagnoses one centre sent alone (0.099). One repeat of five fixed
    splits instead of SPLIT-33''s 10 x 3: the sets are fixed, so a repeat would copy
    them (accepted `splits_dimensions_off_protocol`). Slides and array dates mostly
    sit inside a centre: 30 of 403 slides (131 tumours) and 56 of 166 dates cross
    one. The arrays were not run at the sending centre, so holding a centre out holds
    out neither the chip nor the processing day; removing a scored tumour''s same-diagnosis
    training batch-mates and refitting costs 0.013 log loss by slide (SE 0.015) over
    the 4.1% of scored tumours that have one, and 0.009 (SE 0.009) by array date over
    the 8.9% that do, beyond removing as many training tumours of that diagnosis from
    other batches — together under 1% of the score. Neither key is shipped. For a
    few rare diagnoses every training tumour of the class sits on the scored tumour''s
    own batch, so no matched control exists for them.'
  n_train:
    min: 780
    max: 850
  n_test:
    min: 141
    max: 145
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: '308 tumours train in the four splits that do not hold
      out their centre and are never tested: the 156 of the 17 diagnoses one centre
      sent alone, and 152 whose diagnosis keeps fewer than five training tumours while
      their centre is held out, which would measure a starved training side rather
      than an unseen centre (Andrej, 2026-12-04 and 2026-12-13, review issue 9).'
    splits_class_missing: 'Each test set is a few centres with their case mix: the
      five sets score 24, 21, 23, 19 and 24 of the 59 diagnoses, each with five or
      more training tumours from other centres (Andrej, 2026-12-04 and 2026-12-13).'
    splits_dimensions_off_protocol: 'One repeat of five fixed centre sets instead
      of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-04).'
    groups_test_groups_few: Each test side holds 3 to 9 of the 29 referring centres,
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

Not built yet. The current definition gives checksum `v2:20ed391ccd02da017e07c971545b8d82166d453300990c6199c05df7dd61ecae`.

## In brief

**Question.** Which tumour type, as pathology and molecular tests diagnosed it, is a tumour sent for sarcoma typing — of bone or soft tissue, and also of skin, viscera, an intracranial site or a lymph node — judged from its DNA methylation profile and where it grew?

**Use case.** A pathologist at a centre the classifier was not built from uploads a sarcoma's methylation array at diagnosis, to confirm, refine or revise the histological diagnosis; the source runs it as a free upload service. In its validation 29 of the 59 cases where the two disagreed were revised in favour of the classifier, while 26 kept the histological diagnosis and 4 of the classifier's calls were judged misleading.

**One row.** One tumour of the source's reference set: 1,019 of its 1,077 cases, one per patient, the dated ones profiled from 2013 to 2019 on two array types and sent by 29 centres and studies; 28 rows are non-tumour controls (blood, muscle, reactive tissue).

**Predicted.** Its diagnosis, one of 59: 56 tumour types (conventional chondrosarcoma the largest with 60 cases, nine of 7) and 3 kinds of control tissue.

**Known at prediction time.** The methylation levels of 405,842 CpG sites in the tumour's DNA and the tumour's site (and its tissue: soft tissue, bone, viscera, skin, intracranial or lymph node).

**What the test data stands for.** Whole referring centres are held out, in five fixed sets, so the test data stands for an unseen centre; a tumour is scored only where its diagnosis keeps at least five training tumours once its centre is held out, which leaves 711 scored tumours of 42 diagnoses, while the other 308 only train.

**Our changes to the source.** The target is the source's diagnosis instead of its methylation class, which is a cluster of these same profiles; 58 cases whose diagnosis names no type, may follow the class, or has fewer than seven cases are dropped; the methylation class, the referring centre, the DNA material and the manifestation (blank for every control) are not inputs.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are what the classifier sees at diagnosis, but the reference cases are resolved, prototypical diagnoses chosen to define the classes, a 'no match' answer cannot be scored here, 308 of the 1,019 tumours are never tested on a new centre, and the array type follows the diagnosis (33 of 59 diagnoses on one type only).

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
We also take GEO's two series matrices (65 KB together), which carry the per-sample material the clinical
note compares with Supplementary Data 1's; the definition does not read them. We leave out the IDATs
(`GSE140686_RAW.tar`, 18 GB) and the signal-intensity matrices (10 GB).

mkdir -p local-data-warehouse/sarcoma_methylation_classification/filter
cd local-data-warehouse/sarcoma_methylation_classification
GEO=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE140nnn/GSE140686/suppl
wget $GEO/GSE140686_GPL13534_matrix_processed.txt.gz $GEO/GSE140686_GPL21145_matrix_processed.txt.gz
MATRIX=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE140nnn/GSE140686/matrix
wget $MATRIX/GSE140686-GPL13534_series_matrix.txt.gz $MATRIX/GSE140686-GPL21145_series_matrix.txt.gz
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
| Chordoma | Heidelberg Neuropathology | Bone, head and neck, skull base | Bone | 0.849895 | 0.786784 | 0.202162 | 0.568304 | 0.639405 | 0.872854 | 0.225822 | 0.395301 |
| Solitary fibrous tumour | Nijmegen Pathology | Intracranial | Intracranial | 0.0830656 | 0.836652 | 0.14042 | 0.885806 | 0.970336 | 0.402898 | 0.189642 | 0.265714 |
| Rhabdomyosarcoma (embryonal) | Jena Pathology | Soft tissue, trunk, pelvis, genital | Soft tissue | 0.619956 | 0.847415 | 0.223175 | 0.822979 | 0.63448 | 0.485644 | 0.276104 | 0.169299 |
| Melanoma | Heidelberg Neuropathology | Intracranial | Intracranial | 0.454069 | 0.880024 | 0.694709 | 0.780111 | 0.787648 | 0.745719 | 0.5594 | 0.717893 |
| Desmoplastic small round cell tumour | Kiel Pathology | Soft tissue, trunk, abdomen | Soft tissue | 0.0524654 | 0.888836 | 0.150766 | 0.722622 | 0.907711 | 0.432021 | 0.224314 | 0.122525 |

## Curation notes

We start with GEO's processed beta matrices of GSE140686 (450k and EPIC) and the paper's Supplementary Data 1 (Koelsche et al. 2021), which gives the diagnosis and the methylation class of each of the 1,077 reference cases.

- Prediction point: a bone or soft-tissue tumour has been profiled on a methylation array at diagnosis, and the model assigns its diagnosis from the profile and the site. The methylation class is not an input.
- Rows: 1,019 of the 1,077 reference cases (458 on 450k, 561 on EPIC), one per patient ("All samples of the reference and validation set are from individual/different patients", Methods); GEO's sample names are Supplementary Data 1's `ID` for all 1,077. Dropped: the 14 diagnosed "not otherwise specified", which name no type — all 14 intracranial tumours sent by neuropathology departments, 13 of them in one provisional class of the source's own, so they are also not the tumours the question describes; the 19 diagnosed with a BCOR or CIC alteration, all 19 of the two BCOR and CIC methylation classes: Supplementary Data 2 says both classes were built "based on tumours with the histological diagnosis of undifferentiated small blue round cell tumour, not otherwise specified, Ewing sarcoma and Ewing-like sarcoma" (6 of 8 and 2 of 8 for BCOR, 6 of 11 and 5 of 11 for CIC) and gives the fusion for the class rather than for the case ("most commonly", "frequently"), so for these 19 rows alone the diagnosis carries the class's wording and not the submitted diagnosis; and the 25 of the 8 diagnoses with fewer than seven cases, the source's own floor for a class. GEO's 428 validation cases are left out: their labels are institutional diagnoses and the classifier's own calls (Supplementary Data 3), on too few cases per diagnosis. Kept: the 72 tumours Supplementary Data 1 names as recurrences (66 of them scored). The specimen was taken when the disease came back, so a pathologist may have had the type on file, but no test information reaches training through them: every row is a different patient by the Methods line above, the closest pair of tumours holding a recurrence correlates 0.985 (20,000 random probes), the closest such pair across centre sets 0.978, against 0.992 to 0.996 for the control pairs, no recurrence has a partner at 0.99 or above in another centre set, and a centre is held out whole in any case; the source records no earlier diagnosis and no treatment, and the recurrences score like the primaries of their diagnosis (+0.057 log loss, SE 0.080, over the 18 diagnoses that hold both). Typing a relapse is a use the source makes of such specimens (curator's decision, 2026-12-14, with cns_tumor_methylation_classification).
- Target: the diagnosis (Supplementary Data 1's `Diagnosis`), not the methylation class. Every methylation class is a cluster of these same profiles: "methylation data were analysed by unsupervised hierarchical clustering and t-Distributed Stochastic Neighbour Embedding (t-SNE) thereby identifying groups of tumours sharing methylation patterns (methylation classes)", on "the 20,000 most variably methylated CpG sites across the dataset", and "Unsupervised clustering, respecting the minimal number of seven cases per group, led to the designation of 62 tumour methylation classes" (Methods, Results; SEL-4). The diagnosis is that of the "comprehensively pre-characterized cases", from histology and, "whenever possible", tumour-specific molecular tests. For 62 of the 65 classes it gives the diagnosis names Supplementary Data 2 lists as the class's histology, with the counts differing by one case in three of them (malignant peripheral nerve sheath tumour, solitary fibrous tumour, mesenchymal chondrosarcoma); the 8 dedifferentiated chordomas are kept, as their diagnosis follows INI-1 loss shown for every case. The name is the source's: by a median age of 7 (range 1 to 17), a recurrent SMARCB1 deletion and INI-1 loss in every case these are the WHO poorly differentiated chordoma, a paediatric SMARCB1-deficient tumour, not the adult dedifferentiated chordoma the name suggests; 7 of the 8 were submitted with that histology. Dropping the BCOR and CIC round cell sarcomas takes Ewing sarcoma's closest mimics out of the task: the round cell differential, the commonest reason the array is ordered, is not tested here, and a model trained on these rows has no class to put a CIC- or BCOR-rearranged tumour in, so it will answer Ewing confidently — the same structural limit as the "no match" answer this task cannot score. Synonyms are joined (`Embryonal rhabdomyosarcoma` and `Rhabdomyosarcoma (embryonal)`, the two spellings of mesenchymal chondrosarcoma, `Epithelioid sarcoma, classic`, atypical lipomatous tumour into well-differentiated liposarcoma, the misspelt gastrointestinal stromal tumour) and the acute accent of Ewing's is an apostrophe. Against the methylation class, the diagnosis joins the four conventional-chondrosarcoma subgroups (60), malignant peripheral nerve sheath tumour and the MPNST-like sarcomas (33), and undifferentiated pleomorphic sarcoma from two classes (14); it splits the classes that combine entities where 7 or more remain (angioleiomyoma 9, myopericytoma 7, pleomorphic dermal sarcoma 9, myxofibrosarcoma 7). 59 diagnoses (56 tumour types, 3 controls); the nine of 7 cases are 6.2% of the rows, and the 23 of 9 cases or fewer 18%. On the centre sets the 13 such diagnoses that are scored hold 31 of the 711 scored tumours (4.4%) and carry 16.3% of the best model family's log loss, 9.2% of a linear model's and 6.5% of a random forest's; the minimum of five training tumours leaves only 31 of the 183 tumours of those 23 diagnoses scored anywhere. Training without them lowers the other diagnoses' log loss (best family 0.1109 to 0.0755 over the 680 scored tumours of the larger diagnoses). They stay all the same, with the floor the source sets for a class: a rare entity is what the use case sends to such a classifier, and getting it right is part of the task (curator decision of 2026-12-13, review issue 9). The keep is a recorded exception to TP-8, and the fact it rests on is not the share, which is inside the rule's kept band, but the use case it serves: the entities that reach such a classifier are rare ones, and a benchmark that dropped them would not ask the question the clinic asks. The shares above are the shipped ones; the figures of 2026-12-13 (40.4% on 11.9%) were measured on the 863-tumour sets retired in the same decision (Andrej, 2026-12-16, review issue 13).
- Controls: the three classes of non-tumour tissue (blood 10, skeletal muscle 8, reactive tissue 10) stay, as the classifier has them for samples with too little tumour; the blood controls are EDTA blood, not tissue. The source leaves `manifestation` blank for all 28 controls, as a control is no tumour, while a sample sent for typing arrives with it entered; with the controls' six sites the blank flagged the 28 and 1 tumour, and every reactive-tissue control was a blank with site `Soft tissue, trunk, paraspinal` (10 of 10). The column is dropped (curator decision of 2026-12-07; LEAK-13): it is filled in for the tumour classes only. Dropping it alone moved a logistic regression's log loss by +0.0002 (SE 0.0001) on the methylation class, inside the noise, as the betas recognise the controls too. For the same reason `site` and `site_tissue` are set to missing for the 10 blood controls: their `Blood` level is the class and no other case has it, while 87 tumours are missing a site anyway, so the blank flags nothing (curator decision of 2026-12-13, review issue 11; `site_tissue` lowered a logistic regression's log loss by 0.0103 (SE 0.0019) with the level in, and its blank flag by +0.0005 (SE 0.0006)).
- Features: GEO's beta values, processed per sample (minfi `preprocessIllumina`); the paper's later correction for array and material over all samples (limma `removeBatchEffect`) is not in them, so no value depends on another case's (LEAK-30 does not apply). GEO holds the same 408,768 CpG probes for both arrays, none on X or Y, against the paper's 428,230; we drop the 2,926 on the paper's filter lists (1,681 near a common SNP, a germline genotype; 1,283 that do not map uniquely; 38 on both), which leaves 405,842. No probe is constant or a copy of another, no two tumours are identical, and the closest pairs (Pearson 0.994 to 0.996) are blood controls. Stored as float32 (7 significant digits; the arrays measure about 3).
- Missing and exact values (counted on the 1,077 cases): 18,544 betas in 7,255 probes are missing (at most 232 in a tumour), scattered over the probes and more numerous per tumour on EPIC, and stay missing; their pattern alone scores macro ROC AUC 0.554 on the centre sets, at the level of the array type alone (0.563), against 0.999 for 10,000 betas. Exact betas of 0 and 1 (0.47%, where background correction sets a channel to zero) are more frequent on 450k and frozen samples, and their pattern alone scores macro ROC AUC 0.718 on the centre sets (30,000 of the 130,297 probes that carry one), the stronger of the two patterns. They are GEO's own `NA`, written with the same constant detection p-value as every other value, and a probe's missing rows sit on one chip 27 times as often as chance and on one array date 14 times, against 7 for the diagnosis and 2.9 for the centre. Every case went through the same processing, so both follow the array, the material and the value, not a recording by class (LEAK-13); kept.
- Clinical columns: `site` and `site_tissue` ship as categories, known when the tumour is sent. `site` is Supplementary Data 1's site with its parts stripped of spaces and joined by ", " and four misspellings fixed (`Soft tisse`, `abomen`, `thracic wall`, `pevic girdle`), which leaves 184 places for the 197 spellings of the 1,077 cases (173 in the kept rows), 102 of the kept tumours missing: the 87 the source leaves blank, the 10 blood controls and the 5 impossible places. Set to missing: the 4 femurs and 1 thigh listed under the upper limbs (`Bone, limbs, upper limbs, femur`, `Soft tissue, limbs, upper limbs, thigh`), places that cannot be, which are not read as lower limbs either, as the sender's slip is not resolved (CLEAN-11, curator decision of 2026-12-13); and the site of the 10 blood controls, whose `Blood` is their class (see Controls). `site_tissue` is the site's first part (soft tissue 479, bone 216, visceral 131, skin 49, intracranial 45, lymph node 2), missing for 97 rows — where the source leaves the site blank and for the blood controls, while the five impossible places keep the tissue they name, which is possible. Dropped: `Manifestation` (primary, recurrence or metastasis; missing for the 28 controls and 23 tumours, see Controls), `Methylation Class Name` (the source's clusters of these profiles; the target is the diagnosis), `Batch` (the array date), `DNA` (the material is the sending cohort here: 70 of the 84 frozen cases come from one trial cohort and 12 more from a single centre, and 44 of the 84 are rhabdomyosarcomas against 6.6% of all rows, so the column would carry who sent the sample, which the split holds out; that its `EDTA blood` level is the blood control class and that it disagrees with GEO's material for 51 cases are secondary reasons; LEAK-13, Andrej, 2026-12-16, review issue 14), the tumour cell content (estimated from the profile by a model), `IDAT` and `Colour`. `Supplier` (29 centres and studies in the kept rows; 20 diagnoses take 90% or more from one) ships as `centre`, the group column of the split, never a feature.
- Potential leak, kept on purpose: the betas give the array type away (ROC AUC 1.00), and 33 of the 59 diagnoses are on one array type only (320 cases). On the five centre sets (logistic regression, 10,000 random probes, the scored tumours of the 26 two-array diagnoses), EPIC tumours put 0.121 of their probability on EPIC-only diagnoses and 450k tumours 0.069; on 450k-only diagnoses 450k tumours put 0.045 and EPIC tumours 0.048, so only the EPIC-only direction shows a gap. The within-diagnosis gap is 0.09 to 0.15 by probe draw (SE 0.03 to 0.05; 0.094, SE 0.028, on the sets of 2026-12-13). The held-out centre sets differ from their training sides in array mix (EPIC share of the held-out rows 0.33, 0.75, 0.38, 0.87 and 0.42 against 0.61, 0.51, 0.60, 0.46 and 0.58 in training), so a model leaning on the array pays for it in the score. No harmonisation within a tumour removes the route: dropping the probes with a missing value (log loss 0.475 to 0.480), ranking each tumour's betas (0.475 to 0.651, a loss rather than a gain) or taking the array as a feature (0.478) leave it as it is; the source's correction over all samples (limma `removeBatchEffect`) would make each value depend on other cases, test cases included. Both arrays ship with no extra preprocessing. The record carries `Class-dependent Recording` for it.
- Anomaly: Supplementary Data 2's group sizes differ by one case from Supplementary Data 1's counts for three classes (malignant peripheral nerve sheath tumour 27 against 26, solitary fibrous tumour 27 against 26, mesenchymal chondrosarcoma 9 against 8); the counts here are Supplementary Data 1's.
- Note: 40 arrays (35 + 5) are also in the Heidelberg CNS tumour series (cns_tumor_methylation_classification), with the same Sentrix IDs: 35 in GSE90496 (`REFERENCE_SAMPLE` 717, 721, 722, 725, 727, 729, 730, 731, 741, 744, 748, 755, 756, 759, 788, 798, 800 to 807, 811, 814, 820, 971, 973, 976, 977, 979 to 982) and 5 in GSE109379 (580, 600, 750, 939, 972): 10 schwannomas, 9 solitary fibrous tumours, 8 chordomas, 9 melanomas and 4 Ewing sarcomas, all from Heidelberg and Tübingen neuropathology. The tasks differ (PROV-7); dropping them here would cut melanoma from 12 cases to 3.
- Time basis: UnseenGroup: the use case is a tumour sent by a centre the classifier was not built from, as the source's upload service receives them, so the split holds out whole referring centres in five fixed sets and trains on the others; the diagnosis of a profiled tumour does not change once it is made, so when it was profiled (2013 to 2019, an array date the definition drops) plays no role. It cannot test the 17 diagnoses that one centre sent alone, nor the tumours whose diagnosis keeps fewer than five training tumours once their centre is held out, nor a tumour profiled on a later array.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 5 folds, 5 splits.

Referring centres held out (curator decisions of 2026-12-04 and 2026-12-13): one repeat of five splits. The test side of each split is a set of referring centres and studies (`Supplier`, 29 in the kept rows, `CENTRE_SETS`; INFORM, PTT2.0 and MNP2.0 are multi-hospital trial cohorts, the others single institutes), and every other centre trains. A tumour is scored only where its diagnosis keeps at least five training tumours in that split (`MIN_TRAIN_PER_DX`), and the sets were searched for the tumours a split can score under that minimum: 711 of the 1,019 are scored, 141 to 145 per set, 24, 21, 23, 19 and 24 of the 59 diagnoses; no assignment of the centres can score more under that minimum, with five sets or any other number, as only 711 tumours have five tumours of their diagnosis from centres other than their own. The other 308 train in the four splits that do not hold out their centre and are never tested: the 156 of the 17 diagnoses one centre sent alone, and 152 whose diagnosis keeps fewer than five training tumours while their centre is out (accepted `splits_rows_never_tested`). The sets shipped until 2026-12-13 asked for one training tumour per tested diagnosis and scored 863 tumours, 163 of them (79 on a single training tumour) below five; a logistic regression scored 0.649 log loss on those 863, against 0.317 on the 711 that stay. The five splits are five populations rather than five draws of one: the same model scores 0.183, 0.137, 0.074, 0.174 and 0.064 on them, the largest sender among a set's scored tumours carries 57% to 83% of that set's loss, three senders carry 58% of the whole score, three diagnoses 51%, and a single scored tumour 5.1%, so the spread between the splits is case mix and not an estimate of the error. The ranking of the model families is the same in all five, which is what a benchmark needs. The scoring rule is public, so a participant can move the probability mass off the diagnoses a split cannot score and renormalise: worth 0.006 log loss of the best family's 0.127 (SE 0.0015), about 5% of the score, and the same for every participant. Closing it would mean not publishing the rule, which is worse.

Why: the centre goes with the diagnosis (Cramér's V 0.63; the centre alone predicts the diagnosis at 31% accuracy against 6% from the shares) and shows in the profile: within one diagnosis, a multinomial logistic regression on 10,000 random probes (C=0.05, missing values filled with the training mean, no scaling) tells one centre's tumours from the others' at a median ROC AUC of 0.78 (46 diagnosis-centre pairs, 21 diagnoses) against 0.46 with the centres permuted, and 0.68 within one diagnosis and array type (31 pairs) against 0.45. Models use it: on the 711 scored tumours the logistic regression scores log loss 0.307 and 94.7% accuracy with the centre held out, against 0.094 and 98.5% under random folds (10,000 random probes, C=0.05, three seeds for the random folds); the sets of 2026-12-04 gave 0.317 on the same rows, so the minimum of five costs the design none of the shift it measures. A plain grouped split by centre (`StratifiedGroupKFold`) would leave about 43 test tumours per fold whose diagnosis has no training tumour, or about 12 with the single-centre diagnoses kept in training, and folds of 29 to 481 tumours over three seeds, as Heidelberg Neuropathology (174) and Jena Pathology (161) are single groups. Every model figure in these notes is a fit on 10,000 random probes with the missing values filled from the training side and no scaling — a multinomial logistic regression at C=0.05 where the text says logistic regression, and the named family where it names one; that sample draws no clinical column, so `site` and `site_tissue` are in none of them.

Not tested: the 17 diagnoses one centre sent alone, on a new centre, and the tumours of 19 more whose diagnosis keeps fewer than five training tumours while their centre is out; Essen Dermatology, Friedrichshafen Dermatopathology and Würzburg Department of Developmental Biochemistry score no tumour in any split. The control tissues are effectively untested: 4 of the 28 control samples are ever scored, all of them blood, as skeletal muscle and reactive tissue are two of the 17 diagnoses one centre sent alone. The never-tested tumours are the harder ones: under stratified random folds the 308 score 0.153 log loss against 0.074 for the 711 the sets score, and the hardness sits in the 152 whose diagnosis is thin (0.209) rather than in the 156 of the diagnoses one centre sent alone (0.099). One repeat of five fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). Slides and array dates mostly sit inside a centre: 30 of 403 slides (131 tumours) and 56 of 166 dates cross one. The arrays were not run at the sending centre, so holding a centre out holds out neither the chip nor the processing day; removing a scored tumour's same-diagnosis training batch-mates and refitting costs 0.013 log loss by slide (SE 0.015) over the 4.1% of scored tumours that have one, and 0.009 (SE 0.009) by array date over the 8.9% that do, beyond removing as many training tumours of that diagnosis from other batches — together under 1% of the score. Neither key is shipped. For a few rare diagnoses every training tumour of the class sits on the scored tumour's own batch, so no matched control exists for them.

1 repeat(s) x 5 fold(s) with seed 4267; train 780 to 850 rows, test 141 to 145 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 815 | 145 |
| 0 | 1 | 834 | 142 |
| 0 | 2 | 780 | 142 |
| 0 | 3 | 797 | 141 |
| 0 | 4 | 850 | 141 |

## Group structure

One group is one referring centre or study (Supplementary Data 1's `Supplier`, 29 in the kept rows): the
centre that sent the tumour for profiling. The classifier is used by centres whose tumours it was not built
from, and the centre shows in the profile within a diagnosis, so whole centres are held out (in five fixed
sets, `CENTRE_SETS`); each tumour is scored alone, as a sample is diagnosed alone, where its diagnosis
keeps at least five training tumours in that split (`MIN_TRAIN_PER_DX`).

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
| test groups per fold | 3 to 9 |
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

- `splits_rows_never_tested`: 308 tumours train in the four splits that do not hold out their centre and are never tested: the 156 of the 17 diagnoses one centre sent alone, and 152 whose diagnosis keeps fewer than five training tumours while their centre is held out, which would measure a starved training side rather than an unseen centre (Andrej, 2026-12-04 and 2026-12-13, review issue 9).
- `splits_class_missing`: Each test set is a few centres with their case mix: the five sets score 24, 21, 23, 19 and 24 of the 59 diagnoses, each with five or more training tumours from other centres (Andrej, 2026-12-04 and 2026-12-13).
- `splits_dimensions_off_protocol`: One repeat of five fixed centre sets instead of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-04).
- `groups_test_groups_few`: Each test side holds 3 to 9 of the 29 referring centres, as five sets are what keeps every tested diagnosis in training; the five folds average the per-centre noise (Andrej, 2026-12-09, review issue 5).

## Data checks

### Feature summary

<details>
<summary>Show the table (405,846 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| site | category | 102 | 10.01 | 173 | Bone, head and neck, skull base, Soft tissue, limbs, lower limbs, thigh, Intrac… |
| site_tissue | category | 97 | 9.52 | 6 | Soft tissue, Bone, Visceral, Skin, Intracranial, Lymph node |
| diagnosis | category | 0 | 0 | 59 | Chondrosarcoma, Chordoma, Gastrointestinal stromal tumour, Osteosarcoma (high-g… |
| centre | category | 0 | 0 | 29 | Heidelberg Neuropathology, Jena Pathology, Nijmegen Pathology, Kiel Pathology, … |
| cg01550828 | float32 | 363 | 35.62 | 656 | 0.4247, 0.1925, 0.1294, 0.711, 0.4269, 0.7521, 0.7978, 0.4529, 0.7668, 0.5772 |
| cg06180910 | float32 | 343 | 33.66 | 675 | 1.0, 0.7937, 0.9185, 0.9081, 0.8379, 0.8684, 0.7297, 0.6951, 0.8152, 0.5296 |
| cg01014399 | float32 | 335 | 32.88 | 684 | 0.6099, 0.6791, 0.665, 0.4868, 0.5724, 0.5758, 0.5783, 0.6267, 0.6313, 0.5502 |
| cg26199493 | float32 | 166 | 16.29 | 849 | 0.0, 0.1081, 0.0408, 0.0486, 0.0572, 0.0567, 0.0766, 0.0513, 0.0672, 0.0586 |
| cg14282222 | float32 | 154 | 15.11 | 865 | 0.0758, 0.068, 0.0784, 0.1204, 0.1036, 0.0874, 0.0993, 0.0912, 0.1422, 0.126 |
| cg04004561 | float32 | 145 | 14.23 | 873 | 1.0, 0.1723, 0.4041, 0.3038, 0.8216, 0.8027, 0.8878, 0.5435, 0.6892, 0.3361 |
| cg13246026 | float32 | 125 | 12.27 | 894 | 0.7696, 0.6583, 0.381, 0.4801, 0.3906, 0.4437, 0.668, 0.2415, 0.5603, 0.6602 |
| cg19611612 | float32 | 104 | 10.21 | 915 | 0.3313, 0.2531, 0.3586, 0.459, 0.396, 0.458, 0.417, 0.4773, 0.7022, 0.4099 |
| cg14481689 | float32 | 100 | 9.81 | 919 | 0.8772, 0.9495, 0.9274, 0.9256, 0.8224, 0.8717, 0.8951, 0.9236, 0.8103, 0.8904 |
| cg10681804 | float32 | 94 | 9.22 | 925 | 0.9112, 0.8676, 0.9023, 0.8832, 0.9254, 0.8842, 0.8637, 0.8914, 0.9155, 0.9282 |
| cg24778160 | float32 | 69 | 6.77 | 950 | 0.8324, 0.8932, 0.9151, 0.7735, 0.8356, 0.8302, 0.7519, 0.7792, 0.5937, 0.8237 |
| cg26275662 | float32 | 69 | 6.77 | 943 | 1.0, 0.0, 0.773, 0.5492, 0.6534, 0.606, 0.5881, 0.3858, 0.482, 0.5605 |
| cg23037871 | float32 | 64 | 6.28 | 955 | 0.805, 0.9235, 0.4357, 0.6118, 0.7626, 0.5758, 0.4849, 0.8903, 0.5161, 0.8666 |
| cg10721782 | float32 | 63 | 6.18 | 956 | 0.0857, 0.1174, 0.1003, 0.1098, 0.0882, 0.116, 0.121, 0.1168, 0.0894, 0.1277 |
| cg05677133 | float32 | 59 | 5.79 | 960 | 0.8502, 0.6342, 0.7541, 0.802, 0.3338, 0.9484, 0.9448, 0.9179, 0.7879, 0.9374 |
| cg11724562 | float32 | 55 | 5.4 | 963 | 0.9278, 0.9362, 0.9057, 0.8857, 0.9273, 0.8978, 0.9111, 0.868, 0.9315, 0.8818 |
| cg23873200 | float32 | 54 | 5.3 | 965 | 0.8188, 0.8241, 0.8878, 0.8119, 0.8623, 0.8419, 0.8114, 0.7894, 0.8297, 0.7745 |
| cg10576280 | float32 | 53 | 5.2 | 965 | 0.0, 0.1363, 0.228, 0.0507, 0.1267, 0.094, 0.1265, 0.0787, 0.0652, 0.8478 |
| cg14908122 | float32 | 52 | 5.1 | 967 | 0.9087, 0.8573, 0.9053, 0.9198, 0.9256, 0.8577, 0.9152, 0.8869, 0.9224, 0.8846 |
| cg16700025 | float32 | 50 | 4.91 | 969 | 0.8949, 0.8847, 0.8243, 0.8771, 0.908, 0.838, 0.863, 0.824, 0.8419, 0.8706 |
| cg24146518 | float32 | 49 | 4.81 | 970 | 0.0817, 0.1472, 0.5276, 0.3089, 0.1591, 0.1891, 0.3771, 0.612, 0.188, 0.1116 |
| cg26870126 | float32 | 49 | 4.81 | 970 | 0.2899, 0.1401, 0.5646, 0.2476, 0.1854, 0.1143, 0.3019, 0.6715, 0.1013, 0.1263 |
| cg06716730 | float32 | 48 | 4.71 | 971 | 0.0947, 0.23, 0.6913, 0.4009, 0.3409, 0.2144, 0.3494, 0.4674, 0.6951, 0.3718 |
| cg18504511 | float32 | 48 | 4.71 | 969 | 1.0, 0.8179, 0.7372, 0.6419, 0.7316, 0.8879, 0.8212, 0.4666, 0.8525, 0.7507 |
| cg16802592 | float32 | 47 | 4.61 | 972 | 0.1011, 0.409, 0.0918, 0.5189, 0.0902, 0.0842, 0.153, 0.585, 0.1076, 0.0967 |
| cg16429499 | float32 | 46 | 4.51 | 973 | 0.8478, 0.5498, 0.492, 0.8428, 0.7494, 0.5103, 0.8664, 0.8504, 0.6224, 0.3811 |
| cg16541385 | float32 | 46 | 4.51 | 973 | 0.0849, 0.1052, 0.1065, 0.1101, 0.1201, 0.0613, 0.1285, 0.1073, 0.0989, 0.0982 |
| cg05624478 | float32 | 44 | 4.32 | 975 | 0.0752, 0.092, 0.1223, 0.1185, 0.1563, 0.1381, 0.1046, 0.0788, 0.0908, 0.0881 |
| cg27165415 | float32 | 44 | 4.32 | 975 | 0.7922, 0.7974, 0.8234, 0.7495, 0.4586, 0.8157, 0.7, 0.8206, 0.7735, 0.6781 |
| cg01899540 | float32 | 43 | 4.22 | 975 | 0.8524, 0.9506, 0.797, 0.887, 0.8826, 0.8179, 0.8869, 0.7958, 0.8684, 0.8667 |
| cg05668342 | float32 | 43 | 4.22 | 976 | 0.5576, 0.7097, 0.347, 0.5843, 0.5896, 0.123, 0.3063, 0.3532, 0.1647, 0.195 |
| cg10342890 | float32 | 43 | 4.22 | 976 | 0.8458, 0.8781, 0.8736, 0.8673, 0.6166, 0.8569, 0.8185, 0.9025, 0.8791, 0.8454 |
| cg14097171 | float32 | 43 | 4.22 | 976 | 0.2307, 0.0667, 0.0487, 0.5326, 0.0646, 0.0747, 0.078, 0.0814, 0.0535, 0.061 |
| cg18859776 | float32 | 43 | 4.22 | 976 | 0.1385, 0.6146, 0.8183, 0.8369, 0.6668, 0.9059, 0.6631, 0.6897, 0.5948, 0.5224 |
| cg20382601 | float32 | 43 | 4.22 | 964 | 1.0, 0.9461, 0.8446, 0.944, 0.9695, 0.8769, 0.8241, 0.9888, 0.9198, 0.9252 |
| cg21132649 | float32 | 43 | 4.22 | 976 | 0.056, 0.0632, 0.0817, 0.0618, 0.0612, 0.0563, 0.0501, 0.0714, 0.0632, 0.0579 |
| cg26043460 | float32 | 43 | 4.22 | 976 | 0.5343, 0.5187, 0.3803, 0.5401, 0.8349, 0.8547, 0.4707, 0.8201, 0.8815, 0.5626 |
| cg06960024 | float32 | 42 | 4.12 | 977 | 0.5958, 0.5726, 0.3194, 0.3966, 0.0978, 0.5558, 0.4324, 0.4224, 0.1414, 0.4457 |
| cg14546062 | float32 | 42 | 4.12 | 977 | 0.8857, 0.9058, 0.8801, 0.7991, 0.3739, 0.8517, 0.8271, 0.8536, 0.8605, 0.8558 |
| cg16122912 | float32 | 42 | 4.12 | 977 | 0.8991, 0.9271, 0.865, 0.8269, 0.7455, 0.8754, 0.8332, 0.9173, 0.8827, 0.8847 |
| cg19137818 | float32 | 42 | 4.12 | 977 | 0.098, 0.1503, 0.1422, 0.2402, 0.1056, 0.1237, 0.1174, 0.1509, 0.165, 0.1499 |
| cg24793052 | float32 | 42 | 4.12 | 977 | 0.0866, 0.1415, 0.1397, 0.1488, 0.1873, 0.171, 0.135, 0.1891, 0.0853, 0.1495 |
| cg21370869 | float32 | 41 | 4.02 | 978 | 0.0831, 0.0915, 0.0964, 0.1164, 0.1009, 0.136, 0.1228, 0.1051, 0.0729, 0.091 |
| cg22157494 | float32 | 41 | 4.02 | 978 | 0.7264, 0.651, 0.4721, 0.1414, 0.2038, 0.7384, 0.1173, 0.4943, 0.2709, 0.54 |
| cg11076994 | float32 | 40 | 3.93 | 979 | 0.3547, 0.4463, 0.078, 0.1078, 0.1144, 0.6482, 0.0926, 0.1075, 0.103, 0.1149 |
| cg11902934 | float32 | 38 | 3.73 | 980 | 0.8981, 0.8253, 0.1689, 0.8736, 0.6176, 0.8983, 0.6973, 0.5687, 0.7764, 0.463 |
| cg17130251 | float32 | 38 | 3.73 | 981 | 0.6076, 0.0943, 0.3886, 0.2346, 0.1541, 0.3721, 0.0696, 0.2598, 0.1631, 0.2876 |
| cg19561561 | float32 | 38 | 3.73 | 981 | 0.929, 0.879, 0.8781, 0.7859, 0.872, 0.8569, 0.9065, 0.8899, 0.8915, 0.8198 |
| cg22274117 | float32 | 38 | 3.73 | 981 | 0.0467, 0.1411, 0.3581, 0.2763, 0.2932, 0.0615, 0.0575, 0.1006, 0.2673, 0.0792 |
| cg00030508 | float32 | 36 | 3.53 | 983 | 0.2987, 0.0613, 0.1248, 0.1705, 0.0919, 0.11, 0.0937, 0.1769, 0.0982, 0.1047 |
| cg03513964 | float32 | 36 | 3.53 | 983 | 0.061, 0.159, 0.1429, 0.2356, 0.1894, 0.0893, 0.096, 0.1671, 0.0813, 0.099 |
| cg04165933 | float32 | 36 | 3.53 | 983 | 0.9155, 0.679, 0.7595, 0.634, 0.5989, 0.3755, 0.7818, 0.8841, 0.8773, 0.8685 |
| cg23903723 | float32 | 36 | 3.53 | 866 | 0.0, 1.0, 0.2728, 0.183, 0.239, 0.1215, 0.1501, 0.9413, 0.1345, 0.172 |
| cg25943481 | float32 | 36 | 3.53 | 983 | 0.2099, 0.7303, 0.3724, 0.8904, 0.8902, 0.7548, 0.4821, 0.3638, 0.8406, 0.8128 |
| cg09860529 | float32 | 35 | 3.43 | 868 | 0.0, 0.9297, 0.8744, 0.8188, 0.8243, 0.9095, 0.9381, 0.2298, 0.8656, 0.893 |
| cg14473575 | float32 | 35 | 3.43 | 984 | 0.1824, 0.2398, 0.2113, 0.3826, 0.2519, 0.2567, 0.2952, 0.13, 0.3466, 0.3052 |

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
| site | 1 | &lt;NA> | 102 | 10.01 |
| site | 2 | Bone, head and neck, skull base | 60 | 5.89 |
| site | 3 | Soft tissue, limbs, lower limbs, thigh | 47 | 4.61 |
| site | 4 | Intracranial | 37 | 3.63 |
| site | 5 | Bone, limbs, lower limbs, femur | 35 | 3.43 |
| site_tissue | 1 | Soft tissue | 479 | 47.01 |
| site_tissue | 2 | Bone | 216 | 21.2 |
| site_tissue | 3 | Visceral | 131 | 12.86 |
| site_tissue | 4 | &lt;NA> | 97 | 9.52 |
| site_tissue | 5 | Skin | 49 | 4.81 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
