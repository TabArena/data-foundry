---
report_format: data-foundry-report-v2
unique_name: qsar_tid_11
container_format: 2
checksum: v2:d8f4bdc85d092edb8e945cd344153b637d017bde8fe191c01af1c4100e15c935
build:
  uuid: 01a27285-58f9-7210-913b-1392c3b3025a
  checksum: v2:d8f4bdc85d092edb8e945cd344153b637d017bde8fe191c01af1c4100e15c935
  built_at: '2026-12-14T03:07:52+00:00'
  path: qsar_tid_11/01a27285-58f9-7210-913b-1392c3b3025a
  data_foundry_version: 0.0.5
  git_sha: 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
data:
  n_rows: 5704
  n_features: 1
  dtypes:
    float64: 1
    int64: 1
    string: 1
  n_test_dataset_rows: null
task:
  target: MEDIAN_PXC50
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: first_year
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
  special_features:
    SMILES: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Expanding-window temporal splits on the year a compound first appears in
    ChEMBL 17''s human thrombin records: 9 test windows of one year (2013 back to
    2005), newest first; train is every compound first published before the window
    (Andrej, 2026-11-19). A model trained on the compounds known up to a year predicts
    the potency of the compounds that appear in the next. The use case sets no refit
    cadence, and the date gives whole years only: one year is the finest step, and
    nine whole-year windows reach the count an IID split of 5,704 compounds would
    get, all training on more than half the data; 2004 (57.5%) would be a tenth. The
    windows of 2013 (49), 2010 (106) and 2009 (105) are small and noisier. Until 2026-11-19
    five two-year windows (2004-05 to 2012-13) shipped, a length cut from the newest
    half of the 22 years. The 518 compounds of the undated PubChem BioAssay deposit
    take 2011, the year ChEMBL 9 loaded it, which puts them in the 2010-11 window.
    The scaffold-grouped split this replaces trained on same-year siblings of the
    test compounds (curation notes).'
  n_train:
    min: 3660
    max: 5655
  n_test:
    min: 49
    max: 638
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - meta_time_horizon_unit
  accepted: {}
decisions: []
---

# qsar_tid_11

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `MEDIAN_PXC50`, scored with `rmse` on temporal splits by `first_year`. 5,704 rows and 1 features. Source: OpenML (2015).

Built as `01a27285-58f9-7210-913b-1392c3b3025a` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How potent will a molecule be against one drug target?

**Use case.** In drug discovery, a medicinal chemist screens candidate molecules for activity on one protein target before making and testing them (the Meta-QSAR project builds one such model per target).

**One row.** One compound measured against human thrombin (ChEMBL target 11, CHEMBL204; ChEMBL version 17, Meta-QSAR project 2015; 5,704 compounds after the salt-form copies leave).

**Predicted.** The compound's median measured potency, as the negative log of the concentration that gives half the effect; higher means more potent.

**Known at prediction time.** The compound's chemical structure, as a SMILES string; the year it first appears in the thrombin literature orders the split but is no model input.

**What the test data stands for.** The compounds are held out by the year they first appear in the literature: nine windows of one year from 2005 to 2013, each predicted from the compounds published before it, so the test data stands for the candidates that come next.

**Our changes to the source.** We drop one row with a negative activity value, judged a data error, and 37 rows that are salt forms of a compound already in the data, replace the authors' fingerprint with the compound's structure from ChEMBL 17, add the year the compound first appears in ChEMBL 17's thrombin records, and split by that year instead of at random.

> **Use case fit: direct (the rows, features and split mirror the use case).** The structure is all a chemist has before synthesis, and the compounds of a later window stand for the candidates that come next. The activities are medians over measurements of many sources, and a tenth of them are assay limits stored as exact values.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |
| [`chembl_17_first_year.csv`](chembl_17_first_year.csv) | Read by `dataset.py`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/qsar_tid_11.md`](../../../../curation/records/qsar_tid_11.md)
- The original source: <https://www.openml.org/d/3050>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/qsar_tid_11/`. To get them:

