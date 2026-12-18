---
unique_name: epa_nrsa_2018_2019_benthic_macroinvertebrates
name: 'US National Rivers and Streams Assessment 2018-19: benthic macroinvertebrates with water chemistry (EPA)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 2018-2019
domain: environmental science & climate
problem_type: Regression
source_links:
- https://doi.org/10.23719/1531934
- https://catalog.data.gov/dataset/national-rivers-and-streams-assessment-2018-2019-date-files-for-report-national-rivers-and
- https://www.epa.gov/national-aquatic-resource-surveys/data-national-aquatic-resource-surveys
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> Yes`, priority 2: the EPA's 2018-19 probability survey of US rivers and streams (about 1,851 sites), with benthic macroinvertebrate counts and a benthic multimetric index beside water chemistry and physical habitat from the same visit; a documented public survey, but the target must be chosen and the files joined.
- Source: US EPA National Aquatic Resource Surveys, National Rivers and Streams Assessment 2018-19 (data page above; data.gov entry doi 10.23719/1531934), public domain. As published: separate CSV files with metadata (site information, benthic counts, benthic MMI and condition, water chemistry, physical habitat, landscape), joined by `UNIQUE_ID` and visit; earlier waves 2008-09 and 2013-14 on the same page.
- Use case: EPA and states estimate the biological condition of stream reaches not sampled from chemistry, habitat and catchment, and attribute impairment to stressors (the NRSA report's relative-risk analysis); fit approximate. Collection: one survey wave over two field seasons, visits dated; some sites visited twice (revisits). Type `Survey` (probability design).
- Split: walk [SUR.meets] reaches the survey did not sample, inside the conterminous US → Fill-in step → [FILL.scattered] whole sites → [FILL.key] site id → leaf [L-FILL.whole] (Grouped · `RetrospectiveFillIn`, whole sites); open: none beyond pooling waves (sites recur across waves).
- Siblings and duplicates: `epa_national_lakes_assessment_2017` (same programme, lakes, `TBD -> Yes`, priority 2): another water body type and target, distinct (PROV-7). No other NRSA record. External collections: none found.
- Better data: found as better data for `wq_slovenian_river_bioindicators`.
- Papers and pages: EPA NRSA 2018-19 report; data page above.
- Metric: none found (the report gives condition classes, not a prediction score), so the fallback (`rmse` on the benthic MMI, or a multiclass score on the good/fair/poor class).
- Risks for /add-dataset: the MMI and condition class are computed from the counts (LEAK-10: counts cannot be features for them); condition thresholds per ecoregion; long-format chemistry to pivot; survey weights are weights of the design, not training weights; pooling three waves would triple the rows (a version question, PROV-6). Fetched by direct CSV download.
- Priority: gap 0, use case + (EPA's condition estimates), source + (EPA survey with metadata), shape 0 (about 2,000 visits, joins), risk - (target choice and derived-label leak).
