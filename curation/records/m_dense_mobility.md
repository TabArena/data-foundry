---
unique_name: m_dense_mobility
name: M-DENSE Madrid traffic intensity (CRANN, LibCity, GIFT-Eval)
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
original_source: Github
year: '2020'
collection_period: Jan 2018 - Dec 2019
domain: Other
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/rdemedrano/crann_traffic
- https://arxiv.org/abs/2003.13977
- https://bigscity-libcity-docs.readthedocs.io/en/latest/user_guide/data/raw_data.html
- https://huggingface.co/datasets/Salesforce/GiftEval
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): hourly traffic intensity at 30 Madrid measurement points, 2018-2019, published as the data of a spatio-temporal "spot-forecasting framework for urban traffic prediction" (CRANN); the README: "Data consist in a 2-D tensor. Rows for time lags and columns for spatial points."
- Source: de Medrano and Aznarte, "A Spatio-Temporal Spot-Forecasting Framework for Urban Traffic Prediction", arXiv 2003.13977 (2020), journal version Applied Soft Computing 2020, data in GitHub rdemedrano/crann_traffic; LibCity lists M_DENSE: 30 sensors, Madrid, Jan 1, 2018 - Dec 21, 2019, 60 min, 525,600 records ("historical data of traffic measurements in the city of Madrid", taken every 15 minutes, intensity in cars per hour); the upstream is the City of Madrid's traffic measurements (open data, not checked). fev-bench: D/H, 30 series.
- Use case: forecasting intensity at a measurement point from recent intensities; a series forecast; collection: Samples over time, Time dated, Entities recur (sensors); type `Panel Data`.
- Split: leaf [L-ORDER.windows]; not applied (rejected).
- Siblings and duplicates: none (grep m_dense, crann, madrid traffic); external collections: LibCity, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: CRANN (2020); LibCity (Wang et al. 2023, arXiv 2304.14343).
- Metric: not read (the paper text was not opened); not applied (rejected).
- Risks: the 15-minute versus 60-minute resolution differs between LibCity's table and its description.
