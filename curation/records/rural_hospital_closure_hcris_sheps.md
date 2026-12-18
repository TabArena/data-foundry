---
unique_name: rural_hospital_closure_hcris_sheps
name: Rural hospital closure from Medicare cost reports (HCRIS) + Sheps Center closure list + Provider of Services + Care Compare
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
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Other
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.shepscenter.unc.edu/programs-projects/rural-health/rural-hospital-closures/
- https://www.cms.gov/data-research/statistics-trends-and-reports/cost-reports/hospital-2010-form
- https://aspe.hhs.gov/reports/rural-hospitals-report
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: rural hospital closure or conversion in the next 1-3 years from the hospital's filed Medicare cost reports, a question the Sheps Center's own NC Rural Health Research Program studies (its Financial Distress Index) and ASPE modelled; the label list is short (198 closures and conversions since 2005, 155 since 2010) and joins to the cost reports by name and state, not by an id.
- Source: Sheps Center, "Rural Hospital Closures" (read 2026-12-17): 198 closures and conversions since January 2005 (110 complete, 88 converted), a sortable table with hospital, state, RUCA, CBSA, Medicare payment type, closure year, beds and services remaining, and a "Rural Hospital Closure Data for Download" file; no CCN in the table. CMS HCRIS hospital cost reports (form 2552-10, FY 2010 on): per year an RPT file (one row per cost report, keyed `RPT_REC_NUM`, with the provider CCN and fiscal period), NMRC (numeric cells: report, worksheet, line, column, value) and ALPHA (text cells); CMS Provider of Services file (yearly snapshot per CCN). Tables the task needs: 4-5 of ~6: closure list (label), RPT (1:N reports per hospital), NMRC and ALPHA (1:N cells per report, pivoted by worksheet: S-3 utilisation, G balance sheet, G-3 income), POS (lookup per year): a non-trivial merge with one history (yearly reports) and long key-value cells. Entity: rural hospital-year; ASPE counts 2,064 rural hospitals 2012-2023 (scout's reading of the ASPE brief, unverified by me).
- Use case: the Federal Office of Rural Health Policy and state offices of rural health target technical assistance and grants at hospitals at risk; the NC Rural Health Research Program publishes a Financial Distress Index for that purpose (named, not opened) and ASPE's "Determinants of Rural Hospital Closures or Conversions" models the same outcome (fit approximate: their outcome mixes distress signals). Collection: one cost report per hospital fiscal year, filed months after the year ends; closure year from the Sheps list; type `Panel Data`.
- Split: leaf [L-ORDER.windows] (later years of the same hospitals, shared calendar; windows by closure year); open: whether ~10-20 positives a year give three test windows (else [ORDER.exception] or a longer horizon).
- Siblings and duplicates: `hifld_hospitals` (`TBD -> 2nd Tier`): a hospital inventory with bed count as target, no overlap in task; no other HCRIS record (grep hcris, sheps, cost report). External collections: none found.
- Papers and pages: the Sheps closures page and download; ASPE rural hospitals report; HCRIS documentation on cms.gov.
- Metric: none found for a closure classifier (Sheps page, ASPE page); fallback `roc_auc` (MET-1).
- Risks for /add-dataset: few positives (155 since 2010) against ~2,000 hospitals; conversions to Rural Emergency Hospitals (2023 on) are excluded from the Sheps counts, which changes the outcome after 2023 (unclear target); hospitals about to close often stop filing or file late, so a missing last report is a strong signal that only exists in hindsight (`Class-dependent Recording` candidate, LEAK-10: use only reports posted before the cut); name-and-state matching of the list to CCNs; cost reports are revised (amended reports). Licence/access: HCRIS and POS are US government work, open download; the Sheps list has a download file and "Terms of use on the map data" behind a contact page (terms not stated; ask ncrural@unc.edu); no AI/ML clause seen.
- Priority: gap 0, use case + (Sheps and ASPE name the closure-risk question and the actors), source + (Sheps list, CMS documentation), shape + (~2,000 hospitals x years, yearly report history), risk - (155 positives, filing-behaviour leak, name matching).
