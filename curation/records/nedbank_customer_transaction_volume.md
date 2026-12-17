---
unique_name: nedbank_customer_transaction_volume
name: Nedbank Transaction Volume Forecasting Challenge (Zindi)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: One Moment'
- 'Target: Fixed Delay'
original_source: Zindi
year: '2026'
collection_period: Dec 2012 - Jan 2016
domain: finance
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://zindi.africa/competitions/nedbank-transaction-volume-forecasting-challenge
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: a real bank's customer base with 34 months of transactions, monthly financials and demographics (4 tables), but the target is each customer's transaction count over the next quarter at one shared cut-off, a forecasting-like task that the naive-profile test must clear, and the rules ask to delete the data 30 days after the close.
- Source: Nedbank via Zindi, "Nedbank Transaction Volume Forecasting Challenge", 3 Apr - 3 May 2026 (page read; it also shows "Completed (8 months ago)", which conflicts). As published (page: "nearly 12,000 Nedbank customers", "up to 34 months of transaction history", monthly financial snapshots, cleaned demographics; file names and counts from the scout, not seen on the page): `Train.csv` (8,360 customers, `UniqueID`, `next_3m_txn_count`), `Test.csv` (3,584), transactions (about 18M rows, Dec 2012 - Oct 2015), financials (about 372k customer-months, Dec 2013 - Oct 2015), demographics (11,944). Joins: customer 1:N transactions and 1:N monthly financials on `UniqueID` (histories to aggregate), 1:1 demographics. 4 tables; entity the customer, 8,360 labelled rows; the merge is non-trivial.
- Use case: "how many transactions will a given customer make in the next three months?" (page); the decision is not named (capacity, engagement or product targeting are readings of ours); fit approximate. Collection: every customer read at one cut-off, end of October 2015 (`Samples: One Moment`), the count over Nov 2015 - Jan 2016 (`Target: Fixed Delay`); type `Database Snapshot` (a customer base read at one date, with dated child histories).
- Split: leaf [L-FORCED.random] (Random · `ForcedIIDFromTemporal`) because the whole population is scored at one date ([DB.meets]), one reference date gives no order ([ORDER.order] no), nothing measurable over one period ([FORCED.test]), no reason given ([FORCED.reason] no), one row per customer ([FORCED.groups] no); open: whether earlier cut-offs rebuilt from the 34-month history (a target counted the same way at, say, Jul 2015) would be an acceptable task change, which gives windows (our construction, a person's call).
- Siblings and duplicates: none in `curation/records/` (grep nedbank). External collections: none.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: the Zindi page (Overview, Rules).
- Metric: RMSLE (page: RMSE on `log1p` predictions), the leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: SEL-10 / SEL-11: the source calls it forecasting and the target is the next value of each customer's count series; it stays in scope only if a model on the features clearly beats each customer's naive profile (TP-10), and the brief notes that a per-entity next-N-months target is not series forecasting by name alone; one holiday-season window only. Licence/access: the page states "CC-BY SA 4.0" but the rules require deleting the data within 30 days of the close and ban de-anonymisation; Zindi sign-in plus a separate Nedbank portal registration (prize eligibility needs South African residence, joining may not); conflicting terms for a curator to check (EV-4: no reason for a verdict).
- Priority: gap 0 (finance, regression), use case 0 (no decision named), source + (Nedbank, Zindi page), shape + (11,944 customers, 4 tables, dated histories), risk - (forecasting-like target, one cut-off).
