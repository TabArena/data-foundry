---
unique_name: azure_vm_2019_lifetime
name: Azure Public Dataset V2 (VM traces 2019)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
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
year: '2019'
collection_period: '2019'
domain: technology & internet
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/Azure/AzurePublicDataset/blob/master/AzurePublicDatasetV2.md
- https://github.com/Azure/AzurePublicDataset/blob/master/AzurePublicDatasetLinksV2.txt
- https://www.microsoft.com/en-us/research/publication/resource-central-understanding-and-predicting-workloads-for-improved-resource-management-in-large-cloud-platforms/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: 2.7 million first-party Azure VMs of one region over 30 days with their subscription and deployment, published by the team whose Resource Central system (SOSP 2017) predicts a new VM's lifetime and utilisation bucket at creation from the subscription's earlier VMs; a direct use case and a one-to-many history, with lifetimes censored by the 30-day window.
- Source: Microsoft Azure, Azure Public Dataset V2 (AzurePublicDatasetV2.md), 2019 data; the page asks users to cite Cortez et al., "Resource Central: Understanding and Predicting Workloads for Improved Resource Management in Large Cloud Platforms", SOSP 2017 (which analysed the 2017 trace, V1). As published: 2,695,548 VMs, 6,687 subscriptions, 1,942,780,023 5-minute CPU readings, 30 consecutive days, ids encrypted, timestamps in seconds from 0. Files: `vmtable` (vm id, subscription id, deployment id, created, deleted, max/avg/p95-max CPU, VM category, core-count bucket, memory bucket), `deployments` (deployment id, deployment size), `subscriptions` (subscription id, first-VM creation time, count of VMs created), `vm_cpu_readings` (195 parts; timestamp, vm id, min/max/avg CPU), plus bucket definitions. Task tables: the VM (2,695,548 rows) is the entity; `subscriptions` and `deployments` are many-to-one lookups; the non-trivial part is the subscription's earlier VMs (a one-to-many self-join of `vmtable` on subscription id, only VMs created, and for lifetimes deleted, before this VM's creation); `vm_cpu_readings` is one-to-many but after creation (out for a creation-time task, usable for an "after the first hour" variant). 3 tables needed (4 with readings), non-trivial merge.
- Use case: the cloud's resource manager predicts at VM creation its lifetime bucket (and average/P95 CPU bucket) to place it, oversubscribe hosts or schedule maintenance (Resource Central, by the publisher); fit direct. Collection: rows over time (VM creations over 30 days), time relative but dated within the window, lifetime known only at deletion (varying delay, right-censored at the window's end), subscriptions recur; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because a dated event log whose model meets VMs created after the data ([LOG.meets]) orders on creation time; open: 30 days hold few windows once the gap covers the longest lifetime bucket and censoring ([ORDER.windows], SPLIT-10), and whether new subscriptions are the use case ([LOG.meets] → Place step).
- Siblings and duplicates: no record of the Azure traces (`grep` Azure, AzurePublicDataset, Resource Central); `alibaba_pai_2020_job_duration` and `google_borg_2019_job_outcome` are other cluster traces with other targets (PROV-7). External collections: none found.
- Better data: none found (V1, the 2017 trace with about 2M VMs, is the older version of the same source, PROV-6).
- Papers and pages: AzurePublicDatasetV2.md; the repository's analysis notebook; Cortez et al., SOSP 2017.
- Metric: Resource Central reports per-bucket prediction accuracy (from the paper's abstract and our recollection of its evaluation, not re-read), one of several; provisionally the fallback log_loss on the buckets (MET-5, MET-8); inputs none.
- Risks for /add-dataset: VMs alive at the window's end have no true deletion time (censored lifetime, USE-5) and VMs created before the window start at 0; `subscriptions.count_vms_created` and `deployments.deployment_size` look like window totals, read after the VM's creation (LEAK-10); max/avg/p95 CPU in `vmtable` are lifetime outcomes, not inputs. Licence/access: the repository's LICENSE is CC BY 4.0 (LICENSE-CODE MIT for code; the page does not say which covers the data); open download from Azure Blob storage (156 GB compressed with the readings, the VM table alone is small).
- Priority: gap + (multiclass is thin), use case +, source +, shape + (2.7M VMs, 3-4 tables, subscription histories), risk - (censoring and window-total columns to cut, a history to build as-of).