```text
We download the dataset from OpenML to a predefined folder.

mkdir -p local-data-warehouse/qsar_tid_11/ && wget -P local-data-warehouse/qsar_tid_11/ https://www.openml.org/data/download/1674848/11.arff

The compounds' structures, for the SMILES column, come from ChEMBL 17's structure table (133,574,872 bytes, sha256 484009d05a2b1a4af714b18f76f329b69fcce806044ebcca7695efa30d58b44e); the definition cuts out this file's compounds once (chembl_17_structures_tid11.csv).

wget -P local-data-warehouse/qsar_tid_11/ https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/releases/chembl_17/chembl_17_chemreps.txt.gz

chembl_17_first_year.csv next to this file holds each compound's first publication year, extracted once from the same release's database dump (chembl_17_sqlite.tar.gz, 2,068,152,046 bytes, sha256 58432fccfd44c90443002b48b0ec9d6194b1dc11a85982d91684b2f50959d2c0; 9.4 GB unpacked) with the query in the split bullet of the curation notes. The build does not read the dump.
```

On first use, `_prepare_raw_files` writes `chembl_17_structures_tid11.csv` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/qsar_tid_11   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/qsar_tid_11   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | OpenML: https://www.openml.org/d/3050 |
| year | 2015 |
| domain | chemistry & material science |
| license | Public Domain |
| data_tags | Non-IID, Temporal |
| reference | olier2018meta |
| rows x columns | 5,704 x 3 |
| task.target | MEDIAN_PXC50 |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | first_year |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | Average root mean squared error (RMSE) with 10-fold cross-validation |
| reference | Olier et al. 2018, Meta-QSAR, Machine Learning 107:285-311, doi:10.1007/s10994-017-5685-x, Sec. 2.3 (arXiv:1709.03854) |
| definition | RMSE of MEDIAN_PXC50 (pXC50, already a -log10 scale). |

<details>
<summary>Feature types: 0 categorical, 0 string, 0 datetime, smiles `SMILES`</summary>

