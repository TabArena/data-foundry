---
unique_name: faa_registry_sdr_aircraft_failure
name: FAA aircraft registry (MASTER, ACFTREF, ENGINE, DEREG, DEALER, DOCINDEX) with Service Difficulty Reports and NTSB aircraft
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
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Read Later'
original_source: GOV Website
domain: industry & manufacturing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.faa.gov/licenses_certificates/aircraft_certification/aircraft_registry/releasable_aircraft_download
- https://www.faa.gov/licenses_certificates/aircraft_certification/aircraft_registry/media/ardata.pdf
- https://www.faa.gov/av-info/download_SDR
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the FAA registry is a daily snapshot (no attribute history), and a Service Difficulty Report is a filing that air carriers must make and general aviation mostly does not, so "files an SDR next year" measures reporting as much as failure; no source names the prediction.
- Source: FAA Releasable Aircraft Database (refreshed daily; page returned 403 to me, file layout `ardata.pdf` named in search results): MASTER (one row per registered N-number), ACFTREF (aircraft make/model lookup), ENGINE (engine lookup), DEREG (deregistered aircraft), DOCINDEX (registration documents), DEALER, RESERVED. FAA Service Difficulty Reports, one file per calendar year of occurrence ("a" air carrier and "g" general aviation zips, tab-delimited; FAA download page and a third-party guide). NTSB aviation accident tables (see `ntsb_aviation_fatal_injury`). Tables the task needs: 4-5 of ~10 (MASTER, ACFTREF, ENGINE lookups; SDR 1:N per aircraft by registration or serial number; DEREG or NTSB as a second history): one or two dated histories, the rest lookups. Entity: registered aircraft, about 300,000 active (scout's figure, unverified); SDR volume unverified.
- Use case: FAA flight-standards surveillance or an insurer could target aircraft with likely service difficulties; none named (fit approximate). Target: ours (a major-failure SDR, or deregistration as destroyed, in the next year). Collection: SDRs dated by occurrence; the registry holds current values only (`Features: Read Later`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] ([LOG.meets] cases after the data; aircraft scored at each year start); open: whether past registry states can be rebuilt at all (only DEREG and DOCINDEX carry dates).
- Siblings and duplicates: `ntsb_aviation_fatal_injury` (`TBD -> 2nd Tier`, 3) and `ntsb_aviation_probable_cause_category`: NTSB events, other entity and target; `prc_2024_aircraft_takeoff_weight` unrelated. External collections: none found.
- Papers and pages: FAA registry download and layout, SDR download page, SDRS user manual (named).
- Metric: none found (FAA pages); fallback `roc_auc` (MET-1).
- Risks for /add-dataset: reporting-driven target (14 CFR 121.703 obliges certificated carriers; general aviation voluntary: the label follows the operator type, `Class-dependent Recording` candidate); registry snapshot, so owner, status and airworthiness date are read today (LEAK-10); N-numbers are reassigned between aircraft (join by serial and model); SDR free-text part names need coding for a "major failure". Licence/access: US government work, public domain; open downloads (faa.gov returned 403 to automated fetches here); no AI/ML clause.
- Priority: gap 0, use case 0 (none named), source + (FAA layouts), shape + (hundreds of thousands of aircraft, dated report history), risk - (snapshot registry, reporting-driven label).
