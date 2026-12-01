---
unique_name: bnlearn_bayesian_network_samples
name: hailfinder / healthcare / insurance
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.13001
original_source: Website
collection_period: Not applicable (generated)
domain: Other
problem_type: Other
original_data_state: Other
source_links:
- https://www.bnlearn.com/bnrepository/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the six tables (hailfinder, healthcare, insurance, magic-irri, mehra, sangiovese; 20,000 rows each) are samples drawn from expert-built or fitted Bayesian networks of the bnlearn repository, which publishes the networks, not data; OTBench takes them from TabStruct because "their data-generating mechanisms ... are specified in advance".
- Source: bnlearn Bayesian network repository (Scutari), networks in BIF/DSC/NET/RDS; the sampled tables are TabStruct's (Jiang et al., 2026), used again by OTBench (arXiv 2611.13001).
- Use case: none; the tables serve to test whether a generator recovers a known structure.
- Siblings and duplicates: none in `curation/records/` (not `insurance` or `insurance_dataset`, which are real Kaggle data).
- Papers and pages: https://www.bnlearn.com/bnrepository/; arXiv 2611.13001 (OTBench, SCM track, fixed 80/20 split, structural-fidelity scores).
- Metric: none for prediction (structural fidelity of generators); not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 24: "One Table, Many Queries: Benchmarking Generalist Tabular Models Across Generation, Imputation, and Prediction" (https://arxiv.org/abs/2611.13001).
- hailfinder: 3 classes, 20,000 x 55 (all categorical); access: open; the paper's use: OTBench structural (SCM) track from TabStruct: fixed 80/20 split; used for structural-fidelity evaluation of generators, reported separately; remarks: SYNTHETIC: rows sampled from a bnlearn Bayesian network as in TabStruct (Jiang et al., 2026); not real data, not a candidate. Discrete Bayesian network (severe-weather forecasting expert model).
- healthcare: regression, 20,000 x 6; access: open; the paper's use: OTBench structural (SCM) track from TabStruct: fixed 80/20 split; used for structural-fidelity evaluation of generators, reported separately; remarks: SYNTHETIC: rows sampled from a bnlearn Bayesian network as in TabStruct (Jiang et al., 2026); not real data, not a candidate. Conditional linear Gaussian Bayesian network.
- insurance: 4 classes, 20,000 x 26 (all categorical); access: open; the paper's use: OTBench structural (SCM) track from TabStruct: fixed 80/20 split; used for structural-fidelity evaluation of generators, reported separately; remarks: SYNTHETIC: rows sampled from a bnlearn Bayesian network as in TabStruct (Jiang et al., 2026); not real data, not a candidate. Discrete Bayesian network (car insurance risk expert model). Not the record insurance.md (Kaggle health insurance lead) or insurance_dataset.md.
- magic-irri: regression, 20,000 x 63; access: open; the paper's use: OTBench structural (SCM) track from TabStruct: fixed 80/20 split; used for structural-fidelity evaluation of generators, reported separately; remarks: SYNTHETIC: rows sampled from a bnlearn Bayesian network as in TabStruct (Jiang et al., 2026); not real data, not a candidate. Gaussian Bayesian network (MAGIC rice population).
- mehra: regression, 20,000 x 23; access: open; the paper's use: OTBench structural (SCM) track from TabStruct: fixed 80/20 split; used for structural-fidelity evaluation of generators, reported separately; remarks: SYNTHETIC: rows sampled from a bnlearn Bayesian network as in TabStruct (Jiang et al., 2026); not real data, not a candidate. Conditional linear Gaussian Bayesian network.
- sangiovese: 16 classes, 20,000 x 14; access: open; the paper's use: OTBench structural (SCM) track from TabStruct: fixed 80/20 split; used for structural-fidelity evaluation of generators, reported separately; remarks: SYNTHETIC: rows sampled from a bnlearn Bayesian network as in TabStruct (Jiang et al., 2026); not real data, not a candidate. Conditional linear Gaussian Bayesian network (wine grape quality).
