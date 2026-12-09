---
report_format: data-foundry-report-v2
unique_name: cns_tumor_methylation_classification
container_format: 2
checksum: v2:c613be28f714223247d31697c806a39174d7301f2f99d8056a58c23f48d2487a
build: null
build_stale: false
data:
  n_rows: 2782
  n_features: 428803
  dtypes:
    category: 5
    float64: 428800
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
    n_groups: 52
    test_groups_per_fold:
      min: 17
      max: 18
splits:
  n_repeats: 1
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Tissue sources held out (curator decision of 2026-12-07, review issue 12,
    b): one repeat of three splits. The test side of each split is a set of tissue
    sources (the case list''s centres, trials and registries, 52 in the kept rows,
    `CENTRE_SETS`), with 885, 884 and 885 tested samples (55, 64 and 54 of the 74
    diagnoses); every other source trains (1,869, 1,798 and 1,897 samples). The sets
    were searched so that every diagnosis tested in a set keeps training samples from
    a source outside it; Heidelberg (776 samples, 685 of them tested) is in the second
    set. The 128 samples of the 10 diagnoses one source sent alone are never tested:
    while their source is held out they sit the split out, and they train in the other
    two (accepted `splits_rows_never_tested`).


    Why: the source goes with the diagnosis (the source alone predicts it at 30% accuracy
    against 14% from the shares) and shows in the profile: within one diagnosis, a
    logistic regression on 10,000 random probes tells one source''s samples from the
    others'' at a median ROC AUC of 0.90 against 0.48 with the labels permuted (0.84
    within FFPE and 0.79 within frozen samples alone). Models use it: on the same
    2,654 samples, the logistic regression scores log loss 0.81 and 77% accuracy with
    their source set held out, against 0.37 and 88% under random folds; with a source''s
    training samples removed, its test samples score 0.75 against 0.37 when as many
    samples per diagnosis leave from other sources. A plain split grouped by source
    would lose diagnoses from training (10 come from one source only) and give folds
    of very different size, as Heidelberg is one group.


    Not tested: the 10 single-source diagnoses on a new centre. One repeat of three
    fixed splits instead of SPLIT-33''s 10 x 3: the sets are fixed, so a repeat would
    copy them (accepted `splits_dimensions_off_protocol`). The array chip sits inside
    the source for most chips, so the split holds out chip-mates too. Protocol: a
    model scores each test sample on its own; rebalancing a test fold''s predicted
    probabilities to the training class shares uses the test block as a whole (log
    loss 0.117 to 0.108 on the methylation classes under random folds, measured by
    the task gamer), which a deployed classifier that types one sample at a time does
    not have, and a method that does this is called out (LEAK-9).'
  n_train:
    min: 1798
    max: 1897
  n_test:
    min: 884
    max: 885
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 'The 128 samples of the 10 diagnoses one tissue source
      sent alone train in two splits and sit out the third: with their source held
      out their diagnosis would have no training sample (Andrej, 2026-12-07, review
      issue 12).'
    splits_class_missing: Each test set is a group of sources with their case mix,
      so not every diagnosis is tested in every set; every tested diagnosis has training
      samples from sources outside the set (Andrej, 2026-12-07, review issue 12).
    splits_dimensions_off_protocol: 'One repeat of three fixed source sets instead
      of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-07,
      review issue 12).'
    groups_test_groups_few: 'A test set holds 17 or 18 of the 52 tissue sources: three
      sets are what keep every tested diagnosis in training (10 diagnoses come from
      one source), and each set still tests 884 or 885 samples (Andrej, 2026-12-07,
      review issue 12).'
    groups_largest_share_high: Heidelberg, the source's own centre, sent 776 of the
      2,782 samples (28%); it is one real centre, held out whole in the second set,
      where 685 of its samples are tested (Andrej, 2026-12-07, review issue 12).
    task_stratify_high_cardinality: The diagnosis (74 values) is the stratification
      column the metadata names; the shipped splits are the three fixed source sets
      of `_make_splits`, which do not stratify, so the warning does not describe them
      (Andrej, 2026-12-07, review issue 12).
decisions:
- 'Target: the WHO 2016 diagnosis, not the methylation class'
- Diagnoses merged or left out
- The tissue material is a feature, though tied to the diagnosis
---

# cns_tumor_methylation_classification

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `diagnosis`, scored with `log_loss` on grouped splits by `centre`. 2,782 rows and 428,803 features. Source: Other (2018).

Not built yet. The current definition gives checksum `v2:c613be28f714223247d31697c806a39174d7301f2f99d8056a58c23f48d2487a`.

## In brief

**Question.** Which integrated diagnosis by the WHO classification of 2016 (74 diagnoses, including 7 normal tissues) does a central nervous system tumour sample have, judged from its DNA methylation profile?

