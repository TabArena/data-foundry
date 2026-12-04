---
unique_name: cpu_small
name: cpu_small (Delve comp-activ, 12 features)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- Database Snapshot
collections:
- ScoringBench (univariate)
original_source: OpenML
domain: technology & internet
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/227
- https://github.com/EpistasisLab/pmlb/tree/master/datasets/227_cpu_small
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Duplicate`, PROV-6): DELVE's comp-activ documentation defines two prototasks on one data set, "cpu: Predict usr ... from all attributes 1-21" and "cpuSmall: Predict usr using a restricted number (excluding the paging information 10-18) of attributes"; cpu_small is the same 8,192 rows and target as `cpu_act` with 12 of its 21 inputs, a dropped-columns cut with no distinct task. Of the two, `cpu_act` is the one to keep (the full prototask; `TBD -> 2nd Tier`, Data Quality Issue + Outdated). Precedent: `bank32nh` (`No`, `Duplicate`, "Variant of bank8FM", a DELVE prototask variant), and `pumadyn32nh` (`No`, Duplicate).
- Source: DELVE comp-activ (University of Toronto, about 1996): a Sun Sparcstation 20/712 in a multi-user university department, activity "gathered every 5 seconds" on "two separate occasions"; OpenML 227, PMLB `227_cpu_small`; 8,192 rows x 12 features, target `usr` (percent of time in user mode).
- Use case: as `cpu_act` (capacity monitoring); collection samples over time with the timestamps dropped (Time: Lost); type Database Snapshot (cases that arrived over time with their dates dropped).
- Siblings and duplicates: `cpu_act` (`TBD -> 2nd Tier`, Data Quality Issue + Outdated; it carries the time-order doubt); external collections: DELVE, OpenML (227, 562 cpu_small, 573 cpu_act), PMLB, KEEL `compactiv`; ScoringBench (univariate) v4 Table 1.
- Metric: none from the source (not applied; rejected).

Candidate from the univariate ScoringBench benchmark (Landsgesell, Knoll and Wenzel, arXiv 2603.29928, v4 Appendix B Table 1: the 101 regression datasets of its reported results), loaded there as PMLB `227_cpu_small`; the same Delve comp-activ data as `cpu_act` with fewer features.
