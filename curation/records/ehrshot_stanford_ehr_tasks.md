---
unique_name: ehrshot_stanford_ehr_tasks
name: EHRSHOT (Stanford longitudinal EHR benchmark)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Other
year: '2023'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://arxiv.org/abs/2307.02028
- https://som-shahlab.github.io/ehrshot-website/
- https://shahlab.stanford.edu/ehrshot_license
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: EHRSHOT, the longitudinal structured EHR of 6,739 Stanford patients (921k visits, 41.7M events) with 15 labelled tasks at fixed prediction times (long stay, 30-day readmission and ICU transfer at the end of the admission day, new diagnoses within a year of discharge, lab abnormalities); a true relational task (a patient's full history of visits, diagnoses, drugs and measurements to aggregate), but the licence forbids sharing the rows.
- Source: Wornow, Thapa, Steinberg, Fries, Shah, "EHRSHOT: An EHR Benchmark for Few-Shot Evaluation of Foundation Models", NeurIPS 2023 Datasets and Benchmarks (arXiv 2307.02028, v1 of 5 Jul 2023); data on Redivis, code github som-shahlab/ehrshot-benchmark. As published (website): 6,739 patients ("6,729" in the body text), 921k visits, 41.7M events, "Longitudinal, non-ICU restricted"; tasks with patients and prevalence: long length of stay 3,855 (25.3%), 30-day readmission 3,718 (13.0%), ICU transfer 3,617 (4.5%) (prediction at 11:59 pm on the admission day); thrombocytopenia, hyperkalemia, hypoglycemia, hyponatremia, anemia (just before the lab result); acute MI, hypertension, hyperlipidemia, pancreatic cancer, celiac, lupus (first diagnosis within 365 days of discharge); chest X-ray findings (multilabel, 1,045). The event tables are OMOP CDM (person, visit, condition, procedure, drug exposure, measurement, observation; layout not read on the pages, a scout's claim). Task tables: person 1:N visits, 1:N conditions, 1:N drugs, 1:N measurements, with the label table (patient, prediction time): 5 or more; entity the patient at a prediction time (label rows above, several per patient for the lab tasks); the merge is non-trivial (histories to aggregate up to the prediction time).
- Use case: the operational tasks: a bed manager or clinician at the end of the admission day anticipating a long stay, readmission or ICU transfer (the source names the outcomes and the prediction time, framed as "resource allocation", not the actor); fit approximate. Collection: each patient's timeline is dated (shifted per patient, not checked); labels arrive at a fixed horizon after the prediction time; patients recur over prediction times; type Clinical Study (a hospital's EHR extract without a shared calendar).
- Split: leaf [L-PLACE.units] because the use case meets another hospital ([CLI.meets] another site), the extract is one health system ([PLACE.several] no) and patients have several labelled rows ([PLACE.units] yes); the source's own split is by patient, which matches. Open: whether a shared calendar survives the de-identification (then later patients, [CLI.dated] yes).
- Siblings and duplicates: `mimic_iv` (`TBD -> 2nd Tier`, 1), `mimic_iv_icu_in_hospital_mortality_30d` (2): another hospital, ICU-restricted; no duplicate (PROV-4). External collections: EHRSHOT is its own benchmark; the newer Stanford releases (MedAlign, the "EHR foundation model" benchmarks on MEDS) not checked.
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: arXiv 2307.02028 ; https://som-shahlab.github.io/ehrshot-website/ (tasks page).
- Metric: AUROC and AUPRC per task (website), both reported, neither ranked (MET-5); inputs none.
- Risks for /add-dataset: a few-shot benchmark by design (the source samples small training sets); rare tasks (celiac 1.3%, hypoglycemia 1.5%) leave few positives; lab-value tasks are close to the last value of the same lab in the history. **How the data is fetched:** Redivis account and the EHRSHOT credentialed licence (research use only, "will not share access", current human-subjects/HIPAA training, three-year term); no redistribution of the rows; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical, binary not thin), use case 0 (outcomes and prediction times named, the actor is ours), source + (NeurIPS paper, documented tasks), shape + (thousands of labelled patients, 5+ joined tables), risk - (no-sharing licence, small cohort): 2.
