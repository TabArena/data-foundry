---
unique_name: loop_seattle_traffic_speed
name: LOOP Seattle freeway loop-detector speeds (Cui et al., LibCity, GIFT-Eval)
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
year: '2018'
collection_period: '2015'
domain: Other
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/zhiyongc/Seattle-Loop-Data
- https://arxiv.org/abs/1801.02143
- https://huggingface.co/datasets/Salesforce/GiftEval
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 5-minute speeds of 323 freeway segments in the Seattle area in 2015, "spatio-temporal speed information of the freeway system", published with Cui et al.'s network-wide traffic speed prediction (LSTM, then the traffic graph convolutional RNN "for network-scale traffic learning and forecasting").
- Source: Zhiyong Cui (University of Washington STAR Lab), GitHub zhiyongc/Seattle-Loop-Data, "Seattle Inductive Loop Detector Dataset V.1 (2015)", speeds from "inductive loop detectors deployed on freeways in Seattle area" (I-5, I-405, I-90, SR-520), averaged per milepost and direction, 5-minute interval; adjacency and reachability matrices; volume and occupancy added 2021; "This dataset should only be used for research." fev-bench: 5T/H/D, 323 series, no covariates.
- Use case: a traffic manager forecasting speeds minutes ahead from recent speeds on the network; a series forecast; collection: Samples over time, Time dated, Entities recur (segments); type `Panel Data`.
- Split: leaf [L-ORDER.windows] ([PAN.when] after the panel, [PAN.units] the same segments, [PAN.calendar] shared); not applied (rejected).
- Siblings and duplicates: none (grep seattle loop, zhiyongc, pems); external collections: LibCity, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Cui, Ke, Wang, arXiv 1801.02143 (2018); Cui, Henrickson, Ke, Wang, IEEE T-ITS (2019).
- Metric: MAE, MAPE, RMSE of the next-step speed (Cui et al.); habit of the field; not applied (rejected).
- Risks: research-only use.
