---
unique_name: prostate_dream_mcrpc_survival
name: Prostate Cancer DREAM Challenge (mCRPC survival)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
original_source: Other
collection_period: Unknown
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5217180
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6874023/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the Prostate Cancer DREAM Challenge, comparator arms of four phase III mCRPC trials (1,600 training patients from ASCENT2, MAINSAIL, VENICE; 470 of ENTHUSE 33 held out) with overall survival scored by iAUC and docetaxel discontinuation within three months scored by AUPRC; a crowdsourced task with a fixed baseline prediction point, but the release already condenses its five event-level tables into a 129-variable core table, so the merge is optional.
- Source: Guinney, Wang, Laajala, Kanigel Winner et al., "Prediction of overall survival for patients with metastatic castration-resistant prostate cancer: development of a prognostic model through a crowdsourced challenge with open clinical trial data", Lancet Oncol 18(1):132-142 (2017; online 16 Nov 2016; PMC5217180); subchallenge 2: "A DREAM Challenge to Build Prediction Models for Short-Term Discontinuation of Docetaxel in mCRPC", JCO Clin Cancer Inform (PMC6874023). Data from Project Data Sphere, challenge on Synapse. As published: "five standardised raw event-level tables" (laboratory values, medical history, lesion sites, previous treatments, vital signs) and a core table that "condensed these tables and patient demographics into 129 clinically defined baseline and outcome variables"; ASCENT2 476, MAINSAIL 526, VENICE 598 (training), ENTHUSE 33 470 (validation), ENTHUSE M1 266 (post-challenge, placebo arm). Task tables: the core table alone (1 table, a lookup-only task), or the core table with the 5 event tables 1:N on the patient id (6 tables, non-trivial). Entity the patient, 1,600 training rows (2,336 with both validation trials).
- Use case: the paper's, prognosis of overall survival at the start of first-line docetaxel to stratify patients in trial design and counselling (prediction point baseline, before treatment); subchallenge 2 names a clinician choosing docetaxel; fit direct. Collection: trial enrolments of the late 2000s (dates de-identified, calendar lost); survival after a varying delay with censoring; type Clinical Study, trial as the group.
- Split: leaf [L-PLACE.groups] because the use case meets patients of another trial or site ([CLI.meets] another site) and the data holds four trials ([PLACE.several] yes); the challenge's split held out ENTHUSE 33 as a whole trial, which matches. Open: four trials give few groups (three training trials in the challenge).
- Siblings and duplicates: none in `curation/records/` (searched project data sphere, prostate, dream, mcrpc); `va_lung_cancer_trial_survival` (`TBD -> 2nd Tier`, 2) and `ovarian_cancer_trial_survival` (`No`, `Too Small`) are other trial-survival records. External collections: none found.
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: PMC5217180 ; PMC6874023 ; Synapse challenge wiki (not read).
- Metric: subchallenge 1a integrated time-dependent AUC over 6-30 months (the leaderboard metric, deliberate, MET-4; inputs survival time and event, which ship); subchallenge 2 AUPRC (deliberate). Winner iAUC 0.791 vs 0.743 for the reference model; subchallenge 2 AUPRC 0.088-0.178 against a random 0.104 (a weak signal for that target).
- Risks for /add-dataset: survival is censored, so a fixed-horizon target loses censored patients (no rule, case by case); the core table holds outcome variables beside the baseline ones (to separate); a task that ignores the event tables is single-table (brief: fewer than 3 tables needed is a shape point off). **How the data is fetched:** Project Data Sphere account and its terms (redistribution not checked), the challenge data on Synapse after registration; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical not thin), use case + (the paper's baseline prognosis), source + (Lancet Oncol paper, curated tables), shape 0 (2,336 patients and many features, but the core table makes the merge optional), risk - (registration-only data, censored target): 3.
