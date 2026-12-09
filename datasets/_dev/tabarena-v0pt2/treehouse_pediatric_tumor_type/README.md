---
report_format: data-foundry-report-v2
unique_name: treehouse_pediatric_tumor_type
container_format: 2
checksum: v2:90a1304959823df3b545d9eb1625944fbb3b8f1b749364a95c82315507c9a680
build: null
build_stale: false
data:
  n_rows: 3028
  n_features: 54564
  dtypes:
    category: 2
    float64: 54564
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
  group_on: donor
  group_labels: per_group
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 2935
    test_groups_per_fold:
      min: 35
      max: 66
splits:
  n_repeats: 1
  n_folds: 5
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Partner hospitals held out (curator decision of 2026-12-03): one repeat
    of five splits. The research programmes (TARGET, St. Jude, TCGA and the 24 Treehouse
    research studies `THR*`, 2,728 datasets) always train; the test side of each split
    is a set of Treehouse''s clinical partner hospitals (`PARTNER_SETS`): TH40 (79
    datasets), TH27 (74), TH03 (54), TH02 with TH34 (57) and TH06, TH38, TH16, TH04,
    TH44 and TH46 (36). Every set holds at least 33 datasets (SPLIT-14); the eight
    smaller hospitals hold 93, enough for two sets and not three, so five is the most.
    A test patient has no dataset outside its hospital, so the donor groups stay whole;
    the other partners train.


    Why: the use is a tumour sent by a hospital the model has not seen. The research
    programmes hold the classes that one study holds almost alone (11 of the 27 come
    90% or more from one study), so holding out every study (a split by study) would
    take those classes out of training; holding out only the partners keeps every
    class in training in every split. A partner''s tumours are harder than the research
    programmes'' (a linear model''s log loss 0.443 against 0.116 under a split by
    patient), so the research datasets are never tested (accepted `splits_rows_never_tested`).


    Measured (with age and sex, before they were dropped; logistic regression, C =
    0.05, on the 500 most variable genes; LightGBM, 300 trees on 1,000; on the same
    300 partner datasets): a split by patient (10 x 3) scores log loss 0.443 (linear)
    and 0.619 (LightGBM); these five splits 0.442 and 0.884, so the linear model loses
    nothing by the hospital held out and LightGBM 0.27, and the two families separate
    more (0.44 against 0.18). Per set the linear model scores log loss 0.69, 0.33,
    0.33, 0.30 and 0.52.


    Not tested: cervical and breast carcinoma, melanoma and the dysembryoplastic neuroepithelial
    tumour (no partner holds them; they train in every split). One repeat of five
    fixed splits instead of SPLIT-33''s 10 x 3: the sets are fixed, so a repeat would
    copy them (accepted `splits_dimensions_off_protocol`).'
  n_train:
    min: 2949
    max: 2992
  n_test:
    min: 36
    max: 79
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted:
    splits_rows_never_tested: 'The 2,728 datasets of the research programmes (TARGET,
      St. Jude, TCGA and the THR studies) train in every split on purpose: the test
      sides are the clinical partner hospitals, the case of a new hospital''s tumour,
      and the research programmes hold the classes no partner sends (Andrej, 2026-12-03).'
    splits_class_missing: 'Each test set is one hospital or a few, with that hospital''s
      case mix: the five sets hold 19, 13, 15, 9 and 12 of the 27 classes, 23 in all;
      every class trains in every split. Log loss, the declared metric, scores every
      test dataset (Andrej, 2026-12-03).'
    splits_dimensions_off_protocol: 'One repeat of five fixed hospital sets instead
      of 10 x 3: the sets are fixed, so a repeat would copy them, and five is the
      most sets of 33 datasets the partner hospitals fill (Andrej, 2026-12-03).'
decisions:
- Diagnoses held by 10 or more donors ship as classes
- The donor joins a patient's datasets across studies and TARGET projects
- 'Six tumours deposited twice by NCI sarcoma studies: one donor each, the THR49 copy
  dropped'
---

# treehouse_pediatric_tumor_type

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `diagnosis`, scored with `log_loss` on grouped splits by `donor`. 3,028 rows and 54,564 features. Source: Other (2025).

Not built yet. The current definition gives checksum `v2:90a1304959823df3b545d9eb1625944fbb3b8f1b749364a95c82315507c9a680`.

## In brief

**Question.** Which diagnosis does a childhood or young-adult tumour have, judged from its RNA-seq expression?

**Use case.** A molecular tumour board or pathologist confirms or revises the diagnosis of a child's or young adult's tumour from its RNA-seq profile, the tumour sent by a hospital whose tumours the model has not seen, as Treehouse's clinical partners send theirs and the compendia are used 'to infer molecular diagnosis' (Beale et al. 2025).

