---
unique_name: metropt_air_compressor
name: MetroPT air production unit (as 'metro_pump_1')
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Time-series (Classification)
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
- Panel Data
collections:
- https://github.com/IBM/AssetOpsBench
original_source: UCI
year: '2023'
collection_period: Feb 2020 - Aug 2020
domain: industry & manufacturing
source_links:
- https://archive.ics.uci.edu/dataset/791/metropt+3+dataset
- https://github.com/IBM/AssetOpsBench/blob/main/src/couchdb/scenarios_data/shared/iot/metro_pump_1.json
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 1.5 million readings (Feb-Aug 2020) of 15 analogue and digital sensors on the air production unit of one Porto metro train, published for predictive maintenance and anomaly detection; a real maintenance decision on a dated sensor log, but the release has no label column, only four failure periods from the operator's reports, all on one compressor.
- Source: Davari, Veloso, Ribeiro and Gama (INESC TEC, University of Porto), "MetroPT-3 Dataset", UCI 791, donated 2023-03-21, CC BY 4.0; introductory paper Davari et al., "Predictive maintenance based on anomaly detection using deep learning for air production unit in the railway industry", IEEE DSAA 2021. As published: 1,516,948 rows x 15 signals (7 analogue: pressures, oil temperature, motor current; 8 digital: valve and control signals) with a timestamp; UCI: "The dataset is unlabeled, but the failure reports provided by the company are available in the following table" (four air-leak periods: 18 April, 29-30 May, 5-7 June, 15 July 2020); recommended split "train on the first month and test on the rest". The sampling rate reads 1 Hz in the text and 0.1 Hz in the attribute list (to check). AssetOpsBench ships an aggregated sample of it as `metro_pump_1.json` (agent telemetry, not a task).
- Use case: the metro operator's maintenance team decides from the recent readings whether to pull a train for the air production unit before it fails ("The absence of redundancy causes its failure to result in the immediate removal of the train for repair", Veloso et al. 2022); fit direct in intent, but the label must be built by us from four report windows; collection `Samples: Over Time`, `Time: Dated` (timestamp per reading), the failure periods known from reports whose date of writing is not stated (`Target: Unknown`), one unit throughout (`Entities: Recur`); type `Panel Data` (one unit, one row per timestamp).
- Split: PAN.when "predict after it" → PAN.units "the same units" → PAN.calendar "a shared calendar" → Order and windows step on the timestamp → ORDER.windows; leaf L-ORDER.windows if three test windows each hold a failure; open: with four failure periods in seven months, the windows check likely fails (then ORDER.exception or the Forced step), and the prediction unit (a window of readings, a horizon before a failure) is ours to define.
- Siblings and duplicates: no other MetroPT record (grep on metropt, dataset/791, Porto metro, air production unit); `antarex_hpc_fault_classification` (`TBD -> 2nd Tier`, `Time-series (Classification)`) is the nearest precedent; `uci_hydraulic_system_condition` came from the same AssetOpsBench item, other data. External collections: none checked.
- Better data: a version of the same source rather than other data (PROV-6): "MetroPT: A Benchmark dataset for predictive maintenance", Zenodo 6854240 (Veloso, Ribeiro, Gama, Pereira, Scientific Data 9:764, 2022, doi 10.1038/s41597-022-01877-3), the same operator's APU with GPS added, Jan-Jun 2022 by the paper, and MetroPT2, Zenodo 7766691 (2022-04-28 to 2022-07-28, 16 signals, an air leak and an oil leak); both newer, failure counts similar; the curator decides which version enters, if any.
- Papers and pages: https://archive.ics.uci.edu/dataset/791/metropt+3+dataset, Davari et al. DSAA 2021, Veloso et al. Scientific Data 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9747912), arXiv 2207.05466.
- Metric: none found on the UCI page; the DSAA 2021 and Scientific Data papers evaluate anomaly detection against the report windows (not read in full); so the fallback on the label we build (MET-1).
- Risks for /add-dataset: the target is ours (a horizon before a reported failure) from four events, likely `Too Small` per test window (TP-5, TP-9); readings within a failure period follow each other at 1 Hz (rows of one episode on both sides of a cut); the task may read as anomaly detection or series classification rather than a tabular prediction (`Time-series (Classification)`, SEL-12); the sampling-rate contradiction.
- Priority: gap - (industry, binary and temporal are not thin), use case + (the operator and the pull-for-repair decision, stated by the source), source + (UCI page and two papers), shape - (one unit, four failure events, no label column), risk - (an unclear target built by us).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 33: "IBM/AssetOpsBench: AssetOpsBench - Industry 4.0: A unified benchmark and framework for building, orchestrating, and evaluating domain-specific AI agents for Industry 4.0 asset operations and maintenance, with 460+ scenarios, 5 specialist agents (IoT, FMSR, TSFM, Work Order,...), and multi-agent orchestration blueprints (MetaAgent, AgentHive) over MCP." (https://github.com/IBM/AssetOpsBench).
- MetroPT air production unit (as 'metro_pump_1'): Compressor sensor time series (pressures, oil temperature, motor current, valve states); failure detection in the original release; access: open; the paper's use: Aggregated sample telemetry for agent scenarios; remarks: Identification from the column names (MetroPT-3, Porto metro APU); time series.
