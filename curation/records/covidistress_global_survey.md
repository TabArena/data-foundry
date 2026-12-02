---
unique_name: covidistress_global_survey
name: 'COVIDiSTRESS Global Survey round I: perceived stress, loneliness, trust, compliance (OSF)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
collection_period: '2020'
domain: social science
problem_type: Regression
source_links:
- https://osf.io/z39us/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7782539/
- https://alpha-psychiatry.com/en/prediction-of-global-psychological-stress-and-coping-induced-by-the-covid-19-outbreak-a-machine-learning-study-132713
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: 125,306 respondents of a global COVID-19 stress survey (30 Mar - 30 May 2020) with perceived stress, loneliness, institutional trust and compliance; a descriptive research survey, but a reject on SEL-3 did not survive the reject check.
- Source: Yamada et al., "COVIDiSTRESS Global Survey dataset on psychological and behavioural consequences of the COVID-19 outbreak", Scientific Data 8:3 (2021) (https://pmc.ncbi.nlm.nih.gov/articles/PMC7782539/): "the present document describes a large-scale dataset collected through the collaborative COVIDiSTRESS global survey"; data on OSF (https://osf.io/z39us/, CC0); 173,426 raw, 125,306 cleaned responses; snowball convenience sample in 39 languages.
- Use case: the paper names population-level use (identifying "psychological and behavioural risk factors", "to help health authorities and decision makers organize informed responses"), no individual decision. Tigga & Garg, Alpha Psychiatry 23(4):193-202 (2022) predict stress and coping from the survey ("Binary classification is performed for predicting Stress and Coping with stress", 70,652 respondents) without naming an actor. Fit approximate at best (USE-1). Collection: one questionnaire per respondent over two months, dated by response; type Survey.
- Multi-target set: PSS-10 stress, loneliness, trust, compliance; correlated, but per-target prediction suffices for any use named; the scale items must be dropped from the inputs (the targets are their sums).
- Split: leaf by the survey branch (respondents of the same population; country as a group); open: whether any task is predictive at all.
- Siblings and duplicates: none in the records. Precedents for survey tables with concurrent self-reports and no source task: `nsduh_past_year_drug_use`, `ntia_internet_use_survey_home_adoption`, `drug_consumption` (all 2nd Tier).
- Better data: none looked for beyond the later rounds of the same survey (not checked).
- Metric: none defined by the source; regression fallback.
- Risks for /add-dataset: concurrent self-report close to psychometrics; convenience sample (selection); one cross-section per round.
- Priority: gap -, use case - (no actor), source + (Sci Data descriptor, CC0), shape + (125k rows), risk - (no task named).

Found by a web search for realistic multi-target prediction tasks (2026-12-02). The screener proposed `No` (`No Good Target / Scientific Discovery`, SEL-3); the reject check weakened it (a published prediction study exists, and survey precedents sit at 2nd Tier), so it is kept at the lowest priority.
