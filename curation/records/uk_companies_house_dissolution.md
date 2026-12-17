---
unique_name: uk_companies_house_dissolution
name: Companies House accounts and company data
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: One Moment'
- 'Target: Unknown'
- 'Features: Read Later'
original_source: GOV Website
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://download.companieshouse.gov.uk/en_accountsdata.html
- https://download.companieshouse.gov.uk/en_output.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: Companies House's free products are a monthly snapshot of live companies, filed accounts as one iXBRL document per filing, and a PSC snapshot; a dissolution label needs two snapshots that the free products do not archive, and the accounts need parsing, so the task is plausible but the data is far from it.
- Source: Companies House, download.companieshouse.gov.uk (read 2026-12-17). Free Company Data Product: "a downloadable data snapshot containing basic company data of live companies on the register", CSV, "updated within 5 working days of the previous month end" (one file 469 MB). Free Accounts Data Product: "the individual data files (instance documents) of company accounts filed electronically", inline XBRL, XBRL or zipped iXBRL, file names carrying the company number and balance-sheet date; daily files, and from 8 December 2026 "only available for a rolling 7 days", plus a monthly file for the previous month; the historic monthly page returned "Service Unavailable". No licence stated on these pages. A People with Significant Control snapshot (JSON) is a third product (not opened).
- Tables and joins: company snapshot (1 per live company) 1:n accounts filings on company number (balance-sheet figures parsed from iXBRL, one per year) 1:n PSC statements: 3 tables; entity the company, about 5M live companies (scout's figure, not checked). The merge would be non-trivial (financial histories), but the label is missing: dissolved companies leave the live snapshot, so a "dissolved or struck off within N months" target needs an archived earlier snapshot or the Companies House API (free key, rate-limited; company status and filing history per company), which is not a bulk release.
- Use case: a lender or supplier screens a company's failure risk from its filed accounts and ownership; fit approximate; the target and window are ours. Collection `Samples: One Moment` (one month-end read), `Target: Unknown` (no failure field in the free products), `Features: Read Later` (snapshot fields are current); type `Database Snapshot`.
- Split: leaf [L-ORDER.windows] if several month-end snapshots can be had ([DB.meets] a whole population scored at a date, for what happens after it); otherwise the forced step; open: whether any public archive of past snapshots exists.
- Siblings and duplicates: none of Companies House (grep). Task family: `american_companies_bankruptcy` (`Yes`), `polish_companies_bankruptcy` (`No (Retired)`), `fr_sirene_bodacc_company_failure` and `br_receita_cnpj_company_status` (this run). External collections: none found.
- Papers and pages: the two product pages; the Companies House public data API documentation (not opened).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: the label needs archived snapshots or one API call per company (millions; a key and rate limits); iXBRL parsing of small-company accounts (abridged and micro-entity accounts hold few figures); accounts filed late or never are themselves a failure signal (the timing of a filing must be as of the reference date, LEAK-10); the rolling 7-day window for daily accounts files from December 2026. **How the data is fetched:** the snapshots and monthly accounts by script; the label through the API with a registered key, or not at all; a likely `blocked on data` for the label.
- Priority: gap 0, use case 0 (ours), source + (Companies House), shape 0 (no label in the release), risk - (label construction and iXBRL parsing).
