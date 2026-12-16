---
report_format: data-foundry-report-v2
unique_name: cns_tumor_methylation_classification
container_format: 2
checksum: v2:0e9b95f507842716a2f6fc2fef39460a5b85886026cf48d8718dabf69b75d4b7
build: null
build_stale: false
data:
  n_rows: 2782
  n_features: 428800
  dtypes:
    category: 3
    float64: 428799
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
      min: 7
      max: 24
splits:
  n_repeats: 1
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Tissue sources held out (curator decisions of 2026-12-07 and 2026-12-14,
    review issues 12 b and 13 c): one repeat of three splits. The test side of each
    split is a set of tissue sources (the case list''s centres, trials and registries,
    52 in the kept rows, `CENTRE_SETS`), and a sample is tested only where its diagnosis
    keeps five or more training samples once its source is held out (`MIN_TRAIN_PER_DX`):
    796, 796 and 797 tested samples (51, 52 and 54 of the 74 diagnoses, 64 over the
    three splits), against 1,832, 1,937 and 1,795 training samples. The sets were
    searched under that minimum and test the most samples any assignment can test
    under it. The other 393 samples are never tested: the 128 of the 10 diagnoses
    one source sent alone, and 265 whose diagnosis keeps fewer than five training
    samples while their source is held out; both train in the two splits that do not
    hold out their source (accepted `splits_rows_never_tested`). Heidelberg (776 samples,
    586 of them tested) is in the third set. Three sets rather than five: each split
    already scores about 796 samples, so the sets need not be multiplied to average
    the per-place noise.


    Why: the source goes with the diagnosis (the source alone predicts it at 30% accuracy
    against 14% from the shares) and shows in the profile: within one diagnosis, a
    logistic regression on 10,000 random probes tells one source''s samples from the
    others'' at a median ROC AUC of 0.90 against 0.48 with the labels permuted (0.84
    within FFPE and 0.79 within frozen samples alone). Models lose by it: the same
    model scores a log loss of 0.579 and 82.2% accuracy with the source set held out,
    against 0.389 and 87.6% under random folds on the same samples. The sets searched
    before, for one training sample per tested diagnosis, scored 0.840 over the 2,654
    samples they tested but 0.581 over these 2,389, so what they measured beyond the
    sets shipping now was the training sides the split starved, not the source. A
    plain split grouped by source would lose diagnoses from training (10 come from
    one source only) and give folds of very different size, as Heidelberg is one group.
    The three splits are three populations rather than three draws of one: the same
    model scores 0.370, 0.706 and 0.610 on them, one sender carries 73.5% of the third
    split''s scored samples and 83.5% of its loss and another 47.5% and 46.4% of the
    second''s, so the spread between the splits is case mix and not an estimate of
    the error.


    Not tested: a diagnosis whose other sources hold fewer than five samples, on a
    new centre. The control tissues are effectively untested: 3 of the 72 normal-tissue
    samples are ever scored, as most of them come from one commercial supplier whose
    19 rows — 12 of the 13 normal cortex and 7 of the 8 normal cerebellum cortex samples
    — are scored in no split. The 393 samples that are never scored are the easier
    ones, not the harder: under random folds the same model scores them 0.321 against
    0.396 for the 2,389 that are scored, so leaving them out does not flatter the
    score. The rule is public, so a participant can move the probability mass off
    the diagnoses a split cannot score and renormalise: worth 0.005 to 0.007 log loss,
    under 1% of the score, and the same for every participant. One repeat of three
    fixed splits instead of SPLIT-33''s 10 x 3: the sets are fixed, so a repeat would
    copy them (accepted `splits_dimensions_off_protocol`). 240 of the 541 chips with
    two or more samples hold samples of several sources, so holding a source out does
    not hold every chip-mate out: 62% of the tested samples have no training sample
    on their chip (68%, 60% and 59% per split), and 5 to 9% have a same-diagnosis
    chip-mate there.'
  n_train:
    min: 1795
    max: 1937
  n_test:
    min: 796
    max: 797
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 393 samples whose diagnosis would keep fewer than five
      training samples with their source held out train in the two other splits and
      sit that one out; 128 of them belong to the 10 diagnoses one source sent alone,
      which have no training sample at all then (Andrej, 2026-12-14, review issue
      13).
    splits_class_missing: Each test set is a group of sources with their case mix,
      so not every diagnosis is tested in every set; every tested diagnosis keeps
      five or more training samples from sources outside the set (Andrej, 2026-12-14,
      review issue 13).
    splits_dimensions_off_protocol: 'One repeat of three fixed source sets instead
      of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-07,
      review issue 12).'
    groups_test_groups_few: 'A test set holds 7, 20 or 25 of the 52 tissue sources
      and scores 7, 20 or 24 of them — the commercial supplier''s 19 normal-tissue
      rows are held out in one set and scored in none, which is why the report reads
      max 24: the sets were searched for the samples a split can test with five training
      samples of their diagnosis, which puts Heidelberg''s 776 samples in a set of
      7, and each set still tests 796 or 797 samples (Andrej, 2026-12-14, review issue
      13).'
    groups_largest_share_high: Heidelberg, the source's own centre, sent 776 of the
      2,782 samples (28%); it is one real centre, held out whole in the third set,
      where 586 of its samples are tested (Andrej, 2026-12-14, review issue 13).
decisions:
- 'Target: the WHO 2016 diagnosis, not the methylation class'
- Diagnoses merged or left out
- The tissue material is a feature, though tied to the diagnosis
---

# cns_tumor_methylation_classification

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `diagnosis`, scored with `log_loss` on grouped splits by `centre`. 2,782 rows and 428,800 features. Source: Other (2018).

