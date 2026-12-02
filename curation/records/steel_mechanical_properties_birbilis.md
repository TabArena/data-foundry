---
unique_name: steel_mechanical_properties_birbilis
name: 'Steel mechanical properties: composition and processing vs UTS, yield strength, ductility (Birbilis, Ghorbani, Zhao 2025)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
original_source: Other
year: '2025'
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/jmwb9ddd43/1
- https://doi.org/10.17632/jmwb9ddd43.1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: 3,234 entries of 228 commercial steel grades (AISI, ASTM) by processing condition with UTS, yield strength and ductility; the source does not say where the values come from, the compositions look nominal and the conditions read like handbook datasheets, so the rows are likely typical values of grades rather than measured specimens.
- Source: Nick Birbilis, Marzie Ghorbani, Shujing Zhao (Deakin University, Australian National University), "A database of mechanical properties of steels", Mendeley Data V1, 2025-10-23, doi 10.17632/jmwb9ddd43.1, CC BY 4.0: "A database with 3234 entries for steels", composition "in a parsed format amenable to data science or machine learning", "The processing conditions have been clustered (and labelled) into 12 groups/clusters". No paper and no collection method. As published (xlsx previewed): 3,234 x 31: `Entry`, `Name` (228 grades; AISI 8620 and 8620H have 72 rows each), `Processing condition` (free text such as "Water Quenched 865C (1590F), 540C (1000F) Temper..."), the cluster number and label, 18 element columns in wt% (Fe balance), `(Ultimate) Tensile strength (MPa)`, `Yield strength (MPa)`, `Ductility (%)` (all filled).
- Multi-target set: UTS, yield strength and ductility (UTS-YS r 0.94, strength-ductility r about -0.6); the strength-ductility trade-off makes a joint distribution matter for an alloy choice; per-target prediction suffices for one property.
- Use case: a steel designer or buyer predicts the properties of a grade and heat treatment before ordering or testing; not stated by the source; fit approximate. Collection: not documented; no time dimension; grades recur across processing conditions; type `Experimental Results` by the alloy precedents (a closed compilation), though the rows may be catalogue values.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the grade) because [EXP.meets] a new grade of the kinds the data holds and [EXP.repeated] yes (grades with up to 72 conditions); open: whether `H` variants of a grade (same composition band) are one item.
- Siblings and duplicates: none (grep steel, Birbilis, tensile; `steel_plates_fault` is a fault classification); `copper_alloys_properties`, `low_temperature_alloy_mechanical_db` and `mpea_mechanical_properties` are other alloy property sets; no overlap can be checked (no reference per row; the other two cite articles, this one commercial grades). The same group published magnesium (10.17632/2fjhmdg5nt) and aluminium (10.17632/b6br4yk6r3) alloy property sets on Mendeley, no record yet.
- Better data: none found for measured steel properties of this size (quick look: the NIMS fatigue data set of 437 steels used by Agrawal et al. 2014 and Xiong et al. 2020 is smaller and another target).
- Papers and pages: only the Mendeley record; no study that uses it found.
- Metric: none found (Mendeley page; no paper); fallback `rmse` on the chosen property (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the first source of the values is unknown and the wording matches commercial datasheets, whose terms may not allow reuse (PROV-1, PROV-2; licence chain); nominal compositions repeat over a grade's rows, so composition plus a few processing words may identify the row; the cluster label is the authors' unsupervised grouping (a feature, not a target, SEL-4); `Processing condition` free text to parse.
- Priority: gap 0 (chemistry & material science 17), use case 0 (none stated), source 0 (a deposit without a method), shape + (3,234 rows, composition and processing), risk - (an unclear origin of the values).

## Reference

Birbilis N., Ghorbani M., Zhao S. (2025). A database of mechanical properties of steels. Mendeley Data, V1. doi:10.17632/jmwb9ddd43.1 (CC BY 4.0).
