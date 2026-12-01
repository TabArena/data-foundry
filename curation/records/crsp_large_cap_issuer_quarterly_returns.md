---
unique_name: crsp_large_cap_issuer_quarterly_returns
name: CRSP CIZ monthly returns, 1,000 largest US common stocks (2011-2025 rosters)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31491
original_source: Company
year: Unknown
collection_period: 2011-2025
domain: finance
problem_type: Other
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.crsp.org/research/crsp-us-stock-databases/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10; `No Good Target / Scientific Discovery`, SEL-3): CRSP's licensed US stock price and return files, which the paper uses for an in-sample spatial asset-pricing model of quarterly excess returns of the 1,000 largest US stocks (2011-2025); the returns of a security are a price series, and the paper's aim is measurement, not prediction ("This reframes tabular foundation models from black-box predictors into instruments for measuring economic structure", abstract). Its issuer-quarter panel is not released.
- Source: CRSP US Stock Databases (Center for Research in Security Prices; CIZ flat files), licensed, with access through WRDS ("Our historical market data goes deep, tracking thousands of stocks with over 100 years of history", indexes.morningstar.com/research-data-products, where the record's link now redirects). The Zotero item: Gawronsky, "Pretrained Tabular Features and the Measurement of Financial Proximity", arXiv 2611.31491 (2026-11-23), item 50: 54,906 issuer-quarters, a cohort of the 1,000 largest stocks by December 2015 market cap.
- Use case: none predictive; the paper scores peer graphs by the log-likelihood gain of spatial lag and error models of returns, in sample.
- Siblings and duplicates: none (grep crsp, wrds); `us_firm_next_year_earnings_increase` is a firm-year task on licensed vendor data with another target. A cross-sectional return task can be in scope (`numerai_v5_2` is accepted), but CRSP defines none and the paper's panel is not public, so a task would be ours to invent.
- Papers and pages: arXiv 2611.31491 (abstract read; the page has no data statement).
- Metric: not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 50: "[2611.31491] Pretrained Tabular Features and the Measurement of Financial Proximity" (https://arxiv.org/abs/2611.31491).
- CRSP CIZ monthly returns, 1,000 largest US common stocks (2011-2025 rosters): other: spatial lag/error models of quarterly excess returns; panel of 54,906 issuer-quarters (51,782 with factor controls); cohort of 1,000 largest by Dec 2015 market cap; access: restricted (CRSP licence, via WRDS); the paper's use: log-likelihood gain per issuer-quarter of TFM-embedding peer graphs over a Fernandez ratio graph (e.g. +0.0050 nats with market controls); remarks: Licensed; returns modelling (finance, close to forecasting); derived panel not released.
