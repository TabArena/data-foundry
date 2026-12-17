---
unique_name: edp_wind_farm_turbine_failures
name: EDP Open Data wind farm SCADA, events and failures
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Panel Data
original_source: Company
year: '2018'
collection_period: 2016-2017
domain: industry & manufacturing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.mendeley.com/datasets/zjxjnjp3xs
- '# EDP Open Data, the first publication (Wind Farm 1, CC BY-SA 4.0)'
- https://edp.com/en/edp-open-data
- '# EDP''s Hack the Wind challenge page (scoring: total prediction savings)'
- https://edp.com/en/innovation/data/reuses/hack-wind
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: EDP's Wind Farm 1 (2016-2017), 10-minute SCADA signals, met mast, operation log and failure log of five turbines, published for the Hack the Wind challenge (detect a component failure 2-60 days ahead, scored by maintenance savings); a real decision and four tables to join, but about 28 failures over five turbines make the positive class tiny.
- Source: EDP (Energias de Portugal), EDP Open Data "Wind Farm 1" (2018, CC BY-SA 4.0), re-released with filtered signals on Mendeley Data by Kijanowski, Barszcz, Staszewski and Dao (AGH Krakow), v1 March 2026, v2 28 August 2026, DOI 10.17632/zjxjnjp3xs.2, CC BY 4.0, 10 xlsx files (173.7 MB), method paper doi 10.3390/en18225954. As published (IEA Wind summary of the EDP release): signals of 5 turbines, 10-minute, 2016-01-01 to 2017-12-31 (train to 2017-08-31, test Sept-Dec 2017); met mast (about 87,500 rows, 41 columns, four months of 2017 missing); operation logs (256,231 rows to Aug 2017, 62,604 after; TimeDetected, UnitTitle, Remark); failure logs (23 training rows, 16 in 2016, 12 in 2017 with 7 overlapping: Turbine_ID, Component, Timestamp, Remarks; components gearbox, generator, generator bearing, transformer, hydraulic group). Mendeley v2 keeps 4 turbines (T01, T06, T07, T11) and 28 failures. Task tables: the entity is a turbine-day (5 turbines x about 730 days, about 3,650 rows); SCADA signals (one-to-many, 144 rows a day), the operation log (one-to-many events), the met mast (one-to-many by time, shared by all turbines) and the failure log (the target) join on turbine id and time: 4 tables, non-trivial merge (window aggregates).
- Use case: the operator plans maintenance by flagging a component that will fail within 2-60 days (EDP Hack the Wind); fit direct. Collection: turbine-periods over a shared calendar, dated, failures after a varying delay, turbines recur; type `Panel Data`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the model predicts after the data for the same turbines on a shared calendar ([PAN.when] → [PAN.units] → [PAN.calendar]); open: whether three windows each hold enough failures ([ORDER.windows]; likely not, so [ORDER.exception] or the forced step); the challenge's own split is Jan 2016-Aug 2017 train, Sept-Dec 2017 test (SPLIT-19).
- Siblings and duplicates: `wind_turbine_scada_data_for_early_fault_detection` (`TBD -> 2nd Tier`, CARE to Compare on Zenodo, whose farm A is derived from these EDP turbines: overlapping source); `kelmarsh_wind_farm_2016_2024` and `penmanshiel_wind_farm_scada` (SCADA without failure labels, other tasks). External collections: CARE to Compare.
- Better data: CARE to Compare (zenodo.org/records/14006163, Fraunhofer IEE, 2024): 36 turbines of 3 farms, 95 sub-datasets with 44 labelled faults; more turbines and faults for the same early-fault task; its record is `wind_turbine_scada_data_for_early_fault_detection` (it lacks the operation-log table, so it is no relational candidate).
- Papers and pages: EDP Open Data; Hack the Wind (EDP page; Boldare's case study); Mendeley description; Energies 2025, 18(22), 5954.
- Metric: Hack the Wind's "Total Prediction Savings": a true positive between 2 and 60 days before the failure, on the right turbine and component, earns the replacement minus repair cost, a false positive costs an inspection; deliberate (competition), but the per-component costs were not found (MET-6, MET-7: we never invent them), so the fallback (log_loss or roc_auc) until they are found; inputs: component and failure date to score the window.
- Risks for /add-dataset: Too Small (TP-5): about 28 failures over 4-5 turbines, a handful per test window; the failure log is manual and its counts disagree between releases (23/16/12 against 28); operation-log alarms near a failure may be the failure being recorded (LEAK-10); the rows are windows of sensor series (`Time-series (Classification)` doubt, as `antarex_hpc_fault_classification`). Licence/access: Mendeley CC BY 4.0, open download; the EDP original is CC BY-SA 4.0 and reportedly no longer served (OpenWindSCADA list).
- Priority: gap 0, use case +, source +, shape 0 (about 3,650 turbine-days but 5 turbines and about 28 positives), risk - (Too Small likely; better data found).
