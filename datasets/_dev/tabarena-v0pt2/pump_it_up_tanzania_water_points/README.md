---
report_format: data-foundry-report-v2
unique_name: pump_it_up_tanzania_water_points
container_format: 2
checksum: v2:8dcf1b98758ecd616299ccc0a52234502dbe1fc74efcda29d156e0e232d98834
build: null
build_stale: false
raw_files:
  drivendataorg_pump-it-up/training_values.csv: d8ebe40f49fe749a851c8ea28601115cd92442f7b20025fbc33881595ae75f5d
  drivendataorg_pump-it-up/training_labels.csv: ae9b4f893e8e89df3a2187d38cade75c61dfb1d1e156ecd7615fee14fdbe0a24
  drivendataorg_pump-it-up/test_values.csv: a222110d5606910953607efa5112eafb1d6c30a483c4cbcd0b92c8306125c9b5
  waterdash/ckan-waterpoints.json: 651a24d217c1616562628f5f30afd84c9474441ef6be7b66d71ed8cdcbb5e940
data:
  n_rows: 68012
  n_features: 29
  dtypes:
    category: 24
    float64: 5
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
  group_on: campaign
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 4
    test_groups_per_fold:
      min: 1
      max: 2
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf L-FORCED.groups of the split tree (a survey; the use case reads forward;
    the visit date orders the

    points; forward windows fall under half the points; the stationary-relation test
    is inconclusive, no person

    gave a reason and the risk was not declined): whole mapping campaigns are held
    out, `ForcedGroupedFromTemporal`,

    on the curator''s calls (Andrej, 2026-12-09, review issue 4 c, whole campaigns;
    2026-12-12, issue 9 B, the leaf

    and the inconclusive reading; whole districts, `RetrospectiveFillIn`, before).
    The 3 folds x 3 repeats are

    three different groupings of the four campaigns, set by hand so that every campaign,
    2013 included, is tested

    alone at least once (issue 8 B, 2026-12-12; a shuffled group 3-fold draw had repeated
    one partition, leaving 2

    groupings): the 9 folds have 7 distinct training sides.


    | repeat | test campaigns            | test points | train share |

    |--------|---------------------------|-------------|-------------|

    | 1      | 2011 Feb-May              | 20,852      | 69.3%       |

    | 1      | 2012                      | 7,374       | 89.2%       |

    | 1      | 2011 Jun-Dec, 2013        | 39,786      | 41.5%       |

    | 2      | 2011 Jun-Dec              | 11,928      | 82.5%       |

    | 2      | 2011 Feb-May              | 20,852      | 69.3%       |

    | 2      | 2012, 2013                | 35,232      | 48.2%       |

    | 3      | 2011 Feb-May, 2011 Jun-Dec| 32,780      | 51.8%       |

    | 3      | 2012                      | 7,374       | 89.2%       |

    | 3      | 2013                      | 27,858      | 59.0%       |


    Regularised LightGBM (500 trees) scores log loss 0.837 (0.766 to 0.952) against
    0.889 for the class priors,

    better on 8 of 9 folds for this configuration; it loses only on the fold that
    holds out 2011 Jun-Dec and 2013

    together, training on 41.5% of the points (0.952 against the priors'' 0.922);
    2011 Jun-Dec alone scores 0.871

    against 0.910 and 2013 alone 0.888 against 0.920. Other configurations sat at
    the priors on 2011 Jun-Dec and

    2013 alone (0.917 / 0.921 against 0.911 / 0.920), while a count-encoded model
    beat the priors on every

    distinct test set. Forward windows (2011 Jun-Dec, 2012 and 2013 on the earlier
    campaigns) would train on 31%

    to 59% of the points and lose to the priors on 2011 Jun-Dec (0.977 against 0.911).
    Whole districts (125, the

    split before) scored 0.845 against 0.890 on the same model; random points 0.587,
    where 81% of test points have

    a labelled point within 1 km. Every point has one row, so no point sits on both
    sides. Recording differs by

    campaign: `gps_height`, `population` and `construction_year` are 78% to 96% missing
    in 2011 Jun-Dec and 2012

    against 7% to 61% in the others, which comes with holding out whole campaigns.'
  n_train:
    min: 28226
    max: 60638
  n_test:
    min: 7374
    max: 39786
bundle_checks:
  ok: true
  errors: []
  warnings:
  - meta_license_unknown
  infos:
  - dataset_conflicting_duplicate_rows
  accepted:
    groups_test_groups_few: 'Decided (Andrej, 2026-12-09, review issue 4 c; 2026-12-12,
      issues 8 B and 9 B): the four mapping campaigns are the periods the visit date
      gives (2011 Feb-May, 2011 Jun-Dec, 2012, 2013), and whole campaigns are held
      out (leaf L-FORCED.groups); each fold tests one or two campaigns, 7,374 to 39,786
      points, in three different groupings.'
    groups_largest_share_high: 'Decided (Andrej, 2026-12-09, review issue 4 c; 2026-12-12,
      issue 8 B): 2013 is the largest campaign, 27,858 of 68,012 points (41.0%; it
      mapped ten regions); it is tested alone once (training on 59.0% of the points)
      and together with another campaign twice (41.5% and 48.2%).'
decisions:
- The quantity of water read at the visit is dropped
- The water quality read at the visit is dropped
- The outlet type is dropped
- Zeros of altitude, construction year and population are missing values
- The static head (`amount_tsh`) is dropped
---

# pump_it_up_tanzania_water_points

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `status_group`, scored with `log_loss` on grouped splits by `campaign`. 68,012 rows and 29 features. Source: Other (2015).

