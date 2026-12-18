---
unique_name: prefer_fertility_liss_cbs
name: PreFer fertility prediction challenge (LISS panel + Dutch registers)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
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
year: '2024'
domain: social science
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://arxiv.org/abs/2402.00705
- https://stulp.gmw.rug.nl/prefer/details/overview/2data.html
- https://www.lissdata.nl/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: PreFer, a real prediction challenge (Sivak, Stulp et al., 2024) on the Dutch LISS panel: whether a person aged 18-45 in 2020 has a (further) child in 2021-2023, from 14 years of yearly core-study waves plus monthly background records; the LISS track is downloadable after a signed statement, the CBS register track is remote access only and drops out; only about 1,400 of 6,900 people have the outcome.
- Source: "Combining the Strengths of Dutch Survey and Register Data in a Data Challenge to Predict Fertility (PreFer)" (arXiv 2402.00705, 2024; Centerdata, Statistics Netherlands, Utrecht and Groningen); challenge pages on stulp.gmw.rug.nl (read 2026-12-17). As published for the LISS track: `PreFer_train_data.csv`, one row per LISS respondent aged 18-45 in 2020 (6,418 rows per the challenge's read-data post; a wide merge of the ten core studies, 2007-2020, column count unverified), `PreFer_train_background_data.csv` ("particular variables on a monthly basis for each respondent": a one-to-many history), and an outcome file; the native LISS archive holds each core study wave as its own file keyed by `nomem_encr`, plus household ids (`nohouse_encr`). Tables the task needs: 3 as shipped (wide person file, monthly background history, outcome), joined one-to-one on the person id except the background file (1:N by month); the native archive gives ~10 core studies x 14 waves of one-to-one wave files (count unverified). Entity: person; "roughly 6900" in the target group, outcome available for "about 1,400" (attrition by 2021-2023). Merge: one non-trivial 1:N history (monthly background), the rest wide lookups.
- Use case: the organisers frame it as a test of how predictable fertility is, for demographers and policy (family policy, population projections); no actor or decision is named, so the fit is approximate. Collection: the target group is fixed at 2020 and scored once for 2021-2023 (`Samples: One Moment`); dated waves and months (`Time: Dated`); the outcome is read from the 2021-2023 family module waves (`Target: Fixed Delay`, 3 years); type `Panel Data`.
- Split: leaf [L-PAN.new-units] (predict after the panel, for people not in the training households; the source's holdout splits households first, then people); open: whether the curator keeps the source's household-grouped holdout (source task first) or a later cohort when a second outcome window exists.
- Siblings and duplicates: `soep_core_first_birth_or_job_loss` (`TBD -> Yes`, priority 2): first birth within two years on the German SOEP, same kind of task on another panel (PROV-4, no `Duplicate`); `nchs_natality_birth_weight` and `nvss_natality_pregnancy_outcomes` are other fertility-adjacent tasks. External collections: none found.
- Papers and pages: the PreFer arXiv paper (also EPJ Data Science / J. Comput. Soc. Sci. version, s42001-024-00275-6, not read in full); challenge pages and posts on stulp.gmw.rug.nl.
- Metric: F1 on the holdout (challenge page, "models were evaluated on a holdout set based on the F1 score"); deliberate (the leaderboard metric, MET-4); participants submit hard labels, so the threshold is the model's choice (MET-6); inputs none beyond the person id.
- Risks for /add-dataset: only ~1,400 labelled people (selection by panel attrition up to 2023, `Selection Bias` candidate, the curator's call); the wide file carries 2020 answers about fertility intentions and pregnancy, check that no 2021+ wave leaks in (LEAK-10); households share partners, so group by household (SPLIT-24). Licence/access: LISS data after registering with Centerdata and signing the LISS data statement ("not to distribute data of the LISS panel ... to others without permission from Centerdata"; non-commercial scientific or policy research only, per its snippet; the statement page returned 404 on 2026-12-17); no clause banning AI/ML use found on lissdata.nl (searched; SOEP and Add Health have one, LISS none seen), to confirm with Centerdata (info@lissdata.nl). **How the data is fetched:** a signed statement and a LISS archive account, so /add-dataset needs the curator's account; whether the PreFer files and the 2021-2023 outcome are in the LISS archive now (the organisers said they would be after the challenge) is unverified. The CBS register track runs only in CBS Remote Access (no download): out.
- Priority: gap + (social science thin), use case 0 (no decision named), source + (paper, codebooks, challenge), shape + (6,418 people, a monthly history, a real leaderboard), risk - (about 1,400 labelled, attrition, no redistribution).
