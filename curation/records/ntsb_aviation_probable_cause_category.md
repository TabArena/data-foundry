---
unique_name: ntsb_aviation_probable_cause_category
name: 'NTSB aviation accident database (avall): events, aircraft, crew, findings, occurrences, event sequence'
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
- 'Target: Varying Delay'
- 'Features: Revised Later'
original_source: GOV Website
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ntsb.gov/avdata
- https://data.ntsb.gov/avdata/FileDirectory/DownloadFile?fileID=C%3A%5Cavdata%5Ceadmspub.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 3: the same NTSB accident database as `ntsb_aviation_fatal_injury` with a different target, the probable-cause category coded in `Findings`; the label is the investigation's own conclusion and the tables describing what happened (`Occurrences`, `Events_Sequence`, `Findings`, narratives) are written with it, so the task is a reading of the investigation unless a notification-time feature set is cut out.
- Source: US National Transportation Safety Board, avall/Pre2008 MDB downloads (data.ntsb.gov/avdata); schema `eadmspub.pdf` (read 2026-12-17 through its text): 15 tables: `events` (PK `ev_id`), `aircraft` (`ev_id`+`Aircraft_Key`), `engines`, `Flight_Crew`, `flight_time`, `injury`, `Findings`, `Occurrences`, `Events_Sequence`, `seq_of_events`, `narratives`, `NTSB_Admin`, and code tables `dt_events`, `dt_aircraft`, `dt_Flight_Crew`. Tables the task needs: 6 of 15 for notification-time inputs (events, aircraft, engines, Flight_Crew, flight_time, injury) plus `Findings` for the label; children: aircraft 1-N per event (mostly one), crew and flight-time short one-to-many lists, engines per aircraft; `Occurrences`/`Events_Sequence` (phase and occurrence codes) are investigation outputs. Merge shallow (short lists, no long histories). Entity: the event; counts as in the sibling (about 26k fixed-wing GA accidents 1998-2018 in an ERAU dissertation; count unverified here).
- Use case: none named for a prediction: NTSB investigators determine the probable cause; FAA and safety analysts read the coded causes to find trends. A model that predicts the cause category at notification would pre-sort investigations (the scout's "investigator triage", ours). Fit approximate. Collection: events dated (`ev_date`), records revised during the investigation (`lchg_date`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on `ev_date`); open: the 2008 change of the findings coding (pre-2008 `seq_of_events` vs post-2008 `Findings`/`Events_Sequence`), which may confine the task to 2008 on.
- Siblings and duplicates: `ntsb_aviation_fatal_injury` (`TBD -> 2nd Tier`, priority 3): same source, same entity, another target (highest injury), and its screening already named the cause category as the other framing; distinct target, so no `Duplicate` (PROV-7), but the curator may prefer one NTSB record with the target decided there. External collections: none found.
- Papers and pages: the schema PDF; NLP work classifies causes from NTSB narratives (text, not this tabular task; not read).
- Metric: none found; fallback `log_loss` for the multiclass label (MET-1, MET-8).
- Risks for /add-dataset: `Findings`, `Occurrences`, `Events_Sequence`, narratives and damage are set at the end of the investigation (LEAK-10, SEL-5 if the category is read off the occurrence codes); the category must be built from the `Findings` cause/factor codes by our rule (USE-5); only accidents and incidents are in the data (no flights without one). Licence/access: US government work, public domain; open MDB download, no sign-in (MS Access: needs mdbtools).
- Priority: gap + (social science and multiclass thin), use case 0 (none named), source + (NTSB schema), shape + (15 tables, 6 for the inputs), risk - (label and several tables set at the end of the investigation).