Not built yet. The current definition gives checksum `v2:0e9b95f507842716a2f6fc2fef39460a5b85886026cf48d8718dabf69b75d4b7`.

## In brief

**Question.** Which integrated diagnosis by the WHO classification of 2016 (74 diagnoses, including 7 normal tissues) does a central nervous system tumour sample have, judged from its DNA methylation profile?

**Use case.** A neuropathology lab profiles a brain or spinal tumour, after surgery or biopsy, on one methylation array and gets a classification that settles the molecular part of the integrated WHO diagnosis (IDH, 1p/19q, H3 K27M, RELA fusion, WNT or SHH activation), which otherwise needs several separate tests next to the histology; the lab writes the integrated diagnosis with the slide beside the array.

**One row.** One tumour or control-tissue sample of one patient on the Illumina 450k array: 2,782 of the 2,801 samples of the DKFZ classifier's reference cohort (Heidelberg and partner centres, profiled 2011 to 2015).

**Predicted.** The sample's pathological diagnosis (WHO 2016) from the source's case list, mostly after central review: 74 diagnoses of 8 to 391 samples, 19 of them with 10 or fewer; 7 are normal tissues (72 samples).

**Known at prediction time.** The methylation level (beta value, 0 to 1) at 428,799 CpG sites and whether the tissue was formalin-fixed and paraffin-embedded or frozen.

**What the test data stands for.** Whole tissue sources (the centres, trials and registries that sent the cases) are held out in three fixed sets, so the test data stands for samples from a centre the model has not seen. A sample is tested only where its diagnosis keeps five or more training samples once its source is held out: 2,389 samples of 64 diagnoses, while the other 393 train but are never tested.

**Our changes to the source.** The source predicts its methylation classes, which were partly drawn by clustering these profiles; we predict the pathological diagnosis instead, with the two clustering-defined medulloblastoma groups merged into their WHO entity and the 19 samples of diagnoses below 8 cases left out. We add the tissue material as an input.

> **Use case fit: approximate (a stand-in with a known gap).** The profile is what such a lab measures, but clinicians use the array mainly to refine or correct the histology, not to reproduce it; the grade within a type is a slide fact the profile predicts only in part; the diagnoses follow WHO 2016, which WHO 2021 replaced; and the cohort holds DNA from areas selected at 70% tumour cell content or more, cleaner than routine cases.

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
| rows x columns | 2,782 x 428,802 |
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
| reason | Capper et al. (2018) assess the cross-validated classifier 'by the misclassification error, multiclass area under the curve (AUC) and the multiclass Brier score' (Methods, 'Classifier performance measures'), and the authors' code (github.com/mwsill/mnp_training, CVresults.Rmd) reports the AUC, the misclassification rate, the Brier score and the log loss side by side; none is named as the criterion. These score the methylation class; for the diagnosis, our target, the source reports only the concordance of its calls with the pathologists' diagnoses. The source's calibrated-score threshold of 0.9 decides whether a case gets a class at all, not which class, so it fixes no threshold metric. |

<details>
<summary>Feature types: 3 categorical, 0 string, 0 datetime</summary>

- categorical (3): `material`, `centre`, `diagnosis`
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

The first 5 of 2,782 rows of the final frame (random rows: the frame is shuffled); 12 of 428,802 columns, the target first. Cells are cut at 40 characters.

| diagnosis | cg00000957 | cg00001583 | cg00002028 | cg00002719 | cg00002837 | cg00003202 | cg00003287 | cg00004121 | cg00007036 | cg00007898 | cg00008004 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Glioblastoma, IDH-wildtype | 0.884401 | 0.356385 | 0.0546531 | 0.000191981 | 0.748618 | 0.0118963 | 0.160764 | 0.56938 | 0.965376 | 0.0613905 | 0.147255 |
| Glioblastoma, IDH-wildtype | 0.866136 | 0.0366949 | 0.0700197 | 0.00707518 | 0.391579 | 0.0492619 | 0.0904128 | 0.594627 | 0.947172 | 0.0298278 | 0.129916 |
| Medulloblastoma, non-WNT/non-SHH | 0.831182 | 0.00690516 | 0.0530435 | 9.19121e-05 | 0.499797 | 0.0208661 | 0.909697 | 0.628858 | 0.967848 | 0.016565 | 0.124781 |
| Ependymoma | 0.848745 | 0.0666595 | 0.142814 | 0.00198819 | 0.583486 | 0.0708788 | 0.145228 | 0.743702 | 0.950382 | 0.0601565 | 0.165769 |
| Medulloblastoma, non-WNT/non-SHH | 0.824885 | 0.0393603 | 0.0937863 | 0.000106213 | 0.873113 | 0.0441158 | 0.86078 | 0.588694 | 0.949574 | 0.0540065 | 0.114908 |

## Curation notes

We start with `GSE90496_beta.txt.gz` (the beta values of the 2,801 arrays as GEO processed them), the series matrix `GSE90496_series_matrix.txt.gz` (the methylation class, the material and the Sentrix id of each sample) and `GSE90496_methylationclassdescription.xlsx` (the class names) of GEO series GSE90496, the reference set of Capper et al. (2018), and the paper's Supplementary Table 2 (`41586_2018_BFnature26000_MOESM3_ESM.xlsx`, the case list), joined on the Sentrix id: every one of the 2,801 samples has its row, and its material agrees with GEO's for 2,797.

