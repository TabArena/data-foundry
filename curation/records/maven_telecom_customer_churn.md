---
unique_name: maven_telecom_customer_churn
name: Telecom customer churn by Maven Analytics
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
- Duplicate
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2611.12942
original_source: Website
year: '2022'
collection_period: Not applicable (generated)
domain: business & marketing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/datasets/shilongzhuang/telecom-customer-churn-by-maven-analytics
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, `Duplicate`, SEL-16, PROV-3, PROV-4): Maven Analytics' own challenge page says the table holds "customer churn data from a fictional Telecommunications company", 7,043 customers in California: IBM's fictional Telco sample ("a fictional telco company that provided home phone and Internet services to 7043 customers in California in Q3"), whose record `ibm_telco_customer_churn` is `No` (AHDS, Lennart).
- Source: Maven Analytics, "Maven Churn Challenge" (mavenanalytics.io/blog/maven-churn-challenge, 2022: a BI exercise for a fictional "Maven Communications"); Kaggle re-upload by shilongzhuang (2022-07-06): `telecom_customer_churn.csv` (7,043 rows x 38: `Customer ID` in IBM's format such as `0002-ORFBO`, demographics, services, charges, `Customer Status` Stayed 4,720 / Churned 1,869 / Joined 454, `Churn Category`, `Churn Reason`), `telecom_data_dictionary.csv`, `telecom_zipcode_population.csv`; the Kaggle text dates it "Q2 2022". IBM's base sample (Cognos Analytics 11.1.3, community.ibm.com, 2019) has the same Demographics, Location, Population, Services and Status tables with `Churn Category` and `Churn Reason`, and the same 1,869 churners as the Kaggle `blastchar/telco-customer-churn` cut.
- Use case: a telecom's retention team scoring subscribers; not reached, as the rows are invented teaching data.
- Siblings and duplicates: `ibm_telco_customer_churn` (`No`, AHDS: "Sample data set, not real"); better real data for the task was found for that record: `orange_belgium_churn_uplift` (`TBD -> Yes`). External collections: arXiv 2611.12942 (calls it a fictional teaching dataset).
- Papers and pages: arXiv 2611.12942.
- Metric: none from a source (a BI challenge without a prediction score); not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 25: "Tabular Foundation Models vs Tuned Gradient Boosting for Telecom Churn: A Profit- and Calibration-Aware Evaluation" (https://arxiv.org/abs/2611.12942).
- Telecom customer churn by Maven Analytics: binary churn; 6,589 x 34, 28.4% churn; access: open; the paper's use: same protocol; no significant difference after Holm; remarks: Fictional teaching dataset (per the paper); likely derived from IBM Telco sample data (California, Q2), so AHDS like ibm_telco_customer_churn.
