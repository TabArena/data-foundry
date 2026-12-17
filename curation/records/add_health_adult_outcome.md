---
unique_name: add_health_adult_outcome
name: 'Add Health public-use: Wave IV adult outcome from Wave I/II adolescent data'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: One Moment'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Other
domain: social science
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.icpsr.umich.edu/web/ICPSR/studies/21600/summary
- https://addhealth.cpc.unc.edu/data/public-use-data-sets/
- https://addhealth.cpc.unc.edu/conditions-of-use/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: an adult outcome at Wave IV/V (obesity, depression, incarceration) from the Wave I/II adolescent interviews of the Add Health public-use sample (6,504 adolescents); the task is a cross-wave wide merge of one-to-one wave files with no one-to-many history, so it fails the run's relational shape, and no actor is named.
- Source: National Longitudinal Study of Adolescent to Adult Health (Add Health), UNC Carolina Population Center, public-use files at ICPSR 21600 (42 parts: in-home questionnaires per wave, parent questionnaire, network and contextual files, weights; the ICPSR page returned 403 to me, parts and sample size from the scout and Add Health's public-use page), also on the Add Health Dataverse and ARDA; waves 1994-95 (I) to 2016-18 (V). Tables the task needs: about 6 of 42 (Wave I in-home, Wave I parent, Wave I network/contextual, Wave II in-home, the Wave IV/V outcome file, weights), all one row per respondent joined one-to-one on `AID`: lookups only, no child history to aggregate (shape point off). Entity: adolescent, 6,504 in the public-use sample (count unverified).
- Use case: a public-health agency or school programme targets adolescents at risk of an adult outcome; no source names the prediction (fit approximate, the study is for research). Collection: one baseline in 1994-95, outcome read at Wave IV (2008) or V, about 14-24 years later (`Target: Fixed Delay`); type `Panel Data`.
- Split: leaf [L-PAN.new-units] (new adolescents, whole schools held out as the sampling clusters); open: the outcome (one must be chosen) and the school grouping in the public files.
- Siblings and duplicates: `soep_core_first_birth_or_job_loss` and `prefer_fertility_liss_cbs` (other panels, other tasks); none on Add Health (grep add health, 21600). External collections: none found.
- Papers and pages: ICPSR 21600; Add Health public-use data page and Conditions of Use.
- Metric: none found (ICPSR and Add Health pages); fallback `roc_auc` for the chosen binary outcome (MET-1).
- Risks for /add-dataset: Add Health's Conditions of Use (read 2026-12-17): "Large language models (LLMs) and other AI tools (e.g., ChatGPT, Claude AI, Microsoft Copilot, Google Gemini) may not be used to manage, process, or analyze data distributed by Add Health." and "This policy applies to both public-use and restricted-use data."; only documentation, codebooks and study-level metadata may go to such tools ("use of individual-level data is not permissible"). So no AI agent may read the rows: **blocked on data** for /add-dataset as run here. Whether a locally fitted tabular model counts as "other AI" must be asked of Add Health in writing before any add. Also: "researchers are forbidden to distribute data or other materials we supply" and "The data files will be used solely for statistical analyses." These are access terms (EV-4), not the verdict. **How the data is fetched:** an ICPSR or Dataverse login and acceptance of the terms; a human curator only.
- Priority: gap + (social science thin), use case 0 (none named), source + (study documentation), shape - (one-to-one wave files, no one-to-many history to aggregate), risk - (outcome to choose, access blocks any AI handling).
