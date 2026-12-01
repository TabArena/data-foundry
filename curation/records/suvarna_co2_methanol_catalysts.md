---
unique_name: suvarna_co2_methanol_catalysts
name: CO2 hydrogenation to methanol catalyst literature data (Suvarna et al. 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2022'
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/record/6475435
- https://zenodo.org/records/6541445
- https://doi.org/10.1016/j.apcatb.2022.121530
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 1,234 literature measurements of methanol space-time yield over Cu-, In2O3-, Pd- and ZnO-ZrO2-based CO2-hydrogenation catalysts (about 460 distinct catalysts from 109 articles) with composition, supports, promoters, calcination, surface area and reaction conditions, each row with its article's DOI; a real catalyst-screening regression of useful size.
- Source: Suvarna, Araujo and Perez-Ramirez (ETH Zurich), "A generalized machine learning framework to predict the space-time yield of methanol from thermocatalytic CO2 hydrogenation", Applied Catalysis B 315:121530 (2022; doi 10.1016/j.apcatb.2022.121530; abstract via search, full text not read): "A database of Cu-, Pd-, In2O3-, and ZnO-ZrO2-based catalysts with 1425 datapoints", ensemble trees with R2 > 0.85 on 12 descriptors, validated in the laboratory. Release on Zenodo (CC BY 4.0, three version records of 2022-03-04: 6330060 with 1,230 rows and the notebook, 6475435 and 6541445 with 1,234). As published (`Curated data_1234 datapoints.xlsx` of 6541445, read 2026-12-01): 1,234 rows x 25 columns: STY (mg MeOH h-1 gcat-1, 0.7 to 2,620), family (Cu 707, In2O3 317, Pd 142, ZnO-ZrO2 68), metal loading, metal radius, up to three supports with molecular weights, two promoters with loadings, calcination temperature and duration, BET area, H2/CO2, GHSV, catalyst amount, pressure, temperature, and `Reference DOI` (109 articles); a second sheet maps STY to DOIs.
- Use case: a catalysis chemist estimates the methanol yield of a catalyst formulation at given conditions before synthesising and testing it, to choose the next experiments (the paper: "an invaluable tool for guided experiments and optimization"); fit approximate (yields from different laboratories and protocols); collection: values compiled from articles published over years, each row dated by its DOI's article (a parent source), `Samples: Over Time`, `Time: Dated`; a catalyst at several conditions and an article's several catalysts, `Entities: Recur`; type Expanding Science Catalogue (a cut of the growing literature, as `bigsoldb_organic_solubility`).
- Split: [CAT.next-items] yes (catalysts not yet tested) → [CAT.entry-date] likely yes (article year from each DOI) → [CAT.arrival] a measurement, open → leaf [L-CAT.entry-date] (Temporal · entry date), else Family-key step with the article (laboratory) as the family key [L-FAMILY.key]; open: the measurement, and article against catalyst as the key.
- Siblings and duplicates: `swisscat_co2_hydrogenation_catalysts` (2nd Tier, 2; ETH Swiss Cat+ campaign, 143 catalysts, the record this was found for): another source, not a duplicate (PROV-4). No other record (grep 6475435, Suvarna, methanol space-time). External collections: none of our vocabulary.
- Better data: found as better data for `swisscat_co2_hydrogenation_catalysts` (no further search round; that record also names TheMeCat, Sci Data 2026, unchecked).
- Papers and pages: Suvarna et al. 2022 (Appl Catal B); Zenodo records above.
- Metric: R2 and RMSE reported (abstract; the experimental validation by RMSE); one of several, so the fallback `rmse`, or `rmsle` for a yield spanning three orders of magnitude (MET-1, MET-3, MET-8); inputs none.
- Risks for /add-dataset: 1,425 in the paper against 1,234 in the file, and three Zenodo versions (PROV-6); support and promoter names as categoricals with `0` for none; rows of one catalyst at several conditions (group, USE-10); laboratory effects between articles; metal radius and molecular weights are lookups, fine as inputs.
- Priority: gap 0 (chemistry not thin), use case + (the source names guided experiments), source + (journal paper and public release), shape + (1,234 rows, 20-odd mixed inputs, dated and grouped), risk - (versions and heterogeneous protocols).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `swisscat_co2_hydrogenation_catalysts`: 1,425 literature data points on Cu, Pd, In2O3 and ZnO-ZrO2 catalysts, 12 descriptors, methanol space-time yield; CC BY 4.0.
