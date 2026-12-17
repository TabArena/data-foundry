---
unique_name: nrc_reactor_plant_quarter_significant_finding
name: 'NRC Reactor Oversight Process: inspection findings, performance indicators, action matrix, scrams'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: industry & manufacturing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.nrc.gov/data/
- https://www.nrc.gov/cdn/data/rango/findings_data.tsv
- https://www.nrc.gov/cdn/data/rango/action_matrix_all.tsv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: about 95 reactor units over ~90 quarters with 492 greater-than-green findings in 25 years; the target is the NRC's own inspection finding, which follows the NRC's inspection effort, the findings file was last updated in May 2023, and the task needs 3 tables of which one is a history.
- Source: US NRC, Operating Reactor Analytics (nrc.gov/data, read 2026-12-17; files previewed): `findings_data.tsv` (21,878 findings, 1998-2023, last modified 2023-05-04; columns procedure, issue date, report number, type NCV/NOV/FIN, cornerstone, cross-cutting aspect, identified by, significance, docket, site, year, quarter; significance Green 21,383, White 317, Greater Than Green 135, Yellow 32, Red 8; 111 docket numbers); `action_matrix_all.tsv` (90 quarterly rows from 2000Q4, one column per unit with its action-matrix column 1-5); a raw performance-indicator dataset (named on data.gov, not opened). Tables the task needs: 3 (findings 1:N per unit, action matrix pivot per unit-quarter, PIs per unit-quarter), joined on docket number and quarter; one dated history, two pivots. Entity: unit-quarter, about 95 units x 90 quarters, ~8,500 rows (my estimate).
- Use case: NRC regions plan inspection effort and supplemental inspections; the Reactor Oversight Process already sets the response from the PIs and findings (the action matrix), so a model would anticipate the NRC's own next finding (fit approximate; partly the inspector predicting their own output). Target: ours (a greater-than-green finding or an action-matrix move in the next quarter(s)). Collection: findings dated by issue date, quarterly PIs and matrix columns; type `Panel Data`.
- Split: leaf [L-ORDER.windows] (later quarters of the same units, shared calendar); open: whether 492 positives over 25 years give three test windows, and the file ending in 2023.
- Siblings and duplicates: none (grep nrc.gov, reactor oversight). External collections: none found.
- Papers and pages: NRC open data page and its data dictionary; no ML paper on these files found in a quick look.
- Metric: none found; fallback `roc_auc` (MET-1).
- Risks for /add-dataset: findings are issued after the inspection quarter they concern (cut by issue date); small entity set (~95 units, few positives, `Too Small` territory for the positives); series-like quarter-over-quarter target (SEL-10 reading, not a reject); stale findings file. Licence/access: US government work, public domain; open TSV, no sign-in; no AI/ML clause.
- Priority: gap 0, use case 0 (the regulator predicting its own finding), source + (NRC data dictionary), shape 0 (95 units, 3 tables, one history), risk - (few positives, stale file).
