---
report_format: data-foundry-report-v2
unique_name: papyrus_bioactivity
container_format: 2
checksum: v2:be1b47ba8f91c1d836e563a9044c4739f9e42cef981ca66bdbd8f4598f7ff5b2
build:
  uuid: 01a1c4a3-5dd9-7593-8c3b-19181baab684
  checksum: v2:08eb2e46164bb6dbb4f13509ecae23b7f124da5557b178805cc24bb11ddaf47c
  built_at: '2026-11-10T08:47:45+00:00'
  path: papyrus_bioactivity/01a1c4a3-5dd9-7593-8c3b-19181baab684
  data_foundry_version: 0.0.5
  git_sha: f3f5797fde2b9cd7eeca788bb5bbf35e5f905499
  libraries:
    python: 3.12.3
    pandas: 3.1.0
    numpy: 2.5.4
    pyarrow: 26.0.0
    scikit-learn: 1.7.2
    polars: 2.0.0
build_stale: true
data:
  n_rows: 692017
  n_features: 7
  dtypes:
    Float64: 1
    Int64: 1
    category: 4
    int64: 1
    string: 2
  n_test_dataset_rows: null
task:
  target: mean_pchembl
  problem_type: regression
  metric: rmse
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: null
  time_on: entry_year
  time_unit: years
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
  special_features:
    SMILES: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 2
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Windows on the year each compound enters the catalogue (`entry_year`, its
    first document year, no input),

    leaf L-CAT.entry-date of the split tree, with no gap: a published measurement
    is known when its paper

    appears. A test window holds the compounds first documented in it, with all their
    protein pairs, so each

    test compound is new to the catalogue (Lennart, 2026-11-30, review issue 2 B).
    A training row also needs its

    own label final before the window (`label_year`, the last document behind its
    mean, no input), so no

    training label takes in a later document; an older compound''s pairs measured
    again in or after the window

    neither train nor test there. Keyed on the last document year instead (Andrej,
    2026-11-24, issue 1 C), the

    newest window held 18.8% of rows whose measurements were all published before
    it. The windows are the

    curator''s (Andrej, 2026-11-24): the newest joins 2022 and 2023, because the release''s
    last year holds a fifth

    of a usual one (ChEMBL 34 curates a paper some time after it appears), and the
    two before it are single

    years. The declared horizon is the newest window''s two years; the other two windows
    predict one year ahead.

    A year is the finest step the source''s dates give, and the use case names no
    refit cadence. Three windows

    meet SPLIT-33''s target of 3 for this size. Proteins recur, and a test compound
    may have a close chemical

    analogue in training.'
  n_train:
    min: 575866
    max: 656250
  n_test:
    min: 31892
    max: 38422
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted: {}
decisions:
- Source pair means and the measured cohort
---

# papyrus_bioactivity

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `mean_pchembl`, scored with `rmse` on temporal splits by `entry_year` (one step is a year). 692,017 rows and 7 features. Source: Other (2021).

