---
unique_name: mpea_mechanical_properties
name: 'Multi-principal element alloys: mechanical properties (Borg et al. 2020, Citrine)'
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
year: '2020'
collection_period: 2004-2019
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/CitrineInformatics/MPEA_dataset
- https://doi.org/10.6084/m9.figshare.12804137
- https://doi.org/10.6084/m9.figshare.12642953.v9
- https://doi.org/10.1038/s41597-020-00768-9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 2: 1,545 test entries of 630 multi-principal element (high-entropy) alloys from 265 papers (2004-2019) with phase, processing and test conditions against yield strength, tensile strength, elongation, hardness and modulus; the field's reference compilation, sparse per property and mixing tension with compression.
- Source: Borg, Frey, Moh, Pollock, Gorsse, Miracle, Senkov, Meredig and Saal (Citrine Informatics, UCSB, Bordeaux, AFRL), "Expanded dataset of mechanical properties and observed phases of multi-principal element alloys", Scientific Data 7:430 (2020), doi 10.1038/s41597-020-00768-9; data figshare 10.6084/m9.figshare.12642953 (v9, 2020-12-16, `MPEA_dataset.csv`, CC BY 4.0; the metadata record 10.6084/m9.figshare.12804137 is CC0) and the GitHub repository (Apache-2.0, archived 2024-11-13), built from the reviews of Gorsse et al. 2018 and Couzinié et al. 2018 plus a 2019 Web of Science query. As published (previewed): 1,545 x 23: `FORMULA` (630 distinct), microstructure, processing method, BCC/FCC/other, grain size (237), experimental density (112), calculated density, HV (530), type of test (C 792, T 358), test temperature, YS (1,067: 743 compression, 324 tension), UTS (539), elongation (619), plastic elongation, experimental and calculated Young modulus, O/N/C content, and the reference DOI (265), year and title.
- Multi-target set: yield strength, tensile strength and elongation (all three on 337 rows), with hardness and modulus; the strength-ductility trade-off makes a joint distribution matter for alloy design; per-target prediction suffices for one property.
- Use case: an alloy designer screens compositions and processing routes by predicted yield strength (and phase) before casting; the paper offers the data for such design ("data-driven" alloy discovery is its framing); fit approximate. Collection: tests from papers dated by year (2004-2019); a formula tested at several temperatures or processings (`Entities: Recur`); type `Experimental Results` (a closed compilation of 2020, the repository archived).
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the formula) because [EXP.meets] a new alloy of the kinds the data holds and [EXP.repeated] yes (630 formulas over 1,545 entries); open: an unseen element system as the use case ([L-EXP.kind]), and grouping by reference.
- Siblings and duplicates: `high_entropy_alloy_phase` (`TBD -> Yes`, phases of 11,252 HEA entries; pools earlier phase compilations, possibly this one's phase column; another task, PROV-7); `low_temperature_alloy_mechanical_db` shares 3 DOIs (35 rows here); `copper_alloys_properties`, `steel_mechanical_properties_birbilis` other alloys. External collections: none checked.
- Better data: none found (quick look: the 2018 Data in Brief compilations of HEA and refractory HEA properties are smaller and are among this set's sources; X-Yield (UCSD) mixes model-predicted values).
- Papers and pages: the Sci Data descriptor; Gorsse et al. 2018 and Couzinié et al. 2018 (Data in Brief) as its sources; many HEA ML papers use it.
- Metric: none (a data descriptor without a model); fallback `rmse` on the chosen property (MET-1, MET-8); inputs the test type and temperature, which ship.
- Risks for /add-dataset: the target choice (YS is the best filled but mixes compression and tension, which differ for the same alloy: filter or keep `Type of test` as an input); calculated density and modulus are formulas of the composition (keep as features or drop, not targets); hardness and phase measured on the same specimen (features or other outcomes, CLEAN-18); `FORMULA` to parse into fractions.
- Priority: gap 0 (chemistry & material science 17), use case 0 (the field, not an actor), source + (Sci Data, figshare, references per row), shape + (1,067 YS rows of 630 alloys, mixed inputs, groups), risk - (sparse targets, mixed test types).

## Reference

Borg C.K.H., Frey C., Moh J., Pollock T.M., Gorsse S., Miracle D.B., Senkov O.N., Meredig B., Saal J.E. (2020). Expanded dataset of mechanical properties and observed phases of multi-principal element alloys. Scientific Data 7, 430. doi:10.1038/s41597-020-00768-9. Data: doi:10.6084/m9.figshare.12642953.
