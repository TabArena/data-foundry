---
unique_name: nih_exporter_publication_outcome
name: NIH ExPORTER (projects, abstracts, publications, patents, clinical studies, link tables)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://reporter.nih.gov/exporter
- https://report.nih.gov/node/538
- https://catalog.data.gov/dataset/nih-research-portfolio-online-reporting-tools-expenditures-and-results-reporter
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: NIH ExPORTER, the same source and entity as `nih_exporter_project_renewal` with another target built by rule: whether a funded project is later cited by a patent or linked to a clinical study within five years; the files support the label (patents and clinical studies citing NIH projects ship as their own files), but no source names a decision it serves, and links appear years after funding.
- Source: US NIH, RePORTER ExPORTER (bulk CSV, yearly and weekly snapshots; data.gov and ICPSR entries read 2026-12-17; the ExPORTER page did not render for an automated read): Projects (per funded application and fiscal year: application id, core project number, activity, IC, study section, PI ids, organisation, award amount, project dates), Abstracts (separate for size), Publications ("citing support from projects"), the PMID-to-project link table, Patents and Clinical Studies (projects cited by them; file names not confirmed by the pages read); data dictionary at report.nih.gov/node/538. Tables the task needs, on the core project number: projects (entity: a core project at a cut date) 1:n project-years, 1:n link table n:1 publications (output so far), 1:n patents and 1:n clinical studies (label, and earlier ones as history), PIs' and institutions' earlier projects: 5 to 6 of 6 to 8 file types, 4 one-to-many histories; merge non-trivial. Entity: core projects, about 3M awards since FY1985 per the scout (unverified). Fewer than 10 tables, which this run does not count against it.
- Use case: the scout's reading, a funder's portfolio review (which projects will produce translation); NIH does not decide on a patent or trial prediction by any source read; fit: a reading. Collection: projects dated by fiscal year and budget dates, patents and studies linked later; `Target: Varying Delay` (a link may appear any time after funding; ours fixes 5 years); type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, same and new units, [PAN.calendar] shared fiscal years: windows on the project's start year; open: the use case, and right-censoring of the 5-year window for recent projects.
- Siblings and duplicates: `nih_exporter_project_renewal` (`TBD -> 2nd Tier`, priority 2): same source and entity, other target (renewal); a distinct task (PROV-7), not a `Duplicate`; the curator may keep one NIH task. `hrsa_bhw_awarded_grants`, `imls_discretionary_grants` are other grant registers.
- Papers and pages: ExPORTER page and data dictionary; studies of NIH grants and patents (Li, Azoulay and Sampat, Science 2017, "The applied value of public investments in biomedical research", linking grants to patents; named, not read).
- Metric: none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: label ours and depends on how completely patents and trial records cite NIH grants (government-interest statements, ClinicalTrials.gov funding fields); publications, patents and studies must be cut at the prediction date (they arrive years later, LEAK checks); activity code alone (R01 vs U01, SBIR) likely drives most of it; abstracts are text (SEL-12). Licence/access: US government work, public domain; open CSV zips per fiscal year, scripted.
- Priority: gap 0, use case 0 (a reading), source + (NIH data dictionary), shape + (decades of projects, 4 one-to-many histories), risk - (target ours with a citation-dependent label).
