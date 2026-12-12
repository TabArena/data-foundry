---
unique_name: nhis_2023_adult_chronic_conditions
name: 'NHIS 2023 Sample Adult: co-occurring chronic conditions (CDC/NCHS)'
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
- https://www.cdc.gov/nchs/nhis/documentation/2023-nhis.html
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHIS/2023/adult-codebook.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`No Good Target / Scientific Discovery`, SEL-7): every candidate target is an "ever been told" diagnosis asked in the same interview as the features, so no feature can be dated before the label.
- Evidence: 2023 Sample Adult codebook (https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHIS/2023/adult-codebook.pdf), 29,522 sample adults: "Have you EVER been told by a doctor or other health professional that you had..." for hypertension (HYPEV_A), high cholesterol, coronary heart disease (CHDEV_A), heart attack (MIEV_A), stroke, asthma, cancer (CANEV_A), COPD (COPDEV_A), arthritis, dementia, "Any type of anxiety disorder?", "Any type of depression?".
- Multi-target set considered: about ten co-occurring chronic conditions (comorbidity), where a joint distribution would matter; the label problem decides before that.
- Precedents: `cdc_diabetes_health_indicators` (BRFSS 2015, retired; CC 2026-10-15: the label is a diagnosis the respondent already has, and screening needs the undiagnosed as positives, which the survey cannot identify); `nhanes_asthma_feno_spirometry` (`No`, SEL-7). The PHQ-2 / GAD-2 screener items are from the same interview and are themselves the screening test.
- Reject check (2026-12-02): confirmed. The public linked-mortality files cover NHIS 1986-2018 (https://www.cdc.gov/nchs/data-linkage/mortality-public.htm), not 2023; NHIS linked to later deaths would be a different, prospective task (the analogue of `nhanes_cvd_mortality`) and its own candidate.
- Siblings: `brfss_2023_chronic_conditions` (another CDC survey, same reason; neither is a copy of the other).

Found by a web search for realistic multi-target prediction tasks (2026-12-02).
