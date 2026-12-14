---
unique_name: pump_it_up_tanzania_water_points
name: 'Pump it Up: Data Mining the Water Table (Tanzania water points)'
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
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

CC (2026-12-12, Andrej): second round, issues 8 to 13: the folds are three different groupings of the four campaigns,
every campaign tested alone at least once (8 B: "Option B: Three distinct groupings, every campaign tested alone
once."); the same folds under the leaf `L-FORCED.groups` with an inconclusive time basis (9 B); `amount_tsh` dropped,
`population` kept with one line (10 B); the 877 points under construction in the register kept, with a note (11, as
implemented, A); the register match key unique over the labelled and the test points together, so the 105 added
points that share a key with a labelled point leave (12 B); a stable id for the person part of "Kwa <name>" in
`wpt_name` (13 B).

**Assessment (AI, 2026-12-12):** issues 8 B, 9 B, 10 B, 11 A, 12 B and 13 B applied. 68,012 points (59,339
labelled + 8,673 added; 54.3% functional, 7.2% functional needs repair, 38.5% non functional), 28 features plus the
name (`amount_tsh` out); campaigns 20,852 / 11,928 / 7,374 / 27,858 points; 9 folds over three groupings, 7 distinct
training sides, test folds of 7,374 to 39,786 points training on 41.5% to 89.2%. Regularised LightGBM log loss 0.837
(0.766 to 0.952) against 0.889 for the class priors, better on 8 of 9 folds (worse only on 2011 Jun-Dec + 2013);
accuracy 0.647 against 0.535. Under construction in the register: at least 879 shipped points (705 labelled, 174
added), 92.5% non functional against 37.9%. Names: 24,921 (36.6%) carry a `KWA <id>`, 43,173 distinct names.
`dataset check` 0 errors, 1 warning (no licence on DrivenData's copy, as before; the two group warnings accepted with
new texts). Task probe: random forest log loss 0.780 against 0.883 for the dummy, better on 5 of 5 splits, no flags.
Leak probe: all features 0.707, no feature alone above 0.644 (`extraction_type_group`), no exact feature copy across
the folds, no shared-unit lookup above noise. Group probe: grouped 0.708 against IID 0.862 ROC AUC. Dtypes probe: 7
flags, all on free-text organisation and place names and the numeric region and district codes (categorical by
meaning). Owed outside this
record: a line in `tanzania_rural_water_points_2015`'s record on why the two differ on the under-construction points.

## Review

**Outcome:** added. DrivenData's "Pump it Up" competition (2015) on the Tanzanian national water-point mapping of
2011-2013: is a rural water point functional, functional but in need of repair, or non functional; 68,012 points x 28
features plus the point's name as text (the competition's 59,339 labelled points and 8,673 of its unlabelled test
points, labelled from the Ministry's July 2015 register), whole mapping campaigns held out (four, by the visit date, 3 folds x 3 repeats in three groupings, `ForcedGroupedFromTemporal`, leaf `L-FORCED.groups`),
`log_loss` in place of the competition's classification rate. Built from DrivenData's own GitHub copy, byte-identical to the
competition's original files, on your call of 2026-11-29. The review panel recommends shipping after changes, and
they are made: validity: what the mapping visit read is out (the water's quantity and quality, the outlet type, the
visit date, the static head), the extraction columns stay with a measured note, and whole campaigns are held out in
three groupings, the split tree's leaf `L-FORCED.groups` (the stationary-relation test inconclusive); value: random
forest reaches log loss 0.780 against 0.883 for the dummy (regularised LightGBM 0.837 against 0.889 for the class
priors, better on 8 of 9 folds); quality: placeholders and blank zeros set to missing, householders' names behind a
stable id. Decided: this release ships and the July 2015 register is its `Duplicate` (issue 1,
2026-11-30); the register's labels add the matched test points (issue 7), the names stay as published (2), the
metric is log loss (5), the licence stays a note (6) and the extraction columns stay with a measured note (3) (all
2026-12-01); whole campaigns with `ForcedGroupedFromTemporal` (4, 2026-12-09). Second round (2026-12-12): issues 8 to 13 decided and applied.
Weighed: a large real register with a named maintenance use (+) against an approximate fit (features and status from
one visit) and 13% of labels read from another release (-).

**Main points:** Settled in the first round: this release ships, the register is its `Duplicate` (1), the names stay as
published (2), the extraction columns stay with the note (3), whole mapping campaigns with `ForcedGroupedFromTemporal`
(4, c), log loss (5), the licence note (6), and 8,778 of the competition's test points added (7).
Verdict ship (2026-12-12). Second round, all decided and applied (2026-12-12): three distinct campaign groupings (8 B),
leaf `L-FORCED.groups` with an inconclusive time basis (9 B), `amount_tsh` dropped (10 B), the 879 under-construction
points kept with a note (11 A), the match key unique over labelled and test points (12 B, 68,012 points), a stable id
for householders' names (13 B). Nothing open in the review; owed outside this record: one line in
`tanzania_rural_water_points_2015`'s record on why the two differ on the under-construction points (11 A).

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

8. **Draw the folds as three different groupings of the four campaigns, so that every campaign, 2013 included, is tested alone once?**

   * **Problem:**
     - The shipped 3 x 3 folds hold two groupings of the campaigns, not three: repeats 2 and 3 are the same partition in another fold order, so the 9 folds have 5 distinct training sides.
     - 2011 Feb-May is tested alone in all three repeats, while 2013, the newest campaign with 41.0% of the points, is never tested alone.
     - Four periods are enough for 3 repeats only because they allow different groupings of whole periods into three folds; a repeated partition is not a different grouping[^s8-split8].
   * **Reopens:** Issue 4, settled by Andrej on 2026-12-09 as option c (whole campaigns, 3 folds x 3 repeats), for the fold draw only; holding out whole campaigns stands.
   * **Background:**
     - The folds come from a shuffled stratified group 3-fold draw per repeat, which happened to give 2 of the 6 groupings four campaigns allow (split auditor, task gamer, claim auditor).
     - Issue 4's resolution records "9 folds over 5 distinct training sides (2011 Feb-May tested alone in every repeat)": it counted training sides, while the rule's condition is groupings.
     - Option B's groupings: {2011 Feb-May / 2012 / 2011 Jun-Dec + 2013}, {2011 Jun-Dec / 2011 Feb-May / 2012 + 2013}, {2011 Feb-May + 2011 Jun-Dec / 2012 / 2013}.
   * **Effect on the task:** the mean score barely moves under any grouping (gap over the priors 0.036 to 0.042), but the shipped folds weight 2011 Feb-May, the campaign the model handles best, 3 of 9 and never score the newest campaign alone; held out alone, 2013 and 2011 Jun-Dec sit at the priors for one configuration, while a count-encoded model beats the priors on every distinct test set (2011 Jun-Dec 0.812 against 0.911).
   * **Experiments:** recorded against the second round (log loss, lower is better):

     | Measure | Recorded (2026-12-09) | Second round | Source |
     |---|---|---|---|
     | Groupings / distinct training sides | "5 distinct training sides" | 2 groupings, 5 sides; option B: 3 groupings, 7 sides | split auditor, task gamer, claim auditor |
     | Mean log loss / class priors, shipped folds | 0.846 / 0.889 | 0.840, 0.8457 and 0.847 / 0.889 | claim auditor, devil's advocate, domain practitioner |
     | Folds better than the priors | 8 of 9 (regularised LightGBM) | 6 of 9 (two other configurations) | claim auditor, split auditor |

     Each design scored with one LightGBM configuration, one seed (split auditor):

     | Design | Folds | Distinct training sides | Mean log loss | Class priors | Gap | Folds better than the priors |
     |---|---|---|---|---|---|---|
     | shipped 3 x 3 as drawn (implemented) | 9 | 5 | 0.851 | 0.889 | 0.038 | 6 of 9 |
     | three distinct groupings (B) | 9 | 7 | 0.848 | 0.889 | 0.042 | 6 of 9 |
     | leave one campaign out (C) | 4 | 4 | 0.850 | 0.891 | 0.041 | 2 of 4 |
     | all six groupings | 18 | 10 | 0.853 | 0.892 | 0.039 | 11 of 18 |

     Each campaign held out alone, the same configuration (split auditor):

     | Test campaign | Training share | Log loss | Class priors |
     |---|---|---|---|
     | 2011 Feb-May | 69.3% | 0.788 | 0.850 |
     | 2011 Jun-Dec | 82.5% | 0.917 | 0.911 |
     | 2012 | 89.2% | 0.776 | 0.884 |
     | 2013 | 59.0% | 0.921 | 0.920 |

   * **Consistency:** `heart_disease` ships leave one group out over its hospitals (option C's form); no other decision draws fixed groupings of periods by hand.
   * **Panel:** the split auditor found the repeated partition, and the task gamer and the claim auditor confirmed it independently; the critic calls the draw fallen, the advocate concedes the fix but holds that whole campaigns stand; both take B, and so does the mediator.
   * **Reflection:** evidence misread: the record counted training sides and read "5 distinct" as fine, while the rule's condition is groupings; a random draw repeated a partition, and nobody counted the partitions.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the draw | `splits_comment` adds that repeats 2 and 3 are one partition and that 2013 is never tested alone | no change | four periods are counted for three different groupings the folds do not have; 2011 Feb-May weighted 3 of 9 |
     | B | Three distinct groupings, every campaign tested alone once (implemented) | the groupings above, set in `_make_splits`; 9 folds, 7 training sides, training on 41.5% to 89.2% | the repeat count met with different groupings; the newest campaign tested alone; no data lost | a grouping chosen by hand |
     | C | Leave one campaign out | 4 splits, each campaign alone, training on 59% to 89% | every campaign alone; no two-campaign fold | 4 splits, under the 9 the task's size calls for |

   * **Recommendation:** B: it is the only option that gives the three repeats with different groupings, and it costs no data; take C if you prefer no two-campaign folds (their training sides fall to 41.5% and 48.2%). **Decision:** A, B or C?

   **Notes for the AI:** on B, override `_make_splits` with the three fixed groupings above, one repeat each, the three test folds in the order listed (the `campaign` labels as in `CAMPAIGNS`); keep `grouping` on `campaign`; rewrite the fold table and the "5 distinct training sides" sentence of `splits_comment` (7 sides; each campaign tested alone once), the `TaskSummary.split` text if needed, and the record's CC line on the split; rerun `dataset check`, the task probe and the regularised LightGBM against the priors per fold. On C, `GroupedSplits(kind="leave_one_group_out")` on `campaign` (4 splits) with the same text changes. On A, the `splits_comment` sentence only.

   [^s8-split8]: **SPLIT-8** (Must): whole periods "count only with enough periods that different groupings of whole periods into three folds give the repeats SPLIT-33 sets for the task's size: four periods for 3 repeats, five for 10 or 20 (three periods allow one grouping, four six, five 25)". **SPLIT-33** (Should): 3 repeats of 3 folds at this size. **SPLIT-15** (Must for the newest window) asks a temporal split to test the newest window; it applies here only by analogy.

   **Andrej (2026-12-12, change):** Option B: Three distinct groupings, every campaign tested alone once.

   **Resolved (2026-12-12, Andrej):** B: `_make_splits` sets the three groupings (`FOLD_GROUPINGS`), one repeat each,
   the folds in the order listed; `grouping` stays on `campaign`. On the 68,012 points of issue 12 B: 9 folds, 7
   distinct training sides, test folds of 7,374 to 39,786 points training on 41.5% to 89.2%; 2011 Feb-May tested alone
   in repeats 1 and 2, 2012 in repeats 1 and 3, 2011 Jun-Dec in repeat 2, 2013 in repeat 3 (59.0% training). Regularised
   LightGBM (500 trees, one seed) log loss 0.837 (0.766 to 0.952) against 0.889 for the class priors, better on 8 of 9
   folds; it loses only on 2011 Jun-Dec + 2013 (0.952 against 0.922); 2011 Jun-Dec alone 0.871 against 0.910, 2013
   alone 0.888 against 0.920. `splits_comment` (fold table, 7 sides), `TaskSummary.split` and the two accepted group
   warnings are rewritten.

9. **The campaigns' "not flat" reading measures region coverage, not time: keep the same folds under the leaf `L-FORCED.groups` with an inconclusive time basis, retire the dataset, or switch to date windows?**

   * **Problem:**
     - For 2012, training on the earlier campaigns and training on the later campaign score the same (log loss 0.828 against 0.829 at 27,907 points, 5 seeds), and both lose about 0.03 to a mix of both (0.798), so the recorded gap is the mix's wider region coverage, not a change over time.
     - The time basis set on 2026-12-09 says the stationary-relation test "reads not flat" and therefore takes the leaf `L-FORCED.periods`, where whole periods are the only remedy[^s9-split8].
     - Read as inconclusive, the split tree asks whether you decline the risk of a forced split; if you do not, it reaches `L-FORCED.groups`, with the same campaign folds[^s9-tree].
   * **Reopens:** Issue 4, settled by Andrej on 2026-12-09 as option c (whole campaigns, `ForcedGroupedFromTemporal`, the leaf `L-FORCED.periods` on a not-flat reading), for the reading and the leaf; holding out whole campaigns stands (issue 8 is about the fold draw).
   * **Background:**
     - The recorded test compares a campaign trained on the earlier campaigns with one trained on as many points of all other campaigns; each campaign maps its own regions (93.7% of a district's points fall in one campaign, weighted by points), so the mixed side covers the regions of both neighbours.
     - The devil's advocate reran the first test (whole districts within a campaign) forward and backward: the backward gaps are as large as the forward ones, and regions used as pseudo-periods inside one campaign give gaps of -0.05 to +0.19 with no time difference at all.
     - Date windows (option D): three windows cut at the 50%, 2/3 and 5/6 quantiles of the visit date, each trained on the visits before it; the use case names no window length, so the lengths (about 3.5 months, 4 weeks and 9 months) are ours, and the windows test only October 2012 to December 2013.
     - Declining the risk (option C) is a person's call only: for it, a forward use cannot be tested on one mapping; against it, no report names a likely shift (one 2011-2013 mapping, no price or policy in the label)[^s9-risk].
   * **Effect on the task:** under B none on the folds or the scores; the time basis then states what was measured. Under D the task becomes forward windows: the test points rarely have a labelled point nearby (0.7% to 4.6% within 1 km), and the model beats the priors by 0.06 to 0.13, as much on points with no training point within 5 km.
   * **Experiments:** recorded against the second round (gap = log loss trained on the earlier campaigns minus the comparison side; regularised LightGBM, 5 seeds):

     | Measure | Recorded | Second round | Source |
     |---|---|---|---|
     | 2012: earlier campaigns against as many points of all other campaigns | +0.050 (SD 0.006) | +0.042 (SD 0.012) | mediator |
     | 2012: earlier campaigns only against the later campaign only, same size | not measured | -0.001 (SD 0.007) | mediator |
     | 2013, first test (whole districts within the campaign) | +0.049 (SD 0.011), not flat | +0.023 (SD 0.020) | devil's advocate |
     | 2012, first test | +0.003 (SD 0.012), inconclusive | -0.005 (SD 0.006) | devil's advocate |
     | 2011 Feb-May, backward (trained on all later campaigns) | not run | -0.011 (SD 0.008) | devil's advocate |
     | 2011 Jun-Dec, backward | not run | +0.026 (SD 0.028) | devil's advocate |
     | Regions as pseudo-periods inside 2013 and 2011 Feb-May | not run | -0.05 to +0.19 (mean +0.034) | devil's advocate |

     The same 2012 test points (7,385) under each training side (mediator):

     | Training side for 2012 | Points | Log loss (SD) |
     |---|---|---|
     | earlier campaigns, in full (the recorded design) | 32,825 | 0.828 (0.004) |
     | as many points of all other campaigns (the recorded design) | 32,825 | 0.786 (0.011) |
     | earlier campaigns only | 27,907 | 0.828 (0.006) |
     | later campaign only (2013) | 27,907 | 0.829 (0.002) |
     | mixed, all other campaigns | 27,907 | 0.798 (0.014) |

     Date windows on the visit date, 3 seeds (mediator):

     | Test window | Training share | Test points | Within 1 km of a training point | LGA seen in training | Log loss / class priors | No training point within 5 km: log loss / priors (points) |
     |---|---|---|---|---|---|---|
     | 2012-10-11 to 2013-01-26 | 50.0% | 11,168 | 0.7% | 46.2% | 0.896 / 0.954 | 0.890 / 0.940 (9,708) |
     | 2013-01-27 to 2013-02-23 | 66.3% | 11,550 | 1.4% | 70.3% | 0.831 / 0.957 | 0.821 / 0.933 (9,323) |
     | 2013-02-24 to 2013-12-03 | 83.3% | 11,374 | 4.6% | 83.0% | 0.723 / 0.838 | 0.740 / 0.836 (6,957) |

   * **Consistency:** `L-FORCED.periods` ships on lung_cancer_epithelial_genexp and sendy_logistics_challenge on a not-flat reading; `L-FORCED.groups` holds out whole periods where the reading is inconclusive and no person gave a reason, as on aps_failure; no dataset has been retired at the forced-risk step yet.
   * **Panel:** the devil's advocate found that backward and forward gaps are alike; the advocate and the critic both read the test as inconclusive and take B; the critic first listed date windows and retirement as open, then dropped the windows on the advocate's argument that their gain is the neighbour effect the campaign split removes; the mediator measured that argument and found it does not hold (0.7% to 4.6% within 1 km, the same gain far from any training point), so D stays a choice for you.
   * **Reflection:** a rule that misled: the stationary-relation test compares earlier periods with "other periods, earlier and later" at one size, which cannot separate a change over time from a change of place when each period covers its own regions; the first option table noted "a campaign is also a set of regions", but that line fell out of the recommendation.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the not-flat reading and `L-FORCED.periods` | the time basis and leaf as set on 2026-12-09 | the recorded design, read literally, still gives a gap | it states a change over time the data does not show |
     | B | Same folds, leaf `L-FORCED.groups`, time basis inconclusive (implemented) | `split_leaf` `L-FORCED.groups`; time basis: the earlier and the later campaigns score alike at one size (0.828 / 0.829), the gap is region coverage since each campaign maps its own regions | true to the evidence; no data change | none measured |
     | C | Decline the risk of a forced split: retire, `Not Representative` | the dataset leaves the benchmark | for a curator who reads the forward use as untestable on one mapping | no report names a likely shift; a real task with a named use is lost |
     | D | Three forward windows on the visit date (`L-ORDER.windows`) | each window trained on the visits before it, cut at the 50%, 2/3 and 5/6 quantiles | a temporal split, as the use case reads; no neighbour lookup; 0.06 to 0.13 over the priors | the window length is ours (about 3.5 months, 4 weeks, 9 months); the first window trains on exactly 50%; tests only October 2012 to December 2013, with districts partly seen |

   * **Recommendation:** B: it keeps the folds both sides accept, the tested regions stay unseen, and it states the reading as measured; D is the reasonable alternative if you read the use case as the 2011-2013 roll-out (a planner holding the districts mapped weeks earlier); C is yours alone, and no report names a likely shift. **Decision:** A, B, C or D?

   **Notes for the AI:** on B, set `split_leaf = "L-FORCED.groups"` and rewrite the `TimeBasis` text: one mapping in four campaigns, each over its own regions; the stationary-relation test is inconclusive (2012: earlier campaigns only 0.828, the later campaign only 0.829 at 27,907 points; the recorded +0.050 against a mix is the mix's region coverage; 2013's first test reruns at +0.023, SD 0.020); no person's reason, the risk not declined, so whole campaigns are held out; not tested: a later status, a campaign after 2013; update `splits_comment` and the CC line, rebuild the README. On C, set the record to `No` with `Not Representative`, a CC line with your judgement, clear `v2_path`, remove the folder and add a CHANGELOG line. On D, replace the grouping with `Temporal` windows on `date_recorded` at the three cuts above (each window trained on all earlier visits, gap 0), `split_leaf = "L-ORDER.windows"`, a time basis naming the cuts as ours, and rerun `dataset check`, the windows check and the probes; issue 8 then falls away.

   [^s9-split8]: **SPLIT-8** (Must): "Where a period can be trained on earlier periods alone, that gain is the cost to measure: the period's score trained on earlier periods only against one trained on other periods, earlier and later, at the same training size." "Where the relation is measured not flat, such periods are the only remedy"; "with nothing measured (an inconclusive test included) and no person's reason", a person may decline the risk and retire (`Not Representative`), else whole periods (`ForcedGroupedFromTemporal`). **SPLIT-36** (Should): the split is decided by walking the split tree.
   [^s9-tree]: split_tree.md, the Forced step: `[FORCED.test]` flat or inconclusive → `[FORCED.reason]` → `[FORCED.risk]` → `[FORCED.groups]` → `L-FORCED.groups`; not flat → `[FORCED.periods]` → `L-FORCED.periods`. **SPLIT-32** (Should): how the data was collected informs the split.
   [^s9-risk]: split_tree.md, `[FORCED.risk]` (Andrej, 2026-11-19): a person may decline the risk of temporal leakage for a forced split where the domain makes a shift likely; an agent answers no and may flag the question with the facts for and against.

   **Andrej (2026-12-12, change):** Option B: Same folds, leaf L-FORCED.groups, time basis inconclusive.

   **Resolved (2026-12-12, Andrej):** B: `split_leaf = "L-FORCED.groups"`; the `TimeBasis` (still
   `ForcedGroupedFromTemporal`, set by Andrej on 2026-12-12) now says: one mapping in four campaigns, each over its own
   regions (93.7% of a district's points in one campaign, weighted by points); the stationary-relation test is
   inconclusive (2012: earlier campaigns only 0.828, the later campaign only 0.829 at 27,907 points, a mix 0.798, so
   the recorded +0.050 is the mix's region coverage; 2013's first test reruns at +0.023, SD 0.020); no person's reason
   and the risk not declined, so whole campaigns are held out; not tested: a later status, a campaign after 2013.
   `splits_comment` names the leaf and the reading; the folds are issue 8 B's.

10. **Drop `amount_tsh`, whose blank records the visit's "no water" finding, and keep `population` with a note?**

   * **Problem:**
     - Within a district (LGA), points with a blank `amount_tsh` (0 set to missing) are non functional more often by a median of 30.7 percentage points (66 of 71 LGAs), and still by 24.6 percentage points on points the visit did not read dry.
     - 79.4% of the points the visit read dry have 0, against 47.1% of those read "enough", and the column's only gain sits on the dry test points (+0.016 per row) while it costs on all others.
     - The first round handled the zeros as cleaning (0 set to missing, with "some zeros may mean no water found") and took no leak decision, while the visit's own quantity reading was dropped as a leak[^s10-leak10].
   * **Background:**
     - `amount_tsh` is "Total static head (amount water available to waterpoint)"; outside the six regions that never record it, a 0 is 50.1% non functional against 22.2% above 0 (claim auditor).
     - `population`: its blank (0 and 1 set to missing) is graded, 48.2% against 34.5% non functional inside the regions that fill it, and the source paper says a population of 1 "means either NO DATA AVAILABLE"; a design population is a register field a planner holds[^s10-leak38].
     - Both columns step in recording by campaign (78% to 96% missing in 2011 Jun-Dec and 2012, against 7% to 61% in the others), which the campaign split blunts; under random or district folds the blank would carry more signal.
   * **Effect on the task:** the blank tells the model what the visit found (no water head), a fact a planner lacks for a point nobody has visited; dropping the column costs nothing on any refit.
   * **Experiments:** the change in log loss when a column is dropped (negative: better without it; regularised LightGBM, the campaign folds):

     | Dropped | Recorded (first round, district folds) | Second round | Source |
     |---|---|---|---|
     | `amount_tsh` | accuracy 0.668 to 0.666 (log loss not run) | -0.0086 (4 of 5 training sides better) | column auditor |
     | `amount_tsh` | | -0.009 (8 of 9 folds better) | domain practitioner |
     | `amount_tsh` | | +0.0005 (SD 0.0037, 3 seeds) | devil's advocate |
     | `population` | not run | -0.007; 0.0000; -0.0015 (SD 0.0016) | domain practitioner; column auditor; devil's advocate |
     | both | not run | -0.009 | domain practitioner |

     Non functional share by blank, inside regions where the column is filled for more than half the points (domain practitioner):

     | Column | Regions | Blank: points, non functional | Filled: points, non functional |
     |---|---|---|---|
     | `amount_tsh` | 6 | 8,952, 48.2% | 11,788, 19.9% |
     | `population` | 15 | 9,853, 48.2% | 35,020, 34.5% |
     | `construction_year` (control) | 15 | 1,127, 44.0% | 43,746, 37.3% |
     | `gps_height` (control) | 15 | 884, 38.7% | 43,989, 37.5% |

   * **Consistency:** this record dropped the visit's `quantity` (its `dry` level 96.9% non functional) on the same mechanism; the extraction columns stay (issue 3) because their difference is graded, which is `population`'s case too.
   * **Panel:** the column auditor and the domain practitioner raised it independently and recommend dropping `amount_tsh`; the devil's advocate measured no gain and recommended a kept-on-purpose note, leaving the drop to you; the advocate and the critic both take B; the mediator adds that a null score gap clears nothing once the mechanism is shown.
   * **Reflection:** a weighing step skipped: the first round's column auditor and blind reviewer raised the zeros, and its mediator turned them into a cleaning step and a sentence.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both, with a `Potential leak, kept on purpose:` bullet | the numbers above in the notes and `fit_reason` | no feature change | keeps a shown class-dependent recording, the closest cousin of the dropped `quantity` |
     | B | Drop `amount_tsh`; keep `population` with one line (implemented) | 28 features plus the name; a line on the blank `population` in the missing-values bullet | removes the shown mechanism at no cost; `population` is a design figure a planner holds, its blank graded | one feature fewer |
     | C | Drop both | 27 features plus the name | removes the weaker blank too | `population` is graded, which the rule on undocumented fields keeps |

   * **Recommendation:** B: the mechanism is shown and the drop costs nothing on any refit; `population`'s blank is graded and stays with a line. **Decision:** A, B or C?

   **Notes for the AI:** on B, drop `amount_tsh` in `_clean` with the visit's readings (step 2, a comment: its blank records the visit's no-water finding), remove it from `ZERO_MEANS_MISSING` and the feature types, replace its curation bullet by a drop bullet with the numbers above, add to the missing-values bullet that a blank `population` leans non functional (48.2% against 34.5%, graded, kept), update `TaskSummary.known`/`changes`, the feature count (28 plus the name) and the README; rerun `dataset check`, the leak and task probes. On C, also drop `population`. On A, a `Potential leak, kept on purpose:` bullet for both columns with the two tables and their naming in `fit_reason`.

   [^s10-leak10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point; out: "missingness that encodes the outcome". **LEAK-1** (Must): the prediction point.
   [^s10-leak38]: **LEAK-38** (Should): "When a conditional test measures the mechanism (the field's missingness or fill, given the covariates known at the prediction point, differs by outcome), LEAK-10 applies and the field is dropped"; "A graded difference in rates is no such test".

   **Andrej (2026-12-12, change):** Option B: Drop amount_tsh; keep population with one line.

   **Resolved (2026-12-12, Andrej):** B: `amount_tsh` is dropped in `_clean` with the visit's readings (step 2,
   `NO_WATER_FINDING`) and leaves `ZERO_MEANS_MISSING`; its curation bullet is now a drop bullet with the numbers
   above, the missing-values bullet says a blank `population` leans non functional (48.2% against 34.5%, graded,
   kept), `TaskSummary.known`/`changes` name the static head, and a README decision shows its blank by status. 28
   features plus the name; no new exact copies (61 rows dropped as before).

11. **Keep the 877 points the Ministry's register records as under construction, or drop them as the sibling release did?**

   * **Problem:**
     - At least 877 shipped points (703 of the competition's labelled points and 174 added ones) are under construction in the register at the same mapping visit, and 92.5% of them are labelled non functional against 37.9% of the other matched points.
     - 51.6% of the labelled ones had water ("enough"), so their label means "not yet in service", and no curator turn decides the cohort: the record names only 176 of the added points, "kept as matched".
     - `tanzania_rural_water_points_2015`, built from the same register, dropped 4,762 such points as a cohort question, a choice of its panel[^s11-leak36].
   * **Background:**
     - The count is a lower bound: about a third of the rows have no strict one-to-one match with the register (about 1,400 such points scaled), so a drop removes the matched part and about 500 stay.
     - Keep: a value that rules the outcome out is a cohort question, the rule says to follow the source's cohort, and the competition, this record's source task, kept these points with their labels; the sibling had no source task to follow[^s11-leak22].
     - Drop: the rule's case follows a paper that decided an exclusion, while DrivenData published the mapping as it was; a planner knows which points are being built, and they are no repair target.
     - Among matched points built within a year of the visit, the under-construction ones are 89.9% non functional against 10.4% for the others, which reverses the construction-year relation for a third of the cohort.
   * **Effect on the task:** dropping them changes log loss on the other points by -0.0016 (SD 0.0015), which is noise; the question is which points the task covers, not the score.
   * **Experiments:** on the shipped rows, matched to the register by name and 0.01-degree cell where the key is unique on both sides (43,295 of 68,117 points):

     | Measure | Recorded (issue 7, 2026-12-01) | Second round | Source |
     |---|---|---|---|
     | Under construction among shipped points | 176 of the added points | 877 (703 labelled + 174 added), a lower bound | devil's advocate, precedent checker |
     | Non functional: under construction / other matched | not counted | 92.5% / 37.9% | devil's advocate, precedent checker |
     | Raw quantity "enough" among the labelled ones | not counted | 51.6% | devil's advocate |
     | Built within a year of the visit, non functional: under construction / other | not counted | 89.9% (317 points) / 10.4% (1,809) | precedent checker |
     | Log loss on the other points when the 877 are dropped | not run | -0.0016 (SD 0.0015; 3 of 5 sides better) | devil's advocate |

   * **Consistency:** the sibling `tanzania_rural_water_points_2015` dropped the cohort (a panel choice, not a curator turn); diabetes_130_us is the rule's case of a paper that excluded rows; differentiated_thyroid_cancer_recurrence kept rows the paper's cohort includes (Lennart, 2026-10-26).
   * **Panel:** the devil's advocate and the precedent checker counted the 877 independently; the devil's advocate recommends keeping them with a note, the precedent checker dropping them; the advocate keeps them (the source's cohort, a partial drop chosen by a second source, noise); the critic drops them and accepts a keep only with a note saying why it differs from the sibling; this is the one point the debate leaves disputed, and the mediator takes the keep.
   * **Reflection:** a question nobody asked: the count was taken only on the rows issue 7 added, and nobody reread the sibling's cohort decision once the register became a source of this record.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented), adding a note | a curation bullet: 877 (703 + 174, a lower bound), 92.5% non functional, and why it differs from the sibling (the competition's cohort) | the source task's cohort; no row selection by an outside match | keeps unbuilt points the actor never sends a crew to; two records of one register decide the cohort differently |
     | B | Drop the 877 matched points | the matched under-construction points leave; a note on the unmatched remainder (about 500) | as the sibling; a planner knows a point is not built | partial; rows chosen by a match with another release |
     | C | Keep, with an under-construction flag column | a column from the register, missing where unmatched | the planner holds the fact | a feature from a second source, missing for a third of the rows |

   * **Recommendation:** A: the rule names the source's cohort, here a source task exists and kept these points, and a drop would make the cohort depend on which points a second release happens to match; B is reasonable if you read "follow the paper's cohort" as applying only to a cohort the paper chose; either way the record says why it differs from the sibling. **Decision:** A, B or C?

   **Notes for the AI:** on A, add a curation bullet with the counts and the reason (the competition's cohort), correct "176 of the added points" in the curation bullet on the added points to "at least 877 shipped points (703 labelled + 174 added)", and add one line to the sibling's record saying why the two differ. On B, read the register for all rows in `_load_raw`, match every point by `_match_key` where the key is unique on both sides, drop those whose register `HARDWARE_PROBLEM` is `UNDER CONSTRUCTION`, give the count and the unmatched remainder in a bullet, update every count; rerun `dataset check` and the probes. On C, add the flag as a categorical column (`Yes` where the matched register record is under construction, `No` where matched otherwise, missing where unmatched) with a bullet naming its source.

   [^s11-leak36]: **LEAK-36** (Must): "A value known at prediction time that rules the outcome out is a cohort question (LEAK-22), not a feature leak." **USE-3** (Must): name the prediction point and what is known then.
   [^s11-leak22]: **LEAK-22** (Must): "When the cohort holds rows that cannot have the outcome, follow the paper's cohort. Cases: diabetes_130_us."

   **Andrej (2026-12-12, ok):** As implemented (A).

   **Resolved (2026-12-12, Andrej):** A: the points stay; a curation bullet gives the count on the shipped 68,012
   points (key unique on both sides, 43,389 matched): at least 879 under construction (705 labelled + 174 added; the
   877 above was counted on the 68,117 points before issue 12 B), 92.5% non
   functional against 37.9% of the other matched points, kept because the competition, the source task, kept them
   (LEAK-22), and why `tanzania_rural_water_points_2015` differs (it dropped 4,762 with no source task to follow). The
   added-points bullet no longer says "176 of the added points". The line in the sibling's record is not written yet
   (another record).

12. **Require the register match to be one to one over the labelled and the added points together, dropping the 105 added points that share a key with a labelled point?**

   * **Problem:**
     - The match that labels the added points checks that its key (name and 0.01-degree cell) is unique among the competition's test points and in the register, but not against the labelled points.
     - 105 added points share their key with a labelled point, and their register label agrees with that point's own label 82.9% of the time against 99.86% for the match as a whole, so some took their neighbour's register record.
     - 99% of the pairs fall in one campaign, so no pair crosses a fold, and the cost is about 18 doubtful labels.
   * **Background:** issue 7 B (2026-12-01) added the test points "that match the register one to one"; its resolution named the 105 and kept them "as matched". Of the 48 disagreements of the whole match on labelled points, 17 fall on these twins, and no pair has identical raw features, so they are two points at one site that one register record labels both[^s12-prov6].
   * **Effect on the task:** about 18 wrong labels in 68,117 rows, negligible on the score; under B the record's "one to one" becomes true.
   * **Experiments:**

     | Measure | Recorded (2026-12-01) | Second round | Source |
     |---|---|---|---|
     | Added points sharing their key with a labelled point | 105, kept as matched | 105 | devil's advocate, claim auditor |
     | Their register label agrees with the twin's label | not checked | 82.9%; 81.9% of the 94 with a single twin | devil's advocate; claim auditor |
     | Agreement of the whole match on labelled points | 99.86% (34,716) | 99.86% | claim auditor |
     | Pairs in one campaign | not checked | 99% (98.9% of 94) | devil's advocate, claim auditor |

   * **Consistency:** no earlier decision labels a hidden test set from another release; the change makes the match meet issue 7's own condition.
   * **Panel:** the devil's advocate and the claim auditor found it independently; the critic first offered a clause in the text, then took the drop; the advocate takes the drop; both sides and the mediator agree on B.
   * **Reflection:** evidence misread: the 105 were counted, and nobody checked what they matched.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 105 | a clause "one to one within the test points" with the 82.9% | 105 more rows | about 18 doubtful labels |
     | B | Key unique over labelled and test points together (implemented) | the 105 leave; 68,012 points | "one to one" becomes true; the twins' label noise gone | 105 rows fewer |

   * **Recommendation:** B: it makes the match what the record says it is, at a cost of 105 rows. **Decision:** A or B?

   **Notes for the AI:** on B, pass the labelled frame to `_label_from_register` and require that the test key does not occur among the labelled points' keys (`_match_key` on their name and coordinates), next to the two uniqueness checks; say so in its docstring and the curation bullet; update every count (8,673 added, 68,012 points, the class shares) in `task_summary`, `curation_comments` and `splits_comment`; rerun `dataset check` and the probes. On A, add the clause with the 82.9% to the bullet on the added points.

   [^s12-prov6]: **PROV-6** (Must): different versions or cuts of one underlying dataset are duplicates when neither adds a distinct task; the register serves here as the label source of the added points, so its match is what makes its label stand in for the hidden one.

   **Andrej (2026-12-12, change):** Option B: Key unique over labelled and test points together.

   **Resolved (2026-12-12, Andrej):** B: `_label_from_register` takes the labelled frame and requires that a test
   point's key does not occur among the labelled points' keys, next to the two uniqueness checks (docstring and
   curation bullet say so). 8,673 points added (105 fewer; 54.3% functional, 7.0% functional needs repair, 38.7% non
   functional, none an exact copy), 68,012 points (59,339 labelled; 54.3 / 7.2 / 38.5%); campaigns 20,852 / 11,928 /
   7,374 / 27,858; 6,177 test points left out. Every count in `task_summary`, `curation_comments`, `grouping` and
   `splits_comment` is redone.

13. **Hide the householders' names in `wpt_name` behind a stable id, or write the departure into the rule on personal names?**

   * **Problem:**
     - 24,938 of the 68,117 shipped point names (36.6%) read "Kwa <name>" ("at <name>'s"), 12,465 with two or more words after "Kwa", each beside coordinates given to about 1 mm.
     - The rule on personal names is a Must and asks only whether names are personal, while the decision of 2026-12-01 kept them because the government published them, which answers whether use is lawful[^s13-clean4].
     - A Must has no exceptions unless a higher Must overrides it or the rule is amended, and the amendment the resolution itself asked for was never written[^s13-must].
   * **Reopens:** Issue 2, settled by Andrej on 2026-12-01 as option A (`wpt_name` as published, householders' names included).
   * **Background:**
     - The sibling `tanzania_rural_water_points_2015` hid the same register's names behind a stable id, agreed by both sides of its panel.
     - A stable id keeps which points share a name (1,714 names recur on 5,695 points in issue 2's count) and the place words (Shuleni "at the school", Zahanati "dispensary"); the register match of issue 7 runs before the id is made.
     - Terms and publication are not evidence for a decision under the rules[^s13-ev4].
   * **Effect on the task:** none measurable on the score; the shipped table places named householders' homesteads.
   * **Experiments:**

     | Measure | Recorded (issue 2, district folds) | Second round | Source |
     |---|---|---|---|
     | "Kwa <name>" names | 21,326 of 59,359 (35.9%) | 24,938 of 68,117 (36.6%), the added points included | precedent checker |
     | Two or more words after "Kwa" | 10,604 (17.9%) | 12,465 | precedent checker |
     | Log loss: as published / stable id / dropped | 0.807 / 0.810 / 0.812 | not rerun | issue 2 |

   * **Consistency:** the sibling took the stable id; the rule on personal names has no other decision, so this would be its first exception.
   * **Panel:** the precedent checker and the devil's advocate found the departure independently; the advocate and the critic both take B unless the rule is amended; the precedent checker recommends a stable id per distinct cleaned name, or for the person part only if the place words carry signal; the mediator takes B.
   * **Reflection:** a weighing call on a reason that does not answer the rule's question, with the rule follow-up the resolution named left undone.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep as published, and amend the rule | names published in a government register count as not personal for the rule, written into it with its case | the source's form | ships householders' names next to their homesteads; the amendment applies to every record |
     | B | A stable id for the person part of "Kwa <name>" (implemented) | "Kwa <name>" becomes "Kwa <id>", the same name the same id | the rule at no measured cost; keeps which points share a name and the place words | one more cleaning step |
     | C | Drop `wpt_name` | the point's name leaves the features | no names at all | loses the place words |

   * **Recommendation:** B: it follows the rule at no measured cost and keeps what the column says about the point; if A stands, the amendment is drafted for you to confirm. **Decision:** A, B or C?

   **Notes for the AI:** on B, as issue 2's notes: in `_clean`, after the register match in `_load_raw`, upper-case and strip `wpt_name`, and replace the rest of a name that starts with the word `KWA` by a stable id from the sorted unique names (`"KWA " + str(i)`); a curation bullet with the share; rerun `dataset check` and the leak probes; the dtypes text fix on the `wpt_name` placeholders follows. On C, drop `wpt_name` and remove it from `FeatureTypes.string`. On A, draft the amendment and its Cases row in the cleaning rules file for the curator, and a CC line.

   [^s13-clean4]: **CLEAN-4** (Must): "Hide the names behind a stable id when they are personal, never behind a random one." **SEL-1** (Must): a task with ethical concerns is out.
   [^s13-must]: principles.md, "Exceptions and amendments": "A Must has no exceptions: only a higher-ranked Must overrides it, and anything else is" an amendment.
   [^s13-ev4]: **EV-4** (Must): a licence or redistribution terms are never evidence; none of them decides a verdict, a marker, a fix or a probe.

   **Andrej (2026-12-12, change):** Option B: A stable id for the person part of "Kwa <name>".

   **Resolved (2026-12-12, Andrej):** B: `_clean` upper-cases and strips `wpt_name` and replaces the words after `KWA`
   by a stable id (`KWA 0` to `KWA 20143`, the name's position among the sorted distinct names), after the register
   match in `_load_raw`. 24,921 of 68,012 names (36.6%) carry an id, 12,455 of them with two or more words after
   "Kwa"; 43,173 distinct names remain. A curation bullet gives the share; the dtypes bullet names the placeholders
   kept as text (`NONE` 3,603, `NOT KNOWN` 22, `UNKNOWN` 3, `NO NAME` 3). No rule amendment is owed.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: whole campaigns, the release (1 A), the extraction columns (3 a), log loss (5 B), the licence note (6 A) and the added test points (7 B) stand on reruns; the fold draw repeats a partition (issue 8) and the "not flat" reading is region coverage, not time (issue 9); new: `amount_tsh` (issue 10), the 877 under-construction points (issue 11, the one point left disputed) and the 105 shared match keys (issue 12); the householders' names reopened (issue 13); the task gamer rejoins DrivenData's public labels to 86% of rows (log loss 0.777 to 0.125); a Provenance line records it, as for any public dataset. First round: ship after changes (mediator), once issue 1 names this release canonical. Claim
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

<details><summary>Second round 2026-12-12: Mediator</summary>

The mediator's issues 1 to 6 are the review's issues 8 to 13.

**Recommendation: ship after changes.** Six issues for the curator (three of them agreed by both sides but changing
rows, features or the split, one reopened, one disputed, one on the leaf the evidence now supports); the rest is text.

**Facts**

**The stationary-relation reading (issue 4 c's basis): measured, and it is region coverage, not time**

Both sides wrote "2012 forward -0.005 against the recorded +0.050". Those are two different designs. The devil's
advocate's rerun repeated the *first* test (whole districts of the campaign as the test half), where the record had 2012
at +0.003 (inconclusive) all along. The +0.050 on which the 12-09 decision rests (2012 trained on the earlier
campaigns against as many points of the other campaigns) was not rerun by anyone. I ran it, with the control the
debate asked for: the same test points (all of 2012) trained on the earlier campaigns only, on the later campaign only,
and on a mix, at one size:

| Training side for 2012 | Points | Log loss (SD) |
|---|---|---|
| earlier campaigns, in full (the record's design) | 32,825 | 0.828 (0.004) |
| as many points of all other campaigns (the record's design) | 32,825 | 0.786 (0.011) |
| earlier campaigns only | 27,907 | 0.828 (0.006) |
| later campaign only (2013) | 27,907 | 0.829 (0.002) |
| mixed, all other campaigns | 27,907 | 0.798 (0.014) |

* The record's gap reproduces: +0.042 (SD 0.012) against +0.050 (SD 0.006).
* Earlier only and later only score the same (gap -0.001, SD 0.007). The mixed side wins because it covers the
  regions of both, not because it holds later time. The direction of time plays no part.
* With the devil's advocate's backward runs (2011 Feb-May -0.011, 2011 Jun-Dec +0.026), the region placebo inside one
  campaign (-0.05 to +0.19), and the record's own line that later points help 2011 Jun-Dec more than earlier ones
  (0.911 against 0.977), the reading is "the relation differs between region blocks; no time effect measured". Read
  literally, SPLIT-8's test (earlier only against "other periods, earlier and later, at the same training size") still
  says not flat. The rule's test does not separate a change over time from a change of place when each period covers
  its own regions. Both sides read it as inconclusive, and so do I.

**Date windows (the split auditor's L-ORDER.windows question)**

The critic dropped date windows after the advocate's argument that their gain "is the neighbour effect the campaign
split removes", backed by the 81% within 1 km under *random* folds. Nobody had measured it for the windows. I did
:

| Test window (visit date) | Training share | Test points | Within 1 km of a training point | Within 5 km | LGA seen in training | Log loss / priors, all | Log loss / priors, no training point within 5 km |
|---|---|---|---|---|---|---|---|
| 2012-10-11 .. 2013-01-26 | 50.0% | 11,168 | 0.7% | 7.5% | 46.2% | 0.896 / 0.954 | 0.890 / 0.940 (9,708) |
| 2013-01-27 .. 2013-02-23 | 66.3% | 11,550 | 1.4% | 15.6% | 70.3% | 0.831 / 0.957 | 0.821 / 0.933 (9,323) |
| 2013-02-24 .. 2013-12-03 | 83.3% | 11,374 | 4.6% | 38.7% | 83.0% | 0.723 / 0.838 | 0.740 / 0.836 (6,957) |

* The argument does not hold. Under the windows, test points rarely have a labelled point nearby (0.7-4.6% within
  1 km), and points with none within 5 km gain as much over the priors as the rest.
* What the windows share with their training side is districts mapped weeks earlier (46-83% of test points in an LGA
  seen in training), not neighbouring points. For an actor during the 2011-2013 roll-out that is what the planner
  held, so the windows are a forward split, not a lookup.
* The tree question [ORDER.windows] asks for three windows "of the use case's size", and the use case names no window
  length. The record took a campaign as the window. The date windows are equal by count, so their lengths are uneven
  (about 3.5 months, 4 weeks and 9 months), and the first sits at the 50% floor.
* So date windows remain an alternative a curator could reasonably take (issue 2, option d). They are not the agents'
  call to make: the window length is a reading of the use case.

**The other facts**

* **The score.** Three refits reproduce the record's 0.846 against 0.889 for the priors (0.840, 0.8457, 0.847). The
  blind reviewer's 1.028 ("worse than the prior") is its own untuned model, and its log loss falls to 0.910 without the
  name columns. The task gamer's count-encoded LightGBM reaches 0.777 and beats the priors on all 5 distinct test sets
  (2011 Jun-Dec 0.812 against the split auditor's prior 0.911). So the split auditor's "no skill over the priors on
  2013 and 2011 Jun-Dec alone" belongs to one configuration, as does the record's "8 of 9". The task has signal on
  every campaign.
* **`amount_tsh`.** The three ablations disagree on the sign: -0.0086 (column auditor), -0.009 (domain practitioner,
  8 of 9 folds), +0.0005 (SD 0.0037, devil's advocate: the record's `regularised` configuration, 3 seeds). The
  devil's advocate's run already is the 3-seed ablation the critic asked for, so I ran no fourth. The mechanism is
  shown either way: within an LGA a blank is 30.7 points more often non functional (66 of 71 LGAs), and 24.6 points
  on points the visit did not read dry. Under a shown mechanism a null score gap clears nothing.
* **The 877 under-construction points.** Two reports counted them independently (devil's advocate, precedent
  checker ): 703 labelled and 174 added, 92.5% non functional against 37.9%, raw quantity "enough" on 51.6%
  of the labelled ones, all four campaigns. 877 is a lower bound: a third of the rows have no strict match (about 1,400
  scaled). Dropping them moves log loss on the other points by -0.0016 (SD 0.0015, 3 of 5 sides better): noise.
* **The public labels.** The task gamer finds 86.0% of rows in DrivenData's public labelled training file (99.98%
  agreement) and 98.7% in its value files. Joining the label takes log loss from 0.777 to 0.125. The remaining
  rows carry labels from the Ministry's public register (the blind reviewer rejoined it at 99.9%).
  Checked against the rules:
  - the task gamer's role file (step 5): "Looking the rows up in the published source file is not a flaw of the task
    (every public dataset allows it): say in one line whether it works, and do not rank it";
  - PROV-15 and EV-4: another collection's version of the data and pretraining overlap "never" change a decision.
    Their one exception, "a published model, rule or set of coefficients that another party fitted on this dataset's
    own rows and labels", does not apply: the pinned repository (commit 70c2e78a) holds the competitors' code, not
    published fitted models or rules.

  So it is one line under Provenance, not an issue. The record never says it, so the line is owed (text fix 1). Both
  sides agree.

**Past decisions**

| Decision | Ruling | Basis |
|---|---|---|
| Issue 1 A: this release ships, the July 2015 register `Duplicate` | **stands** | Tried: the pair test rerun on the campaign folds (sibling's devil's advocate, recounted by its mediator): this release better on 5 of 5 distinct splits by 0.08-0.18; the register's columns and its unmatched points add nothing. PROV-6/7. |
| Issue 2 A: householders' names as published | **reopen** | A departure from a Must with no fact that sets it apart (see issue 6). The resolution itself said CLEAN-4's Cases need the exception, and the rule still has none. |
| Issue 3 a: extraction columns kept with the note | **stands** | Tried on the campaign folds (devil's advocate, domain practitioner): gain 0.051 (SD 0.0025), 9 of 9; `other` 0.257, named types 0.025. The note's numbers hold under the new split. LEAK-38. |
| Issue 4 c: whole campaigns held out | **stands** (the folds' grouping) | Tried: date windows, leave one campaign out, all six groupings, random points (0.587, 81% with a labelled point within 1 km). The mean gap over the priors stays at 0.036-0.042 under every grouping of campaigns. |
| Issue 4 c: the fold draw (3 x 3 from `StratifiedGroupKFold`) | **falls** | Repeats 2 and 3 are one partition: 2 groupings, 5 training sides, 2013 never tested alone. SPLIT-8 counts four periods for 3 repeats only because they allow different groupings (see issue 1). |
| Issue 4 c: the time basis "not flat", leaf L-FORCED.periods | **falls** as a time reading | The gap reproduces (+0.042), but earlier and later training score the same (-0.001). It is region coverage (Facts; see issue 2). |
| Issue 5 B: `log_loss` | **stands** | Tried: accuracy predicts "needs repair" for 305 of 204,351 test points on the campaign folds. The domain practitioner (the actor) accepts log loss. Its disagreement with ranking (a 10-column model: 0.833 against 0.847, ROC AUC 0.689 against 0.722) is information. MET-4 (lesser-standing clause), MET-8. |
| Issue 6 A: licence a note and a release-checklist item | **stands** | EV-4 and its Cases (the Zindi set, Credit Risk Analytics). Nothing new. |
| Issue 7 B: 8,778 test points labelled from the register | **stands**; the key needs tightening | The 99.86% agreement holds (claim auditor). But "one to one" was checked within the test file only: 105 added points share their key with a labelled point (see issue 5). |
| Unargued: under-construction points kept "as matched" (176 named) | **weakened** | The count is 877, not 176, and no curator turn decides the cohort; the sibling dropped it (see issue 4). |
| Unargued: `amount_tsh` kept, 0 set to missing | **weakened** | A shown class-dependent recording handled as cleaning (see issue 3). |
| Unargued: other rows and columns (61 copies dropped, 3 conflicting pairs, quantity/quality/outlet and visit date out, `payment`, `num_private`, coarse groupings) | **stand** | Near-copy scan: 6 keys span campaigns; `payment` gains 0.010, mostly on named pump types; revisits across campaigns: 21 rows. |
| Accepted warnings (`groups_test_groups_few`, `groups_largest_share_high`) | **stand** | They follow from four campaigns, the chosen split (inherent warnings). |

**Overlooked problems and new findings**

| Finding | From | Ruling |
|---|---|---|
| The fold draw repeats a partition; 2013 is never tested alone | split auditor, task gamer, claim auditor | Needs the curator: issue 1 (a split change). |
| The "not flat" reading is region coverage | devil's advocate, my own rerun | Needs the curator: issue 2 (the leaf and the time basis are the curator's set text; the reading now opens FORCED.risk). |
| `amount_tsh` blanks record the visit's finding; `population` weakly | column auditor, domain practitioner, devil's advocate | Needs the curator: issue 3 (a feature change). |
| 877 under-construction points | devil's advocate, precedent checker, sibling mediator | Needs the curator: issue 4 (rows; the only point the debate disputes). |
| 105 added points share their key with a labelled point (82.9% agreement) | devil's advocate, claim auditor | Needs the curator: issue 5 (rows). |
| Householders' names against CLEAN-4 | precedent checker, devil's advocate | Needs the curator: issue 6 (reopened). |
| The public labels rejoin 86% of rows | task gamer | Text (fix 1). The rules make it a line, not an issue. |
| Column recording steps by campaign (78-96% missing in 2011 Jun-Dec and 2012) | column auditor, blind reviewer | Text (fix 6); it follows from the split. |
| `wpt_name` placeholders (`none` 3,609) kept as text, unlike `funder`/`installer`; `district_code` 0 on 26 rows; 233 `installer` case variants | column auditor | Not raised: mild, no class link that matters (`wpt_name` alone 0.506 AUC), and nobody recommends a change. The placeholders go into the dtypes bullet (fix 9); under issue 6 B they become one level anyway. |
| The campaign bounds are calendar cuts (2012/2013 is one push, Oct 2012 to Mar 2013) | split auditor | Text (fix 5). Merging would leave three periods, under SPLIT-8's count. |
| Region groups (21) with more folds | blind reviewer | Not an issue. The tree's groups step takes the unit the use case meets new (a water point, one row each), else whole periods; regions are neither. |
| Prediction point: payment, management, permit and population are read at the visit | blind reviewer | Known: `fit = approximate` names it; the column auditor finds these graded (LEAK-38), apart from `amount_tsh`/`population` (issue 3). |
| Log loss and ranking disagree under the campaign shift | domain practitioner | Text (fix 10), information. |

**Task gamer's exploits**

| # | Exploit | Gain (log loss) | Rule | Note / warning | New or known |
|---|---|---|---|---|---|
| 1 | Join DrivenData's public training labels by coordinates, name, ward, subvillage, funder | -0.61 to -0.69 (0.777 to 0.125) | public-source lookup (task gamer step 5; PROV-15, EV-4) | none in the record | Known kind, holds for every public dataset. Not ranked; one Provenance line owed (fix 1) |
| 2 | Join the dropped visit columns (`quantity`, `waterpoint_type`, `water_quality`, `date_recorded`) | -0.064 to -0.103 | same lookup; the drops follow LEAK-1/LEAK-10 at the prediction point | the drop bullets | Known kind; same line |
| 3 | 10-NN training labels by GPS | -0.05 to +0.05, no consistent gain | neighbour lookup (the split's purpose) | `splits_comment` (0.5-1.7% within 1 km) | Known; not an exploit |
| 4 | Row position | about 0 (adjacent agreement 0.4476 against 0.4481 by chance) | LEAK-24 | none | Not an issue |
| 5 | Exact-copy label copy | none (no key spans two campaigns) | LEAK-19 | duplicates bullet | Not an issue |
| - | 9 folds are 5 distinct test sets, Feb-May counted three times | - | SPLIT-8, SPLIT-33 | `splits_comment` says 5 sides | New in effect: issue 1 |
| - | Campaigns are near-disjoint region blocks; `ward`, `lga`, `subvillage` never transfer | - | - | `grouping.definition` | Known; the split working as intended (fix 5 wording) |

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict: ship stands.** No decision falls. Two are weakened:

* issue 2, the householders' names, a departure from a Must rule at no measured cost;
* issue 4's time-basis reading "measured not flat". The split itself stands, because the tree reaches whole campaigns
  either way.

Four overlooked points are confirmed. None of them changes the score by more than noise. Each is a note, or a small
consistency fix for the curator.

**Model and folds.** The model is regularised LightGBM with 500 trees, 3 seeds, the definition's `_clean`. The folds
are the 5 distinct test sets of the declared 9 campaign folds, weighted 3/1/1/2/2 as in `splits_comment`.
`make_splits()` indexes the shuffled container, so I rebuilt the folds by campaign. The baseline reproduces the record:
log loss **0.8457** against 0.846 recorded, accuracy 0.641.

**Part 1: overlooked problems (confirmed)**

**1. The under-construction cohort: at least 877 shipped points, not 176 (cohort, LEAK-22/LEAK-36; claim accuracy)**

* **Evidence**: 43,295 shipped points match the July 2015 register one to one, by name and 0.01-degree
  cell. Of these, 877 have `HARDWARE_PROBLEM = UNDER CONSTRUCTION`: 703 from the competition's labelled set and 174 of
  the added points. The record says 176, and counts only the added points.
  * Labels: 92.5% non functional, against 37.9% for the other matched points.
  * Raw `quantity` of the labelled ones: 51.6% "enough". So the label means "not yet in service", not a failure.
  * The planner cannot see it from the year: matched points that are not under construction and were built in the
    visit year are 2.7% non functional.
* **Effect**: dropping the 877 from training and test changes log loss on the other points by -0.0016
  (SD 0.0015 over seeds; better on 3 of 5 test sets). That is noise. The base model gives them P(non functional) 0.60.
* **Rule check:** LEAK-22 says "follow the paper's cohort". The competition, the source task, kept these points with
  their label. So keeping them is rule-consistent. The retired sibling dropped them, but it had no source cohort to
  follow (LEAK-36 on raw register rows).
* **Options:**
  * **a. Keep, with a cohort note giving the 877 (703 + 174) and the 92.5%.** Pro: the source's cohort, no row change.
    Con: the two records of one register decide the cohort differently.
  * **b. Drop the 877.** Pro: consistent with the sibling. Con: departs from the source cohort. About a third of the
    points have no match, so some under-construction points remain.
* **Recommendation:** a, and correct the "176" claim in the curation bullet. Per the potential-leak practice this is a
  curator issue of its own.
* **Reflection:** a question nobody asked. The count was taken only on the rows issue 7 added. Nobody re-read the
  sibling's cohort decision after the register became a source.

**2. The stationary-relation reading does not separate time from place (SPLIT-32; time basis of issue 4)**

* **The point:** a campaign is a set of regions, and 96% of a district's points fall in one campaign. The probe's
  contemporaneous side holds other districts of the same campaign, so they are spatial neighbours. The forward side
  holds other regions. A gap therefore measures "other regions" as much as "earlier time". The first-round option table
  noted "a campaign is also a set of regions". That point fell out of the final table, and the recommendation then said
  the measurement "rules out a stationary relation".
* **Test**: the probe's design, run forward and backward, 5 seeds each:

  | Campaign | Direction | Gap (SD) |
  |---|---|---|
  | 2013 | forward | +0.023 (0.020) |
  | 2012 | forward | -0.005 (0.006) |
  | 2011 Feb-May | backward (trained on all later campaigns) | -0.011 (0.008) |
  | 2011 Jun-Dec | backward | +0.026 (0.028) |

  * The record's 2013 reading, +0.049 (SD 0.011, "not flat"), does not reproduce above 2 SD here.
  * Backward gaps are as large as forward ones, so nothing in the gap is about the direction of time.
  * The placebo with no time difference at all
    gives gaps from -0.05 to +0.19 (mean +0.034, SD 0.079). Regions alone produce gaps of this size.
* **Effect on the split: none.** Read honestly, the reading is "inconclusive, confounded with region". The tree then
  goes to FORCED.reason. With no person's reason, it goes to FORCED.groups. The water point has one row, so the groups
  are whole periods: the same campaign folds (L-FORCED.groups instead of L-FORCED.periods). Only an
  `AssumedStationaryRelation` given by a person would lead to random folds. Those score 0.587, with 81% of test points
  having a labelled neighbour within 1 km.
* **Options:**
  * **a. Keep the split, and reword the time basis and the leaf.** Inconclusive, confounded with region; split leaf
    L-FORCED.groups. Pro: true to the evidence.
  * **b. Keep the text as is.** Con: it states a measured change in time that the data does not show.
* **Recommendation:** a.
* **Reflection:** a rule that misled. The stationary-relation test assumes that periods and places are not nested. It
  should say: "where each period covers its own sites, draw the contemporaneous half from the same sites as the
  forward side, or report the reading as confounded."

**3. `amount_tsh` zeros are class-dependent recording, kept without a curator decision (LEAK-10; note only)**

* **Evidence**:
  * 0 is 50.1% non functional, against 22.2% above 0.
  * Within raw `quantity == enough`, 0 is still 39.2% against 15.6%.
  * Within region, the share of zeros rises with status (Mtwara: 26% of functional points, 78% of non functional).
  * The column auditor and the blind reviewer raised it in the first round. The mediator turned it into a cleaning step
    (0 set to missing) plus a "may mean no water" sentence. No issue followed.
* **Effect**: dropping `amount_tsh` changes log loss by +0.0005 (SD 0.0037). Its missing indicator alone
  changes it by +0.0001. The leak exists but carries nothing measurable. `population` behaves the same way
  (-0.0015, SD 0.0016).
* **Recommendation:** keep, with a `Potential leak, kept on purpose:` bullet giving these numbers. Dropping it is
  equally cheap. This is the curator's call.
* **Reflection:** a weighing step skipped. It was handled as cleaning, not as a leak decision.

**4. The "one to one" match ignores the labelled set: 105 added labels are ambiguous (issue 7; claim)**

* **Evidence**: `_label_from_register` checks that a key is unique among the test points and in the
  register, but not against the labelled points. 105 added points share name and cell with a labelled point: 99% are
  in the same campaign and 94% have the same date. Their register label agrees with that labelled point's label only
  82.9% of the time. So some of them took their neighbour's register record.
* **Effect:** at most about 18 wrong labels in 68,117 rows.
* **Recommendation:** require the key to be unique over labelled and test points together (drops 105 rows), or say
  "one to one within the test file" in the text.
* **Reflection:** evidence misread. The 105 were counted and kept "as matched" without checking what they match.

**Looked, and found sound**

* **Near-copies of a point across the split:** 2,751 name and cell keys repeat (7,071 rows). Only 6 span two
  campaigns. Label agreement within a key is 0.614, against a baseline of 0.656 for different names in the same cell.
  These are distinct points (taps of one scheme), not re-visits. No leak.
* **The pair test of issue 1 under campaign folds:** already re-run by the sibling's devil's advocate (register 1.015
  against Pump it Up 0.905, 9 of 9 folds). It holds.
* **`payment`:** gain 0.010 log loss. The gain comes mostly from points with a named pump type, not from
  the `other` level. No sign of a visit reading strong enough to act on.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded | Mine | Verdict | Rule |
|---|---|---|---|---|---|---|---|
| 4 c: whole campaigns, `ForcedGroupedFromTemporal`, L-FORCED.periods | Andrej, 2026-12-09 | the "not flat" reading is region, not time | probe design forward and backward; placebo inside one campaign | 2013 +0.049 (0.011), 2012 +0.050 | 2013 +0.023 (0.020); backward -0.011 / +0.026; placebo -0.05 to +0.19 | split **stands**; time-basis reading and leaf **weakened** | SPLIT-32, SPLIT-8 |
| 1 A: this release ships, the register `Duplicate` | Andrej, 2026-11-30 | B: the Ministry's open register | sibling devil's advocate, campaign folds | districts 0.953 / 0.796 | campaigns 1.015 / 0.905 | **stands** | PROV-6/7 |
| 3 a: extraction columns kept with a note | Andrej, 2026-12-01 | drop: `other` is partly the visit's finding | gain on the campaign folds | 0.049; `other` 0.234; named 0.027 | 0.051 (SD 0.0025); `other` 0.257; named 0.025 | **stands** (numbers hold under the new split) | LEAK-38, LEAK-10 |
| 7 B: 8,778 test points added from the register | Andrej, 2026-12-01 | the labels are not one to one | key against the labelled set | 99.86% agreement; 176 under construction | 105 ambiguous, 82.9% agreement; 174 + 703 under construction | **stands**, claims need fixing (findings 1, 4) | PROV-6 |
| 2 A: names as published | Andrej, 2026-12-01 | B: stable id, which CLEAN-4 (Must) requires | record's table | as published 0.807 / id 0.810 / dropped 0.812 | not rerun: no cost either way | **weakened** | CLEAN-4 |
| 5 B: log loss | Andrej, 2026-12-01 | the competition's accuracy | baseline | 0.846 / accuracy 0.641 | 0.8457 / 0.6412 | **stands** | MET-4, MET-8 |
| 6 A: licence a note | Andrej, 2026-12-01 | a blocker | none (EV-4) | | | **stands** (still a release-checklist blocker) | EV-4 |
| `amount_tsh` / `population` kept, zeros set to missing | first panel | class-dependent recording | ablation | `amount_tsh` cost 0.002 (districts) | +0.0005 / -0.0015 | **stands**, needs a note (finding 3) | LEAK-10 |
| Under-construction rows kept | implicit | the sibling dropped them | drop and refit | not counted | 877; effect -0.0016 (SD 0.0015) | **stands** (LEAK-22: the source's cohort), note (finding 1) | LEAK-22, LEAK-36 |
| 61 copies dropped, 3 conflicting pairs kept, `date_recorded` a non-feature, quantity / quality / outlet dropped | first panel | none found | near-copy scan | | 6 keys span campaigns | **stands** | LEAK-19, LEAK-10 |
| Accepted warnings (few groups; largest 41%) | Andrej, 2026-12-09 | none: the warnings follow from the split (finding 2) | | | | **stands** | SPLIT-33 |

**Issue 2 (weakened)**

* **Case against:** CLEAN-4 is a Must: "Hide the names behind a stable id when they are personal". The curator's
  reason, "the government published them, no law forbids", is about legality. Nearly every dataset we ship is
  published, so publication does not set this case apart. The stable id costs nothing measurable (0.810 against 0.807),
  and the resolution itself said "the rule's Cases table needs the departure as an exception". The rule file still has
  no such exception (`cleaning_features.md`, line 35).
* **Options:**
  * **A. Keep, and add the exception to CLEAN-4's cases.** Pro: the source's form. Con: ships householders' names
    beside coordinates given to about 1 mm.
  * **B. Stable id for "KWA <name>".** Pro: the rule, at no cost. Con: one more cleaning step.
* **Recommendation:** B. If A stands, write the exception into the rule.
* **Reflection:** a weighing call on a reason that does not address the rule's purpose. The rule follow-up was left
  undone.

**Issue 4 (time basis weakened, split stands)**

See finding 2. Reword the time basis: "inconclusive: forward and backward gaps alike, campaigns nest regions" and use
leaf L-FORCED.groups. The folds stay as they are.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position: ship after small changes.** No past decision falls on the evidence. Issue 1 A, issue 3 a, issue 5 B, issue 6 A,
issue 7 B and whole campaigns (issue 4 c) stand. Two parts are weakened: the time-basis reading of issue 4 and issue 2 A.
I concede both. The changes that keep the dataset are a leaf label and time-basis text, three distinct fold groupings,
dropping `amount_tsh`, an under-construction note, and a tighter match key or a clause on it. Points, strongest first.

**1. The public DrivenData labels are not a flaw of the task (task gamer: 0.777 to 0.125)**

* **Claim:** no change, and no issue. At most one line under Provenance: "the labelled set is DrivenData's public
  training file; a row can be looked up there."
* **Evidence:** the join works because 86% of rows *are* DrivenData's published `training_values`/`training_labels`
  (99.98% agree). The record says so: the copy read is DrivenData's own repository, md5-identical to the S3 originals.
  The visit columns (`quantity` and the rest) come back by the same lookup in the same published file.
* **Rule:** the task gamer's own brief: "Looking the rows up in the published source file is not a flaw of the task
  (every public dataset allows it): say in one line whether it works, and do not rank it." The same is true of every
  UCI, OpenML and Kaggle task we ship. The drops of LEAK-1 and LEAK-10 decide what the model is given at the
  prediction point, not what a participant can download.
* **Against the options:** coarsening the keys departs from the data as published (minimal preprocessing). The gamer
  says it does not even work, because name, ward, subvillage and funder still join. Testing only on the 12.7% of
  competition-test rows would make the test the register-labelled 13% alone (an 82.9% to 99.86% label source, see
  point 7), and it would break the campaign hold-out. Neither is a milder remedy than the note.

**2. Log loss stands (issue 5 B)**

* **Evidence:** accuracy predicts "needs repair" for 43 of 204,351 test points (305 on the campaign folds). Log loss
  is 0.846 against 0.889 for the priors, which three independent refits reproduce (0.840, 0.8457, 0.847). The domain
  practitioner, the actor's voice, says: "I accept log loss." The blind reviewer also asks for log loss or balanced
  accuracy over accuracy.
* **Ranking:** the practitioner's 10-column model is better on log loss (0.833) but worse on AUC (0.689 vs 0.722). The
  practitioner calls this "information, not a new issue". No source fixes a ranking metric, and a three-class status
  favours the proper score.
* **Rule:** MET-8 (Should, prefer the probabilities); MET-4's amendment for a practice competition (precedent checker:
  "departs with a reason the rule names"; african_credit_scoring_challenge, loan_default_prediction_imperial_college).

**3. Whole campaigns stand. The "not flat" reading does not (issue 4: I concede the time basis and the leaf)**

* **Concede:** the recorded reading does not reproduce. The devil's advocate gets 2012 forward -0.005 (SD 0.006)
  against the recorded +0.050, and 2013 +0.023 (SD 0.020) against +0.049. The backward gaps are just as large
  (-0.011, +0.026), and a placebo of regions inside one campaign gives -0.05 to +0.19. Campaigns nest regions, so
  the reading measures place as much as time.
* **What follows:** the reading is inconclusive. At FORCED.reason no person has given a stationary reason, and at
  FORCED.risk nobody declines the risk. FORCED.groups then reaches whole periods: the **same folds**, leaf
  L-FORCED.groups, `ForcedGroupedFromTemporal` unchanged. This is a text fix to `split_leaf`, the time basis and the
  splits comment. It is not a split change. (SPLIT-32, SPLIT-8, split tree forced step.)
* **Against date windows** (split auditor, `L-ORDER.windows`): the cuts fall inside the October 2012 to March 2013
  push, so the same regions sit on both sides weeks apart. That is the neighbour effect the campaign split removes:
  81% of test points have a labelled point within 1 km under random folds, against 0.5% to 1.7% across campaigns.
  The split auditor itself recommends keeping campaigns, with the reason written down.

**4. The 9 folds: concede the duplicated partition and take three distinct groupings**

* **Concede:** repeats 2 and 3 are one partition in a different order. The 9 folds have 5 training sides, and 2013,
  the newest and largest campaign (41%), is never tested alone. Folds that share a training side count as one split
  (SPLIT-15's counting). The splits comment says "5 distinct training sides" but not that a whole repeat repeats.
* **Defend:** the headline is no artefact. The mean gap over priors moves only from 0.036 to 0.042 across every design
  the split auditor tried. 2013 sits in a test fold in every repeat, so the newest period is always tested (SPLIT-15,
  Must). 2013 scoring at the priors when held out alone (0.921 vs 0.920, one configuration, one seed) says that
  transfer to ten unseen regions is hard. That is what the task tests, and it is not a defect of the split (the
  split auditor: "not a reason to retire it").
* **Mildest fix:** the split auditor's (b), three distinct groupings that test every campaign alone at least once.
  That gives 7 training sides and 9 folds (SPLIT-33's count), at train shares of 41.5% to 89.2%. Decision 4 c (whole
  campaigns) is untouched. Also reword "8 of 9 folds better" as configuration-dependent (claim auditor: 6 of 9 with
  another regularised LightGBM).

**5. The 877 under-construction points: keep them, with a note (LEAK-36 leads to LEAK-22, follow the source's cohort)**

* **Rule:** LEAK-36 (Must) makes a value that rules the outcome out "a cohort question (LEAK-22)", and LEAK-22 (Must)
  says "follow the paper's cohort". This record's source task is the competition, and the competition kept these
  points with their labels (the devil's advocate's rule check). The sibling's drop is no precedent against that: it
  was a panel choice on a record now retired as `Duplicate`, never a curator turn (the precedent checker: "not the
  same curator deciding one rule two ways"). The sibling also had no competition cohort to follow.
* **Evidence:** dropping them changes log loss on the other points by -0.0016 (SD 0.0015), which is noise. A drop
  would also be partial and chosen by a second source: about a third of rows have no strict match, so roughly 500
  stay. Option (c), a flag column, would be missing for a third of the rows.
* **Concede:** the record's "176" is wrong. It counts only the added points. Write a `Potential leak, kept on
  purpose:` style note: 877 matched (703 labelled + 174 added), 92.5% non functional against 37.9% for other matched
  points, a lower bound, and why they stay. Under the potential-leak practice this note is its own curator issue, with
  (a) as the recommendation.

**6. `amount_tsh`: concede and drop it; `population`: keep it with a note (LEAK-10, LEAK-38)**

* **Concede `amount_tsh`:** the mechanism is shown. Within an LGA, a blank `amount_tsh` is non functional more often
  by a median of 30.7 points (66 of 71 LGAs), and 24.6 points on non-dry points. Its gain sits on `dry` rows. Two of
  three refits improve when it is dropped (-0.0086, -0.009, 8 of 9 folds); the devil's advocate's refit shows no
  change (+0.0005, SD 0.0037). A null gap never clears a shown mechanism, and dropping costs nothing on any refit. It
  is also the closest cousin of the dropped `quantity`. Take the domain practitioner's B.
* **Defend `population`:** it is a register field a planner holds (a design population). Its blank is graded (48.2%
  vs 34.5% non functional), with net gain 0.000. LEAK-38's graded difference stays. Add one line to the
  missing-values bullet.

**7. Issue 7 B stands, but the key is tightened. Issue 2 A is weakened, and I concede it to an id unless CLEAN-4 is amended**

* **The 105 twins (PROV-6):** issue 7's basis holds (99.86% on 34,716 matched labelled points; log loss gain on 9 of
  9 folds). But "one to one" was checked within the test file only. The 105 added points that share a name and cell
  with a labelled point agree with it 82.9% of the time, about 18 doubtful labels. Mildest fix: make the key unique
  over labelled and test points together (drops 105 rows, so the text's "one to one" becomes true). The fallback is a
  clause with the 82.9%.
* **Names (CLEAN-4, Must):** the best case for A is that "Kwa <name>" names a public water point in an open
  government register, a place name rather than a person's record. But CLEAN-4 asks whether the name is personal, not
  whether use is lawful. No higher Must is named, the cases row the resolution itself asked for was never written,
  and the stable id costs nothing (log loss 0.810 vs 0.807). So A stands only if the curator writes it into CLEAN-4 as
  an amendment. Otherwise take B (or the precedent checker's (c), which keeps the place words), as the sibling did.

**Rebuttal**

No new compute. Every number is from the panel reports.

* **Critic 1 (folds, "falls"): I concede the fix and dispute the label.** Option (b), three distinct groupings that
  test 2013 alone, is my point 4 too. What fails SPLIT-8's condition is the protocol's random draw of groupings. The
  decision itself, whole campaigns (issue 4 c), stands: the mean gap moves only from 0.036 to 0.042 across every
  design. So this is a change to the folds, not a fallen decision.
* **Critic 2 (time basis): I concede (a).** I dispute options (c) and (d) as live alternatives.
  * (d), retiring as `Not Representative`, needs a person who declines the risk at FORCED.risk. No one has, and no
    report names a likely shift: the status relation of a single 2011-2013 mapping is not a price or a policy.
  * (c), date windows, cuts the October 2012 to March 2013 push inside the same regions. Shinyanga (3,773 / 1,747
    points), Mara and Tabora straddle the cut. The windows' gain (0.683 to 0.819 log loss, against the priors' 0.839
    to 0.960) is the neighbour effect the campaign split removes: 81% of test points have a labelled point within 1 km
    under random folds, against 0.5% to 1.7% across campaigns. The split auditor itself recommends keeping campaigns.
* **Critic 3 (877 under construction): I dispute the drop.**
  * "Both records cannot be right on the same reasoning" does not hold, because the reasoning differs. LEAK-22 follows
    the source task's cohort. The competition is pump's source task and kept the 877. The register is a list, not a
    task, so the sibling had no cohort to follow.
  * The sibling is retired as `Duplicate`, and its drop was a panel choice, not a curator turn.
  * "The planner knows" is true of the register, not of pump's columns. A drop chosen by a second source's match also
    leaves about 500 of the points in, so it does not end the inconsistency either.
  * The effect is noise (-0.0016, SD 0.0015).
  * I concede the critic's condition: write the reason into both records.
* **Critic 4 to 7 (`amount_tsh`, names, public labels, 105 matches and metric):** agreed with my points 1, 2 and 5
  to 7. One correction: the critic writes that all three reports agree `amount_tsh` carries nothing. The column
  auditor and the domain practitioner both measure an improvement when it is dropped (-0.0086, -0.009). I support
  the mediator's 3-seed ablation; whatever it shows, the recommendation stays: drop it.
* **Text fixes:** I accept the critic's list.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position:** ship, but not as decided. One decision **falls on a rule's own condition** (the split's repeats), two are
**weakened** (the time-basis reading, the names), and two **overlooked problems need a curator decision** (the
under-construction cohort; `amount_tsh`). I concede the task gamer's headline exploit, the metric and the 105 matches
as notes or text fixes, not issues.

**1. The 9 folds do not meet SPLIT-8's own repeat condition, and the newest campaign is never tested alone (SPLIT-8 Must, SPLIT-33, SPLIT-15 by analogy) — falls as built**

* **Evidence.** SPLIT-8 lets whole periods count "only with enough periods that *different groupings* of whole periods
  into three folds give the repeats SPLIT-33 sets ... four periods for 3 repeats". The shipped draw gives 2 groupings,
  not 3: repeats 2 and 3 are the same partition in another fold order (split auditor, table; task gamer: r1f2 = r2f2,
  r0f0 = r1f1 = r2f0). 5 distinct training sides over 9 folds; 2011 Feb-May is test 3 times, **2013 0 times alone**
  (newest, 41.0% of rows).
* **What the duplicate hides.** Each campaign held out alone (split auditor, one seed): Feb-May 0.788 vs prior 0.850,
  2012 0.776 vs 0.884, **Jun-Dec 0.917 vs 0.911, 2013 0.921 vs 0.920**. The claim auditor's independent configuration
  gives Jun-Dec 0.914 vs 0.910. So the recorded "better on 8 of 9 folds" is one configuration's (6 of 9 for two
  others), and the triple-weighted Feb-May is the campaign the model handles best. The mean gap barely moves under any
  design (0.036 to 0.042), so this is about validity of the count and what the folds test, not the headline.
* **Why it went wrong.** The protocol's shuffled `StratifiedGroupKFold` happened to draw 2 of the 6 groupings; the
  "5 distinct training sides" was recorded but read as fine, while the rule's condition is groupings.
* **Options.**
  * (a) Keep as drawn (implemented); the splits comment states that repeats 2 and 3 are one partition, 2013 is never
    tested alone, and the per-campaign scores. Con: does not meet SPLIT-8's stated condition.
  * (b) Three distinct groupings chosen so every campaign is tested alone once, e.g. {Feb-May | 2012 | Jun-Dec+2013},
    {Jun-Dec | Feb-May | 2012+2013}, {Feb-May+Jun-Dec | 2012 | 2013}: 7 training sides, train 41.5-89.2%.
  * (c) Leave one campaign out (4 splits; as heart_disease). Con: below SPLIT-33's 9.
* **Recommendation: (b).** Meets the rule at no cost in data; the newest campaign enters the test alone.

**2. The time-basis reading "measured not flat" does not separate time from place (SPLIT-32, SPLIT-8) — weakened**

* **Evidence (devil's advocate).** Run forward and backward, 5 seeds: 2013 +0.023 (SD 0.020;
  the recorded +0.049 does not reproduce), 2012 -0.005, backward 2011 Feb-May -0.011, Jun-Dec +0.026. A placebo with no
  time difference (regions as pseudo-periods inside one campaign) gives -0.05 to +0.19. Campaigns nest regions (93.7%
  of a district's points in one campaign, point-weighted; the record's 96% is the unweighted mean).
* **Consequence.** Read honestly: inconclusive, confounded with region. SPLIT-8's text for "nothing measured (an
  inconclusive test included) and no person's reason" offers three outcomes, and the first is a person's call to retire
  (`Not Representative`). The second gives the same campaign folds under L-FORCED.groups. So the folds stand, but the
  recorded reason is wrong and the curator now holds a choice the record says he does not have ("periods are the only
  remedy").
* **Also open (split auditor, finding 2):** `ORDER.windows` was answered "no" on campaign windows only. Three windows
  on the visit date over the newer half train on 49.7% / 66.3% / 82.8% (first cut 0.3 points under the floor; one day
  later clears it) and would reach L-ORDER.windows; untested whether their gain is within-region neighbours.
* **Options.** (a) Keep the folds, reword the time basis to "inconclusive: forward and backward gaps alike, campaigns
  nest regions", leaf L-FORCED.groups (DA's rec.). (b) Keep the text (implemented). (c) Date windows on the visit date
  (L-ORDER.windows) after a neighbour check. (d) Retire `Not Representative` (a person's call only).
* **Recommendation: (a).** The text states a measurement the data does not show; (c) and (d) are the curator's to
  weigh, not mine to push. AssumedStationaryRelation stays human-only and is not offered here as a recommendation.

**3. The under-construction cohort: 877+ shipped points, no decision, opposite of the sibling (LEAK-36 Must, LEAK-22 Must) — overlooked**

* **Evidence (DA, precedent checker, sibling mediator).** 877 points (703 labelled, 174 added; a
  lower bound, about 1,400 scaled for the unmatched third) are `UNDER CONSTRUCTION` in the register at the same visit;
  92.5% non functional vs 37.9%; raw quantity "enough" on 51.6%: the label means "not yet built", not a failure. Among
  points built within a year of the visit, under construction 89.9% NF vs 10.4%: the cohort teaches "recent
  construction year → broken", the opposite of the relation on built points. The record names only 176 and says "kept
  as matched"; no CC, no issue.
* **The rule.** LEAK-36: a value known at prediction time that rules the outcome out is a cohort question. The planner
  knows which points are still being built, and they are no repair target (the use case's actor). The sibling, same
  register, same field, dropped 4,762 under exactly this rule. The advocate's best answer is LEAK-22 "follow the
  paper's cohort" (the competition kept them); but the register, the sibling's source, also kept them, and we dropped
  there. The two records of one register cannot both be right on the same reasoning.
* **Effect.** -0.0016 (SD 0.0015) when dropped: noise. Cheap either way, so it is a cohort and consistency call.
* **Options.** (a) keep, with a note giving 877 (703 + 174), 92.5% and the LEAK-22 reason; (b) drop the 877 matched,
  note the unmatched remainder (sibling-consistent); (c) keep and add a flag column (the planner holds it; missing for
  a third).
* **Recommendation: (b)**, or (a) only if the curator holds that the competition's cohort decides, written into both
  records so the siblings stop disagreeing silently. The "176" claim is wrong in either case.

**4. `amount_tsh` blanks carry the dropped "dry" reading; `population` weakly so (LEAK-10) — overlooked**

* **Evidence.** Within LGAs, a blank `amount_tsh` is non functional more often by a median 30.7 points (66 of 71 LGAs),
  24.6 points on non-dry points (column auditor); 79.4% of `dry` points read 0 vs 47.1% of `enough`. The source
  (Wicked Water Points 2017) calls quantity subjective and POPSERVED = 1 "no data" (domain practitioner). The column's
  only gain sits on dry test rows (+0.016 per row), and it costs on all others.
* **Size disputed between reports.** Drop `amount_tsh`: -0.0086 (column auditor, 4 of 5 sides better), -0.009
  (domain practitioner, 8 of 9), +0.0005 SD 0.0037 (DA). All three agree it carries nothing on these folds. A null
  gap does not clear a shown mechanism; under random or district folds it would carry signal.
* **Why it went wrong.** The first panel turned it into cleaning (0 to missing) and a "may mean no water" sentence; no
  leak decision, no `Potential leak, kept on purpose:` bullet.
* **Options.** (A) keep both, with a kept-on-purpose bullet and these numbers (DA); (B) drop `amount_tsh`, note
  `population` (domain practitioner); (C) drop both.
* **Recommendation: (B).** It is the closest cousin of the dropped `quantity`, undocumented beyond one line, and its
  drop costs nothing or improves the score. The mediator should run the decisive ablation once with the record's
  configuration and 3 seeds to settle 0.000 vs -0.009; it changes no option, only the table.

**5. Householders' names kept against CLEAN-4 (Must) — weakened**

* **Evidence.** 24,938 of 68,117 names (36.6%) read "Kwa <name>", 12,465 with two or more words, beside coordinates
  (precedent checker ). The stable id costs nothing measurable (0.810 vs 0.807 log loss, district folds).
  The sibling hid the same names of the same register behind a stable id.
* **Case against.** The curator's reason ("the government published them, no law forbids") answers legality; CLEAN-4
  asks whether names are personal, and EV-4 keeps terms out of decisions. A Must has no exception without a higher Must
  or an amendment; the resolution itself said CLEAN-4's Cases table needs this departure, and `cleaning_features.md`
  line 35 still has none.
* **Options.** (A) keep (implemented), and write the exception into CLEAN-4's cases; (B) stable id per cleaned name
  (match key built before), as the sibling; (C) id only the person part of "Kwa ...", keep place words (Shuleni,
  Zahanati).
* **Recommendation: (B)**, or (C) if place words carry measured signal. If A stands, the rule amendment is owed.

**6. Task gamer: public DrivenData labels rejoin 86% of rows (log loss 0.777 → 0.125); dropped visit columns rejoin 98.7% — conceded as a note, not an issue**

* **Fact holds** (task gamer): 86.0% of rows match a labelled training row (99.98% agree); `quantity` etc. recoverable
  on 98.7% (-0.064 to -0.103 alone).
* **Why I concede.** This is true of every public-source dataset in the benchmark: labels and dropped columns of a UCI,
  Kaggle or competition release can always be joined back; the first panel's task gamer named it "possible, as for any
  public dataset. Not ranked." No rule treats source lookup as a leak. The gamer's best remedy, testing only on the
  12.7% competition-test rows, does not hold: those labels come from the public Ministry register, and the blind
  reviewer joined the CKAN dump by region, ward, subvillage and name at 99.9% agreement. No label-free subset exists;
  coarsening keys fails on name, ward and funder (gamer's own note) and would damage the task for honest models.
* **Remedy (text, no decision):** one clause in `fit_reason` or the curation notes that the labels and the dropped
  visit columns are public and joinable by name and coordinates, as for any public release. If the curator wants it,
  an issue with options (a) note (rec.), (b) coarsen keys, (c) test on register-labelled rows only; I would not open it.

**7. Smaller points: the 105 name+cell matches; the metric — conceded**

* **105 added points** share name and cell with a labelled point; their register label agrees with the twin's own
  only 82.9% (DA) / 81.9% (claim auditor); at most about 18-20 wrong labels in 68,117 rows, 99% same campaign, so
  nothing crosses a fold. The definition's "one to one" is true only within the test file. Text fix: say "one to one
  within the test points" and give the 82.9%; or tighten the key over labelled and test points together (drops 105
  rows) as a change without a decision. Not an issue.
* **Metric (issue 5 B, log loss) stands.** The domain practitioner shows log loss and ranking disagree under campaign
  shift (a 10-column model: log loss 0.833 vs 0.847 but ROC AUC 0.689 vs 0.722, top-20% hit rate 76.1% vs 80.2%).
  That is information: three classes, no source ranking metric, MET-8's proper fallback; accuracy predicts "needs
  repair" 305 of 204,351 times. One line in the metric note, no issue.

**Text fixes (no decision)**

* "176 of the 8,778 ... under construction": 877 (703 + 174) matched in all, a lower bound (if point 3 is not taken up).
* "better on 8 of 9 folds": configuration-dependent; 2011 Jun-Dec and 2013 alone sit at the priors.
* "96% of a district's points": unweighted mean; 93.7% by points.
* `amount_tsh` "outside the four regions, 0 is 46.7%": 50.1% outside the six (labelled).
* Campaign bounds are calendar cuts: 2012/2013 is one push Oct 2012 - Mar 2013 cut at New Year (split auditor 3).
* Column recording steps by campaign (78-96% missing in Jun-Dec and 2012): one sentence in `splits_comment`.

**Rebuttal**

No new compute. The advocate and I agree on six of seven points; one dispute remains (the 877).

**Conceded (agreed):**
* Advocate 1 (public labels): one line under Provenance, no issue. Same as my point 6.
* Advocate 2 (log loss): stands. Same as my point 7.
* Advocate 3 (time basis): the reading falls, the folds stay, leaf L-FORCED.groups. I also accept the argument
  against date windows: the cuts fall inside the Oct 2012 - Mar 2013 push, so the same regions sit on both sides
  (81% within 1 km under random folds, 0.5-1.7% across campaigns). I drop option (c) from my point 2.
* Advocate 4 (folds): three distinct groupings (split auditor b), and "8 of 9" reworded. Agreed. One correction: the
  rule the shipped folds break is SPLIT-8's "different groupings" condition. Whether SPLIT-15 is met (2013 is in a
  combined test fold every repeat) is a separate point and does not save the draw. The fix is the same, so the
  disagreement does not matter.
* Advocate 6 (`amount_tsh` dropped, `population` noted): the same as my point 4.
* Advocate 7: the tighter key (drop the 105) is better than my text-only fallback. I take it. Names: we agree on B,
  unless CLEAN-4 is amended.

**Disputed: advocate 5, the 877 under-construction points (keep with a note).**
* **"Follow the source's cohort" (LEAK-22) does not decide it.** LEAK-22's case, diabetes_130_us, follows a paper
  that *decided* on an exclusion (Strack et al., Sec. 2.3). DrivenData made no decision about these points. It
  published the mapping as it was, and that mapping does not say which points are under construction. The register
  (the sibling's source) also kept them, and LEAK-36 dropped them there anyway. So "the source kept them" was already
  judged insufficient for this same cohort.
* **The sibling being retired does not remove the precedent's reasoning.** The sibling's drop was a panel choice,
  not a curator's. But both sides of its panel and this round's sibling mediator let it stand. The reasoning (the
  planner knows a point is not yet built, so it is no repair target) applies here unchanged.
* **The label is an artefact, not an outcome.** Among the labelled ones, 51.6% have raw quantity "enough", so the
  label means "not yet built", not "broken". Among points built within a year of the visit, the under-construction
  ones are 89.9% non functional against 10.4% for the others. The cohort reverses the construction-year relation on
  a third of its rows.
* **Concede:** the effect is noise (-0.0016, SD 0.0015), and a drop is partial (about 500 unmatched remain). Both
  sides are defensible, so this is a weighing call. It should be **one curator issue** with (a) keep plus a note
  (advocate) and (b) drop the matched rows plus a note on the remainder (mine) as the options. Either way the "176"
  becomes 877 (703 + 174), a lower bound. My recommendation stays (b). I would accept (a) if the note says why the
  cohort differs from the sibling's.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

Fresh panel, unanchored (not read: the record's `## Review` or the first round's decisions).
Model: LightGBM 500 trees, lr 0.03, 31 leaves, min_child 50, lambda 5, col 0.7, row 0.8, cat_smooth 50; `wpt_name`
and `campaign` left out; inputs and folds as shipped. The record's
"regularised LightGBM" parameters are not stated, so mine are an independent configuration.

**Verdict: the claims hold.** Nothing refuted on validity. One claim is fragile across configurations ("better on 8 of 9
folds"). One small label-quality fact is not disclosed: the 105 added points that share a name and cell with a
labelled point. The metric's source quote could not be re-checked (the Wayback Machine refuses the fetch).

**Table**

| # | Claim (where) | Test | Result | Evidence |
|---|---|---|---|---|
| 1 | 68,117 rows; 61 copies dropped; 59,339 labelled + 8,778 added (A16, B15) | rebuild `_load_raw` + `_clean` | holds | 68,117 rows, 61 dropped, 59,339 labelled kept, added share 0.129 |
| 2 | Campaigns 20,885 / 11,940 / 7,385 / 27,907 (C3.8) | count `campaign` | holds |  |
| 3 | Fold table: test sizes, train shares 69.3/89.2/41.5/82.5/48.2%, 5 distinct training sides, Feb-May alone in every repeat (C2.4-C2.17) | shipped splits | holds | training sides 47,232 (x3), 56,177 (x2), 32,825 (x2), 60,732, 28,270 |
| 4 | LightGBM 0.846 vs priors 0.889; accuracy 0.641 vs 0.540; 305 FNR predictions (C2.18, B17) | refit on shipped folds | holds (mean) | 0.840 vs 0.889; accuracy 0.653 vs 0.540; 287 FNR predictions |
| 5 | "better on 8 of 9 folds; only the Jun-Dec+2013 fold loses" (C2.19) | same fit, per fold | **fragile** | 6 of 9: 2011 Jun-Dec held out scores 0.914 against 0.910 for the priors (2 folds), Jun-Dec+2013 0.933 against 0.922 |
| 6 | Random points 0.587; 81% of test points within 1 km of a labelled point (C2.22-23, C3.8) | random 3x3 KFold, BallTree haversine | holds | 0.576; 82.6%. On the shipped folds 0.2-1.7% |
| 7 | "Every point has one row, so no point sits on both sides" (C2.23) | match key of added points against labelled points | holds in effect; one point not disclosed | 105 added points share a name and 0.01-degree cell with a labelled point; of the 94 with a unique labelled twin, 98.9% fall in the same campaign (93.6% on the same date), so no pair crosses a fold. See finding 2 |
| 8 | Register match: 14,393 with coordinates, 8,778 one to one, 54.3/7.0/38.7%; 99.86% agreement on 34,716 labelled (B4) | `_label_from_register` + the same key on the labelled set | holds | 8,778; 0.543/0.070/0.387; 34,716, 0.9986; 6 added rows dated 2004; 120 districts |
| 9 | `quantity` dry 97.0% NF; `quantity_group` exact copy (B6) | crosstab, labelled set | holds | 6,246 labelled (10.5%), 96.9% NF; copy True. The record's 7,166 counts labelled + added rows |
| 10 | `water_quality` unknown 84.3% NF vs 19-49% for the levels that were read (B7) | crosstab | holds (one detail off) | 84.1% (labelled). Read levels range 18.0% (fluoride) to 64.7% ("fluoride abandoned", a small level), not 19-49% |
| 11 | `waterpoint_type` other 81.9% NF; extraction other 80.8%; both other 5,451 (B8, B9) | crosstab | holds | labelled: 82.2%, 80.8% (same 6,430 points in all three extraction columns), 4,739 both |
| 12 | Zeros: four regions all zero, Mwanza 88% / Shinyanga 97%; 23,549 / 23,805 / 24,488 set missing; amount_tsh 70%, 98.6/99.7%; population 1: 53.5% vs 34.6%; Iringa 22% (B12) | per-region zero shares | holds |  (all match; amount_tsh 0 outside the six regions 50.1% NF vs 22.2%; the record says 46.7% "outside the four", on another base) |
| 13 | funder/installer `0` on the same 917 points (B12) | count | holds on the labelled set (777, the same rows); 917 includes added rows, not recomputed |  |
| 14 | `id` random: corr with date 0.004; `recorded_by` constant; `payment_type` 1:1 with `payment` (B11) | corr, nunique | holds | 0.0036; one value; 1:1 both directions |
| 15 | 37 rows dated 2002/2004; 11 built after the recording year (B14) | count | holds | 31 labelled + 6 added = 37; 9 labelled (11 with added, plausible) |
| 16 | 72 exact copies on 39 raw features (B15) | `duplicated` | holds as "72 rows involved" | 72 rows involved, 37 surplus |
| 17 | Three conflicting pairs stay, "2 rows over the model's inputs" (B15, check INFO) | duplicates over the 30 inputs | wording | 3 label-conflicting groups, 6 rows over all 30 inputs incl. `wpt_name`; the check reports 2 rows (it counts differently) |
| 18 | 96% of a district's points in one campaign (C2.1) | `lga` x campaign | holds as a mean over districts | unweighted mean 96.1%; weighted by points 93.7% |
| 19 | Shinyanga carries region codes 11, 14, 17; `num_private` 98.7% zeros (B13) | unique | holds |  |
| 20 | Metric: the leaderboard states the "Classification Rate" (C5.6, E17) | WebFetch of the Wayback capture | untested | web.archive.org refused the fetch. Log loss is computable: no scoring columns, all 3 classes in every test fold (FNR AUC computed on every fold) |

Counts in B6-B8 (7,166 / 2,115 / 7,325 / 7,405 / 5,451) are on the labelled + added raw rows. My labelled-only
counts scale to them (the added share is 12.9%) and give the same percentages.

**Findings, ranked**

1. **"Better than the priors on 8 of 9 folds" depends on the model configuration (C2.19, CHANGELOG line 56).** With
   another reasonable regularised LightGBM, the folds that hold out 2011 Jun-Dec score 0.914 against the priors'
   0.910 (2 of 9 folds). Together with the Jun-Dec+2013 fold (0.933 vs 0.922), 3 of 9 folds lose, on 2 of the
   5 distinct training sides. The mean gain holds (0.840 vs 0.889). What it changes: only the wording. On one of
   the four campaigns, a GBM is at or near the priors, so the "8 of 9" belongs to one configuration. Mildest remedy:
   state it as "8 of 9 for this configuration; 2011 Jun-Dec is at the priors for others (0.914 vs 0.910)". No
   change to the split. (Rule: the evidence rules on reporting a configuration; not a validity issue.)
2. **The 105 added points that share a name and cell with a labelled point carry noisier labels.** Their register
   labels agree with the labelled twin's own label on only 81.9% of the 94 checkable pairs. On the whole match the
   agreement is 99.86%, and 17 of its 48 disagreements fall on these twins. Two distinct points at one site (no pair
   has identical raw features) seem to share one register record, which then labels both. 98.9% of the pairs fall in
   the same campaign, so nothing crosses a fold. The effect is about 20 possibly wrong labels in 68,117 rows,
   negligible on the score. B4 discloses the 105 but says nothing about this lower agreement. Mildest remedy: one
   clause in B4 with the 81.9% figure, or drop the 105 (the stricter one-to-one rule: a register key that no
   labelled point also holds).
3. **Small numeric details (cosmetic).**
   - B7: "19-49% for every level that was read". "Fluoride abandoned" is 64.7% and fluoride 18.0% (small levels).
   - B12: "outside the four regions, 0 is 46.7% non functional". I get 50.1% outside the six (labelled). The bases
     differ, and the direction stands.
   - "96% of a district's points" is the unweighted mean. Weighted by points it is 94%.

**Untested**

- The leaderboard's metric quote: the Wayback capture could not be fetched. The record's E17 quotes it, and
   echoes it.
- The extraction-columns gain decomposition (0.049 / 0.027 / 0.234; stolen pumps 15%) and the stationary-relation
  numbers (+0.050 for 2012) were not refit. They are model-heavy, and the devil's advocate and the split auditor
  cover them. My refit of the 2011 Jun-Dec campaign held out whole (0.914, trained on all other campaigns) is much
  worse than the record's "All other campaigns" 0.869 for the same test points. This adds to finding 1: the
  campaign-level numbers move by about 0.04 between configurations.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

Prediction point (first `curation_comments` bullet): a planner reads the register before a repair round; the visit's
own readings are out. Model: regularised LightGBM, 500 trees, `wpt_name` left out, 9 folds of the declared split
(5 distinct training sides). "Gain" below = log loss without the column minus with it (positive = the column helps).

**Verdict**

Ship after one change or one decision: `amount_tsh` is an unflagged same-visit candidate (problem 1). Everything
else is fine or mild cleaning.

**Problems, ranked**

1. **`amount_tsh` (total static head): its 0 tracks the visit's dropped `dry` reading, carries its only gain on dry
   points, and makes the score worse overall. No `Potential leak` note or decision covers it.**
   - Raw labelled rows outside the six regions where it is never recorded: 79.4% of `dry` points read 0, against
     47.1% of `enough` (column facts). The record itself says "some zeros may mean no water found".
   - Within an LGA (71 LGAs with at least 30 rows each way), the points whose `amount_tsh` is 0 (now missing) are
     non functional more often by a median of 30.7 points (66 of 71 LGAs higher). On non-dry points the median is
     still 24.6 points (58 of 68).
   - Gain on the campaign folds: dropping `amount_tsh` lowers log loss from 0.8463 to 0.8376 (-0.0086; better on
     4 of 5 distinct training sides, one +0.0003). By the visit's quantity reading (a diagnostic only): the column
     helps on `dry` test rows (+0.016 per row) and hurts on all others (`enough` -0.015, `insufficient` -0.010).
     So what it adds is the visit's dry/no-water reading, and what it costs is transfer. Its recorded share also
     steps across campaigns (problem 3).
   - Rule: LEAK-10 (missingness or fill that encodes the outcome, measured conditionally); LEAK-38 does not protect
     it once a conditional test measures the mechanism. The mechanism is not proven: a 0 could also be a district's
     recording habit.
   - Options: (a) drop `amount_tsh` (recommended: the gain it carries sits on dry points, and the score improves
     without it); (b) keep it with a `Potential leak, kept on purpose:` note giving these numbers and an entry in
     `fit_reason`; (c) keep only values > 0 as published (that is the current state, since 0 is already missing):
     not a fix, because the missingness carries the signal.
2. **`population`: its blank (0 and 1 set to missing) is weakly the same mechanism; net gain zero.** Population 1 is
   32.8% of dry points against 16.4% of `enough` (outside the six regions). Within an LGA, missing population is
   non functional more often by a median of 16.1 points (22 of 29 LGAs). Gain: 0.0000 overall; +0.013 per row on
   dry, +0.005 on insufficient, -0.003 on enough. This is a graded difference, not near-certainty. Options: (a) keep it
   and add a line to the missing-values bullet saying that a blank population leans non functional (recommended);
   (b) drop it as well if (1a) is chosen, for consistency.
3. **Column recording steps by campaign (step 4; no bundle warning, because it stays below 95%).** `amount_tsh`,
   `gps_height`, `population` and `construction_year` are 78-96% missing in 2011 Jun-Dec and 2012, against 7-61% in
   2011 Feb-May and 2013 (column facts). The cause is the regions each campaign mapped, which is inherent to
   the chosen split. Remedy: one sentence in `splits_comment` accepting it (the held-out campaigns 2011 Jun-Dec and
   2012 lack the altitude, year, population and head of about 80% of their points). Not a new issue.
4. **`wpt_name` placeholders stay text: `none` (3,609 rows), `Not Known` (22), `Unknown` (3), `No Name` (3).** `none`
   is 73.5% functional against 54.3% overall, while the same placeholders in `funder` and `installer` are set to
   missing. Rule: CLEAN-10. Mild (the probe scores `wpt_name` alone at 0.506 AUC). Remedy: set them to missing, or
   name them in the dtypes bullet.
5. **Smaller cleaning points (CLEAN-10, CLEAN-1), all optional:**
   - `district_code` 0 on 26 Dodoma rows: district codes otherwise start at 1, so 0 is likely a blank. Set it to
     missing, or leave it (26 rows).
   - `installer` has 2,294 levels, but only 2,061 after lower-casing and stripping (233 case variants such as
     `Government`/`GOVERNMENT`). A case fold loses nothing. `funder` has no such variants.
   - `scheme_name` (2,983 rows of 1-2 characters: `K`, `M`, `I`) and `subvillage` (736 rows: `M`, `1`, `I`) look
     truncated. Nothing can be recovered from them, so keep them as published.

**Checked and fine**

- Files: training_values, training_labels and test_values are read. SubmissionFormat is left out with a reason. The
  register is read only for the label. No file is left out without a reason.
- Dtype probe flags: `funder`, `installer`, `payment`, `scheme_name` and `subvillage` are flagged "ordinal_like", but
  all are nominal (`payment` has `unknown`/`other`), so categorical is right. `district_code` and `region_code` are
  flagged "numeric_levels", but they are codes (Shinyanga has 11/14/17, Mtwara 9/90/99), so categorical is right.
- `payment` `unknown` (51.5% non functional; dry 19.2% against 4-12%), `management` `unknown`/`other - school`,
  `scheme_management` missing or `SWC`, `public_meeting`/`permit` missing: these are graded differences consistent
  with nobody to ask at a dead point. No group is near certainty, so LEAK-38's graded case applies and they stay.
- `gps_height` < 0 (1,742 coastal rows, minimum -90): unusual, not impossible (GPS altitude). Keep.
- `construction_year` after the visit year: 11 rows, noted as an anomaly already.
- `num_private`: undocumented, 98.7% zeros, numeric. Keep.
- `extraction_type*` `other`: 7,399 rows, 80.8% non functional, as the kept-on-purpose note states.
- `date_recorded` is a non-feature, `campaign` is the group key only, and `id`, `recorded_by` and `payment_type` are
  dropped. All correct.
- Register-labelled rows never lack coordinates (the match requires them), so a missing longitude marks a
  competition row. The status mix is the same, so this is harmless.
- Location columns under the campaign split: 83% of 2013's test rows have an `lga` and 76% a `region` unseen in
  training. That is the split working as intended; no change.

**Column table**

| column | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| amount_tsh | total static head, "amount water available" | 0 tracks the visit's dry reading | float, 0 -> missing (70%) | leak candidate: drop or note | LEAK-10 |
| funder | funder name | yes | cat, placeholders -> missing | fine | |
| gps_height | altitude | yes | float, 0 -> missing; negatives kept | fine | |
| installer | installer name | yes | cat; 233 case variants | mild cleaning | CLEAN-1 |
| longitude, latitude | position | yes | float, blank GPS -> missing | fine | |
| wpt_name | point name | yes | string; `none` etc. kept | mild cleaning | CLEAN-10 |
| num_private | undocumented | unknown | int | fine | |
| basin | water basin | yes | cat | fine | |
| subvillage | subvillage | yes | cat; truncated values | fine | |
| region, region_code | region, code | yes | cat | fine | |
| district_code | district code | yes | cat; 0 on 26 rows | mild cleaning | CLEAN-10 |
| lga, ward | district, ward | yes | cat | fine | |
| population | people served | blank leans non functional | float, 0 and 1 -> missing | note | LEAK-10 (graded) |
| public_meeting | yes/no | yes | cat Yes/No + missing | fine | |
| scheme_management, scheme_name | operator, scheme | yes | cat | fine | |
| permit | yes/no | yes | cat Yes/No + missing | fine | |
| construction_year | year built | yes | float, 0 -> missing | fine | |
| extraction_type(_group, _class) | pump type | mostly; `other` partly the visit | cat | decided (kept with note) | LEAK-38 |
| management(_group) | manager | yes | cat | fine | |
| payment | how users pay | yes; `unknown` graded | cat | fine | LEAK-38 graded |
| source, source_type, source_class | water source | yes | cat | fine | |
| date_recorded | visit date | no | non-feature | fine | |
| campaign | group key | n/a | cat, no input | fine | |

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict**

**Right with notes.** Holding out whole mapping campaigns is a defensible forced split: one row per point, campaigns
are spatially apart (0.5% to 1.7% of a held-out campaign's points have a point of another campaign within 1 km), and
no entity sits on both sides. But the shipped 3 x 3 folds are effectively 2 groupings and 5 training sides, never
test the newest and largest campaign alone, and hide that the model only beats the priors on two of the four
campaigns. The `ORDER.windows` answer also rests on taking a campaign as the window, which the source does not give.

**Findings, ranked**

**1. The 9 folds are 2 distinct groupings and 5 training sides; 2013 is never tested alone (SPLIT-8, SPLIT-15)**

| repeat | test campaigns | train share |
|---|---|---|
| 1 | 2011 Feb-May / 2012 / 2011 Jun-Dec + 2013 | 69.3% / 89.2% / 41.5% |
| 2 | 2011 Jun-Dec / 2011 Feb-May / 2012 + 2013 | 82.5% / 69.3% / 48.2% |
| 3 | 2011 Feb-May / 2011 Jun-Dec / 2012 + 2013 | 69.3% / 82.5% / 48.2% |

* Repeats 2 and 3 are the same partition in another fold order: a duplicated repeat. The splits comment says "5
  distinct training sides" but not that a whole repeat is repeated.
* Times tested alone: 2011 Feb-May 3, 2011 Jun-Dec 2, 2012 1, **2013 0**. 2013 is the newest campaign (the one
  closest to the forward use case) and the largest (41.0%).
* SPLIT-8 lets four periods give 3 repeats because four periods allow six *different* groupings; SPLIT-15 counts
  splits by their training sides and never offers shared sides toward the count. The protocol's shuffled
  `StratifiedGroupKFold` draws (seed 4267 + repeat) happened to give 2 of the 6. So the task does not get the 3
  repeats SPLIT-8's four-period count assumes.
* Does it matter? Every training side of the four campaigns, scored on its held-out campaigns:

| test campaigns | train share | log loss | priors | gap |
|---|---|---|---|---|
| 2011 Feb-May | 69.3% | 0.788 | 0.850 | +0.062 |
| 2011 Jun-Dec | 82.5% | 0.917 | 0.911 | **-0.007** |
| 2012 | 89.2% | 0.776 | 0.884 | +0.108 |
| 2013 | 59.0% | 0.921 | 0.920 | **-0.000** |
| Feb-May + Jun-Dec | 51.8% | 0.844 | 0.870 | +0.027 |
| Feb-May + 2012 | 58.5% | 0.773 | 0.857 | +0.085 |
| Feb-May + 2013 | 28.4% | 0.831 | 0.894 | +0.064 |
| Jun-Dec + 2012 | 71.6% | 0.874 | 0.903 | +0.029 |
| Jun-Dec + 2013 | 41.5% | 0.950 | 0.922 | -0.028 |
| 2012 + 2013 | 48.2% | 0.870 | 0.913 | +0.043 |

| design | folds | distinct sides | mean log loss | priors | gap | beats priors |
|---|---|---|---|---|---|---|
| shipped 3 x 3 as drawn | 9 | 5 | 0.851 | 0.889 | 0.038 | 6/9 |
| shipped, each side once | 5 | 5 | 0.860 | 0.896 | 0.036 | 3/5 |
| three distinct groupings | 9 | 7 | 0.848 | 0.889 | 0.042 | 6/9 |
| leave one campaign out | 4 | 4 | 0.850 | 0.891 | 0.041 | 2/4 |
| all six groupings | 18 | 10 | 0.853 | 0.892 | 0.039 | 11/18 |

  The mean gap barely moves (0.036 to 0.042), so the headline score is not an artefact of the duplicate. What the
  shipped folds hide: with a campaign held out alone, the model has no skill over the priors on 2013 (0.921 vs
  0.920) and on 2011 Jun-Dec (0.917 vs 0.911); Feb-May, the campaign the model does well on, carries 3 of 9 folds.
  This is information for the curator about what the task tests (two of four campaigns not predictable beyond their
  class mix by this model), not a reason to retire it.
* Options:
  * **(a)** keep as drawn; the splits comment adds that repeats 2 and 3 are one partition and that 2013 is never
    tested alone.
  * **(b)** `_make_splits` with three distinct groupings chosen so every campaign is tested alone at least once, e.g.
    {Feb-May | 2012 | Jun-Dec + 2013}, {Jun-Dec | Feb-May | 2012 + 2013}, {Feb-May + Jun-Dec | 2012 | 2013}:
    7 training sides, still 3 x 3, train shares 41.5% to 89.2%.
  * **(c)** `GroupedSplits(kind="leave_one_group_out")` (as heart_disease): 4 splits, each campaign alone, every
    training side 59% to 89%; fewer splits than SPLIT-33's 9 for this size.
  * Recommendation: **(b)**: it keeps SPLIT-33's count with as many distinct training sides as three groupings of
    four periods allow (7), and puts the newest campaign alone in the test. (c) if the curator prefers no two-campaign
    folds (whose training sides fall to 41.5% and 48.2%).

**2. `ORDER.windows` is answered "no" on campaign windows; date windows keep half the rows (split_tree Order step)**

Tree walk: Survey → `SUR.meets`: the use case reads forward ("which waterpoints will fail"), the surveyed population at
a later round → Order and windows step; `ORDER.order`: yes, `date_recorded`; `ORDER.windows`: the definition answers
no because forward *campaign* windows train on 30.7%, 48.2% and 59.0%. But the source gives no window length; a
campaign is a mapping round, not the use case's horizon. Three equal-count windows on the visit date over the newer half
of the rows:

| test window (visit date) | test points | train share | log loss | priors |
|---|---|---|---|---|
| 2012-10-10 .. 2013-01-26 (2012: 6,353, 2013: 4,983) | 11,336 | 49.7% | 0.819 | 0.953 |
| 2013-01-27 .. 2013-02-22 | 11,188 | 66.3% | 0.780 | 0.960 |
| 2013-02-23 .. 2013-12-03 | 11,687 | 82.8% | 0.683 | 0.839 |

(campaign windows on earlier campaigns: Jun-Dec 0.979 vs 0.924, 2012 0.778 vs 0.885, 2013 0.921 vs 0.920.) The
first cut sits 0.3 points under the floor; one day later clears it. So the order can hold three windows above half if
the window is not a campaign, which would reach `L-ORDER.windows` instead of `L-FORCED.periods`. Untested: whether the
much larger gains in the date windows come from training on points of the same 2013 regions mapped weeks earlier (a
spatial neighbour effect a later-status use case may or may not have); I did not measure neighbour distances for these
windows. And with campaign windows, `ORDER.exception` (training down to 30%) would give three windows (30.7% is
above it); the Comments do not say whether that exception was offered (I did not read the Review). No score should
decide between these.
* Options: **(a)** keep `L-FORCED.periods`, the splits comment stating why a campaign is the window (a repair round
  follows a mapping round); **(b)** temporal windows on the visit date (`L-ORDER.windows`), after measuring the
  within-campaign neighbour effect; **(c)** campaign windows with the 30% exception (`L-ORDER.exception`).
  Recommendation: (a), with the reason written down, unless the curator reads the use case as a continuous stream;
  a question for the curator, not a defect.

**3. The campaign bounds are calendar cuts, not recorded campaigns (minor)**

Rows per month: 2012 is Oct-Dec 2012 (99% from 2012-10-02), and 2013's bulk is Jan-Mar 2013 (25,235 of 27,907), so
"2012" and "2013" are one continuous push from October 2012 to March 2013 cut at New Year (Dec 259, Jan 7,177);
Shinyanga (3,773 / 1,747), Mara (1,394 / 864) and Tabora (1,933 / 370) straddle the cut. A trickle of 100-400 points a
month (Sep-Dec 2011, Apr-Dec 2013, about 3,100 points) sits in the calendar bucket after the main survey. The
grouping definition does say "by the visit date", so this is consistent with what is written; the curator should know
the 2012/2013 bound is a date, not a field team's campaign. Remedy if wanted: bound at the December 2012 dip or merge
2012 into 2013 (three periods would fall under SPLIT-8's count, so the current four are the better choice).

**4. Claim check: "96% of a district's points fall in one campaign"**

Measured share of points in their district's main campaign (region + `district_code`, and `lga`): 93.7%, both keys,
68,117 rows. The 96% may rest on another key or the labelled rows only; a wording check for the claim auditor.

**Checked, no finding**

* Entity leakage: one row per point; exact copies dropped before the split; spatial neighbours across campaigns are
  rare (1 km: 0.8%, 1.7%, 1.5%, 0.5% for Feb-May, Jun-Dec, 2012, 2013).
* Group id: a period key built from the visit date (no similarity cluster); `campaign` and `date_recorded` are no
  inputs.
* Regime: a planner predicting points not yet checked = new points, grouped/forward; consistent with the declared
  `grouped_non_iid`.
* Time probe: only `construction_year` (an input, a build year) and the dropped `date_recorded`; raw order p = 0.92.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Verdict**

Ship. **Fit: approximate.** The register describes a point, and a crew is sent to points not yet checked. But here
the description and the status come from the same mapping visit, and the test is a campaign the model has not seen,
not a later status. That is the gap `fit_reason` names, and I agree with it (USE-3, USE-8). One new issue: two kept
columns still hold the visit's "no water / no users" finding through their zeros (finding 1). **Metric: partly**
(finding 3).

**Findings, most important first**

**1. `amount_tsh` and `population` still hold a visit finding through their blanks (new issue, options below)**

The definition sets 0 to missing in four columns because whole regions left them blank. Inside the regions that do
record a column, the blank is no longer the survey's blank. It is what the enumerator found: no water head, or nobody
using the point. The definition's own note says this for `amount_tsh` ("some zeros may mean no water found").

Measured inside regions where the column is filled for more than half the points (shipped data):

| column | regions | blank: n, non functional | filled: n, non functional |
|---|---|---|---|
| `amount_tsh` | 6 | 8,952, 48.2% | 11,788, 19.9% |
| `population` | 15 | 9,853, 48.2% | 35,020, 34.5% |
| `construction_year` (control) | 15 | 1,127, 44.0% | 43,746, 37.3% |
| `gps_height` (control) | 15 | 884, 38.7% | 43,989, 37.5% |

The quantity column was dropped for being read at the visit. The same mechanism (dry means no head, no users) reaches
these two columns. The source agrees: in the Wicked Water Points paper (ISPRS IJGI 6(8):244, 2017), POPSERVED "value of
1 means either NO DATA AVAILABLE". It also calls quantity "subjective", with "no actual flow measurements". As an
engineer, I hold a design population and a borehole's yield from construction records. I do not hold "0 people" or
"0 head" for a point nobody has visited.

On the shipped campaign folds the two columns carry no gain. Dropping them makes the score better. Regularised
LightGBM, 500 trees, 9 shipped splits, :

| variant | log loss | Δ vs full | folds worse | ROC AUC (not functional or needs repair vs functional) |
|---|---|---|---|---|
| full (shipped features, no `wpt_name`) | 0.847 | 0 | — | 0.722 |
| without `amount_tsh` | 0.838 | −0.009 | 1 of 9 | 0.725 |
| without `population` | 0.840 | −0.007 | 1 of 9 | 0.723 |
| without both | 0.838 | −0.009 | 1 of 9 | 0.725 |
| without the 3 extraction columns | 0.899 | +0.051 | 9 of 9 | 0.677 |
| class priors | 0.889 | | | |

So the mechanism is shown, but the split blunts it: the regions that record the columns change from one campaign to
the next. Under random or district folds it would carry signal. A null gap on these folds does not clear the mechanism.

Options:
- **A.** Keep both columns. Add a "Potential leak, kept on purpose" bullet with the table above.
- **B.** Drop `amount_tsh`, which is also undocumented beyond "amount water available". Keep `population` with a note.
- **C.** Drop both.

Recommendation: **B**. `amount_tsh` is the closer cousin of the dropped quantity reading. Dropping it costs nothing
measurable (−0.009 log loss, 8 of 9 folds better). `population` is a register field I would hold, with its zeros as
the remnant. This is a task change, so it belongs in this PR's issue list.

**2. The prediction point is a cold start that the real register rarely poses (fit approximate, already named)**

Every point in the register was checked by this mapping, so after 2013 a planner holds each point's last status.
Their real question is which points fail before the next round. That is a known entity, a temporal split, with the
last status as a feature (USE-10). One mapping cannot pose it. The campaign hold-out mirrors two real settings:
- the 2011-2013 roll-out, when later regions had no status yet;
- filling the status of points with no recent check, as WPdx's status-prediction tool does (model with DataRobot;
  features include age, district and technology).

So the use case is real (P3), and the fit stays approximate (USE-8; USE-9 gives no direct alternative). Cross-campaign
revisits are negligible: 21 rows share a name and 0.01-degree cell across campaigns (6 points), and no position is
repeated exactly. The campaign groups do not leak through re-mapped points.

**3. Metric: log loss partly scores my decision**

My decision is a ranking for crews: which points to visit first, at the point level within my district. I would rank by
P(not functional or needs repair). Log loss is proper and scores all three classes (MET-8). Accuracy, the
competition's metric, almost never predicts "needs repair", and the record shows this (MET-4 overruled with numbers).
I accept log loss.

One caution for the curator. Under the campaign shift, log loss and ranking disagree:
- A 10-column model (location, altitude, construction year, extraction type, source, funder, installer) scores log loss
  0.833, better than the full model's 0.847.
- It ranks worse: ROC AUC 0.689 against 0.722, and 76.1% against 80.2% broken among the top 20% it flags (base rate
  46.0%).

Log loss partly rewards being less confident across campaigns whose rates of broken points differ. A ranking metric
would track my decision more closely. But no source fixes one, and three classes favour the fallback. Keep `log_loss`.
This is information, not a new issue.

**4. Extraction `other` (decided: kept with a note)**

I hold the installed technology from construction or district records, not the code `other` that an enumerator writes
when the hardware is missing. The columns carry 0.051 log loss here (9 of 9 folds), in line with the record's 0.049.
The kept-on-purpose note names this. I have nothing new beyond it, so I do not reopen it.

**5. Classes and target**

The three classes aggregate the mapping's seven-class status, and the source calls the status classes subjective and
inconsistently defined (Wicked Water Points). For my crews, "needs repair" and "non functional" both trigger a visit.
"Non functional" also covers points that are abandoned or have no water, which a repair crew cannot fix. The
three-class target is the source's own and the closest to what I act on (USE-5). No change.

**Gaps between the dataset and the real decision, ranked**

1. Features and status come from one visit. A cold-start campaign stands in for a forecast of a known point's next
   status (already named in `fit_reason`).
2. Visit findings left in the inputs: extraction `other` (kept, noted), and the blanks of `amount_tsh` and `population`
   (finding 1, not noted).
3. Label noise of a subjective status (source paper). It caps the score and is no reason to retire.

**Sources**

- DrivenData problem description (via the record), the competition's maintenance use.
- Wicked Water Points, ISPRS Int. J. Geo-Inf. 2017, 6(8), 244 (https://www.mdpi.com/2220-9964/6/8/244/htm): how points
  were collected, the status classes, POPSERVED = 1 meaning no data, subjective quantity, duplicates.
- WPdx Rehabilitation Priority and Status Prediction pages
  (https://www.waterpointdata.org/use-data/rehabilitation-priority/,
  https://www.waterpointdata.org/2021/10/07/wpdx-launches-new-rehabilitation-priority-tool): how planners rank
  points today.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: the task is real, the data genuine and the labels sound, but the split by `campaign` should change before inclusion.** As built it is a hold-out of 4 region blocks, and under it the best model's log loss is worse than predicting the class frequencies. The metric and the prediction point should also be stated.

**What I checked**
- **Rows.** Compared with the DrivenData files (pinned GitHub commit): all 59,400 training rows present, coordinates match exactly, labels agree 100% on 57,519 matched rows. 8,717 more rows come from the competition test set, whose labels DrivenData does not publish. 1,774 rows have missing coordinates (source: longitude 0).
- **Test-set labels.** These must come from the Taarifa/CKAN dump (86,945 records). Its coordinates are offset about 1e-3 degrees from DrivenData's, so matched on region, ward, subvillage and name: on 29,040 training rows matched that way the CKAN label agrees with DrivenData 99.9%.
- **Dropped columns.** quantity, water_quality, waterpoint_type, date_recorded and recorded_by are not in the data.
- **What `campaign` is.** The survey wave. Each region is almost entirely inside one campaign (8 regions in exactly one, the others mostly a handful of rows elsewhere). No water point appears in more than one campaign.
- **Recording differs by campaign.** construction_year missing 78% in "2011 Jun-Dec" vs 9% in 2013; amount_tsh missing 61%-96% by campaign; payment="unknown" concentrated in 2012 and 2013.
- **Models.** LightGBM.

**Results (means over folds)**

| Split / features | Accuracy | Balanced accuracy | Macro-F1 | Log loss | Prior log loss | Majority-class accuracy |
|---|---|---|---|---|---|---|
| campaign 3x3, all features | 0.642 | 0.457 | 0.450 | 1.028 | 0.891 | 0.532 |
| campaign 3x3, without wpt_name/subvillage/scheme_name | 0.645 | 0.458 | 0.453 | 0.910 | 0.891 | 0.532 |
| campaign 3x3, without visit-time features | 0.613 | 0.439 | 0.432 | 1.061 | 0.891 | 0.532 |
| campaign 3x3, location only | 0.505 | 0.357 | 0.333 | 1.005 | 0.891 | 0.532 |
| region 3x3, all features | 0.648 | 0.448 | 0.434 | 1.055 | 0.893 | 0.543 |
| 2011-12 train, 2013 test | 0.657 | 0.471 | 0.463 | 1.126 | 0.920 | 0.533 |
| random 3x3, all features | 0.762 | 0.632 | 0.649 | 0.617 | 0.889 | 0.543 |
| random 3x3, location only | 0.664 | 0.506 | 0.526 | 0.723 | 0.889 | 0.543 |

Visit-time features = payment, amount_tsh, population, public_meeting, permit, management, management_group, scheme_management.

**Concerns, most serious first**
1. **The grouping is a hold-out of region blocks, with only 4 groups.** Test sets range from 7,385 to 48,792 rows; the strongest features (ward, lga, subvillage) are all unseen at test time. Every model is miscalibrated (log loss above the prior); accuracy gains only about 0.11 over the majority class. The campaign is a property of when a region was surveyed, not something the use case varies. **Change:** decide the use case. To impute unvisited points in surveyed areas, a random split or one grouped by ward; to transfer to new regions, group by region (21 groups) with more folds. Not the 4-level campaign.
2. **Prediction point.** Status, payment, population, management and permit are all recorded on the same field visit; whoever has them has already seen the pump. Dropping them costs about 0.03 accuracy. **Change:** state the deployment: registry fields only (location, construction, funder, installer, extraction type, source), or say explicitly it is a same-visit classification.
3. **Campaign-specific missingness** lets the model learn the survey wave. **Change:** document it; if the split stays grouped, consider dropping amount_tsh, num_private and population.
4. **The metric is not stated** in the task description or on the DrivenData pages. The minority class (needs repair, 7%) is barely learnable (balanced accuracy 0.46-0.63). **Change:** name a metric; log loss or balanced accuracy over accuracy.
5. **Licence.** The DrivenData rules restrict the data to the competition; redistribution should rest on the Taarifa/Ministry open release; check its licence.
6. **wpt_name is free text with 43k distinct values;** it adds overfitting in grouped splits (log loss 1.03 with, 0.91 without).

**What I could not check**
- The builder's exact join for the 8,717 test-set rows, and why the other 6,133 test rows were dropped (likely no unique match).
- The data licence on the original CKAN/takwimu portal.
- Whether quantity was dropped on purpose: the strongest competition feature, plausibly a leak ("dry" implies non-functional).

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict: gameable, and badly.** The source's public training labels can be joined back onto 86% of rows, which takes log loss from 0.777 to 0.125 on every split. Without outside data the task holds up: row order, duplicates and geography gave nothing beyond noise.

**Baseline and noise floor (log loss, lower is better)**
The prior predicts the training-class frequencies and scores 0.889.
LightGBM default (pandas categoricals) scores 0.875, barely better than the prior, and is unstable: one random column moves it by 0.01 to 0.03.
The honest baseline uses count-encoded high-cardinality categoricals plus regularisation (15 leaves, min_child 200, lr 0.03, 300 trees). It scores **0.777** with accuracy 0.65.
Noise floor: a random column changes it by at most 0.005 per split.

Only 5 of the 9 splits are distinct. r0f0 = r1f1 = r2f0 (test: 2011 Feb-May), r1f0 = r2f1 (2011 Jun-Dec) and r1f2 = r2f2 (2012+2013). The table lists the 5 distinct splits.

| exploit | Feb-May | 2012 | JunDec+2013 | JunDec | 2012+2013 | real exploit? |
|---|---|---|---|---|---|---|
| baseline (log loss) | 0.743 | 0.728 | 0.831 | 0.812 | 0.791 | - |
| row position as feature | ~0 | ~0 | ~0 | ~0 | ~0 | no signal: adjacent-label agreement is 0.4476, against 0.4481 expected by chance |
| exact-duplicate label copy | n/a | n/a | n/a | n/a | n/a | none: no coordinate or name key spans 2 campaigns (14 name keys at most) |
| 10-NN train-label fractions by GPS | +0.03 | +0.05 | -0.05 | -0.01 | -0.00 | no: campaigns are mostly disjoint regions |
| join DrivenData `quantity`, `waterpoint_type`, `water_quality`, `date_recorded` by row key | -0.097 | -0.065 | -0.086 | -0.103 | -0.064 | **yes**: these are observed at the visit, after the prediction point |
| join the public DrivenData training labels (coordinates, name, ward, subvillage, funder, year) | **-0.630** | **-0.613** | **-0.692** | **-0.681** | **-0.659** | **yes**: the label itself |
| both | -0.654 | -0.638 | -0.715 | -0.709 | -0.679 | yes |

(The k-NN row was run on the categorical baseline, so it is a difference from that baseline.)

**Details**
- 98.7% of rows match a row of DrivenData's `training_values` or `test_values` (github drivendataorg/pump-it-up, the commit linked in the task description).
- 86.0% match a labelled training row, and the labels agree on 99.98% of them.
- Mean log loss with the label lookup is 0.125 (0.101 with the joined features too). Accuracy on covered rows is about 1.0.
- The remaining 12.7% are rows from DrivenData's unlabelled test set. Their labels must come from elsewhere. I did not find them in WPDx (Socrata `jfkt-jmqa` / `eqje-vguj`, which have no Tanzanian 2011-13 government data), nor in the  register linked in the task description (a later survey: 3.5% within 50 m, 66% label agreement).
- The removed visit columns can be recovered for 98.7% of rows. `quantity` ("dry") is the strongest, and joining them gives -0.086 even on rows with no label match.

**What the task owner should change**
1. Accept that the labels are public. Most rows are the DrivenData training set, with keys (lat/lon at 6 decimals, wpt_name, subvillage, funder) that identify the row exactly. Either document this as a known contamination of a public competition, or perturb or coarsen the identifying keys. Rounding the coordinates alone does not stop the join: name, ward, subvillage and funder still match. Better: draw the test rows from the part with no public labels, the 12.7% from the competition test set.
2. Dropping `quantity`, `waterpoint_type` and the other visit columns is undone by the same join. That is acceptable only if the public-label issue is addressed anyway.
3. Deduplicate the repeats. 9 splits give only 5 distinct test sets, and Feb-May is counted three times, which overweights it in the mean.
4. Campaigns are nearly disjoint sets of regions, so this is a region holdout. `ward`, `lga` and `subvillage` never transfer, and default LightGBM barely beats the prior (0.875 against 0.889). This is legitimate, but worth stating.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Verdict**

Two departures without a stated reason, both against the sibling built from the same register in the same PR: the
under-construction cohort (LEAK-36 / LEAK-22) and the householders' names (CLEAN-4, a Must). Everything else follows
its precedents or departs with a reason the rule allows. Nothing here argues against shipping; both are text or
row-level changes.

| # | Decision | Standing | Closest precedents |
|---|---|---|---|
| 1 | Under-construction points kept ("kept as matched", 176 named; ~700 in the labelled set uncounted) | **departs without a stated reason** | sibling dropped 4,762 (LEAK-36, LEAK-22); diabetes_130_us (LEAK-22 case); differentiated_thyroid_cancer_recurrence (kept, paper's cohort) |
| 2 | Issue 2 A: householders' names kept in `wpt_name` as text | **departs from a Must; the reason given is not a higher Must** | sibling: names to a stable id (CLEAN-4), agreed by both sides of its panel |
| 3 | Issue 6 A / verdict: licence a note + release-checklist item | consistent | EV-4 and its Cases: lucas_topsoil, Zindi set, corporate_credit_rating_cat (Lennart 2026-09-23, 2026-10-21) |
| 4 | Issue 1 A: this release keeps the task, sibling `Duplicate` | consistent | PROV-6 (arsenic_male_lung); this round's sibling mediator re-ran it on campaign folds: stands, 5 of 5 distinct splits |
| 5 | Issue 5 B: log loss over the competition's accuracy | departs with a stated reason, covered by MET-4's lesser-standing clause | african_credit_scoring_challenge (2026-10-26), loan_default_prediction_imperial_college (2026-11-05 amendment); contrast hiva_agnostic (kept) |
| 6 | Issue 4 c: whole campaigns, `ForcedGroupedFromTemporal`, L-FORCED.periods | consistent | leaf examples lung_cancer_epithelial_genexp, sendy_logistics_challenge; pricing_game_2016_french_fleet (3x3 over three years) |
| 7 | Issue 3 a: extraction columns kept with a `Potential leak, kept on purpose:` note | consistent with LEAK-38's text, one internal tension noted | homesite (graded field kept), kick `WheelType` (dropped once measured) |
| 8 | Issue 7 B: test points labelled from the July 2015 register | no close precedent; consistent with PROV-6 | force_2020 (host-released test labels); here a second release of the same source supplies labels at 99.86% agreement |

**1. Under-construction points: kept here, dropped on the sibling**

Facts:

| | Under construction in the register | Other matched points |
|---|---|---|
| Points | 877 | 42,418 |
| Pump's label non functional | 92.5% | 37.9% |
| Register's `STATUS_GROUP` agrees with pump's label | 100.0% | 99.9% |
| Construction year missing | 35.9% | 34.7% |
| Built in or after the visit's campaign year | 13.1% | 0.8% |
| Built within a year of the visit (campaign year - 1 or later) | 36.1% | 4.3% |
| Campaigns | all four (2013: 420, 2011 Feb-May: 213, 2012: 134, 2011 Jun-Dec: 110) | |

* The register's status for these points is the same reading as pump's label (100% agreement), so "under construction"
  is the state the 2011-2013 visit found, not a later 2015 state: the competition labels an unbuilt point
  "non functional".
* Among matched points built within a year of the visit (2,126), the 317 under construction are 89.9% non functional
  and the other 1,809 10.4%. The cohort teaches "recent construction year -> broken" on a third of its rows, the
  opposite of the relation on built points.
* No rule on pump's own columns finds the cohort: construction year near the visit catches 317 of 877 inside 2,126
  rows. 877 is a lower bound (a third of rows have no strict match; scaled, about 1,400).
* The sibling (same register, same field, same pipeline, 2026-11-29) dropped 4,762 such points under LEAK-36 / LEAK-22
  ("their label is an artefact of construction status"); both sides of its panel and this round's mediator let it
  stand. Pump's definition says only "176 of the 8,778 are recorded as under construction ... kept as matched"; the
  ~700 in the competition's labelled set are not mentioned, and no CC or Resolved turn decides it (no issue in the
  register cites LEAK-22/36 for pump).
* Possible distinguishing fact: LEAK-22 says "follow the paper's cohort", and the competition kept these points
  (differentiated_thyroid_cancer_recurrence kept rows the paper's cohort includes, Lennart 2026-10-26). Against it: the
  register, the sibling's source, also kept them, and we dropped them there; LEAK-36 makes a value known at prediction
  time that rules the outcome out a cohort question, and a planner knows which points are still being built (they are
  no repair target, the use case's actor).

Reflection prompt (issue shape):

**Drop the points the register records as under construction, as the sibling did, or keep them with a note?**

**Problem:**
* 877 shipped points (lower bound) are under construction in the Ministry's register at the same visit that labels
  them; 92.5% are labelled non functional, against 37.9% of other matched points.
* `tanzania_rural_water_points_2015`, built from the same register, dropped this cohort (LEAK-36, LEAK-22); pump keeps
  it with no stated reason, and its notes count only the 176 among the added test points.
* A third of pump's rows cannot be matched, so a drop removes about 64% of the cohort.

| Option | Pro | Con |
|---|---|---|
| (a) Keep, with a note naming the fact that sets it apart (the competition's cohort includes them, LEAK-22) and the numbers above | follows the source's cohort; no partial row selection by a name match | keeps unbuilt points the actor never sends a crew to; inconsistent with the sibling unless the note says why |
| (b) Drop the 877 matched points (LEAK-36), note the unmatched remainder (~500) | consistent with the sibling and LEAK-36; removes most of a cohort outside the use case | partial: the unmatched third stays; drops rows chosen by an external match |
| (c) Keep, add a flag column (under construction; missing where unmatched) | the planner holds the fact; the model can learn it | a feature missing for a third of rows; a value from a second source |

Recommendation: (b), with the remainder in the note: LEAK-36 is a Must, the planner knows a point is not yet built,
and the sibling's drop is the same register's precedent. Take (a) only if the curator holds that the source's cohort
decides here, and then say so in the notes.

Rules: LEAK-36 (Must), LEAK-22 (Must), USE-3.

**2. Householders' names kept in `wpt_name`**

* Facts: 24,938 of 68,117 shipped names (36.6%) read "Kwa <name>" ("at X's place"), 12,465 with two or
  more words after "Kwa", each beside coordinates; `wpt_name` is an input (string).
* CLEAN-4 (Must): "Hide the names behind a stable id when they are personal." The sibling, on the same names of the
  same register, replaced them with a stable id, agreed by both sides of its panel (record lines ~73, ~322).
* Pump's issue 2 A (2026-12-01): "If the government published the names, there is obviously no law that forbids the
  use." That is a legality reading; CLEAN-4 does not ask whether use is lawful, and EV-4 keeps terms out of
  decisions. A Must has no exceptions (principles.md, "Exceptions and amendments"): only a higher-ranked Must
  overrides it, else the rule is amended. No higher Must is named, no exception or amendment is written, and the
  definition's notes do not mention the names at all (B16 cites only "Shuleni", "Zahanati").
* Possible distinguishing fact: names are part of how the register identifies a point (the planner's own key), and the
  name join of issue 7 depends on them. A stable id keeps both (same name, same id), and the join runs in `_clean`
  before the id is made.

**Hide the householders' names in `wpt_name` behind a stable id, as the sibling did, or keep them as published?**

**Problem:**
* 36.6% of shipped point names are "Kwa <name>", half of them a full name, next to the point's coordinates.
* CLEAN-4 is a Must; the sibling applied it to the same names; pump keeps them on a legality reason that is not a
  higher Must, and its notes are silent.

| Option | Pro | Con |
|---|---|---|
| (a) Keep as published, with a note naming the higher principle that overrides CLEAN-4, or an amendment of CLEAN-4 (published names are not "personal" for it) | keeps the name text for the text-capable models | an amendment changes the rule for every record; without one, a Must is broken |
| (b) Stable id per distinct cleaned name (CLEAN-4), categorical; match key built before | consistent with the sibling and the rule; keeps "one name covers several points" | loses words like Shuleni / Zahanati unless they are kept as a separate category |
| (c) Stable id only for the person part of "Kwa ..." names, keep place words (school, dispensary) as text | keeps the informative non-personal names | more cleaning code; a rule for what counts as a person's name |

Recommendation: (b), or (c) if the place words carry measured signal; (a) only as an amendment of CLEAN-4.

Rules: CLEAN-4 (Must), EV-4 (Must), SEL-1.

**3-8. The decisions that follow their precedents**

* **Licence (issue 6 A).** DrivenData's rules forbid redistribution; no licence on its GitHub copy. EV-4 (Must) makes
  terms "a one-line note ... never the reason for a `No`", and "terms that bear on whether a collection may ship the
  data are items of the release checklist" (Zindi set, Credit Risk Analytics). Pump does exactly that; the 8,778 added
  labels come from the register under the portal's attribution terms, noted. Consistent. (Raising it as a curator
  issue at all was more than EV-4 asks, harmless.) The other DrivenData record, nepal_earthquake_building_damage, is
  screened from the government portal's original, which pump cannot do: the register lacks the inputs (sibling's pair
  test).
* **Duplicate (issue 1 A).** PROV-6, sibling mediator this round: stands on the campaign folds (pump better on 5 of 5
  distinct splits by 0.08-0.18 log loss). Consistent.
* **Metric (issue 5 B).** MET-4 keeps a hard-label competition's threshold metric, but its 2026-11-05 amendment lets a
  competition of lesser standing be replaced when measurements favour it; Pump it Up is DrivenData's open-ended
  practice competition, and the notes give the measurement (accuracy predicts "needs repair" for 43 of 204,351 test
  points; 305 on campaign folds). Same shape as african_credit_scoring_challenge and loan_default_prediction_imperial_college. Departs with a reason the rule names.
* **Split (issue 4 c).** The forced step: not flat (2012 +0.050, SD 0.006) and whole periods can be held out ->
  L-FORCED.periods, as lung_cancer_epithelial_genexp and sendy_logistics_challenge. Four campaigns give 5 distinct
  training sides over 9 folds, stated in the notes; the group warnings accepted with the reason. Consistent.
* **Extraction columns (issue 3 a).** LEAK-38's near-certainty test passes (no depth-6 group of 300 above 85.6%) and
  the within-subset difference is graded, the rule's "graded difference ... stays" (homesite's `PersonalField1`).
  Internal tension, not a precedent break: `waterpoint_type` `other` (81.9% non functional) was dropped and
  extraction `other` (80.8%) kept; the notes separate them by the hardware record (34.2% stolen vs 5.4% where only
  extraction is `other`). Also LEAK-38 speaks of "data the data owner released for its own competition"; here
  DrivenData ran the competition on the Ministry's data, a borderline reading of its scope. Neither changes the
  outcome on its own.
* **Added test points (issue 7 B).** No precedent adds a hidden test set's labels from another release; force_2020
  ships host-released test labels. The match agrees 99.86% on labelled points and the register is the same source
  (PROV-6), so consistent in spirit. It inherits finding 1 (176 of the added points are under construction).

**Drift and third exceptions**

* Drift: the sibling's two choices (under-construction drop, names to an id) were the panel's, not a curator turn,
  so this is an inconsistency between sibling records, not the same curator deciding one rule two ways. Issue 2 A is
  a curator decision against a Must.
* No third exception of a kind found: CLEAN-4 has no other decision in the register (pump's issue 2 is its only
  entry); LEAK-36 has none besides its diabetes case.

</details>
