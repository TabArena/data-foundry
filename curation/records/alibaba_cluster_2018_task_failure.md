---
unique_name: alibaba_cluster_2018_task_failure
name: Alibaba cluster trace v2018
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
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
year: '2018'
collection_period: '2018'
domain: technology & internet
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/trace_2018.md
- https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/schema.txt
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: 8 days of an Alibaba production cluster of about 4,000 machines with batch jobs, tasks, instances and machine usage in six tables; the source names no task, the batch tables carry no user, and the licence is unstated, so a failure task would rest on task DAGs and machine load only.
- Source: Alibaba, `cluster-trace-v2018` in github.com/alibaba/clusterdata (trace_2018.md, schema.txt), 2018. As published: about 4,000 machines, 8 days, six CSVs (about 48 GB compressed, 280 GB extracted): `machine_meta` (92 KB), `machine_usage` (1.7 GB), `container_meta`, `container_usage` (28 GB), `batch_task` (125 MB: task_name with the DAG, instance_num, job_name, task_type, status, start/end time, plan_cpu, plan_mem), `batch_instance` (20 GB: instance, task, job, status, start/end, machine_id, seq_no, total_seq_no, cpu/mem avg and max). Row counts not stated. Task tables: the batch task (or job) is the entity; `batch_instance` joins one-to-many on job_name + task_name, `machine_meta`/`machine_usage` through machine_id (machine load before the start, one-to-many over time); at least 3 tables, non-trivial merge. Status values are not listed in the schema; third-party analyses report Terminated/Failed/Running/Waiting/Cancelled/Interrupted (unverified).
- Use case: the batch scheduler predicts at a task's start whether it will fail (or its run time) to retry or place it; fit approximate, the source names none. Collection: rows over time (8 days), times in seconds from 0, the outcome at the task's end, jobs recur only by DAG within themselves (no user id, so no user history); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the model meets tasks after the data ([LOG.meets]); open: whether 8 days hold three windows with a gap of a task's run time ([ORDER.windows]).
- Siblings and duplicates: `alibaba_pai_2020_job_duration` (`TBD -> Yes`, GPU job duration from the 2020 trace of the same repository: another trace and task, PROV-7); `fugaku_hpc_job_failure` (`Yes`) holds the job-failure task. External collections: none found.
- Better data: `google_borg_2019_job_outcome` (this batch): Google's May 2019 trace, 8 cells, 31 days, with user and job-name histories and documented end states, the same job-failure task on a larger and better documented release.
- Papers and pages: trace_2018.md, schema.txt; Cheng et al., "Characterizing co-located datacenter workloads: an Alibaba case study" (arXiv 1808.02919, descriptive).
- Metric: none found (trace page, schema, the characterisation paper); fallback roc_auc / log_loss (MET-8).
- Risks for /add-dataset: status and end time come with the outcome; instance cpu/mem avg and max are run outcomes (LEAK-10); "Failed" frequency unknown; memory and disk rescaled to [0, 100] with -1/101 as invalid. Licence/access: no licence on the page or in the repository (EV-4: no criterion, but redistribution is unclear); open download by `fetchData.sh` after an optional survey.
- Priority: gap 0, use case 0 (none stated), source 0 (a README and schema, no data paper by the publisher), shape + (millions of instances, 6 tables, temporal), risk - (better data found, unstated licence, no user key).
