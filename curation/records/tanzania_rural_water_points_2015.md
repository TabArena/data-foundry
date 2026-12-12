---
unique_name: tanzania_rural_water_points_2015
name: Water Points Location in Rural Water Supply - July 2015 (Tanzania Ministry of Water)
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Lost'
original_source: GOV Website
year: '2015'
collection_period: 2011-2015
domain: industry & manufacturing
required_split:
- Random (IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- '# the original dataset page on the Tanzania Government Open Data Portal (offline; Wayback 2018-09-06: "License not specified", created 2015-08-18, resource e41299a9 Tanzania-All-Waterpoints-July-2015.csv)'
- http://www.opendata.go.tz/dataset/water-points-in-rural-water-suppy
- https://web.archive.org/web/20180906230243/http://www.opendata.go.tz/dataset/water-points-in-rural-water-suppy
- '# the portal''s CKAN datastore dump of the July 2015 file (data.takwimu.org resource a94b3653), pinned commit'
- https://github.com/WorldBank-Transport/waterdash/blob/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json
- '# the portal''s Terms and Conditions, 2017 and 2020 versions (Wayback)'
- https://web.archive.org/web/20170203083859/http://opendata.go.tz/pages/kanuni-na-masharti
- https://web.archive.org/web/20200429182821/http://opendata.go.tz/en/pages/kanuni-na-masharti
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-29):** `TBD -> Yes`, priority 4: the Tanzania Ministry of Water's rural water-point register of July 2015 (86,945 points, three-class functionality status), the register Pump it Up was drawn from, as an open-data release; the licence is the portal's general terms (the dataset page says "License not specified") and the only surviving full copy is a CKAN dump cached in a World Bank dashboard repository.
- Source: Ministry of Water and Irrigation, Directorate of Rural Water Supply, "Water Points Location in Rural Water Supply" (file `Tanzania-All-Waterpoints-July-2015.csv`) on the Tanzania Government Open Data Portal (opendata.go.tz, dataset `water-points-in-rural-water-suppy`), 2015; the portal and statistics.go.tz file URLs no longer answer. Full copy: the portal's CKAN datastore dump (data.takwimu.org resource a94b3653-55f4-4455-9bed-42b92d5c4370) committed as `app/data/ckan-waterpoints.json` to github.com/WorldBank-Transport/waterdash (commit 64c18a1e4331f7fcd94faec1cce470ade464dfd2, 2015-12-11; the repo has no licence file). As published (downloaded, measured): 86,945 rows x 17 columns: region, district, ward, village, sub-village, water-point code and name, longitude, latitude, population served, hardware problem, water quality, water quantity, source type, waterpoint type, `STATUS` (7 levels) and `STATUS_GROUP` (functional 46,922, non functional 34,413, functional needs repair 5,610). One table, sorted by region; no date column.
- Licence: dataset page "License not specified" (Wayback 2018-09-06; same on the open.africa mirror). Portal Terms and Conditions (opendata.go.tz/pages/kanuni-na-masharti, Wayback 2017-02-03, read 2026-11-29): "The Tanzania Government grants anybody a royalty-free to use the datasets" for modification or adaptation, applications that "state clearly ... the source of the datasets and the date the datasets were downloaded", and "copying, distribution or transmission of the datasets", not for purposes "inappropriate and/or misleading"; the 2020 version (Wayback 2020-04-29, the same page, then naming the Basic Statistics Portal statistics.go.tz) grants "a royalty-free license to use the information ... for any lawful purposes ... whether commercially or non-commercially", with attribution, under Tanzanian law.
- Use case: a district water engineer or the Ministry (now RUWASA) plans repair and verification visits: from the register's fixed attributes (location, source, water-point type, population served), which points are likely broken or in need of repair; fit approximate (the status is read at the mapping visit, which also records the hardware problem, quantity and quality); collection: `Samples: Over Time`, `Time: Lost`: the register compiles mapping readings without a date per row (37,159 of its rows, 42.7%, match a Pump it Up row by name and 0.01-degree cell, recorded 2011-2013 there); type `Database Snapshot`.
- Split: leaf L-FORCED.random (DB.meets: the model scores the register's points for later status, ORDER.order: no order, the file is sorted by region, FORCED.test: nothing measurable in this release) because no date or id links the rows to a dated release; open: whether a person gives a reason to treat later readings as interchangeable (AssumedStationaryRelation), and whether villages or schemes should be held out (neighbouring standpipes of one scheme share a status).
- Siblings and duplicates: `pump_it_up_tanzania_water_points` (DrivenData competition 7, the same register via Taarifa, 59,400 labelled rows of 2011-2013 with 39 columns): 39,395 of its 57,588 rows with coordinates (68.4%) match a row here by name and 0.01-degree cell, and their labels agree on 97.2%; no coordinate pair agrees to 5 decimals (one exact match), so Pump it Up's coordinates were perturbed or re-recorded. Against Pump it Up's labelled set and this strict key, this register has 27,545 more rows (49,786 of its rows match no labelled Pump it Up row); against the competition's labelled and test points together it has about 10,200 more located points (82,175 against 71,981), about 2,300 of them in districts the competition barely covers (Simiyu, Geita). It is a later extract, mostly of the same readings, but lacks Pump it Up's extraction type, management, payment, funder, installer, construction year, GPS height and permit. A distinct release of one source (PROV-4, PROV-6): the curator decides which one enters, or both with a note. External collections: none.
- Better data: the same page's 2015-2016 file (`all-waterpoints-2015-2016.csv`) would be newer, but no copy was found (404, not in the Wayback Machine, no GitHub copy); WPdx-Basic's Tanzania rows (CC BY 4.0) are NGO mappings of 2005-2008, not the Ministry register, with inconsistent labels.
- Papers and pages: the waterdash dashboard (World Bank Transport, 2015); the Pump it Up competition pages; no paper defines a task on this release.
- Metric: none found (the portal, the waterdash repository and its dashboard define no task); Pump it Up's classification rate belongs to its competition, not to this release; so the fallback `log_loss` (MET-1, MET-11).
- Risks for /add-dataset: `HARDWARE_PROBLEM` describes the failure itself ("NONE" 83.6% functional; any problem 80-96% non functional) and `STATUS` refines the label: drop (LEAK-10); `WATER_QUANTITY` "DRY" (96.6% non functional) and "UNKNOWN", and `WATER_QUALITY` "UNKNOWN" (84.5% non functional), are read at the visit that records the status (LEAK-10, the circular-feature test); `HARDWARE_PROBLEM` "UNDER CONSTRUCTION" (4,770 points, 95.9% non functional) is a cohort question (LEAK-36); `POPULATION SERVED` is 0 on 78.7% of rows (a placeholder) and 1 on 4,184; 74 exact duplicate rows; water-point codes repeat across villages (554 codes, 1,121 rows), so the code is no key; neighbouring standpipes of one scheme (hidden groups, SPLIT-31).
- Priority: gap + (multiclass is thin), use case + (repair planning), source + (the Ministry's own register), shape + (86,945 points, mixed types), risk - (licence by the portal's general terms only, through a third-party cache; same-visit columns).

CC (2026-11-29, Andrej): build the open alternative to pump_it_up if one exists (asked in chat).

**Assessment (AI, 2026-11-29):** review panel (full): don't ship as its own task, `Duplicate` of `pump_it_up_tanzania_water_points` (made in either case: the point's name replaced by a stable id, placeholder names and the unknown source type missing, the two borehole spellings merged, a `splits_comment` and the measured neighbour reliance in `fit_reason`, notes corrected); disputed: PROV-6/PROV-7 (which release stays: issue 1, shared with `pump_it_up_tanzania_water_points`'s issue 1; on the same 34,017 points Pump it Up's inputs win by 0.118 log loss under random folds and 0.157 under district folds), USE-10/USE-9 and TP-2 (the use-case reading and split if this record stays); for the curator: issues 1-2. Priority 3: gap +, use case -, source +, shape +, risk - (the use case is ours and overstates the fit; recommended `Duplicate`).

CC (2026-11-30, Andrej): `No` / `Duplicate` of `pump_it_up_tanzania_water_points` (review issue 1, A: "Keep Pump it Up, this record Duplicate."; PROV-6). The Ministry's July 2015 register is the same water-point register, label and actor as Pump it Up's competition cut: 68.4% of Pump it Up's located points match a point here by name and position, with labels agreeing on 97.2% (99.84% on 34,072 points matched one to one); on the same 34,017 points and folds Pump it Up's inputs score better (log loss 0.585 against 0.703 under random folds, 0.796 against 0.953 under held-out districts), and this release's columns add nothing on top. The folder leaves the working copy; issue 2 (use case and split) is moot.

**Assessment (AI, 2026-11-30):** retired as `Duplicate` on the curator's mark: `suggestion` `No`, marker `Duplicate`, `v2_path` cleared, the dataset folder removed from the working copy. The evidence is the pair test of the review (5 folds x 2 seeds, untuned LightGBM, 34,017 matched points with one label). Pump it Up's record names this one as the duplicate; whether a larger Pump it Up can be built from both releases is answered in Pump it Up's review (issue 1).

**Assessment (AI, 2026-12-12):** the question the 2026-11-30 line leaves to Pump it Up's review (whether a larger Pump it Up can be built from both releases) is answered there in issue 7 (B): Pump it Up's 8,778 added test points take their labels from this register. The second review round left the retirement standing: on Pump it Up's campaign folds (5 distinct training sides) Pump it Up's inputs win 5 of 5 by 0.082-0.176 log loss, and this register's inputs score worse than the class prior on all 5.

**Assessment (AI, 2026-12-12):** `pump_it_up_tanzania_water_points` keeps the points this record dropped as under construction (at least 879 of its 68,012 points match one here; its review issue 11 A, Andrej, 2026-12-12): that dataset follows the competition's cohort, its source task, which kept them with their labels (LEAK-22); this release had no source task, so its panel dropped the 4,762 points.

CC (2026-12-12, Andrej): the retirement as `Duplicate` of `pump_it_up_tanzania_water_points` is correct; confirmed after the second review.

## Review

