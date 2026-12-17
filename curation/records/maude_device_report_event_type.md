---
unique_name: maude_device_report_event_type
name: FDA MAUDE medical device reports
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Features: Revised Later'
original_source: GOV Website
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.fda.gov/medical-devices/medical-device-reporting-mdr-how-report-medical-device-problems/mdr-data-files
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 3: FDA MAUDE medical device reports, a 5-family relational download (master event, device, patient, narrative text, problem codes) keyed by MDR_REPORT_KEY; the event type (death, injury, malfunction) is the reporter's own classification under 21 CFR 803, so it is known with the report (the adverse-event seriousness doubt), and FDA warns the data cannot give event rates.
- Source: US FDA CDRH, MDR data files (page read 2026-12-17, "content current as of 11/16/2026"): Master Event MDRFOI (MDR_REPORT_KEY; event type, report source, dates), Device (MDR_REPORT_KEY + device event key; product code, brand, manufacturer, model), Patient (MDR_REPORT_KEY + patient sequence number; patient outcomes), FOITEXT (narratives), device and patient problem codes; through-2025 files plus monthly add/change files; "In 2026, the data in the MAUDE Database will become available in the FDA's Adverse Event Monitoring System (AEMS)". Tables the task needs: MDRFOI 1-N DEVICE, 1-N device problem codes (and PATIENT for age/sex): 3-4 tables on MDR_REPORT_KEY, one-to-many children of the same report; entity the report, millions (recent years over a million a year, scout figure, not counted). A device- or manufacturer-level history (earlier reports of the same product code) could be built, which would make the merge non-trivial.
- Use case: the scouts' reading, FDA or a manufacturer triaging incoming reports by severity; the reporter (mostly the manufacturer) sets EVENT_TYPE when filing, so nothing is predicted at that point; fit approximate, a reading. Collection: reports dated by DATE_RECEIVED and event date; supplemental reports revise records (change files); type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal, windows on DATE_RECEIVED) because the use case meets later reports [LOG.meets] and the files date each report [ORDER.order]; open: none.
- Siblings and duplicates: `fda_device_pma`, `fda_device_classification`, `fda_device_covid19_serology` are other openFDA device tables and tasks (PROV-7); adverse-event precedents `fda_food_adverse_events`, `fda_animal_veterinary_adverse_events` (`TBD -> 2nd Tier`). External collections: openFDA device/event serves the same reports as JSON.
- Better data: none (MAUDE is the source).
- Papers and pages: the MDR data files page and its file descriptions; no prediction task found (not searched deeply).
- Metric: none found (FDA page), so the fallback.
- Risks for /add-dataset: patient problem codes and the patient outcome field encode the injury or death (drop, LEAK checks); narratives are text (SEL-12, drop); "Most master record fields are blank" for voluntary and user-facility reports, so missingness tracks the report source (Class-dependent Recording); one event reported by manufacturer and user facility (duplicates, group); FDA: the data "cannot be used to determine event rates"; the move to AEMS in 2026 can change the links. Licence/access: US government work, public domain; open zip files, scripted fetch.
- Priority: gap + (multiclass is thin), use case 0 (a reading), source + (FDA file documentation), shape + (several tables, millions of rows), risk - (label set by the reporter with the report).
