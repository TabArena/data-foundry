---
unique_name: duke_cardiac_catheterization_acath
name: acath
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://hbiostat.org/data/
- https://github.com/ErikinBC/SurvSet
- https://hbiostat.org/data/repo/acath.html
- https://hbiostat.org/data/repo/acath.xls.zip
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 3,504 chest-pain patients referred to Duke for cardiac catheterisation, with sex, age, duration of symptoms and cholesterol, labelled by significant coronary disease (at least 75% narrowing) and by three-vessel or left-main disease; the source's task is a diagnosis, not a survival time: SurvSet takes the symptom duration as the time and significant disease as the event.
- Source: the Duke University Cardiovascular Disease Databank, published by Frank E Harrell Jr on the Vanderbilt Biostatistics data page (https://hbiostat.org/data/; https://hbiostat.org/data/repo/acath.html, last modified 30 Dec 2002; the Excel file dates from Aug 2000): "This dataset is from the Duke University Cardiovascular Disease Databank and consists of 3504 patients and 6 variables. The patients were referred to Duke University Medical Center for chest pain. Some interesting analyses include predicting the probability of significant (>= 75% diameter narrowing in at least one important coronary artery) coronary disease, and predicting the probability of severe coronary disease given that some significant disease is "ruled in." The first analysis would use sigdz as a response variable, and the second would use tvdlm on the subset of patients having sigdz=1". Variables: sex, age, cad.dur ("Duration of Symptoms of Coronary Artery Disease"), choleste (1,246 missing), sigdz, tvdlm. Preview (acath.xls): sigdz 2,334 of 3,504 (66.6%), tvdlm 1,129 of 3,501. SurvSet's `process_acath` calls `Surv(df, ..., 'sigdz', 'cad.dur')`: the event is the catheterisation finding and the time the symptom duration before it; no follow-up exists.
- Use case: before catheterisation the cardiologist estimates the probability of significant coronary disease from age, sex, symptom duration and cholesterol, to decide on invasive testing (the source's first analysis); fit direct for the target, approximate for the inputs (no symptom type, ECG or risk factors). Retarget to `sigdz` (binary), as the page says; `tvdlm` among sigdz = 1 is the source's second task. Collection `Samples: Over Time` (referrals over the databank's years, not dated), `Time: Lost`; the target is the catheterisation finding of the same referral, no delay tag; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (no dates or order in the copy) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's call; the agent answers no) → FORCED.risk no → FORCED.groups no (one row per patient, no periods) → L-FORCED.random; open: FORCED.reason.
- Siblings and duplicates: no other record of acath (grep on acath, catheterization, Duke Databank); `heart_disease` (`Yes`; angiographic disease from 13 inputs) is the classic sibling task. External collections: SurvSet (as a survival set), Harrell's Regression Modeling Strategies course material.
- Better data: `promise_cta_obstructive_cad` (existing record, `TBD -> Yes`, 3): the PROMISE trial, 10,003 outpatients with suspected coronary disease, 2010-2014, with pretest history, risk factors and resting ECG, and core-lab CTA reads for 4,996; the same task (pretest probability of obstructive coronary disease before testing), more recent and with far more inputs.
- Papers and pages: Harrell's page; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (Harrell's page names the analyses, not a metric); so the fallback `roc_auc` on `sigdz` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: four inputs, age and sex carry much of the signal (`Trivial` against a pretest-probability table such as Diamond-Forrester, TP-4); tvdlm is a finding of the same catheterisation and goes (LEAK-10); cholesterol missing for 36%; undated databank years (`Outdated`, SEL-18: a note); the record's survival framing is SurvSet's error, the task is the source's binary one.
- Priority: gap 0 (medical, binary are not thin), use case 0 (the analysis is named, no actor), source + (the databank's data page by its curator), shape 0 (3,504 patients, four inputs), risk - (Trivial likely; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- acath: survival (right-censored time-to-event); paper N=2230, P=3 after one-hot/filters, 34% censored; domain Clinical; original: Duke Databank for Cardiovascular Diseases cardiac catheterization data, via Vanderbilt Biostatistics (hbiostat) datasets; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Only 3 features (sex, age, cholesterol). The acath file has no follow-up time; SurvSet appears to use cad.dur (symptom duration) as time and tvdlm (three-vessel/left-main disease) as event, so it is likely not a real time-to-event task. Verify.
