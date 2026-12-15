---
report_format: data-foundry-report-v2
unique_name: ready_biodegradability_huang_zhang
container_format: 2
checksum: v2:4481545413a1c6af72a6343879b3f62192da791fa7983517f1fa505f3eb5ccdb
build:
  uuid: 01a272c1-4429-7d28-8a64-6fe8a76664d8
  checksum: v2:4481545413a1c6af72a6343879b3f62192da791fa7983517f1fa505f3eb5ccdb
  built_at: '2026-12-14T04:13:23+00:00'
  path: ready_biodegradability_huang_zhang/01a272c1-4429-7d28-8a64-6fe8a76664d8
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
raw_files:
  class_all.csv: 428fb480260301f054fae588e768f3ed33397b5cad4d4bc8ae8dc7459a60b121
  iuclid_echa.csv: 4502fae3312b8a73229714ed90bc9ef59d0b8a4dab99b6a3d54f3402b22f8720
data:
  n_rows: 5714
  n_features: 1
  dtypes:
    category: 1
    string: 2
  n_test_dataset_rows: null
task:
  target: Biodegradable
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: Biodegradable
  time_on: null
  group_on: scaffold
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 4329
    test_groups_per_fold:
      min: 1430
      max: 1456
  special_features:
    SMILES: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped splits on the Bemis-Murcko scaffold of the compound (the structure
    without common salts and solvents): all chemicals of one series stay on one side,
    so a model predicts chemicals of a series it has not seen; chemicals without a
    ring (36.1%), and those whose only skeleton is the bare benzene ring (17.2%),
    are held out one by one, so for those two groups the split is a draw. Chemicals
    with similar but not identical scaffolds can be on both sides: 19.0% of the test
    chemicals still have a training chemical at Tanimoto 0.7 or more, against 21.4%
    under a random split; by part, 6.2% of the chemicals that sit in a series, 16.3%
    of the bare-benzene ones and 36.9% of the ring-less ones, where a random split
    of everything leaves 34.7%. What that costs is measured: 0.861 ROC AUC on ring-less
    test rows with a close training analogue against 0.837 on those without.'
  n_train:
    min: 3613
    max: 3922
  n_test:
    min: 1792
    max: 2101
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    meta_license_unknown: 'The article states no licence for the supporting information
      that holds the data, and the repository the file is copied from is GPL-3.0 for
      its code, which does not govern the data it redistributes, so no licence can
      be declared. Accepted as on qsar_biodeg (2026-11-02): noted, not blocking, and
      to be regularised before the data ships outside the group (Andrej, 2026-11-25).'
decisions:
- Structures that are not the substance the row is about
- Copies of one compound
---

# ready_biodegradability_huang_zhang

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `Biodegradable`, scored with `roc_auc` on grouped splits by `scaffold`. 5,714 rows and 1 features. Source: Other (2022).

Built as `01a272c1-4429-7d28-8a64-6fe8a76664d8` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Does a chemical reach 60% degradation in a 28-day aerobic screening test (70% where the method follows dissolved organic carbon), judging from its structure?

**Use case.** For example, a producer or a registrant screens a chemical's structure before commissioning a ready-biodegradability test, which runs at least 28 days and costs thousands of dollars, or a regulator ranks registered chemicals for a persistence assessment.

**One row.** One chemical with a ready-biodegradability result, from Huang and Zhang's ClassDataset_all: 4,389 chemicals read off screening-test records and 1,325 compiled from the literature (5,714 of their 6,139, after copies of one compound are resolved).

**Predicted.** Whether the chemical passes the standard test, that is at least 60% degradation in 28 days (70% where the method follows dissolved organic carbon); 33.8% do.

**Known at prediction time.** The chemical's structure, as a SMILES string.

**What the test data stands for.** Whole chemical series are held out: chemicals that share a ring skeleton stay on one side, so a test chemical of a series belongs to a family the model has not seen. Chemicals without a ring and those whose only skeleton is a bare benzene ring, half the set, are held out one by one, so for them the split is a draw.