**One row.** One RNA-seq dataset of one tumour sample of a patient aged 0 to 32 (3,028 datasets of 2,935 patients from 37 studies: TARGET, TCGA, St. Jude and Treehouse's clinical partners, processed by one pipeline).

**Predicted.** The tumour's harmonised diagnosis, one of the 27 held by 10 or more donors: acute lymphoblastic leukaemia (27%), acute myeloid leukaemia (13%), glioma (10%), osteosarcoma, neuroblastoma, Wilms tumour and 21 more.

**Known at prediction time.** The expression of 54,571 genes as log2(TPM + 1).

**What the test data stands for.** Whole hospitals are held out: the research programmes (TARGET, St. Jude, TCGA and Treehouse's research studies) always train, and Treehouse's 11 clinical partner hospitals are tested in five sets, so the test data stands for a new hospital's tumours; 300 of the 3,028 datasets are scored.

**Our changes to the source.** We take the paediatric and young-adult cut only, drop the 84 diagnoses with fewer than 10 patients (211 datasets), 2 patients given two diagnoses, 5 tumours' second deposit and 228 samples taken after the diagnosis (relapse, post-treatment, autopsy), join a patient's datasets across studies, drop the patient's age and sex, which are missing by study, and round every TPM to two decimals, removing marks of the source study.

> **Use case fit: approximate (a stand-in with a known gap).** Tumours of settled diagnosis stand in for the uncertain case a tumour board brings, and the model answers one of 27 common classes: the class floor drops 28% of the partner hospitals' tumours, rare and unspecified ones. The five test sets hold 36 to 79 datasets and 23 of the 27 classes, so each split's score is noisy. The model gets no provisional diagnosis, which a board would have.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/treehouse_pediatric_tumor_type.md`](../../../../curation/records/treehouse_pediatric_tumor_type.md)
- The original source: <https://doi.org/10.1038/s41597-025-05376-z>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/treehouse_pediatric_tumor_type/`. To get them:

```text
The Treehouse Tumor Compendium v25.01 PolyA on NCBI GEO, series GSE294351 (public 2025-04-18): the clinical
table (169 KB) and the expression matrix in log2(TPM + 1) over 58,581 HUGO genes (1.3 GB). The matrix of RSEM
expected counts over 60,498 Ensembl genes in the same series is not needed.

mkdir -p local-data-warehouse/treehouse_pediatric_tumor_type && cd local-data-warehouse/treehouse_pediatric_tumor_type
wget https://ftp.ncbi.nlm.nih.gov/geo/series/GSE294nnn/GSE294351/suppl/GSE294351_clinical_Treehouse-Tumor-Compendium-25.01-PolyA_20250131v1.tsv.gz
wget https://ftp.ncbi.nlm.nih.gov/geo/series/GSE294nnn/GSE294351/suppl/GSE294351_Tumor-25.01-Polya_hugo_log2tpm_58581genes_2025-02-27.tsv.gz
# md5 8a51d75febec6ab5569bab31382428fa (clinical), 0f4adda964964f4c78e725743ce39b7d (matrix)
```

On first use, `_prepare_raw_files` writes `pedaya_log2tpm.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/treehouse_pediatric_tumor_type   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/treehouse_pediatric_tumor_type   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1038/s41597-025-05376-z |
| year | 2025 |
| domain | medical & healthcare |
| license | Not stated for the data: released on NCBI GEO (GSE294351) 'without access restrictions' (Beale et al. 2025); the descriptor is CC BY 4.0 |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | beale2025treehouse |
| rows x columns | 3,028 x 54,566 |
| task.target | diagnosis |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | diagnosis |
| task.group_on | donor |
| task.group_labels | per_group |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The source is a data descriptor (Beale et al. 2025, Scientific Data) that releases the compendium and trains no classifier; its uses (Table 5) name diagnostic classification without a metric. Comitani et al. (2023, Nature Medicine), who classify childhood cancers from RNA-seq on other data, report accuracy, precision, recall, the area under the precision-recall curve and a hierarchical similarity, tune on micro-F1 and select models on macro-F1 (full text, PMC10033451): several metrics, none chosen as the one, so the multiclass fallback. |

<details>
<summary>Feature types: 2 categorical, 0 string, 0 datetime</summary>

- categorical (2): `donor`, `diagnosis`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{beale2025treehouse,
  title={Consistently processed RNA sequencing data from 50 sources enriched for pediatric data},
  author={Beale, Holly C. and Learned, Katrina and Kephart, Ellen T. and Lyle, A. Geoffrey and van den Bout, Anouk and McCabe, Molly and Echandia-Monroe, Kathryn and Khare, Mansi J. and Huang, Elise Y. and Jariwala, Sneha and Antilla, Reyna and Cheney, Allison and Lee, Alex G. and Sayles, Leanne C. and Leung, Stanley G. and Vasquez, Yvonne A. and Sanders, Lauren and Haussler, David and Salama, Sofie R. and Sweet-Cordero, E. Alejandro and Vaske, Olena M.},
  journal={Scientific Data},
  volume={12},
  pages={1134},
  year={2025},
  doi={10.1038/s41597-025-05376-z}
}
```

</details>

## Sample rows

The first 5 of 3,028 rows of the final frame (random rows: the frame is shuffled); 12 of 54,566 columns, the target first. Cells are cut at 40 characters.

| diagnosis | 5S_rRNA | 5_8S_rRNA | 7SK | A1BG | A1BG-AS1 | A1CF | A2M | A2M-AS1 | A2ML1 | A2ML1-AS1 | A2ML1-AS2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| choroid plexus carcinoma | 0 | 0 | 1.09085 | 3.12598 | 3.31904 | 0.367371 | 6.57546 | 1.57531 | 1.13093 | 0 | 0 |
| acute myeloid leukemia | 0 | 0 | 0.464668 | 4.99367 | 1.15704 | 0 | 0.15056 | 0.831877 | 0.0976108 | 0 | 0 |
| neuroblastoma | 0 | 0 | 0 | 4.54659 | 2.71589 | 0 | 6.05311 | 3.24336 | 0.0143553 | 0 | 0 |
| embryonal rhabdomyosarcoma | 0 | 0 | 0.378512 | 5.22188 | 3.33342 | 0 | 7.14333 | 1.1177 | 0.111031 | 0 | 0 |
| ependymoma | 4.47832 | 0 | 0 | 4.10434 | 3.34625 | 0.124328 | 6.23132 | 0.650765 | 2.04614 | 0 | 0 |

## Curation notes

We start with the Treehouse Tumor Compendium v25.01 PolyA on GEO (GSE294351): the clinical table and the matrix of log2(TPM + 1) over 58,581 HUGO genes, 13,359 datasets from 42 studies, all processed by the TOIL pipeline (STAR, RSEM 1.2.25, GRCh38, GENCODE 23).

- Prediction point: a tumour of a child, adolescent or young adult has been sequenced (RNA-seq), and its diagnosis is to be confirmed or revised from the expression; the descriptor lists "Provide diagnostic classification for individuals" among the compendium's uses (Table 5), and its abstract says the compendia are used "to infer molecular diagnosis".
- Rows: the datasets the source flags `pedaya` yes ("pediatric, adolescent and young adult (pedaya, age <= 30)", Fig. 1; the flagged ages run from 0 to 32), 3,477 of 13,359. One dataset is "data generated from one sample"; the source merged technical replicates or kept one of them, and kept samples of one tumour "that might have different biology". The adult datasets (9,621, most of them TCGA) are left out: a tumour-type task over them is the task of `tcga_pancancer_tumor_type` (PROV-6), and only the paediatric cut is a task of its own (PROV-7). The cut still holds 366 TCGA datasets of patients aged up to 30 (336 after the class floor) and 1,337 TARGET datasets; TARGET is also the source of `target_pediatric_relapse_transcriptome`, whose target is another one.
- Group: the donor (patient). TARGET gives no donor id for 529 of its paediatric datasets and names one patient under each project that sequenced it (`TARGET-20-PARBTV` and `TARGET-21-PARBTV`), so the donor is built from the ids: TARGET's patient code (USI), TCGA's patient barcode, the Treehouse donor id (the dataset id without its sample suffix), the study's donor id, and St. Jude's patient id where a dataset carries one; datasets that share any of these are one donor, hashed. This joins the datasets of 15 TARGET patients without a donor id (one of them, PARBTV, sequenced by two TARGET projects) and of 2 St. Jude patients in two deposits each. Six tumours deposited twice by NCI sarcoma studies (THR49 and THR30) carry no shared id; each pair has the same sex, an age within a year and a correlation of 0.9958 to 0.9973 over the expressed genes, while no other pair of datasets of different donors in the cut passes 0.9913, so the six pairs are listed in `SAME_TUMOUR` and joined (LEAK-17; decision table). They are the same tumour by similarity, not by a shared id, so the THR49 copy of each is dropped (SPLIT-24; 5 datasets, the sixth pair's donor is dropped below for its two diagnoses), as for other copies found without an id. The 4 other pairs of datasets of different donors above 0.99 (the highest 0.9914, two TCGA cervical carcinomas of women aged 24) were checked by their ids only: their TCGA patient barcodes differ, so they stay two donors (LEAK-19). 3,010 donors remain; 212 have 2 to 8 datasets.
- Two donors the source gives two diagnoses are dropped (5 datasets): St. Jude's SJLGG065, a dysembryoplastic neuroepithelial tumour in THR11 and a glioma in THR24, and one NCI tumour, Ewing sarcoma in THR30 and CIC-rearranged sarcoma in THR49 (the class of the later study, below the floor).
- Later samples dropped (SEL-7; review issue 9, d): 228 datasets the source names as taken after the diagnosis the row is labelled with, whose label was known before the expression was recorded: TARGET's recurrent and post-treatment samples (sample types 02, 04, 40, 41, 42; 150), TCGA's recurrent tumours (02; 5) and St. Jude's relapse (`_R`, 43) and autopsy (`_A`, 30) samples by the suffix of `study_dataset_id` (THR24, THR08); one more falls in a class below the floor. TCGA's metastatic (06) and new-primary (05) samples and St. Jude's `_S` and `_F`, whose timing is unstated, stay, as do the partner hospitals' datasets, which carry no sample type. A model trained on diagnosis samples reads TARGET's later leukaemia marrows with a log loss of 0.118 against 0.036 for matched diagnosis samples, so these rows follow a shifted relation; none of them was scored under the hospital split, and keeping them in training changed the partner hospitals' log loss by -0.004 (SE 0.006). 3,028 datasets of 2,935 patients remain; no class falls below the floor.
- Target: the source's harmonised diagnosis (`disease`). The descriptor says only that "the diseases are harmonized" by Treehouse researchers, who set the harmonised value where a source gives none; it does not say where each sample's diagnosis comes from, and describes no diagnosis set or changed from the expression. The work-up that usually sets these diagnoses reads many of the same genes on the same tumour (surface markers by flow cytometry for the leukaemias, lineage markers by staining, fusions often by RNA-seq), so the task scores agreement with that work-up, as a classifier in clinical use does. The label is kept for the 27 diagnoses held by 10 or more donors (3,028 datasets). The 84 others (211 datasets; 72 have fewer than 5 datasets) are dropped, 116 of them from the partner hospitals (28% of their 416) and 95 from the research studies (3% of theirs), a selection marked `Selection Bias` in the record. The floor keeps the diagnoses held by 10 or more donors because, on the hospital split, the rarer diagnoses would carry 22% to 62% of a linear model's log loss on 4% to 19% of the tested rows and raise the common classes' log loss (TP-8, TP-7; review issue 10, A); Treehouse publishes no floor of its own. Merging them into an "other" class has no convention behind it (TP-7). The smallest classes kept are breast invasive carcinoma (10 donors), synovial sarcoma (11), dysembryoplastic neuroepithelial tumour (12) and hepatoblastoma (12).
- Note: the source's labels are kept as written, also where one is a subtype of another or a catch-all: acute megakaryoblastic leukaemia (88 donors, 99% from St. Jude, THR24) is a type of acute myeloid leukaemia in the WHO classification and a class of its own here; `glioma` holds low- and high-grade gliomas; `lymphoma` and `supratentorial embryonal tumor NOS` are not specified further. Under a split by patient the two myeloid classes separate (4 of 452 acute myeloid leukaemia datasets predicted as the megakaryoblastic type, 7 of 93 the other way; logistic regression on 100 principal components), but holding out TARGET, which has no megakaryoblastic leukaemia, leaves 35% of its AML recognised.
- Dropped: `icd_disease`, the ICD-O code of the diagnosis (an encoding of the target); the ids (`th_dataset_id`, `study_accession`, `study_dataset_id`, `study_donor_id`); the study (`study_id`, `source_name`), which is no property of the tumour and would let a model name the batch; `organism` and `pedaya`, constant on these rows; the patient's age at diagnosis (`age_at_dx`) and sex (below).
- Features: the genes as published, log2(TPM + 1) computed per dataset (each dataset's TPM sums to 1e6 within 0.002%, so no scaling over datasets: LEAK-30 holds), minus the 3,657 genes with no expression in any kept dataset and the 353 whose values copy an earlier gene's: 54,571 genes, the only inputs. Width is no reason to drop genes (CLEAN-22).
- Every TPM is put on RSEM's grid of two decimals (`on_tpm_grid`, LEAK-13): the datasets of every study are on it except TCGA's and TARGET's, where 0.2% of the positive values are (TPM 0.0101, 0.0201, 0.0301 where the rest have 0.01, 0.02, 0.03), so an exact low value names the source, and the source the diagnosis for several classes. Rounding moves a value by at most 0.0071 in log2 units and leaves the other studies' values as published. Every value is recomputed this way, also those already on the grid (they move by less than 1e-9): recomputing only the off-grid values had left TCGA's and TARGET's values with about 16 written decimals against 12 for the other studies, a new mark of the source (it lowered a linear model's log loss by 0.002 on top of the expression); now 98% of the positive values of both groups are written with 15 or more. The leak probe's number-format check, which counts at most 8 decimals, still scores macro ROC AUC 0.975 (0.978 before): it reads which genes are zero, which is expression, not the mark. It removes the mark, not the study's trace in the expression: on 1,500 low-expressed genes, LightGBM separates TARGET from the other studies within acute lymphoblastic leukaemia at ROC AUC 0.997 before and 0.998 after, within neuroblastoma 0.96 and 0.94.
- Dropped: the age at diagnosis and the sex, whose missingness marks the study and through it two classes (curator decision of 2026-12-03, LEAK-15). They are missing by study, not by patient: St. Jude's THR24 gives no age for 282 of its 695 datasets and no sex for 200, THR15, THR31 and THR37 never give the age and THR08 never the sex (505 datasets miss one or both; `unknown` stood for 407 ages and 311 sexes). 89% of the acute megakaryoblastic leukaemia and 96% of the choroid plexus carcinoma datasets, two classes St. Jude holds almost alone, lack the age, against 15% to 17% for the next classes, so the missing flags alone score ROC AUC 0.88 and 0.92 for them. A tumour board always knows both, so the gain is one no model has in use: a linear model trained with the flags scores log loss 0.146 on the shipped split, but 0.162 once every age and sex is given at test, worse than 0.152 without age and sex (acute megakaryoblastic leukaemia 0.669 against 0.267). Their own signal, the values without the missingness, lowered the log loss by 1% (linear) to 3.5% (LightGBM), which does not outweigh it; dropping only the rows missing a value would remove 83 of 93 megakaryoblastic leukaemia and 25 of 26 choroid plexus carcinoma datasets. The age had also been written with the study's precision (TARGET with two decimals from the days at diagnosis, TCGA as whole years), a second mark of the study (LEAK-13) that the drop removes too.
- Potential leak, kept on purpose: the diagnosis is entangled with the study. Of the 16 diagnoses with 30 or more donors, Wilms tumour (0.91), thyroid carcinoma (0.94), rhabdoid tumour (0.96), testicular germ cell tumour (0.98) and acute megakaryoblastic leukaemia (0.99) come 90% or more from one study, and so do six of the smaller classes, four of them from one study alone (11 of the 27 classes, 552 datasets; decision table). The expression carries the study: within a diagnosis, one study against the others separates at a median ROC AUC of 0.97 (29 pairs, 0.75 to 1.00; logistic regression on 100 principal components, out of fold by donor). Whether models use it: where a held-out study leaves 30 or more training datasets of its class, accuracy falls from 0.984 under the donor split to 0.85 with the study held out (2,345 datasets), 0.945 without TARGET's acute myeloid leukaemia; the classes held by one study cannot be scored that way. Kept: the study is no feature, the split holds out the partner hospitals while the research studies that hold those 11 classes always train (splits comment), and much of the signal carries across studies: with its largest study held out, glioma keeps an accuracy of 0.91 (0.98 under the donor split), medulloblastoma 1.00 (1.00), neuroblastoma 0.99 (1.00), osteosarcoma 0.99 (0.99), embryonal rhabdomyosarcoma 1.00 (1.00) and alveolar rhabdomyosarcoma 0.81 (0.85). Whether a study's rows lean towards the classes it holds (the `Class-dependent Recording` marker, curator decision of 2026-12-03): with the expression alone (logistic regression on the 500 most variable genes, out of fold over a 10 x 3 split by patient), a study's datasets of the classes it shares with other studies put about as much probability on the classes it holds alone or at 90% or more as the other studies' datasets of the same classes do: St. Jude 0.009 against 0.004, TCGA 0.017 against 0.011 for its six 90% classes and 0.009 against 0.018 for its three single-study classes, TARGET 0.001 against 0.002. The one large lean is THR11's 12 gliomas towards the dysembryoplastic neuroepithelial tumour, the class THR11 alone holds (0.11 against 0.014), which may be biology, as that tumour is a low-grade glioneuronal one. On the 300 partner datasets a linear model scores the same with its hospital held out as under a split by patient (log loss 0.442 against 0.443), so the partners' trace in the expression gives it nothing. Revisit when a cross-study variant over the classes several studies hold is wanted.
- Time basis: UnseenGroup: the use case is a tumour sent by a hospital the model has not seen, as Treehouse's clinical partners send theirs, so the split holds out each partner hospital (in five sets) and trains on the research programmes and the other partners; when a tumour was sequenced plays no role, as its diagnosis does not change. It cannot test a hospital of a kind the data does not hold, nor the four classes no partner sends.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 5 folds, 5 splits.

Partner hospitals held out (curator decision of 2026-12-03): one repeat of five splits. The research programmes (TARGET, St. Jude, TCGA and the 24 Treehouse research studies `THR*`, 2,728 datasets) always train; the test side of each split is a set of Treehouse's clinical partner hospitals (`PARTNER_SETS`): TH40 (79 datasets), TH27 (74), TH03 (54), TH02 with TH34 (57) and TH06, TH38, TH16, TH04, TH44 and TH46 (36). Every set holds at least 33 datasets (SPLIT-14); the eight smaller hospitals hold 93, enough for two sets and not three, so five is the most. A test patient has no dataset outside its hospital, so the donor groups stay whole; the other partners train.

Why: the use is a tumour sent by a hospital the model has not seen. The research programmes hold the classes that one study holds almost alone (11 of the 27 come 90% or more from one study), so holding out every study (a split by study) would take those classes out of training; holding out only the partners keeps every class in training in every split. A partner's tumours are harder than the research programmes' (a linear model's log loss 0.443 against 0.116 under a split by patient), so the research datasets are never tested (accepted `splits_rows_never_tested`).

Measured (with age and sex, before they were dropped; logistic regression, C = 0.05, on the 500 most variable genes; LightGBM, 300 trees on 1,000; on the same 300 partner datasets): a split by patient (10 x 3) scores log loss 0.443 (linear) and 0.619 (LightGBM); these five splits 0.442 and 0.884, so the linear model loses nothing by the hospital held out and LightGBM 0.27, and the two families separate more (0.44 against 0.18). Per set the linear model scores log loss 0.69, 0.33, 0.33, 0.30 and 0.52.

Not tested: cervical and breast carcinoma, melanoma and the dysembryoplastic neuroepithelial tumour (no partner holds them; they train in every split). One repeat of five fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`).

1 repeat(s) x 5 fold(s) with seed 4267; train 2,949 to 2,992 rows, test 36 to 79 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 2949 | 79 |
| 0 | 1 | 2954 | 74 |
| 0 | 2 | 2974 | 54 |
| 0 | 3 | 2971 | 57 |
| 0 | 4 | 2992 | 36 |

## Group structure

One group is one donor (patient): the datasets linked by any of the patient's ids (TARGET's patient code, TCGA's patient barcode, the Treehouse donor id, the study's donor id, St. Jude's patient id) or listed in `SAME_TUMOUR`. A donor's datasets are samples of one tumour (several sites), all with one diagnosis, and the descriptor keeps "samples from the same tumor that might have different biology" (Beale et al. 2025). The split holds out whole partner hospitals, and with them whole donors (no test donor has a dataset elsewhere); each dataset is scored, as a sample is diagnosed alone.

| field | value |
|---|---|
| group column | `donor` |
| labels | per_group |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 2,935 |
| rows per group (min / median / max) | 1 / 1.0 / 8 |
| largest group | 0.3% of the rows |
| test groups per fold | 35 to 66 |
| groups of two or more rows with a single label | 100.0% |
| nearest neighbour in the same group | 2.9% of the rows (chance: 0.0%) |
| label variance explained by the group | 1.00 (shuffled groups: 0.97) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. Diagnoses held by 10 or more donors ship as classes

The floor keeps the diagnoses held by 10 or more donors because, on the hospital split, the rarer diagnoses would carry 22% to 62% of a linear model's log loss on 4% to 19% of the tested rows and raise the common classes' log loss (TP-8, TP-7); Treehouse publishes no floor of its own. The table gives each diagnosis's datasets, donors and studies in the paediatric cut, and how much of it the largest study holds: the study a model could recognise.

| index | datasets | donors | studies | largest study | largest study's share |
|---|---|---|---|---|---|
| acute lymphoblastic leukemia | 804 | 791 | 10 | TARGET | 0.57 |
| acute myeloid leukemia | 381 | 361 | 9 | TARGET | 0.8 |
| glioma | 310 | 308 | 19 | THR24 | 0.32 |
| neuroblastoma | 208 | 204 | 7 | TARGET | 0.77 |
| osteosarcoma | 220 | 201 | 13 | TARGET | 0.34 |
| wilms tumor | 138 | 133 | 6 | TARGET | 0.91 |
| medulloblastoma | 118 | 117 | 11 | THR33 | 0.34 |
| ependymoma | 89 | 89 | 9 | THR24 | 0.7 |
| acute megakaryoblastic leukemia | 86 | 84 | 2 | THR24 | 0.99 |
| Ewing sarcoma | 83 | 81 | 10 | THR30 | 0.73 |
| embryonal rhabdomyosarcoma | 89 | 80 | 9 | THR29 | 0.45 |
| thyroid carcinoma | 71 | 70 | 3 | TCGA | 0.94 |
| rhabdoid tumor | 68 | 67 | 3 | TARGET | 0.96 |
| alveolar rhabdomyosarcoma | 68 | 66 | 8 | THR29 | 0.6 |
| testicular germ cell tumor | 62 | 60 | 2 | TCGA | 0.98 |
| adrenocortical carcinoma | 33 | 33 | 6 | TCGA | 0.42 |
| pheochromocytoma & paraganglioma | 24 | 22 | 2 | TCGA | 0.92 |
| choroid plexus carcinoma | 23 | 22 | 2 | THR24 | 0.96 |
| cervical & endocervical cancer | 22 | 22 | 1 | TCGA | 1 |
| lymphoma | 22 | 22 | 4 | THR09 | 0.64 |
| skin cutaneous melanoma | 21 | 21 | 1 | TCGA | 1 |
| supratentorial embryonal tumor NOS | 19 | 19 | 4 | THR32 | 0.58 |
| hepatocellular carcinoma | 17 | 17 | 3 | TCGA | 0.76 |
| hepatoblastoma | 17 | 12 | 5 | TH03 | 0.47 |
| dysembryoplastic neuroepithelial tumor | 12 | 12 | 1 | THR11 | 1 |
| synovial sarcoma | 13 | 11 | 4 | TCGA | 0.38 |
| breast invasive carcinoma | 10 | 10 | 1 | TCGA | 1 |
| 84 diagnoses with fewer than 10 donors (dropped) | 210 | 184 | nan | nan | nan |

### 2. The donor joins a patient's datasets across studies and TARGET projects

TARGET gives no donor id for 529 of its paediatric datasets, and its barcode names one patient (the USI) under the code of each project that sequenced it; St. Jude's patient ids recur in other deposits. The donor is every dataset linked by such an id. The table counts the donors the source's donor id alone would have split; the two the source gives two diagnoses are dropped.

| how | shipped | donors | datasets |
|---|---|---|---|
| one NCI tumour deposited twice (SAME_TUMOUR) | dropped: two diagnoses | 1 | 3 |
| one NCI tumour deposited twice (SAME_TUMOUR) | kept as one donor | 5 | 11 |
| one St. Jude patient in two deposits (St. Jude patient id) | dropped: two diagnoses | 1 | 2 |
| one St. Jude patient in two deposits (St. Jude patient id) | kept as one donor | 1 | 2 |
| one TARGET patient's datasets without a donor id (TARGET patient code) | kept as one donor | 15 | 32 |

### 3. Six tumours deposited twice by NCI sarcoma studies: one donor each, the THR49 copy dropped

No id links the two deposits. Each pair has the same sex and an age within a year, and correlates over the genes expressed in the cut far above any other pair of datasets of different donors (at most 0.9913). One pair is Ewing sarcoma in THR30 and CIC-rearranged sarcoma in THR49, so that donor has two diagnoses and is dropped; of the other five pairs the THR49 copy is dropped (SPLIT-24), the THR30 dataset ships.

| THR49 dataset | THR30 dataset | correlation | age | sex | diagnoses |
|---|---|---|---|---|---|
| THR49_4750_S01 | THR30_0854_S01 | 0.9973 | 23 / 24 | female / female | Ewing sarcoma / Ewing sarcoma |
| THR49_4752_S01 | THR30_0855_S01 | 0.9964 | 12 / 12 | male / male | Ewing sarcoma / Ewing sarcoma |
| THR49_4754_S01 | THR30_0856_S01 | 0.9969 | 18 / 17 | male / male | Ewing sarcoma / Ewing sarcoma |
| THR49_4765_S01 | THR30_0861_S01 | 0.9958 | 16 / 16 | male / male | Ewing sarcoma / Ewing sarcoma |
| THR49_4774_S01 | THR30_0863_S01 | 0.9971 | 13 / 13 | male / male | CIC rearranged sarcoma / Ewing sarcoma |
| THR49_4775_S01 | THR30_0864_S01 | 0.9971 | 16 / 16 | female / female | Ewing sarcoma / Ewing sarcoma |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 165,225,848 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 165,225,848 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

Accepted on purpose:

- `splits_rows_never_tested`: The 2,728 datasets of the research programmes (TARGET, St. Jude, TCGA and the THR studies) train in every split on purpose: the test sides are the clinical partner hospitals, the case of a new hospital's tumour, and the research programmes hold the classes no partner sends (Andrej, 2026-12-03).
- `splits_class_missing`: Each test set is one hospital or a few, with that hospital's case mix: the five sets hold 19, 13, 15, 9 and 12 of the 27 classes, 23 in all; every class trains in every split. Log loss, the declared metric, scores every test dataset (Andrej, 2026-12-03).
- `splits_dimensions_off_protocol`: One repeat of five fixed hospital sets instead of 10 x 3: the sets are fixed, so a repeat would copy them, and five is the most sets of 33 datasets the partner hospitals fill (Andrej, 2026-12-03).

## Data checks

### Feature summary

<details>
<summary>Show the table (54,566 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| donor | category | 0 | 0 | 2935 | abfdd63893b9, 9aa14d782737, 9b0000978b38, 38f43384e3cc, edcff7151030, e4ff708d9… |
| diagnosis | category | 0 | 0 | 27 | acute lymphoblastic leukemia, acute myeloid leukemia, glioma, osteosarcoma, neu… |
| 5S_rRNA | float64 | 0 | 0 | 426 | 0.0, 2.8074, 1.8914, 2.568, 3.1683, 3.2063, 3.7082, 2.3896, 2.6135, 3.3248 |
| 5_8S_rRNA | float64 | 0 | 0 | 7 | 0.0, 3.2615, 3.2296, 1.4114, 3.3688, 1.7093, 2.144 |
| 7SK | float64 | 0 | 0 | 253 | 0.0, 0.2388, 0.3785, 0.263, 0.189, 0.3103, 0.3334, 0.1375, 0.2141, 0.1635 |
| A1BG | float64 | 0 | 0 | 2289 | 3.9855, 3.1506, 2.144, 2.2296, 2.5969, 4.6668, 3.2327, 1.541, 2.9561, 2.7181 |
| A1BG-AS1 | float64 | 0 | 0 | 1311 | 0.516, 1.5945, 0.84, 1.3161, 1.7908, 1.926, 1.6135, 1.7312, 0.4957, 0.3561 |
| A1CF | float64 | 0 | 0 | 101 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0841, 0.0704, 0.0976, 0.111, 0.1243 |
| A2M | float64 | 0 | 0 | 2096 | 0.0, 0.3219, 0.2265, 0.3103, 0.2141, 0.263, 0.2987, 0.3334, 0.251, 0.3896 |
| A2M-AS1 | float64 | 0 | 0 | 520 | 0.0, 0.0704, 0.0566, 0.0286, 0.1243, 0.111, 0.0144, 0.1506, 0.1375, 0.0841 |
| A2ML1 | float64 | 0 | 0 | 424 | 0.0, 0.0144, 0.0286, 0.0704, 0.0566, 0.0426, 0.0841, 0.0976, 0.1243, 0.111 |
| A2ML1-AS1 | float64 | 0 | 0 | 61 | 0.0, 0.0976, 0.0841, 0.0704, 0.111, 0.1375, 0.2388, 0.1243, 0.1635, 0.1763 |
| A2ML1-AS2 | float64 | 0 | 0 | 48 | 0.0, 0.3561, 0.0841, 0.275, 0.1506, 0.0976, 0.1375, 0.1243, 0.2265, 0.189 |
| A2MP1 | float64 | 0 | 0 | 157 | 0.0, 0.0286, 0.0144, 0.0426, 0.0566, 0.0841, 0.0704, 0.0976, 0.1243, 0.111 |
| A3GALT2 | float64 | 0 | 0 | 119 | 0.0, 0.0286, 0.0566, 0.0426, 0.0704, 0.0841, 0.0144, 0.0976, 0.111, 0.1243 |
| A4GALT | float64 | 0 | 0 | 1214 | 0.0, 0.0704, 0.0426, 0.0144, 0.0286, 0.0976, 0.0566, 0.0841, 0.1243, 0.1506 |
| A4GNT | float64 | 0 | 0 | 93 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0704, 0.0841, 0.0976, 0.111, 0.1243 |
| AA06 | float64 | 0 | 0 | 26 | 0.0, 0.0144, 0.0976, 0.0426, 0.0566, 0.0841, 0.0704, 0.111, 0.0286, 0.1243 |
| AAAS | float64 | 0 | 0 | 2569 | 5.673, 5.8462, 5.9411, 4.5987, 2.4087, 5.5043, 4.327, 3.2373, 5.3363, 3.0339 |
| AACS | float64 | 0 | 0 | 1694 | 1.6182, 2.1538, 3.126, 1.4542, 1.9891, 1.7442, 2.9727, 1.3103, 2.7929, 1.8359 |
| AACSP1 | float64 | 0 | 0 | 405 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0704, 0.0976, 0.111, 0.0841, 0.1243 |
| AADAC | float64 | 0 | 0 | 201 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0704, 0.0976, 0.0841, 0.1243, 0.111 |
| AADACL2 | float64 | 0 | 0 | 42 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0704, 0.0976, 0.0841, 0.111, 0.1375 |
| AADACL2-AS1 | float64 | 0 | 0 | 75 | 0.0, 0.0566, 0.0704, 0.1506, 0.0841, 0.189, 0.1763, 0.1635, 0.111, 0.0976 |
| AADACL3 | float64 | 0 | 0 | 29 | 0.0, 0.0144, 0.0286, 0.0426, 0.0841, 0.0566, 0.111, 0.0976, 0.1243, 0.1506 |
| AADACL4 | float64 | 0 | 0 | 100 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0841, 0.0704, 0.0976, 0.1243, 0.1375 |
| AADACP1 | float64 | 0 | 0 | 183 | 0.0, 0.0286, 0.0566, 0.0426, 0.0841, 0.0704, 0.0144, 0.0976, 0.1243, 0.1375 |
| AADAT | float64 | 0 | 0 | 1362 | 0.0, 0.0286, 0.0426, 0.0144, 0.0566, 0.0841, 0.111, 0.0704, 0.1506, 0.0976 |
| AAED1 | float64 | 0 | 0 | 1299 | 0.0704, 0.0841, 0.1243, 0.0976, 0.1375, 0.2141, 0.3219, 0.4005, 0.2987, 0.1763 |
| AAGAB | float64 | 0 | 0 | 2167 | 4.4744, 4.1938, 4.0374, 4.5644, 3.9317, 2.5484, 3.4463, 4.6194, 2.4489, 4.1579 |
| AAK1 | float64 | 0 | 0 | 2194 | 3.4195, 3.3923, 3.6124, 3.3813, 4.1683, 3.6381, 2.101, 2.9561, 2.903, 2.846 |
| AAMDC | float64 | 0 | 0 | 2226 | 1.511, 3.0, 4.7197, 2.6439, 2.3248, 1.3334, 2.7549, 1.4114, 1.2869, 1.8278 |
| AAMP | float64 | 0 | 0 | 2722 | 3.7856, 6.8587, 4.3462, 6.6251, 3.7301, 6.5721, 3.2234, 6.357, 6.3997, 3.9011 |
| AANAT | float64 | 0 | 0 | 332 | 0.0, 0.0286, 0.0566, 0.0426, 0.0144, 0.0704, 0.111, 0.1635, 0.0841, 0.0976 |
| AAR2 | float64 | 0 | 0 | 2141 | 4.2957, 4.7645, 2.4222, 4.4731, 4.846, 4.3834, 4.8792, 4.6467, 3.9782, 3.6017 |
| AARD | float64 | 0 | 0 | 306 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0704, 0.0841, 0.0976, 0.111, 0.1243 |
| AARS | float64 | 0 | 0 | 2587 | 1.5607, 2.0738, 1.5008, 2.111, 1.7698, 2.1077, 2.9672, 2.2048, 5.732, 2.7137 |
| AARS2 | float64 | 0 | 0 | 1493 | 0.9855, 0.8156, 0.7655, 0.516, 0.9486, 1.1043, 1.9184, 0.6415, 0.8639, 0.6041 |
| AARSD1 | float64 | 0 | 0 | 2520 | 5.3466, 4.8634, 4.1334, 5.2672, 5.2939, 5.8676, 3.9653, 4.8748, 3.1342, 3.8904 |
| AARSP1 | float64 | 0 | 0 | 35 | 0.0, 0.2265, 0.251, 0.0566, 0.0704, 0.189, 0.3219, 0.1635, 0.3448, 0.111 |
| AASDH | float64 | 0 | 0 | 1157 | 1.6736, 2.0566, 2.5286, 1.3448, 2.5753, 1.3334, 1.7613, 2.0772, 2.0461, 1.7908 |
| AASDHPPT | float64 | 0 | 0 | 2294 | 2.3248, 1.9411, 2.4195, 3.2585, 3.6792, 2.0, 1.86, 4.1127, 1.7312, 3.2234 |
| AASS | float64 | 0 | 0 | 1430 | 0.0, 0.0144, 0.0286, 0.0566, 0.0426, 0.0704, 0.1506, 0.0841, 0.0976, 0.1375 |
| AATBC | float64 | 0 | 0 | 462 | 0.1506, 0.1375, 0.2016, 0.189, 0.1763, 0.111, 0.275, 0.1635, 0.0841, 0.2388 |
| AATF | float64 | 0 | 0 | 2384 | 5.1379, 5.0892, 5.1522, 4.8909, 3.9411, 4.3813, 4.5435, 4.757, 5.3395, 5.0148 |
| AATK | float64 | 0 | 0 | 1189 | 0.0286, 0.0144, 0.0426, 0.0, 0.0841, 0.0566, 0.0976, 0.0704, 0.111, 0.1635 |
| AATK-AS1 | float64 | 0 | 0 | 106 | 0.0, 0.0144, 0.0286, 0.0426, 0.0566, 0.0704, 0.0976, 0.0841, 0.1506, 0.111 |
| AB015752.3 | float64 | 0 | 0 | 81 | 0.0, 0.0704, 0.0841, 0.0566, 0.111, 0.0426, 0.1243, 0.1506, 0.0976, 0.0286 |
| AB019438.66 | float64 | 0 | 0 | 148 | 0.0, 1.0215, 1.3505, 2.2898, 1.7866, 2.5874, 1.848, 1.7485, 1.2928, 1.251 |
| AB019440.50 | float64 | 0 | 0 | 270 | 0.0, 0.1635, 0.1243, 0.2869, 0.1375, 0.0704, 0.0976, 0.3561, 0.111, 0.2141 |
| AB019441.29 | float64 | 0 | 0 | 545 | 0.0, 0.6323, 0.6229, 1.0426, 0.2265, 0.7991, 0.5558, 0.4854, 0.2141, 0.4751 |
| ABALON | float64 | 0 | 0 | 527 | 0.5361, 0.3334, 0.6508, 0.3103, 0.4647, 0.6041, 0.189, 0.1763, 0.275, 0.3561 |
| ABAT | float64 | 0 | 0 | 1756 | 0.5558, 0.433, 0.3448, 0.5059, 0.6229, 0.856, 0.7049, 1.144, 1.0286, 0.757 |
| ABBA01017803.1 | float64 | 0 | 0 | 165 | 0.0286, 0.0426, 0.0841, 0.0704, 0.0566, 0.0, 0.0976, 0.0144, 0.111, 0.1243 |
| ABC12-47964100C23.1 | float64 | 0 | 0 | 72 | 0.0, 0.0286, 0.0426, 0.0566, 0.0841, 0.0144, 0.0704, 0.0976, 0.1375, 0.111 |
| ABC12-49244600F4.4 | float64 | 0 | 0 | 246 | 0.0, 0.0426, 0.0144, 0.0976, 0.0566, 0.0286, 0.0704, 0.1506, 0.1763, 0.1243 |
| ABC14-1080714F14.1 | float64 | 0 | 0 | 71 | 0.0, 0.0144, 0.1763, 0.189, 0.1635, 0.1375, 0.2016, 0.251, 0.1506, 0.2265 |
| ABC7-42391500H16.3 | float64 | 0 | 0 | 3 | 0.0, 2.5993, 1.3561 |
| ABC7-42404400C24.1 | float64 | 0 | 0 | 377 | 0.0, 0.0144, 0.0426, 0.0286, 0.0566, 0.0976, 0.0841, 0.0704, 0.111, 0.1243 |
| ABC7-42418200C9.1 | float64 | 0 | 0 | 29 | 0.0, 0.0144, 0.0286, 0.0566, 0.0426, 0.1243, 0.0704, 0.0976, 0.189, 0.111 |

(54,506 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (27 rows)</summary>

| diagnosis | count | pct |
|---|---|---|
| acute lymphoblastic leukemia | 804 | 26.55 |
| acute myeloid leukemia | 381 | 12.58 |
| glioma | 310 | 10.24 |
| osteosarcoma | 220 | 7.27 |
| neuroblastoma | 208 | 6.87 |
| wilms tumor | 138 | 4.56 |
| medulloblastoma | 118 | 3.9 |
| ependymoma | 89 | 2.94 |
| embryonal rhabdomyosarcoma | 89 | 2.94 |
| acute megakaryoblastic leukemia | 86 | 2.84 |
| Ewing sarcoma | 83 | 2.74 |
| thyroid carcinoma | 71 | 2.34 |
| alveolar rhabdomyosarcoma | 68 | 2.25 |
| rhabdoid tumor | 68 | 2.25 |
| testicular germ cell tumor | 62 | 2.05 |
| adrenocortical carcinoma | 33 | 1.09 |
| pheochromocytoma & paraganglioma | 24 | 0.79 |
| choroid plexus carcinoma | 23 | 0.76 |
| cervical & endocervical cancer | 22 | 0.73 |
| lymphoma | 22 | 0.73 |
| skin cutaneous melanoma | 21 | 0.69 |
| supratentorial embryonal tumor NOS | 19 | 0.63 |
| hepatocellular carcinoma | 17 | 0.56 |
| hepatoblastoma | 17 | 0.56 |
| synovial sarcoma | 13 | 0.43 |
| dysembryoplastic neuroepithelial tumor | 12 | 0.4 |
| breast invasive carcinoma | 10 | 0.33 |

</details>

### Numeric features

<details>
<summary>Show the table (54,564 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| 5S_rRNA | 3028 | 0.523045 | 1.32821 | 0 | 6.93652 |
| 5_8S_rRNA | 3028 | 0.00499493 | 0.117584 | 0 | 3.36877 |
| 7SK | 3028 | 0.280349 | 0.48839 | 0 | 4.49953 |
| A1BG | 3028 | 4.08197 | 1.47279 | 0.0143553 | 11.8007 |
| A1BG-AS1 | 3028 | 2.3597 | 1.1499 | 0 | 6.13914 |
| A1CF | 3028 | 0.0933788 | 0.569914 | 0 | 6.5821 |
| A2M | 3028 | 4.37722 | 3.22553 | 0 | 12.3791 |
| A2M-AS1 | 3028 | 0.88061 | 0.788949 | 0 | 4.42962 |
| A2ML1 | 3028 | 0.468387 | 0.969819 | 0 | 8.23031 |
| A2ML1-AS1 | 3028 | 0.0179018 | 0.0831122 | 0 | 1.20789 |
| A2ML1-AS2 | 3028 | 0.0095463 | 0.0718593 | 0 | 1.24489 |
| A2MP1 | 3028 | 0.166022 | 0.297231 | 0 | 4.15462 |
| A3GALT2 | 3028 | 0.118861 | 0.21414 | 0 | 2.38128 |
| A4GALT | 3028 | 1.8586 | 1.61064 | 0 | 8.16325 |
| A4GNT | 3028 | 0.0674525 | 0.191749 | 0 | 4.59395 |
| AA06 | 3028 | 0.00346761 | 0.0332499 | 0 | 0.773996 |
| AAAS | 3028 | 4.99125 | 1.27646 | 0.731183 | 7.80064 |
| AACS | 3028 | 3.0688 | 1.16492 | 0 | 7.59768 |
| AACSP1 | 3028 | 0.446592 | 1.17655 | 0 | 7.34021 |
| AADAC | 3028 | 0.21054 | 0.903346 | 0 | 9.83936 |
| AADACL2 | 3028 | 0.0156797 | 0.133278 | 0 | 4.37086 |
| AADACL2-AS1 | 3028 | 0.0239148 | 0.154377 | 0 | 3.37712 |
| AADACL3 | 3028 | 0.00589907 | 0.0380377 | 0 | 1.02857 |
| AADACL4 | 3028 | 0.046979 | 0.206217 | 0 | 3.1127 |
| AADACP1 | 3028 | 0.159499 | 0.404801 | 0 | 4.60644 |
| AADAT | 3028 | 2.03511 | 1.60789 | 0 | 7.22284 |
| AAED1 | 3028 | 2.34849 | 1.1697 | 0 | 6.27594 |
| AAGAB | 3028 | 4.09731 | 1.00178 | 0.687061 | 6.9357 |
| AAK1 | 3028 | 3.97545 | 1.30285 | 0.356144 | 8.07714 |
| AAMDC | 3028 | 3.95297 | 1.48462 | 0 | 9.72361 |
| AAMP | 3028 | 5.69599 | 1.28289 | 1.1375 | 8.06647 |
| AANAT | 3028 | 0.482676 | 0.700749 | 0 | 7.23324 |
| AAR2 | 3028 | 4.0649 | 1.07305 | 0.604071 | 7.23936 |
| AARD | 3028 | 0.334431 | 0.723838 | 0 | 8.01848 |
| AARS | 3028 | 4.871 | 1.70279 | 0.333424 | 8.64886 |
| AARS2 | 3028 | 2.68572 | 1.18471 | 0.0426443 | 5.96901 |
| AARSD1 | 3028 | 4.98533 | 1.2046 | 0.516015 | 8.06356 |
| AARSP1 | 3028 | 0.00616477 | 0.0663996 | 0 | 1.94486 |
| AASDH | 3028 | 2.43652 | 0.867408 | 0.137504 | 7.64969 |
| AASDHPPT | 3028 | 4.17413 | 1.25193 | 0.464668 | 7.33798 |
| AASS | 3028 | 2.18334 | 1.68253 | 0 | 7.04034 |
| AATBC | 3028 | 0.764865 | 0.743173 | 0 | 5.3107 |
| AATF | 3028 | 4.86084 | 0.915301 | 0.545968 | 7.83946 |
| AATK | 3028 | 1.8299 | 1.80319 | 0 | 8.85605 |
| AATK-AS1 | 3028 | 0.0987286 | 0.187772 | 0 | 2.19849 |
| AB015752.3 | 3028 | 0.058256 | 0.140765 | 0 | 1.85599 |
| AB019438.66 | 3028 | 0.118758 | 0.53044 | 0 | 5.2426 |
| AB019440.50 | 3028 | 0.204102 | 0.637001 | 0 | 7.87596 |
| AB019441.29 | 3028 | 1.14805 | 0.733795 | 0 | 4.99865 |
| ABALON | 3028 | 1.07314 | 0.706855 | 0 | 5.15947 |
| ABAT | 3028 | 3.09853 | 2.1137 | 0.0285692 | 9.43881 |
| ABBA01017803.1 | 3028 | 0.276649 | 0.29026 | 0 | 1.87184 |
| ABC12-47964100C23.1 | 3028 | 0.0353182 | 0.135791 | 0 | 2.30743 |
| ABC12-49244600F4.4 | 3028 | 0.317796 | 0.463124 | 0 | 3.488 |
| ABC14-1080714F14.1 | 3028 | 0.0420373 | 0.138891 | 0 | 2.59694 |
| ABC7-42391500H16.3 | 3028 | 0.0013063 | 0.0532722 | 0 | 2.59932 |
| ABC7-42404400C24.1 | 3028 | 0.443716 | 0.706805 | 0 | 6.09276 |
| ABC7-42418200C9.1 | 3028 | 0.00590319 | 0.0430932 | 0 | 1.25096 |
| ABC7-481722F1.1 | 3028 | 0.0200178 | 0.09177 | 0 | 1.68706 |
| ABCA1 | 3028 | 2.73954 | 1.39644 | 0.0143553 | 7.86071 |

(54,504 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| diagnosis | 1 | acute lymphoblastic leukemia | 804 | 26.55 |
| diagnosis | 2 | acute myeloid leukemia | 381 | 12.58 |
| diagnosis | 3 | glioma | 310 | 10.24 |
| diagnosis | 4 | osteosarcoma | 220 | 7.27 |
| diagnosis | 5 | neuroblastoma | 208 | 6.87 |
| donor | 1 | abfdd63893b9 | 8 | 0.26 |
| donor | 2 | 9aa14d782737 | 7 | 0.23 |
| donor | 3 | 9b0000978b38 | 6 | 0.2 |
| donor | 4 | 38f43384e3cc | 6 | 0.2 |
| donor | 5 | edcff7151030 | 3 | 0.1 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
