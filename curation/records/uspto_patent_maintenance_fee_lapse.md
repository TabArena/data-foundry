---
unique_name: uspto_patent_maintenance_fee_lapse
name: USPTO Patent Maintenance Fee Events + PatentsView granted-patent tables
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
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: technology & internet
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://catalog.data.gov/dataset/patent-grant-maintenance-fee-events-september-1-1981-present-7d26f
- https://patentsview.org
- https://data.uspto.gov/support/transition-guide/patentsview
- https://developer.uspto.gov/product/patent-maintenance-fee-events-and-description-files
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: whether a granted US patent lapses for non-payment at its next maintenance window (3.5, 7.5 or 11.5 years after grant), from its PatentsView record (claims, classes, assignee, inventors, citations made and received so far) and the fee events; the label is a dated event in USPTO's weekly cumulative fee file, the windows are fixed, and patent renewal is the classic value proxy (Pakes and Schankerman), but this is the same entity as `patentsview_patent_forward_citations` with another target.
- Source: USPTO, Patent Grant Maintenance Fee Events (September 1, 1981 to present), weekly cumulative file with a data dictionary and an event description file (`MaintFeeEventsDesc`); fields (catalog descriptions, not opened): patent number, application number, small entity flag (Y small, M micro, N large), filing date, grant date, event entry date, event code (payment codes per window and entity size; expiration for non-payment, recalled as `EXP.`, and reinstatement, not verified). PatentsView granted-patent tables (moved to the USPTO Open Data Portal bulk directory on 2026-03-20, per the sibling record): `g_patent`, `g_application`, `g_assignee_disambiguated`, `g_inventor_disambiguated`, `g_cpc_current`, `g_us_patent_citation`, claims and others (about 20, count unverified). Tables the task needs, on patent number: patent (entity) 1:n fee events (label and earlier payments), 1:n citations made, 1:n citations received before the window (cut), 1:n CPC, 1:n assignees with their portfolio history, 1:n inventors, 1:1 application: 6-7 tables, 4-5 one-to-many children. Entity: patent at a fee window, several million granted patents x 3 windows (unverified). Merge non-trivial (citations up to the window, the assignee's earlier renewal behaviour).
- Use case: a patent owner's portfolio manager or an IP-valuation service deciding which patents to keep paying for, or the USPTO forecasting maintenance-fee renewal rates for its fee income (its budget documents do this at the aggregate); a reading for the patent-level task; fit approximate. Collection `Samples: Over Time` (grant dates), `Time: Dated` (fee due windows, event dates), `Target: Fixed Delay` (the window plus the 6-month grace period), `Entities: Recur` (assignees across patents; one patent at up to three windows); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] later patents at their windows (time key: the window's due date); open: one row per patent and window or the first window only (a patent's three windows share it), and grouping by assignee (large portfolios pruned by policy).
- Siblings and duplicates: `patentsview_patent_forward_citations` (`TBD -> 2nd Tier`, 2: same entity and tables, target forward citations in 5 years; here citations to the window are an input); `uspto_patex_grant_outcome` (applications before grant). Not a duplicate (another target), but the curator may want one patent-level task only.
- Better data: quick look only: none found (EPO renewal data in PATSTAT is licensed).
- Papers and pages: Pakes and Schankerman (1984), Bessen (2008, "The value of U.S. patents by owner and patent characteristics", renewal-based); the catalog entry and USPTO developer page (fee file documentation not opened).
- Metric: none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: confirm the expiration and reinstatement codes in the event description file; patents that expire earlier (terminal disclaimers, earlier lapse) drop out of later windows; small-entity status can change (from the fee events dated before the window only); citations received after the window and reassignments recorded later leak (cut by date, LEAK-10); assignee disambiguation is PatentsView's (revised by release). Public data (PatentsView CC BY 4.0 per its site, unverified; USPTO terms); open bulk downloads, a script can fetch them.
- Priority: gap 0, use case 0 (a reading), source + (USPTO and PatentsView documentation), shape + (millions of patent windows, citation histories), risk - (overlap with the PatentsView citation task; codes unverified).
