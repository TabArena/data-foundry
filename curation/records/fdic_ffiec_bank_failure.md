---
unique_name: fdic_ffiec_bank_failure
name: FDIC BankFind (institutions, history, financials, SOD, failures) plus FFIEC Call Report schedules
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
domain: finance
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://api.fdic.gov/banks/docs/
- https://cdr.ffiec.gov/public/PWS/DownloadBulkData.aspx
- https://banks.data.fdic.gov/bankfind-suite/failures
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: failure of an FDIC-insured institution within the next four quarters from its quarterly financials, structure-change history and branch footprint; the FDIC's own API serves the panel (27,839 institutions, 1,687,023 institution-quarter financial rows) and the label (597 failures 2000-2026, 4,120 since 1934), checked 2026-12-17; off-site early-warning models on Call Reports are what supervisors run, but failures cluster in 2008-2012.
- Source: FDIC BankFind Suite API (api.fdic.gov/banks, no key needed) with 8 datasets: institutions, locations, history (structure-change events), summary, failures, sod, financials (RIS view of the Call Report), demographics; FFIEC CDR bulk Call Reports (single period, tab-delimited or XBRL, one file per schedule) and UBPR ratios as the wider source of the same reports. Counts via the API (2026-12-17): `institutions` 27,839, `history` 586,184 events, `financials` 1,687,023 rows, `failures` 4,120 (597 with `FAILYR` 2000-2026; fields `CERT`, `FAILDATE`, `RESTYPE` failure/assistance, `QBFASSET`, `COST`). Tables the task needs, on `CERT` (FFIEC: `IDRSSD`): institutions (entity, 1 row per charter) 1:n financials (quarterly), 1:n history (dated mergers, charter changes, relocations), 1:n locations and 1:n sod (annual branch deposits), failures (label), n:1 demographics (county): 6 of 8 FDIC datasets used, 4 one-to-many children; with FFIEC schedules (RC, RI, RC-C, RC-N, RC-R ...) many more column groups of the same reports (schedule count unverified). Entity: institution-quarter, ~4,500 active institutions a quarter now (8,000+ before 2008). Merge non-trivial (lagged financial histories, branch growth, structure events).
- Use case: the FDIC and other supervisors run off-site models on Call Reports to flag banks for examination (the FDIC's SCOR model, Collier et al., FDIC Banking Review 2003; the Fed's SEER), and depositors or analysts screen banks; fit direct for the supervisor's off-site review. Collection `Samples: Over Time` (quarters), `Time: Dated` (`REPDTE`, `FAILDATE`), `Target: Fixed Delay` (failure within 4 quarters of the report), `Entities: Recur` (each bank every quarter), `Features: Revised Later` (Call Reports are amended; the API serves current values); type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after, [PAN.units] the same banks, [PAN.calendar] shared quarters; open: the windows check, since failures are 2008-2012 almost only (since 2000: few in 2000-2007, ~500 in 2008-2014, a handful since) so later test windows have nearly no positives; the curator may take the 1985-1995 wave too (FDIC financials reach back further; not checked), or a whole-crisis grouped design.
- Siblings and duplicates: `fdic_community_banking` (`TBD -> 2nd Tier`, 1: loan-to-asset ratio, one table) and `fdic_summary_of_deposits` (`TBD -> 2nd Tier`, 2: deposits): same source, other targets, one table each; this one uses 6 tables and a real outcome. `american_companies_bankruptcy`, `polish_companies_bankruptcy` are firm-failure tasks of other sources.
- Better data: no better data; an alternative of the same task: NCUA credit-union Call Report quarterly data (https://ncua.gov/analysis/credit-union-corporate-call-report-data/quarterly-data, 1994 on, FOICU and FS220 schedules, branches, ~4,500 credit unions now, about 21,000 charters ever per the scout; liquidations or involuntary mergers derived from charter disappearance and NCUA's liquidation list, not verified); no record; the curator picks one or both.
- Papers and pages: the API docs; Cole and White (1995), Collier et al. (2003) on off-site failure models (not read).
- Metric: none found for a public benchmark, so the fallback `roc_auc` (MET-1); with 597 positives over roughly 600k institution-quarters since 2000 (estimate) a precision-recall metric is a curator's option.
- Risks for /add-dataset: failures cluster in one crisis (the windows above); assisted mergers and supervisory mergers of weak banks hide failures (`history` change codes; `RESTYPE` assistance vs failure); the last quarters before failure may be missing (no report filed) so take a lag of one quarter; `financials` carries ratios derived from the same report (fine) and the API serves amended values (Features: Revised Later); holding-company links (`RSSDHCR`) group banks. US government data, no licence stated, open API without key (script-friendly); FFIEC bulk downloads are a web form (manual or scripted POST).
- Priority: gap 0, use case + (supervisors' off-site models), source + (FDIC API definitions), shape + (1.7M institution-quarters, several children), risk - (crisis-clustered positives).
