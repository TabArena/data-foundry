---
unique_name: hermes_fashion_trends
name: HERMES fashion trend time series / F1 fashion dataset (David, Bellot, Le Corff 2022, Heuritech)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Panel Data
original_source: Github
year: '2022'
collection_period: Jan 2015 - Dec 2019
domain: business & marketing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://arxiv.org/abs/2202.03224
- https://github.com/etidav/f1fashiondataset
- '# the authors'' download link (http://files.heuritech.com/raw_files/f1_fashion_dataset.tar.xz) returns 404 on 2026-12-22; fev-bench mirrors the data'
- https://huggingface.co/datasets/autogluon/fev_datasets
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 10,000 weekly fashion-trend series from social-media images, published as a forecasting benchmark with a one-year horizon; the only inputs are the series, an influencer weak-signal series and two labels.
- Source: David, Bellot and Le Corff, "HERMES: Hybrid Error-corrector Model with inclusion of External Signals for nonstationary fashion time series", arXiv 2202.03224 (Feb 2022, v3 Sep 2023), Heuritech; data in GitHub `etidav/f1fashiondataset` (no licence file): `f1_main.csv` ("the 10000 normalized and anonymized fashion time series") and `f1_fashion_forward.csv` ("the 10000 normalized and anonymized external weak signals time series"). fev-bench: 10,000 weekly series 2015-01-05 to 2019-12-30, H=52, 1 known covariate (the external signal) and 2 static (country, category; ids such as `br_female_outerwear_0`).
- Source's words (README abstract): "we propose a new model for fashion time series forecasting ... We first provide publicly the first fashion dataset gathering 10000 weekly fashion time series"; benchmarks reported are snaive and ets by MASE.
- Why SEL-11 / TP-10 do not apply: the published task is the series' next 52 weeks; the target is a normalized, anonymized share of posts showing a trend, not a quantity with point-in-time features; the external signal is itself a series. No other in-scope task: the rows are trend-weeks. The series are also computed by an image model from social-media photos (SEL-13 would weigh too).
- Use case: a fashion brand anticipating which trends rise next year to plan collections; collection: Samples Over Time, Time Dated (weeks), Target Fixed Delay, Entities Recur (trends); type Panel Data.
- Split: moot.
- Siblings and duplicates: `visuelle_new_fashion_product_sales` (Nunalie new-product sales, `TBD -> 2nd Tier`; another source and task). External collections: fev-bench (Hermes, W, H=52).
- Better data: not searched (forecasting run).
- Papers and pages: the arXiv paper; the GitHub repository; fev-bench (Appendix A.6).
- Metric: MASE and a trend-direction accuracy (README table; the paper's evaluation); a series metric.
- Risks: the authors' download link is dead (404, 2026-12-22); no licence stated.

Decisive source quote: "we propose a new model for fashion time series forecasting ... the first fashion dataset gathering 10000 weekly fashion time series" (README abstract, github.com/etidav/f1fashiondataset).
