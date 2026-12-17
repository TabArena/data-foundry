---
unique_name: icis_air_facility_hpv_violation
name: 'ICIS-Air stationary-source compliance: facilities, programs, pollutants, evaluations, stack tests, violations, actions'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: environmental science & climate
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://echo.epa.gov/tools/data-downloads
- https://echo.epa.gov/tools/data-downloads/icis-air-download-summary
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: EPA's ICIS-Air download gives each Clean Air Act stationary source ten files of dated compliance history (evaluations, stack tests, Title V certifications, HPV/FRV violations, informal and formal actions), and "will this source get a High Priority Violation" is the Clean Air Act version of the inspection-targeting task EPA built ML models for with the UChicago Energy & Environment Lab; the target and its cut date are ours, and the facility file's `CURRENT_HPV` is computed at download.
- Source: US EPA, ECHO "ICIS-Air Download Summary" (read 2026-12-17; page last updated 2025-07-23): 10 CSV files, all keyed on `PGM_SYS_ID` ("Key field columns are present in all CSV files"): FACILITIES (one row per source: FRS `REGISTRY_ID`, operating status, pollutant class, `CURRENT_HPV`), PROGRAMS, PROGRAM_SUBPARTS, POLLUTANTS, FCES_PCES (full and partial compliance evaluations, `ACTUAL_END_DATE`), STACK_TESTS (end date, pollutant, status PSS/FAI/PEN/INC), TITLEV_CERTS (annual certification, deviation flag), FORMAL_ACTIONS (settlement date, penalty), INFORMAL_ACTIONS (achieved date), VIOLATION_HISTORY (HPV and FRV records, `HPV_DAYZERO_DATE`, `HPV_RESOLVED_DATE`, FRV discovery dates). Tables the task needs: 9 of 10 used (all but PROGRAM_SUBPARTS, optional): FACILITIES one row per source; PROGRAMS, POLLUTANTS one-to-many lookups of the source's regulatory profile (2); FCES_PCES, STACK_TESTS, TITLEV_CERTS, VIOLATION_HISTORY, INFORMAL_ACTIONS, FORMAL_ACTIONS dated one-to-many histories (6) to aggregate as of a cut date: a non-trivial merge. Entity: the source (facility) at a cut date; row count not on the page (count unverified; the scout's 100-200k sources is a guess).
- Use case: EPA regions and delegated state/local air agencies choose which sources get Full Compliance Evaluations; the UChicago Energy & Environment Lab built, at EPA's request, an ML model of Clean Air Act violations for inspection targeting ("can almost double violation detection rates", project page), and J-PAL lists an experiment on inspectors' adoption of such predictions for Clean Air Act enforcement. Target here: an HPV day zero (or a failed stack test) within 12 months of the cut date, our rule on the source's dates. Fit approximate (the lab's model and label are not published). Collection: dated evaluations, tests, violations and actions per source over decades; `BEGIN_DATE` of programs is the data-entry date, not the start of operation (page); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data; sources scored at cut dates, windows on the cut date, gap = the 12-month label window); open: whether pre-2000s records are usable (ECHO warns about older data quality on its NPDES pages), state-specific `PGM_SYS_ID` formats and practices (a state split is the alternative use case).
- Siblings and duplicates: `epa_echo_facility_violation` (`TBD -> Yes`, priority 3) uses the same ECHO download page but the Clean Water Act (ICIS-NPDES) files: another programme, other facilities and another violation definition, so a distinct task (PROV-7), not a `Duplicate`; `rcrainfo_handler_snc_next_year` (RCRA, same family), `osha_inspection_violations`, `msha_mine_future_injury` are inspection-targeting siblings at other regulators. A curator may want only one or two of the EPA programmes. External collections: none found.
- Papers and pages: ICIS-Air download summary; UChicago Urban Labs "EPA Inspection Targeting" and J-PAL "The Robot Made Me Do It" project pages (summaries only, no paper with an HPV label read); Hino, Benami and Brooks 2018 is the CWA analogue.
- Metric: none found for this task (project pages report detection rates, no metric definition); fallback `roc_auc`, or a top-k share of violations if the curator takes the inspection budget (MET-1, MET-6).
- Risks for /add-dataset: `CURRENT_HPV` and any ECHO Exporter 3-/5-year counts are computed at download (LEAK-10: rebuild every history from the dated rows); violations are found mostly by evaluations, so the target follows inspection intensity (a source never evaluated has no HPV: the label measures detected violations, as in every inspection-targeting task); HPVs discovered by the evaluation of the cut period itself; state data-entry differences; the facility file is current-only (operating status as of today, `Features: Read Later` risk). Licence/access: US government work, public domain; open bulk CSV download from ECHO, no sign-in (a script can fetch it).
- Priority: gap 0 (environmental science not thin), use case + (EPA/UChicago Clean Air Act inspection targeting), source + (EPA file-by-file data dictionary), shape + (9 of 10 files, 6 dated histories), risk - (download-time summary columns, detection-driven label).
