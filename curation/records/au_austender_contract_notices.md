---
unique_name: au_austender_contract_notices
name: AusTender contract notices
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Features: Revised Later'
original_source: GOV Website
original_data_state: One Table
source_links:
- https://data.gov.au/data/dataset/austender-contract-notice-export
- https://data.gov.au/data/dataset/historical-australian-government-contract-data
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: AusTender's contract notices are one flat table (weekly exports and yearly files of contracts with their amendments as further rows), not a database of 3 or more tables, and neither proposed target (a later amendment or value increase, a limited-tender award) is a task with a clear decision.
- Source: Australian Government Department of Finance, "AusTender Contract Notice Export", data.gov.au (CC BY 3.0 Australia; metadata modified 2023-08-11): "an export file containing contract notice data for all Australian Government agencies who report procurement on AusTender published over a one week period ... Contract Notice Export files remain available on AusTender for a period of eighteen (18) months"; "Data may change over time as agencies undertake data quality assurance processes or as contract information is varied". The related "Historical Australian Government Contract Data" (1999 to 2020, GaPS to 2006-07, AusTender from 1 July 2007) has yearly CSV and xlsx files (e.g. "AusTender CNs published up to 30 August 2019", 272 MB), a Data Dictionary and an OCDS API. The procurement-method labels changed on 1 July 2012 (Open, Select, Direct became Open Tender, Prequalified Tender, Limited Tender).
- Tables and joins: one table of contract notices (agency, supplier and ABN, UNSPSC category, procurement method, value, dates, parent CN id for amendments) plus the UNSPSC code list: the task needs fewer than 3 tables; an agency's or supplier's history is a self-join, and the OCDS API's parties and amendments are nested parts of one notice. Entity: the contract notice, 450,000+ per the scout (not counted). `original_data_state` corrected to `One Table`.
- Use case: none clear. An amendment that raises the value is known only after award (a cost-overrun proxy, written by the scout); the procurement method is the agency's own choice at award, so predicting it reads a decision rather than informing one. Collection `Samples: Over Time`, `Time: Dated` (publish and contract dates), `Entities: Recur` (agencies, suppliers), `Features: Revised Later` (values change as contracts are varied); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] cases after the data; open: the target.
- Siblings and duplicates: none of AusTender (grep). Procurement family: `ted_public_procurement_single_bid`, `worldbank_ipf_contract_awards`, `eu_opentender_single_bidding`. External collections: none found.
- Papers and pages: the data.gov.au pages; the AusTender data dictionary (not opened).
- Metric: none found, so the fallback (MET-1).
- Risks for /add-dataset: no target with a decision (USE-1, USE-2); values and amendments revised after the fact (LEAK-10); method labels recoded in 2012. Open download, CC BY 3.0 AU.
- Priority: gap 0, use case 0 (no decision), source + (Department of Finance, data dictionary), shape 0 (one table, fewer than 3 tables), risk - (no clear target).
