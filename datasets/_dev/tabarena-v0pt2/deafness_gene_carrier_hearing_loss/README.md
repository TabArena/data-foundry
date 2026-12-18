---
report_format: data-foundry-report-v2
unique_name: deafness_gene_carrier_hearing_loss
container_format: 2
checksum: v2:0c2b005dc07cf5d6af645f387ca43aceaf100784bf60deb1f634c73650217755
build:
  uuid: 01a2727e-20b7-7f3e-9c46-2cd513e79516
  checksum: v2:0c2b005dc07cf5d6af645f387ca43aceaf100784bf60deb1f634c73650217755
  built_at: '2026-12-14T02:59:58+00:00'
  path: deafness_gene_carrier_hearing_loss/01a2727e-20b7-7f3e-9c46-2cd513e79516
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
  Discovery Set.xlsx: 20c1fc58e174cef411d29192d9b2b4e8643ae2a404d03f350fd8ee9a02d84e37
  Validation Set.xlsx: 74f1fb40e3c0d05094c8707e4d997818714580f79e483dfbb2863e68e52cc458
data:
  n_rows: 1725
  n_features: 123
  dtypes:
    category: 1
    float64: 1
    int64: 122
  n_test_dataset_rows: null
task:
  target: HearingLoss
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: iid
  stratify_on: HearingLoss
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
  reason: 'The folds are random over the people of both files, stratified on the label
    (curator''s decision, 2026-11-25,

    Andrej), not the source''s discovery-to-validation split. The two files hold three
    recruiting sources (the

    hospital''s records; in the validation file, unmarked, 466 people of the Disabled
    Persons'' Federation and 103 of a

    community screening), too few to hold sources out (the group basis). The source
    shift is real: scored on a

    held-out third of one file, untuned gradient boosting trained on the same number
    of people from the other file

    scores 0.050-0.063 ROC AUC lower than trained on the same file (on 27 of 30 repeats
    in each file), 0.051-0.072

    lower with whole 15-row blocks of the raw order held out (so not relatives entered
    together), and 0.016-0.034

    lower than trained on both files mixed, as random folds mix them; a model tells
    the file from the genotype only

    weakly (ROC AUC 0.59). 85% of the test people share their exact genotype with
    a training person; held out by

    genotype, untuned models fall to ROC AUC 0.38-0.47, below the textbook rule (0.66).'
  n_train:
    min: 1150
    max: 1150
  n_test:
    min: 575
    max: 575
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    dataset_duplicate_rows: The 1,343 repeat rows are distinct people with common
      hotspot genotypes (15 genotypes hold 1,076 people), not copies of one record,
      and every person stays a row (LEAK-18; Andrej, 2026-11-25 and 2026-11-26); folds
      grouped by the families recovered from the raw order or by its runs of identical
      genotypes move ROC AUC by at most 0.006 (accepted by Lennart, 2026-11-29).
    dataset_conflicting_duplicate_rows: 47 genotypes, held by 1,054 people, carry
      both labels. For p.V37I (208 people), MT-RNR1 variants (74) and single pathogenic
      alleles (219) this is reduced penetrance and context the data lacks (age, drug
      exposure, a second allele outside the sites), the task's own ambiguity; for
      the 553 people with only the polymorphisms the mix reflects who was recruited
      and which panel typed them (accepted by Lennart, 2026-11-29).
    dataset_pure_feature_value: Homozygous GJB2 c.235delC (182 people, both files,
      all patients) is the textbook biallelic truncating genotype with near-complete
      penetrance, the first line of the paper's expert reading (Table S3); germline,
      the task's natural core (accepted by Lennart, 2026-11-29).
decisions: []
---

# deafness_gene_carrier_hearing_loss

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `HearingLoss`, scored with `roc_auc` on IID splits. 1,725 rows and 123 features. Source: Other (2021).

Built as `01a2727e-20b7-7f3e-9c46-2cd513e79516` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Does a person who carries variants of the deafness genes GJB2, SLC26A4 or MT-RNR1 have hearing loss?

**Use case.** A genetic counsellor estimates from the GJB2, SLC26A4 and MT-RNR1 genotype whether a person whose hearing cannot be tested yet (a fetus at prenatal diagnosis) will have hereditary hearing loss, to counsel the family on the pregnancy and the recurrence risk, in place of the expert's reading, which grades genotypes into risk tiers.

