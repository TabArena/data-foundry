---
unique_name: uci_hydraulic_system_condition
name: Condition monitoring of hydraulic systems (as 'hydraulic_pump_1')
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Time-series (Classification)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
- Multi-target
collections:
- https://github.com/IBM/AssetOpsBench
original_source: UCI
year: '? (2015)'
collection_period: Unknown
domain: industry & manufacturing
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems
- https://github.com/IBM/AssetOpsBench/blob/main/src/couchdb/scenarios_data/shared/iot/hydraulic_pump_1.json
- https://zenodo.org/records/1323611
- https://doi.org/10.24432/C5CW21
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 3: 2,205 one-minute load cycles of the ZeMA hydraulic test rig with the condition of four components set on purpose (cooler, valve, internal pump leakage, accumulator) and 17 raw sensor traces per cycle; a documented, open condition-monitoring experiment, but the rows are high-rate series we would summarise ourselves, the faults are designed rig settings, and random-split accuracies near 100% are common.
- Source: Helwig, Pignanelli and Schütze (ZeMA / Saarland University), "Condition monitoring of hydraulic systems" (dataset citation 2015, doi 10.24432/C5CW21; Zenodo record 1323611 of 2018-04-26; UCI 447 donated 2018-04-25, CC BY 4.0); the method paper is Helwig et al., "Condition monitoring of a complex hydraulic system using multivariate statistics", IEEE I2MTC 2015, pp. 210-215 (doi 10.1109/I2MTC.2015.7151267). As published: 2,205 cycles x 43,680 values in 17 tab-delimited files (PS1-PS6 and EPS1 at 100 Hz, FS1-FS2 at 10 Hz, TS1-TS4, VS1 and the virtual CE, CP, SE at 1 Hz; rows are cycles, columns the samples within the 60 s cycle) and `profile.txt` with five per-cycle targets: cooler condition (3/20/100 %), valve condition (100/90/80/73 %), internal pump leakage (0/1/2), accumulator pressure (130/115/100/90 bar) and a stable flag. UCI: "The data set was experimentally obtained with a hydraulic test rig", the component conditions "varied" on purpose. AssetOpsBench ships per-cycle means of the same sensors as `hydraulic_pump_1.json` (agent sample telemetry, no targets used); its use is not a task of its own.
- Use case: a maintenance engineer or the machine's monitoring system reads a cycle's sensors and decides whether a component (valve, pump, accumulator, cooler) needs service; fit approximate (one rig, degradation set by the experimenters, not grown in operation); collection: `Samples: No Time Dimension` (designed runs of condition combinations), each cycle's target set before the cycle (no delay), the condition settings recur over many cycles (`Entities: Recur`); the file's row order is the run order, no timestamps; type `Experimental Results`.
- Split: leaf not reached yet: EXP.meets reads "later samples, one after another" (the next cycles of a monitored machine) → Order and windows step on the file position (`Time: Inferred` if the order is checked), or "a new item of the kinds the data contains" → EXP.repeated yes → L-EXP.item (whole condition settings held out); open: whether the cycle order is the run order (UCI is silent), and whether a window or a held-out setting leaves every class of the target in training (conditions were set in blocks, so a temporal cut may hold a class out entirely). arXiv 2308.14632 (AutoML vs deep learning for condition monitoring under "realistic validation scenarios") argues that random cycle splits overstate the accuracy here; read it at /add-dataset.
- Siblings and duplicates: no other record of this rig (grep on hydraulic, dataset/447, ZeMA); related predictive-maintenance records `antarex_hpc_fault_classification` (`TBD -> 2nd Tier`, `Time-series (Classification)`: per-second metrics with injected faults, the same shape of call) and `ai4i_2020_predictive_maintenance_dataset` (`TBD -> 2nd Tier`, `AHDS`); `metropt_air_compressor` comes from the same AssetOpsBench item, other data. External collections: not checked beyond UCI and Zenodo.
- Better data: none found (UCI, Zenodo and a web search for newer hydraulic condition-monitoring datasets; the 2023 papers found reuse this 2018 release).
- Papers and pages: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems, https://zenodo.org/records/1323611, Helwig et al. I2MTC 2015, Helwig's dissertation (Saarland, 2018), Schneider et al. 2018 (MDPI Proceedings 2(13):781, sampling rate effects), arXiv 2306.02709 (semi-supervised anomaly detection), arXiv 2308.14632 (AutoML, realistic validation).
- Metric: the I2MTC 2015 paper reports a classification rate (accuracy) per fault and severity grade (abstract only read); one of several measures, a habit of the field; UCI names none; inputs none. So the fallback (log_loss or roc_auc on the chosen target) unless the paper's text fixes one (MET-1, MET-5).
- Risks for /add-dataset: which target (five, of which the valve condition or the accumulator pressure is the hardest; a multi-target table); the features are summaries we build from raw traces (CLEAN rules, `Time-series (Classification)` marker: series models may be the better tool, SEL-12); likely `Trivial` on a random split (TP-4); the stable flag marks warm-up cycles whose label may not hold yet (filter or keep, a cleaning call); the designed balanced condition grid is no operating population (`Selection Bias` check).
- Priority: gap + (multiclass is thin), use case - (the actor is ours, and a rig is an approximate fit), source + (UCI page and the creators' paper), shape + (2,205 cycles, 17 sensors), risk - (likely trivial on a random split; series we summarise ourselves).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 33: "IBM/AssetOpsBench: AssetOpsBench - Industry 4.0: A unified benchmark and framework for building, orchestrating, and evaluating domain-specific AI agents for Industry 4.0 asset operations and maintenance, with 460+ scenarios, 5 specialist agents (IoT, FMSR, TSFM, Work Order,...), and multi-agent orchestration blueprints (MetaAgent, AgentHive) over MCP." (https://github.com/IBM/AssetOpsBench).
- Condition monitoring of hydraulic systems (as 'hydraulic_pump_1'): Cycle-level sensor readings (PS1-6, FS1-2, TS1-4, EPS1, VS1) of a hydraulic test rig; component condition (cooler, valve, pump leakage, accumulator) in the original release; access: open; the paper's use: Aggregated sample telemetry for agent scenarios; remarks: Identification from the sensor names; original is 2,205 cycles of a test rig with high-rate traces (aggregates make it tabular).
