---
unique_name: pump_it_up_tanzania_water_points
name: 'Pump it Up: Data Mining the Water Table (Tanzania water points)'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- Non-IID (Grouped)
original_source: Other
year: '2015'
collection_period: 2011-2013 (31 rows dated 2002-2004)
domain: industry & manufacturing
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/
- https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/page/25/
- https://data.waterpointdata.org/
- https://github.com/drivendataorg/pump-it-up/tree/70c2e78aeecc2bf34983f687aa1163022b6f0c3c/data
- https://github.com/WorldBank-Transport/waterdash/blob/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json
v2_path: datasets/_dev/tabarena-v0pt2/pump_it_up_tanzania_water_points/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: DrivenData's long-running competition on the Tanzanian water-point register (59,400 labelled points, 39 mixed features, three status classes) with a stated maintenance use; quantity and water quality are read at the same visit as the status, and many columns are near copies.
- Source: DrivenData competition 7, "Pump it Up: Data Mining the Water Table" (https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/): "Using data from Taarifa and the Tanzanian Ministry of Water"; the About page: the data "comes from the Taarifa waterpoints dashboard, which aggregates data from the Tanzania Ministry of Water". As published (problem description, read): 39 features with one-line definitions (amount_tsh, date_recorded, funder, gps_height, installer, coordinates, wpt_name, num_private, basin, subvillage, region and its code, district code, lga, ward, population, public_meeting, recorded_by, scheme management and name, permit, construction_year, extraction type in three granularities, management, payment, water quality, quantity, source and waterpoint type in two or three); target status_group: functional, functional needs repair, non functional; 59,400 labelled and 14,850 test points per the run's Assessment (not on the pages read).
- Use case: "A smart understanding of which waterpoints will fail can improve maintenance operations and ensure that clean, potable water is available to communities across Tanzania" (competition summary): the water authority sends repair crews to the points likely broken or in need of repair; fit direct for triage between visits, approximate where the status was read at the same visit as the features; regime temporal by date_recorded (mostly 2011-2013 per the Assessment) or grouped by ward or LGA (SPLIT-3, to decide).
- Siblings and duplicates: none (grep: pump it up, waterpoint, DrivenData competition 7); the Water Point Data Exchange (https://data.waterpointdata.org/, 838k points reported to 2025 per the run's Assessment) is a larger relative from another source (PROV-4), not searched this round. External collections: none in our vocabulary.
- Better data: no new search; found through the gap scout for multiclass tasks (the Assessment names WPdx).
- Papers and pages: the DrivenData summary, problem description and About pages (read); the Taarifa dashboard.
- Metric: the leaderboard's classification rate (accuracy), from memory of the competition: the pages read do not show it (the rules say it "will be displayed on the Competition Website" and the leaderboard did not render), so to verify; a competition's metric on hard labels is kept (MET-4). Inputs: none.
- Risks for /add-dataset: quantity ("dry") and water quality are observed at the visit that records the status, a near-label for non functional (LEAK: drop, or keep with a note on the prediction point); near-identical column groups (extraction_type*, payment*, quantity*, source*, waterpoint_type*, region and region_code) to reduce (CLEAN); construction_year and gps_height of 0 as missing; high-cardinality funder, installer, wpt_name, subvillage and scheme_name; the test labels are not public, so only the 59,400 labelled rows ship.
- Priority: gap + (multiclass is thin), use case + (the competition names the maintenance decision), source + (a competition with a feature dictionary over a ministry's register), shape + (59,400 points, mixed types, dates and regions), risk - (same-visit quantity and quality columns).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for multiclass tasks.
- as published: 59,400 labelled water points x 39 features plus 14,850 unlabelled test points; date_recorded mostly 2011-2013, construction years from 1960; funder, installer, gps height, lat/lon, basin, region, ...; target: status_group: functional, functional needs repair, non functional; access: registration.
- Why: A real government register with a three-class status and a stated maintenance use case; known risks: redundant column pairs, and quantity/water quality are read at the same visit as the status (drop or justify). The WPdx global water-point exchange (838k points, report dates to 2025) is a larger relative, but its ...
- Adds: Multiclass with many high-cardinality categoricals, a temporal (recording date) and spatial grouping (region, LGA, ward); infrastructure maintenance in a low-income country

**Assessment (AI, 2026-11-29):** built from a public re-upload on the curator's call (Andrej, 2026-11-29: DrivenData's files need a login and its rules forbid redistribution; he chose to build from a re-upload anyway, the licence question stays open).
- Copy read: DrivenData's own GitHub repository drivendataorg/pump-it-up, folder data/ (commit 70c2e78a; the folder last changed 2017-01-15), downloaded 2026-11-29. training_values.csv (md5 7f81583401fcd17fd588208179f22441) and training_labels.csv (md5 743edfcd5364347eae58377a8788d54d) are byte-identical to the Wayback Machine's 2020-12-31 captures of DrivenData's original public S3 files (4910797b-....csv, 0bf8bc6e-....csv); 59,400 rows, id plus 39 features, labels 54.3% / 7.3% / 38.4%.
- Collection facts set from the data: `Survey` (every row recorded_by GeoData Consultants Ltd, the national water-point mapping, region by region: most regions' points fall in one or two campaigns (Shinyanga and Mwanza span three years), e.g. all points of Dodoma, Iringa and Tanga dated 2011 but for a few dated 2004, all of Arusha, Kilimanjaro and Kigoma 2013); `Samples: Over Time` and `Time: Dated` (`date_recorded`, 2011-01 to 2013-12, 31 rows dated 2002-2004); no `Entities: Recur` (one row per point; 72 rows are exact copies of another row's features); collection period 2011-2013.
- Metric: the leaderboard states it, "Classification Rate ... the percentage of rows where the predicted class in the submission matches the actual class" (Wayback capture of the leaderboard, 2019-12-07); `accuracy` (MET-4).

CC (2026-11-29, Andrej): build it from a public re-upload of the competition files (chosen in chat over a permission
request, an open-alternative search and leaving it out); the licence question stays open in the review.

**Assessment (AI, 2026-11-29):** review panel (full): ship after changes (made: the water's quality, the outlet type and the visit date out of the features, the extraction columns kept with a measured note, blank zeros, a population of 1 and the organisations' placeholders set to missing, notes corrected); disputed: LEAK-38/LEAK-10 (extraction `other`), MET-4/MET-8 (accuracy or log loss), PROV-6 (which release of the register ships: issue 1, shared with `tanzania_rural_water_points_2015`'s issue 1); for the curator: issues 1-6. Priority 4: gap +, use case +, source +, shape +, risk - (a second release of the same register, one of the two goes; householders' names in `wpt_name`).

CC (2026-11-30, Andrej): this release keeps the task; `tanzania_rural_water_points_2015`, the Ministry's July 2015 release of the same register, is `No` / `Duplicate` of this one (review issue 1, A; with the sibling's issue 1, "Option A: Keep Pump it Up, this record Duplicate."). Note: "We keep this one, but would it actually be possible to construct a larger one based on all information we have?" (answered in issue 1; the choice is issue 7).

**Assessment (AI, 2026-11-30):** a larger dataset from what is public: the competition's unlabelled test set (14,850 points of the same 2011-2013 mapping) matches the July 2015 register by name and 0.01-degree cell for 9,851 points, 8,778 one to one (on the labelled set such matches agree on the label 99.86%); labelled from the register they would add 14.8% (about 68,100 points). Added to training on held-out districts (untuned LightGBM, 3 folds x 3 repeats, scored on the original rows), they lower log loss from 0.965 to 0.943 (9 of 9 folds) and leave accuracy at 0.650 against 0.647. The register's other 40,969 points lack the build and operation columns; its 2015-2016 file has no surviving copy (open.africa links to the dead statistics.go.tz portal); WPdx-Basic's about 28,300 Tanzanian points are NGO mappings of 2005-2010 with another label scheme. Open as issue 7.

CC (2026-12-01, Andrej): issue 7: the competition's unlabelled test points are added, labelled from the Ministry's July 2015 register (option B): "Option B: Add the recovered test points. If log loss improves this is clearly the same data for the same task from the same source. The competition likely also took it from the source we are now using." The register stays retired as a dataset of its own (`No` / `Duplicate` of this one, issue 1); here it is a second source that supplies only the label of the 8,778 added points.

**Assessment (AI, 2026-12-01):** issue 7 B applied. Of the 14,850 test points, 14,393 have coordinates and 8,778 match one register point one to one by upper-cased name and 0.01-degree cell; they take its `STATUS_GROUP`: 54.3% functional, 7.0% functional needs repair, 38.7% non functional (the labelled set 54.3 / 7.3 / 38.4%). None is an exact copy of another row, so the frame grows from 59,339 to 68,117 points (12.9% with a register label; 54.3 / 7.2 / 38.5%), 28 features plus the name, 125 districts. In the register, 176 of the added points are recorded as under construction and 105 share name and cell with a labelled point. On the shipped district folds (untuned LightGBM, 400 trees, 3 folds x 3 repeats, scored on the labelled rows), log loss 0.960 -> 0.943 (better on 9 of 9 folds) and accuracy 0.652 -> 0.652; `dataset check` 0 errors; task probe: LightGBM 0.670 accuracy against 0.542 for the majority class, no flags; leak probe: no single feature above 0.624.

CC (2026-12-01, Andrej): issue 2: the point names in `wpt_name` stay as published, householders' names included (option A, as implemented): "If the government published the names, there is obviously no law that forbids the use."

CC (2026-12-01, Andrej): the declared metric (log_loss) is checked, in place of the competition's classification rate (accuracy) (review issue 5, B: "Option B: log_loss."): the use case ranks points for repair crews by probability, and accuracy almost never predicts "functional needs repair".

CC (2026-12-01, Andrej): issue 6: the licence stays a note in the definition and an item of the release checklist (option A, as implemented).

**Assessment (AI, 2026-12-01):** issue 5 B applied: `Metric.from_context("log_loss")` with the competition's accuracy named as the overruled original. On the 9 shipped district splits (68,117 points, regularised LightGBM) accuracy 0.658 against 0.543 for the majority class, log loss 0.845 against 0.890 for the class priors; "functional needs repair" is predicted for 43 of 204,351 test points (recall 0.002, ROC AUC 0.61). `dataset check` 0 errors (warning: no licence on DrivenData's copy, as before); task probe: LightGBM log loss 0.760 against 0.885 for the dummy, better on 5 of 5 splits, no flags; leak probe: no feature alone above 0.624. Issue 3 answered: the extraction columns gain 0.049 log loss, about half on named pump types (0.027 on those points) and 15% on points whose pump the register records as stolen. Issue 4 answered: the split tree reaches `ForcedGroupedFromTemporal` on whole mapping campaigns, since the stationary-relation test reads not flat (2013: +0.049 log loss, SD 0.011). Both stay open.

CC (2026-12-01, Andrej): issue 3: the three extraction columns stay with the kept-on-purpose note (option a, as implemented): "Reply (a): Keep with the note".

**Assessment (AI, 2026-12-01):** issue 3 a applied. The kept-on-purpose bullet now gives the gain's split: 0.049 log loss in all, 0.027 on named pump types and 0.234 on `other` points; 73.3% of stolen pumps are `other`, and the stolen points carry 15% of the gain (about 0.008-0.012). No feature changes; `dataset check` rerun after the text change.

CC (2026-12-09, Andrej): the declared split (grouped on `campaign`, the four mapping campaigns of the visit date: 2011 Feb-May, 2011 Jun-Dec, 2012, 2013; 3 folds x 3 repeats) is checked, with the time basis `ForcedGroupedFromTemporal`, the leaf L-FORCED.periods (review issue 4, option c: "Reply (c): Whole campaigns, ForcedGroupedFromTemporal (the leaf)"): the use case reads forward, forward campaign windows would train on 31% to 59% of the points, and the stationary-relation test reads not flat (2012: +0.050 log loss from the earlier campaigns against as many points of the other campaigns, SD 0.006), so whole campaigns are held out; whole districts with `RetrospectiveFillIn` before. The warnings of four uneven groups (`groups_test_groups_few`, `groups_largest_share_high`: 2013 holds 41.0%) are accepted with that reason.