**Outcome:** not added; retired on 2026-11-30 as `No` (`Duplicate` of `pump_it_up_tanzania_water_points`, issue 1
A); the folder is removed and issue 2 is moot. As added and reviewed: the Tanzanian Ministry of
Water's rural water-point register of July 2015, from the government portal's datastore dump: is a rural water point
functional, functional but in need of repair, or not functional; 81,991 points x 10 features (place, coordinates, an
id of the point's name, source type, population served), random 3 x 3 folds, fallback `log_loss`. The review panel recommends not shipping it as its own task: it
is the same register, label and actor as `pump_it_up_tanzania_water_points`, and on the same 34,017 points and folds
Pump it Up's inputs score far better under random and district folds, while this release's columns add nothing on top.
Validity: what the mapping visit read is out (hardware problem, water quantity and quality, the outlet type), points
under construction are out, and the use case as written overstates the fit (both sides agree); value: random folds
give skill 0.273 over the class prior, nearly all from neighbours' status, and held-out districts only 0.023-0.026
(tuned); quality: the point's name, often a householder's, is now a stable id, placeholders and an unknown source type
are missing, notes corrected. Weighed: the Ministry's own first-party release with 22,652 more rows than Pump it Up's labelled set (+; against the competition's labelled and test points together about 10,200 more located points, about 2,300 of them in districts the competition barely covers, Simiyu and Geita) against a
copy of one register that carries none of the inputs that score the task (-).

**Main points:** Decided: Pump it Up keeps the task and this record is its `Duplicate` (1); the use case and split
are moot (2). Second round (2026-12-12, for Andrej): the retirement stands; no issue reopened.

**Record judgment:** valid as data, not as its own task. A government register with a three-class status, real and
tied to the portal's release by md5 at a pinned commit; the licence is the portal's general terms, a note for the
release checklist. Its rows are mostly the points Pump it Up was drawn from, with fewer columns.

**Issues for Andrej:**

1. **Ship one of the two Tanzanian water-point releases, and which?**

   * **Problem:**
     - `pump_it_up_tanzania_water_points` is DrivenData's competition cut of the same water-point register, with the
       same three-class label and the same actor: 68.4% of its located points match a point here by name and
       position, the labels agree on 97.2%, and on 34,072 points matched one to one they agree on 99.84%.
     - Two cuts of one dataset ship only when each gives a distinct task, and nobody has stated one for this
       release[^prov6], so two copies of one task would count twice in the benchmark.
     - Pump it Up keeps the inputs known before a visit (extraction type, management, payment, funder, installer,
       construction year and more), while this release has about 10 columns, mostly place.
   * **Background:**

     | | This dataset | `pump_it_up_tanzania_water_points` |
     |---|---|---|
     | Points | 81,991 (22,652 more than the labelled set; about 10,200 more against labelled and test points, about 2,300 in Simiyu and Geita) | 59,339 labelled |
     | Features after the agreed drops | 10: place, coordinates, name id, source type, population | 28 + name: also funder, installer, construction year, extraction, management, payment, permit, altitude |
     | Publication | the Ministry's register, July 2015 (first party) | the competition's cut, 2011-2013 readings |
     | Licence | the portal's terms allow reuse with attribution | DrivenData's rules give the data for competition use only |

   * **Effect on the task:** two copies of one task would count twice in the benchmark; this release alone is mostly
     a neighbour lookup (skill 0.273 over the class prior with its place columns, 0.035 without, under random folds).
   * **Experiments:** the pair test on the 34,017 matched points with the same label (mediator): each release's
     inputs on the same rows and folds, 5 folds x 2 seeds, untuned LightGBM (300 trees); log loss (lower is better) /
     accuracy:

     | Split | Class prior | This release's inputs | Pump it Up's inputs | Both |
     |---|---|---|---|---|
     | random points | 0.890 / 0.546 | 0.703 / 0.683 | 0.585 / 0.753 | 0.581 / 0.755 |
     | held-out districts (146) | 0.893 / 0.545 | 0.953 / 0.550 | 0.796 / 0.658 | 0.834 / 0.657 |

     Pump it Up's inputs win on every fold of both splits, and with logistic regression too (by 0.100 and 0.107 log
     loss); this release's columns add 0.004 on top of Pump it Up's under random folds and make it worse under
     district folds. On this full release with tuned models, held-out districts reach log loss 0.853-0.856 against
     0.875 for shuffled labels: a small but real signal.
   * **Consistency:** earlier pairs kept the larger release (ai4d_lab_tanzania_tourism_classification_challenge over
     the 2020 cut tanzania_tourism_prediction; nci_aids_antiviral_screen, the NCI's own screen, over the challenge cut
     hiva_agnostic), where the losing copy added nothing the task needed; here the smaller copy carries the inputs that
     score it, which sets the case apart. The licence plays no part[^ev4].
   * **Panel:** the advocate argued for this release (more points, the Ministry's own) and the critic for Pump it Up
     (the register's build and operation columns); both named this pair test as the decider beforehand, and both
     conditions for `Duplicate` are met under either split.
   * **Sibling:** `pump_it_up_tanzania_water_points` asks the same question; decide once, the sibling's issue 1
     carries the same options.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep Pump it Up, this record `Duplicate` | this record gets `No` with `Duplicate`, the folder is retired | the release with the inputs keeps the task; one copy of the register | loses the extra points and the first-party release |
     | B | Keep this release, Pump it Up `Duplicate` | Pump it Up's record gets `No` | the Ministry's own release; 22,652 more rows than the labelled set (about 10,200 more against labelled and test points, about 2,300 in districts the competition barely covers) | carries none of the inputs that score the task; near the prior on new districts |
     | C | Keep both (implemented) | both folders built and shipped, decision open | none measured | one task counted twice |

   * **Recommendation:** A: the pair test favours Pump it Up's inputs on every fold of both splits, as both sides of
     the panel had agreed would settle it; the licence goes into Pump it Up's release notes. **Decision:** A, B or C?

   **Notes for the AI:** mark the same letter in both records. On A, set `suggestion: 'No'` with the `Duplicate`
   marker naming `pump_it_up_tanzania_water_points`, clear `v2_path`, remove the folder, add a CHANGELOG line and a
   CC line citing review issue 1 and the pair test; Pump it Up's record names this one as the duplicate; issue 2 then
   closes as moot. On B, Pump it Up's record gets `No` with `Duplicate` naming this one (its folder removed, a
   CHANGELOG entry), and issue 2 is decided. On C, a PROV-7 line in both records saying why the tasks are
   distinct, and issue 2 is decided.

   [^prov6]: **PROV-6** (Must): different versions or cuts of one underlying dataset are duplicates when neither adds
     a distinct task. **PROV-7** (Must): records that share a source but give different tasks are not duplicates; the
     comments must state why they are distinct tasks. Precedents: tanzania_tourism_prediction became a `Duplicate` of
     ai4d_lab_tanzania_tourism_classification_challenge (2026-11-05, Lennart); hiva_agnostic was retired for
     nci_aids_antiviral_screen (2026-11-02, Lennart).
   [^ev4]: **EV-4** (Must): a licence or redistribution terms are never evidence for a verdict; they are a note and
     an item of the release checklist.

   **Andrej (2026-11-30, change):** Option A: Keep Pump it Up, this record Duplicate.

   **Resolved (2026-11-30, Andrej):** A. This record is `No` with the `Duplicate` marker naming
   `pump_it_up_tanzania_water_points` (PROV-6, the pair test above), `v2_path` cleared and the folder removed from the
   working copy; the CC line is in the comments. Pump it Up's issue 1 is resolved the same way, and issue 2 here is
   moot.

2. **Only if this record stays: fill in points within mapped villages, or hold out whole districts?**

   * **Problem:**
     - The use case says a district engineer ranks the register's own points before a visit, but that engineer holds
       each point's own last status, which this task withholds, so both sides agree the use case as written overstates
       the fit[^use10].
     - Under the random folds the score is a lookup of neighbours' status from the same reading; holding out whole
       districts (the framing Pump it Up ships) leaves a small but real signal.
     - Moot if issue 1 makes this record `Duplicate`.
   * **Experiments:** this release's inputs, all 81,991 points; skill = 1 - log loss / log loss of the class prior
     (higher is better):

     | Split | Model | Log loss | Accuracy (majority) | Skill | Folds above shuffled labels |
     |---|---|---|---|---|---|
     | random (implemented) | LightGBM, untuned, 3 folds | 0.633 | 0.724 (0.569) | 0.273 | |
     | random, no place columns | LightGBM, untuned | 0.840 | | 0.035 | |
     | whole wards | LightGBM, untuned | 0.802 | | 0.080 | |
     | whole districts | LightGBM, tuned, 5 folds x 2 seeds | 0.856 | 0.574 (0.566) | 0.023 | 10 of 10 |
     | whole districts | logistic, tuned, 5 folds x 2 seeds | 0.853 | 0.577 (0.566) | 0.026 | 10 of 10 |

     Under random folds 84.4% of test points have a labelled point within 1 km; in the top fifth of the model's
     ranking 85.5% of points need a visit, against 43.1% overall (domain practitioner).
   * **Consistency:** Pump it Up ships whole districts held out; one register should get one split (precedent
     checker). A small real signal on unseen groups is weighed as forest_fires was[^tp2].
   * **Panel:** the advocate accepts the fill-in reading with the numbers stated; the critic calls it a use case
     rephrased to fit the data, and the domain practitioner a data-cleaning aid rather than a maintenance
     decision[^use9].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Random, repair-planning use case (implemented) | `L-FORCED.random`, use case as written | no change | overstates the fit (both sides agree) |
     | B | Fill-in within mapped villages | same random folds; `L-FILL.random`, `RetrospectiveFillIn`, use case rewritten | honest text for what the score measures; skill 0.273 | a data-cleaning aid more than a decision; the use case rephrased to fit the data |
     | C | Whole districts held out, as Pump it Up | `L-FILL.whole` grouped by district | the same split as the sibling; an area not yet checked | skill 0.023-0.026; accuracy 0.574-0.577 against 0.566 |
     | D | Retire under C as too small | `No` with `No Signal` | no near-empty task in the benchmark | the signal is real, if small |

   * **Recommendation:** none needed under issue 1 A. If this record stays: B, the only reading under which the data
     has more than a trace of signal and the text says what is measured; D if you read the use case as an area
     nobody has checked. **Decision:** A, B, C or D?

   **Notes for the AI:** B: rewrite `use_case` and `fit_reason` to "fill in the status of a point within a mapped
   village", set `split_leaf = "L-FILL.random"` and the time basis to `RetrospectiveFillIn`, update `splits_comment`;
   C: `Grouping(on="district")`, 3 x 3 grouped folds, `split_leaf = "L-FILL.whole"`; then `dataset check`, the
   group probes and the task probes. D: `suggestion: 'No'` with `No Signal`, the tuned table in a CC line.

   [^use10]: **USE-10** (Must): for a known entity, its history is legitimate: the split is temporal and the previous
     outcome is a feature. **USE-8** (Must): the fit of the data to the use case is stated, and an approximate fit
     says what stands in for what.
   [^use9]: **USE-9**: a use case rephrased only to excuse a gap is no use case.
   [^tp2]: **TP-2** (Should): step 1, tuned models of several families against the same pipeline on shuffled labels
     (a signal here); step 2, whether the signal is large enough to change the decision, is the curator's call.
     Precedent: forest_fires, retired as too small (2026-11-11).
     **SPLIT-4** (Must): the split follows what the deployed model meets; the gap between splits never decides.

   **Resolved (2026-11-30, Andrej):** moot: issue 1 A retired this record as `Duplicate`, so no use case or split
   ships; `dataset.py` was not changed before the folder was removed.

**Review panel:** Second round (second-round mediator, 2026-12-12): the retirement stands and no issue reopened; re-tested on Pump it Up's campaign folds (5 distinct training sides), Pump it Up's inputs win on 5 of 5 by 0.082-0.176 log loss and the register's inputs score worse than the class prior on all 5. First round: don't ship as its own task; `Duplicate` of `pump_it_up_tanzania_water_points` (mediator). Claim
audit: 35 claims, 28 hold, 4 slightly wrong (fixed), 3 untested (the archived licence and page quotes). Blind review:
include only with changes; main concern that the random split measures spatial smoothing. Task gamer: best gain 0.021
log loss from neighbour pooling, against a noise floor of 0.008. Debate: agreed on the drops of the visit readings,
the cleaning, the names behind a stable id and the licence as a note; disputed: which release stays (issue 1, settled
on data by the pair test) and the use-case reading with its split (issue 2).

<details><summary>Mediator</summary>

**Mediator: tanzania_rural_water_points_2015 (2026-11-29)**

**Judgment record**

```text
Verdict: don't ship as its own task; Duplicate of pump_it_up_tanzania_water_points (PROV-6), decided in the cross
item. The changes below apply in either case (they are cheap and agreed by both sides).
Validity: LEAK-10/38 triggered, fixed (four visit columns dropped; agreed); LEAK-36 cohort; USE-10/USE-8: the
use case as written overstates the fit (both sides agree); split: random fill-in or district hold-out is the
curator's reading (moot if Duplicate). PROV-6 triggered: on the same 34,017 points and folds, Pump it Up's inputs
beat this release's by 0.118 log loss (random) and 0.157 (districts); this release's inputs add 0.004 to Pump it
Up's under random folds and nothing under districts. PROV-7: no distinct task stated.
Value: TP-2 step 1 holds on held-out districts (tuned models beat shuffled labels on 10 of 10 folds), but the signal is
small (skill 0.023-0.026, accuracy 0.574-0.577 against 0.566): step 2 is the curator's call if the record survives.
Quality: CLEAN-4 fix (point names); CLEAN-10/12 fixes; four note corrections.
Procedure: EV-4: licence a note, builder issue 1 withdrawn; issue 3's licence reason struck.
For the curator: the cross item (which release; settled on data by option d), then, only if this record stays, the
use-case reading and TP-2 step 2.
```

**Decisive experiments**

**1. Option d: the two releases on the same points (PROV-6)**

**Matching.** The point name plus a 0.01-degree cell, as in the builder's overlap, on this release's shipped frame
(81,991 rows) and Pump it Up's 57,588 located training rows. I kept keys unique on both sides: **34,072 one-to-one
pairs**, labels agree on **99.84%**, and I used the **34,017** pairs with the same label (shares 54.6 / 7.4 / 38.0%).
The builder's 39,395 counts many-to-one matches on the raw table (under-construction points included); its 97.2%
agreement is on that wider set.

**Inputs.** (i) this release's 10 shipped features; (ii) Pump it Up's features after its agreed drops (`quantity`,
`quantity_group`, `water_quality`, `quality_group`, `waterpoint_type`, `waterpoint_type_group`, `date_recorded`, plus
`id`, `recorded_by`, `payment_type`; zeros, population 1 and the organisation placeholders as missing), rebuilt from
the raw files so the sibling's in-progress edit was not imported; (iii) both. Same encoding for all (categorical up to
300 levels, frequency plus code above). LightGBM (300 trees, lr 0.05, 31 leaves, untuned) and logistic regression
(one-hot, C = 1). 5 folds x 2 seeds; district folds group by this release's `district` (146 districts).

| Split | Inputs | LightGBM log loss (SD) | LightGBM accuracy | LightGBM skill | Logistic log loss | Logistic accuracy |
|---|---|---|---|---|---|---|
| random | class prior | 0.890 | 0.546 (majority) | 0 | 0.890 | 0.546 |
| random | (i) this release | 0.703 (0.003) | 0.683 | 0.210 | 0.793 | 0.611 |
| random | (ii) Pump it Up | **0.585** (0.004) | **0.753** | **0.343** | 0.693 | 0.697 |
| random | (iii) both | 0.581 (0.004) | 0.755 | 0.347 | 0.690 | 0.698 |
| districts | class prior | 0.893 | 0.545 (majority) | 0 | 0.893 | 0.545 |
| districts | (i) this release | 0.953 (0.056) | 0.550 | **-0.066** | 0.942 | 0.478 |
| districts | (ii) Pump it Up | **0.796** (0.061) | **0.658** | **0.109** | 0.835 | 0.634 |
| districts | (iii) both | 0.834 (0.071) | 0.657 | 0.067 | 0.850 | 0.635 |

Paired differences per fold (10 folds each):

| Split | Model | (ii) minus (i), log loss (SE) | (ii) minus (i), accuracy | (iii) minus (ii), log loss (SE) | (iii) minus (ii), accuracy |
|---|---|---|---|---|---|
| random | LightGBM | -0.118 (0.001) | +0.071 | -0.004 (0.001) | +0.002 |
| random | logistic | -0.100 (0.002) | +0.085 | -0.003 (0.000) | +0.001 |
| districts | LightGBM | -0.157 (0.008) | +0.108 | +0.038 (0.008) | -0.001 |
| districts | logistic | -0.107 (0.022) | +0.156 | +0.015 (0.010) | +0.002 |

**What it settles.** On the same points and folds, Pump it Up's inputs win by a wide margin under both splits and both
model families, on every fold. Under random folds, adding this release's columns to Pump it Up's improves log loss by
0.004 (accuracy +0.002). Under district folds, it makes the model worse (the place codes overfit). This release's rows
add neighbours but no input Pump it Up lacks: on all 81,991 of its own points, with 2.4 times the points, its random
log loss is 0.633 (skill 0.273, split auditor), still short of Pump it Up's inputs on the 34,017 matched points (0.585,
skill 0.343). The two sides set the condition before the run. The critic: "If Pump it Up's inputs win, this record
carries `Duplicate`." The advocate: "If the eight extra columns win clearly on that split, I concede `Duplicate`." Both
conditions are met under either split, so the split question does not have to be settled first.

**2. Tuned TP-2 check on held-out districts (this release's inputs, all 81,991 rows)**

District folds (5 x 2 seeds, 158 districts). Each family tuned by an inner 3-fold grouped search on districts (LightGBM:
8 random configurations; logistic: C in 0.001-1). The same pipeline is run on shuffled training labels and scored
against the true test labels.

| Family | Labels | Log loss (SD) | Accuracy | Skill vs prior (SD) | Folds above the prior |
|---|---|---|---|---|---|
| class prior | - | 0.875 (0.045) | 0.566 (majority) | 0 | - |
| LightGBM tuned | true | 0.856 (0.050) | 0.574 | 0.023 (0.010) | 10 of 10 |
| LightGBM tuned | shuffled | 0.876 (0.044) | 0.566 | -0.000 | 3 of 10 |
| logistic tuned | true | 0.853 (0.042) | 0.577 | 0.026 (0.011) | 10 of 10 |
| logistic tuned | shuffled | 0.875 (0.044) | 0.565 | -0.000 | 4 of 10 |

True labels beat shuffled ones on 10 of 10 folds: by 0.020 log loss (SE 0.003) for LightGBM, 0.023 (SE 0.003) for
logistic. The tuning picks the most regularised setting every time (100 trees, lr 0.02, 15 leaves, 400 rows per leaf;
C = 0.01). **What it settles:** the untuned scores below the prior (0.923, 0.977) were overfitting. On unseen
districts there is a small real signal, so step 1 of TP-2 does not retire it as `No Signal`, and the "No Signal" that
both sides predicted under the district reading does not hold. Whether 0.02 log loss and +0.01 accuracy is too small to
change a repair round is step 2, the curator's call (forest_fires: retired as too small). For comparison, Pump it Up's
inputs reach skill 0.109 on held-out districts (table above).

**Changes to make now (no decision needed)**

All in `dataset.py` unless named. Both sides agreed to
each one. They stand whether the record ships or becomes `Duplicate` (the definition stays the reference for the
register's drops).

1. **Point names (CLEAN-4, Must).** Replace `water_point_name` with a stable id per distinct cleaned name (the same
   name gets the same id), or drop it. It carries no signal (split auditor: skill unchanged without it). Move it from
   `string` to `categorical` if it becomes an id. Correct the builder's Ethics row: 33,219 names (40.5%) start with "KWA",
   16,030 of them with two or more words after it.
2. **Placeholder names to missing (CLEAN-10)**, before the id: `NONE`, `UNKNOWN`, `NO NAME`, `0` (839 rows; all of
   Kilolo).
3. **`MACHINE-DRILLED BOREHOLE` to `MACHINE DBH` (CLEAN-12)**, 38 rows, Manyara.
4. **`source_type` `UNKNOWN` to missing (CLEAN-10, LEAK-10)**, with a `Potential leak, kept on purpose:` bullet: 164 rows,
   68.9% not functional, 59.1% with unknown quantity against 1.7%, the same mechanism as the dropped quality UNKNOWN.
5. **`splits_comment` and a neighbour-lookup note (SPLIT-36).** 84.4% of test points have a labelled point within 1 km;
   skill 0.273 with the place columns, 0.035 without; ward 0.080; districts: tuned skill 0.023-0.026 (this report).
   Put the same numbers in `fit_reason`.
6. **Note corrections (claim auditor).** Quality bullet: "68-96% in 9 of 10 source types (rainwater harvesting 47%, 53
   rows)". Code bullet: "554 codes on 1,121 rows, 421 of them across villages". Dtype bullet: the shipped counts
   2,760 / 9,343 / 23,165 / 53,109. Add a bullet for the empty `sub_village` to missing.
7. **Licence (EV-4, Must).** Withdraw builder issue 1. The quoted portal terms stay in `license` and
   `curation_comments` as a note and a release-checklist item; someone with web access checks the three Wayback quotes
   (the claim auditor could not reach them). Strike "given PiU's redistribution terms" from issue 3.
8. **Rerun** `dataset check` and the task, leak and hidden-group probes on the changed definition.

**Issues for the curator, ranked**

**1. Which release of the register stays (PROV-6, Must; PROV-7, Must) — goes to issue 1, shared with Pump it Up's issue 1**

* **Problem.** One register, actor, target and three classes; on 34,072 one-to-one matched points, labels agree on
  99.84%. No distinct task is stated (PROV-7).
* **Effect.** Two records of one task, with folds of one containing the other's points.
* **Evidence (option d, agreed by both sides as the decider).** Pump it Up's inputs beat this release's on the same
  points: log loss 0.585 against 0.703 (random), 0.796 against 0.953 (districts), every fold; this release's columns
  add 0.004 on top of Pump it Up's under random folds and nothing under districts.
  * For this release (advocate): 22,600 more curated points, the Ministry's own first-party release (PROV-8), the
    tourism and hiva/nci precedents.
  * For Pump it Up (critic): the eight register columns the decision needs (extraction, management, payment, funder,
    installer, construction year, altitude, permit) and a date per row. In both precedents the losing copy added nothing
    the decision needed; here this release is the copy that adds nothing.
* **Recommendation.** This record `Duplicate` of `pump_it_up_tanzania_water_points`, stated on the measured inputs.
  Both sides' advance conditions are met. Licence terms decide neither way (EV-4); whether Pump it Up can ship is a
  release-checklist question, not a curation reason for keeping this one.
* **Decision needed.** Confirm `Duplicate` in the cross item. If PROV-7 is to be argued (a location-only fill-in
  task), the record has to state that distinct task; no one on the panel has stated it.

**2. Only if this record stays: the use-case reading and the split (USE-10, USE-9, SPLIT-4, Must; TP-2, Should)**

* **Problem.** The use case says the engineer re-ranks the register's own points, but the actor holds each point's own
  last status, which this task withholds (USE-10). Both sides agree that the use case as written overstates the fit.
* **Options.**

  | | Option | Evidence | Con |
  |---|---|---|---|
  | a | Fill-in within mapped villages: `L-FILL.random`, `RetrospectiveFillIn`, use case rewritten | skill 0.273, 85.5% need a visit in the top fifth | the domain practitioner calls it "a data-cleaning aid"; USE-9 warns against a use case rephrased to excuse a gap |
  | b | Unchecked districts: `L-FILL.whole` by district, as the sibling | tuned skill 0.023-0.026, beats shuffled labels on 10 of 10 folds | accuracy 0.574-0.577 against 0.566; TP-2 step 2: too small to change a repair round? |
  | c | Retire under b as too small (TP-2 step 2; forest_fires) | the signal is real but tiny | the curator's judgement |

* **Decision needed.** Only if issue 1 keeps the record: a, b or c, and the same split for both records (precedent
  checker P3). Moot under `Duplicate`.

**Agreed facts**

* The drops of `HARDWARE_PROBLEM`, `WATER_QUANTITY`, `WATER_QUALITY`, `WATERPOINT`, the under-construction cohort
  (4,762), population 0 and 1 to missing and the 192 copies are right (LEAK-10, LEAK-38, LEAK-36, LEAK-19).
* No copies cross the split. The task gamer's best gain is 0.021 log loss (neighbour pooling; a known, stated
  mechanism), against a noise floor of 0.008.
