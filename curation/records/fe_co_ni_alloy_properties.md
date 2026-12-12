---
unique_name: fe_co_ni_alloy_properties
name: Fe-Co-Ni alloy inverse-design release (Padhy et al., iScience 2024)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Multi-target
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
year: '2024'
collection_period: 1900-2021
domain: chemistry & material science
problem_type: Regression
source_links:
- https://doi.org/10.1016/j.isci.2024.109723
- https://github.com/Shakti-95/Data-and-Codes-for-Experimentally-Validated-Inverse-design-of-Multi-Property-Fe-Co-Ni-alloys
- https://doi.org/10.5281/zenodo.10686272
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 1,208 literature entries for 496 Fe-Co-Ni alloy compositions with processing and up to nine properties, each sparse (saturation magnetization on 907 rows of 398 compositions); real measurements, but small, heterogeneous and multi-target.
- Source: Padhy et al., "Experimentally validated inverse design of multi-property Fe-Co-Ni alloys", iScience 27 (2024-04), doi 10.1016/j.isci.2024.109723; data on GitHub (Shakti-95/Data-and-Codes-for-Experimentally-Validated-Inverse-design-of-Multi-Property-Fe-Co-Ni-alloys) and Zenodo (doi 10.5281/zenodo.10686272). "A total of 1208 data entries were curated from the above-mentioned references from text, tables, and graphical images" (books, handbooks and about 46 articles found over 1900-2021). As published (`1-Database Analysis/FeNiCo_db_2.csv`, previewed): 15 element fractions, the sample type (sheet 774, ingot 118, thin film 109, wire 80, sintered 77, AM 24), reduction, annealing and re-annealing conditions, phase (324 filled), grain size (81), and the properties Ms (907), Hc (602), Tc (874), MuMax (436), ER (421), TS (244), YS (239), Elong (246), HV (175), plus a computed `Cost`. Other files hold the ML-imputed table and the 40 alloys the authors made.
- Use case: an alloy designer screens compositions for magnetic and mechanical properties before making them (the paper's multi-objective inverse design); the paper names the field, not an actor; fit approximate (inverse design is the paper's task, a forward regression of one property ours). Collection: values from publications over a century, with no reference or year per row; a property is fixed for a composition and process; type Experimental Results (a one-off literature compilation, not a growing catalogue; SPLIT-34 rule 4).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the composition) because [EXP.meets] a new alloy of the kinds the data holds and [EXP.repeated] yes (288 of 496 compositions have several rows, with different processing); open: whether the use case is a new alloy system instead ([L-EXP.kind] on the element set).
- Siblings and duplicates: none (grep Fe-Co-Ni, Padhy); `copper_alloys_properties` is another alloy-property set. External collections: MatRecall (arXiv 2611.33195, item 52).
- Better data: none found (quick look on the web for a larger experimental Fe-Co-Ni or soft-magnetic property compilation; not searched in depth).
- Papers and pages: Padhy et al. 2024 (PMC11068641, "Data and code availability"); arXiv 2611.33195 as a user.
- Metric: MAE, RMSE and R² side by side for the imputation and property models (Table 2), no single criterion, so the fallback `rmse` on the chosen property (MET-5); inputs none.
- Risks for /add-dataset: the imputed files replace missing values with model output and must not be used (PROV-3); `Cost` is a formula of the composition (drop); one target to pick (Ms has the most rows), the other properties are outcomes of the same specimen and no features; processing columns are often empty; values digitized from graphs (label noise).
- Priority: gap 0 (chemistry and regression are not thin), use case 0 (the paper names the field), source + (paper, GitHub and Zenodo), shape 0 (907 rows on the best-covered property, under 1,000), risk - (sparse multi-target table, imputed sibling files).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- Fe-Co-Ni alloy inverse-design release (Padhy et al., iScience 2024): property-conditioned alloy formulation (inverse design); in forward form: alloy composition/processing -> magnetic and mechanical properties; access: open per publication (DOI checked via Crossref; data location not checked); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Paper frames it as inverse design; a forward regression table may exist in the release. Size unknown.
