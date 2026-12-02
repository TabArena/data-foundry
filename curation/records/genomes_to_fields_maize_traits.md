---
unique_name: genomes_to_fields_maize_traits
name: 'Genomes to Fields maize G x E field trials 2014-2023: yield, moisture, flowering, height'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Other
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.25739/78mn-4394
- https://doi.org/10.25739/tq5e-ak26
- https://doi.org/10.1186/s13104-023-06421-z
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> Yes`, priority 3: the Genomes to Fields maize G x E trials, over 180,000 plots of 4,683 hybrids at about 45 locations, with genotype, soil, weather and management data and a prediction competition scored by RMSE on the next season's yields; `Yes` holds for grain yield, the competition's target, while the multi-target form (yield with moisture, test weight, height and flowering) is 2nd Tier by the `nantucket_sound_sea_duck_aerial_survey_counts` precedent.
- Source: Genomes to Fields (G2F) Initiative on CyVerse Data Commons: "Genomes to Fields 2022 Maize Genotype by Environment Prediction Competition" (DOI 10.25739/tq5e-ak26) and the 2024 competition (DOI 10.25739/78mn-4394, ODC PDDL, published on CyVerse 8 April 2026, training and testing folders, README). Lima et al., "Genomes to Fields 2022 Maize genotype by Environment Prediction Competition", BMC Research Notes 2023 (DOI 10.1186/s13104-023-06421-z): "over 180,000 maize field plots" of 4,683 hybrids from 45 locations, training 2014-2021 (trait, metadata, soil, NASA POWER weather, environmental covariates, a VCF of hybrid genotypes made in silico from the inbred parents), test the 2022 environments. The trait file was not opened: per the search, it holds yield (Mg/ha at 15.5% moisture), grain moisture, test weight, plant and ear height, days to pollen and silk, root and stalk lodging. The 2024 release's training years were not verified (the record's name says 2014-2023), so `collection_period` is left empty.
- Multi-target set: grain yield, grain moisture and test weight at harvest (with plant and ear height and flowering as further targets). A breeder weighs yield against harvest moisture (a later hybrid yields more and dries less), so their joint matters for an advance decision; per-target prediction suffices for the competition's yield task. Flowering and height are measured during the season and are not decision targets.
- Use case: the competition aimed to "develop models for predicting grain yield for the 2022 Maize GxE project field trials" (Lima et al.); the actor (a breeder or seed company placing hybrids in environments) is not named. Fit approximate: the season's weather and covariates are known only after harvest. Collection: designed field trials season by season, each plot dated by year and planting; hybrids recur across environments, locations across years; yield at harvest, months after planting; type `Experimental Results`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [EXP.meets] later seasons one after another, the year the key; the competition's split (the newest season held out) fills the window (SPLIT-19); open: whether hybrids new to the test season are the use case too.
- Siblings and duplicates: no other G2F record; `uniform_soybean_tests_yield` (`TBD -> Yes`, MLCAS2021 soybean yield with weather, the closest sibling, same weather risk); `maize_nam_flowering_time` (`Yes`, inbred lines, flowering); `genomic_prediction_maize_flowering_time` (`TBD -> 2nd Tier`); `cy_bench_subnational_crop_yield` (regional yields, another unit). External collections: not checked.
- Better data: none found beyond the 2024 competition release, already in the source links.
- Papers and pages: Lima et al. 2023; the G2F site (https://www.genomes2fields.org); the follow-up paper on the competition's modelling strategies (PMC11429743).
- Metric: the 2022 competition's winner had the "lowest average root mean squared error (RMSE) across locations" (Lima et al. 2023): a leaderboard metric of a research consortium (MET-4, of lesser standing); inputs: the environment of each plot, which ships.
- Risks for /add-dataset: in-season weather and environmental covariates are known only after the season (USE-3, LEAK); flowering, height and lodging measured during the season leak the season as inputs for yield; replicated plots of one hybrid in one environment (group them); in-silico hybrid genotypes from parents (wide VCF, our encoding); the 2024 release's span to check.
- Priority: gap 0 (biology & life sciences 13), use case 0 (no actor named), source + (paper, DOIs, competition), shape + (180,000 plots, genotype, weather, soil, years), risk 0 (the weather question is shared with the kept soybean sibling and fixable by the definition).
