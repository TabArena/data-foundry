---
unique_name: bangladesh_mirzapur_community_ckd_screening
name: Community-based early-stage CKD screening cohort, Mirzapur (Tangail), Bangladesh (icddr,b; 'TangailBD')
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: One Moment'
- 'Target: Unknown'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.08507
original_source: Other
year: '2021'
collection_period: Jan 2020 - Jun 2020
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1177/20406223211035281 (Sarker et al. 2021, the cohort paper; PMC8326824)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: a community CKD screening table (284 rows, 24 categorical variables) from Mirzapur; data on request from icddr,b, so access is a restriction (EV-4), not a reject; a likely `No` as Tiny Data.
- Split: leaf L-PLACE.units (clinical study, one participant per row); open: whether the request is granted.
- Source: icddr,b; Sarker et al., "Prevalence and risk factors of chronic kidney disease in a rural/peri-urban community of Bangladesh", Ther Adv Chronic Dis 2021 (doi 10.1177/20406223211035281; data collected Jan-Jun 2020 in the Mirzapur Demographic Surveillance System; 928 enrolled, 872 analysed, CKD prevalence 22.0% (192/872); CKD by eGFR (CKD-EPI) and urine ACR; stages 1-5). The ML table of Kabir, Munira et al. (arXiv 2601.01119, "TangailBD") keeps stages 1-3 versus no CKD after dropping stage 4-5 and missing values: 284 participants (112 CKD: stage 1 25, stage 2 51, stage 3 36; 172 non-CKD), 24 categorical variables. The Zotero paper (arXiv 2611.08507) runs two 7-8B LLMs zero-shot on 9 features while changing the country token.
- Siblings and duplicates: `chronic_kidney_disease` (UCI 2015, India, 400 rows, `No`), `nhanes_ckd_screening` (`TBD -> Yes`, 3 US survey cycles): other cohorts. Better data for the same task: NHANES (`nhanes_ckd_screening`), already a record.
- Papers and pages: Sarker et al. 2021; Kabir et al. arXiv 2601.01119; arXiv 2611.08507.
- Metric: none for the data (the Zotero paper counts changed predictions).
- Fast reject refuted: a fast reject was proposed under `Not Available (from Paper))`, PROV-1 and refuted by the reject check, because: The data is on request from icddr,b (arXiv 2601.01119): not public, but obtainable; restricted access alone is no reject (EV-4).
- Risks for /add-dataset: try the request to icddr,b; check the 284 rows against the cohort paper (https://doi.org/10.1177/20406223211035281); apply SEL-7 and SEL-5 on the CKD label (eGFR and ACR define it); retire if only 284 pre-discretized rows exist (Tiny Data, TP-5).
- Priority: gap 0, use case +, source -, shape - (284 rows), risk - (access, size).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 14: "Does Country Matter? Evaluating Geographic Sensitivity of Large Language Models in Zero-Shot Chronic Kidney Disease Screening" (https://arxiv.org/abs/2611.08507).
- Community-based early-stage CKD screening cohort, Mirzapur (Tangail), Bangladesh (icddr,b; 'TangailBD'): binary: early-stage CKD (stages 1-3) vs non-CKD; 284 participants (112 CKD / 172 non-CKD) after dropping incomplete records, 24 categorical variables (demographics, lifestyle, history, exam, urine RBC, serum albumin, lipids); access: restricted (on request to icddr,b; not public); the paper's use: Zero-shot LLM (Qwen3 8B, Mistral 7B) on 9 selected features, varying the country token over 25 countries on a 156-participant common-correct subset; counts of changed predictions, no trained model; remarks: Tiny n (284), all features pre-discretized into categories, not released. Related records only (other CKD data): chronic_kidney_disease (UCI 2015 India, 400 rows; suggestion 'No'), nhanes_ckd_screening (TBD -> Yes). The companion paper's external sets: UCI CKD 2015 (India), UCI 2023 Enam Medical College Bangladesh (200 patients), Tawam Hospital UAE.
