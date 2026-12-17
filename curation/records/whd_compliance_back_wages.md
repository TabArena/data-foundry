---
unique_name: whd_compliance_back_wages
name: DOL Wage and Hour compliance actions
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 2005-2026
original_data_state: One Table
source_links:
- https://enforcedata.dol.gov/views/data_catalogs.php
- https://catalog.data.gov/dataset/wage-and-hour-division-compliance-action-data
- https://dataportal.dol.gov/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: fewer than 3 tables: the release is one row per concluded WHD case (with act-level violation counts as columns), not a relational database; "violations found / back wages" for concluded cases only, and the case open and close dates are not published.
- Source: US DOL Wage and Hour Division, "Wage and Hour Division Compliance Action Data" (data.gov catalog read 2026-12-17: "all concluded WHD compliance actions since FY 2005", whether violations were found, back wages, employees owed, civil money penalties; updated quarterly; public domain); the enforcedata.dol.gov catalog (403 from here) is being retired for dataportal.dol.gov; a DataLumos archive lists the tables WHD Whisard, Data Dictionary and Metadata. Tables: one data table (`whd_whisard`) plus its dictionary; 1 table, no child histories (an employer's earlier cases could be joined by name, an entity resolution we would build). Entity: the concluded case; count not read (scout: 300k+, unverified). `original_data_state` set to `One Table`.
- Use case: WHD chooses employers for directed investigations and triages complaints; the target (any violation, or back wages > 0) is ours and is observed only for investigated cases (fine under the granted-loans precedent); fit approximate. Collection: findings start and end dates per case ("Findings Start Date and Findings End Date are not equal to Case Open Date and Case Close Date, which are not included"); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on the findings end date); open: no case open date, so the prediction moment must be approximated.
- Siblings and duplicates: none (grep Wage and Hour, WHISARD, enforcedata); `osha_inspection_violations` is the same inspection-outcome task at OSHA. External collections: none found.
- Papers and pages: the catalog and DataLumos pages above.
- Metric: none found (no competition or paper read); fallback.
- Risks for /add-dataset: every count and amount column is an outcome (LEAK-10); case selection (complaint-driven); employer identity by name and address only. Licence/access: public domain, open download.
- Priority: gap 0, use case 0 (decision ours), source + (DOL, dictionary), shape 0 (one table: the relational ask fails), risk - (outcome columns, no open date).
