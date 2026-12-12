---
unique_name: cex_household_budget_shares
name: 'Consumer Expenditure Survey interview PUMD: spending by category (BLS)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- No Good Target (yet)
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 1980-2025
domain: social science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.bls.gov/cex/pumd_data.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 3, `No Good Target (yet)`: the Consumer Expenditure Interview Survey's spending of each consumer unit by category, a long documented federal series whose households are interviewed in up to four consecutive quarters, but the source names no decision made with one household's predicted spending; a next-quarter task on the panel is possible, as our reading only.
- Source: U.S. Bureau of Labor Statistics, CE public-use microdata (PUMD): Interview files 1980-1981 and 1984-2025, Diary files 1980-1981 and 1990-2025, in SAS, Stata and CSV; October and November 2025 are missing (a lapse in appropriations). The PUMD page states no purpose; the CE is the source of the CPI's expenditure weights (BLS's own aggregate use). Rows per year not stated on the page (the search's lead: about 20,000 consumer-unit quarters a year with about 800 variables, not recounted).
- Multi-target set: expenditure by category (food at home, food away, housing, apparel, transportation, health care, entertainment and others) per consumer unit and quarter. As budget shares the targets sum to one and the joint distribution matters; as dollar levels per-target prediction suffices for most uses.
- Use case: none named. Reading: a retailer or planner predicting a household's next-quarter spending by category from its earlier interview and demographics; not in the source. Collection: consumer units interviewed in up to four consecutive quarters, each interview dated by its quarter; units recur with an id; type `Panel Data` (SPLIT-34 rule 1, to confirm on the files that most units give two or more interviews).
- Split: leaf open at [PAN.when]: predicting after the panel for the same units ([PAN.calendar], a shared calendar, Order and windows step, [L-ORDER.windows]) or for new units ([L-PAN.new-units]); the use case decides.
- Siblings and duplicates: no CE record. External collections: none found.
- Better data: none found (the CE is the U.S. household expenditure survey).
- Papers and pages: the PUMD page (https://www.bls.gov/cex/pumd_data.htm), its getting-started guide and dictionaries.
- Metric: none found (BLS page); the fallback per target.
- Risks for /add-dataset: the target and use case (SEL-3, USE-1); summary columns that add up the targets (total expenditure and its aggregates, LEAK); top-coding of incomes and some expenditures; joins across FMLI, MTBI and the other interview files; a recall period of three months per interview.
- Priority: gap + (social science thin, 3), use case 0, source + (BLS documentation), shape + (decades of quarterly households, panel structure), risk - (no target with a decision).
