---
unique_name: telstra_network_disruptions
name: Telstra Network Disruptions
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Unknown'
- 'Entities: Recur'
original_source: Kaggle
year: '2015'
collection_period: Unknown
domain: technology & internet
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/telstra-recruiting-network
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: 5 tables, but the child tables are bags of anonymised log codes per record (a count pivot, no histories), only 7,381 labelled records, time removed except for a file order within each location that top solutions used as a label-carrying feature.
- Source: Telstra via Kaggle, "Telstra Network Disruptions" (Recruitment, opened 2015-11-25, closed 2016-02-29, 971 teams; Kaggle API). As published (Kaggle file list; counts from write-ups): `train.csv` (7,381 records: `id`, `location`, `fault_severity` 0/1/2), `test.csv` (11,171), `event_type.csv` (id 1:N, 53 event types), `log_feature.csv` (id 1:N, 386 log features with a `volume`), `resource_type.csv` (id 1:N, 10 types), `severity_type.csv` (id 1:1, 5 warning severities; its row order follows time within a location). 18,552 records at 1,126 locations. Joins: record 1:N event, log feature and resource type on `id` (sets of codes to pivot), 1:1 severity type. 5 tables; entity the record (a location at a time point), 7,381 labelled; the merge is shallow (one-hot counts of a few codes per record, not histories).
- Use case: "predict Telstra network's fault severity at a time at a particular location based on the log data available" (data page, quoted in write-ups), so an operator can triage disruptions; `fault_severity` is "a measurement of actual reported faults from users"; fit approximate (who acts on it is not stated). Collection: records over an unstated period, time removed, an order only within each location (`Samples: Over Time`, `Time: Within Entity`), faults reported by users after an unstated delay (`Target: Unknown`), many records per location (`Entities: Recur`); type `Database Snapshot`.
- Split: leaf [L-FORCED.groups] (Grouped · `ForcedGroupedFromTemporal`, the location) because new records one by one ([DB.meets]), an order only within each location and none across them ([ORDER.order] no), nothing measurable ([FORCED.test]), no reason given ([FORCED.reason] no), and locations to hold out ([FORCED.groups] yes); open: whether the use case meets new locations at all (if not, the within-location order is the [L-PAN.own-sequence] case, not declarable yet).
- Siblings and duplicates: none in `curation/records/` (grep telstra). External collections: none found.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: Kaggle competition; Analytics Vidhya top-11% write-up; a top-15 write-up (neighbouring records in a location share severity, "ordered by time").
- Metric: multiclass log loss (Kaggle API `Multiclass Loss`), the leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: the file order within a location carries neighbouring labels (top solutions' "magic" feature): a row-order-safe build is needed, and if the order is kept as a feature, labelled neighbours across a random split leak (LEAK, SPLIT-24); anonymised codes (`Anonymized`); small (7,381 records, 3 classes). Licence/access: Kaggle competition rules; sign-in and accepted rules (the team's account has not entered), then the Kaggle API.
- Priority: gap + (multiclass is thin), use case 0 (triage implied, actor unnamed), source + (Telstra's data description), shape 0 (7,381 records, merge is a pivot of code sets), risk - (order leak).
