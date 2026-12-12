---
unique_name: crash2_trauma_early_death
name: CRASH-2 trial data (tranexamic acid in bleeding trauma patients)
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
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
  patient's treatment box (a fragment of a hospital) adds +0.004 ROC AUC, a lower bound of that optimism.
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
(log loss) and split (random patients, 3 folds x 3 repeats); verdict ship. Nothing is open.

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

**Review panel:** ship after changes (mediator). Claims: 35, 29 hold, 3 refuted (fixed: the GCS zero count, the late-death range, "the box adds nothing"), 3 untested. Blind review: include with changes; its main concern, GCS parts missing more often than in the hbiostat dictionary, is our recode of a part of 0 to missing, now documented with its count. Task gamer: no exploit above noise (best +0.001; honest tuning +0.006). Agreed: random split, no leak, entry-form inputs. Disputed: the tree branch (SPLIT-36, issue 2), the time basis (SPLIT-32: the agreed `UnseenGroup` fails the check, issue 3), the metric (MET-8, issue 4).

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
