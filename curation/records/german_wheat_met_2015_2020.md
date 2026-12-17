---
unique_name: german_wheat_met_2015_2020
name: German winter wheat multi-environment trials 2015-2020
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Experimental Results
original_source: Other
year: '2025'
collection_period: 2015-2020
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11732995/
- https://doi.org/10.1038/s41597-024-04332-7
- https://doi.org/10.6084/m9.figshare.27910269
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the BRIWECS winter-wheat trials (228 cultivars released 1963-2016, 29 location-years, 9 management scenarios, 24 traits) with management and daily weather, in Scientific Data 2025; grain yield in a new environment is a real breeding question, but the merge is environment lookups plus a weather aggregate, not an entity history, and the source names no prediction task.
- Source: Wang, ..., Chen, "Multi-environment field trials for wheat yield, stability and breeding progress in Germany", Scientific Data 12:64 (2025); data on Figshare (doi 10.6084/m9.figshare.27910269, CC BY 4.0, Briwecs_data.zip 11.3 MB); code MIT on GitHub (tillrose/BRIWECS_Data_Publication). As published: 526,751 trait values over 24 traits (grain yield, ten agronomic traits, four baking-quality traits, height, heading and maturity dates, six disease indices), 6 locations x 6 years (29 environments, unbalanced), phase I 2015-2017 (220 cultivars, randomized blocks), phase II 2018-2020 (52 cultivars, factorial); folders `data/` (locations, management, weather), `metadata/` (cultivar information incl. release year, units), `output/BRIWECS_data_publication.csv` (the combined plot table after outlier removal) and management files (disease records, fertilizer, plant protection, soil). Task tables: the plot (cultivar x environment x management; count not stated) is the entity; cultivar information (many-to-one), management and soil per environment (many-to-one) and daily weather per location-year (one-to-many, aggregated to the season) join on cultivar, location and year: 4 tables, mostly lookups; the published output CSV is already one table.
- Use case: a breeder or advisory service predicts a cultivar's yield under a management in an environment not yet grown (the paper suggests genomic and enviromic analyses and decision-support models; no decision named); fit approximate. Collection: seasons 2015-2020, dated by year, yield at harvest (fixed delay), cultivars recur across environments; type `Experimental Results`.
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, environments) because the model meets a location-year the data does not contain ([EXP.meets] → Place step, [PLACE.several]); open: whether the use case is the next season (order step with only six years) or new cultivars (`UnseenGroup` on the cultivar), and whether 29 environments are enough groups.
- Siblings and duplicates: `genomes_to_fields_maize_traits` (`TBD -> Yes`, maize G x E trials with a competition, another crop and source, PROV-7); no other record of this paper (`grep` wheat). External collections: none found.
- Better data: none found in a quick look (G2F is maize, not the same task).
- Papers and pages: the Scientific Data descriptor; earlier BRIWECS papers on breeding progress (cited there).
- Metric: none (a data descriptor; its validation is descriptive); fallback rmse (MET-8); inputs none.
- Risks for /add-dataset: other traits measured at or after harvest (biomass, harvest index, TGW, grains per spike, straw) are components of yield and must leave the inputs (LEAK-10); disease indices and heading dates are in-season observations, an input only for a within-season use case; BLUE-adjusted values versus raw plot values to be checked. Licence/access: CC BY 4.0, open download.
- Priority: gap 0, use case 0 (none named), source + (Scientific Data), shape + (tens of thousands of trait values, 228 cultivars, grouped), risk 0; relational value low (lookups only).
