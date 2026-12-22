---
unique_name: sz_taxi_shenzhen_traffic_speed
name: SZ-Taxi Shenzhen road traffic speed (T-GCN, GIFT-Eval)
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
year: '2019'
collection_period: Jan 2015
domain: Other
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/lehaifeng/T-GCN
- https://arxiv.org/abs/1811.05320
- https://huggingface.co/datasets/Salesforce/GiftEval
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 15-minute taxi-derived speeds on 156 major roads of Luohu District, Shenzhen, 1-31 January 2015, published as the data of T-GCN, "a novel neural network-based traffic forecasting method"; the AST-GCN add-on files (sz_weather, sz_poi) are inputs to the same speed forecast.
- Source: Zhao et al. (Central South University), "T-GCN: A Temporal Graph Convolutional Network for Traffic Prediction", IEEE T-ITS 2019 (arXiv 1811.05320), data in GitHub lehaifeng/T-GCN: a 156 x 156 adjacency matrix and a speed matrix (2,976 steps x 156 roads); AST-GCN/data adds sz_poi.csv and sz_weather.csv (no licence stated). fev-bench: 15T/H, 156 series, no covariates.
- Use case: forecasting road speeds 15-60 minutes ahead from recent speeds; a series forecast. Weather and POI as inputs do not make it a fixed task: the speed history stays the main input (AST-GCN abstract); collection: Samples over time, Time dated, Entities recur (roads); type `Panel Data`.
- Split: leaf [L-ORDER.windows]; not applied (rejected).
- Siblings and duplicates: none (grep sz_taxi, t-gcn, lehaifeng; sz_clay_shenzhen is unrelated soil data); external collections: LibCity, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: T-GCN (2019), A3T-GCN (2021), AST-GCN (IEEE Access 2021).
- Metric: RMSE, MAE, accuracy, R² and explained variance (T-GCN); one of several; not applied (rejected).
- Risks: one month only; no licence.
