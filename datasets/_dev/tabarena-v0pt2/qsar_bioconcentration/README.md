---
report_format: data-foundry-report-v2
unique_name: qsar_bioconcentration
container_format: 2
checksum: v2:c5bd6122fd4d61e92e6d876aae685f5afcf667c7c5f57447ccf3a0397ee9fa4d
build:
  uuid: 01a27285-450f-7317-a399-c6eb3b236fe8
  checksum: v2:c5bd6122fd4d61e92e6d876aae685f5afcf667c7c5f57447ccf3a0397ee9fa4d
  built_at: '2026-12-14T03:07:49+00:00'
  path: qsar_bioconcentration/01a27285-450f-7317-a399-c6eb3b236fe8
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
  n_rows: 776
  n_features: 2
  dtypes:
    category: 1
    float64: 1
    string: 2
  n_test_dataset_rows: null
task:
  target: bioconcentration_mechanism
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: bioconcentration_mechanism
  time_on: null
  group_on: scaffold
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 558
    test_groups_per_fold:
      min: 166
      max: 200
  special_features:
    SMILES: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped splits on the Bemis-Murcko scaffold: all chemicals of one series
    stay on one side, so a model predicts chemicals of a series it has not seen; chemicals
    without a ring and those with the bare benzene ring are held out one by one. Chemicals
    with similar but not identical scaffolds can be on both sides.'
  n_train:
    min: 430
    max: 592
  n_test:
    min: 184
    max: 346
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- The class is the target; logBCF is dropped
- Swapped structures are repaired, three wrong structures dropped
- The structure ships as a SMILES column, the 9 descriptors leave
- The logKOW ships without its provenance flag
---

# qsar_bioconcentration

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `bioconcentration_mechanism`, scored with `log_loss` on grouped splits by `scaffold`. 776 rows and 2 features. Source: UCI (2016).

Built as `01a27285-450f-7317-a399-c6eb3b236fe8` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How does an organic chemical build up in fish: stored in fat, held in additional sites, or broken down and eliminated?

**Use case.** Before a fish test, a chemical assessor estimates the bioconcentration mechanism of an untested organic chemical from its structure, for example to decide whether the usual estimate from its octanol-water partitioning (how readily it dissolves in fat rather than water) can be trusted.

**One row.** One organic chemical with a measured bioconcentration factor in fish (776 chemicals, Grisoni et al. 2016).

**Predicted.** The mechanism class, read from the measured bioconcentration and the measured octanol-water partitioning: lipid storage (59%), metabolized or eliminated (33%), or additional storage sites (8%).

**Known at prediction time.** The chemical's structure (a SMILES string) and its octanol-water partition coefficient (logKOW) from the authors' table, measured for 84% of the chemicals and predicted for the rest.

**What the test data stands for.** Whole chemical series are held out: chemicals that share a ring skeleton stay on one side, so a test chemical belongs to a family the model has not seen. Chemicals without a ring and those whose skeleton is the bare benzene ring (a third of the set) are held out one by one.

**Our changes to the source.** We split by chemical series instead of at random, drop the measured bioconcentration factor the class is read from and the nine descriptors the authors selected on labelled chemicals, add the logKOW from the authors' 2015 table, swap back the structures of three pairs of chemicals that carried each other's, and drop three chemicals with another chemical's structure; the structure ships in RDKit's canonical form.

> **Use case fit: direct (the rows, features and split mirror the use case).** The structure, its descriptors and the logKOW are known before a fish test, and a held-out chemical stands for an untested one of a series not yet measured: 6.4% of the test chemicals have a close analog in training (Tanimoto 0.7 or more), against 12.6% under a random split.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/qsar_bioconcentration.md`](../../../../curation/records/qsar_bioconcentration.md)
- The original source: <https://doi.org/10.24432/C56S46>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/qsar_bioconcentration/`. To get them:

