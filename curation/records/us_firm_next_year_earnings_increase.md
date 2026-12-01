---
unique_name: us_firm_next_year_earnings_increase
name: Dou & Fu (2026) firm-year financial statement sample (next-year earnings change)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Target: Fixed Delay'
- Panel Data
collections:
- https://arxiv.org/abs/2611.13550
original_source: Other
year: '2026'
collection_period: 2005-2024
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6484841 (DF working paper that built the sample)
- https://doi.org/10.1111/1475-679X.12403 (Chen, Cho, Dou, Lev 2022, JAR; same task and feature design)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 3: a next-year earnings-increase classification on 62,796 US firm-years with a clear analyst use case, not public as supplied but rebuildable.
- Source: Dou and Fu (2026), working paper SSRN 6484841 (not readable here, HTTP 403); used by deHaan and Huang, arXiv 2611.13550 (Nov 2026); as described: 62,796 firm-years with December 31 fiscal year-ends, 26 income-statement items for t, t-1, t-2 and 26 balance-sheet items for t, t-1 (unscaled, $m; EPS in $), target = next-year net income above this year's.
- Use case: an analyst or investor at the release of year t's annual report predicts whether earnings rise in t+1; fit direct; collection: firm-years over 2005-2024, dated by fiscal year, firms recur, the target arrives one fiscal year later; type `Panel Data`.
- Split: leaf L-ORDER.windows (panel data, firms predicted forward by statement year) because the use case predicts the next fiscal year; open: whether the vendor table can be rebuilt, test years 2023-2024 as the paper uses.
- Siblings and duplicates: `us_accounting_fraud_aaer` and `american_companies_bankruptcy` use Compustat-type firm-years for other targets (related only); `sec_companyfacts_xbrl_fields` (not screened) is the public SEC XBRL source a twin of this task could be rebuilt from; external collections: none.
- Better data: a public rebuild of the same task from SEC XBRL filings (record `sec_companyfacts_xbrl_fields`; SEC Financial Statement Data Sets, https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets, quarterly since 2009) would need the target and the lags built by us.
- Papers and pages: arXiv 2611.13550 (TabFM 69.53% pooled AUC, fine-tuned Llama-3.2-3B 67.88%, trees 62.75-63.78%, test years 2023 and 2024); Chen, Cho, Dou and Lev (2022, JAR, doi 10.1111/1475-679X.12403), the same task and feature design on Compustat.
- Metric: ROC AUC, the paper's one ranked criterion (arXiv 2611.13550, sec. 3).
- Fast reject refuted: a fast reject was proposed under `Not Available (from Paper))` and refuted by the reject check, because: deHaan and Huang (https://arxiv.org/abs/2611.13550) only say 'We use the dataset supplied by DF'; nothing says it cannot be obtained. The 130 predictors are named statement items of December year-end US firms 2005-2024, so the table can be rebuilt from licensed Compustat or from public SEC XBRL (`sec_companyfacts_xbrl_fields`); restricted access is no reject (EV-4). The DF paper (SSRN 6484841) was not read (HTTP 403).
- Risks for /add-dataset: read the DF data statement (SSRN 6484841, HTTP 403 here) and Chen, Cho, Dou and Lev 2022 for the vendor and items; check a rebuild from SEC XBRL (`sec_companyfacts_xbrl_fields`, preferred if feasible) else Compustat (EV-4: restricted access is no reject); check the temporal split and the one-year delay of the target.
- Priority: gap 0, use case + (analyst), source 0 (private supply), shape + (130 features, 20 years), risk - (rebuild effort).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 23: "Tabular Foundation Models in Financial Predictions" (https://arxiv.org/abs/2611.13550).
- Dou & Fu (2026) firm-year financial statement sample (next-year earnings change): binary: next-year net income > current-year net income; 62,796 firm-years x 130 predictors (26 income-statement items for t, t-1, t-2 and 26 balance-sheet items for t, t-1, unscaled $m), 7,446 US firms with Dec 31 fiscal year-end, statement years 2005-2024; access: not released (supplied by the DF authors; underlying vendor data is licensed, e.g. Compustat via WRDS); the paper's use: Temporal: train on all prior years (2005-2022 / 2006-2023), test years 2023 and 2024 (6,569 firm-years); AUC. TabFM 69.53% pooled AUC vs fine-tuned Llama-3.2-3B 67.88% vs tree models 62.75-63.78%; related records: `us_accounting_fraud_aaer`, `american_companies_bankruptcy` (related only (other targets on Compustat-type firm-years): us_accounting_fraud_aaer 'TBD -> Yes', american_companies_bankruptcy 'Yes'); remarks: Panel of repeated firms (group by firm); strictly temporal forecasting of an annual outcome. Rebuilding it needs Compustat (licensed) or SEC XBRL/CompanyFacts (public) for a public twin. The paper is a single-task technical note.
