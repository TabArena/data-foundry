---
unique_name: nhtsa_complaints_recall_linkage
name: NHTSA ODI complaints and recalls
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
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Revised Later'
original_source: GOV Website
collection_period: 1995-2026
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.nhtsa.gov/nhtsa-datasets-and-apis
- https://static.nhtsa.gov/odi/ffdd/cmpl/CMPL.txt
- https://static.nhtsa.gov/odi/ffdd/rcl/RCL.txt
- https://static.nhtsa.gov/odi/ffdd/inv/INV.txt
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: NHTSA ODI's complaints, recalls and investigations files are documented and dated, but complaints link to recalls only by make, model, year and component strings, so the entity (a vehicle-component cell) and the target (recalled within N months) are both ours.
- Source: NHTSA Office of Defects Investigation flat files (dictionaries read 2026-12-17): COMPLAINTS ("all safety-related defect complaints received by NHTSA since January 1, 1995", tab-delimited, 51 fields: ODINO, make, model, year, component, dates, crash, fire, injuries, deaths, narrative), RECALLS ("all ... campaigns since 1967": CAMPNO, make, model, year, component, manufacturing dates, potentially affected units, `INFLUENCED_BY` MFR/OVSC/ODI, report dates), INVESTIGATIONS ("all ... investigations opened since 1972": action number, make, model, year, component, open and close dates, `CAMPNO` "identifies the recall campaign initiated as a result of the investigation"). Joins: investigation N-1 recall on CAMPNO (a real key); complaints to either only by make/model/year/component text: 3 tables, the merge an aggregation of complaint counts per cell over time. Entity: a make-model-year-component cell at a date (constructed) or an investigation (count not read; thousands since 1972). Complaints about 1.5M (scout, unverified).
- Use case: ODI screens complaints to decide which defects to investigate; manufacturers decide most recalls. A cell model ("will this cell be recalled") or an investigation model ("will this investigation end in a recall") are both our framings; fit approximate. Collection: dated events 1967/1995-2026; the 2021 note says make, model and component names "may have changed over time and the new flat file will now reflect them" (`Features: Revised Later`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on the cut or open date); open: which framing.
- Siblings and duplicates: none of the ODI files (grep odi/ffdd); `nhtsa_crss_crash_severity`, `fars_person_injury_severity` are crash files. External collections: none found.
- Papers and pages: the ODI dictionaries above; no paper read.
- Metric: none found; fallback.
- Risks for /add-dataset: string matching of models and components across files; complaints filed after a recall about the recalled defect (LEAK-12); the narrative text (NLP) to exclude or treat separately; the 2021 back-fill of names. Licence/access: US government work, public domain; open download (static.nhtsa.gov), no sign-in.
- Priority: gap + (transport safety, thin `social science`), use case 0 (entity and target ours), source + (ODI dictionaries), shape 0 (string joins, constructed entity), risk - (join quality, post-recall complaints).
