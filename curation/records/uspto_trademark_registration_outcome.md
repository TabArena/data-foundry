---
unique_name: uspto_trademark_registration_outcome
name: USPTO Trademark Case Files Dataset (applications and prosecution history)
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
domain: business & marketing
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1111/jems.12035
- https://www.uspto.gov/ip-policy/economic-research/research-datasets/trademark-case-files-dataset
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: registered against abandoned for a US trademark application, predicted at filing (or at the first office action) from the mark, owner, attorney, classes and goods text, with the owner's and attorney's earlier applications as history; USPTO's research dataset has 15 tables over 12.7 million applications, but the label's own events sit in the `event` table and must be cut by date.
- Source: USPTO Office of the Chief Economist, Trademark Case Files Dataset (Graham, Hancock, Marco and Myers, "The USPTO Trademark Case Files Dataset: Descriptions, Lessons, and Insights", J. Econ. Manag. Strategy 2013); page read 2026-12-17: "about 12.7 million trademark applications and registrations", October 1870 to March 2024, full release 2011 and annual updates to 2023 (.csv 4.33 GB), via the Open Data Portal (temporary signed URLs; also the ODP Bulk Data Directory). Tables (15, verified): `case_file`, `correspondent_domrep_attorney`, `event`, `owner`, `owner_name_change`, `classification`, `intl_class`, `us_class`, `statement`, `design_search`, `foreign_app`, `prior_mark`, `madrid_intl_file`, `madrid_event`, `tm_app_daily`, plus event description files. Task: `case_file` (entity, key `serial_no`) 1:n `event` (cut at the prediction date), 1:n `owner`, 1:n `classification`/`intl_class`, 1:n `statement` (goods and services text), 1:1 `correspondent_domrep_attorney`, 1:n `design_search`, 1:n `prior_mark`, 1:n `foreign_app`: 7-9 of 15 used, 6-7 one-to-many children, the event descriptions a lookup. Entity: application, 12.7M in all (a filing window such as 2000-2020 gives a few million). Merge non-trivial (events to a cut, owner's and attorney's prior filings and their outcomes).
- Use case: an applicant's attorney or a brand-clearance service judging at filing whether a mark will register, or the office triaging applications; a reading (the page names research uses only); fit approximate. Collection `Samples: Over Time` (filing dates), `Time: Dated` (filing, event, registration, abandonment dates), `Target: Varying Delay` (registration or abandonment months to years after filing), `Entities: Recur` (owners and attorneys file many applications); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] later applications (time key: filing date; only cases decided by the window's end, or a fixed horizon with pending as negative); open: whether to group by owner (big filers in train and test).
- Siblings and duplicates: none (grep trademark); `uspto_patex_grant_outcome` is the patent twin (another office and entity).
- Better data: quick look only: none found (EUIPO open data is the obvious EU twin; not checked).
- Papers and pages: the JEMS 2013 paper (and the 2018 documentation update), the schema and variable-table PDFs (not opened).
- Metric: none found (page, documentation list), so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: status fields in `case_file` (status code, registration date, abandonment date, renewal and cancellation fields) are the outcome and must not be features; `event` rows after the prediction date (office actions, publication, opposition) leak (LEAK-10); renewals and cancellations are a later, separate outcome (registered then cancelled is still registered at the first decision); intent-to-use filings abandon for lack of use, a different mechanism (a feature or a stratum); owner names and addresses are business data, natural-person owners are dropped. No licence stated on the page (USPTO terms of use, cite the documentation); download links are signed URLs from the ODP page (a script may need the ODP API or the bulk directory).
- Priority: gap 0, use case 0 (a reading), source + (OCE paper and schema), shape + (millions, 6-7 children), risk - (outcome events in `event` and status fields in `case_file`).
