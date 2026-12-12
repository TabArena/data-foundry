---
unique_name: epa_national_lakes_assessment_2017
name: 'US EPA National Lakes Assessment 2017: chlorophyll-a, total N and total P per lake'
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
collection_period: '2017'
domain: environmental science & climate
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.epa.gov/national-aquatic-resource-surveys/nla
- https://www.epa.gov/national-aquatic-resource-surveys/data-national-aquatic-resource-surveys
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 2: the EPA's 2017 probability survey of US lakes with measured total nitrogen, total phosphorus and chlorophyll-a, which EPA scientists model from catchment, climate and lake features to predict nutrient and algal-bloom risk for about 112,000 unsampled lakes; about 1,200 visits in one survey, and the surveys of 2007, 2012 and 2022 hold the same task.
- Source: US EPA National Aquatic Resource Surveys, National Lakes Assessment 2017 (https://www.epa.gov/national-aquatic-resource-surveys/data-national-aquatic-resource-surveys): CSV files with TXT metadata, among them Site Information, Water Chemistry (with chlorophyll-a), Secchi, Profile, Physical Habitat, Algal Toxin, Landscape metrics (LandMets, lake basins and polygons), Condition Estimates; files join by UID and site id. Size from the search notes (1,210 visits, 1,113 lakes), not checked. US government data.
- Multi-target set: TN, TP and chlorophyll-a of one lake visit. The joint distribution matters: chlorophyll is driven by the nutrients, and Brehob et al. (below) predict chlorophyll from predicted TN and TP in a nested model; a trophic-state call needs the three together. Per-target prediction is also the published practice.
- Use case: EPA and state managers predict nutrient and chlorophyll levels for lakes not sampled, "identify potential nutrient pollution and chlorophyll-a hot spots" and prioritise lakes for monitoring (Brehob, Pennino, Handler, Compton, Lee, Sabo, "Estimates of Lake Nitrogen, Phosphorus, and Chlorophyll-a Concentrations to Characterize Harmful Algal Bloom Risk Across the United States", Earth's Future 12(8), 2024, doi:10.1029/2024EF004493: NLA, n = 2,062, three random forests, predictions for about 112,000 lakes); fit direct. Hill et al. 2018 (LakeCat, Freshwater Science, doi:10.1086/697966) did the same for eutrophication from NLA 2012. Collection: one summer's field visits, dated; some lakes visited twice; type `Survey` (a probability survey by design).
- Split: walk [SUR.meets] lakes the survey did not sample, inside the conterminous US it covers → Fill-in step → [FILL.scattered] whole lakes → [FILL.key] the site id → leaf [L-FILL.whole] (Grouped · `RetrospectiveFillIn`, whole lakes); open: none beyond pooling surveys (then revisits across surveys group by lake).
- Siblings and duplicates: none (grep National Lakes Assessment, NLA, LakeCat, national aquatic resource: only this record; `eu_lakes_*` are OTU tables, `No`). External collections: none found.
- Better data: the same programme's other surveys: NLA 2022 (water chemistry, site information and landscape files on the same page), NLA 2012 and 2007 (published elsewhere on the EPA site); pooled, they give about four times the visits and the dated rounds; a version question (PROV-6), the curator decides whether one survey or the pool enters. Brehob et al. used 2,062 visits.
- Papers and pages: Brehob et al. 2024; Hill et al. 2018; the NLA 2017 report.
- Metric: Brehob et al. report the variance explained per target (65% TN, 62% TP, 68% chlorophyll), one of several; fallback `rmse` on log concentrations (MET-3).
- Risks for /add-dataset: long-format chemistry to pivot and a join to site and landscape files (or LakeCat by COMID); condition classes and trophic state in the Condition Estimates file are derived from the targets (LEAK-10, drop); Secchi depth, turbidity and in-lake chemistry are measured at the same visit (inputs or not, the use case for unsampled lakes says not: USE-3); survey weights are weights, not features (MET-2); about 1,200 rows.
- Priority: gap 0 (environmental 10), use case + (EPA authors, a named prioritisation), source + (EPA survey with metadata), shape 0 (about 1,200 visits, joins), risk - (better data: the pooled surveys).
