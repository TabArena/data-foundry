---
unique_name: beijing_multi_site_air_quality
name: 'Beijing multi-site air quality: hourly pollutants at 12 stations, 2013-2017 (UCI 501)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
collection_period: 2013-2017
domain: environmental science & climate
problem_type: Regression
source_links:
- https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality+data
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5627385/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: hourly concentrations of six pollutants with six weather variables at 12 Beijing monitoring sites, March 2013 - February 2017; no source defines a prediction task, and the sibling `beijing_pm2_5` is retired.
- Source: UCI 501 (https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality+data, CC BY 4.0): "hourly air pollutants data from 12 nationally-controlled air-quality monitoring sites"; 420,768 rows; associated task "Regression". Introductory paper: Zhang, Guo, Dong, He, Xu, Chen, "Cautionary tales on air-quality improvement in Beijing", Proc. R. Soc. A 473 (2017) (https://pmc.ncbi.nlm.nih.gov/articles/PMC5627385/): a weather-adjusted trend assessment ("the air pollution situation in 2016 was not as rosy as the 9.9% decline would convey"; keywords "meteorological confounding, observational study").
- Use case: none named. A task we would construct: estimating the pollutants at a held-out station from concurrent weather (and the other stations), as `geoai_ground_level_no2_estimation_challenge` (`Yes`) and `urban_air_pollution_challenge` (`TBD -> Yes`, "not forecasting") do with a named challenge. Collection: hourly readings per station, dated; type Panel Data.
- Multi-target set: PM2.5, PM10, SO2, NO2, CO, O3; shared sources and weather couple them (PM2.5 with PM10, NO2 against O3), so a joint distribution matters for a multi-pollutant estimate; PM2.5 and PM10 are near co-linear.
- Split: station held out (12 groups) or later period; open: which task, and too few stations for a grouped split.
- Siblings and duplicates: `beijing_pm2_5` (UCI 381, the same group, US Embassy station 2010-2014; `No` with `Wrong Domain / Source Modality` and `Time-series (Forecasting)`, CC gives no reason beyond the source description) and `pm2_5_data_of_five_chinese_cities` (`No`, "likely forecasting task"): two different datasets from this one (other stations and years). `epa_aqs_daily_multi_pollutant` (2nd Tier, priority 1) is the closest analogue: monitoring data with no task table.
- Better data: none looked for beyond the EPA set above.
- Metric: none defined by the source; regression fallback.
- Risks for /add-dataset: hourly autocorrelation; any task is our construction (SEL-3, USE-1); consistency with the retired sibling.
- Priority: gap -, use case -, source + (UCI with a paper), shape + (420k rows), risk - (no task).

Found by a web search for realistic multi-target prediction tasks (2026-12-02). The screener proposed `No` (`Time-series (Forecasting)` and `No Good Target / Scientific Discovery`, SEL-10 and SEL-3); the reject check weakened it: no source says forecasting (the SEL-10 part rested only on the sibling's marker), and same-time estimation tasks on air-quality data are kept elsewhere. A `No` on SEL-3 alone, for consistency with `beijing_pm2_5`, is the curator's call.
