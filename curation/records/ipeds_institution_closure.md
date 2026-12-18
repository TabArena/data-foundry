---
unique_name: ipeds_institution_closure
name: 'IPEDS complete data files: institution closure / loss of Title IV status'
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
collection_period: 1980-2024
domain: education
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://nces.ed.gov/IPEDS/help/complete-data-files
- https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx
- https://nces.ed.gov/ipeds/datacenter/data/HD2023.zip
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: NCES publishes about 45 survey files per year for every Title IV institution (directory, enrolment, completions, graduation, aid, finance, staff), keyed on UNITID; closure (or loss of Title IV) within 3 years can be built from the directory's status codes, so the task joins many yearly child files into an institution's history; the target and its horizon are ours, and closing institutions stop reporting before they close.
- Source: NCES, Integrated Postsecondary Education Data System, complete data files (one zip per survey file and year, 1980-2024; dictionaries per file). Tables the task needs: HD (directory, 1 row per institution-year; 6,163 rows in HD2023) as the entity, and 1:N children over years and within a year: IC/IC_AY (charges), EFFY and EF A-D (enrolment by level and race, 1:N within year), C_A/C_B/C_C (completions by CIP and award, 1:N), GR, GR200, OM (graduation, outcome measures), SFA (aid), F1A/F2/F3 (finance, three schemas by control), S/SAL/EAP (staff), ADM, AL; plus the DRV* derived files and FLAGS (response status); all join on UNITID and year. Verified: 42 distinct files listed for 2023 on a public mirror of the NCES file list (finance and aid come later) and F2223_F1A on NCES, so about 8-12 of 40+ tables used, most of them one-to-many by year (and C, EF one-to-many within the year); lookups only for CIP and codes. The merge is non-trivial (yearly histories and within-year breakdowns to aggregate).
- Target from the HD2023 dictionary (read 2026-12-17): `CYACTIVE` 1 Yes 6,059 / 3 "No, closed, combined, or out-of-scope" 104; `ACT` M "Closed in current year (active has data)" 21, C "Combined with other institution" 18, D "Delete out of business" 56; `CLOSEDAT`, `DEATHYR`, `NEWID` (merger successor); `OPEFLAG` 7 "Stopped participating during the survey year" 2 and 5/6 not participating in Title IV. So about 100 exits a year (about 1.5% of institutions), several hundred positives in a 3-year window per cohort.
- Use case: the Department of Education (heightened cash monitoring, financial responsibility scores), accreditors and states flag colleges at risk of a precipitous closure so students can be protected (teach-out plans); fit approximate (IPEDS names no prediction; the decision is real). Collection `Samples: Over Time` (one survey year per row), `Time: Dated` (collection year in every file name), `Target: Fixed Delay` (our 3-year horizon), `Entities: Recur`, `Features: Revised Later` (provisional then final releases, prior-year revisions); type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same institutions and new ones, [PAN.calendar] a shared calendar (collection year), windows by year with a gap of the horizon; open: which release (provisional or final) a row is taken from, and whether mergers (`ACT` C) count as closures.
- Siblings and duplicates: `college_scorecard` (`Yes`, completion-rate regression; it notes that the closing colleges are missing from its task) and `colleges`, `hifld_colleges_and_universities` use IPEDS-derived rows for other targets; no closure task recorded (grep closure, Title IV). External collections: Urban Institute Education Data Portal mirrors IPEDS (not checked).
- Papers and pages: the NCES complete-data-files page and the per-file dictionaries; studies of college closures that use IPEDS (for example the SHEEO/NSC closure reports, not read).
- Metric: none found (NCES pages), so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: reporting stops or becomes imputed in the years before a closure, so missing components and the FLAGS/imputation variables can give the label away (LEAK, Class-dependent Recording check); finance forms differ by control (F1A public, F2 private non-profit, F3 for-profit); component definitions change by year; for-profit and non-degree institutions dominate the closures (decide the scope); branch campuses reported with their parent (`ACT` G, `PARENTID`). Public domain, open download of zipped CSV per file and year from nces.ed.gov; a script can fetch them.
- Priority: gap + (education has 4 accepted datasets), use case 0 (ours), source + (NCES dictionaries), shape + (about 6,000 institutions a year over decades, 40+ tables, one-to-many histories), risk - (reporting gaps before closure).