**Use case.** A neuropathology lab profiles a brain or spinal tumour, after surgery or biopsy, on one methylation array and gets the integrated WHO diagnosis, whose molecular part (IDH, 1p/19q, H3 K27M, RELA fusion, WNT or SHH activation) otherwise needs several separate tests next to the histology.

**One row.** One tumour or control-tissue sample of one patient on the Illumina 450k array: 2,782 of the 2,801 samples of the DKFZ classifier's reference cohort (Heidelberg and partner centres, profiled 2011 to 2015).

**Predicted.** The sample's pathological diagnosis (WHO 2016) from the source's case list, mostly after central review: 74 diagnoses of 8 to 391 samples, 19 of them with 10 or fewer; 7 are normal tissues (72 samples).

**Known at prediction time.** The methylation level (beta value, 0 to 1) at 428,799 CpG sites, whether the tissue was formalin-fixed and paraffin-embedded or frozen, and the patient's age and sex and the tumour's location compartment (supratentorial, posterior fossa, spinal, ...), each blank for some samples.

**What the test data stands for.** Whole tissue sources (the centres, trials and registries that sent the cases) are held out, in three fixed sets of sources, so the test data stands for samples from a centre the model has not seen; every tested diagnosis keeps training samples from other sources, and the 128 samples of the 10 diagnoses one source sent alone train but are never tested.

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
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | capper2018dna |
| rows x columns | 2,782 x 428,805 |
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
| reason | Capper et al. (2018) assess the cross-validated classifier 'by the misclassification error, multiclass area under the curve (AUC) and the multiclass Brier score' (Methods, 'Classifier performance measures'), and the authors' code (github.com/mwsill/mnp_training, CVresults.Rmd) reports the AUC, the misclassification rate, the Brier score and the log loss side by side; none is named as the criterion. These score the methylation class; for the diagnosis, our target, the source reports only the concordance of its calls with the pathologists' diagnoses. |

<details>
<summary>Feature types: 5 categorical, 0 string, 0 datetime</summary>

- categorical (5): `material`, `sex`, `location`, `centre`, `diagnosis`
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

The first 5 of 2,782 rows of the final frame (random rows: the frame is shuffled); 12 of 428,805 columns, the target first. Cells are cut at 40 characters.

| diagnosis | cg00000957 | cg00001583 | cg00002028 | cg00002719 | cg00002837 | cg00003202 | cg00003287 | cg00004121 | cg00007036 | cg00007898 | cg00008004 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Glioblastoma, IDH-wildtype | 0.875744 | 0.664207 | 0.134811 | 0.0338075 | 0.823489 | 0.0292873 | 0.237967 | 0.675695 | 0.938724 | 0.0860748 | 0.171473 |
| Glioblastoma, IDH-wildtype | 0.89537 | 0.0609794 | 0.0379902 | 8.42835e-05 | 0.247676 | 0.0254562 | 0.179626 | 0.598534 | 0.957784 | 0.0126147 | 0.100333 |
| Pilocytic astrocytoma | 0.900812 | 0.0307813 | 0.0293099 | 0.00227457 | 0.415026 | 0.00319985 | 0.182026 | 0.565843 | 0.968335 | 0.00672459 | 0.0578651 |
| Glioblastoma, IDH-mutant | 0.924603 | 0.0427547 | 0.0314108 | 3.80262e-05 | 0.783818 | 0.0115184 | 0.505881 | 0.570801 | 0.977361 | 0.0139085 | 0.0727373 |
| Anaplastic oligodendroglioma, IDH-mutan… | 0.883031 | 0.495574 | 0.157495 | 0.0260182 | 0.732615 | 0.0805985 | 0.603137 | 0.57659 | 0.939125 | 0.075682 | 0.241209 |

## Curation notes

We start with `GSE90496_beta.txt.gz` (the beta values of the 2,801 arrays as GEO processed them), the series matrix `GSE90496_series_matrix.txt.gz` (the methylation class, the material and the Sentrix id of each sample) and `GSE90496_methylationclassdescription.xlsx` (the class names) of GEO series GSE90496, the reference set of Capper et al. (2018), and the paper's Supplementary Table 2 (`41586_2018_BFnature26000_MOESM3_ESM.xlsx`, the case list), joined on the Sentrix id: every one of the 2,801 samples has its row, and its material agrees with GEO's for 2,797.

