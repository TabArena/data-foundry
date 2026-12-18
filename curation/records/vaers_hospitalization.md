---
unique_name: vaers_hospitalization
name: Vaccine Adverse Event Reporting System (VAERS)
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
original_source: GOV Website
collection_period: 1990-2026
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://vaers.hhs.gov/data/datasets.html
- https://vaers.hhs.gov/docs/VAERSDataUseGuide_en_March2025.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: CDC/FDA VAERS public files, exactly 3 tables (report, vaccines, symptoms), with hospitalisation and death flags in the report row; the outcome is part of what the reporter submits, so the same seriousness doubt as the other adverse-event records (compare SEL-7).
- Source: CDC and FDA, VAERS public data sets (vaers.hhs.gov/data/datasets.html; the page refused automated access, HTTP 403), described in the VAERS Data Use Guide (March 2025 edition). Tables the task needs and joins: VAERSDATA (one row per report, VAERS_ID: age, sex, state, dates RECVDATE/VAX_DATE/ONSET_DATE, NUMDAYS, flags DIED, L_THREAT, ER_VISIT, HOSPITAL, HOSPDAYS, DISABLE, RECOVD, free text SYMPTOM_TEXT, OTHER_MEDS, CUR_ILL, HISTORY, ALLERGIES) 1-N VAERSVAX (vaccine type, manufacturer, lot, dose number, route, site) and 1-N VAERSSYMPTOMS (up to 5 MedDRA terms per row, several rows per report): 3 tables on VAERS_ID; entity the report, over a million US reports since 1990 (scout figure, not counted; COVID-19 years dominate); merge is one-to-many bags of vaccines and symptom codes of the same report, no entity history.
- Use case: the scouts' reading, a reviewer flagging reports likely to be serious; the guide says "Public data include only the initial report" and the HOSPITAL/DIED flags are the reporter's answers on that report, so the label exists with the features; fit approximate, a reading. Collection: reports dated by receipt, vaccination and onset; one row per report; type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal, windows on RECVDATE) because the use case meets later reports [LOG.meets] and every report is dated [ORDER.order]; open: the 2021-2023 COVID-19 surge changes the case mix (a window choice for the curator).
- Siblings and duplicates: none for VAERS (grep vaers); the adverse-event precedents `fda_food_adverse_events`, `fda_animal_veterinary_adverse_events` (`TBD -> 2nd Tier`). External collections: CDC WONDER serves the same data.
- Better data: none (VAERS is the source).
- Papers and pages: VAERS Data Use Guide; VAERS literature is signal detection and descriptive; no prediction task found (not searched deeply).
- Metric: none found (guide and data page), so the fallback.
- Risks for /add-dataset: SYMPTOM_TEXT and the symptom terms describe the event itself and near-define seriousness; HOSPDAYS, L_THREAT, DISABLE, RECOVD are sibling outcome flags to drop (LEAK checks); free text columns (SEL-12); reports are unverified, can duplicate, and include foreign reports (guide: "inclusion of events does not imply causality"). Licence/access: US government work, public domain; open yearly CSV zips, but the download page shows a disclaimer to accept (a scripted fetch may need the direct zip links; check).
- Priority: gap 0, use case 0 (a reading), source + (CDC data use guide), shape + (3 tables, large), risk - (label part of the report).
