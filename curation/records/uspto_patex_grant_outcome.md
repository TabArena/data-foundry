---
unique_name: uspto_patex_grant_outcome
name: USPTO Patent Examination Research Dataset (PatEx, formerly Public PAIR)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: technology & internet
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.uspto.gov/ip-policy/economic-research/research-datasets/patent-examination-research-dataset-public-pair
- https://arxiv.org/abs/2207.04043
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: granted against abandoned for a US patent application, at filing or after the first office action, from the application's data, inventors, applicants, attorney, continuity and foreign priority, with the attorney's and art unit's earlier outcomes as history; PatEx has 16 tables over 13M+ applications; HUPD (NeurIPS 2023) published the same acceptance task from text, so ours is its tabular counterpart; the grant-only tables and the grant/abandon transactions must go.
- Source: USPTO Office of the Chief Economist, Patent Examination Research Dataset (PatEx, from Public PAIR/PEDS; Graham, Marco and Miller, "The USPTO Patent Examination Research Dataset: A Window on Patent Processing", 2018); page read 2026-12-17: 2022 release "more than 13 million publicly viewable provisional and non-provisional" applications plus over 1 million PCT, PEDS data of June 2023; full sets 2014-2022. Tables (16, verified on the page): `application_data` (931 MB DTA), `all_inventors`, `all_applicants` (2022), `transactions` (2.0 GB CSV), `event_codes`, `status_codes` (2014 only), `continuity_parents`, `continuity_children`, `foreign_priority`, `pat_term_adj`, `pta_summary`, `pte_summary`, `correspondence_address`, `attorney_agent`, `cms_documents` and `cms_document_codes` (2022). Task: `application_data` (entity, `application_number`) 1:n `transactions` (cut at the prediction date) n:1 `event_codes`, 1:n `all_inventors`, 1:n `all_applicants`, 1:n `attorney_agent`, 1:n `continuity_parents`, 1:n `foreign_priority`, 1:1 `correspondence_address`: 7-8 of 16 used, 5-6 one-to-many children, 1-2 lookups. Entity: application, 13M+ (utility non-provisional and decided a subset, not counted). Merge non-trivial.
- Use case: an applicant, attorney or investor judging at filing whether the application will grant (HUPD frames it as acceptance prediction at submission, Suzgun et al., arXiv 2207.04043, NeurIPS 2023 Datasets and Benchmarks), or the office's workload planning; fit approximate. Collection `Samples: Over Time` (filing dates), `Time: Dated` (filing, transaction, issue, abandonment dates), `Target: Varying Delay` (pendency of years), `Entities: Recur` (applicants, attorneys, families through continuity); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] later applications (time key: filing date; decided by the window's end); open: whether to group by patent family (continuations of one parent share the outcome), and HUPD's finding that performance decays across categories and time.
- Siblings and duplicates: `patentsview_patent_forward_citations` (`TBD -> 2nd Tier`, 2: granted patents' citations; granted only, another target); `uspto_patent_maintenance_fee_lapse` (granted patents' renewal); HUPD (4.5M applications 2004-2018 with text and decision; text-first) has no record (grep hupd): the same label from another source, NLP inputs.
- Better data: quick look only: none for the tabular task (HUPD is the text version of the label, 2004-2018, fewer applications).
- Papers and pages: the PatEx page and technical documentation (2019, 2022 addendum; not opened); HUPD paper.
- Metric: HUPD scores accuracy on balanced classes (the paper's task; one of several metrics in it, not re-read); for ours the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: `application_data` status, status date, issue date and patent number are the outcome; `pat_term_adj`, `pta_summary`, `pte_summary` exist only for grants (drop); `transactions` after the prediction date leak (allowance, issue fee, abandonment) (LEAK-10); continuations re-file abandoned subject matter (an abandoned parent with a granted child; a family group or a family-level label); inventors are natural persons (names dropped, counts and locations kept). No licence stated on the page (USPTO terms); ODP signed URLs, also the bulk directory.
- Priority: gap 0, use case 0 (HUPD names the task but not the actor), source + (OCE documentation), shape + (millions, many children), risk - (grant-only tables and outcome transactions).