Not built yet. The current definition gives checksum `v2:8dcf1b98758ecd616299ccc0a52234502dbe1fc74efcda29d156e0e232d98834`.

## In brief

**Question.** Is a rural water point in Tanzania working, working but in need of repair, or not working, for a point whose status was not checked in the mapping campaigns the model learnt from?

**Use case.** A district or Ministry of Water engineer plans a repair round from the water-point register before field teams have checked the points, and sends crews first to the points likely broken or in need of repair (the competition's maintenance use: "which waterpoints will fail").

**One row.** One water point as recorded by the national water-point mapping (GeoData Consultants for the Ministry of Water, region by region, 2011-2013; 36 rows dated 2002-2004): the competition's labelled set with exact copies dropped, and those of its unlabelled test points that match the Ministry's July 2015 register one to one, labelled from the register (13% of rows).

**Predicted.** The point's status at the mapping visit: functional, functional needs repair, or non functional (the source's three classes; for the added test points, the status the register records).

**Known at prediction time.** The register's description of the point: where it is, its altitude, who funded and built it and when, the pump and source type, who manages it and how users pay, and the population served. Not what the visit itself read: the quantity and quality of water, the static head, the outlet type, or the date of the visit.

**What the test data stands for.** Whole mapping campaigns (four, by the visit date: 2011 Feb-May, 2011 Jun-Dec, 2012, 2013) are held out, three folds over them in three different groupings, each campaign tested alone at least once, so the test points come from a campaign the model has not seen; a fold also trains on later campaigns.

**Our changes to the source.** We drop what the visit read (water quantity and quality, the static head, the outlet type, the visit date), hold out whole mapping campaigns instead of random points, set recorded zeros and placeholders to missing, drop exact copies and copied columns, hide householders' names in the point names behind a stable id, and add 8,673 of the competition's unlabelled test points labelled from the Ministry's July 2015 register.

