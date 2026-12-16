---
unique_name: fpa_fod_wildfire_cause
name: 'Spatial wildfire occurrence data for the United States, 1992-2024 (FPA FOD, 7th edition): wildfire cause'
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Class-dependent Recording
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Dated Event Log
original_source: GOV Website
year: '2026'
collection_period: 1992-2024
domain: environmental science & climate
required_split:
- Temporal (NON-IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://doi.org/10.2737/RDS-2013-0009.7
- https://doi.org/10.2737/RDS-2013-0009.6
- https://doi.org/10.5194/essd-6-1-2014
- https://doi.org/10.5281/zenodo.8381129
- https://doi.org/10.5194/essd-16-3045-2024
- https://www.kaggle.com/datasets/rtatman/188-million-us-wildfires
v2_path: datasets/_dev/tabarena-v0pt2/fpa_fod_wildfire_cause_1m/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: the US Forest Service's fire-occurrence database (about 2.3 million US wildfires, 1992-2020) with the general cause as a multiclass target, a task the Kaggle mirror poses; no source names a decision, several cause and name columns spell or coarsen the target, and reporting systems may code causes differently.
- Source: Short, K. C. (USDA Forest Service, Rocky Mountain Research Station), first in Earth System Science Data 6:1-27 (2014, https://doi.org/10.5194/essd-6-1-2014): "nearly 1.6 million records" of 1992-2011, compiled "for the national, interagency Fire Program Analysis (FPA) application"; 6th edition 1992-2020 (Short 2022, https://doi.org/10.2737/RDS-2013-0009.6; the archive page answered 403 or "Service unavailable" on 2026-10-31, so its fields come from the USFS map-service listing (NWCG_CAUSE_CLASSIFICATION, NWCG_GENERAL_CAUSE, NWCG_CAUSE_AGE_CATEGORY) and the screening of `fpa_fod_attributes_wildfire_size`). As published in the Kaggle mirror of the 3rd update (https://www.kaggle.com/datasets/rtatman/188-million-us-wildfires, 1.88 million fires, 1992-2015, SQLite): one row per fire with source system, reporting agency and unit, fire name, ICS-209 and MTBS ids and names, complex name, discovery date, day and time, cause code and description, containment date and time, final size and size class, coordinates, land owner, state and county; target NWCG_GENERAL_CAUSE in the 6th edition (STAT_CAUSE_DESCR in the mirror), with the missing or undetermined causes as an unlabelled pool.
- Use case: a fire-prevention planner or investigator attributes a probable cause to a fire whose cause was not determined, to target prevention (burn restrictions, arson patrols, power-line and railway work); the Kaggle mirror only asks "Given the size, location and date, can you predict the cause of a fire wildfire?"; fit approximate (the use case is ours); regime temporal by discovery year (29 years), with the reporting unit as a grouping to weigh (SPLIT-3).
- Siblings and duplicates: `fpa_fod_attributes_wildfire_size` (`TBD -> Yes`, priority 2, screened this run): the same fires plus about 270 ignition-point covariates with the final size as target, a distinct task (PROV-7), and its covariates could enrich this one; `wildfireia_initial_attack_failure` (unscreened): a cut of the natural fires with a size label; `forest_fires` (`Yes`): another source and target. External collections: none in our vocabulary; the Kaggle mirror is an older release of the same source (PROV-6), so build from the 6th edition.
- Better data: no new search; found through the gap scout for multiclass tasks.
- Papers and pages: Short 2014 (ESSD abstract read); Pourmohamad et al. 2024 (ESSD, FPA FOD-Attributes, offered for ML models); a 2026 BIO Web of Conferences paper on four broad US cause classes (search snippet only: tree models ahead on cross-validated accuracy, with a warning that the cause may be inferred partly from post-ignition attributes in the record); an ERL 2023 study of ignition causes in southern France (another source, not read).
- Metric: none found (the ESSD 2014 abstract, the Kaggle description, the search snippets; the 2026 paper's cross-validated accuracy is one paper's habit, not read), so the fallback `log_loss` (MET-1, MET-5, MET-8). Inputs: none.
- Risks for /add-dataset: NWCG_CAUSE_CLASSIFICATION (human or natural) coarsens the target and NWCG_CAUSE_AGE_CATEGORY is filled for human causes only, both go (LEAK); fire, ICS-209, MTBS and complex names can spell the cause and go or are checked; containment date and final size are known only later, so the prediction point (at discovery, or when the record is closed) decides whether they stay (USE, LEAK); federal, state and local source systems fill causes differently (`Class-dependent Recording` to probe, LEAK-13); the class set (12 named causes; the undetermined rows dropped); 2.3 million rows (a 1M version or a year range).
- Priority: gap + (multiclass is thin), use case 0 (no source names an actor or decision), source + (USFS data archive and ESSD paper), shape + (millions of fires, categorical, date and numeric columns, 29 years), risk - (columns that spell or coarsen the cause; the prediction point to settle).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for multiclass tasks.
- as published: about 2.3 million wildfire records (Zenodo: >2.2 million in CONUS), 1992-2020; one record per fire with discovery date and time, lat/lon, state/county, reporting agency, unit and land owner, cause ...; target: NWCG_GENERAL_CAUSE (12 named causes such as debris and open burning, arson, equipment and vehicle use, lightning/natural, power lines, railroad, smoking, ...; access: open.
- Why: Federal compiled record of every reported US wildfire with an expert-determined cause; the 2017 Kaggle mirror already posed cause prediction as the task, and the FPA FOD-Attributes paper offers the data for predictive ML models. Rows to exclude: undetermined causes as the unlabeled pool; drop final size and ...
- Adds: A large, open multiclass task with a temporal (29 years) and grouped (agency, state, unit) structure and mixed types (high-cardinality categoricals, dates, coordinates, numerics); a first environmental hazard multiclass task

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: the task's table holds the 1,972,001 fires with a named cause in the 7th edition (1992-2024, 12 classes), with 12 inputs known at discovery. The call stands at priority 3. Build from the 7th edition: it came out in 2026 and replaces the 6th edition the record links.
- As published: the 7th edition, "Spatial wildfire occurrence data for the United States, 1992-2024 [FPA_FOD_20260615]" (Short 2026, https://doi.org/10.2737/RDS-2013-0009.7; metadata published 2026-09-09), "includes 2.66 million geo-referenced wildfire records". The USFS map service that serves it (https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_FireOccurrenceCurrentEdition_01/MapServer/0, layer Fire_FPA_FOD_7th_Fires) counts 2,661,383 records ("Point and Vector Object Count: 2661383" in its FGDC metadata) with 37 attribute columns besides OBJECTID, GLOBALID and the shape. It is one table with one row per fire. The 6th edition the record links (RDS-2013-0009.6, 1992-2020) holds "2.3 million" records by its abstract. Its exact count was not obtained: the RDS archive answered 403 to every request on 2026-11-08, and its map service EDW_FireOccurrence6thEdition_01 is "not started". The target NWCG_GENERAL_CAUSE has 13 values (group-by on the layer): Missing data/not specified/undetermined 689,382 (25.9%), Debris and open burning 611,386, Natural 356,409, Arson/incendiarism 339,463, Equipment and vehicle use 216,803, Recreation and ceremony 112,151, Other causes 91,803, Misuse of fire by a minor 69,469, Smoking 67,658, Power generation/transmission/distribution 42,075, Railroad operations and maintenance 38,968, Fireworks 21,350, Firearms and explosives use 4,466.
- The task's table: the 1,972,001 fires with a named cause, counted on the layer (41,233 to 88,150 a year; 62,505 in 2024). That leaves 12 classes, of which "Other causes" (91,803) is a residual class to keep or merge. The 689,382 undetermined fires are the pool the use case would score. Their share differs by source system type: 28.5% of the 1,714,018 nonfederal records, 13.1% of the 539,344 federal ones and 31.9% of the 408,021 interagency ones. Known at discovery, 12 inputs: SOURCE_SYSTEM_TYPE, SOURCE_SYSTEM, NWCG_REPORTING_AGENCY, NWCG_REPORTING_UNIT_ID, SOURCE_REPORTING_UNIT, DISCOVERY_DATE, DISCOVERY_TIME, LATITUDE, LONGITUDE, OWNER_DESCR, STATE and FIPS_CODE. FIRE_YEAR and DISCOVERY_DOY repeat the date, COUNTY and FIPS_NAME repeat FIPS_CODE, and the two unit names repeat their codes. DISCOVERY_TIME is null for 575,442 of the labelled fires (29.2%). Known only later: FIRE_SIZE and FIRE_SIZE_CLASS (the final perimeter), CONT_DATE, CONT_DOY, CONT_TIME, FIRE_NAME, FIRE_CODE, COMPLEX_NAME, and the ICS-209 and MTBS ids and MTBS name. Ids: FOD_ID, FPA_ID, LOCAL_FIRE_REPORT_ID, LOCAL_INCIDENT_ID. If the prediction point is the closed report rather than discovery, the final size and the containment date and time add three inputs. Two columns come from the target and must go (LEAK-10). NWCG_CAUSE_CLASSIFICATION (Human 2,034,178, Natural 356,409, Missing 270,796) equals "Natural" exactly where the target does. NWCG_CAUSE_AGE_CATEGORY ("If cause attributed to children (ages 0-12) or adolescents (13-17), the value for this data element is set to Minor; otherwise null") is "Minor" for all 69,469 fires of "Misuse of fire by a minor" and for 9,543 others (6,187 of them Fireworks). Fire names sometimes spell the cause: 2,287 of the 2,512 names with "LIGHTNING" are Natural, and 1,040 of the 2,576 with "RAILROAD" or "TRAIN" are Railroad. FIRE_NAME goes anyway. The FPA FOD-Attributes covariates (Zenodo 8381129, CONUS 1992-2020, 6th edition ids) could join by FOD_ID for the years they cover. Whether the 7th edition keeps the 6th edition's FOD_IDs was not checked.
- Access: open. The metadata says "These data were collected using funding from the U.S. Government and can be used without additional permissions or fees" and asks for a citation; "Access Constraints: None". The RDS archive ships accdb, gdb, gpkg and sqlite downloads; their sizes were not read because of the 403. The ArcGIS REST layer answers queries and statistics without login, at most 2,000 records per page (about 1,331 pages for all records). Kaggle mirrors of the 6th edition exist (behroozsohrabi/us-wildfire-records-6th-edition: data.csv 1,066,385,139 bytes, data.sqlite 1,123,016,704 bytes, CC0). The record's Kaggle link is the 3rd update (1.88 million fires, 1992-2015).
- Changes the call: the edition. The 7th edition (2026, 1992-2024, 2,661,383 records) supersedes the 6th edition the record names. The build should use it (PROV-6, a newer version of the same source), and the record's year and links should follow. With it the labelled table has 1,972,001 fires, just under 2 million. With the 6th edition it would be smaller (count not obtained). The undetermined share (25.9%) depends on the reporting system, which supports the `Class-dependent Recording` probe the screening named (LEAK-13). It also bears on the fit: a model trained on fires whose cause was determined is applied to fires whose cause was not, and those come more often from nonfederal and interagency systems (USE-8, approximate). None of this moves the priority: 3 stands. The sibling `fpa_fod_attributes_wildfire_size` (`TBD -> Yes`, priority 2) is the same fires with the final size as target (PROV-7, a distinct task); its covariates cover only the 6th edition's years (1992-2020, CONUS). `wildfireia_initial_attack_failure` is a cut of the natural fires with a size label, another task.
- Not checked: the exact row count and the file sizes of the 6th and 7th edition downloads (the RDS archive answered 403); whether the 7th edition re-coded the causes of earlier years; the fill of DISCOVERY_TIME and OWNER_DESCR by year.

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates, round 2 (wide tables outside biology and medicine, tables with 2M+ rows).

CC (2026-12-02, Andrej): the declared horizon is checked: it stays one calendar year per test window with no gap; the check's short-December warning is not accepted in the definition (review horizon H, ok, A as implemented).

CC (2026-12-03, Andrej): the training history starts in 2005 (review issue 1, option d):
- `_clean` keeps the fires discovered from 2005-01-01 on: 1,094,742 fires (784,802 of 1992-2004 left out); train sides 953,494 / 1,003,104 / 1,048,035 for 2022 / 2023 / 2024, test windows unchanged.
- Reason: a benchmark's million-fire sample reaches back only to 2004-2005 anyway; all fires since 1992 train a worse LightGBM (+0.012) and linear model (+0.017) in 3 of 3 windows; the 1990s records leave hour and land owner unrecorded far more often.
- Issue 5's option b is now what the definition does; issue 5 stays open for its own decision.

CC (2026-12-03, Andrej): "Other causes" stays left out in every year, 11 named causes (review issue 2, ok, a as implemented).

CC (2026-12-03, Andrej): the five reporting fields (system type, system, agency, NWCG unit, source unit) stay inputs (review issue 3, ok, a as implemented).

CC (2026-12-03, Andrej): the data stay read from the Forest Service's map service with the record count asserted (review issue 4, ok, a as implemented).

CC (2026-12-03, Andrej): the history is cut in the definition, container and train sides from 2005 on (review issue 5, change, b; already implemented with issue 1's option d).

CC (2026-12-03, Andrej): the test windows stay 2024, 2023 and 2022, and the splits comment now gives the reason: only these years come from the interagency system a deployed model meets (review issue 6, ok, a as implemented).

CC (2026-12-03, Andrej): the data stay unchanged; the curation note on counts over all rows stays the protocol line (review issue 7, ok, a as implemented).

CC (2026-12-03, Andrej): the discovery hour ships with its gaps, which are reports filed without any times (review issue 8, ok, a as implemented).

CC (2026-12-03, Andrej): the county code ships as published with its gaps, which fall in training only, so the temporal split leaves the test windows without them (review issue 9, ok, a as implemented).

CC (2026-12-03, Andrej): the declared split (temporal on `discovery_date`, three one-year windows 2022, 2023 and 2024, training on the fires since 2005, no gap) is checked and signed off as declared.

CC (2026-12-04, Andrej): the split trains with a 3-month gap, the fires discovered by 30 September of the year before each test year, as a refit at the window's start learns only causes already reported (the final report is approved a median 67 to 78 days after discovery); 86.6%, 90.9% and 95.0% of the kept fires train the 2022, 2023 and 2024 windows (review issue 10, change, b).

CC (2026-12-03, Andrej): the declared metric (plain log loss over the 11 named causes, the fallback for multiclass classification) is checked and signed off as declared.

**Assessment (AI, 2026-11-08):** the build uses the 7th edition (Short 2026, 1992-2024), which supersedes the 6th the record links (PROV-6); the link and year follow at /add-dataset.

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (the eight documentation changes applied; issues 1-3 stay at option (a) unless the curator chooses otherwise); disputed: SPLIT-20 against SPLIT-14 (start of the training history), LEAK-13/USE-6 (the reporting fields, settled by a linear fit on 2022: 1.4151 with all fields, 1.4501 without the five), LEAK-25 citation (fixed); for the curator: issues 1-4. Priority 3: gap +, use case 0, source +, shape +, risk - (multiclass is thin; the use case is ours, not the source's; USFS archive with Short's ESSD papers; 1.14M fires, mixed types, temporal; the labelled population is about half of each test year and the training history spans the 2020-2021 reporting break).

**Assessment (AI, 2026-12-01):** port of the definition onto main's API and record rules; Lennart's curation is unchanged. Definition: one publication `Source` in place of the old source fields; `version_of`, `version_comment` and `row_budget` removed (the `_1m` name carries the collection's budget), so the container keeps every earlier fire and a benchmark sub-samples each train side (until now the definition drew a random 1M of all years); `split_leaf = "L-ORDER.windows"`. Record: `required_split` and the `Non-IID (Temporal)` tag set to the definition's values; collection type `Dated Event Log` (one fire report per row with its discovery date), `Samples: Over Time`, `Time: Dated`, `Target: Varying Delay` (the cause the report records once the fire is investigated and the report closed), `collection_period: 1992-2024` (the 7th edition). For the curator: the horizon (H) and issues 5 and 6 of the review. The README is not regenerated (no build).

CC (2026-12-04, Andrej): the declared split (temporal on `discovery_date`, three one-year windows 2022, 2023 and 2024, training on the fires since 2005 discovered by 30 September of the year before, a 3-month gap of review issue 10) is checked and signed off as declared.

CC (2026-12-12, Andrej): each training fire enters a window's training side only when its own arrival in the national record precedes the window's start (review issue 11, change, b): the approval of its final report where certified, else the creation of its InFORM record, else its discovery plus 3 months; the 3-month gap stays. The training sides hold 922,491, 960,911 and 1,014,087 fires (84.3%, 87.8% and 92.6%) for 2022, 2023 and 2024. The check's `time_newest_period_short` warning is accepted with it: December 2024 holds 48.6 kept fires a day against a median of 48.5 over the Decembers of 2005-2023, the season's low.

CC (2026-12-12, Andrej): the declared split (temporal on `discovery_date`, three one-year windows 2022, 2023 and 2024, training on the fires since 2005 discovered by 30 September of the year before and known to the national record before the window, of review issues 10 and 11) is checked, as changed by review issue 11.
CC (2026-12-16, Andrej): review issues 12, 13 and 14 decided. 12 (change, b): the use case leads with the discovery-time use (the reporting unit's prevention staff estimate the likely cause from the first report), keeps the investigator-dispatch decision as an example and names the retrospective attribution of the fires whose record carries no cause as the same model applied later, which the split does not test. 13 (change, b): the record carries `Class-dependent Recording`, with one curation note giving what differs by cause (the hour's missingness 0.0% to 30.6% within the 2022 window and 0.0% to 27.9% within 2024, the county code missing only in training, the land owner), how much the recording alone gives away (unit-conditioned Cramer's V 0.057 to 0.090; a format-and-missingness model at 1.85973 against the class shares' 1.83804) and what was done. 14 (change, b): `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` are stripped and upper-cased in cleaning, beside the land-owner fix — 22 levels collapse, 4,718 rows (0.43%) change value, 189 of them in a test window, and no collapsed group carries more than one unit name — so the container was rebuilt on 2026-12-16 (checksum `v2:8ce2f2da`, 0 errors and 0 warnings, the accepted December warning still ignored; rows, splits and the other columns unchanged).

**Assessment (AI, 2026-12-12):** issue 11 b applied with the InFORM snapshot of 2026-12-04 (616,403 wildfire records of 2019-2025) joined by fire identifier: against the 3-month gap alone the known-date filter removes 25,097 / 34,150 / 25,893 fires (2022 / 2023 / 2024), 64% / 71% / 47% of each train side's last nine months, more debris burning (42-49% against 38-43%) and arson (11-14% against 9-10%) and less lightning (9-11% against 17-18%); train sides 922,491 / 960,911 / 1,014,087. On InFORM alone, as the option reads, the sides are 746 / 738 / 51 fires smaller than the issue's counts, which also took the earlier IRWIN (WFIGS) creation date of a few IRWIN-era fires. `dataset check`: 0 errors; the one warning (`time_newest_period_short`) now accepted. Text fixes applied: the reporting-field, unit-code, copies, protocol, land-owner, "Other causes" and drift notes, the seed spread beside the quoted scores, the history start's reason (SPLIT-20, scores supporting only), the interagency shares (5.3%, 86-95%), and prevention planning named as the primary use. The county note now gives the measured reason the keep stands (the gap is training-only, 11-13% of each train side; filling it gains a mean -0.005 log loss, -0.017 to +0.000 over 3 windows and 2 seeds, within the seed spread), as an assessment, not a CC line. Not applied (not decided this round): the `Class-dependent Recording` marker the mediator proposed.
**Assessment (AI, 2026-12-15):** review panel (full, third round): ship after changes; no leak found by three independent attacks, no re-split, no dropped column and no excluded dataset asked for. Disputed: which of the two named uses leads (issue 12); both debaters converged on everything else. For the curator: issues 12-14 (the prediction point, the `Class-dependent Recording` marker, the whitespace and case variants in the two unit codes and `state`). Applied without a decision: the row count (1,094,292, with the 450 fires of 2020-2021 the known-cause filter leaves in no window); the interagency shares of the training sides measured on the shipped splits (2.7% / 6.5% / 11.4%, and 88.6% to 97.3% from the older systems, against 5.3-14% and 86-95%); the noise floor, re-measured over 5 seeds on the whole shipped train sides with the configuration behind the quoted scores (0.031 / 0.101 / 0.016 log loss, standard deviations 0.012 / 0.042 / 0.006, one 2023 seed at 1.5054), which is 3 to 10 times the sub-sampled band the record quoted, so every comparison that leaned on it now carries the band and its configuration and the unreproducible single-seed triples are gone; the practitioner's nine wording corrections (what the undetermined pool holds, why 'Other causes' is near-empty before 2021, the 12 named causes of the standard, the target as a snapshot, `source_system` as the compilation's field, the pool wider than 'never found', the land owner not carrying the 2005 start, every row a closed report); the protocol line extended to the rows a fold withholds (-0.0367 log loss on the 3-split mean) with its own figure restated at 0.0115; the known-cause filter named as a selection on who reports; a clause saying which use the windows, the gap and the filter serve; and nine stale counts. Priority 3 unchanged: gap +, use case 0, source +, shape +, risk - (the labelled population is about half of each test year and the training history spans the 2020-2021 reporting break).

**Assessment (AI, 2026-12-16):** built after the three decisions, and the task probe re-run on the container. The probe flags `one_feature` (TP-4) for the first time: the single feature chosen on each training side is `nwcg_reporting_unit_id` on all three splits, skill +0.187 against +0.183 for untuned LightGBM, +0.171 linear and +0.142 random forest. The flag is the probe's 200,000-row cap, not the task. On the whole training sides (922,491 to 1,014,087 fires) the unit's own class rates, shrunk to the training prior with the shrinkage chosen on the newest tenth of each training side, give log loss 1.5022 / 1.5275 / 1.4796 (2024 / 2023 / 2022 windows), against 1.4051 / 1.4415 / 1.3747 for LightGBM tuned over six configurations on the same inner validation: the model is ahead on 3 of 3 splits by 0.0960 on average (sd 0.0095), where the rule's own margin over the class shares is 0.33. Step 1 of TP-4 is answered, the methods beat the rule, and the gain is 22% of the model's margin over the dummy, so no step-2 weighing arises. The unit is also not what the model rests on: fitted without that column it reads 1.4031 / 1.4493 / 1.3866, a shade better on the 2024 window and 0.0078 and 0.0119 worse on the two older ones, since the county code, the state, the source unit and the coordinates carry the same geography. Kept, no change to the definition. The `solved` flag of the sibling malware sets does not apply here.


## Review

**Outcome:** added as `fpa_fod_wildfire_cause_1m`. The general cause of a US wildfire (11 named causes of the NWCG
standard) from what the first fire report holds: date and hour, point of origin, state, county, land owner and the
reporting agency, unit and system. Built from the 7th edition of the FPA FOD (Short 2026, 1992-2024): the 1,094,292 fires
of 2005-2024 with a named cause that some window uses; test windows 2022, 2023 and 2024, each trained on the earlier fires since 2005 discovered by 30 September of the year before and known to the national record before the window (issues 10 and 11), of which a benchmark fits on at most a million; fallback
log loss. The AI recommends shipping it. The panel's changes are made, all to the text: the population sentence now gives the share left out (25-35% of labelled test fires coded "Other causes"; undetermined fires 15.0% in 2021 to 28.8% in 2023); per-column notes on missingness that differs by cause; the undetermined shares by year and quarter in the censoring note; the missing lightning and weather inputs in the fit reason; the recent-history scores in the split comment; and the record name (7th edition, 1992-2024).
Verdict: ship after changes (made); issues 1-3 stay at option (a) unless you choose otherwise.
Validity: SEL-1 holds. USE-1 holds, fit approximate: labels only from determined fires, no lightning or weather
inputs in the source, a reporting break in 2020-2021. LEAK-10 triggered and fixed (containment, final size, the fire's
name, the large-fire ids and the two other encodings of the cause dropped). LEAK-13 with the LEAK-25 amendment of
2026-11-02 triggered and fixed: "Other causes" left out. LEAK-24 checked, no censoring signature. SPLIT-14 holds;
SPLIT-20: the training history starts in 2005 (issue 1, d) and spans the reporting break.
Value: TP no flags; linear log loss 1.446 against 1.835 for the class shares (21.2% better; 1.884 and 23.2% before the 2005 start), 3 of 3 windows.
Quality: missingness that differs by cause (hour, county, owner) documented per column, no data change.
Weighed: size +, gap +, source +, use case 0, risk − (about half of each test year's fires have a named cause; the reporting break).

**Main points:** The horizon and issues 1-10 are decided: one calendar year per window (horizon, A, 2026-12-02); history
from 2005 (issue 1, d), "Other causes" out (2, a), the reporting fields (3, a) and the map-service download (4, a) kept,
the newest million as the train sample (5, b), 2022-2024 as test windows (6, a), the protocol line kept (7, a), the hour
and county kept with their gaps (8, a; 9, a), issues 1-9 on 2026-12-03; and a 3-month gap (issue 10, b, 2026-12-04). Decided 2026-12-12 (second round): issue 11, b, each fire trains only once
its cause is in the national record (its approval, else its InFORM record's creation), with the short-December warning
accepted. Open after the third round (2026-12-15): issue 12 (which of the two named uses is the prediction point),
issue 13 (the `Class-dependent Recording` marker, listed in the first round as a change needing no decision and never
applied), issue 14 (the whitespace and case variants of one level in the two unit codes and `state`).

**Horizon:**

* **Verdict:** keep one calendar year per window (medium-high confidence; the gap, none when this was written, is 3 months since issue 10, b): a year holds every fire season
  once, and the use case is a model refit once a year after the season; no source gives a refit cadence. Written in the
  port onto main (AI, 2026-12-01), since the curator now signs off the horizon of every temporal dataset[^h-s12].
* **Length:** one calendar year of discovery dates; no source on how often a cause model would be refit.
* **Gap:** 3 months (issue 10, b, 2026-12-04): the cause is certified in the final fire report, approved a median
  67 to 78 days after discovery for the certified reports (55-59% within 3 months). Since issue 11 (b, 2026-12-12) the
  gap follows each fire's own arrival in the national record as well: its approval where certified, else the creation
  of its InFORM record (the state and local reports' yearly uploads, a median 8 to 16 months after discovery), else the
  3 months. Before (2026-12-01): none, as the
  cause is recorded in the fire report, closed after containment, and 10 to 15 training fires per
  window were contained only after the window began; when each cause was determined is not recorded, and the
  undetermined share shows no fall-off at the end of 2024. `dataset check` warns that the newest 30 days hold 49 fires
  a day against a median of 159 over the 30-day spans before (31%); counted on the kept fires (recheck, 2026-12-01),
  December 2024 holds 48.6 a day against a median of 47.8 over the Decembers of 1992-2023 (19.2 to 127.3): the
  season's low, not fires missing at the release end.
* **Time frame:** 1992-2024, the 7th edition; where the training history starts is issue 1, which years are tested is
  issue 6. Each train side keeps every earlier fire since 2005 (953,494 to 1,048,035; issue 1), and a benchmark fits on at most a million.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | One calendar year, no gap (implemented; a 3-month gap since issue 10) | 2024, 2023 and 2022 | 3 windows of 46,707, 44,931 and 49,610 fires, all tested | every season once; one refit a year | no source on a refit cadence |
  | B | One quarter, no gap | the three newest quarters of 2024 | 3 windows of 9,826 (Q4), 14,107 (Q3) and 11,565 (Q2) fires, all tested (counted in the recheck, 2026-12-01) | a model refit each quarter | each window is one season; the fire season's quarter dominates the score |

* **Recommendation:** A: a year is the unit fire seasons and prevention plans run on. With it, accept the check's
  warning `time_newest_period_short` (yes/no): the newest 30 days are December, as low as earlier Decembers (Gap).
  **Decision:** A or B; accept the warning, yes or no?
**Resolved (2026-12-02, Andrej):** the ok mark: as implemented (A), one calendar year per window, no gap. Nothing changed: the definition keeps the horizon (which years are tested stays issue 6), and the check's `time_newest_period_short` warning stays a warning, not accepted in the definition, as implemented.

  [^h-s12]: **SPLIT-12** (Should): the horizon is a human judgment from the source; the curator signs off on the
    horizon and the test windows of every new temporal dataset (Lennart, 2026-11-10).

**Issues for Lennart:**

1. **Start the training history in 1992, or later?**

   * **Problem:**
     - 92-97% of each training side comes from the federal and state reporting systems before 2021, while the test years are 99.9% from one interagency system (InFORM).
     - Recent years alone train a better model (see Experiments).
     - Before 2021 the land owner is missing for 37-64% of each year's fires and about 0% after; the hour 30-60% in the 1990s and 4-16% since 2020.
   * **Effect on the task:** a model that weights recent years gains 0.01-0.08; the date is a feature and the recent years are on the train side, so a participant can do that.
   * **Experiments:** split auditor (300k sampled training fires, untuned LightGBM): full history 1.363 / 1.461 / 1.353, since 2016 1.302 / 1.378 / 1.339, since 2020 1.340 / 1.446 / 1.437; task gamer (regularized LightGBM): the last 10 years only, 1.407 against 1.461 on average, better on 3 of 3 windows. A history from 2020 only leaves the 2022 window 88,503 of its 229,751 fires (38.5%).
   * **Consistency:** two cases cut the history at a break: aeolus (from 2023) and chicago_traffic_crashes (from citywide coverage, which removed an incomplete population, not an old recording system). Three cases kept the history with a note: chile_school_dropout_mineduc, noaa_afsc_bottom_trawl_survey_cpue and chicago's 2023Q4 step. Option a follows the kept cases, because after the break too little history is left. The history is decided on the reason, not the score[^s21].
   * **Panel:** the panel split and the mediator left it to you as a weighing call. The advocate keeps a (the break is noted, the date is a feature, a history from 2020 fails the training floor). The critic asks for d, a later start. The blind reviewer, independently, proposes starting in 2005 or later. The split auditor finds no fault in the split: recent-only training is better by 0.01-0.08, but the train side holds those years. The task gamer calls training on the last 10 years an honest choice (+0.055). No Must fails either way, and the choice rests on the reason, not on the scores.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | From 1992, with the note | train sides are a random million of all earlier fires; `splits_comment` gives the numbers above | the long history the source offers; meets the training floor | 92-97% of training from systems the test years no longer use |
     | b | Cut the release at 2020 | test on 2018-2020, before InFORM | one recording regime | not the system agencies report in today; drops the newest four years |
     | c | From 2020 only | train on the interagency years | the test years' system | the 2022 window trains on 38.5% of its rows, under the floor[^s14] |
     | d | A later start (2005, 2010 or 2015; 2005 implemented) | train sides from that year on | closer to today's recording (owner and hour recorded more often); meets the floor (to be checked per start year) | gives up the oldest decades; the break in 2020-2021 stays inside any such history |

   * **Recommendation:** d with a 2005 start (updated 2026-12-03; on 2026-12-02 it was a). Under the benchmark's million-fire budget, a already trains on the fires since 2004-2005, so d 2005 trains on the same fires in 2023 and 2024 and drops only the 2004 fires from the 2022 window (random forest +0.014 there, the others within 0.001). What it removes is the full history from 1992: a method that takes every row of the container instead of the default sample pays 0.012 (LightGBM) and 0.017 (linear model), in 3 of 3 windows. The reason for the start is the data, not the scores[^s20][^s21]: the 1990s records leave the hour (30-60%) and the land owner unrecorded far more often than today's, and the benchmark never trains on them. The later starts 2010 and 2015 leave the tree models within 0.003 and help the linear model and TabPFN mainly through newer class shares; c and b lose. **Decision:** a, b, c or d (and for d, which start year)?
   **Resolved (2026-12-03, Andrej):** d with a 2005 start, applied: `_clean` keeps the fires discovered from 2005-01-01 on; the 2020-2021 reporting break stays inside the history and stays noted.

   **Notes for the AI:** on d, filter `discovery_date` to the start year in `_clean` (after the cause filters), update `row`, `split`, `version_comment` and `splits_comment` (pool sizes per window, the share of each window's training floor), re-run `dataset check` and the task and leak probes; on b, change the test windows to 2018-2020 and drop 2021-2024.

   **Andrej (2026-12-02, discuss):** Before deciding, we should test the performance of all cases. For example for hotel_booking keeping all available data led to models performing worse.

   **Answer (AI, 2026-12-02):** Training on all fires since 1992 does score worse here too: LightGBM is 0.012 worse in 3 of 3 windows and the linear model 0.017 worse. But the benchmark's million-fire budget already cuts the oldest years. On the budget, a and d with a 2005 start train on the same fires. A later start (2010, 2015) changes the two tree models by at most ±0.003 on average. Training only from 2020 (c) loses 0.03, and a model frozen before the reporting change (b's history) loses 0.06-0.10 on the test years.
      - Setup:
        - The definition's 1,879,544 fires; the shipped test windows 2022, 2023 and 2024 (option b: its own windows 2018-2020, stated separately).
        - Each option trains on its history up to the window. "Budget" is the benchmark's default sampler: the newest year, extended back to a million fires. Because the newest year holds fewer, it takes the newest million fires. Histories under a million fires are used whole.
        - Models:
          - LightGBM, tuned modestly: two configurations (63 or 255 leaves), learning rate 0.1. The configuration and the number of rounds are chosen by early stopping on the newest year of the train side, then the model is refit on all of it.
          - Random forest: 100 trees, minimum leaf 10.
          - Logistic regression: one-hot categories, levels under 20 fires pooled.
          - TabPFN v3.5: on a random 50,000 fires of each history.
        - Metric: log loss, the declared metric. The date enters as day number, day of year and weekday.
        - Paired differences are option minus a; negative is better. "±" is the paired SE over the window's fires; the SE of the mean is over the 3 windows.
      - What each option trains on (fires in the train side; share of the option's own data, for the training floor):

        | Option | History | 2022 | 2023 | 2024 | Train share 2022 / 2023 / 2024 |
        |---|---|---|---|---|---|
        | a, budget | newest million (from 2004-03-08 / 2005-02-02 / 2005-09-12) | 1,000,000 | 1,000,000 | 1,000,000 | 92.5% / 95.1% / 97.5% |
        | a, no budget | all since 1992 | 1,738,296 | 1,787,906 | 1,832,837 | as above |
        | d 2005 | since 2005, budget | 953,494 | 1,000,000 (= a) | 1,000,000 (= a) | 87.1% / 91.6% / 95.7% |
        | d 2010 | since 2010 | 618,731 | 668,341 | 713,272 | 81.4% / 87.9% / 93.9% |
        | d 2015 | since 2015 | 344,897 | 394,507 | 439,438 | 70.9% / 81.2% / 90.4% |
        | c | since 2020 | 88,503 | 138,113 | 183,044 | 38.5% / 60.1% / 79.7% (2022 under the floor) |
        | b's history, scored on 2022-2024 | a model fit once on fires to 2020 (budget), not refit | 1,000,000 | 1,000,000 | 1,000,000 | - |

      - Log loss on the shipped windows:

        | Model | Option | 2022 | 2023 | 2024 | Mean (SE) | Difference to a, budget: 2022 / 2023 / 2024 | Mean difference (SE) | Better in |
        |---|---|---|---|---|---|---|---|---|
        | LightGBM | a, budget | 1.2704 | 1.3396 | 1.2709 | 1.2936 (0.0230) | | | |
        | LightGBM | a, no budget | 1.2815 | 1.3549 | 1.2808 | 1.3057 (0.0246) | +0.011±0.002 / +0.015±0.002 / +0.010±0.001 | +0.012 (0.002) | 0/3 |
        | LightGBM | d 2005 | 1.2695 | 1.3396 | 1.2709 | 1.2933 (0.0231) | −0.001±0.001 / 0 / 0 | −0.000 (0.000) | 1/3 |
        | LightGBM | d 2010 | 1.2736 | 1.3416 | 1.2717 | 1.2956 (0.0230) | +0.003±0.001 / +0.002±0.001 / +0.001±0.001 | +0.002 (0.001) | 0/3 |
        | LightGBM | d 2015 | 1.2789 | 1.3249 | 1.2729 | 1.2922 (0.0164) | +0.009±0.001 / −0.015±0.001 / +0.002±0.001 | −0.001 (0.007) | 1/3 |
        | LightGBM | c | 1.3175 | 1.3650 | 1.2900 | 1.3242 (0.0219) | +0.047±0.002 / +0.025±0.002 / +0.019±0.002 | +0.031 (0.009) | 0/3 |
        | LightGBM | b's history, not refit | 1.2855 | 1.3966 | 1.3815 | 1.3545 (0.0348) | +0.015±0.002 / +0.057±0.002 / +0.111±0.003 | +0.061 (0.028) | 0/3 |
        | Random forest | a, budget | 1.3394 | 1.3872 | 1.2898 | 1.3388 (0.0281) | | | |
        | Random forest | a, no budget | 1.3480 | 1.3824 | 1.2867 | 1.3390 (0.0280) | +0.009±0.003 / −0.005±0.004 / −0.003±0.002 | +0.000 (0.004) | 2/3 |
        | Random forest | d 2005 | 1.3533 | 1.3872 | 1.2898 | 1.3434 (0.0285) | +0.014±0.003 / 0 / 0 | +0.005 (0.005) | 0/3 |
        | Random forest | d 2010 | 1.3449 | 1.3799 | 1.2871 | 1.3373 (0.0271) | +0.006±0.003 / −0.007±0.003 / −0.003±0.003 | −0.002 (0.004) | 2/3 |
        | Random forest | d 2015 | 1.3583 | 1.3739 | 1.2941 | 1.3421 (0.0244) | +0.019±0.004 / −0.013±0.004 / +0.004±0.003 | +0.003 (0.009) | 1/3 |
        | Random forest | c | 1.3997 | 1.4007 | 1.3177 | 1.3727 (0.0275) | +0.060±0.004 / +0.014±0.004 / +0.028±0.003 | +0.034 (0.014) | 0/3 |
        | Random forest | b's history, not refit | 1.3321 | 1.4556 | 1.4323 | 1.4067 (0.0379) | −0.007±0.004 / +0.068±0.005 / +0.142±0.003 | +0.068 (0.043) | 1/3 |
        | Linear | a, budget | 1.3675 | 1.4322 | 1.3680 | 1.3892 (0.0215) | | | |
        | Linear | a, no budget | 1.3758 | 1.4656 | 1.3759 | 1.4058 (0.0299) | +0.008±0.001 / +0.033±0.001 / +0.008±0.001 | +0.017 (0.008) | 0/3 |
        | Linear | d 2005 | 1.3671 | 1.4322 | 1.3680 | 1.3891 (0.0216) | −0.000±0.000 / 0 / 0 | −0.000 (0.000) | 1/3 |
        | Linear | d 2010 | 1.3658 | 1.4262 | 1.3561 | 1.3827 (0.0219) | −0.002±0.001 / −0.006±0.001 / −0.012±0.001 | −0.007 (0.003) | 3/3 |
        | Linear | d 2015 | 1.3666 | 1.4179 | 1.3506 | 1.3783 (0.0203) | −0.001±0.002 / −0.014±0.002 / −0.017±0.001 | −0.011 (0.005) | 3/3 |
        | Linear | c | 1.3878 | 1.4516 | 1.3661 | 1.4018 (0.0256) | +0.020±0.003 / +0.019±0.003 / −0.002±0.002 | +0.013 (0.007) | 1/3 |
        | Linear | b's history, not refit | 1.4217 | 1.5339 | 1.4979 | 1.4845 (0.0331) | +0.054±0.002 / +0.102±0.003 / +0.130±0.002 | +0.095 (0.022) | 0/3 |
        | Class shares of the train side | a, budget | 1.7834 | 1.8378 | 1.8851 | 1.8354 (0.0294) | | | |
        | Class shares of the train side | d 2010 | 1.7624 | 1.8190 | 1.8688 | 1.8167 (0.0307) | −0.021 / −0.019 / −0.016 | −0.019 (0.001) | 3/3 |
        | Class shares of the train side | d 2015 | 1.7550 | 1.8099 | 1.8586 | 1.8078 (0.0299) | −0.028 / −0.028 / −0.027 | −0.028 (0.001) | 3/3 |
        | Class shares of the train side | c | 1.7617 | 1.8046 | 1.8485 | 1.8049 (0.0251) | −0.022 / −0.033 / −0.037 | −0.031 (0.005) | 3/3 |

      - TabPFN v3.5, a random 50,000 fires of each history (the same seed; difference to its a):

        | History sampled | 2022 | 2023 | 2024 | Mean (SE) | Difference 2022 / 2023 / 2024 | Mean difference (SE) | Better in |
        |---|---|---|---|---|---|---|---|
        | a, since 1992 | 1.2968 | 1.3849 | 1.3091 | 1.3302 (0.0275) | | | |
        | d 2005 | 1.3046 | 1.3662 | 1.2994 | 1.3234 (0.0215) | +0.008±0.002 / −0.019±0.002 / −0.010±0.002 | −0.007 (0.008) | 2/3 |
        | d 2010 | 1.2926 | 1.3577 | 1.2875 | 1.3126 (0.0226) | −0.004±0.002 / −0.027±0.002 / −0.022±0.002 | −0.018 (0.007) | 3/3 |
        | d 2015 | 1.2912 | 1.3455 | 1.2751 | 1.3039 (0.0213) | −0.006±0.002 / −0.039±0.002 / −0.034±0.002 | −0.026 (0.011) | 3/3 |
        | c | 1.3257 | 1.3503 | 1.2719 | 1.3160 (0.0231) | +0.029±0.002 / −0.035±0.002 / −0.037±0.002 | −0.014 (0.022) | 2/3 |
        | the default sampler at 50,000: the newest year only (43,652-49,646 fires) | 1.3877 | 1.4066 | 1.3449 | 1.3798 (0.0183) | +0.091±0.003 / +0.022±0.002 / +0.036±0.002 | +0.050 (0.021) | 0/3 |

      - Option b on its own windows 2018-2020 (all fires since 1992 before the window; differences to its budget run):

        | Model | Training | 2018 | 2019 | 2020 | Mean (SE) | Mean difference (SE) | Better in |
        |---|---|---|---|---|---|---|---|
        | LightGBM | since 1992, budget (from 2001-2002) | 1.3149 | 1.2450 | 1.4287 | 1.3296 (0.0535) | | |
        | LightGBM | since 1992, no budget | 1.3097 | 1.2418 | 1.4357 | 1.3291 (0.0568) | −0.001 (0.004) | 2/3 |
        | LightGBM | since 2010 | 1.3181 | 1.2504 | 1.4200 | 1.3295 (0.0493) | −0.000 (0.004) | 1/3 |
        | LightGBM | since 2015 | 1.3399 | 1.2663 | 1.4372 | 1.3478 (0.0495) | +0.018 (0.005) | 0/3 |
        | Random forest | since 1992, budget | 1.2982 | 1.2315 | 1.4661 | 1.3320 (0.0698) | | |
        | Random forest | since 2010 | 1.3094 | 1.2446 | 1.4769 | 1.3436 (0.0692) | +0.012 (0.001) | 0/3 |
        | Linear | since 1992, budget | 1.4289 | 1.3841 | 1.5953 | 1.4694 (0.0642) | | |
        | Linear | since 2010 | 1.4229 | 1.3655 | 1.5551 | 1.4479 (0.0561) | −0.022 (0.010) | 3/3 |
        | TabPFN (50,000 from 1992) | | 1.3360 | 1.2767 | 1.4715 | 1.3614 (0.0577) | | |

      - Reading:
        - Andrej's concern holds without the budget. All 1.7-1.8 million fires since 1992 train a worse LightGBM (+0.012, 3/3) and a worse linear model (+0.017, 3/3); the random forest is unchanged. The benchmark never fits on that, because its budget keeps the newest million (since 2004-2005). A method that ignores the default sampler and takes every row of the container would pay the 0.012-0.017.
        - On the budget, a later start than 2004-2005 does not help the best models. LightGBM changes by +0.002 (d 2010) and −0.001 ± 0.007 (d 2015, mixed across windows), and the random forest by −0.002 and +0.003.
        - The later starts help the models that use fewer rows or a simpler fit: the linear model by 0.007-0.011 (3/3), and TabPFN on an even sample of the history by 0.018-0.026 (3/3). Most of that gain is the newer class shares: the class shares alone gain 0.019-0.028.
        - The same pattern holds before the reporting change. On b's windows 2018-2020, a 2010 start leaves LightGBM unchanged, costs the random forest 0.012 and helps the linear model 0.022. So the gain from recent years is drift in the class shares, not only the 2021 system change.
        - c is worse for every tree model (+0.031 LightGBM, +0.034 random forest) and for the linear model in 2 of 3 windows. Its 2022 window trains on 38.5% of its data, under the training floor.
        - b drops the test years' reporting system: a model fit on fires to 2020 and not refit loses 0.06-0.10 on 2022-2024, for every model family. b's own windows (log loss 1.33 LightGBM) test systems no agency reports in now.
        - The default sampler at TabPFN's size, the newest year only, is the worst of the TabPFN draws (+0.050, 0/3). This bears on how a method subsamples, not on the history the container holds.

   [^s20]: **SPLIT-20** (Should): decide what the train side holds from the use case: the history a model refit at each window would train on; check the history for breaks (a change of the data collection) and say why.
   [^s14]: **SPLIT-14** (Must): a temporal task has at least 3 windows, and no window's train side holds less than 50% of the data.
   [^s21]: **SPLIT-21** (Must): decide neither the training history nor the windows from a comparison over a few test windows (aeolus, Lennart, 2026-10-12).

2. **Leave out the fires coded "Other causes"?**

   * **Problem:**
     - "Other causes", the standard's residual, holds under 1% of each year's fires until 2020 and 18-28% from 2021, mostly in a few states (Colorado, Michigan, Indiana, Kansas).
     - Kept as a class, it would be 34.6%, 27.6% and 25.3% of the labelled fires of 2022-2024, against 0.6% of the training years before 2021.
   * **Effect on the task:** kept, a model would score on a state's reporting habit; left out, the test years lose a quarter to a third of their labelled fires, which the population sentence of `task_summary` now says.
   * **Experiments:** builder: the state and date alone rank "Other causes" with ROC AUC 0.77-0.80, against 0.78-0.82 on every input; claim auditor: the share is 34.6/27.6/25.3% of the labelled fires of 2022-2024.
   * **Consistency:** follows noaa_storm_events_damage, where a recording convention that follows a reporting unit may be kept only when the task keeps a signal beyond unit, period and place; that condition fails here[^l25].
   * **Panel:** every agent agrees on leaving it out; only the rule cited was disputed (now cited as below)[^l13].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Leave it out in every year (implemented) | 11 named causes | no class that is a state's reporting habit | the score covers fewer of the recent fires |
     | b | Keep it as a 12th class | 12 classes | every labelled fire stays | 15-22% of the log loss would come from reading the state and year |

   * **Recommendation:** a. **Decision:** a or b?
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), leave out the fires coded "Other causes" in every year (11 named causes). Nothing changed.

   **Notes for the AI:** on b, remove `OTHER` from the filter in `_clean`, update `row`, `changes`, the curation note and the decision titles, re-run `dataset check` and the leak and task probes.

   [^l13]: **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes.
   [^l25]: **LEAK-25** (Must, amended 2026-11-02, Andrej, on noaa_storm_events_damage): a mix whose recording follows a reporting unit shipped as a feature may be kept, case by case, when the task keeps a measured signal beyond the reporting unit, the period and the place.

3. **Keep the reporting fields (system type, system, agency, units)?**

   * **Problem:**
     - The fields are on the report when it is filed, but older systems code different sets of causes (Georgia, Mississippi and South Carolina never code power lines, fireworks or firearms).
     - The test years are one system, and an untuned LightGBM scores better without the fields in 3 of 3 years (log loss lower by 0.029-0.125).
   * **Effect on the task:** if the fields were a proxy of a system's labelling habit, models would be ranked on conventions absent from the test years; the linear fit says they are not.
   * **Experiments:** the mediator's logistic regression (one-hot categories, 200k training fires), window 2022 only: all fields 1.4151, without the two system fields 1.4491, without all five 1.4501; dropping them costs the linear model 0.034, so the untuned LightGBM's gain is its instability (the task gamer saw 1.6-6.4 from such a model).

     The same model on all three windows (2026-12-01; one-hot categories with levels under 20 fires pooled, the hour and coordinates scaled, a random sample of each train side, seed 0; log loss, cost = loss without the fields minus loss with all, paired SE over the test fires):

     | Training fires | Variant | 2024 | 2023 | 2022 |
     |---|---|---|---|---|
     | 200k | all fields | 1.4184 | 1.5072 | 1.4111 |
     | 200k | without the two system fields | 1.4442 | 1.5341 | 1.4386 |
     | 200k | without all five | 1.4639 | 1.5028 | 1.4353 |
     | 200k | cost of dropping the two system fields | +0.026 (SE 0.001) | +0.027 (SE 0.002) | +0.028 (SE 0.001) |
     | 200k | cost of dropping all five | +0.046 (SE 0.002) | −0.004 (SE 0.002) | +0.024 (SE 0.002) |
     | 1M | cost of dropping the two system fields | +0.024 | +0.027 | +0.034 |
     | 1M | cost of dropping all five | +0.047 | −0.001 | +0.028 |

     The 2022 run reproduces the mediator's within 0.004. Dropping the two system fields costs the linear model 0.024-0.034 in every window; dropping all five costs 0.024-0.047 in 2024 and 2022 and nothing in 2023 (−0.004 to −0.001). With the one-hot capped at 64 levels per column, as in the task probe, the costs are smaller (system fields +0.010 to +0.027, all five +0.001 to +0.041) and none is negative.
   * **Consistency:** noaa_storm_events_damage kept the reporting office as an input. Columns were dropped only when they marked a single class (hepatitis_c_prediction, gallstone_disease), which these fields do not. Not deciding from the untuned LightGBM gain follows the rule on few-window comparisons[^s21b].
   * **Panel:** the critic asked for the linear run before deciding; the advocate, the column auditor and the domain practitioner keep the fields (who reports is known at discovery); the mediator recommends a on the strength of the 2022 run above.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep all five (implemented) | the report's filer as inputs | known at discovery[^u6]; the linear model needs them | carry the older systems' habits in training |
     | b | Drop the two system fields | `source_system_type`, `source_system` out | they are one value in every test year | the linear model loses 0.024-0.034 in each of the three windows |
     | c | Drop all five | agency and units out too | no filer's habit at all | the linear model loses 0.024-0.047 in 2024 and 2022, nothing in 2023; the unit is the strongest single input |

   * **Recommendation:** a: the fields are known when the report is filed[^u6], and the linear fit points the same way in all three windows (unchanged by the 2023 and 2024 runs; only dropping all five is neutral in 2023). **Decision:** a, b or c?
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), keep all five reporting fields (system type, system, agency, NWCG unit, source unit) as inputs. Nothing changed.
   **Andrej (2026-12-03, ok):** We don't drop columns just because there is a distribution shift that may hurt some models, except if we can verify it hurts all models or there is a leak.
   **Resolved (2026-12-03, Andrej):** the ok mark again, with the note: a column with a shift stays unless the shift is shown to hurt every model or there is a leak. The five fields stay; nothing changed.

   **Notes for the AI:** on b or c, add the columns to a drop list in `_clean` and to `_feature_types`, update `known` and the curation note, re-run `dataset check` and the task probes. The mediator's script is `lin.py` in the run's scratch.

   [^u6]: **USE-6** (Must): anything known at the prediction point is a legitimate input.
   [^s21b]: **SPLIT-21** (Must): decide neither the training history nor the windows from a comparison over a few test windows.

4. **Keep reading the data from the Forest Service's map service?**

   * **Problem:**
     - The Research Data Archive behind the DOI answered HTTP 403 to this machine on 2026-11-08 and 2026-11-09.
     - The definition pages the same table from the USFS map service that serves the current edition and asserts its 2,661,383 records.
   * **Effect on the task:** none now; once the service moves to an 8th edition, the count check fails and the download must change.
   * **Consistency:** asserting the record count and noting when to revisit follows earlier practice; no contrary precedent[^p9].
   * **Panel:** no dispute.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the map service (implemented) | 1,331 pages by OBJECTID, record count asserted | works today; the publisher's own service | serves only the current edition; no file checksum from the archive |
     | b | Switch to the archive's sqlite file | once it answers, compare and read that | the DOI's own file | not reachable now |

   * **Recommendation:** a; revisit when the archive answers or the service moves to an 8th edition. **Decision:** a or b?
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), keep reading the 7th edition from the Forest Service's map service with the record count asserted. Nothing changed.

   [^p9]: **PROV-9** (Must): the year is the year of the first publication; a source that grows over time takes the year of the snapshot we pin.

5. **Accept the benchmark's default train sample, the newest million fires, in place of a random million of all years?**

   * **Problem:**
     - Until the port the definition drew each train side as a random million of all earlier fires since 1992, so that it covered every year; issue 1's option a describes that sample.
     - A `_1m` version may no longer sample its own train sides: the container keeps every earlier fire, and a benchmark draws a million by the default rule, the newest year extended back until it holds a million fires[^p5-budget].
     - Counted on the kept fires (recheck, 2026-12-01; the regenerated README states the rule, not the years): the newest million reach into 2005 for the 2024 window (2006-2023 whole, 27% of 2005), into 2005 for 2023 (2006-2022 whole, 95% of 2005) and into 2004 for 2022 (2005-2021 whole, 86% of 2004). With the 2005 start (issue 1, 2026-12-03) the 2022 train side (953,494 fires) is under a million and used whole, and the default leaves out only the 3,104 (2023) and 48,035 (2024) oldest fires of 2005.
   * **Port:** opened by the port onto main (AI, 2026-12-01); the split itself (the windows and the frame of named-cause fires) is unchanged.
   * **Effect on the task:** a benchmark that uses the default trains on the fires since 2004-2005, much as issue 1's option d would with a start in 2005; recent history scored better in the split auditor's runs (since 2016: 1.302 / 1.378 / 1.339 against 1.363 / 1.461 / 1.353 on the full history, log loss, 2024 / 2023 / 2022). The container holds every year since 2005 (issue 1), so a method may sample its own way.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | The benchmark's default | the container keeps all fires since 1992; the default fits on the newest million | the collection's one rule for every `_1m` version; the full history stays available | no longer the random sample of all years that issue 1's option a weighed |
     | b | Cut the history in the definition (implemented with issue 1's d 2005) | settle issue 1 on its option d (a start year) so that both the container and the sample start there | one stated history | gives up the oldest decades in the container too |

   * **Recommendation:** a; decide issue 1 on its own reason, knowing that the default sample already leans to recent years. **Decision:** a or b?
   **Andrej (2026-12-03, change):** Option b: Cut the history in the definition (implemented with issue 1's d 2005).
   **Resolved (2026-12-03, Andrej):** change, option b (cut the history in the definition): already implemented with issue 1's option d, the start on 2005-01-01. Nothing changed now; checked on the kept fires: the container and every train side start in 2005 (953,494 / 1,003,104 / 1,048,035 fires for 2022 / 2023 / 2024), and the benchmark's default sample of the newest million uses the 2022 side whole and leaves out only the 3,104 and 48,035 oldest fires of 2005 in 2023 and 2024, as the Problem above states.

   **Notes for the AI:** on b, apply issue 1's option d (its notes for the AI); count on the data where the newest
   million of each train side starts and update the counts above.

   [^p5-budget]: knowledge-data-foundry definitions.md, "Larger than the row budget: the `_1m` version": the test side is capped in the container, the train side keeps every row, and a benchmark sub-samples it (Lennart, 2026-11-10); the refusal of a custom split on a `_1m` version stays (Lennart, 2026-11-30).

6. **Keep the three newest years as test windows, or spread them over the history?**

   * **Problem:**
     - The rule on choosing test windows, amended after this dataset was added, prefers windows in other years over the windows just before the newest, and asks for a reason when the windows walk back from the newest[^p6-s15].
     - The windows are 2024, 2023 and 2022, and the splits comment gives no reason for that choice beyond a year holding every season.
     - Every train side holds 92% or more of the fires, so older test years would still keep half the fires in training (2014: 1,342,759 earlier fires, 71.4%; 2019: 85.6%; counted in the recheck, 2026-12-01).
   * **Port:** opened by the port onto main (AI, 2026-12-01).
   * **Background:** the test years 2022-2024 are 99.9% interagency records (InFORM), the system agencies report in today; years before 2021 come from the federal and state systems, with other cause conventions and "Other causes" under 1%.
   * **Effect on the task:** older windows would test the model on reporting systems and conventions the deployment no longer meets; the newest three test it only on InFORM years.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | 2024, 2023, 2022 (implemented) | the newest three years; the reason goes into the splits comment: only these years are reported in the system a deployed model meets | tests the deployment's system | three years of one system, little spread in conditions |
     | b | 2024, 2019, 2014 | the newest year and two older ones | other years and fire seasons, as the rule prefers | two windows test reporting systems no agency uses now |

   * **Recommendation:** a, with the reason written into the splits comment. **Decision:** a or b?
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), the test windows stay 2024, 2023 and 2022. dataset.py: the reason the option names (only these years are reported in the interagency system a deployed model meets) is now written into `splits_comment`, which it had not been.

   **Notes for the AI:** on a, add the sentence to `splits_comment`; on b, `TemporalSplits(window=1, unit="years",
   cutoffs=(2024, 2019, 2014))` and run `dataset windows` for the target and drift of each candidate year.

   [^p6-s15]: **SPLIT-15** (Must for the newest window, Should for the others; amended 2026-11-10, Lennart and Andrej): prefer windows in other years, then other seasons, over the windows just before the newest; walking back from the newest needs its reason too.

7. **Keep the protocol line that counts over all rows help a little, with the data unchanged?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the protocol rule, amended since the panel, makes the benchmark's protocol (each fold's train side and each test row's own features) the guard against reading rows outside a fold, and every protocol line a definition keeps gets its own decision.
   * **Problem:**
     - The task gamer found that counts over all rows, test rows included, help a little: fires at the same point +0.016 to +0.021 log loss, fires of the same unit on the same day +0.002 to +0.013, against a noise of 0.006-0.011.
     - The definition keeps the data as it is and states the protocol in a curation note: a participant uses past-only counts, and same-day counts only of the fires reported so far[^p7-l9].
   * **Background:** each test window is a whole calendar year shipped with its labels next to the training years, so a step that reads the whole frame sees the test year's fires; past-only counts and the fires reported so far on the day are known at discovery.
   * **Effect on the task:** none for a method that follows the protocol; one that counts over the test year gains at most 0.021, about 5% of the linear model's margin over the class shares (0.437, today's task probe).
   * **Consistency:** other datasets with a channel outside the fold keep the data and state the protocol in the notes (bank_marketing, fremtpl2).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the note as the protocol line (implemented) | data unchanged; the curation note names the gain and what a participant may count | the benchmark's protocol already reads only the train side; the gain is near noise | relies on the protocol, not the data |
     | b | Also ship past-only counts as features | add the number of earlier fires at the same point and of the unit that day before this one | the legitimate part of the signal reaches every model | an engineered feature the source does not hold; more preprocessing than the task needs |

   * **Recommendation:** a: the gain is near noise and the protocol covers it. **Decision:** a or b?
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), the data stay unchanged and the curation note stays the protocol line (past-only counts, same-day counts only of the fires reported so far). Nothing changed.

   **Notes for the AI:** on b, compute the counts in `_clean` from the discovery date and point only over earlier rows (same-day rows by an order the report gives, else left out), add them to `known`, re-run `dataset check` and the leak and task probes.

   [^p7-l9]: **LEAK-9** (Should; amended 2026-11-05 and 2026-11-29, Lennart): an evaluation-level leak is fixed by a protocol line the benchmark checks, not in the data; the protocol covers every row outside a fold, and a definition says where such a channel exists in its notes.

8. **Keep the discovery hour, whose missingness differs by cause?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: a kept potential leak in the definition (class-dependent missingness, measured and kept), which the house rule turns into its own decision; the panel documented it as a change that needed no decision.
   * **Problem:**
     - In the test years the hour is missing for 2.8% of the natural fires and 21.5% of the smoking fires (0% for firearms); the missingness alone tells human from natural fires with ROC AUC 0.545, 0.592 within a state[^p8-l13].
     - The definition keeps the hour with its gaps: with the hour replaced by a missing-value flag, untuned LightGBM scores no better than without the column (log loss 1.456 against 1.438 in 2024, 1.512 against 1.502 in 2023, 1.478 against 1.428 in 2022; one seed).
   * **Background:** the hour is missing by reporting system and state (federal 0.3%, nonfederal 43%, interagency 22%, Texas 63%) and falls with the system change (30-60% in the 1990s, 4-16% since 2020); a report without an hour is known as such at discovery.
   * **Effect on the task:** small as measured; today's leak probe gives the missing indicator alone a macro ROC AUC of 0.513.
   * **Experiments:**

     | Test | 2024 | 2023 | 2022 |
     |---|---|---|---|
     | untuned LightGBM, hour as a missing flag only | 1.456 | 1.512 | 1.478 |
     | untuned LightGBM, without the hour | 1.438 | 1.502 | 1.428 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the hour as published (implemented) | the hour with its gaps; the curation note gives the shares by cause | known at discovery; the gaps follow the reporting system and measure as no shortcut | a weak class signal in the gaps beyond the state (AUC 0.592) |
     | b | Drop the hour | `discovery_hour` out | no missingness channel at all | loses the hour of the day, known at discovery for most fires |
     | c | Fill the missing hours with a model's estimate (added 2026-12-03) | `discovery_hour` gap-free: each missing hour replaced by a LightGBM estimate from the other inputs known at discovery, no flag | no gaps in train or test | an engineered value close to a constant (R² 0.18 within the InFORM years); it changes LightGBM by −0.001 to −0.004 only |

   * **Recommendation:** a (updated 2026-12-03, unchanged choice, see the answer below): the hour cannot be inferred from what is known at discovery (an estimate is barely better than a constant), and the gaps are reports filed without any times, more often for small fires and by reporting system, not a value filled in after the cause; a model given only the gap scores worse than one given the hour, and filling the gaps (c) changes LightGBM by −0.001 to −0.004. **Decision:** a, b or c?

   **Notes for the AI:** on b, add `discovery_time` to the drop list in `_clean` and remove the conversion, update `known`, the curation note and the README, re-run `dataset check` and the leak and task probes. On c, fit the estimate in `_clean` on the fires with an hour (inputs known at discovery, never the cause), fill only the gaps, say so in the curation note, re-run the check and probes.

   **Andrej (2026-12-03, discuss):** Is it possible to somehow infer this?

   **Answer (AI, 2026-12-03):** No: nothing known at discovery predicts the hour much better than a constant (circular error 3.26 h against 3.60 h for the median hour in 2024), and the record holds no second copy of it, since a report without the discovery time lacks the containment time too (100% in the test years). The gaps are reports filed without times, more often for small fires and by reporting system; they are not filled in after the cause is known, and a model does not gain from them.
      - Setup: the definition's fires (2005-2024, named causes) and, for comparison, the undetermined fires of the same years; LightGBM as in issue 1's runs (two configurations, rounds by early stopping on the newest training year), the benchmark's newest million per train side, 3 seeds on the test windows 2022-2024 and 1 seed on 2019-2021 (years with older systems in the test side); log loss.
      - Can the hour be inferred? A LightGBM regression of the hour on every input known at discovery (agency, units, system, owner, state, county, point, day of year, weekday), never the cause:

        | Imputer fit on | Scored on (fires with an hour) | Circular error, model | Circular error, median hour | Within 2 h, model / median | R² |
        |---|---|---|---|---|---|
        | 2021-2023 (InFORM years) | 2024 | 3.26 h | 3.60 h | 40.9% / 39.3% | 0.176 |
        | 2005-2019 | 2020 | 3.16 h | 3.23 h | 43.2% / 42.6% | 0.010 |

        The only other time in the record, the containment time, is known only later and is missing as well on 98.8% (2005-2021) and 100% (2022-2024) of the reports without a discovery time. No external source holds discovery times for these reports.
      - Is the missingness a leak or a natural pattern? Measured on the kept fires:

        | Test | 2005-2021 | 2022-2024 |
        |---|---|---|
        | hour missing, named-cause fires | 23.1% | 10.4% (14,700 of 141,248) |
        | hour missing, undetermined fires | 32.8% | 6.6% |
        | undetermined minus named, within reporting unit and year | +0.6 points | −10.9 points |
        | containment time missing, when the hour is missing / present | 98.8% / 13.5% | 100% / 18.0% |
        | hour missing by size class A / B / C / D / E / F / G | 15 / 28 / 28 / 25 / 20 / 12 / 6% | 10 / 11 / 10 / 8 / 6 / 2 / 1% |
        | logistic regression, 5-fold log loss gain from adding the gap flag to the state | | 0.0052 (SE 0.0003) |
        | the same, added to the reporting unit | | 0.0009 (SE 0.0001) |
        | the same, added to unit, state, year and month | | 0.0008 (SE 0.0001) |

        If the hour were filled in once the cause is determined, the undetermined fires would lack it more often than the named ones in the same unit and year; in the test years they lack it less often (−10.9 points), and before 2022 about as often (+0.6). The gap goes with an empty time block (no containment time either) and with small fires, for every cause (debris burning 23% in class A against 4% in class G, 2005-2021); natural fires, mostly seen from lookouts and aircraft, have the hour most often. Within a reporting unit the gap adds 0.0008-0.0009 to a linear model's log loss.
      - Does a model gain from the gaps? LightGBM, difference to the hour as published (negative is better):

        | Variant | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
        |---|---|---|---|---|---|---|
        | hour as published (log loss) | 1.2455 | 1.4356 | 1.2953 | 1.2716 | 1.3549 | 1.2748 |
        | gaps filled with the estimate, no flag (c) | +0.004 | −0.007 | −0.003 | −0.002 | −0.004 | −0.001 |
        | only the gap flag, no hour | | | | +0.004 | +0.004 | +0.006 |
        | hour dropped (b) | +0.014 | +0.017 | −0.011 | +0.009 | −0.009 | +0.009 |

        2022-2024 are means over 3 seeds; the seed-to-seed spread of the published variant is 0.001-0.011 (largest in 2023). Removing the gaps (c) leaves the score within the seed spread or slightly better, so the trees do not draw on the gaps; the flag alone does worse than the hour.
      - Reading: the hour cannot be recovered, and its gaps are a property of how the report was filed (no times at all, small fires, the reporting system), known when the report is. The earlier answer's untuned single-seed test pointed the same way; the tests above add the mechanism (undetermined fires, empty time block) and the tuned, seeded model.

   **Andrej (2026-12-03, ok):**
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), `discovery_hour` ships with its gaps; they are reports filed without any times, not set by the cause, and an estimate barely beats a constant. Nothing changed.

   [^p8-l13]: **LEAK-13** (Must): class-specific recording conventions are harmonised, and a column filled in for one class only is dropped; first measure how much the fix removes.

9. **Keep the county code, whose missingness in federal records differs by cause?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: a kept potential leak in the definition ("Kept as published, no missing-value flag"), which the house rule turns into its own decision; the column auditor left it as a question.
   * **Problem:**
     - In federal records the county code is missing for 13% (firearms) to 90% (misuse by a minor) of the fires, 79% for arson and debris burning against 48-52% for natural, power-line and recreation fires.
     - If federal systems fill the county during the investigation, its presence follows the cause and was not known at discovery[^p9-l10].
   * **Background:** in the test years the code is missing for 0-7% of the fires and for no cause more than another (corrected 2026-12-03: 0 of the 141,248 kept test fires lack it); it is missing for 60% of the federal records overall, most likely by agency and region.
   * **Effect on the task:** only training years carry the pattern; today's leak probe gives the missing indicator alone a macro ROC AUC of 0.500, and the test years cannot reward it.
   * **Experiments:** the column auditor's check (2026-12-01), on the 465,864 federal records with a named cause (all 1992-2020, so training years only): the code's missingness follows the reporting agency, not the cause within it. It is missing for every record of BIA (114,464), NPS (18,816) and the tribes (4,290), and for 86% of FWS, 48% of FS and 26% of BLM records. BIA files about half of the federal arson and debris-burning fires and 79% of the misuse-by-a-minor fires, against 9% of the natural fires, which makes the pooled spread by cause.

     | Test (federal records) | Result |
     |---|---|
     | missing flag alone, macro one-vs-rest ROC AUC, pooled | 0.509 |
     | the same within each agency with both values (BLM, FS, FWS), weighted by size | 0.494 |
     | the same within each NWCG unit (397 units with both values), weighted by size | 0.499 |
     | logistic regression, 5-fold log loss gain from adding the flag to the agency | 0.0027 (SE 0.0001) |
     | the same, added to agency and unit | 0.0030 (SE 0.0001) |
     | the same, added to agency, unit, state and year | 0.0006 (SE 0.0001) |

   * **Unknown:** when federal systems fill the county (at the report or later) was not looked up.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the county as published (implemented) | `fips_code` with its gaps; the note gives the shares by cause | test years show no pattern; state and point carry the place anyway | training rows carry a pattern that may be set after discovery |
     | b | Drop the county | `fips_code` out | no such channel in training | loses a strong place input (macro AUC 0.68 alone), only partly carried by state and point |
     | c | Fill the missing codes from the point of origin (added 2026-12-03) | an overlay of the point on the Census county boundaries (or, without that file, the county of the nearest coded fire in the same state) fills the 2005-2021 gaps; codes the report gives stay | training rows as complete as the test years, no agency-wide gap | an engineered value (the nearest coded fire is right for 95.6%, 91.1% for federal records; the overlay needs a boundary file and a point-in-polygon step); the county the report names and the overlay can differ near borders |

   * **Recommendation:** c (updated 2026-12-03; it was a), with the Census overlay: the county can be inferred from the point, the gaps come from whole agencies whose systems have no county field, and filling them makes the training rows look like the test years, where no kept fire lacks the code; LightGBM scores better with the filled county in 6 of 6 windows (−0.003 to −0.016 on 2022-2024). If an engineered fill is not wanted, a: the gap carries no cause signal within an agency or unit. **Decision:** a, b or c (and for c, overlay or nearest coded fire)?

   **Notes for the AI:** on b, add `fips_code` to the drop list in `_clean` and to `_feature_types`, update `known` and the curation note, re-run `dataset check` and the leak and task probes. On c, download the Census cartographic county boundaries (a year matching the codes, e.g. 2020) in `download_description`, fill only the missing codes in `_clean` by point-in-polygon (no geometry library is in the environment: a ray-casting test over the state's counties is enough), count the filled codes and the agreement with the reported codes, correct the curation note (no kept test fire lacks the code), re-run the check and the leak and task probes.

   **Andrej (2026-12-03, discuss):** Could we infer this somehow? Is the missingness a leak or a natural pattern?

   **Answer (AI, 2026-12-03):** Yes, the county can be inferred from the point of origin, and its missingness is a natural pattern: whole agencies (BIA, NPS, the tribes, FWS until 2011) file reports without a county, every year, so the gap marks the agency, not the cause; within an agency or unit it tells nothing about the cause, and no kept fire of the test years lacks the code (0 of 141,248; the earlier "0-7%" was wrong). The gap still costs models something: it exists only in training, and filling it improves LightGBM in every window.
      - What the field is: the 7th edition's metadata defines FIPS_CODE as the county "based on the nominal designation in the fire report (not from a spatial overlay)"; COUNTY and FIPS_NAME are empty wherever the code is (179,825 fires since 2005), so the record holds no second copy.
      - Where the gaps are (2005 on, all causes):

        | Agency (federal) | Missing | By year |
        |---|---|---|
        | BIA, NPS, tribes | 100% | every year 2005-2020 |
        | FWS | 73% | 100% to 2011, 93% 2012, 53% 2013, 0-36% after |
        | FS | 9% | 25% in 2005, 100% in 2011, 0-4% otherwise |
        | BLM | 6% | 1-16% |
        | nonfederal / interagency systems, 2005-2021 | 5% / 17% | |
        | every system, 2022-2024 (kept fires) | 0% | |

        The gaps switch on and off by agency and year (a system with or without a county field), not by fire. If the county were added during the investigation, undetermined fires would lack it more often than named ones in the same unit and year: they do not (−0.03 points 2005-2021, +0.02 points 2022-2024).
      - Does the gap carry the cause beyond the reporter? (named-cause fires; macro one-vs-rest ROC AUC of the flag; logistic regression, 5-fold log loss gain from adding the flag)

        | Fires | Missing | Flag AUC pooled | Within unit | Within unit and year | Gain added to the agency | Gain added to unit, state and year |
        |---|---|---|---|---|---|---|
        | federal, 2005-2021 | 39.6% | 0.535 | 0.500 | 0.506 | 0.0004 (SE 0.0001) | −0.0000 (SE 0.0001) |
        | nonfederal and interagency, 2005-2021 | 4.6% | 0.498 | 0.499 | 0.499 | 0.0010 (SE 0.0001) | 0.0004 (SE 0.0001) |
        | 2022-2024 | 0.0% | 0.500 | | | 0.0000 | −0.0001 |

        The pooled federal spread by cause (arson 72%, debris 69%, natural 22% missing) is the agency mix: BIA files most federal arson, debris and minor fires and has no county field.
      - Can the county be inferred? The county of the nearest coded fire in the same state (great-circle distance), scored on a held-out 10% of the coded fires:

        | Held-out coded fires | Right county |
        |---|---|
        | all (151,039) | 95.6% |
        | federal (15,796) | 91.1% |
        | 2022-2024 (27,164) | 96.8% |
        | lowest states: NH, IA, AR, NJ, TN | 81-88% |

        An overlay on the Census county boundaries would place every point exactly; it was not run (it needs the boundary file). The point is known at discovery, so either fill uses nothing from after it.
      - Does filling change models? LightGBM, difference to the county as published (negative is better; 2022-2024 means over 3 seeds):

        | Variant | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
        |---|---|---|---|---|---|---|
        | county as published (log loss) | 1.2455 | 1.4356 | 1.2953 | 1.2716 | 1.3549 | 1.2748 |
        | gaps filled from the nearest coded fire (c) | −0.003 | −0.005 | −0.009 | −0.003 | −0.016 | −0.006 |
        | county dropped (b) | +0.011 | +0.026 | +0.027 | +0.033 | +0.029 | +0.012 |

        Filling is better in 6 of 6 windows and in each of the 9 seeded runs on 2022-2024 (−0.000 to −0.026). The gain comes from training rows whose county the model could not use: in the test years every fire has its county, so the trees spend splits on a gap the test side never shows.
      - Reading: the earlier recommendation (a, "no score can rest on it") was right that the gap is no leak, but it missed that the gap is a training-only recording difference, and its "0-7% in the test years" was wrong (0%). The gap follows the agency, a feature already; within it the flag carries no cause. Filling it from the point is a minimal fix of a recording difference between the systems, which is why c is recommended; a stays defensible.

   **Andrej (2026-12-03, ok):** With a temporal split this can't matter.
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), `fips_code` ships as published, with its gaps. The gaps fall in training only (no kept test fire lacks the county, 0 of 141,248), so under the temporal split the test windows hold no missingness to read; the fill of option c is not made. Nothing changed.

   [^p9-l10]: **LEAK-10** (Must): every feature has to have existed at the prediction time of its row.

10. **How does a refit at each window's start see only causes already known: train on the fires whose final report was approved before the window (e), or a fixed gap (3, 6 or 12 months)?**

   * **Raised (AI, 2026-12-04):** the rule on late labels, amended since the split was signed off (2026-12-03, "no gap"), asks every dataset's review to raise its gap: a model refit at a window's start learns only from fires whose cause is known by then, and training only on the rows whose outcome is known by the window's start meets the rule without a further gap[^p10-s10]. Rewritten the same day after the curator asked to check option e first.
   * **Problem:**
     - The use case's decision (an investigator choosing where to look when a fire is discovered) learns from closed reports, and the cause is certified in the final fire report, approved weeks to years after discovery: of the 35,325 kept fires of 2021-2023 whose report InFORM records as approved, the approval came a median 75 days after discovery, 55.8% within 3 months, 80.7% within 6 and 96.2% within 12. The earlier figures (median 71 days, 57% within 3 months, 80% within 6, 98.8% within 12) came from the IRWIN copy of the approval date, which stops in early 2022 and so cut off the late approvals: the delays it gave were too short, not lower bounds.
     - Option e is not feasible as asked: the approval date exists only where the final report goes through a certification step, so a missing date means "no approval step", not "not yet approved". Of the fires of the 12 months before each window, 23-28% carry an approval date (96.5-100% of the reports InFORM marks "Certified", at most 0.2% of those marked "Complete" or "Incomplete"); federal units carry it (USFS 97-100%, BLM 89-99%, NPS 92-99%, BIA 85-89%), state and local fires almost never (the 66-74% of the window's fires with no protecting agency in InFORM or not in it: 0.3-0.7%). Training only on approved fires would drop most state fires of the last year as never known, and the causes follow the agency: natural fires would be 35-44% of the last year's training fires instead of 14-16%, debris burning 17-25% instead of 40-44%, arson 2-5% instead of 10-11%.
     - The retrospective use (attributing a cause to fires never solved) has no delay, since the closed history is all there, but the forward split tests the decision at discovery, so the gap applies.
     - The delay depends little on the cause: median days from discovery to approval run from 53 (misuse of fire by a minor) to 99 (debris burning), 72 for natural fires, 77 for arson; the 90th percentile from 197 days (natural) to 393 (fireworks).
     - Every candidate keeps SPLIT-14's 50% floor (the smallest train share is 83.1%: 2022 with 12 months), so no later or fewer windows and no exception for the floor are needed[^p10-s14].
   * **Background:** how the cause reaches the record.
     - The NWCG fire cause standard (PMS 910) files a fire whose investigation is open under the general cause "Undetermined", specific cause "Under investigation"; the definition leaves the undetermined fires out, so a fire still under investigation at a refit is not in its training data, and enters later with its cause.
     - Federal reporting rules set the report after the fire is out: the National Park Service certifies each wildland fire report in InFORM "no later than ten (10) days after the incident has been declared out" (RM-18, chapter 11, 2023); fires are declared out a median of 3 to 4 days and at the 90th percentile 19 to 31 days after discovery (WFIGS, discovery years 2020-2025). The approvals InFORM records come later than that rule.
     - Investigations of large or contested fires run months: 7 months (Washington DNR's Babb Road fire), over 10 months (Creek Fire, closed as undetermined), 18 months (Marshall Fire, Eaton Fire), by press reports of the agencies' releases.
     - Containment gives a lower bound only: the report is closed after containment, which is the day of discovery for most fires (median 0 days; 99th percentile 27 days, natural fires 74 days, kept fires 2005-2024); 10 to 15 training fires per window were contained after the window began.
     - The release itself does not wait for late causes after its extraction: the 7th edition's 2,302,365 fires of 1992-2020 match the 6th edition's (2022 release) one to one, with 0 causes changed, so each year's causes are those of its extraction (the 2020 fires: IRWIN on 2022-04-12, 15 to 27 months after discovery).
     - The FPA FOD has no IRWIN id, but its record id of every interagency record is the incident's unique fire identifier with a prefix (`fpa_id` "IRW-2020-CACDD-010806", "INF-2021-CATNF-000732"), the key of the IRWIN and InFORM records (`UniqueFireIdentifier`). State and federal system records (the NASF state reports, 4,090 kept fires of 2021 and 12-24 a year after) carry no such key.
   * **Measurements:** the kept fires linked by that key to NIFC's public InFORM fire occurrence layer (wildfires of 2019-2025, 616,403 records) and to IRWIN as WFIGS publishes it (393,651 records), both read 2026-12-04.

     | Fires of the 12 months before the window | Fires | Interagency (InFORM) | Linked by the key | With an approval date | of the linked | Approved before the window | Approved after it |
     |---|---|---|---|---|---|---|---|
     | 2021 (window 2022) | 43,638 | 90.6% | 90.6% | 28.2% | 31.1% | 21.5% | 6.7% |
     | 2022 (window 2023) | 49,610 | 100.0% | 99.9% | 23.3% | 23.4% | 18.9% | 4.5% |
     | 2023 (window 2024) | 44,931 | 100.0% | 84.3% | 25.4% | 30.2% | 20.5% | 5.0% |

     The 2023 fires the key misses (15.7%) are interagency records the public layer does not serve under the same identifier; the 2021 ones are the NASF state reports.

     | Fires of the 12 months before the window, by cause | Approval date, 2021 | 2022 | 2023 |
     |---|---|---|---|
     | Firearms and explosives use | 93.1% | 95.3% | 97.0% |
     | Natural | 72.9% | 64.0% | 61.5% |
     | Fireworks | 52.1% | 49.3% | 34.6% |
     | Recreation and ceremony | 35.9% | 27.6% | 33.2% |
     | Power generation/transmission/distribution | 32.2% | 23.3% | 17.8% |
     | Equipment and vehicle use | 27.6% | 23.9% | 21.9% |
     | Railroad operations and maintenance | 29.3% | 22.7% | 24.1% |
     | Misuse of fire by a minor | 10.5% | 20.7% | 20.9% |
     | Smoking | 11.1% | 12.7% | 16.3% |
     | Debris and open burning | 13.6% | 10.7% | 15.0% |
     | Arson/incendiarism | 6.6% | 13.8% | 13.6% |

     | Delay from discovery to the approved final report (InFORM, linked kept fires) | Fires | Within 1 month | Within 3 months | Within 6 months | Within 12 months | Median | 90th pct. | 99th pct. |
     |---|---|---|---|---|---|---|---|---|
     | discovered 2020 | 11,425 | 32.9% | 59.1% | 80.6% | 97.5% | 67 d | 239 d | 565 d |
     | discovered 2021 | 12,315 | 30.5% | 55.4% | 78.5% | 97.4% | 73 d | 247 d | 931 d |
     | discovered 2022 | 11,582 | 27.4% | 56.4% | 81.7% | 94.9% | 75 d | 249 d | 1,559 d |
     | discovered 2023 | 11,428 | 25.2% | 55.5% | 82.1% | 96.2% | 78 d | 239 d | 1,187 d |

     Approval dates by quarter of approval: the IRWIN copy holds 4,641 in the first quarter of 2022, none in the next two, 154 in the fourth and almost none until 2024 (a few hundred a quarter since); InFORM holds 15,000 to 20,000 a year throughout 2022-2025. The stop in early 2022 is missing data (IRWIN no longer receives the approval since the reports moved to InFORM), not a real end of approvals.

     | Window | Training rule | Train fires | Train share | Fires removed | Interagency share of training | Newest training day |
     |---|---|---|---|---|---|---|
     | 2022 | a: no gap (implemented) | 953,494 | 87.1% | 0 | 5.7% | 2021-12-31 |
     | 2022 | b: 3 months | 947,588 | 86.6% | 5,906 | 5.3% | 2021-09-30 |
     | 2022 | c: 6 months | 936,572 | 85.6% | 16,922 | 4.2% | 2021-06-30 |
     | 2022 | d: 12 months | 909,856 | 83.1% | 43,638 | 1.7% | 2020-12-31 |
     | 2022 | e: approved before the window | 919,228 | 84.0% | 34,266 | 2.7% | 2021-12-26 |
     | 2022 | e, a 3-month gap where no approval date | 945,280 | 86.3% | 8,214 | 5.0% | 2021-12-26 |
     | 2023 | a: no gap (implemented) | 1,003,104 | 91.6% | 0 | 10.4% | 2022-12-30 |
     | 2023 | b: 3 months | 995,061 | 90.9% | 8,043 | 9.7% | 2022-09-30 |
     | 2023 | c: 6 months | 981,618 | 89.7% | 21,486 | 8.4% | 2022-06-30 |
     | 2023 | d: 12 months | 953,494 | 87.1% | 49,610 | 5.7% | 2021-12-31 |
     | 2023 | e: approved before the window | 962,866 | 88.0% | 40,238 | 6.7% | 2022-12-28 |
     | 2023 | e, a 3-month gap where no approval date | 993,861 | 90.8% | 9,243 | 9.6% | 2022-12-28 |
     | 2024 | a: no gap (implemented) | 1,048,035 | 95.7% | 0 | 14.2% | 2023-12-31 |
     | 2024 | b: 3 months | 1,039,980 | 95.0% | 8,055 | 13.6% | 2023-09-30 |
     | 2024 | c: 6 months | 1,027,408 | 93.8% | 20,627 | 12.5% | 2023-06-30 |
     | 2024 | d: 12 months | 1,003,104 | 91.6% | 44,931 | 10.4% | 2022-12-30 |
     | 2024 | e: approved before the window | 1,012,306 | 92.5% | 35,729 | 11.2% | 2023-12-27 |
     | 2024 | e, a 3-month gap where no approval date | 1,038,558 | 94.9% | 9,477 | 13.5% | 2023-12-27 |

     Rule e treats fires discovered more than 12 months before the window as closed and keeps a fire of the last 12 months only when its report was approved before the window. Train share counts the 1,094,742 kept fires; the test windows (49,610, 44,931 and 46,707 fires for 2022, 2023, 2024) do not change.

     | Cause shares among the fires of the 12 months before the window | 2021: all | kept by e | removed by e | removed by b | 2022: all | kept by e | removed by e | removed by b | 2023: all | kept by e | removed by e | removed by b |
     |---|---|---|---|---|---|---|---|---|---|---|---|---|
     | Debris and open burning | 39.8% | 17.1% | 46.0% | 49.2% | 44.3% | 20.3% | 49.9% | 50.7% | 41.1% | 25.4% | 45.2% | 54.1% |
     | Natural | 16.0% | 43.7% | 8.4% | 2.5% | 14.3% | 39.6% | 8.4% | 2.9% | 15.4% | 35.1% | 10.3% | 2.8% |
     | Equipment and vehicle use | 13.1% | 12.7% | 13.2% | 14.5% | 13.2% | 13.5% | 13.2% | 14.5% | 14.6% | 12.8% | 15.1% | 13.6% |
     | Arson/incendiarism | 10.5% | 2.1% | 12.8% | 13.8% | 10.6% | 5.4% | 11.8% | 15.7% | 10.0% | 5.1% | 11.3% | 14.5% |
     | Recreation and ceremony | 9.5% | 13.0% | 8.5% | 8.7% | 6.0% | 7.4% | 5.7% | 7.3% | 5.7% | 7.8% | 5.2% | 6.6% |
     | Firearms and explosives use | 0.9% | 2.9% | 0.3% | 0.6% | 0.6% | 2.4% | 0.1% | 0.3% | 0.9% | 3.5% | 0.2% | 0.4% |

     What e removes leans by agency and so by cause (natural and firearms fires, mostly on federal land, stay; debris burning and arson, mostly state-protected, go). What b removes leans by season (October-December: debris burning and arson, few lightning fires), not by delay. Within the fires that do carry an approval date, b keeps 2,724 / 1,826 / 1,871 fires (2022 / 2023 / 2024) approved only after the window began (0.2-0.3% of each train side) and leaves out 416 / 626 / 449 approved before it.
   * **Effect on the task:** with no gap, the train side holds the fires of the last months before the window with the causes the release recorded later; a refit on 1 January would have had many of them without a closed report, or undetermined and so left out. A 3-month gap removes 0.6-0.8% of each train side; 12 months removes the whole year before each window.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | No gap (implemented) | train on every fire before 1 January of the test year | the newest fires and the first InFORM years in training | trains on causes a refit at the window's start would not have; breaks the rule on late labels |
     | b | 3 months | train on fires discovered by 30 September of the year before | covers the median approval (55-59% within 3 months); keeps the summer season of the year before; removes 5,906-8,055 fires a window; interagency share of the 2022 training 5.3% (5.7% with no gap) | 41-45% of approved reports come later (2,724 / 1,826 / 1,871 approved fires a window stay in training before their approval); drops the autumn debris-burning and arson season of the year before |
     | c | 6 months | train on fires discovered by 30 June of the year before | covers 79-82% of the approved reports | the summer lightning season and autumn arson of the year before out; 18-21% of reports still come later |
     | d | 12 months | train on fires discovered by 31 December two years before (2022: through 2020) | covers 95-97.5% of the approved reports | the whole year before each window out, which holds most interagency records: the 2022 window's training holds 1.7% interagency records (5.7% with no gap) |
     | e | train only on fires approved before the window | fires discovered more than 12 months before the window count as closed; a fire of the last 12 months trains only when InFORM records its final report as approved before the window (the release's `fpa_id` without its prefix is InFORM's `UniqueFireIdentifier`) | exactly what a deployed refit sees for the fires with a certified report; no guessed gap | not feasible as asked: only 23-28% of the last year's fires carry an approval date, since state and local reports have no approval step (0.3-0.7%) and the 2021 NASF state reports no key; it would keep 19-22% of the last year's fires, natural fires 35-44% of them against 14-16% of all; interagency share of the 2022 training 2.7%. The workable variant, the approval date where it exists and a 3-month gap for the rest, trains on 945,280 / 993,861 / 1,038,558 fires, within 2,400 of b per window, but needs a second, live source that is not versioned |

   * **Recommendation:** b, the 3-month gap: e, the curator's first choice, fails because a missing approval date marks a report without an approval step (state and local fires), not a report still open, so e would drop most of the last year's state fires and tilt its training fires toward natural causes; its workable variant (approval date where there is one, 3 months for the rest) gives train sides within 2,400 fires of b's while adding a live, unversioned source. b covers the median approval, keeps the floor and the interagency share of the 2022 training near the no-gap level (5.3%). d is no longer recommended: it drops the whole year before each window, most of the interagency records the test years are written in. **Decision:** a, b, c, d or e?

   **Andrej (2026-12-04, change):** Option b: 3 months.

   **Resolved (2026-12-04, Andrej):** change, b (a 3-month gap). `dataset.py`: `TemporalSplits(window=1, unit="years", n_windows=3, gap=3, gap_unit="months")`, so each window trains on the fires discovered by 30 September of the year before; the gap sentence of `splits_comment` now gives the delay (the final report's approval, the NPS ten-day rule, "Under investigation" filed as undetermined, the InFORM approval delays, why a filter on the approval date is not possible, the release's extraction dates); `task_summary.split` and the row-budget note give the new train sides (947,588, 995,061 and 1,039,980 fires; 86.6%, 90.9% and 95.0%, every window above the floor, so no exception), and the newest million is now all of 2022's and 2023's train sides and all but the 39,980 oldest of 2024's. `split_leaf` stays `L-ORDER.windows`. The record's Horizon gap line and a CC line follow.

   **Notes for the AI:** on b, c or d, set the gap in `temporal`: b `TemporalSplits(window=1, unit="years", n_windows=3, gap=3, gap_unit="months")`, c `gap=6, gap_unit="months"`, d `gap=1` (in years); `label_known_by` stays the default (`window_start`: the gap is the label's delay, not a data snapshot). Rewrite the gap sentence of `splits_comment` (the cause is certified in the final fire report; the approval delays of the table, the NPS ten-day rule after the fire is out, "Under investigation" filed as undetermined, the release's extraction dates), the train-side counts in `task_summary.split` and the curation note's row budget (from the table above; with b the 2024 train side is 1,039,980, still over the 1M budget, so the `_1m` name stays), and the record's Horizon gap line; then run `check.sh` and `dataset windows` and confirm the train shares of the table. On e (its workable variant): add the InFORM public layer (`https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/InFORM_FireOccurrence_Public/FeatureServer/0`, wildfires with `CalendarYear` 2019-2025, fields `UniqueFireIdentifier` and `FinalFireReportApprovedDate`) to the download and to `_prepare_raw_files`; in `_clean` join it on `fpa_id` without its "IRW-"/"INF-" prefix (upper case) to `UniqueFireIdentifier`, keeping the earliest approval per identifier, into a column `report_approved_date`; declare `Temporal(..., label_known_on=report_known)` with a function of the frame that returns `report_approved_date` where present and otherwise `discovery_date` plus 3 months (a column alone would not do: `Temporal.window_splits` keeps a train row only when its time is before the window's start and treats a missing time as never known, which would drop every fire before 2020). The split drops the column from the frame, so it is no model input; the README's train-filter sentence is generated from it. Name the snapshot date of the layer in `download_description`, since its approval dates keep changing. On a, nothing changes in the definition; the record keeps the reason the rule does not accept (final labels in the release).

   [^p10-s10]: **SPLIT-10** (Must; amended): train as deployed; the gap is the target's delay, inferred from how the target is made where the source gives none, whatever final labels the release holds or a measurement shows; training only on the rows whose outcome is known by the window's start meets the rule without a further gap; where it breaks the training floor, later or fewer windows first, then the curator's exception.
   [^p10-s14]: **SPLIT-14** (Must): every window trains on at least 50% of the data; under 50%, down to 30%, only as the curator's exception.

11. **Which delay does the gap follow: the certified reports' approval (3 months, as now), each fire's own arrival in the national record, or a longer fixed gap?**

   * **Problem:**
     - A refit at each window's start may train only on fires whose cause it already holds[^p11-s10], and the 3-month gap was set on the approval delay of the certified (mostly federal) reports, taking the state and local reports, which have no approval step and are 72-77% of each year's fires, as known when filed.
     - Measured now on the national record's creation dates (InFORM), those state and local reports arrive in yearly bulk uploads a median 8 to 16 months after discovery, although 90-97% of them were never edited after they arrived, so the cause they carry is the one they were filed with.
     - Each shipped train side therefore holds 21,417 / 31,349 / 23,441 fires (2022 / 2023 / 2024 windows) that were not yet in the national record when a refit on 1 January would read it, among them 42-67% of the fires of its last nine months.
   * **Reopens:** issue 10, settled by Andrej on 2026-12-04 as option b (a 3-month gap)[^p11-i10].
   * **Background:**
     - InFORM keeps, for each fire record it serves, the date the record was created in the national system (`CreatedOnDateTime`), its last edit (`ModifiedOnDateTime`) and the system that created it (`CreatedBySystem`); 84-95% of the late records were created by `BulkUpload`, the yearly submissions of the state reports (NASF), led by NC, CO, CA, GA, TX, FL, IN and KS.
     - The certified federal reports are created within about a day of discovery and get their cause by approval a median 67 to 78 days later; that is the delay issue 10 measured and the 3 months cover.
     - The definition's splits comment frames the refit as national ("a refit on 1 January learns only causes already reported"); a state agency, by contrast, holds its own reports from the day they are filed, so for it the state fires carry no delay.
   * **Effect on the task:** the shipped train sides hold the newest debris-burning and arson fires of the state systems the test years are written in, which a refit on 1 January would not yet have had, so the shipped scores are better than such a refit would reach (score table below).
   * **Trade-off:** keeping the late-filed state fires (a) keeps the newest debris-burning and arson history, worth 0.010 to 0.059 log loss, against training on 21,417 to 31,349 fires a window that the national record did not yet hold at the refit; a state agency holds its own reports at filing, but not the other states' fires that make up the rest of each train side.
   * **Experiments:** the kept fires linked to InFORM and to IRWIN (as WFIGS serves it) by their unique fire identifier, the snapshots of 2026-12-04 that issue 10 used, read by the mediator; scores with the devil's advocate's untuned LightGBM on the newest million, 2 seeds.

     | Measure | Recorded (issue 10) | Second round | Source |
     |---|---|---|---|
     | Certified reports (with an approval date): delay to the national record | approved a median 67-78 d after discovery, 55-59% within 3 months | created a median 1 d after discovery (97-99% within 92 d), approved as recorded | issue 10; mediator |
     | Reports with no approval date (72-77% of each year's fires) | taken as known at filing, not measured | created a median 252-489 d after discovery, 6.5-26.6% within 92 d | mediator |
     | Fires the 3-month gap removes, per window | 5,906 / 8,043 / 8,055 | reproduced | issue 10; devil's advocate |
     | Train fires approved only after the window began | 2,724 / 1,826 / 1,871 (last 12 months) | 2,934 / 2,063 / 2,401 (all train fires) | issue 10; mediator |

     | Fires discovered | Linked, no approval date | Never edited after creation | Created after discovery: median | Within 92 d | Within 365 d | 90th pct. | Created by `BulkUpload` |
     |---|---|---|---|---|---|---|---|
     | 2021 | 27,226 | 94.3% | 489 d | 6.5% | 23.1% | 620 d | 25,279 (93%) |
     | 2022 | 37,993 | 97.4% | 317 d | 9.4% | 63.2% | 663 d | 36,255 (95%) |
     | 2023 | 26,460 | 89.6% | 252 d | 26.6% | 81.9% | 481 d | 22,277 (84%) |
     | with an approval date, for comparison | 11,428-12,315 | 3.8-33.9% | 1 d | 97-99% | about 100% | 4-10 d | under 2% |

     | Window | Train side (a, as shipped) | Approved after the window began | No approval date, created after the window began | of the last nine months' train fires | b: approved-after or created-after out | c: approved-after out |
     |---|---|---|---|---|---|---|
     | 2022 | 947,588 | 2,934 | 21,417 | 21,417 of 37,732 (57%) | 923,237 (84.3%) | 944,654 (86.3%) |
     | 2023 | 995,061 | 2,063 | 31,349 | 27,726 of 41,567 (67%) | 961,649 (87.8%) | 992,998 (90.7%) |
     | 2024 | 1,039,980 | 2,401 | 23,441 | 15,339 of 36,876 (42%) | 1,014,138 (92.6%) | 1,037,579 (94.8%) |

     Shares are of the 1,094,742 kept fires; the test windows do not change.

     | Cause share | Late-filed train fires | All train fires of the last nine months |
     |---|---|---|
     | Debris and open burning | 45-51% | 38-43% |
     | Arson/incendiarism | 12-16% | 9-10% |
     | Natural | 5-7% | 17-18% |

     Log loss (lower is better), mean of 2 seeds with the seeds in brackets; this model's seed spread is 0.009-0.027:

     | Window | a: 3 months (implemented) | b: approved-after or created-after out | c: approved-after out |
     |---|---|---|---|
     | 2022 | 1.3222 (1.3176 / 1.3268) | 1.3814 (+0.059) | 1.3238 (+0.002) |
     | 2023 | 1.3957 (1.4066 / 1.3848) | 1.4053 (+0.010) | 1.3944 (-0.001) |
     | 2024 | 1.3031 (1.3110 / 1.2952) | 1.3381 (+0.035) | 1.3065 (+0.003) |

     | Other gap measurements | 2022 | 2023 | 2024 | Source |
     |---|---|---|---|---|
     | 3-month gap against no gap, log loss (3 seeds) | +0.000 | +0.013 | +0.007 | devil's advocate |
     | no gap against the 3-month gap, per split (task gamer's own model) | 0.001-0.005 better | | | task gamer |

     The rule on late labels holds whatever a measurement shows, so these costs inform and do not decide; c changes nothing beyond the seed spread, b costs more than it in 2022 and 2024.
   * **Unknown:**
     - The 2022 window's 2021 fires came through IRWIN, whose public copy (WFIGS) does not serve every record, so some may have reached IRWIN before their InFORM record was created, which would make b's 2022 count (21,417) and its 2022 cost (+0.059, the largest) too high; the 2023 and 2024 windows hold only InFORM-era fires.
     - `CreatedOnDateTime` is the creation of the record served now, so a record deleted and uploaded again would show the later date; the yearly pattern and the never-edited share fit annual state submissions, not re-uploads.
   * **Consistency:** fugaku_hpc_job_failure_1m, sorel_malicious_pe, sf_permit_time and noaa_storm_events_damage set the gap to the label's full or 90% delay[^p11-prec]; b does the same fire by fire, as the rule allows by training only on rows whose outcome is known at the window's start, and a departs from them: every training side pools all states' fires, which a single state agency does not hold when they are filed.
   * **Panel:**
     - Advocate: the rule asks for the delay of the whole pool, three quarters of the fires have no step after filing, and the precedents had a delay on every row, so the 3 months stand as a weighing.
     - Critic: the "no approval step" fact was never measured; asked for c or for the fact shown in the splits comment, and withdrew an earlier demand for 12 months.
     - The precedent checker, reading without the review, found the gap departing from the precedents without a stated reason and recommended 12 months unless the fact is shown; the devil's advocate reproduced the counts and found the gap standing on the recorded evidence.
     - The mediator measured the fact: it holds for the cause (never edited after filing) and fails for the record's arrival, so the decision falls as reasoned.
   * **Reflection:** evidence missing: the release has no approval date and issue 10 measured the delay only for the certified reports; the creation date of the state records sat in the same InFORM snapshot but was not read, and "no approval step" was taken to mean "no delay" (the first panel, the precedent checker and both debaters assumed the same; the critic asked for this test).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | 3 months (implemented) | train on fires discovered by 30 September of the year before: 947,588 / 995,061 / 1,039,980 fires | no second source; right only for a model trained on one agency's own reports | 21,417-31,349 fires per window not in the national record at the refit; its reason (the median approval) covers about a quarter of the fires |
     | b | Each fire's own known date | as a, and a fire trains only when known before the window: its approval date where certified, its InFORM creation date otherwise, 3 months for unlinked fires; 923,237 / 961,649 / 1,014,138 fires (84.3 / 87.8 / 92.6%) | trains only on fires a national refit holds, fire by fire; every window far above the training floor | a second, live source whose snapshot date must be named; the 2022 window's IRWIN-era creation dates may be late; leaves out the state systems' newest debris-burning and arson fires |
     | c | Approval date where certified, 3 months elsewhere | as a, and a certified fire trains only when approved before the window: 944,654 / 992,998 / 1,037,579 fires | fixes the certified reports' tail exactly | leaves the state reports' bulk-upload delay in; a second, live source |
     | d | A fixed gap covering the filing delay | train on fires discovered about 18 months before the window (the 90th percentile of the filing delay is 481 d for the 2023 fires, 620-663 d for 2021-2022); train sides and the training floor not counted | no second source | drops most of the interagency years the test windows are written in; 12 months covers 23-82% of the state reports (fires of 2021-2023) |

     Effort: b and c join the InFORM layer and declare when each fire's cause is known (issue 10's notes for its option e).
   * **Recommendation:** b: every train side pools all states' fires, which only the national record holds, so the refit the definition describes reads that record, and b trains each fire only once it is there; it is the rule's own remedy and keeps every window far above the training floor[^p11-s14]. a holds only for a model trained on one agency's own reports, which this dataset is not. With any option, accept the check's warning `time_newest_period_short` with the December numbers of the horizon's Gap line (December 2024 as low as earlier Decembers). **Decision:** a, b, c or d; accept the warning, yes or no?

   **Notes for the AI:**
   - b: add NIFC's InFORM public layer (`https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/InFORM_FireOccurrence_Public/FeatureServer/0`, wildfires with `CalendarYear` 2019-2025, fields `UniqueFireIdentifier`, `FinalFireReportApprovedDate`, `CreatedOnDateTime`) to the download and `_prepare_raw_files`; in `_clean` join it on `fpa_id` without its "IRW-"/"INF-" prefix (upper case) to `UniqueFireIdentifier`, earliest per identifier; keep `gap=3, gap_unit="months"` (the counts above keep it) and declare `Temporal(..., label_known_on=report_known)`, a function returning the approval date, else the creation date, else `discovery_date` plus 3 months (a column alone would drop every unlinked fire, see issue 10's notes); name the layer's snapshot date in `download_description`.
   - c: as b without `CreatedOnDateTime`: the approval date, else `discovery_date` plus 3 months.
   - d: `TemporalSplits(window=1, unit="years", n_windows=3, gap=18, gap_unit="months")`; count the train sides and check the training floor.
   - a: no data change; write into `splits_comment` the actor (a state agency holding its own reports) and the InFORM creation-date facts (yearly bulk uploads a median 8 to 16 months after discovery).
   - Every option: rewrite the gap sentences of `splits_comment`, the train sides in `task_summary.split` and the row-budget note, the record's Horizon gap line (which delay the gap now follows) and a CC line; run `check.sh` and `dataset windows` and confirm the train shares above.

   [^p11-s10]: **SPLIT-10** (Must; amended): train as deployed; the gap is the target's delay, inferred from how the target is made where the source gives none, whatever final labels the release holds or a measurement shows; training only on the rows whose outcome is known by the window's start meets the rule without a further gap; where it breaks the training floor, later or fewer windows first, then the curator's exception.
   [^p11-s14]: **SPLIT-14** (Must): every window trains on at least 50% of the data; under 50%, down to 30%, only as the curator's exception.
   [^p11-i10]: Andrej, 2026-12-04, on issue 10: "Option b: 3 months."; resolved as `TemporalSplits(window=1, unit="years", n_windows=3, gap=3, gap_unit="months")`.
   [^p11-prec]: fugaku_hpc_job_failure_1m (90% of delays within the gap); sorel_malicious_pe (a 90-day gap, 93% within a month); sf_permit_time (6 months, since a 1-month gap still censored the slow permits); noaa_storm_events_damage (3 months, the full documented publication delay).

   **Andrej (2026-12-12, change):** Option b: Each fire's own known date.

   **Resolved (2026-12-12, Andrej):** change, b: each training fire enters a window's training side only when its own arrival in the national record precedes the window's start; the 3-month gap stays. `dataset.py`: NIFC's InFORM layer (snapshot of 2026-12-04, 616,403 wildfire records of 2019-2025) is part of the download and of `_prepare_raw_files` (the earliest approval and record creation per fire identifier); `_load_raw` joins it on `fpa_id` without its "IRW-"/"INF-" prefix; `_clean` builds `cause_known_date` (the approval where certified, else the InFORM creation, else the discovery plus 3 months), and `Temporal(..., label_known_on="cause_known_date")` filters the train sides (one filled column in place of a function, so no fire is dropped for a missing date and the split drops the column from the inputs). Train sides 922,491 / 960,911 / 1,014,087 (84.3% / 87.8% / 92.6%) for 2022 / 2023 / 2024, removing 25,097 / 34,150 / 25,893 fires against the gap alone; on InFORM alone, as the option reads, 746 / 738 / 51 fewer than the issue's counts, which also took IRWIN's (WFIGS) earlier creation dates. The check's `time_newest_period_short` warning is accepted, as this issue proposed: December 2024 holds 48.6 kept fires a day against a median of 48.5 over the Decembers of 2005-2023 (19.2 to 127.3). The task summary's split, the splits comment's gap sentences, the row-budget note and the download description follow. `dataset check`: 0 errors, the accepted warning only. The record has the CC line.

12. **Which of the two named uses is the prediction point?**

   * **Problem:**
     - The question, the block of columns dropped as known only after discovery, the temporal column and the declared split leaf all put the prediction point at the fire's discovery, while the use-case sentence names retrospective attribution of closed records first and the discovery-time estimate second.
     - Walking the collection-type tree from each use reaches two different leaves: the discovery-time use reaches the windows leaf the definition declares, the retrospective use a random fill-in split[^i12-tree].
     - The domain practitioner, playing the actor, would not use the model for the investigator-dispatch decision the second use names, and the source records that decision for 19,032 of the live system's 321,611 wildfire records of 2022-2024 (5.9%).
   * **Effect on the task:** under the retrospective reading the final fire size and its class are known when the prediction is made and are legitimate inputs that this task withholds (the published comparator fits about 270 post-hoc covariates on exactly these fires); under the discovery-time reading they are not, and the windows, the 3-month gap and the known-cause filter are built for the right moment. A participant reading the page cannot tell which of the two is being benchmarked.
   * **Background:** the practitioner's prevention use applies the model to the fires whose record names no cause, which are closed records, and what he acts on is a rate by unit and season, the sum of calibrated per-fire probabilities. The smaller remedy keeps the discovery-time point and names the actor and moment as the reporting unit's prevention staff when the first report arrives, with the dispatch decision demoted to an example, because the practitioner's objection is to the dispatch decision and not to estimating a cause at discovery.
   * **Unknown:** no report in this round establishes that prevention staff make a cause estimate at discovery; the source records no such estimate, and the practitioner's own prevention use is applied to closed records. Under b the discovery-time point is a restriction we impose on the inputs, which is what makes the split stricter than the application rather than looser.
   * **Experiments:** the blind reviewer, which saw only the data and the web and invented its own folds on a 200,000-row sample, measured what the split choice is worth; untuned LightGBM, log loss lower is better.

     | Split (the blind reviewer's own folds) | Accuracy | Log loss |
     |---|---|---|
     | temporal, newest window | 0.504 | 1.711 |
     | random 80/20 on the same rows | 0.580 | 1.330 |

     A random split would flatter every model by about 0.38 log loss. That is a reason to prefer the stricter split only while the application has a delay; the split follows what the task does in reality, not the size of the gap[^i12-use].
   * **Consistency:** the precedent checker found no comparable case on this question; it confirmed the leaf, the windows and the gap as consistent with the sibling datasets of the same batch.
   * **Panel:** the advocate holds that the prediction point is already named consistently everywhere the definition acts on it, so what names two uses is one sentence; the critic holds that the page names the retrospective use first and that the second round's assessment made it primary, so a reader cannot cite the question to settle which question is asked. Both ask for one issue and no re-split.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep both uses as written (implemented) | nothing changes | no work; the order set on 2026-12-12 stands | the page leads with the use the split does not test; a reader cannot tell which prediction point is benchmarked |
     | b | Discovery time leads; the retrospective use named as the same model applied later | rewrites the use-case sentence to name the actor and the moment as the reporting unit's prevention staff when the first report arrives, keeps the dispatch decision as an example, and adds a clause at the head of the split comment saying which use the windows, the gap and the filter serve | matches the feature set, the split and the declared leaf; text only, no data change, no re-split | reverses the order set on 2026-12-12; no source records a cause estimate made at discovery |
     | c | Retrospective attribution leads | the final size and its class return as inputs; the split leaf is re-derived; the windows, the gap and the known-cause filter lose the use they were built for | matches the published comparator's framing and the use the practitioner actually has | a task change with a new build and three settled issues reopened; the practitioner asks for discovery-time inputs (fuel type, acres at discovery), not the final perimeter |

     c needs a new build, a re-derived split and its own review items; that is effort, not a con.
   * **Recommendation:** b. It is the only option that makes the page true of the container without changing what ships, it is the remedy both debaters converged on, and it keeps the split on the safe side under either reading. **Decision:** a, b or c?

   **Notes for the AI:** on b, rewrite `task_summary.use_case` to lead with the discovery-time use (the reporting unit's prevention staff, when the first report arrives, estimate the likely cause), name the retrospective attribution of the fires whose record names no cause as the same per-fire model applied to the unlabelled pool, which the split does not test, and keep the investigator-dispatch decision as an example. The use-serving clause is already at the head of `splits_comment` and holds under a and b. On c, open separate issues for the feature set, the windows, the gap and the known-cause filter, and put the change in its own branch: it is a task change, not a text fix.

   [^i12-tree]: **SPLIT-36** (Should): the split regime is read from the collection type and the use case; a declared leaf that two uses answer differently is named in the splits comment.
   [^i12-use]: **USE-1** (Must): the use case names an actor, a moment and a decision, and the prediction point is identified. The tension "the right split against the score" was settled on `forest_fires`: the split follows what the task does in reality, not the size of the gap.

   **Andrej (2026-12-16, change):** Option b: Discovery time leads; the retrospective use named as the same model applied later.

   **Resolved (2026-12-16, Andrej):** change, b, text only: `task_summary.use_case` now leads with the discovery-time use (the reporting unit's prevention staff estimate the likely cause from the first report when a wildfire is reported), keeps the investigator-dispatch decision as an example, and names the retrospective attribution of the fires whose record carries no cause as the same per-fire model applied later, with no delay of its own, saying that the split tests the discovery-time use. The use-serving clause at the head of `splits_comment` already said this and stands. No data, split, feature or score change.

13. **Mark the record `Class-dependent Recording`?**

   * **Problem:**
     - The class removed in cleaning ("Other causes") was removed because its presence is a few states' reporting habit, and the hour's, the county's and the owner's gaps that differ by cause are kept with notes, while the record carries no decision marker at all.
     - The marker rule covers a dataset where that rule applies whether the artefact was fixed, is kept with a note or is still open, and asks for one note saying what was recorded differently, how much the recording alone gives away and what was done[^i13-rule].
     - The hour's missingness by cause sits in the test windows, so "training only" does not cover it: per window it runs 0.0% (firearms) to 30.6% (power generation) in 2022 and 0.0% to 27.9% (fireworks) in 2024, against the 2.8% to 21.5% the note quotes from the three windows pooled.
   * **Effect on the task:** none on the data, the split or the score. The marker is how the dashboard finds this dataset the next time a question of this kind is asked, and the single note puts three per-column facts and the measurement that answers them in one place instead of three.
   * **Experiments:** the task gamer, which knew none of our rules and was told to win, measured whether the recording predicts the class once the reporting unit is known (2022-2024 rows, the 59 largest units, weighted Cramér's V), and fitted a model on format and missingness features alone (3 splits, log loss, lower is better).

     | Measurement | Value |
     |---|---|
     | Cramér's V of the coordinates' decimals with the class, conditioned on the unit | 0.083 |
     | the same for the hour's missingness | 0.090 |
     | the same for the owner's missingness | 0.057 |
     | a model on format and missingness features alone | 1.85973 |
     | the train-prior-only reference | 1.83804 |
     | format features added to the honest baseline | -0.0005 |

     The recording does not give the cause away once the unit is in the model. That is what the note records; it is not a reason to leave the marker off, since the marker records what was handled.
   * **Consistency:** four comparable datasets carry the marker, two of them decided this month: a malware dataset on 2026-12-12 where the artefact was fixed by a drop and the data did not change, and a bronchial-airway dataset on 2026-12-02 ("follows the rule and the sister datasets"); a police crash log, the nearest collection type, carries it on a kept dataset, and an emergency-department dataset carries it on missingness kept as recorded. Over the family since November, 11 datasets faced this question and 10 took the marker, 4 of them although the artefact was dropped; the one refusal ruled that its artefact was not a recording that varies by class at all, so it is not a precedent for declining the marker where the rule does apply.
   * **Panel:** both debaters recommend adding the marker, and agreed in their rebuttals that the gamer's reassuring numbers belong inside the required note as the "how much it gives away" measurement rather than against the marker.
   * **Reflection:** this dataset's first panel listed the marker under the changes that need no decision, with both debaters agreeing and the police crash log as the precedent, and it was never applied: no comment line, no open issue, empty markers. The second round then recorded it as "not decided this round" while the summary said nothing was open. Two rounds were lost to the same failure mode, which is why the summary line is corrected whichever option is taken.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | No marker (implemented) | the record and the definition stay as they are | no edit | needs a fact that sets this case apart from the 10 of 11 datasets that took the marker since November, 4 of them after the artefact was dropped; none was found |
     | b | Add the marker with the one note the rule asks for | sets `Class-dependent Recording` in the record's decision markers; one curation note giving what differs by cause (the hour, the county, the owner, the removed class), the per-window range 0% to 30.6% rather than the pooled 2.8-21.5%, the unit-conditioned measurements above, and what was done | follows the rule and 10 of the 11 recent decisions; no data change and no rebuild | one record field and one note |

   * **Recommendation:** b. It costs one record field and one note, no data change and no rebuild; the measurements that make a tempting are what the note is for; and the one family decision that went the other way turned on the artefact not being of this kind. **Decision:** a or b?

   **Notes for the AI:** on b, set `decision_markers` on the record and write a single `curation_comments` bullet in the marker's form, opening ``Class-dependent recording (record marker `Class-dependent Recording`):``; use the per-window range (0% to 30.6% in 2022, 0% to 27.9% in 2024) from the column auditor and the task gamer's unit-conditioned Cramér's V and format-only score as the "how much it gives away" measurement; say what was done (the residual class removed; the hour, the county and the owner kept as recorded with their notes).

   [^i13-rule]: **LEAK-13** (Must) and the marker paragraph under **LEAK-40**: the marker is for a dataset where the class-dependent recording rules apply, whether the artefact was fixed, is kept with a note or is still open, and whether the dataset is kept or retired; the definitions reference asks for one `curation_comments` bullet in the marker's form.

   **Andrej (2026-12-16, change):** Option b: Add the marker with the one note the rule asks for.

   **Resolved (2026-12-16, Andrej):** change, b: the record carries `decision_markers: Class-dependent Recording`, and `curation_comments` holds one bullet in the marker's form, after the land-owner bullet. It gives what differs by cause (the hour's missingness per window, 0.0% to 30.6% in 2022 and 0.0% to 27.9% in 2024, rather than the 2.8% to 21.5% pooled; the county code, missing only in training at 13% to 90% of the federal records; the land owner, 16.7-43.2% of each year's kept fires before 2021 and about 0% after), how much the recording alone gives away (unit-conditioned weighted Cramer's V 0.083 coordinates' decimals, 0.090 hour, 0.057 owner; a format-and-missingness model at 1.85973 against the class shares' 1.83804; format features on the honest baseline -0.0005), and what was done (the residual class removed; the hour, the county and the owner kept as recorded with their notes). No data, split or score change.

14. **Normalise the whitespace and case variants in the two unit codes and `state`?**

   * **Problem:**
     - `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` ship the same level under several spellings: `'VAVAS '` (3,800 rows) and `'VAVAS'` (7,597) are both the Virginia Department of Forestry, `USMAMAS` is written six ways, and one Oklahoma row is `'ok'`.
     - 4,718 rows (0.43%) sit in a non-canonical spelling and 189 of them are in a test window, where 530 and 532 test fires of the 2022 and 2023 windows carry a unit whose training history is split across two spellings with a median 3,800 rows under the other one.
     - Over the raw table from 2005 on (1,691,740 records, a superset of the shipped frame) 21 groups collapse under a strip-and-upper-case and none of them carries more than one unit name, so the fix reunites a unit with itself and merges nothing that was separate.
   * **Effect on the task:** the defect costs signal on the scored side and gives none away, so it is a cleaning gap and not a leak[^i14-clean]. 49 Maine test fires are coded `Memes` (21 in the 2023 window, 28 in 2024): in 2023 that spelling has no training row at all, and in 2024 it has 20 against 5,906 under `MEMES`. In all, 35 test fires (34 in the 2023 window, 1 in 2024) sit in a spelling with no training row.
   * **Background:** the definition already makes this exact fix by hand for the land owner (`Private` to `PRIVATE`), and the source's own metadata gives one code per unit, so "as published" has no principle behind it here: the variants are typing, not data.
   * **Experiments:** the safety check, on the raw table from 2005 on; the shipped frame gives 5,356 to 5,349, 1,812 to 1,797 and 55 to 54 levels for the same three columns.

     | Column | Levels | After the fix | Groups collapsing more than one spelling | Of those, groups carrying more than one unit name |
     |---|---|---|---|---|
     | `source_reporting_unit` | 5,959 | 5,947 | 11 | 0 |
     | `nwcg_reporting_unit_id` | 2,093 | 2,076 | 10 | 0 |
     | `state` | 55 | 54 | 1 | — |

   * **Consistency:** the same defect in the same definition was fixed by hand for one column; the blind reviewer, which saw only the data, found the `'ok'` row independently and asked for the same change.
   * **Panel:** both debaters recommend the fix. The critic adds the reason it belongs in the first container rather than a later one: it changes the values a model is scored on, so once a container is built and benchmarked, fixing it means a new container and every score run against the old one becomes incomparable. The advocate withdrew keeping it with a note once the safety check came back clean.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the spellings as published (implemented) | nothing changes | no rebuild | 1,062 scored fires are judged by a model that cannot pool their own unit's history, and 35 by one with no history of their spelling at all; it is inconsistent with the one such fix the definition already makes |
     | b | Strip and upper-case the three columns in cleaning | 22 levels collapse; 0.43% of rows change value; no row, column, split, target or feature is added or removed | the fix is measured safe (no collapsed group mixes two units); it costs signal to leave and leaks none to fix; it is consistent with the owner fix already in the definition | a rebuild and a re-run of the checks and probes |

     The rebuild is effort, not a con, and the README is regenerated for the row-count correction in any case, so one build carries both.
   * **Recommendation:** b, before the first container is built. **Decision:** a or b?

   **Notes for the AI:** on b, add `df[c] = df[c].str.strip().str.upper()` for `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` in `_clean`, beside the existing owner fix, with one sentence in the curation notes giving the counts (22 levels collapse; 4,718 rows, 0.43%, in a non-canonical spelling, 189 of them in a test window); then rebuild and re-run `dataset check` and the probes. The level counts in any note that quotes them (5,356 and 1,812) change with the fix.

   [^i14-clean]: **CLEAN-1** (Should): clean to the state an expert would ship. A quality problem is fixed when the fix is cheap and safe, and otherwise kept with a note (the remedy ladder).

   **Andrej (2026-12-16, change):** Option b: Strip and upper-case the three columns in cleaning.

   **Resolved (2026-12-16, Andrej):** change, b: `_clean` strips and upper-cases `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` in a step beside the land-owner fix, and the unit-code note in `curation_comments` now gives the counts (22 levels collapse, 12 + 10 + 1; 4,718 rows, 0.43%, sat in a non-canonical spelling, 189 of them in a test window; no collapsed group carries more than one unit name; left as published, 1,062 scored fires could not pool their own unit's history and 35 had no training row under their spelling). No row, column, split, target or feature is added or removed; 0.43% of the rows change a value, so the container was rebuilt on 2026-12-16.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: the fresh panel, the devil's advocate and the debate reproduce the recorded counts and leave every decision standing but the 3-month gap: the state and local reports it took as known at filing reach the national record a median 8 to 16 months after discovery, so issue 10 is reopened (issue 11); the `Class-dependent Recording` marker and the text fixes (seed spread, the reasons of issues 3 and 9, the protocol line, the unit-code and copy notes) need no decision and are not yet applied; accepting the short-December warning, left unaccepted by the horizon's resolution of 2026-12-02, goes with issue 11; the 2,030 exact copies are separate fires (93% of the groups differ in size, name or local report id).
Ship after changes (mediator). Ten agents; the rebuttal round was skipped under the budget rule, since
the advocate's and the critic's briefs converged on everything but the reporting fields, which the mediator settled
with a linear fit on the 2022 window (all fields 1.4151, without the five reporting fields 1.4501; 2023 and 2024 not
run). Claims: none refuted, two wordings refined (LEAK-24 note, hour missingness), now applied. Blind review: include
with changes; its main concern, missingness that shifts with the reporting systems, feeds issue 1. Task gamer: barely
gameable, the best exploit (counts over all rows) gains 0.016-0.021, now a note. Precedent: consistent on all four
issues; it asked for the later-start option (now d in issue 1) and the corrected rule citation (issue 2), both made. Agreed: the drops, the split, the metric, leaving out "Other causes". Disputed: the start of the training
history (issue 1), the reporting fields (issue 3, settled by the fit).

<details><summary>Mediator: fpa_fod_wildfire_cause</summary>

```text
Mediator report: fpa_fod_wildfire_cause (folder fpa_fod_wildfire_cause_1m), 2026-11-09
No rebuttal round (budget rule); the briefs converge on everything except critic point 4, settled below by experiment.

JUDGMENT RECORD
Verdict: ship after changes (documentation now; issues 1-3 stay at option (a) unless the curator chooses otherwise).
Validity: SEL-1 holds; USE-1 holds, fit approximate (labels only from determined fires, reporting break, no
lightning/weather inputs); LEAK-10 triggered, fixed; LEAK-13 (with the 2026-11-02 LEAK-25 noaa amendment) triggered,
fixed ("Other causes" dropped); LEAK-24 checked, no censoring signature; SPLIT-14 holds; SPLIT-20 history spans the
2020-21 break (noted; later-start option to be offered).
Value: TP no flags; linear 1.449 vs dummy 1.884 (23.1% skill), 3/3 windows.
Quality: missing-by-class patterns (hour, fips_code, owner) documented, no data change.
Weighed: size +, gap +, source +, use case 0, risk - (population cut, reporting break).
For the curator: issue 2 (start year, a weighing call); issue 3 settled by experiment toward (a); issues 1 and 4 (a).

DECISIVE EXPERIMENT (critic 4 / issue 3)
Logistic regression (one-hot cats min_freq 20, scaled numerics + day of year, year, hour-missing flag), 200k-row train
sample, participant kit, OMP_NUM_THREADS=4. Window 2022 (the only one finished in the 25-min cap):
  all fields 1.4151 | without source_system(_type) 1.4491 | without all five reporting fields 1.4501.
Dropping the reporting fields costs the linear model 0.034; the untuned-LightGBM gain (0.029-0.125) is that model's
instability (gamer: untuned LightGBM gave 1.6-6.4), not a proxy leak. Script:
(local path)
Fields are known at report time (USE-6, "who I am"); LEAK-13 not failed. Keep (a). 2023/2024 not run; running them
would confirm.

CHANGES NOW (no decision needed)
1. Population sentence in task_summary/changes: test windows lose 25-35% of labelled fires to "Other causes"
   (34.6/27.6/25.3%, 2022-24); undetermined fires 15.0% (2021) -> 28.8% (2023) are not labelled (USE-3, USE-8;
   precedent noaa_storm_events_damage).
2. Issue 1 and its note: cite LEAK-13 plus the LEAK-25 noaa amendment and why its keep-condition fails (state+date
   AUC 0.77-0.80 vs 0.78-0.82 on all inputs) (LEAK-13, Must).
3. Issue 2: add option (d) a later start (2005/2010/2015, meets SPLIT-14) with numbers; put the split auditor's and
   gamer's numbers in splits_comment (since-2016: 1.302/1.378/1.339 vs 1.363/1.461/1.353; last-10-years +0.055)
   (SPLIT-20, SPLIT-21).
4. LEAK-24 note: add undetermined-alone shares per year and the quarterly 2024 check (Q4 < Q3, no fall-off) (LEAK-24).
5. Per-column notes: discovery_hour missing 2.8% (Natural) to 21.5% (Smoking), no gain from the flag; fips_code
   missing 13-90% by cause in federal records, 0-7% in test years; owner_descr/hour missingness falls with the
   system change (LEAK-13/LEAK-39, quality).
6. fit_reason: name the absent lightning/weather inputs and the dropped undetermined pool (USE-8).
7. Issue 3 text: add the linear result above (EV-6, SPLIT-21).
8. Record name: 7th edition, 1992-2024 (step 8).

ISSUES FOR THE CURATOR (ranked)
1. Start of the training history (SPLIT-20 Should vs SPLIT-14 Must; validity, weighing). Problem: 92-97% of training
   comes from pre-InFORM systems; tests are 99.9% InFORM. Effect: an honest recent-only model gains 0.01-0.08.
   Advocate: the date is a feature and the recent years are on the train side, so it is a modelling choice; 2020-only
   fails SPLIT-14. Critic: offer a later start; blind reviewer independently proposes 2005+ (owner missing 37-64%
   before 2021). Rules leave it open (Should, no Must fails either way). Decide: (a) from 1992 with the note, or
   (d) a later start. Settles it: SPLIT-21, choose on the reason (one recording regime vs long history), not the score.
2. "Other causes" (LEAK-13 Must): both sides and all agents agree on (a) drop; only the citation was disputed (fixed
   in changes 2). Confirm (a).
3. Reporting fields (LEAK-13, USE-6): settled toward (a) by the experiment; confirm, or ask for 2023/2024 runs.
4. Reproducibility of the download (procedure): (a) keep the map-service source with the asserted row count; revisit
   when the RDS archive answers. No dispute.
Cross-dataset calls kept open as asked: none of the four reserved topics (protected grounds, codes vs words, scoring
within groups, late-filled values) arises here beyond the codes-as-categories note.

TASK GAMER EXPLOITS
- n_loc_all (location count over all rows, +0.016-0.021): LEAK-16/LEAK-20 (statistics using test/future rows);
  participant-side, not a task flaw; new (no definition note). Below 0.021, near noise: a sentence in the notes, no fix.
- n_unit_day (same-day count, +0.002-0.013): LEAK-10 time-of-prediction; new, near noise; none.
- rank_in_day (+0.003-0.008): LEAK-19 row order; within noise; none.
- Recent-only training (+0.055): not an exploit; feeds issue 1 (SPLIT-20).
No "Potential leak, kept on purpose" note's measured gain is contradicted.

AGREED FACTS
- 1,879,544 fires 1992-2024 with a named cause; 1M temporal version, test years 2022/2023/2024; 11 classes.
- dataset check 0/0; no refuted claim; 12 features known at discovery; 0 copies across split; train max < test start.
- Linear 1.449 vs dummy 1.884, better 3/3; smallest test class 279 rows.
- "Other causes" 0.6% before 2021, 18-28% after, state+date AUC 0.77-0.80.
- Test years 99.9% InFORM; recent-only training helps 0.01-0.08; 2020-only start leaves 38.5% (< SPLIT-14 floor).
- Log loss fits (MET-1, MET-5..8); no agent disputes.
- Record name stale (6th edition).

CONSISTENCY
Precedent checker: all four issues consistent. Drop of "Other" follows noaa_storm_events_damage (LEAK-25 amendment,
its condition fails here); population sentence follows the same case; 654 large-fire-only drop consistent with
LEAK-10 practice. No departure from precedent.
```

</details>

<details><summary>Claim audit: fpa_fod_wildfire_cause</summary>

```text
Claim auditor: fpa_fod_wildfire_cause_1m (2026-11-09)
Verdict: no claim refuted on validity; two small wording refinements; issues 1-4 of the builder stand as drafted.
Scratch: the run folder (t1.py/t1.out raw-parquet checks, t2.py/t2.out in-memory container + scorer, t3.py/t3.out censoring and hour missingness). No container written to disk.

claim | source | test | result | evidence | rule
1,879,544 kept fires, 11 classes | claims 16, task_summary.row | replicate _clean on prepared parquet | holds | 1,879,544 | -
Windows 2024/2023/2022 = 46,707/44,931/49,610; pools 1,832,837/1,787,906/1,738,296 | claims 17, version_comment | count by year on kept rows | holds | identical | SPLIT-14
Splits temporal, no train date >= test start, train 1M | splits_comment, claims 28 | to_container in memory, read splits | holds | train max 2023-12-31/2022-12-30/2021-12-31 < test start; 1,000,000 each; frame 1,141,248 | SPLIT-1
Copies never cross the split | claims 18, curation notes | exact match of all 12 feature columns test vs train | holds | 0 / 0 / 0 | LEAK-16..20
Metric computable, every class in every test fold | claims 31, MET-2 | scorer on train-prior dummy per fold | holds | log loss 1.938 / 1.886 / 1.827 (matches builder's prior 1.937/1.886/1.826); 11/11 classes per fold; smallest class 279/400/385 | MET-2
Metric fallback justified | metric reason | searched once more: Pourmohamad 2025 abstract (DOAJ) | holds | overall >70%, natural/human 93%, 11 human classes 55%: several accuracies, no single deliberate one | MET-1, MET-5, MET-6
Discovery dates are dates (ms at 00:00 UTC) | _prepare_raw_files comment | non-midnight count; fire_year == date.year | holds | 0 non-midnight; 100% agree | -
No containment before discovery / no gap needed | claims 29 | cont_date < discovery_date | holds | 0 rows | SPLIT-10
Test years 99.9% InFORM | claims 30, fit_reason | source_system in kept test rows | holds | IA-INFORM 141,197 of 141,248 (ST-CACDF 51) | SPLIT-20
Other share of labelled test fires 25-35% | claims 14 | Other / (labelled incl. Other) per year | holds | 34.6% / 27.6% / 25.3% (2022/23/24) | LEAK-25
"No rise at the end" (LEAK-24) | curation notes, claims 11 | undetermined share by year and by quarter of 2022-2024 | holds, wording refined | combined undet+Other 49.1/48.4/46.7% as claimed, but undetermined alone rises 15.0% (2021) -> 22.2 -> 28.8 -> 28.7% (Other moving into undetermined as Kansas etc. stop using Other); no within-year fall-off: 2024 Q1-Q4 23.5/30.8/31.4/28.3% (Q4 below Q3), so no censoring signature | LEAK-24
Owner / FIPS missingness not class-dependent | claims 23, 25 | missing share by class in test years | holds | owner missing <=0.1%, fips 0% for every class | LEAK-13
Point precision follows system, not class | claims 24 | lat decimal count by class, test years | holds (weak) | 8-decimal share 28% (Firearms) to 51% (Debris); Firearms is the Idaho range; no class near-pure | LEAK-14
Hour missingness no shortcut | claims 22, 36 | missing share by class in test years; AUC human-vs-natural | holds as stated, refinement | missing 2.8% (Natural) to 21.5% (Smoking), 0% Firearms; AUC raw 0.545, within state 0.592: a weak class signal beyond the state, consistent with the builder's no-gain experiment (flag-only no better than no hour) | LEAK-13, LEAK-39
Features known at discovery | implied, claims 9, 27 | read of columns; post-discovery fields absent from feature_columns | holds | 12 features, none of the AFTER_DISCOVERY / encodings | LEAK-10, USE-3

Untested (why): reporting fields dropped with the linear family (issue 3; builder ran only untuned LightGBM) - left for the split/gamer roles, cost of a one-hot linear fit on 1M x high-cardinality not spent; whether the 7th edition recoded causes of earlier years (no 6th edition obtained, RDS 403); hash pin of the map-service pages (issue 4).

Ranked findings (none Must-level refuted)
1. (Should, LEAK-24 wording) The "no rise at the end" note cites only the combined undetermined+Other share; the undetermined share alone nearly doubled 2021->2023. Within-year it shows no censoring, so the conclusion stands. Mildest remedy: add the undetermined-alone shares and the quarterly check to the LEAK-24 note.
2. (Could, LEAK-13) Hour missingness differs by class (2.8% Natural to 21.5% Smoking; within-state AUC 0.59). The builder's experiment shows no gain from the flag; keep, and cite the per-class shares in the discovery_hour note.
3. Record `name` still says 6th edition 1992-2020 (builder already lists it). Remedy: fix the name at step 8.
Builder's issues 1-4 weighed: 1 (Other left out) confirmed by numbers (25-35% of test labels); 2 and 3 are curator calls, no counter-evidence found; 4 reproducibility unchanged.

Source looked up: https://doaj.org/article/31cc6c0340ca4e119108891a69f6d170
```

</details>

<details><summary>Column audit: fpa_fod_wildfire_cause</summary>

```text
Column auditor, fpa_fod_wildfire_cause_1m (2026-11-09)
Verdict: ship; no new leak; one question on fips_code missingness; builder's issues 1-3 endorsed as recommended.

Prediction point: discovery of the fire (first curation bullet). Raw: 39 attributes (FGDC layer metadata, Short 2026).

Column | meaning | known at prediction? | dtype and cleaning | verdict | rule
nwcg_general_cause (target) | general cause, NWCG 2020 standard | outcome | 11 classes after dropping Undetermined + Other | fine | LEAK-25, USE-5
discovery_date | date discovered | yes | datetime, temporal key | fine |
discovery_hour | local HHMM -> hour.fraction | yes | float, 31% missing by system; missing flag alone ROC 0.513 | fine | CLEAN-14, LEAK-14
latitude, longitude | point of origin NAD83 | yes | float; range includes PR/Guam/AK (13.2..70.3, -178.8..144.9), plausible | fine | 
state | state | yes | categorical, 55 | fine |
fips_code | 5-digit county FIPS | yes (report) | categorical, string with leading zeros kept (all len 5); 25% missing | question | LEAK-14
owner_descr | land owner at origin | yes | categorical; MISSING/NOT SPECIFIED -> NaN, Private->PRIVATE; keeps UNDEFINED FEDERAL, STATE OR PRIVATE (real coarse codes, not unknowns) | fine | CLEAN-10
source_system_type | FED/NONFED/INTERAGCY | yes | categorical | fine (issue 3) | USE-6, LEAK-13
source_system | reporting system (43) | yes | categorical | fine (issue 3) | USE-6
nwcg_reporting_agency | agency (11) | yes | categorical | fine |
nwcg_reporting_unit_id | NWCG unit (2,339) | yes | categorical; strongest single feature 0.752, a place/agency code | fine | SPLIT-13
source_reporting_unit | source system's unit code (6,795) | yes | categorical; dtype probe ordinal_like/open_end answered: a code, not ordinal | fine (20 codes collide across systems, disambiguated by state+unit) | CLEAN-14
Dropped, correctly: nwcg_cause_classification, nwcg_cause_age_category (target encodings, LEAK-10); cont_date/doy/time, fire_size(_class), fire_name, fire_code, complex_name, ics209 ids, mtbs id/name (post-discovery, LEAK-10); objectid, fod_id, fpa_id, local_fire_report_id, local_incident_id, globalid (ids, CLEAN-3); fire_year, discovery_doy, unit names, county, fips_name (copies, CLEAN-5). fips_name/county null exactly where fips_code null (0 exceptions).

Dtype probe: 2 flags (source_reporting_unit, fips_code), both codes, categorical by meaning: correct.

Problems ranked:
1. (Question, P4 LEAK-14, weak) fips_code missingness differs by cause within federal records: 13% (firearms) to 90% (minor), 79% arson/debris vs 48-52% natural/power/recreation. Likely the agency (BIA/FS/BLM) and region, not the outcome, but if the county is filled during the investigation it is outcome-caused. Interagency era (test years) missingness 0-7%, so test impact small. Builder's missing-indicator probe (max 0.513, discovery_hour) suggests fips missingness alone is weak. Mildest remedy: none; check missing-flag-of-fips AUC within FED conditional on agency, or note it.
2. Builder issue 3 (reporting fields): known at discovery, keep (a); source_system_type/source_system are near-constant in test years so their only effect is on training; agree with (a).
3. Builder issues 1, 2: agree with (a) each. No cleaning problem found.
```

</details>

<details><summary>Split audit: fpa_fod_wildfire_cause</summary>

```text
Split auditor: fpa_fod_wildfire_cause_1m (2026-11-09)

Verdict: right with notes.

Regime. The use case scores fires as they are reported, in units, counties and agencies the model has seen: a stream over
time with known entities. Declared: temporal on discovery_date, yearly windows 2024/2023/2022, expanding history from
1992, train side a random 1M of earlier fires (one order for all windows). Matches (SPLIT-1, SPLIT-13).

Measured on the built container (1,141,248 rows; script work_split_auditor/alt.py):
- Windows: 2024 n=46,707 (train max date 2023-12-31), 2023 n=44,931 (train max 2022-12-30), 2022 n=49,610
  (train max 2021-12-31). No overlap; the train side ends where the test window starts. Test windows are full calendar
  years, so no single-season window.
- Gap and late labels: the cause is set in the closed report; the builder counts 10-15 training fires per window
  contained after the window starts (0.001%). The date each cause was determined is not recorded, so a cause decided
  months later (arson investigations) can't be measured. The undetermined+Other share is 49.1/48.4/46.7% for
  2022-2024, so there is no rise at the release end that would mark open cases (LEAK-24). No gap needed. Note only.
- Hidden groups: temporal, no hits. Units, counties and FIPS recur (test rows seen in train 96-100%): known entities,
  which is right for this use. Exact copies across the split 0.0% (copies share a date). Near-copy clusters at 0.85
  (coarse 11-column profiles of place and season) put 47% of test rows in a cluster with training rows: neighbours, not
  copies, and consistent with the temporal regime. No grouped split is called for.

Findings, ranked:
1. P4, SPLIT-20 (Should), with SPLIT-14 (Must), builder issue 2: the training history spans the 2020-2021 reporting
   break. I tested this with an alternative training window (untuned LightGBM, 300 trees; test log loss per year
   2024/2023/2022):
     all history (shipped, 300k sampled): 1.363 / 1.461 / 1.353
     history since 2016 (168-211k):       1.302 / 1.378 / 1.339
     history since 2020 (51-99k):         1.340 / 1.446 / 1.437
   Recent history helps, by 0.01-0.08. But the shipped train side contains those recent years, and the date is a
   feature, so a learner can weight them, and the effect is a matter of modelling, not a broken split. Cutting the
   history to 2020 fails SPLIT-14 (38.5% on the oldest window) and scores worse in 2022. Mildest remedy: none to the
   split. Keep option (a) and state in splits_comment that recent-only training scores better (the numbers above).
   Caveat: the frame keeps only the sampled 1M, so the recent-only subsets are smaller than the full recent years.
2. P4, LEAK-13 / SPLIT (builder issue 3, as it bears on the split): the test windows are all one system (InFORM
   99.9%), while 92-97% of training comes from older systems. This shift is real in the application too: a model
   refit in 2024 would face the same mix. So it is consistent with the use case, not an artefact of the split. I agree
   with the builder's (a).
3. P4 (builder issue 1, Other causes): the exclusion applies in every year, train and test alike, so it causes no
   train/test asymmetry. Fine for the split.
4. Note: the random 1M train sample instead of the latest 1M. The version_comment justifies it, and it is defensible.
   The latest-1M alternative (about 1999 onwards) would sit closer to the test system. That is not required and is a
   matter of taste: given finding 1, a curator might prefer it, but it is optional.

No change to the split is required.
```

</details>

<details><summary>Domain practitioner: fpa_fod_wildfire_cause</summary>

```text
Domain practitioner report: fpa_fod_wildfire_cause (folder fpa_fod_wildfire_cause_1m), 2026-11-09

Actor played: an agency fire-prevention / fire-investigation coordinator (and, second, the prevention planner who
attributes causes to fires never determined), as in task_summary.use_case.

FIT: approximate (agree with the definition, USE-8). One sentence: the inputs are the first report's and the test
years follow training, but the labels come only from fires whose cause was determined, while the decisions served
(send an investigator; attribute undetermined fires) act mostly on fires whose cause is or stays unknown, and the
test era is one new reporting system.

1. Inputs at the moment (USE-3, USE-6)
- Have and shipped: discovery date and hour, point of origin, state, county, land owner, reporting agency/unit/system.
  All are on the initial report; keeping the reporting fields is right under USE-6 (my unit is who I am).
- Would have but missing (largest first): (a) lightning-detection strikes near the origin in the prior days (NLDN;
  the single strongest natural/human cue every agency checks); (b) weather and fire danger (dry lightning, wind,
  red-flag day, ERC); (c) the initial size and the dispatch narrative ("along railroad", "near powerline", "campfire
  reported"); (d) distance to roads, rail, power lines, campgrounds, which lat/lon only implies. None of these is in
  the FPA FOD, so their absence is a property of the source, not a curation error; it makes the model weaker than the
  one I would build, not invalid. Not a reason to change the dataset; worth naming in the fit_reason or notes.
- Would NOT have: nothing left in the features after the drops (containment, final size, fire name, ICS-209/MTBS ids,
  cause encodings all correctly removed, LEAK-10). The 654 ICS-209/MTBS-only records dropped: agree.

2. Target (USE-5)
- The general cause on the closed report is what I act on for attribution and prevention planning (prevention
  campaigns target debris burning, equipment, arson, railroads by class). For the investigator-dispatch decision I act
  on a coarser question (human vs natural, and "arson/power line/equipment" i.e. liability or criminal), which the
  11-class probabilities contain. A probability over classes is what I want: for attribution I sum probabilities over
  undetermined fires to get expected cause counts per unit. Class, not number: correct.
- Proxy aspects: the label is the investigator's/reporter's determination, mapped by Short from older code lists
  to the 2020 NWCG standard; older systems never code some classes (GA, MS, SC: no power line, fireworks, firearms).
  That is a known label-noise gap, named in the notes.

3. Row vs decision, test data
- One row = one fire report = one decision: matches.
- Test = the next calendar year, all fires of the year: matches a model refit after each season. But test years are
  99.9% InFORM while 92-97% of training is the older systems (SPLIT-20 issue 2); in practice I would face InFORM
  records too, so the test is the realistic one and the history is the gap. Agree with option (a).
- "Other causes" dropped (issue 1): as a practitioner in Colorado or Michigan I would meet those fires, but the class
  is a recording convention there, not a cause I act on; agree with (a). Undetermined dropped: correct, they are
  the scoring pool, not a class.

4. Would I use it?
- For attributing undetermined fires in prevention planning: yes, as a prior, if calibrated per region; Pourmohamad
  et al. 2025 do this with richer covariates (weather, lightning, infrastructure). Trust would come from calibration
  per state and per reporting system, and from checking that the model does not just learn the reporting unit
  (single feature nwcg_reporting_unit_id 1.481 vs linear 1.449: most of the signal is "who reports", issue 3).
- For investigator dispatch: no, not alone; without lightning and dispatch notes it is too weak (skill ~23% over the
  prior). Distrust: selection of determined fires; investigated fires (arson, equipment) are more often determined,
  so determined-only labels overstate those classes relative to the undetermined pool.
- Issue 3: keep the reporting fields (USE-6), agree with (a).

5. Metric (MET-1, MET-6 to MET-9)
- Declared: fallback multiclass log loss. Scores my decision: YES (largely). Attribution sums class probabilities,
  so a strictly proper rule on the full distribution is exactly what I would select by (MET-8). The papers' accuracies
  have no threshold or costs, so declining them is right (MET-6); no cost matrix exists (MET-7); no top-k is fixed by
  the source (MET-9 does not apply). For the dispatch use alone I would add ROC AUC of human-vs-natural or of arson
  as a secondary view, but not as the declared metric. Keep log_loss.

Gaps ranked by how much they change the task
1. Labels from determined fires only, used for undetermined fires (selection, USE-8 approximate). Large; unfixable in
   the source; named in fit_reason.
2. Reporting break 2020-2021 (history vs InFORM test era), plus older systems' missing classes. Medium; named.
3. Missing inputs every practitioner has (lightning strikes, weather, initial size, dispatch text). Medium for model
   strength, not for validity.
4. Signal dominated by reporting unit identity. Small for validity (USE-6), worth the note it has.

What an expert would change (none blocks shipping)
- Name the missing lightning/weather covariates in the notes as a known gap of the source.
- Fix the record's stale `name` (6th edition, 1992-2020) per the builder's report.
- Optionally state in the use case that the human/natural split is the dispatch question and the 11-class
  probabilities serve attribution.

Verdict: ship; fit approximate confirmed; metric yes (log_loss); agree with the builder on issues 1-3 (option a).

Sources: dataset.py and README.md of the folder; builder_report.md; use_case.md (USE-3, 5, 6, 8); metrics.md (MET-1,
6-9); Short 2014 ESSD 6:1-27 and the 7th edition RDS-2013-0009.7 (as cited in the definition); Pourmohamad et al.
2025, Earth's Future doi:10.1029/2024EF005187 (as cited); domain knowledge of NWCG cause determination practice
(NWCG Wildfire Origin and Cause Determination Handbook, PMS 412) and NLDN use in cause attribution. No web lookups
were run this pass.
```

</details>

<details><summary>Blind review: fpa_fod_wildfire_cause</summary>

```text
Blind review: FPA FOD wildfire cause (target nwcg_general_cause, 11 classes, 1.14M rows, temporal split)

Verdict: include with changes. Real, well-documented USFS dataset (Short, RDS-2013-0009.6/.7), real use (assign likely cause to fires whose cause is undetermined, prioritise investigation/prevention); signal is clear but not trivial.

Task: at/after discovery, predict general cause from location, date, hour, reporting agency/unit, land owner. Leaky post-fire fields (fire size, containment date, cause text) are absent - good.

Evidence (200k sample): LightGBM, train <2020, test 2020-2024: accuracy 0.517 vs majority 0.400. Top features: day-of-year, fips, hour, year, lat/lon, reporting unit. No column missing in target; 174 exact duplicate rows (0.09%).

Concerns, most to least serious:
1. Missingness regime shift over time. owner_descr missing 37-64% before 2021, ~0% from 2021 on; discovery_hour missing 30-60% in the 1990s vs 4-16% after 2020. Test windows sit in the regime-changed period, so the split tests a data-collection change as much as generalisation. Change: report it; consider starting the data in a later year (e.g. 2005+) or accept as realistic drift.
2. Selection: no "Missing/Undetermined" class, so those fires were dropped (inferred; could not confirm counts). That is the population the model would actually be used on, and it differs (more remote/unknown agencies). Fine for benchmarking, but document it.
3. High-cardinality IDs (source_reporting_unit 3,865 levels, reporting unit 1,461, fips 2,845) as categoricals; fips_code is a category with 26% missing (state+county code, could be derived from lat/lon). Reporting-unit/agency codes encode which agency's cause-coding practice applies - legitimate at prediction time but a source of label-convention signal. Redundant columns (source_system vs source_system_type vs reporting agency; state vs fips) - acceptable.
4. Coordinates include longitude up to +144.85 (Guam/Pacific territories) and lat up to 70 (Alaska) - plausible, not errors.
5. Heavy class imbalance (firearms 0.3%, fireworks 1.2%); use log-loss / balanced metrics, not accuracy alone.
6. Small: 174 duplicate rows - likely genuine distinct fires same place/day, harmless.

Could not check: full 1.14M table (only 200k sample), exact test window boundaries, how many undetermined-cause rows were removed, whether multi-source duplicate records (the FOD dedup process) leaked across splits.
```

</details>

<details><summary>Task gamer: fpa_fod_wildfire_cause</summary>

```text
FPA-FOD wildfire cause -- task gamer report
Verdict: barely gameable. The best exploit (statistics over all rows, test included) gains 0.018 log-loss. An honest choice, training only on the last 10 years, gains three times as much (0.055).

Setup: LightGBM (300 trees, lr 0.05, 63 leaves, min_child 200, lambda 5, probabilities clipped at 1e-4). Fitted on 300k rows sampled from each train side; features() plus day of year, year and weekday. Script: work/gam.py, log: work/gam.log.
Splits r0/r1/r2 test on 2024/2023/2022.
Baseline: [1.4350 1.5262 1.4226], mean 1.4613. Noise (baseline + a random column): [1.4362 1.5150 1.4144], mean 1.4552, so the spread is about 0.006-0.011 per split.
(Note: an untuned lr 0.1 / 127-leaf model gave unstable log-loss of 1.6-6.4, because overconfident probabilities hit near-zero.)

Exploits ranked by gain:
| # | Exploit | Honest | Exploited | Gain per split | Deployed has it? | Fix |
| 1 | n_loc_all: count of fires at the same lat/lon (rounded to 2 decimals) over ALL rows, test and future years included | 1.4613 | 1.4431 | 0.016 / 0.021 / 0.017 | Partly: the count of past fires is legitimate, the future and test part is not. Not separated. | Nothing needed in the task. A participant who wants to stay honest uses past-only counts. |
| 2 | n_unit_day: fires of the same reporting unit on the same day, counted over all rows | 1.4613 | 1.4527 | 0.002 / 0.013 / 0.011 | Mostly no: it includes fires found later that day. A same-day count so far would be legitimate. | Near noise level; none needed. |
| 3 | rank_in_day (row position within the date) | 1.4613 | 1.4559 | 0.003 / 0.008 / 0.005 | No | Within noise. Shuffling rows within a day would make it impossible. |

Flaw that hurts an honest model:
- The training sides reach back to 1992, and the cause mix drifts. Debris burning rose from 0.24 (1992) to 0.44 (2022); arson fell from 0.21 to 0.11; power lines rose from 0.00 to 0.05.
- Training only on the 10 years before each test window: [1.3738 1.4553 1.3912], mean 1.4068.
- Against the baseline's 1.4613 that is 0.055 better, on every split. This is honest, since a deployed model may choose its own window. Recency weighting or a year feature fitted on recent years also captures it.
- Possible fix: none required. Optionally note the drift in task.md.
- Also: the test years (45-50k rows each) carry about twice the yearly row density of the training years (24-50k). The train side seems to be a 1M-row subsample of all earlier rows. This is harmless but worth knowing.

Found nothing:
- Coordinate formats: lat_dec gave 1.4590 and lon_dec 1.4620, both within noise. Decimal count does vary by class, but that is a source-system effect and a deployed model has it too.
- Missing discovery_hour: hour_na gave 1.4613, no gain. Missingness is class-informative (Natural 0.23 when present vs 0.08 when missing), but LightGBM already sees NaN, and it is known at report time.
- Row order: next-row label agreement is 0.296 vs 0.196 by chance. It is explained by same-day, same-place clustering (0.53 when the same unit), not by sorting; rank_in_day is within noise.
- No identifiers are left: no FOD_ID, fire name or local incident ID. Unit and source codes are legitimate at report time.
- Copies across the split: the regime is temporal. Earlier fires at the same place are legitimate history and were not tested as a separate exploit.
Not checked:
- Web forums and magic features: the known Kaggle "188 million fires" leaks (fire size, containment date, cont_time) are absent from this kit, so they cannot be used.
- Past-only versions of the count features.
- A train-vs-test adversarial classifier.
- Lookup in the published source (it would work, since every row is public; not ranked).
```

</details>

<details><summary>Precedent check: fpa_fod_wildfire_cause</summary>

```text
Precedent checker: fpa_fod_wildfire_cause (folder fpa_fod_wildfire_cause_1m), 2026-11-09

Verdict: consistent with precedent on all four draft issues; one rule citation to correct (issue 1), one option missing
(issue 2). No real pair of similar cases decided differently; no drift; no third exception of one kind.

Sources read: builder_report.md, register.json (decisions with LEAK-25, LEAK-13, SPLIT-20, SPLIT-14), Cases tables of
leak_checks.md (LEAK-13, LEAK-25 and its amendments of 2026-10-21 and 2026-11-02) and splits.md (SPLIT-20/21).
Sibling fpa_fod_attributes_wildfire_size has no v2 folder, so no sibling call to compare.

1. Issue 1, "Other causes" left out (builder: a). CONSISTENT, with a stated distinguishing fact; citation fix.
   - Closest precedent: noaa_storm_events_damage (LEAK-25 amended 2026-11-02, Andrej): a recording convention that
     follows a reporting unit shipped as a feature may be KEPT, but "only when the task keeps a measured signal beyond
     the unit, the period and the place". Here the state and date alone rank "Other" at ROC AUC 0.77-0.80 against
     0.78-0.82 on all inputs: almost no signal beyond unit/period/place, so the amendment's condition fails and the
     drop follows it. The convention also appears only at the test era (0.6% -> 18-28%), which noaa (spread 7-91%
     across the whole history) did not have. Both facts set the case apart.
   - Citation: "Other causes" is not "no event mixed with not recorded" (LEAK-25's mechanism); it is a class-specific
     recording convention by unit (LEAK-13 family) handled by the reasoning of the LEAK-25 2026-11-02 amendment. Cite
     LEAK-13 plus "by analogy to the LEAK-25 amendment of 2026-11-02 (noaa_storm_events_damage)" in the issue and notes.
   - Follow noaa's USE-3 point: the population sentence in task_summary must say that the test windows lose 25-35% of
     their labelled fires to the dropped class (noaa: "events with a damage entry").
2. Issue 2, full history across the 2020-2021 break (builder: a). CONSISTENT, with a reason (SPLIT-14 Must bars c).
   - Precedents that cut the history at a break: chicago_traffic_crashes (2026-11-04, training from citywide coverage,
     SPLIT-20), aeolus (2026-10-12, from 2023). Precedents that kept with a note: chile_school_dropout_mineduc (COVID
     years), noaa_afsc_bottom_trawl_survey_cpue (tow era on the training side only), chicago 2023Q4 step (2026-11-05).
     The distinguishing fact for keeping: after the break there is too little history (option c gives 38.5% for the
     oldest window, under SPLIT-14), and Short mapped the old systems' causes to the 2020 standard; chicago's cut
     removed an incomplete population, not a recording system. Holds.
   - Missing option for the curator (SPLIT-20 asks for "a recent stretch ... and say why"): a later start that still
     meets SPLIT-14 (e.g. 2010 or 2015), a middle path like aeolus. Should be listed as an option even if not chosen.
   - SPLIT-21 respected: the recommendation is not taken from test-window scores.
3. Issue 3, reporting fields kept (builder: a). CONSISTENT. noaa_storm_events_damage kept the reporting office as a
   feature; LEAK-13 cases (hepatitis_c_prediction, gallstone_disease) drop a column only when it is a one-class
   artefact, which these fields are not. Not deciding from the untuned-LightGBM gain follows SPLIT-21/EV-6.
4. Issue 4, map service instead of the DOI archive (builder: a). CONSISTENT with PROV-9 practice (count assert, revisit
   note); no contrary precedent found.
Other calls: ICS-209/MTBS-only records dropped by source system (a rule that does not read the label) follows the
LEAK-25 amendment of 2026-10-21 (caracas_cervical_cancer, account_debt_south_africa). Log loss fallback (MET-1/5)
follows the usual fallback. Codes categorical (CLEAN-14) consistent.

No reflection prompts needed: no departure without a reason.
```

</details>

<details><summary>Advocate: fpa_fod_wildfire_cause</summary>

```text
Advocate, opening brief: fpa_fod_wildfire_cause (folder fpa_fod_wildfire_cause_1m), 2026-11-09
Position: ship as defined (issues 1-4 at option a), plus documentation edits that need no decision.

1. No leak survives, and every check that could fail was run (P4, LEAK-10/LEAK-16..20, Must).
   Evidence: claim auditor finds no refuted claim. 12 features, all known at discovery. 0 exact copies across the split on 3/3 windows.
   No containment before discovery. Missing flags alone reach ROC AUC 0.513 at most. Task gamer: the best exploit
   (counts over all rows) gains 0.016-0.021 log loss, and the rest are within noise (0.006-0.011). Outranks: any
   "leakage" objection. This is a Must, and it is measured as met.

2. Dropping "Other causes" is right and follows precedent (P4, LEAK-13 plus the LEAK-25 amendment of 2026-11-02, Must).
   Evidence: "Other" went from 0.6% of fires to 18-28% after 2021. The state and the date alone rank it at AUC 0.77-0.80, against 0.78-0.82 on all inputs.
   noaa's condition for keeping a recording convention (signal beyond unit, period and place) fails here. Column, domain and precedent agents all agree.
   Real problem conceded: citation and population wording. Mildest fix, no decision needed: cite LEAK-13 with the noaa analogy, and
   add the population sentence ("test windows lose 25-35% of their labelled fires to the dropped class").

3. The split is right. The reporting break is a Should, and it cannot outrank SPLIT-14 (Must) (SPLIT-1, SPLIT-13, SPLIT-14, SPLIT-20).
   Evidence: train max date < test start on every window. Units are known entities (96-100% seen), which fits the use. A cut to 2020 leaves 38.5%
   for the oldest window, under SPLIT-14's floor, and scores worse in 2022 (1.437 vs 1.353). Recent-only training helps 0.01-0.08,
   but the shipped train side holds those years and the date is a feature. That is a modelling choice, not a broken split
   (split auditor, gamer: "honest, a deployed model may choose its own window"). Also, test = InFORM is the system agencies
   report in today, so the shift is the deployment's own shift (domain, split auditor).
   Fix on the remedy ladder: note, not cut. Put the split auditor's and gamer's numbers into splits_comment. Add the later-start option
   (2010/2015) to issue 2 for completeness (precedent checker). The recommendation stays (a).

4. Clear, stable value over baselines (P6, TP-1..9).
   Evidence: linear 1.449 vs dummy 1.884, which is 23.1% skill, SE 0.017-0.024, better on 3/3 windows. The smallest class has 279 test rows per window.
   1.88M real labelled fires make a large multiclass environmental task, and the gap is filled (builder's weighing).

5. The metric fits the decision (P6, MET-1, MET-5..MET-8).
   Evidence: the domain practitioner attributes causes by summing class probabilities over undetermined fires, so a strictly proper rule
   on the full distribution is what they would select by. The papers report several accuracies, with no threshold or cost (claim auditor
   re-checked Pourmohamad 2025). Fallback log loss holds. No agent disputes it.

6. The use case is real and its fit is honestly "approximate" (P3, USE-1, USE-3, USE-5, USE-6, USE-8).
   Evidence: the source's authors pose cause attribution (Short 2014, Pourmohamad 2025). One row is one report is one decision. Reporting
   fields are "who I am" (USE-6), and the domain, column, split and precedent agents all keep them (issue 3 (a)). The untuned-LightGBM
   gain from dropping them is not a basis to decide (EV-6, SPLIT-21).
   Real problems conceded: labels come only from determined fires (selection), and lightning and weather inputs are missing. Both are properties of the source. They are
   already in or belong in fit_reason. Mildest fix: name the missing lightning/weather covariates and the dropped
   undetermined pool in the notes (blind reviewer 2, domain 1/3). This is "approximate" under USE-8, not an exclusion.

7. The remaining concerns are documentation, not validity (P4, LEAK-13/LEAK-14/LEAK-24, Should/Could).
   - LEAK-24: undetermined alone rises 15.0% -> 28.8%, but there is no within-year fall-off (2024 Q4 < Q3), so there is no censoring signature.
     Fix: add the per-year and per-quarter shares to the note.
   - Hour missingness by class is 2.8-21.5%. The flag gives no gain (builder, gamer: hour_na 1.4613 = baseline). Fix: cite the shares.
   - fips_code missingness is 13-90% by cause in federal records only, and 0-7% in test years. Fix: a note. Optionally check it within agency.
   - owner_descr/hour missingness falls over time (blind reviewer). That is the same system break as point 3, and it is noted, not cut.
   - Record name says "6th edition 1992-2020". Fix at step 8.
   These are independent failures, not conflicts: none blocks a Must, and each has a no-decision remedy.
```

</details>

<details><summary>Critic: fpa_fod_wildfire_cause</summary>

```text
Critic, opening brief: fpa_fod_wildfire_cause (folder fpa_fod_wildfire_cause_1m), 2026-11-09
Verdict: ship only after changes 1-4 (definition text and the curator's options); no point calls for exclusion.
No panel agent found a Must that fails, so none of this is a case for exclusion.

1. The labelled population is cut hard and the task text does not say so (P3, USE-5/USE-8 Must; USE-3 population).
   Problem: the test windows lose 25-35% of their labelled fires to the dropped "Other causes" (claim auditor 34.6/27.6/25.3%,
   2022-24), and undetermined fires are another 22-29% of each year (claim auditor: 15.0% in 2021 -> 28.8% 2023). task_summary.row
   says only "with a named cause"; changes names the drop but not its size. Effect: a reader takes the score for "US fires",
   while it is about half of each test year, skewed towards investigated classes (domain: arson/equipment overstated).
   Remedy: add the 25-35% and the undetermined share to the population sentence (precedent noaa_storm_events_damage, as the
   precedent checker asks).

2. Issue 1 cites the wrong mechanism (LEAK-13 Must, LEAK-25 by analogy). "Other causes" is a unit recording convention,
   not "no event mixed with not recorded" (precedent checker). Effect: the precedent set drifts if LEAK-25 is cited bare.
   Remedy: cite LEAK-13 plus the 2026-11-02 LEAK-25 amendment (noaa) and its failed condition (state+date AUC 0.77-0.80 vs
   0.78-0.82 all inputs) in the issue and the note.

3. Issue 2 leaves out the option SPLIT-20 asks for (SPLIT-20 Should, SPLIT-14 Must). Only "from 1992", "cut at 2020",
   "from 2020" are offered; the last fails SPLIT-14. A later start (2005/2010/2015) that meets SPLIT-14 is missing. Evidence:
   split auditor, since-2016 history beats the shipped history by 0.01-0.08 on 3/3 years (1.302/1.378/1.339 vs 1.363/1.461/
   1.353); gamer, last-10-years +0.055 on 3/3; blind reviewer independently proposes 2005+ (owner missing 37-64% before 2021,
   ~0% after; hour missing 30-60% in the 1990s). Also the random 1M sample puts 92-97% of training in pre-InFORM systems.
   Remedy: add option (d) a later start (or latest-1M sample) to issue 2 with these numbers, and put them in
   splits_comment whichever option is chosen (SPLIT-21: decide on the reason, not the test score).

4. "Who reports" carries most of the signal (USE-6, LEAK-13; issue 3). nwcg_reporting_unit_id alone 1.481 vs linear 1.449
   (domain, builder); untuned LightGBM better without the reporting fields in 3/3 years (0.029-0.125). Older systems never code
   some classes (GA, MS, SC). The linear family was never fit without them (claim auditor: untested). Effect: the benchmark may
   rank models on unit-level label conventions learned from systems absent at test time. Remedy: keep (a) but run the linear
   probe without source_system/source_system_type before the curator decides; if it gains, offer (b) as recommended.

5. LEAK-24 note reads too reassuring (LEAK-24, Should). It cites only undetermined+Other combined (49.1/48.4/46.7%); the
   undetermined share alone nearly doubled 2021->2023 (claim auditor). Quarterly check shows no censoring, so the conclusion
   holds. Remedy: add the undetermined-alone shares and the quarterly 2024 numbers to the note.

6. Missing-by-class patterns not documented (LEAK-13/LEAK-39 Could, quality). Hour missing 2.8% (Natural) to 21.5% (Smoking),
   within-state AUC 0.59 (claim auditor); fips_code missing 13-90% by cause in federal records (column auditor). No gain shown,
   so no change to data. Remedy: a note per column with the shares. Quality only, not a reason to exclude.

7. Record `name` still says 6th edition 1992-2020 (builder, claim auditor). Remedy: fix at step 8. Also name the absent
   lightning/weather inputs as a gap of the source in fit_reason (domain).

Dropped: gamer exploits (<=0.021, near noise); copies, splits, metric (all held).
```

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

Inputs for the gap: NIFC's public InFORM fire occurrence layer as read on 2026-12-04 (616,403 records, with `CreatedOnDateTime`, `ModifiedOnDateTime` and `CreatedBySystem`) and the WFIGS copy of IRWIN, the same ones issue 10 used; the devil's advocate's model and rebuild reused.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-1 holds. USE-1 holds, fit approximate (USE-8). LEAK-10 fixed (as before). LEAK-13 triggered, fixed
  ("Other causes" out) and kept with notes (hour, county, owner missingness by cause): marker missing, add it.
  LEAK-9: a known evaluation-level channel (same-day counts over test rows), protocol line kept, text rewritten.
  LEAK-18 holds (copies are separate fires, measured). SPLIT-14, SPLIT-15, SPLIT-20 hold.
  SPLIT-10 (Must): the 3-month gap's premise falls on the data (issue 11, for the curator).
Value: TP no flags (linear 21% better than class shares).
Quality: `source_reporting_unit` codes shared across states kept as published (note corrected).
Weighed: size +, source +, use case 0, risk - (half of each test year named; reporting break).
For the curator: issue 11, which delay the gap follows (SPLIT-10).
```

**Facts settled by experiment**

**(a) The gap: is "cause set at filing" for fires with no approval step supported on the data?**

Partly, and the part that matters goes the other way. For the kept fires linked to InFORM/IRWIN by their unique fire
identifier and **without** an approval date (the state and local reports, 66-74% of each year):

| Fires discovered | Linked, no approval date | Record never edited after creation | Created (filed in the national system) after discovery: median | within 92 d | within 365 d | p90 | Created by `BulkUpload` |
|---|---|---|---|---|---|---|---|
| 2021 | 27,226 | 94.3% | 489 d | 6.5% | 23.1% | 620 d | 25,279 (93%) |
| 2022 | 37,993 | 97.4% | 317 d | 9.4% | 63.2% | 663 d | 36,255 (95%) |
| 2023 | 26,460 | 89.6% | 252 d | 26.6% | 81.9% | 481 d | 22,277 (84%) |
| *with an approval date, for comparison* | 11,428-12,315 | 3.8-33.9% | 1 d | 97-99% | ~100% | 4-10 d | <2% |

* "Cause set at filing" holds: 90-97% of these records were never edited after they were created, so the cause they
  carry is the one they were filed with.
* But filing in the national record is late: state reports enter InFORM in yearly bulk uploads a median 8 to 16
  months after discovery (the NASF state reports). The certified federal reports, by contrast, are created within a
  day and carry their cause by approval (median 67-78 days). The delay of the pool is therefore **longer** for the
  no-approval fires, not shorter: the advocate's premise ("the delay over the kept pool is much shorter than the
  certified quantiles") is refuted for the national record.
* Per window, the training fires (3-month gap, as shipped) whose record did not exist in the national system at the
  window's start:

| Window | Train side (b) | Approved after window start | No approval date, created after window start | of the last 9 months' train fires | Variant e3: drop approved-after | Variant f: drop approved-after or created-after |
|---|---|---|---|---|---|---|
| 2022 | 947,588 | 2,934 | 21,417 | 21,417 of 37,732 (57%) | 944,654 (86.3%) | 923,237 (84.3%) |
| 2023 | 995,061 | 2,063 | 31,349 | 27,726 of 41,567 (67%) | 992,998 (90.7%) | 961,649 (87.8%) |
| 2024 | 1,039,980 | 2,401 | 23,441 | 15,339 of 36,876 (42%) | 1,037,579 (94.8%) | 1,014,138 (92.6%) |

  (Shares of the 1,094,742 kept fires; all far above SPLIT-14's floor. My "approved after" counts all train fires,
  including older fires approved late; the record's 2,724 / 1,826 / 1,871 count only the last 12 months.)
* What the late-filed fires are: debris burning 45-51% and arson 12-16% against 38-43% and 9-10% of the last 9
  months; natural 5-7% against 17-18%. States: NC, CO, CA, GA, TX, FL, IN, KS lead.
* Caveats: (1) the 2022 window's 2021 fires came through IRWIN; WFIGS does not serve all IRWIN records, so some may
  have existed in IRWIN before their InFORM creation; the 2023 and 2024 windows (InFORM-era fires) are clean.
  (2) `CreatedOnDateTime` is the creation of the record now served; a deleted and re-uploaded record would show its
  re-upload date. The yearly pattern and the never-edited share fit annual state submissions, not re-uploads.
  (3) A state agency holds its own reports at filing; the national record is late, the state's is not.
* Scores (LightGBM as the devil's advocate's, newest million, 2 seeds): the approval-only variant changes nothing
  (-0.001 to +0.003); dropping the late-filed fires too costs +0.010 to +0.059 (table under issue 11).
  SPLIT-10 holds "whatever a measurement shows"; the scores only say what each variant costs.

**(b) The 2,030 exact duplicates: double reports or separate same-point fires?**

Separate fires. Rows equal in every kept input and the cause: 3,615 rows in 1,585 groups (2,030 surplus).

| Within a group, equal across all rows | Share of groups |
|---|---|
| final fire size | 26.5% |
| fire name | 57.9% |
| local fire report id | 75.5% |
| local incident id | 32.4% |
| containment date | 96.2% |
| `fpa_id` | 0% |

* 1,475 groups (93%) differ in size, name or local report id. Of the 110 groups equal in all three, 95.5% have no name
  and 100% no local report id in any row (agreement of blanks); only 5 groups (7 surplus rows) agree on a name or id
  that is present. Most copies are ST-NASF state records of 2005-2013; no test-year group (51) agrees in all three.
* LEAK-18 "plausible repeats: keep them and say so" holds; the critic's own condition for conceding is met. Not an
  issue; the note's numbers go into the text fixes.

**(c) The same-day-count exploit and the protocol line**

* Task gamer: counts of the other test-window fires on the same day (unit, 0.1 and 1 degree cells, state, nation),
  including fires discovered later that day or without an hour, the next 7 days and later fires at the same point:
  0.0160-0.0164 log loss per split over an honest model with causal counts (1.2332 to 1.2171), 0.016-0.023 on a plain
  baseline; run-to-run noise about 0.001. Devil's advocate: the point count the note names gains +0.002 (2022) /
  -0.007 (2024), not +0.016 to +0.021.
* Rule: LEAK-9 (Should, amended 2026-11-29): an evaluation-level leak where a model reads other test rows, fixed by
  the protocol line the benchmark checks, not in the data. Not SPLIT-9/10 (those govern training labels, not
  participant features). Definition: the curation note "counts computed over all rows ... A participant uses
  past-only counts, and same-day counts only of the fires reported so far" (review issue 7, a). Known: the
  mechanism and the protocol's rule are the ones issue 7 accepted, and the total size (0.016-0.023) matches the
  recorded 0.016-0.021; what changed is which counts carry it and the "near the noise" reading. No data change removes
  it short of coarsening the date (CLEAN-1). Ruling: **a text fix, no new issue**: rewrite the measured sentence
  (features, 0.016, noise ~0.001), keep the protocol rule.
* The gamer's other finding (training ends 30 September; no gap 0.001-0.005 better) is SPLIT-10's cost, not an
  exploit; issue 11.

**Per past decision**

| # | Decision | Ruling | One line |
|---|---|---|---|
| 10 | 3-month gap (b) | **falls (as reasoned)** | the stated delay covers the 23-28% certified reports; the rest reach the national record a median 8-16 months after discovery (InFORM creation dates), so b trains on 21-31k fires per window not on record at the refit. Issue 11. |
| 1 | 2005 start (d) | stands | rests on SPLIT-20 (1990s collection break); DA reran 3 seeds, direction holds (medians +0.011/+0.003/+0.013), size noisy: text fix. |
| 5 | newest million default | stands | 1.3004 vs 1.3015 on all 2024 train rows (DA). |
| 2 | "Other causes" out | stands | state+date AUC 0.774-0.802 vs all inputs (DA); LEAK-13. |
| 3 | five reporting fields kept | stands | USE-6 (Must); bar "hurts every model" met in 2022 only (linear prefers keeping in 2024): text fix on the evidence. Both sides agree. |
| 4 | map-service download | stands | 2,661,383 rows, objectid unique (DA, claim auditor). |
| 6 | test windows 2022-2024 | stands | 100% InFORM in each (DA). |
| 7 | protocol line, data unchanged | stands | same mechanism and total size; text rewritten (c). |
| 8 | hour kept with gaps | stands | dropping it worse in 6/6 (+0.000..+0.036, DA). |
| 9 | county kept with gaps | stands | fill gain mean -0.005, within seed spread; reason corrected (text fix, CC line). |
| H | one-year windows | stands | warning to accept (change below). |
| metric | log loss fallback | stands | no source metric; domain practitioner agrees. |

Reflection on issue 10: evidence missing. The release has no approval date and issue 10 measured the delay only for
the certified reports; the creation date of the state records sat in the same InFORM snapshot but was not read, and
"no approval step" was taken to mean "no delay". The first panel, the precedent checker and both debaters assumed the
same; the critic asked for exactly this test.

**Changes to make now (no decision needed)**

1. Add `Class-dependent Recording` to `decision_markers`, one note (hour missing 2.8% Natural to 21.5% Smoking in the
   test years; owner and county gaps by cause in training; older state systems never coding power lines, fireworks,
   firearms). LEAK-13 with the marker rule; precedent chicago_traffic_crashes. Both sides agree.
2. Accept `time_newest_period_short` in `accepted_check_warnings` with the reason: December 2024 48.6 kept fires/day
   vs a median of 48.5 over Decembers 2005-2023 (19.2-127.3); undetermined share 27.9% (2023: 33.0%), flat by month;
   the second half of December thinner (30.6 vs 67.9/day, ratio 0.45, just below earlier Decembers' 0.49-2.17) with
   no rise of the undetermined share (29.3% vs 27.2%). The Horizon asked accept yes/no and the `ok` kept it as
   implemented without answering; the rule on a seasonal low asks for the acceptance with the numbers. Both sides
   agree; the main session may prefer to put it to the curator as a one-line confirmation.
3. The text fixes in `text_fixes.md` (seed spread, issue 9 and 3 reasons, protocol line, `source_reporting_unit` 205
   codes / 313,185 rows, copies, small counts).

**Issues for the curator**

**Issue 11. Which delay does the gap follow: the certified reports' approval (3 months, as now), each fire's own arrival in the national record, or a longer fixed gap?**

* **Problem:** SPLIT-10 keeps out of training the fires whose cause was not known at the window's start. The 3-month
  gap was set on the approval delays of the certified (federal) reports, taking the state and local reports, which
  have no approval step, as known at filing. Those reports reach the national record (InFORM) in yearly bulk
  uploads a median 8-16 months after discovery, so each shipped train side holds 21,417 / 31,349 / 23,441 fires
  (42-67% of its last nine months) that a national refit on 1 January did not have.
* **Reopens:** issue 10, b (3-month gap), Andrej, 2026-12-04.
* **Each side:** advocate: SPLIT-10 asks for the delay of the pool, and three quarters of fires have no step after
  filing; precedents had a delay on every row. Critic: the "no approval step" fact was never measured; asked for the
  e-variant or the fact shown. Measured now: the fact holds for the cause (never edited) but not for the record's
  arrival.
* **Weighing left to the curator:** whose records a refit reads. The definition's split comment frames a national
  refit ("learns only causes already reported"); under it, b breaks SPLIT-10 (Must). If the actor is a state agency
  reading its own reports, the state fires are known at filing and b stands on its approval reason.
* **Options:**

  | | Option | Train sides 2022 / 2023 / 2024 | Pro | Con |
  |---|---|---|---|---|
  | a | 3 months (implemented) | 947,588 / 995,061 / 1,039,980 | no second source | 21-31k fires per window not on the national record at the refit; the reason (median approval) covers a quarter of fires |
  | b | per-fire known date: approval date where certified, the record's InFORM creation date otherwise, 3 months for unlinked fires | 923,237 / 961,649 / 1,014,138 (84.3 / 87.8 / 92.6%) | follows SPLIT-10's "train only on rows whose outcome is known by the window's start" row by row | second, live source (snapshot date in `download_description`); the 2022 window's IRWIN-era creation dates may be late; leans out debris burning and arson of the state systems |
  | c | approval date where certified, 3 months elsewhere (the e-variant) | 944,654 / 992,998 / 1,037,579 | fixes the certified tail exactly | leaves the state bulk-upload delay in |
  | d | a fixed gap covering the filing delay (about 18 months for 90%) | not counted | no second source | drops most of the interagency years the test windows are written in; 12 months covers only 63-82% |

* **Scores:** LightGBM (the devil's advocate's configuration), newest million, 2 seeds; log
  loss, seeds in brackets; seed spread of this model 0.009-0.027.

  | Window | a: 3 months (implemented) | c: + approved-after out | b: + created-after out |
  |---|---|---|---|
  | 2022 | 1.3222 (1.3176 / 1.3268) | 1.3238 (+0.002) | 1.3814 (+0.059) |
  | 2023 | 1.3957 (1.4066 / 1.3848) | 1.3944 (-0.001) | 1.4053 (+0.010) |
  | 2024 | 1.3031 (1.3110 / 1.2952) | 1.3065 (+0.003) | 1.3381 (+0.035) |

  c is noise; b costs 0.010-0.059, above the seed spread in 2022 and 2024: the late-filed state fires are the
  newest debris-burning and arson fires of the states the test years hold. SPLIT-10 says the gap holds whatever a
  measurement shows, so the cost informs, it does not decide; it does say the shipped scores lean on fires a national
  refit would not have had.
* **Recommendation:** b, if the curator reads the refit as national (as the splits comment does): it is the rule's
  own remedy and keeps every window far above the floor. a stays defensible only with the actor stated as the state
  agency holding its own reports, written in the splits comment.
* **Reflection:** evidence missing (above).
* **Notes for the AI:** on b, add the InFORM layer (fields `UniqueFireIdentifier`, `FinalFireReportApprovedDate`,
  `CreatedOnDateTime`) as issue 10's notes describe for e, and `label_known_on` = approval date, else creation date,
  else discovery + 3 months; recount train sides, rerun `check.sh` and `dataset windows`.

**Not issues**

* `source_reporting_unit` keyed by state: no measured gain, `state` ships beside it; CLEAN-2 and minimal
  preprocessing favour the code as published. Note corrected (text fix).
* Undetermined fires out / scored vs served population: already `fit = approximate` (USE-8); wording only.
* Training-only missingness drift, smoking drift: notes.

**Consistency with precedent**

* Gap: fugaku, sorel, sf_permit, noaa set the gap to the label's full or 90% delay; option b here does the same per
  row, as SPLIT-10's "train only on rows whose outcome is known" allows. a departs from them unless the actor is
  stated as the state agency.
* Marker: chicago_traffic_crashes carries `Class-dependent Recording` on the same footing.
* Copies kept: ai4d_lab_tanzania_tourism (LEAK-18, distinct units shown by differing fields).
* Protocol line: medical_facility_operational_data, loan_default_prediction_imperial_college (LEAK-9 cases).

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict: the dataset holds. No decision falls. Two decisions are weakened (issue 3's linear evidence, issue 9's
reason); one bookkeeping gap is confirmed (the unaccepted warning).**

**Part 1: overlooked problems**

1. **Seed noise is as large as most of the cited score differences (confirmed, method).** The same configuration
   differs by 0.009-0.027 log loss between three seeds (2023 shipped: 1.3848 / 1.4066 / 1.4113); one 1992-start seed
   blew up to 1.5144. Issues 1, 8 and 9 rest on single-seed gaps of 0.003-0.017. Effect: none of the decisions turns on
   them (each also has a data reason), but the record's "better in 6 of 6" and "3 of 3" read as stronger than they are.
   Reflection: evidence misread; nobody measured the seed spread of the untuned models the issues compared (issue 7
   alone quotes noise 0.006-0.011). Recommendation: note the spread beside the score tables; no data change.
2. **`time_newest_period_short` is still unaccepted, though the rule says to accept a seasonal low with the numbers
   (confirmed, bookkeeping).** Rebuilt: newest 30 days 48.5 kept fires/day vs a median of 146 over earlier 30-day spans
   (check: 49 vs 159). December 2024 has 48.6/day vs a median of 48.5 over Decembers 2005-2023 (range 19.2-127.3). No
   censoring signature: the undetermined share of all December 2024 fires is 27.9% (2023: 33.0%), and by month in 2024
   it is flat (25.9-35.6%, December 27.9%). One thing nobody showed: the second half of December 2024 is thin (30.6/day
   against 67.9 in the first half, ratio 0.45; earlier Decembers 0.49-2.17), within the year-to-year range.
   Options: (a) accept the warning with this reason (`accepted_check_warnings`); (b) leave it live, as now. Recommend (a).
   Reflection: the curator's `ok` kept "as implemented" (not accepted) while the recommendation asked accept yes/no; the
   question was folded into the horizon item and never decided on its own.
3. **The leak probe's 2021+ drift is a reporting-system effect, not censoring (looked; no action).** Smoking falls
   (z -3.4 in each of 2021-2024, flat at 2.1% within the interagency system 2021-2024), because the state systems coded
   it more: within the same states in 2019-2021, Colorado 19.7% (nonfederal) vs 2.2% (interagency), California 7.0% vs
   4.1%. Equipment rises within the interagency system itself (12.8% to 16.2%, 2021-2024): real drift. Neither falls
   only at the end, so no LEAK-24 cut. Already covered by `fit_reason` and the kept reporting fields; the drift note
   could name smoking as a system effect.

Looked and sound: the row and split counts (match the kit); the interagency share of the test years (100.0% in
2022-2024, 90.6% in 2021, 30.1% in 2020); the newest-million cut (2024 side drops the 39,980 oldest fires, starts
2005-08-05).

**Part 2: decisions**

| # | Decision (Andrej) | Case against | My test | Recorded vs mine | Verdict |
|---|---|---|---|---|---|
| 9 | county kept with gaps, against rec. c (12-03) | gap is training-only (11-13% of train sides, 0% of test), filling helps | LightGBM published / filled from the nearest coded fire in the state / dropped, 3 windows x 2 seeds | fill -0.003..-0.016 (6/6) vs mine -0.017, 0.000, -0.005, +0.000, -0.006, +0.000 (mean -0.005, within seed spread); drop +0.011..+0.033 vs mine -0.015..+0.038 (mixed) | stands; reason weakened |
| 10 | 3-month gap (12-04) | 12 months covers 95-97.5% of approvals; or no gap | train counts; gap 0 / 3 / 12, 3 seeds for 0/3 | 5,906 / 8,043 / 8,055 removed, shares 86.6/90.9/95.0%: reproduced. Gap 3 vs 0: +0.000 / +0.013 / +0.007; gap 12: +0.018 (2022), +0.055 (2024), one seed | stands |
| 1 | 2005 start (12-03) | full history is more data | 1992+ all rows vs shipped, 3 seeds | +0.012 (3/3) vs mine means +0.068 (one blow-up; medians +0.011), +0.003, +0.013; 2010 start +0.012 / -0.013 / +0.008 | stands (direction holds, size noisy) |
| 8 | hour kept with gaps | missingness by cause (2.8% natural, 21.5% smoking) | LightGBM with vs without the hour, 3 windows x 2 seeds | without the hour worse in 6/6: +0.000..+0.036 | stands |
| 5 | newest million is the default sample | all train rows | 2024: newest 1M vs all 1,039,980 since 2005, 3 seeds | 1.3004 vs 1.3015 | stands |
| 2 | "Other causes" out | a real class | Other vs named, LightGBM AUC, state+date vs all inputs | 0.77-0.80 vs 0.78-0.82; mine 0.781/0.774/0.802 vs 0.815/0.802/0.689 | stands |
| 3 | five reporting fields kept | they carry old systems' conventions; LightGBM better without | LightGBM (newest 400k) and logistic regression (newest 200k) with/without the five, 2022 and 2024 | LGB without better: -0.023 (2022), -0.019 (2024). Linear: recorded with-better 3/3; mine 2022 without better (1.3180 vs 1.3313), 2024 with better (1.3295 vs 1.3420; lbfgs not converged) | weakened |
| 4 | map-service download | not the archive | raw count | 2,661,383, objectid unique | stands |
| 6 | test windows 2022-2024 | older windows | interagency share by year | 100% / 100% / 100% | stands |
| 7 | counts over all rows: protocol line | a leak | point count over all rows vs past only, LightGBM | +0.016-0.021 recorded vs mine +0.002 (2022), -0.007 (2024); past only -0.013 (2024) | stands |
| H | one-year windows; warning not accepted | accept the warning | see Part 1, item 2 | | stands; acceptance missing |

**Weakened**

* **Issue 3.** The linear evidence that kept the fields (with-better in all windows) does not reproduce in 2022 with my
  specification (date and hour encoded, one-hot units with min frequency 20): both models then prefer dropping the five
  in 2022, which meets the curator's own bar ("hurts every model") for that window, not for 2024. Options: (a) keep, as
  now: the fields are known at discovery (USE-6); (b) drop the two system fields: the test years are one system, so
  they hold one value there. Recommend (a), with the note that the linear result depends on the specification. Reflection:
  evidence thin (one linear spec, one seed).
* **Issue 9 (reason, not outcome).** "With a temporal split this can't matter" is not literally true: 11-13% of each
  train side lacks the county the test side always has. But the measured cost is within seed noise (mean -0.005), so
  keeping it as published is defensible under minimal preprocessing; a participant can fill it from the point.
  Recommend: keep, and correct the stated reason to "the fill's gain is within the seed spread". The AI's "6 of 6" was
  noise read as signal (Part 1, item 1).

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position: ship after two small changes (accept the December warning; add the `Class-dependent Recording` marker).
Every past decision stands; two reasons need rewording (issues 3 and 9), none needs a data change.**

**Opening brief (strongest first)**

1. **Nothing in the task leaks, and the split is the right one; every fresh angle confirms it.** Claim auditor: no
   validity claim refuted, all counts exact (1,094,742 rows; train 947,588 / 995,061 / 1,039,980; 86.6 / 90.9 / 95.0%;
   0 of 141,248 test fires without a county). Column auditor (full raw table): no post-discovery column kept, no dropped
   column should return. Split auditor: leaf `L-ORDER.windows` walked independently and matches. Task gamer (isolated):
   "hard to game"; formats, row order, copies, prior shift all at noise (about +-0.001); its one exploit (same-day counts
   over test rows, 0.016-0.023) is the known protocol line of issue 7 (recorded +0.016-0.021), so a known exploit at its
   recorded size, not a new one. Blind reviewer: "would benchmark"; its random-split score (1.30 vs 1.61 temporal) shows
   why the forward split is needed. Rules: USE-6 (Must), SPLIT-14 (Must), SPLIT-15, MET-2.

2. **Issue 10 (3-month gap) stands as a weighing call under SPLIT-10's "a gap of about the delay"; the precedent
   checker's 12 months rests on the wrong population.** The 67-78-day median and 95-97.5% at 12 months are delays of the
   *certified* reports only: 23-28% of the last year's fires carry an approval date at all; state and local reports
   (66-74% of fires) have no approval step (0.3-0.7% dated), so their cause is set when the report is filed, close to
   discovery (containment median 0 days; NPS must certify within 10 days of "out"). The delay over the kept pool the
   rule speaks of is therefore much shorter than the certified quantiles. What b leaves in is bounded and measured:
   2,724 / 1,826 / 1,871 fires approved after the window began, 0.2-0.3% of each train side. Precedents (fugaku, sorel,
   noaa, sf_permit) all have a delay that applies to every row; here three quarters of rows have none. Against d: it
   removes the whole year before each window, which holds most of the interagency records the test years are written in
   (2022 training 1.7% interagency vs 5.3% with b), and the devil's advocate measures it +0.018 (2022) / +0.055 (2024)
   worse. That cost is no reason under SPLIT-10 by itself, but SPLIT-10 does not ask for the tail quantile of a
   subgroup. Mildest remedy if the curator wants more coverage: option e's workable variant (approval date where it
   exists, 3 months otherwise; within 2,400 fires of b) or 6 months (c). Write the "no approval step" fact into the
   splits comment as the stated reason the precedent checker asks for.

3. **Issue 1 (2005 start) and issue 5 (newest million) stand, on a data reason, not a score.** Precedent checker:
   SPLIT-20 break in collection (1990s hour/owner gaps) with a non-comparison reason, so SPLIT-21 (Must) is not broken.
   Devil's advocate reproduced the direction (1992+ worse; medians +0.011 / +0.003 / +0.013) and the newest-million
   sample (1.3004 vs 1.3015 on all 2024 train rows). The blind reviewer independently proposed a 2005+ start. Task gamer:
   recent-only is worse (last 3/6/10 years 1.32/1.30/1.30 vs 1.29), so 2005 is not a score-picked cut.

4. **Issues 8 and 9 (hour and county kept with gaps) stand; issue 9's stated reason needs a fix, not the decision.**
   Hour: dropping it is worse in 6/6 (devil's advocate, +0.000..+0.036); its missingness is a reporting fact known at
   discovery (USE-6). County: the gap is training-only (0% of test), filling gains -0.005 on average, within the seed
   spread 0.009-0.027 the devil's advocate measured; CLEAN-2 (Must) leaves imputation to the pipeline. Concede: "a
   temporal split makes it irrelevant" overstates; rewrite to "the fill's gain is within the seed spread". Concede too
   that the record's "6 of 6" / "3 of 3" phrasings read stronger than single-seed gaps allow: add the seed spread beside
   the score tables (text fix).

5. **Issue 3 (five reporting fields kept) stands under USE-6 (Must) and the curator's own bar; the evidence is
   weaker than recorded.** The fields are what the filing unit and system are at discovery (USE-6; domain practitioner:
   "keeping the reporting fields is right"). The curator's bar was "no column dropped for a shift unless it hurts every
   model or leaks". Second round: LightGBM prefers dropping (-0.023 / -0.019; blind reviewer 1.561 vs 1.609 on its
   sample), the linear model prefers keeping in 2024 (1.3295 vs 1.3420), dropping in 2022 with the devil's advocate's
   specification: not "every model", not a leak. Concede that the linear "3/3" is specification-dependent and say so in
   the note. Mildest remedy if the curator wants one: drop only `source_system_type`/`source_system`, which are
   constant in the test years (100% InFORM), never the units.

6. **Concede: the `time_newest_period_short` warning should be accepted, with the numbers.** Three agents agree it is
   a seasonal low: December 2024 48.6 kept fires/day vs a median of 48.5 over Decembers 2005-2023 (range 19.2-127.3);
   undetermined share 27.9% (2023: 33.0%), flat by month; the late-December thinning (ratio 0.45) is inside the earlier
   Decembers' 0.49-2.17. Remedy: `accepted_check_warnings` with this reason. The past decision ("ok" on H) kept the
   horizon; it never decided the acceptance, so this completes it rather than reverses it.

7. **Concede: add the `Class-dependent Recording` marker (LEAK-13 Must; marker rule under LEAK-13 to LEAK-15, LEAK-39,
   LEAK-40, selection.md).** The definition documents cause-dependent recording and keeps part of it with notes: hour
   missing 2.8% (Natural) to 21.5% (Smoking) in the test years, county and owner missingness by cause in training,
   older state systems never coding some causes. The marker is required "also when the artefact is kept"; the
   chicago_traffic_crashes precedent carries it. A record edit, no data change. The other fresh findings need no change:
   `source_reporting_unit` ambiguity across states (column auditor option A: keep as published, `state` and the NWCG
   unit separate the codes for tree models; correct the note's 20 codes / 111,013 rows to the measured 205 codes /
   313,185 rows); exact copies (0.35%, separate fires at one survey-section point, never across a split; LEAK-18 "plausible
   repeats: keep and say so"); the domain practitioner's scored-vs-served gap is already the `fit = approximate` reason
   (USE-8).

**Text fixes (no decision):** owner missing "at most 0.1%" -> 0.3%; "0.6%" Other causes denominator; interagency 6% ->
5.3% and "86-94%" -> 86-95%; "(open to the curator)" left on issue 3 in curation_comments; drift note may name smoking
as a reporting-system effect; seed spread beside score tables.

**Rebuttal (to the critic's brief)**

No new runs; the facts in dispute are not settled by a cheap experiment (when a state fire's cause was entered is not
in the release).

1. **Gap: concede remedy (a), dispute (b) as the default.** Agreed that the "no approval step" fact must be shown or at
   least stated with its evidence in the splits comment; my brief asked the same. Disputed: that failing to show it
   makes 12 months follow. SPLIT-10 (Must) asks for "a gap of about the delay" of the target, inferred "from how the
   target is made"; for 66-74% of the last year's fires no step after filing exists (0.3-0.7% dated), and the precedents
   the critic cites (fugaku, sorel, noaa, sf_permit) have a delay that applies to every row. The quantile of the
   certified subgroup is not the delay of the pool. If the curator reads it otherwise, the e-variant (approval date
   where present, 3 months elsewhere; within 2,400 fires of b) meets SPLIT-10 exactly for the certified fires, at less
   cost to the interagency years than d (2022 training 1.7% interagency). A weighing call: reopen, not falls.
2. **Marker: concede.** Add `Class-dependent Recording` with one note (LEAK-13, marker rule), as in my point 7.
3. **Seed noise, issue 1 and 9 reasons: concede.** Rest issue 1 on SPLIT-20 alone (it already does in the precedent
   checker's reading; the scores are support, SPLIT-21); rewrite issue 9's reason; seed spread beside the tables. No
   decision changes: the critic agrees both stand.
4. **Counts over test rows: concede the text, dispute the framing.** The gamer's gain is stable across splits
   (0.0160-0.0164), so the protocol line should name the features that carry it (same-day counts including later
   fires, next days, later fires at one place) and give ~0.016; the point-count wording is stale (devil's advocate
   +0.002 / -0.007). Disputed: that it is a definition-level leak under SPLIT-9. It needs other test rows at
   prediction time, no column carries it, and no change to the data removes it short of coarsening the date (costs
   real seasonal signal, CLEAN-1). It stays a known `Potential leak, kept on purpose:` protocol note, a text fix.
5. **Issue 3 and `source_reporting_unit`: concede the record text, dispute the changes.** The note's 20 codes /
   111,013 rows must become 205 codes / 313,185 rows (a false count). Issue 3's record should say the bar is met in
   2022 with both models and not in 2024 (linear prefers keeping, 1.3295 vs 1.3420), so not "every model"; the keep
   rests on USE-6 (Must). Keying the unit code by state: disputed under CLEAN-2 (Must, leave encoding to the pipeline)
   and minimal preprocessing; `state` is shipped beside it, the code is the source's, and no one measured a gain from
   the key. Offer it as an option, not a required change.
6. **Warning: concede,** with one correction to my own brief: the late-December ratio 0.45 sits just below the earlier
   Decembers' range (0.49-2.17), not inside it; the undetermined share of that half (29.3% vs 27.2%) shows no
   censoring, so the acceptance reason holds.
7. **Undetermined fires: concede the wording** (name prevention planning as the primary use, USE-8; already the fit
   reason). **Duplicates: concede in part.** LEAK-18 (Should) drops a collection artefact and keeps plausible repeats;
   the definition's note says most copies are separate fires at one survey-section point with different names. The
   mildest fix: drop only rows identical in the raw including fire name and cause (true double reports), keep the
   rest with the existing note and name the placeholder coordinates. Dropping every exact input-and-cause copy would
   remove separate fires (a lightning storm's starts) the use case scores.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship only after changes.** The task is real and nobody found a leaking column, so I do not ask to
exclude it. But one Must (the gap) rests on a quantile the precedents would not accept, one Must's marker is missing,
several recorded reasons rest on gaps smaller than the seed noise, and three bookkeeping items are open.

**Opening brief (most fundamental first)**

**1. The 3-month gap covers the median approval, not the delay (SPLIT-10, Must)**

* Problem: SPLIT-10 keeps out of training the rows whose target becomes known after the window's start. The record's
  own numbers (issue 10): 55-59% of certified reports are approved within 3 months, 79-82% within 6, 95-97.5% within
  12. So 41-45% of certified fires in the last training quarter carry a cause the refit model would not have had;
  even after the gap, 2,724 / 1,826 / 1,871 fires per window were approved only after the window began.
* Precedents (precedent-checker): fugaku_hpc_job_failure_1m (90% within the gap), sorel_malicious_pe (90-day gap at
  93%), sf_permit_time (6 months because 1 month still censored), noaa_storm_events_damage (the full documented
  delay). This dataset departs without a stated reason.
* The floor does not bind: a 12-month gap keeps about 83-92% of kept fires on the train side (SPLIT-14's 50%).
* The devil's advocate found gap 12 scores worse (+0.018 in 2022, +0.055 in 2024, one seed). SPLIT-10 says it holds
  "whatever a measurement shows", and one seed is inside the spread of point 3.
* The one argument for 3 months is that 72-77% of fires (state/local, no approval step) get their cause at filing.
  That would make the delay over all kept fires short, but nobody showed it on the data.
* Remedy, mildest first: (a) show that fact (for example the cause share of fires without an approval date by time
  since discovery, or the approval quantiles weighted by the share that needs approval) and write it in the splits
  comment; (b) if it cannot be shown, a 12-month gap (or 6 months with the reason).

**2. `Class-dependent Recording` marker missing though LEAK-13 applies (LEAK-13 / LEAK-39, Must; marker rule)**

* The definition cites LEAK-13 and keeps cause-dependent recording with notes. In the test years, the hour is
  missing 2.8% for Natural and 21.5% for Smoking (claim auditor, exact). In training, owner is missing 51% for
  Smoking and 1.9% for Firearms, and county 46% for Fireworks (column auditor). Firearms are coded 13 times in
  105,317 ST-NASF fires and 325 times in 21,348 DOI-WFMI fires (blind reviewer).
* The marker text covers datasets where the artefact is "fixed, kept with a note or still open"; chicago_traffic_crashes
  carries it on the same footing. This record has none and no reason why (precedent-checker).
* Remedy: add `Class-dependent Recording` to `decision_markers` with a once-per-dataset note naming the hour's test-year
  missingness by cause and the training-only owner/county gaps.

**3. Seed noise is as large as the gaps that back issues 1, 8 and 9; issue 9's reason is wrong (SPLIT-21, Must; evidence)**

* The same configuration varies by 0.009-0.027 log loss across three seeds (2023 shipped: 1.3848 / 1.4066 / 1.4113).
  One 1992-start seed blew up to 1.5144 (devil's advocate). Issues 1, 8 and 9 quote single-seed gaps of 0.003-0.017,
  and the record reads them as "better in 6 of 6" and "3 of 3".
* Issue 1 (2005 start): reproduced at +0.003 to +0.013 (medians), and the 2010 start is mixed (+0.012 / -0.013 /
  +0.008). SPLIT-21 forbids deciding the history from a few-window comparison anyway. The decision stands only on its
  SPLIT-20 reason (the 1990s collection break), so the record should say that and nothing more.
* Issue 9 (county kept with gaps): the recorded reason "with a temporal split this can't matter" is false. 11-13% of
  each train side lacks the county, and the test side always has it. The fill gain the AI called "6 of 6" re-measures
  at mean -0.005, inside the seed spread. The keep can stand under minimal preprocessing, but on the true reason.
* Remedy: put the seed spread beside every score table in the record. Rewrite issue 9's reason ("training-only gap;
  the fill's gain is within the seed spread"). Rest issue 1 on SPLIT-20 alone.

**4. Counting other test-window fires on the same and next days beats the task by ~0.016; the protocol line understates it (SPLIT-9 / LEAK spirit; USE-6)**

* Task gamer: counts of all same-day fires (unit, 0.1 and 1 degree cell, state, nation), including fires discovered
  later that day, the next 7 days and later fires at the same coordinate, gain 0.0160-0.0164 per split over an
  honest model with causal counts, and 0.016-0.023 on the plain baseline. The gamer's noise is about ±0.001, so this
  is not "near the noise". A deployed model has none of these counts.
* The definition's protocol line names only point counts over all rows (+0.016-0.021) and unit-day counts
  (+0.002-0.013), "near the noise of 0.006-0.011". The devil's advocate now finds the point count at +0.002 / -0.007,
  so the old line points at the wrong feature and misstates the size.
* No column drop removes this. Coarsening the date to a week would cost real seasonal signal.
* Remedy: rewrite the protocol line. Features built from other test rows' dates (same day, later the same day, next
  days, later fires at the same place) are off-limits; causal counts from earlier rows are allowed. State the measured
  ~0.016.

**5. Issue 3 weakened, and `source_reporting_unit` has more than one meaning in 29% of rows (USE-6 vs curator's bar; CLEAN-1, Should)**

* Issue 3 was kept on "no column dropped for a shift unless it hurts every model". In 2022 both models now prefer
  dropping the five fields: LightGBM -0.023, logistic regression 1.3180 vs 1.3313 (devil's advocate). The blind
  reviewer, unanchored, finds the same direction (1.561 without vs 1.609 with, three windows, 200k sample). The bar is
  met in 2022, not in 2024. The recorded linear evidence ("with better in 3/3") does not reproduce.
* `source_reporting_unit`: 205 codes occur in more than one state (313,185 rows, 29% of the kept frame), 337 codes
  carry more than one unit name, and 18 map to more than one NWCG unit (column auditor). The note in
  `curation_comments` says 20 codes and 111,013 records. A numeric fire-department code such as "0304" is a different
  unit in each state.
* Remedy: (a) correct the note's numbers (required, a false claim); (b) key the code by state ("CO:0304"), the
  mildest change that gives the column one meaning (column auditor's B); (c) on issue 3, either keep with the record
  saying the curator's bar is met in 2022 and why that does not decide it (USE-6: known at discovery), or drop the two
  system fields, which hold one value in the test years.

**6. `time_newest_period_short` still unaccepted (bookkeeping; check acceptance rule)**

* Four agents agree it is a seasonal low: December 2024 has 48.6 kept fires a day against a median of 48.5 over
  Decembers 2005-2023, and no censoring signature (undetermined share 27.9% vs 33.0% in 2023). The horizon decision
  folded the question in and never answered it. The record states "no accepted warnings".
* Remedy: add it to `accepted_check_warnings` with this reason. Note the thin second half of December 2024 (30.6
  against 67.9 a day, a ratio of 0.45, just below the 0.49-2.17 range of earlier Decembers; not a censoring signature, since the undetermined share does not rise).

**7. Undetermined fires removed, and duplicate reports kept (USE-8, Must; LEAK-18, Should)**

* Undetermined fires: the removal is documented (689,382, 25.9%, curation comments and `fit_reason`), so the blind
  reviewer's fix is already in. What stays open is the domain practitioner's point: the scored population (fires with
  a determined cause, more often lightning and federal) is not the population served. That belongs in `fit_reason`,
  where it is, but the use case should name prevention planning as the primary use, because investigator triage is
  scored on fires the triage would never see.
* Duplicates: 2,030 exact duplicate rows and 3,826 rows sharing every input in 1,688 groups, 108 of them with two
  causes (claim auditor). The blind reviewer finds placeholder coordinates (one repeated 20 times) and quotes the
  source: "the onus is then on the user to check for and purge redundant records of the same fire". They never cross
  the split (date is an input and the gap separates the sides), so the scores are not inflated across sides. But
  LEAK-18 asks to drop a collection artefact and give the share, and within a test window a duplicate is scored twice.
* Remedy: drop exact duplicates (all inputs and cause equal), giving the share (0.2%). Keep conflicting pairs with
  the existing LEAK-18 note. Name the placeholder coordinates in a note.

**What I do not argue**

* Exclusion: no Must here is unfixable. The task is real, large, and nobody found a post-discovery column.
* "Other causes" out (issue 2), the map-service download (4), the test windows 2022-2024 (6), the newest-million
  default (5) and the metric: these stand on the evidence (devil's advocate, precedent-checker).
* Training-only missingness drift (column auditor's problem 2) and the reporting-system drift of smoking: notes at
  most, already present.

**Rebuttal (to the advocate's brief)**

Conceded:

* **Advocate 3 (2005 start, newest million).** The decision stands on SPLIT-20 (the 1990s collection break), not on a
  score, and the blind reviewer chose 2005 on its own. My remaining ask is a text fix: the record should cite SPLIT-20
  as the reason and treat the score gaps as supporting, with the seed spread beside them.
* **Advocate 4 (hour and county).** Agreed on both: keep both columns, rewrite issue 9's reason, put the seed spread
  beside the tables. This is my point 3; we no longer differ.
* **Advocate 5 (issue 3).** The bar is "hurts every model". The linear model prefers keeping the fields in 2024, so
  the bar is not met, and the fields are known at discovery (USE-6, Must). I drop my option of dropping them. The
  note must say that the linear evidence depends on the specification and that both models prefer dropping in 2022.
* **Advocate 6 and 7.** Agreed: accept `time_newest_period_short` with the numbers, and add
  `Class-dependent Recording`.
* **`source_reporting_unit`.** Option A (keep as published, `state` and the NWCG unit separate the codes) is defensible
  under minimal preprocessing. The required part is correcting the note from 20 codes / 111,013 rows to 205 codes /
  313,185 rows, because the current note is a false claim. Keying the code by state stays an option for the curator.
* **Scored vs served population.** Already the `fit = approximate` reason (USE-8). I keep only the wording suggestion:
  name prevention planning as the primary use.

Disputed:

* **Advocate 1: "the gamer's exploit is the known protocol line at its recorded size."** Not so. The line in
  `curation_comments` names counts at the same point (+0.016-0.021) and per unit per day (+0.002-0.013), and calls them
  "near the noise of 0.006-0.011". This round the point count re-measures at +0.002 / -0.007 (devil's advocate). The
  0.016 gain comes from same-day counts at every level (cell, state, nation), from fires discovered later the same
  day, and from the next 7 days. The gamer's noise is about ±0.001, so the gain is roughly 15 times the noise, not
  near it. The mechanism, test rows informing test rows, is the one issue 7 covered, so the decision stands. But the
  protocol line names the wrong feature and the wrong size, and a participant reading it would not know that same-day
  counts across test rows are off-limits. The line has to be rewritten (SPLIT-9's train-as-deployed reasoning applied
  to participant features).
* **Advocate 2: the 3-month gap.** I concede part of it:
  * The precedents' delay applied to every row.
  * The delay here applies to the 23-28% of fires with an approval step.
  * The residue after the gap is small (2,724 / 1,826 / 1,871 fires, 0.2-0.3% of each train side).
  * So I withdraw the 12-month demand.

  The core of my point 1 still holds: the fact that saves 3 months is not measured.
  * "Cause set at filing" for state and local reports rests on the containment median and on the missing approval
    step. Neither dates when the cause was entered.
  * SPLIT-10 (Must) needs the stated reason the precedent checker asked for.
  * The advocate's own variant is the mildest fix that makes the gap follow the delay where the delay is known: drop a
    training fire whose approval date falls after the window's start, and keep the 3-month gap for the rest. It costs
    at most about 2,400 rows more than the current gap.

  My ask: that variant, or 3 months with the "no approval step" fact written in the splits comment and marked as
  inferred, not measured. The curator chooses.
* **Advocate 7: "the exact copies are separate fires at one survey-section point; LEAK-18 says keep".** No report
  shows this.
  * The claim, column and split auditors did not test whether the copies differ in the dropped columns (fire size,
    name, containment, unit fire number).
  * The blind reviewer found placeholder coordinates repeated 20 and 10 times, and quotes the source asking users to
    purge redundant records.
  * If the copies differ in those columns, they are separate fires and I concede (keep them, with a LEAK-18 note
    giving the share).
  * If they agree there too, they are the same fire reported twice. LEAK-18 (Should) then asks to drop them, with the
    share stated.

  The test is cheap: compare `fire_size`, `fire_name` and `local_fire_report_id` within each duplicate group, as a
  job on the raw parquet. I did not run it; it decides this point.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

Verdict: the definition's claims hold on the data. No validity claim refuted; three small number slips.

| Claim (where) | Test | Result | Evidence |
|---|---|---|---|
| 689,382 undetermined, 91,803 Other causes (curation notes) | count raw | holds | same |
| ICS209/MTBS 4,038 + 220, named 629+23 Natural, 2 power lines (LARGE_FIRE_SOURCES) | count raw | holds | same |
| 784,802 named fires 1992-2004 left out; 1,094,742 kept (row) | count raw/kit | holds | same |
| Human/Natural classification is a copy of target "Natural" (LEAK-10) | crosstab | holds | Natural 356,409 both ways, 0 off |
| "Minor" for every misuse-by-minor fire | crosstab | holds | 69,469/69,469 (also 9,543 other fires Minor) |
| Other causes 25-35% of labelled test fires; <1% before 2021 | share by year | holds | 34.6/27.6/25.3% (2022-24); <=1.1% 2015-20 (text says 0.6%: a share of all fires, not labelled; mixed denominators) |
| CO 26-69, MI 49-95, IN 49-70, KS 77-78 then 0-2% | state x year | holds | exact |
| Undetermined 15.0/22.2/28.8/28.7%; und+other 49.1/48.4/46.7%; 2024 quarters 23.5/30.8/31.4/28.3 (LEAK-24) | by year/quarter | holds | exact |
| Train 947,588/995,061/1,039,980 to 30 Sep; test 49,610/44,931/46,707; shares 86.6/90.9/95.0% (SPLIT-14, SPLIT-10) | shipped splits | holds | exact; 11 classes every side; smallest test class 279 |
| Test years 99.9% InFORM; training 6-14% interagency; fit_reason "86-94% from older systems" | shipped splits | holds, rounding | 5.3/9.7/13.6% train -> older 86.4-94.7% |
| No test fire lacks fips (0 of 141,248) | kit | holds | 0 |
| Owner missing "at most 0.1% for any cause in test years" | kit | refuted (trivial) | max 0.26% (2024), 0.24% (2022) |
| Hour missing 21.5% kept; by cause 2.8% Natural to 21.5% Smoking, 0% firearms | kit | holds | 21.47%; exact |
| 3,826 rows share all inputs, 108 groups two causes; 2,030 exact dups; never across split | kit | holds | 1,688 groups; date is an input and the gap separates sides |
| USIDIDNG 710 fires since 2020 all firearms, 561 of 1,355 in test | kit | holds | exact |
| Short-December warning is a seasonal low, not censoring | Dec vs Nov per test year | holds | Dec/day 26.7/43.6/48.5 (2022/23/24): 2024's December is the highest |
| Metric log loss computable on every fold (MET-2) | dummy via kit score.py | holds | 1.781/1.839/1.889 |
| 2,287 of 2,512 "LIGHTNING" names Natural | count | holds in numerator | 2,369 named-cause fires with LIGHTNING; 2,512 presumably counts undetermined too |
| Metric fallback reason (Pourmohamad 2025 accuracies) | not reopened | untested | no web check this round |
| Point of origin known at discovery (implicit) | none possible in the data | untested (question) | origin can be refined by the investigation; precision AUC 0.509 says not by cause |

Ranked slips (all wording, none changes the task): 1) owner-missing "at most 0.1%" -> "at most 0.3%"; 2) "0.6% of the training years before 2021" mixes denominators with "of the labelled fires" (about 1% of labelled); 3) interagency "6%" for 2022 is 5.3%, fit_reason "86-94%" is 86-95%.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

| column | meaning | known at prediction? | dtype and cleaning | verdict |
|---|---|---|---|---|
| source_reporting_unit | the source system's own code of the unit that filed the report | yes (filer of the report, USE-6) | categorical, 5,356 levels, 0% missing; strings of mixed form: 5-letter agency codes (NCNCS, GAGAS), zero-padded numeric codes ("0304", 9.8% of rows, mostly CA/OR/AZ/CO), a few GE101/LE402-type codes | fine: nominal code. `ordinal_like`/`open_end` are false positives (GE/LE prefixes are unit codes, not >=/<=; numeric codes are ids with leading zeros, rank_corr -0.50 is meaningless) |
| fips_code | five-digit state+county FIPS code from the report | yes | categorical, 3,031 levels; every non-missing value is exactly 5 digits with leading zero kept ("01015"); first two digits match `state` in 100% of 95,635 checked rows; 0.9% of 2024 codes unseen before 2023 | fine: nominal code. `numeric_levels` is a false positive; typing it numeric would be the cleaning error |

No change proposed. Side observation (already in curation_comments, not new): fips_code missing 9.6% (2019), 3.4% (2020), 0% from 2021, following the system change; test years have none missing.

**Full column audit (added on the coordinator's request)**

**Kept columns**

| column | meaning | known at discovery? | dtype / cleaning | missing by year / cause | verdict |
|---|---|---|---|---|---|
| discovery_date | date the fire was discovered | yes (defines the prediction point) | datetime, no time part, agrees with fire_year in every row | 0% | fine |
| discovery_hour | DISCOVERY_TIME HHMM turned into hours plus minutes/60 | yes | numeric; 10% of values fall on :00; noon heaping is 2.9% for firearms vs 0.5-1.6% for other causes (small) | by year: 35-43% (2005-08), 11-17% (2012-19), 31.4% (2020), 4.3% / 15.9% / 5.7% / 9.0% (2021-24). In test years by cause: Natural 2.8% up to Smoking 21.5% | fine, already documented; the missing share is a reporting fact known at discovery |
| latitude, longitude | point of origin (NAD83) | yes | float; no zeros; range 13.35..70.33 / -171.4..144.9 (territories included) | 0% | fine |
| state | state of the point of origin | yes | categorical, 55 levels | 0% | fine |
| fips_code | 5-digit county FIPS code | yes | categorical; 100% are 5 digits; 1 row's prefix disagrees with its state | 22% (2005), about 9-10% (2017-19), 3.3% (2020), 0% from 2021. In training years by cause: Fireworks 46%, Arson 19%, others 6-18%; test years 0% | fine; the cause-linked missingness exists only in training and is documented (federal records) |
| owner_descr | land owner at the point of origin | yes | categorical, 15 levels; MISSING/NOT SPECIFIED set to missing (correct) | 17-43% before 2021, about 0% from 2021. In training by cause: Smoking 51%, Firearms 1.9%. "STATE OR PRIVATE" holds 19-26% in 2009-2011 and 0 from 2016; PRIVATE rises from about 0.55 to 0.76-0.82 once missing disappears | fine (recording shift, documented); see problem 2 |
| source_system_type, source_system | system that holds the report | yes (USE-6) | categorical, 3 and 21 levels | 0% | fine, documented convention carrier |
| nwcg_reporting_agency, nwcg_reporting_unit_id | agency and NWCG unit that filed the report | yes | categorical, 11 and 1,812 levels; 1.2% of test rows have a unit unseen before 2022 | 0% | fine |
| source_reporting_unit | source system's own unit code | yes | categorical, 5,356 levels; 3.3% of test rows unseen before 2022 | 0% | see problem 1 |

**Dropped columns (all drops checked as correct)**

- **Ids:** objectid, fod_id, fpa_id, globalid, local_fire_report_id (82% missing) and local_incident_id.
- **Copies:**
  - fire_year matches the year of discovery_date exactly.
  - discovery_doy repeats the date.
  - the two unit-name columns repeat their unit codes.
  - county and fips_name repeat fips_code: no row has county without fips_code.
- **Cause encodings:** nwcg_cause_classification and nwcg_cause_age_category.
- **Known only after discovery:**
  - cont_date, cont_doy and cont_time (37-42% missing).
  - fire_size and fire_size_class. Size class depends on cause: class A is 54% of Natural fires but 24% of Arson.
  - fire_name, fire_code, complex_name.
  - the ICS-209 and MTBS ids and names (98-99.7% missing).

No dropped column should come back, and no kept column is a post-discovery value.

**Problems, ranked**

1. **Cleaning question: `source_reporting_unit` is ambiguous across units.** This affects more codes than the note in `curation_comments` says.
   - In the kept rows:
     - 205 codes occur in more than one state (313,185 rows, 29% of the kept frame);
     - 337 codes carry more than one unit name (261,999 rows);
     - 18 codes map to more than one NWCG unit (37,749 rows);
     - 1,058 codes occur in more than one source system (660,618 rows). Most of these are probably the same unit migrating to IRWIN or InFORM.
   - The note gives 20 codes and 111,013 records.
   - A code shared across states, such as the numeric fire-department code "0304", is a different unit in each state.
   - Options:
     - A: keep the code and correct the note's numbers. `state` and the NWCG unit let tree models separate the units.
     - B: key the code by state ("CO:0304"), the mildest change that makes the code mean one unit.
   - Recommendation: B. It is cheap and gives the column one meaning. A is acceptable if the curator prefers data as published.
2. **Training rows only: missingness shifts with the recording systems.**
   - `owner_descr` is 17-43% missing before 2021 and 0% after, and `fips_code` 9-22% before and 0% after. Both are missing more often for some causes in training: Smoking 51% for owner, Fireworks 46% for fips.
   - None of this reaches the test years, so it does not affect the score. It is training-side noise that the record already documents.
   - "STATE OR PRIVATE" in 2009-2011 is another short-lived owner code.
   - This needs a note at most, not a change.
3. **The `time_newest_period_short` check warning is a seasonal low, not a truncated release.**
   - December 2024 has 1,507 kept fires; December 2023 had 1,330 and December 2022 had 833.
   - Accept it with this reason.

Nothing found: no leak in any kept column, and no dtype error.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

Verdict: right with notes. Leaf L-ORDER.windows (walked: forward use case, date per fire, three yearly windows above the floor without an exception) = the definition's `split_leaf`. Train shares 86.6 / 90.9 / 95.0% (SPLIT-14 met); test windows 44,931-49,610 fires (SPLIT-15 met).

**1. `time_newest_period_short` (check.txt): seasonal low, not a cut — accept with the reason**
Raw 7th edition, 2015-2024, large-fire-only sources removed.

| December | kept fires / day | undetermined share | Other causes share |
|---|---|---|---|
| 2015 | 27.0 | 0.473 | 0.011 |
| 2016 | 57.7 | 0.244 | 0.009 |
| 2017 | 62.8 | 0.374 | 0.012 |
| 2018 | 20.7 | 0.581 | 0.005 |
| 2019 | 37.4 | 0.383 | 0.009 |
| 2020 | 45.7 | 0.454 | 0.012 |
| 2021 | 58.6 | 0.157 | 0.251 |
| 2022 | 26.9 | 0.180 | 0.274 |
| 2023 | 42.9 | 0.330 | 0.175 |
| 2024 | 48.6 | 0.279 | 0.223 |

The check's 159/day median is over all 30-day spans (fire season included). Against earlier Decembers, Dec 2024 is above the median; the undetermined share (the place an open investigation lands) is below 2023's. Class mix of Dec 2024 kept fires within the 2015-2023 December range. Within Dec 2024, days 16-31 hold 30.6 kept/day against 67.9 for days 1-15 (holidays, winter) with undetermined 29.3% vs 27.2%: no censoring signature. Remedy: accept the warning with this reason (CC line / accepted warning).

**2. Leak probe drift from 2021 (target_by_period): drift, not censoring**
Flags: Equipment rises, Smoking falls. Equipment climbs from 2017-2018 (0.135-0.150) to 0.187 in 2020, 0.13-0.16 in 2021-2024: a shift the history shows. Smoking falls 2019 (0.020) and stays flat 0.021 for 2021-2024: not a fall at the end only. Rows a year 2021-2024 stable (43.6k-49.6k, z -0.7 to -1.5). A temporal split is the right answer to drift; already noted in the curation comments. No remedy.

**Nothing else found**
Gap 3 months argued from InFORM approval lags (median 67-78 days) in the splits comment; the time column is discovery, the prediction point. Not re-tested beyond the above.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Fit: approximate (agree with the definition, USE-8)**
Inputs are known at discovery and the test years follow training, but the actor is ours and the stronger of the two
uses (attributing a cause to the undetermined fires) is scored only on fires whose cause was determined.

**Gaps, ranked by how much they change the task**
1. Scored population != served population (USE-8). The planning use scores the undetermined pool (about 29% of
   2023-2024 fires) plus the "Other causes" fires; the benchmark scores the ~half of each year with a named cause.
   Determined fires are not a random sample: lightning fires and fires on federal land get determined more often
   (definition: undetermined 13% federal vs 28-32% nonfederal/interagency). A model good on the determined half is not
   shown to be good on the pool. Unfixable from the release; it belongs in the fit reason, where it already is.
2. Missing inputs every dispatcher has at discovery (USE-6): lightning-strike detections (NLDN) near the origin in
   the preceding days, weather (red-flag, dry thunderstorm), distance to roads, railroads, power lines. A dispatch
   centre always has strike maps; the Natural class is largely read from them. The table has none, so the task is
   "cause from place, date, reporter", a weaker task than the real one. The FPA FOD-Attributes covariates
   (Zenodo 8381129) hold some of these but only to 2020 and on 6th-edition ids, so they cannot reach the test years.
   Not a reason to stop; a stated limit.
3. The investigator decision is made at the scene. Under PMS 412 the first resources at the fire protect the origin
   and the IC requests an investigator from scene evidence (multiple starts, witnesses, a vehicle, fatality, damage),
   none of which is in the report fields. A discovery-time model can at most prioritize, so the dispatch framing is
   approximate; the prevention-planning framing is the more real one.
4. Recording conventions shift with the 2020-2021 InFORM switch (test years 99.9% InFORM, training 6-14%), and
   states change habits within the test years (Kansas stops coding "Other causes"). The definition states this; a
   practitioner would trust only the recent years, which the date feature lets a participant weight.

**What an expert would change**
Nothing that blocks shipping. Would state in the use case that prevention planning (aggregate cause shares by unit,
season) is the primary use and investigator triage secondary; would name the missing lightning/weather inputs as a
limit in the fit reason (already partly: "no lightning or weather inputs"). Dropping the fire name, size, containment,
the two target encodings and "Other causes" is what I would do too; keeping the reporting fields is right (USE-6:
the report is filed by them, and the planner knows the unit).

**Metric: partly**
log_loss (fallback, MET-1) is a proper score of calibrated cause probabilities, which is what prevention planning
sums by area and season; I would pick a model by it for that use. For investigator triage the decision is top-k
(how many fires a unit's few investigators can visit) on the human causes, notably arson, which log loss does not
score; but no source fixes k or costs (MET-7 range -> fallback), so log loss stands. No change proposed.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: would benchmark, with small changes.** Real large 11-class task; inputs known at discovery; temporal split sensible; modest signal; no leaking column. Changes: document the removal of undetermined-cause fires, drop exact duplicate reports, score with macro-F1 or log loss rather than accuracy.

Task: FPA FOD 7th ed. (1992-2024) cut to 2005-2024; one row per fire report; inputs = reporting agency/unit, date, hour, location, state, county, land owner; target = NWCG general cause. Use: preliminary cause before investigation ends, or filling missing causes.

**Baseline (LightGBM, 200k sample; windows 2016-18, 2019-21, 2022-24 each trained on all earlier years; means)**

| Features | Accuracy | Balanced acc. | Macro-F1 | Log loss |
|---|---|---|---|---|
| Class prior | 0.385 | 0.091 | 0.051 | 1.866 |
| All columns | 0.535 | 0.283 | 0.300 | 1.609 |
| Without the 5 reporting-system/unit columns | 0.540 | 0.291 | 0.311 | 1.561 |
| Location, date, hour only | 0.531 | 0.274 | 0.293 | 1.534 |
| Reporting columns only | 0.472 | 0.224 | 0.217 | 1.699 |
| Random 80/20, all columns | 0.589 | — | 0.429 | 1.304 |

Reporting columns add nothing beyond location. Random split higher, likely same-day/place clusters (lightning storms, arson series) straddling it: supports the temporal split.

**Concerns, most serious first**

1. **Undetermined-cause fires missing** (source's "missing/not specified/undetermined" class gone). Filling those is the main use and they differ from fires with found cause; test scores describe known-cause fires only. Count removed not confirmed (FS pages 403). Fix: state in the task description.
2. **Label meaning differs by source system.** Firearms: 13/105,317 in ST-NASF vs 325/21,348 in DOI-WFMI; USIDBOD (163) + USIDIDNG (135, likely Idaho National Guard range) hold 298 of 761 firearms rows (F1 0.63 in 2022-24). Smoking, Railroad, Power lines, Misuse by a minor F1 < 0.06 in 2022-24. Source noise, not an exclusion; why accuracy is the wrong metric.
3. **Missingness depends on reporting system.** owner_descr 100% missing in ST-ALALS, ST-MSMSS, ST-CTCTS, 43% in ST-NASF; discovery_hour 100% missing in FA-NFIRS, IA-AKACC, ST-MSMSS, ST-ORORS, 88% in ST-TXTXS; fips_code 64% missing in DOI-WFMI; missing owner 1% of Firearms vs 48% of Smoking. Not leakage (known at filing), but reporting+missingness alone reach 0.48 accuracy vs 0.385 prior.
4. **Duplicate reports.** 370 sample rows share exact date+coordinates with another (185 groups), 23 groups disagree on cause; placeholder coordinates repeat (33.3353,-110.4511 x20; 34.0,-92.0 x10). Source paper: "the onus is then on the user to check for and purge redundant records of the same fire". ~1% of rows. Fix: drop exact duplicates.
5. **Class mix shifts.** Arson 23.6% (2005) → 9.1% (2024); debris burning 30% → 39%. Fair; windows test it.
6. **Minor.** Start at 2005 not 1992 undocumented; fips_code 2,894 and source_reporting_unit 3,835 levels (fine); ~20k discovery hours exactly on the hour (rounding).

**Not checked**
7th-ed. metadata / count of undetermined fires removed; full 1.09M table; whether duplicates across source systems are the same fire.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** hard to game. One exploit: counting other test-window fires on the same day and the next days (a deployed model lacks them): ~0.016 log loss over an honest model with causal counts (~1.3% of the loss). No format, order, copy, training-row or prior-shift attack beats noise (~±0.001).

Setup: mean log loss over the 3 shipped splits (r0f0 = 2024, r1f0 = 2023, r2f0 = 2022). LightGBM multiclass, lr 0.05, 63 leaves, early stopping on the last 12 months of training then refit at 1.1x; full training rows; unit/reporting unit/FIPS as integer codes (as categoricals the untuned pass blew up to 29.9 on unseen categories).

**Honest models**

| Model | Script | r0f0 | r1f0 | r2f0 | Mean |
|---|---|---|---|---|---|
| Baseline: all features, date as year/doy/month/weekday | exp.py baseline | 1.2617 | 1.3250 | 1.2853 | 1.2906 |
| Baseline + random column (two seeds) | exp.py noise1/2 | 1.2638 / 1.2642 | 1.3268 / 1.3275 | 1.2812 / 1.2836 | 1.2906 / 1.2918 |
| Honest+: + previous-7-day fire counts + place cause history from earlier labelled training rows | exp2.py honest_plus | 1.2232 | 1.2743 | 1.2345 | 1.2440 |
| Honest+ + same-day counts of fires discovered at an earlier hour (causal) | exp2.py hp_same_early | 1.2121 | 1.2613 | 1.2263 | 1.2332 |

Place cause history alone: 1.2459 (gain 0.045), signal.

**Exploits ranked by gain**

| # | Exploit | Honest | Exploited | Gain per split | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | All same-day fire counts (unit, 0.1° cell, 1° cell, state, nation) incl. later-discovered or no-hour fires; next-7-day counts; later fires at the same coordinate (hp_same_all_future vs hp_same_early) | 1.2332 | 1.2171 | 0.0160-0.0164 | No | coarsen discovery_date to week (costs seasonal signal) or accept + document |
| 1b | Same on the plain baseline (cnt_win_all vs base_same_early) | 1.2789 | 1.2588 | 0.016-0.023 | No | same |

Decomposition: later known hour 1.2332 → 1.2275; plain same-day count (covers the 21% with no hour) 1.2191; next 7 days + later same-coordinate add 0.002 (1.2171). Mechanism: causes cluster by day and place (lightning outbreaks, burn days, arson sprees, July 4th). Causal part of these counts is honest signal (+0.011 on Honest+, +0.012 on baseline). The leak is between test rows; no column drop removes it; recommends documenting as a batch-test artefact and accepting.

**Flaw that hurts an honest model**

| What | Shipped | With the choice | Fix |
|---|---|---|---|
| Training ends 30 Sep; labelled Oct-Dec rows in no training set (hp_nogap) | 1.2440 | 1.2411 (0.001-0.005 per split, ~3x noise) | keep gap if cause determination lags ~3 months, else shorten |

Recent years only is worse: last 3/6/10 years 1.3207/1.3044/1.2954 vs 1.2906; without year 1.2998.

**Found nothing**
Formats (coordinate decimals, whole hours, 5-minute steps, missing flags): +baseline 1.2901; formats alone 1.846 vs prior 1.906; source columns alone 1.4855, + formats 1.4861. Row order: next-row same label 29.2% vs 29.1% shuffled; position feature 1.2929. Copies: 0.1-0.4% of test rows have an exact-coordinate twin in training, twin majority label matches 34-46%. Prior adaptation: EM diverged; true test prior reweighting 0.010-0.018 worse. No post-discovery columns (fire size, containment, cause detail absent). No weights. Web: no leak threads beyond fire size/containment.

**Not checked**
Real cause-determination lag (sets the gap); whether owner_descr and fips_code are filled at discovery.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

**Per decision**

| Decision | Verdict | Precedents |
|---|---|---|
| 3-month gap (CC 12-04, issue 10 b) | **departs without a stated reason** | SPLIT-10 (Must): "rows whose target becomes known only after the window's start stay out". Cases set the gap to cover most delays: fugaku_hpc_job_failure_1m (90% within gap), sorel_malicious_pe (93% within a month, 90-day gap), sf_permit_time (6 months "since a 1-month gap still censored the slow permits"), noaa_storm_events_damage (3 months = the full documented publication delay). Here 3 months covers the median certified report: 55-59% within 3 months, 79-82% within 6, 95-97.5% within 12. Floor not binding: from the dataset's own counts (train 2022 = 947,588; ~47k kept fires a year) a 12-month gap leaves about 83% (2022) to 92% (2024) of kept fires on the train side, far above SPLIT-14's 50%. |
| `Class-dependent Recording` marker absent | **departs without a stated reason** | Marker text under LEAK-40 in leak_checks.md: for any dataset where LEAK-13 applies, "whether the artefact was fixed, is kept with a note or is still open". The definition cites LEAK-13 (Other causes by state, large-fire sources) and documents cause-dependent recording kept with notes (county missing 13-90% by cause in federal rows; hour missing 0-21.5% by cause; older state systems never code power lines/fireworks/firearms). chicago_traffic_crashes (police-recorded Dated Event Log, LEAK-13, Lennart 2026-11-04) carries it. noaa_storm_events_damage carries none but rests on LEAK-25, not LEAK-13. |
| "Other causes" left out (issue 2 a) | consistent | LEAK-25 as amended 2026-11-02 on noaa_storm_events_damage: keep only when a measured signal remains beyond unit/period/place; here state + date alone rank the class at ROC AUC 0.77-0.80 against 0.78-0.82 on all inputs, so the keep condition fails. Note the analogy (a residual class, not "no event vs not recorded") is a stretch of LEAK-25; LEAK-13 (convention dates the row and tells the class) carries it on its own. |
| Reporting fields kept (issue 3 a) | consistent | USE-6; noaa_storm_events_damage keeps the reporting office as a feature under the same amendment. Stale text: curation_comments still ends "(open to the curator)" although decided 2026-12-03. |
| History from 2005 (issues 1 d, 5 b) | consistent | SPLIT-20 (break in data collection: 1990s hour/owner gaps) with a non-comparison reason (sample reach); the 3-of-3-window log-loss comparison is supporting, not deciding, so SPLIT-21 (aeolus) is not broken. |
| Test windows 2022-2024 (issue 6 a) | consistent | SPLIT-12/SPLIT-20: reason from the reporting system (InFORM) rather than a score. |
| Hour, county with gaps (issues 8, 9) | consistent | gallstone_disease (kept with note); county gaps are training-only. |
| Metric: fallback log loss | consistent | MET-5/MET-8 multiclass fallback. |
| Register flag "scaling over all rows" (issue 7 vs coad_colon_adenocarcinoma) | false pair | issue 7 is a participant-side count, not a release transform. |

**Reflection prompts**

**Gap: 3 months covers the median certified report, not the delay. Keep it?**

**Problem:**
- SPLIT-10 keeps out rows whose cause is set after the refit; 41-45% of certified reports are approved later than 3 months, 18-21% later than 6.
- Precedents set the gap at the ~90%+ quantile (fugaku, sorel) or the full documented delay (noaa, sf_permit).
- SPLIT-14's floor does not bind: a 12-month gap keeps about 83-92% of kept fires training.

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep 3 months, writing the distinguishing fact: 72-77% of fires (state/local) have no approval step and their cause is set at filing, so the delay over all kept fires is far shorter than the certified quantiles | No rebuild | Unmeasured; the fact needs evidence |
| b | 12-month gap (95-97.5% of certified reports) | Matches precedents | Loses ~3 more quarters of the newest fires |
| c | 6-month gap (79-82%) | Middle | Still below precedent quantiles |

Recommendation: b, unless (a)'s fact can be shown on the data (e.g. cause share by report type over time since discovery). [SPLIT-10, SPLIT-14]

**Marker: add `Class-dependent Recording`?**

**Problem:**
- LEAK-13 is cited and cause-dependent recording is documented and partly kept; the marker rule covers fixed and kept-with-note cases.

| | Option | Pro | Con |
|---|---|---|---|
| a | Add the marker (decision_markers) with a once-per-dataset note | Follows chicago_traffic_crashes and the marker rule | Record edit |
| b | No marker, writing why (all recording conventions removed or training-only) | No edit | Hour missingness by cause stays in test years |

Recommendation: a. [LEAK-13, LEAK-39]

</details>
