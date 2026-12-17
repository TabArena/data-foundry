---
unique_name: uk_charity_register_removal
name: Charity Commission register of charities (full download)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Read Later'
original_source: GOV Website
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://register-of-charities.charitycommission.gov.uk/en/register/full-register-download
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: the Charity Commission's daily register extract for England and Wales in 13 tables (charities, their annual returns, finances, trustees, events), 359,455 charities of which 187,518 removed; removal of a charity that ceased or does not operate, or a late annual return, from its return history and structure, is a real regulator task, but the extract keeps old returns almost only for removed charities.
- Source: Charity Commission for England and Wales, "Data download service" (register-of-charities.charitycommission.gov.uk, read 2026-12-17): "provides a daily extract of publicly available data in both JSON and tab delimited formats"; "All content is available under the Open Government Licence v3.0"; a Data definition (Word). Tables: `charity`, `charity_annual_return_history`, `charity_annual_return_parta`, `charity_annual_return_partb`, `charity_area_of_operation`, `charity_classification`, `charity_event_history`, `charity_governing_document`, `charity_other_names`, `charity_other_regulators`, `charity_policy`, `charity_published_report`, `charity_trustee`. Measured on the 2026-12-17 extract: `charity` 399,687 rows, 359,455 main charities (linked number 0), 171,937 `Registered` and 187,518 `Removed`, about 3,600-5,800 removals a year 2012-2026, with `date_of_registration`, `date_of_removal`, latest income and expenditure, `charity_insolvent`, `charity_in_administration`; `charity_event_history` 703,135 events, of which 219,375 removals, with reasons ("Ceased to exist" 100,615, "Does not operate" 41,409, "Amalgamated" 21,759, fund transfers, "Voluntary removal" 6,682, ...); `charity_annual_return_history` 1,254,664 returns with `reporting_due_date`, `date_annual_return_received`, `date_accounts_received`, income, expenditure, `accounts_qualified`.
- Tables and joins: the task needs at least 4 tables on `registered_charity_number` (and `organisation_number`): `charity` 1:1 (entity, 359,455 charities), `charity_annual_return_history` and parts A/B 1:n per financial year, `charity_trustee` 1:n, `charity_classification` and `charity_area_of_operation` 1:n, `charity_event_history` 1:n (dated events, and the label). The merge is non-trivial: return histories (income trend, lateness of past returns), trustee counts and overlaps, classifications to aggregate.
- Use case: the Commission, which removes charities that have ceased to exist or do not operate and chases late annual returns, would score registered charities for which to contact or remove next; candidate targets are a removal for "ceased" or "does not operate" within 12 months of a reference date, or the next return received after `reporting_due_date` (both in the data, no rule of ours needed beyond the window). Fit approximate (the source names no prediction). Collection `Samples: Over Time`, `Time: Dated` (return periods, event dates), `Target: Varying Delay`, `Entities: Recur` (a charity's yearly returns), `Features: Read Later` (trustees, classifications and contact fields are as of the extract); type `Panel Data` (charities at yearly returns).
- Split: leaf [L-ORDER.windows] because [PAN.when] predict after, [PAN.units] the same and new charities, [PAN.calendar] a shared calendar (financial-year ends), then windows on the reference date; open: how many reference years the history depth allows (below).
- Siblings and duplicates: none (grep Charity Commission, charity register); `pva_revenue_prediction_kddcup98` is about donors, another task. External collections: none found.
- Papers and pages: the download page and its Data definition (not opened); the Commission's register statistics.
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: decisive, measured: of the 392,130 returns with a financial period ending in 2020 or earlier, 391,665 belong to removed charities and 465 to registered ones (from 2021 on both have returns: 2022 has 149,154 registered and 22,644 removed), so the extract keeps only about five years of returns for registered charities; any feature over a longer history gives removal away (LEAK-13 to LEAK-15, `Class-dependent Recording`), and reference dates must sit where both classes keep their history (2021 on), which leaves few windows; whether removed charities keep their trustees, classifications and areas in the extract is to be checked the same way; `date_of_removal`, `charity_registration_status`, removal events and post-reference returns are the label (LEAK-10); amalgamations and fund transfers are removals of another kind (target definition). Open, OGL v3; a script can fetch the zips from the Commission's blob store.
- Priority: gap 0 (no domain value fits well; binary and temporal are covered), use case 0 (the regulator's decision is ours to state), source + (the Commission's extract with a data definition), shape + (359,455 charities, 13 tables with histories), risk - (history kept by status, our own target window).
