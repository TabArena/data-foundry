---
unique_name: hrs_nursing_home_entry
name: 'Health and Retirement Study: nursing-home entry or dementia onset from core waves'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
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
collection_period: 1992-2022
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://hrs.isr.umich.edu/data-products
- https://hrsdata.isr.umich.edu/node/72486
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Health and Retirement Study follows about 43,000 Americans over 50 every two years since 1992; nursing-home entry or incident dementia by the next wave is buildable, but it would be the fourth ageing cohort for this kind of task (`charls_incident_stroke`, `elsa_future_sppb_score`, `share_incident_health_event`), and the RAND HRS longitudinal file already merges the waves into one wide file, so the relational merge is trivial.
- Source: University of Michigan ISR (NIA-funded), HRS data products (hrs.isr.umich.edu returned 403 to automated fetches; structure from the scout and the HRS pages as known, unverified file by file): the tracker file (person, status at each wave, nursing-home residence), core files per wave split into sections (A demographics, B family, C health, D cognition, E family transfers, J employment, N health services, ...), exit and post-exit interviews for the deceased, and the RAND HRS longitudinal file (one row per person, variables by wave). Tables the task needs: tracker (entity, about 43k respondents) with the C, D, G, N sections by wave (1:N) and the exit interviews; or the single RAND file: 1 to 6 of 20+ tables, count unverified; the merge is lookups by wave or none with RAND.
- The 1:N history: wave records (one section file per wave), not an event history.
- Use case: a long-term-care insurer or planner estimating who will need nursing-home care in the next two years; fit approximate (ours). Collection `Samples: Over Time`, `Time: Dated` (interview date), `Target: Fixed Delay` (the next wave), `Entities: Recur`; type `Panel Data`.
- Split: [PAN.when] after the data; leaf [L-PAN.new-units] or [L-ORDER.windows] by [PAN.units] (new respondents or the same people later); open: grouping by household (couples).
- Siblings and duplicates: `charls_incident_stroke` (`TBD -> Yes`, HRS-family study in China), `elsa_future_sppb_score` (`TBD -> Yes`, England), `share_incident_health_event` (`TBD -> 2nd Tier`, this run): the same kind of task on sister studies; not a `Duplicate` (PROV-4), a redundancy for the curator.
- Papers and pages: HRS documentation; nursing-home and dementia prediction studies on HRS (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs the household for grouping.
- Risks for /add-dataset: deaths between waves (exit interviews report nursing-home stays before death; decide whether they count); dementia needs the Langa-Weir classification or a similar algorithm (a derived label); attrition. Access: free registration; Medicare linkage and other restricted files by application; the HRS AI and LLM Use Policy (hrsdata.isr.umich.edu/node/72486, updated 2026-08-04, 403 here, wording from search snippets) says "LLMs and other AI tools may not be used to manage, process, or analyze data distributed by HRS, including RAND HRS and the Gateway Harmonized HRS files" and that use of person-level data with them "is not permissible", so no AI agent of /add-dataset may read the rows; **how the data is fetched**: an HRS account and download, `blocked on data` until the curator decides.
- Priority: gap 0 (medical not thin), use case 0 (ours), source + (HRS documentation), shape + (43k respondents over 15 waves), risk - (deaths and derived dementia label), and redundancy with three sister cohorts for the tier.
