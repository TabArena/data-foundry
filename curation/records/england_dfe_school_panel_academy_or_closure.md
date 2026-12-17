---
unique_name: england_dfe_school_panel_academy_or_closure
name: 'England schools: GIAS + DfE statistics (school census, workforce, KS4, absence, finance) outcome panel'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Revised Later'
original_source: GOV Website
domain: education
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://get-information-schools.service.gov.uk/Downloads
- https://explore-education-statistics.service.gov.uk/data-catalogue
- https://get-information-schools.service.gov.uk/Guidance/EstablishmentBulkUpdate
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: England's register of schools (GIAS) records each establishment's open and close dates and the reason for closing, and DfE's statistics give school-level census, workforce, attainment, absence and finance by year on the same URN; a closure within two years is a buildable target, but the proposed target mixes closure, academy conversion (an administrative re-registration under a new URN) and an Ofsted grade drop (already `ofsted_school_inspection_outcomes`'s task); one target has to be chosen.
- Source: Department for Education, Get Information About Schools (GIAS) downloads and Explore Education Statistics (the GIAS download page and its guidance returned HTTP 403 to automated fetches; the field names `CloseDate` and `ReasonEstablishmentClosed` are confirmed by GIAS's establishment bulk-update guidance; the rest of the file list is unverified). Tables the task needs: GIAS establishments (entity, 1 row per URN; about 22k state-funded schools open, more with closed ones) and GIAS links (predecessor/successor URNs, 1:N); per school and year, 1:N: school census (pupil characteristics), school workforce census, KS2/KS4 performance tables, pupil absence, and finance (CFR for maintained schools, academies' accounts return at trust level, N:1 trust); Ofsted management information (1:N inspections). About 6-8 of about 12 tables used, count unverified; non-trivial merge (yearly histories; academies' finance at trust level).
- Use case: a local authority or academy trust planning places, or the regional DfE team, flags schools at risk of closure (falling rolls) to plan mergers and places; fit approximate (DfE names no prediction). Collection `Samples: Over Time` (academic year), `Time: Dated` (open and close dates, statistics by year), `Target: Fixed Delay` (our horizon), `Entities: Recur`, `Features: Revised Later` (provisional then revised attainment); type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same schools and new ones, [PAN.calendar] a shared calendar (academic year); open: the target (closure without a successor, or any URN end), and grouping by local authority.
- Siblings and duplicates: `ofsted_school_inspection_outcomes` (`TBD -> Yes`, priority 4, the graded-inspection outcome; its review lists joining the performance tables and census as an option): the Ofsted-drop target here is that record's task and would be a `Duplicate` (PROV-6); closure is a different target on the same schools. `ccd_public_school_closure` (the US counterpart, this run).
- Papers and pages: GIAS guidance; DfE statistics releases (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: an academy conversion closes the old URN and opens a new one (`ReasonEstablishmentClosed` "Academy converter" or "Academy sponsor led" with a links row), so a closure label must exclude closures with a successor; sponsored conversions follow an Inadequate Ofsted judgement (a policy rule, check TP-4 against the latest grade); statistics are suppressed for small cells; a closing school's last census may be partial (Class-dependent Recording check). Open Government Licence (as on the Ofsted record; GIAS licence page not readable here); open download from GIAS and Explore Education Statistics (CSV and an API), scriptable where the 403 is only a user-agent block (to check).
- Priority: gap + (education thin), use case 0 (ours), source + (DfE), shape + (about 22k schools a year, 6-8 tables), risk - (mixed target, partial overlap with the Ofsted record, unverified file list).