```text
We download the data from the UCI repository (dataset 510, donated in 2019 by the Milano Chemometrics and QSAR
Research Group) and unzip it to a predefined folder.

mkdir -p local-data-warehouse/qsar_bioconcentration && wget -P local-data-warehouse/qsar_bioconcentration/ https://archive.ics.uci.edu/static/public/510/qsar+bioconcentration+classes+dataset.zip && unzip local-data-warehouse/qsar_bioconcentration/qsar+bioconcentration+classes+dataset.zip -d local-data-warehouse/qsar_bioconcentration/ && rm local-data-warehouse/qsar_bioconcentration/qsar+bioconcentration+classes+dataset.zip

sha256 of Grisoni_et_al_2016_EnvInt88.csv: 5bfd2d11afcd725e31bdc60be0cd1d7989024a00463ed9fd91d8951254cdc104

The logKOW comes from the authors' 2015 BCF table, supplementary data 2 of Grisoni et al. 2015 (Chemosphere
127:171-179) on Elsevier's server, which states no licence for it (downloaded 2026-10-26):

wget -O local-data-warehouse/qsar_bioconcentration/1-s2.0-S0045653515000879-mmc2.xlsx https://ars.els-cdn.com/content/image/1-s2.0-S0045653515000879-mmc2.xlsx

sha256 of 1-s2.0-S0045653515000879-mmc2.xlsx: 537874779929946820c175542650266a53a70d3d4f0b90c34c01658a5ee5ce8b
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/qsar_bioconcentration   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/qsar_bioconcentration   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | UCI: https://doi.org/10.24432/C56S46 |
| year | 2016 |
| domain | chemistry & material science |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | grisoni2016investigating,grisoni2015qsar |
| rows x columns | 776 x 4 |
| task.target | bioconcentration_mechanism |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | bioconcentration_mechanism |
| task.group_on | scaffold |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | Grisoni et al. 2016 report the non-error rate (NER, balanced accuracy) with per-class sensitivity, specificity and precision, the Milano group's house measure, at argmax with no costs. Original rejected: NER. log_loss is the multiclass fallback. |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime, smiles `SMILES`</summary>

- categorical (1): `bioconcentration_mechanism`
- string (0): none
- datetime (0): none
- special feature `SMILES`: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{grisoni2016investigating,
  title={Investigating the mechanisms of bioconcentration through {QSAR} classification trees},
  author={Grisoni, Francesca and Consonni, Viviana and Vighi, Marco and Villa, Sara and Todeschini, Roberto},
  journal={Environment International},
  volume={88},
  pages={198--205},
  year={2016},
  doi={10.1016/j.envint.2015.12.024}
}
@article{grisoni2015qsar,
  title={{QSAR} models for bioconcentration: is the increase in the complexity justified by more accurate predictions?},
  author={Grisoni, Francesca and Consonni, Viviana and Villa, Sara and Vighi, Marco and Todeschini, Roberto},
  journal={Chemosphere},
  volume={127},
  pages={171--179},
  year={2015},
  doi={10.1016/j.chemosphere.2015.01.047}
}
```

</details>

## Sample rows

