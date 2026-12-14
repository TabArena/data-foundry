---
unique_name: crash2_trauma_early_death
name: CRASH-2 trial data (tranexamic acid in bleeding trauma patients)
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 4
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- Dated Event Log
original_source: Other
year: '2015'
collection_period: 2005-2010
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://hbiostat.org/data/repo/crash2.html
- https://freebird.lshtm.ac.uk/
- https://doi.org/10.1016/S0140-6736(10)60835-5
- https://doi.org/10.1136/bmj.e5166
- https://doi.org/10.17037/DATA.10
- https://datacompass.lshtm.ac.uk/34/
- https://hbiostat.org/data/repo/ccrash2
v2_path: datasets/_dev/tabarena-v0pt2/crash2_trauma_early_death/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: 20,207 bleeding trauma patients from 274 hospitals in 40 countries (CRASH-2 trial, 2005-2010), open under CC BY 3.0, with a published and externally validated prognostic model for in-hospital death within 4 weeks from about ten baseline inputs.
- Source: CRASH-2 trial collaborators, Lancet 2010;376:23-32 (doi 10.1016/S0140-6736(10)60835-5); the data are released by the LSHTM Clinical Trials Unit through freeBIRD and recorded in LSHTM Data Compass (doi 10.17037/DATA.10, record 34): 20,207 patient records (20,211 randomised, four withdrew consent), 46 fields, collection 2004-12-01 to 2010-01-01, deposited 2015-07-31, "Available under Creative Commons: Attribution 3.0"; site name and identifier, country and the treatment allocation are excluded and "may be obtained on direct request". An open copy is on hbiostat.org (Vanderbilt Biostatistics, "generously supplied by the freeBIRD Bank of Injury and Emergency Research Data"): 20,207 x 44 (R data dictionary at hbiostat.org/data/repo/ccrash2, read 2026-10-31). Baseline: sex, age, hours since injury, injury type, systolic BP, respiratory rate, central capillary refill, heart rate, GCS eye, motor, verbal and total, randomisation date. After randomisation: date and main cause of death (3,086 deaths dated), status, condition and date at discharge or day 28, ICU days, significant head injury, neurosurgery, chest, abdominal and pelvic surgery, PE, DVT, stroke, MI, GI bleeding, surgery for bleeding, trial-drug loading and maintenance doses, transfusions and units, factor VIIa; `boxid` and `packnum` (treatment pack numbers).
- Use case: the emergency clinician, at the first assessment of a bleeding trauma patient, estimates the risk of death to triage and speed up imaging, surgery and tranexamic acid: Perel et al. 2012 conclude the model "can be used to obtain valid predictions of mortality in patients with traumatic bleeding" and tie it to triage and faster lifesaving procedures (abstract); fit direct for the baseline inputs (country income level, a predictor of the published model, is withheld); regime IID across patients (hospital and country are withheld, so no group can be recovered; the randomisation date allows a temporal check, SPLIT-7).
- Siblings and duplicates: `crash_head_injury_outcome` (the CRASH trial of head injury, same trials unit, another trial and population: not a duplicate, PROV-7); `pecarn_pediatric_head_trauma_citbi`, `nhamcs_ed_hospitalization` (other emergency tasks). No other record of CRASH-2 (grep: crash2, crash-2, tranexamic, freebird). External collections: the Vanderbilt Biostatistics dataset repository (hbiostat.org/data).
- Better data: from the curator's Zotero collection (items 79, 127, 136); no further search this round.
- Papers and pages: CRASH-2 Lancet 2010 (primary outcome "death in hospital within four weeks of injury", Data Compass abstract); Perel et al., "Predicting early death in patients with traumatic bleeding: development and validation of prognostic model", BMJ 2012;345:e5166 (PMID 22896030): 20,127 CRASH-2 patients, outcome "In-hospital death within 4 weeks of injury", predictors GCS, age, systolic BP, country income level, heart rate, time since injury and injury type, external validation in 14,220 TARN patients; CRASH-2 Intracranial Bleeding Study, BMJ 2011;342:d3795.
- Metric: Perel et al. judge the model by discrimination and calibration ("Discrimination and calibration were satisfactory, with C statistics above 0.80 in both CRASH-2 and TARN", abstract): a probability task, so `roc_auc` (the C statistic; MET-5, MET-8); inputs none.
- Risks for /add-dataset: every post-randomisation column is after the prediction point: keep only the baseline (LEAK-10, USE-3); build the label from the death and randomisation dates (death in hospital within 28 days) and check the 80 rows without an outcome record (`outcomeid` missing) and deaths after discharge; drop `boxid` and `packnum`; the treatment arm is withheld, so the trial's treatment effect on mortality stays unexplained noise; freeBIRD answers scripts with errors, while the hbiostat copy is open (check that it matches the CSV of the trials unit, PROV-15).
- Priority: gap 0 (medical, binary not thin), use case + (the prognostic-model paper names triage and the prediction point), source + (the trials unit's release with a DOI and a dictionary), shape + (20,207 patients, about 12 mixed baseline inputs), risk 0 (the leaking columns are named by the dictionary and simply dropped).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the curator's Zotero collection, item 127: "Datasets"; the curator's Zotero collection, item 136: "Datasets"; the curator's Zotero collection, item 79: "Datasets".
- as published: 20,207 adult trauma patients with significant haemorrhage, 274 hospitals in 40 countries, 2005-2010. The hbiostat copy has 44 variables: about 10 baseline inputs (age, sex, hours since injury, ...; target: Death within 28 days (also cause of death); access: open, registration, registration (freeBIRD); an open mirror on hbiostat.
- Why: Large, multi-country, documented trial data with a published prognostic task. | Large international trial cohort with a published prognostic model and baseline features known at the prediction point | A large open trial dataset with a published prognostic model and a clear prediction point.
- Adds: Trauma and emergency medicine, absent from the records. Caveats: few baseline inputs; the post-randomisation columns leak and must be dropped; freeBIRD (registration) is unreachable now, while hbiostat hosts the copy 'generously supplied by freeBIRD'. | A trauma prognosis task; no record covers it. Corrected against ...

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes; disputed: SPLIT-36 (no "several places, no key" branch in the place step), SPLIT-32 (the agreed `UnseenGroup` fails the check; `ForcedIIDFromTemporal` implemented), MET-8 (log loss over ROC AUC); for the curator: issues 1-5. Priority 4: gap 0, use case +, source +, shape +, risk 0 (the open issues change the tree text, the tag and the metric, not the split or the rows).

CC (2026-11-30, Andrej): issue 1: the three deaths without a date stay out (as implemented, A): 20,124 rows.

**Assessment (AI, 2026-11-30):** for issue 5 (Andrej asked for a target of no death, head-injury death and bleeding death), the outcome form's main cause of the 3,076 deaths within 28 days: head injury 1,224 (39.8%), bleeding 1,063 (34.6%), multi organ failure 442 (14.4%), other 266 (8.6%), pulmonary embolism 39, myocardial infarction 29, stroke 13; every death has a cause, 'other' holds sepsis, ARDS, mixed causes and 14 'Missing data'. LightGBM, 3 folds x 3 repeats: the binary task 0.840 ROC AUC; four classes (alive, head injury, bleeding, other death) log loss 0.451 against 0.593 for the constant, all-cause death read off it 0.839, head injury against the rest 0.920, bleeding 0.808, other 0.722; three classes with the 789 other deaths dropped score all-cause death 0.863 on the rows left, a selection on the outcome. Issue 5 stays open with the options.

CC (2026-12-01, Andrej): issue 2: the dataset stays listed under `L-PLACE.random` as written (as implemented, C); no tree change.

CC (2026-12-01, Andrej): issue 4: the declared metric (roc_auc) is checked for the binary target as implemented (A, the fallback); the four-class target of issue 5 replaces that target and takes the multiclass fallback, log loss.

CC (2026-12-01, Andrej): issue 5: four classes replace the binary target (option b): alive at 28 days, head-injury death, bleeding death, other death; "the four task target is the most reasonable for triaging since it is the one that actually can steer treatment decisions". Metric log loss (the multiclass fallback).

**Assessment (AI, 2026-12-01):** the target `outcome_28_days` is built from the death date and the outcome form's main cause: Alive 17,048 (84.7%), Head injury death 1,224 (6.1%), Bleeding death 1,063 (5.3%), Other death 789 (3.9%); every death within 28 days has a cause; `problem_type` multiclass, metric the fallback log loss. `dataset check`: 0 errors, 0 warnings, 2 info (46 exact duplicate rows, 1 conflicting); 20,124 rows, 12 features, random 3 x 3 folds (smallest class in a test fold 263). Task probe (5 of 9 splits, log loss): dummy 0.593, best single feature (GCS total) 0.489, linear 0.458 (beats the dummy on 100% of the splits, skill +0.228), random forest 0.488, LightGBM untuned 0.482; LightGBM (300 trees, 3 x 3 folds) 0.462 ± 0.008, with all-cause death read off it at ROC AUC 0.835. Issue 3 stays open (note recorded).

**Assessment (AI, 2026-12-01):** answer to the curator's question on issue 3 (should the split tree settle the time basis?): the walk from the dated event log reaches the place step and, with issue 2's C, `L-PLACE.random` (random, `ForcedIIDFromGrouped`), which settles the split but names no time basis; the type's other answer for later patients leads to windows, not a tag beside a random split, and `UnseenGroup` is refused on a random split. So the tree leaves a gap and a rule is needed; recommended: the leaf names `ForcedIIDFromTemporal` where the samples arise over time (as on the leaf's two other definitions, whose time is lost), `Timeless` where time cannot affect the target. Issue 3 stays open with the options.

CC (2026-12-09, Andrej): issue 3, A: the time basis stays `ForcedIIDFromTemporal`, now given by the split tree: the leaf `L-PLACE.random` names `ForcedIIDFromTemporal` as its time basis where the samples arise over time, dated or not, with the later time untested and, where the rows are dated, the stationary-relation reading in it (`Timeless` where time cannot affect the target; the fill-in step's no-key leaf keeps `RetrospectiveFillIn`).

**Assessment (AI, 2026-12-09):** issue 3, A: `dataset.py` unchanged; the rule is added to the `L-PLACE.random` leaf of the split tree, which this definition (rows dated by randomisation, May 2005 to January 2010) reaches; its time basis already carries the stationary-relation reading (forward against contemporaneous gaps +0.001, -0.009 and -0.016 ROC AUC, SE about 0.004, on the binary target), and the leaf's two other definitions carry the same tag with their time lost.

CC (2026-12-09, Andrej): the declared metric (`log_loss`, the multiclass fallback) is checked, as implemented.

CC (2026-12-09, Andrej): the declared split (random patients, IID, 3 folds x 3 repeats; time basis `ForcedIIDFromTemporal`, leaf `L-PLACE.random`) is checked, as implemented.

CC (2026-12-09, Andrej): verdict ship; every review issue is resolved, the definition stays as built (four classes of `outcome_28_days`: alive at day 28, head-injury, bleeding or other death in hospital; 20,124 patients, 12 entry-form features, random patients, 3 folds x 3 repeats).

CC (2026-12-12, Andrej): issue 6: the 74 heart rates under 30/min left after the swap are kept as recorded (A), 62 of them with a systolic BP of 60 mmHg or more: "We keep it as is to avoid making assumptions just for the sake of data cleaning, since this is something we only want to do in certain cases. Nevertheless, it should be noted in the curation records." The note's reason is now that a slip is not provably impossible in a single row.

**Assessment (AI, 2026-12-12):** issue 6 A applied, text only: the heart-rate note in `curation_comments` now states the 80 rates under 30/min (74 after the swap of 6; median systolic BP 90, 14 deaths within 28 days), the 62 with a systolic BP of 60 mmHg or more, 9 under 60 and 3 without one, all kept with the 30 rows of equal heart and respiratory rates, because a slip is not provably impossible in a single row and cannot be told from a peri-arrest rate; `fit_reason` shortened to 67 words for the summary-length check (the fit unchanged; the bleeding model named without its citation, which the notes give). `dataset check`: 0 errors, 0 warnings, 2 info; 20,124 rows, 12 features, four classes, random 3 folds x 3 repeats, all unchanged; no probe re-run (no row, value or feature changed).

## Review

**Outcome:** added. The AI recommends shipping it after the panel's changes, which are made. The data are the CRASH-2
trial's own release (LSHTM Data Compass, doi 10.17037/DATA.10, CC BY 3.0, 2015), read from the copy on hbiostat.org:
20,124 bleeding trauma patients of 274 hospitals in 40 countries (2005-2010), 12 entry-form features, and, since
2026-12-01, four classes: alive at day 28 (17,048), or death in hospital within 28 days of randomisation by its main
cause, head injury (1,224), bleeding (1,063) or other (789); 3,076 deaths, 15.3%, the count of Perel et al. 2012.
Every other outcome-form column is dropped. The release withholds the hospital, the country and the treatment arm, so
the split is random patients with `ForcedIIDFromGrouped`; the metric is the multiclass fallback, log loss.

Validity:
* SEL-1 and SEL-2 hold: a published prognostic task on an open, de-identified trial release.
* USE-1, USE-3 and USE-5 hold: Perel's triage use case, the entry-form items read before randomisation, and the
  trial's primary outcome; the fit stays approximate (USE-8): the test hospitals are seen in training, and the
  country's income level, a predictor of Perel's model, is withheld. The use case now says transfusion where it said
  tranexamic acid, which every eligible patient has received since the trial.
* LEAK-10, LEAK-16 and LEAK-39 hold: the best single feature, the GCS total, scores 0.772 against 0.832 for all
  features (task probe re-run after the cleaning); missing indicators score at most 0.516; the task gamer found
  nothing above noise.
* SPLIT-35 holds: the random split leaves a hospital's patients on both sides; the training rows' death rate of the
  patient's treatment box (a fragment of a hospital) adds +0.002 to +0.004 ROC AUC on the binary target, depending on the model, a lower bound of that optimism.
* SPLIT-36 triggered: the walk reaches an empty leaf through a question no answer fits (issue 2).
* SPLIT-32 triggered, fixed: the definition had no time basis; it now carries `ForcedIIDFromTemporal`, the
  mediator's recommendation, which passes the check (issue 3).
* PROV-8 and PROV-15 hold: the copy matches the release's 20,207 patients and the dictionary's 44 variables, and
  reproduces Perel's 3,076 deaths; a row-by-row comparison with the trials unit's CSV is a person's task (the CSV sits
  behind a browser check), and the notes say it was not done.

Value: TP-2 holds on the four classes (task probe, 2026-12-01, log loss, lower is better): dummy 0.593, best single
feature (GCS total) 0.489, LightGBM untuned 0.482, random forest 0.488, linear 0.458 (beats the dummy on every split);
the smallest class holds 263 patients per test fold. On the binary target shipped until 2026-12-01, models beat Perel's
core inputs and the best single feature; 9 test folds of at least 1,025 deaths each. Untuned, ROC AUC:

| Model | ROC AUC | Run |
|---|---|---|
| boosting, all 12 | 0.839 | domain practitioner, before the cleaning changes |
| random forest, all 12 | 0.832 | task probe, after the cleaning |
| linear, all 12 | 0.824 | task probe, after the cleaning |
| Perel's core inputs (age, GCS, systolic BP) | 0.813 | domain practitioner, before the cleaning changes |
| best single feature (GCS total) | 0.772 | task probe, after the cleaning |

Random forest against linear: +0.008 ROC AUC (+0.016 skill, paired SE 0.004).

Quality: CLEAN-10 applied, a GCS part of 0 is a part not assessed, and the 3 totals summed with a verbal 0 are set
missing too; CLEAN-11 applied to 6 rows whose heart and respiratory rates were swapped, the rest noted. Two counts in
the notes were corrected (the GCS zeros, the late-death range).

Weighed: size +, source + (the trial's own CC BY release), gap + (no trauma task in the benchmark), site key withheld -.

**Main points:** Decided: the three undated deaths stay out (1); the dataset stays under `L-PLACE.random` (2); four
classes replace the binary target (5), scored by log loss (4); the time basis stays `ForcedIIDFromTemporal`, which
the `L-PLACE.random` leaf now names for samples that arise over time (3). Signed off 2026-12-09: the declared metric
(log loss) and split (random patients, 3 folds x 3 repeats); verdict ship. Nothing was open after that sign-off. Second round (2026-12-12): issue 6 decided A, the 74 heart rates under 30/min
(62 of them with a systolic BP of 60 mmHg or more) kept as recorded with the reason in the notes. Nothing is open.

**Issues for Andrej:**

1. **Leave out the three deaths without a date?**

   * **Problem:**
     - Three patients have a cause of death (multi organ failure) on the outcome form but no date of death and no
       discharge, so the day of death is unknown[^1].
     - Perel's paper counts 3,076 deaths among 20,127 patients, and we get the same deaths among 20,124, so the
       paper likely kept the three as alive.
   * **Effect on the task:** three labels out of 20,127; keeping them as No mislabels any of the three who died by
     day 28.
   * **Unknown:** how the trial counted the three; only the trial's code would settle it.
   * **Panel:** every member says drop.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop (implemented) | 20,124 rows | no label we cannot set | three rows fewer than the paper |
     | B | Keep as No | 20,127 rows, Perel's count | matches the paper | likely three wrong labels |

   * **Recommendation:** A. **Decision:** A or B?

   [^1]: **USE-5** (Must): predict what the actor would act on; check how the source built its label before
     accepting it.

   **Andrej (2026-11-30, ok):** As implemented (A).

   **Resolved (2026-11-30, Andrej):** A: the three deaths without a date stay out, 20,124 rows (3,076 deaths,
   15.3%). Nothing changed in `dataset.py`; the record has the CC line.

2. **Add a "several places, no key" branch to the tree's place step, with this dataset as its first example?**

   * **Problem:**
     - The use case meets patients of hospitals the model has not seen, so the walk goes to the place step[^2].
     - Its question "Does the data contain several of those places or groups?" has no answer that fits: 274
       hospitals exist, but the release withholds their key, so "yes" (it needs a column) and "no: one place" are
       both untrue.
     - The definition names `L-PLACE.random`, whose title says "one place"; no definition had reached it, so the
       first one goes to a reviewer.
   * **Effect on the task:** none on the split: every option ships random patients with `ForcedIIDFromGrouped`.
     What changes is the tree's text, the `split_leaf` ID, and what `crash_head_injury_outcome` (same trials unit,
     same withheld site) inherits. Until the tree changes, the repository's split-tree test fails.
   * **Experiments:**

     | Split (LightGBM, ROC AUC) | Score | Against random |
     |---|---|---|
     | random patients | 0.8411 | |
     | grouped by treatment box (8 packs, one hospital) | 0.8418 | +0.001 (SE 0.0024), noise |
     | random, with the training rows' box death rate as a feature | n/a | +0.004 (SE 0.001) |

   * **Consistency:** the fill-in step already has this branch: "Does the data contain a key for them?" with its
     no-key leaf (covertype, Random with `ForcedIIDFromGrouped`)[^8]. With a hospital key, heart_disease and
     gossis_icu_hospital_mortality hold out hospitals.
   * **Panel:** the split auditor, the precedent checker, the advocate and the critic all propose option A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | New no-key question under the place step | under "yes" (several places), ask "Does the data contain a key for them?": yes leads to `L-PLACE.groups`, no to a new leaf "Random · `ForcedIIDFromGrouped` (several places, no key)", worded like the fill-in step's no-key leaf; `split_leaf` takes the new ID | each answer is true; matches the fill-in step and the group-basis rule's own wording[^3]; `crash_head_injury_outcome` lands right | a tree change; the split-tree tests need the new leaf ID |
     | B | Widen `L-PLACE.random` | retitle it "one place, or several without a key" and list this dataset | smallest change | one leaf for two facts; the question above it stays untrue for this case |
     | C | List this dataset under `L-PLACE.random` as written (implemented) | the definition's `split_leaf` today; the tree is unchanged, so the split-leaf test fails | no tree change | records a false fact: the data is not one place; the test stays red |
     | D | Ask the trials unit for the site and the country | a request in Andrej's name; the data would reach `L-PLACE.groups` | the use case's split; the income-level predictor back | depends on the unit's answer; a release we could not ship as it is |

   * **Recommendation:** A, and D only if Andrej wants to ask. **Decision:** A, B, C or D?

   **Notes for the AI:** until the tree changes, `test_split_leaf_lies_on_the_walk_from_the_collection_type` in
   `tests/test_split_tree.py` fails for this dataset ("L-PLACE.random says no v0.2 definition reaches it"). On A, in
   the tree's place step, `[PLACE.several]` becomes "Does the data contain several of
   those places or groups?" with "yes →" leading to a new question "Does the data contain a key for them?"
   (`[PLACE.key]`): yes → `L-PLACE.groups` (unchanged), no → **Random · `ForcedIIDFromGrouped` (several places, no
   key)** [`L-PLACE.no-key`], "Random; the transfer to an unseen place stays untested, and the share of test rows
   whose place sits in training goes in the group basis. Examples: crash2_trauma_early_death."; then set
   `split_leaf = "L-PLACE.no-key"` and re-run `tests/test_split_tree.py`. `L-PLACE.random` keeps "No v0.2 definition
   reaches it yet." On B, retitle `L-PLACE.random` and replace that sentence with "Examples:
   crash2_trauma_early_death." Only a reviewer changes the tree.

   [^2]: **SPLIT-36** (Should): a definition's split is decided by walking the decision tree from its record's data
     collection type; the first definition to reach an empty leaf goes to a reviewer (Andrej, 2026-11-16).
   [^3]: **SPLIT-35** (Should): when the use case holds out a group the data cannot key, the split is random and the
     definition carries `ForcedIIDFromGrouped`, with a group basis naming the group, why it cannot be keyed, and the
     overlap left.
   [^8]: **SPLIT-36** (Should): the tree's fill-in step asks "Does the data contain a key for them?" and sends "no" to
     its no-key leaf, Random with `ForcedIIDFromGrouped` (covertype).

   **Andrej (2026-12-01, ok):** As implemented (C).

   **Resolved (2026-12-01, Andrej):** C: the dataset stays listed under `L-PLACE.random` as written; no tree change.
   Another definition now reaches `L-PLACE.random`, so the split-tree test passes. Nothing changed in `dataset.py`; the
   record has the CC line.

3. **Keep `ForcedIIDFromTemporal` as the time basis beside `ForcedIIDFromGrouped`?**

   * **Problem:**
     - The definition had no time basis, which the group-basis rule asks for beside `ForcedIIDFromGrouped`[^4].
     - The panel agreed on `UnseenGroup`, but the repository's check rejects it, because a random split holds out
       no groups.
     - `ForcedIIDFromTemporal` is now implemented: it passes the check and names a new hospital as the use case's
       question, with later patients untested.
   * **Background:** the rows are dated (randomisation, May 2005 to January 2010) and the model is used on later
     patients; `Timeless` and `RetrospectiveFillIn` do not fit, and `StationaryRelation` or
     `AssumedStationaryRelation` only a person sets[^5].
   * **Experiments:** the stationary-relation test on the newest three half-years (split auditor; LightGBM, forward
     against contemporaneous training of equal size):

     | Period | Test rows (deaths) | Forward | Contemporaneous | Gap (SE) |
     |---|---|---|---|---|
     | 2008-07..12 | 3,486 (480) | 0.823 | 0.823 | +0.001 (0.003) |
     | 2009-01..06 | 3,169 (458) | 0.797 | 0.806 | -0.009 (0.004) |
     | 2009-07..2010-01 | 2,910 (428) | 0.808 | 0.824 | -0.016 (0.004) |

     The reading leans not flat; the death rate falls from 19.0% (2005) to 14.7% (2009).
   * **Consistency:** mic and breast_cancer_prediction carry `ForcedIIDFromTemporal` with measured drift counted
     against stationarity. bioresponse has an open issue on dropping `ForcedIIDFromGrouped`; its answer applies here
     too.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `ForcedIIDFromTemporal` (implemented) | its reason names a new hospital as the use case's question, later patients untested, and the three gaps above | passes the check; follows mic and breast_cancer_prediction | the tag speaks of time while the use case's question is place |
     | B | `StationaryRelation`, set by Andrej | the relation declared stable over time | no forced tag | the test leans not flat, so unsupported |
     | C | Let `UnseenGroup` sit on a random split beside `ForcedIIDFromGrouped` | a code change in the time-basis check | most faithful to the use case | changes what `UnseenGroup` means for every definition |

   * **Recommendation:** A. **Decision:** A, B or C?

   **Notes for the AI:** `UnseenGroup` on this split raises `meta_time_basis_regime` (an error). The reason text is
   in `time_basis` in the definition. On B, Andrej's `TimeBasis` needs
   `set_by` and `on` and a reason that gives the test's reading. On C, `UnseenGroup` leaves `GROUPED_TAGS` in
   `src/data_foundry/time_basis.py` for a split that has a group basis; a cross-dataset item, not this review.

   [^4]: **SPLIT-35** (Should): "The tag sits beside the time basis (SPLIT-32), which still says why the split is
     not temporal."
   [^5]: **SPLIT-32** (Should): how the data was collected for the use case is information for the split;
     `StationaryRelation` and `AssumedStationaryRelation` are set only by a person.

   **Andrej (2026-12-01, note):** This should be resolved with issue 2 when the tree reaches a new branch.

   **Answer (AI, 2026-12-01):**
   * You tie the time basis to the tree's place step.
   * Issue 2 was decided C on 2026-12-01: the dataset stays under `L-PLACE.random` and the tree gains no branch now.
   * So this issue stays open, with `ForcedIIDFromTemporal` as implemented, until the tree gains a "several places, no
     key" branch; it is decided with that branch.

   **Andrej (2026-12-01, discuss):** Shouldn't this be settled by the decision tree? If not there might be a rule needed?

   **Answer (AI, 2026-12-01):**
   * You ask whether the split tree decides the time basis here, and if not, whether a rule is missing.
   * **The walk:** the record's type is a dated event log; its first question sends a use case at a hospital the
     data does not contain to the place step[^a3-1]. The place step's question on several places was answered by
     issue 2 (C): the dataset sits at `L-PLACE.random`, "Random · `ForcedIIDFromGrouped` (one place, the transfer
     untested)". The walk reaches that leaf and settles the split: random patients with `ForcedIIDFromGrouped`.
   * **What the leaf does not give:** a time basis. The tree says a `ForcedIIDFromGrouped` leaf "sits beside a time
     basis, which the leaf or the type's other answers give"[^a3-2]. This leaf names none. The type's other answer for
     later patients leads to the order and windows step, which gives a temporal split, not a tag beside a random one.
     The tree's rule for a use case that meets both another place and a later time says only that the time basis
     "names the later time as untested", not which tag. `UnseenGroup`, which the group question of the time-basis
     rule would give, is refused by the check on a random split[^a3-3].
   * **So the tree does not settle it:** the question has no leaf, and a rule is needed. The two other definitions at
     this leaf, `deafness_gene_carrier_hearing_loss` and `pheochromocytoma_paraganglioma_metastasis`, both carry
     `ForcedIIDFromTemporal`, but their rows have no date (time lost). This dataset is the first at the leaf with dated
     rows, so it is the first to ask whether the date changes the tag.
   * **Nothing new was measured:** the forward against contemporaneous test of the issue's table stays the evidence
     (gaps +0.001, -0.009 and -0.016 ROC AUC, SE about 0.004, on the binary target): the relation leans not flat.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Rule: a random place leaf takes `ForcedIIDFromTemporal` (implemented tag) | the leaf `L-PLACE.random` (and `L-FILL.no-key` keeps `RetrospectiveFillIn`) names its time basis: `ForcedIIDFromTemporal` where the samples arise over time, dated or not, with the later time untested and, where the rows are dated, the stationary-relation reading in it; `Timeless` where time cannot affect the target | settles this issue and every later case at the leaf; matches all three definitions there; no code change | a tag about time on a split whose question is place, as issue 3 A already says |
     | B | Rule: dated rows at a random place leaf take the order step | where the place cannot be keyed but the rows are dated, the split becomes windows on the date (here randomisation, 2005-2010), the place transfer named untested | tests the one shift the data can show (the reading leans not flat) | overturns the tree's place-before-time rule for one leaf; changes this split and its scores |
     | C | Code: `UnseenGroup` allowed beside `ForcedIIDFromGrouped` | issue 3 C: the time-basis check accepts `UnseenGroup` on a random split that has a group basis | names the use case's real question | changes what `UnseenGroup` means for every definition |

   * **Recommendation:** A: it closes the gap the walk found with the tag every definition at the leaf already
     carries, and keeps place before time. The rule text is drafted for the knowledge files; once it is in, this issue
     resolves as its option A. **Decision:** A, B or C?

   **Notes for the AI:** on A, nothing changes in `dataset.py`; the leaf text and a sentence in the group-basis rule
   are a knowledge-file change for the main session. On B, replace the random split by `temporal` on the
   randomisation date with the windows the order step gives, keep the group basis as the untested transfer, re-run
   `dataset check` and the task and time probes. On C, a code change in the time-basis check, a cross-dataset item.

   [^a3-1]: **SPLIT-36** (Should): the split is decided by walking the tree from the record's collection type; a
     question no answer fits goes to a reviewer, and only a reviewer adds a branch.
   [^a3-2]: split_tree.md, "How to walk it": a `ForcedIIDFromGrouped` leaf sits beside a time basis (SPLIT-35).
   [^a3-3]: **SPLIT-32** (Should): a use case that aims at groups the data does not hold is `UnseenGroup`; the
     time-basis check accepts `UnseenGroup` only on a grouped split.

   **Andrej (2026-12-09, ok):** Reply (A): Rule: a random place leaf takes ForcedIIDFromTemporal (implemented tag)

   **Resolved (2026-12-09, Andrej):** A: the time basis stays `ForcedIIDFromTemporal`; the split tree's leaf
   `L-PLACE.random` now names it as its time basis where the samples arise over time, dated or not, with the later
   time untested and, where the rows are dated, the stationary-relation reading in it (`Timeless` where time cannot
   affect the target; the fill-in step's no-key leaf keeps `RetrospectiveFillIn`). `dataset.py` is unchanged; CC
   line in the record.

4. **Keep the fallback ROC AUC, or score by log loss?**

   * **Problem:**
     - Perel's paper judges the model by discrimination (the C statistic) and calibration side by side, naming no
       single criterion, so there is no source metric[^6].
     - The fallback is ROC AUC, the C statistic[^7].
   * **Effect on the task:** ROC AUC ignores whether the stated risk is right; the ranking of models is unchanged
     here (table).
   * **Panel:** the domain practitioner would take log loss: the published tool gives a stated risk the clinician
     acts on.
   * **Experiments:** the two metrics rank the three models the same:

     | Model | ROC AUC | Log loss |
     |---|---|---|
     | Perel's core inputs (age, GCS, systolic BP) | 0.813 | 0.3352 |
     | logistic, all 12 | 0.825 | 0.3289 |
     | boosting, all 12 | 0.839 | 0.3180 |

   * **Consistency:** heart_disease, framingham_heart_study_fhs and cirrhosis_patient_survival_prediction (two
     criteria, none deciding) took the fallback ROC AUC.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `roc_auc` (implemented) | the fallback | Perel's C statistic; the three precedents | ignores calibration |
     | B | `log_loss` | a strictly proper rule | scores the stated risk the tool gives | departs from the binary fallback and the precedents |

   * **Recommendation:** A: a stated risk the clinician acts on does not set this case apart, since the
     cirrhosis and Framingham models are used the same way, as an absolute risk, and took ROC AUC; the two metrics
     rank the models alike here, so a switch would change no ranking and break with the precedents.
     **Decision:** A or B?

   [^6]: **MET-5** (Should): a paper that reports several metrics side by side without naming the one that decides
     has no unique original: declare the fallback.
   [^7]: **MET-8** (Should): prefer the probabilities; the fallback is `roc_auc` for binary tasks.

   **Andrej (2026-12-01, ok):** As implemented (A).

   **Resolved (2026-12-01, Andrej):** A, for the binary target: the ok kept the fallback ROC AUC for all-cause death,
   which no longer exists. Issue 5 b replaces it with four classes, which take option b's metric, the multiclass
   fallback log loss (MET-8); `metric` stays `Metric.fallback` with its reason rewritten for the cause of death.
   `dataset check` reports log_loss (lower is better), 0 errors, 0 warnings. The record has the CC line.

5. **Add a second trauma task, death from bleeding within 28 days, as a sibling?**

   * **Problem:**
     - The target mixes head-injury deaths (about 40%) with bleeding deaths (35%), which suits overall triage and
       Perel's model.
     - The decisions the use case names (imaging, surgery, transfusion) aim at bleeding; the outcome form's cause of
       death gives that target.
   * **Effect on the task:** today's target rewards predicting head-injury deaths the named decisions do not act on.
   * **Experiments:** 1,063 bleeding deaths (5.3%); ROC AUC, domain practitioner's runs:

     | Model | ROC AUC |
     |---|---|
     | logistic, all 12 | 0.787 |
     | boosting, all 12 | 0.803 |
     | Perel's core inputs | 0.763 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | One task (implemented) | all-cause death within 28 days | Perel's published task | the bleeding decisions are scored on a mixed target |
     | B | Add the sibling | a second folder on the same patients, target built from the cause of death | the haemorrhage-control decision directly | two tasks on one cohort; no published model for it |

   * **Recommendation:** A, unless the benchmark wants a second trauma task. **Decision:** A or B?

   **Andrej (2026-11-30, discuss):** Can we construct a three-class classification task with it as no-death,
   head-injury death, and bleeding death?

   **Answer (AI, 2026-11-30):** Yes, but only with the other causes of death as a fourth class; which target should
   the task have?

   * **Problem:**
     - A quarter of the deaths within 28 days have a cause other than head injury or bleeding, so a three-class target
       of exactly those classes has to drop or reassign 789 deaths.
     - Dropping them selects rows by their outcome and makes the task easier than in use; calling them "no death" is
       false.
     - The classes the note asks for separate well, and a model of them loses nothing on all-cause death.
   * **Background:**
     - What was checked: the outcome form's cause-of-death coding, whether a cause target suits the entry-form
       inputs, the use case and a metric, and LightGBM (300 trees, untuned) on the binary and the multiclass targets,
       3 folds x 3 repeats of random patients stratified by the binary label, the same folds for every target.
     - The coding: one main cause per death, ticked by the hospital's clinician on the outcome form from seven codes;
       every one of the 3,076 deaths within 28 days has one, so there is no "unknown" code. The "other" code's free
       text holds sepsis, ARDS, respiratory failure, mixed causes ("bleeding & head injury", "head injury & multi
       organ failure", about 20) and "Missing data" (14). The 10 deaths after day 28 stay "no death".
     - The inputs: all twelve are on the entry form, before randomisation; the cause is only the target. The Glasgow
       Coma Scale carries the head-injury deaths, blood pressure and heart rate the bleeding deaths.
     - The use case: the decisions it names differ by cause (haemorrhage control and transfusion for bleeding, imaging
       and neurosurgery for a head injury), so a risk per cause matches them more closely than all-cause death[^10].
     - The metric: a multiclass target takes the fallback log loss[^9]; Perel's C statistic is for all-cause death,
       and no source publishes a model of the causes.
   * **Experiments:** the causes of the 3,076 deaths within 28 days:

     | Cause | Deaths | Share | Median day of death |
     |---|---|---|---|
     | head injury | 1,224 | 39.8% | 2 |
     | bleeding | 1,063 | 34.6% | 0 |
     | multi organ failure | 442 | 14.4% | 3 |
     | other | 266 | 8.6% | 2 |
     | pulmonary embolism | 39 | 1.3% | 5 |
     | myocardial infarction | 29 | 0.9% | 2 |
     | stroke | 13 | 0.4% | 4 |

     The targets, LightGBM, mean over the 9 folds (SD of the binary ROC AUC 0.004, of the log losses at most 0.006):

     | Target | Rows | Class counts | Log loss (constant) | ROC AUC, all-cause death | ROC AUC per class against the rest |
     |---|---|---|---|---|---|
     | binary, all-cause death (implemented) | 20,124 | 17,048 / 3,076 | 0.317 (0.428) | 0.840 | |
     | four classes: alive, head injury, bleeding, other death | 20,124 | 17,048 / 1,224 / 1,063 / 789 | 0.451 (0.593) | 0.839 | head 0.920, bleeding 0.808, other 0.722 |
     | three classes, the other deaths dropped | 19,335 | 17,048 / 1,224 / 1,063 | 0.309 (0.445) | 0.863 | head 0.925, bleeding 0.816 |
     | three classes: alive, bleeding, any other death | 20,124 | 17,048 / 1,063 / 2,013 | 0.401 (0.526) | 0.839 | bleeding 0.808, other 0.847 |
     | binary sibling: bleeding death against the rest | 20,124 | 19,061 / 1,063 | | | bleeding 0.806 |

     All-cause death read off the four-class model (one minus the probability of "alive") scores as the binary
     model does (0.839 against 0.840). Dropping the 789 other deaths raises it to 0.863 on the rows left: those deaths
     are later and harder to foresee (multi organ failure, sepsis), and a model in use meets them.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | One binary task, all-cause death (implemented) | as now; ROC AUC | Perel's published task and C statistic; no cause attribution needed | the bleeding and head-injury decisions are scored on one mixed target |
     | b | Four classes replace the binary target | alive, head-injury death, bleeding death, other death; log loss; every row kept | the classes asked for, with the rest kept honest; matches the decisions the use case names; all-cause discrimination unchanged (0.839) | no published model of the causes; the cause is one clinician's attribution, some mixed; "other death" is a mixed class (0.722) |
     | c | Three classes, the other deaths dropped | alive, head-injury death, bleeding death; 19,335 rows | exactly the classes asked for | drops 789 deaths (26%) by their outcome, an easier task than in use (0.863 against 0.839) |
     | d | Three classes: alive, bleeding death, any other death | head-injury deaths merged with the other causes; every row kept | keeps the rows; isolates the haemorrhage-control decision | head-injury death loses the class the note asks for |
     | e | Keep the binary task and add a bleeding sibling | the issue's B: a second folder, bleeding death against the rest | Perel's task stays; the bleeding decision gets its own target | two tasks on one cohort[^11]; the head-injury distinction is lost there too |

   * **Recommendation:** b: it gives the three classes asked for without a selection on the outcome, in one task
     instead of two on the same patients, and it keeps what the binary task measures; a stays the safe choice if
     Perel's published task and metric should be what the benchmark scores. Under b, issue 4's metric question is
     settled by the target (log loss). **Decision:** a, b, c, d or e?

   [^9]: **MET-8** (Should): with no fixed threshold metric or unique source metric, score classification by "the
     fallback, `roc_auc` for binary and `log_loss` for multiclass tasks".
   [^10]: **USE-5** (Must): "Predict what the actor would act on, at the resolution they act on it."
   [^11]: **PROV-7** (Must): "Records that share a source but give different tasks are not duplicates. The comments
     say why they are distinct."

   **Andrej (2026-12-01, change):** Reply (b): Four classes replace the binary target. The four task target is the
   most reasonable for triaging since it is the one that actually can steer treatment decisions

   **Resolved (2026-12-01, Andrej):** b: four classes replace the binary target. `dataset.py`: the target
   `outcome_28_days` (was `died_within_28_days`) is Alive, Head injury death, Bleeding death or Other death, built from
   the death date and the outcome form's main cause (`CAUSE_CLASSES`; the other five codes are Other death; every death
   within 28 days has a cause, asserted); `problem_type` multiclass; the metric the fallback log loss; `task_summary`
   (question, use case, predicted, fit reason), the target bullet of `curation_comments` and the binary figures in the
   group and time bases (dated) rewritten. Record: `problem_type` Multiclass Classification, the CC line. `dataset
   check`: 0 errors, 0 warnings, 2 info; 20,124 rows, 12 features, random 3 x 3 folds; classes 17,048 / 1,224 / 1,063
   / 789. Task probe (log loss): dummy 0.593, best single feature (GCS total) 0.489, linear 0.458, LightGBM untuned
   0.482; LightGBM 3 x 3 folds 0.462 ± 0.008, all-cause death read off it ROC AUC 0.835.

6. **Heart rates under 30/min: keep the 74 as recorded, set them missing where the systolic BP is 60 mmHg or more, or set all 74 missing?**

   * **Problem:**
     - The definition's note reads the 74 heart rates of 3-28/min left after the swap as entry slips, yet keeps them "as recorded"; the cleaning rule keeps values as recorded only when they are unusual and makes impossible ones missing[^i6-clean11].
     - 62 of the 74 have a systolic BP of 60 mmHg or more (57 of 80 or more), 33 have a GCS of 15, and 60 are alive at day 28.
     - No curator decided the keep: it came from a first-round panel fix that swapped back the 6 certain rows and only noted the rest.
   * **Background:**
     - A heart rate of 3-20/min with a normal blood pressure in a conscious patient who survives is not physiology; the same rate with a systolic BP under 60 can be a peri-arrest patient.
     - The values (20, 22, 24, 25, 28) are typical respiratory rates; the 6 rows with a respiratory rate of 60/min or more were swapped back in the first round, and 30 further rows with equal heart and respiratory rates are noted.
     - The first round's column audit offered a remedy that read the outcome (missing "where the patient lived and SBP >= 60") and advised against it; option b below reads the inputs only.
   * **Effect on the task:** 0.4% of the rows, in training and test folds alike; no score effect is expected either way (column auditor), so the question is which values the task presents as measured.
   * **Experiments:** counts on the shipped rows:

     | Count | Recorded (definition note) | Second round | Source of the second-round number |
     |---|---|---|---|
     | heart rate under 30/min | 80 (74 after the swap) | 74 | claim auditor, column auditor |
     | median systolic BP of the 74 | 90 | 90 | claim auditor |
     | deaths within 28 days among the 74 | 18% | 18.9% (14: 9 bleeding, 3 head injury, 2 other) | claim auditor, column auditor |
     | systolic BP 80 mmHg or more | not counted | 57 | column auditor |
     | GCS 15 | not counted | 33 | column auditor |
     | systolic BP 60 mmHg or more (option B) | not counted | 62 (54 alive, 4 bleeding, 2 head injury, 2 other deaths) | count of the second round's issue writer |
     | systolic BP under 60 mmHg | not counted | 9 (5 alive, 3 bleeding, 1 head injury death) | count of the second round's issue writer |
     | systolic BP missing | not counted | 3 (1 alive, 2 bleeding deaths) | count of the second round's issue writer |

   * **Consistency:** the rule's cases set an impossible value missing and keep the row (a cholesterol of 0 at heart_disease, an age of 455 at thyroid_discordant); judging a value against another input of the same row has cases too (trip durations against the distance at 2024_lusaka_mobility_prediction_hackathon, a sensor against its collocated twin at airqo_low_cost_air_quality_monitor_calibration_challenge), and this definition already sets 3 GCS totals missing from their parts.
   * **Panel:** the column auditor raised it and recommends B, or A with the reason stated; the advocate defends A (a slip is not provably impossible in a single row) and calls B the mild fix from the inputs; the critic accepts A with its reason rewritten, or B; the devil's advocate reproduced the counts; the mediator recommends B.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all 74 as recorded (implemented) | the note's reason becomes "a slip is not provably impossible in a single row" | no threshold chosen here | the note calls them slips; the rule keeps only unusual values |
     | B | Set the heart rate missing where it is under 30/min and the systolic BP 60 mmHg or more | 62 rates missing; 12 kept (9 with a BP under 60, 3 without a BP) | a rule from the inputs, never the label; keeps the possible peri-arrest rates | the 60 mmHg threshold is chosen here, not by the source |
     | C | Set all 74 missing | 74 rates missing | simplest; no threshold | also blanks possible agonal rates of peri-arrest patients |

   * **Recommendation:** B: it follows the rule for the rows the note itself reads as slips and keeps the plausible peri-arrest ones; A is reasonable if "impossible" is read per value rather than against the blood pressure. Both the advocate and the critic accept A or B. **Decision:** A, B or C?

   **Notes for the AI:** on B, add a step to `_clean` after the swap (step 4): set `hr` missing where `hr < 30` and `sbp >= 60` (62 rows; a missing `sbp` keeps the rate), and rewrite the note: "74 heart rates under 30/min after the swap: 62 with a systolic BP of 60 mmHg or more set missing as entry slips; 12 kept (9 with a BP under 60, possible peri-arrest rates; 3 without a BP) (CC <date>, Andrej)". On C, set `hr` missing where `hr < 30` after the swap (74 rows) and say so in the note. On A, replace "look like entry slips; kept as recorded" by the reason "kept as recorded: a slip cannot be told from a peri-arrest rate in a single row". On every option, rebuild, re-run `dataset check` and the task probe, and record the CC line.

   [^i6-clean11]: **CLEAN-11** (Should): "Impossible values become missing, and the row stays. Values that are only
     unusual stay."

   **Andrej (2026-12-12, ok):** We keep it as is to avoid making assumptions just for the sake of data cleaning, since
   this is something we only want to do in certain cases. Nevertheless, it should be noted in the curation records.

   **Resolved (2026-12-12, Andrej):** A: all 74 heart rates under 30/min stay as recorded, 62 of them with a systolic
   BP of 60 mmHg or more (9 under 60, 3 without one). The note in `curation_comments` now gives these counts (80
   before the swap, median systolic BP 90, 14 deaths within 28 days) and the reason: a slip is not provably impossible
   in a single row and cannot be told from a peri-arrest rate. Text only: `dataset check` 0 errors, 0 warnings;
   20,124 rows, 12 features. The record has the CC line.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: issues 1, 2 C, 3 A, 5 b and the metric stand; one new issue (6, the heart rates under 30/min the notes call slips); a check that leaves the test quarter's box neighbourhood out of the random control removes most of the forward gap, so time and site cannot be separated, which changes text, not the tag; the rest are changes without a decision (the GCS verbal mask) and text fixes (Ageron et al. 2019 models the bleeding class, the bases' binary figures, the transfers, the duplicates). First round: ship after changes (mediator). Claims: 35, 29 hold, 3 refuted (fixed: the GCS zero count, the late-death range, "the box adds nothing"), 3 untested. Blind review: include with changes; its main concern, GCS parts missing more often than in the hbiostat dictionary, is our recode of a part of 0 to missing, now documented with its count. Task gamer: no exploit above noise (best +0.001; honest tuning +0.006). Agreed: random split, no leak, entry-form inputs. Disputed: the tree branch (SPLIT-36, issue 2), the time basis (SPLIT-32: the agreed `UnseenGroup` fails the check, issue 3), the metric (MET-8, issue 4).

