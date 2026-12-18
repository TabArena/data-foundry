---
report_format: data-foundry-report-v2
unique_name: protein_model_quality_rf_pcp
container_format: 2
checksum: v2:17b3334bbbcd2e91f0310420e35c6c31e55009e3c2053d8887eddbb76a8e8cf4
build:
  uuid: 01a27285-1dc4-701e-8d3b-0254d1d247e1
  checksum: v2:17b3334bbbcd2e91f0310420e35c6c31e55009e3c2053d8887eddbb76a8e8cf4
  built_at: '2026-12-14T03:07:38+00:00'
  path: protein_model_quality_rf_pcp/01a27285-1dc4-701e-8d3b-0254d1d247e1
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
  n_rows: 94083
  n_features: 6
  dtypes:
    category: 1
    float64: 5
    int64: 2
  n_test_dataset_rows: null
task:
  target: GDT
  problem_type: regression
  metric: mean_group_pearsonr
  metric_origin: context
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: protein_id
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: all_rows
    n_groups: 445
    test_groups_per_fold:
      min: 148
      max: 149
splits:
  n_repeats: 20
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'All rows of each recovered target key stay

    together, including verified same-protein accession aliases. The selected GDT
    task and preserved target alternatives share test groups;

    membership is verified explicitly.

    All 342 CASP identities are verified; three retain source IDs. Sequence-family
    independence is not claimed.

    The source''s own files train on CASP5-9 and the classic sets and validate on
    CASP10. Forward windows by CASP

    round (train on all earlier rows, untuned LightGBM, per-protein correlation) score
    CASP8 0.339, CASP9 0.484

    and CASP10 0.009; through CASP9 they match the grouped folds within 0.04 (2026-11-05,
    without the relaxed

    natives; 0.340, 0.483, 0.016 and 0.03 with them), so the rounds show no drift,
    and

    CASP10''s low score comes from its other descriptor convention (the SL note),
    not from time. The grouped

    split is kept (Andrej, 2026-11-12: "I go back to by split by protein").'
  n_train:
    min: 50557
    max: 71679
  n_test:
    min: 22404
    max: 43526
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - task_metric_input_is_model_input
  accepted: {}
decisions: []
---

# protein_model_quality_rf_pcp

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `GDT`, scored with `mean_group_pearsonr` on grouped splits by `protein_id`. 94,083 rows and 6 features. Source: Other (2014).