The first 5 of 776 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| bioconcentration_mechanism | SMILES | logKOW | scaffold |
|---|---|---|---|
| lipid storage | CC(C)N(C(=O)SCC(Cl)=C(Cl)Cl)C(C)C | 4.6 | single: CC(C)N(C(=O)SCC(Cl)=C(Cl)Cl)C(C… |
| metabolized or eliminated | Clc1c(Cl)c(Cl)c2c(oc3c(Cl)c(Cl)c(Cl)c(C… | 8.6 | c1ccc2c(c1)oc1ccccc12 |
| lipid storage | CCC(C)Nc1c(\[N+\](=O)\[O-\])cc(C(C)(C)C)cc1… | 4.93 | single: CCC(C)Nc1c(\[N+\](=O)\[O-\])cc(C(C)… |
| lipid storage | Clc1cccc(Cl)c1-c1c(Cl)cccc1Cl | 5.94 | c1ccc(-c2ccccc2)cc1 |
| metabolized or eliminated | Clc1cc(Cl)c2c(c1Cl)Oc1ccccc1O2 | 6.35 | c1ccc2c(c1)Oc1ccccc1O2 |

## Curation notes

We start with Grisoni_et_al_2016_EnvInt88.csv from UCI 510: 779 organic chemicals with CAS number, SMILES, the authors' Train/Test set, 9 Dragon descriptors, the mechanistic class and the measured fish logBCF. From the authors' 2015 BCF table (Chemosphere SI) we add the logKOW.

- Prediction point: an organic chemical whose bioconcentration in fish has not been measured, before a fish test. Its structure (the SMILES) and the descriptors computed from it are known; the measured BCF, and so the class read from it, are not.
- Target: bioconcentration_mechanism, the class of the file, named as on the old UCI page. The class is a rule on the measured logBCF and the experimental logKOW: with the 2015 table's logKOW, a band of 0.5 log units around the TGD line gives the file's class for 600 of the 607 shipped chemicals with a logKOW of at least 1 (thresholds inferred from the data). The 2015 table gives a logKOW for 773 of the 776 chemicals, measured for 651 and predicted for 122; the band gives the file's class for 72% of the 122, and below a logKOW of 1 the class is mostly lipid storage by convention.
- logBCF dropped: it is the measurement the class is read from and is not known for a new chemical. MLOGP, the calculated logKOW among the authors' descriptors, does not complete the rule in its place (decision table). The regression on logBCF is the file's other task (OpenML 46586); we ship the class, the task the paper models (Lennart, CC 2026-10-26).
- logKOW (Lennart, CC 2026-10-26, USE-6 and USE-3): the assessor of the use case holds the chemical's logKOW, a cheap lab test that REACH requires from 1 tonne a year and the first tier of the bioaccumulation screen, before any fish test. We add it from the authors' 2015 table, matched on the CAS numbers of the cell and the logBCF both tables list; 2 chemicals have no match and stay missing. Where the 2015 table has no experimental value it carries a consensus prediction, not a measurement: "Experimental KOW values were obtained from VEGA log P dataset. If no experimental value was provided, a consensus KOW was predicted, as suggested by (Cronin and Livingstone, 2004)" (Grisoni et al. 2015, Sec. 3.1; read 2026-11-01), so the column is a measurement for 652 chemicals and a prediction for 122. The decimals agree: 64% of the predicted values are exact thirds of three-decimal numbers, the mean of three model predictions. Every value ships, because an assessor without a measurement would likewise use a predicted logKOW (USE-6).
- logKOW_type is not shipped (Lennart, CC 2026-11-02, CLEAN-22): the flag that marked measured against predicted was added on 2026-10-26 so a user could drop the predicted rows. What takes it out of "keep every relevant feature" is not its size but what it is: it records how the authors filled their 2015 table, not a property of the chemical, the shape of `early_learning_predictors`' `teacher_duration` (CLEAN-22, 2026-10-30). It carries nothing a model can use either, measured on 2026-11-02 over the 30 splits with untuned LightGBM on the recommended encoding (macro ROC AUC): 0.534 alone against 0.5 for chance, nothing at all on top of the structure (0.6806 with it, 0.6806 without it), -0.0013 in the full model. The logKOW itself is worth +0.0121 over the encoding alone, better on 22 of 30 splits, which is why it stays. The provenance is this note and decision table 4; the price is that the 122 predicted rows are no longer identifiable from the shipped frame, so the logKOW ships as 84% measurement and 16% consensus prediction with no marker on the row (CLEAN-24's "measured properties stay" is qualified for it).
- No leak in either column (checked 2026-11-02): the class is a band around the TGD line through the measured logBCF, which is dropped, and the logKOW alone scores macro ROC AUC 0.629. The band reproduces the shipped class for 94.7% of the rows with a measured logKOW but for only 72.5% of the 122 predicted ones, so the value we ship for those rows is not the number the authors read their label from. The class shares do differ by provenance (lipid storage 61% of the measured rows, 48% of the predicted ones), which is what the flag's 0.534 measures: which chemicals get a logP measured, not which mechanism they have. RDKit's MolLogP, a logKOW computed from the structure, is in the recommended encoding, and a model on that encoding predicts the table's logKOW out of fold at R-squared 0.877, mean absolute error 0.44 log units against a spread of 1.86.
- Dropped CAS (registry numbers, an identifier) and Set (the authors' random 75/25 split).
- The structure ships as `SMILES` (CLEAN-24 as amended, Lennart, 2026-11-01): the repaired SMILES in RDKit's canonical form (`canonical_smiles`; no salts here), declared in `special_features`, so a benchmark encodes it as a structure and never as text; the recommended encoding is `data_foundry.special.chemistry.encode_smiles` (RDKit's 2D descriptors, the 166 MACCS keys and the ECFP4 counts). From 2026-10-14 to 2026-11-01 the definition shipped RDKit's 193 varying descriptors in place of the string. The 9 descriptors do not tell positional isomers apart (61 chemicals share them with another, 14 of those with another class); in the recommended encoding every chemical has its own values (decision table). Default LightGBM's macro ROC AUC on the first 15 of our splits: 0.745 with the 9, 0.757 with RDKit's descriptors added (better on 12 of 15 splits); the MACCS keys next to the descriptors change it by -0.003 (LightGBM) and +0.009 (random forest; 2026-11-01). The SMILES read as text (character n-grams) lowered LightGBM's macro ROC AUC from 0.735 to 0.723 next to the 9 descriptors (run of 2026-10-14, settings not recorded).
- Repaired rows, 6: three pairs carry each other's SMILES and descriptors (benzene and cyclohexane, naphthalene and tetralin, chlorobenzene and chlorocyclohexane; CAS numbers looked up in Wikidata and PubChem). The BCF and the class belong to the CAS number, as the 2015 table lists all six with their right SMILES and the file's logBCF, and the descriptors follow the SMILES, so we swap the SMILES and the 9 descriptors back within each pair.
- Dropped rows, 3: triticonazole and two dioxins carry the structure of another chemical and have no partner row to repair them from.
- Split (Lennart, CC 2026-10-26, SPLIT-31 as amended): grouped on the Bemis-Murcko scaffold (the ring skeleton) of the repaired SMILES (`scaffold_groups`). The 42 congener series (260 chemicals, such as 64 biphenyls and 24 naphthalenes) and the other shared skeletons stay on one side; chemicals without a ring (104) and those whose skeleton is the bare benzene ring (262, 34%: more than a tenth of the set and no series) are groups of their own. A random split put relatives on both sides: a random forest scored macro ROC AUC 0.779 on test chemicals whose scaffold was in training and 0.655 on the others; under the groups 6.4% of the test chemicals have a training analog at Tanimoto 0.7 or more (Morgan radius 2, 2,048 bits), against 12.6% at random. The source split at random; qsar_oral_toxicity and drug_induced_autoimmunity_prediction group on the scaffold too.
- The authors' 9 Dragon descriptors are dropped (Lennart, CC 2026-10-26, LEAK-31): the authors selected them on their 584 training chemicals, which sit in our test folds too. They come from Dragon 6 (commercial software), and the pool they were selected from is not published. Removing them costs nothing measurable: a random forest scores macro ROC AUC 0.760 with them and 0.759 without on 30 of our splits (paired -0.002, SE 0.001); MLOGP among them was a calculated logKOW, which the measured logKOW and RDKit's MolLogP now carry.
- Time basis: UnseenGroup (Andrej, 2026-11-13; `Timeless` before, 2026-11-12, Andrej): the use case predicts for chemicals not tested yet, which whole scaffolds held out stand for. A chemical's bioconcentration in fish is a fixed property of the chemical, and the assessor judges an untested chemical before a fish test. Dated by CAS through NITE's workbook of the Japanese CSCL carp tests (`000064113.xlsx`, with the test year): 347 of 776 chemicals (44.7%), 1975 to 2007, whose BCF agrees with the shipped logBCF (correlation 0.965). Three expanding windows by test year on the dated chemicals hold out no more than the scaffold groups on the same test chemicals (random forest log loss 0.798 forward, 0.768 scaffold-disjoint, 0.751 random; close training analogs 3.8% forward against 4.6% scaffold-disjoint), so the scaffold split stays and no row is dropped. Not tested: the arrival order of the 429 undated chemicals, which hold twice the share of class 2 (10.5% against 5.5%).

## Splits

Repeated 3-fold cross-validation keeping each group of `scaffold` whole (shuffled group k-fold, a new draw per repeat), stratified on `bioconcentration_mechanism`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 776 rows (SPLIT-33).

Grouped splits on the Bemis-Murcko scaffold: all chemicals of one series stay on one side, so a model predicts chemicals of a series it has not seen; chemicals without a ring and those with the bare benzene ring are held out one by one. Chemicals with similar but not identical scaffolds can be on both sides.

10 repeat(s) x 3 fold(s) with seed 4267; train 430 to 592 rows, test 184 to 346 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 578 | 198 |
| 0 | 1 | 430 | 346 |
| 0 | 2 | 544 | 232 |
| 1 | 0 | 537 | 239 |
| 1 | 1 | 480 | 296 |
| 1 | 2 | 535 | 241 |
| 2 | 0 | 564 | 212 |
| 2 | 1 | 478 | 298 |
| 2 | 2 | 510 | 266 |
| 3 | 0 | 520 | 256 |
| 3 | 1 | 470 | 306 |
| 3 | 2 | 562 | 214 |
| 4 | 0 | 588 | 188 |
| 4 | 1 | 494 | 282 |
| 4 | 2 | 470 | 306 |
| 5 | 0 | 494 | 282 |
| 5 | 1 | 525 | 251 |
| 5 | 2 | 533 | 243 |
| 6 | 0 | 569 | 207 |
| 6 | 1 | 474 | 302 |
| 6 | 2 | 509 | 267 |
| 7 | 0 | 592 | 184 |
| 7 | 1 | 436 | 340 |
| 7 | 2 | 524 | 252 |
| 8 | 0 | 528 | 248 |
| 8 | 1 | 543 | 233 |
| 8 | 2 | 481 | 295 |
| 9 | 0 | 555 | 221 |
| 9 | 1 | 458 | 318 |
| 9 | 2 | 539 | 237 |

</details>

## Group structure

One group is a chemical series: the chemicals that share one Bemis-Murcko scaffold (ring systems and the chains linking them; Bemis and Murcko 1996), computed with RDKit from the repaired SMILES. A chemical without a ring, or with the bare benzene ring (34% of the set, more than a tenth), is a group of its own (SPLIT-31). An assessor estimates the bioconcentration of an untested chemical, often of a series not yet measured, so whole series are held out. Each row is one prediction, made from the chemical's descriptors and logKOW alone.

| field | value |
|---|---|
| group column | `scaffold` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 558 |
| rows per group (min / median / max) | 1 / 1.0 / 64 |
| largest group | 8.2% of the rows |
| test groups per fold | 166 to 200 |
| groups of two or more rows with a single label | 28.6% |
| nearest neighbour in the same group | 4.3% of the rows (chance: 1.0%) |
| label variance explained by the group | 0.73 (shuffled groups: 0.73) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. The class is the target; logBCF is dropped

The class is a band of 0.5 log units around the BCF that the TGD equation expects from the experimental logKOW, so logBCF gives the class away and is not known for a new chemical. With the authors' experimental logKOW (2015 table, now a feature) the band gives the class of 600 of 607 chemicals with logKOW of at least 1; with MLOGP, the calculated logKOW among the authors' descriptors, it gives the class of 471 of 776 (the diagonal of the table), so no descriptor completes the rule once logBCF is gone.

| class | band with MLOGP: additional storage sites | band with MLOGP: lipid storage | band with MLOGP: metabolized or eliminated |
|---|---|---|---|
| additional storage sites | 45 | 14 | 5 |
| lipid storage | 138 | 286 | 34 |
| metabolized or eliminated | 21 | 93 | 140 |

### 2. Swapped structures are repaired, three wrong structures dropped

The SMILES, and the descriptors computed from it, of these rows is not the chemical of their CAS number (Wikidata and PubChem lookup of every CAS number). Three pairs carry each other's structure and get it back; the other three rows have no partner in the file.

| CAS | chemical | the file's SMILES is | action |
|---|---|---|---|
| 71-43-2 | benzene | cyclohexane | SMILES and descriptors swapped |
| 110-82-7 | cyclohexane | benzene | SMILES and descriptors swapped |
| 91-20-3 | naphthalene | tetralin | SMILES and descriptors swapped |
| 119-64-2 | tetralin | naphthalene | SMILES and descriptors swapped |
| 108-90-7 | chlorobenzene | chlorocyclohexane | SMILES and descriptors swapped |
| 542-18-7 | chlorocyclohexane | chlorobenzene | SMILES and descriptors swapped |
| 131983-72-7 | triticonazole | trinexapac-ethyl | row dropped |
| 33423-92-6 | 1,3,6,8-tetrachlorodibenzo-p-dioxin | 1,3,7,9-tetrachlorodibenzo-p-dioxin | row dropped |
| 39227-28-6 | 1,2,3,4,7,8-hexachlorodibenzo-p-dioxin | 1,2,3,4,6,7-hexachlorodibenzo-p-dioxin | row dropped |

### 3. The structure ships as a SMILES column, the 9 descriptors leave

The 9 descriptors do not tell positional isomers apart; in the recommended encoding of the SMILES (RDKit's 2D descriptors, the MACCS keys and the ECFP4 counts) every chemical has its own values. The SMILES read as text adds nothing next to descriptors (CHANGELOG, 2026-10-14), so it is typed as a structure.

| index | the authors' 9 descriptors (dropped) | the recommended SMILES encoding |
|---|---|---|
| chemicals | 776 | 776 |
| distinct descriptor vectors | 743 | 776 |
| chemicals sharing their descriptors with another | 61 | 0 |
| of them in groups with more than one class | 14 | 0 |

### 4. The logKOW ships without its provenance flag

`logKOW` is a measurement for 652 chemicals and the authors' consensus prediction for 122, and two chemicals have no row in the 2015 table. The `logKOW_type` column that marked which is which is not shipped: it records how the authors filled their 2015 table rather than a property of the chemical (CLEAN-22, curation_comments), and it carries macro ROC AUC 0.534 alone against 0.5 for chance, nothing on top of the structure (0.6806 with it and without it) and -0.0013 in the full model, where `logKOW` itself is worth +0.0121. The split by class is below, and it is the only record of it: which rows are the predicted ones cannot be read from the shipped frame.

| the logKOW is | additional storage sites | lipid storage | metabolized or eliminated |
|---|---|---|---|
| measured | 49 | 398 | 205 |
| no match in the 2015 table | 0 | 1 | 1 |
| predicted | 15 | 59 | 48 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| bioconcentration_mechanism | category | 0 | 0 | 3 | lipid storage, metabolized or eliminated, additional storage sites |
| logKOW | float64 | 2 | 0.26 | 518 | 3.2, 3.4, 3.09, 4.0, 5.1, 2.84, 2.9, 4.3, 3.69, 3.31 |
| SMILES | string | 0 | 0 | 776 | Clc1ccc(Oc2ccc(Cl)cc2Cl)cc1, CC(C)N(C(=O)SCC(Cl)=C(Cl)Cl)C(C)C, Clc1c(Cl)c(Cl)c… |
| scaffold | string | 0 | 0 | 558 | c1ccc(-c2ccccc2)cc1, c1ccc2ccccc2c1, c1ccc(Oc2ccccc2)cc1, c1ccc(Cc2ccccc2)cc1, … |

### Target distribution

| bioconcentration_mechanism | count | pct |
|---|---|---|
| lipid storage | 458 | 59.02 |
| metabolized or eliminated | 254 | 32.73 |
| additional storage sites | 64 | 8.25 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| logKOW | 774 | 3.64898 | 1.90258 | -4 | 10.5013 |

### Categorical features

<details>
<summary>Show the table (13 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| SMILES | 1 | Clc1ccc(Oc2ccc(Cl)cc2Cl)cc1 | 1 | 0.13 |
| SMILES | 2 | CC(C)N(C(=O)SCC(Cl)=C(Cl)Cl)C(C)C | 1 | 0.13 |
| SMILES | 3 | Clc1c(Cl)c(Cl)c2c(oc3c(Cl)c(Cl)c(Cl)c(Cl)c32)c1Cl | 1 | 0.13 |
| SMILES | 4 | CCC(C)Nc1c(\[N+\](=O)\[O-\])cc(C(C)(C)C)cc1\[N+\](=O)\[O-\] | 1 | 0.13 |
| SMILES | 5 | Clc1cccc(Cl)c1-c1c(Cl)cccc1Cl | 1 | 0.13 |
| bioconcentration_mechanism | 1 | lipid storage | 458 | 59.02 |
| bioconcentration_mechanism | 2 | metabolized or eliminated | 254 | 32.73 |
| bioconcentration_mechanism | 3 | additional storage sites | 64 | 8.25 |
| scaffold | 1 | c1ccc(-c2ccccc2)cc1 | 64 | 8.25 |
| scaffold | 2 | c1ccc2ccccc2c1 | 24 | 3.09 |
| scaffold | 3 | c1ccc(Oc2ccccc2)cc1 | 21 | 2.71 |
| scaffold | 4 | c1ccc(Cc2ccccc2)cc1 | 18 | 2.32 |
| scaffold | 5 | c1ncncn1 | 9 | 1.16 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27285-450f-7317-a399-c6eb3b236fe8 |
| checksum | v2:c5bd6122fd4d61e92e6d876aae685f5afcf667c7c5f57447ccf3a0397ee9fa4d |
| built_at | 2026-12-14T03:07:49+00:00 |
| path | qsar_bioconcentration/01a27285-450f-7317-a399-c6eb3b236fe8 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
