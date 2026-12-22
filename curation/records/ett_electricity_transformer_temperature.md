---
unique_name: ett_electricity_transformer_temperature
name: 'ETT: Electricity Transformer Temperature (ETTh/ETTm, Informer)'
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
year: '2021'
collection_period: Jul 2016 - Jul 2018
domain: industry & manufacturing
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/zhouhaoyi/ETDataset
- https://arxiv.org/abs/2012.07436
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): two transformers' 15-minute and hourly loads and oil temperature, 2016-2018, released as the long-sequence forecasting data of Informer; README: the authors "work on it to predict the electrical transformers' oil temperature and investigate the extreme load capacity", and Informer scores it at horizons up to 720 steps.
- Source: Zhou et al., Informer (AAAI 2021, arXiv 2012.07436), data on GitHub zhouhaoyi/ETDataset (licence not asserted by the repository API). As published: ETT-small, "The data of 2 Electricity Transformers at 2 stations, including load, oil temperature", "ranges from 2016/07 to 2018/07", 15-minute (ETTm) and hourly (ETTh) files; columns date, HUFL, HULL, MUFL, MULL, LUFL, LULL, OT ("Oil Temperature (target)"); about 69,680 15-minute rows per transformer. fev-bench: 15T/H/D/W, 2 series x 7 targets, no covariates.
- Use case: a grid operator anticipating transformer oil temperature from load history; a series forecast. Read as same-moment regression (OT from the six loads at the same time stamp) it is the combined_cycle_power_plant case (a plant stream predicting its own output, SEL-10, `No`); no published task treats it that way, and no row-level target exists apart from the series; collection: Samples over time, Time dated, Entities recur (two transformers); type `Panel Data`.
- Split: leaf [L-ORDER.windows] ([PAN.when] after the panel, [PAN.units] the same transformers, [PAN.calendar] shared); not applied (rejected).
- Siblings and duplicates: none (grep ETDataset, informer, transformer temperature); combined_cycle_power_plant and appliances_energy_prediction are the SEL-10 precedents; external collections: GIFT-Eval, Time-Series-Library, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Informer (AAAI 2021, best paper); used by Autoformer, PatchTST, iTransformer and most long-horizon forecasting papers.
- Metric: MSE and MAE on normalised values at several horizons (Informer, Experiments); habit of the field; not applied (rejected).
- Risks: none beyond scope.
