---
unique_name: rcrainfo_handler_snc_next_year
name: 'RCRAInfo hazardous-waste handlers: evaluations, violations, enforcements, monthly SNC history'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: environmental science & climate
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://echo.epa.gov/tools/data-downloads/rcrainfo-download-summary
- https://echo.epa.gov/files/echodownloads/rcra_downloads.zip
- https://rcrapublic.epa.gov/rcra-public-export
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: EPA's ECHO publishes the RCRAInfo extract of hazardous-waste handlers as six CSVs keyed on `ID_NUMBER` (handlers, evaluations, violations, enforcements, monthly violation/SNC history, NAICS), so a handler's evaluation and violation history at a cut date can predict a violation found or an SNC designation in the next 12 months, the inspector's targeting decision; the extract has 6 tables, the full RCRAInfo needs the HWIP export, and only evaluated handlers get a violation label.
- Source: US EPA, ECHO "RCRAInfo Download Summary and Data Element Dictionary" (read 2026-12-17): "Six comma-separated value (CSV) files comprise the data download", joined on `ID_NUMBER` and `ACTIVITY_LOCATION`; `rcra_downloads.zip` 119 MB, last modified 13 Dec 2026 (zip directory read by range request): RCRA_FACILITIES 276 MB, RCRA_EVALUATIONS 105 MB (`EVALUATION_START_DATE`, `FOUND_VOLATION`), RCRA_VIOLATIONS 103 MB (`DATE_VIOLATION_DETERMINED`, `ACTUAL_RTC_DATE`), RCRA_ENFORCEMENTS 31 MB (`ENFORCEMENT_ACTION_DATE`, penalty amounts), RCRA_VIOSNC_HISTORY 100 MB (`YRMONTH`, `VIO_FLAG`, `SNC_FLAG`), RCRA_NAICS 14 MB; row counts not read. Tables the task needs: facilities (entity, 1 row per handler; count unverified, the scout's guess about 1M ids) with 1:N evaluations, violations, enforcements, monthly SNC history and N lookup NAICS: 6 of 6 tables used, 4 one-to-many children and 1 lookup (the facilities file itself repeats rows for repeating fields). The full RCRAInfo (handler notifications, waste codes, permitting, corrective action, biennial reports) moved from the RCRAInfo Public Extract to the Hazardous Waste Information Platform (flat files deprecated January 2025, per RCRAInfo help; table count unverified). Non-trivial merge (dated histories as of the cut date).
- Use case: EPA regions and authorised states choose which handlers to inspect under the RCRA Compliance Monitoring Strategy; a model ranking handlers by the chance that an evaluation finds a violation, or of an SNC designation, supports that choice; fit approximate (ECHO names no prediction; the decision is the agency's). Collection `Samples: Over Time`, `Time: Dated` (evaluation, violation, enforcement dates; SNC history by month), `Target: Varying Delay` (a violation is determined after the evaluation), `Entities: Recur`; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] cases after the data (handlers scored at a cut date), windows on the cut date with a gap of the horizon; open: the target (violation found at an evaluation, among evaluated handlers, or SNC flag of any handler).
- Siblings and duplicates: `epa_echo_facility_violation` (`TBD -> Yes`, priority 3, ICIS-NPDES water permits, another programme and target) and `icis_air_facility_hpv_violation` (Clean Air Act HPV); the same agency's data, different programmes: not a `Duplicate`.
- Papers and pages: the ECHO download page and dictionary; work on inspection targeting with ECHO data (Hino, Benami and Brooks 2018, Nature Sustainability, on Clean Water Act inspections; not read).
- Metric: none found (ECHO), so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: the SNC history is a monthly flag file that may be recomputed at each extract (whether past months change is unknown; check two extracts, LEAK-10); a violation's determination date can follow the evaluation by months and data entry later still (as-of reconstruction is approximate); facilities' current fields (`ACTIVE_SITE`, `OPERATING_TSDF`, `HREPORT_UNIVERSE_RECORD`) are today's state (LEAK-10); only evaluated handlers can have a violation found, and evaluations are targeted (selection; label the inspected handlers or all handlers, the curator's call). US government work, public domain; open bulk zip, a script can fetch it.
- Priority: gap 0 (environmental not thin), use case 0 (the decision is the agency's, the prediction ours), source + (EPA dictionary), shape + (6 tables with dated evaluation, violation and SNC histories; the full RCRAInfo needs the HWIP export), risk - (SNC history revisions and today-state fields).
