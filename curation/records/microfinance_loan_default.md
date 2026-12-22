---
unique_name: microfinance_loan_default
name: MicroFinance (Kozodoi et al. 2025)
checked_by:
- AI (UNVERIFIED)
- Andrej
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

CC (2026-12-12, Andrej): leave it TBD for now (Review issue 1, D): the record stays `TBD -> Yes`, not added; no request to the benchmark's authors yet.

## Review

**Outcome:** not added; screened `TBD -> Yes`, priority 2. No public copy of the MicroFinance data was found, so its source is the first thing to settle.

**Main points:** Where does the MicroFinance data come from (issue 1)?

**Issues for Andrej:**

1. **Where does the MicroFinance data come from?**

   * **Problem:**
     - Baesens et al. 2026 (arXiv 2605.18147, Table 2) list PD8 MicroFinance (158,700 rows, 2,986 variables, 37.8% default) as public, and their repository's README says "All 14 PD datasets are public", but they cite only Kozodoi et al. 2025, whose Monedo micro-loans from Spain (59,593 applications, 2,409 features) come with no data statement.
     - The repository's code names the dataset "algorithmwatch" with 31,740 rows, one fifth of 158,700, and no public copy turned up on Kaggle, OpenML, Zenodo or GitHub.
   * **Background:** Kozodoi, Lessmann et al., "Fighting sampling bias", EJOR 2025 (arXiv 2407.13009), section 6.2, describe the data as provided by the FinTech company Monedo (formerly Kreditech, insolvent in 2020); the repository is https://github.com/andreasgoethals/TabPFNCredit.
   * **Effect on the task:** none until the file is found; without a traceable source the data cannot be checked for what its rows and columns are[^i1prov1].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ask the benchmark's authors and mark `Data Requested` | write to Goethals and Baesens: what "algorithmwatch" is and where it comes from | the people who hold the file; settles public or private | an answer may take weeks |
     | B | Ask Kozodoi and Lessmann for the Monedo data | request the Spanish micro-loan data of their 2025 paper | the cited source | may not be the file the benchmark used |
     | C | Retire as `Not Available (from Paper))` now | the record gets `No` | closes the record | the benchmark calls it public, which nobody has checked with its authors |
     | D | Leave as TBD (implemented) | no action, the record stays `TBD -> Yes` | no effort | the question stays open |

   * **Recommendation:** A: the benchmark's authors know which file they used; B next if they point to Monedo. **Decision:** A, B, C or D?

   **Notes for the AI:** on an answer, put the download link or DOI into `source_links` and update the screening (source, period, whether the columns are anonymised); if the data is private, set `Data Requested` while a request is pending and `Not Available (from Paper))` once it is refused.

   [^i1prov1]: **PROV-1** (Must): the data comes from a known source, so we can tell what it is. **PROV-8** (Must): the source is where the data was first published.

   **Andrej (2026-11-30, verdict dont):** leave the record out.

   **Answer (AI, 2026-11-30):** your `dont` leaves the record out on access alone, before anyone has asked the benchmark's authors; what sets it apart from heritage_health_prize, where access alone decided no verdict, and from the churn-paper records that kept `Data Requested` while a request was pending?

   * **Problem:**
     - The benchmark's README calls all 14 PD datasets public, and nobody has asked its authors (Goethals, Baesens) what their "algorithmwatch" file is, so "cannot be obtained", which `Not Available (from Paper))` needs, is not shown[^mr1].
     - Your call of 2026-10-30 ("Data on request shall be a TBD") keeps a record on its merits until the data is in hand; the churn-paper records that are `No` with this marker rest on "too old to request", which does not hold for a 2026 benchmark[^mr2].
     - One fact may set this case apart: Monedo, which held the data, has been insolvent since 2020, so there may be no holder left who could release it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | `No` with `Not Available (from Paper))` as an exception | the record closes; the CC line names the fact: the holder insolvent since 2020, no public copy found | closes the record; names what sets it apart | the benchmark had a copy from somewhere, and its authors have not been asked |
     | b | Ask first (issue option A) | write to Goethals and Baesens, set `Data Requested`, the record stays `TBD -> Yes` until they answer | follows the 2026-10-30 call; one e-mail settles public or private | the record stays open for weeks |
     | c | Leave it out on the merits | `No`: application-time credit default is well covered by public data (home_credit_default_risk, bondora_p2p_loan_default, loan_default_prediction_challenge) | a verdict on the merits, not on access | no marker names "already covered"; never weighed in screening |

   * **Recommendation:** b: one e-mail tests the README's "public"; a is fine if you weigh the insolvency as the fact that sets the case apart. **Decision:** a, b or c?

   [^mr1]: The marker `Not Available (from Paper))`: a paper's data that is not public and cannot be obtained. **PROV-1** (Must): only the end of a search counts.
   [^mr2]: **EV-4** (Must): access alone decides no verdict. The `Available on Request` marker (Andrej, 2026-10-30): "Data on request shall be a TBD".

   **Andrej (2026-12-12, ok):** leave it TBD for now.

   **Resolved (2026-12-12, Andrej):** D, as implemented: the record stays `TBD -> Yes`, not added, with no request sent; the "don't" verdict is withdrawn. Reopen when the source is asked or found.
