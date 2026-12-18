---
unique_name: eu_paris_mou_ship_inspections
name: Paris MoU port state control inspections
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Website
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://parismou.org/2023/10/increased-availability-paris-mou-data
- https://parismou.org/datasharing-public/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the Paris MoU's port State control inspections in bulk (XML, by account): each inspection with the ship, its company, its certificates, its deficiencies and any detention; whether an inspected ship is detained, from its particulars and its earlier inspections, is the decision the MoU's own risk-based targeting serves; access needs an account and the published Ship Risk Profile is a rule baseline to beat.
- Source: Paris Memorandum of Understanding on Port State Control, "Increased availability to Paris MoU Data" (4 October 2021, archived copy of the record's link, which now returns 404) and the "Datasharing Public" page (read 2026-12-17): "the Paris MoU has now developed the ability to share data in bulk (XML format) ... Once you've received an account for the page, you'll have full access to the inspection results"; an application form (name, organisation, type, incl. "Student / University"); terms: no liability for errors, no support, accounts retractable "if the use of an account is evaluated as impairing the data sharing system"; no redistribution clause stated. The publisher's "XML import example in Excel DS v2" (downloaded 2026-12-17) shows 1,005 example rows of 48 fields from 2020 and a "Table suggestion" sheet: "it is advisable to split the data into separate tables ... because certain items exhibit a one-to-many relationship".
- Tables and joins: per the publisher's table suggestion, the inspection 1:1 (id, reporting authority, port, first and final visit dates, inspection type, IMO, ship name, flag, ship type, keel date, call sign and gross tonnage each with an effect date, company and charterer, detention type and duration), class certificates 1:n, statutory certificates 1:n (issuing and surveying authority, issue, expiry and last-survey dates), deficiencies 1:n (defective item code, nature of defect, ground for detention, RO-related, accidental damage): 4 tables, plus the ship's earlier inspections by IMO. Entity: the inspection, about 17,000-18,000 a year per the scout (the MoU's annual reports, not opened). Merge non-trivial: certificate lists and each ship's prior inspections, deficiencies and detentions to aggregate.
- Use case: a port State authority choosing which arriving ships to inspect and how deeply, as the MoU's selection scheme does with its Ship Risk Profile (ship type, age, flag, recognised organisation and company performance, deficiencies and detentions in the last 36 months); the prediction (detention at an inspection) fits the actor's decision, though the decision to inspect itself is made before the inspected rows exist; fit approximate (selected ships only). Collection `Samples: Over Time`, `Time: Dated` (visit dates), `Entities: Recur` (ships by IMO, companies); detention is decided at the inspection, so no target tag; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] cases after the data (later inspections), windows on the first-visit date; open: the years the bulk download covers (the example is from 2020; the scout says 2021 on).
- Siblings and duplicates: none (grep Paris MoU, port State control, THETIS); `fmcsa_carrier_crash_involvement` (AI `TBD -> Yes`, priority 4) is the road analogue (inspections and violations of carriers). External collections: none found.
- Papers and pages: the MoU's selection scheme and Ship Risk Calculator pages; a literature on PSC detention prediction from inspection records exists (Tokyo MoU and Paris MoU data; not read this round).
- Metric: none found (MoU pages), so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: the inspection's own deficiencies, ground-for-detention flags and detention fields are the outcome (LEAK-10); ships are selected by the risk profile (inspection selection, `Selection Bias` to weigh; no marker where every dataset of the task has it); the Ship Risk Profile is a published rule to test as a baseline (TP-4); companies are named (organisations, not persons). **How the data is fetched:** an account by application form, granted at the MoU's discretion; then bulk XML by download or automated access, so `blocked on data` until an account is held.
- Priority: gap 0, use case + (the MoU's own targeting decision, named by the source), source + (the publisher's field list and table design), shape + (thousands of inspections a year, 4 tables plus ship histories), risk - (account-gated access, a rule baseline, selection by risk).