* The fallback `log_loss` is right (MET-1, MET-11).
* Under random folds, 84.4% of test points have a labelled point within 1 km. The skill comes from place (0.273 with it,
  0.035 without).
* The licence is a note under EV-4; builder issue 1 is withdrawn.
* Points 5-7 of the critic (names, `source_type` UNKNOWN, notes and cleaning) are conceded by the advocate.

Disputes settled by the experiments: (1) which release carries the inputs: Pump it Up, under both splits; (2)
"No Signal on held-out districts": not so; tuned models beat shuffled labels, by a small margin.

**Consistency with precedent**

* `Duplicate` for the larger release departs from tanzania_tourism and hiva/nci, which kept the larger, first-party
  copy. The fact that sets this case apart is measured: here the smaller copy carries the inputs that score the task
  (0.118-0.157 log loss on the same points), while in those precedents the losing copy added nothing. This is the first
  case that weighs rows against columns, so the cross item should record that fact as the reason.
* The pair decision follows tanzania_tourism / ai4d_lab_tanzania: one canonical, the other `Duplicate`.
* Licence as a note follows wisconsin, otto, mercedes_benz and airqo (EV-4).
* The drops match the sibling's mediator, which ports the same quality and outlet drops to Pump it Up.
* A small real signal on unseen groups goes to TP-2 step 2, as in forest_fires (2026-11-11).

</details>

<details><summary>Claim audit</summary>

**Claim audit: tanzania_rural_water_points_2015 (2026-11-29)**

**Verdict:** the claims hold where it matters. 35 claims checked: 28 hold, 4 slightly wrong (none changes a decision), 3 untested (the licence and page quotes: the Wayback Machine cannot be reached from here). No leak or target claim is refuted. One finding for the checklist: the Ethics row understates the personal names in `water_point_name` (40.5% of rows, not "some").

How I tested: I re-read the raw dump (md5 checked), rebuilt the shipped frame from `dataset.py`, scored a dummy on every shipped fold, and refit LightGBM (5-fold) for the outlet-type question.

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 4 | shares 56.9 / 6.8 / 36.3% | task_summary | shipped frame | holds | 0.569 / 0.0677 / 0.3633, 81,991 rows | - |
| 5,10 | known inputs: location, name, source, population | task_summary, comments | shipped columns | holds | 10 features: region, district, ward, village, sub_village, water_point_name, lon, lat, population_served, source_type | LEAK-10 |
| 7,13-17 | visit columns, STATUS, WATERPOINT dropped | changes, comments | code + shipped columns | holds | none of them in the frame | LEAK-10 |
| 9 | 86,945 rows, 18 fields | comments | raw JSON | holds | (86945, 18) incl. `_id`; payload total 86,945; resource a94b3653 in the file header | PROV |
| 13 | STATUS refines the label | comments | - | holds (by construction) | - | LEAK-4 |
| 14 | HARDWARE_PROBLEM: NONE 83.6% F, pump/engine/pipe/source 87-96% NF | comments | crosstab raw | holds | NONE 0.836 F; engine broken 0.896, stolen 0.963, pipe 0.870, pump broken 0.912, stolen 0.943, source 0.956 NF | LEAK-10 |
| 15 | QUANTITY: DRY 96.6% NF, UNKNOWN 76.1%; log loss 0.572 -> 0.487 | comments | crosstab raw; builder's column experiments | holds | 0.966 / 0.761; 0.5724 -> 0.4865, AUC 0.864 -> 0.914 | LEAK-10 |
| 16 | QUALITY UNKNOWN 84.5% NF, "68-96% within every source type" vs 23-62% where read | comments | crosstab on the cohort | **slightly wrong** | 0.845 holds; within source types 68.0-96.0% except rainwater harvesting 47.2% (53 rows) vs 22.5% where read; the "where read" range 22.5-62.4% holds | LEAK-10 |
| 17 | WATERPOINT OTHER: 77.3% stolen, 22.6% broken pumps, 3.2% no problem; shallow wells 3,620 / 4,727 vs 3,785 / 16,401 | comments | crosstab raw | holds | 0.773 / 0.226 / 0.032; 3,620 of 4,727 OTHER, 3,785 of 16,401 hand pumps | LEAK-38 -> LEAK-10 |
| 17 | log loss 0.572 with it, 0.624 without | comments | refit (5-fold LightGBM, population 0/1 masked) | holds | 0.576 with, 0.630 without on 82,109 rows | - |
| 18 | 4,762 under construction dropped, 95.9% NF | comments | raw after exact dedupe | holds | 4,770 raw, 4,762 after dedupe, 0.959 NF (the record's 4,770 is the pre-dedupe count) | LEAK-36, LEAK-22 |
| 19 | water-point code repeats across villages: 554 codes on 1,121 rows | comments | count codes | **slightly wrong** | 554 codes / 1,121 rows repeat at all; across villages only 421 codes / 848 rows (the rest repeat within one village). The drop stands either way | CLEAN |
| 20 | 74 exact copies, then 118; no kept row has a copy with another label | comments | raw + shipped frame | holds | 74 exact; shipped frame: 0 duplicate rows, 0 rows sharing a feature profile (so 0 with another label) | LEAK-16, LEAK-19 |
| 21 | population 0: 68,414; 1: 4,184; 973 blank; 28 districts 70.5% F / 0.9% NR vs 53.2 / 9.8 | comments | raw counts; builder's column experiments | holds | 68,414 / 4,184 / 973 NaN; 28 districts, 14,167 rows, 0.705 / 0.009 vs 0.532 / 0.098. Shipped: 70,835 missing (86.4%) | LEAK-39 |
| 21 | log loss 0.5724 kept vs 0.5755 missing | comments | builder's column experiments | holds | as stated | - |
| 22 | ward 2,768, village 9,494, sub-village 23,950, name 56,261 | comments | shipped frame | **slightly wrong** | these are raw counts; the shipped frame has 2,760 / 9,343 / 23,165 / 53,109. Dtypes hold (3 category, 4 string, 3 float) | CLEAN-14 |
| 23 | 1-NN 0.700 vs 0.460; ward 0.625 -> 0.438, village 0.489 | comments | final probes | holds | hidden-group and leak probes on the final frame | SPLIT-31 |
| 24 | ward and village names repeat across districts | comments | - | holds (not retested; the code shift above shows it) | - | - |
| 25 | one extract, no date, sorted by region; 42.7% match PiU 2011-2013, 97.2% same status | time basis | `_id` order; builder's overlap run | holds | 25 region runs for 25 regions; 37,159 of 86,945 (42.7%); years 2011/12/13 = 18,285 / 4,237 / 16,851 | SPLIT-8 |
| 26 | leaf L-FORCED.random | split_leaf | README, check | holds (as declared) | 3x3 folds, 27,330-27,331 test rows | - |
| 11,27 | licence quotes (2018 page "License not specified", 2017 and 2020 terms) | comments, Source | WebFetch on Wayback | **untested** | web.archive.org cannot be reached from this machine | PROV, licence row |
| 12 | 2015-2016 CSV not found (404, not archived) | comments | - | **untested** | same reason | - |
| 28 | waterdash: no licence | Source | GitHub API | holds | `license: null`; the file came in commit 64c18a1e, 2015-12-11, "add ckan waterpoints" | - |
| 29 | 42,976,132 bytes, md5 c7328e7b... | download | local file | holds | size and md5 match | repro |
| 30 | metric: fallback log_loss, no source metric | Metric | dummy scored on every fold | holds (computable); "no source metric" not re-searched | prior-dummy log loss 0.871 on all 9 folds; each test fold has >= 1,851 needs-repair rows, so every class is present | MET-1, MET-2, MET-11 |
| 31-33 | PiU 39,395 of 57,588 (68.4%); 97.2%; 27,545 more rows; 49,786 unmatched | record | builder's overlap run; arithmetic | holds | 86,945 - 59,400 = 27,545; 86,945 - 37,159 = 49,786 (against the labelled set and the strict key only; against labelled and test points, about 10,200 more located points) | PROV-4, PROV-6 |
| 34 | collection facts, period 2011-2015 | record | overlap years | holds | the matched PiU rows are dated 2011-2013; 2015 is the extract | - |

Claims 1-3, 6 and 8 (question, use case, row, split, fit) are framing, not testable facts; they agree with the data and the code.

**Probes run before the last 118-row dedupe**

Nothing changes. The task, dtype, time and generated probes ran on 82,109 rows, and the final frame drops 118 rows (0.14%) that are exact copies on every kept column and the label. The dtypes and columns are the same; the time probe reads the raw order (unchanged); a task probe skill of +0.247 cannot move measurably from 0.14% duplicate rows. The leak and hidden-group probes already ran on the final 81,991 rows.

**Unwritten claims tested**

* **No copy across the split:** holds. The shipped frame has no two rows with the same feature profile (leak probe: 0.0% test rows with a train copy).
* **The name carries no status:** holds as far as tested. Names with status-like words are rare (ZAMANI "old" 38 rows, 65.8% NF; MPYA "new" 32 rows). "NONE" names a point on 829 rows at about the base rate; it is a placeholder kept as a string, which is harmless because its rate is not class-dependent.
* **Coordinates are clean:** holds. Every cohort row lies inside Tanzania, there is no 0/0 placeholder (unlike Pump it Up), and at most 3 rows share one coordinate pair.
* **Dropping all of WATERPOINT throws away only the leak:** partly. On the 74,702 rows that are not OTHER, the outlet type still lowers log loss from 0.6135 to 0.5995 (communal standpipe multiple 49.6% functional vs 63% for single standpipes). So about 0.014 of its 0.054 total gain is the register's own attribute. There is no clean way to keep that part: masking OTHER to missing leaves the missing marker standing for OTHER (the builder measured 0.5715). This is information for issue 4 and supports option A. It does not refute the drop.

**Checklist rows marked pass without evidence (verifier stand-in)**

| Row | Marked | My check |
|---|---|---|
| P1 Ethics | pass, "some KWA <name>" | **understated**: 33,219 of the 81,991 shipped names (40.5%) start with "KWA " ("at X's place"); many are a householder's name next to 5-decimal coordinates. The government published them, so this is not a blocker, but the row should give the count and weigh it (SEL-1). The mildest remedy: state it in the Ethics row and the notes; the alternative is to drop `water_point_name` (it adds little: 0.562 AUC alone as text). |
| P4 Spans set by the outcome | pass, "none" | holds: there is no date and no duration column; the STATUS durations are dropped. |
| P4 Irreversible / all-row | pass, "none" | holds: no feature is computed over rows. |
| P5 Damage and repair | pass, "none seen" | holds (tested above): coordinates are in range, no placeholder coordinates, the "NONE" names are at base rate. |
| proc Notes match code | pass | holds, with one gap: the code's `sub_village` "" -> NaN step has no bullet (trivial). |
| proc Reproducibility | pass | holds: md5, size and commit verified. |

**Refuted or imprecise claims, ranked**

1. **Ethics row understated (P1, SEL-1).** "Some" names carry a person's name; the count is 40.5% of rows. Changes: the Ethics row and the notes. Remedy: give the count and the reason to keep (published by the government; the name is the point's address), or drop `water_point_name`.
2. **Quality bullet "68-96% within every source type" (LEAK-10).** Rainwater harvesting is 47.2% on 53 rows. The drop is unaffected. Remedy: "68-96% in 9 of 10 source types (rainwater harvesting 47%, 53 rows)".
3. **Code bullet "repeats across villages: 554 codes on 1,121 rows".** The across-village count is 421 codes on 848 rows. Remedy: "repeats (554 codes on 1,121 rows, 421 of them across villages)".
4. **Dtype bullet counts are raw, not shipped.** Remedy: 2,760 / 9,343 / 23,165 / 53,109.

**Untested**

* The licence quotes and the "file not archived" claim (11, 12, 27): Wayback is unreachable from this machine. They bear on issue 1, so someone with web access should open the three Wayback URLs in the record before the curator decides it.
* "No paper defines a task on this release" (30): I did not search again.

</details>

<details><summary>Column audit</summary>

**Column auditor: tanzania_rural_water_points_2015 (2026-11-29)**

Verdict: none of the 10 kept columns is a leak. All of them describe where the point is, what it is called, what it draws
from and whom it serves. Those are set when the point is installed or registered, before the visit that records the
status. There are three small cleaning problems: placeholder names, an "unknown" code for the source type, and one
source type spelled two ways. There is also one question for the curator about householders' names. The drops of
`HARDWARE_PROBLEM`, `WATER_QUANTITY`, `WATER_QUALITY` and `WATERPOINT` are right, and so is setting population 0 and 1
to missing.

Frame checked: 81,991 rows and 10 features, rebuilt from the definition (status: functional 56.9%, needs repair 6.8%,
non functional 36.3%).

**Files**

The release has three files. `_load_raw` reads one of them, the CKAN dump of the July 2015 table. The page's two CSVs
(July 2015 and 2015-2016) are offline and were never archived, and `curation_comments` gives that reason for leaving
them out. No file is missing without a reason.

**Column table**

| column | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| region | administrative region (25) | yes, a fixed place | categorical, no gaps | fine | |
| district | district (158 names, no case or spacing variants) | yes | categorical | fine | |
| ward | ward name (2,760 names, 2,919 ward-in-district pairs) | yes | string. 159 names repeat across districts, and the district tells them apart (the definition says so). | fine | CLEAN-14 |
| village | village name (9,343) | yes | string | fine | |
| sub_village | sub-village name (23,165) | yes | string. 468 empty names (0.6%) set to missing. Those rows are 0.2% needs-repair against 6.8%: small, and a recording habit by place. | fine | CLEAN-10 |
| water_point_name | the point's name: a school, a church, a market, or "KWA <person>" ("at <person>'s") | yes, the name given at installation | string, 53,108 values. **"NONE" on 825 rows** (plus "UNKNOWN" 9, "NO NAME" 2, "0" 3) left as text | cleaning problem (mild), plus a curator question on personal names | CLEAN-10, CLEAN-4 |
| longitude, latitude | coordinates in degrees | yes | float. No 0/0 placeholders, every point inside Tanzania (29.6 to 40.3 E, 1.0 to 11.7 S), 8 points more than 1.5 degrees from their district's median (Manyoni, 6 functional) | fine | |
| population_served | population the point is recorded to serve | yes. A figure for the village, not counted at the visit: in 1,172 of the 1,315 villages with two or more recorded values, every point carries the same number (21,000 repeats 172 times) | float. 0 (not recorded) and 1 set to missing, so 86.4% is missing | fine as implemented | CLEAN-10, LEAK-39 |
| source_type | water source (spring, shallow well, borehole, river...) | yes, set by construction | categorical, 11 levels. **UNKNOWN** (164 rows) is a code for "unknown", and **MACHINE-DRILLED BOREHOLE** (38 rows, Manyara only) is MACHINE DBH spelled out | cleaning problem (mild) | CLEAN-10, CLEAN-12 |

Not applicable: the task has no time column or periods, so there are no missing shares by period to check (step 4). It
has no training weight.

**Findings, ranked**

**1. Question for the curator: householders' names at exact coordinates** (P1 ethics, CLEAN-4, SEL-1).
33,219 point names start with "KWA" ("at X's"). In 16,030 of them, two or more words follow, often a full name or
"MZEE" plus a name. Each comes with coordinates to 8 decimals (about 1 mm). Such a row places a named person's
homestead. The government published the names, and Pump it Up's `wpt_name` carries the same thing. The builder passed
the row under SEL-1 for that reason. The names add little to the model: the most frequent first names (JOSEPH, JUMA,
JOHN) are 39-43% non functional against 36% overall. Options:
* A: keep the names as published (implemented).
* B: replace each name with a stable id (CLEAN-4). This keeps the information that one name covers several points.
* C: keep the names but drop the person part of a "KWA ..." name ("KWA" plus a stable id).

Recommendation: A, because it is the source's own publication and the coordinates already identify the homestead
without a name. B is the safer choice if the curator reads CLEAN-4 strictly.

**2. Placeholder point names are text, not missing** (CLEAN-10, Should).
"NONE" appears on 825 rows, and on all 431 rows of Kilolo district, which names no point. "UNKNOWN", "NO NAME" and "0"
add 14 more rows. Those rows are 41.6% non functional against 36.3%, a habit of the district (Ukerewe 64.6% against
48.6% among its named points; Busega 73.9% against 57.7%). Remedy: set these values to missing, as was done for the
empty sub-village names. The effect on any model is small.

**3. `source_type` UNKNOWN means "not seen"** (CLEAN-10, Should; borders LEAK-10).
164 rows (0.2%) are 68.9% non functional against 36.3%. 59.1% of them also have an UNKNOWN water quantity, against 1.7%
of other rows. So the source was unknown because the mapping visit could draw or see nothing, which is the same
mechanism as the dropped `WATER_QUALITY` UNKNOWN. Remedy: set it to missing. This alone does not remove the signal
(the missingness carries it), but at 164 rows the leak is too small to drop the column for. Note it as
`Potential leak, kept on purpose:` with the share. Dropping the rows is not justified.