- Prediction point: a tumour sample, taken at surgery or biopsy, has been profiled on the 450k array, and the model gives its integrated WHO 2016 diagnosis from the beta values and the tissue material, which the lab holds when the sample comes in; the histology, the centre's diagnosis and the case list's age, sex and location (see Clinical fields) do not enter.
- Rows: 2,782 of the 2,801 samples of the reference set (the 19 of diagnoses below 8 cases are left out, see Target), one per patient ("n=2801 patients", overall design; "2,801 biologically independent samples", Extended Data Fig. 1). No two profiles are equal, and the closest pair correlates 0.951 (centred betas of 20,000 random probes), two normal cerebellum samples, so no tumour seems profiled twice. The GEO accession is an identifier and is not shipped. The validation set (GSE109379, 1,104 samples) is left out: its classes are the classifier's own calls, not a diagnosis.
- Features: the 428,799 beta values (the methylated share at each CpG site, 0 to 1) as GEO ships them, processed per sample (minfi `preprocessIllumina`: background correction and scaling of each array's two colour channels to control probes, against the array itself or one fixed reference) and not corrected across samples. GEO's file holds exactly the paper's 428,799 probes: none is on the authors' four exclusion lists (3,965 cross-hybridising, 32,260 missing from the EPIC array, 7,998 near a SNP, 11,551 on the X or Y chromosome; mnp_training, `filter/`), and it has no SNP-genotyping or non-CpG probe. No value is missing, and no probe is constant or a copy of another. The detection p-value GEO ships next to each beta value is left out: a quality measure of the probe's signal, which the classifier does not read.
- Class-dependent recording (record marker `Class-dependent Recording`): `material` (FFPE or frozen) is a feature, tied to the diagnosis (37 of the 74 diagnoses are FFPE only, 634 samples). The lab knows it when it profiles a sample, and the authors' classifier reads it too: it removes the material's effect from the values with a linear batch correction fitted on the training samples (mnp_training, `R/batchadjust.R`). Measured on the methylation classes before the re-target (2026-12-03), it added little: alone it lowers the log loss from the class shares' 4.19 to 4.04, and a random forest on the 10,000 probes of highest variance scores 0.728 without it and 0.731 with it (6 shipped splits). Measured again on the diagnosis (2026-12-12), it pays only where the training side is starved: on the samples whose diagnosis keeps five or more training samples it lowers a logistic regression's log loss by 0.0011 (SE 0.0003), the same small gain under random folds, while the 0.0053 (SE 0.0005) it gained over all samples of the sets searched for one training sample came 82% from the 342 samples tested on 1 to 4 training samples, which the minimum of five leaves out. The column has no blanks, and the case list's `Material type` disagrees with GEO's characteristic in 4 of the 2,782 rows (3 frozen in GEO and FFPE in the list, 1 the reverse); the frame keeps GEO's value, the series' own field. The betas carry it anyway (ROC AUC 0.976 from the betas, logistic regression, 3 folds), yet models do not read it as a class cue: in the 56 classes of both materials, samples of their class's rarer material score a log loss of 0.64 against 0.65 for the others (random forest without the column, 3 splits). Frozen samples score better than FFPE ones (0.54 against 0.82), and routine cases are mostly FFPE. 35 of the 52 sources sent one material only, but the 17 that sent both hold 1,933 of the 2,782 rows, so the column is no coarsening of the group key.
- Clinical fields, left out (review issue 11, e, reversing issue 8, b): Supplementary Table 2 gives the patient's age, sex and the tumour's location for most cases, which the neuropathologist holds, but their blanks follow the source and through it some diagnoses (age 298, sex 56, location 429 of the 2,782 rows blank; the age blank for the 19 commercial normal-tissue samples, the location for all 38 samples of the NOA trial cohort). On the source sets searched under the minimum of five training samples the three columns add nothing: their values lower a logistic regression's log loss by 0.0008 (SE 0.0007), and shipping their blanks instead of imputing them changes it by +0.0002 (SE 0.0003). The 0.0069 the blanks gained on the sets searched for one training sample (re-measured 0.0053, SE 0.0005) came from the samples tested on 1 to 4 training samples, where the blank flags alone were worth 0.0167 (SE 0.0035); the minimum of five leaves those samples out, so the blanks are a recording of the source, not one that carries to a new centre. The three columns are not shipped. The case list's tumour-purity column is computed from these same methylation values — the 72 normal-tissue samples, which hold no tumour, get 0.43 to 0.66 — so it carries no information from outside the profile and is left out with the rest.
- Centre: `centre` is the case list's `Tissue source` (spaces normalised), the centre, trial or registry that sent the case: 52 in the kept rows, Heidelberg 776 of them, 10 diagnoses (128 samples, four of the seven normal tissues among them) from one source only, 25 with 80% or more from one. It is the group column of the split (review issues 12 and 13) and never a feature: a new centre's sample carries no source the model has seen. The source shows in the profile within a diagnosis (splits comment).
- Outdated (record marker `Outdated`, SEL-18; review issue 10): the diagnoses follow WHO 2016; WHO 2021 (CNS5) replaced it, renamed several entities and defines some types by their methylation profile, so a lab today reports other names for part of these tumours. The case list cannot be mapped to WHO 2021 without a new review of each case, so the labels stay as recorded and the era is a note.
- Diagnosis families: the source groups its classes into eight families of histologically and biologically closely related classes, the distinction *of the classes inside* such a family being "currently without clinical impact" — telling one family from another is the call treatment hangs on — and reports both levels side by side (error 4.28% on classes, 1.14% on families), with no score that weighs one against the other. Under the WHO 2016 diagnosis target four families are one diagnosis each (ATRT, ENB, MB SHH, MB G3/G4 after the merge), GBM and LGG PA nearly so; PLEX and GLM IDH group diagnoses the target keeps apart by grade or 1p/19q status. The log loss on diagnoses stays; no family column ships (review issue 2, a).
- Target: `diagnosis`, the case list's "Pathological Diagnosis (WHO 2016)", the integrated diagnosis of the histology and the molecular markers WHO 2016 names (IDH mutation, 1p/19q codeletion, H3 K27M, RELA fusion, WNT or SHH activation, C19MC). 2,492 of the 2,801 cases had a central neuropathology review (Heidelberg 2,022, Bonn 223, Duesseldorf 145, Muenster 102), 290 a local one and 19 none (commercial samples). Spaces are normalised (the file pads some names), and five diagnoses are written as another (`MERGED`): the provisional medulloblastoma groups 3 (77) and 4 (138) as WHO's entity "medulloblastoma, non-WNT/non-SHH", as the groups have no definition outside molecular profiling; "low tumour cell content glioblastoma, IDH wildtype with high inflammatory cell infiltration" (24) as glioblastoma, IDH-wildtype, its diagnosis, since the rest describes the sample; tanycytic ependymoma (1) as ependymoma, a variant WHO lists under it; and one fetal normal pituitary as normal pituitary anterior lobe. What the four merges have in common is not that WHO names a variant, but that the written label is no diagnosis the pathologist signs out (the clustering-defined groups, the sample description) or that it holds a single sample the minimum per class would drop; a WHO 2016 variant that reaches the floor as its own diagnosis stays as the case list records it (pilomyxoid astrocytoma 8, a variant of pilocytic astrocytoma, and on the same reading gliosarcoma IDH-wildtype 8 and melanotic schwannoma 8). Those 8 pilomyxoid samples carry 3.8% of the whole score at accuracy 0, their profiles sitting in the methylation classes of pilocytic astrocytoma: a limit of what a profile separates, which the benchmark should show (Andrej, 2026-12-16, review issue 18). The 10 diagnoses that then have fewer than 8 cases (19 samples: anaplastic meningioma 5, anaplastic astrocytoma IDH-wildtype 3, paediatric diffuse astrocytoma 3, anaplastic ganglioglioma 2, six with one) are left out (`MIN_CASES`, the source's own minimum per class). 74 diagnoses remain, 7 of them normal tissues (72 samples); glioblastoma, IDH-wildtype is the largest (391).
- Label origin: the source's own target, the methylation class, is not used. The classes were drawn by unsupervised clustering of these same profiles ("All histopathological entities and variants were analysed by unsupervised clustering ... This iterative process led to the designation of 82 CNS tumour classes", Capper et al. 2018), and only 29 of the 82 tumour classes equal one WHO entity; a model would partly recover the clustering that made the labels (SEL-4). The diagnosis comes from the pathologists' review, not from the clustering: 30 of the 74 diagnoses span two or more methylation classes (glioblastoma, IDH-wildtype 15), and cases diagnosed as ganglioglioma, pilocytic astrocytoma or pleomorphic xanthoastrocytoma sit in the methylation class of reactive tissue, so the diagnosis was not rewritten to the class. 20 rows are named metastases (malignant melanoma 12, Ewing sarcoma/PNET 4, esthesioneuroblastoma 2, pineoblastoma 1, myxopapillary ependymoma 1); the primary's type may be on file, as for a recurrence; they stay, as the rule names recurrences, all 12 malignant melanoma rows here are named metastases in the case list, and typing the specimen is the re-check the use case asks for (curator's decision, 2026-12-14). The 87 rows the case list names as recurrences stay for the same reason, and no test information reaches training through them: the source gives one row per patient ("n=2801 patients", GEO's overall design), the closest pair of rows holding a recurrence correlates 0.9907 on 20,000 random probes against a 99th percentile of 0.9925 and control pairs up to 0.9969, 1 of the 87 has a partner at 0.99 or above in another source set, and 118 of the 129 pairs at 0.99 or above sit inside one set, which is held out whole; the case list records neither an earlier diagnosis nor treatment (curator's decision, 2026-12-14, with sarcoma_methylation_classification). The molecularly defined diagnoses (H3 K27M 78, RELA fusion 70, WNT 39, C19MC 43) match one methylation class each; the case list does not say whether their marker was tested apart from the array, but either way the label is a fact about the tumour, not a cluster: the source's class description names the alteration for three of the four (`DMG, K27` "harbor mutations of codon 27", `ETMR` C19MC amplification "(all cases of reference cohort)", `EPN, RELA` "harbor an oncogenic fusion") and for the WNT class it calls monosomy of chromosome 6 together with a CTNNB1 mutation "(almost) pathognomonic", and the alteration is what WHO 2016 defines the entity by.
- Small classes: 19 diagnoses have 10 or fewer samples (166 rows), the smallest 8. How many samples of a diagnosis are tested does not follow its size under the source sets: 18 diagnoses, small and large, are tested on 1 to 4 samples, as only that many of their samples come from outside their main source, and 10 are never tested at all (review issue 13). The floor is the source's own minimum per class (eight cases), and the short diagnoses stay: the 13 scored diagnoses of 10 or fewer samples carry 11.1% of the best model family's log loss on 3.8% of the scored samples (14.4% under stratified random folds; training without them lowers the other diagnoses' loss by 4.6%), a share inside the band the short-class rule keeps. The keep is filed as a recorded exception to that rule together with the sibling sarcoma classifier, on the ground that carries it: a rare entity is what the use case sends to such a classifier, and that it is harder to get right is part of the task (Andrej, 2026-12-16, review issues 17 and sarcoma 13).
- Note: on the methylation classes, before the re-target, a logistic regression on the 2,000 probes of highest variance reached a macro ROC AUC of 1.000 and a log loss of 0.11 (LightGBM 0.48, random forest 0.80, class shares 4.19); the diagnosis is harder by construction, as 30 diagnoses span several methylation classes and histology separates some tumours the profile does not.
- Note (measured on the methylation classes, before the re-target): the arrays were hybridised in batches of 1 to 12 samples per chip (691 chips, the first part of the Sentrix id in the file names), and a class's samples often share one: 59% of the samples have a same-class chip-mate (34% of chip-mates share the class, 2% by chance), while a new patient's sample comes on a new chip. The batch shows weakly: same-class pairs correlate 0.697 on one chip and 0.656 across chips, and in the shipped splits a test sample with a same-class chip-mate in training scores a log loss of 0.97 against 1.00 without one (mean over 81 classes, lower in 58% of them; random forest on the 10,000 probes of highest variance, 3 splits). Holding out whole chips raises the log loss from 0.73 to 0.83 on the classes still in training (6 splits each), mostly because a class's samples leave training together, and leaves 9 to 29 test samples of an absent class in 4 of 6 splits.
- Note (the array batch on the shipped target and sets, measured 2026-12-14): the shipped split holds out whole tissue sources, which does not hold out every chip-mate: 240 of the 541 chips with two or more samples hold samples of several sources, so holding a source out holds out neither the chip nor the processing day; 62% of the tested samples have no training sample on their chip (68%, 60% and 59% per split), and 5 to 9% have a same-diagnosis chip-mate there; and a quarter of the tested samples (590 of 2,389, 23% / 26% / 26% per split) have a training sample of their own diagnosis on their processing date. Neither the chip nor the date is shipped. What that neighbourhood is worth: removing a scored sample's same-diagnosis training batch-mates and refitting costs 0.093 log loss (SE 0.024) by date and 0.121 (SE 0.030) by chip beyond removing as many random training samples of that diagnosis, which over all scored samples is 0.023 of the 0.5618 shipped, about 4% of the score. Nothing of a test sample reaches training through it: the chip and the date are not shipped, so a model picks the batch up only through the betas, and a participant who votes with the chip-mates does worse than the prior. It is counted here because a new centre's sample would not have the neighbourhood, so the score is about 4% optimistic as a measure of transfer; the recording that causes it is the one the `Class-dependent Recording` marker names.
- Note: 35 arrays of this set are also in GSE140686, the reference of the sarcoma classifier (`sarcoma_methylation_classification`), matched by chip and position: schwannoma 10, melanoma 8, solitary fibrous tumour 7, chordoma 7, Ewing sarcoma 3. They stay here; the two tasks are distinct (CNS diagnoses against the sarcoma classes). They are 35 of the 40 arrays `sarcoma_methylation_classification` shares with the Capper series: the other 5 come from the validation set GSE109379, which this dataset leaves out. Both datasets keep their shared arrays; no array repeats within either one. The shared samples are GSM2403937, GSM2403951, GSM2403953, GSM2403955, GSM2403956, GSM2403957, GSM2403958, GSM2403960, GSM2403961, GSM2403962, GSM2404018, GSM2404240, GSM2404242, GSM2404250, GSM2404254, GSM2404430, GSM2404433, GSM2404434, GSM2404472, GSM2404538, GSM2404566, GSM2404610, GSM2404651, GSM2404732, GSM2404852, GSM2405070, GSM2405126, GSM2405127, GSM2405128, GSM2405183, GSM2405218, GSM2405304, GSM2405314, GSM2405370 and GSM2405632 (`SHARED_WITH_SARCOMA_METHYLATION`).
- Note on fit: the reference cohort holds DNA from areas selected at 70% tumour cell content or more by histology, re-reviewed, in diagnoses of 8 or more cases (marked `Selection Bias`); and the slide, which the pathologist has, is not in the data. In the source's prospective series the classifier gave no class to 127 of 1,104 cases and disagreed with the pathologist for 139 (Results, "Clinical implementation"). Scores here therefore overstate the performance on routine cases. The diagnoses follow WHO 2016; WHO 2021 (CNS5) has since renamed several entities and defines some by their methylation profile.
- Note: the IDATs (`GSE90496_RAW.tar`, 23 GB) are not downloaded; the beta file is their per-sample processing, so no step over all samples has to be undone.
- Time basis: UnseenGroup: the classifier is an online tool that other centres send their profiles to (the source reports five external centres with reclassification rates of 6% to 25%), so the use case is a tumour from a centre the reference cohort does not hold, and the split holds out whole tissue sources (the case list's centres, trials and registries) in three fixed sets and trains on the others. The diagnosis of a profiled sample does not change once it is made, so when it was profiled (the case list's array dates, 2011-06-10 to 2015-12-18, which the frame does not ship) plays no role. Not tested: a diagnosis whose other sources hold fewer than five samples, on a new centre (the 10 diagnoses one source sent alone among them), a sample profiled on a later array, an array run in another laboratory — the arrays of this cohort were generated at two core facilities, not at the sending centre, though one of them is itself one of the 52 sources — and the labelling practice: 2,006 of the 2,782 cases were centrally reviewed at one institution and sit in all three sets.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 3 folds, 3 splits.

Tissue sources held out (curator decisions of 2026-12-07 and 2026-12-14, review issues 12 b and 13 c): one repeat of three splits. The test side of each split is a set of tissue sources (the case list's centres, trials and registries, 52 in the kept rows, `CENTRE_SETS`), and a sample is tested only where its diagnosis keeps five or more training samples once its source is held out (`MIN_TRAIN_PER_DX`): 796, 796 and 797 tested samples (51, 52 and 54 of the 74 diagnoses, 64 over the three splits), against 1,832, 1,937 and 1,795 training samples. The sets were searched under that minimum and test the most samples any assignment can test under it. The other 393 samples are never tested: the 128 of the 10 diagnoses one source sent alone, and 265 whose diagnosis keeps fewer than five training samples while their source is held out; both train in the two splits that do not hold out their source (accepted `splits_rows_never_tested`). Heidelberg (776 samples, 586 of them tested) is in the third set. Three sets rather than five: each split already scores about 796 samples, so the sets need not be multiplied to average the per-place noise.

Why: the source goes with the diagnosis (the source alone predicts it at 30% accuracy against 14% from the shares) and shows in the profile: within one diagnosis, a logistic regression on 10,000 random probes tells one source's samples from the others' at a median ROC AUC of 0.90 against 0.48 with the labels permuted (0.84 within FFPE and 0.79 within frozen samples alone). Models lose by it: the same model scores a log loss of 0.579 and 82.2% accuracy with the source set held out, against 0.389 and 87.6% under random folds on the same samples. The sets searched before, for one training sample per tested diagnosis, scored 0.840 over the 2,654 samples they tested but 0.581 over these 2,389, so what they measured beyond the sets shipping now was the training sides the split starved, not the source. A plain split grouped by source would lose diagnoses from training (10 come from one source only) and give folds of very different size, as Heidelberg is one group. The three splits are three populations rather than three draws of one: the same model scores 0.370, 0.706 and 0.610 on them, one sender carries 73.5% of the third split's scored samples and 83.5% of its loss and another 47.5% and 46.4% of the second's, so the spread between the splits is case mix and not an estimate of the error.

Not tested: a diagnosis whose other sources hold fewer than five samples, on a new centre. The control tissues are effectively untested: 3 of the 72 normal-tissue samples are ever scored, as most of them come from one commercial supplier whose 19 rows — 12 of the 13 normal cortex and 7 of the 8 normal cerebellum cortex samples — are scored in no split. The 393 samples that are never scored are the easier ones, not the harder: under random folds the same model scores them 0.321 against 0.396 for the 2,389 that are scored, so leaving them out does not flatter the score. The rule is public, so a participant can move the probability mass off the diagnoses a split cannot score and renormalise: worth 0.005 to 0.007 log loss, under 1% of the score, and the same for every participant. One repeat of three fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). 240 of the 541 chips with two or more samples hold samples of several sources, so holding a source out does not hold every chip-mate out: 62% of the tested samples have no training sample on their chip (68%, 60% and 59% per split), and 5 to 9% have a same-diagnosis chip-mate there.

1 repeat(s) x 3 fold(s) with seed 4267; train 1,795 to 1,937 rows, test 796 to 797 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1832 | 796 |
| 0 | 1 | 1937 | 796 |
| 0 | 2 | 1795 | 797 |

## Group structure

One group is one tissue source (Supplementary Table 2's `Tissue source`, 52 in the kept rows): the centre,
trial or registry that sent the case. The classifier is an online tool used by centres whose samples it
was not built from, and the source shows in the profile within a diagnosis, so whole sources are held out
(in three fixed sets, `CENTRE_SETS`), and a sample is tested only where its diagnosis keeps five or more
training samples (`MIN_TRAIN_PER_DX`); each tested sample is scored, as a sample is diagnosed alone.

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
| test groups per fold | 7 to 24 |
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

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 1,192,927,164 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 1,192,927,164 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: 393 samples whose diagnosis would keep fewer than five training samples with their source held out train in the two other splits and sit that one out; 128 of them belong to the 10 diagnoses one source sent alone, which have no training sample at all then (Andrej, 2026-12-14, review issue 13).
- `splits_class_missing`: Each test set is a group of sources with their case mix, so not every diagnosis is tested in every set; every tested diagnosis keeps five or more training samples from sources outside the set (Andrej, 2026-12-14, review issue 13).
- `splits_dimensions_off_protocol`: One repeat of three fixed source sets instead of 10 x 3: the sets are fixed, so a repeat would copy them (Andrej, 2026-12-07, review issue 12).
- `groups_test_groups_few`: A test set holds 7, 20 or 25 of the 52 tissue sources and scores 7, 20 or 24 of them — the commercial supplier's 19 normal-tissue rows are held out in one set and scored in none, which is why the report reads max 24: the sets were searched for the samples a split can test with five training samples of their diagnosis, which puts Heidelberg's 776 samples in a set of 7, and each set still tests 796 or 797 samples (Andrej, 2026-12-14, review issue 13).
- `groups_largest_share_high`: Heidelberg, the source's own centre, sent 776 of the 2,782 samples (28%); it is one real centre, held out whole in the third set, where 586 of its samples are tested (Andrej, 2026-12-14, review issue 13).

## Data checks

### Feature summary

<details>
<summary>Show the table (428,802 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| material | category | 0 | 0 | 2 | FFPE, Frozen |
| diagnosis | category | 0 | 0 | 74 | Glioblastoma, IDH-wildtype, Medulloblastoma, non-WNT/non-SHH, Pilocytic astrocy… |
| centre | category | 0 | 0 | 52 | University Hospital of Heidelberg, Burdenko Neurosurgery Institute, Moscow, Int… |
| cg00000957 | float64 | 0 | 0 | 2782 | 0.8844, 0.8661, 0.8312, 0.8487, 0.8249, 0.8578, 0.7304, 0.8214, 0.7771, 0.9488 |
| cg00001583 | float64 | 0 | 0 | 2782 | 0.3564, 0.0367, 0.0069, 0.0667, 0.0394, 0.0757, 0.034, 0.0287, 0.1574, 0.594 |
| cg00002028 | float64 | 0 | 0 | 2782 | 0.0547, 0.07, 0.053, 0.1428, 0.0938, 0.0779, 0.0564, 0.0756, 0.1148, 0.0335 |
| cg00002719 | float64 | 0 | 0 | 2782 | 0.0002, 0.0071, 0.0001, 0.002, 0.0001, 0.0218, 0.0331, 0.0042, 0.0139, 0.0097 |
| cg00002837 | float64 | 0 | 0 | 2782 | 0.7486, 0.3916, 0.4998, 0.5835, 0.8731, 0.6277, 0.8068, 0.5264, 0.2897, 0.7534 |
| cg00003202 | float64 | 0 | 0 | 2782 | 0.0119, 0.0493, 0.0209, 0.0709, 0.0441, 0.0401, 0.031, 0.0232, 0.0352, 0.0056 |
| cg00003287 | float64 | 0 | 0 | 2782 | 0.1608, 0.0904, 0.9097, 0.1452, 0.8608, 0.5768, 0.8313, 0.1088, 0.0811, 0.5069 |
| cg00004121 | float64 | 0 | 0 | 2782 | 0.5694, 0.5946, 0.6289, 0.7437, 0.5887, 0.5016, 0.5656, 0.5859, 0.5585, 0.5653 |
| cg00007036 | float64 | 0 | 0 | 2782 | 0.9654, 0.9472, 0.9678, 0.9504, 0.9496, 0.9255, 0.9463, 0.9476, 0.922, 0.9901 |
| cg00007898 | float64 | 0 | 0 | 2782 | 0.0614, 0.0298, 0.0166, 0.0602, 0.054, 0.0222, 0.0285, 0.0252, 0.0408, 0.0174 |
| cg00008004 | float64 | 0 | 0 | 2782 | 0.1473, 0.1299, 0.1248, 0.1658, 0.1149, 0.0907, 0.1843, 0.0993, 0.0677, 0.0961 |
| cg00008647 | float64 | 0 | 0 | 2782 | 0.0315, 0.0928, 0.0621, 0.0834, 0.103, 0.0838, 0.1107, 0.0889, 0.121, 0.1308 |
| cg00009292 | float64 | 0 | 0 | 2782 | 0.2187, 0.1269, 0.088, 0.107, 0.1343, 0.3208, 0.1099, 0.1008, 0.1536, 0.4905 |
| cg00009916 | float64 | 0 | 0 | 2782 | 0.0335, 0.0076, 0.0175, 0.0384, 0.0109, 0.0227, 0.0118, 0.0084, 0.0164, 0.0193 |
| cg00011717 | float64 | 0 | 0 | 2782 | 0.914, 0.8561, 0.635, 0.843, 0.8871, 0.8539, 0.8035, 0.8737, 0.8481, 0.9554 |
| cg00014168 | float64 | 0 | 0 | 2782 | 0.5977, 0.6109, 0.2729, 0.7793, 0.4831, 0.7873, 0.2873, 0.5926, 0.8604, 0.8891 |
| cg00015930 | float64 | 0 | 0 | 2782 | 0.9873, 0.9618, 0.3818, 0.4692, 0.7904, 0.9724, 0.9425, 0.9445, 0.9514, 0.9776 |
| cg00016238 | float64 | 0 | 0 | 2782 | 0.8384, 0.9637, 0.9506, 0.8865, 0.2134, 0.9195, 0.8838, 0.9654, 0.933, 0.9451 |
| cg00017221 | float64 | 0 | 0 | 2782 | 0.39, 0.3351, 0.0351, 0.1891, 0.7627, 0.0803, 0.4646, 0.0516, 0.0451, 0.5013 |
| cg00017437 | float64 | 0 | 0 | 2782 | 0.0138, 0.4586, 0.0086, 0.6469, 0.0248, 0.0553, 0.0201, 0.0658, 0.0708, 0.3421 |
| cg00021123 | float64 | 0 | 0 | 2782 | 0.8162, 0.8782, 0.5146, 0.6444, 0.7505, 0.7756, 0.5643, 0.6894, 0.6149, 0.9549 |
| cg00021576 | float64 | 0 | 0 | 2782 | 0.0414, 0.0005, 0.0712, 0.0715, 0.0742, 0.0671, 0.0565, 0.0187, 0.0519, 0.0346 |
| cg00021933 | float64 | 0 | 0 | 2782 | 0.9479, 0.9296, 0.8899, 0.8725, 0.922, 0.9093, 0.9253, 0.8584, 0.9374, 0.965 |
| cg00026222 | float64 | 0 | 0 | 2782 | 0.0338, 0.0499, 0.0448, 0.0612, 0.0637, 0.1606, 0.0539, 0.052, 0.1375, 0.4323 |
| cg00027570 | float64 | 0 | 0 | 2782 | 0.8817, 0.6747, 0.7637, 0.4987, 0.6191, 0.7168, 0.7423, 0.5945, 0.7165, 0.8926 |
| cg00030466 | float64 | 0 | 0 | 2782 | 0.9983, 0.9881, 0.9502, 0.9877, 0.7557, 0.9016, 0.5755, 0.9922, 0.9932, 0.9901 |
| cg00031063 | float64 | 0 | 0 | 2782 | 0.946, 0.8968, 0.8838, 0.861, 0.9316, 0.8908, 0.7351, 0.8934, 0.9209, 0.9671 |
| cg00031456 | float64 | 0 | 0 | 2782 | 0.0036, 0.0068, 0.0254, 0.0296, 0.0001, 0.0271, 0.0339, 0.0066, 0.0212, 0.015 |
| cg00033127 | float64 | 0 | 0 | 2782 | 0.0274, 0.0478, 0.0612, 0.0903, 0.0319, 0.0591, 0.098, 0.0303, 0.0476, 0.0212 |
| cg00034101 | float64 | 0 | 0 | 2782 | 0.3978, 0.3864, 0.097, 0.557, 0.8228, 0.7555, 0.4368, 0.213, 0.3623, 0.8158 |
| cg00034416 | float64 | 0 | 0 | 2782 | 0.0122, 0.0136, 0.026, 0.0582, 0.0407, 0.0158, 0.039, 0.0272, 0.024, 0.012 |
| cg00035237 | float64 | 0 | 0 | 2782 | 0.0207, 0.0456, 0.0372, 0.0631, 0.0541, 0.0385, 0.0145, 0.0496, 0.0375, 0.0044 |
| cg00035249 | float64 | 0 | 0 | 2782 | 0.0145, 0.0051, 0.0316, 0.0335, 0.0268, 0.04, 0.0279, 0.0146, 0.0264, 0.0086 |
| cg00036263 | float64 | 0 | 0 | 2782 | 0.9647, 0.9325, 0.9484, 0.8781, 0.9421, 0.8862, 0.929, 0.9007, 0.8948, 0.9635 |
| cg00038675 | float64 | 0 | 0 | 2782 | 0.3619, 0.699, 0.4349, 0.7779, 0.7784, 0.69, 0.6517, 0.4394, 0.8456, 0.6946 |
| cg00040367 | float64 | 0 | 0 | 2782 | 0.0277, 0.0342, 0.0258, 0.0344, 0.0197, 0.0307, 0.0211, 0.0189, 0.0342, 0.0169 |
| cg00040446 | float64 | 0 | 0 | 2782 | 0.0831, 0.1242, 0.0809, 0.1662, 0.0828, 0.1547, 0.0713, 0.0712, 0.1995, 0.0644 |
| cg00042144 | float64 | 0 | 0 | 2782 | 0.0083, 0.0183, 0.0259, 0.0314, 0.0229, 0.0315, 0.0481, 0.0147, 0.022, 0.0123 |
| cg00042254 | float64 | 0 | 0 | 2782 | 0.8658, 0.7743, 0.881, 0.761, 0.7967, 0.8023, 0.7778, 0.7374, 0.8255, 0.8934 |
| cg00042356 | float64 | 0 | 0 | 2782 | 0.0142, 0.0028, 0.0218, 0.0198, 0.0251, 0.039, 0.0231, 0.0125, 0.0435, 0.0125 |
| cg00043324 | float64 | 0 | 0 | 2782 | 0.8924, 0.927, 0.9316, 0.8934, 0.9478, 0.9364, 0.9017, 0.8941, 0.923, 0.9673 |
| cg00044463 | float64 | 0 | 0 | 2781 | 0.009, 0.0002, 0.0002, 0.0388, 0.0354, 0.0445, 0.0394, 0.0001, 0.0535, 0.0318 |
| cg00044796 | float64 | 0 | 0 | 2782 | 0.1659, 0.0381, 0.0255, 0.1929, 0.8673, 0.4912, 0.0275, 0.0624, 0.274, 0.5746 |
| cg00046018 | float64 | 0 | 0 | 2782 | 0.0343, 0.0231, 0.0387, 0.0499, 0.0223, 0.0622, 0.0422, 0.0286, 0.0629, 0.0358 |
| cg00046625 | float64 | 0 | 0 | 2782 | 0.0029, 0.0242, 0.0039, 0.0267, 0.008, 0.0402, 0.0125, 0.0102, 0.0282, 0.0283 |
| cg00049400 | float64 | 0 | 0 | 2782 | 0.9836, 0.9801, 0.9676, 0.9669, 0.8274, 0.9408, 0.9509, 0.9636, 0.9519, 0.9899 |
| cg00049718 | float64 | 0 | 0 | 2782 | 0.0331, 0.0156, 0.006, 0.0336, 0.0193, 0.012, 0.0429, 0.0095, 0.0152, 0.0048 |
| cg00052482 | float64 | 0 | 0 | 2782 | 0.9329, 0.7434, 0.0471, 0.7385, 0.0972, 0.7724, 0.0983, 0.8295, 0.9446, 0.8564 |
| cg00052626 | float64 | 0 | 0 | 2782 | 0.0002, 0.0286, 0.0107, 0.0792, 0.0123, 0.0278, 0.013, 0.0362, 0.0079, 0.022 |
| cg00055434 | float64 | 0 | 0 | 2782 | 0.3045, 0.8396, 0.7779, 0.9402, 0.8947, 0.5408, 0.8876, 0.8715, 0.9787, 0.9363 |
| cg00058299 | float64 | 0 | 0 | 2782 | 0.1501, 0.1564, 0.1601, 0.185, 0.2125, 0.2459, 0.17, 0.1628, 0.1779, 0.1404 |
| cg00060374 | float64 | 0 | 0 | 2782 | 0.4338, 0.8512, 0.0698, 0.7068, 0.0879, 0.8404, 0.1247, 0.455, 0.867, 0.8307 |
| cg00061769 | float64 | 0 | 0 | 2782 | 0.0386, 0.025, 0.0381, 0.0222, 0.0767, 0.127, 0.0421, 0.0303, 0.1138, 0.042 |
| cg00062020 | float64 | 0 | 0 | 2782 | 0.8793, 0.9678, 0.7611, 0.945, 0.8787, 0.8447, 0.8287, 0.8666, 0.904, 0.9631 |
| cg00063077 | float64 | 0 | 0 | 2782 | 0.0456, 0.0321, 0.0095, 0.0535, 0.0303, 0.0367, 0.0235, 0.0205, 0.0208, 0.0207 |
| cg00064255 | float64 | 0 | 0 | 2782 | 0.0365, 0.0502, 0.9739, 0.4973, 0.9534, 0.4516, 0.8948, 0.3188, 0.0456, 0.7297 |
| cg00065215 | float64 | 0 | 0 | 2782 | 0.0214, 0.0182, 0.0191, 0.07, 0.0224, 0.0494, 0.0334, 0.0647, 0.0198, 0.3295 |

(428,742 more rows not shown)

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
<summary>Show the table (428,799 rows)</summary>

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

(428,739 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (12 rows)</summary>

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
| material | 1 | FFPE | 1862 | 66.93 |
| material | 2 | Frozen | 920 | 33.07 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