Built as `01a27285-1dc4-701e-8d3b-0254d1d247e1` on 2026-12-14. See [Build](#build).

## In brief

**Question.** What fraction of reference residues aligns within the source's four GDT distance tolerances?

**Use case.** A structural-biology researcher ranks all candidate models generated for one protein, best to worst, before the experimental reference is available; scored by the correlation within each protein.

**One row.** One of 94,083 protein-structure candidate rows in the author's mixed CASP5-10 and classic-decoy release; 4,893 explicitly named native reference structures and the rosetta62 set's 1,011 relaxed native structures are excluded from this candidate population.

**Predicted.** Fractional GDT_TS at 1, 2, 4 and 8 angstrom tolerances; higher is better.

**Known at prediction time.** Candidate-structure total solvent-accessible area, cumulative aliphatic C-beta distances, empirical energy, secondary-structure score, the candidate's residue count and aliphatic pair count. The residue count is fixed per target in CASP6-9 and acts as the target's length; in CASP10 it is the candidate's own length and varies within all 67 targets.

**What the test data stands for.** Whole canonical protein identities are held out. Protein identities are verified for 342 CASP targets: 339 organizer links and three sequence checks. No alias overlaps a classic target.

**Our changes to the source.** Exclude explicitly named native references and relaxed natives; recover target keys; retain the original GDT_TS scale and all six supplied descriptors. Myunghwan selected GDT_TS after comparing all three targets.

> **Use case fit: approximate (a stand-in with a known gap).** The original task predicts quality before the experimental reference is known. Left out are inputs the researcher would have: the generating server and its own model rank, the decoy set, the target's full length. 64% of rows are classic decoy sets, several merged within one protein, and CASP10 descriptors follow another convention than CASP5-9; alignment conventions are unresolved.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |
| [`protein_aliases.json`](protein_aliases.json) | Read by `dataset.py`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/protein_model_quality_rf_pcp.md`](../../../../curation/records/protein_model_quality_rf_pcp.md)
- The original source: <https://sourceforge.net/projects/rf-pcp/files/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/protein_model_quality_rf_pcp/`. To get them:

```text
Download the author's RF-PCP-DataSet.zip from
https://downloads.sourceforge.net/project/rf-pcp/RF-PCP-DataSet.zip and extract its three CSVs under
local-data-warehouse/protein_model_quality_rf_pcp/.
Archive SHA256: d7d057c1f8043f7289fdbeed7cc36c26086650afc3e4ce7d8ad1228c09baef17.
This candidate reads RF-PCP-Full-dataset.csv. The two other CSVs are retained as source evidence.
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/protein_model_quality_rf_pcp   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/protein_model_quality_rf_pcp   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://sourceforge.net/projects/rf-pcp/files/ |
| year | 2014 |
| domain | biology & life sciences |
| license | No dataset licence stated in the author archive or inspected release listing |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | rana2015rfpcp |
| rows x columns | 94,083 x 8 |
| task.target | GDT |
| task.problem_type | regression |
| task.metric | mean_group_pearsonr |
| task.split_regime | grouped_non_iid |
| task.group_on | protein_id |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `mean_group_pearsonr` (custom; takes value; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean over groups of the Pearson correlation within the group; an optional method first ranks and gaussianizes the predictions and powers both sides, as a tournament's correlation does |
| reason | The use case ranks the candidate structures of one target, so each target is scored on its own (CASP10's quality assessment reports per-target and pooled correlation side by side). The per-target correlation stands in for the top-1 GDT_TS loss of picking the best model and ranks models the same way. Rana et al. (DOI 10.1142/S0219720015500055) report RMSE, correlation, R2 and tolerance accuracy side by side. Pooled RMSE does not score the decision: each protein's true mean, which orders no candidate, beats LightGBM on it (0.124 against 0.187). A protein whose predictions are all equal scores 0 instead of being left out, so declining to rank a protein earns nothing over a guess. Exception to MET-5 (Lennart, 2026-11-04). |
| inputs | group: `protein_id` |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime</summary>

- categorical (1): `protein_id`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{rana2015rfpcp,
  title={Quality assessment of modeled protein structure using physicochemical properties},
  author={Rana, Prashant Singh and Sharma, Harish and Bhattacharya, Mahua and Shukla, Anupam},
  journal={Journal of Bioinformatics and Computational Biology},
  volume={13}, number={2}, pages={1550005}, year={2015},
  doi={10.1142/S0219720015500055}
}
```

</details>

## Sample rows

The first 5 of 94,083 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| GDT | Area | ED | Energy | SS | SL | PN | protein_id |
|---|---|---|---|---|---|---|---|
| 0.617 | 9423.3 | 11692.6 | -803.376 | 45 | 156 | 654 | pdb:2l3f |
| 0.1906 | 10610 | 17406.1 | -2907.4 | 21 | 143 | 891 | pdb:1vls |
| 0.8279 | 3899.45 | 2086.28 | -1975.1 | 3 | 63 | 184 | pdb:1r69 |
| 0.3347 | 4194.23 | 3072.54 | -526.64 | 39 | 62 | 222 | pdb:1trl |
| 0.4521 | 9430.97 | 18488.7 | -4842 | 9 | 146 | 891 | pdb:1vls |

## Curation notes

- Prediction point: after generating a candidate structure, before its experimental reference is available.
- Curator decision (2026-10-29, Myunghwan): Include GDT_TS as a historical tabular
  benchmark with the documented descriptor uncertainties. Source year 2014 and the
  identity-based exclusion of 4,893 native references are accepted; retain 95,094 rows
  (superseded 2026-11-05: 94,083 rows, the 1,011 relaxed natives leave too, CC below)
  and the three documented ambiguous zero-RMSD cases. Preserve source values and the
  historical approximate fit; no modern-generator or protein-family claim is made.
- Models differ on the declared metric (TP-3): on the 60 shipped splits (20 x 3), untuned ridge scores
  0.328, a random forest 0.322 and LightGBM 0.320, an order that holds in every block of ten repeats
  (2026-11-12). On the nine splits of the earlier 3 x 3 build, untuned LightGBM scored 0.322 and
  ridge 0.272, LightGBM higher in all nine (2026-11-05, without the relaxed natives; 0.355 against 0.294 with
  them, review panel 2026-11-04); why the two runs order ridge and LightGBM differently was not
  examined. The earlier five-fold comparison
  (ridge RMSE 0.19318568 against LightGBM 0.17894541, 7.37%) was measured for the RMSE fallback and is
  historical.
- The author archive has 99,987 complete rows. Exclude 4,893 IDs beginning native_ or ending _native.pdb
  because this candidate
  population scores generated structures. Preserve zero-error generated models; do not filter on labels.
  Myunghwan approved this identity-based native-row exclusion. Two retained perfect-label
  IDs, casp5_T0156_1nxj.nNh1.pdb and ROSETTA_1aa2_1aa2h2.pdb, may be reference-like but their identities
  are unverified. Retain CASP10_T0676_HOMER_TS2.pdb: zero matched RMSD and low global scores can reflect
  limited alignment coverage; no label repair is supported by the source evidence.
- CC (2026-11-05, Lennart): `grouping.context="all_rows"` (SPLIT-23, USE-6; as sat11_hand_algo_runtime): the researcher holds all of a target's candidates when ranking them, so a model may compare a candidate with the other candidates of its protein. A model that does so (each descriptor's z-score and rank within its protein, the group size) scored 0.517 against 0.355 on the frame with the relaxed natives and 0.483 against 0.322 without them; that use is legitimate now, not an exploit. huesken_sirna_efficacy is reopened to follow.
- CC (2026-11-05, Lennart): the rosetta62 set's 1,011 relaxed natives leave by identity (USE-7 via
  CLEAN-11), like the 4,893 named natives. Their IDs (`rosetta62_<pdb>_rn<pdb>.out.N.pdb`, matched on
  `_rn<pdb>.out.`) sit in the folder `relaxed_natives/` of the set's own archive (Zenodo 48780): the
  experimental structure energy-minimised, which exists only once the reference is known. The pattern matches
  only these 1,011 rosetta62 rows, none of the three zero-RMSD rows above; they held 8 of the 10 GDT_TS = 1
  rows and the best candidate in 55 of the 56 rosetta62 proteins. 94,083 rows and 445 proteins remain, each
  rosetta62 protein with at least 99 de novo decoys.
