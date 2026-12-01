---
unique_name: autism_screening_adult
name: Autism Screening on Adults (UCI Autism Screening Adult, Thabtah 2017)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Trivial
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Unknown'
collections:
- https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1
original_source: UCI
year: '2017'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/andrewmvd/autism-screening-on-adults
- https://archive.ics.uci.edu/dataset/426/autism+screening+adult
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Trivial`, `No Good Target / Scientific Discovery`; SEL-5, TP-4): the class is the AQ-10 questionnaire's published cut-off applied to the ten answer columns that ship with it (YES exactly when the sum is 7 or more, 704 of 704 rows), so it is no diagnosis but the screening rule itself.
- Source: Fadi Thabtah, "Autism Screening Adult", UCI Machine Learning Repository 426, donated 2017-12-23 (doi 10.24432/C5F019); rows from the ASDTests app; papers Thabtah 2017 (ICMHI, "Autism Spectrum Disorder Screening: Machine Learning Adaptation and DSM-5 Fulfillment") and Thabtah 2017 (Informatics for Health and Social Care). As published: 704 adults x 21 columns: A1-A10 answers, age, gender, ethnicity, jaundice, family autism, country, app used before, `result` (the sum), age_desc (one value), relation, `Class/ASD` (YES 189, NO 515).
- Why out: measured on the file (Kaggle copy of UCI 426, 2026-12-01): `result` = sum(A1..A10) in all rows; `Class/ASD` = YES for result 7-10 and NO for 0-6 without exception. The cut-off is the AQ-10's published referral rule (Allison et al. 2012), not fitted here, so the rule matches any method perfectly (TP-4, SEL-5). Without the ten answers, the rest (age, gender, ethnicity, jaundice, family autism, country, app use, who filled the form) would predict whether a person screens positive on a questionnaire they have already filled in; no decision rests on that, since the questionnaire is the decision (SEL-5 third branch, USE-2). The SEL-5 test of the rest on shuffled labels was not run.
- Siblings: none (grep autism); the UCI child and adolescent sets of the same app carry the same rule.
- Better data: real ASD diagnosis cohorts (SPARK, NDAR) are controlled access and of another kind; no public tabular one found in a quick look.
- Metric: none deliberate on UCI; the Zotero paper (medRxiv 2026.11.23.26368797) pools 20 metrics.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 47: "Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness" (https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1).
- Autism Screening on Adults (UCI Autism Screening Adult, Thabtah 2017): binary: ASD class from AQ-10 answers + demographics; 704 x 21 (paper 699 after dedup); access: open; the paper's use: Natural ratio 512:187; remarks: Label is believed to be derived from the AQ-10 score (sum of the 10 answer columns > 6), i.e. a deterministic rule on the features; screener should check. UCI link not checked.
