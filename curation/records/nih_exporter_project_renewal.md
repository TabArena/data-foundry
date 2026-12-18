---
unique_name: nih_exporter_project_renewal
name: NIH ExPORTER / RePORTER project files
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
- 'Entities: Recur'
- 'Target: Varying Delay'
original_source: GOV Website
year: '2010'
collection_period: 1985-2026
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://reporter.nih.gov/exporter
- https://report.nih.gov/node/538
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: NIH ExPORTER, yearly and weekly CSV files of every funded NIH project since FY1985 with publications, patents and clinical studies linked to them; a renewal label (a funded competing renewal of a core project) can be built by rule, but only funded applications are public, so "not renewed" mixes "not applied" and "rejected", and no source names a decision the prediction serves.
- Source: US NIH, RePORTER ExPORTER (launched February 2010, NIH Extramural Nexus "ExPORTER Now Available"); files: Projects (one row per funded application and fiscal year: application id, core project number, activity code, application type 1 new / 2 competing renewal / 5 non-competing, IC, study section, PI ids, organisation, award amount, project start/end), Abstracts, Publications (PMID, journal, year), Link tables (PMID to core project number), Patents, Clinical Studies; data dictionary at report.nih.gov/node/538 (not opened; the exporter page did not render for an automated read). Tables the task needs and joins: projects (entity: a core project at the end of its project period) 1-N earlier project-years, 1-N link table N-1 publications (publications so far), 1-N patents, 1-N clinical studies: 5 tables, non-trivial history aggregates (output and funding history of the project and of its PI). Entity rows: core projects reaching the end of a period, order of 100,000s since 1985 (not counted).
- Use case: the scouts' reading, funder portfolio analytics; NIH decides renewals by peer review, and a PI decides whether to apply; neither uses such a prediction by any source read; fit: a reading. Collection: projects dated by fiscal year and budget dates; core projects and PIs recur; the renewal appears one or more years after the period ends; type Panel Data.
- Split: leaf [L-ORDER.windows] (Temporal, by the fiscal year the project period ends) because the use case predicts after the data for the same kind of projects [PAN.when] → same and new units → shared fiscal years [PAN.calendar]; open: the use case, and whether unfunded renewals can be told from non-applications (they cannot in public data).
- Siblings and duplicates: none for NIH (grep exporter, reporter.nih); `hrsa_bhw_awarded_grants`, `imls_discretionary_grants` (both `TBD -> 2nd Tier`, award amounts set by the funder, no decision predicted) are the precedent for grant registers.
- Better data: none (ExPORTER is the source; the RePORTER API serves the same).
- Papers and pages: ExPORTER page and data dictionary; NIH's own renewal analyses (Rock Talk / Extramural Nexus) are descriptive and use internal application data.
- Metric: none found, so the fallback.
- Risks for /add-dataset: label built by us from later application types (type 2 of the same core project), censored for recent projects; selection to funded applications only (Selection Bias); publication counts in the link table must be cut at the prediction date (publications citing the grant appear years later, LEAK checks); abstracts are text (SEL-12). Licence/access: US government work, public domain; open CSV zips per fiscal year, scripted.
- Priority: gap 0, use case 0 (a reading), source + (NIH data dictionary), shape + (5 tables, histories), risk - (target ours, funded-only selection).