- Prediction point: a tumour sample, taken at surgery or biopsy, has been profiled on the 450k array, and the model gives its integrated WHO 2016 diagnosis from the beta values, the tissue material and the patient's age, sex and the tumour's location compartment, which the neuropathologist holds when the sample comes in; the histology and the centre's diagnosis do not enter.
- Rows: 2,782 of the 2,801 samples of the reference set (the 19 of diagnoses below 8 cases are left out, see Target), one per patient ("n=2801 patients", overall design; "2,801 biologically independent samples", Extended Data Fig. 1). No two profiles are equal, and the closest pair correlates 0.951 (centred betas of 20,000 random probes), two normal cerebellum samples, so no tumour seems profiled twice. The GEO accession is an identifier and is not shipped. The validation set (GSE109379, 1,104 samples) is left out: its classes are the classifier's own calls, not a diagnosis.
- Features: the 428,799 beta values (the methylated share at each CpG site, 0 to 1) as GEO ships them, processed per sample (minfi `preprocessIllumina`: background correction and scaling of each array's two colour channels to control probes, against the array itself or one fixed reference) and not corrected across samples. GEO's file holds exactly the paper's 428,799 probes: none is on the authors' four exclusion lists (3,965 cross-hybridising, 32,260 missing from the EPIC array, 7,998 near a SNP, 11,551 on the X or Y chromosome; mnp_training, `filter/`), and it has no SNP-genotyping or non-CpG probe. No value is missing, and no probe is constant or a copy of another. The detection p-value GEO ships next to each beta value is left out: a quality measure of the probe's signal, which the classifier does not read.
- Material: Potential leak, kept on purpose: `material` (FFPE or frozen) is a feature, tied to the diagnosis (37 of the 74 diagnoses are FFPE only, 634 samples). The lab knows it when it profiles a sample, and the authors' classifier reads it too: it removes the material's effect from the values with a linear batch correction fitted on the training samples (mnp_training, `R/batchadjust.R`). Measured on the methylation classes before the re-target (2026-12-03), it added little: alone it lowers the log loss from the class shares' 4.19 to 4.04, and a random forest on the 10,000 probes of highest variance scores 0.728 without it and 0.731 with it (6 shipped splits). The betas carry it anyway (ROC AUC 0.976 from the betas, logistic regression, 3 folds), yet models do not read it as a class cue: in the 56 classes of both materials, samples of their class's rarer material score a log loss of 0.64 against 0.65 for the others (random forest without the column, 3 splits). Frozen samples score better than FFPE ones (0.54 against 0.82), and routine cases are mostly FFPE.
- Clinical fields: `age` (years at operation), `sex` and `location` (the compartment, the first part of the case list's "Tumour Location": supratentorial 1,296, posterior fossa 828, spinal 131, mesenchyme 55, meningeal unspecified 31, peripheral nerve 12) come from Supplementary Table 2, joined on the Sentrix id; "not available" is a blank (age 298, sex 56, location 429 of the 2,782 rows). The neuropathologist holds all three when a sample comes in. Their blanks follow the source more than the diagnosis, but through the source some diagnoses: the age is blank for the 19 commercial normal-tissue samples (BioChain: 12 of the 13 normal cortex, 7 of the 8 normal cerebellum) and for 25% to 38% of glioblastoma IDH-wildtype, pineoblastoma and diffuse midline glioma (mostly from Burdenko, Moscow); the location is blank for every one of the 38 samples of the NOA trial cohort (anaplastic gliomas) and for 43% of the anaplastic oligodendrogliomas. Measured with and without the columns and with their blanks alone in the review (issue 8 and the blank issue that follows it).
- Centre: `centre` is the case list's `Tissue source` (spaces normalised), the centre, trial or registry that sent the case: 52 in the kept rows, Heidelberg 776 of them, 10 diagnoses (128 samples, four of the seven normal tissues among them) from one source only, 25 with 80% or more from one. It is the group column of the split (review issue 12) and never a feature: a new centre's sample carries no source the model has seen. The source shows in the profile within a diagnosis (splits comment).
- Outdated (record marker `Outdated`, SEL-18; review issue 10): the diagnoses follow WHO 2016; WHO 2021 (CNS5) replaced it, renamed several entities and defines some types by their methylation profile, so a lab today reports other names for part of these tumours. The case list cannot be mapped to WHO 2021 without a new review of each case, so the labels stay as recorded and the era is a note.
- Diagnosis families: `FAMILY` maps each shipped diagnosis to its WHO 2016 chapter (17 families: the pituitary adenomas by the WHO classification of endocrine tumours, the three tumours outside both by organ, the 7 normal tissues as one), for a family-level secondary score (review issue 2); it does not ship yet, as the frame holds a scoring column only when the metric reads it.
- Target: `diagnosis`, the case list's "Pathological Diagnosis (WHO 2016)", the integrated diagnosis of the histology and the molecular markers WHO 2016 names (IDH mutation, 1p/19q codeletion, H3 K27M, RELA fusion, WNT or SHH activation, C19MC). 2,492 of the 2,801 cases had a central neuropathology review (Heidelberg 2,022, Bonn 223, Duesseldorf 145, Muenster 102), 290 a local one and 19 none (commercial samples). Spaces are normalised (the file pads some names), and five diagnoses are written as another (`MERGED`): the provisional medulloblastoma groups 3 (77) and 4 (138) as WHO's entity "medulloblastoma, non-WNT/non-SHH", as the groups have no definition outside molecular profiling; "low tumour cell content glioblastoma, IDH wildtype with high inflammatory cell infiltration" (24) as glioblastoma, IDH-wildtype, its diagnosis, since the rest describes the sample; tanycytic ependymoma (1) as ependymoma, a variant WHO lists under it; and one fetal normal pituitary as normal pituitary anterior lobe. The 10 diagnoses that then have fewer than 8 cases (19 samples: anaplastic meningioma 5, anaplastic astrocytoma IDH-wildtype 3, paediatric diffuse astrocytoma 3, anaplastic ganglioglioma 2, six with one) are left out (`MIN_CASES`, the source's own minimum per class). 74 diagnoses remain, 7 of them normal tissues (72 samples); glioblastoma, IDH-wildtype is the largest (391).
- Label origin: the source's own target, the methylation class, is not used. The classes were drawn by unsupervised clustering of these same profiles ("All histopathological entities and variants were analysed by unsupervised clustering ... This iterative process led to the designation of 82 CNS tumour classes", Capper et al. 2018), and only 29 of the 82 tumour classes equal one WHO entity; a model would partly recover the clustering that made the labels (SEL-4). The diagnosis comes from the pathologists' review, not from the clustering: 30 of the 74 diagnoses span two or more methylation classes (glioblastoma, IDH-wildtype 15), and cases diagnosed as ganglioglioma, pilocytic astrocytoma or pleomorphic xanthoastrocytoma sit in the methylation class of reactive tissue, so the diagnosis was not rewritten to the class. The molecularly defined diagnoses (H3 K27M 78, RELA fusion 70, WNT 39, C19MC 43) match one methylation class each; the case list does not say whether their marker was tested apart from the array, but either way the label is a fact about the tumour, not a cluster.
- Small classes: 19 diagnoses have 10 or fewer samples (166 rows), the smallest 8, so a test fold holds 2 or 3 of them.
- Note: on the methylation classes, before the re-target, a logistic regression on the 2,000 probes of highest variance reached a macro ROC AUC of 1.000 and a log loss of 0.11 (LightGBM 0.48, random forest 0.80, class shares 4.19); the diagnosis is harder by construction, as 30 diagnoses span several methylation classes and histology separates some tumours the profile does not (the README's probe gives the scores on the diagnosis).
- Note (measured on the methylation classes, before the re-target): the arrays were hybridised in batches of 1 to 12 samples per chip (691 chips, the first part of the Sentrix id in the file names), and a class's samples often share one: 59% of the samples have a same-class chip-mate (34% of chip-mates share the class, 2% by chance), while a new patient's sample comes on a new chip. The batch shows weakly: same-class pairs correlate 0.697 on one chip and 0.656 across chips, and in the shipped splits a test sample with a same-class chip-mate in training scores a log loss of 0.97 against 1.00 without one (mean over 81 classes, lower in 58% of them; random forest on the 10,000 probes of highest variance, 3 splits). Holding out whole chips raises the log loss from 0.73 to 0.83 on the classes still in training (6 splits each), mostly because a class's samples leave training together, and leaves 9 to 29 test samples of an absent class in 4 of 6 splits. The shipped split holds out whole tissue sources, which hold out the chip-mates of most chips with them; the chip is not shipped.
- Note: 35 arrays of this set are also in GSE140686, the reference of the sarcoma classifier (`sarcoma_methylation_classification`), matched by chip and position: schwannoma 10, melanoma 8, solitary fibrous tumour 7, chordoma 7, Ewing sarcoma 3. They stay here; the two tasks are distinct (CNS diagnoses against the sarcoma classes). They are 35 of the 40 arrays `sarcoma_methylation_classification` shares with the Capper series: the other 5 come from the validation set GSE109379, which this dataset leaves out. Both datasets keep their shared arrays; no array repeats within either one. The shared samples are GSM2403937, GSM2403951, GSM2403953, GSM2403955, GSM2403956, GSM2403957, GSM2403958, GSM2403960, GSM2403961, GSM2403962, GSM2404018, GSM2404240, GSM2404242, GSM2404250, GSM2404254, GSM2404430, GSM2404433, GSM2404434, GSM2404472, GSM2404538, GSM2404566, GSM2404610, GSM2404651, GSM2404732, GSM2404852, GSM2405070, GSM2405126, GSM2405127, GSM2405128, GSM2405183, GSM2405218, GSM2405304, GSM2405314, GSM2405370 and GSM2405632 (`SHARED_WITH_SARCOMA_METHYLATION`).
- Note on fit: the reference cohort holds selected samples of 70% tumour content or more, re-reviewed, in diagnoses of 8 or more cases (marked `Selection Bias`); and the slide, which the pathologist has, is not in the data. In the source's prospective series the classifier gave no class to 127 of 1,104 cases and disagreed with the pathologist for 139 (Results, "Clinical implementation"). Scores here therefore overstate the performance on routine cases. The diagnoses follow WHO 2016; WHO 2021 (CNS5) has since renamed several entities and defines some by their methylation profile.
- Note: the IDATs (`GSE90496_RAW.tar`, 23 GB) are not downloaded; the beta file is their per-sample processing, so no step over all samples has to be undone.
- Time basis: UnseenGroup: the classifier is an online tool that other centres send their profiles to (the source reports five external centres with reclassification rates of 6% to 25%), so the use case is a tumour from a centre the reference cohort does not hold, and the split holds out whole tissue sources (the case list's centres, trials and registries) in three fixed sets and trains on the others. The diagnosis of a profiled sample does not change once it is made, so when it was profiled (the case list's array dates, 2011-06-10 to 2015-12-18, which the frame does not ship) plays no role. Not tested: the 10 diagnoses that one source sent alone, on a new centre, and a sample profiled on a later array.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 3 folds, 3 splits.

Tissue sources held out (curator decision of 2026-12-07, review issue 12, b): one repeat of three splits. The test side of each split is a set of tissue sources (the case list's centres, trials and registries, 52 in the kept rows, `CENTRE_SETS`), with 885, 884 and 885 tested samples (55, 64 and 54 of the 74 diagnoses); every other source trains (1,869, 1,798 and 1,897 samples). The sets were searched so that every diagnosis tested in a set keeps training samples from a source outside it; Heidelberg (776 samples, 685 of them tested) is in the second set. The 128 samples of the 10 diagnoses one source sent alone are never tested: while their source is held out they sit the split out, and they train in the other two (accepted `splits_rows_never_tested`).

Why: the source goes with the diagnosis (the source alone predicts it at 30% accuracy against 14% from the shares) and shows in the profile: within one diagnosis, a logistic regression on 10,000 random probes tells one source's samples from the others' at a median ROC AUC of 0.90 against 0.48 with the labels permuted (0.84 within FFPE and 0.79 within frozen samples alone). Models use it: on the same 2,654 samples, the logistic regression scores log loss 0.81 and 77% accuracy with their source set held out, against 0.37 and 88% under random folds; with a source's training samples removed, its test samples score 0.75 against 0.37 when as many samples per diagnosis leave from other sources. A plain split grouped by source would lose diagnoses from training (10 come from one source only) and give folds of very different size, as Heidelberg is one group.

Not tested: the 10 single-source diagnoses on a new centre. One repeat of three fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). The array chip sits inside the source for most chips, so the split holds out chip-mates too. Protocol: a model scores each test sample on its own; rebalancing a test fold's predicted probabilities to the training class shares uses the test block as a whole (log loss 0.117 to 0.108 on the methylation classes under random folds, measured by the task gamer), which a deployed classifier that types one sample at a time does not have, and a method that does this is called out (LEAK-9).

1 repeat(s) x 3 fold(s) with seed 4267; train 1,798 to 1,897 rows, test 884 to 885 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1869 | 885 |
| 0 | 1 | 1798 | 884 |
| 0 | 2 | 1897 | 885 |

## Group structure

One group is one tissue source (Supplementary Table 2's `Tissue source`, 52 in the kept rows): the centre,
trial or registry that sent the case. The classifier is an online tool used by centres whose samples it
was not built from, and the source shows in the profile within a diagnosis, so whole sources are held out
(in three fixed sets, `CENTRE_SETS`); each sample is scored, as a sample is diagnosed alone.

| field | value |
|---|---|
| group column | `centre` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 52 |
| rows per group (min / median / max) | 1 / 12.5 / 776 |
| largest group | 27.9% of the rows |
| test groups per fold | 17 to 18 |
| groups of two or more rows with a single label | 6.1% |
| nearest neighbour in the same group | 54.1% of the rows (chance: 11.9%) |
| label variance explained by the group | 0.18 (shuffled groups: 0.02) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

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

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 1,192,935,510 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 1,192,935,510 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: The 128 samples of the 10 diagnoses one tissue source sent alone train in two splits and sit out the third: with their source held out their diagnosis would have no training sample (Andrej, 2026-12-07, review issue 12).
- `splits_class_missing`: Each test set is a group of sources with their case mix, so not every diagnosis is tested in every set; every tested diagnosis has training samples from sources outside the set (Andrej, 2026-12-07, review issue 12).
- `splits_dimensions_off_protocol`: One repeat of three fixed source sets instead of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-07, review issue 12).
- `groups_test_groups_few`: A test set holds 17 or 18 of the 52 tissue sources: three sets are what keep every tested diagnosis in training (10 diagnoses come from one source), and each set still tests 884 or 885 samples (Andrej, 2026-12-07, review issue 12).
- `groups_largest_share_high`: Heidelberg, the source's own centre, sent 776 of the 2,782 samples (28%); it is one real centre, held out whole in the second set, where 685 of its samples are tested (Andrej, 2026-12-07, review issue 12).
- `task_stratify_high_cardinality`: The diagnosis (74 values) is the stratification column the metadata names; the shipped splits are the three fixed source sets of `_make_splits`, which do not stratify, so the warning does not describe them (Andrej, 2026-12-07, review issue 12).

## Data checks

### Feature summary

<details>
<summary>Show the table (428,805 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| location | category | 429 | 15.42 | 6 | supratentorial, posterior fossa, spinal, mesenchyme, meningeal unspecified, per… |
| sex | category | 56 | 2.01 | 2 | male, female |
| material | category | 0 | 0 | 2 | FFPE, Frozen |
| diagnosis | category | 0 | 0 | 74 | Glioblastoma, IDH-wildtype, Medulloblastoma, non-WNT/non-SHH, Pilocytic astrocy… |
| centre | category | 0 | 0 | 52 | University Hospital of Heidelberg, Burdenko Neurosurgery Institute, Moscow, Int… |
| age | float64 | 298 | 10.71 | 88 | 2.0, 1.0, 3.0, 4.0, 5.0, 0.0, 6.0, 8.0, 7.0, 11.0 |
| cg00000957 | float64 | 0 | 0 | 2782 | 0.8757, 0.8954, 0.9008, 0.9246, 0.883, 0.8716, 0.8654, 0.7167, 0.8308, 0.8208 |
| cg00001583 | float64 | 0 | 0 | 2782 | 0.6642, 0.061, 0.0308, 0.0428, 0.4956, 0.6396, 0.3221, 0.0331, 0.2327, 0.0295 |
| cg00002028 | float64 | 0 | 0 | 2782 | 0.1348, 0.038, 0.0293, 0.0314, 0.1575, 0.1259, 0.0791, 0.0856, 0.0957, 0.1203 |
| cg00002719 | float64 | 0 | 0 | 2782 | 0.0338, 0.0001, 0.0023, 0.0, 0.026, 0.009, 0.0096, 0.0113, 0.0145, 0.0138 |
| cg00002837 | float64 | 0 | 0 | 2782 | 0.8235, 0.2477, 0.415, 0.7838, 0.7326, 0.8006, 0.6519, 0.6188, 0.5009, 0.5838 |
| cg00003202 | float64 | 0 | 0 | 2782 | 0.0293, 0.0255, 0.0032, 0.0115, 0.0806, 0.0197, 0.0552, 0.0261, 0.0266, 0.0222 |
| cg00003287 | float64 | 0 | 0 | 2782 | 0.238, 0.1796, 0.182, 0.5059, 0.6031, 0.2044, 0.3732, 0.7296, 0.5832, 0.6237 |
| cg00004121 | float64 | 0 | 0 | 2782 | 0.6757, 0.5985, 0.5658, 0.5708, 0.5766, 0.5988, 0.6018, 0.5418, 0.6139, 0.4902 |
| cg00007036 | float64 | 0 | 0 | 2782 | 0.9387, 0.9578, 0.9683, 0.9774, 0.9391, 0.9646, 0.9341, 0.9325, 0.9372, 0.9555 |
| cg00007898 | float64 | 0 | 0 | 2782 | 0.0861, 0.0126, 0.0067, 0.0139, 0.0757, 0.0586, 0.0334, 0.0053, 0.0339, 0.0298 |
| cg00008004 | float64 | 0 | 0 | 2782 | 0.1715, 0.1003, 0.0579, 0.0727, 0.2412, 0.122, 0.092, 0.0813, 0.1198, 0.0653 |
| cg00008647 | float64 | 0 | 0 | 2782 | 0.0998, 0.0712, 0.0349, 0.0463, 0.2123, 0.0679, 0.149, 0.089, 0.0995, 0.0977 |
| cg00009292 | float64 | 0 | 0 | 2782 | 0.7214, 0.3351, 0.0914, 0.1042, 0.2618, 0.739, 0.5266, 0.0755, 0.1078, 0.17 |
| cg00009916 | float64 | 0 | 0 | 2782 | 0.0593, 0.0463, 0.0054, 0.0108, 0.0732, 0.0394, 0.0115, 0.0056, 0.0142, 0.0074 |
| cg00011717 | float64 | 0 | 0 | 2782 | 0.795, 0.9306, 0.9516, 0.9423, 0.819, 0.9163, 0.898, 0.8225, 0.7388, 0.8508 |
| cg00014168 | float64 | 0 | 0 | 2782 | 0.6058, 0.7883, 0.8109, 0.796, 0.7374, 0.6358, 0.6409, 0.326, 0.702, 0.5514 |
| cg00015930 | float64 | 0 | 0 | 2782 | 0.9426, 0.962, 0.9861, 0.9897, 0.9457, 0.9664, 0.9356, 0.7822, 0.9596, 0.9747 |
| cg00016238 | float64 | 0 | 0 | 2782 | 0.9486, 0.8996, 0.9231, 0.9336, 0.9255, 0.9108, 0.9374, 0.9451, 0.9071, 0.9238 |
| cg00017221 | float64 | 0 | 0 | 2782 | 0.2732, 0.2635, 0.0545, 0.0194, 0.3289, 0.6284, 0.159, 0.1856, 0.6286, 0.0635 |
| cg00017437 | float64 | 0 | 0 | 2782 | 0.6006, 0.0166, 0.0214, 0.0303, 0.046, 0.4747, 0.1493, 0.0445, 0.7456, 0.0498 |
| cg00021123 | float64 | 0 | 0 | 2782 | 0.5528, 0.7919, 0.6324, 0.6717, 0.7701, 0.6763, 0.7257, 0.3876, 0.5047, 0.6933 |
| cg00021576 | float64 | 0 | 0 | 2782 | 0.0467, 0.0379, 0.0173, 0.0148, 0.1012, 0.0701, 0.0455, 0.0367, 0.0357, 0.0272 |
| cg00021933 | float64 | 0 | 0 | 2782 | 0.9409, 0.9342, 0.9416, 0.946, 0.9377, 0.9284, 0.9088, 0.8876, 0.9116, 0.8379 |
| cg00026222 | float64 | 0 | 0 | 2782 | 0.0573, 0.0724, 0.0778, 0.4351, 0.5505, 0.0738, 0.0795, 0.0977, 0.0792, 0.0775 |
| cg00027570 | float64 | 0 | 0 | 2782 | 0.6808, 0.6585, 0.8671, 0.8426, 0.4482, 0.6921, 0.6258, 0.755, 0.6371, 0.742 |
| cg00030466 | float64 | 0 | 0 | 2782 | 0.9833, 0.9869, 0.9965, 0.9916, 0.9967, 0.997, 0.974, 0.808, 0.9711, 0.3902 |
| cg00031063 | float64 | 0 | 0 | 2782 | 0.9331, 0.9228, 0.9221, 0.9563, 0.8293, 0.9331, 0.8873, 0.7812, 0.8953, 0.874 |
| cg00031456 | float64 | 0 | 0 | 2782 | 0.0401, 0.013, 0.0258, 0.0096, 0.0176, 0.0119, 0.0269, 0.0121, 0.0158, 0.0256 |
| cg00033127 | float64 | 0 | 0 | 2782 | 0.0502, 0.055, 0.018, 0.0079, 0.1769, 0.0655, 0.0635, 0.0452, 0.0481, 0.0352 |
| cg00034101 | float64 | 0 | 0 | 2782 | 0.399, 0.5751, 0.5064, 0.55, 0.6257, 0.5308, 0.6216, 0.5991, 0.4777, 0.7603 |
| cg00034416 | float64 | 0 | 0 | 2782 | 0.0397, 0.0389, 0.0011, 0.0174, 0.0515, 0.0627, 0.0424, 0.0216, 0.0228, 0.0249 |
| cg00035237 | float64 | 0 | 0 | 2782 | 0.0575, 0.0362, 0.013, 0.0831, 0.1144, 0.0529, 0.0352, 0.0354, 0.0448, 0.0347 |
| cg00035249 | float64 | 0 | 0 | 2782 | 0.0315, 0.0364, 0.0139, 0.006, 0.019, 0.0181, 0.0229, 0.0501, 0.0336, 0.015 |
| cg00036263 | float64 | 0 | 0 | 2782 | 0.9014, 0.8877, 0.9745, 0.9584, 0.9001, 0.9454, 0.9314, 0.9091, 0.9144, 0.6538 |
| cg00038675 | float64 | 0 | 0 | 2782 | 0.81, 0.6071, 0.5364, 0.6547, 0.5972, 0.8728, 0.6436, 0.5725, 0.5592, 0.3465 |
| cg00040367 | float64 | 0 | 0 | 2782 | 0.0308, 0.0307, 0.0152, 0.0233, 0.0157, 0.0292, 0.0255, 0.0178, 0.0321, 0.0294 |
| cg00040446 | float64 | 0 | 0 | 2782 | 0.0989, 0.1536, 0.1139, 0.1401, 0.0505, 0.1253, 0.1553, 0.1946, 0.1104, 0.142 |
| cg00042144 | float64 | 0 | 0 | 2782 | 0.0484, 0.016, 0.0049, 0.0151, 0.0359, 0.0507, 0.0257, 0.0245, 0.0096, 0.0156 |
| cg00042254 | float64 | 0 | 0 | 2782 | 0.7985, 0.7767, 0.916, 0.8953, 0.7722, 0.8293, 0.8297, 0.833, 0.7404, 0.8284 |
| cg00042356 | float64 | 0 | 0 | 2782 | 0.0181, 0.0158, 0.0099, 0.0049, 0.0134, 0.0129, 0.015, 0.0148, 0.0319, 0.0269 |
| cg00043324 | float64 | 0 | 0 | 2782 | 0.9376, 0.9049, 0.9758, 0.9574, 0.9185, 0.9405, 0.9177, 0.9212, 0.9041, 0.8857 |
| cg00044463 | float64 | 0 | 0 | 2781 | 0.009, 0.0261, 0.1102, 0.0202, 0.1168, 0.0336, 0.0405, 0.0162, 0.0003, 0.0133 |
| cg00044796 | float64 | 0 | 0 | 2782 | 0.5546, 0.0608, 0.0272, 0.2452, 0.5986, 0.6751, 0.4291, 0.1544, 0.1172, 0.1009 |
| cg00046018 | float64 | 0 | 0 | 2782 | 0.049, 0.0258, 0.0173, 0.0193, 0.0488, 0.039, 0.059, 0.0644, 0.0382, 0.0458 |
| cg00046625 | float64 | 0 | 0 | 2782 | 0.0327, 0.023, 0.0121, 0.015, 0.0285, 0.037, 0.0234, 0.0305, 0.0259, 0.0165 |
| cg00049400 | float64 | 0 | 0 | 2782 | 0.9333, 0.8549, 0.974, 0.986, 0.9868, 0.9863, 0.967, 0.9703, 0.8572, 0.9455 |
| cg00049718 | float64 | 0 | 0 | 2782 | 0.0002, 0.0272, 0.0066, 0.0084, 0.0312, 0.0151, 0.008, 0.0097, 0.0113, 0.0137 |
| cg00052482 | float64 | 0 | 0 | 2782 | 0.8145, 0.8482, 0.9462, 0.8118, 0.9794, 0.9449, 0.8359, 0.0846, 0.9066, 0.5345 |
| cg00052626 | float64 | 0 | 0 | 2782 | 0.0979, 0.0639, 0.0101, 0.0104, 0.1007, 0.0826, 0.0101, 0.0174, 0.0213, 0.0235 |
| cg00055434 | float64 | 0 | 0 | 2782 | 0.7276, 0.622, 0.9616, 0.9627, 0.9249, 0.9388, 0.7102, 0.797, 0.4492, 0.598 |
| cg00058299 | float64 | 0 | 0 | 2782 | 0.1663, 0.1626, 0.1453, 0.1321, 0.1759, 0.1567, 0.152, 0.1773, 0.1717, 0.333 |
| cg00060374 | float64 | 0 | 0 | 2782 | 0.693, 0.6635, 0.4357, 0.7147, 0.789, 0.9166, 0.81, 0.3094, 0.15, 0.8692 |
| cg00061769 | float64 | 0 | 0 | 2782 | 0.1374, 0.0413, 0.0497, 0.0436, 0.015, 0.0481, 0.0575, 0.0608, 0.0813, 0.0818 |
| cg00062020 | float64 | 0 | 0 | 2782 | 0.9229, 0.9506, 0.9286, 0.9361, 0.8713, 0.8484, 0.8586, 0.6382, 0.8241, 0.9333 |

(428,745 more rows not shown)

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
<summary>Show the table (20 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| centre | 1 | University Hospital of Heidelberg | 776 | 27.89 |
| centre | 2 | Burdenko Neurosurgery Institute, Moscow | 378 | 13.59 |
| centre | 3 | International Cancer Genome Consortium | 224 | 8.05 |
| centre | 4 | University Hospital of Muenster | 165 | 5.93 |
| centre | 5 | HIT2000 trial / HIT2000 registry | 160 | 5.75 |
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
