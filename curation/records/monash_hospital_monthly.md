---
unique_name: monash_hospital_monthly
name: 'Hospital: monthly patient counts for medical products (expsmooth, Monash archive)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2008'
collection_period: Jan 2000 - Dec 2006
domain: medical & healthcare
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/records/4656014
- https://forecastingdata.org/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 767 bare monthly count series with no covariates; Zenodo: "767 monthly time series that represent the patient counts related to medical products from January 2000 to December 2006. It was extracted from R expsmooth package."
- Source: the `hospital` data of the R package expsmooth (Hyndman, data for Hyndman, Koehler, Ord and Snyder, "Forecasting with Exponential Smoothing", Springer 2008); Monash Time Series Forecasting Archive, Zenodo 4656014 (Godahewa et al. 2021, CC BY 4.0). As published: 767 series x 84 months, counts only, products and hospitals unnamed. fev-bench: M, 767 series.
- Use case: a hospital planning stock of medical products from past patient counts; a series forecast; collection: Samples over time, Time dated (months), Entities recur (products); type `Panel Data`.
- Split: leaf [L-ORDER.windows] ([PAN.when] after the panel, [PAN.units] the same series, [PAN.calendar] shared months); not applied (rejected).
- Siblings and duplicates: car_parts_intermittent_demand cites the same archive (another series set); none for this one; external collections: Monash archive, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Hyndman et al. (2008); Godahewa et al., "Monash Time Series Forecasting Archive", NeurIPS 2021 D&B.
- Metric: MASE, sMAPE and others in the Monash archive (one of several); not applied (rejected).
- Risks: none beyond scope; the products are anonymous.
