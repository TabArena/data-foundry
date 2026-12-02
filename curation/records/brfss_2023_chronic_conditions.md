---
unique_name: brfss_2023_chronic_conditions
name: 'BRFSS 2023: co-occurring chronic conditions (CDC)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: One Moment'
- 'Time: Dated'
collection_period: '2023'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.cdc.gov/brfss/annual_data/annual_2023.html
- https://www.cdc.gov/brfss/annual_data/2023/zip/codebook23_llcp-v2-508.zip
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`No Good Target / Scientific Discovery`, SEL-7): the chronic conditions are "(Ever told)" diagnoses from the same telephone interview as the features; the same mechanism retired `cdc_diabetes_health_indicators`, a BRFSS 2015 extract.
- Evidence: 2023 BRFSS codebook (https://www.cdc.gov/brfss/annual_data/annual_2023.html, codebook23_llcp-v2-508), 433,323 records, Section "Chronic Health Conditions": CVDINFR4 "(Ever told) you had a heart attack, also called a myocardial infarction?"; ASTHMA3 "(Ever told) (you had) asthma?"; likewise stroke, COPD, depressive disorder, kidney disease, diabetes, arthritis, cancer.
- Multi-target set considered: about nine co-occurring conditions; the label problem decides before the joint question.
- Precedents: `cdc_diabetes_health_indicators` (CC 2026-10-15, retired: an "ever told" diagnosis predicted from the same interview; the undiagnosed sit in the negative class); `hypertension`, `diabetes_2`, `stroke_prediction` (older BRFSS-derived cuts, all `No`). BRFSS has no exam, no measured label and no outcome linkage.
- Reject check (2026-12-02): confirmed.
- Siblings: `nhis_2023_adult_chronic_conditions` (NHIS, an independent survey, same reason).

Found by a web search for realistic multi-target prediction tasks (2026-12-02).
