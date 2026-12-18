---
unique_name: bts_form41_carrier_quarter_exit
name: BTS airline financial and traffic Form 41 (P-1.2, P-5.2, P-6, B-1, B-43, P-10) with T-100 and On-Time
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
domain: business & marketing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.transtats.bts.gov/tables.asp?qo_vq=EGI
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: BTS Form 41 financial schedules (12 tables) plus T-100 traffic give a carrier-quarter panel, but the reporting carriers number in the low hundreds and "exit within 4 quarters" mixes bankruptcies, mergers and carriers dropping below the reporting threshold, a rare and ambiguous target of our own.
- Source: US DOT Bureau of Transportation Statistics, TranStats "Air Carrier Financial Reports (Form 41 Financial Data)" (tables page read 2026-12-17; the record's original link, QO_VQ=EGD, is the T-100 traffic summary database, corrected to EGI): 12 tables: B-1 (quarterly balance sheet, carriers with $20M+ revenue), B-1.1 (semi-annual, smaller carriers), B-43 (annual airframe and engine inventory), P-1(a) (monthly employees), P-1.1, P-1.2 (quarterly profit and loss), P-10 (annual employees by labour category), P-12(a) (monthly fuel cost and gallons, since 2000), P-5.1, P-5.2, P-6, P-7 (operating expenses). Sign convention changed before 2006-10-18 (page). Tables the task needs: about 6 of 12 (B-1, P-1.2, P-6/P-7, P-12(a), P-10, B-43) plus T-100 segments or On-Time from other BTS databases; each is a carrier-period schedule (fixed line items, one row per carrier and quarter or month; B-43 one row per aircraft); history = the carrier's earlier quarters; T-100 route rows are a one-to-many child per carrier-month. Entity: the carrier-quarter; carrier count not stated (count unverified; the scout's ~120 reporting carriers is a guess).
- Use case: none named; lenders, lessors and DOT consumer protection are the scout's actors. Fit approximate. Collection: quarterly and monthly filings under 14 CFR 241; type `Panel Data`.
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, same units, shared calendar: windows on the quarter); open: whether enough exits fall in each window (TP-9).
- Siblings and duplicates: `bts_t100_domestic_segment` (`TBD -> Yes`, route-month passengers) and the BTS on-time records (`airlines`, `airlines_depdelay_10m`) use other tables and targets; no Form 41 financial record (grep form 41). External collections: none found.
- Papers and pages: TranStats tables page; airline bankruptcy prediction papers exist on public-company financials (not read).
- Metric: none found; fallback `roc_auc` (MET-1).
- Risks for /add-dataset: the target is ours (stops reporting / files for bankruptcy) and must separate failure from merger and threshold changes (USE-5); a few dozen exits over 30 years (Too Small, TP-5/TP-9); carriers renamed or merged under new codes; the 2006 sign change. Licence/access: US government work, public domain; open TranStats downloads (one table and period per request, scripted with care).
- Priority: gap 0, use case 0 (none named), source + (BTS table profiles), shape 0 (few carriers, rare exits), risk - (rare, mixed target).