- Predict GDT_TS in its supplied scale. Remove both alternative outcome columns and the structure ID
  from predictors. All six released descriptors remain numeric. No target transform or clipping.
- Source Sections 2.2 and 2.3 define RMSD in angstroms and TM/GDT as fractional scores. Area is absolute
  solvent-accessible surface area; ED sums aliphatic C-beta distances; PN counts aliphatic residue pairs.
  SS compares STRIDE with PSIPRED. Its equation counts agreement but the prose says mismatch; retain the
  supplied number without complementing it. 5,620 scores exceed the row's sequence length and 5,414 the
  largest length in their protein; source coverage versus full-sequence alignment is unverified. No native-reference leakage is demonstrated.
  The retrieved archive has no feature-generation code; row-level generation was not reconstructed.
- ED is a sum of pair distances over the PN pairs, and PN is fixed by the sequence (constant within protein
  and sequence length in 1,143 of 1,245 cells). A sum over one or more pairs cannot be 0, and a sum over no
  pairs cannot be positive, so ED = 0 with PN > 0 (71 rows) and PN = 0 with ED > 0 (60 rows) become missing
  and the rows stay (CLEAN-11; Lennart, 2026-11-04). 129 of the 131 rows have a same-protein, same-length
  sibling with the value positive (counts of 2026-11-05, without the relaxed natives); the other two
  (CASP10_T0692_FALCON-TOPO_TS5.pdb and CASP10_T0716_sysimm_TS4.pdb) are the only rows of their length in a
  protein whose other rows are positive.
