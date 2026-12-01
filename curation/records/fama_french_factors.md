---
unique_name: fama_french_factors
name: Fama-French factors and momentum (Kenneth French data library)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.31491
original_source: Website
year: '1993'
collection_period: Unknown
domain: finance
problem_type: Other
original_data_state: Other
source_links:
- https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Time-series (Forecasting)`, SEL-10; `No Good Target / Scientific Discovery`, SEL-3): the Kenneth French data library's factor returns (market excess return, SMB, HML, momentum), one row per month, week or day; a handful of return series with no unit to predict for, whose only target would be a future value of the series. The Zotero paper uses them as controls.
- Source: Kenneth R. French, Data Library, Tuck School of Business (mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): Fama/French 3 Factors in monthly, weekly and daily files; Rm-Rf is "the value-weight return of all CRSP firms incorporated in the US"; "The momentum and short term reversal portfolios are reconstituted monthly"; built from CRSP's CIZ files since the January 2025 release.
- Use case: none; the factors are controls in asset-pricing regressions (arXiv 2611.31491, item 50).
- Siblings and duplicates: none (grep fama, ken.french).
- Papers and pages: Fama and French 1993 (the factors); arXiv 2611.31491 as a user.
- Metric: not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 50: "[2611.31491] Pretrained Tabular Features and the Measurement of Financial Proximity" (https://arxiv.org/abs/2611.31491).
- Fama-French factors and momentum (Kenneth French data library): controls only; access: open; the paper's use: factor controls; remarks: Time series of factor returns, not a candidate.
