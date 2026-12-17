---
unique_name: soep_core_first_birth_or_job_loss
name: 'German Socio-Economic Panel (SOEP-Core): first birth / job loss'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
- Available on Request
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Website
collection_period: 1984-2023
domain: social science
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.diw.de/en/diw_01.c.678568.en/soep_data.html
- https://www.diw.de/en/diw_01.c.601584.en/data_access.html
- https://www.diw.de/de/diw_01.c.1019277.de/soep-richtlinie_zur_nutzung_von_ki_und_grossen_sprachmodellen__llms.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the German Socio-Economic Panel interviews about 30,000 people in some 15,000 households every year since 1984, in long-format person and household files plus spell files (activity calendar, birth and marriage biographies), so a job loss in the next year or a first birth within two years is buildable with a real event history; the record proposes two targets (one must be chosen), the use case is ours, and access is by a data distribution contract.
- Source: DIW Berlin, SOEP-Core (data access page read 2026-12-17; file names from the scout and SOEP documentation, unverified file by file): ppathl (person tracking, 1 row per person-year), pl (person questionnaire, long), pgen (generated person variables), hl/hgen (household), pequiv (CNEF), kids files, and the spell/biography files (artkalen activity calendar, pbiospe employment spells, biobirth, biomarsm). Tables the task needs: ppathl (entity: person, more than 100k persons over time per the scout) with 1:N pl, pgen, the activity-calendar spells and pbiospe (job loss) or biobirth (first birth), and N:1 hl/hgen per household-year: about 6-7 of 50+ files (count unverified); non-trivial merge (yearly records and dated spells).
- The 1:N history: a real event history (monthly activity calendar and biography spells) besides the yearly records.
- Use case: a public employment service targeting support at workers likely to lose their job in the next year (job loss), or family-policy planning (first birth; a reading more than a decision); fit approximate (ours). Collection `Samples: Over Time` (annual waves), `Time: Dated` (interview date, monthly calendar), `Target: Fixed Delay` (next wave or two years), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same people and new ones, [PAN.calendar] a shared calendar (survey year); open: grouping by household; refreshment samples joining in some years.
- Siblings and duplicates: none on SOEP (grep). The job-loss task is also proposed on PSID (`psid_job_loss_next_wave`) and UKHLS (`ukhls_job_loss`), this run: other sources, not a `Duplicate` (PROV-4).
- Papers and pages: DIW data access page and the SOEP KI/LLM policy; job-loss and fertility studies on SOEP (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs the household for grouping.
- Risks for /add-dataset: involuntary job loss must be separated from quits and retirement (reason for job end); the activity calendar of year t+1 is reported at the next interview (cut the feature period, LEAK-10); attrition. Access: a data distribution contract with DIW, only for researchers at a scientific research institution ("SOEP data cannot be used outside of a research institution"); commercial use "only to a very limited extent and for a user fee"; no transfer to people outside the contract; the access page says "the use of SOEP data in AI applications or for training AI models is not permitted", and the SOEP KI/LLM policy exempts other ML methods, so no AI agent of /add-dataset may read the rows, and whether pre-training a tabular foundation model counts as "training AI models" is a question for the release checklist; **how the data is fetched**: a signed contract and DIW's download, `blocked on data` until the curator has one.
- Priority: gap + (social science thin), use case 0 (ours), source + (DIW documentation), shape + (about 30k people a year with spell histories), risk - (two targets in one record, one to choose; no file of this release opened); access by contract is `Available on Request` and moves no point (EV-4).