**Our changes to the source.** We ship the structure in place of the pKa and speciation columns the copy adds, put ECHA's own structure on the 19 chemicals whose dossier contradicts the one published, drop the chemicals whose structure carries both classes, and split by chemical series instead of at random.

> **Use case fit: direct (the rows, features and split mirror the use case).** The structure is all a screener has before the test, and a held-out series stands for a family not yet tested. The label is the day-28 reading and leaves out the 10-day window the OECD 301 series requires before a chemical counts as readily biodegradable: on the quarter of the chemicals a REACH export reaches, the registrants' own conclusion turns 89 of 779 positives negative, 1.6% of all rows.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/ready_biodegradability_huang_zhang.md`](../../../../curation/records/ready_biodegradability_huang_zhang.md)
- The original source: <https://doi.org/10.1021/acs.est.2c01764>
- A copy (Körner et al. 2024, datasets/external_data/class_all.csv and datasets/iuclid_echa.csv): <https://github.com/pkoerner6/Prediction-of-Aerobic-Biodegradability-of-Organic-Chemicals>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/ready_biodegradability_huang_zhang/`. To get them:

```text
mkdir -p local-data-warehouse/ready_biodegradability_huang_zhang && wget -O local-data-warehouse/ready_biodegradability_huang_zhang/class_all.csv https://raw.githubusercontent.com/pkoerner6/Prediction-of-Aerobic-Biodegradability-of-Organic-Chemicals/main/datasets/external_data/class_all.csv && wget -O local-data-warehouse/ready_biodegradability_huang_zhang/iuclid_echa.csv https://raw.githubusercontent.com/pkoerner6/Prediction-of-Aerobic-Biodegradability-of-Organic-Chemicals/main/datasets/iuclid_echa.csv

class_all.csv (2,242,462 bytes), sha256
428fb480260301f054fae588e768f3ed33397b5cad4d4bc8ae8dc7459a60b121 (downloaded 2026-11-25)

iuclid_echa.csv (6,517,235 bytes), sha256
4502fae3312b8a73229714ed90bc9ef59d0b8a4dab99b6a3d54f3402b22f8720 (downloaded 2026-11-25)

pubs.acs.org refuses a command-line download of the article's supporting information (403), which is where
the data files are, so the file comes from Körner et al.'s repository, which redistributes Huang and Zhang's
three classification sets with pKa and speciation columns added. The article itself is readable: the
accepted manuscript is free at https://par.nsf.gov/servlets/purl/10350359, and every sentence quoted below
was checked against it on 2026-11-25.

The second file is Körner et al.'s own export of the ECHA registration dossiers. No row of it ships: it is
read for ECHA's molecular formula, molecular weight and structure per CAS number, which adjudicate the rows
whose structure is not the substance they are about (curation_comments).
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `class_all.csv` | Körner et al. 2024, datasets/external_data/class_all.csv and datasets/iuclid_echa.csv | 2,242,462 |  | `428fb480260301f0` |
| `iuclid_echa.csv` | Körner et al. 2024, datasets/external_data/class_all.csv and datasets/iuclid_echa.csv | 6,517,235 |  | `4502fae3312b8a73` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/ready_biodegradability_huang_zhang   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/ready_biodegradability_huang_zhang   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1021/acs.est.2c01764 |
| year | 2022 |
| domain | chemistry & material science |
| license |  |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | huang2022classification |
| copy: Körner et al. 2024, datasets/external_data/class_all.csv and datasets/iuclid_echa.csv | GitHub (2024): https://github.com/pkoerner6/Prediction-of-Aerobic-Biodegradability-of-Organic-Chemicals; license: GPL-3.0 |
| rows x columns | 5,714 x 3 |
| task.target | Biodegradable |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | grouped_non_iid |
| task.stratify_on | Biodegradable |
| task.group_on | scaffold |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Huang and Zhang evaluate their classifiers 'based on different matrices, including accuracy, sensitivity, specificity, balanced accuracy, ROC AUC, and f_1' and report all six side by side (85.6, 90.3, 80.4, 85.4, 91.8 and 85.1%) without naming the one that decides, so no metric is one deliberate choice (MET-5); their threshold metrics fix no threshold and no costs (MET-6), and Körner et al. 2024 rank by balanced accuracy, equally unfixed. Original rejected: balanced accuracy. roc_auc is the binary fallback, as on qsar_biodeg. |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime, smiles `SMILES`</summary>

- categorical (1): `Biodegradable`
- string (0): none
- datetime (0): none
- special feature `SMILES`: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{huang2022classification,
  title={Classification and Regression Machine Learning Models for Predicting Aerobic Ready and
         Inherent Biodegradation of Organic Chemicals in Water},
  author={Huang, Kuan and Zhang, Huichun},
  journal={Environmental Science \& Technology},
  volume={56},
  number={17},
  pages={12755--12764},
  year={2022},
  publisher={American Chemical Society},
  doi={10.1021/acs.est.2c01764}
}
```

