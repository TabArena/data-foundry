---
unique_name: assetopsbench_industrial_agent_benchmark
name: AssetOpsBench scenarios / FailureSensorIQ / Chiller 6 telemetry (AssetOpsBench IoT sample)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
- NLP (Text)
tags:
- AI-Filled (Verify)
collections:
- https://github.com/IBM/AssetOpsBench
original_source: Github
year: '2025'
domain: industry & manufacturing
original_data_state: Other
source_links:
- https://huggingface.co/datasets/ibm-research/AssetOpsBench
- https://huggingface.co/datasets/ibm-research/FailureSensorIQ
- https://github.com/IBM/AssetOpsBench/blob/main/src/couchdb/scenarios_data/shared/iot/chiller_6.json
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, `NLP (Text)`, SEL-12): an LLM agent benchmark whose own data are natural-language maintenance scenarios and multiple-choice questions; the one table-like file it adds, the Chiller 6 series, has no target.
- Source: IBM Research, AssetOpsBench (arXiv 2506.03828, June 2025; GitHub IBM/AssetOpsBench and HF ibm-research/AssetOpsBench, Apache-2.0): 152 scenarios (467 rows over all configs) scored by task completion; FailureSensorIQ (arXiv 2506.03278, 2025): about 8,300 multiple-choice questions linking failure modes to sensors over 10 asset types; Chiller 6 telemetry (`chiller_6.json`, 1.8 MB): 15-minute readings from 2020-06 of temperatures, tonnage, power, % loaded and efficiency, provenance (a real building or generated) not stated.
- Use case: evaluating LLM agents for industrial asset operations; no tabular prediction point. The sample telemetry for `metro_pump_1` and `hydraulic_pump_1` comes from public datasets screened as their own records (`metropt_air_compressor`, `uci_hydraulic_system_condition`).
- Siblings and duplicates: none for the scenarios or the QA set (grep on AssetOps, FailureSensorIQ, chiller).
- Papers and pages: https://github.com/IBM/AssetOpsBench, https://huggingface.co/datasets/ibm-research/AssetOpsBench, https://huggingface.co/datasets/ibm-research/FailureSensorIQ.
- Metric: task completion and QA accuracy (agent and LLM evaluation); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 33: "IBM/AssetOpsBench: AssetOpsBench - Industry 4.0: A unified benchmark and framework for building, orchestrating, and evaluating domain-specific AI agents for Industry 4.0 asset operations and maintenance, with 460+ scenarios, 5 specialist agents (IoT, FMSR, TSFM, Work Order,...), and multi-agent orchestration blueprints (MetaAgent, AgentHive) over MCP." (https://github.com/IBM/AssetOpsBench).
- AssetOpsBench scenarios: Natural-language industrial maintenance scenarios with expected outcomes; agent evaluation; 141-152 scenarios; access: open (Apache-2.0); the paper's use: Agent benchmark (task completion scoring); remarks: Text, not tabular.
- FailureSensorIQ: Multiple-choice questions linking failure modes and sensors; 8,296 questions, 10 asset types; access: open; the paper's use: LLM knowledge evaluation; remarks: Text QA, not tabular.
- Chiller 6 telemetry (AssetOpsBench IoT sample): Multivariate chiller sensor time series (supply/return temperatures, tonnage, power, % loaded, efficiency) from 2020-06; no stated target; access: open (repo licence); the paper's use: Sensor data agents query in scenarios; remarks: Time series of one chiller, 1.8 MB; provenance (real building vs generated) not stated.
