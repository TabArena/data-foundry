---
unique_name: ibm_tabformer_card_fraud
name: IBM TabFormer credit card transactions
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2611.18914
original_source: Github
year: '2020'
collection_period: Not applicable (generated)
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://github.com/IBM/TabFormer
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): IBM's own README calls the 24 million card transactions synthetic.
- Source: Padhi I, Schiff Y, Melnyk I, et al., "Tabular Transformers for Modeling Multivariate Time Series", ICASSP 2021 (arXiv 2011.01843); data in github.com/IBM/TabFormer (`data/credit_card`, Git LFS or an IBM Box link). README: "A synthetic credit card transaction dataset"; "There are 24M records with 12 fields" (24.4 million transactions from 2,000 users and 6,139 cards between 1991 and 2020, arXiv 2611.18914, Section 7.6).
- Use case: an issuer flags fraudulent card transactions (real), but the rows and fraud labels are generated; arXiv 2611.18914 (Section 7.6) finds the last-10% test follows a change in the generated fraud pattern. Collection period `Not applicable (generated)`.
- Siblings and duplicates: none (grep "tabformer", "2011.01843" over the records and the draft-PR records, 2026-12-01); real card-fraud records exist (e.g. `ieee_fraud_detection`).
- Better data: real card-fraud data already has records (`ieee_fraud_detection`); not searched further.
- Papers and pages: Padhi et al. 2021; arXiv 2611.18914, Section 7.6 (re-examination; AUPRC and F1).
- Metric: AUPRC and F1 in the re-examination; none fixed by IBM. Not applicable after the reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 36: "How Much Do Foundation Models Add to Gradient Boosting on Financial Event Sequences?" (https://arxiv.org/abs/2611.18914).
- IBM TabFormer credit card transactions: binary fraud per transaction; 24.4M transactions, 2,000 users, 1991-2020; access: open; the paper's use: re-examination (last 10% as test; AUPRC, F1); shows the test follows a change in fraud pattern; remarks: SYNTHETIC (simulated by IBM); listed for completeness, not a real dataset.