<details><summary>Mediator</summary>

```text
Verdict: ship after changes.
Validity: SEL-1, SEL-2 hold; USE-1, USE-3, USE-5 hold, USE-8 approximate as declared (unseen hospitals, country
  income withheld); LEAK-10, LEAK-16, LEAK-39 hold (task gamer: nothing above noise); SPLIT-35 holds (random,
  ForcedIIDFromGrouped, overlap measured at +0.004); SPLIT-36 triggered: empty leaf and a question no answer fits, to a
  reviewer (issue 1); SPLIT-32 triggered: no time basis, and the panel's agreed remedy `UnseenGroup` fails the check
  (issue 1); PROV-8 holds; PROV-15 holds with a note (copy not compared row by row with the trials unit's CSV).
Value: TP-2, boosting +0.026 over Perel's age/GCS/SBP core, RF-linear +0.021 (SE 0.003): keep. MET-5 no single source
  metric, MET-8 fallback roc_auc (log_loss a weighing call, issue 2).
Quality: CLEAN-10 applied (GCS 0 to missing), 3 totals summed with a missing part fixed; CLEAN-11: 6 certain HR/RR swaps
  swapped back, the rest noted.
Weighed: size +, source + (trial's own CC BY release), gap + (no trauma task), site key withheld -.
For the curator: issue 1 (tree branch and time basis), issue 2 (metric), issue 3 (3 undated deaths, confirm).
```

**The decisive fact the debate missed**

Advocate, critic, split auditor all settle the missing time basis on `TimeBasis("UnseenGroup", ...)`. The code refuses
it: `src/data_foundry/time_basis.py` lists `UnseenGroup` in `GROUPED_TAGS` ("Tags that hold out whole groups: they need
a `grouping`"), and `_split_problems` raises `meta_time_basis_regime` (error): "`UnseenGroup` holds out whole groups;
the split has none." The random split has no grouping, so the agreed line would turn an info into an error. The
tags that pass beside `ForcedIIDFromGrouped` on a random split are `ForcedIIDFromTemporal` (an AI may set it),
`StationaryRelation` or `AssumedStationaryRelation` (a person only), or `Timeless`/`RetrospectiveFillIn` (neither fits:
the rows are dated and the use case is forward). So the time basis joins the tree question as one reviewer decision
(issue 1), not a change to apply now.

**Changes to make now (no decision needed)**

All in `datasets/_dev/tabarena-v0pt2/crash2_trauma_early_death/dataset.py` unless named. Both advocate and critic
accept each one; none moves a fold.

1. **Late-death range** (writing; claim audit): in `curation_comments`, Target bullet, "Ten deaths dated 33 to 397 days"
   -> "Ten deaths dated 30 to 397 days".
2. **GCS count and the 3 summed totals** (CLEAN-10): in `_clean`, before step 3, set `gcs` missing where
   `gcsverbal == 0` and `gcs == gcseye + gcsmotor` (3 rows; the total was summed with a part not assessed). Rewrite the
   `GCS_PARTS` docstring and the Missing values bullet: "1,642 rows have a part of 0: in 1,639 all three parts are 0 and
   the total differs from their sum; in 3 only the verbal part is 0 and the total equals eye + motor, so those 3 totals
   are set missing too; the total, recorded in all but 26 rows, stays as recorded otherwise." (23 + 3 = 26; recount on
   the build.)
3. **HR/RR swaps** (CLEAN-11; column audit option B): in `_clean`, swap `hr` and `rr` where `hr < 30` and `rr >= 60`
   (6 rows, a swap visible in the row). Add a Note bullet: "80 heart rates under 30/min (74 after the swap; median SBP
   90, 18% deaths) and 30 rows with equal heart and respiratory rates look like entry slips; kept as recorded."
4. **Age 1** (CLEAN-11, note only): Note bullet on age: "five patients are recorded under 16 (one aged 1, the next
   youngest 14) ...".
5. **Use case wording** (USE-1; domain practitioner C): `use_case` "to triage the patient and speed up imaging, surgery
   and tranexamic acid" -> "to triage the patient and speed up imaging, surgery and transfusion". Tranexamic acid has
   been given to every eligible patient since the trial, without a risk estimate.
6. **Treatment-arm bullet** (USE-3; precedent issue C, option a): cut "It would not be one either: ... as routine."
   Keep: withheld by the release, its effect 14.5% vs 16.0% stays in the label, box and pack numbers do not reveal it.
   The cut sentence would set a precedent against cirrhosis_patient_survival_prediction (keeps `Drug`) without a
   curator decision.
7. **Overlap in numbers** (SPLIT-35; claim audit, split audit): `group_basis`, replace the last sentence with "Overlap
   left: test patients have patients of their own hospital in training. Grouping by box moves ROC AUC by -0.001
   (SE 0.002); the training rows' death rate of the patient's box adds +0.004 (SE 0.001), a lower bound of the
   optimism for a new hospital. Calibration at a new hospital, where Perel's income term is missing, is not measured."
8. **Provenance note** (PROV-15): Provenance bullet, add "The copy was not compared row by row with that CSV. Data
   Compass gives 46 fields; the dictionary and the copy have 44: the withheld treatment code is one, the other is
   unexplained."
9. **REVIEW.md issue text** (editor): builder issue 1 says the box and date were "measured to add nothing"; give
   +0.004 (box rate) and +0.001 (date). Drop the `StationaryRelation` offer built on the 0.833 vs 0.835 control (its
   training rows span all periods; it is not the stationary-relation test).
10. **Do not apply the builder's split_tree.md draft** (SPLIT-36): listing crash2 as the example of `L-PLACE.random`
    ("one place") records a false fact; it waits for issue 1. The failing
    `test_split_leaf_lies_on_the_walk_from_the_collection_type` stays failing until the reviewer decides.

**Issues for the curator, ranked**

**1. Split leaf and time basis: a trial of 274 hospitals with no hospital key (P4; SPLIT-36, SPLIT-35, SPLIT-32, Should)**

- **Problem:** the place step asks `[PLACE.several]`; "yes" needs a key, "no: one place" is false. The leaf reached
  (`L-PLACE.random`) is empty, so the first case goes to a reviewer (Andrej, 2026-11-16). The definition also has no
  time basis, and the agreed `UnseenGroup` fails the check (above).
- **Effect:** the split is the same under every option (random, `ForcedIIDFromGrouped`); what changes is the tree text,
  the `split_leaf` ID, the time-basis tag, and what `crash_head_injury_outcome` (same trials unit, same withheld site)
  inherits.
- **Evidence:** grouped by box 0.8418 vs random 0.8411 (SE 0.0024); box rate +0.004. Forward vs contemporaneous on the
  last three half-years: +0.001, -0.009, -0.016 (SE about 0.004): leans not flat. Death rate 19.0% (2005) to 14.7%
  (2009). Temporal windows (builder C) answer the later-time question; the use case's is another hospital, and the tree
  sends place-and-time to the place step.
- **Options for the tree:** (a) a no-key question under `[PLACE.several]` with its own leaf, like `L-FILL.no-key`
  (split auditor, precedent checker, both debaters); (b) widen `L-PLACE.random`'s title; (c) the builder's draft as
  written (records a false fact).
- **Options for the time basis:** (i) `ForcedIIDFromTemporal`, its line naming a new hospital as the use case's
  question, later patients untested, the three gaps above; passes the check, matches mic and breast_cancer_prediction
  (drift counted against stationarity); (ii) `StationaryRelation`, signed by a person; the right test leans not flat,
  so unsupported; (iii) a code change letting `UnseenGroup` sit on a random split beside `ForcedIIDFromGrouped`;
  most faithful to the use case, but it changes what `UnseenGroup` means for every definition.
- **Also:** (D) request site and country from the trials unit in the curator's name; would reach `L-PLACE.groups`.
- **Recommendation:** tree (a); time basis (i). **Decision:** tree a/b/c; time basis i/ii/iii; ask for the site key?
- Dependency: bioresponse has an open issue on dropping `ForcedIIDFromGrouped`; its answer applies here too.

**2. Metric: fallback `roc_auc` or `log_loss` (P6; MET-5, MET-8, Should; a weighing call)**

- **For roc_auc:** it is Perel's C statistic; heart_disease, framingham_heart_study_fhs and
  cirrhosis_patient_survival_prediction (two criteria, none deciding) took the fallback.
- **For log_loss:** the published tool gives a stated risk the clinician acts on; Perel weigh calibration equally
  (domain practitioner).
- **Measured:** the two rank the three models the same (Perel core 0.813 / 0.3352; logistic 0.825 / 0.3289; boosting
  0.839 / 0.3180).
- **Recommendation:** keep `roc_auc`; a switch needs a fact that sets this case apart from the three precedents.

**3. Three deaths without a date (builder issue 2; P3, USE-5)**