**4. One source type in two spellings** (CLEAN-12, Should).
MACHINE-DRILLED BOREHOLE (38 rows, 73.7% functional) appears only in Manyara, across its districts, next to 658
Manyara rows of MACHINE DBH. It names the same thing. Remedy: map it to MACHINE DBH.

**5. Residual recording differences, no action**.
* `population_served`: within the 24,126 rows of districts that record it for 10-90% of their points, points with a
  recorded value are 2.8% needs-repair against 6.0%. This comes from district practice (the regions that record
  population rarely use "needs repair"), not from the outcome.
* Blank population (753 rows in the cohort, 55.9% non functional) is now pooled with the 67,108 zeros, which dilutes
  its signal.
* Population 0 is not set by the outcome: 36.5% of those rows are non functional, the same as the cohort.

**Checked and fine**

* No name token encodes the status. Swahili status words are rare and weak: BOVU ("broken") on 2 rows, ZAMANI ("old")
  on 38 rows at 65.8% non functional, MPYA ("new") on 32. The strongest tokens are localities. PLOT (191 rows, 79.1%
  non functional) is one settlement ward in Mpanda Rural, where the 22 other points of the same villages are 77.3% non
  functional. AREA/NAMBA (Hai, 4.3% against 15.4%) are the numbered standpipes of spring schemes.
* Coordinate precision (3 to 8 decimals) does not track the status: 34-37% non functional at 6 to 8 decimals.
* The dropped columns are read at the status visit, as the decision tables show. I agree with dropping all four,
  `WATERPOINT` included: in principle it is installed hardware known in advance, but the register records it as found.
* The dtype probe flags none of the 6 columns it checks.

</details>

<details><summary>Split audit</summary>

**Split audit: tanzania_rural_water_points_2015**