**Assessment (AI, 2026-12-09):** issue 4 c applied. `dataset check` 0 errors, 1 warning (no licence on DrivenData's copy, as before; the two group warnings accepted): 68,117 rows, 29 features plus the name (`lga` is an input now that it is no group; `campaign` is the group key, no input), 9 splits over 5 distinct training sides (2011 Feb-May is tested alone in every repeat), test folds of 7,385 to 39,847 points training on 41.5% to 89.2%. Regularised LightGBM log loss 0.846 (0.766 to 0.949) against 0.889 for the class priors, better on 8 of 9 folds; the fold holding out 2011 Jun-Dec and 2013 (41.5% training) scores 0.949 against 0.922; accuracy 0.641 against 0.540. Task probe: random forest 0.782 against 0.883 for the dummy, better on 5 of 5 splits, linear 0.882, no flags; group probe: ROC AUC 0.863 on random folds against 0.705 across campaigns.

CC (2026-12-12, Andrej): verdict ship ("pump it up can be shipped"); every review issue is resolved, the definition stays as built (three-class water-point status scored by log loss, 68,117 points, 30 features, the four mapping campaigns as groups, 3 folds x 3 repeats). The licence stays an item of the release checklist (issue 6, A).

## Review

**Outcome:** added. DrivenData's "Pump it Up" competition (2015) on the Tanzanian national water-point mapping of
2011-2013: is a rural water point functional, functional but in need of repair, or non functional; 68,117 points x 29
features plus the point's name as text (the competition's 59,339 labelled points and 8,778 of its unlabelled test
points, labelled from the Ministry's July 2015 register), whole mapping campaigns held out (four, by the visit date, 3 folds x 3 repeats, `ForcedGroupedFromTemporal`),
`log_loss` in place of the competition's classification rate. Built from DrivenData's own GitHub copy, byte-identical to the
competition's original files, on your call of 2026-11-29. The review panel recommends shipping after changes, and
they are made: validity: what the mapping visit read is out (the water's quantity and quality, the outlet type, the
visit date), the extraction columns stay with a measured note, and whole campaigns are held out, the split tree's leaf for a relation measured not flat; value: random forest
reaches log loss 0.782 against 0.883 for the dummy (regularised LightGBM 0.846 against 0.889 for the class priors,
better on 8 of 9 folds); quality: placeholders and
blank zeros set to missing. Decided: this release ships and the July 2015 register is its `Duplicate` (issue 1,
2026-11-30); the register's labels add the matched test points (issue 7), the names stay as published (2), the
metric is log loss (5), the licence stays a note (6) and the extraction columns stay with a measured note (3) (all
2026-12-01); whole campaigns with `ForcedGroupedFromTemporal` (4, 2026-12-09). Nothing open.
Weighed: a large real register with a named maintenance use (+) against an approximate fit (features and status from
one visit) and 13% of labels read from another release (-).

**Main points:** Nothing open. Settled: this release ships, the register is its `Duplicate` (1), the names stay as
published (2), the extraction columns stay with the note (3), whole mapping campaigns with `ForcedGroupedFromTemporal`
(4, c), log loss (5), the licence note (6), and 8,778 of the competition's test points added (7).
Verdict ship (2026-12-12).

**Record judgment:** valid. A government register with a three-class status and a maintenance use the competition
names; real data, tied to the source by md5. The fit is approximate: every feature was recorded at the visit that
records the status, so the register's description stands in for what a planner holds before the visit, and the
visit's own readings are dropped.

**Issues for Andrej:**

1. **Ship one of the two Tanzanian water-point releases, and which?**

   * **Problem:**
     - `tanzania_rural_water_points_2015` is the Ministry of Water's July 2015 release of the same water-point
       register with the same three-class label and actor: 39,395 of this dataset's 57,588 points with coordinates
       (68.4%) match one of its points by name and position, the labels agree on 97.2%, and on 34,072 points matched
       one to one they agree on 99.84%.
     - Two cuts of one dataset ship only when each gives a distinct task[^prov6], so two copies of one task would
       count twice in the benchmark.
     - This release keeps the inputs known before a visit (extraction type, management, payment, funder, installer,
       construction year and more), while the register has about 10 columns, mostly place.
   * **Background:**

     | | This dataset | `tanzania_rural_water_points_2015` |
     |---|---|---|
     | Points | 59,339 | 81,991 (about 27,500 more) |
     | Features after this review's drops | 28 + name: funder, installer, construction year, extraction, management, payment, permit, scheme, altitude, place, source, population | 10: place, name, source, population |
     | Publication | DrivenData's competition cut, online by February 2015 | the Ministry's register, July 2015 |
     | Licence | DrivenData's rules give the data for competition use only | the portal's terms allow reuse with attribution |

     The licence is no reason for a verdict by itself; it is a release note (issue 6)[^ev4].
   * **Effect on the task:** two copies of one task would count twice in the benchmark; the register alone is mostly
     a neighbour lookup (skill 0.273 over the class prior with its place columns, 0.035 without, under random folds).
   * **Experiments:** the pair test on the 34,017 matched points with one label (LightGBM, 5 folds x 2 seeds; log
     loss, lower is better / accuracy):

     | Split | Class prior | Register's inputs | This dataset's inputs (agreed drops) | Both |
     |---|---|---|---|---|
     | random points | 0.890 / 0.546 | 0.703 / 0.683 | 0.585 / 0.753 | 0.581 / 0.755 |
     | held-out districts | 0.893 / 0.545 | 0.953 / 0.550 | 0.796 / 0.658 | 0.834 / 0.657 |

     On the full register with tuned models, held-out districts reach log loss 0.853-0.856 against 0.875 for shuffled
     labels: a small but real signal.
   * **Consistency:** earlier pairs kept the larger release (ai4d_lab_tanzania_tourism_classification_challenge over
     the 2020 cut tanzania_tourism_prediction; nci_aids_antiviral_screen over the challenge cut hiva_agnostic), where
     the losing copy added nothing the task needed; here the smaller release carries the inputs that score the task,
     which sets the case apart.
   * **Panel:** the advocate makes this release canonical for its build and operation columns; the critic, who first
     argued for the larger release, conceded.
   * **Sibling:** `tanzania_rural_water_points_2015` asks the same question; decide once, the sibling's issue 1
     carries the same options.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep this dataset, the register `Duplicate` | the register's record goes `No` with `Duplicate` | the inputs that score the task; holds on new districts | competition terms forbid redistribution |
     | B | Keep the register, this dataset `Duplicate` | this record goes `No` with `Duplicate`, the folder is retired | open terms, more points | mostly a neighbour lookup; near the prior on new districts |
     | C | Keep both (implemented) | both folders built and shipped, decision open | none measured | one task counted twice |

   * **Recommendation:** A: the pair test favours this dataset's inputs on every fold of both splits; the licence
     goes into this dataset's release notes (issue 6). **Decision:** A, B or C?

   **Notes for the AI:** mark the same letter in both records. On A, the register's record gets `suggestion: 'No'`
   with `Duplicate`, a CC line naming this dataset, its folder removed from the working copy and a CHANGELOG entry;
   this record names the register as the duplicate in a CC line citing review issue 1, and issue 4's question on the
   sibling's split closes. On B, set `suggestion: 'No'` with the `Duplicate` marker naming
   `tanzania_rural_water_points_2015`, clear `v2_path`, remove the folder and add a CHANGELOG line and a CC line citing
   review issue 1. On C, a PROV-7 line in both records saying why the tasks are distinct.

   [^prov6]: **PROV-6** (Must): different versions or cuts of one underlying dataset are duplicates when neither adds
     a distinct task. **PROV-7** (Must): records that share a source but give different tasks are not duplicates.
     Precedent: tanzania_tourism_prediction became a `Duplicate` of ai4d_lab_tanzania at 97.9% label agreement
     (2026-11-05, Lennart).
   [^ev4]: **EV-4** (Must): a licence or redistribution terms are never evidence for a verdict.

   **Andrej (2026-11-30, ok):** We keep this one, but would it actually be possible to construct a larger one based on
   all information we have?

   **Resolved (2026-11-30, Andrej):** A, with the sibling's issue 1 (change, "Option A: Keep Pump it Up, this record
   Duplicate."): this dataset keeps the task, `tanzania_rural_water_points_2015` is `No` / `Duplicate` and its folder
   is removed; `dataset.py` here is unchanged; the CC line is in the comments.

   **Answer (AI, 2026-11-30):**
   * Asked: could a larger dataset be built from Pump it Up, the 2015 register and other public releases?
   * Checked what is public (2026-11-30):
     - Pump it Up's own unlabelled test set: 14,850 points of the same mapping (2011-2013), all 39 features, no
       label; in DrivenData's GitHub copy, under the competition's terms.
     - The Ministry's July 2015 register (the retired sibling): 86,945 points, the label, about 10 columns,
       mostly place; the portal's terms.
     - The register's 2015-2016 file: listed on open.africa, but its link points to the dead statistics.go.tz
       portal (no copy in the datastore, none found elsewhere). RUWASA's successor system publishes no point file.
     - WPdx-Basic, Tanzania (CC BY 4.0): about 28,300 points, NGO and WaterAid mappings of 2005-2010 (89 rows
       dated 2011-2013), another label scheme ("non-functional, dry season", "abandoned"); not the Ministry's
       register and years before this mapping.
   * Measured, matching by name and a 0.01-degree cell as in issue 1:

     | | Points | Matched to the register | Matched one to one |
     |---|---|---|---|
     | labelled set, with coordinates | 57,588 | 39,395 (labels agree 97.2%) | 34,716 (labels agree 99.86%) |
     | unlabelled test set, with coordinates | 14,393 | 9,851 | 8,778 |
     | register points matched by neither | 40,969 of 86,945 | | |

     The 8,778 test points matched one to one take the register's label: 54.3% functional, 38.7% non functional,
     7.0% in need of repair, the labelled set's mix (54.3 / 38.4 / 7.3%).
   * Does it help? The 8,778 points (after the definition's cleaning) added to training, scored only on the
     original labelled rows of held-out districts (untuned LightGBM, 400 trees, `wpt_name` and the date left out,
     3 district folds x 3 repeats; log loss lower is better):

     | Training rows | Train size, mean | Accuracy (SD) | Log loss (SD) |
     |---|---|---|---|
     | the labelled set (implemented) | 39,559 | 0.650 (0.014) | 0.965 (0.082) |
     | plus the 8,778 recovered test points | 45,411 | 0.647 (0.013) | 0.943 (0.072) |

     Log loss improves on 9 of 9 folds, by 0.022 on average; accuracy does not move.
   * What else does not add up: the register's 40,969 points that Pump it Up lacks carry none of its build and
     operation columns, which score the task (issue 1's pair test); joining them would leave about 20 columns
     missing on 41% of rows. WPdx's points are older and labelled differently.
   * So: one larger dataset is possible, about 68,100 points (+14.8%), by labelling Pump it Up's test set from the
     register; it is a join of two releases that no source published, and it gains little. Whether to build it is
     a new decision, issue 7.

   * Decided 2026-12-01 (issue 7, B): the 8,778 test points are added with the register's label; the register stays
     retired as a dataset and is a second source of this one.

2. **Keep the householders' names in the water-point names, replace them with a stable id, or drop the name column?**

   * **Problem:**
     - 35.9% of all points (21,326 of 59,359, counted before the last 22 copies were dropped) are named "KWA
       <name>" ("at <name>'s"), mostly a householder's name (KWA JOHN, KWA JUMA, KWA JOSEPH), and 10,604 (17.9%) carry
       two or more words after KWA, often a full name or MZEE plus a name.
     - Each such row sits at coordinates given to 8 decimals (about 1 mm), so the row places a named person's
       homestead; the sibling release of the same register raises the same question (40.5% of its names).
     - Personal names are hidden behind a stable id when they are personal[^clean4]; the government and DrivenData
       published them, which is why the builder passed the ethics check[^sel1].
   * **Background:** `wpt_name` ships as text (37,399 values; the rest are place words such as Shuleni "at the school"
     and Zahanati "dispensary", and `none` on 3,561 points). `scheme_name` (35 KWA values, mostly "KWA <place> WATER
     SUPPLY") and `subvillage` (133) hold almost none. 1,714 KWA names recur on more than one point (5,695 points),
     which a stable id keeps. The KWA points are 40.5% non functional against 37.3% for the other named points.
   * **Experiments:** untuned LightGBM (400 trees), the 9 shipped district splits, on the frame before its last 22 exact
     copies were dropped; the name enters as a category code;
     accuracy (higher is better) and log loss (lower is better):

     | Name column | Accuracy (SD) | Log loss |
     |---|---|---|
     | `wpt_name` as published (implemented) | 0.657 (0.007) | 0.807 |
     | KWA names replaced by a stable id | 0.656 (0.008) | 0.810 |
     | `wpt_name` dropped | 0.657 (0.011) | 0.812 |
     | `wpt_name` and `scheme_name` dropped | 0.655 (0.008) | 0.811 |
     | majority class / class priors | 0.543 (0.016) | 0.890 |

     The three name options differ by less than one standard deviation of the splits; the name adds nothing measurable
     to the model.
   * **Consistency:** the sibling `tanzania_rural_water_points_2015` replaced its names with a stable id after its
     panel (option B there); the two releases should get one answer.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the names as published (implemented) | `wpt_name` as text, 37,399 values | the source's own publication; the coordinates place the homestead with or without a name | ships householders' names next to their homesteads |
     | B | Replace the person part with a stable id | "KWA <name>" becomes "KWA <id>", the same name the same id | no personal names; keeps which points share a name; the placeholder levels (school, dispensary) stay | one more cleaning step; the id carries no meaning a reader can check |
     | C | Drop `wpt_name` | the point's name leaves the features | no names at all | loses the place words (school, mosque, market) too |

   * **Recommendation:** B: it removes the names at no measurable cost, follows the rule on personal names, and keeps
     what the column says about the point; A is defensible because the names are public. **Decision:** A, B or C?

   **Notes for the AI:** B: in `_clean`, upper-case and strip `wpt_name`, and replace the rest of a name that starts
   with the word `KWA` by a stable id from the sorted unique names (`"KWA " + str(i)`), as in the review's
   experiment; say so in a curation bullet with the share; rerun `dataset check` and the leak probes. C: drop
   `wpt_name` and remove it from `FeatureTypes.string`. Apply the same answer to the sibling's record through its own
   review.

   [^clean4]: **CLEAN-4** (Must): hide the names behind a stable id when they are personal, never behind a random one.
   [^sel1]: **SEL-1** (Must): a task with ethical concerns is out.

   **Andrej (2026-12-01, ok):** If the government published the names, there is obviously no law that forbids the use.

   **Resolved (2026-12-01, Andrej):** A, as implemented: `wpt_name` ships as published, householders' names included;
   `dataset.py` is unchanged; the CC line is in the comments. This departs from the rule on personal names, which asks
   for a stable id when names are personal[^clean4]; the fact named for the departure is that the Ministry and
   DrivenData published the names with the points. If it stands, the rule's Cases table needs the departure as an
   exception.

3. **Keep the three extraction columns, whose `other` level is partly the visit's view of the pump?**

   * **Problem:**
     - `extraction_type`, `_group` and `_class` share one `other` level (6,427 points, 80.8% non functional); 74% of
       those points also had an `other` outlet, the level that records stolen and broken hardware and is now dropped.
     - A field whose fill is shown to record the outcome goes; one whose timing cannot be tested, and that is graded
       rather than near-certain, stays with a note[^leak38].
     - After the drops, no group of at least 300 points reaches near-certainty (the highest is 85.8% non functional),
       and extraction `other` with a named outlet is graded, not a record of removed hardware.
   * **Experiments:** points matched to the Ministry's July 2015 register (38,301 with the same status), by its
     `HARDWARE_PROBLEM` field (mediator):

     | Group | Points | Pump stolen | Pump broken | No problem | Non functional |
     |---|---|---|---|---|---|
     | extraction and outlet both `other` | 3,111 | 34.2% | 30.0% | 17.0% | 88.0% |
     | extraction `other` only | 1,120 | 5.4% | 23.4% | 42.1% | 60.6% |
     | outlet `other` only | 1,135 | 1.1% | 5.0% | 30.9% | 64.8% |
     | neither | 32,935 | 0.9% | 8.9% | 64.6% | 33.5% |

     Untuned LightGBM, the 9 shipped splits, before this review's cleaning (mediator):

     | Features | Accuracy | Log loss |
     |---|---|---|
     | after the agreed drops (as built) | 0.658 | 0.808 |
     | also without the three extraction columns | 0.620 | 0.849 |
     | majority class / class priors | 0.543 | 0.890 |

   * **Consistency:** follows homesite (`PersonalField1`, graded on its own, kept); the outlet pair's drop follows the
     sibling, which drops the register's outlet field for the same mechanism.
   * **Panel:** the critic and the advocate agreed in advance that the columns stay with a note if the tree finds no
     near-certain group after the outlet drop; the mediator notes you may read the 74% overlap differently.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented) | the three columns stay; a `Potential leak, kept on purpose:` bullet gives the table | follows the rule's measured test; keeps the pump type, the strongest register field | some of the 0.038 they carry may be the visit's view |
     | B | Drop all three | 25 features plus the name | removes any visit reading of the pump | loses the pump type a planner holds; accuracy 0.620 |

   * **Recommendation:** A, the rule's own test keeps them. **Decision:** A or B?

   **Notes for the AI:** B: add the three columns to a drop tuple in `_clean`, remove them from `FeatureTypes`,
   rewrite the kept-on-purpose bullet as a drop and `fit_reason`; rerun `dataset check` and the task probes.

   [^leak38]: **LEAK-38** (Should, narrows LEAK-10): fields whose timing cannot be tested stay with a note; "when a
     conditional test measures the mechanism ... LEAK-10 applies and the field is dropped"; "dropping the fewest
     fields that remove every such group; a field graded on its own stays". **LEAK-10** (Must): missingness or a fill
     that encodes the outcome is out.

   **Andrej (2026-12-01, discuss):** How can we assess whether this is actually a leak or the gain of 0.038 is
   reasonable from these features for this task? What do you think?

   **Answer (AI, 2026-12-01):**
   * Asked: is what the three extraction columns add a leak (the visit writing `other` because it found the pump
     gone) or signal a planner holds (the pump type installed)?
   * Before the visit, the register holds the installed pump type, a fixed fact of construction. A leak needs the
     `other` level to be written at the visit when there is nothing left to name. So three tests, all on the current
     68,117 points:
     - what `other` records, against the July 2015 register's hardware field;
     - where the gain sits, on points with a named pump against `other` points;
     - the gain within strata of what the register found, so the stolen-pump channel is isolated.
   * What `other` records (labelled and added points matched one to one to the register with the same status):

     | Register's hardware problem | Points | Extraction `other` | Non functional, pump named | Non functional, `other` |
     |---|---|---|---|---|
     | none | 25,753 | 4.2% | 9.9% | 38.8% |
     | pump or engine stolen | 1,776 | 73.3% | 96.2% | 94.0% |
     | another problem (broken, under construction, ...) | 15,735 | 14.1% | 76.1% | 93.3% |

     Most stolen pumps are written `other`, so the channel exists. But `other` is also 38.8% non functional where the
     register found no hardware problem, against 9.9% for named pumps.
   * Where the gain sits: log loss without the three columns minus with them, on the 9 shipped district splits
     (regularised LightGBM, 500 trees; lower log loss is better):

     | Test points | Per split | Without the 3 columns | Shipped | Gain (SD) | Splits better | Share of the total gain |
     |---|---|---|---|---|---|---|
     | all | 22,706 | 0.895 | 0.845 | 0.049 (0.006) | 9 of 9 | 100% |
     | pump type named | 20,239 | 0.909 | 0.882 | 0.027 (0.010) | 9 of 9 | 49% |
     | pump type `other` | 2,466 | 0.773 | 0.539 | 0.234 (0.078) | 9 of 9 | 51% |
     | register: no hardware problem | 8,592 | 0.688 | 0.641 | 0.047 (0.035) | 8 of 9 | 36% |
     | register: pump or engine stolen | 592 | 0.712 | 0.422 | 0.290 (0.158) | 9 of 9 | 15% |
     | register: another problem | 5,247 | 1.245 | 1.225 | 0.021 (0.045) | 5 of 9 | 10% |

     The rest (39%) falls on points without a one-to-one register match. One `other` flag alone recovers 0.040 of
     the 0.049. Masking `other` as missing blocks nothing: the missing pattern is the level again (gain 0.052).
     Accuracy moves from 0.611 to 0.658; the 0.038 of the review was measured before the added points.
   * Found:
     - About half the gain comes from the named pump types (gravity 30% non functional, mono 58%, Nira 26%), which
       a planner holds. That is real signal.
     - The stolen-pump channel is real but small. Points the register records as stolen are 2.6% of the test
       points and carry 15% of the gain (0.008 log loss); scaled to the unmatched points, about 0.012.
     - Where the register found no hardware problem, the columns still gain 0.047 on 8 of 9 splits, so `other` is
       more than a record of removed hardware.
   * My view: mostly signal, with a bounded leak of about a quarter of the gain at most. No pre-visit test can
     remove it without losing the named types, because `other` is one shared level.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep with the note (implemented) | the three columns stay; the kept-on-purpose bullet gets these numbers | keeps the named pump types (half the gain, known before a visit); the leak is measured and bounded | about 0.008-0.012 of the 0.049 is the visit's finding |
     | b | Drop all three | 25 features plus the name; log loss 0.895 | no visit reading of the pump left | loses the pump type, about 0.037 of real signal |

   * **Recommendation:** a, with the bullet rewritten to give the stolen-pump share. **Decision:** a or b?

   **Andrej (2026-12-01, ok):** Reply (a): Keep with the note

   **Resolved (2026-12-01, Andrej):** a, as implemented: `extraction_type`, `extraction_type_group` and
   `extraction_type_class` stay as features. The kept-on-purpose bullet in `curation_comments` now gives this
   answer's numbers: 0.049 log loss in all, half on named pump types; 73.3% of stolen pumps are `other`, and those
   points carry 15% of the gain. No feature changes, so the counts are as before (68,117 points, 28 features plus the
   name); the CC line is in the comments.

4. **Hold out whole districts, though the competition scored random points?**

   * **Problem:**
     - The competition hid a random sample of points of the same mapping; the definition holds out whole districts
       (125 local government areas), for a planner estimating a district not yet checked.
     - That framing is ours: no source plans repairs for unchecked districts, and the competition's stated use reads
       forward ("which waterpoints will fail"), which one mapping cannot test.
     - A split the source prescribes is a claim to check against the task[^split5]; under random folds the score rests
       on a lookup of neighbours' status from the same visits.
   * **Experiments:** untuned LightGBM, accuracy, 3 folds (builder and split auditor, before this review's drops):

     | Split | Accuracy | Test points with a labelled point within 1 km |
     |---|---|---|
     | random points (the competition's) | 0.777 | 81% |
     | whole districts (implemented) | 0.666 | 0.3% |
     | whole regions (21) | 0.672 | |
     | four date windows | 0.686 | |

     On the district folds, dropping every place and date column changes accuracy by 0.007; under random folds they
     lift it from about 0.67 to 0.777.
   * **Consistency:** departs from testing and preferring the source's own split first[^split5]; what sets it apart is
     the measured neighbour lookup. The sibling ships random folds (`L-FORCED.random`); settle it in the sibling's own
     review if both survive issue 1.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Whole districts (implemented) | grouped 3 x 3 folds on `lga` | no neighbour lookup; steady folds; framing stated in `fit_reason` | our framing, not the source's |
     | B | Random points, the competition's | IID 3 x 3 folds | the source's split | scores a same-visit neighbour lookup no planner has |
     | C | Whole regions | 21 groups | a whole campaign held out | few, uneven groups (fold scores 0.63 to 0.71) |

   * **Recommendation:** A; every panel member accepts it. **Decision:** A, B or C?

   **Notes for the AI:** B: drop `grouping`, set `split_leaf = "L-FILL.random"` and the time basis to match; C:
   `Grouping(on="region")`; then `dataset check`, the group probes, `splits_comment` and `task_summary.split`.

   [^split5]: **SPLIT-5** (Must): the split a paper or a dataset page prescribes is a claim to check against the task
     design, not a fact. Source task first: economic_well_being issue 3 (Andrej, 2026-11-24).

   **Andrej (2026-12-01, discuss):** Does RetrospectiveFillIn really match for this use case with the available data
   or is it actually ForcedGroupedFromTemporal?

   **Answer (AI, 2026-12-01):** The split tree reaches `ForcedGroupedFromTemporal` on whole mapping campaigns, not
   `RetrospectiveFillIn`; which split ships?
   * **Problem:**
     - The mapping checked every district in 2011-2013, so no unchecked district lies inside what it covered; a
       planner meets the register's points later, and the competition's use ("which waterpoints will fail") looks
       forward.
     - Filling in needs a backward need[^s32], and the campaigns' later status is not flat across the mapping.
     - The tree has no leaf for districts under a forward use case: it holds out whole periods.
   * **Background:** the walk from the record's collection type, Survey[^tree]:
     - [SUR.meets]: the surveyed points at a later time, so the Order step. Read as "districts not yet mapped", their
       labels arrive later ([FILL.later] yes), which also leads to the Order step.
     - [ORDER.order]: yes, the visit date (`date_recorded`).
     - [ORDER.windows]: no. On the four campaigns, only 2013 keeps half the rows for training.
     - [ORDER.exception]: training down to 30% would give three windows; only you can allow it, so the walk answers no.
     - [FORCED.test]: not flat (table below).
     - [FORCED.periods]: yes. There are four campaigns (six groupings into 3 folds); a point has one row, and 96% of
       a district's points fall in one campaign. The leaf is L-FORCED.periods.

     | Campaign | Points | Main regions | Training share before it |
     |---|---|---|---|
     | 2011 Feb-May (and 37 rows of 2002-2004) | 20,885 | Iringa, Morogoro, Pwani, Tanga, Mbeya, Dodoma | |
     | 2011 Jun-Dec | 11,940 | Kagera, Mwanza, Mbeya, Rukwa | 31% |
     | 2012 | 7,385 | Shinyanga, Tabora, Mara | 48% |
     | 2013 | 27,907 | Kilimanjaro, Arusha, Kigoma, Ruvuma, Singida and 5 more | 59% |

   * **Experiments:** the stationary-relation test, run on the campaigns with whole districts drawn as the test half
     (regularised LightGBM, 5 seeds, log loss; no foundation model run):

     | Campaign | Trained on earlier campaigns | Trained on the campaign's own other districts | Class priors | Gap (SD) | Reading |
     |---|---|---|---|---|---|
     | 2013 | 0.918 | 0.869 | 0.902 | +0.049 (0.011) | not flat |
     | 2012 | 0.882 | 0.879 | 0.884 | +0.003 (0.012) | inconclusive |
     | 2011 Jun-Dec | 0.965 | 0.925 | 0.909 | +0.040 (0.028) | inconclusive |

     The same model under each split (log loss, lower is better; accuracy):

     | Split | Test points, mean | Log loss | Class priors | Accuracy |
     |---|---|---|---|---|
     | whole districts, 3 x 3 (implemented) | 22,706 | 0.844 | 0.890 | 0.658 |
     | whole campaigns, one held out at a time | 17,029 | 0.823 | 0.891 | 0.643 |
     | each campaign on the earlier ones | 15,744 | 0.895 | 0.910 | 0.649 |
     | random points, 3 x 3 | 22,706 | 0.587 | 0.889 | 0.752 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Whole districts, `RetrospectiveFillIn` (implemented) | the split and time basis as they are | no neighbour lookup; 125 groups, steady folds | claims a backward need the use case lacks; departs from the tree's leaf |
     | b | Whole districts, time basis `ForcedGroupedFromTemporal` | the same folds, the forced tag and the reading in the time basis | honest tag; steady folds | districts are no period, so it still departs from the leaf |
     | c | Whole campaigns, `ForcedGroupedFromTemporal` (the leaf) | grouped on four campaigns of the visit date, 3 folds over the six groupings | the tree's leaf; tests a change between campaigns, which the test shows matters | four uneven groups (7,385 to 27,907 points); a campaign is also a set of regions; trains on later campaigns too |
     | d | Campaign windows, with your exception | windows 2011 Jun-Dec, 2012, 2013 on the earlier campaigns | forward, as the use case | needs training down to 31%; three test windows only |

   * **Recommendation:** c, the leaf the walk reaches; b if you want to keep the district folds but drop a time basis
     the data does not support. **Decision:** a, b, c or d?

   [^s32]: **SPLIT-32** (Should): `RetrospectiveFillIn` needs a backward need; a one-moment release whose use case
     looks forward is forced (SPLIT-8), and whole periods held out are the only remedy where the relation is measured
     not flat.
   [^tree]: **SPLIT-36** (Should): a definition's split is decided by walking the split tree from the record's
     collection type; a departure from the leaf goes to a reviewer.

   **Andrej (2026-12-01, discuss):** Please measure the effect of a temporal campaign window split vs. grouped by
   campaign to measure if the relation might be stationary to additionally justify the ForcedGroupedFromTemporal

   **Answer (AI, 2026-12-01):** Campaign windows against whole campaigns at the same training size read not flat, so
   `ForcedGroupedFromTemporal` on campaigns stands; which split ships?
   * **Problem:**
     - Does a campaign's status follow from the earlier campaigns as well as from other campaigns of the same size?
       If so, the relation is flat and later data adds nothing beyond its size.
     - For 2012, the earlier campaigns score 0.050 log loss worse than as many points from all other campaigns (SD
       0.006 over 5 seeds), far above the test's floor of 0.001: not flat.
     - 2011 Jun-Dec cannot be read: there the size-matched model scores worse than the class priors. 2013 cannot be
       read either: it has no later campaign, so both trainings are the same rows.
   * **Experiments:** each campaign's own points are the test rows in every variant (regularised LightGBM, 500 trees,
     5 seeds, each seed redraws the size-matched sample; log loss with its SD, lower is better). The district split
     is scored out of fold on the same points, 3 repeats:

     | Campaign (test points) | Earlier campaigns, the window | Other campaigns, the window's size | All other campaigns | Districts (implemented) | Class priors |
     |---|---|---|---|---|---|
     | 2011 Feb-May (20,885) | | | 0.775 (0.001), 47,232 | 0.799 (0.006) | 0.850 |
     | 2011 Jun-Dec (11,940) | 0.977 (0.009), 20,885 | 0.954 (0.024) | 0.869 (0.003), 56,177 | 0.866 (0.011) | 0.911 |
     | 2012 (7,385) | 0.828 (0.003), 32,825 | 0.778 (0.003) | 0.766 (0.002), 60,732 | 0.811 (0.013) | 0.884 |
     | 2013 (27,907) | 0.886 (0.005), 40,210 | 0.887 (0.006) | 0.886 (0.005), 40,210 | 0.892 (0.016) | 0.920 |

     The window's training rows follow its log loss; the district split trains on about 45,400.

     | Campaign | Window minus size-matched others (SD) | Floor | Reading |
     |---|---|---|---|
     | 2011 Jun-Dec | +0.023 (0.028) | none: the size-matched model loses to the priors | inconclusive |
     | 2012 | +0.050 (0.006) | 0.001 | not flat |
     | 2013 | -0.001 (0.003) | | not testable (no later campaign) |

     For 2011 Jun-Dec, as many later points (20,885 from 2012-2013) instead of the earlier ones give 0.911 (0.015)
     against 0.977: later campaigns help more than earlier ones. The first test (whole districts drawn within the campaign) read 2013
     not flat at +0.049 (0.011).
   * **Effect on the split:**
     - A flat relation would have allowed `StationaryRelation`, which keeps whole districts. Neither test reads flat,
       so the walk stays at the not-flat branch.
     - That branch's leaf is L-FORCED.periods: whole campaigns held out, `ForcedGroupedFromTemporal`, as in the first
       answer. The groups leaf (L-FORCED.groups) is only for a flat or inconclusive reading.
     - Held out whole, a campaign scores 0.775-0.886, close to the district split (0.799-0.892) on the same points.
       Both are much harder than forward windows on 2011 Jun-Dec and 2012, which lose to the priors or come close.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Whole districts, `RetrospectiveFillIn` (implemented until 2026-12-09) | the split and time basis as they are | no neighbour lookup; 125 groups, steady folds | claims a backward need; not flat, so no stationary time basis fits either |
     | b | Whole districts, time basis `ForcedGroupedFromTemporal` | the same folds with the forced tag and this reading | honest tag; steady folds | districts are no period: departs from the leaf |
     | c | Whole campaigns, `ForcedGroupedFromTemporal` (the leaf) (implemented) | grouped on the four campaigns, 3 folds over the six groupings | the tree's leaf for a relation measured not flat | four uneven groups (7,385 to 27,907 points); trains on later campaigns too |
     | d | Campaign windows, with your exception | 2011 Jun-Dec, 2012 and 2013 on the earlier campaigns | forward, as the use case | training down to 31%; forward models lose to the priors on 2011 Jun-Dec |

   * **Recommendation:** c: the measurement rules out a stationary relation, and whole periods are the tree's remedy
     for that. **Decision:** a, b, c or d?

   **Andrej (2026-12-09, change):** Reply (c): Whole campaigns, ForcedGroupedFromTemporal (the leaf)

   **Resolved (2026-12-09, Andrej):** c: grouped on `campaign`, the four mapping campaigns of the visit date (2011
   Feb-May with the 37 points of 2002-2004, 2011 Jun-Dec, 2012, 2013), built in `_clean` as the group key only; 3
   folds x 3 repeats; time basis `ForcedGroupedFromTemporal` with the not-flat reading, `split_leaf`
   L-FORCED.periods. `lga` is an input now that it is no group (29 features plus the name). `dataset check`: 0
   errors, 1 warning (no licence on DrivenData's copy, as before); `groups_test_groups_few` and
   `groups_largest_share_high` (2013 holds 41.0%) accepted with the reason that the four campaigns are the periods
   the date gives. 9 folds over 5 distinct training sides (2011 Feb-May tested alone in every repeat), 7,385 to
   39,847 test points, training on 41.5% to 89.2%. Regularised LightGBM log loss 0.846 (0.766 to 0.949) against
   0.889 for the class priors, better on 8 of 9 folds; on the fold that holds out 2011 Jun-Dec and 2013 (41.5%
   training) it scores 0.949 against the priors' 0.922. Task probe: random forest 0.782 against 0.883 for the dummy
   (5 of 5 splits), linear 0.882, no flags. `fit_reason`, `splits_comment`, `task_summary` and the record's CC line
   ("the declared split (...) is checked") updated; figures of the district folds are dated as before 2026-12-09.

5. **Score with the competition's accuracy or with log loss?**

   * **Problem:**
     - The competition scored the classification rate (accuracy), verified on its archived leaderboard; a
       competition's metric is declared unless the measurements show it wrong for the use[^met4].
     - On unseen districts accuracy is maximised by almost never predicting "needs repair" (5 of 59,364 points out of
       fold, before this review's changes), so
       the score ranks models on a working / not working call, while the use case sends crews to the points most
       likely broken, a ranking.
     - An open-ended practice competition is the lesser-standing case in which the rule lets the probabilities win
       when the measurements favour them[^met8].
   * **Experiments:** untuned LightGBM, district splits (domain practitioner: 3 folds, before the drops; mediator: 9
     splits, after them):

     | Measure | LightGBM | Class priors |
     |---|---|---|
     | accuracy (9 splits, after the drops) | 0.658 | 0.543 |
     | log loss (9 splits, after the drops) | 0.808 | 0.890 |
     | recall of "needs repair" (3 folds) | 0.00 | |
     | ROC AUC of "needs repair" against the rest (3 folds) | 0.59 | |

   * **Panel:** the domain practitioner and the critic prefer log loss; the advocate keeps accuracy with the use case
     reworded to the competition's hard-label decision; the mediator calls both defensible.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accuracy (implemented) | the competition's metric stays; on this choice the use case is reworded to a hard label per point | the source's choice | "needs repair" barely counts |
     | B | `log_loss` | probabilities scored, the numbers above in the notes | all three classes and calibration on new districts scored; the sibling scores log loss | departs from the competition |

   * **Recommendation:** B, narrowly: the use case is a ranking and the competition is a practice one; A is as
     defensible. **Decision:** A or B?

   **Notes for the AI:** A: reword `use_case` to the competition's decision (a status label per point for the
   crew's list) and keep `Metric.source("accuracy", ...)`. B: `Metric.override("log_loss", ...)` (or the form the
   other overrides use) with the reason and the table in the metric bullet; rerun `dataset check` and the task probes.

   [^met4]: **MET-4** (Should): a competition's leaderboard metric is declared; it is overruled only on evidence that
     it is biased or wrong for the use case; the weight of a competition's choice follows its standing.
   [^met8]: **MET-8** (Should): for the same goal, prefer the probabilities.

   **Andrej (2026-12-01, change):** Option B: log_loss.

   **Resolved (2026-12-01, Andrej):** B: the metric is `log_loss`, declared from the task's context with the
   competition's accuracy named as the overruled original (`Metric.from_context`); the reason and the curation
   bullet give the measurement on the current data; no use-case rewording was needed.
   * On the 9 shipped district splits (68,117 points, regularised LightGBM):

     | Measure | LightGBM | Class priors / majority class |
     |---|---|---|
     | log loss | 0.845 | 0.890 |
     | accuracy | 0.658 | 0.543 |
     | "needs repair" predicted (of 204,351 test points) | 43 | |
     | recall of "needs repair" | 0.002 | |
     | ROC AUC of "needs repair" against the rest | 0.61 | |

   * Checks: `dataset check` 0 errors (warning: no licence on DrivenData's copy, as before); task probe on log loss:
     LightGBM 0.760 against 0.885 for the dummy, better on 5 of 5 splits, no flags; leak probe: no feature alone
     above 0.624 (`extraction_type`), all features 0.704, no exact feature copies across the folds.

6. **Keep the licence as a note, as the rules ask?**

   * **Problem:**
     - DrivenData's rules give the data "solely for the purpose and duration of the Competition" and forbid
       redistribution; DrivenData's own GitHub copy states no licence.
     - You kept the question open when you asked for the build (2026-11-29); the rules make terms a note in the record
       and an item of the release checklist, never the reason for a verdict[^ev4b].
   * **Background:** routes tried on 2026-11-27, before the build: DrivenData's data page needs a login; no OpenML
     copy; Taarifa's data link asks for a sign-in and its API does not answer; the NBS point files on open.africa
     state no licence and are a later snapshot; WPdx+ (CC BY-SA) holds about 20,000 NGO-mapped points, other data.
   * **Consistency:** otto, airqo (Zindi's "redistribution prohibited"), mercedes_benz and wisconsin shipped or kept
     the terms as a note.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | A note and a release-checklist item (implemented) | the `license` text states the terms; the release checks them | follows the rule and the precedents | the terms forbid redistribution |
     | B | A, and ask DrivenData for permission before a public release | a person writes to DrivenData | clean terms if they agree | depends on an answer |
     | C | Retire for the licence | `No` | no terms question left at release | against the rule that terms are never the reason |

   * **Recommendation:** A, or B if you want an answer before a release. **Decision:** A, B or C?

   **Notes for the AI:** B: a CC line naming who writes to DrivenData; nothing in the definition changes.

   [^ev4b]: **EV-4** (Must): "a no-redistribution rule is a one-line note in the record ..., never the reason for a
     `No`"; terms that bear on shipping are items of the release checklist.

   **Andrej (2026-12-01, ok):** As implemented (A).

   **Resolved (2026-12-01, Andrej):** A, as implemented: the `license` text states DrivenData's terms and the release
   checklist checks them; `dataset.py` is unchanged; the CC line is in the comments.

7. **Add the competition's unlabelled test points, labelled from the July 2015 register?**

   * **Problem:**
     - 8,778 of the competition's 14,850 unlabelled test points match a register point one to one by name and
       position; on the labelled set such matches agree on the label 99.86% of the time, so the register's label can
       stand in for the hidden one[^prov6c].
     - That would make the dataset 14.8% larger (about 68,100 points), but as a join of two releases that no source
       published: the features from the competition's file, the label from the Ministry's register.
   * **Background:** the test points come from the same mapping (dated 2011-2013, as the labelled set) and, matched,
     carry the same class mix. The rest of the register (40,969 points) lacks the build and operation columns, and
     the 2015-2016 register and WPdx add nothing usable (issue 1's answer).
   * **Effect on the task:** more training rows on held-out districts; a scored row's label would come from another
     release for 13% of the rows.
   * **Experiments:** untuned LightGBM (400 trees), 3 district folds x 3 repeats, scored only on the original
     labelled rows; accuracy higher is better, log loss lower is better:

     | Training rows | Accuracy (SD) | Log loss (SD) | Folds better in log loss |
     |---|---|---|---|
     | the labelled set (implemented) | 0.650 (0.014) | 0.965 (0.082) | |
     | plus 8,778 recovered test points | 0.647 (0.013) | 0.943 (0.072) | 9 of 9 |

   * **Consistency:** the review keeps to the source's release and its own preparation; no dataset so far was
     enlarged by labelling a competition's hidden test set from another release.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the labelled set (implemented) | 59,339 points, as published | the competition's release as it is; one source per row | the larger set is not used |
     | B | Add the recovered test points | read `test_values.csv`, match the register by name and 0.01-degree cell one to one, take its `STATUS_GROUP`, flag nothing in the features; about 68,100 points | 14.8% more rows; log loss better on every fold (0.022) | a join no source published; a second raw file under other terms (the register's portal terms); accuracy unchanged; 13% of labels read from another release |

   * **Recommendation:** A: the gain is small (0.022 log loss, no accuracy gain) and the larger set mixes two
     releases' provenance in one label column; B if you want the larger task. **Decision:** A or B?

   **Notes for the AI:** B: add the register's file as a second `Source` (the portal's terms, the pinned waterdash
   commit), read `test_values.csv` in `_load_raw`, match it one to one by upper-cased `wpt_name` and the
   0.01-degree cell, take the register's `STATUS_GROUP` lower-cased, keep the original rows first; say so in a
   curation bullet with the counts; rerun `dataset check`, the leak and the task probes, and update every count in
   `task_summary`, `curation_comments` and `splits_comment`.

   [^prov6c]: **PROV-6** (Must): different versions or cuts of one underlying dataset are duplicates when neither adds
     a distinct task; under B the retired register would supply only the label of the added rows.

   **Andrej (2026-12-01, change):** Option B: Add the recovered test points.

   If log loss improves this is clearly the same data for the same task from the same source. The competition likely
   also took it from the source we are now using.

   **Resolved (2026-12-01, Andrej):** B: the competition's test points that match the register one to one are added
   with the register's status.
   * `dataset.py`: a second `Source` (role `part`), the register's datastore dump at the pinned waterdash commit
     (64c18a1e) under the portal's terms; `test_values.csv` joins the DrivenData copy's files. `_load_raw` reads
     `test_values.csv`, keeps the points with coordinates (14,393 of 14,850), matches them by upper-cased `wpt_name`
     and 0.01-degree cell where the key occurs once on each side (8,778 points), takes the register's
     `STATUS_GROUP` lower-cased and appends them after the labelled rows; `_clean` is unchanged (none of the 8,778
     is an exact copy). A curation bullet gives the counts and your reason; every count in `task_summary`,
     `curation_comments` and the decision texts is redone on the 68,178 raw rows.
   * Data: 68,117 points (59,339 labelled + 8,778 added, 12.9% with a register label), 28 features plus the name,
     125 districts; classes 54.3% functional, 7.2% functional needs repair, 38.5% non functional (added points 54.3 /
     7.0 / 38.7%). 176 of the added points are under construction in the register and 105 share name and cell with
     a labelled point; both stay as matched.
   * The issue's experiment on the shipped district folds (untuned LightGBM, 400 trees, `wpt_name` left out, 3 folds
     x 3 repeats):

     | Training rows | Scored rows | Accuracy (SD) | Log loss (SD) |
     |---|---|---|---|
     | labelled only | labelled test rows | 0.652 (0.014) | 0.960 (0.113) |
     | plus the 8,778 added | labelled test rows | 0.652 (0.016) | 0.943 (0.106) |
     | labelled only | all test rows | 0.652 (0.013) | 0.958 (0.108) |
     | plus the 8,778 added | all test rows | 0.653 (0.014) | 0.941 (0.102) |
     | class priors | labelled test rows | 0.543 | 0.891 |

     Log loss improves on 9 of 9 folds, accuracy on 6 of 9; this untuned model's log loss stays above the priors'
     (it overfits), while the task probe's LightGBM reaches 0.760.
   * Checks: `dataset check` 0 errors (warnings: no licence on DrivenData's copy, as before); task probe: best family
     0.670 accuracy against 0.542 for the majority class on 5 of 9 splits, no flags; leak probe: no feature alone
     above 0.624 (`extraction_type`), all features 0.704, no exact feature copies across the folds; the depth-6 tree
     (leaves of at least 300) tops out at 85.6% non functional, the extraction columns carry 0.041 accuracy (0.653
     against 0.612).
   * The register stays retired as a dataset of its own (issue 1); it is a source of labels here, and the
     record's comments say so.

**Review panel:** ship after changes (mediator), once issue 1 names this release canonical. Claim
audit: about 30 claims, all data claims hold to the digit; uniqueness refuted (the sibling release), the water-quality
cost understated (0.006, not 0.003), a second conflicting pair, the smallest test class 1,125 (fixed). Blind review:
include with changes; main concerns the redistribution terms and the visit readings. Task gamer: no exploit above
+0.005. Debate: agreed on the drops of the water readings, the outlet type and the visit date, the cleaning, the
district split and the licence as a note; disputed: the extraction columns (issue 3) and the metric (issue 5).

<details><summary>Mediator</summary>

**Mediator: pump_it_up_tanzania_water_points (2026-11-29)**

**Judgment record**

```text
Verdict: ship after changes, once the PROV-6 cross item names this release canonical.
Validity: LEAK-10 fixed: quantity dropped (done); water_quality, quality_group, date_recorded (as a feature),
waterpoint_type, waterpoint_type_group to drop (agreed by both sides). LEAK-38 on the extraction columns: no group of
>= 300 points reaches near-certainty after those drops (max 85.8%), so they stay with a `Potential leak, kept on
purpose:` note (the rule's "a field graded on its own stays"). USE-1 holds, fit approximate. SPLIT-5 / SPLIT-36:
district hold-out, with the framing stated as ours. PROV-6 open: cross item with tanzania_rural_water_points_2015.
Value: TP-1 holds after the drops: 0.658 accuracy against 0.543 majority (9 shipped splits); rerun the probes.
Metric: accuracy (MET-4) or log_loss: curator's call.
Quality: CLEAN-10 fixes (amount_tsh 0, funder/installer placeholders, population 1) and corrected notes.
Procedure: EV-4: the licence is a note; the curator keeps his own question open.
```

**Decisive check (LEAK-38's measured clause)**

Depth-6 tree, leaves of at least 300 points, non functional against the rest, on all rows of the shipped data after
dropping `water_quality`, `quality_group`, `date_recorded`, `waterpoint_type`, `waterpoint_type_group`:

| Features | Highest leaf (points, non functional) | Leaves >= 95% | Top split |
|---|---|---|---|
| after the agreed drops | 6,432 points, 85.8% (4,882 of them extraction `other`) | 0 | `extraction_type_class` (importance 0.33) |
| also without the three extraction columns | 722 points, 94.0% | 0 | `amount_tsh` |

`extraction_type`, `_group` and `_class` share one `other` level (the same 6,427 rows), so dropping one of them
removes nothing. Matched to the Ministry register's `HARDWARE_PROBLEM` (38,301 points, same status; the critic's join),
split by which column is `other`:

| Group | Points | Pump stolen | Pump broken | No problem | Non functional |
|---|---|---|---|---|---|
| both `other` | 3,111 | 34.2% | 30.0% | 17.0% | 88.0% |
| extraction `other` only | 1,120 | 5.4% | 23.4% | 42.1% | 60.6% |
| outlet `other` only | 1,135 | 1.1% | 5.0% | 30.9% | 64.8% |
| neither | 32,935 | 0.9% | 8.9% | 64.6% | 33.5% |

Shipped splits (9), untuned LightGBM as the claim auditor's:

| Features | n | Accuracy | SD | Log loss |
|---|---|---|---|---|
| shipped | 33 | 0.668 | 0.008 | 0.796 |
| agreed drops | 28 | 0.658 | 0.009 | 0.808 |
| agreed drops, without extraction (3) | 25 | 0.620 | 0.012 | 0.849 |
| majority / class priors | 0 | 0.543 | 0.017 | 0.890 |

**What it settles.** The stolen-pump mechanism sits in the rows where both columns are `other`; the register's own
outlet field reads `OTHER` on 3,043 of those 3,111. With the outlet pair gone, no large group reaches near-certainty,
and extraction `other` on its own is graded: stolen pumps are 5.4% of its points, against 0.9%; 42% have no hardware
problem. Both sides agreed to this procedure in advance (critic's rebuttal: "If no group does, the extraction fields
stay with a note quoting this table"). LEAK-38: "dropping the fewest fields that remove every such group; a field
graded on its own stays". So the extraction columns stay, with a note. They still carry 0.038 accuracy, and 74% of
their `other` points are also `other` outlets, so the curator may read the note's numbers differently (issue 2).

**Changes to make now (no decision needed)**

All in `datasets/_dev/tabarena-v0pt2/pump_it_up_tanzania_water_points/dataset.py` unless named otherwise.

1. **Drop `water_quality`, `quality_group`, `waterpoint_type`, `waterpoint_type_group`** (LEAK-10 via LEAK-38's
   measured clause; agreed). Remove them from `FeatureTypes.categorical`. Replace the "water quality stays" `Decision`
   with "the water quality is dropped" (same crosstab). Rewrite the water-quality curation bullet as a drop: unknown
   1,876 points, 84.1% non functional; the sibling measured 68-96% within every source type. Add a bullet for the
   outlet pair with the `HARDWARE_PROBLEM` table above (both `other`: 34.2% stolen, 30.0% broken, 88.0% non
   functional; 3,043 of 3,111 `OTHER` in the register's outlet field).
2. **`date_recorded` out of the features** (time-column actor test; LEAK-10; agreed). Keep it as a non-feature
   column, as sdss_17 did (`feature=False`), so the dated time facts stay; otherwise drop it. Remove "the date of the
   record" from `TaskSummary.known`.
3. **Extraction columns stay with a note** (LEAK-38). Add a `Potential leak, kept on purpose:` bullet: `other` 6,427
   points, 80.8% non functional, 4,736 of them also `other` outlets; extraction `other` alone, matched: 5.4% stolen,
   23.4% broken, 42.1% no problem (0.9 / 8.9 / 64.6% elsewhere); no group of >= 300 points above 85.8% after the
   drops; they carry 0.038 accuracy; revisit if a codebook says `other` is written at the visit. Name them in
   `fit_reason` as kept (USE-8).
4. **`TaskSummary` text.** `known`: drop water quality and record date. `changes`: add the dropped visit readings.
   `fit_reason`: remove "the water's quality is still read at that visit"; add that "a district not yet checked" is
   our framing, not the source's (both sides; split auditor). Same sentence in `Grouping.definition`.
5. **Cleaning (CLEAN-10; agreed):** add `amount_tsh` to `ZERO_MEANS_MISSING` (100% zero in the same four regions,
   98.6% / 99.7% in Mwanza / Shinyanga), and say in its bullet that some zeros may mean no water; set `funder` and
   `installer` values `0`, `-`, `Unknown`, `unknown`, `Not Known`, `Not known`, `not known` to missing (777 rows
   `0`); set `population == 1` to missing (7,025 rows, 53.5% non functional, as the sibling does).
6. **Notes that do not match the data:** duplicates bullet: two conflicting pairs, one created by dropping `quantity`;
   `time_basis` and the record: "mostly one or two campaigns" (Shinyanga and Mwanza span three years); the builder's
   checklist P6 smallest test class 1,125 (not 1,255) and P5 uniqueness `concern` (the sibling exists); the
   publication `license` text states the terms only, without the 2026-11-29 process history.
7. **Rebuild and rerun** `dataset check` and the task probes on the changed definition (TP-1).

**Issues for the curator, ranked**

1. **Which release of the register ships (PROV-6, Must; PROV-7).** 39,395 of 57,588 points with coordinates (68.4%)
   match `tanzania_rural_water_points_2015`, labels agree 97.2%; same target, actor, classes. This release keeps
   funder, installer, construction year, extraction, management, payment, permit, scheme and altitude after the
   drops; the sibling has about 27,500 more points and 10 features. Both sides: a cross item; the advocate says this
   one canonical, the critic conceded. The licence cannot decide it (EV-4). Goes to issue 1, shared with the sibling's issue 1.
2. **Extraction `other` (LEAK-38, Should, against LEAK-10, Must).** The rule's tree test keeps them (max 85.8%); the
   join shows extraction `other` alone is graded. Against: they carry 0.038 accuracy and 74% of their `other` points
   are the stolen-pump rows the outlet pair marked. A: keep with the note (implemented by change 3, recommended). B:
   drop all three (0.620). Decide A or B.
3. **Metric (MET-4, Should; MET-8).** Accuracy is the competition's classification rate (verified). Against: on unseen
   districts the model almost never predicts "needs repair" (5 of 59,364); an open-ended practice competition is
   MET-4's lesser-standing case. After the drops LightGBM log loss is 0.808 against 0.890 for the priors. A: accuracy,
   `use_case` reworded to the competition's hard-label decision. B: `log_loss`. Either is defensible.
4. **Split framing (SPLIT-5, Must; source task first).** Both sides and the split auditor accept the district
   hold-out: under random folds 81% of test points have a labelled point within 1 km and place columns lift accuracy
   to 0.777, a lookup of neighbours' same-visit status. The precedent checker notes the source split was random and
   the sibling ships `L-FORCED.random`. The fact that sets this case apart is that SPLIT-5 check; confirm the district
   split, and settle the sibling's split in the same cross item if both survive.
5. **Licence (EV-4, Must).** Your CC keeps the question open; under EV-4 it is a note, so the open review issue's
   "retire for licence" option (C) should not stand as a recommendation. Confirm that the issue stays a
   release-checklist note.

**Agreed facts**

* `quantity` (dry: 6,246 points, 96.9% non functional) stays dropped.
* Water quality `unknown` is 84.1% non functional; dropping both quality columns costs 0.006 on the shipped splits.
* `date_recorded` is the date of the status visit; it costs 0.002.
* Outlet `other` records removed or broken hardware (join above); outlet pair dropped.
* The district split removes the neighbour lookup (0.3% of test points within 1 km); 125 districts, 39-43 per fold.
* No exploit above +0.005 (task gamer); no copies cross the split.
* Provenance: DrivenData's own repository, md5-identical to two Wayback captures of the original S3 files.

**Consistency with precedent**

* Quantity, water quality and outlet drops follow the sibling on the same register (`WATER_QUANTITY`,
  `WATER_QUALITY`, `WATERPOINT`) and LEAK-38's measured clause (kick, expresso_churn_prediction).
* Extraction kept as graded follows homesite (`PersonalField1`, graded alone, kept).
* Date as a non-feature follows sdss_17 (2026-11-12).
* The district split departs from source task first (economic_well_being, 2026-11-24); the fact that sets it apart is
  the measured neighbour lookup under random folds (issue 4).
* Licence as a note follows otto, mercedes_benz, airqo and wisconsin (EV-4).
* The pair decision follows tanzania_tourism_prediction / ai4d_lab_tanzania (97.9% agreement, one canonical).

</details>

<details><summary>Claim audit</summary>

**Claim auditor: pump_it_up_tanzania_water_points (2026-11-29)**

**Verdict:** the data claims hold almost to the digit. The definition is sound, with one exception: the record
overlaps another definition built the same day. The builder's uniqueness check marks this `pass`, but it rests on a
search from 2026-11-27. The sibling `tanzania_rural_water_points_2015` is now a v0.2 folder built from the same
Ministry register, and the licence issue does not offer it as an option. Three smaller claims are slightly off: the
smallest test class, the size of the water-quality gain, and the number of conflicting copies.

All tests ran on the raw files in the warehouse, the shipped `data.parquet` and the shipped `splits.parquet` (all 9
splits). Model:
the builder's regularised LightGBM, with `wpt_name` and `lga` left out (`lga` is the group column).

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 12 | Both files are byte-identical to the Wayback copies of the S3 originals | download_description, record | md5 of all four files | holds | all four md5 sums match (7f8158..., 743edf...); the Wayback CDX lists the S3 values file on 2020-11-07 and 2020-12-31 | PROV-13 |
| 11 | DrivenData's own repository; `data/` last changed by 0a30e02e on 2017-01-15; no licence | Source copy | `gh api` commits?path=data, repo licence | holds | 0a30e02e 2017-01-15T21:11Z; `license: null` | PROV-8 |
| 13 | The S3 URLs are the ones competitors' code reads | download_description | grep in aratik/WaterPumpsGBM.R at 70c2e78a | holds | lines 93 and 100 read the 4910797b and 0bf8bc6e URLs | PROV-8 |
| 9 | Year 2015; earliest Wayback capture 2015-02-06 | Source year | Wayback CDX | holds | first capture 20150206174455 | PROV-8 |
| 10 | Rules: "solely for the purpose and duration..." and "transmit, duplicate, publish, redistribute..." | publication licence | Wayback capture of the rules page (2020-10-31, the earliest) | holds | both phrases are verbatim on the page | PROV, EV-4 |
| 31 | Metric = classification rate, "percentage of rows where the predicted class ... matches the actual class" | `metric`, README | Wayback leaderboard 2019-12-07 | holds | the quote is verbatim; formula 1/N Σ I(y=ŷ), maximise | MET-4 |
| 31 | The metric can be computed on every fold | checklist P6 | class counts and the majority class per shipped test fold | holds | every fold has all 3 classes; majority-class accuracy 0.513-0.566 | MET-2 |
| P6 | "smallest class 1,255 rows in a test fold" | checklist | all 9 shipped splits | **refuted (minor)** | min is **1,125** (repeat 2, fold 0); 1,255 comes from the 5 splits the task probe used | MET-2 |
| 14 | 59,400 rows, id + 39 features; 54.3 / 7.3 / 38.4% | curation_comments | shape and value counts | holds | 59,400 x 40; 54.31 / 7.27 / 38.42% | - |
| 16 | `dry` 6,246 points (10.5%), 96.9% non functional; `quantity_group` an exact copy | comments, `SAME_VISIT_WATER_READINGS` | crosstab | holds | 6,052 / 6,246 = 0.9689; quantity_group == quantity on every row | LEAK-10, TP-4 |
| 16 | Label definition "non functional - the waterpoint is not operational" | comments | Wayback capture of page/25 (2019) | holds | verbatim | LEAK-10 |
| 17 | `unknown` water quality 1,876 points, 84% non functional | comments | crosstab | holds | 1,577 / 1,876 = 0.841; 1,004 of the 1,876 are `dry` and 587 have quantity `unknown` | LEAK-10 |
| 17 | Dropping `water_quality` and `quality_group` costs 0.003 accuracy | comments, issue 2 | same model on the **shipped** splits | **understated** | 0.668 → 0.662 (−0.006, all 9 splits); 0.665 → 0.656 (−0.009, repeat 0). 0.003 is from GroupKFold, not the shipped splits. Lower on 7 of 9 splits | LEAK-6 |
| 18 | `id` random (corr. with date 0.004); `recorded_by` constant; `payment_type` = `payment` renamed one to one | comments | correlations, uniques, crosstab | holds | Pearson 0.0036, Spearman 0.006; one value; crosstab is a perfect 7x7 diagonal | CLEAN |
| 19 | Blank GPS (longitude 0, latitude -2e-08): 1,812 points in Mwanza and Shinyanga | comments | count | holds | 1,812 (Shinyanga 1,005, Mwanza 807); every longitude of 0 is one of them | CLEAN-10 |
| 20 | Three columns are 0 for every point of Dodoma, Kagera, Mbeya and Tabora and for 88% / 97% of Mwanza and Shinyanga; 20,438 / 20,709 / 21,381 zeros; Dar and Pwani altitude under 1%; Iringa population 22% | comments, `ZERO_MEANS_MISSING` | zero shares by region | holds | exactly these figures (Dar 0.4%, Pwani 0.9%, Iringa 22.0%). Not mentioned: Tanga's altitude is 0 on 19.4% of points and Ruvuma's population on 17.7%. These are probably blanks too, so the cleaning is right | CLEAN-10 |
| 21 | `amount_tsh` 0 for 70% of points, 100% in the same regions; kept as published | comments | zero shares | holds | 70.1%; 100% in 4 regions, 98.6% / 99.7% in Mwanza / Shinyanga | CLEAN-10 |
| 22 | Shinyanga codes 11, 14, 17; funder 1,896, installer 2,145; coarser groupings merge levels, none an exact copy | comments | groupby | holds | Shinyanga [17, 14, 11]; 1,896 / 2,145; each coarse column is a function of the finer one with fewer levels | CLEAN |
| 23 | 31 points dated 2002/2004; 9 built after their recording year | comments | count | holds | 1 + 30 = 31; 9 | - |
| 24 | 72 rows in 35 sets of copies on the 39 features; one conflicting pair; 36 dropped; 59,364 remain | comments | duplicated() on raw and shipped data | holds, **incomplete** | 72 / 35 / 1 / 36 / 59,364 confirmed. Dropping `quantity` creates a **second** conflicting pair: two Mwanza rows, one `dry` + non functional, one `seasonal` + needs repair. Shipped data: 4 rows in 2 pairs share all features and differ in label | LEAK-19 |
| 25 | `wpt_name` 37,399 names | comments | nunique | holds | 37,399 | - |
| 27-28 | 125 LGAs; no LGA on both sides; districts of the same region on both sides | grouping | shipped splits | holds | 0 LGAs overlap in all 9 splits; 39-43 test LGAs; all, or all but one, of the test regions also appear in train | SPLIT-36 |
| 28 | In the competition's random test sample, every test point had checked neighbours in its ward | grouping.definition | `test_values.csv` wards against the labelled set | holds (99.9%, not "every") | test LGA in train 100%; ward 99.93% (10 of 14,850 points not) | SPLIT |
| hidden | Ward and scheme_name nest inside districts | builder report | groupby | holds, roughly | 88 of 2,092 ward names and 86 of 2,695 scheme names span more than one LGA (most likely the same name reused in another district); no LGA spans two regions | SPLIT |
| 29, 35 | Each region mapped in one or two campaigns; Dodoma, Iringa, Tanga 2011 (a few 2004); Arusha, Kilimanjaro, Kigoma 2013; dates 2011-01 to 2013-12 | time_basis, record | region x year | holds, with an exception | the named regions are as stated. Shinyanga spans 2011 (108), 2012 (3,252) and 2013 (1,618), and Mwanza spans 2011 / 2012 / 2013: three calendar years. Last date 2013-12-03 | time basis |
| implied | Every kept feature is known before the status is checked | TaskSummary.known | ablation on shipped splits | holds for the scored columns | `amount_tsh` = 0 gives 50.1% non functional vs 22.2% when nonzero (regions where it is not all-blank), and zeros are dry more often (13.1% vs 4.1%). Yet dropping it costs only 0.001 (0.668 → 0.668). `date_recorded` is the visit date, which a planner does not have before the visit; dropping it costs 0.002. Neither is a material leak | LEAK-10, LEAK-6 |
| implied | No status word in `wpt_name` | - | token rates | holds | no "broken" or "mbovu"; "dry" appears in 4 names | LEAK-10 |
| P5 | **Uniqueness: "no other record or definition"** (searched 2026-11-27) | checklist | grep records and v0.2 folders today | **refuted** | `tanzania_rural_water_points_2015` (record and v0.2 folder, built 2026-11-29) is the Ministry's July 2015 register, the register Pump it Up was drawn from. Its screening matches 39,395 of 57,588 Pump it Up rows with coordinates (68.4%) by name and 0.01° cell, with labels agreeing on 97.2% | PROV-4, PROV-6, PROV-7 |

**Refuted and untested claims, ranked**

1. **Uniqueness (PROV-4 / PROV-6, Must) does not hold.**
   * **What the record says:** the builder's report never mentions the sibling, and issue 1 (licence) does not offer it
     as an option. The builder's run folder already holds `open_alternatives.md` with this register ranked first.
   * **What it changes:** two definitions of one register can't both ship unless they give distinct tasks (PROV-7).
     There is one real difference: the sibling is a July 2015 snapshot with 47,000 more points, a later reading, an
     open-portal licence and fewer columns, and it uses a random split.
   * **Mildest remedy:** add an option to issue 1, "ship `tanzania_rural_water_points_2015` instead and retire this one
     as `Duplicate` (or for licence)". Also open a cross-dataset item that decides which of the two ships, or whether
     both do with distinct tasks under PROV-7.
2. **The cost of keeping water quality is understated (issues 2 and 17).** On the shipped splits, dropping
   `water_quality` and `quality_group` costs 0.006 on average (0.009 on the first repeat), not 0.003. That is still far
   below quantity's +0.050, so the recommendation stands. Remedy: correct the number in the curation note and in issue
   2, option C.
3. **A second conflicting pair.** Dropping `quantity` turns one Mwanza pair into a conflicting pair (one row `dry` and
   non functional, the other `seasonal` and needs repair). The data is fine. Remedy: the duplicates note should say
   "two conflicting pairs, one of them created by dropping quantity".
4. **"Smallest class 1,255" (checklist P6)** is 1,125 over all 9 splits. Cosmetic.
5. **"One or two campaigns" per region** (time basis) does not fit Shinyanga or Mwanza, which each span three calendar
   years. Remedy: "mostly one or two".
6. **Untested:** whether the competition's test sample and this labelled set are one random draw. Its dates run from
   2001-03-26, against 2002-10-14 here. This cannot be checked without the test labels.

**Checklist items marked pass with thin or stale evidence (standing in for the verifier)**

| Check | Builder | Finding |
|---|---|---|
| P5 Uniqueness | pass, "searched 2026-11-27" | **stale**: the sibling definition exists as of 2026-11-29 (see 1 above). Should be **concern** |
| P6 Metric | pass, "smallest class 1,255" | holds, but the figure covers 5 of the 9 splits; it is 1,125 over all 9 |
| P4 Irreversible / all-row leakage | pass, "none found" | no evidence given. I confirm: every cleaning step is row-wise (blanks, zeros to missing, flag mapping), and nothing is fitted on all rows |
| P4 Copies across the split | pass | holds; the 4 shipped rows that share features are 2 pairs, each pair in one LGA |
| proc Notes match the code | pass | mostly holds. The prediction-point bullet doesn't list `date_recorded` (TaskSummary.known does), and `num_private` (undocumented in the source; 98.6% zeros) is kept with no note |
| P1, P2, Real data, Target, Source, Damage and repair, Reproducibility, Worth benchmarking, Dtypes | pass | evidence present and reproduced where tested (md5, quotes, shapes, splits) |

**Scored ablation, shipped splits (accuracy, higher is better)**

| Features | First repeat (3 splits) | All 9 splits | SD over all 9 |
|---|---|---|---|
| shipped | 0.665 | 0.668 | 0.008 |
| − amount_tsh | 0.663 | 0.668 | 0.008 |
| − date_recorded | 0.660 | 0.666 | 0.011 |
| − amount_tsh, date_recorded | 0.662 | 0.667 | 0.011 |
| − water_quality, quality_group | 0.656 | 0.662 | 0.008 |
| majority class | 0.543 | 0.543 | 0.016 |

</details>

<details><summary>Column audit</summary>

**Column audit: pump_it_up_tanzania_water_points (2026-11-29)**

**Verdict:** columns mostly fine. No new certain leak. One open question carries real signal: the `other` level of
the pump and outlet types. Two cleaning gaps (the funder/installer `0`, and the region-wide zeros of `amount_tsh`)
follow the definition's own rule but were left out. `population` = 1 needs a ruling.

Evidence comes from the cleaned frame (59,364 rows, 34 features plus the group column `lga`) and the raw file. I also
ran an ablation: regularised LightGBM, as in the builder's split experiment, on the shipped district (`lga`) 3-fold
split, one seed. Shipped accuracy is 0.668 against a majority baseline of 0.543.

**Files**

| File | Read? | Reason |
|---|---|---|
| training_values.csv, training_labels.csv | yes | the labelled set |
| test_values.csv (14,850 rows) | no | no labels; the competition scored it privately |
| SubmissionFormat.csv | no | template only |

Nothing was left out without a reason.

**Column table**

"Same visit" means the value was recorded at the mapping visit that also records the status. The definition already
accepts this for every column (fit `approximate`). It only matters when the value is a reading of the point's
condition rather than a register property. The descriptions are DrivenData's.

| Column | Meaning (DrivenData) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| amount_tsh | "Total static head (amount water available to waterpoint)" | unclear: a design head, or the water found at the visit | float. 0 in 70% of rows; 100% of rows in Dodoma, Kagera, Mbeya, Tabora; 98.6% in Mwanza, 99.7% in Shinyanga. **Kept as 0.** | cleaning problem + question (problem 2) | CLEAN-10, USE-3 |
| date_recorded | "date the row was entered" | yes (visit date) | datetime. 31 rows dated 2002/2004 kept with a note | fine | - |
| funder | "Who funded the well" | yes | category, 1,896 levels. **`0` in 777 rows** (the same rows as installer `0`), plus `Not Known` 27, `Unknown` 4 | cleaning problem (problem 3) | CLEAN-10 |
| gps_height | "Altitude of the well" | yes | float, 0 set to missing. 1,496 negative values (min -90) on the coast (Pwani, Mtwara, Lindi, Dar es Salaam, Tanga): GPS altitude error, as published | fine | - |
| installer | "Organization that installed the well" | yes | category, 2,145 levels. **`0` in 777 rows**, plus `not known`/`Not known` 41, `Unknown`/`unknown` 4, `-` 3 | cleaning problem (problem 3) | CLEAN-10 |
| longitude, latitude | GPS coordinates | yes | float. Blank reading (0, -2e-08) set to missing (1,812 rows); nothing else impossible (lat -11.65 to -1.0) | fine | CLEAN-10 |
| wpt_name | "Name of the waterpoint if there is one" | yes | string. `none` in 3,561 rows (6%) means no name. Harmless as text | fine (optional: `none` to missing) | CLEAN-10 |
| num_private | no description | unknown | int. 0 in 98.7%, 757 non-zero rows (546 in Tanga) | fine, meaning undocumented | - |
| basin | water basin | yes | category, 9 | fine | - |
| subvillage | subvillage | yes | category, 19,287. Single letters and `1` as published | fine | - |
| region | region | yes | category, 21 | fine | - |
| region_code | coded region | yes | category, 27 codes; Lindi, Mtwara, Pwani and Shinyanga carry 3 codes each | fine (codes, not numbers; dtype probe flag answered) | CLEAN-14 |
| district_code | coded district | yes | category, 20 codes. 0 in 23 rows: an unknown code, harmless as a category | fine | CLEAN-14 |
| lga | district council | yes | category, 125. The group column; not a model input | fine | - |
| ward | ward | yes | category, 2,092. Nests inside `lga` | fine | - |
| population | "Population around the well" | yes as published | float, 0 set to missing. **1 in 7,025 rows (11.8%)**, non-functional 53.5% vs 34.5% for >1 | question (problem 4) | CLEAN-10, LEAK-39 |
| public_meeting | True/False, no description | yes | category Yes/No, 5.6% missing | fine | - |
| scheme_management | "Who operates the waterpoint" | yes | category, 11 levels, 6.5% missing. Agrees with `management` in 83% of rows: not a copy | fine | - |
| scheme_name | "Who operates the waterpoint" | yes | category, 2,695 levels, 48.5% missing. Single letters (K 682, M 400) and `none` 25 as published | fine | - |
| permit | "If the waterpoint is permitted" | yes | category Yes/No, 5.1% missing | fine | - |
| construction_year | year built | yes | float, 0 set to missing. 1960 has 102 rows vs 21 in 1961, likely a "1960 or earlier" bin. 9 rows built after the recording year | fine | - |
| extraction_type | "kind of extraction the waterpoint uses" | **`other` level: maybe a visit reading** | category, 18 | question (problem 1) | USE-3, LEAK-10 |
| extraction_type_group | coarser grouping | as above | merges 3 groups, differs on 2,469 rows; not a copy | fine as a grouping | CLEAN-5 |
| extraction_type_class | coarser grouping | as above | 7 levels | fine as a grouping | CLEAN-5 |
| management | "How the waterpoint is managed" | yes | category, 12 | fine | - |
| management_group | coarser grouping | yes | 5 levels | fine | CLEAN-5 |
| payment | "What the water costs" | partly: what users pay at the visit | category, 7. `never pay` 47.6% non-functional, `unknown` 51.5%, the paying levels 18-31% | fine with a note; the levels read like a property of the scheme | USE-3 |
| water_quality | "The quality of the water" | read at the visit | category, 8. `unknown` (1,873) 84% non-functional; 53.5% of these are `dry` in the raw `quantity`. Kept on purpose (builder) | agree with the builder's note | LEAK-10 |
| quality_group | coarser grouping | as above | merges `salty abandoned`/`fluoride abandoned` (356 rows) into salty/fluoride | fine | CLEAN-5 |
| source | "The source of the water" | yes | category, 10 | fine | - |
| source_type, source_class | coarser groupings | yes | 7 and 3 levels | fine | CLEAN-5 |
| waterpoint_type | "The kind of waterpoint" | **`other` level: maybe a visit reading** | category, 7 | question (problem 1) | USE-3, LEAK-10 |
| waterpoint_type_group | coarser grouping | as above | only merges `communal standpipe multiple` (6,099 rows) | fine as a grouping | CLEAN-5 |

Dropped by the builder, and correctly: `id`, `recorded_by` (constant), `payment_type` (renamed copy of `payment`:
0 levels merged either way), `quantity` and `quantity_group` (exact copy: 0 levels merged either way).

Groupings: every coarser column is a function of its finer one, with no row mapped to two levels, and none is an exact
copy. Dropping all seven coarser columns changes accuracy from 0.668 to 0.664. Keeping them as published is
consistent with CLEAN-5.

**Problems, ranked**

**1. The `other` pump and outlet type behaves like a reading of a broken point (question; USE-3, LEAK-10)**

* `extraction_type` = `other`: 6,427 rows, 80.8% non-functional. `waterpoint_type` = `other`: 6,377 rows, 82.2%
  non-functional. The base rate is 38.4%.
* The two coincide: 4,739 rows are `other` in both columns, out of 6,430 and 6,380. Every other level of either
  column is 14-58% non-functional.
* It holds inside every region. Within all 21 regions, `other` points are non-functional at 0.41-0.99, against
  0.19-0.55 for the rest of the same region.
* It is not the dry reading again. In the raw `quantity`, 40% of these points had `enough` water and 23% were `dry`.
* Reading: a pump and an outlet both unidentifiable at the visit fits removed or wrecked hardware. If so, the level
  records the point's condition, much like `dry`. Unlike `water_quality` = `unknown` (0.003 of accuracy), this level
  carries much of the signal:
  * The one rule "other → non functional, else functional" scores 0.624 accuracy, against a majority baseline of
    0.543 and the shipped model's 0.668.
  * Dropping the five extraction and waterpoint columns lowers accuracy from 0.668 to 0.624 (-0.043), close to the
    0.050 that `quantity` adds.
  * Setting `other` to missing would not remove the signal, since a tree reads missing as a level.
* No codebook says what `other` means, so this is not provable.
* Options:

  | | Option | Pro | Con |
  |---|---|---|---|
  | A | Keep as published, with a curation bullet beside the `water_quality` note | register property in most rows; the task keeps the pump type | a model may partly read "hardware gone" |
  | B | Drop the five columns | removes the possible visit reading | loses pump type, the strongest register field; -0.043 |
  | C | Keep, and ask DrivenData/Taarifa what `other` means | settles it | may never be answered |

  **Recommendation:** A, with the evidence in a bullet. A planner's register lists a pump type for most points, and
  whether "other" was written at installation or at the visit cannot be told from this data.

**2. `amount_tsh` zeros: blank regions left as 0, and possibly a visit reading (cleaning problem + question; CLEAN-10, USE-3)**

* The definition sets 0 to missing in `gps_height`, `construction_year` and `population` because whole regions hold
  only zeros. `amount_tsh` follows the same pattern in the same six regions: 100% zeros in Dodoma, Kagera, Mbeya and
  Tabora, 98.6% in Mwanza, 99.7% in Shinyanga. It is still kept as 0.
* In the 15 regions where it is recorded:
  * 0 rows are 50.1% non-functional, against 22.2% for rows above 0.
  * In the raw `quantity`, 79% of `dry` points read 0, against 47% of points with `enough` water.
  * So part of the zeros may record no water found, which would make them a visit reading.
* The column is weak: dropping it costs 0.002, and setting 0 to missing costs 0.002.
* **Mildest remedy:** set 0 to missing in `amount_tsh` as in the other three columns (consistent cleaning), and
  extend the curation bullet to say its zeros mix "not recorded" and possibly "no water". Dropping it is also cheap;
  that is the curator's call.

**3. `funder` and `installer` hold `0` as a placeholder (cleaning problem; CLEAN-10)**

* `0` appears in 777 rows of each column, the same rows. Other "unknown" spellings: `Not Known` 27 and `Unknown` 4
  in funder; `not known`/`Not known` 41, `Unknown`/`unknown` 4 and `-` 3 in installer.
* These rows are 42.3% non-functional, near the base rate, so this is no recording-by-class leak.
* Setting them to missing: 0.667 vs 0.668.
* **Remedy:** set these values to missing, and name them in the "Missing values" bullet. `No` (134 funder rows) is
  ambiguous and stays.

**4. `population` = 1 (question; CLEAN-10, LEAK-39)**

* 7,025 rows (11.8%) read exactly 1 person around a public water point, which is implausible as a count.
* They concentrate by region: 35% of Kilimanjaro's points, 36% of Tanga's, 33% of Singida's and Mtwara's.
* They are 53.5% non-functional, against 34.5% for population above 1. Within regions the gap is mostly the same way
  (Kilimanjaro 0.52 vs 0.22, Mtwara 0.87 vs 0.51, Singida 0.71 vs 0.33), but Tanga is reversed (0.36 vs 0.43).
* Either 1 is a placeholder for not counted, or it means "nobody uses it", which follows from a broken point.
* The missing-indicator probe cannot see this because 1 is not missing. Setting 1 to missing: 0.665 vs 0.668, so it
  carries little.
* **Recommendation:** set 1 to missing as a proxy (CLEAN-10), and add a note. Keeping it as published is defensible
  given the small effect.
* Related: the zeros of Iringa (1,164) and Ruvuma (467) in regions where population is recorded are only 24.8%
  non-functional. Setting them to missing is fine; they are not "nobody uses a broken point".

**5. Minor, no change needed**

* `wpt_name` `none` (3,561 rows) means "no name"; it is a text column, so this is harmless.
* `construction_year` 1960 looks like a bin.
* `gps_height` negatives on the coast are GPS error.
* `num_private` is undocumented.
* `district_code` 0 (23 rows) is an unknown code, already a category.

**Ablation (district 3-fold, LightGBM, accuracy)**

| Features | Accuracy | Folds |
|---|---|---|
| shipped | 0.668 | 0.671 0.656 0.677 |
| - extraction_type*, waterpoint_type* (5) | 0.624 | 0.635 0.613 0.626 |
| - amount_tsh | 0.666 | 0.670 0.652 0.676 |
| amount_tsh 0 → missing | 0.666 | 0.672 0.655 0.672 |
| population 1 → missing | 0.665 | 0.672 0.650 0.672 |
| funder/installer placeholders → missing | 0.667 | 0.674 0.657 0.671 |
| - coarser groupings (7) | 0.664 | 0.669 0.656 0.667 |
| rule: extraction or waterpoint `other` → non functional | 0.624 | (no fit) |
| majority class | 0.543 | |

</details>

<details><summary>Split audit</summary>

**Split audit: pump_it_up_tanzania_water_points**

**Verdict: right with notes.** Holding out whole districts (`lga`, L-FILL.whole) is a sound split. It removes the
neighbour lookup that makes a random split 0.11 easier, and it scores about the same as the coarser held-out-area
options (region, date windows), with steadier folds. The note is about the use case. The leaf depends on how
FILL.scattered is answered, and the source's own answer leads to L-FILL.random. The real deployment, a later status
of points already in the register, is something this data cannot test. That belongs in the curator's issue 3, not in
a change.

Evidence: shipped splits rebuilt from the definition (3 repeats x 3 folds, 59,364 rows); untuned LightGBM, accuracy,
repeat 0.

**The tree**

| Question | Answer from the data and source | Next |
|---|---|---|
| Collection type | `Survey`: one national water-point mapping by GeoData Consultants (`recorded_by` constant), region by region, 2011-2013 | SUR.meets |
| [SUR.meets] | The definition's use case covers points the mapping did not check, inside the area it covered | Fill-in step |
| [FILL.later] | no. The competition's unlabelled `test_values.csv` (14,850 points) is a random draw of the same mapping: years 48.7 / 11.2 / 40.0% vs 48.3 / 10.8 / 40.9% in training, region shares within 0.005, no district absent from training | FILL.scattered |
| [FILL.scattered] | **The answer depends on the reading.** Source: scattered (the competition hid random points). Definition: whole districts | see below |
| scattered → [FILL.units] | one row per water point (no coordinate twin spans districts; 72 exact copies dropped) → no | **L-FILL.random** (the source's split) |
| whole → [FILL.key] | `lga`: 125 districts, each in exactly one region | **L-FILL.whole** (shipped) |

The shipped leaf, `split_leaf`, the `splits_comment`, the `Grouping` and the time basis `RetrospectiveFillIn` all
agree. No leaf is forced and no question is left unanswered. The fork at FILL.scattered is the open decision.

**Findings, ranked**

**1. The use case behind each leaf (P3/P4; SPLIT-4, SPLIT-5, USE-10). For the curator, no change.**

* Neither reading has an exact real counterpart. Every point in the register got its status at the same visit that
  recorded its features. There is no real set of unchecked points scattered among checked ones (the competition's
  hidden 20% is an artefact of the competition), and no district the mapping skipped (all 21 mainland regions are
  present).
* The deployment the competition names ("which waterpoints will fail") is about the same, known points at a later
  date (USE-10, known entity). A model there would have each point's own earlier status and its neighbours' earlier
  statuses. It would not have the neighbours' statuses from the same moment.
* A random split hands the model exactly that same-moment status. Under random folds, 81% of test points have a
  labelled training point within 1 km (median 0.39 km), 11% within 100 m, and the 33 exact-coordinate twins agree on
  the label 100%. Under the district split, 0.3% are within 1 km (median 24.7 km).
* The random split's whole gain is this lookup. On the shipped district folds, dropping every place and date column
  (region, codes, lga, ward, subvillage, scheme, coordinates, basin, date) does not lower accuracy (0.668 against
  0.661 with them). Under random folds, these columns are what lifts accuracy from about 0.67 to 0.777.
* Reading: the source's split (L-FILL.random) is valid only for a use case that does not exist here, so the
  definition's departure from it holds (SPLIT-5). The district split is the closer and more conservative stand-in.
  "A district not yet checked" is a framing, not an observed situation, and the `fit: approximate` reason should keep
  saying so.

**2. The level of the held-out area: district, region or date (SPLIT-3). The district is supported.**

| Split (accuracy, LightGBM) | Mean | Per fold | Groups |
|---|---|---|---|
| random 3-fold (source) | 0.777 | 0.777 0.776 0.777 | - |
| district `lga`, shipped folds (repeat 0) | 0.661 | 0.657 0.660 0.666 | 125 |
| district `lga`, builder's GroupKFold | 0.666 | 0.675 0.645 0.678 | 125 |
| region | 0.672 | 0.707 0.681 0.628 | 21 |
| date windows (4) | 0.686 | 0.676 0.663 0.667 0.739 | - |

* The three held-out-area splits are within 0.025 of one another. The choice among them barely moves the score, while
  district folds are the steadiest (range 0.009 on the shipped folds, against 0.079 for region).
* The shipped folds are healthy: 39-43 test districts per fold, test shares 0.29-0.37, the largest district 4.2% of
  the rows. Class shares per fold are 51-57 / 6.5-8.3 / 36-41%, so every class is present. 3x3 matches SPLIT-33
  (a training side of about 40k rows, under 250,000).
* Date windows are mostly a region split under another name. Every region falls in one or two years (16 of 21 in a
  single year), and 82% of districts were recorded within 90 days (5-95% span). The first expanding window also
  trains on 48% of rows, under the SPLIT-14 floor. A temporal leaf in the tree's sense is not reached: no point has
  a later status.

**3. Near duplicates and hidden groups across folds (LEAK-19, LEAK-42). Nothing found.**

Share of test rows whose key value occurs in training (repeat 0, fold 0), shipped vs random:

| Key | Values | Values spanning >1 district | District split | Random |
|---|---|---|---|---|
| coordinates (5 decimals) | 57,517 | 0.000 | 0.000 | 0.002 |
| ward | 2,092 | 0.042 | 0.058 | 0.998 |
| scheme_name | 2,695 | 0.032 | 0.177 | 0.965 |
| subvillage | 19,287 | 0.102 | 0.320 | 0.782 |
| wpt_name | 37,399 | 0.068 | 0.383 | 0.410 |

* The values that cross districts are repeated names, not the same place. Ward and subvillage names recur
  (Mjini, Majengo), wpt_name values are generic ("Shuleni", "Zahanati"), and no coordinate is shared across districts.
* Test points 0.1-1 km from a training point score 0.765, but there are only 243 of them (0.4%). Points over 5 km
  away score 0.660. The border effect is negligible.
* The hidden-group probe's ward (+0.116) and scheme_name (+0.080) gaps are covered: both nest inside districts.

**4. `date_recorded` as a feature (LEAK-10, USE-3). Fine.**

* The date mainly encodes the campaign. Region purity given the recording year is high, but given the month it is
  only 0.35, because campaigns overlap.
* On the district folds, dropping `date_recorded` costs 0.002 (0.661 to 0.659). It carries no label signal of its own
  beyond the campaign. The 31 rows dated 2002-2004 are 19 of 30 non functional, too few to matter.
* The time probe's `time_column` flag is information only. The split is not temporal, and the raw order is flat
  (p 0.57).

**What would change the verdict**

* If the curator reads the use case as a later mapping round of new regions, date windows or a region split fit
  better. The scores are about the same (0.672-0.686), at the cost of 21 uneven groups or a window under the floor.
* If the curator takes the competition's task as published, use a random split (L-FILL.random). Accuracy rises 0.11
  through same-moment neighbour labels (finding 1). That calls for a `Potential leak, kept on purpose` note, not a
  silent switch.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: pump_it_up_tanzania_water_points**

Role played: a rural water-supply engineer (District Water Engineer's office, now RUWASA district office, or the
Ministry of Water) who decides which water points the repair crews visit first.

**Fit: approximate (agree with the definition).** One row is one point I would send a crew to, and the register
describes it much as my register does. But the status and every feature come from one mapping visit, and the visit
leaves marks in some kept columns. There is no later status either, so the data cannot test "which points will fail"
(USE-3, USE-8).

**Metric: partly.** Accuracy scores the competition, but under the shipped district split the model never predicts
"needs repair". The score then rewards a two-way working / not working call (MET-1, MET-6). I would choose `log_loss`
(MET-8); see gap 2.

**What I checked (shipped data, district splits of repeat 0, untuned LightGBM, 3 folds)**


| Measure | LightGBM | LightGBM, balanced class weights | Class priors |
|---|---|---|---|
| accuracy | 0.654 | 0.640 | 0.543 |
| log loss | 1.050 | 1.032 | 0.890 |
| balanced accuracy | 0.459 | 0.455 | |
| share of points predicted "needs repair" (true share 0.073) | 0.000 (5 of 59,364) | 0.001 | |
| recall: functional / needs repair / non functional | 0.80 / 0.00 / 0.58 | 0.74 / 0.00 / 0.63 | |
| ROC AUC, needs repair vs rest | 0.589 | 0.580 | |
| ROC AUC, not fully functional (needs repair or non functional) vs functional | 0.727 | 0.726 | |
| non-functional or needs-repair share among my top 30% of points | 0.726 (base 0.457) | 0.719 | |

The model calls 3,104 of the 4,314 "needs repair" points functional and 1,209 non functional. On a district the model
has not seen, "needs repair" is close to noise (AUC 0.59). The source data shows why. That class is 21% of the points
in Kigoma, 13% in Shinyanga, 1% in Pwani and 0% of 805 in Dar es Salaam, so it reads like the enumerator team's
judgement more than a property of the pump.

Same-visit marks in the kept columns (raw file, all 59,400 points):

| Column, level | Points | Non functional | What I read into it |
|---|---|---|---|
| `water_quality` unknown (kept, noted) | 1,876 | 84% | no water to sample at the visit |
| `extraction_type` other and `waterpoint_type` other | 4,671 | 90% (4,191) | a pump that is gone or can't be identified at the visit gets recorded as "other"; my register would name the pump that was installed |
| `extraction_type` other (all) | 6,430 | 81% | as above |
| `payment` never pay / unknown | 25,348 / 8,157 | 47% / 47% (vs 25-34% for the paying levels) | partly the tariff arrangement (a real register input: no fee, no repair fund), partly what users say about a point they no longer use |

**Answers as the engineer**

1. **Inputs at the moment I plan.** I have location, altitude, funder, installer, construction year, the pump and
   source type installed, the management body, the tariff, the permit and the design population. I would not have
   the quantity read at the visit (dropped, correct: `dry` is the label). I also would not have the "unknown" water
   quality or an "other" pump recorded because the pump was missing. **I am missing the input I always have: the
   point's last known status and when it was last repaired.** The previous mapping round or the last
   functionality-update form is how every district office ranks its visits. The data has none, because it is one
   mapping round. I would also have rainfall and the season, and how far the point is from a spare-parts supplier,
   but those are extras.
2. **Target.** I act on "does this point need a crew", meaning needs repair or non functional (46% of points). The
   split between the two does matter, because it decides a mechanic with spares versus a rehabilitation budget.
   However, "needs repair" is the enumerators' call and varies by region (0-21%). I want a probability per point so I
   can rank my list. A hard three-way label, of which one class is never predicted, is not useful to me.
3. **Row and test set.** One point is one visit, so the row matches my unit. Holding out whole districts matches a
   Ministry or RUWASA planner who works on a district whose register has not been updated, using the rest of the
   national mapping. That is a real but rarer case. My everyday case is my own district, where some wards are
   updated and others are not, which sits between the shipped split and random. Random points (the competition's
   split) give every test point checked neighbours in its own ward, and no planner has that for points they have
   not checked (0.777 vs 0.666 accuracy, builder's table). I agree with grouping by district (builder's issue 3,
   A). Grouping by ward would also mirror use but is milder. No split can test a later failure, because no later
   status exists.
4. **Would I use it?** I would use it as a first-pass ranking, nothing more. The top 30% of its list holds 73% broken
   or needing repair, against 46% at random. That beats visiting in register order, but I would distrust it in a
   new region: the region-held-out folds range from 0.63 to 0.71. I would also distrust anything that leans on
   "other" pump types or unknown quality, because those are what the enumerator saw at a broken point.
5. **Metric.** I would not pick a model by accuracy here. The leaderboard metric is MET-4's source metric, but this is
   a DrivenData practice competition, a source of lesser standing under MET-4's amendment. Our task also differs
   from the competition's: quantity is dropped and the split holds out districts (MET-10, "whether our task is
   still the source's"). Under that task the accuracy optimum is a two-class answer. `log_loss` (MET-8) scores the
   probabilities I would rank by and keeps "needs repair" in the score. It also tells models apart: the untuned
   LightGBM (1.050) is worse than the class priors (0.890) on unseen districts, so calibration under transfer is
   really tested. A ranking of not-fully-functional points (`roc_auc` on the merged class) matches my visit list
   even more closely, but it throws away the class the source defines. MET-9 gives no reason for precision-recall
   AUC.

**Gaps between the dataset and my decision, largest first**

1. **No previous status and no later status.** The status is the state on the visit day, read together with the
   features. The real task, ranking points before a round using their history, can't be built from one mapping.
   This is the reason the fit is approximate, and the record already states it (USE-8).
2. **Accuracy turns the task into a two-class one.** "Needs repair" (7.3%) gets 0.0 recall and adds nothing to the
   score. A model that predicted "needs repair" well enough to be useful would lose accuracy for it. Options:

   | | Option | Pro | Con |
   |---|---|---|---|
   | A | Keep `accuracy` (implemented, MET-4) | source's metric | scores a two-way call; "needs repair" ignored |
   | B | `log_loss` (MET-8) | scores the ranking probabilities, all three classes, and calibration on new districts | departs from a practice competition's metric |
   | C | Merge to a binary "needs a crew" target, `roc_auc` | closest to my visit list | redefines the source's classes (USE-5) |

   My recommendation is B. MET-4's amendment allows it for a competition of lesser standing, and the numbers above
   are the evidence it asks for.
3. **Visit artefacts in kept columns.** The "other" pump and water-point types (4,671 points, 90% non functional)
   are like the unknown water quality, and neither is named in the notes. Options: (A) keep them and name them in
   the notes as a kept potential leak, like `water_quality`, which leaves the fit unchanged (USE-8); (B) drop
   nothing more. I recommend A. Setting "other" to missing would also remove the genuine other pumps, which can't
   be told apart. I have not measured the score cost of these columns.
4. **"Needs repair" depends on the enumerator team** (0-21% by region). That adds label noise, but it does not
   change the task.

**What an expert would change**

Name the `extraction_type` / `waterpoint_type` "other" level as a visit artefact in the notes. Score with `log_loss`.
Keep the district hold-out. Add a sentence to the use case that the task ranks points without their history,
because the register's previous status is the input every district office has and this data does not.

**Sources**

- The competition's problem description and label definitions (DrivenData competition 7, through `dataset.py` and the
  archived leaderboard).
- Nyitambe, Water Point Mapping System governance case study, Tanzania rural water supply (UNU-FLORES):
  https://i.unu.edu/media/flores.unu.edu-en/news/2987/09-Nyitambe-Water-Point-Mapping-System-WPMS-Governance-and-Service-Delivery.-Case-Study-Tanzania-Rural-Water-Supply.pdf
- SEMA app and District Water Engineer dashboard (Development Gateway; ISPRS IJGI 2017):
  https://developmentgateway.org/blog/sensors-empowerment-and-accountability-tapping-water-resources-in-tanzania ,
  https://mdpi.com/2220-9964/6/10/316
- SNV Tanzania 2010, Karatu functionality by payment (function / function but need repair / not function):
  https://fr.ircwash.org/sites/default/files/SNVTanzania-2010-Water.pdf
- World Bank Reproducible Research Repository, Tanzania maintenance study: https://reproducibility.worldbank.org/catalog/485
- Rules: USE-1, USE-3, USE-5, USE-8; MET-1, MET-4, MET-6, MET-8, MET-9, MET-10.

</details>

<details><summary>Blind review</summary>

**Blind review: pump_it_up_tanzania_water_points**

Worked only from the clean room (`data.parquet`, `task.md`), the public source pages. No other file on the machine was opened.

**Verdict**

**Include with changes.** It is a real, well-known, large multiclass task with honest signal under a strict district-held-out split. But the redistribution terms of the DrivenData copy need clearing, and a few columns are recorded at the same visit as the status and depend on it.

**What the task is**

The Tanzanian Ministry of Water / Taarifa water-point registry, as served by DrivenData: "can improve maintenance operations and ensure that clean, potable water is available to communities across Tanzania". The user is a ministry, district water engineer or NGO. The decision is which water points to send a maintenance or inspection visit to when their current status is stale or unknown. It is a real use. The labels are the field status at the survey visit: functional, functional needs repair, or non functional. The surveys ran mostly in 2011-2013 (28,661 / 6,411 / 24,261 rows; 31 rows are from 2002/2004).

Prepared table: 59,364 rows (DrivenData train has 59,400, so 36 were dropped; I cannot see why), 35 features plus the target. Relative to the source, `id`, `recorded_by` (constant), `payment_type` (a duplicate of `payment`), `quantity` and `quantity_group` were removed. Zeros in `gps_height`, `population`, `construction_year` and the coordinates were turned into NaN. Classes: 32,237 / 22,813 / 4,314 (the repair class is 7.3%).

**Baseline (LightGBM, 400 trees, 3-fold, out-of-fold)**

| Setup | Acc | Bal. acc | AUC (OvR) | Log loss |
|---|---|---|---|---|
| Prior | 0.543 | 0.333 | 0.5 | 0.890 |
| lga-grouped, all features | 0.663 | 0.465 | 0.718 | 0.828 |
| random stratified, all features | 0.774 | 0.632 | 0.881 | 0.545 |
| lga-grouped, no location/date/name | 0.665 | 0.468 | 0.716 | 0.800 |
| lga-grouped, date only | 0.522 | 0.346 | 0.546 | 0.930 |
| lga-grouped, payment + water_quality + quality_group + amount_tsh only | 0.563 | 0.377 | 0.596 | 0.872 |
| lga-grouped, without those four | 0.646 | 0.450 | 0.697 | 0.846 |
| lga-grouped, hardware only (extraction, waterpoint type, source, construction year) | 0.622 | 0.432 | 0.663 | 0.853 |

The signal is real but modest under the grouped split. It is far from trivial, and the table is big enough to score.

**Concerns, most serious first**

1. **Licence / redistribution of the DrivenData copy.** The competition rules say "Participants must use the Data solely for the purpose and duration of the Competition" and forbid to "transmit, duplicate, publish, redistribute ... the Data to any party not participating in the Competition". No open data licence is stated on the competition page, page 25 or the GitHub repo (the repo holds winners' code plus the CSVs, with no LICENSE visible). The same Ministry data are said to be on WPDx (data.waterpointdata.org), which I believe is openly licensed, but I did not verify its licence or check whether this exact extract can be rebuilt from it. **Change:** confirm the WPDx licence and source the table from WPDx, or document the right to redistribute the DrivenData copy. Until then, treat this as a blocker for shipping.

2. **Columns recorded at the visit that depend on the status.**
   - `water_quality == "unknown"` (1,873 rows) is 84% non functional. You cannot sample water from a dead pump. The same mechanism is presumably why `quantity` ("dry") was dropped.
   - `payment == "unknown"` is 51.5% non functional (overall 38%).
   - `amount_tsh > 0` gives 22% non functional, against 45% when it is 0.

   The four columns together are only worth about 0.02 AUC under the grouped split, so this is not a big leak. It is still class-dependent recording of the same kind as `quantity`. **Change:** be consistent with the `quantity` decision. Either recode `water_quality` "unknown" (and probably `payment` "unknown") to missing or a merged level, or state why `quantity` goes and these stay. A record note about `amount_tsh` (static head, often 0 = not measured) would also help.

3. **Is the lga split the right stand-in?** Under the lga split, AUC is 0.718. Under a random split it is 0.881. Status rates vary hugely between districts: the functional share per lga ranges from 0 to 0.97 (SD 0.18), which looks partly like survey-team or district reporting effects. A ministry would normally score points in districts it already has surveyed points for, which supports a random or ward/subvillage-grouped split. "New district" is the conservative reading. I accept lga grouping as honest (spatial copies are real: 68 coordinate pairs are shared by more than one row, and neighbouring points share schemes and names), but the choice should be argued in the record.
   - Also: one lga (`Nyamagana`) has 1 row, and urban lgas have 21-93 rows. That is harmless for GroupKFold, but it is worth knowing.
   - Location features *hurt* slightly under this split (log loss 0.800 without location vs 0.828 with), as expected when whole districts are unseen.

4. **Time.** Status is a snapshot at `date_recorded`, and survey waves are regional, so date mostly encodes the survey campaign. Date alone carries no signal across lgas (AUC 0.546). Leaving it in is fine. The 31 rows from 2002/2004 are odd, though. There are also 9 rows with `construction_year` later than the recording year, which is implausible. **Change:** set those construction years to NaN; consider dropping or checking the 2002/2004 rows.

5. **Missing coordinates are regional.** The 1,777 missing lon/lat rows are all in Shinyanga (1,003) and Mwanza (774), and have 21.6% "needs repair" (overall 7.3%). This is a regional artefact, not a leak. Converting the zeros to NaN was right.

6. **Label noise and tiny class.** "functional needs repair" is 7% of rows and highly district-dependent (0 to 40% per lga). Balanced accuracy stays below 0.47 under the grouped split. The labels are known to be noisy (enumerator judgement). That is acceptable for a benchmark, but log loss or AUC would score it better than accuracy. 2 rows have identical features and different labels; that is negligible.

7. **Preparation details (minor).**
   - The high-cardinality text columns (`funder`, `installer` with spelling variants, `scheme_name`, `subvillage`, `ward`, `wpt_name` with 37k levels and "none" 3,561 times) are kept raw. That is fine as a realistic messy-categorical test. Note that `wpt_name` is typed as string, not category.
   - `num_private` is undocumented ("description is blank") and 99% zero. Consider dropping it.
   - The redundant hierarchies (`extraction_type`/`_group`/`_class`, `waterpoint_type`/`_group`, `source`/`_type`/`_class`, `management`/`_group`, `water_quality`/`quality_group`) are kept. That is harmless.

**Could not check**

- Why 36 source rows were dropped.
- The WPDx licence, and whether the data can be rebuilt from WPDx.
- Whether there is any training-weight column (task.md names none).
- Repeated-visit identity of the same physical water point across survey years: there is no id, and only 68 duplicate-coordinate groups.
- Whether 3x3 repeats with GroupKFold actually vary the training side (`task.md` does not say whether groups are shuffled per repeat).

</details>

<details><summary>Task gamer</summary>

**Task gamer: pump_it_up_tanzania_water_points**

**Verdict:** this task can barely be gamed. No exploit adds more than +0.005 accuracy. That is under one third of the per-split spread (SD about 0.015). The largest gain comes from register counts, which a deployed model would also have.

Setup: LightGBM with default settings (100 trees). Categorical columns go in as ordinal codes and `date_recorded` as days. Scores are the 9 shipped splits (grouped by `lga`), scored with `score.py`, accuracy. Majority class = 0.543.

**Exploits, ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (mean; per-split range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Value counts over all rows (train+test) of wpt_name, ward, subvillage+ward, funder, installer, scheme_name, coordinates | ablate.py | 0.6634 | 0.6687 | +0.005 (-0.006 to +0.009) | Yes: the register of the unchecked district exists before the check | none needed |
| 2 | The same plus date counts and within-lga date ranks/spans | attacks.py `trans` | 0.6634 | 0.6703 | +0.007 (-0.002 to +0.025) | Mostly. Counts per recording date assume the survey date is known | none, or drop `date_recorded` (see 4) |
| 3 | Format-only features (missing flags, `amount_tsh==0`, `population==1`, decimals, string case/length) added to the baseline | attacks.py `fmt_plus` | 0.6634 | 0.6668 | +0.003 (-0.000 to +0.011) | Yes (register artefacts) | none |
| 4 | `date_recorded` (baseline vs. dropped) and date parts + age | attacks.py `nodate`, `datefeat` | 0.6618 (no date) | 0.6634 / 0.6648 | +0.002 / +0.003 | Unclear. It is the survey date, the moment of the check. If the register date is known before the check, it is signal | optional: drop `date_recorded` |
| 5 | Combined (kNN + target encoding + counts + formats) | attacks.py `all` | 0.6634 | 0.6687 | +0.005 | — | — |

Noise: adding a random column moved the baseline by +0.0005 (0.6639). Per-split SD of the baseline is about 0.015.

**Flaws that hurt an honest model**

None found. Two honest extras did not beat the baseline:
- Labels of the 10 nearest training points from other lgas (spatial kNN): 0.6616.
- Out-of-lga target encoding of wpt_name/funder/installer/scheme_name/subvillage: 0.6682 (+0.005, inside the noise).

Together they scored 0.6641.

**Findings**

1. **Register counts over all rows (+0.005).** How often a waterpoint name, ward, funder or installer occurs in the full table adds a little. When the counts come from training rows only, the gain is +0.003 (0.6664). Only the test district's own rows add anything beyond that, and those rows are register entries that exist before any check. This is signal, not a flaw.
2. **Date-based counts and ranks (+0.003 on their own).** Counts per recording date and an lga's date span/rank encode the survey campaign. Campaigns line up with regions (2011: Iringa, Mbeya, Dodoma, Kagera...; 2013: Arusha, Kilimanjaro...; 2012: Shinyanga, Tabora, Mara), so `region` already carries most of this. Whether it counts as an exploit depends on one fact: is `date_recorded` the date of the status check itself? If it is, drop it. The cost to an honest model is 0.002.
3. **Formats.** Format features alone score 0.583, against 0.543 for the majority class. The signal is the missingness block in `gps_height`/`population`/`construction_year`. It is complete in Dodoma, Kagera, Mbeya and Tabora, and in most of Mwanza and Shinyanga, so it is a region proxy. `population==1` (7,025 rows; 53.5% non functional vs 36.4%) and `amount_tsh==0` (45% vs 22% non functional) also carry signal. These are properties of the register, so a deployed model has them. Added to the baseline they give +0.003.

**Attacks that found nothing**

- Row order: agreement of the next row's label is 0.451, against 0.448 expected by chance. There is no id column.
- Copies across the split: there are 68 groups of duplicated coordinates, and no coordinate pair spans two lgas. Since the split is by lga, no exact copies cross it.
- Train-vs-test classifier: AUC 1.0. This is expected, because `region`/`district_code`/`ward` identify the held-out lgas. It is not a leak.
- Weight: the task has none.
- Columns from after the prediction point: the source's strongest one, `quantity`/`quantity_group` ("dry" almost always means non functional), is not in the kit. Neither are `payment_type`, `recorded_by` or `id`. This explains why this kit scores 0.66, against roughly 0.82 on the original IID leaderboard (topepo/pump-it-up repository). No remaining column comes close to the full model on its own.
- Transforms over all rows: no standardised or ranked columns. Values look raw, with zeros turned into NaN in `gps_height`, `population`, `construction_year` and `longitude`.
- Lookup of rows in the published source (DrivenData training labels, waterpointdata.org): possible, as for any public dataset. Not ranked.
- Web search: I found no "leak" or "magic feature" threads for this competition. Write-ups name `quantity`, which the kit has removed.

**Not checked**

- Whether `date_recorded` is the check date or a separate register-entry date (decides finding 2).
- Tuned or larger models. All numbers use untuned LightGBM, and a stronger model may change the gains a little.
- The 36 rows dropped from the published 59,400.

</details>

<details><summary>Precedents</summary>

**Precedent check: pump_it_up_tanzania_water_points (2026-11-29)**

**Verdict:** four decisions follow precedent (quantity dropped, metric, cleaning, building from the re-upload). Four
depart from precedent with no fact recorded that sets this case apart: the overlap with the sibling
`tanzania_rural_water_points_2015`, `water_quality` kept, the district split, and the licence raised as an issue. One
more is borderline (`waterpoint_type`). Three of the departures are also differences from the sibling, which is
being built now from the same Ministry register with the same label. The two definitions should be settled together.

**Summary**

| # | Decision | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Same register as the sibling, both built | departs, no reason given (PROV-6) | tanzania_tourism_prediction → `Duplicate` of ai4d_lab_tanzania (2026-11-05, Lennart); hiva_agnostic / nci_aids_antiviral_screen (2026-11-02, Lennart); heart_disease merge |
| 2 | `water_quality`, `quality_group` kept with a note | departs, no reason given (LEAK-10, LEAK-38 measured clause) | sibling drops `WATER_QUALITY` (unknown level 84.5% not functional); kick, expresso_churn, TVA_RESTIT, `dooring_i` dropped once the fill was measured; LEAK-10 clause "a 'removing it changes no score' test alone is still no reason to keep" (2026-10-21) |
| 3 | `waterpoint_type` kept | borderline; differs from the sibling | sibling drops `WATERPOINT` under LEAK-38's near-certainty test |
| 4 | Split: whole districts (L-FILL.whole), not the competition's random split | departs, no reason given (source task first; use case over label) | economic_well_being issue 3 (2026-11-24, Andrej); ai4d_lab_tanzania kept forced (2026-11-05, Lennart; 2026-11-13, Andrej); the sibling's `L-FORCED.random` |
| 5 | `date_recorded` as an input | question (time-column actor test) | sdss_17 `feature=False` (2026-11-12, Andrej) |
| 6 | Licence raised as a curator issue | departs from EV-4 (Must); the curator asked for it in his CC | otto, pva_revenue, biogeographical_ancestry (Resolved 2026-11-10, Andrej), wisconsin (issue withdrawn under EV-4), airqo (shipped under Zindi's "redistribution prohibited") |
| 7 | `quantity`, `quantity_group` dropped | consistent | sibling drops `WATER_QUANTITY` (dry 96.6% not functional); LEAK-10; LEAK-38's measured clause (kick, expresso) |
| 8 | Metric `accuracy` (source) | consistent (MET-4) | hiva_agnostic balanced accuracy kept (2026-10-21); african_credit's F1 was overruled only because the host asked for probabilities and the F1 was gamed (2026-10-26) |
| 9 | Zeros to missing, 36 exact copies dropped, the conflicting pair kept | consistent | LEAK-19; CLEAN-10 and CLEAN-14 |

**Details**

**1. Overlap with the sibling (PROV-4, PROV-6, PROV-7).** The sibling's screening matched 39,395 of Pump it Up's
57,588 rows that have coordinates (68.4%) by name and 0.01-degree cell, and their labels agree on 97.2%. Both datasets
have the same target, the same actor and the same three classes. PROV-6 counts cuts of one dataset as duplicates
"even with added or dropped rows or columns" unless one adds a distinct task. The closest case is the two Zindi cuts
of the Tanzania tourism exit survey, where labels agreed on 97.9% of linked rows: one became canonical and the other
got a `No` / `Duplicate` record (2026-11-05, Lennart). In hiva/nci the release whose rows are more useful won. Neither
record has a duplicate decision yet. Under EV-4 the licence cannot decide which one enters, even though the curator's
CC on the sibling asks for "the open alternative". Distinguishing facts that are on the merits:

| | Pump it Up adds | The sibling adds |
|---|---|---|
| Features | funder, installer, construction year, gps height, extraction, management, payment, permit | none of these |
| Rows | none | about 27,500 more points; a 2015 extract |
| Time | `date_recorded` per point | no date per row |
| Source task | the competition's metric and split | none (fallback metric) |

**2. `water_quality` kept.** The definition keeps it because dropping it costs 0.003 accuracy. LEAK-10 (2026-10-21)
says that a "removing it changes no score" test alone is no reason to keep a column. LEAK-38 sends a field to LEAK-10
"when a conditional test measures the mechanism (the field's missingness or fill ... differs by outcome)". The
`unknown` level (1,876 points) is 84.1% non functional, against 18-50% for every read level. The sibling ran the
conditional test on the same register (unknown is 68-96% not functional within every source type, against 23-62%)
and dropped the column. Two definitions of one register should not differ here.

**3. `waterpoint_type`.** I ran LEAK-38's test: a depth-6 tree with leaves of at least 300 points, non functional
against the rest.
- On the raw columns without quantity, one group of 1,497 points is 98.1% non functional, and `waterpoint_type`
  makes the first split (importance 0.43).
- Without `waterpoint_type`, no group reaches 98% (the highest is 85.8%).
- On the shipped cleaning (zeros set to missing, copies dropped), the highest group is 3,711 `other` points at 94.6%.

`waterpoint_type = other` (6,380 points) is 82.2% non functional, and 88.4% where `extraction_type_class` is also
`other` (4,739 points). The sibling found its "OTHER" outlet recorded where the pump was broken or stolen (77% of
stolen pumps) and dropped it at 98.0-99.6%. Here the cleaned result is just under the threshold. This is a question,
not a finding. Matching the overlapping rows to the sibling's `HARDWARE_PROBLEM` would test the mechanism directly.

**4. Split.** The competition scored a random sample of the same mapping, and its stated use reads forward ("which
waterpoints will fail"). The definition reframes the task as filling in "a district whose status has not been
checked". No source states that use, and the walk answers [FILL.scattered] with "whole" on that reframing alone.
Precedents against it:
- Andrej, 2026-11-24 (economic_well_being): test the source's split first and prefer it when it is valid, over
  "something we made up".
- Andrej, 2026-11-13: a present-state label with a forward use case stays forced (ai4d_lab_tanzania).
- The sibling, on the same register and actor, ships `L-FORCED.random` / `ForcedIIDFromTemporal`.

The existing `L-FILL.whole` definitions group a recurring entity with many rows: base stations (5g), clients (STEG
fraud), producers (wine_world_cost). Here the group is an administrative area. A unit that does recur is the scheme:
2,695 schemes, 51.5% of points, and a hidden-group gap of +0.080. The gap size decides nothing (SPLIT-4, SPLIT-30).
The builder's own reason ("as the mapping did region by region") points to regions, not districts.

**5. `date_recorded`.** This is the date of the visit that records the label. The actor test (Andrej, 2026-11-12)
keeps a time column as an input only if the actor holds it when predicting. A planner of a district not yet checked
does not have that date. Under a random or forced reading the date describes the existing record.

**6. Licence.** Building the folder follows EV-4: shipped competition data with no-redistribution terms include
otto (Kaggle), mercedes_benz (Kaggle), airqo (Zindi, "redistribution to nonparticipants prohibited") and the other
Zindi sets. The terms are release-checklist items (otto's and pva's record judgments; biogeographical_ancestry,
Resolved 2026-11-10, Andrej). In wisconsin the licence issue was withdrawn as "no issue for the curator (EV-4)".
- Builder draft issue 1 (options A-D, including "retire for licence") departs from EV-4.
- The 2026-11-27 review issue 1 recommends C ("cannot ship in a public benchmark") and also departs from EV-4. It
  still has no `**Resolved**` line, though Andrej's CC of 2026-11-29 answers it.
- The `license` field text holds process history ("The curator chose to build from a public re-upload
  (2026-11-29); the licence question is open"). It should state only the terms.

The one fact here is that the curator himself asked to keep the question open. That is the first such request I
found, so it is not drift yet. The pair in point 1 is where EV-4 is most likely to come up again.

**8. Metric.** Accuracy follows MET-4. It would be the first `Metric.source("accuracy")` in v0.2. Covertype's
accuracy went to the fallback, but it came from a paper (MET-6), not a competition. MET-4's lesser-standing clause
(an open-ended DrivenData practice competition with no prize) allows a case-by-case call. Nothing in the data argues
for one: imbalance alone is no reason (MET-9). The definition's `use_case` ("sends crews first to the points likely
broken") describes a ranking. Rewording it to the competition's hard-label decision ("predict which pumps are
functional, which need some repairs, and which don't work at all") would remove the tension. The sibling's fallback
log loss is consistent (MET-11: the classification rate belongs to the competition).

**Reflection prompts**

**P1. Do Pump it Up and the Ministry register both enter, or is one a duplicate of the other?**

* **Problem:**
  - 68.4% of Pump it Up's points with coordinates match a sibling row, and the labels agree on 97.2%.
  - The two datasets have the same target, actor and classes.
  - The tourism cuts with 97.9% label agreement were made one canonical and one duplicate.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Pump it Up canonical; sibling `No` / `Duplicate` (fact: 8 more register columns, dates, the source task) | richer inputs; source metric and split | 27,500 fewer points |
  | b | Sibling canonical; Pump it Up `Duplicate` (fact: more and later points) | larger, later register | loses the build and operation columns and the dates; the licence must not be the reason (EV-4) |
  | c | Both, with a stated distinct task (PROV-7) | keeps both builds | same target and actor: no distinct task found so far |

* **Recommendation:** a, unless the curator sees a distinct task for the sibling.[^p6]

**P2. Drop `water_quality` and `quality_group` as the sibling does?**

* **Problem:**
  - The `unknown` level is 84.1% non functional: missingness that encodes the outcome, which the sibling measured
    within every source type.
  - The 0.003 score cost is no reason to keep the columns.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Drop both (as the sibling) | consistent with LEAK-10 and LEAK-38's measured clause | loses salty and fluoride levels |
  | b | Keep (implemented), with a fact that sets this case apart | durable source properties | no such fact recorded; the register is the same |

* **Recommendation:** a.[^p10]

**P3. Which split does the source's task support: random, forced, or whole districts?**

* **Problem:**
  - The competition split at random, with a forward-looking use.
  - The definition holds out districts for a use that no source states.
  - The sibling ships random with `ForcedIIDFromTemporal`.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Random, as the competition did; the time basis is read from the use case (forced if forward, as ai4d_lab_tanzania) | source task first; same as the sibling | test points have checked neighbours in their ward (0.777 against 0.666) |
  | b | Districts (implemented), with a source or practice fact that repairs are planned for unchecked districts | harder test | the use case is our own; departs from 2026-11-24 |
  | c | Schemes (L-FILL.unit) | the recurring unit with a shared network | covers only half the points; not the competition's split |

* **Recommendation:** a, unless a fact for b turns up.[^p-split]

[^p6]: **PROV-6** (Must): cuts of one dataset are duplicates unless one adds a distinct task. **PROV-7** (Must):
    the distinct task is stated. **EV-4** (Must): the licence is never the reason.
[^p10]: **LEAK-10** (Must): no missingness that encodes the outcome; a "removing it changes no score" test alone is
    no reason to keep. **LEAK-38** (Should): when a conditional test measures the mechanism, LEAK-10 applies.
[^p-split]: **SPLIT-36** and **SPLIT-19** (Should): the leaf decides, and the source's split fills it in where the
    source chose it for the use. **SPLIT-5** (Must): a prescribed split is a claim to check. Source task first
    (Andrej, 2026-11-24); use case over label (Andrej, 2026-11-13).

</details>

<details><summary>Advocate</summary>

**Advocate: pump_it_up_tanzania_water_points (opening brief, 2026-11-29)**

**Position: ship, after three small changes to the definition.** The task is real, its signal is honest under a
strict split, and the evidence agents found no leak that the definition cannot fix. Where they found real problems
(water quality, the visit date, the overlap with the Ministry register), the mildest remedy keeps the dataset. I
concede those points below rather than deny them.

**1. A real task, measured honestly, worth benchmarking (USE-1 Must, TP-1, P3 and P6)**

* **Evidence:**
  * The data claims hold almost to the digit. The claim auditor reproduced every md5, shape, label share and count;
    the misses are a 0.003 that should read 0.006, a 1,255 that should read 1,125, and one more conflicting pair.
  * The task gamer found no exploit above +0.005 accuracy, under one third of the per-split SD (0.015). The largest
    gain comes from register counts a deployed model would also have.
  * Row order, copies across the split, number format and missing indicators are all at chance. Under the shipped
    splits, 0% of test rows have a copy in train.
  * The shipped model scores 0.668 against 0.543 for the majority class (+0.125).
  * For the domain practitioner, the top 30% of its list holds 73% broken or needing repair, against a 46% base rate:
    "a first-pass ranking", fit approximate.
  * The blind reviewer, with none of our notes, says **include with changes**: "a real, well-known, large multiclass
    task with honest signal under a strict district-held-out split".
* **Why it outranks the objections:** none of the objections below is a validity failure that the definition cannot
  fix. A real task with a fixable leak is fixed and kept (principles, tension "a real task against a leak", P3 and P4).

**2. The visit readings: quantity stays dropped; concede water quality and the visit date (LEAK-10 Must, LEAK-38 Should)**

* **Agreed by all:** dropping `quantity` and `quantity_group` is right. `dry` is 96.9% non functional, which is what
  "not operational" means. The sibling drops its `WATER_QUANTITY` for the same reason.
* **Conceded, `water_quality` and `quality_group`:**
  * Their `unknown` level (1,876 points) is 84.1% non functional. In the same register, the sibling's conditional test
    finds it 68-96% non functional within every source type. Under LEAK-38's measured clause, that sends the field to
    LEAK-10, and the field is dropped. A "removing it changes no score" argument is no reason to keep it.
  * Fix: drop both columns, as the sibling does. The cost is 0.006 accuracy on the shipped splits (claim auditor),
    against the 0.050 that quantity carries.
* **Conceded, `date_recorded`:**
  * It is the date of the visit that records the label. A planner of a district not yet checked does not hold it
    (time-column actor test, Andrej 2026-11-12, sdss_17).
  * Fix: drop it, or keep it with `feature=False`. The cost is 0.002 (claim auditor, split auditor). The task gamer's
    date-rank attack (+0.003) goes with it.
* **Why this keeps the dataset:** these are definition fixes, the second rung of the remedy ladder. Together they cost
  less than 0.01 accuracy and leave about 0.12 of skill over the majority class.

**3. The `other` pump and outlet type: keep with a note, unless the matched register shows the mechanism (LEAK-38 Should)**

* **What was measured:**
  * `extraction_type` = other is 80.8% non functional and `waterpoint_type` = other 82.2%. 4,739 points carry both.
  * On the shipped data, LEAK-38's near-certainty test (a depth-6 tree, leaves of at least 300) finds at most 94.6%
    (3,711 `other` points; precedent checker). That is below the 98% at which the sibling and homesite dropped fields.
  * The column auditor found that 40% of these points had `enough` water in the raw quantity column. So the level is
    not the dry reading again.
* **The rule:** LEAK-38 keeps a field whose timing cannot be tested, with a `Potential leak, kept on purpose:` note.
  "A graded difference in rates is no such test."
* **What would make the fit worse:** dropping the five pump and outlet columns removes the strongest register field.
  The pump type is the first input the practitioner names. It costs 0.043, close to the quantity leak's own size.
* **Mildest remedy:** keep the columns and add the note (mechanism, 80.8% and 82.2%, the 94.6% tree group, revisit
  condition), naming them in `fit_reason` (USE-8). This changes no score.
* **What would decide it:** the 68% of points that match the sibling carry its `HARDWARE_PROBLEM`.
  * If the `other` points there are mostly stolen or broken pumps (the sibling found 77% of stolen pumps recorded
    `OTHER`), then `waterpoint_type` is a visit reading. It should go, with its group column, as in the sibling.
  * `extraction_type` can stay unless it fails the same test on its own.
  * The facts decide here (EV-1), not this brief.

**4. The district split is the right split; the competition's random split fails SPLIT-5's check (SPLIT-5 Must, SPLIT-36, P4 over P6)**

* **The source split fails SPLIT-5's check on the data:**
  * Under random folds, 81% of test points have a labelled training point within 1 km (median 0.39 km), and
    exact-coordinate twins agree 100%.
  * Under district folds, 0.3% do (median 24.7 km).
  * Under district folds, dropping every place and date column costs nothing (0.661 with them, 0.668 without). Under
    random folds, those columns are what lift accuracy from about 0.67 to 0.777.
  * So the random split's 0.11 is a lookup of neighbours' same-moment status. No actor has those statuses for points
    nobody has checked (split auditor, finding 1).
* **The source split loses under the rules:** SPLIT-19 says "where it differs from that leaf the leaf decides". "Source
  task first" (Andrej, 2026-11-24) prefers the source split *when it is valid*. It is not valid here. The tension
  "the right split against the score" says the split follows the application.
* **The level is supported:**
  * Region and date windows score within 0.025 of districts (0.672 and 0.686 against 0.666).
  * Districts give the steadiest folds (range 0.009 against 0.079 for region), with 125 groups and 39-43 test groups
    per fold.
  * Date windows are a region split under another name (16 of 21 regions fall in one year), and the first window
    trains on 48%, under the floor.
* **Conceded:** "a district not yet checked" is our framing, and the source states no such use. The `fit_reason`
  should say so (split auditor). A forced random reading (use case over label, ai4d_lab_tanzania) is the alternative
  the curator weighs at FILL.scattered, a question the tree marks for a person. I argue that it would ship the
  neighbour lookup as skill.

**5. Uniqueness: real overlap, and this release should be the canonical one (PROV-6 Must, PROV-7, EV-4 Must)**

* **Conceded:**
  * 39,395 of 57,588 points with coordinates (68.4%) match the Ministry's July 2015 register
    (`tanzania_rural_water_points_2015`), with 97.2% label agreement.
  * The target, actor and classes are the same.
  * PROV-6 counts added or dropped columns as no distinct task, so both cannot ship without a PROV-7 reason. The
    builder's "pass" on uniqueness is stale (claim auditor).
* **Why this one should be the canonical release, on the merits:**
  * Pump it Up holds the register's description of the point, which the sibling lacks: construction year, extraction
    type, management, payment, funder, installer, permit, scheme and altitude. These are the planning inputs the
    practitioner names ("location, altitude, funder, installer, construction year, the pump and source type, the
    management body, the tariff, the permit").
  * The sibling's inputs are location, name, source and population (its `known` text).
  * Pump it Up has a date per row, which lets the split be checked against time. The sibling has none.
  * Pump it Up has a source task with a declared metric. The sibling uses the fallback metric.
  * Precedent: hiva_agnostic / nci_aids_antiviral_screen kept the release whose rows carry the more useful
    information. tanzania_tourism kept one canonical cut at 97.9% agreement.
* **What the sibling has instead:** about 27,500 more points, some of them later readings. That is more rows of a
  thinner task. Here 59,364 rows already give a 40k training side (SPLIT-33).
* **Remedy:**
  * Open a cross-dataset item: Pump it Up canonical, the sibling `No` / `Duplicate` (precedent checker, option a),
    unless the curator sees a distinct task for the sibling.
  * Under EV-4 (Must), the open-portal licence cannot be the reason to prefer the sibling.

**6. The licence is a one-line note, not a reason to hold the dataset back (EV-4 Must)**

* **The rule:** EV-4 says a no-redistribution rule "is a one-line note in the record ... never the reason for a `No`".
  It is not an issue for the curator either. Precedents shipped under such terms: otto and mercedes_benz (Kaggle),
  airqo (Zindi, "redistribution to nonparticipants prohibited"). The licence issue was withdrawn in wisconsin under
  EV-4.
* **Against the other reports:** the blind reviewer's "blocker" comes from an agent that knows no rules. The builder's
  option D (retire for licence) departs from a Must.
* **Provenance is as strong as it gets for a competition** (PROV-8, PROV-13): DrivenData's own repository at a pinned
  commit, md5-identical to two Wayback captures of DrivenData's original S3 files.
* **Conceded:**
  * The `license` field should state the terms only, without the process history of 2026-11-29 (precedent checker).
  * The curator's CC asks to keep the question open in the review. I respect that: it stays his release-checklist
    item, but options that retire the dataset or swap it for the sibling *because of* the licence should be struck
    (EV-4).

**7. Accuracy stays the metric; the small cleaning gaps are cheap P7 fixes (MET-4 Should, CLEAN-10)**

* **Accuracy:**
  * Accuracy is the competition's leaderboard metric, verified verbatim on the archived page (MET-4).
  * A competition that scored hard labels "has fixed that the decision is a hard label", and imbalance alone is no
    reason to overrule it (MET-9).
  * The practitioner's case for `log_loss` is that "needs repair" gets zero recall. That is a graded weakness of the
    class (AUC 0.59, noisy enumerator labels varying 0-21% by region), not evidence that the metric is biased or was
    gamed.
  * Mildest remedy: reword `use_case` to the competition's hard-label decision (precedent checker), so that the text
    no longer describes a ranking.
* **Cleaning (P7, quality):** the column auditor's items each move accuracy by at most 0.003:
  * set `amount_tsh` zeros to missing, as for the other three zero columns;
  * set the funder and installer `0` and their unknown spellings to missing;
  * set `population` = 1 to missing, as the sibling does;
  * correct the three misstated numbers and "one or two campaigns".

  Apply them, or note them. Under the remedy ladder none of them is a reason to hold the dataset.

**Judgment record (advocate's reading)**

```text
Verdict: ship after changes.
Validity: USE-1 holds (approximate fit); LEAK-10 triggered, fixed (quantity dropped; water_quality,
quality_group and date_recorded to drop); LEAK-38: `other` pump/outlet kept with a note pending the HARDWARE_PROBLEM
match; SPLIT-5/SPLIT-36 hold (district leaf, source's random split fails its check); PROV-6 open: this release
canonical, the sibling Duplicate (cross item).
Value: TP-1 holds (+0.125 over majority; gamer max +0.005); MET-4 accuracy kept.
Quality: CLEAN-10 placeholder fixes (amount_tsh, funder/installer 0, population 1).
Procedure: EV-4, the licence is a note; the curator's open question stays without retire options.
For the curator: the split framing (fill-in by district vs forced random), and the canonical release of the pair.
```

</details>

<details><summary>Critic</summary>

**Critic, opening brief: pump_it_up_tanzania_water_points (2026-11-29)**

**Position: do not ship as defined.** The decision between this dataset and its sibling `tanzania_rural_water_points_2015`
comes first, and one of them must go (PROV-6). If this one stays, it ships only after two LEAK-10 drops and a
same-register alignment with the sibling. I do not argue the licence: under EV-4 it is a note, never a reason, so it
cannot decide between the two copies either.

New evidence from this brief: a join of Pump it Up to the sibling's
register by name and 0.01° cell, using the 38,301 matched points with the same status, and reads the register's
`HARDWARE_PROBLEM` for Pump it Up's `other` pump and outlet levels.

**1. Two definitions of one register with the same target (PROV-6, Must; PROV-7, Must)**

* **Problem:** 68.4% of Pump it Up's points with coordinates (39,395 of 57,588) match a row of the sibling, and their
  labels agree on 97.2% (claim auditor; precedent checker). Both definitions have the same three classes, the same
  actor (district or Ministry engineer planning repair visits) and the same label from the same mapping visits. Neither
  record states a distinct task. The builder's uniqueness `pass` rests on a search from 2026-11-27, before the sibling
  existed (claim auditor: refuted).
* **Effect:** shipping both counts one register twice in the benchmark.
* **The merits, without the licence (EV-4):**

  | | This dataset | Sibling |
  |---|---|---|
  | Points | 59,364 | 81,991 (+38%) |
  | Features | 34, incl. funder, installer, construction year, pump type, management, payment, permit, date | 10 |
  | Publication | DrivenData's cut of the register (competition) | the Ministry's own register, July 2015 |
  | Visit artefacts | partly kept (points 2 and 3) | dropped, each with a measured test |

  The extra columns are this dataset's real advantage. Some of that advantage is the visit artefact of point 2.
* **Remedy:** a duplicate decision before either ships (a cross-dataset item). One is canonical, the other gets
  `No` / `Duplicate`, or the curator states a distinct task under PROV-7. Precedent: the two Tanzania tourism cuts,
  97.9% label agreement, one canonical (2026-11-05).

**2. The `other` pump and outlet type is the visit's hardware state (LEAK-10, Must, via LEAK-38's measured clause)**

* **Problem:** Pump it Up's `other` level records the pump found broken or gone at the visit, not the register's pump
  type. On matched points, by the Ministry's own `HARDWARE_PROBLEM` field:

  | Pump it Up level (matched points) | Points | Pump stolen | Pump broken | No problem | Non functional |
  |---|---|---|---|---|---|
  | `extraction_type_class` other | 4,231 | 26.6% | 28.2% | 23.7% | 80.7% |
  | not other | 34,070 | 0.9% | 8.7% | 63.4% | 34.5% |
  | `waterpoint_type` other | 4,246 | 25.3% | 23.3% | 20.7% | 81.8% |
  | both other | 3,111 | **34.2%** | **30.0%** | 17.0% | **88.0%** |
  | neither | 35,190 | 1.0% | 9.2% | 62.8% | 35.3% |

  A stolen pump is 34 times as common in the both-`other` group. Of these 3,111 points, 3,043 are `OTHER` in the
  register's own outlet field. It is the same field and the same mechanism the sibling dropped (77% of stolen pumps
  recorded `OTHER`, groups at 98.0-99.6% not functional).
* **Effect:** the one rule "`other` → non functional" scores 0.624 accuracy against 0.543 for the majority class and
  0.668 for the full model. Dropping the five pump and outlet columns costs 0.043, close to the 0.050 of the dropped
  `quantity` (column auditor). A large part of the remaining signal is what the visit saw.
* **Rule:** LEAK-38 keeps an undocumented field only when no test can establish its timing. Here a conditional test
  measures the mechanism: the fill differs by the outcome's cause given the register. So LEAK-10 applies, and the
  field goes. The size of the loss never decides (LEAK-10, 2026-11-08). Setting `other` to missing does not help: a
  tree reads missing as a level (column auditor).
* **Remedy (mildest):** drop `waterpoint_type` and `waterpoint_type_group`, as the sibling does. Then rerun LEAK-38's
  depth-6 tree (leaves ≥ 300). If an `extraction_type` `other` group still reaches near-certainty, drop the fewest
  extraction fields that remove it. Write the join table above into a decision.

**3. `water_quality` = unknown is missingness that encodes the outcome (LEAK-10, Must)**

* **Problem:** `unknown` (1,876 points) is 84.1% non functional against 18-50% for every read level. 1,004 of these
  points were `dry` (claim auditor). On the same register, the sibling measured it at 68-96% not functional within
  every source type and dropped the column.
* **Effect:** small, but it is the same visit reading as `quantity`. The note's cost figure is wrong: dropping it costs
  0.006 on the shipped splits (0.009 on repeat 0), not 0.003 (claim auditor).
* **Rule:** LEAK-10, the "missingness that encodes the outcome" clause; "a 'removing it changes no score' test alone is
  no reason to keep" (2026-10-21). The sibling found the same log loss with `unknown` set to missing, so recoding does
  not remove the signal.
* **Remedy:** drop `water_quality` and `quality_group` (the definition's own option C). Two definitions of one register
  should not differ here (precedent checker, P2).

**4. `date_recorded` is the date of the check itself (actor test; LEAK-10, Must)**

* **Problem:** the date is the mapping visit that records the status. The use case is "a district whose status has not
  been checked", and a planner then does not hold the date of a visit that has not happened (precedent checker 5; task
  gamer 4).
* **Effect:** small, 0.002-0.003. Its date-based counts and ranks give a participant up to +0.007 (task gamer 2).
* **Rule:** time-column actor test (sdss_17, 2026-11-12); LEAK-10.
* **Remedy:** drop it, or keep it with `feature=False`.

**5. The split rests on a use case no source states, and departs from the sibling (SPLIT-5, Must; SPLIT-19, Should)**

* **Problem:** the competition scored a random sample, and its stated use reads forward ("which waterpoints will
  fail"). "A district not yet checked" is our framing. The split auditor calls it "a framing, not an observed
  situation". The sibling, on the same register and actor, ships `L-FORCED.random`.
* **Effect:** the two definitions of one register test different things: 0.777 random against 0.666 district.
* **What I concede:** the split auditor shows the random split's gain is a same-moment neighbour lookup (81% of test
  points within 1 km of a training point). The district split is the more conservative of the two.
* **Rule:** source task first (Andrej, 2026-11-24, economic_well_being); use case over label (2026-11-13,
  ai4d_lab_tanzania).
* **Remedy:** settle the split once for the register. Either record the fact that makes the district hold-out the
  deployment (a source or practice that plans repairs for unchecked districts), or follow the competition with a forced
  time basis as the sibling does. If this dataset stays and the sibling goes, the district split with that fact
  written down is acceptable.

**6. Accuracy scores a two-class call; the use case is a ranking (MET-4, Should, lesser-standing clause; MET-8, Should)**

* **Problem:** on unseen districts the model predicts "needs repair" for 5 of 59,364 points (recall 0.00, AUC 0.59).
  Accuracy is maximised by ignoring the class (domain practitioner). The `use_case` says crews go "first to the points
  likely broken", which is a ranking. This is an open-ended DrivenData practice competition, the lesser standing that
  MET-4's amendment names. The sibling scores the same register with `log_loss`.
* **Effect:** the score ranks models on a working / not working split. Calibration on new districts, which separates
  models (LightGBM 1.050 log loss against 0.890 for the class priors), goes unscored.
* **Remedy:** `log_loss`, with these numbers in the notes (MET-4 asks for them). Or keep accuracy and reword the use
  case to the competition's hard-label decision. Either way, the curator decides.

**7. Cleaning and notes that do not match the data (quality only, not a reason to exclude; CLEAN-10, Should)**

* `population` = 1: 7,025 points (11.8%), 53.5% non functional against 34.5%. The sibling set it to missing as
  class-dependent. Align the two definitions.
* `amount_tsh`: zero in 100% of the rows of the same four regions as the other blanks, yet left as 0. Set it to
  missing like the other three.
* `funder` / `installer`: `0` in 777 rows each. Set to missing.
* Notes: water-quality cost 0.006, not 0.003. There are two conflicting pairs, one of them created by dropping
  `quantity`. The smallest test class is 1,125, not 1,255. "Mostly one or two campaigns" (Shinyanga and Mwanza span
  three years). The `license` text should state the terms only, without process history (claim auditor; precedent
  checker 6).

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate, rebuttal: pump_it_up_tanzania_water_points (2026-11-29)**

**Position after the critic's brief: ship after changes, still.** One new fact came up: the critic's join to the
register's `HARDWARE_PROBLEM` field. It settles the point I had left open (my point 3) against me, and I concede it in
full. I agree with the critic's points 3, 4 and 7. I agree that point 1 needs a decision before either dataset ships,
but I dispute which dataset should give way. I dispute point 6's remedy, and on point 5 we have converged.

**Critic 2: the `other` pump and outlet type. Conceded, for both columns**

* I named this join as the deciding test, and it decides against keeping them. On 38,301 matched points with the same
  status (the critic's join):
  * Points that are `other` in both columns have a stolen pump in 34.2% of cases and a broken one in 30.0%. Points that
    are `other` in neither have 1.0% and 9.2%.
  * 3,043 of these 3,111 points are `OTHER` in the register's own outlet field.
* My own criterion was that `extraction_type` "can stay unless it fails the same test on its own". It fails. Its
  `other` level alone has a stolen pump in 26.6% of points and a broken one in 28.2%, against 0.9% and 8.7% for the
  rest, and it is 80.7% non functional.
* So the mechanism is measured for both columns. LEAK-38's measured clause sends both to LEAK-10 (Must), and the
  0.043 loss is no reason to keep them.
* **Remedy:** drop `waterpoint_type` and `waterpoint_type_group`, then rerun LEAK-38's depth-6 tree, as the critic
  proposes. Because the extraction mechanism is already measured, I expect the three extraction columns to go too.
  Recoding `other` to missing does not help, since a tree reads missing as a level.
* **Why this still does not exclude the dataset:**
  * The column auditor measured accuracy without all five columns at 0.624, against 0.543 for the majority class. That
    is +0.08 of skill on the register's remaining description.
  * The task probes should be rerun on the changed definition (TP-1) before this is final. Under "the right split
    against the score", a smaller signal is no reason to retire.
  * Under the tension "a real task against a leak", the leak is fixed and the task kept.

**Critic 3 (`water_quality`) and 4 (`date_recorded`). Agreed**

Both drops were already in my brief (point 2), and the critic's figures match the claim auditor's. Dropping water
quality costs 0.006 and the date 0.002.

**Critic 1: one register, two definitions. The decision is agreed; I dispute which one goes**

* **Agreed:** PROV-6 is a Must. A cross-dataset item decides which release is canonical before either ships, and the
  licence plays no part in it (EV-4).
* **Conceded:** after the drops above, this dataset's lead in features shrinks. The pump and outlet types, the water
  quality and the date go.
* **Disputed, on the merits:** after those drops, this dataset still holds eight register columns the sibling does
  not have: funder, installer, construction year, management (and its group), payment, permit, scheme and altitude.
  * These are the build and operation history the practitioner names as his planning inputs.
  * The sibling's inputs are location, name, source and population (10 features).
  * The critic's table counts the sibling's 38% more rows. The task is set by what is known about a point, not by the
    row count. 59,364 rows already give a training side of about 40,000 (SPLIT-33).
  * Precedent: in hiva_agnostic / nci_aids_antiviral_screen, the release whose rows carry the more useful information
    won.
  * This cut is also the earlier publication: DrivenData's competition was online by February 2015 (earliest Wayback
    capture), while the Ministry's July 2015 dataset page is dated 18 August 2015 (PROV-8).
* **What would change my view:** if, after the drops, these eight columns add nothing over the sibling's inputs on
  the matched points, the sibling's larger register wins. That is a measurement for the cross item (EV-1), not an
  argument.

**Critic 5: the split. Converged**

* The critic concedes that the random split's gain is a lookup of neighbours' same-moment status. The critic also
  accepts the district split "if this dataset stays and the sibling goes", with the framing written down.
* I accept writing down that "a district not yet checked" is our framing, in `fit_reason` and the grouping text.
* If both somehow ship under PROV-7, their splits must be settled together. The measurement favours district
  hold-outs for both: the sibling's own note finds neighbours agree on 70.0% against 46.0% by chance.

**Critic 6: metric. Disputed; the curator's call**

* **Why accuracy should stay:**
  * MET-4 says a competition that scored hard labels "has fixed that the decision is a hard label".
  * The zero recall on "needs repair" comes from an imbalanced and noisy class (it is 0-21% of points depending on the
    region). MET-9 says imbalance alone is no reason to overrule a metric.
  * The model's log loss on unseen districts is worse than the class priors' (1.050 against 0.890). That shows how
    badly calibrated an untuned model is; it is not evidence that accuracy is biased or was gamed, which is what MET-4
    asks for before overruling.
* **What I concede:** the lesser-standing clause makes a change to log loss possible, case by case.
* **Mildest remedy:** keep accuracy and reword `use_case` to the competition's hard-label decision. The critic offers
  the same option, so it is a weighing call for the curator.

**Critic 7: cleaning and notes. Agreed**

Apply all of them: `amount_tsh`, `funder` and `installer` zeros to missing, `population` = 1 to missing, the corrected
figures, and a `license` text that states the terms only. All are P7 fixes, and none affects shipping.

**Revised judgment record**

```text
Verdict: ship after changes.
Validity: LEAK-10 triggered, fixed: drop quantity (done), water_quality, quality_group, date_recorded,
waterpoint_type(+_group); extraction_type(+_group, _class) by the measured HARDWARE_PROBLEM mechanism unless the
rerun tree clears it; USE-1 holds (approximate). SPLIT-5/SPLIT-36: district split with the framing stated.
PROV-6 open: cross item, this release canonical on its eight extra register columns, subject to the matched-point test.
Value: TP-1 to re-run after the drops (0.624 vs 0.543 measured without the five pump/outlet columns).
MET-4 accuracy with a reworded use case, or log_loss: curator.
Quality: CLEAN-10 fixes and corrected notes.
```

</details>

<details><summary>Critic rebuttal</summary>

**Critic, rebuttal: pump_it_up_tanzania_water_points (2026-11-29)**

**Where we land:** the advocate and I now agree on the verdict, ship after changes. One disagreement is left on the
facts: whether the pump-type columns stay. The fact the advocate's point 3 waits for is already measured, in my
opening brief, and it decides that point for `waterpoint_type`. The metric remains a
weighing call for the curator.

| Advocate's point | Answer |
|---|---|
| 1. A real task, measured honestly | **Concede.** My brief never argued the task is invalid. |
| 2. Drop water quality and the visit date | **Concede.** We agree: drop `water_quality`, `quality_group` and `date_recorded`. |
| 3. Keep `other` pump/outlet with a note unless the matched register shows the mechanism | **Dispute.** The match is done and shows the mechanism (below). |
| 4. District split | **Concede**, with the `fit_reason` note the advocate also concedes. |
| 5. This release canonical, sibling `Duplicate` | **Concede.** The ruling belongs in a cross-dataset item. |
| 6. Licence is a note | **Concede** (EV-4). My brief did not argue it. |
| 7. Accuracy stays; cleaning fixes | **Cleaning: concede. Metric: dispute in part**; the curator weighs it. |

**Point 3: the condition the advocate set is met**

The advocate wrote: "If the `other` points there are mostly stolen or broken pumps ... then `waterpoint_type` is a
visit reading. It should go". On the 38,301 matched points with the same status, the Ministry's `HARDWARE_PROBLEM`
reads:

| Pump it Up level | Points | Pump stolen | Pump broken | No problem | Non functional |
|---|---|---|---|---|---|
| `waterpoint_type` other | 4,246 | 25.3% | 23.3% | 20.7% | 81.8% |
| `extraction_type_class` other | 4,231 | 26.6% | 28.2% | 23.7% | 80.7% |
| both other | 3,111 | 34.2% | 30.0% | 17.0% | 88.0% |
| neither | 35,190 | 1.0% | 9.2% | 62.8% | 35.3% |

* **`waterpoint_type`:**
  * The advocate's own condition is met: 48.6% of these points have a stolen or broken pump (54.6% if broken or stolen
    engines are counted), against about 10% elsewhere.
  * In 3,043 of the 3,111 both-`other` points, the register's own outlet field reads `OTHER`. This is the field the
    sibling dropped.
  * Drop it with `waterpoint_type_group` (LEAK-10 via LEAK-38's measured clause).
* **`extraction_type`:** the advocate keeps it "unless it fails the same test on its own". It does:
  * 54.8% of the `other` points have a stolen or broken pump, against 9.6% elsewhere.
  * Only 23.7% have no problem, against 63.4%.
  * The fill differs by the cause of the outcome, given the register. That is a measured mechanism, not "a graded
    difference in rates".
* **Remedy (mildest):** `other` cannot be set to missing (a tree reads missing as a level). Two ways to fix it:
  * fold `other` into a named catch-all that the visit cannot set;
  * or drop the field.

  Neither keeps the signal. So I ask the mediator to rerun LEAK-38's depth-6 tree after dropping the outlet pair. If
  an `extraction_type` `other` group still reaches near-certainty, drop the fewest extraction fields that remove it.
  If no group does, the extraction fields stay with a `Potential leak, kept on purpose:` note quoting this table. This
  is LEAK-38's own procedure; we disagree only on what the table already shows.
* **The cost** (−0.043 for all five columns) decides nothing (LEAK-10, 2026-11-08: "the size of the worth alone never
  decides").

**Point 7: the metric, a weighing call**

* **I concede:** imbalance alone is no reason (MET-9). Rewording `use_case` to the competition's hard-label decision is
  a valid mildest remedy.
* **I dispute** that the evidence is only "a graded weakness of the class":
  * MET-4's amendment lets a lesser-standing competition's metric be replaced "when the measurements favour it". An
    open-ended DrivenData practice competition is the example the amendment names.
  * The measurement on the shipped splits: accuracy is maximised by never predicting a class the source defines (5 of
    59,364 points predicted "needs repair").
  * The register's sibling definition scores with `log_loss`. If the sibling goes `Duplicate`, that matters less.
* **For the curator:**

  | | Option | Rule |
  |---|---|---|
  | A | accuracy, with the use case reworded to the hard-label decision | MET-4 main clause |
  | B | `log_loss`, with these numbers in the notes | MET-4 lesser-standing clause, MET-8 |

  Either is defensible.

**Agreed changes, if this release is canonical**

* Drop `water_quality`, `quality_group`, `date_recorded`, `waterpoint_type` and `waterpoint_type_group`.
* Run the extraction test above.
* Set to missing: `amount_tsh` zeros, the funder and installer `0` values, and `population` = 1.
* Correct the notes (0.006, two conflicting pairs, 1,125, "mostly one or two campaigns").
* Say in `fit_reason` that the district framing is ours.
* Make the `license` text state the terms only.
* Open the PROV-6 cross item, with the sibling as `Duplicate`.

</details>