> **Use case fit: approximate (a stand-in with a known gap).** Features and status come from one visit, so the mapping's description of a point stands in for a register read before it; the pump type's 'other' level may in part record a pump found removed. A campaign not yet seen stands in for a later status, which one mapping cannot test. On 13% of rows the status is the register's (99.86% agreement on matched labelled points).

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
| data_tags | Non-IID, Grouped, Spatial, ForcedGroupedFromTemporal |
| reference | drivendata2015pumpitup |
| copy: DrivenData's own GitHub repository of winning solutions, folder data/ | GitHub (2017): https://github.com/drivendataorg/pump-it-up/tree/70c2e78aeecc2bf34983f687aa1163022b6f0c3c/data; license: None |
| part: the Ministry of Water's register of July 2015, the label of the added test points | GitHub (2015): https://github.com/WorldBank-Transport/waterdash/blob/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json; license: Tanzania Government Open Data Portal: none on the dataset page; the portal's Terms and Conditions grant royalty-free use, modification and redistribution with attribution of the source and the download date. The waterdash repository has no licence file of its own. |
| rows x columns | 68,012 x 31 |
| task.target | status_group |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | status_group |
| task.group_on | campaign |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | The competition scored the classification rate (accuracy; DrivenData's leaderboard, archived at https://web.archive.org/web/20191207212710/https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/leaderboard/), overruled on the curator's call of 2026-12-01 for an open-ended practice competition (MET-4, MET-8): the use case ranks points for repair crews by how likely they are broken, so the probabilities of all three classes are scored. On the 9 district splits used before 2026-12-09 (68,117 points, regularised LightGBM, 2026-12-01) accuracy is reached by almost never predicting 'functional needs repair' (43 of 204,351 test predictions, recall 0.002), though the model ranks that class above chance (ROC AUC 0.61 against the rest): accuracy 0.658 against 0.543 for the majority class, log loss 0.845 against 0.890 for the class priors. |

<details>
<summary>Feature types: 24 categorical, 1 string, 0 datetime</summary>

- categorical (24): `funder`, `installer`, `basin`, `subvillage`, `region`, `region_code`, `district_code`, `lga`, `ward`, `public_meeting`, `scheme_management`, `scheme_name`, `permit`, `extraction_type`, `extraction_type_group`, `extraction_type_class`, `management`, `management_group`, `payment`, `source`, `source_type`, `source_class`, `campaign`, `status_group`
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

The first 5 of 68,012 rows of the final frame (random rows: the frame is shuffled); 12 of 31 columns, the target first. Cells are cut at 40 characters.

| status_group | funder | gps_height | installer | longitude | latitude | wpt_name | num_private | basin | subvillage | region | region_code |
|---|---|---|---|---|---|---|---|---|---|---|---|
| functional | Twesa | 1155 | TWESA | 30.2497 | -4.62463 | KWA 17841 | 0 | Lake Tanganyika | Manyovu | Kigoma | 16 |
| functional | Kkkt | nan | Gover | 36.3283 | -5.61837 | SUI | 0 | Wami / Ruvu | nan | Dodoma | 1 |
| non functional | Caritas | 1286 | CARTAS | 30.8866 | -3.18749 | KWA 16549 | 0 | Lake Tanganyika | Bizivilinzamba A | Kigoma | 16 |
| functional | Government Of Tanzania | 1360 | DWE | 36.5295 | -3.3701 | NAROMOLU | 0 | Internal | Naromolu | Arusha | 2 |
| non functional | Oxfam | nan | OXFAM | 30.8049 | -2.43417 | ALBUGAST | 0 | Lake Victoria | Nyakahanga | Kagera | 18 |

## Curation notes

We start with training_values.csv and training_labels.csv of the competition (the labelled training set), from DrivenData's own GitHub repository drivendataorg/pump-it-up, joined on id, and add the points of its unlabelled test_values.csv that the Ministry's July 2015 register labels (below).

- Prediction point: a planner reads the register for points whose status has not been checked, before a repair round. The register's description of a point (location, altitude, funder, installer, construction year, pump and source type, management, payment, population, scheme, permit) stands for what is known then; in this data it was recorded at the same mapping visit as the status (USE-3), so the fit is approximate. A campaign held out stands in for a later status; the competition scored a random sample of the same mapping.
- Provenance: DrivenData's rules give the data for competition use only ("solely for the purpose and duration of the Competition") and forbid participants to "transmit, duplicate, publish, redistribute or otherwise provide or make available the Data"; no licence is stated. The curator (Andrej, 2026-11-29) chose to build from a public re-upload; whether the benchmark may ship it is his open question. The copy read is DrivenData's own repository (commit 70c2e78a); both files are byte-identical (md5) to the Wayback Machine's 2020-12-31 captures of DrivenData's original public S3 files, two independent copies (download_description). As for any public dataset, the labels can be looked up: 86% of rows are in DrivenData's public labelled training file and can be found there by coordinates and name (log loss 0.777 to 0.125 with the label joined), the dropped visit columns rejoin for 98.7% of rows, and the added labels are the register's public status (second review round, 2026-12-12); this is no flaw of the task (PROV-15, EV-4). The shape of the labelled set matches the competition's: 59,400 rows, id plus 39 features, labels 54.3% functional, 7.3% functional needs repair, 38.4% non functional.
- Added test points (the curator's call, 2026-12-01: "If log loss improves this is clearly the same data for the same task from the same source. The competition likely also took it from the source we are now using."): the competition's test_values.csv (14,850 points of the same mapping, all 39 features, no label; the competition scored them privately) is matched to the Ministry of Water's register of July 2015 (86,945 records, read from the portal's datastore dump at the pinned waterdash commit). A test point with coordinates (14,393) matches when its name, upper-cased and stripped, and its 0.01-degree cell occur once among the test points, once in the register and never among the competition's labelled points; 8,673 points match one to one and take the register's `STATUS_GROUP`, lower-cased: 54.3% functional, 7.0% functional needs repair, 38.7% non functional (the labelled set: 54.3%, 7.3%, 38.4%). The key is unique over the labelled and the test points together on the curator's call (Andrej, 2026-12-12, review issue 12 B): 105 more test points share name and cell with a labelled point (another competition id), and their register label agreed with that point's own label on only 82.9%, so some took their neighbour's register record; they are left out. On the labelled set the same match agrees with the competition's label on 99.86% of points (34,716). In the raw frame they follow the labelled rows; they get the same cleaning, and none is an exact copy of another row; 5 are dated 2004, the rest 2011-2013; they fall in 120 of the 125 districts. The register is retired as a dataset of its own (a duplicate release of this mapping, with about ten columns); here it supplies only these labels, under the portal's terms (use and redistribution with attribution). In the register, at least 879 shipped points (705 labelled and 174 added) are recorded as under construction (next bullet). Measured on the district folds used before 2026-12-09 (untuned LightGBM, 400 trees, 3 folds x 3 repeats, `wpt_name` left out, scored on the competition's labelled rows, with the 8,778 points of the match before the 105 left out): log loss 0.960 with the labelled rows alone, 0.943 with the added points (better on 9 of 9 folds; both above the class priors' 0.891, as an untuned 400-tree model overfits); accuracy 0.652 with and without (higher on 6 of 9 folds).
- Kept: the points the Ministry's register records as under construction. Matched to the register where name and 0.01-degree cell are unique on both sides (43,389 of 68,012 points), 879 shipped points (705 labelled, 174 added) are `UNDER CONSTRUCTION` in its `HARDWARE_PROBLEM` field, a lower bound since about a third of the points have no such match; 92.5% are non functional against 37.9% of the other matched points, so their label mostly means not yet in service. They stay on the curator's call (Andrej, 2026-12-12, review issue 11 A): the competition, this dataset's source task, kept them with their labels (LEAK-22: follow the source's cohort), and a drop would make the cohort depend on which points a second release happens to match. `tanzania_rural_water_points_2015`, the register's own release (retired as a duplicate of this one), dropped 4,762 such points: it had no source task whose cohort to follow. Dropping the matched ones changed log loss on the other points by -0.0016 (SD 0.0015), noise.
- Files left out: SubmissionFormat.csv (no data), and the 6,177 test points without a one-to-one match (457 without coordinates).
- Dropped `quantity` and its exact copy `quantity_group` (LEAK-1, USE-3): the quantity of water read at the visit that records the status. `dry` (7,166 points, 10.5%) is 97.0% non functional: a point that gives no water is not operational, which is what the label says ("non functional - the waterpoint is not operational"). A planner choosing which points to visit does not know it.
- Dropped `water_quality` and its grouping `quality_group` (LEAK-10): also read at the visit. Their `unknown` level (2,115 points, most likely no water to sample) is 84.3% non functional, against 18.0-64.7% for every level that was read (the high end the small `fluoride abandoned` level); on the same register, the Ministry's July 2015 release, unknown quality is 68-96% not functional within every source type.
- Dropped `waterpoint_type` and its grouping `waterpoint_type_group` (LEAK-10, LEAK-38): their `other` level (7,325 points) is 81.9% non functional and records hardware found removed or broken at the visit. Matched to the Ministry's July 2015 register by name and position (38,301 labelled points with the same status), its `HARDWARE_PROBLEM` field reads: where pump and outlet are both `other` (3,111 points), 34.2% stolen pumps, 30.0% broken, 17.0% no problem and 88.0% non functional, against 0.9%, 8.9%, 64.6% and 33.5% where neither is; 3,043 of the 3,111 are `OTHER` in the register's own outlet field, which that release drops for the same reason.
- Dropped `amount_tsh` (total static head, "amount water available to waterpoint"; LEAK-10, LEAK-38), on the curator's call (Andrej, 2026-12-12, review issue 10 B): its blank (0) records the visit's no-water finding. Within a district, points with 0 are non functional more often by a median of 30.7 percentage points (66 of 71 districts), and still by 24.6 points on points the visit did not read dry; 79.4% of the points read dry have 0, against 47.1% of those read enough. Where a region records it for most points, 0 is 48.2% non functional against 19.9% above 0. Dropping it changed log loss by -0.009 to +0.0005 on the campaign folds (three reruns), so it costs nothing.
- Potential leak, kept on purpose: `extraction_type`, `extraction_type_group` and `extraction_type_class` share one `other` level (7,405 points, 80.8% non functional; 5,451 of them also `other` outlets). On the matched labelled points, extraction `other` with a named outlet (1,120 points) has 5.4% stolen pumps, 23.4% broken and 42.1% no problem (0.9%, 8.9% and 64.6% where neither is `other`): a graded difference, not a record of removed hardware. After the drops above, no group of at least 300 points of a depth-6 tree is above 85.6% non functional. The three columns carry 0.049 log loss (regularised LightGBM, the 9 district splits used before 2026-12-09, measured 2026-12-01: 0.845 against 0.895 without them; accuracy 0.658 against 0.611): 0.027 on the points with a named pump type, 0.234 on the `other` points, each about half of the total. Matched to the register (same status), 73.3% of the 1,776 points with a pump or engine stolen are `other`, against 4.2% of the 25,753 with no hardware problem; the stolen points are 2.6% of the test points and carry 15% of the gain (about 0.008, or 0.012 scaled to the unmatched points), while the points with no hardware problem still gain 0.047 (8 of 9 splits; `other` there 38.8% non functional against 9.9% for named pumps). Kept on the curator's call (Andrej, 2026-12-01, review issue 3 a): mostly the pump type a planner holds, with a bounded share that records the visit's finding. Revisit if a codebook says `other` is written at the visit.
- `date_recorded` is the date of the mapping visit that records the status, which a planner does not hold for a visit not yet made: it stays in the frame as a non-feature (time-column actor test) and is no model input; as a feature it added 0.002 accuracy (labelled set).
- Dropped `id` (a random competition key: correlation with the recording date 0.004), `recorded_by` (one value, GeoData Consultants Ltd) and `payment_type` (`payment` with its seven levels renamed one to one).
- Missing values: `longitude` 0 with `latitude` -2e-08 (1,812 points in Mwanza and Shinyanga) is the blank GPS reading, set to missing. `gps_height`, `construction_year` and `population` are 0 for every point of Dodoma, Kagera, Mbeya and Tabora and for 88% and 97% of Mwanza's and Shinyanga's: the mapping did not record them there, so 0 is set to missing in all three (23,473, 23,728 and 24,413 points). A few true zeros may go with them: altitudes near sea level on the coast (under 1% of Dar es Salaam's and Pwani's points read 0) and points with no users (22% of Iringa's points read 0 people). `population` of exactly 1 (8,050 points, 53.5% non functional against 34.6% above 1 on the labelled set) is no count of people around a public point and is set to missing, as the Ministry's July 2015 release does. A blank `population` leans non functional (48.2% against 34.5% filled, inside the 15 regions that fill it for most points): a graded difference, and a design population is a register field a planner holds, so it stays (review issue 10 B). `funder` and `installer` read `0` on the same 917 points, and `-`, `Unknown` or `Not known` in other spellings on a few more: set to missing.
- Kept as published: the coarser groupings `extraction_type_group`, `extraction_type_class`, `management_group`, `source_type` and `source_class` (each a function of a finer column that merges levels, no exact copy), `region_code` and `district_code` (codes that do not map one to one to region names: Shinyanga carries codes 11, 14 and 17), `num_private` (not documented, 98.7% zeros), and the free-text spellings of `funder` (2,033 values) and `installer` (2,294, e.g. `DWE`, `Government`, `Commu`).
- Anomaly: 36 points are dated 2002 or 2004 although the mapping ran from 2011 to 2013, and 11 points were built after their recording year; most likely typed dates, kept as published.
- Duplicates: we drop the 61 rows that repeat another row in every kept column and the label, the visit date aside (LEAK-19): 72 rows of the labelled set were exact copies on all 39 raw features, and more became copies once the visit's readings were dropped. Three pairs that differ only in the label stay (3 label-conflicting groups, 6 rows over all 29 inputs; `dataset_conflicting_duplicate_rows` counts 2), one of them already in the raw features, two created by the drops. 59,339 labelled points remain, and with the 8,673 added test points (none a copy) 68,012. A dropped copy could have been dated in another campaign than the row it repeats, so the drop also keeps a point from sitting on both sides of the split.
- Householders' names (CLEAN-4), on the curator's call (Andrej, 2026-12-12, review issue 13 B; the names were kept as published on 2026-12-01, issue 2 A): 24,921 of the 68,012 point names (36.6%) read "Kwa <name>" ("at <name>'s"), 12,455 with two or more words after "Kwa", each beside coordinates. `wpt_name` is upper-cased and stripped, and the name after `KWA` is replaced by a stable id (`KWA 0` to `KWA 20143`, the position of the name among the sorted distinct names), so points that share a householder's name share the id and the place words stay. The register match runs on the published names, before the id is made. On the district folds used before 2026-12-09 the name scored log loss 0.807 as published, 0.810 with a stable id and 0.812 dropped (issue 2).
- Dtypes: categorical for the administrative units, organisations, scheme names, pump, source, management and payment types and the two yes/no flags (`public_meeting`, `permit`, with missing); `wpt_name` (43,173 distinct names such as SHULENI "at the school", ZAHANATI "dispensary") as text, its placeholders `NONE` (3,603 points), `NOT KNOWN`, `UNKNOWN` and `NO NAME` kept as text, unlike those of `funder` and `installer`.
- Metric: log loss over the three classes, in place of the competition's classification rate (accuracy), on the curator's call (Andrej, 2026-12-01, review issue 5 B; MET-4 for a practice competition, MET-8). The use case sends crews first to the points most likely broken, a ranking by probability, while accuracy ignores "functional needs repair": on the 9 district splits used before 2026-12-09 a regularised LightGBM predicts it for 43 of 204,351 test points (recall 0.002) although it ranks the class at ROC AUC 0.61. Log loss 0.845 against 0.890 for the class priors; accuracy 0.658 against 0.543 for the majority class. On the campaign folds (2026-12-09, the same model): log loss 0.846 against 0.889 for the class priors, accuracy 0.641 against 0.540, 'functional needs repair' predicted for 305 of 204,351 test points; on the three groupings shipped since 2026-12-12 (68,012 points): log loss 0.837 against 0.889, accuracy 0.647 against 0.535, the class predicted for 449 of 204,036 test points. Under the campaign shift log loss and ranking can disagree (second review round, 2026-12-12: a 10-column model scores log loss 0.833 against 0.847 for the full one, but ROC AUC 0.689 against 0.722); log loss stays.
- Time basis: ForcedGroupedFromTemporal (Andrej, 2026-12-12; review issue 9 B (leaf L-FORCED.periods on a not-flat reading, issue 4 c, before); `RetrospectiveFillIn` on whole districts before that): one national water-point mapping, carried out region by region in four campaigns from 2011 to 2013 (2011 Feb-May, 2011 Jun-Dec, 2012, 2013), each over its own regions (93.7% of a district's points, weighted by points, fall in one campaign); the use case reads forward ("which waterpoints will fail"), and one mapping has no later status of the same points. Forward campaign windows would train on 31% to 59% of the points, under the half the windows need. The stationary-relation test is inconclusive: 2012's points score alike trained on the earlier campaigns only and on the later campaign only (log loss 0.828 and 0.829 at 27,907 points; regularised LightGBM, 5 seeds), and both lose about 0.03 to a mix of both (0.798), so the gap of 0.050 measured against as many points of all other campaigns is the mix's wider region coverage, not a change over time; 2013's whole districts rerun at 0.023 (SD 0.020) worse from the earlier campaigns. No person gave a reason and the risk of a forced split was not declined, so whole campaigns are held out, and a fold also trains on later campaigns. Not tested: a later status of the same points, and a campaign after 2013.

## Splits

Custom splits (`_make_splits`): 3 repeat(s) x 3 folds, 9 splits.

Leaf L-FORCED.groups of the split tree (a survey; the use case reads forward; the visit date orders the
points; forward windows fall under half the points; the stationary-relation test is inconclusive, no person
gave a reason and the risk was not declined): whole mapping campaigns are held out, `ForcedGroupedFromTemporal`,
on the curator's calls (Andrej, 2026-12-09, review issue 4 c, whole campaigns; 2026-12-12, issue 9 B, the leaf
and the inconclusive reading; whole districts, `RetrospectiveFillIn`, before). The 3 folds x 3 repeats are
three different groupings of the four campaigns, set by hand so that every campaign, 2013 included, is tested
alone at least once (issue 8 B, 2026-12-12; a shuffled group 3-fold draw had repeated one partition, leaving 2
groupings): the 9 folds have 7 distinct training sides.

| repeat | test campaigns            | test points | train share |
|--------|---------------------------|-------------|-------------|
| 1      | 2011 Feb-May              | 20,852      | 69.3%       |
| 1      | 2012                      | 7,374       | 89.2%       |
| 1      | 2011 Jun-Dec, 2013        | 39,786      | 41.5%       |
| 2      | 2011 Jun-Dec              | 11,928      | 82.5%       |
| 2      | 2011 Feb-May              | 20,852      | 69.3%       |
| 2      | 2012, 2013                | 35,232      | 48.2%       |
| 3      | 2011 Feb-May, 2011 Jun-Dec| 32,780      | 51.8%       |
| 3      | 2012                      | 7,374       | 89.2%       |
| 3      | 2013                      | 27,858      | 59.0%       |

Regularised LightGBM (500 trees) scores log loss 0.837 (0.766 to 0.952) against 0.889 for the class priors,
better on 8 of 9 folds for this configuration; it loses only on the fold that holds out 2011 Jun-Dec and 2013
together, training on 41.5% of the points (0.952 against the priors' 0.922); 2011 Jun-Dec alone scores 0.871
against 0.910 and 2013 alone 0.888 against 0.920. Other configurations sat at the priors on 2011 Jun-Dec and
2013 alone (0.917 / 0.921 against 0.911 / 0.920), while a count-encoded model beat the priors on every
distinct test set. Forward windows (2011 Jun-Dec, 2012 and 2013 on the earlier campaigns) would train on 31%
to 59% of the points and lose to the priors on 2011 Jun-Dec (0.977 against 0.911). Whole districts (125, the
split before) scored 0.845 against 0.890 on the same model; random points 0.587, where 81% of test points have
a labelled point within 1 km. Every point has one row, so no point sits on both sides. Recording differs by
campaign: `gps_height`, `population` and `construction_year` are 78% to 96% missing in 2011 Jun-Dec and 2012
against 7% to 61% in the others, which comes with holding out whole campaigns.

3 repeat(s) x 3 fold(s) with seed 4267; train 28,226 to 60,638 rows, test 7,374 to 39,786 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 47160 | 20852 |
| 0 | 1 | 60638 | 7374 |
| 0 | 2 | 28226 | 39786 |
| 1 | 0 | 56084 | 11928 |
| 1 | 1 | 47160 | 20852 |
| 1 | 2 | 32780 | 35232 |
| 2 | 0 | 35232 | 32780 |
| 2 | 1 | 60638 | 7374 |
| 2 | 2 | 40154 | 27858 |

## Group structure

One group is a campaign of the national mapping, by the visit date `date_recorded` (built in `_clean` as the group key only, no input): 2011 Feb-May (20,852 points, with the 36 dated 2002-2004), 2011 Jun-Dec (11,928), 2012 (7,374) and 2013 (27,858). The bounds are calendar cuts: "2012" and "2013" are one push from October 2012 to March 2013, cut at New Year (Shinyanga, Mara and Tabora straddle it). Each campaign mapped its own regions, a near-disjoint block, so a held-out campaign has no checked points of its own and none of its neighbours' status from the same visits (under random folds 81% of test points have a labelled point within 1 km), and `ward`, `lga` and `subvillage` are mostly unseen in a test fold. The competition's use reads forward ("A smart understanding of which waterpoints will fail can improve maintenance operations"); a campaign the model has not seen is the nearest the one mapping gives. The competition scored a random sample of points of the same mapping.

| field | value |
|---|---|
| group column | `campaign` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 4 |
| rows per group (min / median / max) | 7,374 / 16,390.0 / 27,858 |
| largest group | 41.0% of the rows |
| test groups per fold | 1 to 2 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 95.3% of the rows (chance: 30.3%) |
| label variance explained by the group | 0.01 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. The quantity of water read at the visit is dropped

A dry point gives no water, which is what non functional means; a planner does not know it before the visit. Points by quantity and status (raw rows).

| quantity | functional | functional needs repair | non functional | all |
|---|---|---|---|---|
| dry | 179 | 39 | 6944 | 7162 |
| enough | 24811 | 2748 | 10524 | 38083 |
| insufficient | 9081 | 1628 | 6565 | 17274 |
| seasonal | 2659 | 491 | 1509 | 4659 |
| unknown | 238 | 16 | 641 | 895 |
| all | 36968 | 4922 | 26183 | 68073 |

### 2. The water quality read at the visit is dropped

Unknown quality (no sample, most likely no water) is 84.3% non functional, against 18.0-64.7% for every level that was read. Points by water quality and status (raw rows).

| water_quality | functional | functional needs repair | non functional | all |
|---|---|---|---|---|
| coloured | 290 | 62 | 225 | 577 |
| fluoride | 170 | 14 | 43 | 227 |
| fluoride abandoned | 8 | 0 | 14 | 22 |
| milky | 504 | 15 | 407 | 926 |
| salty | 2597 | 252 | 2742 | 5591 |
| salty abandoned | 196 | 78 | 110 | 384 |
| soft | 32909 | 4464 | 20861 | 58234 |
| unknown | 294 | 37 | 1781 | 2112 |
| all | 36968 | 4922 | 26183 | 68073 |

### 3. The outlet type is dropped

Its `other` level records hardware found removed or broken at the visit: matched to the Ministry's July 2015 register, points whose pump and outlet are both `other` have 34.2% stolen and 30.0% broken pumps, against 0.9% and 8.9% where neither is. Points by outlet type and status (raw rows).

| waterpoint_type | functional | functional needs repair | non functional | all |
|---|---|---|---|---|
| cattle trough | 95 | 2 | 32 | 129 |
| communal standpipe | 20193 | 2588 | 9754 | 32535 |
| communal standpipe multiple | 2591 | 744 | 3757 | 7092 |
| dam | 6 | 0 | 1 | 7 |
| hand pump | 12453 | 1152 | 6492 | 20097 |
| improved spring | 650 | 98 | 153 | 901 |
| other | 980 | 338 | 5994 | 7312 |
| all | 36968 | 4922 | 26183 | 68073 |

### 4. Zeros of altitude, construction year and population are missing values

Share of zeros by region (raw rows; static head, dropped, for comparison): whole regions have 0 in all of them, the survey's blank.

| region | gps_height | construction_year | population | amount_tsh | points |
|---|---|---|---|---|---|
| Arusha | 0 | 0.015 | 0 | 0.721 | 3752 |
| Dar es Salaam | 0.005 | 0.021 | 0 | 0.335 | 942 |
| Dodoma | 1 | 1 | 1 | 1 | 2573 |
| Iringa | 0 | 0.066 | 0.205 | 0.344 | 5670 |
| Kagera | 1 | 1 | 1 | 1 | 3859 |
| Kigoma | 0 | 0.003 | 0.011 | 0.467 | 3277 |
| Kilimanjaro | 0 | 0.007 | 0 | 0.538 | 5089 |
| Lindi | 0.002 | 0.071 | 0 | 0.701 | 1781 |
| Manyara | 0 | 0.008 | 0 | 0.641 | 1792 |
| Mara | 0 | 0.008 | 0 | 0.814 | 2257 |
| Mbeya | 1 | 1 | 1 | 1 | 5413 |
| Morogoro | 0.06 | 0.005 | 0 | 0.502 | 4637 |
| Mtwara | 0.001 | 0.048 | 0 | 0.596 | 2002 |
| Mwanza | 0.879 | 0.882 | 0.879 | 0.985 | 3469 |
| Pwani | 0.008 | 0.068 | 0 | 0.456 | 3080 |
| Rukwa | 0 | 0.001 | 0.027 | 0.63 | 2094 |
| Ruvuma | 0 | 0.006 | 0.18 | 0.457 | 3129 |
| Shinyanga | 0.965 | 0.965 | 0.965 | 0.997 | 5631 |
| Singida | 0 | 0.004 | 0.001 | 0.604 | 2370 |
| Tabora | 1 | 1 | 1 | 1 | 2301 |
| Tanga | 0.193 | 0.037 | 0 | 0.651 | 2955 |

### 5. The static head (`amount_tsh`) is dropped

Where a region records it for most points, a 0 leans strongly non functional: the blank records the visit's no-water finding, which a planner lacks before the visit. Status shares by blank or not (raw rows of those regions).

| amount_tsh | functional | functional needs repair | non functional | points |
|---|---|---|---|---|
| 0 (blank) | 0.497 | 0.049 | 0.454 | 6633 |
| above 0 | 0.725 | 0.079 | 0.196 | 9465 |

## Bundle checks

0 error(s), 1 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `meta_license_unknown`: The license is None (unknown or missing) for ["DrivenData's own GitHub repository of winning solutions, folder data/"]. (hint: Record the license if one exists — downstream users need it to redistribute the data.)
- **info** `dataset_conflicting_duplicate_rows`: 2 row(s) (0.0%) share all features with another row but carry a different target. (hint: Either the rows differ in a dropped column, or the label is noisy — this caps the achievable score.)

Accepted on purpose:

- `groups_test_groups_few`: Decided (Andrej, 2026-12-09, review issue 4 c; 2026-12-12, issues 8 B and 9 B): the four mapping campaigns are the periods the visit date gives (2011 Feb-May, 2011 Jun-Dec, 2012, 2013), and whole campaigns are held out (leaf L-FORCED.groups); each fold tests one or two campaigns, 7,374 to 39,786 points, in three different groupings.
- `groups_largest_share_high`: Decided (Andrej, 2026-12-09, review issue 4 c; 2026-12-12, issue 8 B): 2013 is the largest campaign, 27,858 of 68,012 points (41.0%; it mapped ten regions); it is tested alone once (training on 59.0% of the points) and together with another campaign twice (41.5% and 48.2%).

## Data checks

### Feature summary

<details>
<summary>Show the table (31 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| scheme_name | category | 32982 | 48.49 | 2794 | K, Borehole, Chalinze wate, M, DANIDA, Government, Ngana water supplied scheme,… |
| installer | category | 5135 | 7.55 | 2293 | DWE, Government, RWE, DANIDA, Commu, KKKT, Hesawa, TCRS, Central government, CES |
| funder | category | 5099 | 7.5 | 2032 | Government Of Tanzania, Danida, Hesawa, World Bank, Rwssp, Kkkt, World Vision, … |
| scheme_management | category | 4454 | 6.55 | 11 | VWC, WUG, Water authority, WUA, Water Board, Parastatal, Company, Private opera… |
| public_meeting | category | 3772 | 5.55 | 2 | Yes, No |
| permit | category | 3462 | 5.09 | 2 | Yes, No |
| subvillage | category | 443 | 0.65 | 20679 | Shuleni, Majengo, Madukani, Kati, Mtakuja, Sokoni, Muungano, Mbuyuni, M, Songam… |
| basin | category | 0 | 0 | 9 | Lake Victoria, Pangani, Rufiji, Internal, Lake Tanganyika, Wami / Ruvu, Lake Ny… |
| region | category | 0 | 0 | 21 | Iringa, Shinyanga, Mbeya, Kilimanjaro, Morogoro, Kagera, Arusha, Mwanza, Kigoma… |
| region_code | category | 0 | 0 | 27 | 11, 17, 12, 3, 5, 18, 19, 2, 16, 10 |
| district_code | category | 0 | 0 | 20 | 1, 2, 3, 4, 5, 6, 7, 8, 30, 33 |
| lga | category | 0 | 0 | 125 | Njombe, Moshi Rural, Arusha Rural, Rungwe, Kilosa, Kasulu, Mbozi, Bariadi, Baga… |
| ward | category | 0 | 0 | 2097 | Igosi, Imalinyi, Siha Kati, Mdandu, Nduruma, Kitunda, Mishamo, Msindo, Chalinze… |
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
| campaign | category | 0 | 0 | 4 | 2013, 2011 Feb-May, 2011 Jun-Dec, 2012 |
| population | float64 | 32463 | 47.73 | 1103 | 200.0, 150.0, 250.0, 300.0, 50.0, 100.0, 500.0, 350.0, 120.0, 400.0 |
| construction_year | float64 | 23728 | 34.89 | 54 | 2010.0, 2008.0, 2009.0, 2000.0, 2007.0, 2006.0, 2011.0, 2003.0, 2004.0, 2012.0 |
| gps_height | float64 | 23473 | 34.51 | 2439 | -15.0, -16.0, -13.0, -14.0, 1290.0, -19.0, 303.0, -20.0, -18.0, 1332.0 |
| longitude | float64 | 1774 | 2.61 | 66187 | 32.9933, 32.9727, 32.967, 38.1805, 39.0889, 39.0991, 32.9565, 32.9367, 39.086, … |
| latitude | float64 | 1774 | 2.61 | 66186 | -8.9054, -2.5106, -2.5287, -2.5066, -6.9901, -3.8064, -6.9801, -2.4944, -3.842,… |
| num_private | int64 | 0 | 0 | 66 | 0, 6, 1, 8, 5, 32, 15, 45, 3, 93 |
| wpt_name | string | 2 | 0 | 43173 | NONE, SHULENI, ZAHANATI, MSIKITINI, KANISANI, SOKONI, OFISINI, BOMBANI, SCHOOL,… |

</details>

### Target distribution

| status_group | count | pct |
|---|---|---|
| functional | 36935 | 54.31 |
| non functional | 26160 | 38.46 |
| functional needs repair | 4917 | 7.23 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| gps_height | 44539 | 1009.34 | 610.919 | -90 | 2770 |
| longitude | 66238 | 35.1455 | 2.61883 | 29.6071 | 40.3452 |
| latitude | 66238 | -5.87854 | 2.81155 | -11.6494 | -0.998464 |
| num_private | 68012 | 0.468506 | 11.866 | 0 | 1776 |
| population | 35549 | 345.692 | 606.769 | 2 | 30500 |
| construction_year | 44284 | 1996.84 | 12.4626 | 1960 | 2013 |

### Categorical features

<details>
<summary>Show the table (116 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| basin | 1 | Lake Victoria | 11575 | 17.02 |
| basin | 2 | Pangani | 10295 | 15.14 |
| basin | 3 | Rufiji | 9029 | 13.28 |
| basin | 4 | Internal | 8885 | 13.06 |
| basin | 5 | Lake Tanganyika | 7473 | 10.99 |
| campaign | 1 | 2013 | 27858 | 40.96 |
| campaign | 2 | 2011 Feb-May | 20852 | 30.66 |
| campaign | 3 | 2011 Jun-Dec | 11928 | 17.54 |
| campaign | 4 | 2012 | 7374 | 10.84 |
| district_code | 1 | 1 | 13806 | 20.3 |
| district_code | 2 | 2 | 12781 | 18.79 |
| district_code | 3 | 3 | 11538 | 16.96 |
| district_code | 4 | 4 | 10427 | 15.33 |
| district_code | 5 | 5 | 4950 | 7.28 |
| extraction_type | 1 | gravity | 30440 | 44.76 |
| extraction_type | 2 | nira/tanira | 9344 | 13.74 |
| extraction_type | 3 | other | 7386 | 10.86 |
| extraction_type | 4 | submersible | 5519 | 8.11 |
| extraction_type | 5 | swn 80 | 4174 | 6.14 |
| extraction_type_class | 1 | gravity | 30440 | 44.76 |
| extraction_type_class | 2 | handpump | 18866 | 27.74 |
| extraction_type_class | 3 | other | 7386 | 10.86 |
| extraction_type_class | 4 | submersible | 7169 | 10.54 |
| extraction_type_class | 5 | motorpump | 3484 | 5.12 |
| extraction_type_group | 1 | gravity | 30440 | 44.76 |
| extraction_type_group | 2 | nira/tanira | 9344 | 13.74 |
| extraction_type_group | 3 | other | 7386 | 10.86 |
| extraction_type_group | 4 | submersible | 7169 | 10.54 |
| extraction_type_group | 5 | swn 80 | 4174 | 6.14 |
| funder | 1 | Government Of Tanzania | 10396 | 15.29 |
| funder | 2 | &lt;NA> | 5099 | 7.5 |
| funder | 3 | Danida | 3525 | 5.18 |
| funder | 4 | Hesawa | 2504 | 3.68 |
| funder | 5 | World Bank | 1572 | 2.31 |
| installer | 1 | DWE | 19870 | 29.22 |
| installer | 2 | &lt;NA> | 5135 | 7.55 |
| installer | 3 | Government | 2080 | 3.06 |
| installer | 4 | RWE | 1372 | 2.02 |
| installer | 5 | DANIDA | 1238 | 1.82 |
| lga | 1 | Njombe | 2864 | 4.21 |
| lga | 2 | Moshi Rural | 1465 | 2.15 |
| lga | 3 | Arusha Rural | 1388 | 2.04 |
| lga | 4 | Rungwe | 1267 | 1.86 |
| lga | 5 | Kilosa | 1242 | 1.83 |
| management | 1 | vwc | 46402 | 68.23 |
| management | 2 | wug | 7398 | 10.88 |
| management | 3 | water board | 3422 | 5.03 |
| management | 4 | wua | 2884 | 4.24 |
| management | 5 | private operator | 2299 | 3.38 |
| management_group | 1 | user-group | 60106 | 88.38 |
| management_group | 2 | commercial | 4230 | 6.22 |
| management_group | 3 | parastatal | 1957 | 2.88 |
| management_group | 4 | other | 1089 | 1.6 |
| management_group | 5 | unknown | 630 | 0.93 |
| payment | 1 | never pay | 28978 | 42.61 |
| payment | 2 | pay per bucket | 10459 | 15.38 |
| payment | 3 | pay monthly | 9593 | 14.1 |
| payment | 4 | unknown | 9228 | 13.57 |
| payment | 5 | pay when scheme fails | 4497 | 6.61 |
| permit | 1 | Yes | 44692 | 65.71 |

(56 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