Drop (implemented, 20,124 rows) or keep as No (20,127, Perel's count, likely wrong labels). Every panel member says
drop; how Perel counted them is untested. **Recommendation:** drop; confirm.

**4. Row-level check of the copy (P5; PROV-15, Must; a person's task, not a gate)**

The trials unit's CSV sits behind a browser check. 20,207 rows, the dictionary's 44 names and Perel's 3,076 deaths all
reproduce; the task gamer's 8% unmatched rows are our own GCS mask (1,642 rows, 8.2%). Both debaters agree: a note now
(change 8), the comparison on the human-check list, reopen on a difference.

**5. Optional: a bleeding-death sibling target (domain practitioner D)**

28-day death from bleeding (1,063 deaths, 5.3%; boosting 0.803). A new task, not a replacement; only if the benchmark
wants a second trauma task.

**Agreed facts**

- 20,124 patients x 12 entry-form features, 3,076 deaths (15.3%), Perel's count; every outcome-form column dropped
  (alone about 0.999).
- Release: LSHTM Data Compass doi 10.17037/DATA.10, CC BY 3.0, 2015; site, country and treatment code withheld.
- No leak: single best feature GCS 0.774; all features 0.839-0.842; missing indicators at most 0.516; format 0.550.
- Box effect small: r = 0.16 raw; box-grouped -0.001; box rate +0.004.
- Refuted text: GCS count (1,642, not 1,639), late-death range (30, not 33), "box adds nothing".
- 9 test folds, 1,025-1,026 deaths each; a constant prediction scores 0.500.

**Task gamer's exploits mapped**

| Exploit | Gain | Rule | Known? | Issue? |
|---|---|---|---|---|
| kNN(5) label as a feature | +0.0010 | LEAK-16 (copies, near-copies across the split) | yes: builder's 0.3% natural copies, rounded vitals | no, inside noise (single-split ±0.005) |
| Exact-copy label | +0.0004 | LEAK-16, LEAK-19 | yes, same | no |
| Counts over train+test | -0.0014 | LEAK-13, LEAK-30 (all-row transforms) | yes: no transforms | no |
| Format and missingness features | 0.0000 (0.567 alone) | LEAK-39 (recording by class) | yes: probe 0.550 | no |
| Row position | -0.0010 | order/id leak (time probe) | yes: ids dropped, rows shuffled | no |

The definition has no `Potential leak, kept on purpose:` note and needs none. Honest tuning gains +0.0061, six times
the best exploit. The gamer's other remarks are known: `source` channel mortality (dropped), 21 rows past 8 h (noted),
mortality 6.7% in 2010 (end of recruitment, split audit).

**Consistency with precedent**

- Metric, inputs, site proxies dropped, collection type: consistent (heart_disease, gossis, covertype, bioresponse).
- Time basis: missing today departs from every other v0.2 definition; option (i) follows mic and
  breast_cancer_prediction. Option (ii) would depart from them; drift is measured here.
- Randomisation date dropped against the actor test (Andrej, 2026-11-12): the stated reason is SPLIT-35 (a site's
  enrolment period in a random split), and it adds +0.001, so it decides nothing. Not raised.
- Treatment-arm sentence cut (change 6) keeps cirrhosis_patient_survival_prediction unchallenged.
- GCS kept numeric: gossis decodes its parts because its codebook gives words; this dictionary gives only ranges.

</details>

<details><summary>Claim audit</summary>

Verdict: the definition's substance holds. 35 claims: 29 hold, 3 refuted (two wrong counts in the notes and one
wording that overstates a null result), 3 untested. Nothing refuted changes the task, the split or the metric.

Data: `crash2.dta` from the warehouse, rebuilt as `_clean` does; the shipped folds from the participant kit; the
trials unit's dictionary PDF; Data Compass and DataCite metadata; the abstracts of Perel et al. 2012 (BMJ e5166) and
CRASH-2 (Lancet 2010) from Europe PMC. Models: LightGBM, 5-fold x 2 repeats, ROC AUC.

**Claims**

| # | Claim (source) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 1-2 | Question; use case is triage, as Perel et al. built the model for (task_summary) | read Perel abstract | holds | "assisting in triage and potentially shortening the time to diagnostic and lifesaving procedures (such as imaging, surgery, and tranexamic acid)"; "probability of death at the point of care" | USE-1 |
| 3 | 274 hospitals, 40 countries, within 8 h, May 2005 to Jan 2010 (row) | Lancet abstract; randomisation dates | holds | Lancet: 274 hospitals, 40 countries, within 8 h; dates 2005-05-19 to 2010-01-23 | - |
| 4, 21 | Target: dated death <= 28 days after randomisation; 3,076 of 20,124 (15.3%); Perel's count | recompute | holds | 3,076 / 20,124 = 15.29%; Perel: 3,076 of 20,127; Lancet: 1,463 + 1,613 = 3,076 of 10,060 + 10,067 = 20,127 analysed. Trial says "within 4 weeks of injury", we count from randomisation (<= 8 h later); with whole-day dates only the 4 deaths on day 28 sit near the edge | USE-5 |
| 21 | "Ten deaths dated 33 to 397 days after randomisation are No" (curation_comments) | list them | **refuted (count text)** | 10 deaths, dated 30, 32, 33, 35, 37, 40, 266, 343, 384, 397 days: the range is 30 to 397 | writing |
| 5, 16 | Inputs are entry-form items before randomisation (known) | dictionary | holds | all 12 kept columns are Patient Entry Q.4 to Q.14; every dropped column is Outcome Form, a database number, trial number, date or route (dictionary pp. 2-7) | USE-3, LEAK-10 |
| 6, 11, 12 | Release withholds hospital and country; use case meets unseen hospitals | Data Compass text | holds | "Excluded are site name, site identifier, country and treatment code ... may be obtained on direct request" | SPLIT-35 |
| 7, 22 | 80 rows without outcome form; 3 with cause but no date, no discharge | count | holds | outcomeid missing: 80; cause without ddeath: 3, all "multi organ failure", ddischarge missing in all 3 | - |
| 8, 27 | Country income level (a Perel predictor) withheld | Perel abstract | holds | "geographical region (low, middle, or high income country)" is in the final model | USE-8 |
| 9 | DOI 10.17037/DATA.10, CC BY 3.0, issued 2015 | DataCite API; Data Compass page | holds | DataCite publicationYear 2015 (Issued); page: "Creative Commons: Attribution 3.0" | PROV-8, EV-4 |
| 10 | hbiostat permission text; file crash2.dta | saved page | holds | text quoted exactly on hbiostat_data_index.html; crash2 page: "generously supplied by the ...", "created from the study team's csv file" | EV-4 |
| 13 | Each box of 8 packs went to one hospital; 2,719 boxes, median 8 | Lancet; count | holds | Lancet: "Randomisation was balanced by centre, with ... a block size of eight"; 2,719 boxes, median 8 | - |
| 14 | Death correlates 0.16 with the leave-one-out death rate of the box | recompute | holds | r = 0.157 (20,070 rows in boxes of 2+) | - |
| 15 | Test patients share hospitals with training, so the score is optimistic for a new hospital | box as site fragment, below | holds in direction, small | grouped by box 0.8420 vs random 0.8415 (base features); see the refuted wording below | SPLIT-35 |
| (builder issue 1) | "the box and date measured to add nothing" (builder_report, issue 1 options table) | out-of-fold box death rate as a feature, paired over 10 folds | **refuted (size)** | base 0.8415; + box death rate (training rows only) 0.8453, paired +0.0038, SE 0.0008; + date and entryid +0.0010, SE 0.0004; + entry route 0.8428. The builder's test fed boxid as a number, which cannot express a box effect | SPLIT-35 |
| 17, 30, 31 | Copy = release: 20,207 x 44, the dictionary's 44 variables minus the type letter; Data Compass says 46 fields | count; dictionary | holds | 20,207 x 44; the dictionary lists 44 variables (pp. 2-7), names match after dropping i/n/b/s/d prefixes; Data Compass text says 46 and also that box and pack form one 6-digit id, so the 46 is unexplained but not ours | PROV-15 |
| 17, 34 | The copy equals the trials unit's CSV | not reachable (browser check) | untested | counts, columns and the 3,076/20,127 reproduction tie it; no row-level compare | PROV-15 |
| 18, 19 | freeBIRD behind a browser check; files read | builder's access log | holds (not retested) | - | - |
| 20 | Treatment withheld; effect 14.5% vs 16.0% | dictionary p. 1; Lancet | holds | "EXCLUDED ... TREATMENT CODE"; Lancet 1,463 (14.5%) vs 1,613 (16.0%) | USE-3 |
| 20 | Box/pack numbers do not reveal the arm; leading digit has one death rate | death rate by digit | holds | digits 2/3/4/5/8/9: 0.153/0.166/0.151/0.129/0.154/0.161 (3, 5, 9 have ~300 rows each) | LEAK-10 |
| 23 | entryid tracks the date (Spearman 0.98) | recompute | holds | 0.978 | - |
| 24 | "a GCS part of 0 ... total differs from the sum of the parts in all 1,639 such rows" | count per part | **refuted (count)** | eye 0: 1,639, motor 0: 1,639, verbal 0: 1,642. 1,642 rows have a 0; in 1,639 the total differs; in 3 only verbal is 0 and the total equals eye + motor + 0 (5, 8, 10), so their total was summed with the 0. The code masks all 1,642 zeros (right), and keeps those 3 totals | CLEAN-10 |
| 24 | Total recorded in all but 23; other dictionary missing codes do not occur | count | holds | gcs missing 23; injurytime 0/999: 0; sbp 0/999: 0; rr 0: 0 | CLEAN-10 |
| 25 | 5 under 16; 21 more than 8 h after injury | count | holds | 5; 21 | - |
| 26 | GCS stays numeric; dictionary gives no words per level | dictionary | holds | codes are "Range 1 to 4/6/5", no labels | CLEAN-14 |
| 28, 33 | Metric fallback roc_auc; Perel judge C statistic and calibration side by side | Perel abstract; MET-2 on the shipped folds | holds | "Discrimination and calibration were satisfactory, with C statistics above 0.80": two criteria, none named as deciding (MET-5), like heart_disease's precedent. 9 test folds of 6,708 rows, 1,025-1,026 deaths each; a constant prediction scores 0.500 through the kit's scorer | MET-5, MET-8, MET-2 |
| 29 | Published model from about ten baseline inputs, externally validated | Perel abstract | holds | 7 predictors, validated on 14,220 TARN patients | - |
| 32 | Randomisation date allows a temporal check | builder's split table | holds | builder ran 3 windows (0.833 vs 0.835 at equal training size) | SPLIT-7 |
| 35 | Tags and collection_period 2005-2010, year 2015 | dates; DataCite | holds | 2005-05 to 2010-01; DataCite 2015 | - |
| (implied) | Label is the trial's outcome for every patient | status of the alive | holds, noted | of 17,038 alive at day 28: 13,681 discharged, 1,969 still in hospital, 1,388 transferred (death after transfer is not followed, as in the trial); no death has a discharge date | USE-5 |
| (implied) | Perel's 20,127 = ours + the 3 undated deaths, so they counted those 3 as alive | Lancet counts | untested | the trial's 3,076 deaths among 20,127 match ours among 20,124 only if the 3 undated deaths are No, or if some day-28 deaths fell outside "4 weeks of injury"; not decidable without the trial's code. Bears on issue 2 | - |
| (implied) | Real, not generated, data | digit preference | holds | systolic BP ends in 0 in 81% of rows, heart rate in 51% | SEL-16 |
| (implied) | No copy across the split | probe | holds | 0.3% of test rows have an exact feature copy in training; 43 groups of identical rows, 1 with both labels | LEAK-16 |

**Refuted and untested, ranked**

1. **Box effect "adds nothing" (builder issue 1, background and option A's "pro").** Encoded as the training rows'
   box death rate, the box adds +0.004 ROC AUC (paired SE 0.0008). Small, and no participant sees the box, so the
   split choice does not move; but the issue text should give the size, not "nothing": it is a lower bound of the
   site effect a hospital split would remove. Remedy: reword to "the box's death rate adds 0.004; the date 0.001".
2. **GCS zero count (curation note, `GCS_PARTS` docstring).** 1,642 rows have a 0 part, not 1,639; in 3 rows the
   total was summed with the verbal 0 and is low by at least one point. Remedy: fix the count; optionally set
   `gcs_total` missing in those 3 rows (CLEAN-10), or note them. No effect on any score.
3. **Late-death range (curation note).** "33 to 397 days" should be "30 to 397 days". Text only.
4. **Untested: copy vs the trials unit's CSV** (PROV-15). Needs a browser download; already on the builder's
   human-check list.
5. **Untested: how the trial counted the 3 undated deaths.** Leaves issue 2's "Perel evidently kept them as No"
   as a likely reading, not a fact.

Not a finding: the dictionary's cover reads "DATA SET CRASH-2 DATA FOR SUNGAI BULOH" (a site's template); the file
holds all 20,207 patients.

**Builder checklist (standing in for the verifier)**

Items marked pass with no test behind them:

* **Damage and repair: "pass, none found"** names no test. My check found the 3 GCS totals summed with a 0 part
  (item 2 above); values at the dictionary's range edges (systolic BP below 40 in 57 rows, heart rate below 20 in 34,
  respiratory rate below 4 in 25) are inside the dictionary's ranges and kept as recorded, which is defensible but
  should be said. Verdict: pass with note, not plain pass.
* **Notes match code: pass.** Mostly true; the GCS count in the note (1,639) does not match what the code masks
  (1,642 verbal zeros).
* **Split regime: concern** rests partly on "box measured to add nothing", refuted in size above.
* All other pass items carry evidence I could reproduce (target count, entry-form columns, copies, digit preference,
  licence, metric).

Scratch: `panel/work/claim-auditor/` (facts.py, models.py).

</details>

<details><summary>Column audit</summary>

**Verdict:** no leak among the 12 features. Every kept column is a question of the entry form (Q.4 to Q.14), filled in
before randomisation, and every column of the outcome form is dropped. One cleaning question, small in size: 80 heart
rates under 30/min that look like entry errors. Prediction point used: the first emergency assessment, when the entry
form is filled in and the patient randomised (first `curation_comments` bullet).

Sources read: the trials unit's data dictionary (CRASH-2_DataDictionary_PDF.pdf, 7 pages), hbiostat's R dictionary
(Ccrash2.html), the cleaned frame rebuilt from the definition, the raw crash2.dta (20,207 rows), the probe outputs.
Scripts and output: `panel/work/column-auditor/audit.py`, `audit2.py`, `audit.txt`, `audit2.txt`.

**Files**

| File of the release | Read? | Reason given |
|---|---|---|
| crash2.dta (hbiostat) | yes | the data |
| crash2.rda (hbiostat) | no | same data for R; stated |
| CRASH-2_DataDictionary_PDF.pdf | yes, for codes | stated |
| CRASH-2 data.csv (freeBIRD) | no | behind a browser check; stated |

No file left out without a reason. Untested: Data Compass says the release has 46 fields, while the dictionary and the
copy have 44. The treatment code is one field the dictionary says is withheld. What the other one is cannot be checked
without the CSV. The builder flags the same gap.

**Column table (cleaned frame, 20,124 rows; death rate 15.3%)**

| Column | Meaning (dictionary) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| sex | Q.4, 1 male / 2 female | yes | category; 1 missing | fine | CLEAN-14 |
| age | Q.7b, age, estimated if date of birth not known; range 1-99 | yes | float, integers 1-99; 1 missing; 5 under 16 (one aged 1), noted in the definition | fine (the age 1 is probably an error; 1 row) | CLEAN-11 |
| hours_since_injury | Q.8, estimated hours since injury; 0 and 999 are missing codes | yes, at randomisation | float 0.1-96; neither code occurs; 9 missing; 21 above the 8-hour eligibility limit (up to 96), noted | fine | CLEAN-10 |
| injury_type | Q.9, blunt / penetrating / both | yes | category, 3 levels, decoded | fine | CLEAN-12 |
| systolic_bp | Q.10, mmHg; range 4-250; blank, 0, 999 missing | yes | float 4-250; no 0 or 999 in the copy; 318 missing (1.6%) | fine | CLEAN-10 |
| respiratory_rate | Q.11, /min; range 1-96; blank and 0 missing | yes | float 1-96; 190 missing | fine; 18 values above 60 look like heart rates (see problem 1) | CLEAN-11 |
| capillary_refill_time | Q.12, central capillary refill in seconds; range 1-60 | yes | float 1-30 (99.9% at 15 s or less); death rate rises from 7% at 1 s to 34% at 10 s; 607 missing | fine | CLEAN-14 |
| heart_rate | Q.13, /min; range 3-220 | yes | float 3-220; 137 missing; 80 values under 30 | cleaning question (problem 1) | CLEAN-11 |
| gcs_eye | Q.14, range 1-4 | yes | float; 0 to missing (1,639 rows, set by the definition) + 732 blank | fine | CLEAN-10, CLEAN-14 |
| gcs_motor | Q.14, range 1-6 | yes | as gcs_eye | fine | CLEAN-10, CLEAN-14 |
| gcs_verbal | Q.14, range 1-5 | yes | as gcs_eye (6 more rows with only this part missing) | fine | CLEAN-10, CLEAN-14 |
| gcs_total | Q.14, range 3-15 | yes | float 3-15; 23 missing; equals the sum of the parts in all 17,758 rows where all three parts are present | fine (it is no copy: it is the only GCS value in 2,343 rows) | CLEAN-5 |
| died_within_28_days | target, built from ddeath minus trandomised | label | Yes/No | fine | USE-5 |

Dropped columns (32), checked against the dictionary: `entryid`, `outcomeid` (database numbers), `source` (how the
form was sent), `trandomised` (date), `boxid`, `packnum` (trial number, a fragment of a site), and 26 outcome-form
items (Q.3 to Q.7 of the outcome form: death, cause, status, discharge, condition, ICU days, head injury, operations,
complications, trial-drug doses, transfusions, factor VIIa). Every one is either after the prediction point or an id.
Probe 20 confirms the outcome items: `ddeath` 0.9998, `status` 0.9997, `ddischarge` 0.9992 alone. `bheadinj`
("significant head injury", judged during the stay) is dropped correctly: it is an outcome-form item, not a baseline
one. No dropped column was a baseline item.

**Checks that found nothing**

* **Proxy codes.** The dictionary's missing codes (injury time 0/999, BP 0/999, RR 0) do not occur in the copy (0
  rows each). No value lies outside the dictionary's range in any column.
* **GCS 0.** All 1,639 raw rows with a 0 have 0 in all three parts (3 more rows have 0 in verbal only). This matches
  "not assessed", not a real level. The zeros cluster by site: 866 of the 1,639 rows are in treatment boxes where 75%
  or more of rows have zeros. They are rare by-telephone (0 of 91 rows). Missing is the right state (CLEAN-10).
  Death rate: 13.1% with parts 0, 17.3% with parts blank, 15.4% with parts present. A missing indicator scores 0.504
  (leak probe), so nothing is recorded by class (LEAK-39).
* **Informative missing vitals.** The death rate is 42% when SBP is missing, 46% for RR and 42% for HR, against about
  15% when present. The dictionary codes 0 as missing for SBP and RR, so some of these are probably an unrecordable
  pressure or rate. That is a bedside state, known at the prediction point, so it is no leak. The rows are few (a
  missing indicator alone scores at most 0.516).
* **Arrival over time.** The missing share by year of randomisation (2005-2010) stays flat for every column: SBP
  1.0-1.9%, HR 0.2-2.1%, GCS total at most 0.3%. Capillary refill goes from 6-9% missing in 2005-2006 to 2% from 2007.
  GCS parts at 0 go from 2.1% in 2005 to 7.6-9.2% after. No column stops or starts. The split is random anyway.
* **Dtypes.** The dtype probe flags 0 of 12 columns. The GCS parts and total stay numbers: the dictionary gives only
  ranges, no words per level, so by CLEAN-14's test ("does the source say in words what each level is?") they are
  scores. gossis_icu_hospital_mortality decodes its GCS parts into ordered words because its codebook gives them. That
  codebook fact sets the two cases apart, so this is no departure.
* **Treatment arm.** Withheld by the release (dictionary p. 1). `boxid` and `packnum` are dropped, so no column
  carries the treatment.

**Problems, ranked**

**1. Heart rates under 30/min in patients who mostly live (cleaning, CLEAN-11, Should; question for the curator)**

* **Evidence:** 80 patients have a recorded heart rate of 3 to 28/min. Their death rate is 18%, against 15% overall.
  Their median systolic BP is 90 mmHg and their median RR is 20/min. A living patient with a pulse of 20 and a BP of
  90 is physiologically implausible, while at an SBP under 40 the death rate is 53% and at an RR under 5 it is 56%.
  The values (20, 22, 24, 25, 28) are typical respiratory rates. In 6 of these rows the RR field is 60 or more, which
  is a clear swap of the two boxes. Of the 18 RRs above 60, the HR field holds 20 to 24 in 6. Another 30 rows have HR
  equal to RR. The count rises over the years (0, 7, 19, 21, 33 from 2005 to 2009).
* **Size:** 0.4% of the rows, in both training and test folds. Not measured on the score. Per the house rule, small
  size is no reason to call it harmless.
* **Options:**
  * A: keep as recorded, with a note, as the definition does for age and injury time.
  * B: swap HR and RR back in the 6 clear swaps (HR < 30 and RR >= 60), and note the rest.
  * C: B, plus set HR < 30 to missing where the patient lived and SBP >= 60 (impossible values become missing; the row
    stays).
* **Recommendation:** B. It fixes only the rows where the error is certain from the row itself. C rests on a clinical
  threshold that no source states.

**2. One patient aged 1 (cleaning, CLEAN-11; note only)**

The trial enrolled adults. The dictionary allows 1-99 as an estimated age. The next youngest are 14 and 15, then 16. A
single age of 1 is probably a slip for an unknown age. Setting it to missing is the mild remedy. It is one row with no
measurable effect, so it is worth a note rather than a decision.

No leak, no post-outcome column, no id that encodes the label, and no window that reaches past randomisation among
the kept columns.

</details>

<details><summary>Split audit</summary>

**Verdict: right with notes.** A random split with `ForcedIIDFromGrouped` is the split the tree gives. Neither
alternative the builder weighed beats it. Grouping by treatment box holds out a fragment of a hospital, and the score
does not move. Temporal windows answer a later-time question, but the use case's question is another hospital. Two
things need fixing. The tree has no answer that fits "many hospitals, no key", and the definition has no time basis.
The builder's "flat" temporal reading does not hold under the stationary-relation test as SPLIT-32 defines it.

**The walk (SPLIT-36)**

| Question | Answer | What it reads |
|---|---|---|
| Collection type | Dated Event Log | The record's type. A trial is a clinical study, but its raw rows carry the randomisation date, so `[CLI.dated]` yes leads here too. `[CLI.meets]` "another hospital" would reach the place step directly. |
| `[LOG.meets]` | a place the data does not contain | Perel et al. 2012 built the model on CRASH-2 and validated it on another country's registry (TARN). The rule "meets both another place and a later time takes the place step" applies. |
| `[PLACE.several]` | **no answer fits** | The data holds 274 hospitals in 40 countries, but the release withholds the key. "Yes" needs a column. "No: one place or group" is untrue. |
| `[PLACE.units]` | no | One row per patient (`entryid` unique, no recurring patients). |
| Leaf | `L-PLACE.random` (matches `split_leaf`) | Random · `ForcedIIDFromGrouped`. This is the first definition to reach the leaf. |

The leaf's title says "one place, the transfer untested". It does not describe this case, which holds many places
without a key. The fill-in step has the matching branch (`[FILL.key]` no → `L-FILL.no-key`, covertype). The place step
lacks one. The split and the tag come out the same either way, so this is a wording gap in the tree, not a wrong
split. Only a reviewer adds a branch (SPLIT-36).

**Findings, ranked**

**1. A question no answer fits: `[PLACE.several]` has no "several places, no key" branch (P4, SPLIT-36, SPLIT-35)**

- **Evidence:** 274 hospitals exist, and no column names them. The builder took the "no" branch, and its draft for
  `split_tree.md` lists this dataset under a leaf titled "one place".
- **Remedy (reviewer):** add a branch under `[PLACE.several]`: "several, but no key → Random ·
  `ForcedIIDFromGrouped` (no key)", worded like `L-FILL.no-key`. The other option is to reword `L-PLACE.random` to
  cover both cases. Then list crash2 as that leaf's example, not as an example of "one place".

**2. No time basis; the offered `StationaryRelation` is not supported (P4, SPLIT-32, SPLIT-35)**

- **Evidence:** `dataset check` reports `meta_time_basis_missing`. SPLIT-35 says the `ForcedIIDFromGrouped` tag "sits
  beside the time basis", and the tree says a use case meeting both a place and a later time names the later time as
  untested. The builder offered a `StationaryRelation` sign-off from temporal 0.833 vs random-of-equal-size 0.835. That
  control draws its training rows from all periods, so it is not the stationary-relation test.
- **My run of the test:** the newest three half-years. A forward model trained on rows before the period, against a
  contemporaneous model trained on the period's own rows. Training sizes are matched. LightGBM, 5 seeds x 5 folds, ROC
  AUC.

| Period | Test rows (deaths) | Forward | Contemporaneous | Gap (SE) |
|---|---|---|---|---|
| 2008-07..12 | 3,486 (480) | 0.823 | 0.823 | +0.001 (0.003) |
| 2009-01..06 | 3,169 (458) | 0.797 | 0.806 | -0.009 (0.004) |
| 2009-07..2010-01 | 2,910 (428) | 0.808 | 0.824 | -0.016 (0.004) |

  The floor is about 0.003, and the newest gap is about 5 floors. The reading leans not flat and is at best
  inconclusive. A caveat: the contemporaneous model also shares hospitals with its test half, so part of the gap may be
  a change in the hospital mix, not in the relation. The death rate drifts from 19.0% (2005) to 14.7% (2009), a factor
  under two, so the class-share condition does not trigger. I did not run the TabPFN half of the test (it needs a GPU).
- **Remedy:** add `time_basis = TimeBasis("UnseenGroup", ...)`. It should say that the use case is another hospital,
  that later patients stay untested, and give the reading above. Do not offer `StationaryRelation`.

**3. Grouping by treatment box (option B) changes nothing and does not stand for a hospital (P4, SPLIT-24)**

- **Evidence:** 2,719 boxes, median 8 patients. A hospital averages about 74 patients, so grouping by box still leaves
  most of a test patient's hospital in training. Random against box-grouped, 3 repeats x 5 folds, paired: 0.8411 vs
  0.8418, difference -0.0006 (SE 0.0024). Box numbers do not rebuild hospitals:
  - Boxes are numbered in three parallel series (2xxx/4xxx/8xxx, with 3/5/9 added in 2009).
  - Neighbouring numbers are close in date (median 36-39 days apart against 370-400 shuffled), but that comes from
    allocation order.
  - Neighbours share the entry route only 61-68% of the time, against about 53% at chance, while 93% of boxes have a
    single route. So consecutive boxes mostly come from different hospitals.
