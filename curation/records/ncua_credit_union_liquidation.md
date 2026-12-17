---
unique_name: ncua_credit_union_liquidation
name: NCUA Credit Union Call Report quarterly data (FOICU and FS220 schedules)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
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
domain: finance
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://ncua.gov/analysis/credit-union-corporate-call-report-data/quarterly-data
- https://ncua.gov/support-services/conservatorships-liquidations
- https://ncua.gov/analysis/chartering-mergers/merger-activity-insurance-report
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the credit-union twin of `fdic_ffiec_bank_failure`: NCUA's quarterly 5300 Call Report files since March 1994 (about 20 tables per quarter, joined on the charter number) and NCUA's list of involuntary liquidations, assisted mergers and conservatorships as the label; the label is a separate web list (280 actions) to match to charters, and failures are few (about 2 to 18 a year since 2015).
- Source: National Credit Union Administration, "Quarterly Data" (read 2026-12-17): one ZIP per quarter from QCR199403 to 2026, comma-delimited text "suitable for importing into a database"; tables with their first quarter: FOICU and FOICUDES (Jun-88, the credit union's directory row), FS220 and FS220A-D (Jun-90, the financial schedules), FS220G-N (2009-2019), FS220P-S (2022-2024), Credit Union Branch Information (Sep-10), ATM Locations (Dec-12), TradeNames, AcctDesc (account dictionary with an Active/Inactive status); retired: FS220CUSO, FS220E, Grants. Label: "Conservatorships & Liquidations" page, 280 actions over 3 pages (page 1: 2015-2026, types Involuntary Liquidation, Merger With NCUA Assistance, Conservatorship; filter back to 1970), listed by name and location, not by charter number; NCUA's merger reports add completed mergers. Tables the task needs: FOICU (entity per quarter) 1:n quarterly FS220 schedules (the history, 5-15 tables depending on the year), 1:n branches, n:1 AcctDesc (lookup), plus the action list (label): about 8 of 20 tables used, the schedules one-to-many over quarters, the rest lookups; join on the charter number and cycle date (field names unverified). Entity: a credit union at a quarter, about 4,300 active now (21,000 charters ever per the scout, unverified).
- Use case: NCUA examiners and its insurance fund (NCUSIF) monitor credit unions off-site between exams (CAMELS); predicting liquidation or assisted merger within four quarters from the call report is the supervisor's early-warning task, as for banks (`fdic_ffiec_bank_failure`). Fit approximate (NCUA's own models are not public). Collection `Samples: Over Time` (quarters), `Time: Dated` (cycle date, action date), `Target: Fixed Delay` (event within 4 quarters), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same credit unions, [PAN.calendar] shared quarters; open: the windows check, since actions cluster in some years (2015-2018 and 2025-2026 on page 1) and the pre-2015 pages were not read.
- Siblings and duplicates: `fdic_ffiec_bank_failure` (`TBD -> Yes`, priority 3) names this source as an alternative of the same task: other regulator and institutions, so a sibling (PROV-7), not a `Duplicate`; the curator picks one or both. No other NCUA record (grep credit union, NCUA).
- Papers and pages: the quarterly data page, the 5300 Call Report account descriptions (per quarter), the liquidations list; credit-union failure prediction papers exist (not read).
- Metric: none found (NCUA pages), so the fallback `roc_auc` (MET-1); with a few hundred positives over about 1.5M credit-union quarters since 1994 (estimate) a precision-recall metric is a curator's option.
- Risks for /add-dataset: the label is a web list by name and city, to match to charter numbers (manual or fuzzy; renamed and merged credit unions); voluntary mergers of weak credit unions (150-250 a year) hide failures and are not in the action list; a credit union stops filing before liquidation, so lag the features a quarter; schedules change over 30 years (FS220 letters added and retired); FOICU holds current descriptive fields per quarter (fine, as filed). Licence/access: US government data, no licence stated, open ZIP downloads, scripted; the action list is an HTML table (scrape).
- Priority: gap 0, use case + (NCUA's off-site supervision), source + (NCUA's account dictionary per quarter), shape + (30 years of quarterly schedules, several children), risk - (few positives, label matched by name).
