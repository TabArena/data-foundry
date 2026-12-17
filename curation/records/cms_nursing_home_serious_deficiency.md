---
unique_name: cms_nursing_home_serious_deficiency
name: CMS Nursing Home Care Compare provider data (Provider Information + inspections, penalties, ownership, quality, PBJ staffing)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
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
- 'Features: Read Later'
original_source: GOV Website
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.cms.gov/provider-data/topics/nursing-homes
- https://data.cms.gov/provider-data/dataset/r5ix-sfxw
- https://data.cms.gov/provider-data/dataset/4pq5-n9py
- https://data.cms.gov/provider-data/dataset/svdt-c123
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: CMS's Nursing Home provider data (18 tables) give each of 14,681 certified facilities dated inspections, 418,221 cited deficiencies with scope and severity, penalties and ownership, so "a harm-level (G+) or immediate-jeopardy citation at the next standard survey" can be built from the facility's earlier history; the target and its cut are ours, the current Provider Information ratings are built from the same deficiencies, and one snapshot holds only about three survey cycles.
- Source: Centers for Medicare & Medicaid Services, Provider Data Catalog, Nursing homes including rehab services (metastore read 2026-12-17, all modified 2026-11-01): 18 datasets: Provider Information (4pq5-n9py; 14,681 rows; CCN, ownership, beds, residents, chain, staffing hours and turnover, star ratings, special focus status, abuse icon), Health Deficiencies (r5ix-sfxw; 418,221 rows; survey date and type, tag, category, `scope_severity_code`, corrected date, `inspection_cycle`, standard/complaint/infection-control flags), Fire Safety Deficiencies (ifjz-ge4w), Inspection Dates (svdt-c123; 148,967 rows; survey date, type, cycle), Penalties (g6vv-u9sr; 14,540 rows; fines and payment denials, dated), Ownership (y2hd-n93e), MDS Quality Measures (djen-97ju), Medicare Claims Quality Measures (ijh5-nb2v), Survey Summary (tbry-pc2d), SNF QRP (2), SNF VBP (2), State/US averages, Data Collection Intervals, Citation Code Look-up, State-Level Health Inspection Cut Points; PBJ daily staffing files on data.cms.gov (3, not checked). Tables the task needs: about 9 of 18 used: Provider Information (one row per facility), Health Deficiencies, Fire Safety Deficiencies, Inspection Dates, Penalties, Ownership (5 dated one-to-many histories), MDS and Claims quality measures (one-to-many per measure: pivots), Citation Code lookup; joined on the CMS certification number: a non-trivial merge. Entity: the facility at a standard survey (14,681 facilities; standard surveys about every 9-15 months).
- Use case: state survey agencies and CMS target survey resources and pick Special Focus Facilities from inspection histories (GAO-09-689 on targeting, named, not read); no source names a model of the next survey's severity. Fit approximate. Alternative target with a paper: facility closure from longitudinal data (Zhang et al., npj Health Systems 2023, ML on closures). Collection: dated surveys and citations, penalties dated; Provider Information current only (`Features: Read Later`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` surveys after the data, windows on the survey date); open: one snapshot holds about three cycles, so more windows need the archived monthly releases (the archive page renders by script, not read).
- Siblings and duplicates: none (grep nursing home, deficiency); `hrs_nursing_home_entry` is a person-level survey task; `cms_hospital_hrrp_penalty` (this run) and `cms_hospital_general_information` are hospitals. External collections: none found.
- Papers and pages: the catalog; KFF "A Closer Look at Deficiencies in Nursing Homes" (5% of deficiencies at harm or immediate jeopardy; low staffing predicts them); Zhang et al. 2023 (closures).
- Metric: none found; fallback `roc_auc` (MET-1).
- Risks for /add-dataset: the health-inspection, overall and QM star ratings, special focus status and abuse icon of Provider Information are computed from the deficiency and penalty tables at release (LEAK-10: drop them, or rebuild as of the cut from an archived release); `deficiency_corrected` and penalties after the survey date; complaint surveys inside the window; scope/severity codes differ by state survey agency practice (a state split is the alternative use case). Licence/access: US government data, no licence field in the catalog (public); open CSV/API, no sign-in.
- Priority: gap 0 (medical not thin), use case 0 (no source names the prediction), source + (CMS data dictionary), shape + (14,681 facilities, 9 of 18 tables, 5 dated histories), risk - (ratings built from the deficiencies, about three cycles per snapshot).
