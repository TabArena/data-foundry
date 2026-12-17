---
unique_name: share_incident_health_event
name: 'SHARE (Survey of Health, Ageing and Retirement in Europe): incident health event from earlier waves'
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
collection_period: 2004-2022
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://share-eric.eu/data/data-documentation
- https://share-eric.eu/data/data-access/conditions-of-use
- https://share-eric.eu/data/become-a-user
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: SHARE follows people over 50 in about 28 European countries and Israel over nine waves (2004-2022), one file per questionnaire module per wave keyed on `mergeid`; an incident stroke, heart attack or dementia diagnosis by the next wave is buildable, but it is the third ageing cohort for this task (`charls_incident_stroke`, `elsa_future_sppb_score`, with `hrs_nursing_home_entry` a fourth), the per-wave modules are wave records rather than an event history, and a harmonised one-file version (easySHARE) makes the merge trivial.
- Source: SHARE-ERIC (Centerdata hosts the Research Data Center), Release 9.0.0 (2024; SHARELIFE wave 3 DOI 10.6103/SHARE.w3.900); module list from the release guides as reported by the scout (DN demographics, PH physical health, CF cognition, MH mental health, BR behavioural risks, EP employment, AC activities, HC health care, FS finance, IV interviewer, cv_r coverscreen, gv_ generated variables), about 20 modules per wave (count unverified file by file). Tables the task needs: cv_r (respondent and wave, about 140k people across waves as SHARE states, unverified) as the entity with the PH, BR, CF, MH, DN, EP, HC modules of the earlier waves (each 1 row per respondent-wave: a 1:N history by wave), and the next wave's PH for the label. About 7-8 of 20+ tables used, all of them one-to-many by wave; non-trivial merge only if the raw modules are used.
- The 1:N history: wave records, not an event history: each module is one row per respondent and wave, with "ever diagnosed" or "since the last interview" items; the real life histories are SHARELIFE (waves 3 and 7, retrospective) and the derived SHARE Job Episodes Panel (work spells), neither needed for a health-event label.
- Use case: a GP, insurer or prevention programme targets people over 50 at high risk of a stroke, heart attack or dementia in the next two years; fit approximate (ours; SHARE names no prediction). Collection `Samples: Over Time` (waves about two years apart), `Time: Dated` (interview month and year), `Target: Fixed Delay` (the next wave), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-PAN.new-units] or [L-ORDER.windows]: [PAN.when] after the data; open: [PAN.units] new respondents (a programme screening new people) or the same people later; windows over nine waves give few windows of a two-year horizon; group by household (couples are both interviewed).
- Siblings and duplicates: `charls_incident_stroke` (`TBD -> Yes`, priority 3, China, the same label kind), `elsa_future_sppb_score` (`TBD -> Yes`, England, SHARE's sister study), `hrs_nursing_home_entry` (this run): the same task on another population, not a `Duplicate` (PROV-4), but a redundancy for the curator. External: the Gateway to Global Aging harmonised SHARE and easySHARE (one long file).
- Papers and pages: SHARE conditions of use and release guides; ML studies of incident disease on SHARE exist (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs the household for grouping.
- Risks for /add-dataset: deaths between waves (end-of-life interviews) and attrition leave labels unmatured (USE-5); "since last interview" items mix the label period with the feature period (LEAK-10); country-specific waves (countries joined late). Access: individual registration with a signed user statement to the SHARE RDC, scientific use only, commercial use prohibited, no transfer to third parties "incl. AI tools" (statement copy on Zenodo; check the current form), so the AI agents of /add-dataset may not read the rows and the data cannot be redistributed; **how the data is fetched**: a personal SHARE account and download after approval, `blocked on data` until the curator decides.
- Priority: gap 0 (medical not thin), use case 0 (ours), source + (SHARE-ERIC documentation), shape + (tens of thousands of respondents a wave, wave histories), risk - (deaths and attrition between waves, "since last interview" items); the tier rests on the redundancy with three sister cohorts, not on access (EV-4).
