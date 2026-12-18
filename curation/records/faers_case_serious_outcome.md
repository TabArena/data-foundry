---
unique_name: faers_case_serious_outcome
name: FDA Adverse Event Reporting System (FAERS) quarterly files
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Target: Revised Later'
- 'Features: Revised Later'
original_source: GOV Website
year: '2004'
collection_period: 2004-2026
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/fda-adverse-event-reporting-system-faers-latest-quarterly-data-files
- https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/fda-adverse-event-monitoring-system-aems-latest-quarterly-data-files
- https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/faers-quarterly-data-files-documentation
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: FDA's FAERS quarterly extracts, a real 7-table report database (case + drugs, reactions, indications, therapies, outcomes, report sources), but the serious-outcome label is the OUTC table itself and is filled in by the reporter with the report, so nobody predicts it at that point (compare SEL-7; same doubt as `fda_food_adverse_events`, `fda_animal_veterinary_adverse_events`).
- Source: US FDA, FAERS Quarterly Data Extract files (AERS 2004 Q1 - 2012 Q3, FAERS from 2012-08-28; the page now redirects to "FDA Adverse Event Monitoring System (AEMS)" files, 2026); "raw data extracted from the AERS database for the indicated time ranges ... not cumulative", seven '$'-delimited ASCII files per quarter (documentation ASC_NTS). Tables the task needs and joins: DEMO (one row per report version, PRIMARYID; CASEID + CASEVERSION across quarters) 1-N DRUG (drug name, role PS/SS/C/I, route, dose), 1-N REAC (MedDRA preferred terms), 1-N INDI (indications, by DRUG_SEQ), 1-N THER (therapy dates), 1-N RPSR (report source), 1-N OUTC (OUTC_COD: DE death, LT, HO, DS, CA, RI, OT "other serious"): 7 tables, all joined on PRIMARYID, one-to-many bags of codes per report; entity the case report, about 1.5-2 million per year in recent years (scout figure, not counted), over 20 million since 2004. Merge non-trivial in form (multi-hot bags of drugs, reactions, indications), but the children describe the same report, not a history: no entity history to aggregate unless a drug- or manufacturer-level history is built.
- Use case: the scouts' reading, a pharmacovigilance reviewer triaging incoming reports as serious; but every OUTC code is a serious outcome the reporter checks on the MedWatch/E2B form, and DEMO's REPT_COD (EXP = 15-day expedited, i.e. serious and unexpected) encodes seriousness too, so the label exists with the report; fit approximate at best, a reading (no source names a decision). Collection: reports arrive over time with FDA_DT/INIT_FDA_DT and EVENT_DT; follow-up versions revise a case (CASEVERSION), so features and outcome can change later; type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal, windows on the FDA receipt date) because the use case meets reports after the data [LOG.meets] and the quarter files date every report [ORDER.order]; open: keep only the latest CASEVERSION per CASEID or the initial one (what a triager sees).
- Siblings and duplicates: `fda_food_adverse_events` (CAERS, `TBD -> 2nd Tier`, 3) and `fda_animal_veterinary_adverse_events` (CVM, `TBD -> 2nd Tier`, 2) are other FDA reporting systems with the same seriousness doubt; `fda_drug_enforcement_recalls` is a different task; no FAERS record. External collections: openFDA drug/event serves the same reports as nested JSON.
- Better data: none needed (FAERS is the full source; openFDA drug/event is the same data).
- Papers and pages: FAERS QDE documentation (ASC_NTS.pdf); FAERS is used mainly for disproportionality signal detection; ML papers predicting serious outcomes from FAERS exist but none defines a decision (not read).
- Metric: none found (no task published; looked at the FDA files page and documentation), so the fallback.
- Risks for /add-dataset: the label is OUTC itself and REPT_COD/expedited flags, REAC terms (e.g. "death", "hospitalisation" adjacent PTs) and RPSR near-define it (LEAK checks, SEL-7 doubt); duplicate reports of one event from several reporters and follow-up versions (dedupe by CASEID, group by case); reporting bias of a spontaneous system, FDA: data cannot establish incidence; huge drug-name vocabulary (free text, needs normalisation, `Needs extensive data wrangling`). Licence/access: US government work, public domain; open, no registration; fetched by script as quarterly zip files (ASCII or XML).
- Priority: gap 0 (medical, binary), use case 0 (a reading), source + (FDA documentation), shape + (7 tables, millions of reports), risk - (label part of the report, near-defining reactions).
