---
unique_name: bls_oews_metro_occupational_employment_2025
name: 'BLS OEWS May 2025: employment and wages by occupation per metro area'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: One Moment'
- 'Entities: Recur'
original_source: GOV Website
year: '2026'
collection_period: '2025'
domain: social science
problem_type: Regression
source_links:
- https://www.bls.gov/oes/tables.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 2: the BLS Occupational Employment and Wage Statistics estimates for May 2025, employment and wages per occupation in each metropolitan area; a newer release of the source behind the Mulan `oes97`/`oes10` sets, but the published table is a set of survey estimates, and the Mulan task (predict some occupations' employment in a city from others) has a weak decision behind it.
- Source: US Bureau of Labor Statistics, OEWS, May 2025 estimates (tables page above), public domain; a semiannual establishment survey pooled over three years into each May estimate. As published: per area x occupation (SOC) rows with employment, employment per 1,000 jobs, location quotient, hourly and annual mean and percentile wages; some cells suppressed. The release date (spring 2026) is from the BLS schedule, not re-read.
- Use case (USE rules, honestly): who acts on a prediction of one occupation's metro employment from the others? Plausible readings: BLS or a regional planner filling suppressed cells (an approximate fit, BLS itself suppresses for confidentiality, so the filled value would undo the suppression), or a labour-market analyst estimating wages for an occupation in a metro from its occupation mix. Neither is a decision the Mulan sets were built for; they were built to test multi-target methods. Weak, not absent: no fast reject (USE rules need a decision no reading fits).
- Collection: one reference period (May 2025, three years of panels pooled); metros and occupations recur across rows. Type `Survey` (data releases of a survey).
- Split: walk [SUR.meets] cells the survey did not publish, inside what it covered → Fill-in step → [FILL.scattered] scattered cells → [FILL.units] a metro has many occupation rows → leaf [L-FILL.unit] (Grouped · `RetrospectiveFillIn`, whole metros); open: the row unit (metro wide, as Mulan, or metro x occupation long).
- Siblings and duplicates: `oes97_occupational_employment`, `oes10_occupational_employment` (Mulan, the same source's 1997 and 2010 releases): a version of the same source (PROV-6); the curator decides which one enters; this one is newer and wider. External collections: OpenML carries oes97/oes10 (Mulan), not this release.
- Better data: found as better data for `oes97_occupational_employment` and `oes10_occupational_employment`.
- Papers and pages: BLS OEWS methods page; Spyromitros-Xioufis et al. 2016 (Mulan oes).
- Metric: none found (a statistical release), so the fallback (`rmse` on log employment or wage).
- Risks for /add-dataset: targets are model-based survey estimates (relative standard errors published beside them); suppressed cells ("**") are missing not at random; derived columns (per 1,000 jobs, location quotient) restate employment (LEAK-10); choosing one target among hundreds of occupations. Fetched by direct XLSX download from bls.gov (BLS blocks some automated clients; a browser user-agent may be needed).
- Priority: gap + (social science thin), use case 0 (weak), source + (BLS), shape 0 (wide or long reshaping), risk - (PROV-6 version of two records, estimates as targets).