Built as `01a1c4a3-5dd9-7593-8c3b-19181baab684` on 2026-11-10, but `dataset.py` has changed since: it now gives checksum `v2:be1b47ba8f91c1d836e563a9044c4739f9e42cef981ca66bdbd8f4598f7ff5b2`, so the build is stale. See [Build](#build).

## In brief

**Question.** What mean log potency will a new compound have against a specified protein target?

**Use case.** For example, a medicinal chemist estimates a candidate compound's potency against a selected protein before an assay, to choose compounds for experimental follow-up. Papyrus models such compound-protein interactions.

**One row.** One standardized compound-protein pair in Papyrus2024.2, with an exact source mean derived only from recognized Ki, KD, IC50 or EC50 measurements. Multiple proteins and organisms remain pooled.

**Predicted.** The source's mean pChEMBL value, already a negative-log molar potency scale; higher is stronger. It is an average of published log measurements, not a new mean of our construction.

**Known at prediction time.** The compound's structure and the selected protein's identity, sequence when available, organism, classification, length and mutation identity. No assay result, source potency summary or outcome history.

**What the test data stands for.** Each compound is dated by the year it enters the catalogue, its first document, and three windows test the compounds first documented in them: 2022 with 2023, then 2021, then 2020. Every protein pair of a test compound goes with it; training holds the earlier compounds' pairs whose labels were final before the window. Proteins may recur.

**Our changes to the source.** We keep high-quality exact means composed solely of recognized potency types, join intrinsic protein metadata, remove source/provenance and outcome-derived predictors, and split by the year each compound enters the catalogue, training only on labels final before the window.

> **Use case fit: approximate (a stand-in with a known gap).** Published mean log potency combines assay types and laboratories without a fixed experimental protocol. The windows test the compounds the literature first measures next, and every training label is final at its cut; the test compound's own papers are held out, but its chemical analogues need not be. Structures omit stereochemistry, and exact reported potency measurements do not represent a complete prospective screening library.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/papyrus_bioactivity.md`](../../../../curation/records/papyrus_bioactivity.md)
- The original source: <https://doi.org/10.4121/16896406.v1>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/papyrus_bioactivity/`. To get them:

```text
The first Papyrus data publication is cited as 2021 in the 2023 paper (reference 20).
This definition pins release 2024.2 / files05.7: https://zenodo.org/records/13987985 .
Download these two publisher files into local-data-warehouse/papyrus_bioactivity/raw/:

mkdir -p local-data-warehouse/papyrus_bioactivity/raw
wget -O local-data-warehouse/papyrus_bioactivity/raw/05.7_combined_set_without_stereochemistry.tsv.xz 'https://zenodo.org/records/13987985/files/05.7_combined_set_without_stereochemistry.tsv.xz?download=1'
wget -O local-data-warehouse/papyrus_bioactivity/raw/05.7_combined_set_protein_targets.tsv.xz 'https://zenodo.org/records/13987985/files/05.7_combined_set_protein_targets.tsv.xz?download=1'

The commands save the filenames this definition expects. The publisher MD5 values are checked before
preparation. The high-quality source slice is reproduced by this definition; no external script is needed.
The release README and 05.7_additional_files.zip document schema, counts and CC BY-SA 4.0 terms.
```

On first use, `_prepare_raw_files` writes `raw/05.7_high_quality_source_rows.parquet`, `raw/05.7_recognized_structure_keys.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/papyrus_bioactivity   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/papyrus_bioactivity   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.4121/16896406.v1 |
| year | 2021 |
| domain | chemistry & material science |
| license | CC BY-SA 4.0 |
| data_tags | Non-IID, Temporal |
| reference | bequignon2023papyrus |
| rows x columns | 692,017 x 9 |
| task.target | mean_pchembl |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | temporal_non_iid |
| task.time_on | entry_year |
| task.time_unit | years |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | sqrt(mean((y - p)^2)) |
| reason | Bequignon et al. 2023, Bioactivity modelling/Fig.5, doi:10.1186/s13321-022-00672-x reports RMSE and Pearson correlation side by side; no unique primary regression metric. Fallback RMSE directly scores the source mean pChEMBL scale, already logarithmic. |

<details>
<summary>Feature types: 4 categorical, 1 string, 0 datetime, smiles `SMILES`</summary>

- categorical (4): `protein_id`, `protein_organism`, `protein_classification`, `protein_variant`
- string (1): `protein_sequence`
- datetime (0): none
- special feature `SMILES`: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{bequignon2023papyrus,
  title={Papyrus: a large-scale curated dataset aimed at bioactivity predictions},
            author={Bequignon, Olivier J. M. and Bongers, Brandon J. and Jespers, Willem and IJzerman, Ad P.
  and van der Water, Bob and van Westen, Gerard J. P.},
  journal={Journal of Cheminformatics},
  volume={15},
  number={3},
  year={2023},
  doi={10.1186/s13321-022-00672-x}
}
```

</details>

## Sample rows

The first 5 of 692,017 rows of the final frame (the oldest rows: the frame is sorted by `entry_year`). Cells are cut at 40 characters.

| mean_pchembl | SMILES | protein_id | protein_sequence | protein_organism | protein_classification | protein_length | protein_variant | entry_year |
|---|---|---|---|---|---|---|---|---|
| 7.6 | COc1cccc(N2CCN(Cc3ccc(F)cc3Cl)C(=O)C2=O… | Q99572_WT | MPACCSCSDVFQYETNKVTRIQSMNYGTIKWFFHVIIFS… | Homo sapiens (Human) | Ion channel->Ligand-gated ion channel->… | 595 | WT | 1976 |
| 7.03 | O=C1CNc2ccc(-c3nc(C4CCCCN4C(=O)COc4cccc… | P50416_WT | MAEAHQAVAFQFTVTPDGIDLRLSHEALRQIYLSGLHSW… | Homo sapiens (Human) | Enzyme->Transferase | 773 | WT | 1976 |
| 6.5 | Cc1noc(C)c1CC(=O)NCc1ccc(Cl)c(Cl)c1 | Q99572_WT | MPACCSCSDVFQYETNKVTRIQSMNYGTIKWFFHVIIFS… | Homo sapiens (Human) | Ion channel->Ligand-gated ion channel->… | 595 | WT | 1976 |
| 5.66 | COc1ccc(Cl)cc1S(=O)(=O)n1ccc2ccc(C(=O)N… | Q92523_WT | MAEAHQAVAFQFTVTPDGVDFRLSREALKHVYLSGINSW… | Homo sapiens (Human) | Transporter->Group translocator | 772 | WT | 1976 |
| 4.56 | O=C(COc1ccccc1)N1CCCCC1c1nc(-c2ccc3\[nH\]… | Q92523_WT | MAEAHQAVAFQFTVTPDGVDFRLSREALKHVYLSGINSW… | Homo sapiens (Human) | Transporter->Group translocator | 772 | WT | 1976 |

## Curation notes

Papyrus2024.2/files05.7 supplies standardized non-stereochemical activities and intrinsic protein metadata.

- Before assay, the query specifies a compound and protein. Fit transformations on training rows only;
  freeze the predictor for each query. Statistics from other held-out assay records, including externally
  preloaded held-out counts, violate this pointwise contract and must be investigated and excluded.
- Of 59,460,216 source rows, 1,369,350 have Quality High and exact relation '='. We retain 692,017 complete
  source means composed solely of Ki, KD, IC50 or EC50; type_other contains untraceable/derived quantities.
  No measurements are selectively removed and re-averaged, no Ki-only restriction or per-protein cuts occur.
- mean_pchembl is exactly pchembl_value_Mean: published mean log potency, with no extra log/conversion.
  557,429 labels have one measurement; 30,723 combine recognized endpoint types. Mixed assays/laboratories,
  omitted stereochemistry and the selected measured cohort make the pre-assay use case approximate.
- The many-to-one protein join retains selected-target identity, sequence, organism, classification,
  length and mutation identity. Identity is a meaningful repeated query entity. Nine proteins/60 rows lack
  sequence. Exactly 11,732 'Unclassified protein' cells become missing; Other and partial paths remain.
- Sequence remains a string: generic text/category handling limits representation. No learned sequence
  embedding, optional source UniRep representation or source molecular descriptors ship. Structures use
  typed canonical SMILES (CLEAN-24); salts/fragments remain published and stereo was absent in this source.
- The canonical structure is computed once per compound. Exact copies are removed; conflicting
  canonical-pair labels leave as ambiguous copies, without averaging. The Bemis-Murcko scaffold is still
  prepared for each structure, but no longer ships as a column: it was the group key of the scaffold folds
  this definition left on 2026-11-24 and was never a model input. The source connectivity, which identifies
  chemical aliases written as different structures, dates those aliases as one compound (split note below).
- The inherited whole-row hash ordering encoded labels: a training-only attack recovered 185/200 labels,
  independently 360/400. Disable that ordering; sort known structure/protein inputs then shuffle seed42.
  Full target perturbations leave the repaired order invariant. Source labels and fold membership stay intact.
- The windows span all proteins; proteins and close analogues may recur across windows, and a test
  compound is new to the catalogue's record, not necessarily a new chemical series. Assay IDs, outcome
  summaries/counts, quality/endpoint flags, document provenance and the split year never enter predictors.
- Split by the year a compound enters the catalogue (Lennart, 2026-11-30, review issue 2 B, reopening
  issue 1 C of 2026-11-24, Andrej). `entry_year` is the oldest document year over every row of a compound
  (the source `all_years`), taken per source connectivity, so every row of a compound carries one year and
  aliases share it; `label_year` is the newest document year behind each row's own mean. Both are no model
  input. The first document is not label availability (9,386 retained pairs have Year<2013 and
  contributing years>=2013), so a row trains only when its `label_year` lies before the window
  (`label_known_on`): at the 2022 / 2021 / 2020 cuts that leaves out 3,875 / 6,422 / 8,558 rows of earlier compounds
  whose means take in a document from the window or later. The last-document key of 2026-11-24 kept every
  training label final too, but moved an old compound measured again into the window with all its pairs:
  18.8% of the newest window's rows had all their measurements published before it (13.8% five or more
  years before), and 24.7% came from compounds first documented three or more years earlier, at a lower
  mean label (6.09 against 6.62 for the new compounds). 2,791 rows (1,667 compounds, 0.40%) have no dated
  document at all; they take the earliest year, 1976, so they always train, and a row without a dated
  document of a dated compound takes its compound's year. Outcome-filtered Papyrus++ is not used; broader
  source standardization is not certified independent of every label.
- The paper reports RMSE and Pearson without one primary score. Use fallback RMSE on the unchanged log scale.
- PROV-7: this protein-conditioned interaction task differs from fixed-target QSAR: 129,427 multi-protein
  compounds supply 365,480 rows. Measured ChEMBL overlap is 1,616 IDs/2,257 rows, including 864 same-thrombin
  pairs. Pooling or a small overlap fraction alone does not establish uniqueness. Parent/stereo equivalence
  and comprehensive sibling overlap remain unverified; no legacy QSAR task is changed.
- Split walk (the split decision tree, SPLIT-36, from the record's collection type Expanding Science Catalogue): [CAT.next-items] the source aims at compounds the catalogue does not hold yet: yes → [CAT.entry-date] a compound enters the catalogue with its first document, and a mean that takes in later documents (`Target: Revised Later`) is final at its last one; both years are rebuilt from the documents' years, and training keeps only final labels: yes → [CAT.arrival] what the catalogue takes in shifts with the entry year (measured 2026-11-30 on the first-document key: each forward window's mix of top-level protein classes is 0.09-0.10 from its training side's in total variation distance, against 0.005-0.008 for a random split of the same sizes, and 0.28-0.34 against 0.03-0.04 on the full classification): yes → [CAT.windows] the curator's three windows train on 83.2-94.8% of the rows: yes → leaf L-CAT.entry-date, Temporal · entry date, the split this definition ships (`split_leaf`; Andrej, 2026-11-24, issue 1 C; first-document key with the label filter, Lennart, 2026-11-30, issue 2 B).

## Splits

Expanding-window temporal splits: 3 test window(s), each from its start to the next start, the newest to the end of the data (starts: 2022, 2021, 2020), newest first; train is all earlier data. Each train side keeps only the rows whose label was known (by `label_year`) before its window starts. The test windows by `entry_year`, as listed: 2022 to 2023 (31,892 test, 656,250 train rows); 2021 (37,279 test, 616,424 train rows); 2020 (38,422 test, 575,866 train rows).

Windows on the year each compound enters the catalogue (`entry_year`, its first document year, no input),
leaf L-CAT.entry-date of the split tree, with no gap: a published measurement is known when its paper
appears. A test window holds the compounds first documented in it, with all their protein pairs, so each
test compound is new to the catalogue (Lennart, 2026-11-30, review issue 2 B). A training row also needs its
own label final before the window (`label_year`, the last document behind its mean, no input), so no
training label takes in a later document; an older compound's pairs measured again in or after the window
neither train nor test there. Keyed on the last document year instead (Andrej, 2026-11-24, issue 1 C), the
newest window held 18.8% of rows whose measurements were all published before it. The windows are the
curator's (Andrej, 2026-11-24): the newest joins 2022 and 2023, because the release's last year holds a fifth
of a usual one (ChEMBL 34 curates a paper some time after it appears), and the two before it are single
years. The declared horizon is the newest window's two years; the other two windows predict one year ahead.
A year is the finest step the source's dates give, and the use case names no refit cadence. Three windows
meet SPLIT-33's target of 3 for this size. Proteins recur, and a test compound may have a close chemical
analogue in training.

3 repeat(s) x 1 fold(s) with seed 4267; train 575,866 to 656,250 rows, test 31,892 to 38,422 rows. Prediction horizon: 2 years. The time column `entry_year` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 656250 | 31892 | 1976 | 2021 | 2022 | 2023 |
| 1 | 0 | 616424 | 37279 | 1976 | 2020 | 2021 | 2021 |
| 2 | 0 | 575866 | 38422 | 1976 | 2019 | 2020 | 2020 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows papyrus_bioactivity`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 2022 - 2023 (years) | 31892 | 0.948 | mean 6.622, median 6.57, p10 4.98, p90 8.321 | mean 6.573, median 6.534, p10 4.82, p90 8.4 | 0.236 | protein_organism (0.24), protein_classification (0.22), protein_id (0.17) | 0.0275 |
| 1 | 2021 - 2021 (years) | 37279 | 0.891 | mean 6.596, median 6.57, p10 4.87, p90 8.35 | mean 6.56, median 6.521, p10 4.83, p90 8.36 | 0.251 | protein_classification (0.25), protein_id (0.21), protein_organism (0.20) | 0.0488 |
| 2 | 2020 - 2020 (years) | 38422 | 0.832 | mean 6.615, median 6.57, p10 4.92, p90 8.39 | mean 6.552, median 6.5, p10 4.8, p90 8.365 | 0.338 | protein_classification (0.34), protein_id (0.24), protein_organism (0.18) | 0.0522 |

## Decisions

### 1. Source pair means and the measured cohort

Select complete source means with recognized measurement types; retain pooled targets without new averaging.

| state | rows |
|---|---|
| Full source | 59460216 |
| High-quality exact pairs | 1369350 |
| Recognized complete means | 692017 |
| After representation checks | 692017 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `splits_rows_unused`: 3,012 row(s) (0.4%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 1 feature(s) mostly one value whose other values become much rarer or more common in a test window: `protein_variant` (r0f0 0.33% of the train rows other than WT, 0.00% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| mean_pchembl | Float64 | 0 | 0 | 5835 | 5.0, 7.0, 6.0, 8.0, 6.7, 9.0, 8.7, 5.8, 5.7, 7.3 |
| protein_length | Int64 | 60 | 0.01 | 1298 | 360, 1068, 1210, 1102, 1159, 503, 400, 298, 1044, 488 |
| protein_classification | category | 11732 | 1.7 | 553 | Enzyme->Transferase, Enzyme->Hydrolase, Enzyme->Oxidoreductase, Enzyme->Lyase, … |
| protein_organism | category | 60 | 0.01 | 331 | Homo sapiens (Human), Rattus norvegicus (Rat), Mus musculus (Mouse), Human immu… |
| protein_id | category | 0 | 0 | 5057 | P42336_WT, P00533_WT, P48736_WT, Q16539_WT, Q12809_WT, O00329_WT, P24941_WT, O4… |
| protein_variant | category | 0 | 0 | 59 | WT, V559D, L858R, H396P, Q252H, E255K, M351T, D816V, Y253F, D835H |
| entry_year | int64 | 0 | 0 | 48 | 2014, 2015, 2013, 2016, 2020, 2018, 2021, 2017, 2011, 2019 |
| protein_sequence | string | 60 | 0.01 | 5014 | MPPRPSSGELWGIHLMPPRILVECLLPNGMIVTLECLREATLITIKHELFKEARKYPLHQLLQDESSYIFVSVTQEAER… |
| SMILES | string | 0 | 0 | 455964 | COc1cc2ncnc(Oc3cccc(NC(=O)Nc4cc(C(C)(C)C(F)(F)F)on4)c3)c2cc1OC, COC1C(N(C)C(=O)… |

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0.236 | -0.168 | 1.785 | 0.043 | log | 4.30975e+06 | 9.04077e+06 | exponential |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| protein_length | 691957 | 668.016 | 501.492 | 9 | 7096 |
| entry_year | 692017 | 2012.78 | 6.91443 | 1976 | 2023 |
| mean_pchembl | 692017 | 6.55506 | 1.33597 | 3.007 | 13.939 |

### Categorical features

<details>
<summary>Show the table (30 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| SMILES | 1 | COc1cc2ncnc(Oc3cccc(NC(=O)Nc4cc(C(C)(C)C(F)(F)F)on4)c3)c2cc1OC | 348 | 0.05 |
| SMILES | 2 | COC1C(N(C)C(=O)c2ccccc2)CC2OC1(C)n1c3ccccc3c3c4c(c5c6ccccc6n2c5c... | 306 | 0.04 |
| SMILES | 3 | CN1CCN(CC(=O)N(C)c2ccc(N=C(c3ccccc3)c3c(O)\[nH\]c4ccccc34)cc2)CC1 | 247 | 0.04 |
| SMILES | 4 | CNC1CC2OC(C)(C1OC)n1c3ccccc3c3c4c(c5c6ccccc6n2c5c31)C(=O)NC4 | 237 | 0.03 |
| SMILES | 5 | COC1C(N(C)C(=O)c2ccccc2)CC2OC1(C)n1c3ccccc3c3c4c(c5c6ccccc6n2c5c... | 231 | 0.03 |
| protein_classification | 1 | Enzyme->Transferase | 50917 | 7.36 |
| protein_classification | 2 | Enzyme->Hydrolase | 45197 | 6.53 |
| protein_classification | 3 | Enzyme->Oxidoreductase | 43502 | 6.29 |
| protein_classification | 4 | Enzyme->Lyase | 21393 | 3.09 |
| protein_classification | 5 | Membrane receptor->Family A G protein-coupled receptor->Small mo... | 18086 | 2.61 |
| protein_id | 1 | P42336_WT | 11202 | 1.62 |
| protein_id | 2 | P00533_WT | 9202 | 1.33 |
| protein_id | 3 | P48736_WT | 8395 | 1.21 |
| protein_id | 4 | Q16539_WT | 8049 | 1.16 |
| protein_id | 5 | Q12809_WT | 7265 | 1.05 |
| protein_organism | 1 | Homo sapiens (Human) | 555798 | 80.32 |
| protein_organism | 2 | Rattus norvegicus (Rat) | 37673 | 5.44 |
| protein_organism | 3 | Mus musculus (Mouse) | 19148 | 2.77 |
| protein_organism | 4 | Human immunodeficiency virus 1 | 11452 | 1.65 |
| protein_organism | 5 | Cavia porcellus (Guinea pig) | 9574 | 1.38 |
| protein_sequence | 1 | MPPRPSSGELWGIHLMPPRILVECLLPNGMIVTLECLREATLITIKHELFKEARKYPLHQLLQD... | 11202 | 1.62 |
| protein_sequence | 2 | MRPSGTAGAALLALLAALCPASRALEEKKVCQGTSNKLTQLGTFEDHFLSLQRMFNNCEVVLGN... | 9202 | 1.33 |
| protein_sequence | 3 | MELENYKQPVVLREDNCRRRRRMKPRSAAASLSSMELIPIEFVLPTSQRKCKSPETALLHVAGH... | 8395 | 1.21 |
| protein_sequence | 4 | MSQERPTFYRQELNKTIWEVPERYQNLSPVGSGAYGSVCAAFDTKTGLRVAVKKLSRPFQSIIH... | 8049 | 1.16 |
| protein_sequence | 5 | MPVRRGHVAPQNTFLDTIIRKFEGQSRKFIIANARVENCAVIYCNDGFCELCGYSRAEVMQRPC... | 7265 | 1.05 |
| protein_variant | 1 | WT | 689889 | 99.69 |
| protein_variant | 2 | V559D | 186 | 0.03 |
| protein_variant | 3 | L858R | 91 | 0.01 |
| protein_variant | 4 | H396P | 70 | 0.01 |
| protein_variant | 5 | Q252H | 67 | 0.01 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a1c4a3-5dd9-7593-8c3b-19181baab684 |
| checksum | v2:08eb2e46164bb6dbb4f13509ecae23b7f124da5557b178805cc24bb11ddaf47c |
| built_at | 2026-11-10T08:47:45+00:00 |
| path | papyrus_bioactivity/01a1c4a3-5dd9-7593-8c3b-19181baab684 |
| data_foundry_version | 0.0.5 |
| git_sha | f3f5797fde2b9cd7eeca788bb5bbf35e5f905499 |
| libraries | {'python': '3.12.3', 'pandas': '3.1.0', 'numpy': '2.5.4', 'pyarrow': '26.0.0', 'scikit-learn': '1.7.2', 'polars': '2.0.0'} |
| stale | yes: the definition now gives checksum `v2:be1b47ba8f91c1d836e563a9044c4739f9e42cef981ca66bdbd8f4598f7ff5b2` |
