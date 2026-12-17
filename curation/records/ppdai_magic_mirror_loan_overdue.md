---
unique_name: ppdai_magic_mirror_loan_overdue
name: PPDai Magic Mirror risk control competition
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
original_source: Other
year: '2016'
collection_period: Unknown
domain: finance
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://ai.ppdai.com/resource/pdf/%E9%AD%94%E9%95%9C%E6%9D%AF%E9%A3%8E%E6%8E%A7%E7%AE%97%E6%B3%95%E5%A4%A7%E8%B5%9B.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: real funded loans of a Chinese P2P lender with a 6-month overdue label and two behaviour logs per borrower (exactly 3 tables), a direct lending use case; the data's official download could not be found.
- Source: PPDai (Paipaidai), "Magic Mirror Cup" (魔镜杯) risk-control algorithm contest, 2016, hosted on Kesci; PPDai's model-description PDF (the record's link, timed out from here) and the winners' documents on ai.ppdai.com. As published (write-ups and solution code; not read from the files): `PPD_Training_Master` (one row per funded loan, key `Idx`, 200+ desensitised fields: `UserInfo_*`, `Education_Info*`, `WeblogInfo_*`, `SocialNetwork_*`, `ThirdParty_Info_*`, the listing date `ListingInfo`, `target`), `PPD_LogInfo` (login and operation events per `Idx` with dates), `PPD_Userupdate_Info` (profile-change events per `Idx` with dates); GBK-encoded CSVs. Round 1: 30,000 labelled loans and 20,000 unlabelled test loans; the final round's documents mention 79,999 training and 10,000 test loans. Joins: master 1:N LogInfo and 1:N Userupdate_Info on `Idx` (event histories to aggregate, cut at `ListingInfo`). 3 tables; entity the loan, 30,000 labelled rows (round 1); the merge is non-trivial.
- Use case: the lender scores a funded loan for the risk that it goes overdue within the next 6 months (contest text, quoted in the write-ups: predict the loan's overdue rate within 6 months); fit direct. Collection: loans listed over a period with a date per row (`Samples: Over Time`, `Time: Dated`), the label after 6 months (`Target: Fixed Delay`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on `ListingInfo`, gap of 6 months by the gap rules) because new loans after the data ([LOG.meets]) and a recorded listing date ([ORDER.order] yes); open: the span of `ListingInfo` and whether the final round's labelled rows widen it.
- Siblings and duplicates: none in `curation/records/` (grep ppdai, paipaidai, magic mirror); the figshare "PPDaiData" file (55,596 rows, 29 features) is another, one-table release, not this one. External collections: none found.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: PPDai's contest PDFs (model description, winners "不得仰视本王", "全民狙击", "TNT"); github.com/wepe/PPD_RiskControlCompetition (bronze solution); CSDN write-ups.
- Metric: AUC (contest documents and write-ups), the leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: **how the data is fetched**: no official download found (the Kesci page of 2016 and ai.ppdai.com are the only first-party traces; copies circulate on blogs and cloud drives of unknown licence), so this may come back as `blocked on data`; log and update events after `ListingInfo` must be dropped (LEAK, as-of); the test labels were never released, so only the 30,000 (or 79,999) labelled loans count; heavy missingness in `WeblogInfo_*`. Licence/access: none stated; contest registration at the time.
- Priority: gap 0 (finance, binary), use case + (lender, 6-month overdue at funding), source + (PPDai's contest documents), shape + (30,000 loans, 200+ fields, two dated logs), risk - (data access unknown).
