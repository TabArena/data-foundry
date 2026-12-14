---
report_format: data-foundry-report-v2
unique_name: aquatic_toxicity_lunghini_consensus
container_format: 2
checksum: v2:fd525997d481c55a0f0d8a25bf09bb9926bcd55679f80787a264f31be54a1e55
build:
  uuid: 01a2727d-b071-740b-94f3-489696b645dc
  checksum: v2:fd525997d481c55a0f0d8a25bf09bb9926bcd55679f80787a264f31be54a1e55
  built_at: '2026-12-14T02:59:30+00:00'
  path: aquatic_toxicity_lunghini_consensus/01a2727d-b071-740b-94f3-489696b645dc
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
  MergedEndpoints.sdf: 9ce895c83dbf211468713cd9fa714e596efaf5d7191d2495c09960e11128fc8f
data:
  n_rows: 2186
  n_features: 3
  dtypes:
    float64: 3
    string: 2
  n_test_dataset_rows: null
task:
  target: LC50
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: scaffold
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 1764
    test_groups_per_fold:
      min: 588
      max: 588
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
    stay on one side, so a model predicts chemicals of a series it has not seen. A
    chemical without a ring is held out on its own, and so is each chemical of the
    bare benzene scaffold, which holds more than a tenth of the set; those two carve-outs
    are 60.6% of the rows, and for them the split holds out nothing but the chemical
    itself. Chemicals with similar but not identical scaffolds can be on both sides.


    1,764 groups over 2,186 chemicals, 588 groups in each test fold (666 to 816 chemicals),
    and no group on both sides of any of the 30 splits. 1,654 chemicals are a group
    of their own: 676 without a ring, 649 of the bare benzene scaffold (29.7% of the
    set, far above the tenth at which a scaffold is no series) and 329 the only chemical
    of their scaffold. The other 110 groups are series of 2 to 46 chemicals, 532 chemicals
    in all.


    What the groups change, measured on three repeats of the shipped splits against
    three random 3-fold splits of the same rows (2026-11-25): no test chemical''s
    group is in training, against 22.2% at random; but on the actual Bemis-Murcko
    scaffold, which the carve-outs do not group, 60.7% of the test chemicals still
    find their scaffold in training, against 82.8% at random. The test chemicals stay
    about as close to the training side either way: 12.3% have a training chemical
    at Tanimoto 0.7 or more (Morgan radius 2, 2,048 bits; median nearest 0.486) against
    14.3% (0.506) at random.


    Where that two-point difference comes from: on the 861 chemicals the grouping
    can group, the split removes 57% of the close analogs (8.1% at random to 3.5%);
    on the 649 bare-benzene chemicals it removes none (14.0% to 14.2%) and on the
    676 ring-less ones next to none (22.5% to 21.8%). So this split holds out a chemical
    series for two fifths of the rows and a single chemical for the rest, and it removes
    less overlap than the other molecule datasets of this family - qsar_bioconcentration
    12.6% to 6.4%, qsar_oral_toxicity 24.7% to 16.3%, qsar_tid_11 79.7% to 59.2%,
    nci_aids_antiviral_screen 32.4% to 15.3% - while the nearest sibling, qsar_fish_toxicity,
    removes even less on the same measurement (12.4% against 13.1% at random, Andrej,
    2026-11-12).'
  n_train:
    min: 1370
    max: 1520
  n_test:
    min: 666
    max: 816
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - groups_not_clustered
  accepted: {}
decisions:
- One row per substance where the file draws a chemical twice
- The published pLC50 is the target, not the value in mg/L
- The Daphnia and algae values ship on the target's scale, shifted like it
---

# aquatic_toxicity_lunghini_consensus

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `LC50`, scored with `rmse` on grouped splits by `scaffold`. 2,186 rows and 3 features. Source: Other (2020).

