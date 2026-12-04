---
report_format: data-foundry-report-v2
unique_name: cns_tumor_methylation_classification
container_format: 2
checksum: v2:4d68460209beb6841ae9fc12d2bff2c3e8b80393a99a9c73ac94f09abc9538f2
build: null
build_stale: false
data:
  n_rows: 2782
  n_features: 428803
  dtypes:
    category: 4
    float64: 428800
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
  reason: 'Default splits: random samples, stratified by diagnosis, as the authors''
    three-fold cross-validation stratified by methylation class (mnp_training, `R/makefolds.R`).
    One sample per patient, and the classifier types the tumours of new patients.
    The source''s Supplementary Table 2 gives each case''s centre (52 tissue sources)
    and array date (2011 to 2015), which the frame does not ship; the use case is
    a tumour from any centre, but plain folds grouped by centre lose diagnoses (10
    diagnoses come from one source only), so the split is random, forced from the
    centre grouping (group basis); held-out centre sets that keep every diagnosis
    in training are review issue 12, as the centre is readable from the profile and
    a model''s log loss rises from 0.37 to 0.80 on held-out centres, and the scores
    hold for new patients of the same centres and years. Samples hybridised on one
    array chip can fall on both sides. On a new chip or centre the scores are optimistic
    by about 10 to 15%: holding out whole chips raised the log loss from 0.73 (random
    folds) to 0.83 on the methylation classes (random forest, 6 splits each; curation
    notes). Protocol: a model scores each test sample on its own; rebalancing a test
    fold''s predicted probabilities to the training class shares uses the test block
    as a whole (log loss 0.117 to 0.108 on the methylation classes, measured by the
    task gamer), which a deployed classifier that types one sample at a time does
    not have, and a method that does this is called out (LEAK-9).'
  n_train:
    min: 1854
    max: 1855
  n_test:
    min: 927
    max: 928
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    task_stratify_high_cardinality: 'Stratified by the 74 diagnoses on purpose (Andrej,
      2026-12-03, review issue 3): every diagnosis has 8 or more samples, so each
      test fold holds 2 or more of each and the log loss is defined in every fold;
      the fixed class shares this gives the test folds are why the protocol forbids
      rebalancing a test fold''s probabilities (splits comment).'
decisions:
- 'Target: the WHO 2016 diagnosis, not the methylation class'
- Diagnoses merged or left out
- The tissue material is a feature, though tied to the diagnosis
---

# cns_tumor_methylation_classification

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `diagnosis`, scored with `log_loss` on IID splits. 2,782 rows and 428,803 features. Source: Other (2018).

Not built yet. The current definition gives checksum `v2:4d68460209beb6841ae9fc12d2bff2c3e8b80393a99a9c73ac94f09abc9538f2`.

## In brief

**Question.** Which integrated diagnosis by the WHO classification of 2016 (74 diagnoses, including 7 normal tissues) does a central nervous system tumour sample have, judged from its DNA methylation profile?

**Use case.** A neuropathology lab profiles a brain or spinal tumour, after surgery or biopsy, on one methylation array and gets the integrated WHO diagnosis, whose molecular part (IDH, 1p/19q, H3 K27M, RELA fusion, WNT or SHH activation) otherwise needs several separate tests next to the histology.

**One row.** One tumour or control-tissue sample of one patient on the Illumina 450k array: 2,782 of the 2,801 samples of the DKFZ classifier's reference cohort (Heidelberg and partner centres, profiled 2011 to 2015).

**Predicted.** The sample's pathological diagnosis (WHO 2016) from the source's case list, mostly after central review: 74 diagnoses of 8 to 391 samples, 19 of them with 10 or fewer; 7 are normal tissues (72 samples).

**Known at prediction time.** The methylation level (beta value, 0 to 1) at 428,799 CpG sites, whether the tissue was formalin-fixed and paraffin-embedded or frozen, and the patient's age and sex and the tumour's location compartment (supratentorial, posterior fossa, spinal, ...), each blank for some samples.

**What the test data stands for.** Random samples, stratified by class, so the test data stands for new patients' samples from the same centres and years; the smallest classes have 2 or 3 samples in a test fold.

**Our changes to the source.** The source predicts its methylation classes, which were partly drawn by clustering these profiles; we predict the pathological diagnosis instead, with the two clustering-defined medulloblastoma groups merged into their WHO entity and the 19 samples of diagnoses below 8 cases left out. We add the tissue material, age, sex and location compartment as inputs.

> **Use case fit: approximate (a stand-in with a known gap).** The profile is what such a lab measures, but clinicians use the array mainly to refine or correct the histology (the methylation class), not to reproduce it; the diagnoses follow WHO 2016, which WHO 2021 replaced; and the reference cohort holds selected samples of high tumour content, cleaner than routine cases.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/cns_tumor_methylation_classification.md`](../../../../curation/records/cns_tumor_methylation_classification.md)
- The original source: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90496>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/cns_tumor_methylation_classification/`. To get them:

```text
From GEO series GSE90496 (reference set of GSE109381), into the dataset's raw folder; the IDATs
(`GSE90496_RAW.tar`, 23 GB) are not needed, the beta file is their processing.

mkdir -p local-data-warehouse/cns_tumor_methylation_classification && cd local-data-warehouse/cns_tumor_methylation_classification
B=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE90nnn/GSE90496
wget $B/suppl/GSE90496_beta.txt.gz                       # 9.9 GB, md5 b96fabf5099991341823506a83fc2945
wget $B/suppl/GSE90496_methylationclassdescription.xlsx  # md5 19f821d01054c1d62aa6c19922612b9e
wget $B/matrix/GSE90496_series_matrix.txt.gz             # GEO regenerates it; md5 7fb9d7368438318547a9d8dd71bb5429 (2026-08-29)
# Supplementary Table 2 of Capper et al. (2018), the case list with the diagnoses; md5 cbc5a30c5dfb372ae373f9aac8a3fb90 (2026-12-03)
wget "https://static-content.springer.com/esm/art%3A10.1038%2Fnature26000/MediaObjects/41586_2018_BFnature26000_MOESM3_ESM.xlsx"

The first run writes `betas.float64` (9.6 GB), `betas_probes.txt` and `betas_samples.txt` next to them
(`_prepare_raw_files`, about 4 minutes).
```

