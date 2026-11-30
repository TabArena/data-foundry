---
unique_name: microfinance_loan_default
name: MicroFinance (Kozodoi et al. 2025)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
domain: finance
problem_type: Binary Classification
source_links:
- https://arxiv.org/abs/2605.18147
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 2: online micro-loan default at application on a large real lender's data (158,700 loans, 2,986 features in the benchmark that cites it), but no public copy has been found yet, so the source is the first thing to settle.
- Source: Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction" (arXiv 2605.18147), Table 2, PD8 "MicroFinance": 158,700 rows, 2,986 variables, 37.8% default, source cell "Kozodoi et al., 2025" only. Kozodoi, Lessmann, Alamgir, Moreira-Matias, Papakonstantinou, "Fighting sampling bias", EJOR 324(2):616-628, 2025 (arXiv 2407.13009), section 6.2: "The real data is provided by a FinTech company, Monedo, and consists of micro-loans issued to customers in Spain", 59,593 applications x 2,409 features, bad rate 39% among accepts; no data availability statement. Another Monedo extract: Kim, Lessmann et al. (arXiv 2308.02680), 129,457 x 3,123, also no statement. Monedo (formerly Kreditech) went insolvent in 2020.
- Public or not: Baesens et al. mark only PD13, PD14 and LGD3-LGD7 as "Proprietary"; the benchmark repository (https://github.com/andreasgoethals/TabPFNCredit) says "All 14 PD datasets are public", and its chunked-inference code names a dataset "algorithmwatch" with 31,740 rows x 500 features (31,740 = 158,700 / 5, one CV fold). No public copy found on Kaggle, OpenML, Zenodo, Kozodoi's or Humboldt-WI's GitHub, or AlgorithmWatch's repositories (OpenSCHUFA does not fit). Not `Not Available (from Paper))`: the benchmark calls it public, so the reject did not stand.
- Use case: a lender scores an online micro-loan application and accepts or rejects it; fit direct if the rows are applications with outcomes; collection: applications over time, outcome after the loan term (`Target: Fixed Delay` likely), dates unknown in this copy; type `Database Snapshot` (assumed).
- Split: leaf not reached: the copy, its columns and any date are unknown; open: everything that depends on the file.
- Siblings and duplicates: none with Monedo or Kreditech data (grep of the records); same task on public data: `home_credit_default_risk`, `loan_default_prediction_challenge`, `african_credit_scoring_challenge`, `bondora_p2p_loan_default`.
- Better data: none found (data scout, 2026-11-30); public same-task data already on record above, and `bondora_p2p_loan_default` (European consumer P2P loans 2009-2020, about 200k) as a new record.
- Metric: Baesens et al. rank PD methods on AUC among several criteria (MET-5), so the fallback `roc_auc`; inputs none.
- Risks for /add-dataset: find the file first: ask the benchmark's authors what their "algorithmwatch" dataset is and where it comes from; if private, mark `Data Requested` and write to Kozodoi or Lessmann; if public, trace it to its first release (PROV-8), check whether it is the Spanish Monedo data, its period, and whether the 2,986 columns are anonymised (`Anonymized`); application-time columns only (LEAK-10).
- Priority: gap 0 (finance 18 accepted, binary not thin), use case + (application scoring on a real lender's micro-loans), source 0 (a peer-reviewed paper, but no traceable copy), shape + (158,700 rows, wide), risk - (no public copy found).

Found as a public dataset of Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison" (arXiv 2605.18147, Table 2, PD8 MicroFinance): 158,700 rows, 2,986 variables, default rate 37.8%; cited as Kozodoi et al., 2025, no link given.