Built as `01a2727d-b071-740b-94f3-489696b645dc` on 2026-12-14. See [Build](#build).

## In brief

**Question.** How toxic is a chemical to fish, judging from its molecular structure?

**Use case.** For example, a hazard assessor at a chemical maker or a regulator estimates a substance's acute fish toxicity from its structure and from the cheaper Daphnia and algae tests it already holds, instead of running the 96-hour test, to decide whether it needs testing, how to classify and label it, and to fill a registration dossier.

**One row.** One chemical with a 96-hour fish toxicity value in the collection Lunghini et al. 2020 merged from public toxicity databases and a set of literature values (2,186 chemicals). The same file's Daphnia 48-hour and algae 72-hour values are two inputs here, where the chemical has them.

**Predicted.** The concentration that kills half the test fish within 96 hours, as minus the log of moles per litre, so higher means more toxic. One value per chemical: the median of the guideline measurements the source kept for it, pooled over the fish species that were tested and over the sources it drew on.

**Known at prediction time.** The chemical's structure, as a SMILES string, and the Daphnia 48-hour and algae 72-hour values of the same collection where it has them, on the target's scale: 1,030 chemicals (47.1%) carry the Daphnia value, 685 (31.3%) the algae value, 1,214 (55.5%) at least one, and the other 972 have the structure alone.

**What the test data stands for.** Whole chemical series are held out: chemicals that share a ring skeleton stay on one side. Chemicals without a ring, and the many built on a bare benzene ring, are held out one by one, so for about three fifths of the test chemicals the model has seen their ring skeleton on another chemical.

**Our changes to the source.** We take the fish endpoint as the target and the Daphnia and algae endpoints as two inputs, missing where the file has none, all three on minus the log of moles per litre. We keep one row per substance where the file draws one chemical twice, drop the list of source databases and the values in mg/L, and split by chemical series.

> **Use case fit: direct (the rows, features and split mirror the use case).** An assessor deciding on the fish test holds the structure and, under REACH, usually the Daphnia and algae tests, which bind from 1 t/y against 10 t/y for fish. Those two values exist for 47.1% and 31.3% of the chemicals, against nearly every substance at that moment, so a model fitted here sees them less often than the assessor holds them. The error grows with distance to training chemicals.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/aquatic_toxicity_lunghini_consensus.md`](../../../../curation/records/aquatic_toxicity_lunghini_consensus.md)
- The original source: <https://doi.org/10.5281/zenodo.3708082>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/aquatic_toxicity_lunghini_consensus/`. To get them:

```text
The one file of the authors' Zenodo deposit (source_url), downloaded 2026-11-25.

mkdir -p local-data-warehouse/aquatic_toxicity_lunghini_consensus && curl -L -o local-data-warehouse/aquatic_toxicity_lunghini_consensus/MergedEndpoints.sdf https://zenodo.org/api/records/3708082/files/MergedEndpoints.sdf/content

MergedEndpoints.sdf (6,325,348 bytes), sha256
9ce895c83dbf211468713cd9fa714e596efaf5d7191d2495c09960e11128fc8f, md5 412738140006ff5ad4394fa188885a43 as
the deposit states.
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `MergedEndpoints.sdf` | Other publication | 6,325,348 |  | `9ce895c83dbf2114` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/aquatic_toxicity_lunghini_consensus   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/aquatic_toxicity_lunghini_consensus   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.3708082 |
| year | 2020 |
| domain | chemistry & material science |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | lunghini2020aquatic_data,lunghini2020consensus |
| rows x columns | 2,186 x 5 |
| task.target | LC50 |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | grouped_non_iid |
| task.group_on | scaffold |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | the cross-validated determination coefficient the genetic algorithm maximises; the models are then reported and compared by r2 and RMSE |
| reference | https://theses.fr/2020STRAF016/document |
| definition | sqrt(mean((y - y_hat)**2)) on the shipped scale, minus the log of moles per litre. It is the number the article compares models by whenever it says one model is better than another: the abstract's "Reasonable predictive performances were achieved (RMSE_ext = 0.56-0.78) which are in line with those of state-of-the-art models", "their error (RMSE) is still higher than the ECHA models" (p. 668) and "ECOSAR is performing significantly worse than any model (RMSE = 1.57-1.94) ... our models are performing similarly to VEGA and T.E.S.T. tools, with comparable RMSE values" (p. 669). The criterion the authors deliberately select by, "Cross-validated determination coefficient was selected as fitness function" (p. 660) of the genetic algorithm that picks each model's descriptor space and SVM hyperparameters, ranks every pair of models exactly as rmse does on a fixed test set if it is 1 - MSE/Var(y), and differently if it is a squared Pearson correlation; which of the two the authors wrote down is in Table S5 of the supporting information, which the publisher gates and which is therefore unread (checked 2026-11-25). The models themselves are reported with r2 and RMSE side by side, "the r2 determination coefficient and the RMSE parameters" (p. 661). |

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
@misc{lunghini2020aquatic_data,
  author={Lunghini, Filippo and Marcou, Gilles and Azam, Philippe and Enrici, Marie-H{\'e}l{\`e}ne and Van Miert, Erik and Varnek, Alexandre},
  title={Consensus {QSAR} models estimating acute aquatic toxicity for three trophic levels organisms: Algae, Daphnia and Fish},
  year={2020},
  publisher={Zenodo},
  doi={10.5281/zenodo.3708082},
  howpublished={\url{https://doi.org/10.5281/zenodo.3708082}},
  note={The collected public data of the companion article; one file, MergedEndpoints.sdf}
}
@article{lunghini2020consensus,
  title={Consensus models estimating acute toxicity to aquatic organisms from different trophic levels: algae, Daphnia and fish},
  author={Lunghini, Filippo and Marcou, Gilles and Azam, Philippe and Enrici, Marie-H{\'e}l{\`e}ne and Van Miert, Erik and Varnek, Alexandre},
  journal={SAR and QSAR in Environmental Research},
  volume={31},
  number={9},
  pages={655--675},
  year={2020},
  doi={10.1080/1062936X.2020.1797872},
  publisher={Taylor \& Francis}
}
```

</details>

## Sample rows

The first 5 of 2,186 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| LC50 | SMILES | EC50 - DAPHNIA | EC50 - ALGA | scaffold |
|---|---|---|---|---|
| 3.969 | Nc1cccc2c(N)cccc12 | 4.619 | 4.877 | c1ccc2ccccc2c1 |
| 4.668 | O=CC=Cc1ccccc1 | 4.615 | 3.621 | single: O=CC=Cc1ccccc1 |
| 2.19 | O=S(=O)(O)C(F)(F)C(F)(F)C(F)(F)C(F)(F)F | nan | nan | single: O=S(=O)(O)C(F)(F)C(F)(F)C(F)(F)… |
| 2.94 | O=\[N+\](\[O-\])c1ccccc1O | 4.024 | 4.365 | single: O=\[N+\](\[O-\])c1ccccc1O |
| 3.131 | CN(C=O)c1ccccc1 | 3.618 | 3.359 | single: CN(C=O)c1ccccc1 |

## Curation notes

We start with MergedEndpoints.sdf from the Zenodo deposit of Lunghini et al. 2020, the public data behind their consensus aquatic-toxicity models: 3,680 compounds, each with at least one of three endpoints.

- Prediction point: the assessor who holds a substance's structure and the tests that come before the fish test, and has to decide on the fish test (Lennart, 2026-11-29, Review issue 3, B, after the consistency check: "Reply (a): B, with the fact recorded"). Under REACH the 48-hour Daphnia and 72-hour algae tests bind from 1 t/y (Annex VII) and the short-term fish test only from 10 t/y (Annex VIII), so at the dossier moment the two values are known and are legitimate inputs (USE-6). The prediction point first written down was the substance before any test, with the structure alone (Andrej, 2026-11-25, issue 1, A); that reading is reopened by issue 3 and replaced.
- The decision follows qsar_bioconcentration, which ships the measured logKOW because the assessor of its use case holds it before any fish test (Lennart, 2026-10-26, kept 2026-11-02), and it records a precedent: a test the assessor holds earlier, by the regulatory order (REACH Annex VII before Annex VIII), is an input even when it is another dataset's target (Lennart, 2026-11-29). A value the chemical lacks ships missing (USE-7). The difference to qsar_bioconcentration is coverage: its logKOW is there for 774 of 776 chemicals, while here the Daphnia value is there for 1,030 of 2,186 (47.1%), the algae value for 685 (31.3%), at least one for 1,214 (55.5%) and neither for 972. At the real moment nearly every substance holds both, so the model sees the inputs less often than the assessor holds them; `fit_reason` says so.
- The target is the fish endpoint. The file carries three endpoints on three organisms (fish 96-hour pLC50 on 2,200 compounds, Daphnia 48-hour pEC50 on 2,120, algae 72-hour pEC50 on 1,440); the Daphnia and algae endpoints stay the targets of other possible records (PROV-7) and ship here as inputs. 984 of the fish compounds carry the fish value alone, 531 fish and Daphnia, 501 all three, 184 fish and algae; on the 2,186 shipped chemicals the Daphnia value correlates with the fish value at r 0.79 and the algae value at r 0.78, and with each other at 0.68.
- The two inputs, `EC50 - DAPHNIA` and `EC50 - ALGA`, are the file's `pEC50 - DAPHNIA` and `pEC50 - ALGA` on the target's scale. Both fields are -log10(mmol/L), the same as the fish field before its shift: recomputing each as -log10(mg/L / molecular weight) matches the published value with a median absolute difference of 0.0003 for fish (2,199 compounds), Daphnia (2,107 with a positive mg/L value) and algae (1,440), the median signed difference is 0.000 in all three, and -log10(mol/L) would differ by exactly 3. So the same +3 shift as the target applies, and so does the rounding to the three published decimals; the inputs then sit on -log10(mol/L), the scale of the target. The mg/L columns of the two endpoints do not ship, as with the fish one. Where they disagree with the published value the pEC50 is the field to trust: 13 Daphnia compounds carry a mg/L value of 0 (a value below the file's rounding, on very toxic substances such as parathion) next to a pEC50 of 5.9 to 9.8, and 66 of the 2,107 differ by more than 0.3 log.
- What the two inputs add (task probe, 30 shipped splits, untuned LightGBM, 2026-11-29): RMSE 0.694 against 0.719 on the structure alone (same splits, 2026-11-25) and 1.281 for the training mean; on issue 1's nine splits 0.6856 against 0.7167 over all test rows, and 0.5808 against 0.6616 over the rows that carry a Daphnia or algae value. The gain is chemistry, not a record of what the collection covered: the missing-value flags alone score R2 -0.008 (algae) and -0.012 (Daphnia) in the leak probe, and in issue 1's run flags beside the structure were not above noise (0.7154 against 0.7167). No exact copy of a test row is in training, and the group probe's gap between IID and grouped folds is 0.000 (R2 0.710 and 0.710).
- Target: `LC50`, the published `pLC50 - FISH` plus 3 (the two inputs get the same shift, above), rounded back to the three decimals the file publishes. The deposit defines the field as "the log median lethal concentration measured at 96 hours", and the article states that "LC50 and EC50 values originally expressed in mg/l were transformed to the inverse log of the molar dose (pLC50 and pEC50 in mMol/L)" (p. 658); recomputing the value from the mg/L column as -log10(mg/L / molecular weight) matches the published value with a median absolute difference of 0.0003 over the 2,199 compounds that carry both, while -log10(mol/L) would differ by exactly 3. Adding 3 puts it on -log10(mol/L), the scale qsar_fish_toxicity ships, and leaves RMSE unchanged. The rounding removes the one or two units in the last place of floating-point residue the shift leaves on 307 values: no use to a model, since it is a function of a label it already holds, but a hint about how the file was built.
- The mg/L column does not ship: it is the target in another unit. Where the two disagree it is the weaker column. They differ by more than 0.3 log on 34 of the 2,199 compounds (at most 1.19); on those 34 the published pLC50 is the closer of the two to an independent value of the same compound in 24 of the 25 cases that qsar_fish_toxicity's fathead-minnow set also holds and in 27 of the 28 that ADORE holds a fathead-minnow 96-hour LC50 for. One fish compound carries no mg/L value at all.
- Censoring at a reporting limit (LEAK-22): a fish LC50 above the highest tested concentration is often reported as "greater than" a round number, which would pile up in the target. What the check found: 11 compounds sit at exactly 100.000 mg/L, the limit concentration of OECD test guideline 203, against 45 others spread over the band within 10% of it, and 9 of the 11 come from ECHA, NITE or the literature set; the most frequent value in mg/L is 13, tied with 1.4 and 1.5 at 12 compounds each, 1,000 mg/L appears once, and no operator column ships. The source excluded values reported as ranges and compounds above their measured water solubility, but could make the solubility comparison for only 743 of the fish compounds, so a limit value can have survived where the solubility was unknown. The values ship as they are; the pile-up is 0.5% of the rows.
- The value is pooled over fish species and the file names none (USE-5). Measured against the ADORE release of the EPA's ECOTOX database (96-hour LC50 entries, matched on the CAS-RN, 2026-11-25): where ADORE holds a fathead-minnow value (801 compounds) this value is that value, median absolute difference 0.001 log units, 87.6% within 0.1, r 0.991; where it holds no fathead-minnow value but another fish species (481 compounds) it follows that species, median difference 0.059 and 61.0% within 0.1 over ADORE's fish entries (0.082 with its crustacean and algal entries left in the comparison); and where both are there (325 compounds) it is closer to the fathead minnow's on 263 and to the other species' on 60. The agreement is not circular: on the compounds whose `DB` names neither ECOTOX nor EPAFHM it is as good (86.9% within 0.1, r 0.996). So the target is the fathead minnow's value where that fish was tested and another fish's elsewhere, which is what a classification dossier reports and what a model fitted here predicts. ADORE's own species disagree by about as much as a model errs: fathead minnow against rainbow trout r 0.927, with 67.7% of the shared chemicals within 0.5 log.
- How several experimental values became one value, from the source's own description of its collection (article p. 658): only measurements made under the conditions of the OECD test guideline were kept - the recommended test organism, mortality read at 96 hours, larval-stage studies discarded, and "the value must be precisely determined (i.e. values reported as ranges were excluded)"; then "In case of multiple values per compound, the median was taken as a representative value. When the ratio between the minimum and the maximum reported value per compound was >10, the entry was discarded"; compounds above their measured water solubility or unstable in water were excluded; and the structures were standardised, with salts and solvents removed, stereochemistry dropped and duplicates removed on the standardised SMILES. So the target is the median of the guideline values a compound had, not an average over everything published, and a compound whose sources spread by more than a factor of ten carries no value at all. 1,328 of the 2,200 fish compounds name two or more source databases, up to eight. The agreement with ADORE's single-species values above is the independent check on the rule: where one species covers a compound, the pooled value is that species' value.
- The deposit holds more fish compounds than the article models: the paper reports 2,110 fish compounds (p. 658 and its Table 2) against the 2,200 that carry a fish value in the file, while its algae (1,440) and Daphnia (2,120) counts match the file exactly. What the 90 extra compounds are is not stated; they ship like the rest.
- `DB`, the list of source databases, does not ship. It is not a property of the chemical but a record of how the source filled its table (CLEAN-22), and it is not known for an untested substance, which is the prediction point (LEAK-1). Over the fish compounds it names ten labels, counting each compound's names once, of which one is a collection of articles rather than a database and one is plausibly another name for one already in the list: Literature set 1,299, ECOTOX 980, VEGA 860, ECHA 857, OASIS 619, EPAFHM 389 (the EPA's fathead minnow database), NITE 375, EFSA 64, ECOTOX-EPA 49 (plausibly ECOTOX again) and Aquatic ECETOC 46. On 77 compounds an entry carries a number in brackets (`ECOTOX(76)`, `ECHA(10)`), always 10 or above, which looks like a count of underlying values and is nowhere explained. The deposit's description says only that "Litterature set" means an article, "see the companion article of the dataset for details". Dropping it costs a small and consistent amount: on the shipped splits with the structure as the only other input (3 repeats, untuned LightGBM, 2026-11-25) the ten source flags and their count alone reach RMSE 1.225 against 1.281 for the training mean, and beside the structure 0.713 against 0.717 - 0.005 RMSE, better on 25 of the 30 folds, p 1.5e-5, which is less than the 0.025 spread over folds but not noise (not re-measured with the two inputs). It is dropped regardless, because it lists the databases that hold the fish value, which an assessor who has not run or looked up the fish test does not know (LEAK-1).
- The identifiers and the columns computed from the structure leave: `CdId` (the file's row number), `CASRN` (an identifier, written with and without dashes and leading zeros), `Formula`, `Mol Weight` and `Molecular weight` (the formula and the weight follow from the structure, CLEAN-24), `endpoint` (which endpoints a compound carries, a record of the collection, not of the chemical; the inputs' own missing values show it, and measured alone such flags add nothing above noise), and the three mg/L columns: the fish, Daphnia and algae values in the second unit.
- The structure ships as `SMILES` (CLEAN-24), declared in `special_features`, so a benchmark encodes it as a structure and never as text; the recommended encoding is `data_foundry.special.chemistry.encode_smiles` (RDKit's 2D descriptors, the 166 MACCS keys and the ECFP4 counts). The values are RDKit's canonical form of the published `SMILES_Canonical` field. All 3,680 parse, none holds a `.`, so there are no salts or mixtures to split, and none carries stereochemistry, so no stereoisomer pair has to be decided (LEAK-18).
- Copies (LEAK-19): the file draws 14 substances twice, 28 of the 2,200 fish rows. A substance is the rows an InChIKey skeleton or a CAS-RN (its digits, leading zeros stripped) ties together; neither key alone finds all 14 (the skeleton finds 8, the CAS-RN 12). The two rows of a pair are the same measurement entered twice: their targets differ by at most 0.151 and by 0.002 in the median (at most 0.014 on the three pairs the registry repairs below). In 11 pairs the two drawings share a molecular formula and are tautomers of one compound (a chlorinated hydroxypyridine drawn as the pyridinone and as the hydroxypyridine; a hydroxyazobenzene as its azo and its hydrazone form), and one row is kept, the one whose `DB` names more sources, ties by the file's order. In 3 pairs the formulas differ, so one of the two drawings is a different chemical: CAS 275-51-4 is drawn as C10H8 and as C10H18, its fully saturated form, CAS 3347-22-6 as C14H4N2O2S2 and C14H6N2O2S2, and CAS 104653-34-1 as C31H23BrO2S and C31H25BrO2S. The registry settles all three, so the pair is repaired rather than dropped: azulene is C10H8, dithianon C14H4N2O2S2 and difethialone C31H23BrO2S (PubChem, read 2026-11-25), and the row carrying that formula is the one that stays (`REGISTRY_FORMULA`). The source count is no substitute for it - it would have kept the wrong drawing in all three pairs, the azulene drawn as C10H18 naming two sources against the right drawing's one, and the difethialone pair tying at two each so that the file's order decided. The kept dithianon row carries no `Molecular weight` and no mg/L value, so the unit cross-check above cannot be made on it. 2,186 compounds remain, no two of them one substance.
- Split (SPLIT-31): grouped on the Bemis-Murcko scaffold of the structure (`scaffold_groups`); a chemical without a ring, and each chemical of a scaffold holding more than a tenth of the set, is a group of its own. An assessor estimates the toxicity of an untested substance, often of a series not yet measured, so whole series are held out; qsar_fish_toxicity, qsar_bioconcentration, qsar_oral_toxicity and qsar_tid_11 group the same way. The source split at random within its own modelling.
- Covers qsar_fish_toxicity (908 fathead-minnow chemicals, Cassotti et al. 2015): on the shipped rows this set holds 807 of those 908 (88.9% by canonical SMILES with the stereo set aside, 785 by CAS-RN) at the same values (r 0.995, median absolute difference 0.0009, 570 of the 807 within 0.01) and adds 1,379 chemicals. Another compilation by another group from overlapping public pools, so its own record (PROV-4); qsar_fish_toxicity was retired on 2026-11-26 as a `Duplicate` of this set (PROV-6, Andrej), its chemicals a near-complete cut of the same data at the same values. Its retirement rests now on this set holding its chemicals at the same values as replaced data, not on both tasks being the structure alone, which they no longer are; the reason on that record is rewritten when the round is closed. The Daphnia endpoint of this file is the sibling of qsar_aquatic_toxicity in the same way, and holds 374 of its 546.
- The file's row order carries no clock: the records are the published SMILES in alphabetical order (only one of the 3,680 is out of that order), so neighbouring rows are near-analogs and the target repeats along the order - that is what the time probe's `order_drift` flags, a lag-1 autocorrelation of 0.33, not a trend with the row number (Spearman -0.03, p 0.18). The order is the leading atom of the structure, bromine first and the aromatic carbons last, not when a value was measured. The base class shuffles the rows regardless.
- The companion article is open and was read (PROV-17): the publisher's copy is paywalled, but the first author's thesis reproduces it, deposited at https://theses.fr/2020STRAF016/document (the Strasbourg repository serves the PDF), and the journal pages 655-675 are reproduced in it. Pages 658, 660 and 661 give the collection rule, the criterion the authors' search optimises and what they report for the models, all quoted above and in the metric's definition. Unread: Table S5 of the supporting information, which holds the formulas behind the reported r2 and RMSE and which the publisher gates; what it says would settle whether the criterion their search maximises ranks models exactly as rmse does (see the metric).
- The metric is the source's own (MET-5, MET-11): `rmse` on the shipped scale is the number the article compares models by every time it ranks one against another - its own models against the ECHA ones (p. 668) and against ECOSAR, VEGA and T.E.S.T. (p. 669), and the abstract's headline "RMSE_ext = 0.56-0.78 ... in line with those of state-of-the-art models". For the fish endpoint this record ships, the public consensus model scores RMSE 0.73 with r2 0.67 in fivefold cross-validation repeated ten times and RMSE 0.61 with r2 0.73 on the external test set at 66% data coverage (Tables 4 and 5, p. 666 and p. 668), and the final model merged with the industrial data RMSE 0.69. What the article selects models by is the cross-validated determination coefficient (p. 660), which ranks models exactly as rmse does if it is 1 - MSE/Var(y); that formula sits in the unread Table S5, so the metric's definition states the identity rather than resting on it. Declaring r2 itself would make the numbers depend on each fold's spread - the article shows it, since the ECHA fish model has the lower cross-validated RMSE (0.60 against 0.73) while the public one has the higher r2 (0.67 against 0.64) - and would break the comparison with qsar_fish_toxicity on the same target and scale. No score and no row changes either way.
- What a model fitted here is good for (USE-8): these rows are the public cut of the authors' collection, which they extended with industrial data and where they report that "industrial data performances were noticeably lower than those on public data", so an inventory of that kind is harder than these folds suggest. The error grows with the distance to the training side: measured over three repeats of the shipped splits, with the structure as the only input (2026-11-25), RMSE 0.87 on the 30.5% of scored test rows whose nearest training chemical is below 0.40 Tanimoto, against 0.49 where it is above 0.9. And the label has a floor of its own: the article's Figure 3 puts the agreement between the collected databases on the fish endpoint at RMSE 0.55 to 0.67, against the 0.715 an untuned LightGBM reached on the structure alone (2026-11-25; with the two inputs see the task probe below), so the headroom above today's models is smaller than an R2 of 0.67 suggests.
- Licence: the deposit states CC BY 4.0.
- Time basis: UnseenGroup: the use case predicts for substances not tested yet, which whole scaffolds held out stand for. A chemical's 96-hour fish LC50 is a property of the chemical, and the rows are a 2020 cut of public databases that keep growing. The file itself keeps no test date, species or condition, but a parent source dates the entries behind it: ECOTOX, through the ADORE release of its mortality tests, holds an entry for 1,444 of the 2,186 chemicals (66.1%) and dates each one, 1985 to 2022 by the record's own date; the sibling qsar_fish_toxicity was dated the same way, 850 of its 908 chemicals. Those dates do not set the split. The authors aim their models at chemicals like the ones they collected and benchmark an industrial inventory separately, not at the next entries of ECHA or ECOTOX (SPLIT-37, step 3), and the target barely moves with the entry date (Spearman -0.03). The split cannot test a chemistry that entered those databases after 2020.

## Splits

Repeated 3-fold cross-validation keeping each group of `scaffold` whole (shuffled group k-fold, a new draw per repeat): 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 2,186 rows (SPLIT-33).

Grouped splits on the Bemis-Murcko scaffold: all chemicals of one series stay on one side, so a model predicts chemicals of a series it has not seen. A chemical without a ring is held out on its own, and so is each chemical of the bare benzene scaffold, which holds more than a tenth of the set; those two carve-outs are 60.6% of the rows, and for them the split holds out nothing but the chemical itself. Chemicals with similar but not identical scaffolds can be on both sides.

1,764 groups over 2,186 chemicals, 588 groups in each test fold (666 to 816 chemicals), and no group on both sides of any of the 30 splits. 1,654 chemicals are a group of their own: 676 without a ring, 649 of the bare benzene scaffold (29.7% of the set, far above the tenth at which a scaffold is no series) and 329 the only chemical of their scaffold. The other 110 groups are series of 2 to 46 chemicals, 532 chemicals in all.

What the groups change, measured on three repeats of the shipped splits against three random 3-fold splits of the same rows (2026-11-25): no test chemical's group is in training, against 22.2% at random; but on the actual Bemis-Murcko scaffold, which the carve-outs do not group, 60.7% of the test chemicals still find their scaffold in training, against 82.8% at random. The test chemicals stay about as close to the training side either way: 12.3% have a training chemical at Tanimoto 0.7 or more (Morgan radius 2, 2,048 bits; median nearest 0.486) against 14.3% (0.506) at random.

Where that two-point difference comes from: on the 861 chemicals the grouping can group, the split removes 57% of the close analogs (8.1% at random to 3.5%); on the 649 bare-benzene chemicals it removes none (14.0% to 14.2%) and on the 676 ring-less ones next to none (22.5% to 21.8%). So this split holds out a chemical series for two fifths of the rows and a single chemical for the rest, and it removes less overlap than the other molecule datasets of this family - qsar_bioconcentration 12.6% to 6.4%, qsar_oral_toxicity 24.7% to 16.3%, qsar_tid_11 79.7% to 59.2%, nci_aids_antiviral_screen 32.4% to 15.3% - while the nearest sibling, qsar_fish_toxicity, removes even less on the same measurement (12.4% against 13.1% at random, Andrej, 2026-11-12).

10 repeat(s) x 3 fold(s) with seed 4267; train 1,370 to 1,520 rows, test 666 to 816 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1437 | 749 |
| 0 | 1 | 1485 | 701 |
| 0 | 2 | 1450 | 736 |
| 1 | 0 | 1506 | 680 |
| 1 | 1 | 1407 | 779 |
| 1 | 2 | 1459 | 727 |
| 2 | 0 | 1458 | 728 |
| 2 | 1 | 1448 | 738 |
| 2 | 2 | 1466 | 720 |
| 3 | 0 | 1444 | 742 |
| 3 | 1 | 1462 | 724 |
| 3 | 2 | 1466 | 720 |
| 4 | 0 | 1511 | 675 |
| 4 | 1 | 1457 | 729 |
| 4 | 2 | 1404 | 782 |
| 5 | 0 | 1478 | 708 |
| 5 | 1 | 1429 | 757 |
| 5 | 2 | 1465 | 721 |
| 6 | 0 | 1427 | 759 |
| 6 | 1 | 1425 | 761 |
| 6 | 2 | 1520 | 666 |
| 7 | 0 | 1488 | 698 |
| 7 | 1 | 1458 | 728 |
| 7 | 2 | 1426 | 760 |
| 8 | 0 | 1510 | 676 |
| 8 | 1 | 1370 | 816 |
| 8 | 2 | 1492 | 694 |
| 9 | 0 | 1496 | 690 |
| 9 | 1 | 1424 | 762 |
| 9 | 2 | 1452 | 734 |

</details>

## Group structure

One group is a chemical series: the chemicals that share one Bemis-Murcko scaffold (ring systems and the chains linking them; Bemis and Murcko 1996), computed with RDKit from the structure. A chemical without a ring, or one of a scaffold that holds more than a tenth of the set, is a group of its own (SPLIT-31). A hazard assessor estimates the fish toxicity of an untested substance, often of a series not yet measured, so whole series are held out: the source's own aim is "the chemical space of the current chemical industry" rather than the next entries of the databases it collected (the deposit's description). Each row is one prediction, made from the chemical's structure and the Daphnia and algae values the file holds for it.

| field | value |
|---|---|
| group column | `scaffold` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 1,764 |
| rows per group (min / median / max) | 1 / 1.0 / 46 |
| largest group | 2.1% of the rows |
| test groups per fold | 588 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 0.5% of the rows (chance: 0.1%) |
| label variance explained by the group | 0.90 (shuffled groups: 0.80) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. One row per substance where the file draws a chemical twice

The file holds 14 substances twice, under two drawings and two rows, with the same measurement: the two targets differ by at most 0.151 log units. A substance is the rows one InChIKey skeleton or one CAS-RN ties together. Where the two drawings share a molecular formula they are tautomers of one chemical and the better-sourced row is kept; where the formulas differ, one drawing is another chemical and the formula the registry gives for the CAS-RN says which row stays (`REGISTRY_FORMULA`). Without this step the same measurement could sit on both sides of a split.

| CASRN | Formula | SMILES | LC50 | DB | kept |
|---|---|---|---|---|---|
| 000071-73-8 | C11H18N2O2S | CCCC(C)C1(CC)C(=O)NC(=S)NC1=O | 3.992 | Literature set, VEGA | dropped |
| 71-73-8 | C11H18N2O2S | CCCC(C)C1(CC)C(=O)N=C(S)NC1=O | 3.966 | ECOTOX, OASIS, EPAFHM | kept |
| 827-43-0 | C10H10N2 | Cc1c[nH]c(-c2ccccc2)n1 | 3.546 | NITE, Literature set | kept |
| 000827-43-0 | C10H10N2 | Cc1cnc(-c2ccccc2)[nH]1 | 3.546 | Literature set | dropped |
| 000769-28-8 | C8H8N2O | Cc1cc(C)c(C#N)c(=O)[nH]1 | 2.975 | VEGA, Literature set | dropped |
| 769-28-8 | C8H8N2O | Cc1cc(C)c(C#N)c(O)n1 | 2.975 | ECOTOX, OASIS, EPAFHM, Literature set | kept |
| 97-39-2 | C15H17N3 | Cc1ccccc1NC(=N)Nc1ccccc1C | 4.1 | ECHA, NITE, Literature set | kept |
| 000097-39-2 | C15H17N3 | Cc1ccccc1N=C(N)Nc1ccccc1C | 4.101 | Literature set | dropped |
| 127-52-6 | C6H6ClNO2S | O=S(=O)(NCl)c1ccccc1 | 4.037 | ECHA | dropped |
| 127-52-6 | C6H6ClNO2S | O=S(O)(=NCl)c1ccccc1 | 4.085 | VEGA, Literature set | kept |
| 004214-79-3 | C5H4ClNO | O=c1ccc(Cl)c[nH]1 | 2.058 | VEGA, Literature set | dropped |
| 4214-79-3 | C5H4ClNO | Oc1ccc(Cl)cn1 | 2.056 | ECOTOX, OASIS, EPAFHM, Literature set | kept |
| 16879-02-0 | C5H4ClNO | O=c1cccc(Cl)[nH]1 | 2.781 | ECOTOX, OASIS, EPAFHM, Literature set, VEGA | kept |
| 16879-02-0 | C5H4ClNO | Oc1cccc(Cl)n1 | 2.782 | Literature set | dropped |
| 24245-27-0 | C13H13N3 | N=C(Nc1ccccc1)Nc1ccccc1 | 4.246 | ECHA, NITE, Literature set | kept |
| 000102-06-7 | C13H13N3 | NC(=Nc1ccccc1)Nc1ccccc1 | 4.095 | Literature set | dropped |
| 001689-82-3 | C12H10N2O | O=C1C=CC(=NNc2ccccc2)C=C1 | 5.232 | VEGA, Literature set | dropped |
| 1689-82-3 | C12H10N2O | Oc1ccc(N=Nc2ccccc2)cc1 | 5.229 | ECOTOX, OASIS, EPAFHM, Literature set | kept |
| 94-67-7 | C7H7NO2 | ON=Cc1ccccc1O | 4.628 | ECOTOX, OASIS, Literature set | kept |
| 94677 | C7H7NO2 | O=C1C=CC=CC1=CNO | 4.63 | Literature set | dropped |
| 138261413 | C9H10ClN5O2 | O=[N+]([O-])N=C1NCCN1Cc1ccc(Cl)nc1 | 3.049 | ECOTOX, EFSA, Literature set | kept |
| 105827-78-9 | C9H10ClN5O2 | O=[N+]([O-])NC1=NCCN1Cc1ccc(Cl)nc1 | 3.048 | Aquatic ECETOC, VEGA, Literature set | dropped |
| 275-51-4 | C10H18 | C1CCC2CCCC2CC1 | 4.168 | ECOTOX, Literature set | dropped |
| 275-51-4 | C10H8 | c1ccc2cccc-2cc1 | 4.154 | Literature set | kept |
| 3347-22-6 | C14H6N2O2S2 | N#CC1SC2=C(SC1C#N)C(=O)c1ccccc1C2=O | 6.254 | EFSA, ECOTOX, Literature set | dropped |
| 3347-22-6 | C14H4N2O2S2 | N#Cc1sc2c(=O)c3ccccc3c(=O)c=2sc1C#N | 6.254 | Literature set | kept |
| 104653341 | C31H25BrO2S | O=c1sc2ccccc2c(O)c1C1CC(C2(Br)C=CC(c3ccccc3)=CC2)Cc2ccccc21 | 6.935 | ECOTOX, Literature set | dropped |
| 104653-34-1 | C31H23BrO2S | O=c1c(C2CC(c3ccc(-c4ccc(Br)cc4)cc3)Cc3ccccc32)c(O)sc2ccccc12 | 6.932 | VEGA, Literature set | kept |

### 2. The published pLC50 is the target, not the value in mg/L

The file gives the fish endpoint twice, as -log10(mmol/L) and in mg/L, and the two agree on almost every compound (median absolute difference 0.0003 log units). Where they disagree the published pLC50 is the one that matches independent values of the same compound: on the 34 compounds that differ by more than 0.3 log it is the closer of the two to qsar_fish_toxicity's fathead-minnow value in 24 of the 25 cases that set holds, and to ADORE's fathead-minnow 96-hour LC50 in 27 of 28. The mg/L column is the target in another unit either way, so it is not a feature.

| the two value columns | compounds | share |
|---|---|---|
| with both columns | 2199 | 1 |
| differ by over 0.1 log | 90 | 0.0409 |
| over 0.3 log | 34 | 0.0155 |
| over 1 log | 3 | 0.0014 |

### 3. The Daphnia and algae values ship on the target's scale, shifted like it

The file gives the Daphnia and algae endpoints as -log10(mmol/L), like the fish one: recomputing each as -log10(mg/L / molecular weight) gives the published value with a median difference of 0 and a median absolute difference of 0.0003 for all three, whereas -log10(mol/L) would differ by exactly 3. So the two inputs take the same +3 shift as the target, which puts the target and both inputs on -log10(mol/L), and the same rounding to the three published decimals. A chemical without a value for an organism keeps a missing value, which is what the assessor sees at that moment. The mg/L columns do not ship; the 13 Daphnia compounds with a mg/L value of 0 carry a pEC50 of 5.9 to 9.8, so the pEC50 is the field to use.

| endpoint | chemicals with a positive mg/L value | median signed difference | median absolute difference |
|---|---|---|---|
| fish 96-hour | 2199 | 0 | 0.0003 |
| Daphnia 48-hour | 2107 | 0 | 0.0003 |
| algae 72-hour | 1440 | 0 | 0.0003 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `groups_not_clustered`: Rows are no closer to their own group than chance (0.5% of nearest neighbours vs 0.1%), and the group explains no more of the label than shuffled groups (0.90 vs 0.80). (hint: The grouping may not be needed: compare IID and grouped scores with `data-foundry probe group`.)

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| EC50 - ALGA | float64 | 1501 | 68.66 | 638 | 4.385, 3.385, 3.349, 3.616, 4.563, 4.839, 4.341, 3.932, 4.031, 4.416 |
| EC50 - DAPHNIA | float64 | 1156 | 52.88 | 911 | 3.77, 4.072, 3.662, 4.33, 5.42, 4.994, 4.365, 5.16, 4.56, 4.34 |
| LC50 | float64 | 0 | 0 | 1706 | 4.21, 3.43, 4.78, 4.805, 5.405, 4.56, 4.329, 3.84, 4.11, 3.24 |
| SMILES | string | 0 | 0 | 2186 | C=CC(=O)OCC1CCCO1, Nc1cccc2c(N)cccc12, O=CC=Cc1ccccc1, O=S(=O)(O)C(F)(F)C(F)(F)… |
| scaffold | string | 0 | 0 | 1764 | c1ccncc1, C1CCCCC1, c1ccc2ccccc2c1, c1ccc(Cc2ccccc2)cc1, c1ccc(Oc2ccccc2)cc1, c… |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.344 | -1.038 | 1.64 | 0.107 | log | 10824.3 | 404417 | exponential |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| EC50 - DAPHNIA | 1030 | 4.6779 | 1.3387 | 1.603 | 11.75 |
| EC50 - ALGA | 685 | 4.21167 | 1.05942 | 1.001 | 8.035 |
| LC50 | 2186 | 4.32153 | 1.28076 | 0.6 | 9.508 |

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| SMILES | 1 | C=CC(=O)OCC1CCCO1 | 1 | 0.05 |
| SMILES | 2 | Nc1cccc2c(N)cccc12 | 1 | 0.05 |
| SMILES | 3 | O=CC=Cc1ccccc1 | 1 | 0.05 |
| SMILES | 4 | O=S(=O)(O)C(F)(F)C(F)(F)C(F)(F)C(F)(F)F | 1 | 0.05 |
| SMILES | 5 | O=\[N+\](\[O-\])c1ccccc1O | 1 | 0.05 |
| scaffold | 1 | c1ccncc1 | 46 | 2.1 |
| scaffold | 2 | C1CCCCC1 | 40 | 1.83 |
| scaffold | 3 | c1ccc2ccccc2c1 | 25 | 1.14 |
| scaffold | 4 | c1ccc(Cc2ccccc2)cc1 | 24 | 1.1 |
| scaffold | 5 | c1ccc(Oc2ccccc2)cc1 | 23 | 1.05 |

## Build

| field | value |
|---|---|
| uuid | 01a2727d-b071-740b-94f3-489696b645dc |
| checksum | v2:fd525997d481c55a0f0d8a25bf09bb9926bcd55679f80787a264f31be54a1e55 |
| built_at | 2026-12-14T02:59:30+00:00 |
| path | aquatic_toxicity_lunghini_consensus/01a2727d-b071-740b-94f3-489696b645dc |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
