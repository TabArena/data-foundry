---
unique_name: google_borg_2019_job_outcome
name: Google cluster-usage traces v3 (Borg 2019)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
original_source: Company
year: '2020'
collection_period: May 2019
domain: technology & internet
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/google/cluster-data/blob/master/ClusterData2019.md
- https://github.com/google/cluster-data/blob/master/clusterdata_trace_format_v3.proto
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: Google's Borg trace of eight cells for May 2019, five tables per cell (job events, task events, machine events, machine attributes, 5-minute task usage) with user and logical job names, so a job's outcome at submission can draw on the user's earlier jobs and on its tasks' events; the source names no task and the data sits only in BigQuery.
- Source: Google, `clusterdata-2019` (ClusterData2019.md, schema in `clusterdata_trace_format_v3.proto` and the "Google cluster-usage traces v3" document), released 2020; background paper Tirmazi et al., "Borg: the Next Generation", EuroSys 2020. As published: 8 Borg cells, May 2019, about 2.4 TiB compressed. Tables per cell (BigQuery `clusterdata_2019_<cell>`): `collection_events` (jobs and alloc sets: time, type SUBMIT/QUEUE/ENABLE/SCHEDULE/EVICT/FAIL/FINISH/KILL/LOST/UPDATE_*, collection_id, scheduling_class, priority, user, collection_name, collection_logical_name, parent_collection_id, start_after_collection_ids, max_per_machine, vertical_scaling, scheduler), `instance_events` (tasks: the same event types plus instance_index, machine_id, resource requests, constraints), `machine_events`, `machine_attributes`, `instance_usage` (5-minute CPU histograms and memory). Task tables: the job (one row per collection_id, its SUBMIT event) is the entity; `instance_events` joins one-to-many on collection_id (a job's tasks), and the job's own earlier history is a self-join of `collection_events` on user and collection_logical_name (one-to-many, only jobs finished before the submission); machine tables join through instance_events.machine_id (lookups, and only after scheduling). At least 3 tables, non-trivial merge (child histories to aggregate). Job count per cell not stated on the pages read.
- Use case: a scheduler or capacity team predicts at submission whether a job will end in FAIL (or EVICT/KILL) to reserve, retry or deprioritise it; fit approximate, the trace page names no task. Job-failure prediction on the 2011 version of this trace: Chen, Lu and Pattabiraman, "Failure prediction of jobs in compute clouds: a Google cluster case study" (ISSRE workshops 2014); the 2019 trace's failures by priority and scheduling class are described in arXiv 2308.02358 (descriptive). Collection: rows over time (job submissions through May 2019), timestamps in microseconds since trace start (calendar offset hidden), the outcome after a varying delay (the job's end), users and logical names recur; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because a dated event log whose model meets jobs after the data ([LOG.meets]) orders on submit time; open: whether 31 days hold three windows of the use case's size with a gap of a job's run time ([ORDER.windows]), and whether a new cell is the use case instead ([LOG.meets] → Place step, 8 cells).
- Siblings and duplicates: `fugaku_hpc_job_failure` (`Yes`; exit state at submission on another system, single table) is the precedent for the task; `alibaba_cluster_2018_task_failure` (this batch) and `alibaba_pai_2020_job_duration` (`TBD -> Yes`, job duration) are other production traces, distinct tasks or sources (PROV-7). No record of the Google trace itself. External collections: none found; a figshare "Borg Traces dataset" (figshare 26308690) looks like a derived sample (not opened).
- Better data: none found (the 2011 trace, ClusterData2011_2.md, one cell for 29 days, is an older version of the same source, PROV-6, not better).
- Papers and pages: ClusterData2019.md; v3 proto; Tirmazi et al. EuroSys 2020; Chen et al. 2014 (2011 trace); arXiv 2308.02358.
- Metric: none found (ClusterData2019.md, the proto, the trace papers' abstracts); fallback on probabilities (roc_auc / log_loss, MET-8); inputs none.
- Risks for /add-dataset: the outcome type comes from the job's last event, and KILL is often the user's own cancel or a parent's death (USE-5: which end states are the positive class); later events, task placement, usage and UPDATE_RUNNING rows exist only after submission (LEAK-10); user history must count only jobs ended before the submission (SPLIT-9); events marked with a `missing_type` are synthesised. Licence/access: CC-BY 4.0 per the page; **how the data is fetched**: BigQuery only (no bulk download), so /add-dataset needs a Google Cloud project with BigQuery access (a sign-in, query quota or billing); one cell is enough for a task.
- Priority: gap 0 (technology & internet, binary, temporal not thin), use case + (job-failure prediction defined on the 2011 version), source + (Google's schema document and the EuroSys paper), shape + (millions of jobs, 5 tables, user and job-name histories, temporal), risk - (heavy joins and as-of histories, BigQuery-only access).
