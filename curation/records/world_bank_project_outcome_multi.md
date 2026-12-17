---
unique_name: world_bank_project_outcome_multi
name: World Bank Projects, IBRD/IDA credits, contract awards and IEG ratings (join on project id)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
original_source: GOV Website
domain: finance
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://financesone.worldbank.org/contract-awards-in-investment-project-financing/DS00005
- https://datacatalog.worldbank.org/search/dataset/0038059
- https://financesone.worldbank.org/d/DS01004
- https://financesone.worldbank.org/d/DS00053
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: World Bank projects joined on the project id with their contract awards, IBRD/IDA loan and credit statements and the IEG outcome rating, so a project's eventual rating can be predicted during implementation from its awards and disbursements so far; the same target as `ieg_world_bank_project_outcome`, but a later prediction point with child histories.
- Source: World Bank Group, Finances One and the Data Catalog (CC BY 4.0): IEG project ratings (DS00053, 12,643 rated projects, latest rating per project; Data Catalog 0038059); Contract Awards in Investment Project Financing "Since FY 2020" (DS00005, 302,863 rows, daily, keyed by WB Contract Number; read 2026-12-17) and "since FY 2001 - FY 2016" (DS01004, 146,802 rows, retired, data as of 2022-03-11; from the reject check); the Projects API and the IBRD and IDA statements of loans and credits (monthly snapshots for IBRD since 2011, `ibrd_loans_historical_snapshots`). Tables the task needs, on the project id: project (entity, 1 row; approval-time attributes) 1:n contract awards, 1:n loan/credit snapshots (disbursements, cancellations), 1:1 IEG rating (label): about 4-5 tables, 2-3 one-to-many histories; table count and project-id coverage unverified. Entity: a rated World Bank project, about 12,643. Sibling: `ieg_world_bank_project_outcome` (`TBD -> Yes`, priority 2) predicts the same rating at approval from the single ratings table; the curator keeps both or merges them as versions of one task (PROV-6).
- Use case: Bank management flagging projects at risk during implementation to focus supervision and restructuring; Geli, Kraay and Nobakht, "Predicting World Bank Project Outcome Ratings", WPS 7001 (2014), use characteristics observed early in a project's life to predict eventual IEG ratings of active projects. Fit approximate (their inputs include internal implementation ratings). Collection `Samples: Over Time`, `Time: Dated` (approval, contract signing, snapshot dates), `Target: Varying Delay` (the rating arrives after closing and evaluation); type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] the use case predicts after the data for new projects: windows on the approval year or the prediction date; open: the prediction point (years after approval) and the country as a grouping candidate inside the windows (SPLIT-13).
- Siblings and duplicates: `ieg_world_bank_project_outcome` (above); `loan_ibrd`, `ibrd_loans_historical_snapshots`, `worldbank_ida_statement_of_credits` hold the loan tables that join by project id. External collections: none found.
- Papers and pages: Geli, Kraay and Nobakht 2014 (abstract); Denizer, Kaufmann and Kraay, J Dev Econ 2013 (not read).
- Metric: none found (WPS 7001 abstract, dataset pages), so the fallback `roc_auc` for satisfactory against unsatisfactory (MET-1).
- Risks for /add-dataset: table count and project-id match unverified (DS01004 and DS00005 rows keyed by Contract Number; a project id column unconfirmed); contract awards missing for FY2017-2019 between the two award sets; every child table needs an as-of cut at the prediction date (snapshots and awards after it leak the project's course); the IEG evaluation columns (bank performance, quality at entry, quality of supervision, M&E quality, evaluation year and type, closing year) go (LEAK); country classifications may be current values. Licence/access: CC BY 4.0, open downloads and APIs, scripted.
- Priority: gap 0, use case + (named by Bank economists), source + (the Bank's documented open datasets), shape + (12,643 rated projects, award and loan histories), risk - (unverified join coverage and the award gap).
