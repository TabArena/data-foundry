---
unique_name: sec_fsds_company_filings
name: SEC financial statement data sets
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target (yet)
tags:
- AI-Filled (Verify)
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `No` (`No Good Target (yet)`, SEL-3): a raw XBRL fact store with no target and no task.
- Source: SEC Division of Economic and Risk Analysis, Financial Statement Data Sets (quarterly since 2009): `sub` (one row per filing) 1-N `num` (numeric facts), with `tag` and `pre` as lookups; effectively a long fact table to pivot plus lookups. The SEC describes them as numeric information "extracted from corporate financial reports ... presented in a flattened format to help users analyze and compare corporate disclosure information over time and across registrants", "not a substitute for such filings" (https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets).
- Use case: none named by the source; any target (distress, restatement, earnings direction) would be ours or need an outside label.
- Siblings and duplicates: `sec_companyfacts_xbrl_fields` (`No`, `No Good Target (yet)`) holds the same XBRL facts served by API; the one task built on these facts, the next-year earnings increase, is `us_firm_next_year_earnings_increase`, for which these files are a public rebuild route.
- Reject check (2026-12-17): stands; `Duplicate` of `sec_companyfacts_xbrl_fields` would also fit.
