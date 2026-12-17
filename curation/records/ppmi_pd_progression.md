---
unique_name: ppmi_pd_progression
name: Parkinson's Progression Markers Initiative (PPMI)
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
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Other
collection_period: Unknown
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ppmi-info.org/access-data-specimens/download-data
- https://pubmed.ncbi.nlm.nih.gov/21930184/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Parkinson's Progression Markers Initiative, an observational multi-site cohort of de novo PD, prodromal and healthy participants followed at yearly visits since 2010 with clinical scales, DaTscan, CSF and genetics in per-visit tables; real longitudinal data, but no task as published, a target to build (motor progression, phenoconversion) and a DUA that forbids redistribution.
- Source: Michael J. Fox Foundation, PPMI; design paper Marek et al., "The Parkinson Progression Marker Initiative (PPMI)", Prog Neurobiol 95(4):629-635 (2011; PMID 21930184): 400 de novo PD and 200 controls planned at 21 sites; Marek et al. 2018 (Ann Clin Transl Neurol): 423 untreated PD, 196 controls, 64 SWEDD at 24 sites; later expansions to prodromal and genetic cohorts ("thousands of individuals", page). As published: study data files by form (demographics, MDS-UPDRS parts I-IV, MoCA, DaTscan SBR, CSF and blood biomarkers, genetics), one row per participant and visit, keys PATNO and EVENT_ID (a scout's claim; file list behind the login), "updated daily, therefore are not curated". Task tables: baseline demographics, MDS-UPDRS, DaTscan, CSF, genetics 1:1 on PATNO at baseline, and the visits table 1:N for the label: 4-6; entity the participant (count per cohort not on the page); the merge is mostly 1:1 at baseline, one-to-many only for history.
- Use case: trial enrichment or prognosis: a trialist at enrolment estimating motor progression over N years (our reading; the source states biomarker discovery); fit approximate. Collection: yearly dated visits (month and year) over 2010 onward; outcome after a varying delay; participants recur over visits; type Panel Data.
- Split: leaf [L-PAN.new-units] because the model predicts after the panel ([PAN.when]) for new participants only ([PAN.units]); open: sites as the group (the Place step) if the use case is a new centre.
- Siblings and duplicates: `parkinsons_telemonitoring` (`No`), `parkinsons_biomedical_voice_measurements` (`No (Retired)`): voice data, another task; no duplicate. External collections: the Kaggle AMP-Parkinson's Disease Progression Prediction (2023) used PPMI-related protein data for UPDRS forecasting (no record; a forecasting setup).
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: https://www.ppmi-info.org/ ; Marek 2011, 2018.
- Metric: none found (access page, design papers), so the fallback.
- Risks for /add-dataset: the target and horizon are ours (MDS-UPDRS III change is noisy and depends on medication state; phenoconversion events are few); PD medication starts after baseline; the cohort is research volunteers. **How the data is fetched:** online application with the DUA and publications policy, reviewed within one week, annual updates; no redistribution of participant rows; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical not thin), use case 0 (no decision named), source + (MJFF study, design papers), shape + (longitudinal multi-modal tables), risk - (target to build, small per-target counts, DUA): 2.
