---
unique_name: patentsview_patent_forward_citations
name: USPTO PatentsView
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
original_source: GOV Website
collection_period: 1976-2025
domain: technology & internet
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://patentsview.org/download/data-download-tables
- https://www.uspto.gov/subscription-center/2026/patentsview-migrating-uspto-open-data-portal-march-20
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: USPTO PatentsView's disambiguated bulk tables of all US granted patents since 1976 (patent, inventors, assignees, CPC classes, citations); forward citations within 5 years of grant is a standard patent-value proxy built by our rule from the citation table of later patents; the use case (valuation, renewal or portfolio triage) is a reading, and the label counts other patents' references, so it needs a strict time cut.
- Source: USPTO Office of the Chief Economist, PatentsView (bulk download tables; Q4 2025 update covers data through 2025-12-31; moved to the USPTO Open Data Portal's Bulk Data Directory on 2026-03-20, the old link now redirects). Tables the task needs and joins: g_patent (one row per patent: grant date, type, number of claims, kind) 1-N g_patent_assignee N-1 g_assignee, 1-N g_inventor_disambiguated N-1 inventor (location), 1-N g_cpc_current, 1-N g_us_patent_citation (backward citations as features; forward citations, rows where the patent is cited, as the target), g_application (filing date): 6-8 tables, one-to-many children plus non-trivial histories (the assignee's and inventors' earlier patents and their citations). Entity the granted utility patent, about 8-9 million since 1976 (scout figure; the citation table has about 70 million rows per scout, not counted).
- Use case: none named by PatentsView; the literature uses forward citations as a value proxy (Hall, Jaffe and Trajtenberg) and predicts them for early valuation of patents (an IP manager or investor shortly after grant); the owner's real decision is the maintenance-fee renewal at 3.5, 7.5 and 11.5 years (USPTO maintenance fee events file, another table), which is a direct alternative target; fit approximate. Collection: patents dated by grant and filing dates; the citation count accrues over a fixed window after grant; type Dated Event Log.
- Split: leaf [L-ORDER.windows] (Temporal, windows on the grant date) because the use case meets newly granted patents [LOG.meets] and every patent is dated [ORDER.order]; the gap is the 5-year citation window (SPLIT-10); open: none.
- Siblings and duplicates: none (grep patentsview, uspto: the USPTO records are reaction-yield sets from patent text, other tasks; `melting_point_patents` likewise). External collections: none known for this task.
- Better data: none (PatentsView is the disambiguated source; Google Patents on BigQuery carries the same grants).
- Papers and pages: PatentsView release notes and data dictionaries; Hall, Jaffe and Trajtenberg (NBER patent citations); many papers on citation and value prediction (not read here).
- Metric: none found, so the fallback (a count regression; a binary "top decile of its cohort" variant is common in the literature).
- Risks for /add-dataset: the target comes from later patents' citation lists (cut each patent's window; examiner-added citations differ by era); counts depend strongly on grant year and technology (a temporal split with the full window matured, SPLIT-9); a heavy-tailed count (Two-Regime Zeros likely); size (subsample). Licence/access: PatentsView content under CC BY 4.0 (stated on the download pages before the move; re-check on the Open Data Portal); open bulk TSV downloads, scripted.
- Priority: gap 0, use case 0 (a reading), source + (USPTO documentation), shape + (6-8 tables, millions), risk - (target built from other rows, time cut).
