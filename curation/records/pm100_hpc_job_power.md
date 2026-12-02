---
unique_name: pm100_hpc_job_power
name: 'PM100: Marconi100 supercomputer jobs, runtime and node/CPU/memory power (CINECA, Zenodo)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Other
year: '2023'
collection_period: May 2020 - Oct 2020
domain: technology & internet
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/records/10127767
- https://doi.org/10.1145/3624062.3624263
- https://github.com/francescoantici/PM100-data
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 3: 231,116 jobs of the Marconi100 supercomputer (CINECA, May-October 2020) with the submission fields and the measured node, CPU and memory power, published for power prediction before execution; the same group's F-DATA (Fugaku, 24 million jobs, held as `fugaku_hpc_job_failure`) carries the same task at a much larger scale. `Yes` holds for one target (mean node power); the multi-target form is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: Antici, Seyedkazemi Ardebili, Bartolini, Kiziltan (University of Bologna), "PM100: A Job Power Consumption Dataset of a Large-scale Production HPC System", SC-W 2023 workshops (ACM, doi:10.1145/3624062.3624263); Zenodo record 10127767 (v3, 2023-11-24, CC BY 4.0), one `job_table.parquet` (287 MB), built from the M100 dataset's job table and power logs (scripts on GitHub francescoantici/PM100-data). As published (documentation/job_features.md, 34 fields): `submit_time`, `eligible_time`, `start_time`, `end_time`, `run_time`, `time_limit`, anonymised `user_id`, `group_id`, `partition`, `qos`, `priority`, requested cores, nodes, GPUs, memory, tasks, threads, allocated resources and node lists, `job_state`, `state_reason`, `derived_ec`, and the power series `node_power_consumption`, `cpu_power_consumption`, `mem_power_consumption` (lists per job).
- Multi-target set: run time and power (node, CPU, memory; a mean or a peak of each series, our aggregate). The joint distribution matters for an energy budget (energy = run time x power, and CPU and memory power add up to most of node power); for a power-capped scheduler per-target prediction of node power suffices.
- Use case: the scheduler or the centre's operators predict a job's power at submission to place or cap it (Antici et al., "An online algorithm for power consumption prediction of HPC workload", Future Generation Computer Systems 175, 2026, online 2025-08-05: "prior to job execution", "only information available at the time of job submission", error below 22% on PM100); fit direct. Collection: jobs submitted over six months, each with its submit time; users recur; power and run time are known only when the job ends (`Target: Varying Delay`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] jobs after the data, [ORDER.order] `submit_time` records the order, [ORDER.windows] six months hold monthly or two-weekly windows; open: the gap (jobs still running at the cut) and whether user grouping matters (SPLIT-9).
- Siblings and duplicates: `fugaku_hpc_job_failure` (`Yes`, F-DATA, same authors, another machine and the exit-state target; F-DATA also holds per-job power and duration); `antarex_hpc_fault_classification` (fault classes, another task). The M100 dataset (Zenodo 7588814) is PM100's parent, 2.5 years of raw monitoring, not a separate task table. External collections: none found.
- Better data: F-DATA (https://doi.org/10.5281/zenodo.11467483, Fugaku, about 24 million jobs, March 2021 - April 2024, average power and duration per job, CC BY 4.0), already the record `fugaku_hpc_job_failure` for exit state; the power target there is another task of the same source (PROV-7), and the main session decides whether it gets its own record.
- Papers and pages: the SC-W 2023 paper (not read in full); Antici et al. FGCS 2026 (abstract read); Antici's PhD thesis (University of Bologna, 2025).
- Metric: the FGCS paper reports a relative error (not read in full, so not checked whether it is one ranked criterion); fallback `rmse` on the chosen power target (MET-5 open).
- Risks for /add-dataset: inputs only from submission (drop start, end, eligible time, allocated resources, node lists, state, exit code: LEAK-10); the power targets are our aggregates of the series (PROV-11, to state); jobs filtered to exclusive node use (`Selection Bias`, as F-DATA); six months only.
- Priority: gap 0 (technology 8), use case + (named by the authors, scheduler at submission), source + (workshop paper, Zenodo, documented fields), shape + (231,116 jobs, dated, users), risk - (better data for the same task in F-DATA).
