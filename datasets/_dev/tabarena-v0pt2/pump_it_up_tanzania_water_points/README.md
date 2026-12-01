---
report_format: data-foundry-report-v2
unique_name: pump_it_up_tanzania_water_points
container_format: 2
checksum: v2:5573e0a550a1b4950c1fcaba1207e12bf6986deef8198fa70f458065ff603277
build: null
build_stale: false
raw_files:
  drivendataorg_pump-it-up/training_values.csv: d8ebe40f49fe749a851c8ea28601115cd92442f7b20025fbc33881595ae75f5d
  drivendataorg_pump-it-up/training_labels.csv: ae9b4f893e8e89df3a2187d38cade75c61dfb1d1e156ecd7615fee14fdbe0a24
  drivendataorg_pump-it-up/test_values.csv: a222110d5606910953607efa5112eafb1d6c30a483c4cbcd0b92c8306125c9b5
  waterdash/ckan-waterpoints.json: 651a24d217c1616562628f5f30afd84c9474441ef6be7b66d71ed8cdcbb5e940
data:
  n_rows: 68117
  n_features: 29
  dtypes:
    category: 23
    float64: 6
    int64: 1
    string: 1
  n_test_dataset_rows: null
task:
  target: status_group
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: context
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: status_group
  time_on: null
  group_on: lga
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 125
    test_groups_per_fold:
      min: 40
      max: 44
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf L-FILL.whole: a model estimates the status of a district not checked,
    from the rest of the same national mapping. The competition''s own test set was
    a random sample of the same mapping (L-FILL.random); a split on the recording
    date would mostly hold out whole regions mapped later (each region was mapped
    in one or two campaigns), a test of a later campaign more than of time.'
  n_train:
    min: 41521
    max: 51433
  n_test:
    min: 16684
    max: 26596
bundle_checks:
  ok: true
  errors: []
  warnings:
  - meta_license_unknown
  infos:
  - dataset_conflicting_duplicate_rows
  accepted: {}
decisions:
- The quantity of water read at the visit is dropped
- The water quality read at the visit is dropped
- The outlet type is dropped
- Zeros of altitude, construction year, population and static head are missing values
---

# pump_it_up_tanzania_water_points

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `status_group`, scored with `log_loss` on grouped splits by `lga`. 68,117 rows and 29 features. Source: Other (2015).

Not built yet. The current definition gives checksum `v2:5573e0a550a1b4950c1fcaba1207e12bf6986deef8198fa70f458065ff603277`.

## In brief

**Question.** Is a rural water point in Tanzania working, working but in need of repair, or not working, for a point in a district whose status has not been checked?

**Use case.** A district or Ministry of Water engineer plans a repair round from the water-point register before field teams have checked a district's points, and sends crews first to the points likely broken or in need of repair (the competition's maintenance use).

**One row.** One water point as recorded by the national water-point mapping (GeoData Consultants for the Ministry of Water, region by region, 2011-2013; 37 rows dated 2002-2004): the competition's labelled set with exact copies dropped, and those of its unlabelled test points that match the Ministry's July 2015 register one to one, labelled from the register (13% of rows).

**Predicted.** The point's status at the mapping visit: functional, functional needs repair, or non functional (the source's three classes; for the added test points, the status the register records).

**Known at prediction time.** The register's description of the point: where it is, its altitude, who funded and built it and when, the pump and source type, who manages it and how users pay, and the population served. Not what the visit itself read: the quantity and quality of water, the outlet type, or the date of the visit.

**What the test data stands for.** Whole local government areas (districts, 125) are held out, so the test points stand for a district whose status was not checked, mapped in the same campaign as its neighbours.

**Our changes to the source.** We drop what the visit read (water quantity and quality, the outlet type, the visit date), hold out whole districts instead of random points, set recorded zeros and placeholders to missing, drop exact copies and copied columns, and add 8,778 of the competition's unlabelled test points labelled from the Ministry's July 2015 register.

> **Use case fit: approximate (a stand-in with a known gap).** Features and status come from one visit, so the mapping's description of a point stands in for a register read before it; the pump type's 'other' level may in part record a pump found removed. A district not yet checked is our framing; the competition scored random points. On 13% of rows the status is the register's, which agrees with the competition's on 99.86% of matched labelled points.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/pump_it_up_tanzania_water_points.md`](../../../../curation/records/pump_it_up_tanzania_water_points.md)
- The original source: <https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/>
- A copy (DrivenData's own GitHub repository of winning solutions, folder data/): <https://github.com/drivendataorg/pump-it-up/tree/70c2e78aeecc2bf34983f687aa1163022b6f0c3c/data>
- A part of the data (the Ministry of Water's register of July 2015, the label of the added test points): <https://github.com/WorldBank-Transport/waterdash/blob/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/pump_it_up_tanzania_water_points/`. To get them:

```text
DrivenData's competition files need a logged-in account and its rules forbid redistribution. We download the
byte-identical copies in DrivenData's own GitHub repository of winning solutions (drivendataorg/pump-it-up,
folder data/, commit 70c2e78aeecc2bf34983f687aa1163022b6f0c3c; the folder was last changed on 2017-01-15). Downloaded on 2026-11-29:

mkdir -p local-data-warehouse/pump_it_up_tanzania_water_points/drivendataorg_pump-it-up
cd local-data-warehouse/pump_it_up_tanzania_water_points/drivendataorg_pump-it-up
for f in training_values.csv training_labels.csv test_values.csv; do curl --fail -sSL -o $f https://raw.githubusercontent.com/drivendataorg/pump-it-up/70c2e78aeecc2bf34983f687aa1163022b6f0c3c/data/$f; done

md5: training_values.csv 7f81583401fcd17fd588208179f22441, training_labels.csv 743edfcd5364347eae58377a8788d54d,
test_values.csv 76b3f3b6ae95a0fc283c8f7afab09017.
The same md5 sums hold for the Wayback Machine's captures (2020-12-31) of DrivenData's original public S3
files, s3.amazonaws.com/drivendata/data/7/public/4910797b-ee55-40a7-8668-10efd5c1b960.csv (training set
values) and .../0bf8bc6e-30d0-4c50-956a-603fc693d966.csv (training set labels), the public URLs that the
competitors' code in the same repository (aratik/WaterPumpsGBM.R) reads; no capture of the competition's data
page was found to show the link itself.

The labels of the added test points come from the Ministry of Water's register "Water Points Location in Rural
Water Supply - July 2015" (Tanzania Government Open Data Portal; the portal no longer serves the file). Its
CKAN datastore dump (data.takwimu.org resource a94b3653-55f4-4455-9bed-42b92d5c4370, 86,945 records) is
committed to the World Bank's water dashboard repository; we read it at the pinned commit
(64c18a1e4331f7fcd94faec1cce470ade464dfd2, 2015-12-11; 42,976,132 bytes, md5 c7328e7b591dee539e57a61809de1048):

mkdir -p local-data-warehouse/pump_it_up_tanzania_water_points/waterdash
curl --fail -sSL -o local-data-warehouse/pump_it_up_tanzania_water_points/waterdash/ckan-waterpoints.json https://raw.githubusercontent.com/WorldBank-Transport/waterdash/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `drivendataorg_pump-it-up/training_values.csv` | DrivenData's own GitHub repository of winning solutions, folder data/ | 20,069,199 |  | `d8ebe40f49fe749a` |
| `drivendataorg_pump-it-up/training_labels.csv` | DrivenData's own GitHub repository of winning solutions, folder data/ | 1,148,327 |  | `ae9b4f893e8e89df` |
| `drivendataorg_pump-it-up/test_values.csv` | DrivenData's own GitHub repository of winning solutions, folder data/ | 5,016,337 |  | `a222110d56069109` |
| `waterdash/ckan-waterpoints.json` | the Ministry of Water's register of July 2015, the label of the added test points | 42,976,132 |  | `651a24d217c16165` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/pump_it_up_tanzania_water_points   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/pump_it_up_tanzania_water_points   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/ |
| year | 2015 |
| domain | industry & manufacturing |
| license | DrivenData competition rules: the data may be used solely for the purpose and duration of the competition and may not be redistributed; no open licence. |
| data_tags | Non-IID, Grouped, Spatial, RetrospectiveFillIn |
| reference | drivendata2015pumpitup |
| copy: DrivenData's own GitHub repository of winning solutions, folder data/ | GitHub (2017): https://github.com/drivendataorg/pump-it-up/tree/70c2e78aeecc2bf34983f687aa1163022b6f0c3c/data; license: None |
| part: the Ministry of Water's register of July 2015, the label of the added test points | GitHub (2015): https://github.com/WorldBank-Transport/waterdash/blob/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json; license: Tanzania Government Open Data Portal: none on the dataset page; the portal's Terms and Conditions grant royalty-free use, modification and redistribution with attribution of the source and the download date. The waterdash repository has no licence file of its own. |
| rows x columns | 68,117 x 31 |
| task.target | status_group |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | status_group |
| task.group_on | lga |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | The competition scored the classification rate (accuracy; DrivenData's leaderboard, archived at https://web.archive.org/web/20191207212710/https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/leaderboard/), overruled on the curator's call of 2026-12-01 for an open-ended practice competition (MET-4, MET-8): the use case ranks points for repair crews by how likely they are broken, so the probabilities of all three classes are scored. On the 9 shipped district splits (68,117 points, regularised LightGBM, 2026-12-01) accuracy is reached by almost never predicting 'functional needs repair' (43 of 204,351 test predictions, recall 0.002), though the model ranks that class above chance (ROC AUC 0.61 against the rest): accuracy 0.658 against 0.543 for the majority class, log loss 0.845 against 0.890 for the class priors. |

<details>
<summary>Feature types: 23 categorical, 1 string, 0 datetime</summary>

- categorical (23): `funder`, `installer`, `basin`, `subvillage`, `region`, `region_code`, `district_code`, `lga`, `ward`, `public_meeting`, `scheme_management`, `scheme_name`, `permit`, `extraction_type`, `extraction_type_group`, `extraction_type_class`, `management`, `management_group`, `payment`, `source`, `source_type`, `source_class`, `status_group`
- string (1): `wpt_name`
- datetime (0): none

</details>

Dropped as no features (declared in `non_features`): `date_recorded` (other).

<details>
<summary>BibTeX</summary>

```bibtex
@misc{drivendata2015pumpitup,
  author = {{DrivenData} and {Taarifa} and {Tanzania Ministry of Water}},
  title = {Pump it Up: Data Mining the Water Table},
  year = {2015},
  howpublished = {\url{https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/}},
  note = {DrivenData practice competition 7; data from the Taarifa waterpoints dashboard and the Tanzania Ministry of Water}
}
```

</details>

## Sample rows

The first 5 of 68,117 rows of the final frame (random rows: the frame is shuffled); 12 of 31 columns, the target first. Cells are cut at 40 characters.

| status_group | amount_tsh | funder | gps_height | installer | longitude | latitude | wpt_name | num_private | basin | subvillage | region |
|---|---|---|---|---|---|---|---|---|---|---|---|
| functional | nan | Dwe | 1749 | DWE | 31.5267 | -8.24488 | Kwa Dewji Mbukila | 0 | Lake Tanganyika | Singiwe A | Rukwa |
| non functional | nan | Government Of Tanzania | 1652 | DWE | 36.6049 | -3.26312 | Shuleni | 0 | Pangani | Shuleni | Arusha |
| non functional | nan | Tredep | 379 | Local technician | 38.3185 | -4.99377 | Muembeni | 0 | Pangani | Misufini | Tanga |
| non functional | nan | Hesawa | nan | DWE | 31.6536 | -1.25682 | none | 0 | Lake Victoria | Mbale | Kagera |
| functional | nan | Government Of Tanzania | 962 | DWE | 29.8731 | -4.81213 | Kwa Bigwira | 0 | Lake Tanganyika | Murungu | Kigoma |

## Curation notes

We start with training_values.csv and training_labels.csv of the competition (the labelled training set), from DrivenData's own GitHub repository drivendataorg/pump-it-up, joined on id, and add the points of its unlabelled test_values.csv that the Ministry's July 2015 register labels (below).

- Prediction point: a planner reads the register for a district whose points have not been checked, before a repair round. The register's description of a point (location, altitude, funder, installer, construction year, pump and source type, management, payment, population, scheme, permit) stands for what is known then; in this data it was recorded at the same mapping visit as the status (USE-3), so the fit is approximate. A district not yet checked is our framing; the competition scored a random sample of the same mapping.
- Provenance: DrivenData's rules give the data for competition use only ("solely for the purpose and duration of the Competition") and forbid participants to "transmit, duplicate, publish, redistribute or otherwise provide or make available the Data"; no licence is stated. The curator (Andrej, 2026-11-29) chose to build from a public re-upload; whether the benchmark may ship it is his open question. The copy read is DrivenData's own repository (commit 70c2e78a); both files are byte-identical (md5) to the Wayback Machine's 2020-12-31 captures of DrivenData's original public S3 files, two independent copies (download_description). The shape of the labelled set matches the competition's: 59,400 rows, id plus 39 features, labels 54.3% functional, 7.3% functional needs repair, 38.4% non functional.
- Added test points (the curator's call, 2026-12-01: "If log loss improves this is clearly the same data for the same task from the same source. The competition likely also took it from the source we are now using."): the competition's test_values.csv (14,850 points of the same mapping, all 39 features, no label; the competition scored them privately) is matched to the Ministry of Water's register of July 2015 (86,945 records, read from the portal's datastore dump at the pinned waterdash commit). A test point with coordinates (14,393) matches when its name, upper-cased and stripped, and its 0.01-degree cell occur once among the test points and once in the register; 8,778 points match one to one and take the register's `STATUS_GROUP`, lower-cased: 54.3% functional, 7.0% functional needs repair, 38.7% non functional (the labelled set: 54.3%, 7.3%, 38.4%). On the labelled set the same match agrees with the competition's label on 99.86% of points (34,716). In the raw frame they follow the labelled rows; they get the same cleaning, and none is an exact copy of another row; 6 are dated 2004, the rest 2011-2013; they fall in 120 of the 125 districts. The register is retired as a dataset of its own (a duplicate release of this mapping, with about ten columns); here it supplies only these labels, under the portal's terms (use and redistribution with attribution). In the register, 176 of the 8,778 are recorded as under construction and 105 share name and cell with a labelled point (another competition id); both kept as matched. Measured on the shipped district folds (untuned LightGBM, 400 trees, 3 folds x 3 repeats, `wpt_name` left out, scored on the competition's labelled rows): log loss 0.960 with the labelled rows alone, 0.943 with the added points (better on 9 of 9 folds; both above the class priors' 0.891, as an untuned 400-tree model overfits); accuracy 0.652 with and without (higher on 6 of 9 folds).
- Files left out: SubmissionFormat.csv (no data), and the 6,072 test points without a one-to-one match (457 without coordinates).
- Dropped `quantity` and its exact copy `quantity_group` (LEAK-1, USE-3): the quantity of water read at the visit that records the status. `dry` (7,166 points, 10.5%) is 97.0% non functional: a point that gives no water is not operational, which is what the label says ("non functional - the waterpoint is not operational"). A planner choosing which points to visit does not know it.
- Dropped `water_quality` and its grouping `quality_group` (LEAK-10): also read at the visit. Their `unknown` level (2,115 points, most likely no water to sample) is 84.3% non functional, against 19-49% for every level that was read; on the same register, the Ministry's July 2015 release, unknown quality is 68-96% not functional within every source type.
- Dropped `waterpoint_type` and its grouping `waterpoint_type_group` (LEAK-10, LEAK-38): their `other` level (7,325 points) is 81.9% non functional and records hardware found removed or broken at the visit. Matched to the Ministry's July 2015 register by name and position (38,301 labelled points with the same status), its `HARDWARE_PROBLEM` field reads: where pump and outlet are both `other` (3,111 points), 34.2% stolen pumps, 30.0% broken, 17.0% no problem and 88.0% non functional, against 0.9%, 8.9%, 64.6% and 33.5% where neither is; 3,043 of the 3,111 are `OTHER` in the register's own outlet field, which that release drops for the same reason.
- Potential leak, kept on purpose: `extraction_type`, `extraction_type_group` and `extraction_type_class` share one `other` level (7,405 points, 80.8% non functional; 5,451 of them also `other` outlets). On the matched labelled points, extraction `other` with a named outlet (1,120 points) has 5.4% stolen pumps, 23.4% broken and 42.1% no problem (0.9%, 8.9% and 64.6% where neither is `other`): a graded difference, not a record of removed hardware. After the drops above, no group of at least 300 points of a depth-6 tree is above 85.6% non functional. The three columns carry 0.049 log loss (regularised LightGBM, 9 district splits, 2026-12-01: 0.845 against 0.895 without them; accuracy 0.658 against 0.611): 0.027 on the points with a named pump type, 0.234 on the `other` points, each about half of the total. Matched to the register (same status), 73.3% of the 1,776 points with a pump or engine stolen are `other`, against 4.2% of the 25,753 with no hardware problem; the stolen points are 2.6% of the test points and carry 15% of the gain (about 0.008, or 0.012 scaled to the unmatched points), while the points with no hardware problem still gain 0.047 (8 of 9 splits; `other` there 38.8% non functional against 9.9% for named pumps). Kept on the curator's call (Andrej, 2026-12-01, review issue 3 a): mostly the pump type a planner holds, with a bounded share that records the visit's finding. Revisit if a codebook says `other` is written at the visit.
- `date_recorded` is the date of the mapping visit that records the status, which a planner does not hold for a visit not yet made: it stays in the frame as a non-feature (time-column actor test) and is no model input; as a feature it added 0.002 accuracy (labelled set).
- Dropped `id` (a random competition key: correlation with the recording date 0.004), `recorded_by` (one value, GeoData Consultants Ltd) and `payment_type` (`payment` with its seven levels renamed one to one).
- Missing values: `longitude` 0 with `latitude` -2e-08 (1,812 points in Mwanza and Shinyanga) is the blank GPS reading, set to missing. `gps_height`, `construction_year` and `population` are 0 for every point of Dodoma, Kagera, Mbeya and Tabora and for 88% and 97% of Mwanza's and Shinyanga's: the mapping did not record them there, so 0 is set to missing in all three (23,549, 23,805 and 24,488 points). A few true zeros may go with them: altitudes near sea level on the coast (under 1% of Dar es Salaam's and Pwani's points read 0) and points with no users (22% of Iringa's points read 0 people). `amount_tsh` (total static head, "amount water available to waterpoint") is 0 for 70% of points, 100% in the same four regions and 98.6% and 99.7% in Mwanza and Shinyanga, so its 0 is set to missing too; where it is recorded, some zeros may mean no water found (outside the four regions, 0 is 46.7% non functional, against 22.2% above 0). `population` of exactly 1 (8,070 points, 53.5% non functional against 34.6% above 1) is no count of people around a public point and is set to missing, as the Ministry's July 2015 release does. `funder` and `installer` read `0` on the same 917 points, and `-`, `Unknown` or `Not known` in other spellings on a few more: set to missing.
- Kept as published: the coarser groupings `extraction_type_group`, `extraction_type_class`, `management_group`, `source_type` and `source_class` (each a function of a finer column that merges levels, no exact copy), `region_code` and `district_code` (codes that do not map one to one to region names: Shinyanga carries codes 11, 14 and 17), `num_private` (not documented, 98.7% zeros), and the free-text spellings of `funder` (2,033 values) and `installer` (2,294, e.g. `DWE`, `Government`, `Commu`).
- Anomaly: 37 points are dated 2002 or 2004 although the mapping ran from 2011 to 2013, and 11 points were built after their recording year; most likely typed dates, kept as published.
- Duplicates: we drop the 61 rows that repeat another row in every kept column and the label, the visit date aside (LEAK-19): 72 rows of the labelled set were exact copies on all 39 raw features, and more became copies once the visit's readings were dropped. Three pairs that differ only in the label stay (`dataset_conflicting_duplicate_rows`), one of them already in the raw features, two created by the drops. 59,339 labelled points remain, and with the 8,778 added test points (none a copy) 68,117. The district is one of the columns, so copies would fall on one side of the grouped split anyway.
- Dtypes: categorical for the administrative units, organisations, scheme names, pump, source, management and payment types and the two yes/no flags (`public_meeting`, `permit`, with missing); `wpt_name` (43,174 names such as Shuleni "at the school", Zahanati "dispensary") as text.
- Metric: log loss over the three classes, in place of the competition's classification rate (accuracy), on the curator's call (Andrej, 2026-12-01, review issue 5 B; MET-4 for a practice competition, MET-8). The use case sends crews first to the points most likely broken, a ranking by probability, while accuracy ignores "functional needs repair": on the 9 shipped district splits a regularised LightGBM predicts it for 43 of 204,351 test points (recall 0.002) although it ranks the class at ROC AUC 0.61. Log loss 0.845 against 0.890 for the class priors; accuracy 0.658 against 0.543 for the majority class.
- Time basis: RetrospectiveFillIn: one national water-point mapping, carried out region by region from 2011 to 2013 (mostly one or two campaigns per region; Shinyanga and Mwanza span three years); the use case fills in the status of points in districts whose status was not checked in that period. A later status of the same points, and a region mapped in a later campaign, stay untested.

## Splits

Repeated 3-fold cross-validation keeping each group of `lga` whole (shuffled group k-fold, a new draw per repeat), stratified on `status_group`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 68,117 rows (SPLIT-33).

Leaf L-FILL.whole: a model estimates the status of a district not checked, from the rest of the same national mapping. The competition's own test set was a random sample of the same mapping (L-FILL.random); a split on the recording date would mostly hold out whole regions mapped later (each region was mapped in one or two campaigns), a test of a later campaign more than of time.

3 repeat(s) x 3 fold(s) with seed 4267; train 41,521 to 51,433 rows, test 16,684 to 26,596 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 47630 | 20487 |
| 0 | 1 | 43334 | 24783 |
| 0 | 2 | 45270 | 22847 |
| 1 | 0 | 51433 | 16684 |
| 1 | 1 | 41846 | 26271 |
| 1 | 2 | 42955 | 25162 |
| 2 | 0 | 47365 | 20752 |
| 2 | 1 | 41521 | 26596 |
| 2 | 2 | 47348 | 20769 |

## Group structure

One group is a local government area (LGA, a district council; 125 in the data), as the register records it in `lga`. The use case is a planner estimating the status of the points of a district whose status has not been checked (the competition: "A smart understanding of which waterpoints will fail can improve maintenance operations"); such a district has no checked points of its own, so whole districts are held out. The district framing is ours, not the competition's; under random folds 81% of test points have a labelled point within 1 km, and the score rests on that neighbour lookup. Districts of the same region, mapped in the same campaign, are on both sides. The competition scored a random sample of points of the same mapping, where every test point had checked neighbours in its own ward.

| field | value |
|---|---|
| group column | `lga` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 125 |
| rows per group (min / median / max) | 2 / 460.0 / 2,864 |
| largest group | 4.2% of the rows |
| test groups per fold | 40 to 44 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 91.2% of the rows (chance: 1.2%) |
| label variance explained by the group | 0.10 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. The quantity of water read at the visit is dropped

A dry point gives no water, which is what non functional means; a planner does not know it before the visit. Points by quantity and status (raw rows).

| quantity | functional | functional needs repair | non functional | all |
|---|---|---|---|---|
| dry | 179 | 39 | 6948 | 7166 |
| enough | 24851 | 2750 | 10539 | 38140 |
| insufficient | 9096 | 1631 | 6577 | 17304 |
| seasonal | 2664 | 492 | 1514 | 4670 |
| unknown | 238 | 16 | 644 | 898 |
| all | 37028 | 4928 | 26222 | 68178 |

### 2. The water quality read at the visit is dropped

Unknown quality (no sample, most likely no water) is 84.3% non functional, against 19-49% for every level that was read. Points by water quality and status (raw rows).

| water_quality | functional | functional needs repair | non functional | all |
|---|---|---|---|---|
| coloured | 290 | 62 | 225 | 577 |
| fluoride | 170 | 14 | 43 | 227 |
| fluoride abandoned | 8 | 0 | 14 | 22 |
| milky | 506 | 15 | 407 | 928 |
| salty | 2601 | 252 | 2745 | 5598 |
| salty abandoned | 196 | 78 | 110 | 384 |
| soft | 32963 | 4470 | 20894 | 58327 |
| unknown | 294 | 37 | 1784 | 2115 |
| all | 37028 | 4928 | 26222 | 68178 |

### 3. The outlet type is dropped

Its `other` level records hardware found removed or broken at the visit: matched to the Ministry's July 2015 register, points whose pump and outlet are both `other` have 34.2% stolen and 30.0% broken pumps, against 0.9% and 8.9% where neither is. Points by outlet type and status (raw rows).

| waterpoint_type | functional | functional needs repair | non functional | all |
|---|---|---|---|---|
| cattle trough | 96 | 2 | 32 | 130 |
| communal standpipe | 20232 | 2593 | 9769 | 32594 |
| communal standpipe multiple | 2595 | 744 | 3760 | 7099 |
| dam | 6 | 0 | 1 | 7 |
| hand pump | 12464 | 1153 | 6505 | 20122 |
| improved spring | 650 | 98 | 153 | 901 |
| other | 985 | 338 | 6002 | 7325 |
| all | 37028 | 4928 | 26222 | 68178 |

### 4. Zeros of altitude, construction year, population and static head are missing values

Share of zeros by region (raw rows): whole regions have 0 in all four, the survey's blank.

| region | gps_height | construction_year | population | amount_tsh | points |
|---|---|---|---|---|---|
| Arusha | 0 | 0.015 | 0 | 0.721 | 3763 |
| Dar es Salaam | 0.005 | 0.021 | 0 | 0.337 | 945 |
| Dodoma | 1 | 1 | 1 | 1 | 2574 |
| Iringa | 0 | 0.066 | 0.205 | 0.344 | 5676 |
| Kagera | 1 | 1 | 1 | 1 | 3865 |
| Kigoma | 0 | 0.003 | 0.011 | 0.467 | 3284 |
| Kilimanjaro | 0 | 0.007 | 0 | 0.538 | 5093 |
| Lindi | 0.002 | 0.071 | 0 | 0.701 | 1782 |
| Manyara | 0 | 0.008 | 0 | 0.64 | 1797 |
| Mara | 0 | 0.008 | 0 | 0.815 | 2261 |
| Mbeya | 1 | 1 | 1 | 1 | 5427 |
| Morogoro | 0.059 | 0.005 | 0 | 0.502 | 4642 |
| Mtwara | 0.001 | 0.048 | 0 | 0.596 | 2005 |
| Mwanza | 0.879 | 0.883 | 0.879 | 0.985 | 3473 |
| Pwani | 0.008 | 0.068 | 0 | 0.456 | 3084 |
| Rukwa | 0 | 0.001 | 0.027 | 0.63 | 2095 |
| Ruvuma | 0 | 0.006 | 0.179 | 0.457 | 3131 |
| Shinyanga | 0.965 | 0.965 | 0.965 | 0.997 | 5641 |
| Singida | 0 | 0.004 | 0.001 | 0.604 | 2378 |
| Tabora | 1 | 1 | 1 | 1 | 2303 |
| Tanga | 0.193 | 0.036 | 0 | 0.651 | 2959 |

## Bundle checks

0 error(s), 1 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `meta_license_unknown`: The license is None (unknown or missing) for ["DrivenData's own GitHub repository of winning solutions, folder data/"]. (hint: Record the license if one exists — downstream users need it to redistribute the data.)
- **info** `dataset_conflicting_duplicate_rows`: 3 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

## Data checks

### Feature summary

<details>
<summary>Show the table (31 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| scheme_name | category | 33028 | 48.49 | 2794 | K, Borehole, Chalinze wate, M, DANIDA, Government, Ngana water supplied scheme,… |
| installer | category | 5160 | 7.58 | 2294 | DWE, Government, RWE, DANIDA, Commu, KKKT, Hesawa, TCRS, Central government, CES |
| funder | category | 5124 | 7.52 | 2033 | Government Of Tanzania, Danida, Hesawa, World Bank, Rwssp, Kkkt, World Vision, … |
| scheme_management | category | 4459 | 6.55 | 11 | VWC, WUG, Water authority, WUA, Water Board, Parastatal, Company, Private opera… |
| public_meeting | category | 3781 | 5.55 | 2 | Yes, No |
| permit | category | 3481 | 5.11 | 2 | Yes, No |
| subvillage | category | 443 | 0.65 | 20685 | Shuleni, Majengo, Madukani, Kati, Mtakuja, Sokoni, Muungano, Mbuyuni, M, Songam… |
| basin | category | 0 | 0 | 9 | Lake Victoria, Pangani, Rufiji, Internal, Lake Tanganyika, Wami / Ruvu, Lake Ny… |
| region | category | 0 | 0 | 21 | Iringa, Shinyanga, Mbeya, Kilimanjaro, Morogoro, Kagera, Arusha, Mwanza, Kigoma… |
| region_code | category | 0 | 0 | 27 | 11, 17, 12, 3, 5, 18, 19, 2, 16, 10 |
| district_code | category | 0 | 0 | 20 | 1, 2, 3, 4, 5, 6, 7, 8, 30, 33 |
| lga | category | 0 | 0 | 125 | Njombe, Moshi Rural, Arusha Rural, Rungwe, Kilosa, Kasulu, Mbozi, Bariadi, Baga… |
| ward | category | 0 | 0 | 2097 | Igosi, Imalinyi, Mdandu, Siha Kati, Kitunda, Nduruma, Mishamo, Msindo, Chalinze… |
| extraction_type | category | 0 | 0 | 18 | gravity, nira/tanira, other, submersible, swn 80, mono, india mark ii, afridev,… |
| extraction_type_group | category | 0 | 0 | 13 | gravity, nira/tanira, other, submersible, swn 80, mono, india mark ii, afridev,… |
| extraction_type_class | category | 0 | 0 | 7 | gravity, handpump, other, submersible, motorpump, rope pump, wind-powered |
| management | category | 0 | 0 | 12 | vwc, wug, water board, wua, private operator, parastatal, water authority, othe… |
| management_group | category | 0 | 0 | 5 | user-group, commercial, parastatal, other, unknown |
| payment | category | 0 | 0 | 7 | never pay, pay per bucket, pay monthly, unknown, pay when scheme fails, pay ann… |
| source | category | 0 | 0 | 10 | spring, shallow well, machine dbh, river, rainwater harvesting, hand dtw, lake,… |
| source_type | category | 0 | 0 | 7 | spring, shallow well, borehole, river/lake, rainwater harvesting, dam, other |
| source_class | category | 0 | 0 | 3 | groundwater, surface, unknown |
| status_group | category | 0 | 0 | 3 | functional, non functional, functional needs repair |
| amount_tsh | float64 | 47703 | 70.03 | 99 | 500.0, 50.0, 20.0, 1000.0, 200.0, 100.0, 10.0, 30.0, 2000.0, 250.0 |
| population | float64 | 32508 | 47.72 | 1104 | 200.0, 150.0, 250.0, 300.0, 50.0, 100.0, 500.0, 350.0, 120.0, 400.0 |
| construction_year | float64 | 23766 | 34.89 | 54 | 2010.0, 2008.0, 2009.0, 2000.0, 2007.0, 2006.0, 2011.0, 2003.0, 2004.0, 2002.0 |
| gps_height | float64 | 23510 | 34.51 | 2439 | -15.0, -16.0, -14.0, -13.0, -19.0, 1290.0, -20.0, 303.0, -18.0, 1332.0 |
| longitude | float64 | 1774 | 2.6 | 66292 | 39.0918, 39.0921, 33.8895, 33.005, 39.0909, 32.9367, 39.0914, 32.9781, 39.0957,… |
| latitude | float64 | 1774 | 2.6 | 66291 | -6.9832, -2.4639, -6.9802, -2.4903, -6.9751, -3.3424, -6.9788, -6.9819, -6.9905… |
| num_private | int64 | 0 | 0 | 66 | 0, 6, 1, 8, 5, 32, 15, 45, 3, 93 |
| wpt_name | string | 2 | 0 | 43174 | none, Shuleni, Zahanati, Msikitini, Kanisani, Sokoni, Ofisini, Bombani, School,… |

</details>

### Target distribution

| status_group | count | pct |
|---|---|---|
| functional | 36995 | 54.31 |
| non functional | 26199 | 38.46 |
| functional needs repair | 4923 | 7.23 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| amount_tsh | 20414 | 1045.32 | 5188.78 | 0.2 | 350000 |
| gps_height | 44607 | 1009.49 | 610.897 | -90 | 2770 |
| longitude | 66343 | 35.1452 | 2.61873 | 29.6071 | 40.3452 |
| latitude | 66343 | -5.87788 | 2.81138 | -11.6494 | -0.998464 |
| num_private | 68117 | 0.468327 | 11.8575 | 0 | 1776 |
| population | 35609 | 345.96 | 606.969 | 2 | 30500 |
| construction_year | 44351 | 1996.85 | 12.4612 | 1960 | 2013 |

### Categorical features

<details>
<summary>Show the table (112 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| basin | 1 | Lake Victoria | 11591 | 17.02 |
| basin | 2 | Pangani | 10312 | 15.14 |
| basin | 3 | Rufiji | 9044 | 13.28 |
| basin | 4 | Internal | 8903 | 13.07 |
| basin | 5 | Lake Tanganyika | 7486 | 10.99 |
| district_code | 1 | 1 | 13816 | 20.28 |
| district_code | 2 | 2 | 12802 | 18.79 |
| district_code | 3 | 3 | 11552 | 16.96 |
| district_code | 4 | 4 | 10447 | 15.34 |
| district_code | 5 | 5 | 4961 | 7.28 |
| extraction_type | 1 | gravity | 30487 | 44.76 |
| extraction_type | 2 | nira/tanira | 9354 | 13.73 |
| extraction_type | 3 | other | 7399 | 10.86 |
| extraction_type | 4 | submersible | 5530 | 8.12 |
| extraction_type | 5 | swn 80 | 4178 | 6.13 |
| extraction_type_class | 1 | gravity | 30487 | 44.76 |
| extraction_type_class | 2 | handpump | 18891 | 27.73 |
| extraction_type_class | 3 | other | 7399 | 10.86 |
| extraction_type_class | 4 | submersible | 7181 | 10.54 |
| extraction_type_class | 5 | motorpump | 3491 | 5.13 |
| extraction_type_group | 1 | gravity | 30487 | 44.76 |
| extraction_type_group | 2 | nira/tanira | 9354 | 13.73 |
| extraction_type_group | 3 | other | 7399 | 10.86 |
| extraction_type_group | 4 | submersible | 7181 | 10.54 |
| extraction_type_group | 5 | swn 80 | 4178 | 6.13 |
| funder | 1 | Government Of Tanzania | 10409 | 15.28 |
| funder | 2 | &lt;NA> | 5124 | 7.52 |
| funder | 3 | Danida | 3528 | 5.18 |
| funder | 4 | Hesawa | 2504 | 3.68 |
| funder | 5 | World Bank | 1575 | 2.31 |
| installer | 1 | DWE | 19890 | 29.2 |
| installer | 2 | &lt;NA> | 5160 | 7.58 |
| installer | 3 | Government | 2083 | 3.06 |
| installer | 4 | RWE | 1373 | 2.02 |
| installer | 5 | DANIDA | 1238 | 1.82 |
| lga | 1 | Njombe | 2864 | 4.2 |
| lga | 2 | Moshi Rural | 1465 | 2.15 |
| lga | 3 | Arusha Rural | 1393 | 2.05 |
| lga | 4 | Rungwe | 1278 | 1.88 |
| lga | 5 | Kilosa | 1243 | 1.82 |
| management | 1 | vwc | 46471 | 68.22 |
| management | 2 | wug | 7405 | 10.87 |
| management | 3 | water board | 3427 | 5.03 |
| management | 4 | wua | 2884 | 4.23 |
| management | 5 | private operator | 2306 | 3.39 |
| management_group | 1 | user-group | 60187 | 88.36 |
| management_group | 2 | commercial | 4240 | 6.22 |
| management_group | 3 | parastatal | 1968 | 2.89 |
| management_group | 4 | other | 1091 | 1.6 |
| management_group | 5 | unknown | 631 | 0.93 |
| payment | 1 | never pay | 29022 | 42.61 |
| payment | 2 | pay per bucket | 10475 | 15.38 |
| payment | 3 | pay monthly | 9602 | 14.1 |
| payment | 4 | unknown | 9253 | 13.58 |
| payment | 5 | pay when scheme fails | 4504 | 6.61 |
| permit | 1 | Yes | 44752 | 65.7 |
| permit | 2 | No | 19884 | 29.19 |
| permit | 3 | &lt;NA> | 3481 | 5.11 |
| public_meeting | 1 | Yes | 58504 | 85.89 |
| public_meeting | 2 | No | 5832 | 8.56 |

(52 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