- categorical (0): none
- string (0): none
- datetime (0): none
- special feature `SMILES`: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{olier2018meta,
  title={Meta-QSAR: a large-scale application of meta-learning to drug design and discovery},
  author={Olier, Ivan and Sadawi, Noureddin and Bickerton, G Richard and Vanschoren, Joaquin and Grosan, Crina and Soldatova, Larisa and King, Ross D},
  journal={Machine Learning},
  volume={107},
  pages={285--311},
  year={2018},
  publisher={Springer}
}
```

</details>

## Sample rows

The first 5 of 5,704 rows of the final frame (the oldest rows: the frame is sorted by `first_year`). Cells are cut at 40 characters.

| MEDIAN_PXC50 | SMILES | first_year |
|---|---|---|
| 8.495 | CC\[C@H\](C)\[C@H\](NC(=O)\[C@@H\]1CCCN1C(=O)… | 1992 |
| 4.87 | NC(N)=NCCCC(NC(=O)\[C@@H\]1CCCN1C(=O)C(N)… | 1992 |
| 4.319 | COC(=O)C(O)\[C@H\](CCCCN=C(N)N)NC(=O)\[C@@… | 1992 |
| 9.854 | CC\[C@H\](C)\[C@H\](NC(=O)\[C@H\](CCC(=O)O)NC… | 1992 |
| 5.77 | NC(N)=NCCCC(NC(=O)\[C@@H\]1CCCN1C(=O)\[C@@… | 1992 |

## Curation notes

- The target is ChEMBL target 11, human prothrombin (thrombin, CHEMBL204), named by OpenML's original data URL.
- OpenML (uploaded 2015-10-06, creators the Meta-QSAR team) is the first publication; the Mendeley Data release
  (doi:10.17632/spwgrcnjdg.1) came in 2020 and computes the fingerprints with RDKit instead of Pipeline Pilot.
- We drop the "MOLECULE_CHEMBL_ID" column after it has served the join to the structures and the years.
- Split by the year a compound first appears in the literature (Andrej, 2026-11-11),
  in place of the scaffold-grouped split of 2026-11-01. `first_year` is the earliest year among the
  documents of the compound's human thrombin (CHEMBL204) activity records in ChEMBL 17, the release the
  Meta-QSAR data was drawn from; it orders and splits the rows but is no model input (next bullet). All 5,704
  compounds have a CHEMBL204 record there, 5,186 of them in a dated document (years 1992
  to 2013). The other 518 appear only in the one undated document, the PubChem BioAssay deposit CHEMBL1201862,
  and take 2011, the year ChEMBL 9 loaded it and the first year a modeller could have had it. The extract
  (`chembl_17_first_year.csv`, sha256 642e629da88a8a5b3bbd4e39fd059e2c8967b4e3cd3acf546a7fd7540c8475d0) was
  cut once from the release dump with
  `SELECT md.chembl_id, MIN(d.year) FROM activities a JOIN assays s ON a.assay_id = s.assay_id JOIN
  target_dictionary t ON s.tid = t.tid JOIN docs d ON a.doc_id = d.doc_id JOIN molecule_dictionary md ON
  a.molregno = md.molregno WHERE t.chembl_id = 'CHEMBL204' GROUP BY md.chembl_id`.
  Why the split changed: under the scaffold split 58% of the test compounds keep a close training analog
  (Tanimoto >= 0.7, Morgan radius 2), and 71% to 93% of those analogs were first published in the same year as
  the test compound, so the folds hold ring skeletons out but not the series of a paper, which a chemist
  screening a new candidate does not have either. Measured on all 5,704 compounds,
  on the two-year windows shipped from 2026-11-11 to 2026-11-19 (the test-windows bullet below gives today's
  one-year windows), with the recommended SMILES encoding, untuned LightGBM and random forest, RMSE
  (2026-11-11); the scaffold columns are the 3 x 3 scaffold-grouped out-of-fold scores on the same
  compounds:

  | Test window | Compounds | Earlier compounds (train) | Scaffold split: LightGBM | Random forest | Close analog | By year: LightGBM | Random forest | Close analog |
  |---|---|---|---|---|---|---|---|---|
  | 2004-05 | 633 | 3,280 | 0.844 | 0.891 | 67% | 1.502 | 1.405 | 18% |
  | 2006-07 | 598 | 3,913 | 0.800 | 0.814 | 72% | 1.049 | 1.020 | 14% |
  | 2008-09 | 290 | 4,511 | 1.038 | 1.074 | 58% | 1.184 | 1.194 | 30% |
  | 2010-11 | 744 | 4,801 | 0.804 | 0.880 | 24% | 1.248 | 1.368 | 6% |
  | 2012-13 | 159 | 5,545 | 0.812 | 0.873 | 71% | 0.894 | 1.005 | 20% |
  | all compounds | 5,704 | - | 0.868 | 0.920 | 58% | - | - | - |

  Where the difference comes from, at the same number of training compounds where the pool allows (LightGBM
  RMSE, the drawn sets averaged over 3 seeds):

  | Test window | Earlier years only (split by year) | Any year, no test scaffold | Any year, at random | Compounds published later |
  |---|---|---|---|---|
  | 2004-05 | 1.502 | 1.281 | 1.305 | 1,791 |
  | 2006-07 | 1.049 | 1.083 | 1.038 | 1,193 |
  | 2008-09 | 1.184 | 1.249 | 1.174 | 903 |
  | 2010-11 | 1.248 | 1.233 | 1.218 | 159 |
  | 2012-13 | 0.894 | 0.860 | 0.894 | 0 |

  Only the oldest window has many later compounds to learn from, and there they are worth about 0.2 RMSE;
  from 2006-07 on the three training sets score within 0.08 of each other, and in the newest two they are
  nearly the same compounds. So on this layout the scaffold split's advantage is the same-year siblings it
  keeps rather than the later papers. An earlier run on four hand-chosen windows (2004, 2005-06, 2007-08,
  2009-13), dated from today's web service with the deposit left out, pointed the same way: LightGBM 0.68 to
  0.90 by scaffold against 1.11 to 1.31 by year (2026-11-06).
  Checked on the two-year windows (2026-11-11): the task probes raise no flag (LightGBM R^2 0.350, skill
  +0.419 over the dummy and ahead of it on all five windows, random forest 0.313, selected linear 0.138,
  plain linear -0.409; spread LightGBM - linear +0.659, paired standard error 0.177). The leak probes find no
  test row with an exact feature copy in training (0.0% over the five windows) and no single feature near the
  all-feature R^2 of 0.449 (best 0.055); probe 13 reads a mild shift at the end (the mean of the newest three
  years pooled, z -3.7), which is the drift the temporal split is there for. `hidden_groups` finds no
  entity-like column under these windows (61 candidates, 0 hits; 2.6% of test rows have a near copy at
  Tanimoto 0.85, against 16.8% of all rows sitting in such a cluster).
  The potency itself is a fixed property of the compound; what moves with the year is which compounds exist,
  and with them the level of the targets (mean pXC50 6.43 up to 2003, 6.42 in 2004-05, 6.00 in 2006-07, 6.37
  in 2008-09, 5.44 in 2010-11, 5.77 in 2012-13; Spearman year against target -0.24).
- `first_year` orders and splits the rows and is no model input (`Temporal(..., time_of="label")`): it arrives
  with the target, the paper that reports the compound's potency, while a chemist screens a molecule before
  making and testing it (2026-11-12, Andrej). From 2026-11-11 to 2026-11-12 it was a feature
  as well; the probes above ran with it.
- Assay limits (Andrej, 2026-11-11): 654 targets (11.5%) sit at round limits
  (pXC50 4.30: 348, 5.00: 204, 4.00: 81, 4.70: 21); in a sample of 36 such compounds, ChEMBL holds 31 only as
  bounds (">" the top concentration tested), 3 as exact values and 2 not at all, so these are upper bounds of
  the potency stored as exact values, as in the Meta-QSAR file (LEAK-26: documented). They are the inactive
  end of the screen and stay. 306 of the 654 (47%) are compounds whose only thrombin record is the PubChem
  BioAssay deposit CHEMBL1201862: 59% of its 518 compounds sit at a limit, against 6.7% of the rest, and its
  mean potency is 5.01 against 6.36. For an inactive compound RMSE therefore rewards predicting the top
  concentration its laboratory tested rather than "inactive"; whether a compound is active, the chemist's
  decision, is unaffected. The source (Olier et al., Sec. 2.2) takes "the median of those activities falling
  in the modal log unit" and does not say how bounds were treated.
- Collection facts (Andrej, 2026-11-11): the compounds arrive over time and
  ChEMBL dates them, so the record carries `Samples: Over Time` and `Time: Dated` in place of `Samples: No
  Time Dimension`. No `Target: Revised Later`: only 5.1% of the compounds have a thrombin record from a year
  later than their first, so a median label seldom moves after the compound's first publication.
- Test windows (Andrej, 2026-11-19): one publication year each, nine windows from 2013 back
  to 2005, in place of five windows of two years (2004-05 to 2012-13): the two years came from cutting the
  newest half of the 22 years into five windows, and nothing in the use case asks for them; whole years reach
  the target of nine windows at half the data or more (splits comment).
- The file lists the compounds roughly in ChEMBL ID order, and the mean activity drifts along it (6.8 in the
  first tenth, 5.6 in the ninth), mostly the PubChem deposit at positions 70% to 90%; the file position
  follows the first year only loosely (Spearman 0.48). The frame ships sorted by `first_year` (the time
  column), so the file order is gone.
- Chemical series, as background: the scaffold-grouped split shipped from 2026-11-01 to 2026-11-11 and the
  `scaffold` column left with it, but the numbers describe the data. The Bemis-Murcko scaffolds of the
  ChEMBL 17 structures (`scaffold_groups`) are 2,529 groups for 5,704 compounds, 21 compounds without a ring
  alone, the largest group the bare benzene ring with 117 compounds (2%), 89 groups of 10 or more holding
  1,751 compounds. Counter-ions carry no ring here: stripping the 549 salts to their largest fragment changes
  no scaffold. A random split gave 79.7% of the test compounds a close training analog (Tanimoto >= 0.7,
  Morgan radius 2, 2,048 bits; median nearest 0.81), the scaffold groups 59.2% (median 0.73), and untuned
  LightGBM's RMSE rises from 0.794 to 0.920 (3 x 3 folds, 2026-11-01 run); on those scaffold splits the task
  probes raised no flag (LightGBM R^2 0.66, random forest 0.62, linear 0.48: the families still separate). Of
  the 356 fingerprint vectors that repeat (802 rows; the repeated-fingerprint bullet below), 303 lie within
  one scaffold; 53 vectors (128 rows) span two or more scaffolds, analogs whose ring systems differ in a way
  the fingerprint does not see.
- The structure ships as `SMILES` (CLEAN-24 as amended, Lennart, 2026-11-01): ChEMBL 17's SMILES in RDKit's
  canonical form (`canonical_smiles`; the 549 salts as ChEMBL records them), declared in `special_features`, so a
  benchmark encodes it as a structure and never as text; the recommended encoding is
  `data_foundry.special.chemistry.encode_smiles` (RDKit's 2D descriptors, the 166 MACCS keys and the ECFP4 counts). The source's
  1,024 FCFP6 bits leave (Lennart, 2026-11-01: "the real task here is going from smiles to a prediction, the
  bits are just one possible modelling choice by the authors"). RDKit computes the same kind of fingerprint, but
  not these columns: with its closest settings (radius 3, feature invariants, 1,024 bits) no source bit is
  matched exactly by any RDKit bit, at any position. A benchmark computes its own encoding of the structure.
  On the scaffold splits LightGBM's R^2 was 0.66 on the bits alone and 0.68 with the encoded structure added.
- Stereoisomers stay (as the repeated-fingerprint decision below): 474 rows in 217 groups share one structure
  once the stereo marks are set aside, each with its own measured potency (range within a group: median 0.45,
  up to 4.48 pXC50). The SMILES keeps the stereo marks; the recommended 2D encoding does not tell them apart.
  Under the split by year a group falls where each member's first publication year puts it: 78 of the 217
  groups hold more than one year, and 32 reach across a window boundary, so for those a training row and a
  test row differ only in their stereochemistry. No two rows share a SMILES.
- Only one row has a negative value (-6.24) and is thus extremely out-of-distribution, which is likely results from the target being log scaled in the original domain. We remove this row as it is unclear if this is a scaling or labeling error, but we judge it is in all cases a data artifact.
- Why the row may leave (CLEAN-11, CLEAN-15): a pXC50 of -6.24 is a half-effect concentration of 10^6.24 mol/L, about 1.7 million mol/L, which no substance reaches (pure water is 55 mol/L). The value is impossible, so the target is missing and the row drops. The reason is the impossible value, not CLEAN-11's clause for an extreme target in the training period only, although the compound (CHEMBL92020, first published 2002) would now fall in every window's training side; the source does not name the row.
- We do not log scale the target (it could make sense for this distribution), as the original label is already log transformed.
- Repeated fingerprints (LEAK-16 asks for a recorded decision; Lennart, 2026-10-21): 870 of 5,741 rows sit in
  387 repeated FCFP vectors (116 with the same target too), and every row has its own ChEMBL compound id. We
  traced 798 of the 870 rows in ChEMBL (the other 72 ids are no longer in ChEMBL). Most repeats are different
  compounds the fingerprint cannot tell apart: stereoisomers (179 vectors) and analogs such as F against Cl
  (125 vectors), with their own measured potency. These stay. Untuned LightGBM RMSE (5-fold, 2 seeds): random
  split 0.765, grouped on the vector 0.781, one row per vector 0.757; predicting a repeated row by its
  vector-mates' mean gives 0.798, worse than the model. Grouping on a bare fingerprint hash is barred
  (SPLIT-24) and would test whether the fingerprint resolves stereoisomers.
- We drop 37 rows that are salt forms of a compound also in the data (LEAK-19, as in qsar_oral_toxicity): two
  ChEMBL ids with one ChEMBL parent (molecule_hierarchy), the same fingerprint and nearly the same target
  (median sd 0.04 within a pair; 0.006 in the 31 pairs that make up a whole vector). The rule does not read
  the target: we keep the parent's own row (in the one pair without it, the lowest ChEMBL id). The ids are
  embedded as SALT_FORM_COPIES: the parent links come from ChEMBL's molecule_hierarchy, which neither the
  raw file nor ChEMBL 17's structure table carries.

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 time value, walking back from the newest data, newest first; train is all earlier data. The test windows by `first_year`, as listed: 2013 (49 test, 5,655 train rows); 2012 (110 test, 5,545 train rows); 2011 (638 test, 4,907 train rows); 2010 (106 test, 4,801 train rows); 2009 (105 test, 4,696 train rows); 2008 (185 test, 4,511 train rows); 2007 (308 test, 4,203 train rows); 2006 (290 test, 3,913 train rows); 2005 (253 test, 3,660 train rows).

Expanding-window temporal splits on the year a compound first appears in ChEMBL 17's human thrombin records: 9 test windows of one year (2013 back to 2005), newest first; train is every compound first published before the window (Andrej, 2026-11-19). A model trained on the compounds known up to a year predicts the potency of the compounds that appear in the next. The use case sets no refit cadence, and the date gives whole years only: one year is the finest step, and nine whole-year windows reach the count an IID split of 5,704 compounds would get, all training on more than half the data; 2004 (57.5%) would be a tenth. The windows of 2013 (49), 2010 (106) and 2009 (105) are small and noisier. Until 2026-11-19 five two-year windows (2004-05 to 2012-13) shipped, a length cut from the newest half of the 22 years. The 518 compounds of the undated PubChem BioAssay deposit take 2011, the year ChEMBL 9 loaded it, which puts them in the 2010-11 window. The scaffold-grouped split this replaces trained on same-year siblings of the test compounds (curation notes).

9 repeat(s) x 1 fold(s) with seed 4267; train 3,660 to 5,655 rows, test 49 to 638 rows. Prediction horizon: 1 years. The time column `first_year` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 5655 | 49 | 1992 | 2012 | 2013 | 2013 |
| 1 | 0 | 5545 | 110 | 1992 | 2011 | 2012 | 2012 |
| 2 | 0 | 4907 | 638 | 1992 | 2010 | 2011 | 2011 |
| 3 | 0 | 4801 | 106 | 1992 | 2009 | 2010 | 2010 |
| 4 | 0 | 4696 | 105 | 1992 | 2008 | 2009 | 2009 |
| 5 | 0 | 4511 | 185 | 1992 | 2007 | 2008 | 2008 |
| 6 | 0 | 4203 | 308 | 1992 | 2006 | 2007 | 2007 |
| 7 | 0 | 3913 | 290 | 1992 | 2005 | 2006 | 2006 |
| 8 | 0 | 3660 | 253 | 1992 | 2004 | 2005 | 2005 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows qsar_tid_11`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 2013 - 2013 | 49 | 0.991 | mean 6.074, median 6.219, p10 4.844, p90 7.108 | mean 6.237, median 5.886, p10 4.319, p90 8.523 | nan |  | nan |
| 1 | 2012 - 2012 | 110 | 0.972 | mean 5.634, median 5.128, p10 4.08, p90 7.785 | mean 6.249, median 5.903, p10 4.353, p90 8.538 | nan |  | nan |
| 2 | 2011 - 2011 | 638 | 0.86 | mean 5.369, median 4.398, p10 4.301, p90 7.567 | mean 6.363, median 6.017, p10 4.678, p90 8.602 | nan |  | nan |
| 3 | 2010 - 2010 | 106 | 0.842 | mean 5.868, median 5.222, p10 4.504, p90 8.604 | mean 6.374, median 6.036, p10 4.678, p90 8.602 | nan |  | nan |
| 4 | 2009 - 2009 | 105 | 0.823 | mean 5.91, median 5.721, p10 4.481, p90 7.524 | mean 6.384, median 6.046, p10 4.678, p90 8.62 | nan |  | nan |
| 5 | 2008 - 2008 | 185 | 0.791 | mean 6.635, median 6.444, p10 4.346, p90 9.067 | mean 6.374, median 6.027, p10 4.678, p90 8.58 | nan |  | nan |
| 6 | 2007 - 2007 | 308 | 0.737 | mean 5.849, median 5.624, p10 4.534, p90 7.37 | mean 6.412, median 6.092, p10 4.692, p90 8.638 | nan |  | nan |
| 7 | 2006 - 2006 | 290 | 0.686 | mean 6.159, median 6, p10 4.511, p90 7.796 | mean 6.431, median 6.097, p10 4.699, p90 8.699 | nan |  | nan |
| 8 | 2005 - 2005 | 253 | 0.642 | mean 6.79, median 6.501, p10 5, p90 9.178 | mean 6.406, median 6.056, p10 4.678, p90 8.638 | nan |  | nan |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `meta_time_horizon_unit`: `time_horizon_unit='years'` implies calendar time, but `time_on='first_year'` has dtype int64, so the horizon cannot be cross-checked. (hint: Declare what one step of the time column counts, `Temporal(..., time_unit=...)`, so the horizon can be cross-checked.)

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| MEDIAN_PXC50 | float64 | 0 | 0 | 1379 | 4.301, 5.0, 5.301, 5.398, 4.0, 4.959, 4.678, 5.602, 4.523, 6.0 |
| first_year | int64 | 0 | 0 | 22 | 2003, 2011, 1999, 1998, 2000, 2002, 2004, 2007, 2006, 2005 |
| SMILES | string | 0 | 0 | 5704 | C\[C@@\]1(CO)C\[C@@H\](C(=O)NCc2ccc(C(=N)N)cc2)n2c1c(Cl)nc(NC1CCC1)c2=O, CC\[C@H\](C)… |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.688 | 0.283 | 2.36 | 0.057 | log | 37459.9 | 37137.6 | lognormal |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| first_year | 5704 | 2003.33 | 4.73545 | 1992 | 2013 |
| MEDIAN_PXC50 | 5704 | 6.23526 | 1.53636 | 3.495 | 11 |

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| SMILES | 1 | C\[C@@\]1(CO)C\[C@@H\](C(=O)NCc2ccc(C(=N)N)cc2)n2c1c(Cl)nc(NC1CCC1)c2=O | 1 | 0.02 |
| SMILES | 2 | CC\[C@H\](C)\[C@H\](NC(=O)\[C@@H\]1CCCN1C(=O)\[C@H\](CCC(=O)O)NC(=O)\[C@H... | 1 | 0.02 |
| SMILES | 3 | NC(N)=NCCCC(NC(=O)\[C@@H\]1CCCN1C(=O)C(N)Cc1cccc2ccccc12)C(=O)CCC(... | 1 | 0.02 |
| SMILES | 4 | COC(=O)C(O)\[C@H\](CCCCN=C(N)N)NC(=O)\[C@@H\]1CCCN1C(=O)\[C@H\](N)Cc1c... | 1 | 0.02 |
| SMILES | 5 | CC\[C@H\](C)\[C@H\](NC(=O)\[C@H\](CCC(=O)O)NC(=O)\[C@H\](CCC(=O)O)NC(=O)... | 1 | 0.02 |

## Build

| field | value |
|---|---|
| uuid | 01a27285-58f9-7210-913b-1392c3b3025a |
| checksum | v2:d8f4bdc85d092edb8e945cd344153b637d017bde8fe191c01af1c4100e15c935 |
| built_at | 2026-12-14T03:07:52+00:00 |
| path | qsar_tid_11/01a27285-58f9-7210-913b-1392c3b3025a |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