- SL counts the residues of the candidate model. In CASP6-9 and the ROSETTA, John2002 and rosetta62 sets it
  is constant within every target, so it acts as the target's length; in CASP10 it varies within all 67
  targets (and within 2 of 37 CASP5 targets and 12 classic-set proteins), so it measures the candidate's
  coverage of a GDT_TS normalised by the target's length. On the CASP10 targets of the shipped splits,
  ranking by SL alone scores 0.50 on the metric and a row-only LightGBM 0.05 (review panel, 2026-11-04;
  the same without the relaxed natives, 2026-11-05).
  The full file has 2,259 CASP10 rows that the paper's validation file lacks (66 of 67 targets, median
  GDT_TS 0.238 against 0.441).
- Energy is signed in the release despite absolute-sum prose; retain signs and extreme finite values.
  Neither a large magnitude nor a negative energy is itself proof of a recording error or leakage.
- Protein keys come from source filenames. CASP keys use T identifiers, case-normalized; classic sets use
  native PDB accessions, conservatively merging chain variants and collections. Legacy smd3 is distinct.
  The required, hash-verified protein_aliases.json merges six verified same-protein components across PDB
  accessions and collections (14 source keys become six groups), using RCSB sequences and UniProt identity.
  No key is inferred by feature clustering or target values.
- Official CASP pages map 339 observed targets to experimental PDB accessions, none shared with classic
  targets. Three further identities are confirmed by exact sequences and retain original keys, with no
  colliding aliases. This is not a sequence-family split.
