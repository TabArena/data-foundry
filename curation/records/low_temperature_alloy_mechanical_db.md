---
unique_name: low_temperature_alloy_mechanical_db
name: Low-temperature alloy mechanical property database (Tang et al., Sci Data 2025)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2025'
collection_period: 1973-2024
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://figshare.com/articles/dataset/25912267
- https://doi.org/10.6084/m9.figshare.25912267
- https://doi.org/10.1038/s41597-025-05512-9
- https://arxiv.org/abs/2503.13734
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 2: 1,913 tensile, compression and impact tests from 239 articles on alloys at cryogenic to room temperature (steels, Al, Ti, medium- and high-entropy alloys), with composition, processing and test conditions against yield strength, tensile strength and elongation; a documented Sci Data compilation, heterogeneous and nested.
- Source: Tang, Chen, Yao and Xu (Tsinghua), "Mechanical performance dataset for alloy with applications at low temperatures", Scientific Data 12:1235 (July 2025), doi 10.1038/s41597-025-05512-9 (preprint arXiv 2503.13734); data figshare 25912267, v9 (2025-05-01), `AlloyData-2024LT.json` (9.5 MB), CC BY 4.0. Collected from the literature "using machine learning and natural language processing", then manually checked and corrected (figshare description). As published (JSON previewed): 239 articles, each with author, title, journal, year (1973-2024) and DOI, and 1,913 test entries with `mech_prop` (test temperature, yield strength 1,699 filled, ultimate strength 1,623, elongation 1,411, impact energy 15), `materials` (name, type: Fe 792, Al 358, HEA 266, Ti 178, MEA 150, others; composition in wt% or at%), `processing` (ordered steps with temperatures and times), `testing` (tensile 1,728, compression 153, impact 15, rate, specimen) and an extraction `score`; 1,282 entries have all three tensile targets.
- Multi-target set: yield strength, tensile strength and elongation at the test temperature; strength rises and ductility falls as the temperature drops, so a joint distribution matters for a strength-toughness choice; per-target prediction suffices for one property.
- Use case: an engineer choosing an alloy and treatment for cryogenic service (liquid hydrogen storage is the paper's example) predicts its strength and ductility at the service temperature before testing; the source names the applications, not a predictive actor; fit approximate. Collection: tests from articles published 1973-2024, each dated by its article year; an alloy is tested at several temperatures (`Entities: Recur`); type `Experimental Results` (a closed compilation with versions, not a growing database).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the alloy and its processing) because [EXP.meets] a new alloy of the kinds the data holds and [EXP.repeated] yes (temperature series per alloy); open: grouping by article instead (an article's alloys share a lab), and whether an unseen alloy family is the use case ([L-EXP.kind]).
- Siblings and duplicates: `mpea_mechanical_properties` shares 3 DOIs (32 entries here, 35 there) through its HEA and MEA rows, a small overlap; `copper_alloys_properties` and `steel_mechanical_properties_birbilis` are other alloy sets (no shared source found; the steel set has no references). `high_entropy_alloy_phase` predicts phases (another task, PROV-7). External collections: none found.
- Better data: none found (quick look for larger low-temperature alloy property compilations; the arXiv preprint mentions data from 715 articles, more than the 239 in the released file, so a later version may hold more).
- Papers and pages: the Sci Data paper and its arXiv preprint.
- Metric: none (the paper analyses statistics and trends, no model; arXiv abstract); fallback `rmse` on the chosen property (MET-1, MET-8); inputs the test temperature, which ships.
- Risks for /add-dataset: one target to pick (yield strength is best filled) with test type fixed (tensile against compression); composition units mixed (wt% and at%) and processing as nested steps to flatten (`Needs extensive data wrangling`); NLP extraction errors (the `score` field); the article-count gap between the preprint and the file (which version).
- Priority: gap 0 (chemistry & material science 17), use case 0 (applications named, not the predictive decision), source + (Sci Data, figshare), shape + (1,913 tests, mixed inputs, alloy and article groups), risk - (nested, mixed units and test types).

## Reference

Tang H., Chen Z., Yao X., Xu Z. (2025). Mechanical performance dataset for alloy with applications at low temperatures. Scientific Data 12, 1235. doi:10.1038/s41597-025-05512-9. Data: figshare 25912267 (AlloyData-2024LT.json, v9, CC BY 4.0).