**Verdict: right with notes.** The forced random split (L-FORCED.random, `ForcedIIDFromTemporal`) is the leaf the tree
reaches, and the use case (re-scoring the register's own points) is a known-entity regime. The note is big, though.
The random split's whole skill comes from labelled neighbours: 84% of test points have a training point within 1 km.
Without the place columns, no split beats the class prior by more than 0.035 in skill. Under a district hold-out,
which is the sibling's split, the model scores worse than the prior. This is the fact that sets this dataset apart from
`pump_it_up_tanzania_water_points`. The same split here would leave a task with no signal. So the curator's real
choice is between a random split with the neighbour lookup stated, and not shipping (issue below).

Evidence: shipped folds (repeat 0) rebuilt from the definition, 81,991 rows; ward/village/district/region folds are
3-fold group splits on keys built from the data. Untuned LightGBM (400 trees), log loss (the metric).

**The tree**

| Question | Answer from the record, definition and data | Next |
|---|---|---|
| Collection type | `Database Snapshot`: the Ministry's register, one extract (July 2015), no date per row, readings of 2011-2015 (`Samples: Over Time`, `Time: Lost`) | DB.meets |
| [DB.meets] | The use case ranks the register's own points for a repair or verification visit: a whole population scored at a date, for what happens after it. Not rows that lack the label (every point is labelled), not a place outside the register | Order and windows step |
| [ORDER.order] | No. No date or sequence id. The file is sorted by region, and `_id` follows that sort | Forced step |
| [FORCED.test] | Nothing measurable in this release. A parent source has dates: 42.7% of rows match Pump it Up rows dated 2011-2013. But those dates are region campaigns (the sibling's auditor: 16 of 21 regions in one year). A test on them would read a region shift, not time | FORCED.reason |
| [FORCED.reason] | Agent answers no. A person may give `AssumedStationaryRelation` (pump wear and repair cycles do not obviously change across 2011-2015). Against it: the register mixes readings of different years | FORCED.risk |
| [FORCED.risk] | Agent answers no | FORCED.groups |
| [FORCED.groups] | No. The unit is the water point, one row each: 240 test points share exact coordinates with a training point, and their labels agree on only 59%, so these are neighbouring outlets, not repeats. The use case meets known points, and there are no periods | **L-FORCED.random** |

The leaf matches `split_leaf`, the time basis and the `task_summary.split`. Two small gaps: the definition has no
`splits_comment`, because the reasoning sits in a `curation_comments` note, and that note does not state the size of
the neighbour reliance (below).

**Findings, ranked**

**1. The random split's skill comes from same-moment neighbour labels, and nothing else carries signal (P4/P6; SPLIT-31, SPLIT-8, TP-1). For the curator.**

How close the nearest labelled training point is to a test point (km, all three folds):

| Split | Median | Within 0.1 km | Within 1 km | Within 5 km | Over 10 km |
|---|---|---|---|---|---|
| random (shipped) | 0.34 | 13.4% | 84.4% | 99.2% | 0.1% |
| village held out | 2.20 | 1.2% | 24.3% | 83.6% | 2.7% |
| ward held out (2,919 wards) | 4.41 | 0.2% | 7.8% | 56.8% | 12.4% |
| district held out (158) | 15.0 | 0.0% | 0.9% | 13.0% | 67.0% |
| region held out (25) | 46.3 | 0.0% | 0.1% | 2.0% | 94.5% |

Log loss under each split. Skill = 1 - log loss / log loss of the training class prior (about 0.872):

| Features | Random | Village | Ward | District | Region |
|---|---|---|---|---|---|
| all (shipped) | **0.633** (skill 0.273, acc 0.724, AUC 0.837) | 0.756 (0.132) | 0.802 (0.080) | 0.923 (**-0.056**) | 0.923 (-0.051) |
| no place columns (region to sub-village, coordinates) | 0.840 (0.035) | 0.873 (-0.002) | 0.877 (-0.006) | 0.896 (-0.024) | 0.913 (-0.040) |
| also no point name (source type, population only) | 0.841 (0.035) | 0.879 (-0.009) | 0.881 (-0.011) | 0.892 (-0.019) | 0.910 (-0.037) |
| coordinates only | 0.812 (0.067) | 0.853 (0.021) | 0.873 (-0.002) | 0.920 (-0.052) | 0.952 (-0.084) |

* The two non-place features (`source_type`, `population_served`) carry almost nothing: skill 0.035 under random
  folds, and below the prior under any group split. The point's name adds nothing.
* With all features, skill falls steadily as the nearest neighbour moves away: 0.273 → 0.132 → 0.080 → below zero. A
  model that has seen the district's other points still beats the prior. A model that has not, does not.
* Under random folds, the nearest training point's label agrees with the test point's on 69% at 0.1-0.5 km. It is
  53% beyond 5 km (the majority-class share is 57%). Accuracy by distance: 0.737 within 0.1-1 km, 0.564 beyond 5 km.
* The same mechanism holds in the sibling (81% within 1 km there, 84% here). What differs is what is left. Pump it Up
  keeps extraction type, management, payment, funder, installer, construction year and altitude, and its district
  split still scores 0.661 accuracy against a 0.543 prior. Here, a district hold-out scores 0.555 against a 0.569
  prior.

Is the random split's neighbour lookup a leak for the use case? It depends on what a deployed model holds.
Re-scoring the register before the next visit, the engineer has the neighbours' **earlier** statuses, and the point's
own earlier status too. The random split gives the neighbours' statuses from the **same** reading, and not the
point's own. Neither is testable on an undated extract. In the forward use case a model leans on neighbour status in
any case, so a random split is not an obviously optimistic stand-in. A grouped split tests a framing ("a ward or
district never checked") that the use case does not have, and the sibling's auditor said the same of its district
split.

Options:

| Option | What it tests | Log loss / skill | Consistent with sibling |
|---|---|---|---|
| **A. Random, as implemented**, plus a `Potential leak, kept on purpose:` note giving the 84%-within-1-km share and the 0.273 vs 0.035 skill with and without place, and a `splits_comment` | status from the same reading of nearby points; the step forward untested | 0.633 / 0.273 | departs on the split, with the fact that sets it apart (no non-place signal) |
| B. Ward held out (`ForcedGroupedFromTemporal`-style group, key district+ward) | an unchecked ward among checked ones | 0.802 / 0.080 | partly: same idea at a finer level |
| C. District held out, as the sibling | an unchecked district | 0.923 / -0.056: worse than the prior | yes, but the task has no signal: retire as `No Signal` |
| D. Ship only Pump it Up (if its licence clears) and retire this one | - | - | removes the inconsistency |

Recommendation: **A**, if the curator accepts the task as "a point's status from the register's place and its
neighbours". That is the only signal this register holds, and it is what a planner re-scoring the register would
use. If the curator reads the use case as the sibling does (an area not yet checked), then **C → retire**, not B. A
ward split's 0.080 skill rests on the same neighbour lookup at 4 km, and no use case picks the ward level. Either way,
both siblings then follow one rule: hold out the area when non-place features carry the task, keep random and state
the lookup when only place does. The curator decides; flag it in the `pump_it_up` overlap issue (builder's issue 3)
too.

**2. No `splits_comment`, and the note understates the reliance (procedure; SPLIT-36). Fix now.**

The definition names the leaf but has no `splits_comment` saying why the split is random, what it leaves untested,
and how much the score rests on neighbours. Add one: the leaf, the known-entity reading, the 84.4% within 1 km, the
0.273 vs 0.035 skill, and the ward/district scores as the alternatives weighed. The `curation_comments` note gives
the hidden-group probe (0.625 → 0.438). The model numbers above are the more direct ones for the metric.

**3. No entity leakage, no copies across the split (LEAK-19, LEAK-42). Nothing found.**

* 240 test points (0.3%) share exact coordinates with a training point. Their labels agree on 59%, below the 63-69%
  of points 0.1-1 km apart, so these are separate outlets of one site, not one point recorded twice. The 192 copies
  are already dropped.
* Hidden-group probe: near copies cover 0.7% of rows (largest cluster 9). The ward and village gaps are the spatial
  correlation of finding 1, not repeated units.
* The fold shares are 0.333 each, with all three classes in every fold (needs repair 6.8%). 3 repeats x 3 folds suits
  81,991 rows (SPLIT-33).

**4. The forward step is untested, and that is stated (SPLIT-8, SPLIT-32). Fine.**

The time basis says the extract mixes 2011-2015 readings without dates, and that a dated release would allow the
stationary-relation test. That holds. Using the Pump it Up dates for the matched 42.7% would test a region shift, not
time: holding out regions here scores below the prior, so a temporal reading on those dates would be uninformative.
No windows, gap or label-delay check applies.

**What would change the verdict**

* The 2015-2016 file of the same page turns up. Then the register has two readings of the same points, and the leaf
  becomes a temporal or stationary-relation test, with each point's own earlier status available as a feature.
* The curator reads the use case as unchecked areas. Then option C, and this dataset retires as `No Signal`.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: tanzania_rural_water_points_2015**

Role: a district water engineer (or a regional RUWASA / Ministry of Water engineer) planning repair and verification
visits from the rural water-point register.

**Fit: approximate, and it holds only under the random split.** The task works as "fill in the missing status of a
point in a village whose other points are recorded". It does not work as "rank the points of an area nobody has
checked". With the ten shipped inputs, holding out a district leaves almost no signal (table below). All the skill
comes from where the point is: its scheme-mates and village neighbours, recorded at the same mapping visit.

**Measurement (5-fold LightGBM, untuned, the shipped 81,991 rows and 10 inputs)**

"Needs a visit" means non functional or
needs repair (43.1% of points).

| held out | log loss (prior 0.871) | accuracy (majority 0.569) | ROC AUC non functional | ROC AUC needs a visit | share needing a visit in the top 20% |
|---|---|---|---|---|---|
| random points | 0.633 | 0.725 | 0.833 | 0.822 | 85.5% |
| whole villages | 0.814 | 0.643 | 0.727 | 0.721 | 70.8% |
| whole wards | 0.897 | 0.605 | 0.677 | 0.666 | 64.1% |
| whole districts | 0.977 | 0.571 | 0.572 | 0.565 | 50.4% |
| whole regions | 0.992 | 0.567 | 0.552 | 0.546 | 46.7% |

For a district nobody has checked, the model is worse than the class shares on log loss, equal to the majority class
on accuracy, and its top fifth is barely richer than the base rate (50% against 43%). The sibling
`pump_it_up_tanzania_water_points` is held out by district too, and its README reports accuracy 0.666 against a 0.543
majority. Its signal comes from the columns this release lacks.

**As the engineer**

1. **Inputs at the moment of planning.** I have all ten shipped inputs: place, coordinates, name, source type and
   population. None comes from the visit. I am missing what drives failure and what I always have in my own register:
   - the **extraction technology** (hand pump type, motorised, gravity);
   - the **construction or rehabilitation year**, meaning the point's age;
   - **who manages it** (COWSO/CBWSO, private operator, institution);
   - **whether users pay**;
   - the funder and the installer.

   Pump type, installation year and construction quality are the factors the literature names (sources below).
   The outlet type (hand pump, standpipe) is also in my register from construction. Dropping it was right only
   because this extract overwrites it with "OTHER" when the pump is gone (the builder's decision table). Without
   these columns, the model cannot learn *why* points fail, only *where* they have failed.
2. **Target.** I act on "send a crew or not", so I want a **probability that the point needs a visit** (non functional
   or needs repair). The three classes fit the register's vocabulary. "Functional needs repair" (6.8%) is an
   enumerator's judgement, and a model almost never predicts it: 0-4% of hard predictions. The status is the state at
   the mapping visit (2011-2015), not a failure after my prediction. In 2015 I would already know the
   8,903 points recorded "non functional > 6 months". What I would pay for is the status of points not seen recently,
   or the next failure of a working point. Neither is in this extract.
3. **Row and test data.** One row is one point and one visit decision: right. The random split is not the situation I
   face. A mapping team records every point of a village in one sweep, so a random test point has its scheme-mates
   (standpipes on the same pipe, which fail together: 1-NN label agreement 0.700 against 0.460 by chance) on the
   training side, read the same day. When those neighbours are known, I already know the scheme is down. Where I
   actually lack information, a whole ward or district has not been updated, and the table shows the model has
   nothing to say there.
4. **Would I use it?** Not to plan a repair round for an unchecked area: it is no better than the regional failure
   rate. I might use it to flag records that look wrong or are missing inside a mapped village. That is a data-cleaning
   aid, not a maintenance decision. I would trust a model that uses the technology, age and management columns and is
   tested on districts or on a later reading of the same points (the 2015-2016 file, which is not recoverable).
5. **Metric** (fallback `log_loss`; MET-1, MET-8): **partly** scores my decision. It is a proper rule on the
   probabilities I want, so it is better than the sibling's accuracy. Accuracy is a threshold metric here with no
   source threshold (MET-6), and it rewards never predicting "needs repair". But log loss also scores the split between
   non functional and needs repair, which I do not act on separately. My decision is a ranking for crews, so I would
   pick a model by ROC AUC of "needs a visit", or by precision in the top k I can visit. No source fixes k, and MET-7
   says not to invent one. So `log_loss` stays acceptable, and switching to binary ROC AUC would change the task
   (classes merged).

**Gaps, ranked by how much they change the task**

1. **Only location carries signal, and only when neighbours sit in training.** Under the area held out, which is the
   case I actually face, the task has no signal (district: ROC AUC 0.57, log loss above the prior; USE-8, USE-10). This
   is a property of the 10-column extract, not of the domain.
2. **Missing register columns.** Technology, age, management, payment, funder and installer are all known before a
   visit and are the main failure drivers. They are present in the sibling's copy of the same register.
3. **The label is a snapshot of an undated 2011-2015 mapping** (USE-8 approximate). It does not record a future
   failure, and no dated second reading exists.
4. **The three classes against my binary visit decision.** This is a metric nuance only.

**What a domain expert would change (options for the curator)**

- **A. Ship as built** (random, 10 inputs, fit approximate). State in `fit_reason` and the use case that the task is
  filling in points within mapped villages, not planning an area nobody has checked, and say that the skill vanishes
  for held-out districts (numbers above). It is valid as a spatial fill-in task (L-FILL.random), but its actor is weak.
- **B. Group by ward or district, consistent with the sibling's L-FILL.whole.** This is the realistic test for my
  decision, but by the table above it leaves a near-signal-less task. By the defining-column ladder that points to
  retiring it (`No Signal`) rather than shipping.
- **C. Prefer `pump_it_up_tanzania_water_points` for this use case.** It is the same register (97% label agreement on
  matched points), and its richer columns keep real skill under a district hold-out. This release then stays only if
  the curator wants the open-licence copy or a pure spatial task.
- **My recommendation as the engineer: C, if PiU's licence can be cleared. Otherwise A, with the narrowed use case
  written plainly.** I would not ship B: a benchmark task where nothing beats the regional rate tests nothing.
- **Cross note, not a new item:** on the same register, the sibling keeps `waterpoint_type` (its "other" level is the
  missing-pump marker found here) and `water_quality` (the "unknown" level found here), and it scores by accuracy.
  This dataset drops both columns and scores by log loss. Whichever way issue 3 goes, the two treatments should agree.

**Sources**

- Builder report and decision tables (`dataset.py`, `_decisions`); the hidden-group probe; the builder's overlap with
  Pump it Up.
- The sibling's README and `dataset.py` (district hold-out, accuracy 0.666 against 0.543).
- [Maintenance of Waterpoints in Tanzania: a data-driven framework](https://media.plaksha.edu.in/6._Maintenance_of_Waterpoints.pdf):
  pump type, installation year, source reliability and construction quality drive functionality.
- [World Bank, Tanzania rural water functionality (2015 data, about 29% non functional)](https://openknowledge.worldbank.org/server/api/core/bitstreams/f1b46cdd-d3df-525f-a3df-a95b9d964a19/content)
  and [World Bank report](https://openknowledge.worldbank.org/server/api/core/bitstreams/41287a95-42cf-5e77-864f-90a45e636bc2/content):
  technology and management as modifiable drivers.
- [WPMS data quality (ISPRS IJGI 6(8):244)](https://www.mdpi.com/2220-9964/6/8/244) and
  [IJGI 6(9):266](https://mdpi.com/2220-9964/6/9/266): the register is updated irregularly, so stale statuses cluster by
  area rather than by single points.

</details>

<details><summary>Blind review</summary>

**Blind review: tanzania_rural_water_points_2015**

**Verdict:** I would include this only with changes. The task is real (which rural water points work), but under the random-row split the score mostly measures spatial interpolation from nearby points. The 10 features say almost nothing about the pump itself, and when whole districts are held out, the signal is close to zero.

What I worked from: the clean-room data and task description, my own runs (LightGBM, 400 trees; 3-fold CV), and web search. I opened nothing else.

**Data at a glance**
- 81,991 rows and 10 features: region (25), district (158), ward (2,760), village (9,343), sub_village (23,165; 468 missing), water_point_name (53,109), longitude, latitude, population_served (86% missing) and source_type (11 levels).
- Target classes: functional 46,649 (56.9%), non functional 29,789 (36.3%), functional needs repair 5,553 (6.8%).
- There are no exact duplicate rows, and no rows that repeat the same features.

**Baselines**

| setup | acc | bal. acc | AUC (OvR) |
|---|---|---|---|
| majority class | 0.569 | 0.333 | 0.5 |
| LGBM, all columns, random 3-fold | 0.714 | 0.587 | 0.824 |
| LGBM, no high-cardinality strings, random | 0.715 | 0.560 | 0.831 |
| LGBM, coordinates only, random | 0.675 | 0.504 | 0.785 |
| kNN on coordinates (k=5), random | 0.693 | - | 0.776 |
| LGBM, region/district/source/population only, random | 0.663 | 0.481 | 0.780 |
| LGBM, no high-cardinality strings, grouped by ward | 0.615 | 0.462 | 0.717 |
| LGBM, all columns, grouped by ward | 0.594 | 0.397 | 0.660 |
| LGBM, no high-cardinality strings, grouped by district | 0.570 | 0.346 | 0.573 |
| LGBM, all columns, grouped by district | 0.551 | 0.342 | 0.553 |

Distance from each test point to its nearest training point (random split): median 336 m, and 85% are within 1 km. Points within 200 m share a label only 66% of the time, so nearby points are not copies. Their labels are still correlated in space.

**Concerns, most serious first**

1. **The random split measures spatial smoothing, and the features carry little else (most serious).**
   - Coordinates alone reach AUC 0.785. Adding every other column only raises it to 0.82-0.83.
   - Grouped by district, the score drops to about the majority class (AUC 0.55-0.57).
   - So the model learns "points near broken points are broken", which mostly reflects how well each district maintains its water points. It learns little about the water point itself.
   - That is a valid use if the model fills in the status of points not yet surveyed in districts that are already surveyed. It is not valid if the model is meant for new districts, or for predicting future failures.
   - Change: state the use case explicitly. If it is filling in points within surveyed areas, keep the random split but document that it measures this. Otherwise group the split by ward or district.

2. **The feature set is thin compared with the known richer release of this data.**
   - The DrivenData "Pump it Up" competition is built on the same Ministry of Water / Taarifa water-point mapping. It has 39 features: construction_year, extraction_type, funder, installer, management, payment, water_quality, quantity, waterpoint_type, gps_height, date_recorded and more.
   - This table has none of the pump-level or management features, and no recording date.
   - I could not check whether the 2015 opendata.go.tz file has more columns than were kept. The archive pages could not be fetched in my setup, and the 41 MB GitHub JSON could not be displayed.
   - Change: check the original resource. If it has extraction, management, payment or construction-year fields, add them. Make sure none of them is a post-assessment field, such as a "quantity: dry" column that encodes the status.

3. **Overlap with an existing, widely used benchmark.**
   - The rows very likely cover many of the same physical water points as Pump it Up (59k rows, recorded 2011-2013).
   - Methods already tuned on Pump it Up have an advantage, and the benchmark gains little new information.
   - Change: say why this 2015 snapshot adds something, such as a later date, its open licence, or more rows. Check the licence: DrivenData's terms forbid redistributing their copy, but the Tanzanian open-data portal copy is a separate source. I could not read the portal's terms page (kanuni-na-masharti) from here.

4. **The label is one snapshot with no date.**
   - There is no inspection date, so "functional needs repair" against "functional" may depend on when and by whom the point was inspected.
   - The minority class (6.8%) is badly separated: balanced accuracy is 0.59 at best.
   - Change: add the inspection date if the source has one. Choose a metric that handles 3 imbalanced classes (log loss or macro AUC, not accuracy).

5. **Preparation details.**
   - `source_type` has both `MACHINE DBH` (17,212) and `MACHINE-DRILLED BOREHOLE` (38), which look like the same category. `UNKNOWN` (164) and `OTHER` should probably be treated as missing or merged.
   - `water_point_name` holds generic placeholders such as `NONE` (825), `SHULENI` (school, 2,428) and `ZAHANATI` (dispensary, 1,294). It is a free-text name with 53k levels, stored as a string. `sub_village` and `village` are also free text with 9k-23k levels.
   - These string columns add little: without them the AUC is 0.831, with them 0.824.
   - Change: merge the borehole categories, turn `NONE` into missing, and consider dropping the name columns or keeping them as plain string features.
   - `population_served` is 86% missing. Whether it is missing is somewhat informative: 3% of points with a value need repair, against 7% of points without. That is acceptable.

6. **Near-duplicate locations.**
   - 8,381 rows share a cell of about 100 m (3-decimal coordinates) with another row. 7,986 rows share the full region-to-name key with another row.
   - Their labels often differ, so these look like separate taps of the same scheme rather than copies.
   - Change: a minor concern. Grouping by village would remove it along with concern 1.

**What I could not check**
- The original opendata.go.tz resource page, its fields, record count and licence terms (archive pages unreachable).
- The contents of the waterdash JSON.
- Whether columns were dropped during preparation.
- When the status was recorded.
- The training weight: `task.md` names none.

</details>

<details><summary>Task gamer</summary>

**Task gamer: tanzania_rural_water_points_2015**

**Verdict:** The task can be gamed only a little. No leak, format artefact or order effect predicts the label. The best gain is about 0.02 log loss (3%), and it comes from spatial and neighbourhood label pooling. A deployed model would mostly have that information too, from the neighbours' last recorded status.

Kit: 81,991 rows, 10 features (region, district, ward, village, sub_village, water_point_name, longitude, latitude, population_served, source_type), 3 classes, IID 3x3 splits, metric log_loss. Prior entropy is 0.871.

Honest baseline: LightGBM with 400 trees, lr 0.05 and 63 leaves. Region, district and source_type are categorical, the four name columns are ordinal codes, and the numerics are used raw. Mean log loss **0.6446** (range 0.6380-0.6515). Default LightGBM (100 trees) scores 0.6831.

Noise check: adding a column of random numbers makes the baseline **worse by 0.0079** (range 0.0038-0.0100), and the default model by 0.0040. A gain below about 0.008 is therefore at the scale of model noise.

**Exploits ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | kNN plus target encoding: class shares of the 3 and 10 nearest training points, distance and label of the nearest one, smoothed out-of-fold target encoding of ward/village/sub_village/name/village+name, plus counts over all rows | 0.6446 | 0.6240 | -0.0206 (-0.0168 to -0.0245) | Mostly yes (neighbours' last recorded status). Not with same-visit timing (see below). | None needed; optionally say in task.md that neighbour labels are fair inputs |
| 2 | Spatial kNN label features alone | 0.6446 | 0.6264 | -0.0182 (-0.0130 to -0.0222) | Mostly yes | As above |
| 3 | Out-of-fold target encoding of admin and name strings | 0.6446 | 0.6338 | -0.0108 (-0.0075 to -0.0135) | Yes. This is ordinary high-cardinality encoding, so signal. | None |
| 4 | Value counts of ward/village/sub_village/name/coordinates computed over train and test together | 0.6446 | 0.6384 | -0.0061 (-0.0024 to -0.0089) | Yes. The whole register is known at scoring time, so these are register densities. | None |
| 5 | Copy rule: nearest training point under 1 m away with the same name gets 0.85 weight on its label | 0.6831 | 0.6830 | -0.0001 | No, but there is nothing to gain | Optional: deduplicate |

**Flaws that hurt an honest model**

None found. Under-construction points are already removed (see the comparison with the source below), and no training rows look mislabelled relative to deployment.

**Findings**

**1-2. Spatial neighbour labels (-0.018 alone, -0.021 with encodings).** Nearest-neighbour label agreement is 0.68 at 50 m to 1 km, against a chance agreement of 0.46. Status clusters by village and scheme: a broken shared scheme, or a district-level visit, fails many points at once. This gain is larger than the noise spread (0.008) and holds on all 9 splits.

A model scoring a register point before its next visit would know its neighbours' statuses from their last visit, so this is mostly signal. The part that is not deployable is timing. In the random split, neighbours were surveyed in the same campaign as the test point, so they share its visit-time shocks (season, enumerator, a shared scheme failing that day). A deployed model only has earlier-round statuses.

What would decide it: visit dates. The kit has none, and the published file has no date column. If they existed, a split by survey date or by district would remove the same-campaign part. The mildest fix is to accept the gain, or to group the split by ward or village if the benchmark wants an unseen-area task.

**3-4. Encodings and all-row counts.** These are standard feature engineering on information a deployed model would hold, so they are signal, not exploits. The all-row counts gain (-0.006) is below the noise spread, although it is negative on every split.

**5. Exact copies.** 136 rows (68 pairs) share identical coordinates. They are usually the same water point name registered twice, with population filled on one copy and missing on the other, and their labels agree in 90% of pairs. Each test fold has about 24 such copies with a same-name copy in training, and the copy's label is right only 78% of the time. Gain: 0.0001. Harmless, but it could be deduplicated.

**Attacks that found nothing**

- **Coordinate decimals.** The number of decimals in longitude/latitude, fitted alone, gives 0.8701 against the prior 0.8711.
- **Population missingness.** `pop_na` alone gives 0.8680. The missing share by class is 0.86 for functional and 0.95 for needs repair, which is a weak signal.
- **Last digit and roundness of population_served.** No pattern (functional share 0.57-0.69 per last digit, on small cells).
- **String formats.** Every string is upper case. Digits, double spaces and "NONE" placeholders affect fewer than 2% of rows and carry no class signal beyond small cells.
- **Formats together.** A format-only model (decimals, missingness, string lengths, word counts) scores 0.833. That signal comes from name content and length (names such as SHULENI/school or ZAHANATI/clinic), not from how the classes were recorded. Adding it to the baseline gains -0.0011, inside the noise.
- **Source-type spelling variant.** "MACHINE-DRILLED BOREHOLE" appears on 38 rows next to "MACHINE DBH". Its rate is 0.74 functional, on too few rows to matter.
- **Row order.** Next-row label agreement is 0.4598 against 0.4603 expected, and class rates are flat over 10 position blocks.
- **Train vs test.** The split is IID random, so a test-composition attack does not apply. Nothing to exploit.

**Comparison with the published source**

Looking the rows up in the published file works. The waterdash CKAN JSON (86,945 rows) matches every kit row on coordinates and name, and the label agrees in 100% of 81,723 uniquely matched rows. Like any public dataset, this is not a flaw of the task.

What the preparation changed:

- **Dropped rows.** It dropped 4,767 rows whose `HARDWARE_PROBLEM` is "UNDER CONSTRUCTION". Most of these are labelled non-functional (4,236 plain NON FUNCTIONAL). Removing them is correct: their label is an artefact of construction status.
- **Population set to missing.** `population_served` values of 0 (66,824 rows) and 1 (3,058 rows) became missing. The 1s are 68% functional against 57% overall, which leaves a mild trace in missingness but nothing exploitable (pop_na alone 0.868).
- **Dropped columns.** It dropped WATER_POINT_CODE, HARDWARE_PROBLEM, WATER_QUALITY, WATER_QUANTITY, WATERPOINT (the point type) and the detailed STATUS (for example "NON FUNCTIONAL > 6M"). HARDWARE_PROBLEM and STATUS are post-outcome. WATER_QUANTITY (for example "dry") is plausibly a same-visit observation.
- **Waterpoint type (curator's call).** WATERPOINT is a design attribute known before any visit. Dropping it costs honest signal rather than closing a leak.
- **Water point code (curator's call).** WATER_POINT_CODE encodes the admin hierarchy plus a serial. The serial was not checked as a time proxy.

**What I could not check**

- **Visit dates.** The published file has no date, so I could not measure how much of the kNN gain is same-campaign timing rather than stable spatial signal.
- **Competition threads.** I found no leak or "magic feature" threads for this exact register. The related DrivenData "Pump it Up" competition used a different column set (date_recorded, quantity, and others) that is absent here.
- **Web archive.** The archived opendata.go.tz pages could not be fetched.

</details>

<details><summary>Precedents</summary>

**Precedent check: tanzania_rural_water_points_2015 (2026-11-29)**

**Verdict:** the data decisions follow precedent: the visit columns dropped, the outlet type dropped, population 0
and 1 set to missing, copies dropped, the cohort without points under construction, the fallback `log_loss`, and the
forced random split. Two departures have no recorded reason. Builder issue 1 puts the licence to the curator, which
departs from EV-4. Builder issue 3 recommends this release over Pump it Up "given PiU's redistribution terms", which
also departs from EV-4. One pair conflict is real: on the same register, actor and label, this definition ships
`L-FORCED.random` and the sibling ships `L-FILL.whole` by district. This definition is the one that matches precedent.
The duplicate question and the split should be settled together for both records.

**Summary**

| # | Decision | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Which release enters (issue 3) | departs, no reason given: the recommendation rests on the licence (EV-4) | tanzania_tourism_prediction → `Duplicate` of ai4d_lab_tanzania (2026-11-05, Lennart); hiva_agnostic retired for nci_aids_antiviral_screen (2026-11-02, Lennart); sibling precedent check P1 (2026-11-29) |
| 2 | Licence as a curator issue (issue 1) | departs from EV-4 (Must); first case where the curator himself asked for the open copy | wisconsin issue withdrawn under EV-4 (2026-11-06); lucas_topsoil, the Zindi sets, corporate_credit_rating_cat (2026-10-21, Lennart); PiU's licence issue (2026-11-27/29) |
| 3 | Source = the Ministry page (Wayback); download = a third-party CKAN dump at a pinned commit | consistent (PROV-8; verification.md, licence row) | biogeographical_ancestry (a repository's licence, or none, does not govern data it only redistributes); airfoil (the copy takes the original's source) |
| 4 | Split `L-FORCED.random` / `ForcedIIDFromTemporal`, ward gap +0.186 left as a question | consistent | ai4d_lab_tanzania kept forced (use case over label, 2026-11-13, Andrej); distribution_transformers_at_cauca (an infrastructure register with a failure label, random folds, 2026-11-18, Andrej); sarcoma (site gap shown, random kept, 2026-10-22); SPLIT-4, SPLIT-30 |
| 5 | Same register, different leaf from the sibling | pair decided differently, no fact recorded | sibling `L-FILL.whole` by LGA; sibling precedent check P3 recommends random |
| 6 | Metric: fallback `log_loss` | consistent (MET-1, MET-11, MET-9) | churn_telco_south_asia fallback kept (2026-10-21); digicow `log_loss`; MET-9: imbalance alone is no reason (needs repair 6.8%) |
| 7 | HARDWARE_PROBLEM, WATER_QUANTITY and WATER_QUALITY dropped | consistent (LEAK-10; LEAK-38 measured clause) | sibling drops quantity; kick, expresso_churn (fill measured → dropped); LEAK-10 clause "removing it changes no score is no reason to keep" (2026-10-21) |
| 8 | WATERPOINT dropped (OTHER = pump gone, leaves at 98.0-99.6% not functional) | consistent (LEAK-38 near-certainty clause) | homesite status pair (2026-11-11); the sibling keeps `waterpoint_type` (borderline there: best cleaned leaf 94.6%) |
| 9 | Population 0 and 1 → missing; under-construction points dropped; 192 copies dropped | consistent (LEAK-39, LEAK-36, LEAK-19) | sibling's zeros to missing; LEAK-19 copies |

**Details**

**1. Which release enters (PROV-4, PROV-6, PROV-7; EV-4).** Both records have the same Ministry register, actor,
target and three classes. 68.4% of Pump it Up's located points match a row here, and their labels agree on 97.2%.
PROV-7 does not apply: no distinct task has been stated. One record should become `Duplicate`. The builder recommends
A "given PiU's redistribution terms". EV-4 bars that reason: "never the reason for a `No` ... or a marker", and
`Duplicate` is a marker. The curator's CC ("build the open alternative") is why this dataset was built. It is not a
fact that decides which release is canonical.

The two precedents point toward this release on the merits:
- Tourism (2026-11-05, Lennart): the later, larger release of the same NBS survey (24,675 rows, 2022) stayed. The
  earlier competition cut (6,476 rows, 2020) became `Duplicate`, although it had its own target and metric (MAE).
- hiva/nci (2026-11-02, Lennart): the source's own release won over the challenge's derived build of the same rows.

The precedents do not settle one fact. In hiva, the challenge added only a representation nobody can recompute. Pump
it Up adds eight real register columns that this release lacks: funder, installer, construction year, extraction
type, management, payment, permit and GPS height. It also has a date per row. The sibling's precedent check (P1)
recommends Pump it Up as canonical for that reason. So the two reports on the pair point in opposite directions, and
the case is new: more and later rows from the first-party release, against more inputs and dates from the competition
cut. No precedent has weighed rows against columns. Both reports agree that the licence must not be the reason.

| | This release adds | Pump it Up adds |
|---|---|---|
| Rows | 81,991 curated against 59,364; 49,786 of the raw rows match no PiU row | none |
| Inputs | none | 8 register columns, `date_recorded` |
| Publisher | the Ministry's own release (PROV-8) | the competition's cut through Taarifa |
| Source task | none (fallback metric) | the competition's accuracy and random split |

**2. Licence as issue 1.** Builder issue 1 has options A to C, including "do not ship". EV-4 treats terms as a
one-line note and a release-checklist item, never an issue. Wisconsin's licence issue was withdrawn on exactly this
ground (Assessment, 2026-11-06). The licence note itself is well done: both versions of the portal terms are quoted
with dates, and the repository's missing licence is correctly treated as not governing the data. Only the issue
framing departs. The CC on Pump it Up also keeps the licence question open, so the same curator has asked twice, in
one day, for licence questions to be kept open. Two requests are not drift yet, but they are a pattern. If it recurs,
EV-4 needs an amendment rather than case-by-case departures.

**4-5. Split.** The leaf walk follows the tree. FORCED.groups asks for "the unit the use case meets new". That unit is
the water point, with one row per point, so no group can be built. A ward is a place, not a recurring entity.
Precedents that kept random despite a measured place gap:
- sarcoma: site gap 0.64 → 0.77, random kept.
- distribution_transformers_at_cauca: Andrej later gave it `AssumedStationaryRelation` with a reason and kept the
  random folds.

SPLIT-4 and SPLIT-30 make the ward gap (+0.186) a question, not a reason. The sibling holds out whole districts for a
use case that no source states. It ships `L-FILL.whole` on that reframing alone, which departs from "source task
first" (2026-11-24, Andrej): the competition split at random. One fact does separate the two records: here the
use-case text ranks the register's own points, while the sibling's text fills in an unchecked district. But both texts
are ours, not the sources'. The register, the actor and the decision are the same.

Option C of issue 2 (`AssumedStationaryRelation` with a person's reason) is listed correctly as the curator's own
choice. The AI does not set it (house rule). distribution_transformers is the precedent where the curator gave such
a reason for a register re-scored after an inventory.

**6. Metric.** No metric is defined anywhere for this release, so the fallback is correct. Pump it Up's accuracy
belongs to that competition (MET-11). If the curator makes Pump it Up canonical, its accuracy goes with it. If he
makes this release canonical, `log_loss` stays and accuracy is not carried over. The tourism canonical kept its own
metric in the same way.

**7-8. Visit columns and outlet.** Dropping WATER_QUALITY follows LEAK-38's measured clause. The UNKNOWN level is
84.5% not functional, and the share holds within every source type. The sibling keeps `water_quality` on a 0.003
score cost, which LEAK-10 calls no reason. The departure is the sibling's, not this definition's. The same holds for
WATERPOINT: here the conditional test reaches 98.0-99.6% on leaves of 306-452 rows. The sibling's best cleaned leaf
reaches 94.6%.

**Reflection prompts**

**P1. Which release of the Ministry register is canonical, and on what fact?**

* **Problem:**
  - Both records have the same register, actor, label and classes. 97.2% of matched labels agree, and no distinct
    task is stated (PROV-6, PROV-7).
  - Issue 3 recommends this release because of the licence, a reason EV-4 bars.
  - The tourism and hiva/nci precedents kept the larger, later, first-party release. The sibling's precedent check
    weighs Pump it Up's eight extra register columns and dates the other way.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | This release canonical; Pump it Up `Duplicate` (fact: 22,600 more curated points, the later and first-party release, as in tourism and hiva/nci) | follows both precedents on the merits | loses 8 register inputs, dates and the source task |
  | b | Pump it Up canonical; this record `Duplicate` (fact: the richer inputs and a date per row) | richer features; the source's metric and split | 27,500 fewer points; a distinct-inputs argument not used before |
  | c | Both, with a distinct task stated (PROV-7) | keeps both builds | no distinct task found so far |
  | d | Settle it by a measured comparison on the matched rows (same points, each release's inputs, same folds) | decides on data, not on the licence | one more probe before the verdict |

* **Recommendation:** a, stated on rows and publisher, with the licence as a note only. Choose d if the curator
  wants to weigh the eight extra columns.[^p1]

**P2. Withdraw issue 1 as a curator issue and keep the licence as a note?**

* **Problem:**
  - EV-4 (Must): terms are a one-line note and a release-checklist item, never an issue. Wisconsin's licence issue
    was withdrawn on that ground (2026-11-06).
  - The curator asked for an open alternative on this record and kept Pump it Up's licence question open, both on
    the same day. If such requests continue, an amendment is due.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Withdraw issue 1; the quoted portal terms stay in `license` and the record (fact: nothing to decide in curation) | follows EV-4 and wisconsin | the curator's licence interest goes only to the release checklist |
  | b | Keep issue 1 as an exception requested by the curator | matches his CC | an exception to a Must is an amendment in disguise |
  | c | Amend EV-4: a licence may decide between duplicate releases of one source | makes the recurring request explicit | reverses Lennart's 2026-09-23 rule |

* **Recommendation:** a.[^p2]

**P3. One split for the register: random here and districts in the sibling?**

* **Problem:**
  - The two releases have the same register, actor and decision, but this definition ships `L-FORCED.random` and
    the sibling ships `L-FILL.whole` by LGA.
  - The only difference is our own use-case text.
  - Precedents (the competition's random split; ai4d, distribution_transformers, sarcoma) support random.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Random for both; the ward gap stated in the split notes (fact: the unit the use case meets is the point, not the ward) | matches the source task and the precedents | optimistic for unmapped areas (SPLIT-31) |
  | b | Districts or wards for both, with a source fact that planners score unchecked areas | harder test | no source states that use |
  | c | Keep the two different (fact needed: two distinct use cases) | none found | two answers to one question |

* **Recommendation:** a; it touches only the sibling's definition.[^p3]

[^p1]: **PROV-6** (Must): cuts of one dataset are duplicates unless one adds a distinct task. **PROV-7** (Must):
    the distinct task is stated. **EV-4** (Must): a licence is never the reason for a marker.
[^p2]: **EV-4** (Must): terms are a one-line note and a release-checklist item, never an issue for the curator.
[^p3]: **SPLIT-4** (Must): the split follows what the task does, not the size of the gap. **SPLIT-30** (Must): a
    hidden-group hit is a question. **SPLIT-31** (Should): IID over related entities can match the framing. Source task
    first (Andrej, 2026-11-24); use case over label (Andrej, 2026-11-13).

</details>

<details><summary>Advocate</summary>

**Advocate: tanzania_rural_water_points_2015 (2026-11-29)**

**Position: ship after small changes.** The leak work is right and measured. The random split follows the use case
(re-scoring the register's own, already-mapped points). The task beats the class shares by a wide margin on every
split, and it is the Ministry's own first release of the register. The panel's real findings are notes and cheap
cleaning fixes, plus one Must on personal names that the column can meet without hurting the task. The one weighing
call I cannot settle is the split's framing (point 2); I give the evidence and concede what follows if the curator
reads the use case the other way.

**1. The leaks are closed, and every check agrees (P4; LEAK-10 Must, LEAK-38, LEAK-36, LEAK-19)**

* **Evidence.** All four visit readings are dropped on measured grounds: `HARDWARE_PROBLEM` (log loss 0.572 to 0.311
  with it), `WATER_QUANTITY` (DRY 96.6% not functional; 0.572 to 0.487), `WATER_QUALITY` (UNKNOWN 84.5% not
  functional), `WATERPOINT` (OTHER on 77.3% of stolen pumps; three tree leaves of 306-452 points at 98.0-99.6%, LEAK-38's
  near-certainty test). Under-construction points (4,762, 95.9% not functional) are outside the cohort (LEAK-36).
* The claim auditor rechecked 35 claims: 28 hold, 4 slightly wrong (none changes a decision), 0 leak or target claim
  refuted. The column auditor finds no leak in the 10 kept columns. The precedent checker finds every drop consistent.
  The task gamer, without our notes, finds no format, order or copy exploit: its best gain is 0.021 log loss from
  neighbour-label pooling, against a noise floor of 0.008, and it judges that gain "mostly" information a deployed model
  holds. Copies across the split: 0.0%.
* The sibling's mediator ports these same drops (quality, outlet) to `pump_it_up_tanzania_water_points`. This definition
  is the reference for the register, not the departure.

**2. The random split follows the use case (P4; USE-10 Must, SPLIT-4 Must, SPLIT-30 Must, SPLIT-31 Should)**

* **Claim.** The actor re-scores the points of the register it already holds, before their next visit: a known-entity
  regime (USE-10). The unit is the point, one row each (split auditor: 240 shared-coordinate pairs agree on only 59%,
  so they are separate outlets, not repeats). The leaf walk reaches `L-FORCED.random`, and the split auditor confirms it.
* **Evidence against the objection.** Most of the skill comes from labelled neighbours (84.4% of test points have a
  training point within 1 km; without place columns skill falls from 0.273 to 0.035). A deployed planner holds the
  neighbours' last recorded status too (task gamer: "mostly yes"). The part it would not hold, statuses read in the same
  campaign, cannot be measured on an undated extract, and the time basis already says the forward step is untested.
  SPLIT-4: the gap never decides. SPLIT-30: a hidden-group hit is a question, and re-splitting needs an entity that new
  data would not have. A ward is a place the register keeps, not a new entity.
* **Precedents.** sarcoma (site gap shown, random kept), distribution_transformers_at_cauca (an infrastructure register
  with a failure label, random folds), ai4d_lab_tanzania (use case over label). The Pump it Up competition split this
  register at random too (source task first, 2026-11-24).
* **Mildest remedy for the real finding.** Add a `splits_comment` and a `Potential leak, kept on purpose:` note: 84.4%
  within 1 km, skill 0.273 with place against 0.035 without, ward 0.080, district -0.056. Narrow `use_case` and
  `fit_reason` to "points of villages already mapped", and say the skill vanishes for an unmapped district (domain
  practitioner's option A).
* **What I concede.** If the curator reads the use case as "an area nobody has checked", the district split is the
  right one, and there the task is below the class prior (log loss 0.923-0.977 against 0.871). That is `No Signal`
  (SPLIT-28 by analogy, TP-2), not a ward split: the ward split's 0.080 skill rests on the same neighbour lookup at
  4 km (split auditor). The choice is "random with the lookup stated" or "retire", never a ward split in between.

**3. Worth benchmarking under the split the use case needs (P6; TP-1 Must, TP-2 Should)**

* **Evidence.** Random forest beats the dummy on 100% of splits, skill +0.247, no task-probe flag. LightGBM: log loss
  0.633 against 0.871 for the class shares, accuracy 0.724 against 0.569, ROC AUC of "needs a visit" 0.822; 85.5% of
  the top fifth need a visit, against 43.1% overall (domain practitioner). For the decision the use case names, a crew
  sent to the model's top fifth finds twice the base rate of broken points.
* **Why it outranks "only place carries signal".** The tension row "the right split against the score" (P4 over P6):
  the split follows the application, and a signal that is spatial is still a signal. The dataset is tagged `Spatial`;
  a spatial fill-in task is a legitimate benchmark type, distinct from the attribute-driven sibling.

**4. This release should be the canonical copy of the register, on the merits (P5; PROV-6 Must, PROV-8 Must)**

* **Evidence.** It is the Ministry's own release (PROV-8), with 81,991 curated points against Pump it Up's 59,364;
  49,786 of its raw rows match no Pump it Up row [second round: against the labelled set only; against labelled and test
  points about 10,200 more, about 2,300 in Simiyu and Geita]. The two precedents on releases of one source kept the larger,
  later, first-party release (tanzania_tourism over ai4d_lab_tanzania; nci_aids_antiviral_screen over hiva).
* **Concessions.** The licence is no argument (EV-4 Must): issue 3 must not rest on it. Pump it Up adds eight register
  columns and a date per row, and the sibling's panel leaned the other way. No precedent has weighed rows against
  columns, so this is a weighing call. The fact that would settle it is the precedent checker's option d: both
  releases' inputs on the 39,395 matched points, same folds. Either way, PROV-6 decides which record carries
  `Duplicate`; it raises no validity problem in this definition.

**5. Provenance, reproducibility and licence are in order (P5; PROV-8; EV-4 Must)**

* **Evidence.** Pinned commit, size and md5 verified by the claim auditor. The task gamer matched every shipped row to
  the published file on coordinates and name, with the label agreeing on 100% of 81,723 unique matches. The source names
  the Ministry's page, and the World Bank repository's missing licence does not govern data it only redistributes
  (biogeographical_ancestry precedent).
* **Remedy for builder issue 1.** Withdraw it as a curator issue: under EV-4 the portal's quoted terms are a one-line
  note and a release-checklist item (wisconsin withdrawn on the same ground, 2026-11-06). The claim auditor could not
  reach the Wayback quotes, so someone with web access checks them for the release checklist. That is not a review
  issue.

**6. The metric is right (P6; MET-1, MET-11; MET-2)**

* **Evidence.** No metric is defined for this release, so the fallback `log_loss` applies. Pump it Up's accuracy belongs
  to its competition (MET-11). Every test fold holds at least 1,851 needs-repair rows, so all classes are scorable
  (MET-2). The domain practitioner prefers it to accuracy: it is a proper score of the probabilities a planner ranks by,
  while accuracy rewards never predicting "needs repair".

**7. The remaining findings are cheap fixes, one of them a Must (P1 SEL-1 holds; CLEAN-4 Must; CLEAN-10, CLEAN-12 Should)**

* **Personal names (CLEAN-4, Must).** 33,219 point names (40.5%) start with "KWA" ("at X's"), many with a householder's
  name. SEL-1 is not triggered: the government published them, and nobody has objected to their use. But CLEAN-4 asks
  for personal names behind a stable id. The name costs the task nothing (split auditor: "the point's name adds
  nothing"; blind reviewer AUC 0.831 without the string columns, 0.824 with them). Remedy: replace the person part
  of a "KWA ..." name with a stable id, or the whole name (column auditor's options C and B). Dropping the column is
  the fallback if neither is clean.
* **Cleaning (P7, cheap and safe).** `NONE`, `UNKNOWN`, `NO NAME` and `0` names to missing (839 rows). `MACHINE-DRILLED
  BOREHOLE` mapped to `MACHINE DBH` (38 rows). `source_type` `UNKNOWN` to missing, with a `Potential leak, kept on
  purpose:` note (164 rows, 68.9% not functional, 59.1% with unknown quantity; too few rows to drop the column).
* **Notes.** The claim auditor's four corrections: quality "68-96% in 9 of 10 source types", code repeats "421 across
  villages", shipped string counts, the sub-village bullet. Then rerun `dataset check` and the probes.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-1 holds; USE-1 holds, fit approximate (USE-8, narrowed to mapped villages); LEAK-10/38 triggered, fixed
(four visit columns dropped); LEAK-36 cohort; USE-10 known entity, SPLIT-4/30/31 random kept with a note; PROV-6 open
(cross item with pump_it_up; this one canonical on rows and publisher, or option d).
Value: TP-2 holds, skill 0.27 on the use case's split.
Quality: CLEAN-4 fix (personal names behind a stable id); CLEAN-10/12 fixes; notes corrected.
Procedure: EV-4: licence a note, issue 1 withdrawn.
For the curator: the split's framing (mapped villages -> random; unchecked areas -> No Signal); PROV-6 pair.
```

</details>

<details><summary>Critic</summary>

**Critic: tanzania_rural_water_points_2015 (2026-11-29)**

**Verdict: do not ship as defined.** Mark it `Duplicate` of `pump_it_up_tanzania_water_points`, which carries the same
register, actor and label with the inputs the decision needs. If the curator keeps this release anyway, it ships only
as a different, honestly named task (filling in a point's status from its mapped neighbours), after points 1, 5, 6
and 7, and after a tuned check under point 3.

All numbers are from the panel's reports (split auditor, domain practitioner, blind reviewer, claim and column
auditors, precedent checker) and the sibling's mediator. I ran nothing new.

**1. The use case as written is not what the data tests (USE-10, Must; USE-8, Must; USE-9 caution)**

* **Problem.** The use case says an engineer "ranks the points of its register" before a repair visit. Every point in
  the register already has a recorded status. For a known entity, USE-10 says its history is legitimate: the split is
  temporal and the previous outcome is a feature. The engineer would have each point's own last status, and that would
  dominate any model. This task withholds it and gives the neighbours' statuses from the same reading instead.
* **Effect.** The score measures something the stated actor never does: guessing a known point's status from its
  neighbours read the same day. The domain practitioner says so plainly. Under the random split he would use it "to
  flag records that look wrong or are missing inside a mapped village. That is a data-cleaning aid, not a maintenance
  decision."
* **Evidence.**
  * 84.4% of test points have a labelled training point within 1 km (median 0.34 km).
  * Skill is 0.273 with place columns. Without them it is 0.035 (source type and population only).
  * Nearest-neighbour label agreement is 0.700, against 0.460 by chance (split auditor; hidden-group probe).
* **Remedy (mildest).** Rewrite `use_case`, `fit_reason` and the leaf as what the data does: fill in the status of a
  point missing from a mapped village (L-FILL.random, `RetrospectiveFillIn`). Put the 84% and the 0.273 vs 0.035
  numbers in `fit_reason`. USE-9 warns against a use case rephrased only to excuse a gap, so the curator should first
  confirm that this fill-in task is one practitioners have. The domain practitioner doubts that it is.

**2. The split is chosen by its result, and the sibling decides the other way (SPLIT-4, Must; SPLIT-30, Must)**

* **Problem.** The same register, actor and decision ship `L-FILL.whole` by district in the sibling and
  `L-FORCED.random` here (precedent checker, P3). The split auditor's way to reconcile them is: "hold out the area when
  non-place features carry the task, keep random and state the lookup when only place does". That rule picks the
  split by whether a signal survives it. SPLIT-4 says "the gap never decides". The split follows what the deployed
  model meets.
* **Effect.** One question would get two answers. This dataset would keep a split only because the honest one leaves
  it with nothing.
* **Evidence.**
  * The sibling's district split is accepted by both sides and its mediator. The reason is the same neighbour lookup:
    81% of test points within 1 km under random folds.
  * Here the lookup is 84%.
  * The WPMS literature cited by the domain practitioner says stale statuses cluster by area, not by single points.
* **Remedy.** One split for both records, decided in the PROV-6 cross item. If it is the area hold-out, see point 3.
  If it is random for both, the sibling changes instead (precedent checker P3 a).

**3. On the split the realistic use case needs, the task shows no signal (TP-2 step 1, Should; SPLIT-28 by analogy, Must)**

* **Problem.** Holding out the area where statuses are actually missing leaves almost nothing to learn.
* **Evidence (untuned LightGBM, shipped 81,991 rows).**

  | Held out | Log loss (prior about 0.872) | Skill | Source |
  |---|---|---|---|
  | districts | 0.923 | -0.056 | split auditor |
  | districts | 0.977 (accuracy 0.571, majority 0.569) | below prior | domain practitioner |
  | districts | AUC 0.553-0.573 | - | blind reviewer |
  | wards | 0.802 | 0.080 | split auditor |

  The sibling, on the same register, still scores 0.658 accuracy against 0.543 under a district hold-out after its
  agreed drops (its mediator).
* **Rule.** SPLIT-28 retired telemonitoring_parkinsons when every model scored below the mean on unseen groups. That
  was a regression case, but the logic is the same. TP-1 says these untuned runs are a question, not a verdict.
* **Remedy.** Before any verdict that rests on the area split, run TP-2 step 1: tuned methods of several families,
  grouped validation, against the same pipeline on shuffled labels. If none beats shuffled labels: `No Signal`.

**4. It is a cut of the sibling's register and adds no distinct task (PROV-6, Must; PROV-7, Must; EV-4, Must)**

* **Problem.** This release and Pump it Up are one register with the same target, classes and actor. PROV-6 lists
  "added or dropped rows or columns" as a cut, not a distinct task. No PROV-7 task is stated.
* **Evidence.**
  * 39,395 of Pump it Up's 57,588 located points match a row here, and 97.2% of their labels agree.
  * This release has about 22,600 more curated points.
  * It lacks extraction type, management, payment, funder, installer, construction year, altitude and the record date.
  * The domain practitioner names those columns as what an engineer has and what drives failure.
  * The extra rows bring only location, and location is the one thing that does not carry over to unchecked areas
    (point 3).
* **Which one stays.** The licence cannot decide it (EV-4), so builder issue 3's reason ("given PiU's redistribution
  terms") falls. On the merits, the sibling is the one that tests the decision. Its mediator records the sibling's
  canonical status as the outcome its own panel agreed. The precedent checker's tourism and hiva/nci precedents chose
  the larger first-party release. In both of those, the losing copy added nothing the decision needed, which is not
  the case here.
* **Remedy.** Mark this record `Duplicate` of `pump_it_up_tanzania_water_points` in the cross item. If the curator
  wants the open copy for his own reasons, that goes to the release checklist (EV-4), not to the curation verdict.

**5. Householders' names next to coordinates to the millimetre (CLEAN-4, Must; SEL-1, Must)**

* **Evidence.**
  * 33,219 of 81,991 point names (40.5%) start with "KWA" ("at X's place") (claim auditor).
  * In 16,030 of them, two or more words follow, often a full personal name (column auditor).
  * The coordinates have up to 8 decimals, so each such row places a named person's homestead.
  * The Ethics row says "some".
  * The column adds nothing: dropping the name changes skill by about 0 (split auditor), and the blind reviewer's AUC
    rises without the string columns.
* **Rule.** CLEAN-4: hide personal names behind a stable id. That the government published the names does not lift a
  Must.
* **Remedy.** Replace `water_point_name` with a stable id, or drop it. The Ethics row should give the count.

**6. `source_type` UNKNOWN is read at the visit, like the dropped quality UNKNOWN (LEAK-10, Must; CLEAN-10, Should)**

* **Evidence.**
  * 164 rows are 68.9% non functional, against 36.3% overall.
  * 59.1% of them also have an UNKNOWN water quantity, against 1.7% of other rows (column auditor).
  * This is the same mechanism for which `WATER_QUALITY` was dropped.
* **Remedy.** Set UNKNOWN to missing and add a `Potential leak, kept on purpose:` bullet with the share. It is too
  small to drop the column for.

**7. Notes and cleaning (SPLIT-36, Should; CLEAN-10, Should; CLEAN-12, Should)**

* **No `splits_comment`.** The note gives the probe gap (0.625 to 0.438), not the direct reliance: 84.4% of test
  points within 1 km, skill 0.273 vs 0.035, and the district score below the prior. Add a `splits_comment` with these
  numbers (split auditor, finding 2).
* **Placeholder names.** "NONE", "UNKNOWN", "NO NAME" and "0" (839 rows; all of Kilolo) should be missing.
* **One source type spelled two ways.** MACHINE-DRILLED BOREHOLE (38 rows) should map to MACHINE DBH.
* **Claim fixes.** The quality bullet should read "9 of 10 source types". The code bullet should read "421 codes
  across villages". The dtype counts should be the shipped counts (claim auditor).

These are quality fixes. None of them is a reason to exclude.

**What I do not argue**

* The visit-column drops, the outlet drop, the under-construction cohort, population 0 and 1 as missing, and the
  fallback `log_loss` are right.
* No copies cross the split.
* The task gamer finds nothing above 0.021 log loss.
* The licence is a note under EV-4, not a reason either way.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal: tanzania_rural_water_points_2015 (2026-11-29)**

**Net position:** I concede points 1, 3, 5, 6 and 7, and the consistency half of point 2. I dispute point 4's
`Duplicate`. That call depends on the split: it is not settled before the split is.

**1. The use case as written: conceded, and the rewrite is the remedy (USE-10, USE-8)**

The critic is right. An engineer re-scoring the register holds each point's own last status, and USE-10 makes that
history a feature under a temporal split. This undated extract cannot give it. So "ranks the points of its register
before a visit" overstates the fit, and my point 2 leaned on that reading. What follows is the critic's mildest remedy:
L-FILL.random (`RetrospectiveFillIn`), a status missing within a mapped village. It is the same random folds with
honest text, and the 84.4% and 0.273 vs 0.035 numbers go in `fit_reason`. The builder had already weighed this leaf
as an alternative. I accept the USE-9 caution. The domain practitioner rates this task as a data-cleaning aid with a
weak actor, so the curator must confirm the fill-in use before the dataset ships on it.

**2. One split for one register: conceded on consistency; disputed that random is chosen by its result (SPLIT-4)**

* **Conceded.** The split auditor's reconciling rule ("hold out the area when non-place features carry the task") picks
  the split by the signal that survives it. SPLIT-4 bars that. Both records need one split, decided in the PROV-6 cross
  item.
* **Disputed.** My case for random does not rest on the gap. It rests on the unit the use case meets: points of
  mapped villages. The precedent checker finds that the sibling's district split is the departure. Its "unchecked
  district" framing is our text, not the source's, and the competition split this register at random (source task
  first, 2026-11-24; precedent checker P3 a). So consistency can just as well change the sibling. Which way it goes is
  the curator's reading of the use case. The data does not decide it.

**3. A tuned check before any `No Signal`: conceded (TP-1, TP-2)**

Agreed. All the area-split numbers come from untuned LightGBM, and TP-1 makes them a question. If the curator chooses
the area hold-out, run TP-2 step 1 first: tuned families, grouped validation, shuffled labels. If nothing beats the
shuffled labels, the result is `No Signal`, as my brief already said. Then there is no ward split in between.

**4. `Duplicate` of Pump it Up: disputed as premature; a weighing call (PROV-6, PROV-7)**

* **Agreed.** One record carries `Duplicate`. No PROV-7 task is stated, and the licence decides nothing (EV-4).
* **Disputed.** "The sibling is the one that tests the decision" holds only under the area split (point 3). Under
  random or fill-in folds, both releases learn from place. This one then has 22,600 more curated points, and 49,786 of
  its raw rows match no Pump it Up row [second round: against the labelled set only; against labelled and test points
  about 10,200 more, about 2,300 in Simiyu and Geita]. It is also the Ministry's first-party release (PROV-8), which the tourism and
  hiva/nci precedents favoured. That the sibling's panel agreed on Pump it Up as canonical is a panel outcome, not a
  curator decision.
* **What settles it.** Settle the split first. Then run the precedent checker's option d: each release's inputs on the
  39,395 matched points, on the chosen folds. If the eight extra columns win clearly on that split, I concede
  `Duplicate`.

**5-7. Names, `source_type` UNKNOWN, notes and cleaning: conceded**

These match my point 7:
* CLEAN-4: the names behind a stable id, or the column dropped (it carries no signal); the Ethics row gives 40.5%.
* `source_type` UNKNOWN to missing, with a `Potential leak, kept on purpose:` note (164 rows, 68.9%).
* The placeholder names to missing; MACHINE-DRILLED BOREHOLE mapped to MACHINE DBH.
* A `splits_comment` with the reliance numbers.
* The four claim fixes.

**What is left for the curator**

1. **The use case's reading.** Is it fill-in within mapped villages (random, L-FILL.random), or unchecked areas (a
   district hold-out, then a tuned TP-2 check and probably `No Signal`)? Apply the answer to both records.
2. **Which record is canonical.** Decide after (1), by option d.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal: tanzania_rural_water_points_2015 (2026-11-29)**

I concede advocate points 1, 5, 6 and 7. I dispute points 2, 3 and 4. I accept the option the advocate offers in
point 4 (a measured comparison) as the fact that settles the pair. My verdict stays: `Duplicate` of
`pump_it_up_tanzania_water_points`, unless that comparison shows this release adds something.

**Conceded**

* **1. Leaks.** The four visit drops, the under-construction cohort and the copy drops are measured and right. I never
  disputed them.
* **5. Licence.** Issue 1 is withdrawn as a curator issue (EV-4). The Wayback quotes go to the release checklist.
* **6. Metric.** The fallback `log_loss` is right (MET-1, MET-11).
* **7. Fixes.** Agreed in full. This covers my points 5, 6 and 7: names behind a stable id (option C or B), the
  placeholder names to missing, the borehole merge, `source_type` UNKNOWN to missing with a note, the claim auditor's
  corrections, a `splits_comment`, then a rerun of `dataset check` and the probes.

**2. "The random split follows the use case": disputed (USE-10, Must; USE-9; SPLIT-5, Must)**

* **The rule points the other way.** USE-10 says that for a known entity "its history is legitimate: the split is
  temporal and the previous outcome is a feature". The advocate uses the known-entity regime to justify random folds
  that withhold the point's own previous status. The actor holds that status for every point in the register. A
  planner who re-scores mapped points ranks by it first, and this task cannot test it. So the stated actor's decision
  is not what the score measures. The domain practitioner, speaking as that actor, calls it "a data-cleaning aid, not
  a maintenance decision".
* **The narrowed use case.** "Points of villages already mapped" is the use case rephrased to fit what survives. USE-9
  warns against exactly that: "a use case rephrased only to excuse a gap". If the curator accepts it, the use case is
  filling in missing statuses within mapped villages (L-FILL.random), not repair planning. The `use_case` field
  should then say that, not "plans repair and verification visits".
* **The precedents do not carry it.**
  * distribution_transformers_at_cauca kept random folds because the curator gave `AssumedStationaryRelation` with his
    own reason. No such reason exists here, and the AI may not set one.
  * In sarcoma, a lab meets new patients one by one. Here the point is in the register.
  * "Source task first" argues the same random split for Pump it Up. The sibling's panel (mediator, issue 4) rejected
    that under SPLIT-5 for the same measured neighbour lookup: 81% of test points within 1 km there, 84.4% here.
    Accepting random here keeps two answers to one question.
* **Where we already agree.** The advocate concedes that under the "area nobody has checked" reading the task is
  `No Signal`, and that no ward split lies in between. So the whole case rests on whether mapped-village fill-in is a
  task practitioners have. Nobody on the panel has shown that it is.

**3. "Worth benchmarking": disputed on what the number means (TP-2, Should; P4 over P6)**

* **The lift compares against the wrong baseline.** "85.5% of the top fifth need a visit, against 43.1%" is measured
  against knowing nothing. The actor holds each point's own last recorded status, and 8,903 points were already on
  record as "non functional > 6 months" (domain practitioner). A crew planned from that list alone would beat the base
  rate too. The 0.27 skill measures interpolation from neighbours read the same day. It is not shown to add anything
  to the planner's own register.
* **"A spatial fill-in task is a distinct benchmark type" is a PROV-7 claim.** PROV-7 says the comments must state
  why the records are distinct tasks. If the curator wants that, write it as the distinct task in both records. Then
  this record is a separate, location-only task, not "the canonical copy of the register" (point 4). The advocate
  argues both at once. Only one can hold.

**4. "This release should be canonical": disputed, with option d accepted as the decider (PROV-6, Must)**

* **Rows against columns.**
  * The extra 22,600 points add only location. The split auditor and the domain practitioner show that location is
    the one input that does not carry over beyond neighbours.
  * Pump it Up's eight extra register columns keep skill on held-out districts: 0.658 accuracy against 0.543 after
    the agreed drops (its mediator). This release scores below the prior there.
  * The tourism and hiva/nci precedents kept the larger release where the smaller one added nothing the decision
    needed. That is not the case here.
* **Being first-party (PROV-8)** decides what we call the source. It does not decide which cut carries the task.
* **What I accept.** The precedent checker's option d: both releases' inputs on the 39,395 matched points, on the same
  folds, under each split. If this release's inputs match Pump it Up's on the matched points under the agreed split, I
  withdraw the `Duplicate` ask for this record. If Pump it Up's inputs win, this record carries `Duplicate`.

**Judgment record**

```text
Verdict: do not ship as defined; Duplicate of pump_it_up_tanzania_water_points unless option d shows otherwise.
Validity: USE-10 cuts against the random split (the point's own last status is the actor's input); the narrowed use
case is a USE-9 rephrasing; under the area reading, No Signal (both sides agree).
Value: the 0.27 skill is lift over knowing nothing, not over the register the actor holds.
Quality: advocate's point 7 agreed in full (CLEAN-4, CLEAN-10, CLEAN-12, notes, splits_comment).
Procedure: EV-4: licence a note; issue 1 withdrawn (agreed).
For the curator: one split for the register (the cross item); option d settles PROV-6.
```

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Mediator: tanzania_rural_water_points_2015 (retired), second round, 2026-12-12**

**Recommendation: the retirement stands (`No`, `Duplicate` of `pump_it_up_tanzania_water_points`).** No issue for the
curator. One stale claim to correct, and one finding to pass on to Pump it Up's record.

Inputs read: the panel's decisions, claims and context, the devil's advocate's report and its per-fold results, the
record, and Pump it Up's record and definition, for the cross-check. There is no advocate or critic for a retired
record. I ran no new compute: the facts below were re-read from the devil's advocate's per-fold results. No fact is
disputed between sources.

**Facts first: the campaign-fold re-run, recounted**

The devil's advocate reports "9 of 9 folds". Pump it Up's 9 declared folds (3 repeats x 3 folds) hold only **5 distinct
training sides**. "2011 Feb-May" is the test set in all three repeats. "2011 Jun-Dec" and "2012+2013" each appear
twice. Counted once per distinct split (the rule that folds sharing a training side are one split):

| Test campaign(s) | n test | prior | register's 10 inputs | Pump it Up's inputs | both | PiU - register |
|---|---|---|---|---|---|---|
| 2011 Feb-May | 9,667 | 0.871 | 0.950 | 0.868 | 0.866 | -0.082 |
| 2012 | 3,634 | 0.856 | 0.899 | 0.788 | 0.783 | -0.111 |
| 2011 Jun-Dec + 2013 | 20,696 | 0.909 | 1.161 | 0.985 | 1.027 | -0.176 |
| 2011 Jun-Dec | 6,352 | 0.914 | 1.057 | 0.912 | 0.915 | -0.146 |
| 2012 + 2013 | 17,978 | 0.894 | 1.054 | 0.972 | 0.982 | -0.082 |

(log loss, 33,997 same-label pairs, LightGBM 500 trees `regularised(n)`, one seed.) Pump it Up's inputs win on **5 of 5
distinct splits**, by 0.08 to 0.18. The register's inputs score worse than the class prior on all 5. The conclusion
holds. The "SE 0.012 over 9 folds" counts repeated folds more than once, so it understates the uncertainty. With 5 of 5
and the smallest gap 0.082, the SE changes nothing. (On 2 of the 5 splits Pump it Up's untuned model is also above the
prior. Its own record already notes that the untuned model overfits. This affects only the size of the scores, not
which release wins.)

Register-only points as extra training rows for Pump it Up, per distinct split: +0.0011, +0.0073, -0.0003, -0.0005,
+0.0204 (positive = worse). The mean is +0.0056, worse on 3 of 5. The DA's "better on 3 of 9" per fold becomes
"better on 2 of 5 distinct splits, both by under 0.001". Either way the register adds nothing as training rows. The
looser match (3,875 more labelled test points, -0.0015, one seed) is within noise. It is optional for Pump it Up and
says nothing about this record.

**Rulings on the decisions**

| # | Decision | Ruling | What was tried |
|---|---|---|---|
| 1 | Issue 1 A: Pump it Up keeps the task, this record `Duplicate` (PROV-6, PROV-7; EV-4) | **stands** | Pair test re-run on Pump it Up's shipped campaign folds: register 1.015 against Pump it Up 0.905 (fold-weighted), Pump it Up better on 5 of 5 distinct splits; the register's columns add nothing (+0.006 worse); its unmatched points do not help Pump it Up's training (+0.0056). Same verdict as the first round under random (0.703 / 0.585) and district (0.953 / 0.796) folds. No distinct task (PROV-7): same target, actor and register, with fewer inputs. The licence (the register's terms are better than DrivenData's) is no evidence (EV-4). The rule changes since 11-27 (the better-data retirements, SPLIT-28) point the same way or do not bear on it. |
| 2 | Issue 2: use case and split if the record stays, moot | **stands** (moot) | Issue 1 stands. The DA's note that the campaign could be recovered per district (purity 1.0 median) would matter only if the record were revived. |
| - | Unargued choices (under-construction drop, visit columns dropped, name id, random split, fallback `log_loss`, licence a note) | stand / moot | None bears on whether the record should be retired. |

Reflection: nothing went wrong in the decision. The only change since it was taken is that Pump it Up's split moved to
campaign folds, and the re-run under those folds gives the same answer. The register is now used where it adds value,
as the label source of Pump it Up's 8,778 added points (Pump it Up issue 7 B).

**The "22,652 more points" claim**

**Ruling: overstated as a measure of new coverage. This is a text fix, not an issue.** 81,991 - 59,339 = 22,652 is
correct arithmetic, but it compares the register with the competition's *labelled* set only, using a strict
name-and-cell key. Measured by the DA:

| Count | Recorded | Second round |
|---|---|---|
| Register points (not under construction, located) | 81,991 curated | 82,175 |
| Competition points to compare against | 59,339 labelled | 71,981 located, labelled + test |
| Excess of the register | 22,652 (27,545 raw; 49,786 raw rows unmatched) | about 10,200 |
| Register points with no same-name competition point within 0.05 degrees | - | 15,354 |
| ...of which in districts where the register holds more than 1.5x the competition's points (mostly Simiyu and Geita: Bariadi 867, Itilima 696, Geita 492, Busega 379, Nyang'wale 207) | - | 2,343 |

The rest of the 15,354 sit in districts the competition covers about as densely (Iringa Rural, Makete, Ludewa, Njombe
Urban, Mufindi). They lie a median of about 550 m from a competition point, which suggests the same mapping under other
names, though no point was matched to prove it. So "about 2,300 truly new" is a reasonable estimate of new coverage.
"About 10,000" is the ceiling. The correction weakens option B further and changes no decision.

**Finding to pass on (Pump it Up's record, not this one)**

877 of Pump it Up's 68,117 shipped points match, one to one by name and 0.01-degree cell, a register point recorded as
`HARDWARE_PROBLEM = UNDER CONSTRUCTION`. 92.5% of them are labelled non functional, against 37.9% of the other matched
points. They fall in all four campaigns. This record dropped that cohort (4,762 points; LEAK-36, LEAK-22). Pump it
Up's record notes only the 176 among the added test points ("kept as matched"). The roughly 700 in the competition's
labelled set were never counted. 877 is a lower bound, because about a third of Pump it Up's points have no strict
match. This is a potential-leak or cohort question for Pump it Up's second round, with options a (drop the matched
rows), b (keep, with a `Potential leak, kept on purpose:` note) or c (a flag column, missing where unmatched). It is
not an issue on this record.

**Issues for the writer**

None.

**Text fixes (this record)**

1. Outcome, issue 1 features table, option B row, and the review-panel lines quoting "22,652 more points" / "22,600
   more curated points": replace with "22,652 more rows than Pump it Up's labelled set; against the competition's
   labelled and test points together, about 10,000 more located points, about 2,300 of them in districts the
   competition barely covers (Simiyu, Geita)". Alternatively, add one CC or Assessment line with these numbers and
   leave the earlier text as it was.
2. Siblings bullet and claims row 31-33: "27,545 more rows (49,786 of its rows match no Pump it Up row)" should say
   that the comparison is with the labelled set and the strict key. The same correction applies.
3. Assessment (AI, 2026-11-30) "whether a larger Pump it Up can be built from both releases is answered in Pump it
   Up's review": now answered. Pump it Up issue 7 B labels 8,778 competition test points from this register. A short
   pointer would do.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Devil's advocate: tanzania_rural_water_points_2015 (retired), second round, 2026-12-12**

**Verdict.** The retirement as `Duplicate` of `pump_it_up_tanzania_water_points` (issue 1 A) **stands**, and it is
firmer than when it was decided. Issue 2 (moot) **stands**. Re-run under Pump it Up's shipped campaign folds, the pair
test gives the same answer as under random and district folds. The register's extra points do not improve Pump it Up
when added as training rows. The register's only remaining value is as a label source for Pump it Up, which is already
how Pump it Up uses it. Two things nobody raised, both about Pump it Up and not grounds to revive this record:
(1) 877 shipped Pump it Up points are under construction in the register, the cohort this record dropped;
(2) the record overstates how many points the register adds.

The runs cover coverage, the pair test on campaign folds, the augmentation test, test-point counts, what the
register-only points are, a looser match, looser-matched test points added to Pump it Up, and under-construction points
in Pump it Up. The model is the one Pump it Up's own split evidence uses: LightGBM with 500 trees and `regularised(n)`.
Pump it Up's 9 declared campaign folds come from `ds.make_splits()` on its definition.

**Part 1: what everybody overlooked**

**1. 877 shipped Pump it Up points are "under construction" in the register: this record dropped that cohort, Pump it Up keeps it (LEAK-36, cross-record consistency)**

* **Evidence:** 43,295 of Pump it Up's 68,117 shipped points match a register point one to one by name and
  0.01-degree cell. Of these, 877 are `HARDWARE_PROBLEM = UNDER CONSTRUCTION` in the register: 92.5% are labelled non
  functional in Pump it Up, against 37.9% for the other matched points. Their median `construction_year` is 2011, the
  mapping year, and 35.9% have no year. They fall in all four campaigns (2013: 420, 2011 Feb-May: 213, 2012: 134,
  2011 Jun-Dec: 110). 877 is a lower bound, because a third of Pump it Up's points have no strict match.
* **What was said before:** this record dropped its 4,762 under-construction points as outside the task's cohort
  (LEAK-36, LEAK-22: "not yet in service"). Pump it Up's issue 7 noted only the 176 under-construction points among
  the *added* test points ("stay as matched"). The about 700 in the competition's own labelled set were never counted.
  Pump it Up has no column that records the construction state.
* **Effect:** a point that is not yet in service is "non functional" for a reason that is not a failure. A planner
  holds the "under construction" state, so either the cohort excludes these points or a feature should show the state.
  The effect is small (1.3% of rows) but it is a definition inconsistency between two records of one register.
* **Options (Pump it Up's review, not this record's):**
  a. Drop the register-matched under-construction points from Pump it Up (877 rows). Pro: the same cohort as the
     retired record decided. Con: about two-thirds of the rows have no match, so some such points remain.
  b. Keep them, with a `Potential leak, kept on purpose:` note giving these numbers. Pro: no change to the rows. Con:
     the two records of one register stay inconsistent.
  c. Add a flag `under_construction_in_register`. Con: it is known only for matched rows, so it is missing in a
     pattern.
  **Recommendation:** a, with the count in a curation bullet. It is a small, mechanical consistency fix. Raise it as
  an issue in Pump it Up's second round (the feedback rule: every potential leak gets its own curator issue).
* **Reflection:** a question nobody asked. The cohort decision was taken on the register's side, and the sibling
  record was never checked for the same rows, even after the register became one of its sources (issue 7).

**2. The record overstates the register's extra points (claim accuracy; it strengthens the retirement)**

* **The record says:** "22,652 more points" (81,991 against 59,339) and "49,786 of its rows match no Pump it Up row".
  Pump it Up's issue 7 said "the register's other 40,969 points lack the build and operation columns". Those counts
  compare the register with the competition's *labelled* set only, use a strict key (the same rounded 0.01-degree
  cell), and leave out the competition's 14,850 test points.
* **Measured:** of the 82,175 register points that are not under construction, 39,540 match a labelled competition
  point and 8,782 a test point by the strict key. Of the remaining 33,853, 18,499 have a competition point of the same
  name within 0.05 degrees, so they fell on the other side of a cell boundary. 15,354 are left. Of those, whole
  districts match no name at all, although the competition holds about as many points there: Iringa Rural (998 in the
  register against 914 competition points), Makete (940/757), Ludewa (783/687), Njombe Urban (744/585) and Mufindi
  (705/627). These register-only points lie a median of 0.005 degrees (about 550 m) from a competition point, so most
  are the same mapping under other names. Genuinely new coverage is about 2,300 points, in districts where the
  register has more than 1.5 times the competition's points. These are mostly the new regions Simiyu and Geita
  (Bariadi 873 against 2, Busega 379 against 0, Geita 493 against 2, Nyang'wale 207 against 0). In all, the register
  has 82,175 located points and the competition 71,981, about 10,000 more.
* **Effect:** the "+22,652 points" weighed for option B was mostly the competition's own test points and renamed
  points. The real gain in new points is about 2,000 to 10,000, with no build columns and no date. The decision does
  not change.
* **Recommendation:** correct the count in the record's `## Review` Outcome and in the CC line, or add one CC line
  with these numbers. No change to the verdict.
* **Reflection:** evidence missing (the match was strict and ran against the labelled set only). Nothing misled.

**Looked, and found sound**

* **A later status in the register:** none. The labels agree on 99.84% of one-to-one pairs (34,052 pairs), and 99.93%
  under a looser rule. So the register repeats the 2011-2013 readings. It holds no re-visit, and no row has a date.
* **A different target:** `STATUS` adds a non-functional duration (<3 months 1,129, <6 months 1,522, >3 months 499,
  >6 months 8,903), but 22,360 non-functional rows have no duration. `HARDWARE_PROBLEM` (the cause) is read at the
  same visit. Neither gives a usable distinct task (PROV-7).
* **Rows the register could still give Pump it Up:** a looser match labels 3,887 more competition test points. The
  rule is: same name, a register point within 0.01 degrees, the name unique in its 0.05-degree cell of the test file,
  and the register's statuses agree. On 13,600 labelled points that the strict key misses, this rule agrees with the
  competition label 99.93%. Added to Pump it Up (3,875 rows after its `_clean`), they change log loss by -0.0015
  (fold-weighted over the 9 folds; one seed; better on 3 of 5 distinct test sets) and accuracy by -0.0005. That is no
  measurable gain: optional for Pump it Up, and no reason for this record.
* **Population served:** on the same points, the register's population and Pump it Up's correlate at only 0.095. These
  are two different readings of the field. This matters only if the record were revived.
* **The time basis if the record were revived:** "Time: Lost" is partly wrong. Each district's campaign can be read
  from the matched points (median purity 1.0; 89.7% of districts at 0.9 or more), so the register could be split by
  campaign. This is moot under issue 1 A.

**Part 2: the decisions on trial**

| Decision | Who, when | Case against | My test | Recorded | Mine | Verdict | Rule |
|---|---|---|---|---|---|---|---|
| Issue 1 A: Pump it Up keeps the task, this record `Duplicate` | Andrej, 2026-11-30 | B: the Ministry's first-party release with more points and an open licence; or C: the split changed since, so re-test | Pair test on 33,997 same-label pairs under the 9 shipped campaign folds; register-only points added to Pump it Up's training | random: register 0.703 / Pump it Up 0.585; districts: 0.953 / 0.796 | campaigns: register 1.015 (acc 0.537), Pump it Up 0.905 (0.643), both 0.911 (0.650), prior 0.888; Pump it Up minus register -0.110 (SE 0.012, 9 of 9 folds); adding the register's columns +0.006 (SE 0.005, worse); register-only rows as extra training: +0.0056 log loss (SE 0.0029, better on 3 of 9), accuracy +0.007 | **stands** | PROV-6 (Must: "added or dropped rows or columns" is named as no distinct task), PROV-7, EV-4 |
| Issue 2: use case and split, moot | Andrej, 2026-11-30 | if the record stays, its random split contradicts the sibling's campaign split | none needed: issue 1 stands | moot | moot; if revived, a campaign split by district is possible | **stands** | SPLIT-4 |
| Rows: 4,762 under-construction points dropped | first panel, agreed | none against, for this record | under-construction matches on the sibling | 95.9% not functional | 92.5% not functional in Pump it Up | stands here; **inconsistent with Pump it Up** (finding 1) | LEAK-36, LEAK-22 |
| Visit columns dropped (hardware problem, quantity, quality, outlet), `STATUS` dropped | first panel, agreed | none | not re-tested (moot); Pump it Up ports the same drops | | | stands | LEAK-10, LEAK-38 |
| Name as a stable id, placeholders and unknown source type missing | first panel (CLEAN-4/10/12) | Pump it Up keeps names as published (its issue 2 A), an inconsistency | moot under retirement | | | stands (moot) | CLEAN-4 |
| Random 3 x 3 split, `L-FORCED.random` | builder | chosen by its result; the sibling is grouped | moot | | | moot | SPLIT-4 |
| Fallback `log_loss` | builder | none | | | | stands; the sibling also uses log loss | MET-1, MET-11 |
| Licence a note | panel | the register's licence is better than DrivenData's | EV-4 rules this out as evidence | | | stands | EV-4 |
| Evidence weighed: "22,652 more points" | panel, Outcome | the count overstates the gain | coverage and register-only point counts | 22,652 / 49,786 | about 2,300 new districts' points, about 10,000 in all | **weakened** (the claim, not the decision) | finding 2 |

**Issue 1, in detail**

* **The case for B, at its best:** the Ministry's own register, the release Pump it Up was drawn from, with about
  10,000 more located points, the newer regions Geita and Simiyu, and reuse terms that allow redistribution. A
  benchmark that ships DrivenData's competition-only files when the government released the register openly picks
  the weaker provenance.
* **Why it fails:** the licence is no evidence (EV-4). The extra points carry no input the task needs. Under the
  shipped campaign folds, the register's ten columns score *worse than the class prior* (1.015 against 0.888), while
  Pump it Up's inputs beat them on every fold. As extra training rows they make Pump it Up's log loss slightly worse
  (+0.0056). PROV-6 names "added ... rows" as no distinct task.
* **The case for C (keep both):** "Predict status from place and source only" would be another task. It fails PROV-7,
  because it is the same target and actor with fewer inputs, and it scores below the prior on unseen campaigns.
* **Since the decision:** Pump it Up now carries the register as a `part` source, supplying 8,778 labels. The register
  is used where it adds value. This is the outcome Andrej's note asked for ("would it actually be possible to
  construct a larger one based on all information we have?").
* **Recommendation:** keep A. Correct the "22,652 more points" claim (finding 2).

**Reflection**

Nothing on this record went wrong in its decisions. The two findings come from one cause: after the register became
a source of Pump it Up (issue 7, 2026-12-01), nobody re-read the retired record's own decisions (the cohort, the
counts) against the sibling. The question raised for this round, that the pair test was never re-run under campaign
folds, is answered: re-run, it holds.

</details>

## Reference

@misc{tanzania_mowi2015waterpoints,
  author = {{Ministry of Water and Irrigation, Directorate of Rural Water Supply}},
  title = {Water Points Location in Rural Water Supply -- July 2015},
  year = {2015},
  howpublished = {Tanzania Government Open Data Portal, \url{http://opendata.go.tz/dataset/water-points-in-rural-water-suppy}; copy: \url{https://github.com/WorldBank-Transport/waterdash} commit 64c18a1e},
}
