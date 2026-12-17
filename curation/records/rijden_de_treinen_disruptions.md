---
unique_name: rijden_de_treinen_disruptions
name: Rijden de Treinen open data (Dutch rail services and disruptions)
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
- 'Features: Revised Later'
- Dated Event Log
original_source: Website
collection_period: 2011-2025
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.rijdendetreinen.nl/en/open-data
- https://www.rijdendetreinen.nl/en/open-data/disruptions
- https://www.rijdendetreinen.nl/en/open-data/train-archive
- https://www.rijdendetreinen.nl/en/open-data/stations
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Rijden de Treinen archive of NS disruptions (2011-2025, cause, lines, stations, start, end, duration), every Dutch passenger service stop since 2019 and the station list; a disruption's duration at its start, with the line's earlier disruptions and the services it hits, would join 3 tables, but the source names no task and the cause field is overwritten during a disruption.
- Source: Rijden de Treinen (a volunteer archive of NS real-time data), open data pages; disruptions since 2011 (yearly CSVs, 0.4-2.0 MiB; columns rdt_id, ns_lines, rdt_lines, rdt_lines_id, rdt_station_names, rdt_station_codes, cause_nl/en, statistical_cause_nl/en, cause_group, start_time, end_time, duration_minutes), train archive since 2019 (one row per stop: service RDT-ID, date, type, company, train number, cancellations, maximum delay; stop station, arrival/departure times and delays, cancellations, platform change; yearly files about 361-378 MiB), stations (location, category) and a tariff-distance matrix. Row counts not stated. Task tables: the disruption is the entity (count not stated; on the order of thousands a year); stations join many-to-many through rdt_station_codes (lookup), the line's earlier disruptions are a one-to-many self-join on rdt_lines_id before start_time, and the train archive joins one-to-many on station code and time (services scheduled through the affected stations). 3 tables, non-trivial merge. An alternative entity is the train service (millions a year, target cancellation or delay), closer to `zurich_vbz_delays_2015_2023`.
- Use case: NS's traffic control or passenger information estimates at a disruption's start how long it will last (a reading of ours; the source states none); fit approximate. Collection: dated events 2011-2025, duration known at the end (varying delay), lines and stations recur; the cause is NS's last-used cause (revised during the event); NS's system change in 2017 records more short disruptions; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the model meets disruptions after the data ([LOG.meets]); open: whether the pre-2017 years belong to the same task given the recording change.
- Siblings and duplicates: `zurich_vbz_delays_2015_2023` and `delays_zurich_transport` (`TBD -> Yes`, stop-level delays in Zurich, another operator and task); no record of this archive. External collections: none found.
- Better data: none found in a quick look.
- Papers and pages: the open-data pages; studies of Dutch rail disruption duration (e.g. Zilko, Kurowicka and Goverde, "Modeling railway disruption lengths with Copula Bayesian Networks", Transp. Res. C 2016, on ProRail data; not read).
- Metric: none found (open-data pages); fallback rmse on the duration (MET-8), or a log target as duration models use; inputs none.
- Risks for /add-dataset: cause_nl/en and cause_group are the last value NS used (`Features: Revised Later`, LEAK-10), statistical_cause kept for statistics after the fact; rdt_lines and stations are linked by the archive afterwards; only disruptions NS announced (several trains) are in; the 2017 recording change shifts the duration distribution. Licence/access: CC BY 4.0, open CSV download (credit Rijden de Treinen).
- Priority: gap 0, use case 0 (none stated), source + (documented columns, long archive), shape + (thousands of disruptions a year over 15 years, 3 tables, temporal), risk - (revised cause, the target near forecasting a delay).
