---
unique_name: ibm_aml_hi_small
name: IBM AML transactions (HI-Small)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2611.18914
original_source: Kaggle
year: '2023'
collection_period: Not applicable (generated)
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): transfers and laundering labels written by IBM's agent-based generator, not observed.
- Source: Altman E, Blanuša J, von Niederhäusern L, Egressy B, Anghel A, Atasu K, "Realistic Synthetic Financial Transactions for Anti-Money Laundering Models", NeurIPS 2023 Datasets and Benchmarks (arXiv 2306.16424); data on Kaggle (ealtman2019, CDLA-Sharing 1.0), six sets (HI/LI x Small/Medium/Large); HI-Small about 5.1 million transfers. The page: "IBM generated this data from IBM-internal models"; "This *synthetic transaction data* from IBM avoids these problems"; "based on a virtual world inhabited by individuals, companies, and banks"; "it is straightforward for the generator to label individual transactions as laundering or legitimate".
- Use case: a bank's AML team flags transfers for investigation (real), but rows and labels come from the generator, so a model learns the simulator's rules; arXiv 2611.18914 (Section 7.6) shows "a simulation artifact lets a date rule reach F1 0.482". Collection period `Not applicable (generated)`; no collection type fits a generated table.
- Siblings and duplicates: none (grep "laundering", "AML", "ealtman2019", "2306.16424" over the records and the draft-PR records, 2026-12-01).
- Better data: none public with real labels known to us (real AML labels are restricted, as the page says); not searched further.
- Papers and pages: Altman et al. 2023; Egressy et al. 2024 (Multi-GNN, arXiv 2306.11586, minority-class F1 on a day-based split); arXiv 2611.18914, Section 7.6 (re-examination).
- Metric: F1 of the laundering class (Altman et al.; Egressy et al.). Not applicable after the reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 36: "How Much Do Foundation Models Add to Gradient Boosting on Financial Event Sequences?" (https://arxiv.org/abs/2611.18914).
- IBM AML transactions (HI-Small): binary laundering per transfer; 5.1M transfers; access: open; the paper's use: re-examination of Multi-GNN day-based split; F1 of the laundering class; remarks: SYNTHETIC (agent-based simulator); a date rule exploits a simulation artifact.
