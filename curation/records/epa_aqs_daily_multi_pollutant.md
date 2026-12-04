---
unique_name: epa_aqs_daily_multi_pollutant
name: 'US EPA AQS daily air quality: co-located O3, SO2, CO, NO2, PM2.5, PM10 per site-day'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
domain: environmental science & climate
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://aqs.epa.gov/aqsweb/airdata/download_files.html
- https://arxiv.org/abs/2005.14458
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: EPA's daily summary files are monitoring data, one file per pollutant and year, with no task table; the only multi-pollutant prediction found is an illustration in the Distributional Random Forests paper (PM2.5 and NO2 from five site descriptors), so the task would be our construction, and its station-level form already has a better record (`aq_bench_ozone_metrics`).
- Source: US EPA Air Quality System, pre-generated files (https://aqs.epa.gov/aqsweb/airdata/download_files.html): daily summaries per pollutant and year, ozone 44201, SO2 42401, CO 42101, NO2 42602 (1980 on), PM10 81102 (1982 on), PM2.5 FRM/FEM 88101 (1997 on); for example ozone 2025 381,023 site-days, PM2.5 2025 758,834; updated twice a year (agencies have six months to report). US government data, no terms stated on the page. Columns not read (FileFormats page): site and parameter codes, date, mean, first maximum, AQI, method, coordinates.
- Paper: Ćevid, Michel, Näf, Meinshausen, Bühlmann, "Distributional Random Forests: Heterogeneity Adjustment and Multivariate Distributional Regression" (arXiv 2005.14458, 2020-2022), Section 2.2: "Five years (2015−2019) of air pollution measurements were obtained from the US Environmental Protection Agency (EPA) website"; "the measurements (intraday maximum) of the two pollutants PM2.5 and NO2 as the responses" and "the site longitude, latitude, elevation, land use and location settings as the predictors"; the goal stated is "the distribution of the pollutant measurements at some new, unobserved, measurement site". The record's six-pollutant set is the search note's, not the paper's.
- Multi-target set: daily maxima of O3, SO2, CO, NO2, PM2.5, PM10 at one site and day (the paper: PM2.5 and NO2). The joint distribution is the point of the DRF example (the AQI depends on all pollutants at once, so a probability that the AQI stays below a threshold needs the joint law); few sites measure all six, so the co-located set shrinks fast.
- Use case: estimating pollution at a place without a monitor (exposure assessment, siting a monitor) from site descriptors; the DRF paper names the question, no actor; fit approximate: with only static site features every day of a site gets the same prediction, so the task is a per-site distribution, which `aq_bench_ozone_metrics` (`TBD -> Yes`, 5,577 stations, ozone metrics averaged over 2010-2014 from station and land-surface metadata, a peer-reviewed ML benchmark) already poses at the station level. Collection: fixed sites read daily, dated; type `Panel Data` (site-days).
- Split: walk [PAN.when] fill in the covered period → [FILL.later] no → [FILL.scattered] whole sites → [FILL.key] the site code → leaf [L-FILL.whole] (Grouped · `RetrospectiveFillIn`, whole sites); open: whether daily weather would be added (then the task changes) and whether the use case is a later period instead (forecasting, SEL-10, out).
- Siblings and duplicates: one source or two? Two: `aq_bench_ozone_metrics` (TOAR station metrics, many AQS stations among them, aggregated over five years, ozone only) and `epa_purpleair_pm25_correction` (collocated sensor correction, another task, PROV-7) share the monitoring network, not the table. No other record of the AQS daily files (grep aqs, airdata, Cevid, 2005.14458). External collections: none.
- Better data: `aq_bench_ozone_metrics` for the station-level task (an existing record). For a multi-pollutant form nothing published found (DRF code repository and package examples not checked for a shipped copy).
- Metric: none (the DRF example scores nothing); fallback `rmse` per target.
- Risks for /add-dataset: our construction (joins of six pollutant files, site-day matching, method and duration codes; PROV-11); features static per site (a per-site distribution, likely `No Signal` across days within site); monitoring gaps by pollutant; the PM2.5 advisory for 2017 on.
- Priority: gap 0, use case 0 (no actor named), source + (EPA, documented files), shape 0 (static features), risk - (task built by us, better record exists).