- The metric (Lennart, 2026-11-04; exception to MET-5): `mean_group_pearsonr` on `protein_id`, the
  correlation within each protein averaged over proteins, because the use case ranks one protein's
  candidates. The paper reports RMSE, correlation, R2 and tolerance accuracy side by side; pooled RMSE rewards
  a protein's typical quality, and each protein's true mean, which orders no candidate, beats LightGBM on it
  (0.124 against 0.187 on the nine shipped splits, 2026-11-05; 0.134 against 0.188 with the relaxed natives).
  The correlation stands in for the top-1 GDT_TS loss (the best candidate's GDT_TS
  minus the picked one's) that CASP11-14 use to score picking a model; both rank three test models the same
  way (review panel, 2026-11-04). A protein whose candidates all get the same prediction scores 0; a protein
  whose GDT_TS does not vary would be left out, and there is none (the library's rule since 2026-11-05).
  Each test fold holds 148-149 proteins with a median of 102-108 candidates,
  at least 13. In the 19 proteins merged across decoy collections (26% of rows), the score partly rewards
  telling the collections apart, about +0.01 on the fold mean.
- `Energy` stays as supplied (Lennart, 2026-11-04): the extreme positive values (up to 7e11) are ProSEE's
  output for unminimized models whose atoms overlap, continuous with the rest and carrying signal (mean GDT_TS
  0.339 against 0.398), so unusual rather than impossible (CLEAN-11). `SS` has no bound the source gives.
- CC (2026-11-12, Andrej): the split stays by protein ("I go back to by split by protein"; SPLIT-37): a split
  by CASP round was weighed and is not built. Windows by round score
  within 0.03 of a same-size protein split on CASP8 and CASP9 and 0.03 to 0.07 lower on CASP7; CASP10 scores
  about 0 under any split that trains on the earlier rounds, a change of descriptor convention rather than
  time (splits_comment).
- CC (2026-11-12, Andrej): twenty repeats of the protein split, 20 x 3 (SPLIT-33): the metric scores one
  correlation per protein, so the split count counts the 445 proteins, 297 on the train side. On the earlier
  3 x 3, two of three disjoint blocks of three repeats ranked LightGBM and the random forest in the opposite
  order to the full 20 x 3 run; twenty repeats rank ridge, forest and LightGBM the same way in every subset
  (LightGBM - ridge -0.008, t -4.5 across repeats).
- Outdated (Lennart, 2026-11-04): six global descriptors of 2002-2012 server models; since CASP15 the
  standard is the predictor's own confidence (pLDDT). Kept as a small grouped biology task, with no new features.
- First release is the August 2014 source archive; the paper appeared online in December 2014 and in 2015.
  The year denotes the first release, not the paper's issue year. No source metadata is overwritten silently.
- Time basis: UnseenGroup (Andrej, 2026-11-13; `Timeless` before): the use case ranks the candidates of a protein whose structure is not known, so the split holds out whole proteins. A candidate's GDT against its reference is fixed once both exist; windows by CASP round score within 0.03 of the protein split on CASP8 and CASP9. It cannot test candidates from later prediction methods (the descriptors come from 2002-2012 server models).

## Splits

Repeated 3-fold cross-validation keeping each group of `protein_id` whole (shuffled group k-fold, a new draw per repeat): 20 repeat(s) x 3 folds, 60 splits, the repeats set by the 445 scored units (SPLIT-33).

All rows of each recovered target key stay
together, including verified same-protein accession aliases. The selected GDT task and preserved target alternatives share test groups;
membership is verified explicitly.
All 342 CASP identities are verified; three retain source IDs. Sequence-family independence is not claimed.
The source's own files train on CASP5-9 and the classic sets and validate on CASP10. Forward windows by CASP
round (train on all earlier rows, untuned LightGBM, per-protein correlation) score CASP8 0.339, CASP9 0.484
and CASP10 0.009; through CASP9 they match the grouped folds within 0.04 (2026-11-05, without the relaxed
natives; 0.340, 0.483, 0.016 and 0.03 with them), so the rounds show no drift, and
CASP10's low score comes from its other descriptor convention (the SL note), not from time. The grouped
split is kept (Andrej, 2026-11-12: "I go back to by split by protein").

20 repeat(s) x 3 fold(s) with seed 4267; train 50,557 to 71,679 rows, test 22,404 to 43,526 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 60 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 65075 | 29008 |
| 0 | 1 | 65080 | 29003 |
| 0 | 2 | 58011 | 36072 |
| 1 | 0 | 64398 | 29685 |
| 1 | 1 | 63416 | 30667 |
| 1 | 2 | 60352 | 33731 |
| 2 | 0 | 58474 | 35609 |
| 2 | 1 | 69448 | 24635 |
| 2 | 2 | 60244 | 33839 |
| 3 | 0 | 62965 | 31118 |
| 3 | 1 | 56635 | 37448 |
| 3 | 2 | 68566 | 25517 |
| 4 | 0 | 71679 | 22404 |
| 4 | 1 | 54090 | 39993 |
| 4 | 2 | 62397 | 31686 |
| 5 | 0 | 61405 | 32678 |
| 5 | 1 | 65073 | 29010 |
| 5 | 2 | 61688 | 32395 |
| 6 | 0 | 63826 | 30257 |
| 6 | 1 | 55487 | 38596 |
| 6 | 2 | 68853 | 25230 |
| 7 | 0 | 62916 | 31167 |
| 7 | 1 | 63307 | 30776 |
| 7 | 2 | 61943 | 32140 |
| 8 | 0 | 60109 | 33974 |
| 8 | 1 | 65076 | 29007 |
| 8 | 2 | 62981 | 31102 |
| 9 | 0 | 60512 | 33571 |
| 9 | 1 | 65565 | 28518 |
| 9 | 2 | 62089 | 31994 |
| 10 | 0 | 68677 | 25406 |
| 10 | 1 | 68932 | 25151 |
| 10 | 2 | 50557 | 43526 |
| 11 | 0 | 68892 | 25191 |
| 11 | 1 | 56132 | 37951 |
| 11 | 2 | 63142 | 30941 |
| 12 | 0 | 62041 | 32042 |
| 12 | 1 | 59134 | 34949 |
| 12 | 2 | 66991 | 27092 |
| 13 | 0 | 60113 | 33970 |
| 13 | 1 | 58598 | 35485 |
| 13 | 2 | 69455 | 24628 |
| 14 | 0 | 57859 | 36224 |
| 14 | 1 | 64110 | 29973 |
| 14 | 2 | 66197 | 27886 |
| 15 | 0 | 62128 | 31955 |
| 15 | 1 | 63174 | 30909 |
| 15 | 2 | 62864 | 31219 |
| 16 | 0 | 64252 | 29831 |
| 16 | 1 | 59177 | 34906 |
| 16 | 2 | 64737 | 29346 |
| 17 | 0 | 66501 | 27582 |
| 17 | 1 | 55409 | 38674 |
| 17 | 2 | 66256 | 27827 |
| 18 | 0 | 58059 | 36024 |
| 18 | 1 | 64540 | 29543 |
| 18 | 2 | 65567 | 28516 |
| 19 | 0 | 69000 | 25083 |
| 19 | 1 | 58290 | 35793 |
| 19 | 2 | 60876 | 33207 |

</details>

## Group structure

A group collects candidates for one canonical protein. CASP uses T identifiers and classic decoys use native PDB identifiers. Source Section 2.2 defines quality relative to experimental structure; Evaluation holds out target proteins. Verified same-protein accession aliases are merged. Cross-source alias completeness is an open qualification issue, not established by the group checks. A target's candidates are in hand together when they are ranked (CASP releases a target's server models at once), so a model may see all rows of a test protein (`all_rows`).

| field | value |
|---|---|
| group column | `protein_id` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | all_rows |

| statistic | value |
|---|---|
| groups | 445 |
| rows per group (min / median / max) | 13 / 107.0 / 3,775 |
| largest group | 4.0% of the rows |
| test groups per fold | 148 to 149 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 82.2% of the rows (chance: 1.0%) |
| label variance explained by the group | 0.60 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `task_metric_input_is_model_input`: The metric reads the task's group or time column(s) ['protein_id'] where they are; they are not scoring columns.

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| protein_id | category | 0 | 0 | 445 | pdb:1ctf, pdb:1ig5, pdb:1igd, pdb:1eh2, pdb:1trl, pdb:1dkt, pdb:1nkl, pdb:1beo,… |
| ED | float64 | 71 | 0.08 | 90321 | 2651.35, 2722.54, 2845.74, 2704.97, 5851.83, 3422.7, 4689.29, 2360.91, 37899.4,… |
| PN | float64 | 60 | 0.06 | 706 | 481.0, 165.0, 222.0, 371.0, 167.0, 342.0, 226.0, 115.0, 87.0, 1014.0 |
| Area | float64 | 0 | 0 | 87356 | 11958.3, 11202.0, 9885.67, 7860.02, 5805.07, 13537.8, 5449.85, 4474.95, 11664.2… |
| Energy | float64 | 0 | 0 | 86808 | -1128.3, -1011.4, -1352.9, -1109.4, -1095.0, -1345.9, -1141.5, 1056.1, -1053.8,… |
| GDT | float64 | 0 | 0 | 8262 | 0.25, 0.3125, 0.375, 0.5, 0.2813, 0.3, 0.2857, 0.2727, 0.2917, 0.2465 |
| SS | int64 | 0 | 0 | 394 | 11, 38, 33, 45, 39, 13, 36, 14, 15, 17 |
| SL | int64 | 0 | 0 | 435 | 76, 68, 62, 79, 100, 56, 65, 98, 55, 72 |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.865 | -0.354 | 0.038 | 0.267 | log | 10688.3 | -28939.6 | lognormal |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| Area | 94083 | 8052.71 | 4469.92 | 2453.47 | 66819.2 |
| ED | 94012 | 26184.9 | 65103.3 | 46.3885 | 1.61443e+06 |
| Energy | 94083 | 1.75625e+08 | 7.40785e+09 | -15906 | 6.9813e+11 |
| SS | 94083 | 60.3167 | 61.2904 | 0 | 471 |
| SL | 94083 | 125.073 | 87.3054 | 24 | 739 |
| PN | 94023 | 1055.79 | 1889.61 | 5 | 20860 |
| GDT | 94083 | 0.389197 | 0.195086 | 0.0116 | 1 |

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| protein_id | 1 | pdb:1ctf | 3775 | 4.01 |
| protein_id | 2 | pdb:1ig5 | 2920 | 3.1 |
| protein_id | 3 | pdb:1igd | 2344 | 2.49 |
| protein_id | 4 | pdb:1eh2 | 2160 | 2.3 |
| protein_id | 5 | pdb:1trl | 1811 | 1.92 |

## Build

| field | value |
|---|---|
| uuid | 01a27285-1dc4-701e-8d3b-0254d1d247e1 |
| checksum | v2:17b3334bbbcd2e91f0310420e35c6c31e55009e3c2053d8887eddbb76a8e8cf4 |
| built_at | 2026-12-14T03:07:38+00:00 |
| path | protein_model_quality_rf_pcp/01a27285-1dc4-701e-8d3b-0254d1d247e1 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