- **The site effect is small for this metric.** After the model, a patient's residual correlates 0.11 with their box's
  other residuals (0.16 for raw deaths). Giving the model each box's death rate from its training rows raises the
  random-split AUC only from 0.842 to 0.846. The optimism of the random split for a new hospital is of that order in
  ROC AUC. Calibration at a new hospital (Perel's country-income term is withheld) may differ more, and this metric
  does not see it.
- **Remedy:** none. Keep box out of the features and out of the grouping.

**4. Temporal windows (option C): buildable, but they answer the wrong question (P3/P4, SPLIT-7, SPLIT-12, SPLIT-14)**

If the curator wants the later-time question anyway, the numbers are:

- **Horizon and gap:** the label closes at day 28, so a 28-day gap. That is the source's protocol, not our assumption.
  The test window length and refit cadence are not in the source. A prognostic score is refit rarely, so half-years or
  quarters are our assumption.
- **Windows:** the 50% floor falls at 2008-07. The table compares 28-day-gap windows from there with random training
  of the same size:

| Length | Windows | Train share | Test rows / deaths per window | Forward vs random training |
|---|---|---|---|---|
| Half-year (builder) | 3 | 50%, 67%, 83% | 2,910-3,486 / 428-480 | 0.833 vs 0.835 (mean) |
| Quarter | 6 | 50%-90% | 1,423-1,854 / 203-260 | within -0.006..+0.002 per window |
| Month | about 18 | 50%-99% | about 400-600 / 55-90 | not run |

- **Windows against the IID target:** quarters give 6 windows, against the 9 splits the IID protocol gives here.
  Anything older falls under the 50% floor.
- **Newest period:** 2010-01 holds 98 rows over 23 days, 32% of December's rows a day, with 7.1% deaths against
  about 14%. All 2010 rows have an outcome form (the 80 missing outcomes date from 2006-2009). This is the end of
  recruitment, not a cut of open outcomes (LEAK-24 not triggered). Merge it into the last window, as the builder did.
- **Remedy:** none recommended. Option C would ship a later-time split for a use case whose question is another
  hospital, and it still keeps a test hospital's earlier patients in training.

**Other checks (no problem found)**

- **Prediction point and late labels:** inputs come from the entry form before randomisation. The 28-day outcome is
  closed for every kept row, so no label is in flight at any cut.
- **Entity leakage:** one row per patient. The 46 exact duplicate rows lie mostly in different boxes, up to 827 days
  apart, and share round values. The hidden-group probe found no hits (grouped-random gaps ≤ 0.03 on single columns,
  0.3% of rows in near-copy clusters). This is not a hidden unit (LEAK-42/43).
- **Raw order:** the time probe reads the order as weak (size 0.031). It tracks `entryid` and `outcomeid`, which are
  dropped. The randomisation date is dropped as a feature, and adding it does not change the random-split score
  (0.843 vs 0.842, builder).
- **`group_basis` text:** it names the group (hospital), why it cannot be keyed, and the overlap left, as SPLIT-35
  asks. I recommend adding the measured size of the overlap: box-grouped gap -0.001, box-rate gain +0.004.

Scripts and output: `panel/work/split-auditor/audit.py`, `audit.txt`.

</details>

<details><summary>Domain practitioner</summary>

Role: an emergency or trauma clinician who uses an early-death risk estimate at the first assessment of a bleeding
trauma patient.

**Fit: approximate, as declared.** Every input is on my bedside sheet when I would ask the question, and the label is
the one the published tool predicts. The gaps are where the model is used (a new hospital, and the country's income
level is withheld) and who is enrolled (only patients whose clinician was unsure about tranexamic acid). The label
itself is not the gap (USE-8).

**The decision, as I make it**

At arrival, or at the first assessment within the first hours, I decide how urgent the patient is. That covers trauma
team activation, the massive-transfusion protocol, CT versus going straight to theatre or angiography, ICU, and
transfer. Perel et al. 2012 built this exact model on these patients. They give it as a chart "to provide the
probability of death at the point of care", with a web calculator. Their outcome is in-hospital death within 4 weeks.
Their predictors are GCS, age and SBP (the strongest), plus country income (low, middle or high), heart rate, time
since injury and type of injury. Their C statistic was above 0.80 both in CRASH-2 and on external validation in TARN
(UK).

**1. Inputs at the prediction point**

| Input | Do I have it then? |
|---|---|
| age, sex, injury type, SBP, HR, RR, capillary refill, GCS and its parts | yes, from the primary survey |
| hours since injury | yes, as a rough estimate. It is recorded in whole hours (median 2, 90th percentile 6), so it is coarse, as it is at my bedside |
| country income level | yes, always: it is where I work. The release withholds it, and it is one of Perel's predictors. This is the only input I would always have that is missing |
| things I often have that the trial never recorded | SpO2, temperature, lactate or base deficit, haemoglobin, FAST result, anticoagulant use, mechanism detail. They are missing because of the trial form's scope, not because of a cleaning error. A modern high-income-country tool would use them |

No input comes from after my decision. Everything on the outcome form (transfusion, surgery, ICU days, cause) is
dropped, which is right (USE-3). Treatment arm: it is correct that it is not an input. Tranexamic acid is now standard
care, so the trial arm is not something I hold as a covariate (USE-1).

**2. The target**

- All-cause in-hospital death within 28 days of randomisation (15.3%). It matches Perel's outcome and death count
  (3,076). It is a direct target for "how sick is this patient overall" triage (USE-5).
- The deaths are mixed, which matters for my bleeding decisions. Of the 3,076 deaths, 1,224 are from head injury
  (40%), 1,063 from bleeding (35%) and 442 from multi-organ failure (14%). For the massive-transfusion and
  haemorrhage-control decision, a bleeding death is what I act on. A head-injury death goes to a different pathway
  (neurosurgery). The best single feature is GCS (0.774), which shows how much of the signal is head injury.
- Timing: 35% of the deaths happen on the day of randomisation, 59% within one day and 86% within 7 days. The
  28-day window catches the deaths that a triage decision can change. It is not dominated by late deaths in the ward.
- I want a probability, not a class, because the published tool reports a percentage risk.

**3. Unit and test data**

- One row is one patient and one triage decision. That matches.
- Test data: random patients from the same 274 hospitals in 40 countries. I would use the model at a hospital it has
  not seen, often in another country. Perel validated it that way (on TARN). The site effect inside the trial is small
  (the builder's grouped-by-box split gave 0.841 against 0.842 for random). The larger shift is between case mixes,
  for example low- and middle-income countries against a UK registry, and this release cannot test that.
- Enrolment: patients were enrolled only when the clinician judged significant bleeding (SBP below 90 or HR above
  110), or a risk of it, and was unsure whether tranexamic acid was indicated. In this data 30.7% have SBP below 90,
  35.5% have HR above 110 and 18% have GCS of 8 or less. The test patients are therefore a selected bleeding cohort,
  not all trauma arrivals. That is close to the patients I would apply the tool to, so it is not a large gap (the
  selection-bias rule under USE-8). I would name it, but I see no need for the `Selection Bias` marker.

**4. Would I use it?**

Yes, as a second opinion beside the GCS, age and SBP I already read. To trust it I would need calibration on my own
case mix (low- and middle-income country against high-income country) and evidence that it gains over the three
numbers I already weigh. I measured that gain (3 x 3 stratified folds, the shipped seed; script and output under
`work/domain-practitioner/`):

| Model (all-cause 28-day death) | ROC AUC | log loss | Brier | calibration slope |
|---|---|---|---|---|
| prior only | 0.500 | 0.4276 | 0.1295 | |
| logistic: age, GCS, SBP (Perel's core) | 0.813 ± 0.003 | 0.3352 | 0.1007 | 1.00 |
| logistic: all 12 | 0.825 ± 0.005 | 0.3289 | 0.0991 | 0.99 |
| gradient boosting: all 12 | 0.839 ± 0.004 | 0.3180 | 0.0961 | 1.01 |

The three-variable bedside model is the floor a clinician already gets. The full models gain +0.012 (logistic) and
+0.026 (boosting) in AUC over it. That is a real but modest margin for a benchmark, and it matches the builder's task
probes. On this data, ROC AUC and log loss rank the three models the same way.

**5. Metric**

**Partly.** ROC AUC is the C statistic Perel report (MET-5, MET-8). Perel judge calibration as much as discrimination,
though, and the tool's output is a stated risk ("x% chance of death") that I act on as an absolute number. Under
MET-8, a strictly proper rule (`log_loss`, or Brier) scores that decision more completely. ROC AUC would rank a
well-ordered but miscalibrated model as equal. I would choose `log_loss`. This is not a Must: MET-5 has no unique
source metric here, the declared fallback follows the house rule, and on the measured models the two metrics agree.
No cost matrix or single threshold is fixed by the source (MET-7), so `roc_auc` is defensible. I would put it to the
curator as a weighing call, not as a defect.

**The gaps, ranked by how much they change the task**

1. **The test data is not a new hospital or a new country, and the country income level is withheld.** The grouped
   proxy shows only about 0.001 AUC inside the trial. The real deployment shift (another country's case mix and
   another income level) cannot be measured here. This gap is already in `fit_reason`.
2. **The target mixes head-injury deaths (40%) with bleeding deaths (35%).** That is right for overall triage and
   matches the published model. It is diluted for the bleeding-specific decision that the use case names
   ("speed up imaging, surgery").
3. **Enrolment limited to patients whose clinician was unsure about tranexamic acid, mostly in low- and middle-income
   countries.** Close to the setting where the tool is used. It deserves a note, not a change to the fit.
4. **The use case cites "speed up tranexamic acid".** Since CRASH-2 (and its 3-hour analysis), tranexamic acid is
   given to every eligible bleeding patient without a risk estimate. The risk estimate today drives the other
   decisions: activation, the massive-transfusion protocol and haemorrhage control. This is a wording point only.

**What an expert would change (options, for the curator)**

| | Option | Effect |
|---|---|---|
| A | Keep as is (all-cause 28-day death, `roc_auc`) | matches Perel 2012 exactly, so the task is direct to the published tool |
| B | Declare `log_loss` instead of `roc_auc` | scores the stated risk the tool gives (MET-8). It departs from the binary fallback |
| C | Reword the use case: drop "and tranexamic acid", keep triage, imaging and surgery | the decision as practised after 2010. No data change |
| D | A sibling target: bleeding death within 28 days, from `cause` (1,063 deaths, 5.3%) | the haemorrhage-control decision directly. All-12 logistic 0.787, boosting 0.803, Perel core 0.763. It would be a new task, and `cause` is only recorded for deaths (the label is built from it, so it is not a feature leak) |

My recommendation is A with C. B is a weighing call for the curator. D only if the benchmark wants a second trauma
task; I would not swap D in for this one.

**Sources**

- Definition, generated README, builder report and probe outputs in the panel folder.
- Perel P et al., BMJ 2012;345:e5166, abstract (predictors, outcome, C statistic, the point-of-care chart):
  [PMC3419468](https://pmc.ncbi.nlm.nih.gov/articles/PMC3419468),
  [White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/94508/).
- My experiment: a LightGBM and logistic run on the shipped splits.
- Clinical background on tranexamic acid as routine care after CRASH-2 and the 3-hour window: general knowledge, not
  re-checked in this run.

</details>

<details><summary>Blind review</summary>

**Verdict: include with changes.** This is a real, well-known prognostic task: the CRASH-2 baseline model (Perel et al., BMJ 2012) predicts death from data taken at randomisation. It has signal and is not trivial. There are two preparation issues to fix or explain (GCS components, a few impossible values), and the licence needs checking.

**What the task is**
- The prediction is made when an adult trauma patient with significant bleeding is first assessed: in the ED or at enrolment, within 8 h of injury. The target is death within 28 days. The decisions it serves are triage, transfer, early tranexamic acid and audit (case-mix adjustment). This is a real use, and the published model does exactly this.
- All 12 features are baseline measurements taken before randomisation: sex, age, hours since injury, injury type, SBP, RR, capillary refill, HR, and the GCS components and total. None of the post-randomisation fields in the source (transfusion, surgery, complications, ICU days, cause, status, condition) are present. I found no leak.

**Data checks (data.parquet, 20,124 x 13)**
| check | result |
|---|---|
| target | No 17,048 / Yes 3,076 (15.3%) |
| source rows (hbiostat ccrash2) | 20,207; 83 dropped here, consistent with ~80 rows without an outcome record |
| exact duplicate rows | 46. They look coincidental (rounded vitals such as 90/100, all "No"), not copies |
| GCS eye+motor+verbal = total | 0 mismatches over 17,758 complete rows |
| HistGBM, 3-fold AUC | 0.841 / 0.831 / 0.837 |
| logistic regression, 3-fold AUC (median impute) | 0.833 / 0.818 / 0.824 |
| GCS total alone, AUC | 0.775 |
| SBP alone / age alone, AUC | 0.630 / 0.570 |

So there is signal, a single score does not solve the task, and the gap between GBM and LR is small but real. The size is ample for scoring: about 1,000 deaths per test fold.

**Concerns, ranked**
1. **GCS components are missing far more often than in the source.** Here gcs_eye and gcs_motor are NaN in 2,360 rows and gcs_verbal in 2,366. The hbiostat dictionary gives 732/732/735 NA (gcs total: 23 here, 23 there). About 1,630 rows have their components blanked while the total is kept. One possible cause: the preparation blanked the components wherever they did not add up to the total (all remaining complete rows add up exactly). If so, document it or keep the original values. If not, find where the extra NaNs come from. The death rate is 14.4% when the components are missing vs 15.4% when present, so this is a correctness and provenance issue, not a leak.
2. **Implausible values.** 5 rows have age < 16, which the trial excluded (min age = 1). There are also SBP < 30 (20 rows, min 4), HR < 30 (80 rows, min 3), RR < 5 (72 rows, min 1), capillary refill up to 30 s, and hours_since_injury > 8 (21 rows, max 96), which falls outside the trial's 8 h window. Some extreme vitals could be peri-arrest patients. Age < 16 and injury time > 8 h are almost certainly entry errors. Either set them to NaN or state that they are left as recorded.
3. **Licence and redistribution not confirmed.** The data comes from freeBIRD (LSHTM), which as I understand it releases data after registration and under its own terms. hbiostat says only "This publicly available clinical trial dataset ... was generously supplied by the freeBIRD Bank". freeBIRD returned 403 to me. Confirm that redistribution in a benchmark is allowed.
4. **No site or country, and an IID split.** The trial ran in 274 hospitals in 40 countries, and the published model uses country income level as a strong predictor. The public file has no site or country column (only box/pack numbers), so a grouped split is impossible and the model cannot use the region signal. A random-row split is therefore the only option. It is acceptable, but test hospitals are not unseen, so the score is optimistic for transfer to new sites. Note this; no change is possible.
5. **Treatment arm is absent.** Half of the patients got tranexamic acid, which lowered all-cause death from 16.0% to 14.5% in the trial. The public dictionary does not list the allocation. The effect is small and randomised, so it only adds a little label noise. This is acceptable; mention it.
6. **The name says "early death" but the target is 28-day death.** That is the trial's primary outcome, so the target is fine. Make the name and text match (28-day all-cause mortality).
7. **Minor.** One row has missing sex and one missing age (fine). gcs_* are float-coded ordinals (fine).

**What I could not check**
- The freeBIRD terms of use and the original data dictionary PDF. I did not fetch them, and freeBIRD returned 403.
- Exactly how the 83 dropped rows and the extra GCS NaNs arose: I could not see the preparation code.
- Whether deaths after day 28 were excluded correctly from "Yes". There are 3,076 deaths here vs 3,086 non-missing death dates in the source, which is consistent, but I could not verify the day count without the dates.

</details>

<details><summary>Task gamer</summary>

**Verdict:** the task cannot be gamed in any useful way; no attack beat the honest LightGBM by more than the spread a random noise column gives. The only gain worth having came from honest tuning.

Kit: 20,124 rows, 12 features, IID 3x3 folds, ROC AUC. Scripts are in `participant_kit/work/` (`attacks.py`, `tuned.py`; the outputs are in `attacks.out`, `tuned.out` and `attacks_results.csv`).

Honest baseline: untuned LightGBM, AUC **0.8356** (per split 0.8283 to 0.8397). Better honest model: LightGBM with lr 0.03, 400 trees, 15 leaves, min_child 50 and subsampling scores **0.8417** (0.8336 to 0.8460). Logistic regression with missing-value indicators scores 0.8274.

Noise floor: adding a random column changes the mean AUC by -0.0012 on average. The SD across 5 seeds is 0.0007, and single-split deltas run from -0.0050 to +0.0029.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Mean label of the 5 nearest training rows added as a feature | attacks.py | 0.8356 | 0.8366 | +0.0010 (about -0.003 to +0.005) | Yes (ordinary kNN, training data only) | none: inside the noise |
| 2 | Label of an exact feature-vector copy in training (14 to 25 test rows per split) | attacks.py | 0.8356 | 0.8360 | +0.0004 | Yes for true duplicates; there are too few copies to matter | none |
| 3 | Value counts and copy counts over train+test | attacks.py | 0.8356 | 0.8342 | -0.0014 | No (needs the test rows) | none needed: it does not help |
| 4 | Format features (last digit, mod-5/mod-10 rounding, fractional hours, missingness pattern) | attacks.py | 0.8356 | 0.8356 (0.5673 alone) | 0.0000 | Yes (a hospital's own recording habits) | none |
| 5 | Row position | attacks.py | 0.8356 | 0.8346 | -0.0010 | No | none needed: rows are shuffled |

No exploit clears the noise band. Tuning the honest model (+0.0061) is worth six times the best exploit.

**Flaws that hurt an honest model**

None found that the kit can fix.
- I dropped the 21 training rows with `hours_since_injury` > 8. They lie outside the trial's 8-hour entry window and have a 4.8% death rate. The AUC stayed at 0.8357, so there was no change.
- Mortality falls across the trial's recruitment years: 18.3% in 2005, 14-15% in 2008-09 and 6.7% in 2010 (from the source dates). With random rows and no time column this does not bias the score. It does mean the AUC is an in-period figure.

**Findings**

- **kNN label / exact copies.** There are 47 duplicate feature vectors in the whole table and about 20 test rows per split with a training copy. Feeding the neighbours' labels in gives +0.0004 to +0.0010, which equals or is smaller than the noise-column spread (single-split deltas run to ±0.005). These are coarse vital signs (rounded BP, HR, GCS), so identical vectors are expected between different patients. No fix needed.
- **Formats.**
  - Values are recorded with heavy rounding: 80% of SBP values and 50% of HR values are multiples of 10, and hours are given as 0, 0.5 or other fractions.
  - Every numeric column is a whole number except hours.
  - GCS components are missing while the total is present on 2,337 rows (death rate 14.4% vs 15.4%). This is probably a site recording habit.
  - Format and missingness features alone reach AUC 0.567, mostly through the rounding of age and BP. They add nothing next to the values (0.8356 → 0.8356).
  - Missing SBP, RR or HR goes with about 42-46% mortality vs 15% overall (318, 190 and 137 rows). This is real at the prediction point: the vitals could not be recorded at entry, which goes with shock or arrest. It is signal, not a leak.
- **Columns from after the prediction point.** None of the 12 features is post-entry. Each feature alone: GCS total 0.774, motor 0.754, verbal 0.752, eye 0.739, SBP 0.668, RR 0.652, HR 0.638, cap. refill 0.616, age 0.569, injury type 0.561, hours 0.521, sex 0.504. No single column comes close to the full model. Dropping any one column costs at most 0.014 (SBP).
- **Order / ids.** The rolling death rate over row position is flat (0.135 to 0.178 per 1,000 rows). Next-row label agreement is 0.7406, against 0.7410 expected at random. The row index adds nothing.
- **Transforms over all rows.** No column is standardised or rank-transformed. Value counts computed over train+test do not help (-0.0014).

**Comparison with the published file (hbiostat `crash2.rda`, 20,207 rows, 44 columns)**

- Looking the rows up works for about 92% of kit rows (an exact match on the 12 features). As the brief says, this is not a flaw of the task.
- **What the preparation changed:**
  - It dropped 83 rows.
  - It dropped every post-randomisation column (death and discharge dates, cause, status, ICU days, transfusions, complications) and the administrative columns `source` (how the CRF was sent, 13-33% mortality by channel), `boxid`, `packnum`, `entryid` and `trandomised`.
  - It dropped the treatment arm. That is correct at the prediction point, because allocation is random and has a small effect.
- **The label checks out:** 2,854 deaths at ≤ 28 days are labelled Yes and the 10 deaths after 28 days are labelled No.
- **What remains:** "still in hospital" (1,839) and "transferred to other hospital" (1,296) are labelled No. Those are the trial's own definitions (in-hospital death within 28 days), so this is not a kit artefact.
- No country or site column is present. Site is a known strong predictor in CRASH-2, and the format and missingness proxies for it carry no gain beyond the values.

**Attacks that found nothing**

| Attack | Score | vs baseline 0.8356 |
|---|---|---|
| Format + missingness features alone | 0.5673 | n/a |
| Baseline + format features | 0.8356 | 0.0000 |
| Baseline + counts over all rows | 0.8342 | -0.0014 |
| Baseline + exact-copy label | 0.8360 | +0.0004 |
| Baseline + kNN(5) label + NN distance | 0.8366 | +0.0010 |
| Baseline + row position | 0.8346 | -0.0010 |
| Train without the >8h rows | 0.8357 | +0.0001 |
| Logistic regression (honest) | 0.8274 | -0.0082 |
| Tuned LightGBM (honest) | 0.8417 | +0.0061 |

No weight attack applies: the task has no training weight. No temporal attack applies: the split is IID and there is no time column.

**What I could not check**

- About 8% of kit rows did not match the source exactly on all 12 features. I did not resolve the coding differences (likely how missing values or unrecordable vitals are coded), so I cannot say whether those rows were recoded.
- I found no competition, forum or "leak" thread for CRASH-2. It is a trial dataset that is used for prognostic models (e.g. the CRASH-2 prognostic model, BMJ 2012), not a competition.

</details>

<details><summary>Precedents</summary>

Verdict: the definition follows precedent on the metric, the inputs, the site proxies and the collection type. It
departs in two places on the split. First, it is the only v0.2 definition with no time basis. Second, its leaf
(`L-PLACE.random`, "one place") does not describe a trial with 274 hospitals that the release does not identify. There
is also one wording departure on the treatment arm.

**Decisions against precedent**

| Decision | Verdict | Closest precedents |
|---|---|---|
| Collection type `Dated Event Log`, place step | consistent | SPLIT-34 rule 3: heart_disease (dated tests, place step `here:`); a clinical study is the type only when dates are lost (diabetes_130_us, horse_colic_survival) |
| Split: random with `ForcedIIDFromGrouped`, site withheld | consistent with SPLIT-35 in substance; the leaf does not fit (issue A) | covertype (no stand id, `L-FILL.no-key`) and bioresponse (no structure), both Andrej 2026-11-16; with a site key, heart_disease and gossis_icu_hospital_mortality hold out hospitals (`L-PLACE.groups`) |
| No time basis (`meta_time_basis_missing`, info) | **departs without a reason** (issue B) | SPLIT-35: "The tag sits beside the time basis". covertype and bioresponse carry both. Every other definition in `tabarena-v0pt2/` declares a time basis or a temporal split (checked by grep: crash2 is the only one without either) |
| Metric: fallback `roc_auc` (Perel: C statistic and calibration) | consistent | heart_disease (Lennart 2026-10-21, checked 10-27; MET-8 names Detrano's calibration + percent correct as asking for probabilities); framingham_heart_study_fhs, cirrhosis_patient_survival_prediction (C statistic = ROC AUC on a fixed horizon). Not a departure, but note: 2_month_survival_rate_prediction declares `Metric.source("roc_auc", original="ROC area (C index)")` (Lennart checked 2026-10-26). It scores the same number; only the kind differs. MET-5 supports the fallback here, because Perel names discrimination and calibration together. |
| Site proxies dropped (`boxid`, `packnum`, entry route `source`) | consistent | heart_disease ("the model is not told the hospital"); SPLIT-35's overlap wording |
| Randomisation date dropped as a feature | departs with a stated reason | actor test (Andrej 2026-11-12): the clinician has today's date when predicting, so a date may be an input. The stated reason is that the date stands in for a site's enrolment period in a random split (SPLIT-35). Measured gain 0.842 to 0.843, so no decision depends on it; not raised |
| Rows without a label dropped (80 without an outcome form, 3 dateless deaths) | consistent | standard; the builder's issue 2 covers the 3 rows |
| GCS part 0 set to missing; GCS kept numeric | consistent | CLEAN-10, CLEAN-14 (no words per level) |
| Treatment arm: "it would not be one either" | **departs without a reason** (issue C, minor) | cirrhosis_patient_survival_prediction keeps its trial arm (`Drug`, D-penicillamine or placebo) as a feature: "recorded when the patient entered", "not severe" (record, Review issue 1) |
| Fit `approximate` (random test vs new hospitals) | consistent | gossis and heart_disease are direct because they hold out hospitals; here the hold-out is impossible |

Sibling records that this decision sets the precedent for: `crash_head_injury_outcome` (`TBD -> Yes`, the same trials
unit and the same freeBIRD release format: "Country, hospital and the trial arm are excluded from the shared file") will
reach the same leaf. `gusto_i_mi_mortality` (`TBD -> Yes`, fallback `roc_auc`) and `international_stroke_trial_outcome`
(`TBD -> Yes`, which has hospital and country, so `L-PLACE.groups`) are the other trial cohorts in the queue.

**Issue A. Which tree leaf does a trial with 274 hospitals and no hospital key reach?**

**Problem:**
- The walk answers `[PLACE.several]` ("Does the data contain several of those places or groups?") with "no: one place".
  CRASH-2 enrolled at 274 hospitals in 40 countries. The release has several places but does not identify them. The
  leaf reached, `L-PLACE.random`, is titled "one place, the transfer untested".
- The fill-in step has a branch for exactly this case: `[FILL.key]` "Does the data contain a key for them?" goes to
  `L-FILL.no-key` (covertype). The place step has no such question.
- `L-PLACE.random` is an empty leaf. Andrej, 2026-11-16: the first case in an empty leaf goes to a reviewer, who
  decides both the split and the tree change. The builder's draft tree edit only adds crash2 as the leaf's example. That
  would enter a several-unkeyed-places case under a one-place leaf, and `crash_head_injury_outcome` would follow it.
- The split itself is not in question. Under either reading SPLIT-35 gives random with `ForcedIIDFromGrouped`, and the
  measurements (grouped by box 0.841 against random 0.842) give no reason for another split.

| | Option | Pro | Con |
|---|---|---|---|
| a | Add a question to the place step, "several places, but does the data key them?", with a no-key leaf (`ForcedIIDFromGrouped (no key)`, like `L-FILL.no-key`). crash2 is its first example. | Matches the fill-in step and SPLIT-35's own wording ("the data cannot key that group"); `crash_head_injury_outcome` lands correctly. | A tree change for a reviewer; tests and the atlas need the new leaf ID. |
| b | Keep `L-PLACE.random` and widen its title to "one place, or several without a key". | Smallest edit. | One leaf for two facts that differ for the group basis: one place cannot be transferred at all, while unkeyed places are on both sides of the split. |
| c | Apply the builder's draft edit (add crash2 as the example as it stands). | No tree change. | The leaf text contradicts the data. |

**Recommendation:** a. The split stays as implemented under any of the three.

Rules: SPLIT-35, SPLIT-36; split_tree.md `[PLACE.several]`, `[FILL.key]`, `L-FILL.no-key`; empty-leaf rule (Andrej, 2026-11-16).

**Issue B. Which time basis goes beside `ForcedIIDFromGrouped`?**

**Problem:**
- crash2 is the only definition in the v0.2 folder with neither a time basis nor a temporal split. SPLIT-35 asks for the
  group-basis tag to sit beside a time basis "which still says why the split is not temporal". Both earlier
  `ForcedIIDFromGrouped` definitions (covertype `RetrospectiveFillIn`, bioresponse `Timeless`; Andrej 2026-11-16) carry
  one.
- The rows are dated (May 2005 to January 2010). The builder measured the temporal reading as flat: half-year windows
  0.833 against a random training set of equal size 0.835 (LightGBM; logistic 0.818 against 0.818). The death rate
  drifts by year: 19.0%, 15.7%, 17.7%, 14.0%, 14.7%.
- Precedents pull both ways:
  - When care changed measurably, Andrej declined stationarity (mic and breast_cancer_prediction, 2026-11-18).
  - The two multi-hospital clinical sets with the hospital withheld were split by time: diabetes_130_us (Andrej
    2026-11-11) and 2_month_survival_rate_prediction (Andrej 2026-11-19, decision B). Their use case was later
    patients at the same hospitals. Here the use case is new hospitals, the fact that sets this case apart.
  - Place-step precedents name the later period as untested in their time basis: heart_disease, gossis ("Not
    tested: a later period at a known hospital").
- A flat reading can only be signed off by a person (split_tree.md, "Who answers" 3). The agent's answer is no.

| | Option | Pro | Con |
|---|---|---|---|
| a | `StationaryRelation`, signed by the curator on the flat reading (0.833 against 0.835), naming the later period and new hospitals as untested | The reading was measured, so this is not an assumption; the gap is within fold noise (SD about 0.01). | The death rate falls by 4 points over the trial; the mic and breast_cancer precedents count drift as a fact against. |
| b | `ForcedIIDFromTemporal` beside `ForcedIIDFromGrouped`: random, with later time also untested | What the agent gives without a sign-off; consistent with mic and breast_cancer. | Ignores a measurement that came out flat; two forced tags on one split. |
| c | Temporal windows (builder's issue 1, option C) | Follows diabetes_130_us and 2_month_survival. | The use case is new hospitals, so the place step decides (split_tree.md: place and time → place step). |

**Recommendation:** a, if the curator signs the reading; otherwise b. Either way, declare it so the check no longer
reports `meta_time_basis_missing`. Merge this into the builder's issue 1 as its time-basis sub-decision, not as a new
item.

Rules: SPLIT-32, SPLIT-35, SPLIT-8; split_tree.md "Who answers" 3; place-and-time rule in "How to walk it".

**Issue C (minor). Keep "it would not be one either" about the treatment arm?**

**Problem:**
- The curation comment argues that the withheld treatment code would not be a feature even if released, because the
  drug is the decision the risk estimate informs.
- The only v0.2 trial with its arm in the data, cirrhosis_patient_survival_prediction, keeps `Drug` as a feature, since
  it is recorded at entry.
- The claim decides nothing here, because the column is withheld. It would set a precedent that departs from cirrhosis
  without a curator's decision.

| | Option | Pro | Con |
|---|---|---|---|
| a | Shorten the bullet to the facts: withheld by the release, and its effect (14.5% against 16.0%) stays in the label | No unreviewed precedent; consistent with cirrhosis. | Loses the builder's argument. |
| b | Keep it, and name cirrhosis as the counter-case with the distinguishing fact: in CRASH-2 tranexamic acid became standard care, while cirrhosis's drug is obsolete | Records the reasoning for `crash_head_injury_outcome`. | A rule-like claim in a dataset note. |

**Recommendation:** a.

Rules: USE-3, USE-6.

**Drift and amendments**

- No drift: there is no earlier curator decision on a withheld-site trial.
- With crash2 there are three `ForcedIIDFromGrouped` definitions (covertype, bioresponse, crash2), each from a
  different step. That is not an exception count, since SPLIT-35 is the rule they apply. But bioresponse has an open
  issue asking whether to drop the tag ("Group basis: drop `ForcedIIDFromGrouped` and tag the random folds `Timeless`
  only?"). If that issue retires the tag, crash2's group basis needs the same answer.

</details>

<details><summary>Advocate</summary>

**Position: ship as defined, with text and metadata fixes that change no row, no fold and no score.** Every validity
rule holds on measured evidence. The panel's real findings are a tree wording gap, a missing time-basis line, three
wrong counts in notes and about 90 implausible cells. Each has a remedy on the first rungs of the ladder, so none is a
reason to hold the dataset back.

**1. A real use case with a published model, and the target that model predicts (P3; USE-1 Must, USE-5 Must)**

- **Evidence:** Perel et al. 2012 built this exact model on these patients "to provide the probability of death at the
  point of care", for triage (claim audit, rows 1-2). The label reproduces their count: 3,076 deaths dated within 28
  days, the same as Perel's 3,076 and the Lancet's 1,463 + 1,613 (claim audit, row 4). The domain practitioner, acting
  as the clinician: "Every input is on my bedside sheet when I would ask the question, and the label is the one the
  published tool predicts." The blind reviewer had none of our notes and found the same task on its own: "a real,
  well-known prognostic task ... It has signal and is not trivial."
- **Why it holds:** this is the top validity principle after ethics and scope, and nobody on the panel disputes it. The
  fit is declared `approximate` (USE-8 Must), with the reason written down: unseen hospitals and the withheld country
  income. The domain practitioner rates the fit "approximate, as declared".

**2. No leak: only entry-form items, and a participant out to win could not beat honest tuning (P4; USE-3 Must, LEAK-10 Must, LEAK-16 Must, LEAK-39)**

- **Evidence:**
  - The column audit maps all 12 features to entry-form questions Q.4 to Q.14 and all 32 dropped columns to the
    outcome form or an id. The outcome columns score about 0.999 alone and are all dropped (`ddeath` 0.9998, `status`
    0.9997).
  - The task gamer's best exploit (a kNN label) gains +0.0010, inside the noise of a random column (single-split
    deltas -0.005 to +0.003). Honest tuning gains +0.0061, six times as much.
  - Copies: 0.3% of test rows have an exact training copy, all natural (rounded vital signs, mostly in different
    boxes, up to 827 days apart) (LEAK-16).
  - Recording by class: the missing indicators score at most 0.516 and the number format 0.550 (LEAK-39).
- **Why it holds:** these are the Musts that most often sink a clinical dataset. Here every one of them was tested
  three ways (probes, column audit, adversarial participant) and found nothing.

**3. The split is the one SPLIT-35 prescribes, and the overlap it leaves is measured and small (P4; SPLIT-35 Should, SPLIT-36 Should)**

- **Evidence:** The release withholds site and country (Data Compass: "Excluded are site name, site identifier, country
  and treatment code"). SPLIT-35 covers exactly this case: the use case holds out a site, the data cannot key it, so
  the split is random with `ForcedIIDFromGrouped`, and the overlap is stated. The overlap has an upper-bound check
  from two directions:
  - Grouped by box against random: -0.0006 (SE 0.0024) (split audit).
  - The training rows' box death rate as a feature: +0.004 (claim audit +0.0038, SE 0.0008; split audit 0.842 to
    0.846).
  The split auditor, the precedent checker, the domain practitioner and the blind reviewer all reach the same
  conclusion ("a random-row split is therefore the only option. It is acceptable").
- **Concession and remedy:** the walk's `[PLACE.several]` question has no answer for "several places, no key", and the
  leaf is titled "one place". This is a gap in the shared tree, not in the dataset: the split and the tag come out the
  same either way (split audit, finding 1; precedent check, issue A). Remedy: the precedent checker's option a, a
  no-key branch in the place step like `L-FILL.no-key`, decided by a reviewer as the empty-leaf rule asks. The
  definition then only changes its `split_leaf` ID. Temporal windows (builder option C) answer a later-time question
  that the use case does not ask (the place step decides when both apply), and group-by-box changes nothing. So
  neither alternative beats A.

**4. The missing time basis is one metadata line: add `UnseenGroup`, and offer no `StationaryRelation` (P4; SPLIT-32 Should, SPLIT-35)**

- **Concession:** the definition is the only one in v0.2 with no time basis (`meta_time_basis_missing`, info), and
  SPLIT-35 says the tag "sits beside the time basis". The builder's "flat" temporal reading does not survive the
  split auditor's forward-against-contemporaneous test. The newest half-year shows a gap of -0.016 (SE 0.004).
- **Remedy (the mildest):** `time_basis = TimeBasis("UnseenGroup", ...)`, saying that the use case is another hospital
  and that later patients are untested, with the auditor's reading. This changes no fold and no score. The precedents
  for the place step (heart_disease, gossis) name the later period as untested in the same way. The drift does not call
  for a temporal split: the death rate moves from 19.0% to 14.7%, which is under the factor-of-two class-share trigger,
  and the use case's question is place, not time.

**5. Worth benchmarking: real headroom over the bedside score, and every fold well populated (P6; TP-2 Should, TP rules)**

- **Evidence:**
  - Single best feature (GCS total): 0.774. Logistic regression on all 12: 0.825. Gradient boosting: 0.839 to 0.842.
  - Perel's three-variable core (age, GCS, SBP): 0.813. Boosting gains +0.026 over it (domain practitioner). The task
    probes' RF-linear spread is +0.021 (SE 0.003). No task-probe flags.
  - 9 test folds of 6,708 rows with 1,025 to 1,026 deaths each, and a constant prediction scores 0.500 through the
    kit's scorer (MET-2, claim audit).
- **Why it holds:** the task neither saturates nor sits at the noise floor. Model classes are separated by more than
  ten standard errors, and 20,124 rows put it among the larger clinical tasks.

**6. The fallback `roc_auc` is the rule's answer and matches the precedents (P6; MET-5 Should, MET-8 Should)**

- **Evidence:** Perel judge "discrimination and calibration ... C statistics above 0.80", two criteria with neither
  named as deciding. MET-5 therefore gives no source metric, and MET-8's binary fallback is `roc_auc`, which is the C
  statistic they report. The same choice was made for heart_disease (Detrano's calibration plus percent correct),
  framingham_heart_study_fhs and cirrhosis_patient_survival_prediction (precedent check: consistent).
- **Answering the domain practitioner's `log_loss` option:** they call it "a weighing call, not a defect", and on the
  measured models ROC AUC and log loss rank the models the same way. Switching would depart from three precedents with
  the same facts (two criteria, no unique one) without a fact that sets this case apart. That needs the curator, and
  the default should stay.

**7. The data is the trial's own CC BY release; the refuted claims and impossible values are text or cleaning fixes (P5; PROV-8 Must, PROV-15 Must, EV-4; P7; CLEAN-10, CLEAN-11 Should)**

- **Provenance and licence:**
  - DOI 10.17037/DATA.10: "Creative Commons: Attribution 3.0", issued 2015 (DataCite, verified by the claim audit).
    This answers the blind reviewer's licence concern, since it had no access to Data Compass.
  - The copy is tied to the release by 20,207 patients, the dictionary's 44 variables, and Perel's count reproduced.
    The only untested link is a row-level comparison with the CSV behind freeBIRD's browser check, already on the
    human-check list.
- **The blind reviewer's top concern (GCS parts missing more often than in the source):** this is the documented
  0-to-missing step (CLEAN-10). It covers 1,642 rows where a part was "not assessed", and the total stays recorded. A
  missing indicator scores 0.504, so this is not a leak.
- **Concede and fix (none moves a score):**
  - The GCS count 1,639 should read 1,642. The 3 totals summed with a verbal 0 should be set missing or noted.
  - "33 to 397 days" should read "30 to 397".
  - "box adds nothing" should read "+0.004".
  - The 6 certain HR/RR swaps should be swapped back (column audit, option B). This is CLEAN-11's mildest certain fix
    on 0.03% of rows. The other implausible values (80 HR < 30 in total, age 1, more than 8 h) stay as recorded with a
    note. Under P3 over P7, a real task carries documented cleaning imperfections.
  - Shorten the treatment-arm bullet to the facts (precedent check, issue C, option a), so it sets no precedent
    against cirrhosis.
  - Drop "and tranexamic acid" from the use case (domain practitioner, option C): since the trial, tranexamic acid has
    been routine care.

**Judgment record (advocate's view).** Verdict: ship after text and metadata changes. Validity: USE-1, USE-3, USE-5
hold; USE-8 approximate as declared; LEAK-10, LEAK-16, LEAK-39 hold (the task gamer finds nothing beyond noise);
SPLIT-35 holds with a measured overlap of at most 0.004; SPLIT-32 is fixed by declaring `UnseenGroup`; SPLIT-36 is a
tree gap for a reviewer, and the split stays the same under every option; PROV-8 and PROV-15 hold, with the CSV
comparison left for a person. Value: TP-2 holds (+0.026 over the bedside score); MET-5 and MET-8 give the fallback.
Quality: CLEAN-10 applied; CLEAN-11 swap of 6 rows, the rest noted. For the curator: the tree branch, and `log_loss`
as a weighing call.

</details>

<details><summary>Critic</summary>

**Position: ship after changes.** The task is real, its inputs are clean and no leak was found (column audit, task
gamer: no exploit above the noise band). I do not argue for exclusion. Every point below has a mild remedy; points 1
and 2 are validity points on how the split is declared and must be settled before it ships, points 3 to 5 are
wording, provenance and cleaning.

**1. No time basis, and the offered `StationaryRelation` is not supported by the right test (P4; SPLIT-35, SPLIT-32, Should)**

- **Problem:** the definition declares no time basis (`dataset check`: `meta_time_basis_missing`). It is the only
  v0.2 definition with neither a time basis nor a temporal split (precedent checker, by grep). SPLIT-35 says the
  `ForcedIIDFromGrouped` tag "sits beside the time basis"; covertype and bioresponse, the two earlier cases, carry one.
- **Effect:** the rows are dated (2005-05 to 2010-01) and the use case also meets later patients; without a time basis
  the definition is silent on whether the relation held over time, and the builder's draft offers the curator a
  stationarity sign-off on the wrong evidence.
- **Evidence:** the builder's "flat" reading (temporal 0.833 vs random training of equal size 0.835) draws its control
  from all periods, so it is not the stationary-relation test. The split auditor ran that test (forward vs
  contemporaneous, matched sizes, 5 seeds x 5 folds): gaps +0.001, -0.009, -0.016 over the last three half-years, SE
  about 0.004; the newest gap is about five floors. Death rate falls from 19.0% (2005) to 14.7% (2009), and
  precedent (mic, breast_cancer_prediction, 2026-11-18) counts drift of care against stationarity.
- **Remedy:** add a time basis: `UnseenGroup` naming the new hospital as the use case's question and later patients as
  untested (or `ForcedIIDFromTemporal` beside the group tag), with the split auditor's table. Withdraw the
  `StationaryRelation` option from the issue; if the curator wants it, the issue should show the forward-vs-
  contemporaneous numbers, not the builder's control.

**2. The split leaf says "one place"; the data holds 274 unkeyed hospitals, and the group basis understates the overlap (P4; SPLIT-36, SPLIT-35, Should)**

- **Problem:** the walk answers `[PLACE.several]` with "no", but CRASH-2 enrolled at 274 hospitals in 40 countries;
  the release only withholds the key. `L-PLACE.random` is titled "one place, the transfer untested". The builder's
  draft edit to split_tree.md lists crash2 as that leaf's example, and `crash_head_injury_outcome` (same trials unit,
  same withheld site) would follow it.
- **Effect:** the split (random, `ForcedIIDFromGrouped`) is right under either reading, but the tree would record a
  false fact and set the precedent for the next freeBIRD trial.
- **Evidence:** split auditor finding 1, precedent checker issue A; the fill-in step already has the matching branch
  (`[FILL.key]` no, `L-FILL.no-key`, covertype).
- **Second half:** the builder's issue text says the box and the date were "measured to add nothing". Refuted in size
  by the claim auditor: the training rows' box death rate adds +0.0038 ROC AUC (paired SE 0.0008), the date +0.0010
  (SE 0.0004); the split auditor gets 0.842 to 0.846. That is the lower bound of the optimism for a new hospital.
- **Remedy:** a reviewer adds a "several places, no key" branch under `[PLACE.several]` (or widens the leaf title);
  do not apply the builder's draft as written. Put the measured overlap (+0.004 from the box rate, box-grouped
  -0.001) in `group_basis` and in the issue, in place of "nothing".

**3. The tranexamic-acid framing: a stale use-case clause and an unreviewed precedent on trial arms (P3; USE-1, USE-3/USE-6, Should)**

- **Problem:** the use case says the estimate speeds up "imaging, surgery and tranexamic acid". Since CRASH-2,
  tranexamic acid is given to every eligible bleeding patient without a risk estimate (domain practitioner, gap 4);
  the decisions the estimate drives today are trauma-team activation, massive transfusion and haemorrhage control.
  Separately, the treatment bullet argues the arm "would not be one either" if released. The only v0.2 trial with
  its arm, cirrhosis_patient_survival_prediction, keeps `Drug` as a feature because it is recorded at entry
  (precedent checker issue C).
- **Effect:** no data change; but the use case names a decision that no longer depends on the model, and a rule-like
  claim in a dataset note would bind `crash_head_injury_outcome` without a curator decision.
- **Remedy:** reword the use case to triage, imaging, surgery and transfusion (drop "and tranexamic acid" from the
  decisions; Perel's quote can stay as history). Shorten the treatment bullet to the facts: withheld by the release,
  its effect (14.5% vs 16.0%) stays in the label.

**4. The copy is tied to the release only by counts (P5; PROV-15, Must)**

- **Problem:** the data is hbiostat's Stata conversion; the trials unit's CSV was not reached (browser check) and no
  row was compared. Data Compass says the release has 46 fields; the dictionary and the copy have 44, the treatment
  code explains one, the other is unexplained (claim auditor, column auditor).
- **Effect:** an error introduced by the conversion would ship unnoticed. Risk is low: 20,207 rows, the 44 dictionary
  names and Perel's 3,076 deaths all reproduce, and the task gamer's 8% of rows not matching `crash2.rda` exactly is
  explained by our own GCS 0-to-missing (1,642 rows, 8.2%).
- **Remedy:** a person downloads `CRASH-2 data.csv` in a browser and compares it before ship; until then, the
  curation comments say plainly that the copy was not compared row by row and that the 46-vs-44 field count is open.

**5. Cleaning and notes that do not match the data (P7; CLEAN-10, CLEAN-11, Should)**

- **GCS:** 1,642 rows have a 0 part, not 1,639 as the note and the `GCS_PARTS` docstring say. In 3 rows only verbal is
  0 and `gcs_total` equals eye + motor + 0, so the total was summed with the missing part and is low by at least one
  point (claim auditor). Remedy: fix the count; set `gcs_total` missing in those 3 rows (or note them).
- **Heart and respiratory rate swapped:** 6 rows have HR under 30 and RR of 60 or more, a swap visible from the row
  itself; 80 rows have HR 3-28 with median SBP 90 and an 18% death rate (column auditor). Remedy: swap the 6 back
  (the row decides, no outside threshold); note the other 74.
- **Late deaths:** "33 to 397 days" should be "30 to 397 days" (claim auditor). One patient aged 1 (next youngest
  14): set to missing or name it in the age note.
- Small size is no reason to skip these; they are cheap and safe, so they are fixed (principles, "Validity, then
  value, then quality").

**Not raised**

- The random split itself: under SPLIT-35 it is the right regime, and box grouping (-0.0006, SE 0.0024) and temporal
  windows answer other questions.
- The metric: `roc_auc` fallback follows heart_disease; `log_loss` (domain practitioner) ranks the measured models
  the same, so it changes no decision here.
- The 3 undated deaths (builder issue 2): drop is right; the claim auditor could not confirm how Perel counted them.

</details>

<details><summary>Advocate rebuttal</summary>

The critic and I agree on the verdict (ship after changes), on the split itself, on the metric and on dropping the 3
undated deaths. Most of the critic's remedies are already in my brief. Two points stay open, and both are narrow:
which time-basis tag to declare, and whether the row-level CSV comparison must happen before shipping.

| Critic's point | Concede / dispute | What follows |
|---|---|---|
| 1. No time basis; withdraw `StationaryRelation` | concede, and dispute one remedy | Declare `UnseenGroup`, not `ForcedIIDFromTemporal` (below) |
| 2. Leaf says "one place"; overlap understated | concede | A reviewer adds the no-key branch; `group_basis` gives +0.004 (box rate) and -0.001 (box-grouped) |
| 3. Tranexamic-acid wording; treatment-arm bullet | concede | Drop "and tranexamic acid" from the decisions; shorten the bullet to the facts |
| 4. Copy tied to the release only by counts | concede the note, dispute the gate | Note it in the curation comments; the browser comparison stays a check for a person, not a condition for shipping (below) |
| 5. GCS count, 3 summed totals, HR/RR swaps, 30 days, age 1 | concede all | Fix the count; set `gcs_total` missing in the 3 rows (CLEAN-11: a wrong value becomes missing, the row stays); swap the 6 back; note the other 74; fix "30 to 397"; set age 1 missing or name it |

**Point 1: `UnseenGroup`, not `ForcedIIDFromTemporal` (SPLIT-32, SPLIT-35, Should)**

- The critic offers either tag. Take `UnseenGroup`. The use case's question is a new hospital: Perel validated the
  model on another country's registry. When a use case meets both a place and a later time, the tree sends it to the
  place step. The place-step precedents (heart_disease, gossis) declare the place and name the later period as
  untested.
- `ForcedIIDFromTemporal` would put two forced tags on one random split. It would also read as if time were the
  regime the use case implies, which contradicts "one regime, the one the use case implies" (the principles'
  temporal-against-grouped tension; SPLIT-3, USE-10).
- The drift the critic cites belongs in the text of the `UnseenGroup` line: the split auditor's forward-vs-
  contemporaneous gaps (+0.001, -0.009, -0.016), with later patients named as untested. The split auditor also notes
  that part of that gap may be a change in the hospital mix, which again points to place.

**Point 4: a note, not a gate (PROV-15 Must, PROV-8 Must; EV-2)**

- PROV-15 asks us to note a copy's problems. No problem was found:
  - The copy has 20,207 patients, which matches Data Compass's 20,211 randomised minus 4 consent withdrawals.
  - Its 44 columns are the dictionary's 44 variables, with the type letter dropped from each name.
  - Perel's 3,076 deaths reproduce exactly from the copy's dates.
  - The critic itself explains the task gamer's 8% of unmatched rows by our own GCS 0-to-missing step (1,642 rows,
    8.2%).
- The source is the trials unit's own CC BY 3.0 release (PROV-8 holds). The 46-field count is Data Compass's page
  text, while the dictionary, the primary document, lists 44. Under EV-2, the primary document and a measurement on
  the data outrank a page.
- Holding the dataset back until someone does a browser download would rest a Must on a risk with no evidence behind
  it. Remedy: the comments say that the copy was not compared row by row with the CSV and that the 46-vs-44 count is
  unexplained. The comparison stays on the human-check list. If it finds a difference, the dataset is reopened.

**Net position**

Ship after these changes:

- the time basis `UnseenGroup`, with the forward-vs-contemporaneous table;
- the overlap given in numbers in `group_basis`;
- the tree branch, added by a reviewer;
- the use-case wording and the shorter treatment-arm bullet;
- the provenance note;
- the four cleaning and count fixes.

None of these changes a fold or a model ranking. Only the tree branch needs a reviewer.

</details>

<details><summary>Critic rebuttal</summary>

The advocate concedes the substance of all five of my points and proposes the same remedies, so little is left to
dispute. We agree on the verdict, ship after changes. The remaining differences are about wording and about what has
to happen before the dataset ships.

**Conceded**

- **Advocate 1, 2, 5 (real task, no leak, worth benchmarking):** conceded in full. I raised none of them; the
  evidence holds (USE-1, USE-5, LEAK-10, LEAK-16, LEAK-39; task gamer's best exploit +0.0010 inside the noise; boosting
  +0.026 over Perel's three-variable core).
- **Advocate 6 (`roc_auc` fallback):** conceded. Same position as my "Not raised" line: MET-5 gives no single source
  metric, heart_disease and framingham are the precedents, and `log_loss` ranks the measured models the same.
- **Advocate 4 (time basis):** we agree: `UnseenGroup`, later patients untested, the split auditor's
  forward-vs-contemporaneous gaps (+0.001, -0.009, -0.016, SE about 0.004) in the text, and no `StationaryRelation`
  offer. My point 1 is settled once that line is in the definition.

**Disputed (narrowly)**

- **"Ship as defined, with fixes that change no row, no fold and no score" (advocate headline and 7).** This is not
  accurate. The advocate's own list includes swapping back 6 HR/RR rows and setting 3 `gcs_total` values missing
  (CLEAN-11, CLEAN-10). Both change rows, though not folds or measurably the score. They are definition changes, so
  the verdict is "ship after changes" (the advocate's own judgment record says so), not "as defined". On the 3 GCS
  totals, the advocate leaves it as "set missing or noted". I hold set missing: the row shows the total was summed with
  a part the definition already treats as not assessed, so the value is wrong by the definition's own rule. That is
  CLEAN-10's cheap and safe fix (P7), not a judgement call.
- **Advocate 3 (split leaf as "a gap in the shared tree, not in the dataset").** I agree the split is right under
  every option. But the definition carries `split_leaf = "L-PLACE.random"`, and the builder's draft would list crash2
  as the example of a leaf titled "one place". `crash_head_injury_outcome` would copy that. Under the empty-leaf rule
  and SPLIT-36, the reviewer's tree decision comes before the leaf ID and the tree example are written, not after. The
  remedy is the same as the advocate's option a. My dispute is only about order: the builder's draft edit to
  split_tree.md must not land as written. The definition's `group_basis` should also state the measured overlap
  (+0.004 from the box rate, box-grouped -0.001); the advocate cites these numbers but does not ask for them in the text.
- **Advocate 7, provenance ("PROV-15 holds, the CSV comparison left for a person").** PROV-15 (Must) asks that a
  copy's problem be noted. The comparison is untested, and Data Compass's 46 fields against the copy's 44 are
  unexplained. Today the curation comments say only that the CSV sits behind a browser check. They do not say the copy
  was not compared or that the field count is open. Remedy unchanged: one sentence in the notes now, plus the browser
  comparison on the human-check list. A builder report is not the record.

**No new points**

No new fact came up; I add nothing.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Recommendation: ship after changes.** One small issue for the curator (heart rates under 30/min, a CLEAN-11
reading never put to the curator); issue 5 and issue 3 stand; everything else is a change now or text.

**Facts**

The sides agree on every number. Three reports reproduce the four-class figures (log loss 0.449-0.453 against the
recorded 0.451; all-cause read-off 0.839-0.841; head 0.919-0.922, bleeding 0.805-0.810, other 0.717-0.724).

Facts both sides accept and that change text, not decisions:
- Ageron et al., BMJ Open 2019;9:e026823 model in-hospital death due to bleeding within 28 days on CRASH-2 (with a
  French registry), cause by the responsible clinician: our "Bleeding death" class. The domain practitioner
  reproduces their CRASH-2 subset (13,482 patients at 3 h or less, 815 bleeding deaths). So the four sentences "no
  published model of the causes" / "no published model predicts it" / "No source scores the cause of death" are
  false for the bleeding class. No published model exists for head-injury or other death.
- Bleeding against the rest: ROC AUC 0.806 (LightGBM, all rows), 0.818 (3 h or less), below Ageron's 0.85-0.88 on a
  pool with a 1%-bleeding-death registry. TP-11 asks to explain a score above the field; this is below it.
- Per-cause box rates (training rows) add -0.0064 log loss (SE 0.0006), Other death +0.026 one-vs-rest AUC (SE
  0.0025), bleeding +0.006, head +0.001 (devil's advocate). The overlap in the shipped score: box-grouped folds
  +0.0014, blocks of 10 / 50 consecutive boxes +0.0026 / +0.0028 log loss, about one SE (split auditor).

The one fact in dispute (issue 3): is the forward-vs-random gap of the devil's quarterly windows (+0.022 at the 50%
point falling to +0.002 at 90%) time drift or the random control's share of the test quarter's hospitals? The
critic asked for a site-free control; the advocate said no site key exists. A partial key exists: consecutive boxes
share a hospital (split auditor finding 3: lag-1 correlation of the penetrating share 0.41, falling to 0.01 by lag
20). So I reran the quarterly design with a second control, random training from non-test rows whose box number is
more than K from every test box (K = 25 and 100), equal training sizes, 3 draws, paired patient bootstrap:

| Quarter | Train n (K=25 / 100) | fwd - A (DA's control) | fwd - B, K=25 | fwd - B, K=100 | B - A, K=25 |
|---|---|---|---|---|---|
| 2008-07 | 9,974 / 6,549 | +0.022 (0.006) | +0.017 (0.006) | -0.001 (0.008) | +0.005 (0.005) |
| 2008-10 | 9,993 / 5,946 | +0.005 (0.004) | -0.004 (0.006) | -0.012 (0.008) | +0.010 (0.005) |
| 2009-01 | 6,705 / 3,266 | +0.003 (0.005) | -0.014 (0.007) | -0.036 (0.010) | +0.017 (0.007) |
| 2009-04 | 8,966 / 5,739 | +0.006 (0.005) | -0.006 (0.006) | -0.024 (0.007) | +0.011 (0.006) |
| 2009-07 | 9,783 / 7,506 | +0.007 (0.004) | -0.018 (0.006) | -0.031 (0.008) | +0.025 (0.006) |
| 2009-10 | 13,683 / 10,929 | +0.004 (0.003) | -0.002 (0.004) | -0.014 (0.006) | +0.006 (0.004) |

Log-loss differences (bootstrap SE), positive = first model worse; the fwd - A column uses the K=25 training size.

Reading:
- Once the test quarter's box neighbourhood leaves the control, the forward model is as good or better in 5 of 6
  quarters (K=25) and 5 of 6 (K=100, the sixth -0.001). Only the 50% quarter keeps a forward loss at K=25 (+0.017).
- Removing the neighbourhood costs the random control +0.005 to +0.025 at equal size. So the devil's forward gap is
  mostly the random control's share of the test quarter's hospitals, not a time shift.
- Limits: the box neighbourhood is a partial site key; in later quarters control B is almost all older rows, so B
  mixes "other sites" with "earlier"; the forward model still holds the same hospitals' earlier patients. The file
  cannot separate time from site cleanly; what it shows is that no time penalty survives a partial site control.
- Bearing on decisions: none. The tag stands by the leaf rule either way; a reading short of "flat across designs"
  supports neither `StationaryRelation` (a person's call) nor issue 3's option B (windows), which the curator weighed
  with a stronger drift reading in hand and declined. The critic's condition for a reopen ("if a site-free control
  confirms the drift") is not met. The text changes (text fix 1).

**Past decisions**

| Decision | Ruling | Basis |
|---|---|---|
| Issue 5 b: four classes (Andrej 12-01) | **stands** | See below. |
| Issue 3 A: `ForcedIIDFromTemporal` via the leaf rule (Andrej 12-09) | **stands; `time_basis` text falls** | Both sides keep the tag; the leaf rule names it whatever the reading. The text quotes binary ROC AUC gaps on a target that no longer ships and a reading that depends on the design (text fix 1). Tried: four-class log-loss gaps in four designs (flat by the probe's window rule, not flat with whole half-years, +0.002 to +0.022 quarterly) and my partial site control (the quarterly gap disappears once the box neighbourhood leaves the control). Nothing settles drift; the tag does not depend on it. |
| Issue 2 C: `L-PLACE.random` as written (Andrej 12-01) | **stands** | Tried: box-grouped and box-block folds on four classes, +0.001 to +0.003 log loss, about 1 SE; tree walk reaches the leaf blind (split auditor). Both sides concede. |
| Issue 1 A: 3 undated deaths out (Andrej 11-30) | **stands** | 3 of 20,124 rows; both sides concede. |
| Metric `log_loss` (Andrej 12-01, 12-09) | **stands; reason needs new text** | MET-5/MET-8: Ageron, like Perel, reports C, calibration slope and E/O side by side; the drift shows in log loss, not AUC. The reason's first clause is false (text fix 2). |
| Rows: transfers (1,388) labelled Alive | **stands; line missing** | The distinguishing fact is agreed and Resolved (nhamcs issue 9 A, 2026-12-01, Lennart: row 9 assigns the crash2 line to the main session). Executing that assignment is a text fix, not a new decision (text fix 4). |
| Rows: 46 exact duplicates kept | **stands; note missing** | Distinct `entryid`, 38 of 42 sets across boxes and dates; lookup gain 0.0000 (task gamer). LEAK-19 asks for the note (text fix 5). |
| Rows: 74 heart rates under 30/min kept | **needs the curator** | Issue 1 below. |
| Cleaning: GCS 0 -> missing, 3 summed totals | **stands; mask incomplete** | 3 rows with verbal NA and total = eye + motor are missed by `eq(0)` (change now). |
| `fit = approximate` | **stands; `fit_reason` needs new text** | Seen hospitals, income level and treatment arm withheld, one clinician's cause; drop "no published model predicts it", add the transfers. |

**Issue 5 stands: why not a reopen**

- **The false sentence was a con of b, not a premise of it.** Issue 5 listed "no published model of the causes" against
  b (and, in the first-round issue, "no published model for it" against the bleeding sibling). Ageron 2019 removes that
  con for the bleeding class under b and e alike; it cannot tip the weighing from b to e.
- **The curator's stated reason is untouched and now measured.** "Can steer treatment decisions": among the 3,076 deaths
  head injury vs bleeding scores ROC AUC 0.865-0.874, head-injury death is 28.4% at GCS 3-8 against 0.5% at 13-15 while
  bleeding death spreads across bands (domain practitioner). Options d and e both lose the head-injury class, the best
  separated one (0.92) and the one the curator asked for.
- **The site coding in Other death is an overlap of the split, not a defect that d or e removes.** It reaches the
  shipped score at about one SE (box-grouped +0.0014, 50-box blocks +0.003); no participant holds the box rates (the
  task gamer's site proxies stayed within noise). d keeps the same "other" deaths inside "any other death"; e's bleeding
  sibling carries +0.006 too. Whether the box effect is coding habit or real differences in late deaths (multi organ
  failure, sepsis) between hospitals cannot be told from the file. SPLIT-35's remedy, the overlap stated in
  `group_basis`, fits it (text fix 3).
- **What b loses is measured and small.** All-cause read-off 0.839 against 0.840 binary; bleeding class 0.806 against
  the separate sibling's 0.808.
- Reflection for the record's text (not a decision): evidence missing. No literature search for the cause target was
  run when the target changed on 12-01, and the attribution con was never tested.

**Overlooked problems and new findings**

| Finding | From | Ruling |
|---|---|---|
| Published bleeding-death model (Ageron 2019) | domain practitioner, critic | Change now (text): fit_reason, metric reason, Background lines; cite it as the source of the bleeding class. |
| Box per-cause rates: Other death +0.026, log loss -0.006 | devil's advocate | Change now (text in `group_basis`, one clause in `fit_reason`). Not an issue (above). |
| `time_basis` and `group_basis` quote binary numbers | devil's advocate, split and claim auditors | Change now (text fixes 1, 3). |
| GCS verbal NA: 3 totals equal eye + motor kept | column auditor | Change now, no decision: mask `isna() \| eq(0)` in `_clean` step 3 (29 totals missing in all). Rebuild + `dataset check`. |
| Heart rates under 30/min (74 rows) kept though the notes call them slips | column auditor | Needs the curator: issue 1. |
| Transfers labelled Alive, no line | precedent checker, column auditor | Change now (text fix 4): the line nhamcs issue 9 assigned. |
| 46 duplicates, no LEAK-19 note | precedent checker | Change now (text fix 5). 4 same-box, same-date sets: name them, keep them (4 rows). |
| Treatment effect falls on bleeding death (RR 0.85 against 0.91 all-cause) | domain practitioner, DA, blind reviewer, task gamer | Change now (text fix 6). |
| About 14 Other-death free texts name a single head or bleeding cause | column auditor | Change now (count in the target note); the label is the clinician's tick, 1.8% of the class. |
| 3 more HR/RR swaps the rule misses (rr 67/87/89 = hr; rr 72 with hr 34) | column auditor | Not an issue: the existing note on equal rates covers them; add the count. |
| Perel's predictors omit respiratory rate and the treatment adjustment | claim auditor | Change now (text fix 7). |
| Binary box-rate gain +0.0022 (SE 0.0008) against the record's +0.004 | claim auditor | Change now (text: "+0.002 to +0.004 depending on the model"), folded into text fix 3. |
| Blind reviewer: GCS components blanked "silently" | blind reviewer | Not an issue: the recode of a part of 0 is documented with its count (first round). |

**Task gamer's exploits**

| # | Exploit | Gain over the regularised model | Rule | Note / warning | New or known |
|---|---|---|---|---|---|
| 1 | Row position as feature | -0.0004 mean (within -0.0022..+0.0017 of a random column) | LEAK-24 row order | none | Not an issue |
| 2 | Train-label mix in a row window (+-25 / +-200) | -0.004 (hurts) | LEAK-24 | none | Not an issue |
| 3 | Exact-duplicate label lookup (90 rows) | 0.0000 | LEAK-19 | duplicate info in `dataset check` | Known; note added by text fix 5 |
| 4 | Recording style (GCS parts missing, rounding, missing count) as site proxy | +0.0004 mean, within noise | SPLIT-35 overlap | `group_basis` | Known; no size change |
| - | Treatment arm withheld caps the bleeding class | - | USE-8 | treatment-arm bullet | Not an exploit; text fix 6 |

The definition has no `Potential leak, kept on purpose:` bullets and no accepted warnings, and none is needed.

**Issues for the writer**

**Issue 1: Keep the 74 heart rates under 30/min as recorded, or set them missing where the patient is perfused?**

- **Problem (lead fact).** The definition's own note reads the 74 heart rates of 3-28/min as entry slips, yet keeps
  them "as recorded"; CLEAN-11 keeps values as recorded only when they are unusual, and makes impossible ones missing.
  57 of the 74 have SBP >= 80, 33 have GCS 15 and 60 survive (column auditor). The keep was the builder's
  choice; no curator line covers it.
- **Evidence.** A rate of 3-20/min with a normal blood pressure in a conscious patient who survives is not physiology;
  the same rates with SBP under 60 can be a peri-arrest patient. 0.4% of rows; no score effect expected either way.
  Recorded: "80 heart rates under 30/min (74 after the swap; median SBP 90, 18% deaths)"; second round: same counts,
  18.9% deaths.
- **Options.**

  | Option | What | For | Against |
  |---|---|---|---|
  | a (implemented) | Keep all 74 as recorded, with the reason restated: a slip is not provably impossible per row | no rule reads a combination of inputs; the advocate's position | the note calls them slips; CLEAN-11 keeps only the unusual |
  | b | Set heart rate missing where it is under 30 and SBP >= 60 (about 60 rows) | a rule from the inputs, never the label; keeps the peri-arrest cases | a threshold chosen here, not by the source |
  | c | Set all 74 missing | simplest | also blanks possible agonal rates |

- **Recommendation: b.** It follows CLEAN-11 for the rows the note itself reads as slips and leaves the plausible
  peri-arrest ones. a is reasonable for a curator who reads "impossible" per value, not per combination. Both sides
  accept a or b.
- **Rules.** CLEAN-11 (Should), LEAK-25 (the rule reads no label).

No other issue. Issue 5 b, issue 3 A, issue 2 C, issue 1 A and the metric stand.

**Cross-dataset item for the main session (not a dataset issue)**

The devil's advocate's rule note: when a decision changes the target, every measurement a basis or an open issue
quotes is re-run on the new target before another issue is decided on it. Issue 3 was decided on 12-09 on binary
figures after issue 5 changed the target on 12-01; the 12-01 Resolved line called them "rewritten (dated)". A line in
the review skill's apply step would catch it. Also, a literature search for the new target when a target changes (the
Ageron miss).

**Text fixes (no decision)**

1. `time_basis`: replace the binary sentence with the four-class log-loss readings and their designs. Proposed: "Later patients are untested. On the four classes and log loss, forward against
   contemporaneous training reads flat or not flat depending on the windows (whole half-years +0.004, +0.000,
   +0.005; the probe's rule, whose newest window is January 2010 alone, flat), and the quarterly forward gap (+0.002
   to +0.022 against random training) mostly vanishes when training rows from the test quarter's box neighbourhood
   are left out of the control, so time and site cannot be separated without a site key; the death rate falls from
   19.0% (2005) to 14.7% (2009). Not taken as stationary." Drop the binary ROC AUC gaps (they also do not reproduce
   under a size-matched design: claim auditor).
2. `fit_reason`, metric reason, issue 5 Background: drop "no published model predicts it" and "No source scores the
   cause of death"; cite Ageron et al., BMJ Open 2019;9:e026823 for the bleeding class (C 0.88 development, 0.85
   pooled; ours 0.806, on a trial population without the registry's easy negatives); no published model of head-injury
   or other death. Metric reason: Ageron, like Perel, report discrimination and calibration side by side (MET-5), so
   the fallback stands.
3. `group_basis`: add the four-class rows: box-grouped against random +0.0014 log loss, blocks of 10 / 50 boxes +0.003,
   about 1 SE (split auditor); training-row per-cause box rates -0.006 log loss (SE 0.0006), Other death +0.026 AUC,
   bleeding +0.006, head +0.001 (devil's advocate); binary box-rate gain "+0.002 to +0.004 depending on the model".
   `fit_reason`: one clause, "Other death is partly site-dependent". Optionally: leaving out the test quarter's box
   neighbourhood (+-25 boxes) costs random training +0.005 to +0.025 (mediator check, mixed with time), so "a lower
   bound" stays the right wording.
4. Transfers (nhamcs issue 9, row 9): a `curation_comments` bullet and a CC line: "1,388 patients transferred alive to
   another hospital (8.1% of Alive) are Alive, because the trial's protocol fixes the endpoint as death in hospital
   within 28 days; nhamcs_ed_death_after_triage drops its transfers because NHAMCS has no source label after a
   transfer (USE-5)." `fit_reason`: a death after transfer is not seen.
5. Duplicates (LEAK-19): 42 sets, 46 extra copies, each with its own `entryid`, 38 sets across boxes and dates: distinct
   patients with coarse vitals, kept; 4 sets share a box and a date.
6. Treatment-arm bullet: the effect falls mostly on bleeding death (4.9% against 5.7%, RR 0.85; all-cause RR 0.91,
   Lancet 2010), so absolute bleeding risks run high for today's treated patients.
7. Perel note: Perel's model also uses the respiratory rate and adjusts for the treatment allocation, which the release
   withholds too.
8. Target note: about 14 Other-death free texts name a single head or bleeding cause and 25 both; kept as the
   clinician ticked.
9. HR/RR note: 3 more rows with the respiratory rate equal to the heart rate above 60, and one rr 72 with hr 34
   (depends on issue 1 for the under-30 wording).

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Verdict: **ship stands**. No decision falls. The two split texts (`time_basis`, `group_basis`) quote numbers measured on
the binary target that no longer ships. On the four classes the time reading is the same, and stronger on the shipped
metric. The site signal is larger, mostly in "Other death".

**Part 1: overlooked problems**

**1. Issue 3's time evidence was on the wrong target. Re-measured on the four classes, the reading holds and is stronger on log loss**

The split auditor's design is reproduced exactly: the newest three half-years, forward training of equal size against
contemporaneous training, 5 x 5 folds, paired. A positive log-loss gap means the forward model is worse.

| Period | Test rows | Log loss fwd / con | Gap (naive SE) | All-cause AUC gap, 4-class model | Recorded binary AUC gap |
|---|---|---|---|---|---|
| 2008-07..12 | 3,486 | 0.483 / 0.484 | -0.001 (0.004) | +0.007 | +0.001 |
| 2009-01..06 | 3,169 | 0.518 / 0.505 | **+0.013** (0.005) | -0.007 | -0.009 |
| 2009-07..2010-01 | 2,910 | 0.524 / 0.500 | **+0.024** (0.005) | -0.010 | -0.016 |

The quarterly windows (section 2 of the script) are a cleaner design. Each quarter from the 50% point is scored with a
forward model trained on everything up to 28 days before the quarter. The control is random training of the same size
drawn from all other rows, averaged over 3 draws. The SE comes from a patient bootstrap.

| Quarter | Train share | Log loss gap fwd - random (SE) | All-cause AUC gap |
|---|---|---|---|
| 2008-07 | 0.50 | +0.022 (0.006) | -0.006 |
| 2008-10 | 0.59 | +0.007 (0.004) | -0.002 |
| 2009-01 | 0.67 | +0.010 (0.004) | -0.003 |
| 2009-04 | 0.75 | +0.005 (0.004) | -0.008 |
| 2009-07 | 0.83 | +0.004 (0.002) | -0.004 |
| 2009-10 | 0.90 | +0.002 (0.002) | +0.000 |

* The forward model is worse in every quarter. Most of the loss is calibration, not ranking: the log-loss gaps are
  about 2 to 4 SE early on, while the AUC gaps are about 1 SE.
* The class mix drifts:
  * The death rate falls from 17.7% (2007) to 14-15% (2008-09).
  * Head-injury deaths fall from about 7% of rows (2006-07) to about 5-6% (2008-09).
  * The proportion of deaths in "Other death" moves between 0.20 and 0.31 from one half-year to the next.
* A random control shares the test quarter's active hospitals, so these gaps mix time with site. A forward-only gap
  cannot be measured cleanly without a site key.
* One design I tried does not work, and I do not use it. Averaging the 5 repeats' predictions before a bootstrap gives
  the opposite sign (-0.015 to -0.025). The 5 forward models see different random prior rows, so averaging them is an
  ensemble over more data. The 5 contemporaneous models reuse the same pool.
* Effect on the task: none on the split. `ForcedIIDFromTemporal` is right, and `StationaryRelation` stays unsupported,
  now on the shipped target as well. The `time_basis` text still quotes binary ROC AUC gaps. It says "On all-cause
  death (the binary target shipped until 2026-12-01)", which is honest but stale.
* Options:

  | Option | What it does | Pro | Con |
  |---|---|---|---|
  | a | Keep the text | no edit | the reason cites a target that is not scored |
  | b | Replace with the four-class log-loss gaps above (recommended) | the reason quotes the shipped target and metric | one text edit |
  | c | Switch to a temporal split on the randomisation date (issue 3's B) | tests the shift the data does show | goes against the leaf rule decided 12-09; the use case's question is place |

* Reflection: **evidence missing**. Issue 5 changed the target on 12-01. The 12-01 Resolved line says the binary
  figures in the bases were "rewritten (dated)". No step re-ran them. Issue 3 was then decided on 12-09 on binary
  evidence. A target change should re-run every measurement that a basis or an issue quotes.

**2. The site signal is larger on the four classes, mostly in the cause attribution of "Other death"**

Section 3 of the script repeats the `group_basis` test on the four classes.

* Grouping by box against random patients changes log loss by -0.002 (SE 0.0045): noise, as on the binary target.
* Adding the training rows' per-cause death rates of the patient's box changes log loss by **-0.0064 (SE 0.0006)**.
  The per-class ROC AUC changes, one class against the rest:

  | Class | Change in ROC AUC (SE) |
  |---|---|
  | all-cause | +0.0048 (0.0005), as on the binary target (+0.004) |
  | head injury | +0.0011 |
  | bleeding | +0.0064 (0.0013) |
  | other death | **+0.0259 (0.0025)** |

* Reading: whether a death is ticked as "other" (multi organ failure, sepsis, and the like) depends on the hospital.
  The class is partly a site's coding habit. A random split, where test patients have hospital-mates in training,
  rewards that habit.
* Scale: 0.006 log loss is about a third of the linear vs LightGBM gap in the task probe (0.458 vs 0.462-0.482). It is
  not enough to change the verdict. It is a lower bound, because a box is only a fragment of a hospital.
* Options:

  | Option | What it does | Pro | Con |
  |---|---|---|---|
  | a | Keep the text | no edit | the group basis quotes only the binary +0.004 |
  | b | Add the four-class numbers to `group_basis` and a note in `fit_reason` (recommended) | states the overlap for the shipped target | one text edit |
  | c | Merge "Other death" into a three-class target (alive, head injury death, bleeding or other death) | removes the most site-dependent class | reopens issue 5, which Andrej decided for b |

* Reflection: **evidence missing**. This is the same cause as problem 1. Issue 5's options named "the cause is one
  clinician's attribution" as a con, but nobody tested whether that attribution varies by site.

**3. The withheld treatment arm affects the bleeding class most (note, not a defect)**

* The treatment-arm bullet quotes only the all-cause effect (14.5% against 16.0%).
* My recollection of the trial's Lancet 2010 paper, not re-read this round: tranexamic acid lowered bleeding deaths
  (about 4.9% against 5.7%) and barely changed the other causes.
* So the arm's unexplained variation falls mostly on one class.
* Recommendation: one clause in the bullet, after checking the figures in the paper. Nothing else changes.
* Reflection: a question nobody asked after the target changed.

**Gaps I looked at and found sound**

* Duplicates: 42 groups (88 rows). Only 4 groups share a date and a box; the rest are different patients with
  rounded vitals. Labels: 84 Alive, 4 Bleeding death. This is consistent with the first round's reading.
* Death dates: no death falls before randomisation. The median day of death is 0 for bleeding, 2 for head injury and
  3 for other. A cause-of-death target fits the prediction point.
* The four-class numbers reproduce. On 5-fold random splits: log loss 0.449 (recorded 0.451 on 3 folds), all-cause
  AUC 0.841 (0.839), head injury 0.922, bleeding 0.810, other 0.724 (recorded 0.920 / 0.808 / 0.722).

**Part 2: decisions on trial**

| Decision | Who and when | Case against | Test | Recorded | Mine | Verdict |
|---|---|---|---|---|---|---|
| Issue 3, A: `ForcedIIDFromTemporal` via the leaf rule | Andrej 12-09 | the gaps were measured on the binary target; on four classes the relation might be flat, which would support `StationaryRelation` | forward vs contemporaneous, plus quarterly windows, on four classes | AUC gaps +0.001 / -0.009 / -0.016 | log-loss gaps -0.001 / +0.013 / +0.024; quarterly +0.002 to +0.022 | **stands**; text stale (problem 1) |
| Issue 5, b: four classes | Andrej 12-01 | cause = one clinician's tick, "other" mixed and site-dependent; option e (binary + bleeding sibling) avoids the attribution | reproduce the target table; per-cause box rates | log loss 0.451; other 0.722 | 0.449; other 0.724, and +0.026 from box rates | **weakened** (problem 2): still defensible on the use case, but "Other death" carries a measurable site habit |
| Issue 2, C: `L-PLACE.random` as written | Andrej 12-01 | leaf title "one place" vs 274 hospitals | box-grouped vs random on four classes | binary +0.001 | log loss -0.002 (SE 0.0045) | stands (the split is unchanged by any option; the leaf now names its time basis) |
| Issue 1, A: 3 undated deaths out | Andrej 11-30 | keeping them would match Perel's 20,127 | none needed (3 rows) | - | - | stands |
| Issue 4 / metric: log loss | Andrej 12-01, 12-09 | per-class or all-cause AUC as the use case's number | time drift shows in log loss, not AUC | - | log loss sees the calibration drift that AUC misses | stands; it scores what the use case acts on |
| Rows (80 without an outcome form out; ages < 16, > 8 h, HR < 30 kept) | builder, unargued | - | counts reproduce through `_clean` | 20,124 | 20,124 | stands |
| Columns (entry form only; `source`, box, date dropped) | builder, unargued | the date adds signal | date +0.001 (first round); box per-cause +0.006 log loss (a site leak, rightly dropped) | - | - | stands |
| Split (random, 3 x 3, `ForcedIIDFromGrouped`) | builder | a temporal split would test the drift | quarterly windows | - | drift +0.002 to +0.022 | stands under the 12-09 leaf rule; the texts need the four-class numbers |

**Issue 5 (weakened): the case, the options and my recommendation**

* The case against: the per-cause rates of a patient's box improve the "Other death" ranking by +0.026 AUC. That is
  ten times the all-cause effect. Part of what the class rewards is the hospital's coding.
* Options:
  * **b, as decided.** Pro: the use case's decisions differ by cause, and nothing is selected on the outcome.
    Con: one class is partly site coding.
  * **d, three classes: alive, bleeding, any other death.** Pro: it removes the weakest attribution. Con: it loses
    the head-injury class that Andrej asked for.
  * **e, binary target plus a bleeding sibling.** Pro: it keeps Perel's task. Con: two tasks on one cohort.
* Recommendation: keep b, and record the four-class overlap in `group_basis` and `fit_reason`. The effect is real but
  small next to the model differences, and the class split serves the stated use case.
* Reflection: evidence missing. The attribution's reliability was named as a con and never tested.

**Recommended edits (for the curator; nothing was edited)**

1. `time_basis`: replace the binary ROC AUC gaps with the four-class log-loss gaps, from either the size-matched table
   or the quarterly windows.
2. `group_basis` and `fit_reason`: add "on the four classes, the box's per-cause rates add -0.006 log loss (SE 0.0006),
   mostly in Other death (+0.026 AUC one class against the rest)".
3. Treatment-arm bullet: add the cause-specific effect, after checking the figures in the Lancet 2010 paper.

Rule note: the review skill should say that when a decision changes the target, the measurements quoted in the
time and group bases are re-run on the new target before any other issue is decided on them.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Position: **ship as defined; every past decision stands.** The texts quote numbers from the binary target and miss a
few facts. Those are text fixes, not reasons to reopen anything. No new computation: every number below comes from the
panel's own reports, with the file named.

**Opening brief**

**1. Issue 5 (four classes) stands. The cause is what the clinician acts on, and an independent group has used this label (USE-5 Must, LEAK-22)**

* **The cause carries signal beyond all-cause risk.** Among the 3,076 deaths alone, head injury vs bleeding scores
  ROC AUC 0.865 (logistic) and 0.874 (LightGBM). Three-class log loss is 0.87 against 1.083 for the constant.
  * Head-injury death is 28.4% of patients at GCS 3-8 and 0.5% at GCS 13-15.
  * Bleeding death is spread across the GCS bands (9.8%, 7.9%, 3.6%).
  * The two branches lead to different actions: haemorrhage control and transfusion for bleeding, CT and
    neurosurgery for head injury. Source: domain practitioner, findings 3 and 5.
* **The four classes contain both published targets.** 1 - P(Alive) reproduces Perel's all-cause task (0.839 to 0.841
  against binary 0.840). The bleeding class is Ageron et al. 2019's target. So USE-5's "resolution the actor acts on"
  is met, and nothing is lost.
* **The label's reliability was the open con. It now has outside support.** Ageron et al. (BMJ Open 2019) built a
  published model on exactly this label: death due to bleeding within 28 days, cause recorded by the responsible
  clinician, on CRASH-2. The domain practitioner reproduced their subset count on our rows (815 bleeding deaths at
  3 h or less). USE-5 allows a source label from a named publication to ship with `fit="approximate"` and a note.
  `fit_reason` already says "the cause is one clinician's attribution".
* **Reproduced by three panel members.** Four-class log loss is 0.449 to 0.453 against 0.451 recorded. Per class:
  head 0.919 to 0.922, bleeding 0.805 to 0.810, other 0.717 to 0.724 (devil's advocate, claim auditor,
  blind reviewer). The blind reviewer, without our notes, chose the same four-class reading.
* **The alternatives are worse on higher rules.** Dropping Other death selects on the outcome (LEAK-22, 0.863 on the
  rows left). Option d (merge other into bleeding) loses the head class the curator asked for. Option e (binary plus a
  bleeding sibling) gives two tasks on one cohort for less resolution.
* **Precedents.** framingham (competing deaths stay as a class), international_stroke_trial_outcome (three-class trial
  outcome), pips2 (bands replaced a 30-day binary on 12-01). Source: precedent checker.

**2. The site signal in Other death is real but small. The mildest remedy is the `group_basis` note (SPLIT-35 Should; remedy ladder)**

* **The finding, conceded.** A box's per-cause death rates add -0.0064 log loss (SE 0.0006), and +0.026 one-vs-rest
  AUC for Other death (devil's advocate, problem 2).
* **What it means.**
  * It is the overlap SPLIT-35 asks the `Group basis:` line to state: rows of one unkeyed group on both sides.
  * It is not a defect of the target. Holding out boxes, or blocks of 10 to 50 consecutive boxes, moves log loss by
    +0.001 to +0.003, about one SE (split auditor, finding 2).
  * 0.006 is below the gap between the linear model and LightGBM in the task probe.
  * No exploit used it. The task gamer's "recording style" site proxies stayed within noise (task gamer).
* **Remedy.** Add the four-class numbers to `group_basis` and one clause to `fit_reason`. That is the second rung of
  the ladder (a documented note), and it changes no decision.

**3. Issue 3 (`ForcedIIDFromTemporal`) stands, and the shipped target makes the case stronger (SPLIT-32 Should, the `L-PLACE.random` leaf)**

* **The tag does not depend on the reading.** The leaf rule decided on 12-09 names `ForcedIIDFromTemporal` wherever
  samples arise over time. The claim auditor agrees: "the tag does not depend on it."
* **On the four classes, the forward model is worse in every quarter from the 50% point:** +0.002 to +0.022 log loss,
  2 to 4 SE early on. The size-matched half-years give -0.001, +0.013 and +0.024 (devil's advocate, problem 1).
* **The split auditor finds "not flat" with whole half-years:** +0.0038, +0.0004, +0.0054. Its "flat" reading comes
  only from the probe's 98-row January 2010 window, which should not be offered for `StationaryRelation`
  (split auditor, finding 1).
* **The claim auditor's near-zero gaps were on the binary target with AUC** (claim auditor, finding 1). AUC misses
  the calibration drift that log loss sees.
* **The base rates move.** The death rate falls from 19.0% to 14.7%, and the head-death share falls too.
* **Concession (text).** `time_basis` still quotes binary AUC gaps. Replace them with the four-class log-loss gaps and
  name the design. The 12-01 target change should have triggered this re-run. That is a missed step, not a wrong
  decision.

**4. Issue 2 (`L-PLACE.random` as written) stands (SPLIT-35 Should, SPLIT-36)**

* **No keyed alternative helps.** Random rows give log loss 0.4479. Grouping by box gives 0.4493, blocks of 10 boxes
  0.4505, blocks of 50 boxes 0.4507 (split auditor, finding 2). All are about one SE apart.
* **No group can be recovered.** The release withholds hospital and country. The box is a fragment, and consecutive
  boxes share a site only partly (split auditor, finding 3).
* **The tree walk reaches this leaf independently** (split auditor, finding 4). Precedents: pips2 (27 unkeyed
  sites, same leaf), deafness_gene_carrier_hearing_loss, pheochromocytoma. The precedent checker found the choice
  consistent.
* **The tree edge.** The leaf title "one place" against 274 hospitals is wording. The curator declined the new branch
  on purpose, and SPLIT-35's text covers "rows of one unkeyed group on both sides".

**5. Log loss is the right metric, and TP-11 holds (MET-8 Should, MET-5, TP-11 Must)**

* **Log loss follows from the rules.** No source fixes a threshold or cost. Perel and Ageron both report
  discrimination and calibration side by side with no single criterion (MET-5). MET-8 then gives the probabilities,
  and the multiclass fallback is log loss.
* **It scores what the use case acts on.** The drift shows in log loss and not in AUC (point 3). The domain
  practitioner, as the actor, answers "yes" (domain practitioner, question 5).
* **Precedents.** gusto, nhamcs, IST and pips2 all ship log loss.
* **TP-11.** All-cause 0.838 to 0.841 equals Perel's internal C (0.84, 0.835 after optimism correction), and
  without income level or treatment. Bleeding 0.806 is *below* Ageron's 0.85 to 0.88. Their pooled registry has 1%
  bleeding deaths, which adds easy negatives. TP-11 asks us to explain a score above the field, and this one is not
  above it.

**6. Rows, columns and labels: no leak and not gameable. The precedent gaps are notes (LEAK-22, LEAK-19 Should, USE-8 Must)**

* **No leak.** Every feature is an entry-form item. `outcomeid` encodes the label and is dropped (column auditor).
  The best single feature in the leak probe is 0.742, and no missing indicator is above 0.515.
* **Not gameable.** Row position, label windows and duplicate lookups were all within noise or worse
  (task gamer).
* **Transfers stay Alive.** "Death in hospital within 28 days" is the trial's primary endpoint, and Perel's death
  count (3,076) reproduces. Dropping the 1,388 transfers would select on a post-randomisation event (LEAK-22).
  nhamcs issue 9 already agreed what sets the two cases apart. **Concession:** this record lacks the line. Take the
  precedent checker's option a, a note plus the transfer in `fit_reason`.
* **Duplicates stay.** The 46 copies are distinct patients: each has its own `entryid`, and 38 of the 42 sets span
  different boxes and dates. That is LEAK-19's distinct-entity branch (hiva_agnostic). The lookup gain is 0.0000
  (task gamer). **Concession:** add the note LEAK-19 asks for.
* **The 3 undated deaths stay out (issue 1).** That is 3 rows of 20,124, below any score. Every panel member agrees.

**7. Small fixes conceded, each with the mildest remedy (CLEAN-10/11 Should, P7)**

* **GCS verbal stored as NA (3 rows).** The definition handles the 0-coded rows but misses three rows where the
  verbal part is NA and the total equals eye + motor. Fix the mask to `isna() | eq(0)`: cheap and safe (P7), no score
  effect (column auditor, problem 1).
* **Heart rate under 30 (74 rows).** This is a fair CLEAN-11 question. I defend keeping them (option a) with the
  reason rewritten: a rate of 3 to 28 is extreme but not provably impossible per row. Only the combination with
  normal SBP and GCS makes it implausible, and the effect is 0.4% of rows. If the curator reads them as impossible,
  option b (missing where SBP >= 60) is the mild rule-from-inputs fix. It does not touch the decisions.
* **Text fixes:**
  * Remove "no published model predicts it" from `fit_reason` and the metric reason, and cite Ageron 2019.
  * In the treatment-arm note: the effect falls mostly on bleeding deaths (Lancet 2010: 4.9% against 5.7%, RR 0.85,
    against RR 0.91 all-cause).
  * Perel's predictors include the respiratory rate and adjust for the treatment allocation, which is also withheld.
  * The box-rate gain is "+0.002 to +0.004 depending on the model" (claim auditor, finding 2).

**Bottom line.** Issues 1 to 5 and the unargued choices all stand. The four classes stand on USE-5, now backed by a
published model of the same label. What the panel found is stale binary numbers in the time and group bases, a
3-row mask, and missing notes (transfers, duplicates, Ageron, the treatment arm by cause). All of these are text or
tiny cleaning fixes. Ship after text fixes.

**Rebuttal**

No new computation. Every number comes from the panel reports.

**1. The published bleeding-death model (Ageron 2019): the fact is conceded, reopening issue 5 is disputed.**
* **Conceded:** the four sentences that say "no published model" are wrong and must change. That is a text fix.
* **The paper does not weaken b. It supports b's weakest premise.** An independent group (Ageron et al.) used this
  exact clinician-attributed label as a published target, so the label has outside use.
* **b already holds e's two targets.** The all-cause read-off scores 0.839 against 0.840 binary. The bleeding class
  scores 0.806, against the 0.808 of the separate bleeding task (the record's sibling figure). Option e adds a second
  task and loses the head class. That class is the best separated (0.92), and it drives CT and neurosurgery.
* **TP-11 is not opened.** TP-11 asks for an explanation when a score is clearly *above* the field. Ours is below
  (0.806 against 0.85-0.88). Ageron also adjust for the treatment arm and pool a registry with 1% bleeding deaths.
  Both lower their difficulty.

**2. The site coding in "Other death": the measurement is conceded, reopening is disputed.**
* **The overlap does not show in the shipped score.** Box-grouped folds cost +0.0014 log loss, and blocks of 50
  boxes +0.003, about 1 SE (split auditor).
* **No participant can use it.** The +0.026 needs box rates that the definition drops. The task gamer's site proxies
  ("recording style") stayed within noise.
* **Option d does not fix it.** It still holds a pooled "any other death" class with the same coding habits, and it
  drops head injury. Option d is the critic's own wording; I took the DA's three-class merge as d.
* **Remedy.** SPLIT-35's note in `group_basis` and `fit_reason`, the mildest rung of the ladder.

**3. The time-basis text: conceded.** Rewrite it as design-dependent on the four classes. Across the log-loss designs
the forward model is never better beyond noise: at most -0.001, against an SE of 0.004 to 0.005. The tag stays, as
both sides agree.

**4. A site-free control for the time drift: disputed.**
* **No design can take site out of the comparison.** The release has no site key, and hospitals enrol across years.
  The mediator's box-grouped variant is fine as a check, but it cannot decide the question.
* **A confirmed drift would not change the leaf.** The 12-09 rule chose place over time on purpose, because the use
  case's question is a new hospital. danish_ed_triage sits at another leaf (L-FORCED.periods) and is not a precedent
  here.

**5. The transfers: the note is conceded, a new issue is disputed.** The departure from nhamcs was already decided:
nhamcs issue 9, Resolved 12-01, Lennart. What is missing is only the line in this record, so it is a text fix plus a
clause in `fit_reason`.

**6. The treatment effect by cause: conceded.**

**7. The cleaning items.**
* **GCS mask:** conceded.
* **Duplicates note:** conceded.
* **Heart rates under 30:** I agree this is a CLEAN-11 question for the curator. My position stays (a), keep, with
  the reason restated.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

Position: **ship after changes.** No decision falls on a refuted count. Issue 5 is **weakened enough to reopen**. Two
of its stated premises no longer hold. Issue 3's reading **does not reproduce across designs**. Issue 2 **stands**.
Five overlooked items need a curator line or a small fix.

**Opening brief (seven points)**

**1. Issue 5 (four classes) rests on a premise that is false: a published model of bleeding death on CRASH-2 exists (TP-11, USE-5, MET-5)**

* **The paper.** Ageron et al., BMJ Open 2019;9:e026823 (PMC6549712).
  * Outcome: in-hospital death due to bleeding within 28 days, with the cause given by the responsible clinician.
    This is our "Bleeding death" class.
  * Data: CRASH-2 patients treated within 3 h of injury. The DP reproduces the subset on our rows: 13,482 patients,
    **815** bleeding deaths, the paper's count (domain practitioner).
  * The paper says: "Ours is the only model that predicts death due to bleeding."
* **Where the record says otherwise.**
  * Issue 5's con for b: "no published model of the causes".
  * Issue 5's Background: "no source publishes a model of the causes".
  * `fit_reason`: "no published model predicts it".
  * The metric reason: "No source scores the cause of death".
  * Each statement is false for the bleeding class.
* **Why the weighing changes.**
  * Option e (binary all-cause plus a bleeding sibling) would score two targets that each have a published model and
    C statistic: Perel 2012 for all-cause and Ageron 2019 for bleeding.
  * Option b scores a four-class target that no source defines. Its "Other death" class has no published model at all.
  * The record's con for e ("two tasks on one cohort") is PROV-7's routine case. PROV-7 requires only a sentence
    saying why the two tasks are distinct.
* **TP-11 is now open for the bleeding class.**
  * Ours: bleeding against the rest, ROC AUC 0.806 (LightGBM, all rows) and 0.818 (3 h or less).
  * Ageron's: 0.88 at development and 0.85 pooled.
  * The DP's explanation is plausible: the registry adds easy negatives. But Ageron do not report a C statistic for
    CRASH-2 alone, so the gap is unexplained, not explained.
* **Reflection.** Evidence missing: the literature search for the cause target was not done when the target changed
  on 12-01.

**2. Issue 5: "Other death" is partly the hospital's coding habit, and the random split rewards it (LEAK-19-style site overlap, SPLIT-35, USE-5)**

* **The measurement.** The DA adds the training rows' per-cause death rates of the patient's box to the features
  (devil's advocate, four-class time check, section 3).

  | Class | ROC AUC change, one class against the rest (SE) |
  |---|---|
  | all-cause | +0.0048 (0.0005) |
  | head injury | +0.0011 (0.0005) |
  | bleeding | +0.0064 (0.0013) |
  | **Other death** | **+0.0259 (0.0025)** |

  * Log loss improves by -0.0064 (SE 0.0006).
  * The Other-death gain is 10 SE and five times the all-cause gain. It is a lower bound, because a box is a fragment
    of a hospital.
* **What it means.** Whether a death goes to "other" or "multi organ failure" depends on the site. The class is
  partly the attribution habit of hospitals that the test patients share with the training rows.
* **The rest of the class.** The column auditor reads the free text. About 14 of the 266 "other" deaths name a single
  head-injury or bleeding cause. About 25 name both causes, and 14 say "Missing data".
* **Why this reopens the decision.** Issue 5's con "the cause is one clinician's attribution" was listed and never
  tested. The test now shows the attribution varies by site, and a random split cannot hold that out.
* **Options.**
  * Keep b and state the overlap. This is the DA's recommendation.
  * Option d (alive / bleeding / any other death, 0.401 log loss, all rows kept) moves "other" into a pooled class.
  * Option e, with point 1 behind it.
* **My position.** A second curator could reasonably take d or e. The issue should be reopened, not only annotated.

**3. Issue 3's "leans not flat" reading is not a fact: three designs give three answers (SPLIT-32, checks_and_probes stationary test)**

| Design | Target | Gaps on the newest periods | Reading |
|---|---|---|---|
| Record, first round | binary, ROC AUC | +0.001 / -0.009 / -0.016 (SE about 0.004) | leans not flat |
| Claim auditor, size-matched, 5 seeds | binary, ROC AUC | +0.0003 / -0.0013 / -0.0010 | **does not reproduce** (about 0) |
| Split auditor, the probe's own window rule | four classes, log loss | +0.0042 / +0.0013 / +0.0004 | **flat** (the newest window is January 2010 alone, 98 rows) |
| Split auditor, whole half-years | four classes, log loss | +0.0038 / +0.0004 / +0.0054 | not flat |
| DA, the first round's design | four classes, log loss | -0.001 / +0.013 / +0.024 | not flat, larger |
| DA, quarterly windows against a random control | four classes, log loss | +0.022 at 50% falling to +0.002 at 90% | not flat, but mixed with site |

* **What the spread shows.** The sign and size depend on the window and on the control.
  * The DA's own control shares the test quarter's hospitals, so its gaps mix time with site.
  * The claim auditor's absolute AUCs (0.82-0.85) differ from the record's (0.797-0.824), so the record's design is
    not even pinned down.
* **What stands.** The tag `ForcedIIDFromTemporal` does not depend on this; the leaf rule names it. I do not
  contest the tag.
* **What falls.** The `time_basis` sentence "the relation leans not flat ... so it is not taken as stationary" quotes
  a reading that is design-dependent, on a target that no longer ships.
  * Under the probe's own rule, the shipped reading is flat. The split auditor rightly says a flat result that hangs
    on a one-month window should not be offered for `StationaryRelation`.
  * The text has to say the reading is inconclusive across designs, not quote one design as the reading.
* **Reflection.** Issue 3 was decided on 12-09 on binary figures from the first round. Issue 5 had changed the target
  on 12-01, and no step re-ran the figures. The 12-01 Resolved line calls them "rewritten (dated)". They were relabelled,
  not re-measured.

**4. Issue 3, as a weighing: if the DA's drift is real, the random split hides a calibration loss as large as the model spread (SPLIT-32, SPLIT-36)**

* **The size.** The DA's quarterly forward gaps reach +0.022 log loss at the 50% point. The whole task-probe spread,
  linear 0.458 against LightGBM 0.462-0.482, is of the same order.
* **The tree.** Option B (dated rows at a random place leaf take the order step) was the only option that tests a
  shift the data can show. It was rejected to keep "place before time".
  * Place cannot be tested here; the release withholds the site.
  * So under A, the benchmark tests neither the place shift nor the time shift.
* **Precedent.**
  * Outside this leaf, a dated, not-flat reading sends the dataset to whole periods: danish_ed_triage 12-01,
    L-FORCED.periods.
  * Crash2 escapes that only through the 12-09 leaf clause, written on this case. This is the precedent checker's
    finding.
* **I do not claim A falls.** Point 3 shows the evidence for drift is itself unsettled. But the second curator would
  reasonably decide otherwise once the reading is settled. The mediator should run one control that removes site
  from the comparison and then decide between "stands" and "reopen".
* **Proposed test.** Compare the forward model with contemporaneous training drawn only from the same boxes' earlier
  patients. Alternatively, report the forward and random gaps per quarter with box-grouped folds on both sides.

**5. Overlooked: 1,388 transferred patients are labelled Alive with no word in the record, against the sibling's drop (USE-5, LEAK-25, LEAK-22, consistent judgement)**

* **Counts.** 1,388 patients, 8.1% of Alive and 6.9% of the rows (precedent checker; the column
  auditor agrees). Their death after transfer is not observed.
* **The sibling.** nhamcs_ed_death_after_triage drops its transfers as outcome unknown (CC 2026-11-30, Andrej).
  nhamcs issue 9 (Resolved 2026-12-01, Lennart) agreed what sets crash2 apart: the trial's endpoint is death in
  hospital, so transfers are labelled by the source. That issue assigned the matching line in crash2 to the main
  session, and the line was never written.
* **Second consequence.** The `fit_reason` should name it. The actor acts on death anywhere, and a transferred
  patient's death is invisible.
* **The fix.** A text change: a `curation_comments` bullet, a clause in `fit_reason` and a CC line (option a of the
  precedent checker).
* **Why it is an issue and not a text fix.** It is a departure from a sibling, so it goes to the curator.

**6. Overlooked: the treatment arm's effect falls mainly on one class, and the definition quotes only the all-cause effect (USE-8)**

* **The trial's effect (Lancet 2010).**
  * Bleeding death: 5.7% to 4.9%, RR 0.85.
  * All-cause death: RR 0.91.
* **Who found it.** The DP and the DA independently, and the blind reviewer and the task gamer name it as a cap on the
  bleeding class.
* **What it means.** Half of the patients were treated, and the arm is withheld. Unexplained variation falls mostly on
  the bleeding class, and absolute bleeding risks run high for today's treated population, where every eligible
  patient gets tranexamic acid. That is a calibration shift for the stated use.
* **The fix.** One clause in the "Treatment arm" bullet and in `fit_reason`. It also bears on point 1: Ageron's model
  adjusts for the arm; ours cannot.

**7. Overlooked cleaning: two inconsistencies in the definition's own rules (CLEAN-10, CLEAN-11), plus an unnoted LEAK-19 keep**

* **GCS verbal stored as NA (column auditor).** The mask `gcsverbal.eq(0)` misses 3 rows whose verbal
  part is NA and whose total equals eye + motor. The same pattern with a 0 sets the total missing in 3 other rows.
  * Fix: use `isna() | eq(0)`. This changes 3 rows and is a change without a decision.
* **Heart rates under 30/min (column auditor).** 74 rows. 57 have SBP >= 80, 33 have GCS 15 and 60 of
  the 74 survive. The record's own note calls them entry slips but keeps them "as recorded". CLEAN-11 keeps values
  "as recorded" only when they are unusual, not impossible.
  * Options: (a) keep with a stated reason; (b) set missing where SBP >= 60, about 60 rows, a rule that does not read
    the label; (c) set all 74 missing.
  * This needs the curator, as a question about reading CLEAN-11. The score effect is nil.
* **Duplicates (precedent checker, LEAK-19).** 42 sets, 46 extra copies, kept as distinct patients: each has its own
  `entryid`, and 38 sets span boxes and dates. LEAK-19 asks for the reason in the notes, and the notes are silent.
  gusto_i_mi_mortality notes its copies.
  * Fix: a note. 4 sets share a box and a date and could be double entries. They are 4 rows, so this is a note, not
    an issue.

**Text fixes (no decision)**

* `group_basis` quotes only binary figures. Add the four-class rows:
  * Box-grouped against random: +0.003 log loss, about 1 SE (split auditor).
  * The box's per-cause rates: -0.006 log loss, Other death +0.026 (DA).
* The claim auditor measures the binary box-rate gain at +0.0022 (SE 0.0008), against the record's +0.004. Give it
  as a range.
* The Perel predictor sentence omits the respiratory rate and the treatment adjustment (claim auditor). Add both.

**Decisions on trial, my reading**

| Decision | My reading | Deciding fact |
|---|---|---|
| Issue 5 b (four classes) | **reopen** | a published bleeding-death model exists, so the target's premises fail (point 1); Other death is site-coded, +0.026 (point 2) |
| Issue 3 A (`ForcedIIDFromTemporal` via the leaf rule) | tag stands; **text falls**; reopen as a weighing only if a site-free control confirms the drift | points 3 and 4 |
| Issue 2 C (`L-PLACE.random` as written) | **stands** | box and box-block grouping cost +0.003 log loss, about 1 SE, so there is nothing to test (split auditor) |
| Issue 1 A (3 undated deaths out) | stands | 3 rows; the drop reads the label (LEAK-25), but the effect is below any score |
| Metric, log loss | stands, with its reason rewritten (point 1) | Ageron, like Perel, reports C, calibration slope and E/O side by side (MET-5), so the fallback holds |

**Rebuttal**

**Conceded:**

* Issue 2 stands.
* Issue 1 stands.
* The metric stands.
* Transfers, the duplicates note, the GCS mask and the treatment-arm clause are all fixes of the mildest kind, as
  the advocate's points 6 and 7 say.
* Heart rates under 30: either option a with its reason rewritten, or option b, is acceptable.
* Issue 3: the tag stands. The claim auditor's near-zero gaps were measured with AUC on the binary target, so they do
  not contradict a calibration drift in log loss. I withdraw "does not reproduce" as a point against the drift. What
  is left is a text issue: the reading changes with the window, and the text must name the design behind it.

**Disputed: issue 5, which should stay a reopen, not a text fix.**

* **Ageron is a reason to reopen, not support for b.**
  * The advocate is right that Ageron's model supports the bleeding label.
  * It supports nothing in "Other death", the class the advocate's own point 2 concedes is site-coded: +0.026 AUC
    (SE 0.0025), against +0.001 for head injury.
  * Option e scores exactly the two targets that published models define, Perel's all-cause and Ageron's bleeding.
    Option b adds a third, unpublished class with the largest site effect.
* **Option d is misdescribed.** It does not "merge other into bleeding". It merges head injury and other death into
  "any other death", which keeps bleeding apart (0.401 log loss, all rows kept).
* **The head-injury class.** The head-injury class is the strongest one, at ROC AUC 0.920. The weak point is Other
  death: 0.72, and site-coded.
* **Why this is a weighing a second curator could take otherwise.** The 12-01 decision was taken on the premise "no
  published model of the causes", which is false. The attribution con was listed and never tested.
* **The reopen should name the measured costs of b.** Other death is site-coded (+0.026) and its ranking is weak
  (0.72).
* **The advocate's "nothing is lost" holds for all-cause only.** On all-cause death, b loses nothing: 0.839 against
  0.840.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

Caveat on the model numbers: the participant data is in a shuffled row order relative to the
definition's `_clean` output (a row-by-row comparison: every column differs row by row, same dtypes up to categoricals), so
the model runs applied the kit's fold indices to the built order: an equally sized random 3 x 3 partition, not the shipped
folds. Random patients either way, so the numbers stand as a re-test; not a finding about the kit.

**Verdict**

No claim that decides shipping is refuted. Counts, target construction, cleaning and the four-class model numbers all
reproduce to the digit or within noise. Two numbers come out smaller than written, and one claim is incomplete:

1. **Time basis (claim 28/40/49), weakened.** In my design, the forward model is trained on all patients before the
   half-year, and the contemporaneous model on the same number of patients drawn from before plus half of the
   half-year, both tested on the other half, 5 seeds, LightGBM, binary. The gaps are +0.0003 (SE 0.0011), -0.0013
   (0.0019) and -0.0010 (0.0004). The record gives +0.001, -0.009 and -0.016 (SE ~0.004). The record's absolute AUCs
   (0.797 to 0.824) are lower than mine (0.82 to 0.85), so its design differs. The "leans not flat" reading depends on
   the design. The tag `ForcedIIDFromTemporal` does not depend on it (the leaf rule names it either way). Only the
   sentence "the relation leans not flat ... not taken as stationary" rests on it. The falling death rate (19.0% in
   2005, 14.7% in 2009) holds. Mildest remedy: write the gaps as design-dependent and small (|gap| <= 0.016, about 0
   under a size-matched design), or name the design behind the numbers.
2. **Box optimism (claim 27/44/50), holds smaller.** Adding the training rows' box death rate gives +0.0022 ROC AUC
   (SE 0.0008, 9 folds), against +0.004 (SE 0.001) in the record. Grouping by box gives +0.0006 (record +0.001). The
   direction is the same and it is still "a lower bound", so the wording holds. The number is about half the
   recorded one under my LightGBM settings.
3. **Perel's predictors (claim 34), incomplete.** Perel's Results keep the respiratory rate and adjust for the treatment
   allocation. The abstract list quoted in the screening omits both. This has no effect on the task (respiratory rate is
   a feature, and the allocation is withheld), but "Perel's model uses the withheld income level" should also mention
   the treatment allocation, which the release withholds too. Our all-cause AUC (0.840) equals Perel's internal C (0.84,
   0.835 after optimism correction), even without income region or treatment, so TP-11 is consistent.

**Table**

| # | claim (source) | test | result | evidence |
|---|---|---|---|---|
| 9 | 20,207 x 44, names = dictionary minus type letter (curation_comments) | read crash2.dta; hbiostat R dictionary | holds | recount; hbiostat dictionary page 20207 obs, 44 vars |
| 10 | 46 fields on Data Compass, one unexplained | Data Compass record | holds; likely explanation: DC counts "the unique 6-digit identifier ... in the form of a 4 digit box and 2 digit pack number", i.e. a combined id beside boxid/packnum (not confirmable without the CSV) | Data Compass record export |
| 11/31 | CC BY 3.0, issued 2015 | DC page; DataCite | holds: DC "Available under Creative Commons: Attribution 3.0"; DataCite publicationYear 2015 (DC's own Date field says 2010 "completed", deposited 2015-07-31; DataCite rightsList empty) | web |
| 13 | treatment withheld; 14.5% vs 16.0% | DC "Excluded are ... treatment code" | holds (1,463+1,613 = 3,076 matches the Lancet's counts) | DC csv |
| 14 | 3,076 of 20,124 deaths <= 28 d; causes 1,224/1,063/442/266/39/29/13 | recount | holds exactly | recount |
| 15 | 10 deaths 30-397 d are Alive | recount | holds (10; min 30, max 397; no death on day 29) | recount |
| 16 | every death <= 28 d has a cause; "other" mixed; 14 "Missing data" | recount | holds (0 without cause; 14 "Missing data"; "other" texts include "Head injury", "bleeding & head injury", sepsis, ARDS) | recount; hbiostat dictionary page |
| 18 | 80 without outcome form; 3 MOF without date or discharge | recount | holds (3, all MOF, no status, no discharge) | recount |
| implied | "death in hospital" | death after discharge? | none (no row has both dates) | recount |
| 19 | entryid Spearman 0.98 with date | recount | holds (0.978) | recount |
| 20 | GCS 0: 1,642 any, 1,639 all, 3 verbal-only with total = E+M; total missing 26 | recount | holds (raw 23 + 3 = 26 after cleaning; parts missing 2,360/2,360/2,366) | recount |
| 20 (implied) | totals of the 1,639 all-zero rows are usable as recorded | death rate by total band, all-zero vs recorded parts | mostly holds: total 15 has 5.8% vs 6.0% deaths, total 3-8 has 45.7% vs 45.8%; totals 13-14 have 16.0% vs 9.1% (n=256), slightly noisier. The zero rows occur in every year (2-9%) and every route, so no form version explains them | model runs |
| 21 | 0/999 codes absent | recount | holds | recount |
| 22/23 | 6 swaps; 80 -> 74 HR<30, median SBP 90, 18% deaths; 30 HR=RR | recount | holds (18.9%) | recount |
| 24 | 5 under 16 (1, 14, ...); 21 > 8 h | recount | holds (1, 14, 15, 15, 15; max 96 h) | recount |
| 27 | 2,719 boxes, median 8, corr 0.16 | recount | holds (max 8; corr 0.157) | recount |
| 27/50 | box grouping +0.001; box rate +0.004 (SE 0.001) | LightGBM binary 3 x 3 | +0.0006; +0.0022 (SE 0.0008): smaller, same sign | model runs |
| 28/49 | forward vs contemporaneous +0.001/-0.009/-0.016 | size-matched design, 5 seeds | +0.0003/-0.0013/-0.0010: not reproduced (finding 1) | model runs |
| 28 | death 19.0% (2005) -> 14.7% (2009) | recount | holds | recount |
| 30 | metric fallback log loss; Perel no single criterion | Perel full text; MET-5, MET-8, MET-11 | holds: discrimination and calibration side by side; "predicts overall death rather than death due to bleeding"; log loss is the multiclass fallback | PMC3419468 |
| 34 | Perel's predictors | Perel Results | incomplete (finding 3) | PMC3419468 |
| 41/45 | Perel 3,076 deaths of 20,127 | Perel | holds. 20,127 = 20,207 - 80, so Perel's denominator contains the 3 undated MOF deaths but does not count them as deaths (otherwise 3,079), unless a boundary rule differs: 4 deaths fall on day 28, so "within 4 weeks of injury" is not distinguishable here. Still untested | recount |
| 37/38/53 | 4-class LL 0.451 vs 0.593; all-cause 0.839; head 0.920, bleeding 0.808, other 0.722; binary 0.840 | LightGBM 300 trees, 3 x 3 | holds: 0.450 / 0.593; 0.8395; 0.921 / 0.810 / 0.719; binary 0.841 | model runs |
| 38 | linear 0.458 | logistic + NA indicators | holds (0.456) | model runs |
| 37/53 | drop-other 3-class LL 0.309, all-cause 0.863 | same | holds (0.307, 0.865) | model runs |
| 43/46 | GCS total alone 0.772; Perel core 0.813 | single-feature ranking; logistic age+GCS+SBP | holds (0.774; 0.815) | model runs |
| 38 | smallest class in a test fold 263 | count | holds (263 on my partition; probe says the same) | model runs |
| 38 | 46 exact duplicate rows, 1 conflicting | recount | holds | recount |
| 6/29 | random split; hospital withheld | DC "Excluded are site name, site identifier, country" | holds | DC csv |

Untested: the hbiostat copy against the trials unit's CSV (behind a browser check); the dictionary PDF's GCS ranges
(no PDF reader in the venv; GCS ranges start at 1 by definition, so a 0 is not a valid score: the recode holds on
domain grounds); how the trial counted the 3 undated deaths.

**Ranked (refuted or weakened)**

1. Time-basis gaps (validity of the stated stationary-relation reading; tag unaffected). Remedy: soften the
   wording or state the design.
2. Box-rate gain about half the recorded figure (wording "lower bound" stays). Remedy: give it as about +0.002 to
   +0.004, depending on the model.
3. Perel predictor list omits respiratory rate and the treatment adjustment. Remedy: one clause in the notes.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Files**

hbiostat offers `crash2.dta` (read), `crash2.rda` (same data for R; reason given) and the trials unit's dictionary
(read for codes). The trials unit's CSV (freeBIRD) is behind a browser check; reason given. No file left out without
a reason.

**Column table**

| column | meaning | known at prediction? | dtype and cleaning | verdict |
|---|---|---|---|---|
| sex | entry form, male/female | yes | category; 1 missing | fine |
| age | entry form, years | yes | numeric 1-99; 5 under 16 incl. one aged 1 (adult trial), noted, kept | fine |
| hours_since_injury | entry form, hours | yes | numeric 0.1-96, 16% non-integer; 22 above the 8 h protocol limit, noted; no 0/999 codes | fine |
| injury_type | blunt / penetrating / both | yes | category, 3 levels, no missing | fine |
| systolic_bp | mmHg | yes | numeric 4-250, 1.6% missing; missing 8.2% in bleeding deaths vs 1.1% alive: a BP not obtainable at entry, a baseline state, not caused by the outcome; 20 rows < 30 mmHg (moribund, half die) unusual, kept | fine |
| respiratory_rate | /min | yes | numeric 1-90; 72 rows < 5/min (median GCS 4, SBP 60, 56% die: agonal, plausible); 12 > 60 after the swap, 3 of them equal to the heart rate | fine (see 4) |
| capillary_refill_time | central refill, s | yes | numeric 1-30, 3.0% missing; 26 rows >= 15 s unusual, kept | fine |
| heart_rate | /min | yes | numeric 3-220; 6 hr/rr swaps undone; 74 under 30/min kept (finding 2) | question |
| gcs_eye, gcs_motor | GCS parts | yes | numeric; 0 -> missing (1,639 rows) plus 732 raw NA; 11.7% missing; all present parts within 1-4 / 1-6 | fine |
| gcs_verbal | GCS part | yes | numeric 1-5; 0 -> missing; 3 raw-NA rows mishandled (finding 1) | cleaning problem (tiny) |
| gcs_total | GCS 3-15 | yes | numeric, 26 missing; equals the sum of the parts in all 17,758 rows with three parts; recorded in 2,340 rows without parts (15 in 1,443) | fine (see 1) |
| outcome_28_days (target) | death <= 28 d after randomisation by the form's main cause | label | 4 classes, unordered (nominal causes + Alive: right per CLEAN-25) | fine (see 3, 5) |

Dropped columns: all 32 reasons check out. Two I confirmed on the data: `outcomeid` encodes the label (rank of
outcome-form number minus rank of entry number: Alive +28, head-injury deaths -344, bleeding deaths -200, other deaths
+190: forms of early deaths are entered sooner), so the drop is required, not only tidy; `entryid` Spearman 0.978 with
the date. `source` shifts strongly by year (electronic CRF 0 in 2005, 2,130 in 2009) and is a trial procedure: drop
right. GCS parts as numbers: the source's dictionary gives no words per level, so CLEAN-14's test keeps them numbers;
fine.

Missingness by randomisation year (random split, so orientation only): GCS parts missing 3.8% (2005) to 14.9% (2007),
capillary refill 6-9% in 2005-06 then 0-2.4%; nothing starts or stops being recorded. No leak in any feature: every
feature is an entry-form item before randomisation; leak probe all-features 0.803 AUC, best single GCS total 0.742,
missing indicators <= 0.515, exact copies 0.27% of test rows with no lookup gain.

**Problems, ranked**

1. **Cleaning inconsistency, 3 rows (CLEAN-10/11, Should).** The definition sets a GCS total missing when the verbal
   part is 0 and the total equals eye + motor (3 rows). Three more rows have the same pattern with the verbal part
   stored as NA instead of 0 (totals 7, 4, 9 = eye + motor) and keep their total, because `eq(0)` is False on NA
   (column audit). Mildest remedy: build the mask from `gcsverbal.isna() | gcsverbal.eq(0)` (6 totals missing, 29 in
   all); or keep and say why. No score effect expected (0.015% of rows).
2. **Heart rates under 30/min kept although the notes call them entry slips (CLEAN-11, question for the curator).**
   74 rows (values 3-28); 57 have SBP >= 80 and 33 GCS 15, 60 of 74 alive: a heart rate of 3-20 with a
   normal blood pressure in a conscious patient who survives is not physiology. The record's own note reads them as
   slips but keeps them "as recorded", which CLEAN-11 reserves for values that are only unusual. Options: (a) keep,
   with the reason a slip is not provably impossible (current); (b) set heart rates under 30 missing where SBP >= 60
   (a rule from the inputs, not the outcome; about 60 rows); (c) set all 74 missing. Recommendation (b) or (a) with a
   stated reason; effect on scores is negligible either way (0.4% of rows), so this is about the CLEAN-11 reading.
3. **About 14 "Other death" rows name a single head-injury or bleeding cause in the free text (target; note).** Of the
   266 deaths coded "other", my reading of `scauseother` finds about 6 head-only ("ATENTADO BALA CRANEO (Head
   injury)", cerebral trauma, subarachnoid haemorrhage, brain death, brain oedema, brainstem failure) and about 8
   bleeding-only (SANGRADO (bleeding), internal bleeding, hypovolaemic shock x3, intra-thoracic or liver/spleen
   haemorrhage, airway bleeding); about 25 more name both head injury and bleeding and rightly stay mixed. Options:
   (a) keep the clinician's code (the main cause as ticked) and add the count to the note; (b) recode the clear
   single-cause texts. Recommendation (a): the label is the clinician's attribution by definition and 14 rows (1.8% of
   the class) do not change the task.
4. **Three heart/respiratory swaps the rule misses (note).** Respiratory rates of 67, 87, 89 equal to the heart rate,
   and rr 72 with hr 34, sit beside the 30 rows of equal rates the notes already call slips. No
   remedy beyond the existing note.
5. **Alive includes 1,388 patients transferred to another hospital (fine; note).** Their death after transfer is not
   recorded, so they are Alive by the trial's in-hospital definition (death rate 16.4% without them, 15.3% with). This
   is the source's primary outcome and Perel's; the README could say it. No change.

Verdict: no leak; the column set and drops are right; one 3-row cleaning inconsistency (1) and one CLEAN-11 question
(2) for the curator; 3-5 are notes.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict**

**Right with notes.** The random 3 x 3 split over patients is the leaf the tree gives under the curator's earlier
reading of the place step; the alternatives I could build (grouped by box, by blocks of consecutive boxes) score within
noise of it. The notes: the `Time basis:` and `Group basis:` lines quote numbers measured on the binary target, and the
stationary-relation reading on the four classes that ship depends on which windows are tested.

**Findings, ranked**

1. **The time basis's stationary-relation reading is on the old binary target; on the four classes it flips with the
   window choice.** (SPLIT-32; the tree's `L-PLACE.random` asks the time basis for the reading where rows are dated.)
   Half-years of the randomisation date, LightGBM (the probe's regularised model), log loss, 5 seeds:

   | windows | period | test rows | forward | contemp. | constant | gap ± SD | floor | reading |
   |---|---|---|---|---|---|---|---|---|
   | probe rule (newest three with >= 40 rows) | 2010H1 (January only, 98 rows) | 49 | 0.3994 | 0.3952 | 0.4424 | +0.0042 ± 0.0045 | 0.0005 | inconclusive |
   | | 2009H2 | 1,406 | 0.4503 | 0.4490 | 0.5750 | +0.0013 ± 0.0031 | 0.0013 | flat |
   | | 2009H1 | 1,584 | 0.4654 | 0.4651 | 0.5853 | +0.0004 ± 0.0017 | 0.0012 | flat |
   | | **verdict** | | | | | | | **flat** |
   | whole half-years (January 2010 folded into 2009H2) | 2009H2 | 1,455 | 0.4544 | 0.4506 | 0.5817 | +0.0038 ± 0.0005 | 0.0013 | not flat |
   | | 2009H1 | 1,584 | 0.4654 | 0.4651 | 0.5853 | +0.0004 ± 0.0017 | 0.0012 | flat |
   | | 2008H2 | 1,743 | 0.4354 | 0.4300 | 0.5506 | +0.0054 ± 0.0019 | 0.0012 | not flat |
   | | **verdict** | | | | | | | **not flat** |

   The probe's own window rule picks a January-only half-year of 98 rows (the trial's last month of enrolment) as the
   newest window; with whole half-years the reading is not flat, as the shipped text says for the binary target
   (+0.001, -0.009, -0.016 ROC AUC). No class share moves by a factor of 2 at p < 0.01 (largest: bleeding death 2.0%
   in January 2010 against 6.8% in 2007H1, p 0.088). No foundation model was run (no GPU), so the reading is partial
   by the rule. Consequence for the split: none, the shipped tag stays `ForcedIIDFromTemporal` (only a person sets
   `StationaryRelation`, and a flat reading that hangs on a one-month window should not be offered for it).
   Options: (a) rewrite the `Time basis:` reading on the four classes, whole half-years (not flat, gaps +0.0038,
   +0.0004, +0.0054 log loss), naming the one-month window's flat result beside it; (b) keep the binary numbers with a
   "measured on the binary target" note (as now); (c) leave the reading out. Recommendation: (a), a text change only.

2. **The group basis's numbers are also on the binary target; the four-class figures agree with them.**
   (SPLIT-35.) LightGBM (300 trees, lr 0.03, 15 leaves), 3 folds x 3 repeats:

   | split | log loss (SD over 9 folds) | all-cause ROC AUC from 1 - P(Alive) |
   |---|---|---|
   | random rows, stratified (shipped) | 0.4479 (0.0075) | 0.8410 |
   | grouped by box | 0.4493 (0.0057) | 0.8390 |
   | grouped by blocks of 10 consecutive boxes | 0.4505 (0.0104) | 0.8397 |
   | grouped by blocks of 50 consecutive boxes | 0.4507 (0.0061) | 0.8392 |

   Holding out box blocks costs about +0.003 log loss, about one standard error of the 9-fold mean: noise-level.
   Remedy: refresh the group basis's sentence with the log-loss row (text only).

3. **Consecutive box numbers carry the hospital beyond one box, but not as a key.** (PLACE.several; question no
   answer fits, already settled by the curator as `L-PLACE.random`.) Box number against randomisation date: Spearman
   0.33. Adjacent boxes share their penetrating-injury share (correlation 0.41; lag 2: 0.33, lag 5: 0.24, lag 10: 0.14,
   lag 20: 0.01, random pairs 0.01), their entry-form route (63% against 51% for random pairs) and their enrolment
   period (median 43 days apart against 401). So shipments of a few to ten consecutive boxes went to one hospital, a
   partial site key; its blocks are not hospitals (one hospital's later shipments get other numbers), and finding 2
   shows holding them out changes nothing measurable. No remedy proposed: the place step's "several places, no key"
   answer was settled; this only adds evidence that the overlap left in the random split costs little.

4. **Tree walk.** Record type `Dated Event Log` (tags `Samples: Over Time`, `Time: Dated`, `Target: Fixed Delay`).
   `[LOG.meets]`: the use case meets new hospitals and later patients; both take the place step, with the later time
   in the time basis. `[PLACE.several]`: 274 hospitals but no key in the release (the box is a fragment, finding 3):
   answered "no" as the curator settled. `[PLACE.units]`: one row per patient (hidden-groups probe: no hit; near copies
   0.3% of rows, pairs only; 46 exact duplicate rows, 0.2%, plausible for coarse vital signs) → **`L-PLACE.random`**,
   time basis `ForcedIIDFromTemporal` (the samples arise over time, dated). Matches `split_leaf`, the shipped split and
   both tags.

5. **Checked, nothing found.**
   - Time probe: raw-order drift p 1.4e-6, size 0.031 (next-row match 0.738 against 0.726), traced to entry and
     outcome ids, which are dropped; no periodic blocks, no entity runs (`panel/probes/time`).
   - Label delay: the label closes at day 28, discharge or transfer; every row has its label, nothing in flight at a
     cut (random split; the trial's last patients, January 2010, all have outcome forms).
   - Newest period: January 2010 holds 98 rows against about 470 a month in 2009H2, the end of enrolment, not a
     scrape cut; its alive share 92.9% against 85.0% (2009H2) rests on 98 rows (bleeding-death change p 0.088).
   - Folds: 20,124 rows, 3 x 3 stratified; smallest class in a test fold 263 (record), above SPLIT-33's needs.
   - Entity leakage (LEAK-42/43): no patient repeats; the only shared unit is the hospital (findings 2, 3).

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

I play the emergency physician or trauma team leader at the first assessment of a bleeding adult trauma patient.

**Verdict**

Fit: **approximate**, as declared (USE-8). The inputs are exactly what is at the bedside. The label is the trial's primary outcome, split by cause, and the cause split is one I act on. The gaps are site (seen hospitals) and a single clinician's cause attribution.
Metric scores the decision: **yes** (log loss; MET-8).
Ship. Two wording corrections below, plus one note that is worth adding.

**Findings, ranked**

**1. "No published model predicts it" is wrong: a published CRASH-2 model predicts death due to bleeding**
Ageron FX, Gayet-Ageron A, Steyerberg E, Bouzat P, Roberts I, *Prognostic model for traumatic death due to bleeding: cross-sectional international study*, BMJ Open 2019;9:e026823 (PMC6549712).
* **Outcome and data.** The paper's outcome is in-hospital death due to bleeding within 28 days, with the cause recorded by the responsible clinician, as here. It uses CRASH-2 patients treated within 3 h of injury (13,485 patients, 815 bleeding deaths), pooled with a French Alps trauma registry (9,945 patients, 102 bleeding deaths).
* **Model and use.** The predictors are age, SBP, GCS, HR, RR and penetrating injury; the simple form uses age, SBP and GCS. The stated use is prehospital triage and the audit of tranexamic acid use, with an online app for paramedics. The paper says: "Ours is the only model that predicts death due to bleeding."
* **Reproduced on our rows.** Patients at 3 h or less number 13,482, with **815** bleeding deaths. This is the paper's CRASH-2 subset, less our 3 dropped rows.
* **Effect on the definition.** This removes the last clause of `fit_reason` ("no published model predicts it"). It also changes the metric reason's "No source scores the cause of death". The metric choice still stands: Ageron judge the model by C statistic, calibration slope and expected/observed ratio side by side, with no single criterion (MET-5), so the fallback stays.
* **Options.** (a) Cite Ageron 2019 in `fit_reason`, the use case (the bleeding-risk branch) and the metric reason, and remove "no published model predicts it". (b) Keep the text as is.
* **Recommendation: (a).** It is a text change only, with no data or split change. The fit stays approximate for the other gaps.

**2. Our bleeding-death discrimination is lower than the field reports (TP-11 check), plausibly explained**
Bleeding death against everyone else, ROC AUC, 5x3 CV:

| rows | model | ROC AUC (SE) |
|---|---|---|
| all 20,124 | logistic, Ageron full predictors | 0.778 (0.005) |
| all | logistic, age+SBP+GCS | 0.767 (0.005) |
| all | LightGBM, 12 features | 0.806 (0.004) |
| <=3 h, 13,482 | logistic, Ageron full | 0.789 (0.003) |
| <=3 h | logistic, age+SBP+GCS | 0.783 (0.003) |
| <=3 h | LightGBM, 12 features | 0.818 (0.004) |

* **The gap.** Ageron report C 0.88 at development and 0.85 pooled across countries.
* **Likely cause.** Their data pool in a registry with 1% bleeding deaths, which adds many easy negatives. CRASH-2 enrolled only patients already judged to be bleeding or at risk.
* **Status.** Their CRASH-2-only C statistic is not reported, so I could not close the gap. It is not a defect, and the ranking is consistent with theirs (full model > simple model). It is worth one line in the notes if TP-11 numbers are quoted.

**3. The cause split carries information I can act on, beyond all-cause risk**
* **Among the 3,076 deaths.** The cause (head / bleeding / other) is told apart well:

  | inputs | 3-class log loss (constant 1.083) | head vs bleeding ROC AUC |
  |---|---|---|
  | GCS total alone | 0.952 | 0.764 |
  | all features, logistic | 0.870 | 0.865 |
  | all features, LightGBM | 0.872 | 0.874 |

  So the four classes are not all-cause risk times fixed shares.
* **Head-injury death mostly lives at low GCS.** It is 28.4% of patients with GCS 3-8, 4.5% at 9-12 and 0.5% at 13-15.
* **Bleeding death is spread across GCS bands.** It is 9.8%, 7.9% and 3.6% across the same bands.
* **Is the head class circular?** No. GCS is an input and the cause is an outcome attributed later, which is the clinical reality.
* **Conclusion.** The curator's reason for the four classes ("can steer treatment decisions") holds clinically: the bleeding branch drives haemorrhage control, transfusion activation and transfer to a trauma centre; the head branch drives CT and neurosurgery.

**4. The withheld treatment arm acts mainly on the bleeding class (a note to add)**
* **Trial effect.** CRASH-2 (Lancet 2010) cut bleeding death from 5.7% to 4.9% (RR 0.85), against all-cause death from 16.0% to 14.5% (RR 0.91). Most of the treatment effect sits in the Bleeding death class.
* **Why it matters today.** Every eligible patient now gets tranexamic acid. Absolute bleeding-death risks learned from the trial, half of it placebo, run higher than in today's treated patients. This is a calibration shift for real use. For the benchmark it is noise.
* **What the definition says now.** The "Treatment arm" note cites only the all-cause effect.
* **Options.** (a) Add one clause to the "Treatment arm" note: the effect falls mostly on bleeding deaths (RR 0.85 against 0.91 all-cause). (b) Leave the note as it is.
* **Recommendation: (a).**

**5. The site gap is real and correctly named**
* Ageron's leave-one-country-out validation found calibration varying by country (Iraq, Georgia, Indonesia) and C as low as 0.72 for India.
* Testing on seen hospitals is therefore optimistic for a new site. The release cannot key the site, so nothing can be done. `fit_reason` and `group_basis` already say this.
* Small mitigating fact: Ageron found country income level not associated with bleeding death. The withheld income term (Perel's predictor) matters for all-cause and head deaths more than for the bleeding class.

**The five questions, briefly**

1. **Inputs.** I have all twelve at the first assessment, and they are entry-form items. I would also often have pupil reactivity, the mechanism, FAST, lactate or base deficit, and the prehospital vitals. None is in the CRASH-2 entry form, and the published models do without them. No input is one I would not have.
2. **Target.** The cause-specific risk is what I act on, and I want probabilities: P(bleeding death) for haemorrhage control and P(head death) for imaging and neurosurgery. The four-class target contains Ageron's binary bleeding target and Perel's all-cause target (1 - P(Alive)), so it is the richer and correct resolution (USE-5).
3. **Rows and test.** One row is one patient at one decision, which matches. The test is random patients from seen hospitals, while use is at new hospitals and today's treated population. This is the approximate fit.
4. **Trust.** I would trust a model whose bleeding risk is calibrated in my setting. I would distrust absolute bleeding risks learned half under placebo (finding 4) and from other countries' case mix (finding 5).
5. **Metric.** Log loss scores the whole probability vector with a strictly proper rule. That suits a risk per cause that each user thresholds differently (MET-8). No source fixes a threshold or cost (MET-6, MET-7), and Perel and Ageron report discrimination and calibration side by side (MET-5).
   * The alternative I would consider is macro one-vs-rest ROC AUC (the C statistics the field reports). It ignores calibration, which finding 5 shows matters, so I keep log loss.
   * Answer: **yes**.

**Sources**

* [Ageron et al., BMJ Open 2019;9:e026823](https://pmc.ncbi.nlm.nih.gov/articles/PMC6549712): death-due-to-bleeding model, CRASH-2 + French Alps registry
* [Perel et al., BMJ 2012;345:e5166](https://eprints.whiterose.ac.uk/id/eprint/94508/7/bmj.e5166.full.pdf): all-cause early death model, C > 0.80
* [Roberts et al., BMJ 2012;345:e5839](https://www.bmj.com/content/345/bmj.e5839.short): TXA effect by baseline risk; no heterogeneity for all-cause (p=0.96) or bleeding death (p=0.98)
* CRASH-2 collaborators, Lancet 2010;376:23-32: bleeding death 4.9% vs 5.7%, all-cause 14.5% vs 16.0%

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include, with three small documentation/target changes.** Real task (at arrival, predict death within 28 days and its cause for bleeding trauma patients); data matches the public CRASH-2 release; no leaks; neither trivial nor noise.

**Checked**
- **Source:** hbiostat crash2.rda (20,207 x 44) vs the built data (20,124). 83 rows gone, 80 without outcome form (outcomeid missing). Deaths 3,076 vs 3,089 (10 source deaths >28 days after randomisation). `Other death` (789) = MI, stroke, PE, multi-organ failure, other merged (source 800). Head injury and bleeding deaths match source and Lancet 2010 (1,224/1,225; 1,063/1,064).
- **Features:** all 12 at randomisation (vitals, GCS, injury type, hours since injury, age, sex); post-entry columns excluded; no leaks.
- **GCS components:** source has 732 rows without components; parquet 2,360 → ~1,630 rows had components blanked, total kept. In the source, components sum to total in only 91.6% of complete rows; the task blanked exactly the disagreeing ones (undocumented).
- **Duplicates:** 46 identical rows, left in (coarse values).
- **Baselines:** 3x3 stratified CV; prior-only log loss 0.593.

| model | logloss | macro AUC (OvR) | bal. acc | death vs alive AUC | AUC bleed | AUC head | AUC other |
|---|---|---|---|---|---|---|---|
| HistGB, all features | 0.453 | 0.820 | 0.358 | 0.838 | 0.805 | 0.919 | 0.717 |
| LogReg, all features | 0.454 | 0.817 | 0.348 | 0.833 | 0.800 | 0.920 | 0.716 |
| LogReg, GCS+SBP+age | 0.468 | 0.798 | 0.329 | 0.819 | 0.759 | 0.916 | 0.698 |
| HistGB, GCS only | 0.489 | 0.741 | 0.338 | 0.774 | 0.651 | 0.909 | 0.630 |

Death AUC 0.838 matches the published CRASH-2 prognostic model (C ~0.84). Boosting gains almost nothing over LR.

**Concerns, most serious first**
1. **Hospital and country withheld** (274 hospitals, 40 countries; LSHTM gives them on request). Random-row split mixes a hospital's patients across train/test (slight inflation); new-hospital use case untested. Change: request site/country and group by site, or state the limitation.
2. **Undocumented label/row choices:** state the 80 dropped (no outcome form) and how deaths after day 28 are handled (believed Alive); list causes in `Other death` (mixed class, AUC 0.72).
3. **Silent GCS blanking:** document it, or keep components + disagreement flag.
4. **Treatment arm missing:** TXA lowers bleeding death (RR ~0.85); allocation random, so noise in the bleeding class.
5. **Metric:** 85% alive → log loss or macro OvR AUC, not accuracy.

**Could not check**
Site/country data (grouped split); data-file licence (docs CC BY 3.0, data "Open Data" via freeBIRD); exact rule for 3 unaccounted deaths.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

Verdict: NOT gameable. No exploit beat the noise floor on any split.

Baseline (log loss, lower is better, mean of 9 splits): LightGBM default 0.4677. Lightly regularised (300 trees, lr 0.03, 15 leaves, min_child 50, L2 5, bagging 0.8) 0.4474. The default overfits by about 0.02 on every split, so the regularised model is the reference.
Noise floor: a random column changes per-split log loss by -0.0020 to +0.0015 (mean 0.0000).

| Attempt | mean | per-split gain range vs reg. baseline | kind |
|---|---|---|---|
| Random column (noise floor) | 0.4474 | -0.0020..+0.0015 | - |
| Row position as feature | 0.4478 | -0.0022..+0.0017 | exploit attempt, none |
| Train-label mix in row window +-25 / +-200 | 0.4511 / 0.4516 | -0.0055..-0.0007 | exploit attempt, hurts |
| Exact-duplicate train label lookup (90 rows share features) | 0.4474 | 0.0000..+0.0001 | exploit attempt, none |
| Recording style (GCS parts missing, rounding of BP/HR/age, missing count) | 0.4470 | -0.0005..+0.0014 | legitimate (site proxy), within noise |

Checks: no id, site, date or treatment column; the death rate is flat over row order (0.137-0.169 per 1,000 rows, lag-1 label correlation 0.005); gcs_total always equals the sum of its parts; missingness carries nothing beyond the native NaN handling.

What the owner should change: nothing for leaks. Note: 20,124 of 20,207 published patients; post-randomisation fields (transfusions, complications, discharge, death date, cause) are correctly left out. The treatment arm is not in the data. Because CRASH-2 was a trial of tranexamic acid against placebo, half of the patients were treated, and treatment lowers the rate of bleeding death. A model can't see this, so it caps how well the bleeding-death class can be predicted. That is a property of the task, not an exploit.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

Decision register (7,309 decisions, 108 flags): the flags that name crash2
(SPLIT-32 and USE-5 opposite outcomes) are broad keep/exclude sets. Neither holds a pair with matching facts. The
closest exclude (thyroid_discordant, 11-12) is a single-lab task with no place dimension.

**Verdict**

The past decisions are consistent with precedent and today's rules. One decision departs from a sibling, and the fact
that sets it apart is agreed but written only in the sibling's record: transfers labelled Alive here, dropped as
outcome unknown in nhamcs_ed_death_after_triage. One note that LEAK-19 asks for is missing (kept duplicates). Neither
changes the split, metric or verdict.

**Per decision**

| Decision | Result | Closest precedents |
|---|---|---|
| Transfers (alive at transfer) labelled Alive | departs, reason written only in the sibling | nhamcs_ed_death_after_triage: transfers dropped as unknown (CC 2026-11-30, Andrej; issue 9 A, Resolved 2026-12-01, Lennart). LEAK-25 lost-to-follow-up drops: cirrhosis_patient_survival_prediction, music_sudden_cardiac_death |
| 46 exact duplicate rows kept | consistent in substance, note missing | LEAK-19 hiva_agnostic branch (distinct entities stay, reason in the notes). gusto_i_mi_mortality dropped 4 true copies, with a note. international_stroke_trial_outcome notes "no duplicate rows" |
| Four classes (alive / head / bleeding / other death), 12-01 | consistent | LEAK-22 framingham_heart_study_fhs (competing deaths are not dropped: the 789 other deaths stay as a class rather than leave). international_stroke_trial_outcome (three-class trial outcome). pips2_clinician_survival_predictions (bands replaced a 30-day binary, 12-01). kepler_dr24_tce_vetting issue 9 (three classes) |
| Metric log loss, multiclass fallback | consistent | MET-8. international_stroke_trial_outcome and pips2 (multiclass fallback log loss). The earlier binary ROC AUC keep (issue 4, 12-01) differed from gusto_i_mi_mortality (11-25) and nhamcs (11-30), which both took log loss from context. That difference is moot now |
| Split random, leaf L-PLACE.random, no tree branch (issue 2 C) | consistent | pips2 (27 unkeyed sites, same leaf, 11-30/12-01), deafness_gene_carrier_hearing_loss, pheochromocytoma_paraganglioma_metastasis. Covered by SPLIT-35 ("rows of one unkeyed group on both sides") |
| Box not used as a group (+0.001, SE 0.002) | consistent | SPLIT-35 group basis states the overlap. pips2's pseudo-sites were also tested and not used |
| Time basis `ForcedIIDFromTemporal` (issue 3 A, 12-09) | consistent with the amended tree; it is the leaf's only dated case | Place precedence: "a use case that meets both another place and a later time takes the place step" (international_stroke_trial_outcome, month dated, held out by hospital; gusto; heart_disease). Outside this leaf, a dated reading that is not flat leads to whole periods or Too Small (danish_ed_triage_30day_mortality 12-01, ai4d tanzania 11-20, L-FORCED.periods). Crash2 escapes that only through the 12-09 leaf clause, written on this case |
| Randomisation date dropped | consistent, reason stated | international_stroke_trial_outcome keeps `randomisation_month`, but under a hospital-grouped split. Here the split is random, so the date stands in for a hospital's enrolment period (+0.001). The `source` route was dropped on the same site-proxy ground |
| Treatment arm not a feature | consistent (no choice) | gusto (`tx` kept) and IST (`trial_aspirin`, `trial_heparin` kept) keep the arm because their releases ship it. CRASH-2 withholds it |
| 3 undated deaths left out (issue 1 A) | consistent enough | The rule that drops them reads the label (a cause is present). LEAK-25 accepts drops only by rules that don't read the label, and LEAK-22 warns against selecting on the future. At 3 of 20,124 rows (the dated deaths fall within 28 days in 3,076 of 3,086 cases) the effect is below any score. Raising it would be noise |

Notes on the time basis:
- The gaps in the time basis (+0.001, -0.009, -0.016) were measured on the binary target, not the shipped four classes.
- pips2 also carries a measurement from an earlier target, so this is no departure. Re-measuring on four classes is the devil's advocate's job.
- The curator saw option B (dated rows at a random place leaf take the order step) and chose A on purpose. That makes it an amendment, not drift. There is no third exception of the kind.

**Data behind findings 1 and 2**

| Quantity | Value |
|---|---|
| Shipped rows | 20,124 |
| Alive by outcome-form status | discharged 13,681; still in hospital 1,969; transferred 1,388; none 10 (the deaths after day 28) |
| Transfers as share of Alive / of all rows | 8.1% / 6.9% |
| Exact-duplicate sets (12 features + target) | 42 sets, 88 rows, 46 extra copies |
| Distinct `entryid` in those rows | yes, all |
| Sets within one box / on one randomisation date | 4 / 4 |
| Target of the duplicate rows | Alive 84, Bleeding death 4 |
| Duplicate rows with at least one missing feature | 23.9% |

**Issue drafts**

**1. Write in this record why transfers are labelled Alive here but dropped in nhamcs_ed_death_after_triage?**

* **Problem:**
  - 1,388 patients transferred alive to another hospital are labelled Alive: 8.1% of the Alive class, 6.9% of the
    rows. CRASH-2 does not follow a death after a transfer.
  - nhamcs_ed_death_after_triage drops its transfers as "outcome unknown" (CC 2026-11-30, Andrej, LEAK-25/USE-5).
  - nhamcs's issue 9 (A, Resolved 2026-12-01, Lennart) agreed what sets the two apart: CRASH-2's protocol fixes the
    endpoint as death in hospital within 28 days. It also assigned the matching line in crash2 to the main session.
  - Neither the crash2 record nor its `curation_comments` mentions transfers. The target bullet says only "every
    other patient is Alive".
  - A reader of crash2 alone cannot tell this is a deliberate departure from the nhamcs treatment.
* **Consistency check:** your call on crash2 (transfers = Alive) differs from nhamcs_ed_death_after_triage (transfers
  dropped, 2026-11-30, same mechanism: death after transfer not observed). What sets crash2 apart?

| | Option | Pro | Con |
|---|---|---|---|
| a | Record the fact: a `curation_comments` bullet and a CC line saying that the 1,388 alive transfers are Alive because the trial's own endpoint (death in hospital within 28 days of randomisation) labels them, unlike NHAMCS, which has no source label after a transfer | Closes the line nhamcs's issue 9 assigned. The label stays the source's primary outcome, as Perel used it | The triage clinician acts on death anywhere. A transfer's later death is unobserved, so `fit` stays approximate on that point (add it to `fit_reason`) |
| b | Treat crash2 like nhamcs: drop the 1,388 transfers as outcome unknown | One rule for both | Departs from the trial's endpoint and from the death count Perel reproduce (3,076). It selects on a post-randomisation event (LEAK-22) |
| c | Reopen nhamcs to label its transfers alive | One rule for both | NHAMCS has no source endpoint that covers transfers, and that is why it dropped them |

**Recommendation:** a. The distinguishing fact is already agreed; only this record lacks it.

Footnotes: USE-5, LEAK-25, LEAK-22, USE-8.

**2. Note the 46 kept duplicate rows?**

* **Problem:**
  - 42 sets of rows share all 12 features and the target, with 46 extra copies.
  - Every row has its own `entryid`. 38 of the 42 sets span different boxes and dates, so they are distinct patients
    whose coarse bedside values coincide. Keeping them follows LEAK-19's distinct-entity branch (hiva_agnostic).
  - LEAK-19 asks the notes to give the reason, and `curation_comments` says nothing. gusto_i_mi_mortality, a sibling
    trial, dropped its 4 true copies with a note.
  - 4 sets fall within one box on one date (the same hospital that day): these could be double entries. That is not
    checked.

| | Option | Pro | Con |
|---|---|---|---|
| a | Add a note: 46 copies across 42 sets of distinct patients (own `entryid`, 38 sets across boxes and dates), kept as distinct patients (LEAK-19) | Matches the rule and the sibling notes | 4 same-box, same-date sets are left unexplained |
| b | As (a), and drop the copies within the 4 same-box, same-date sets as likely double entries | Removes possible double entries | Rests on a guess. At most a handful of rows |

**Recommendation:** a. The bundle check already lists the copies as info.

Footnotes: LEAK-19.

**Not raised**

These were checked and are consistent: the four-class target, the log-loss metric, the leaf, the box, the date drop,
the treatment arm, the three undated deaths and the time basis (all in the table above). The leaf's title, "one
place", does not fit crash2 or pips2, which both have many unkeyed places. SPLIT-35's text covers both, and the
curator declined a tree change (issue 2 C), so a reflection prompt would repeat a settled flag.

</details>
