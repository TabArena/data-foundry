---
unique_name: psid_job_loss_next_wave
name: 'PSID: involuntary job loss from family files, individual file and history files'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Website
collection_period: 1968-2023
domain: social science
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://psidonline.isr.umich.edu/
- https://simba.isr.umich.edu/u/conduse.aspx
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the Panel Study of Income Dynamics follows the members of about 9,000 US families since 1968 (every two years since 1997), with a family file per wave, a cross-year individual file and dated marriage and birth histories; a job loss of the reference person or spouse by the next wave is buildable from the family file's employment items, the use case is ours, and the history is mostly wave records.
- Source: Survey Research Center, ISR, University of Michigan, PSID (psidonline returned 403 to automated fetches; file structure as in `psid_marriage_history` and the scout, unverified file by file). Tables the task needs: the cross-year individual file (person, one row per person with every wave in columns; tens of thousands of individuals) with the family file of each wave (1:N waves per person, one wide file per wave with its own variable names, N:1 per family-wave), the marriage history (1:N dated marriage events, 65,226 records 1985-2023, per `psid_marriage_history`) and the childbirth and adoption history (1:N): 4 to 5 of about 15 files; non-trivial merge (wave files to harmonise by year, dated histories).
- The 1:N history: wave records (a family file per wave; the individual file is wide), with real dated event histories only for marriages and births; no job-spell history file.
- Use case: a public employment service or lender estimating who is likely to be displaced in the next two years; fit approximate (ours). Collection `Samples: Over Time` (waves yearly to 1997, then two-yearly), `Time: Dated` (interview year and date), `Target: Fixed Delay` (the next wave), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same people and new ones (split-off families), [PAN.calendar] a shared calendar (wave year); open: grouping by family; the change from annual to biennial waves in 1997.
- Siblings and duplicates: `psid_marriage_history` (`TBD -> 2nd Tier`, divorce from the marriage history: same source, different task, not a `Duplicate`, PROV-7); the job-loss task is also proposed on UKHLS (`ukhls_job_loss`) and SOEP (`soep_core_first_birth_or_job_loss`), this run.
- Papers and pages: PSID documentation (403); displacement studies on PSID (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs the family for grouping.
- Risks for /add-dataset: employment and reason-for-job-end items are asked about the reference person and spouse only (the entity is them, not every member); the label wave also holds that wave's features (LEAK-10); variable names change by wave (harmonise via the PSID cross-year index). Access: free registration; the conditions of use for public release data (simba.isr.umich.edu/u/conduse.aspx, 403 here, wording from search snippets) say in item 5 "the use of Artificial Intelligence (AI) programs and Large Language Models (LLMs) in conjunction with PSID data is strictly prohibited" (confidentiality, documented use for funders), limit use to "scientific research and aggregate statistical reporting", and bar transferring data or extracts to third parties; so no AI agent of /add-dataset may read the rows, and the add stage must ask PSID in writing whether a locally run non-LLM model is allowed; **how the data is fetched**: a PSID account and the Data Center extract, `blocked on data` until that answer.
- Priority: gap + (social science thin), use case 0 (ours), source + (PSID documentation), shape + (tens of thousands of people over decades, histories), risk - (job items only for head and spouse, wave files to harmonise).
