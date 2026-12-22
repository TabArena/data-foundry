---
unique_name: bizitobs_l2c
name: BizITObs - L2C (lead-to-cash business and IT observability, IBM; GIFT-Eval)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Github
year: '2024'
collection_period: Not applicable (generated)
domain: technology & internet
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/BizITObs/BizITObservabilityData
- https://arxiv.org/abs/2310.20280
- https://doi.org/10.1609/aaai.v38i21.30336
- https://huggingface.co/datasets/Salesforce/GiftEval
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10; `AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): one multivariate series of a lead-to-cash order-approval process (7 business KPIs, 2 IT-event channels, 5-minute steps), published to forecast the KPIs 24 steps ahead, and generated: AutoMixer, Datasets: "four datasets that are synthesized based on various realistic business process workflows"; L2C is one of the four. The repository's README describes the time series as "the data for an Order Approval process based on a real-world Lead-to-Cash process" (modelled on a real process, not observed); its phrase "the synthetic data for a sample L2C order approval process" refers to the event log `Event Logs/L2C.csv`, not to this series.
- Source: IBM Research, BizITObservabilityData on GitHub (CDLA-Sharing-1.0), first used in Palaskar et al., "AutoMixer for Improved Multivariate Time-Series Forecasting on Business and IT Observability Data", AAAI/IAAI 2024 (arXiv 2310.20280); the repository asks to cite Saha et al., "Towards Business Process Observability", CODS-COMAD 2024. As published: L2C, 31,968 time points x 9 channels (7 Biz-KPIs, 2 IT events), 5-minute resolution; fev-bench uses the 5T and H cuts, 1 series x 7 targets, no covariates.
- Use case: an operator forecasting process KPIs from their history and the IT events; a series forecast, not a fixed predictive task (SEL-11 does not apply: the only inputs are the channels' own past); collection: Samples over time, Time dated (a timestamp index), Entities recur (one process observed throughout); type `Panel Data`.
- Split: leaf [L-ORDER.windows] (predicting after the panel [PAN.when], the same process [PAN.units], shared calendar [PAN.calendar]); not applied (rejected).
- Siblings and duplicates: none in `curation/records/` (grep bizitobs, automixer, lead-to-cash); external collections: GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: AutoMixer (AAAI 2024), GIFT-Eval (arXiv 2410.10393, Appendix D, Table 13), fev-bench (arXiv 2509.26468).
- Metric: MSE and Pearson correlation on z-normalised channels, 24-step history and horizon, chronological 0.6/0.2/0.2 split (AutoMixer, Experiments); one of two reported; not applied (rejected).
- Risks: the generation process is not described beyond "synthesized"; the CDLA-Sharing licence.