On first use, `_prepare_raw_files` writes `betas.float64`, `betas_probes.txt`, `betas_samples.txt` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/cns_tumor_methylation_classification   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/cns_tumor_methylation_classification   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90496 |
| year | 2018 |
| domain | medical & healthcare |
| license | Public GEO data: NCBI places no restrictions on its use or distribution, though submitters may claim rights (GEO disclaimer); the submitters state no licence |
| data_tags | IID, Timeless, ForcedIIDFromGrouped |
| reference | capper2018dna |
| rows x columns | 2,782 x 428,804 |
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
| reason | Capper et al. (2018) assess the cross-validated classifier 'by the misclassification error, multiclass area under the curve (AUC) and the multiclass Brier score' (Methods, 'Classifier performance measures'), and the authors' code (github.com/mwsill/mnp_training, CVresults.Rmd) reports the AUC, the misclassification rate, the Brier score and the log loss side by side; none is named as the criterion. These score the methylation class; for the diagnosis, our target, the source reports only the concordance of its calls with the pathologists' diagnoses. |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `material`, `sex`, `location`, `diagnosis`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{capper2018dna,
  title={{DNA} methylation-based classification of central nervous system tumours},
  author={Capper, David and Jones, David T. W. and Sill, Martin and Hovestadt, Volker and Schrimpf, Daniel and Sturm, Dominik and Koelsche, Christian and Sahm, Felix and Chavez, Lukas and Reuss, David E. and others},
  journal={Nature},
  volume={555},
  number={7697},
  pages={469--474},
  year={2018},
  doi={10.1038/nature26000}
}
```

</details>

## Sample rows

The first 5 of 2,782 rows of the final frame (random rows: the frame is shuffled); 12 of 428,804 columns, the target first. Cells are cut at 40 characters.

| diagnosis | cg00000957 | cg00001583 | cg00002028 | cg00002719 | cg00002837 | cg00003202 | cg00003287 | cg00004121 | cg00007036 | cg00007898 | cg00008004 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Anaplastic ependymoma | 0.700238 | 0.114819 | 0.228047 | 0.0223413 | 0.52039 | 0.116129 | 0.619843 | 0.690035 | 0.923552 | 0.131916 | 0.231825 |
| Anaplastic ependymoma | 0.802817 | 0.0495407 | 0.10327 | 0.0143723 | 0.58189 | 0.0344097 | 0.37791 | 0.597271 | 0.974402 | 0.0354499 | 0.0804003 |
| Dysembryoplastic neuroepithelial tumour | 0.82009 | 0.147592 | 0.13461 | 0.0121714 | 0.520207 | 0.0736683 | 0.446711 | 0.572816 | 0.925547 | 0.041902 | 0.128154 |
| Pineal parenchymal tumour of intermedia… | 0.87885 | 0.0769951 | 0.116544 | 0.0159793 | 0.553184 | 0.0592545 | 0.814326 | 0.603492 | 0.911215 | 0.0420142 | 0.0884105 |
| Embryonal tumour with multilayered rose… | 0.780556 | 8.06068e-05 | 0.0639694 | 0.0216453 | 0.470449 | 0.0224439 | 0.214636 | 0.621828 | 0.955951 | 0.0262798 | 0.0875655 |

## Curation notes

We start with `GSE90496_beta.txt.gz` (the beta values of the 2,801 arrays as GEO processed them), the series matrix `GSE90496_series_matrix.txt.gz` (the methylation class, the material and the Sentrix id of each sample) and `GSE90496_methylationclassdescription.xlsx` (the class names) of GEO series GSE90496, the reference set of Capper et al. (2018), and the paper's Supplementary Table 2 (`41586_2018_BFnature26000_MOESM3_ESM.xlsx`, the case list), joined on the Sentrix id: every one of the 2,801 samples has its row, and its material agrees with GEO's for 2,797.

- Prediction point: a tumour sample, taken at surgery or biopsy, has been profiled on the 450k array, and the model gives its integrated WHO 2016 diagnosis from the beta values, the tissue material and the patient's age, sex and the tumour's location compartment, which the neuropathologist holds when the sample comes in; the histology and the centre's diagnosis do not enter.
- Rows: 2,782 of the 2,801 samples of the reference set (the 19 of diagnoses below 8 cases are left out, see Target), one per patient ("n=2801 patients", overall design; "2,801 biologically independent samples", Extended Data Fig. 1). No two profiles are equal, and the closest pair correlates 0.951 (centred betas of 20,000 random probes), two normal cerebellum samples, so no tumour seems profiled twice. The GEO accession is an identifier and is not shipped. The validation set (GSE109379, 1,104 samples) is left out: its classes are the classifier's own calls, not a diagnosis.
- Features: the 428,799 beta values (the methylated share at each CpG site, 0 to 1) as GEO ships them, processed per sample (minfi `preprocessIllumina`: background correction and scaling of each array's two colour channels to control probes, against the array itself or one fixed reference) and not corrected across samples. GEO's file holds exactly the paper's 428,799 probes: none is on the authors' four exclusion lists (3,965 cross-hybridising, 32,260 missing from the EPIC array, 7,998 near a SNP, 11,551 on the X or Y chromosome; mnp_training, `filter/`), and it has no SNP-genotyping or non-CpG probe. No value is missing, and no probe is constant or a copy of another. The detection p-value GEO ships next to each beta value is left out: a quality measure of the probe's signal, which the classifier does not read.
- Material: Potential leak, kept on purpose: `material` (FFPE or frozen) is a feature, tied to the diagnosis (37 of the 74 diagnoses are FFPE only, 634 samples). The lab knows it when it profiles a sample, and the authors' classifier reads it too: it removes the material's effect from the values with a linear batch correction fitted on the training samples (mnp_training, `R/batchadjust.R`). Measured on the methylation classes before the re-target (2026-12-03), it added little: alone it lowers the log loss from the class shares' 4.19 to 4.04, and a random forest on the 10,000 probes of highest variance scores 0.728 without it and 0.731 with it (6 shipped splits). The betas carry it anyway (ROC AUC 0.976 from the betas, logistic regression, 3 folds), yet models do not read it as a class cue: in the 56 classes of both materials, samples of their class's rarer material score a log loss of 0.64 against 0.65 for the others (random forest without the column, 3 splits). Frozen samples score better than FFPE ones (0.54 against 0.82), and routine cases are mostly FFPE.
- Clinical fields: `age` (years at operation), `sex` and `location` (the compartment, the first part of the case list's "Tumour Location": supratentorial 1,296, posterior fossa 828, spinal 131, mesenchyme 55, meningeal unspecified 31, peripheral nerve 12) come from Supplementary Table 2, joined on the Sentrix id; "not available" is a blank (age 298, sex 56, location 429 of the 2,782 rows). The neuropathologist holds all three when a sample comes in. Their blanks follow the source more than the diagnosis, but through the source some diagnoses: the age is blank for the 19 commercial normal-tissue samples (BioChain: 12 of the 13 normal cortex, 7 of the 8 normal cerebellum) and for 25% to 38% of glioblastoma IDH-wildtype, pineoblastoma and diffuse midline glioma (mostly from Burdenko, Moscow); the location is blank for every one of the 38 samples of the NOA trial cohort (anaplastic gliomas) and for 43% of the anaplastic oligodendrogliomas. Measured with and without the columns and with their blanks alone in the review (issue 8 and the blank issue that follows it).
- Outdated (record marker `Outdated`, SEL-18; review issue 10): the diagnoses follow WHO 2016; WHO 2021 (CNS5) replaced it, renamed several entities and defines some types by their methylation profile, so a lab today reports other names for part of these tumours. The case list cannot be mapped to WHO 2021 without a new review of each case, so the labels stay as recorded and the era is a note.
- Diagnosis families: `FAMILY` maps each shipped diagnosis to its WHO 2016 chapter (17 families: the pituitary adenomas by the WHO classification of endocrine tumours, the three tumours outside both by organ, the 7 normal tissues as one), for a family-level secondary score (review issue 2); it does not ship yet, as the frame holds a scoring column only when the metric reads it.
- Target: `diagnosis`, the case list's "Pathological Diagnosis (WHO 2016)", the integrated diagnosis of the histology and the molecular markers WHO 2016 names (IDH mutation, 1p/19q codeletion, H3 K27M, RELA fusion, WNT or SHH activation, C19MC). 2,492 of the 2,801 cases had a central neuropathology review (Heidelberg 2,022, Bonn 223, Duesseldorf 145, Muenster 102), 290 a local one and 19 none (commercial samples). Spaces are normalised (the file pads some names), and five diagnoses are written as another (`MERGED`): the provisional medulloblastoma groups 3 (77) and 4 (138) as WHO's entity "medulloblastoma, non-WNT/non-SHH", as the groups have no definition outside molecular profiling; "low tumour cell content glioblastoma, IDH wildtype with high inflammatory cell infiltration" (24) as glioblastoma, IDH-wildtype, its diagnosis, since the rest describes the sample; tanycytic ependymoma (1) as ependymoma, a variant WHO lists under it; and one fetal normal pituitary as normal pituitary anterior lobe. The 10 diagnoses that then have fewer than 8 cases (19 samples: anaplastic meningioma 5, anaplastic astrocytoma IDH-wildtype 3, paediatric diffuse astrocytoma 3, anaplastic ganglioglioma 2, six with one) are left out (`MIN_CASES`, the source's own minimum per class). 74 diagnoses remain, 7 of them normal tissues (72 samples); glioblastoma, IDH-wildtype is the largest (391).
- Label origin: the source's own target, the methylation class, is not used. The classes were drawn by unsupervised clustering of these same profiles ("All histopathological entities and variants were analysed by unsupervised clustering ... This iterative process led to the designation of 82 CNS tumour classes", Capper et al. 2018), and only 29 of the 82 tumour classes equal one WHO entity; a model would partly recover the clustering that made the labels (SEL-4). The diagnosis comes from the pathologists' review, not from the clustering: 30 of the 74 diagnoses span two or more methylation classes (glioblastoma, IDH-wildtype 15), and cases diagnosed as ganglioglioma, pilocytic astrocytoma or pleomorphic xanthoastrocytoma sit in the methylation class of reactive tissue, so the diagnosis was not rewritten to the class. The molecularly defined diagnoses (H3 K27M 78, RELA fusion 70, WNT 39, C19MC 43) match one methylation class each; the case list does not say whether their marker was tested apart from the array, but either way the label is a fact about the tumour, not a cluster.
- Small classes: 19 diagnoses have 10 or fewer samples (166 rows), the smallest 8, so a test fold holds 2 or 3 of them.
- Note: on the methylation classes, before the re-target, a logistic regression on the 2,000 probes of highest variance reached a macro ROC AUC of 1.000 and a log loss of 0.11 (LightGBM 0.48, random forest 0.80, class shares 4.19); the diagnosis is harder by construction, as 30 diagnoses span several methylation classes and histology separates some tumours the profile does not (the README's probe gives the scores on the diagnosis).
- Note (measured on the methylation classes, before the re-target): the arrays were hybridised in batches of 1 to 12 samples per chip (691 chips, the first part of the Sentrix id in the file names), and a class's samples often share one: 59% of the samples have a same-class chip-mate (34% of chip-mates share the class, 2% by chance), while a new patient's sample comes on a new chip. The batch shows weakly: same-class pairs correlate 0.697 on one chip and 0.656 across chips, and in the shipped splits a test sample with a same-class chip-mate in training scores a log loss of 0.97 against 1.00 without one (mean over 81 classes, lower in 58% of them; random forest on the 10,000 probes of highest variance, 3 splits). Holding out whole chips raises the log loss from 0.73 to 0.83 on the classes still in training (6 splits each), mostly because a class's samples leave training together, and leaves 9 to 29 test samples of an absent class in 4 of 6 splits. The split stays random, as in the authors' cross-validation; the chip is not shipped.
- Note: 35 arrays of this set are also in GSE140686, the reference of the sarcoma classifier (`sarcoma_methylation_classification`), matched by chip and position: schwannoma 10, melanoma 8, solitary fibrous tumour 7, chordoma 7, Ewing sarcoma 3. They stay here; the two tasks are distinct (CNS diagnoses against the sarcoma classes). They are 35 of the 40 arrays `sarcoma_methylation_classification` shares with the Capper series: the other 5 come from the validation set GSE109379, which this dataset leaves out. Both datasets keep their shared arrays; no array repeats within either one. The shared samples are GSM2403937, GSM2403951, GSM2403953, GSM2403955, GSM2403956, GSM2403957, GSM2403958, GSM2403960, GSM2403961, GSM2403962, GSM2404018, GSM2404240, GSM2404242, GSM2404250, GSM2404254, GSM2404430, GSM2404433, GSM2404434, GSM2404472, GSM2404538, GSM2404566, GSM2404610, GSM2404651, GSM2404732, GSM2404852, GSM2405070, GSM2405126, GSM2405127, GSM2405128, GSM2405183, GSM2405218, GSM2405304, GSM2405314, GSM2405370 and GSM2405632 (`SHARED_WITH_SARCOMA_METHYLATION`).
- Note on fit: the reference cohort holds selected samples of 70% tumour content or more, re-reviewed, in diagnoses of 8 or more cases (marked `Selection Bias`); and the slide, which the pathologist has, is not in the data. In the source's prospective series the classifier gave no class to 127 of 1,104 cases and disagreed with the pathologist for 139 (Results, "Clinical implementation"). Scores here therefore overstate the performance on routine cases. The diagnoses follow WHO 2016; WHO 2021 (CNS5) has since renamed several entities and defines some by their methylation profile.
- Note: the IDATs (`GSE90496_RAW.tar`, 23 GB) are not downloaded; the beta file is their per-sample processing, so no step over all samples has to be undone.
- Time basis: Timeless: the diagnosis of a profiled tumour or control sample does not change once it is made; the reference cohort holds banked samples of 2,801 patients. The source's Supplementary Table 2 gives each array's processing date (2011-06-10 to 2015-12-18), which the frame does not ship: it dates the profiling, not the diagnosis, so when a sample was profiled plays no role. Not tested: samples profiled on a later array.
- Group basis: ForcedIIDFromGrouped (Andrej, 2026-12-03): the classifier is an online tool that other centres send their profiles to (the source reports five external centres with reclassification rates of 6% to 25%), so the use case is a tumour from a centre the reference cohort does not hold. The source's Supplementary Table 2 gives each case's tissue source (52 centres, trials and registries; the frame does not ship it). Plain folds grouped by it lose diagnoses: 10 diagnoses (128 samples, among them four of the seven normal tissues) come from one source only, 25 take 80% or more from one, and Heidelberg alone sent 776 of the kept samples. Overlap left: every test sample's source is in training, but for the 3 sources that sent one sample. Held-out sets of centres that keep every diagnosis in training exist, and the centre is readable from the profile (review issue 12, open).

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `diagnosis`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 2,782 rows (SPLIT-33).

Default splits: random samples, stratified by diagnosis, as the authors' three-fold cross-validation stratified by methylation class (mnp_training, `R/makefolds.R`). One sample per patient, and the classifier types the tumours of new patients. The source's Supplementary Table 2 gives each case's centre (52 tissue sources) and array date (2011 to 2015), which the frame does not ship; the use case is a tumour from any centre, but plain folds grouped by centre lose diagnoses (10 diagnoses come from one source only), so the split is random, forced from the centre grouping (group basis); held-out centre sets that keep every diagnosis in training are review issue 12, as the centre is readable from the profile and a model's log loss rises from 0.37 to 0.80 on held-out centres, and the scores hold for new patients of the same centres and years. Samples hybridised on one array chip can fall on both sides. On a new chip or centre the scores are optimistic by about 10 to 15%: holding out whole chips raised the log loss from 0.73 (random folds) to 0.83 on the methylation classes (random forest, 6 splits each; curation notes). Protocol: a model scores each test sample on its own; rebalancing a test fold's predicted probabilities to the training class shares uses the test block as a whole (log loss 0.117 to 0.108 on the methylation classes, measured by the task gamer), which a deployed classifier that types one sample at a time does not have, and a method that does this is called out (LEAK-9).

10 repeat(s) x 3 fold(s) with seed 4267; train 1,854 to 1,855 rows, test 927 to 928 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1854 | 928 |
| 0 | 1 | 1855 | 927 |
| 0 | 2 | 1855 | 927 |
| 1 | 0 | 1854 | 928 |
| 1 | 1 | 1855 | 927 |
| 1 | 2 | 1855 | 927 |
| 2 | 0 | 1854 | 928 |
| 2 | 1 | 1855 | 927 |
| 2 | 2 | 1855 | 927 |
| 3 | 0 | 1854 | 928 |
| 3 | 1 | 1855 | 927 |
| 3 | 2 | 1855 | 927 |
| 4 | 0 | 1854 | 928 |
| 4 | 1 | 1855 | 927 |
| 4 | 2 | 1855 | 927 |
| 5 | 0 | 1854 | 928 |
| 5 | 1 | 1855 | 927 |
| 5 | 2 | 1855 | 927 |
| 6 | 0 | 1854 | 928 |
| 6 | 1 | 1855 | 927 |
| 6 | 2 | 1855 | 927 |
| 7 | 0 | 1854 | 928 |
| 7 | 1 | 1855 | 927 |
| 7 | 2 | 1855 | 927 |
| 8 | 0 | 1854 | 928 |
| 8 | 1 | 1855 | 927 |
| 8 | 2 | 1855 | 927 |
| 9 | 0 | 1854 | 928 |
| 9 | 1 | 1855 | 927 |
| 9 | 2 | 1855 | 927 |

</details>

## Decisions

### 1. Target: the WHO 2016 diagnosis, not the methylation class

The methylation classes were partly drawn by clustering these same profiles, so a model would recover the clustering that made the labels. The pathologists' integrated diagnosis comes from outside the profiles: most diagnoses span one methylation class, but many span several.

| methylation classes the diagnosis spans | diagnoses |
|---|---|
| 1 | 44 |
| 2 | 14 |
| 3 | 7 |
| 4 | 3 |
| 5 | 2 |
| 6 | 2 |
| 11 | 1 |
| 15 | 1 |

### 2. Diagnoses merged or left out

The provisional medulloblastoma groups 3 and 4 have no definition outside molecular profiling and become WHO's entity non-WNT/non-SHH; a sample description becomes its diagnosis; a variant and a fetal sample join their entity; diagnoses below the source's minimum of 8 cases leave.

| diagnosis as written | step | shipped as | samples |
|---|---|---|---|
| Medulloblastoma, genetically defined, group 4 | written as another diagnosis | Medulloblastoma, non-WNT/non-SHH | 138 |
| Medulloblastoma, genetically defined, group 3 | written as another diagnosis | Medulloblastoma, non-WNT/non-SHH | 77 |
| Low tumor cell content Glioblastoma, IDH wildtype with high inflammatory cell i… | written as another diagnosis | Glioblastoma, IDH-wildtype | 24 |
| Normal pituitary anterior lobe (fetal tissue, gestation week 20) | written as another diagnosis | Normal pituitary anterior lobe | 1 |
| Tanycytic ependymoma | written as another diagnosis | Ependymoma | 1 |
| Anaplastic (malignant) meningioma | left out: diagnosis below 8 cases | nan | 5 |
| Paediatric diffuse astrocytoma (unresolved status) | left out: diagnosis below 8 cases | nan | 3 |
| Anaplastic astrocytoma, IDH-wildtype | left out: diagnosis below 8 cases | nan | 3 |
| Anaplastic ganglioglioma | left out: diagnosis below 8 cases | nan | 2 |
| Gangliocytoma | left out: diagnosis below 8 cases | nan | 1 |
| Dysplastic gangliocytoma of cerebellum (Lhermitte-Duclos) | left out: diagnosis below 8 cases | nan | 1 |
| Diffuse astrocytoma, IDH-wildtype | left out: diagnosis below 8 cases | nan | 1 |
| Chordoid meningioma | left out: diagnosis below 8 cases | nan | 1 |
| Medulloblastoma, NOS | left out: diagnosis below 8 cases | nan | 1 |
| Rhabdoid meningioma | left out: diagnosis below 8 cases | nan | 1 |

### 3. The tissue material is a feature, though tied to the diagnosis

The lab knows whether the DNA came from formalin-fixed paraffin-embedded or frozen tissue, and the authors' classifier reads it to correct the values. In the reference set many diagnoses come from one material only.

| material within the diagnosis | diagnoses | samples |
|---|---|---|
| FFPE only | 37 | 634 |
| both materials | 37 | 2148 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 1,192,932,728 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 1,192,932,728 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `task_stratify_high_cardinality`: Stratified by the 74 diagnoses on purpose (Andrej, 2026-12-03, review issue 3): every diagnosis has 8 or more samples, so each test fold holds 2 or more of each and the log loss is defined in every fold; the fixed class shares this gives the test folds are why the protocol forbids rebalancing a test fold's probabilities (splits comment).

## Data checks

### Feature summary

<details>
<summary>Show the table (428,804 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| location | category | 429 | 15.42 | 6 | supratentorial, posterior fossa, spinal, mesenchyme, meningeal unspecified, per… |
| sex | category | 56 | 2.01 | 2 | male, female |
| material | category | 0 | 0 | 2 | FFPE, Frozen |
| diagnosis | category | 0 | 0 | 74 | Glioblastoma, IDH-wildtype, Medulloblastoma, non-WNT/non-SHH, Pilocytic astrocy… |
| age | float64 | 298 | 10.71 | 88 | 2.0, 1.0, 3.0, 4.0, 5.0, 0.0, 6.0, 8.0, 7.0, 11.0 |
| cg00000957 | float64 | 0 | 0 | 2782 | 0.7002, 0.8028, 0.8201, 0.8789, 0.7806, 0.8519, 0.8946, 0.5607, 0.7747, 0.9253 |
| cg00001583 | float64 | 0 | 0 | 2782 | 0.1148, 0.0495, 0.1476, 0.077, 0.0001, 0.0299, 0.0542, 0.036, 0.0335, 0.0662 |
| cg00002028 | float64 | 0 | 0 | 2782 | 0.228, 0.1033, 0.1346, 0.1165, 0.064, 0.0558, 0.0752, 0.0423, 0.0316, 0.0529 |
| cg00002719 | float64 | 0 | 0 | 2782 | 0.0223, 0.0144, 0.0122, 0.016, 0.0216, 0.0057, 0.0121, 0.0006, 0.0001, 0.0179 |
| cg00002837 | float64 | 0 | 0 | 2782 | 0.5204, 0.5819, 0.5202, 0.5532, 0.4704, 0.4185, 0.5302, 0.7806, 0.5669, 0.0648 |
| cg00003202 | float64 | 0 | 0 | 2782 | 0.1161, 0.0344, 0.0737, 0.0593, 0.0224, 0.0177, 0.0306, 0.0116, 0.0038, 0.0179 |
| cg00003287 | float64 | 0 | 0 | 2782 | 0.6198, 0.3779, 0.4467, 0.8143, 0.2146, 0.4126, 0.0808, 0.0941, 0.1184, 0.1171 |
| cg00004121 | float64 | 0 | 0 | 2782 | 0.69, 0.5973, 0.5728, 0.6035, 0.6218, 0.4905, 0.5783, 0.4521, 0.5424, 0.6038 |
| cg00007036 | float64 | 0 | 0 | 2782 | 0.9236, 0.9744, 0.9255, 0.9112, 0.956, 0.9243, 0.954, 0.9622, 0.9692, 0.9693 |
| cg00007898 | float64 | 0 | 0 | 2782 | 0.1319, 0.0354, 0.0419, 0.042, 0.0263, 0.0303, 0.0848, 0.0015, 0.0153, 0.041 |
| cg00008004 | float64 | 0 | 0 | 2782 | 0.2318, 0.0804, 0.1282, 0.0884, 0.0876, 0.0636, 0.1257, 0.0432, 0.1282, 0.0002 |
| cg00008647 | float64 | 0 | 0 | 2782 | 0.1754, 0.1249, 0.141, 0.1322, 0.0574, 0.0544, 0.1153, 0.0801, 0.0653, 0.0375 |
| cg00009292 | float64 | 0 | 0 | 2782 | 0.1036, 0.1256, 0.1669, 0.1939, 0.0823, 0.1119, 0.1349, 0.0903, 0.1084, 0.2402 |
| cg00009916 | float64 | 0 | 0 | 2782 | 0.0266, 0.0186, 0.0156, 0.01, 0.0044, 0.0075, 0.0232, 0.0146, 0.0192, 0.0152 |
| cg00011717 | float64 | 0 | 0 | 2782 | 0.7628, 0.7505, 0.816, 0.8363, 0.8566, 0.9002, 0.9313, 0.8225, 0.9143, 0.943 |
| cg00014168 | float64 | 0 | 0 | 2782 | 0.6844, 0.8661, 0.5871, 0.7614, 0.9009, 0.5086, 0.6874, 0.675, 0.7042, 0.5782 |
| cg00015930 | float64 | 0 | 0 | 2782 | 0.9358, 0.9469, 0.9273, 0.9512, 0.2125, 0.9614, 0.9758, 0.9827, 0.9883, 0.9733 |
| cg00016238 | float64 | 0 | 0 | 2782 | 0.9276, 0.9103, 0.9004, 0.9273, 0.9308, 0.889, 0.9254, 0.8503, 0.8256, 0.9349 |
| cg00017221 | float64 | 0 | 0 | 2782 | 0.6986, 0.5921, 0.0445, 0.0636, 0.0067, 0.0204, 0.028, 0.0291, 0.0293, 0.0359 |
| cg00017437 | float64 | 0 | 0 | 2782 | 0.3855, 0.0737, 0.0325, 0.0403, 0.8894, 0.0276, 0.0115, 0.1645, 0.0386, 0.2162 |
| cg00021123 | float64 | 0 | 0 | 2782 | 0.5356, 0.3939, 0.6246, 0.8765, 0.6039, 0.5424, 0.8536, 0.5047, 0.6965, 0.8642 |
| cg00021576 | float64 | 0 | 0 | 2782 | 0.0745, 0.0297, 0.0462, 0.0476, 0.046, 0.0086, 0.0452, 0.0274, 0.0272, 0.0001 |
| cg00021933 | float64 | 0 | 0 | 2782 | 0.9103, 0.9612, 0.89, 0.9059, 0.92, 0.7454, 0.9291, 0.9376, 0.8174, 0.9139 |
| cg00026222 | float64 | 0 | 0 | 2782 | 0.0814, 0.0447, 0.0797, 0.1098, 0.1446, 0.0724, 0.0941, 0.0719, 0.0592, 0.0401 |
| cg00027570 | float64 | 0 | 0 | 2782 | 0.3733, 0.5985, 0.4688, 0.5207, 0.5026, 0.7371, 0.7025, 0.7308, 0.8281, 0.5733 |
| cg00030466 | float64 | 0 | 0 | 2782 | 0.9332, 0.9809, 0.9889, 0.9714, 0.5271, 0.712, 0.9969, 0.9853, 0.9285, 0.9943 |
| cg00031063 | float64 | 0 | 0 | 2782 | 0.8399, 0.7573, 0.8268, 0.8836, 0.7344, 0.6832, 0.9059, 0.4287, 0.8982, 0.955 |
| cg00031456 | float64 | 0 | 0 | 2782 | 0.0306, 0.007, 0.0099, 0.0134, 0.0018, 0.0251, 0.0191, 0.0145, 0.026, 0.0178 |
| cg00033127 | float64 | 0 | 0 | 2782 | 0.2309, 0.0435, 0.1296, 0.0929, 0.0096, 0.0263, 0.0796, 0.0448, 0.0249, 0.0001 |
| cg00034101 | float64 | 0 | 0 | 2782 | 0.3023, 0.5443, 0.6094, 0.156, 0.229, 0.3154, 0.6346, 0.3478, 0.3251, 0.6869 |
| cg00034416 | float64 | 0 | 0 | 2782 | 0.081, 0.0422, 0.0545, 0.04, 0.0002, 0.0176, 0.0002, 0.0197, 0.0048, 0.0001 |
| cg00035237 | float64 | 0 | 0 | 2782 | 0.1335, 0.0216, 0.0619, 0.05, 0.0493, 0.0251, 0.03, 0.0193, 0.0227, 0.0212 |
| cg00035249 | float64 | 0 | 0 | 2782 | 0.0391, 0.0271, 0.0109, 0.0226, 0.027, 0.0161, 0.0385, 0.0222, 0.0135, 0.0254 |
| cg00036263 | float64 | 0 | 0 | 2782 | 0.849, 0.9038, 0.8801, 0.8736, 0.9211, 0.9314, 0.8875, 0.9454, 0.9601, 0.9578 |
| cg00038675 | float64 | 0 | 0 | 2782 | 0.5532, 0.3462, 0.5454, 0.5739, 0.2908, 0.4901, 0.8633, 0.7261, 0.6511, 0.2628 |
| cg00040367 | float64 | 0 | 0 | 2782 | 0.0518, 0.0345, 0.0207, 0.038, 0.0235, 0.0306, 0.0164, 0.0093, 0.0112, 0.0057 |
| cg00040446 | float64 | 0 | 0 | 2782 | 0.1433, 0.0868, 0.1195, 0.1243, 0.0718, 0.1489, 0.1317, 0.0859, 0.1089, 0.0717 |
| cg00042144 | float64 | 0 | 0 | 2782 | 0.0378, 0.0157, 0.0254, 0.0217, 0.02, 0.0272, 0.028, 0.0, 0.0053, 0.0062 |
| cg00042254 | float64 | 0 | 0 | 2782 | 0.7216, 0.721, 0.7522, 0.7796, 0.8132, 0.8117, 0.8739, 0.8808, 0.8937, 0.9542 |
| cg00042356 | float64 | 0 | 0 | 2782 | 0.0164, 0.0128, 0.0219, 0.0175, 0.0331, 0.0897, 0.0248, 0.0033, 0.0059, 0.0141 |
| cg00043324 | float64 | 0 | 0 | 2782 | 0.9176, 0.899, 0.9167, 0.8899, 0.8485, 0.9463, 0.9597, 0.9509, 0.9616, 0.9222 |
| cg00044463 | float64 | 0 | 0 | 2781 | 0.009, 0.0547, 0.0644, 0.0598, 0.0613, 0.0775, 0.0199, 0.0689, 0.0154, 0.022 |
| cg00044796 | float64 | 0 | 0 | 2782 | 0.0695, 0.047, 0.0625, 0.9081, 0.0131, 0.0244, 0.2669, 0.0292, 0.0271, 0.0203 |
| cg00046018 | float64 | 0 | 0 | 2782 | 0.0688, 0.0347, 0.0612, 0.0472, 0.0328, 0.0326, 0.0616, 0.0333, 0.0192, 0.0046 |
| cg00046625 | float64 | 0 | 0 | 2782 | 0.0376, 0.0157, 0.0176, 0.0253, 0.0139, 0.022, 0.0061, 0.0228, 0.0156, 0.0001 |
| cg00049400 | float64 | 0 | 0 | 2782 | 0.9661, 0.9596, 0.9816, 0.4704, 0.9605, 0.9806, 0.9731, 0.9829, 0.9669, 0.9545 |
| cg00049718 | float64 | 0 | 0 | 2782 | 0.0333, 0.0034, 0.0217, 0.0097, 0.0144, 0.0112, 0.0444, 0.0067, 0.0051, 0.0002 |
| cg00052482 | float64 | 0 | 0 | 2782 | 0.8242, 0.9717, 0.87, 0.0964, 0.6877, 0.2307, 0.8818, 0.9709, 0.8345, 0.9575 |
| cg00052626 | float64 | 0 | 0 | 2782 | 0.1596, 0.0303, 0.0397, 0.0736, 0.019, 0.0218, 0.0472, 0.0053, 0.0001, 0.0937 |
| cg00055434 | float64 | 0 | 0 | 2782 | 0.9425, 0.88, 0.9282, 0.8917, 0.4367, 0.5257, 0.9444, 0.8707, 0.7835, 0.9342 |
| cg00058299 | float64 | 0 | 0 | 2782 | 0.2079, 0.2084, 0.1542, 0.274, 0.1798, 0.1072, 0.1859, 0.1285, 0.1008, 0.1327 |
| cg00060374 | float64 | 0 | 0 | 2782 | 0.1603, 0.2843, 0.4217, 0.197, 0.9323, 0.8276, 0.6536, 0.3868, 0.4586, 0.6784 |
| cg00061769 | float64 | 0 | 0 | 2782 | 0.027, 0.0378, 0.0228, 0.0462, 0.0542, 0.0513, 0.0685, 0.0509, 0.0828, 0.0649 |
| cg00062020 | float64 | 0 | 0 | 2782 | 0.7856, 0.964, 0.9605, 0.5052, 0.7938, 0.6506, 0.7963, 0.9552, 0.9429, 0.9315 |
| cg00063077 | float64 | 0 | 0 | 2782 | 0.0522, 0.021, 0.0197, 0.0263, 0.0213, 0.0192, 0.017, 0.0039, 0.019, 0.0191 |

(428,744 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (74 rows)</summary>

| diagnosis | count | pct |
|---|---|---|
| Glioblastoma, IDH-wildtype | 391 | 14.05 |
| Medulloblastoma, non-WNT/non-SHH | 215 | 7.73 |
| Pilocytic astrocytoma | 164 | 5.9 |
| Medulloblastoma, genetically defined, SHH-activated | 136 | 4.89 |
| Ependymoma | 123 | 4.42 |
| Atypical teratoid/rhabdoid tumour | 112 | 4.03 |
| Anaplastic ependymoma | 91 | 3.27 |
| Diffuse midline glioma, H3 K27M-mutant | 78 | 2.8 |
| CNS embryonal tumour, NOS | 71 | 2.55 |
| Ependymoma, RELA fusion-positive | 70 | 2.52 |
| Meningioma | 67 | 2.41 |
| Anaplastic astrocytoma, IDH-mutant | 53 | 1.91 |
| Dysembryoplastic neuroepithelial tumour | 52 | 1.87 |
| Anaplastic oligodendroglioma, IDH-mutant and 1p/19q-codeleted | 51 | 1.83 |
| Subependymoma | 46 | 1.65 |
| Embryonal tumour with multilayered rosettes, C19MC-altered | 43 | 1.55 |
| Diffuse astrocytoma, IDH-mutant | 42 | 1.51 |
| Medulloblastoma, genetically defined, WNT-activated | 39 | 1.4 |
| Esthesioneuroblastoma/Olfactory neuroblastoma | 39 | 1.4 |
| Ganglioglioma | 35 | 1.26 |
| Pineoblastoma | 34 | 1.22 |
| Atypical choroid plexus papilloma | 31 | 1.11 |
| Papillary tumour of the pineal region | 30 | 1.08 |
| Oligodendroglioma, IDH-mutant and 1p/19q-codeleted | 30 | 1.08 |
| Glioblastoma, IDH-mutant | 28 | 1.01 |
| Choroid plexus carcinoma | 28 | 1.01 |
| Pleomorphic xanthoastrocytoma | 27 | 0.97 |
| Adamantinomatous craniopharyngioma | 25 | 0.9 |
| Haemangioblastoma | 25 | 0.9 |
| Choroid plexus papilloma | 24 | 0.86 |
| Schwannoma | 23 | 0.83 |
| Myxopapillary ependymoma | 22 | 0.79 |
| Retinoblastoma | 22 | 0.79 |
| Pituitary adenoma gonadotropin producing | 21 | 0.75 |
| Central neurocytoma | 21 | 0.75 |
| Subependymal giant cell astrocytoma | 21 | 0.75 |
| Papillary craniopharyngioma | 20 | 0.72 |
| Pituitary adenoma densely granulated GH/STH producing | 20 | 0.72 |
| Paraganglioma | 19 | 0.68 |
| Anaplastic pilocytic astrocytoma | 18 | 0.65 |
| Pituitary adenoma sparsely granulated GH/STH producing | 18 | 0.65 |
| Atypical meningioma | 18 | 0.65 |
| Pituitary adenoma ACTH producing | 18 | 0.65 |
| Solitary fibrous tumour / haemangiopericytoma | 16 | 0.58 |
| Melanocytoma | 15 | 0.54 |
| Ewing sarcoma / peripheral primitive neuroectodermal tumour | 14 | 0.5 |
| Pineal parenchymal tumour of intermediate differentiation | 13 | 0.47 |
| Diffuse large B cell lymphoma (DLBCL) | 13 | 0.47 |
| Normal cortex | 13 | 0.47 |
| Angiocentric glioma | 12 | 0.43 |
| Normal Pons | 12 | 0.43 |
| Malignant melanoma | 12 | 0.43 |
| Chordoid glioma of the third ventricle | 12 | 0.43 |
| Normal pineal gland | 12 | 0.43 |
| Pituicytoma | 11 | 0.4 |
| Anaplastic pleomorphic xanthoastrocytoma | 10 | 0.36 |
| Pituitary adenoma TSH producing | 10 | 0.36 |
| Granular cell tumour | 10 | 0.36 |
| Cerebellar liponeurocytoma | 10 | 0.36 |
| Astroblastoma | 9 | 0.32 |

(14 more rows not shown)

</details>

### Numeric features

<details>
<summary>Show the table (428,800 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| cg00000957 | 2782 | 0.832241 | 0.0775291 | 0.400002 | 0.953688 |
| cg00001583 | 2782 | 0.182162 | 0.21108 | 4.95903e-05 | 0.989459 |
| cg00002028 | 2782 | 0.084713 | 0.039233 | 0.000295561 | 0.32042 |
| cg00002719 | 2782 | 0.0174182 | 0.0551727 | 2.64242e-05 | 0.895701 |
| cg00002837 | 2782 | 0.582551 | 0.210938 | 0.0502643 | 0.950965 |
| cg00003202 | 2782 | 0.0330817 | 0.0262451 | 1.2501e-05 | 0.259903 |
| cg00003287 | 2782 | 0.405445 | 0.239563 | 0.0113427 | 0.950432 |
| cg00004121 | 2782 | 0.581327 | 0.0745796 | 0.158289 | 0.895235 |
| cg00007036 | 2782 | 0.949193 | 0.02628 | 0.373638 | 0.99835 |
| cg00007898 | 2782 | 0.0311707 | 0.0242897 | 2.50992e-05 | 0.283697 |
| cg00008004 | 2782 | 0.10668 | 0.0486526 | 0.000117539 | 0.376815 |
| cg00008647 | 2782 | 0.106693 | 0.0655628 | 0.0193785 | 0.728808 |
| cg00009292 | 2782 | 0.246675 | 0.221492 | 0.0079805 | 0.996223 |
| cg00009916 | 2782 | 0.0237386 | 0.0449582 | 1.46484e-05 | 0.919885 |
| cg00011717 | 2782 | 0.849385 | 0.0748956 | 0.393256 | 0.983206 |
| cg00014168 | 2782 | 0.616891 | 0.198085 | 8.35518e-05 | 0.957461 |
| cg00015930 | 2782 | 0.925485 | 0.130049 | 0.0480796 | 0.997589 |
| cg00016238 | 2782 | 0.883249 | 0.128905 | 0.142551 | 0.992246 |
| cg00017221 | 2782 | 0.31382 | 0.274743 | 3.75755e-05 | 0.990149 |
| cg00017437 | 2782 | 0.169529 | 0.228511 | 3.9891e-05 | 0.963237 |
| cg00021123 | 2782 | 0.650553 | 0.166145 | 0.094469 | 0.975448 |
| cg00021576 | 2782 | 0.0444701 | 0.0221371 | 9.35127e-05 | 0.305517 |
| cg00021933 | 2782 | 0.911838 | 0.0554814 | 0.244197 | 0.996992 |
| cg00026222 | 2782 | 0.13943 | 0.156399 | 0.00537603 | 0.902203 |
| cg00027570 | 2782 | 0.648122 | 0.135715 | 0.116734 | 0.924021 |
| cg00030466 | 2782 | 0.925656 | 0.164075 | 0.0161917 | 0.998628 |
| cg00031063 | 2782 | 0.820974 | 0.145861 | 0.100667 | 0.971273 |
| cg00031456 | 2782 | 0.01822 | 0.0128825 | 1.89768e-05 | 0.168868 |
| cg00033127 | 2782 | 0.0600915 | 0.0568818 | 0.000103456 | 0.898016 |
| cg00034101 | 2782 | 0.504614 | 0.198988 | 0.0544701 | 0.945563 |
| cg00034416 | 2782 | 0.0294763 | 0.0225567 | 1.9113e-05 | 0.309044 |
| cg00035237 | 2782 | 0.0464179 | 0.052724 | 5.97789e-05 | 0.716536 |
| cg00035249 | 2782 | 0.0243297 | 0.0142508 | 2.45713e-05 | 0.141927 |
| cg00036263 | 2782 | 0.909712 | 0.0583066 | 0.200004 | 0.998656 |
| cg00038675 | 2782 | 0.540779 | 0.196671 | 0.0410105 | 0.976066 |
| cg00040367 | 2782 | 0.0275862 | 0.0126208 | 2.94509e-05 | 0.360473 |
| cg00040446 | 2782 | 0.127751 | 0.0394778 | 0.000166324 | 0.329619 |
| cg00042144 | 2782 | 0.0268178 | 0.0428416 | 1.86396e-05 | 0.809019 |
| cg00042254 | 2782 | 0.795893 | 0.0758446 | 0.261843 | 0.969245 |
| cg00042356 | 2782 | 0.0160312 | 0.0107119 | 2.8802e-05 | 0.202125 |
| cg00043324 | 2782 | 0.920714 | 0.0476076 | 0.490484 | 0.995435 |
| cg00044463 | 2782 | 0.0515792 | 0.0664271 | 0.000106373 | 0.739374 |
| cg00044796 | 2782 | 0.266449 | 0.270042 | 4.52763e-05 | 0.990971 |
| cg00046018 | 2782 | 0.040534 | 0.0190004 | 3.97861e-05 | 0.214347 |
| cg00046625 | 2782 | 0.0265654 | 0.0417204 | 1.39643e-05 | 0.812 |
| cg00049400 | 2782 | 0.926613 | 0.145857 | 0.0185608 | 0.998157 |
| cg00049718 | 2782 | 0.0151337 | 0.0138657 | 2.8721e-05 | 0.176475 |
| cg00052482 | 2782 | 0.731215 | 0.29549 | 0.000216921 | 0.991565 |
| cg00052626 | 2782 | 0.0363865 | 0.0337187 | 2.97951e-05 | 0.298838 |
| cg00055434 | 2782 | 0.825677 | 0.150788 | 0.00293688 | 0.993058 |
| cg00058299 | 2782 | 0.16555 | 0.0381162 | 0.000188016 | 0.699899 |
| cg00060374 | 2782 | 0.514201 | 0.256674 | 0.0218738 | 0.994617 |
| cg00061769 | 2782 | 0.0599032 | 0.0357428 | 9.04073e-05 | 0.403443 |
| cg00062020 | 2782 | 0.820352 | 0.172778 | 0.0152542 | 0.989908 |
| cg00063077 | 2782 | 0.0207912 | 0.0183821 | 3.43403e-05 | 0.212701 |
| cg00064255 | 2782 | 0.410011 | 0.351958 | 7.33861e-05 | 0.994976 |
| cg00065215 | 2782 | 0.0655173 | 0.106662 | 4.85147e-05 | 0.912946 |
| cg00066499 | 2782 | 0.0187014 | 0.0316572 | 1.2051e-05 | 0.666276 |
| cg00066671 | 2782 | 0.0575396 | 0.0454252 | 5.69358e-05 | 0.851935 |
| cg00068377 | 2782 | 0.963129 | 0.0960587 | 0.109592 | 0.997984 |

(428,740 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (15 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| diagnosis | 1 | Glioblastoma, IDH-wildtype | 391 | 14.05 |
| diagnosis | 2 | Medulloblastoma, non-WNT/non-SHH | 215 | 7.73 |
| diagnosis | 3 | Pilocytic astrocytoma | 164 | 5.9 |
| diagnosis | 4 | Medulloblastoma, genetically defined, SHH-activated | 136 | 4.89 |
| diagnosis | 5 | Ependymoma | 123 | 4.42 |
| location | 1 | supratentorial | 1296 | 46.59 |
| location | 2 | posterior fossa | 828 | 29.76 |
| location | 3 | &lt;NA> | 429 | 15.42 |
| location | 4 | spinal | 131 | 4.71 |
| location | 5 | mesenchyme | 55 | 1.98 |
| material | 1 | FFPE | 1862 | 66.93 |
| material | 2 | Frozen | 920 | 33.07 |
| sex | 1 | male | 1461 | 52.52 |
| sex | 2 | female | 1265 | 45.47 |
| sex | 3 | &lt;NA> | 56 | 2.01 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
