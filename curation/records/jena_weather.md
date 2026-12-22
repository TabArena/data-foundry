---
unique_name: jena_weather
name: Jena Climate weather station (Max Planck Institute for Biogeochemistry)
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
original_source: Website
collection_period: Jul 2002 - Dec 2026 (fev-bench and Autoformer use 2020)
domain: environmental science & climate
problem_type: Regression
original_data_state: Other
source_links:
- https://www.bgc-jena.mpg.de/wetter/
- https://www.bgc-jena.mpg.de/wetter/weather_data.html
- https://arxiv.org/abs/2106.13008
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `No` (`Time-series (Forecasting)`, SEL-10): 10-minute readings of 21 meteorological variables at one rooftop station in Jena, used by Autoformer and GIFT-Eval to forecast the station's own weather up to 720 steps ahead; no task without the series' own lags, no forecast model inputs (unlike shifts_weather_temperature).
- Source: Max Planck Institute for Biogeochemistry, Jena, station Beutenberg (roof) and Saaleaue; half-year ZIP files "24.11.2003" onward for the roof station, from "01.07.2002" for Saale, CC BY 4.0 ("Terms of Use (as per Creative Commons CC-BY-4.0)"). The cut in use: Autoformer (Wu et al., NeurIPS 2021, arXiv 2106.13008), the year 2020, 52,704 10-minute steps x 21 variables (GIFT-Eval Table 13). fev-bench: 10T/H/D, 1 series x 21 targets.
- Use case: forecasting the next hours of temperature, pressure, humidity at the station; a series forecast. A same-moment regression between channels (e.g. vapour pressure deficit from temperature and humidity) would be deterministic or have no actor; collection: Samples over time, Time dated, Entities recur (one station); type `Panel Data`.
- Split: leaf [L-ORDER.windows] ([PAN.when] after the panel, [PAN.units] the same station); not applied (rejected).
- Siblings and duplicates: none (grep jena, bgc-jena; fluxtrapolation_flux_upscaling is unrelated BGC data); climate_model_weather_forecasting (`Yes`) and shifts_weather_temperature (`TBD -> 2nd Tier`) are fixed tasks on forecast-model features, not station series; external collections: Keras time-series tutorial, Time-Series-Library, GIFT-Eval, fev-bench.
- Better data: not searched (forecasting run).
- Papers and pages: Autoformer (NeurIPS 2021); GIFT-Eval (arXiv 2410.10393, Appendix D).
- Metric: MSE and MAE at several horizons (Autoformer); habit of the field; not applied (rejected).
- Risks: none beyond scope.
