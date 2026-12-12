---
unique_name: sec_companyfacts_xbrl_fields
name: SEC CompanyFacts (XBRL financial statement fields)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target (yet)
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Features: Revised Later'
collections:
- https://arxiv.org/abs/2611.31491
original_source: GOV Website
year: Unknown
collection_period: Unknown
domain: finance
problem_type: Other
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.sec.gov/edgar/sec-api-documentation
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target (yet)`, SEL-3): the SEC's public API and nightly bulk file of every filer's XBRL financial-statement facts, a raw source of features with no target and no task of its own; the Zotero paper uses the fields as encoder inputs. A task built on it is its own record (`american_companies_bankruptcy`, `corporate_issuer_credit_rating`).
- Source: SEC EDGAR APIs (www.sec.gov/edgar/sec-api-documentation): data.sec.gov "was created to host RESTful data APIs delivering JSON-formatted data to external customers"; the companyfacts API "returns all the company concepts data for a company into a single API call"; companyfacts.zip "contains all the data from the XBRL Frame API and the XBRL Company Facts API", republished nightly; no key needed.
- Use case: none of its own; the facts are inputs to tasks defined elsewhere.
- Siblings and duplicates: `american_companies_bankruptcy` (`Yes`) and `corporate_issuer_credit_rating` build tasks on SEC filings, and `us_firm_next_year_earnings_increase` names CompanyFacts as a public route to its firm-years; none is this record's duplicate.
- Papers and pages: arXiv 2611.31491 (item 50) as a user.
- Metric: not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 50: "[2611.31491] Pretrained Tabular Features and the Measurement of Financial Proximity" (https://arxiv.org/abs/2611.31491).
- SEC CompanyFacts (XBRL financial statement fields): inputs only (standard-taxonomy fields reported for >= 10% of issuer-quarters; four ratios with ten annual slots); no target; access: open; the paper's use: encoder inputs for the peer graphs; related records: `corporate_issuer_credit_rating`, `american_companies_bankruptcy` (related only (other records built on SEC XBRL/EDGAR statements); american_companies_bankruptcy 'Yes'); remarks: A raw public source, not a task by itself.