**One row.** One person with at least one variant at 144 sites of the three genes (1,725): Chinese patients, their family members and community screenees of a Shanghai hospital, or of the Disabled Persons' Federation.

**Predicted.** Whether the person failed the hearing screening and was diagnosed with hereditary hearing loss (78%), or passed it as a carrier with normal hearing.

**Known at prediction time.** How many copies of each variant the person carries (none, one or two) at the sites seen in the data; one site of one person is missing. For people typed on the hotspot panel, an unknown and unmarked part of the validation file, a 0 at the 80 sites the panel does not read means not tested.

**What the test data stands for.** Random people from all three recruiting sources (the hospital's records; the Disabled Persons' Federation and a community screening, unmarked in one file), so the test data stands for new carriers like these; relatives and people with the same genotype can be on both sides.

**Our changes to the source.** We pool the source's discovery and validation files, drop a block of 53 carriers recorded without three common polymorphisms and the sites no person carries, and merge the names under which the files write two alleles; the file a person comes from is no feature.

> **Use case fit: approximate (a stand-in with a known gap).** A case-control sample: people with normal hearing entered only as relatives of a patient or through a screen, so genotypes the field reads as no risk (41%) are mostly patients here, above carriers of one pathogenic allele, and a model's ranking and probabilities (78.5% patients) do not carry over. A hotspot panel reads 43 of the 123 sites. The label is hearing at one screening, not the lifetime risk.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/deafness_gene_carrier_hearing_loss.md`](../../../../curation/records/deafness_gene_carrier_hearing_loss.md)
- The original source: <https://doi.org/10.17632/6mh8mpnbgv.1>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/deafness_gene_carrier_hearing_loss/`. To get them:

```text
We download the two files of the Mendeley Data record 6mh8mpnbgv, version 1.

mkdir -p local-data-warehouse/deafness_gene_carrier_hearing_loss && cd local-data-warehouse/deafness_gene_carrier_hearing_loss
curl -L -o "Discovery Set.xlsx" https://data.mendeley.com/public-files/datasets/6mh8mpnbgv/files/c34a6eac-83b9-41b6-8ab6-9e0b85dcec03/file_downloaded
curl -L -o "Validation Set.xlsx" https://data.mendeley.com/public-files/datasets/6mh8mpnbgv/files/4366da49-3e48-4b00-81bc-2684fbf3507c/file_downloaded
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `Discovery Set.xlsx` | Other publication | 486,128 |  | `20c1fc58e174cef4` |
| `Validation Set.xlsx` | Other publication | 230,879 |  | `74f1fb40e3c0d050` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/deafness_gene_carrier_hearing_loss   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/deafness_gene_carrier_hearing_loss   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.17632/6mh8mpnbgv.1 |
| year | 2021 |
| domain | medical & healthcare |
| license | CC BY 4.0 |
| data_tags | IID, ForcedIIDFromTemporal, ForcedIIDFromGrouped |
| reference | luo2021deafnessdata |
| rows x columns | 1,725 x 124 |
| task.target | HearingLoss |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | iid |
| task.stratify_on | HearingLoss |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Luo et al. 2021 evaluate their six models by ROC AUC (Methods: 'evaluated by ... the receiver operating characteristic curve (ROC) and area under the curve (AUC)'), but choose the SVM over the random forest on sensitivity at a similar AUC and report accuracy, sensitivity, precision and F1 with no threshold or cost fixed, so no one deliberate choice (MET-5); the fallback, ROC AUC, is the metric they evaluate by. |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime</summary>

- categorical (1): `HearingLoss`
- string (0): none
- datetime (0): none

</details>

Dropped as no features (declared in `non_features`): `source_file` (provenance).

<details>
<summary>BibTeX</summary>

```bibtex
@misc{luo2021deafnessdata,
  author       = {Luo, Xiao Mei},
  title        = {Data for: Machine learning-based genetic diagnosis models for hereditary hearing
                  loss by the {GJB2}, {SLC26A4} and {MT-RNR1} mutations},
  year         = {2021},
  howpublished = {Mendeley Data, V1},
  doi          = {10.17632/6mh8mpnbgv.1},
  note         = {Data of Luo et al. (2021), EBioMedicine 69:103322, doi 10.1016/j.ebiom.2021.103322}
}
```

</details>

## Sample rows

The first 5 of 1,725 rows of the final frame (random rows: the frame is shuffled); 12 of 124 columns, the target first. Cells are cut at 40 characters.

| HearingLoss | GJB2_p.F115C | GJB2_p.M195V | GJB2_p.W3X | GJB2_c.93delT | GJB2_p.W77X | GJB2_p.V167M | GJB2_p.F191L | GJB2_p.R75Q | GJB2_c.176del16bp | GJB2_p.R143W | GJB2_p.G4D |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| No | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| No | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Curation notes

We start with the two files of the Mendeley Data record (`Discovery Set.xlsx`, 1,209 people of the Shanghai Ninth People's Hospital; `Validation Set.xlsx`, 569 people of the Disabled Persons' Federation and a community screening), which are all the record holds; 1,725 people are shipped (the hospital's 53-carrier block is dropped, below). The paper's supplement is the codebook of the sites (Luo et al. 2021, Tables S1-S3: S1 the 144 Sanger-sequenced sites, S2 the NGS hotspot panel, S3 the expert reading).

- Each file has two header rows, the gene and the variant; we name each column `<gene>_<variant>` as the files write the variant. The files' `mtDNA` block is the 7 MT-RNR1 variants the paper names (Methods: "47 variants of GJB2, 90 variants of SLC26A4 and 7 variants of MT-RNR1"), so it is named MT-RNR1.
- A value is the number of variant alleles at the site, as the record states ("No mutations found were indicated by 0, heterozygous mutations by 1, and homozygous mutations by 2"); MT-RNR1 sites are 0 or 1. The counts stay numbers.
- The target is `Diagnoses` (1: failed the hearing screening and diagnosed with hereditary hearing loss, 918 + 436 people; 0: passed it, a carrier with normal hearing, 291 + 133 in the files, 238 + 133 shipped), shipped as `HearingLoss` Yes/No. It is the hearing phenotype of a variant carrier, not the mode of inheritance, and the hearing at one screening, not the lifetime outcome for p.V37I (reduced penetrance), SLC26A4 (progressive loss) or MT-RNR1 (aminoglycoside exposure); for anyone who can be tested, the hearing test gives it cheaply.
- The two files are pooled; the file a person comes from (the recruiting source) is read as `source_file` and dropped after cleaning, a provenance column that no task uses as a feature (curator's decision, 2026-11-25, Andrej).
- We drop the 16 sites that no person in either file carries (constant zero), and two sites whose column copies another: GJB2 p.G160S is carried only by the one patient who carries p.N206S, and MT-RNR1 c.1541T>C only by the two validation people who carry c.1519_1520insCA. Two alleles written under several names are merged (below). 123 sites remain; among the shipped people 92 of them are carried by fewer than 5 people, 17 only by validation people and 71 only by discovery people.
- Anomaly: one cell (`GJB2_c.235delC`, discovery file, sheet row 497, a hearing-loss patient whose only other variant is one SLC26A4 p.G222V allele) is a blank string; it is shipped as missing.
- Anomaly: the release holds 1,778 people where the paper counts 1,898 (1,354 patients, 544 carriers); the 1,354 patients are all here, 120 carriers of the discovery set are not (291 of the paper's 411; unexplained in the paper and the record). We ship 1,725 after dropping the 53-carrier block.
- Note: the 1,725 shipped people hold 335 distinct genotypes (275 in the 1,156 discovery people); 1,343 rows repeat the genotype and the label of an earlier row, and 47 genotypes, held by 1,054 people, occur with both labels (incomplete penetrance, or variants outside the 144 sites). The rows also include patients' immediate family members, with no family id. Every person stays a row (curator's decision, 2026-11-25, Andrej: they are different people, not one record entered twice); the genotype's share of patients is what a model learns. About 22 small family clusters (49 people) can be found from the raw order (neighbouring rows sharing a rare variant; 30 clusters of 67 people with a looser link); the label does not travel with them (trios of a biallelic patient and two carrier parents), and grouping the folds by them leaves ROC AUC unchanged (untuned gradient boosting 0.733 grouped against 0.734 on random 10 x 3 folds with the same seeds).
- Note (selection, record marker `Selection Bias`): patients and carriers were recruited separately (patients who failed the hearing screening; carriers who passed it, many of them relatives). 558 people carry only the GJB2 polymorphisms p.V27I, p.E114G or p.I203T, and 83% of them are patients, more than among the 1,167 people with any other variant (76%). The three are benign in DVD; in ClinVar p.I203T is benign and the other two are of uncertain significance; the paper calls them "widely regarded as benign" (Discussion), but this is contested (homozygous p.V27I/p.E114G has been linked to mild-to-moderate loss; 85 people here are homozygous for both, 83.5% of them patients, 63 of them with no other variant, 84.1%). Counting p.T123N too (40 carriers, ClinVar likely benign/benign), the benign-only group is 581 people, 83.1% patients against 76.1%, so the conclusion stands. Their hearing loss is not explained by an accepted pathogenic genotype, so for them the label says who was sequenced, not what the genotype does: patients entered whatever caused their loss, people with normal hearing only as relatives of a patient (partly obligate-carrier parents) or through a screen, so the genotypes the field reads as no risk (41% of the people; the rule-baseline note below) are mostly patients here, and a model trained here ranks them above carriers of a pathogenic allele; neither its ranking nor its probabilities (78.5% patients) carry over to the people a counsellor sees. The paper adds people from a community's NGS hotspot screening at the same hospital to offset the patients (Methods: "Due to the way the data were collected, most samples were HHL"); these 103 people are in the validation file (Table 1: 2020.5-2020.8, NGS hotspot), unmarked, and their class is unknown (below). The hospital's records and the Disabled Persons' Federation's people were Sanger sequenced at the 144 sites of Table S1; the NGS panel (Table S2) reads 44 of them, none of p.V27I, p.E114G, p.I203T or p.T123N (the paper's "96%" is the share of the panel's sites found in the Sanger list). Sites seen in one class only are no more than chance gives (71 patient-only sites against 67.5 expected from the class shares, 10 carrier-only against 13.3).
- Dropped (recording by class, record marker `Class-dependent Recording`; curator's decision, 2026-11-26, Andrej): the 53 carriers that open the discovery file, sheet rows 3-55 (the unbroken run of carriers before the file's first patient on sheet row 56; 36 carry one p.V37I allele, 9 one SLC26A4 c.919-2A>G allele, the column `SLC26A4_c.919_2A>G` as the files write it). None of them has p.V27I, p.E114G or p.I203T recorded, against 61% of the other 238 discovery carriers and 54% of the patients, so the block was likely typed with a panel that does not report the three polymorphisms: consistent with the paper's NGS hotspot panel (Table S2 holds all 9 of the block's sites and none of the polymorphisms) or with targeted testing of relatives, not confirmed by the source (the paper's community NGS screening is in the validation file, Table 1). Its genotype mix is a screen's, not the hospital carriers': one p.V37I allele and nothing else in 36 of the 53 against 20 of the other 238, one c.235delC allele and nothing else in 0 of 53 against 46 of 238. The recording differs by class (the block holds carriers only) and cannot be aligned with the other rows, and models recognise it: from the genotype alone, untuned gradient boosting tells the block from the other hospital carriers at ROC AUC 0.92 (out of fold, measured before the block was dropped). It pulled the most common single-allele genotype, one p.V37I allele and nothing else, from 77% patients (60 of the 78 people outside the block) to 53%, and trained with it, untuned gradient boosting scored the other hospital test people 0.011 lower (0.716 against 0.727, 30 splits; measured before the block was dropped). The cost: 18% of the hospital carriers (291 to 238), and the patient share rises from 76.2% to 78.5%. Outside the block the time probe still flags order drift along the raw files (runs of 72 patients in the discovery file and 110 in the validation file); no person is dated and the rows are shuffled. The community screenees are no second route to drop: at most 64 of the validation file's 133 carriers have a genotype the Table S2 panel can give, so part of the 103 were patients or the panel read more sites; validation carriers have a polymorphism recorded less often than hospital carriers (0.466 against 0.609, p 0.008), which points to about 30 carriers (8-51) typed without them, but they cannot be picked out (a model tells the files apart among carriers at ROC AUC 0.55-0.56, and the longest run of validation carriers without a polymorphism is 5 rows), so nothing is dropped; without the polymorphism columns untuned gradient boosting loses 0.019 ROC AUC on the validation file's test people and 0.006 on the hospital's (30 shipped splits).
- Note (rule baseline and the field's graded reading, TP-4): the textbook reading the paper's experts state (Methods and Table S3: homozygous or compound heterozygous GJB2 or SLC26A4, or any MT-RNR1 variant, is hearing loss; a heterozygote is a carrier; "any MT-RNR1 variant" is too broad for `MT-RNR1_c.1438G>A`, 2 people, the haplogroup polymorphism m.1438A>G), not fitted, scores ROC AUC 0.670 on the 30 shipped splits (10 x 3 folds) when the three benign polymorphisms are not counted, 0.618 when they are (the paper's own expert reading, Fig 2c). The field's graded reading, five risk tiers written from the field's sources before any score was seen (two pathogenic GJB2 alleles other than p.V37I, or two SLC26A4 alleles: 477 people, 99% patients; two GJB2 alleles involving p.V37I, a mild variant of reduced penetrance: 88, 78%; MT-RNR1 m.1555A>G or m.1494C>T: 104, 81%; one pathogenic allele: 475, 51%; only the polymorphisms p.V27I, p.E114G, p.I203T or p.T123N: 581, 83%), scores 0.605, below the textbook rule, as it ranks the benign-only people last. Fitted on each training side: logistic regression 0.529, untuned gradient boosting 0.737, a per-genotype lookup (each genotype's share of patients, a logistic model for a genotype not seen) 0.757, which leads boosting only at its default leaf size of 20 people (a random forest scores 0.758, a LightGBM with leaves of 5 people 0.756), a five-number table of the tiers' shares of patients 0.784, a six-number table with the single-p.V37I group apart 0.797, and a LightGBM on engineered genotype features (biallelic GJB2 with and without p.V37I, biallelic SLC26A4, any MT-RNR1, allele counts per gene) 0.809. On all people the lookup and the engineered model beat both rules on all 30 splits (untuned boosting beats the textbook rule on 29). The gain over the graded reading sits in two groups it reads as no risk, 41% of the people and mostly patients because of who was recruited: the benign-only people (581, 83% patients) and those whose only other variant is one p.V37I allele (130, 74%), against 34% among carriers of one c.235delC allele (123). By test group (graded reading; LightGBM tuned over 18 settings and random forest over 6, each by inner 3-fold cross-validation on every training side; the engineered LightGBM; in brackets the splits of 30 on which a method beats the reading): all people 0.605, 0.752 (30), 0.755 (30), 0.809 (30); outside the benign-only people (1,144) 0.820, 0.799 (5), 0.799 (7), 0.857 (30); also outside the single-p.V37I group (1,014) 0.865, 0.821 (0), 0.822 (0), 0.875 (22). Outside the no-risk groups the reading beats tuned trees on the allele counts, and only a model given features built like its tiers leads it (by 0.010). Kept (curator's decision, 2026-11-29, Lennart): the gain of the best methods over every published rule on the shipped task is real, and the selection behind it is judged on the data and named in the fit reason; the call rests on step 2 of the trivial-task rule, the curator's weighing of the gain, not on the spread of methods.
- Merged (variant names, CLEAN-12; curator's decision, 2026-11-29, Lennart, reversing Andrej's of 2026-11-26 to keep the released columns: the merge is cheap and safe, as in credit_g and regensburg_pediatric_appendicitis): the files write two alleles under several names, some in one file only and never two names for one person. GJB2 `c.507insAACG` (17 people), `c.507_508insAACG` (3, discovery only) and `c.512insAACG` (2, validation only) are c.508_511dup, shipped as `GJB2_c.512insAACG`; SLC26A4 `c.915insG` (4) and `c.915_916insG` (2) are c.916dupG, shipped as `SLC26A4_c.917insG`; each column takes the maximum allele count per person and the name of the paper's Table S3. On the splits before the merge it moves no score (untuned gradient boosting and the textbook rule identical on all 30, the lookup -0.0003); its new columns reorder the rows, so the shipped folds differ from those before it. Probable sets stay as released, as their identity cannot be checked: SLC26A4 `c.36insG` and `c.35_36insG` (one carrier has both), `c.1546insC` and `c.1548insC`, the two del7666 names (`g.-1064A6602del7666`, `c.-2071_307+3801del7666`), and GJB2-style names in the SLC26A4 block, such as `SLC26A4_c.508insAACG` and `SLC26A4_c.234_235delC` (GJB2 c.508_511dup and c.235delC; moving them would change the textbook rule's call for one person on a guess).
- Note: the one blank `GJB2_c.235delC` cell stays missing (CLEAN-10); imputing 0 would invent a value, and a missing indicator gains nothing (0.0000).
- Time basis: ForcedIIDFromTemporal (`Timeless` before): people were seen over years (the hospital's records October 2009 to April 2017, the Disabled Persons' Federation August 2011 to April 2017, the community screening May to August 2020) and no date is published per person, so the time is lost. The genotype is fixed at birth, but the label depends on age and drug exposure (p.V37I's reduced penetrance, SLC26A4's progressive loss, aminoglycosides for MT-RNR1), and the sequencing changed (the 2020 screening was typed on an NGS hotspot panel, unmarked in the validation file). A dated release would test people seen later and typed on later panels. Not taken as stationary (Lennart, 2026-11-29): the label's dependence on age and exposure and the change of panel are facts against.
- Group basis: ForcedIIDFromGrouped (Andrej, 2026-11-25): the source validates on a second recruiting source (the validation file: 466 people of the Disabled Persons' Federation, Sanger, 2011.8-2017.4, and 103 of a community screening, NGS hotspot, 2020.5-2020.8, with no column or row block that tells them apart), and the use case reaches carriers from other clinics and screening programmes, which whole sources held out would stand for; the release holds three sources, two of them unmarked in one file, too few for a grouped split (heart_disease's three hospitals fill three folds; two files, one of them mixing two sources, cannot), so the split is random over all. Overlap left: each test fold holds people of all sources, and relatives (no family id) and people with the same genotype sit on both sides, so the score is optimistic for a new source: random folds overstate it by about 0.02-0.03 ROC AUC for boosting and up to 0.02 for the lookup (a held-out third of each file, trained on the other file or on both mixed).

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `HearingLoss`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 1,725 rows (SPLIT-33).

The folds are random over the people of both files, stratified on the label (curator's decision, 2026-11-25,
Andrej), not the source's discovery-to-validation split. The two files hold three recruiting sources (the
hospital's records; in the validation file, unmarked, 466 people of the Disabled Persons' Federation and 103 of a
community screening), too few to hold sources out (the group basis). The source shift is real: scored on a
held-out third of one file, untuned gradient boosting trained on the same number of people from the other file
scores 0.050-0.063 ROC AUC lower than trained on the same file (on 27 of 30 repeats in each file), 0.051-0.072
lower with whole 15-row blocks of the raw order held out (so not relatives entered together), and 0.016-0.034
lower than trained on both files mixed, as random folds mix them; a model tells the file from the genotype only
weakly (ROC AUC 0.59). 85% of the test people share their exact genotype with a training person; held out by
genotype, untuned models fall to ROC AUC 0.38-0.47, below the textbook rule (0.66).

10 repeat(s) x 3 fold(s) with seed 4267; train 1,150 rows, test 575 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1150 | 575 |
| 0 | 1 | 1150 | 575 |
| 0 | 2 | 1150 | 575 |
| 1 | 0 | 1150 | 575 |
| 1 | 1 | 1150 | 575 |
| 1 | 2 | 1150 | 575 |
| 2 | 0 | 1150 | 575 |
| 2 | 1 | 1150 | 575 |
| 2 | 2 | 1150 | 575 |
| 3 | 0 | 1150 | 575 |
| 3 | 1 | 1150 | 575 |
| 3 | 2 | 1150 | 575 |
| 4 | 0 | 1150 | 575 |
| 4 | 1 | 1150 | 575 |
| 4 | 2 | 1150 | 575 |
| 5 | 0 | 1150 | 575 |
| 5 | 1 | 1150 | 575 |
| 5 | 2 | 1150 | 575 |
| 6 | 0 | 1150 | 575 |
| 6 | 1 | 1150 | 575 |
| 6 | 2 | 1150 | 575 |
| 7 | 0 | 1150 | 575 |
| 7 | 1 | 1150 | 575 |
| 7 | 2 | 1150 | 575 |
| 8 | 0 | 1150 | 575 |
| 8 | 1 | 1150 | 575 |
| 8 | 2 | 1150 | 575 |
| 9 | 0 | 1150 | 575 |
| 9 | 1 | 1150 | 575 |
| 9 | 2 | 1150 | 575 |

</details>

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `dataset_duplicate_rows`: The 1,343 repeat rows are distinct people with common hotspot genotypes (15 genotypes hold 1,076 people), not copies of one record, and every person stays a row (LEAK-18; Andrej, 2026-11-25 and 2026-11-26); folds grouped by the families recovered from the raw order or by its runs of identical genotypes move ROC AUC by at most 0.006 (accepted by Lennart, 2026-11-29).
- `dataset_conflicting_duplicate_rows`: 47 genotypes, held by 1,054 people, carry both labels. For p.V37I (208 people), MT-RNR1 variants (74) and single pathogenic alleles (219) this is reduced penetrance and context the data lacks (age, drug exposure, a second allele outside the sites), the task's own ambiguity; for the 553 people with only the polymorphisms the mix reflects who was recruited and which panel typed them (accepted by Lennart, 2026-11-29).
- `dataset_pure_feature_value`: Homozygous GJB2 c.235delC (182 people, both files, all patients) is the textbook biallelic truncating genotype with near-complete penetrance, the first line of the paper's expert reading (Table S3); germline, the task's natural core (accepted by Lennart, 2026-11-29).

## Data checks

### Feature summary

<details>
<summary>Show the table (124 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| HearingLoss | category | 0 | 0 | 2 | Yes, No |
| GJB2_c.235delC | float64 | 1 | 0.06 | 3 | 0.0, 1.0, 2.0 |
| GJB2_p.F115C | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.M195V | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.W3X | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.93delT | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.W77X | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.V167M | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.F191L | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.R75Q | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.176del16bp | int64 | 0 | 0 | 3 | 0, 1, 2 |
| GJB2_p.R143W | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.G4D | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.512insAACG | int64 | 0 | 0 | 3 | 0, 1, 2 |
| GJB2_c.299_300delAT | int64 | 0 | 0 | 3 | 0, 1, 2 |
| GJB2_p.T86R | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.T123N | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.I203T | int64 | 0 | 0 | 3 | 0, 1, 2 |
| GJB2_p.E114G | int64 | 0 | 0 | 3 | 0, 1, 2 |
| GJB2_p.V27I | int64 | 0 | 0 | 3 | 0, 1, 2 |
| GJB2_p.C218Y | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.V63L | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.N206S | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.I30V | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.443delC | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.I196V | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.T55N | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.G200R | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.W133S | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.F167L | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.R75W | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.605ins46 | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.E47X | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.35insG | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_c.35delG | int64 | 0 | 0 | 2 | 0, 1 |
| GJB2_p.V37I | int64 | 0 | 0 | 3 | 0, 1, 2 |
| MT-RNR1_C1494T | int64 | 0 | 0 | 2 | 0, 1 |
| MT-RNR1_A1555G | int64 | 0 | 0 | 2 | 0, 1 |
| MT-RNR1_c.1452T>C | int64 | 0 | 0 | 2 | 0, 1 |
| MT-RNR1_c.1598G>A | int64 | 0 | 0 | 2 | 0, 1 |
| MT-RNR1_c.1519_1520insCA | int64 | 0 | 0 | 2 | 0, 1 |
| MT-RNR1_c.1438G>A | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_c.1149+6G>T | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.A574T | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.D661E | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.L597S | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.L676Q | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.R776H | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.S49R | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.S532I | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.T94I | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.M147V | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.A429E | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.T410M | int64 | 0 | 0 | 3 | 0, 1, 2 |
| SLC26A4_p.S610X | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.R409H | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.Q413R | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_c.1686insA | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.L703V | int64 | 0 | 0 | 2 | 0, 1 |
| SLC26A4_p.N392Y | int64 | 0 | 0 | 2 | 0, 1 |

(64 more rows not shown)

</details>

### Target distribution

| HearingLoss | count | pct |
|---|---|---|
| Yes | 1354 | 78.49 |
| No | 371 | 21.51 |

### Numeric features

<details>
<summary>Show the table (123 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| GJB2_p.F115C | 1725 | 0.00231884 | 0.0481124 | 0 | 1 |
| GJB2_p.M195V | 1725 | 0.00347826 | 0.0588912 | 0 | 1 |
| GJB2_p.W3X | 1725 | 0.00463768 | 0.0679621 | 0 | 1 |
| GJB2_c.93delT | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| GJB2_p.W77X | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.V167M | 1725 | 0.00463768 | 0.0679621 | 0 | 1 |
| GJB2_p.F191L | 1725 | 0.00521739 | 0.0720637 | 0 | 1 |
| GJB2_p.R75Q | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_c.176del16bp | 1725 | 0.0428986 | 0.211098 | 0 | 2 |
| GJB2_p.R143W | 1725 | 0.00347826 | 0.0588912 | 0 | 1 |
| GJB2_p.G4D | 1725 | 0.00231884 | 0.0481124 | 0 | 1 |
| GJB2_c.512insAACG | 1725 | 0.0133333 | 0.11968 | 0 | 2 |
| GJB2_c.299_300delAT | 1725 | 0.0626087 | 0.247069 | 0 | 2 |
| GJB2_p.T86R | 1725 | 0.00753623 | 0.0865088 | 0 | 1 |
| GJB2_p.T123N | 1725 | 0.0231884 | 0.150545 | 0 | 1 |
| GJB2_c.235delC | 1724 | 0.383411 | 0.669181 | 0 | 2 |
| GJB2_p.I203T | 1725 | 0.0753623 | 0.268409 | 0 | 2 |
| GJB2_p.E114G | 1725 | 0.424348 | 0.587662 | 0 | 2 |
| GJB2_p.V27I | 1725 | 0.578551 | 0.66247 | 0 | 2 |
| GJB2_p.C218Y | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.V63L | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.N206S | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| GJB2_p.I30V | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| GJB2_c.443delC | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.I196V | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.T55N | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.G200R | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.W133S | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| GJB2_p.F167L | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| GJB2_p.R75W | 1725 | 0.00173913 | 0.0416787 | 0 | 1 |
| GJB2_c.605ins46 | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.E47X | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| GJB2_c.35insG | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_c.35delG | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| GJB2_p.V37I | 1725 | 0.181449 | 0.455825 | 0 | 2 |
| MT-RNR1_C1494T | 1725 | 0.0057971 | 0.0759397 | 0 | 1 |
| MT-RNR1_A1555G | 1725 | 0.0573913 | 0.232656 | 0 | 1 |
| MT-RNR1_c.1452T>C | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| MT-RNR1_c.1598G>A | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| MT-RNR1_c.1519_1520insCA | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| MT-RNR1_c.1438G>A | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| SLC26A4_c.1149+6G>T | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| SLC26A4_p.A574T | 1725 | 0.00173913 | 0.0416787 | 0 | 1 |
| SLC26A4_p.D661E | 1725 | 0.00463768 | 0.0679621 | 0 | 1 |
| SLC26A4_p.L597S | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| SLC26A4_p.L676Q | 1725 | 0.00289855 | 0.0537757 | 0 | 1 |
| SLC26A4_p.R776H | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| SLC26A4_p.S49R | 1725 | 0.00405797 | 0.0635913 | 0 | 1 |
| SLC26A4_p.S532I | 1725 | 0.00463768 | 0.0679621 | 0 | 1 |
| SLC26A4_p.T94I | 1725 | 0.00231884 | 0.0481124 | 0 | 1 |
| SLC26A4_p.M147V | 1725 | 0.00347826 | 0.0588912 | 0 | 1 |
| SLC26A4_p.A429E | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| SLC26A4_p.T410M | 1725 | 0.00753623 | 0.0929724 | 0 | 2 |
| SLC26A4_p.S610X | 1725 | 0.00231884 | 0.0481124 | 0 | 1 |
| SLC26A4_p.R409H | 1725 | 0.00695652 | 0.0831393 | 0 | 1 |
| SLC26A4_p.Q413R | 1725 | 0.00057971 | 0.0240772 | 0 | 1 |
| SLC26A4_c.1686insA | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| SLC26A4_p.L703V | 1725 | 0.00115942 | 0.0340404 | 0 | 1 |
| SLC26A4_p.N392Y | 1725 | 0.0057971 | 0.0759397 | 0 | 1 |
| SLC26A4_c.917insG | 1725 | 0.00405797 | 0.0721383 | 0 | 2 |

(63 more rows not shown)

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| HearingLoss | 1 | Yes | 1354 | 78.49 |
| HearingLoss | 2 | No | 371 | 21.51 |

## Build

| field | value |
|---|---|
| uuid | 01a2727e-20b7-7f3e-9c46-2cd513e79516 |
| checksum | v2:0c2b005dc07cf5d6af645f387ca43aceaf100784bf60deb1f634c73650217755 |
| built_at | 2026-12-14T02:59:58+00:00 |
| path | deafness_gene_carrier_hearing_loss/01a2727e-20b7-7f3e-9c46-2cd513e79516 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
