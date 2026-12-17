---
unique_name: ccd_public_school_closure
name: 'NCES Common Core of Data: public school closure / consolidation'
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
original_source: GOV Website
collection_period: 1986-2024
domain: education
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://nces.ed.gov/ccd/files.asp
- https://nces.ed.gov/ccd/commonfiles/glossary.asp
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: NCES's Common Core of Data covers every US public school and district each year since 1986 (about 100,000 schools); a school closing within 1-3 years can be read from the directory's operational status, with enrolment, staffing and lunch histories of the school and its district's finances as the history; the target and horizon are ours, and the school-level one-to-many children are only three.
- Source: NCES Common Core of Data, nonfiscal and fiscal files (files.asp, read 2026-12-17; the file list itself renders only through a script, so file names are unverified). Components the page names: school level, directory, membership by grade x race x sex, teacher FTE, free and reduced-price lunch counts; LEA level, directory, membership, teacher and staff FTE by category, children with disabilities and English learners; fiscal LEA level, revenues and expenditures by function and object (F-33). Tables the task needs: school directory (entity, 1 row per school-year, about 100k) with 1:N membership (long, within year), teacher FTE, lunch, and N:1 the LEA directory, LEA staff and LEA finance; join on NCESSCH (school) and LEAID (district) by year. About 6-7 of about 10 tables used, 3 one-to-many school children plus district lookups by year; count unverified file by file. Non-trivial merge (yearly histories, within-year breakdowns).
- Target: the directory status code: 2 closed, 6 inactive (may reopen within two to three years), 7 future, 8 reopened after a closure (NCES glossary; a state tip sheet on the EDFacts codes says a reopened school keeps its codes), so closure with reopenings and consolidations kept apart.
- Use case: a district or state planning closures and consolidations from falling enrolment, or a family or charter authoriser judging a school's stability; fit approximate (NCES names no prediction). Collection `Samples: Over Time` (school year per row), `Time: Dated`, `Target: Fixed Delay` (our horizon), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same schools and new ones, [PAN.calendar] a shared calendar (school year); open: grouping by district (closures come in district waves), and whether charter schools (most closures) are one task with district schools.
- Siblings and duplicates: `hifld_public_schools` (`TBD -> 2nd Tier`, the CCD directory repackaged by HIFLD with a pupil-teacher ratio target, no history); `chile_school_dropout_mineduc` (students, another task); `england_dfe_school_panel_academy_or_closure` (the English counterpart, this run). External collections: Urban Institute Education Data Portal (not checked).
- Papers and pages: CCD files page and glossary; research on school closures (charter closures, rural consolidation) uses CCD status codes (not read).
- Metric: none found (NCES pages), so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: status codes changed over the years (6, 7 from 2002-03, 8 from 2005-06) and states report them differently; a closing school's last year may have partial membership (Class-dependent Recording check); consolidations re-number schools (a closure with a successor); enrolment counts are suppressed or missing for small schools. Public domain, open download of zipped CSV per component and year from the CCD Data File Tool; whether the tool's links are scriptable is to check.
- Priority: gap + (education thin), use case 0 (ours), source + (NCES documentation), shape + (about 100,000 schools a year, 6-7 tables), risk - (status-code drift and partial last years).
