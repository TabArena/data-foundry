---
unique_name: ntsb_aviation_fatal_injury
name: NTSB aviation accident database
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
- 'Target: Fixed Delay'
- 'Features: Revised Later'
original_source: GOV Website
collection_period: 1962-2026
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.ntsb.gov/avdata/
- https://www.ntsb.gov/Pages/AviationDownloadDataDictionary.aspx
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 3: NTSB's documented accident database with 8+ tables joined on `ev_id` (and `Aircraft_Key`), but the proposed target (highest injury / fatal or not) is known when the accident is notified, so no one predicts it; the merge is shallow (crew and flight-time rows per aircraft).
- Source: US National Transportation Safety Board, "NTSB Downloadable Aviation Datasets" (data.ntsb.gov/avdata, read 2026-12-17): `avall.zip` (2008 to present, updated monthly, last 12/1/2026), `Pre2008.zip` (1982-2007), `PRE1982.zip` (1962-1981), weekly update files, MS Access (MDB); schema `eadmspub.pdf`. Tables the task needs and their joins (schema read): `events` (PK `ev_id`; date, place, weather, light, `ev_highest_injury`, injury totals) 1-N `aircraft` (PK `ev_id`+`Aircraft_Key`; make, model, damage, operator, FAR part, phase) 1-N `Flight_Crew` (`crew_no`; age, certificates, medical) 1-N `flight_time` (hours by type and craft); also `injury`, `Findings`, `Occurrences`, `Events_Sequence`, `narratives`, `NTSB_Admin`, code tables `dt_*`. 4 tables for the task (events, aircraft, Flight_Crew, flight_time), more with the post-investigation ones. Entity: the event; count not published on the page (an ERAU dissertation used 26,387 fixed-wing GA accidents of 1998-2018; a 2026 Collegiate Aviation Review paper 17,275 records). Merge: aircraft is mostly one per event (lookup); crew and flight-time hours are short one-to-many lists to aggregate; injury and findings are outcomes.
- Use case: the scout's "safety analyst triages severity at report time" has no decision: deaths are known at notification (NTSB injury definitions count deaths within 30 days), and `ev_highest_injury` derives from the injury counts. A reading, not a reject: a probable-cause or finding category from the factual fields is the other framing, but that is the investigation's own output. Fit approximate at best; collection: events over 1962-2026 with `ev_date`, records revised as the investigation proceeds (`lchg_date`, report levels); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on `ev_date`); open: whether pre-2008 coding (legacy schema) is kept.
- Siblings and duplicates: none in the records (grep ntsb); `nhtsa_crss_crash_severity`, `fars_person_injury_severity` are road-crash siblings with the same severity framing (`TBD -> Yes` / `TBD -> 2nd Tier`). External collections: none found.
- Papers and pages: ERAU dissertation (commons.erau.edu/edt/545, 2020, GA accident severity); an Erdős Institute project found the data "not particularly predictive" of severity (fatal model about 14% over naive); MIKA (nasa.github.io/mika) loads the NTSB tables. None read in full.
- Metric: none found (looked at the papers' abstracts above, no competition); fallback.
- Risks for /add-dataset: `ev_highest_injury` and `inj_tot_*`, damage, findings, narratives are post-event outcomes (LEAK-10); selection: only accidents and incidents (no flights without one); schema change at 2008; a target with a decision must be found first (USE-1). Licence/access: US government work, public domain; open download, no sign-in (MDB needs mdbtools to read); NTSB says the files move to an API platform on 2027-04-05.
- Priority: gap + (transport safety files under the thin `social science`), use case 0 (no decision for the proposed target), source + (NTSB schema and data dictionary), shape + (tens of thousands of dated events, mixed types, 4 tables), risk - (outcome fields, target known at report).