</details>

## Sample rows

The first 5 of 5,714 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| Biodegradable | SMILES | scaffold |
|---|---|---|
| No | CCN(CC)c1ccc(/N=N/c2c(Br)cc(\[N+\](=O)\[O-… | c1ccc(N=Nc2ccccc2)cc1 |
| Yes | CCCCC(CC)C(=O)\[O-\].CCCCC(CC)C(=O)\[O-\].\[… | single: CCCCC(CC)C(=O)\[O-\].CCCCC(CC)C(=… |
| Yes | O=S(\[O-\])CO.O=S(\[O-\])CO.\[Zn+2\] | single: O=S(\[O-\])CO.O=S(\[O-\])CO |
| No | CS(=O)(=O)c1nccc(Cl)n1 | c1cncnc1 |
| No | C=Cc1ccc(Cl)cc1 | single: C=Cc1ccc(Cl)cc1 |

## Curation notes

We start with class_all.csv from Körner et al.'s repository, which carries Huang and Zhang's ClassDataset_all.

- Prediction point: a chemical with no ready-biodegradability result, before a test is commissioned. The only
  input is the structure, which exists before any test, so no feature here is recorded after that moment.
  Huang and Zhang give the same reason for the models (Introduction): "As most experimental tests normally
  last at least 28 days, the cost for testing a sample commonly falls in the range of 3000-8000 USD or more",
  and they publish the models as free online predictors for new structures.
- The file is ClassDataset_all: ClassDataset_original (4,593 chemicals, the classification reading of the
  authors' own regression records, collected "mainly ... using the eChem portal" at reliability 1 and 2) and
  ClassDataset_external (1,546 chemicals "compiled from the literature because it would be meaningful to
  validate our models using data from a different source"). Its counts and balance are the paper's:
  "ClassDataset_original (4593 records), ClassDataset_external (1546 records), and ClassDataset_all (6139
  records) all have around 65% of negative (0s, NRB) and 35% of positive (1s, RB) records".
- The label is a reading of the test result, not a column of the source: the ready endpoint at day 28 with at
  least 60% degradation, 70% where the method follows dissolved organic carbon ("the DOC-based standard
  methods usually set a threshold of 70% (not 60% for other principles) to classify the ready
  biodegradability"). Rebuilding that reading from the authors' regression workbook reproduces 4,482 of the
  4,591 classes of ClassDataset_original that match by CAS number (97.6%; a majority or a mean over a
  chemical's repeat tests reaches 98.2%), measured 2026-11-25. So the published class is that reading, and it
  ships as published. The 28-day ready records behind it run over the whole OECD 301 series and its EU
  equivalents (301 F 24.6%, 301 B 23.4%, 301 C 22.5%, 301 D 17.2%, 310 2.7%, 301 A and 301 E 2.6% each, EU
  Method C.4 in its four variants 4.4%); the paper treats them as one protocol, since the guidelines "were
  originally designed to be equivalent except that they can handle chemicals with different physicochemical
  properties".
- The label pools those protocols, and they do not pass the same chemicals: of the 6,130 28-day ready
  records, the pass rate is 27.2% under 301 C, 37.6% under 301 D, 38.8% under 301 F, 40.5% under 301 B,
  40.9% under 301 E, 46.6% under 301 A and 52.7% under 310; 688 chemicals were tested under more than one
  guideline and 26.9% of them get opposite calls, against 13.3% disagreement among the 181 chemicals with
  repeats under one guideline (measured 2026-11-25). The source drops the conditions on purpose, "to expand
  the application of this study to when only binary classification is needed (an industry norm) without
  specifying the experimental conditions and reaction time", and that pooled call is the task here; its own
  regression predictor, a task of its own, is the version that takes the guideline as an input. The sibling
  qsar_biodeg is 301 C alone, the strictest of them.
- The structure ships as `SMILES` (CLEAN-24 as amended, Lennart, 2026-11-01), in RDKit's canonical form
  (`canonical_smiles`; every fragment and the stereochemistry as published), declared in `special_features`, so
  a benchmark encodes it as a structure and never as text; the recommended encoding is
  `data_foundry.special.chemistry.encode_smiles` (RDKit's 2D descriptors, the 166 MACCS keys and the ECFP4 counts).
  All 6,139 SMILES parse with the pinned RDKit.
- The `pka_*` and `α_*` columns leave: Körner et al. computed them from the structure with MolGpKa
  (`add_pka_values.py` in their repository), one modelling choice of the structure, as the Dragon descriptors
  did on qsar_biodeg and the other QSAR siblings (CLEAN-24). `name`, `name_type` and `cas` are identifiers
  (CLEAN-21), and the 1,546 literature rows carry no CAS number at all; `source`, which names the part a row
  comes from, is provenance of the compilation rather than a property of the chemical (CLEAN-22). The three
  dossier columns joined on from the ECHA export are read in `_clean` and leave with them.
- Structures that are not the substance the row is about (PROV-13, Andrej's decision of 2026-11-25): the
  compilation's identifiers and its structures were retrieved separately, and Körner et al. report mismatched
  chemical identifiers in it. ECHA's own dossiers adjudicate the rows that carry a CAS number: their export
  gives one molecular formula and one molecular weight for 2,764 registered substances, and the two always
  agree with each other, the weight being computed from the formula, so what decides a row is the
  disagreement with the shipped structure. It reaches 1,901 of the 6,139 rows (31.0%), and 34 of those
  (1.8%) carry a structure that is neither the composition ECHA's formula gives nor, once salts and repeated
  fragments are resolved, the substance ECHA's own structure draws, and whose weight is more than 0.5 from
  ECHA's: 2,2-bis(methylthio)propane is drawn as a fluorophenyl thiourea sulfonamide, a trimethoxysilyl
  sorbate as phenothiazine, a difluorophenyl isoxazole as chlorobenzene. 19 of them take ECHA's structure,
  which is where the dossier's own structure parses and has the composition its formula gives; the other 15
  keep the structure as published, 11 of them because the dossier carries no structure at all and 4 because
  its structure contradicts its own formula. A row the repair cannot reach but the file contradicts by
  itself leaves: 4 rows name a carbon skeleton (limonene, an azo dye, a zinc neodecanoate, a
  butylpyridinium aluminate) and hold no carbon at all, being drawn as calcium oxide, sodium sulfate, zinc
  sulfate and ammonium aluminium sulfate. What is not done here, for its scale: the 270 of 3,767 shared CAS
  numbers whose structure differs from Körner et al.'s own curated one, which would be an adjudication of
  its own, and the 1,546 literature rows, which carry no CAS number to adjudicate by.
- Copies (LEAK-19, LEAK-20): the key is the compound as a 2D encoding sees it - the structure without
  RDKit's list of common salts and solvents (`FragmentRemover`: halides, metal ions, water, sulfate, ammonia
  and others; organic counter-ions stay) and without stereochemistry, read as the connectivity block of its
  InChIKey, which holds a stripped salt's anion, a protonated amine and a tautomer together with the neutral
  form another row writes (the house key for molecules, as on qsar_oral_toxicity). It runs on the repaired
  structures, after the 4 rows above have left. 723 of the structures hold more than one fragment, and 581 of
  them lose something to the remover. 332 compounds occur in more than one row (708 rows), 110 of them found
  only by the InChIKey step. 45 compounds (107 rows) carry both classes and are dropped whole: 25 are one
  structure already to the stereo-free SMILES, and the other 20 are a salt and its free form, two salts of
  one acid, or a tautomer pair, that the sources read differently. Of the 287 compounds that agree, the
  first row is kept (314 rows dropped). 5,714 chemicals remain, 33.8% readily biodegradable against 34.9%
  before, 4,389 of them from the original part and 1,325 from the literature one. The two parts share no
  exact structure, but 210 compounds of the literature part (212 rows) are a chemical of the first part
  under this key, 23 of them carrying both classes; the rule above settles them with the rest.
- What the key does not merge: the number of organic fragments is part of it, so a sodium and a zinc
  dithiocarbamate, or a mono- and a di-salt of one acid, stay apart, and the InChI code normalises a
  removable proton but not a carbanion, so chloro(propan-2-yl)magnesium stays apart from the alkane. All 110
  clusters the InChIKey step adds were read by name on 2026-11-25: every one is a salt beside its free acid,
  a salt written ionically beside the same salt written covalently, a zwitterion beside its neutral form, or
  a tautomer pair. 8 CAS numbers still name two rows each (16 rows, 2 of them with both classes), where the
  two rows are written as different substances; the record weighs a CAS step against them.
- Anomaly: a chemical tested several times with conflicting results keeps the one class the source chose. 209
  of the 4,966 chemicals with a 28-day ready test in the authors' regression workbook (4.2%) have at least one
  test on each side of the threshold (measured 2026-11-25). This is the noise of the screening test itself,
  which the source resolved before publishing a class; Körner et al.'s curated sets drop such chemicals
  instead, which removes the hard cases rather than the ambiguity (TP-6), so the class as published stays.
- Note: the label reads the test at day 28 and ignores the 10-day window that the OECD 301 series requires
  before a regulator calls a chemical readily biodegradable. In Körner et al.'s own REACH export 505 of the
  6,035 ready records that carry a conclusion read "readily biodegradable, but failing 10-day window". That
  export reaches 1,631 of the chemicals shipped here by CAS number (28.5%), agreeing with the class on 91.5%
  of them, and its conclusions would turn 89 of their 779 positives negative (11.4%, 1.6% of all chemicals
  here; measured 2026-11-25). The gap is uneven: 1.4% of the 301 C records called readily biodegradable
  carry the flag, against 13.1% to 22.6% under 301 B, D, E, F and 310, and the guideline is not a column
  here. It covers a quarter of the set, so taking it would mean two different labels in one target column,
  and the day-28 reading stays for every chemical.
- Not read from the repository: `class_original.csv` and `class_external.csv` (the two parts of this file),
  `Huang_Zhang_RegressionDataset.xlsx` (12,750 test records with the percent degraded, the guideline and the
  duration: the authors' regression task, a task of its own, read here only to check the label and the test
  mix), the three curated sets under `datasets/curated_data/` (Körner et al.'s own compilation, built from
  their ECHA export with Lunghini et al. 2020's set concatenated onto it rather than cut out of this file,
  and weighed against it in the record), `chemical_speciation.xlsx` (the hand-checked species at pH 7.4 behind the dropped speciation
  columns), `substance_file.xlsx` (the example notebook's input) and
  `reach_study_results/RegisteredSubstances_organic6.pkl` (the raw pull behind `iuclid_echa.csv`). None of
  them holds a chemical of Huang and Zhang's series that this file does not. The primary release, the
  article's supporting information, could not be listed at all (403), so this list is of the copy.
- Split (SPLIT-31, SPLIT-36, leaf L-FAMILY.key): grouped on the Bemis-Murcko scaffold of the compound, the
  structure without common salts and solvents (`scaffold_groups`): 4,329 groups, 4,009 chemicals alone (2,061
  without a ring, 36.1%, 980 whose only skeleton is the bare benzene ring, 17.2%, which holds more than a
  tenth of the set and is therefore no series, and 968 with a scaffold no other chemical here has) and 320
  series of 2 to 103 chemicals. No other scaffold reaches a tenth, the largest series being cyclohexane with
  1.8% of the chemicals. Under the groups 19.0% of the test chemicals have a training chemical at Tanimoto
  0.7 or more (Morgan radius 2, 2,048 bits, on the compound; median nearest 0.520), against 21.4% under a
  random split (0.545), measured over 3 folds on 2026-11-25. The source split at random and reports that
  "higher similarities among the training, validation, and test datasets always gave better model
  performance", so its published figures say nothing about this split (SPLIT-5).
- What the grouping buys, and where it buys nothing: the close-analogue share is 6.2% for the chemicals that
  sit in a series, 16.3% for the bare-benzene ones and 36.9% for the ring-less third, which is the
  analogue-dense part of the set (homologous series of acids, alcohols, glycol ethers and surfactants) and
  is split at random, where a random split of everything leaves it 34.7%. The consequence is measured:
  untuned LightGBM on the recommended encoding scores 0.861 on ring-less test rows that have a close
  training analogue and 0.837 on those that do not. Holding the bare-benzene chemicals out as one family
  instead, which the rule above forbids, would cost 0.042 ROC AUC on those rows (0.849 against 0.890) and
  0.010 on the task (0.878 against 0.888), all measured on 2026-11-25.
- Note: the raw file is ordered by chemistry, not by a clock. Neighbouring rows share a ring skeleton in 9.6%
  of the pairs against 2.8% after a shuffle, and share a class in 66.4% against 54.6%, which is why the class
  rate swings between a fifth and a half from one tenth of the file to the next without a trend (the rank
  correlation of the class with the position is -0.04 in each part). The rows are shuffled before the split
  and nothing of the order ships; the grouping holds out the series the order lines up.
- Note: this set covers qsar_biodeg, which carried Mansouri et al.'s 1,055 chemicals from Japan's testing
  programme. 1,001 of those 1,055 (94.9%) are here as one compound, 972 of them (97.1%) with the same class
  (measured 2026-11-25 on the key above). qsar_biodeg was retired on 2026-11-26 as a `Duplicate` of this set
  (PROV-6, Andrej): its chemicals are a near-complete cut of the same registry data at the same classes. Its
  label was not the same label on fewer chemicals: it was OECD 301 C alone, where the pass rate is 27.2%
  against 33.8% here, while this label pools seven protocols.
- Note on the rows themselves: 147 chemicals (2.57%) are substances of more than one organic component
  (rosin salts, hydrocarbon reaction masses, polyvalent metal resinates; 43 of three components or more, up
  to 368 heavy atoms), whose encoding sums the descriptors over the components, so for them the feature
  vector describes the mixture rather than a molecule; their pass rate is 0.408 against 0.338 overall. They
  stay, because a registrant does commission this test for such substances. 4 chemicals (0.07%) hold no
  carbon at all, and all four are inorganic by their own name (three borates and sodium chlorate): the
  remover would empty them, so they keep their structure as published, and they are their own group. The
  four carbon-free rows whose name is organic left above.
- Time basis: UnseenGroup: The source builds a screen for chemicals nobody has tested: its reason is the cost and the length of the test itself, and it ships free online predictors that take a structure. Its question is a chemical from outside the collection, not the collection's next entry, so the scaffold split stands (SPLIT-37, the source's scope). No date is in the data: neither this file, nor the authors' regression workbook, nor Körner et al.'s REACH export carries a test or dossier date, and the eChem portal links each record to a dossier page that was not read. The CAS number is a coarse order of first registration and covers 76.8% of the rows; along it the readily biodegradable share falls from 45.0% in the oldest fifth to 18.4% in the newest (Spearman -0.172), but holding out the newest 30% of those rows scores 0.864 ROC AUC against 0.880 for a random and 0.869 for a scaffold-grouped split of the same rows (measured 2026-11-25), so the order costs little beyond what the scaffold split already asks, and a registration number dates the substance rather than the test, so no temporal option is given up. The split therefore cannot test whether the chemicals registered later are labelled differently from those already in the catalogue.

## Splits

Repeated 3-fold cross-validation keeping each group of `scaffold` whole (shuffled group k-fold, a new draw per repeat), stratified on `Biodegradable`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 5,714 rows (SPLIT-33).

Grouped splits on the Bemis-Murcko scaffold of the compound (the structure without common salts and solvents): all chemicals of one series stay on one side, so a model predicts chemicals of a series it has not seen; chemicals without a ring (36.1%), and those whose only skeleton is the bare benzene ring (17.2%), are held out one by one, so for those two groups the split is a draw. Chemicals with similar but not identical scaffolds can be on both sides: 19.0% of the test chemicals still have a training chemical at Tanimoto 0.7 or more, against 21.4% under a random split; by part, 6.2% of the chemicals that sit in a series, 16.3% of the bare-benzene ones and 36.9% of the ring-less ones, where a random split of everything leaves 34.7%. What that costs is measured: 0.861 ROC AUC on ring-less test rows with a close training analogue against 0.837 on those without.

3 repeat(s) x 3 fold(s) with seed 4267; train 3,613 to 3,922 rows, test 1,792 to 2,101 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 3847 | 1867 |
| 0 | 1 | 3689 | 2025 |
| 0 | 2 | 3892 | 1822 |
| 1 | 0 | 3922 | 1792 |
| 1 | 1 | 3893 | 1821 |
| 1 | 2 | 3613 | 2101 |
| 2 | 0 | 3718 | 1996 |
| 2 | 1 | 3881 | 1833 |
| 2 | 2 | 3829 | 1885 |

## Group structure

One group is a chemical series: the chemicals whose structure, without common salts and solvents, shares one Bemis-Murcko scaffold (ring systems and the chains linking them; Bemis and Murcko 1996), computed with RDKit. A chemical without a ring (36.1%) is a group of its own, and so is one whose only skeleton is the bare benzene ring (17.2%), which holds more than a tenth of the set and is no series (SPLIT-31). A producer or a registrant screens a chemical that has not been tested, often one of a series nobody has measured, which is why Huang and Zhang open with the cost of the test and publish predictors for new structures; so whole series are held out. Each row is one prediction, made from the chemical's structure alone.

| field | value |
|---|---|
| group column | `scaffold` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 4,329 |
| rows per group (min / median / max) | 1 / 1.0 / 103 |
| largest group | 1.8% of the rows |
| test groups per fold | 1,430 to 1,456 |
| groups of two or more rows with a single label | 69.7% |
| label variance explained by the group | 0.87 (shuffled groups: 0.76) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. Structures that are not the substance the row is about

A row carries a structure that is not the substance its CAS number names: the compilation's identifiers and structures were retrieved separately, and Körner et al. 2024 report mismatches between them. ECHA's own registration dossiers, exported in the same release, give a molecular formula, a molecular weight and a structure per CAS number. Where the formula and the weight agree with each other and both disagree with the shipped structure, the structure is replaced by ECHA's own, and where the row's own name states a carbon skeleton its structure does not have, the row is dropped (PROV-13, the curator's decision of 2026-11-25). 34 of the 1,901 rows ECHA reaches are contradicted, 19 of them repaired and 15 kept as published, the dossier holding no usable structure; 4 rows leave on their own name.

| index | rows |
|---|---|
| all | 6139 |
| a CAS number ECHA registers | 1901 |
| a structure ECHA's dossier contradicts | 34 |
| repaired from the dossier | 19 |
| dropped, the name contradicting the structure | 4 |

### 2. Copies of one compound

A chemical appears in several rows as a salt, as a charged or a protonated form, as a tautomer, as a stereoisomer or in both parts of the compilation. The key is the InChIKey connectivity block of the structure without common salts, solvents and stereochemistry, which is what a 2D encoding sees: a compound carrying both classes is dropped whole (LEAK-20), and of the rest one row is kept (LEAK-19). 6,135 rows become 5,714, and the readily biodegradable share moves from 0.349 to 0.338.

| index | compounds | rows |
|---|---|---|
| all | 5759 | 6135 |
| in more than one row | 332 | 708 |
| with both classes | 45 | 107 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `meta_license_unknown`: The article states no licence for the supporting information that holds the data, and the repository the file is copied from is GPL-3.0 for its code, which does not govern the data it redistributes, so no licence can be declared. Accepted as on qsar_biodeg (2026-11-02): noted, not blocking, and to be regularised before the data ships outside the group (Andrej, 2026-11-25).

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| Biodegradable | category | 0 | 0 | 2 | No, Yes |
| SMILES | string | 0 | 0 | 5714 | O=C(CCc1ccc(O)cc1)Nc1ccccc1C(=O)\[O-\], CCN(CC)c1ccc(/N=N/c2c(Br)cc(\[N+\](=O)\[O-\])… |
| scaffold | string | 0 | 0 | 4329 | C1CCCCC1, c1ccc(Cc2ccccc2)cc1, c1ccc2ccccc2c1, c1ccncc1, c1ccc(-c2ccccc2)cc1, c… |

### Target distribution

| Biodegradable | count | pct |
|---|---|---|
| No | 3781 | 66.17 |
| Yes | 1933 | 33.83 |

### Numeric features

No numeric features to summarize.

### Categorical features

<details>
<summary>Show the table (12 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Biodegradable | 1 | No | 3781 | 66.17 |
| Biodegradable | 2 | Yes | 1933 | 33.83 |
| SMILES | 1 | O=C(CCc1ccc(O)cc1)Nc1ccccc1C(=O)\[O-\] | 1 | 0.02 |
| SMILES | 2 | CCN(CC)c1ccc(/N=N/c2c(Br)cc(\[N+\](=O)\[O-\])cc2C#N)c(NC(C)=O)c1 | 1 | 0.02 |
| SMILES | 3 | CCCCC(CC)C(=O)\[O-\].CCCCC(CC)C(=O)\[O-\].\[Zr+2\] | 1 | 0.02 |
| SMILES | 4 | O=S(\[O-\])CO.O=S(\[O-\])CO.\[Zn+2\] | 1 | 0.02 |
| SMILES | 5 | CS(=O)(=O)c1nccc(Cl)n1 | 1 | 0.02 |
| scaffold | 1 | C1CCCCC1 | 103 | 1.8 |
| scaffold | 2 | c1ccc(Cc2ccccc2)cc1 | 62 | 1.09 |
| scaffold | 3 | c1ccc2ccccc2c1 | 61 | 1.07 |
| scaffold | 4 | c1ccncc1 | 53 | 0.93 |
| scaffold | 5 | c1ccc(-c2ccccc2)cc1 | 50 | 0.88 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a272c1-4429-7d28-8a64-6fe8a76664d8 |
| checksum | v2:4481545413a1c6af72a6343879b3f62192da791fa7983517f1fa505f3eb5ccdb |
| built_at | 2026-12-14T04:13:23+00:00 |
| path | ready_biodegradability_huang_zhang/01a272c1-4429-7d28-8a64-6fe8a76664d8 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
