---
unique_name: ptrms_mortierellaceae_fungal_species
name: PT-Mush21
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- 'Samples: Unknown'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Github
year: '2023'
domain: biology & life sciences
problem_type: Multiclass Classification
source_links:
- https://github.com/CIFASIS/TabPFN-VOCS
- https://github.com/Maraikep/Mortierellaceae_VOCs
- https://doi.org/10.1038/s41598-023-29134-6
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: identify the species (six classes) of soil fungi from 383 PTR-ToF-MS volatile peaks of 593 measurements of 25 strains, with the data published by the original authors; a real microbial identification use, but strain-grouped and small.
- Source: Probst, Telagathoti, Siewert, Khomenko et al., "Co-cultivation of Mortierellaceae with Pseudomonas helmanticensis affects both their growth and volatilome", Scientific Reports 13 (online 2023-02-07, doi 10.1038/s41598-023-29134-6; the record's link doi 10.1038/s41598-023-36964-4 returns 404 and is replaced), whose supplement (scripts and data) is https://github.com/Maraikep/Mortierellaceae_VOCs: "we studied 25 Mortierellaceae strains belonging to the genera Linnemannia and Entomortierella in both pure and co-culture with Pseudomonas helmanticensis ... applying proton-transfer-reaction time-of-flight and gas chromatography-mass spectrometry (PTR-ToF-MS and GC-MS)". The TabPFN-VOCS copy (https://github.com/CIFASIS/TabPFN-VOCS, BSD-3-Clause; `datasets/data_classif_*.json`) is the table TabBioMed uses (task #50): 593 x 383, labels 0 to 5 for Entomortierella galaxiae, Linnemannia exigua, L. hyalina, L. sclerotiella, L. gamsii and L. solitaria.
- Use case: a microbiologist identifies a fungal isolate from the headspace of its culture, with or without a bacterial partner; fit approximate (the source studies the effect of co-culture, species identification is the benchmark's reading). Collection: cultures of 25 strains measured in pure culture and in co-culture, no dates in the page (`Samples: Unknown`), replicates per strain (`Entities: Recur`); the rows are measured mass spectra (`Spectral Data`, SEL-15). Type Experimental Results.
- Split: leaf L-EXP.item (Grouped, `Timeless`, the strain) because [EXP.meets] reads a new strain of a known species and [EXP.repeated] finds many measurements per strain; open: strains per species vary (some species may have two or three), the enough-groups check per class.
- Siblings and duplicates: `ptrms_chewing_gum_formulation`, `ptrms_hazelnut_roasting_time` (same TabPFN-VOCS repository); no record of the Mortierellaceae data (grep on Mortierellaceae, Probst).
- Better data: none found (the supplement of the original paper is the primary release; GC-MS of the same cultures is a second table in it).
- Papers and pages: Probst et al. 2023 (abstract via Crossref, the repository README read); Granitto et al. 2025 for the TabPFN use; TabBioMed.
- Metric: none found (an ecology and growth paper); TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression); inputs the strain id for the group folds (check that the TabPFN-VOCS copy ships it; the original data folder has the sample sheet).
- Risks for /add-dataset: pure and co-culture rows differ in their volatilome (a bacterial contribution is a hidden factor, label is the fungus only); strain groups with few strains per class; the table in the TabPFN-VOCS copy is processed (area-normalised) while the original supplement holds raw peak tables (PROV-1, PROV-6).
- Priority: gap + (multiclass is thin), use case 0 (approximate), source + (Scientific Reports, supplement published), shape 0 (593 rows), risk - (co-culture confound, few strains per class).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- PT-Mush21: multiclass (6 classes); 593 x 383; domain Metabolomics. PTR-ToF-MS fungal species classification: 593 measurements and 383 peaks from 25 biological strains of six species, measured in pure culture and co-culture with Pseudomonas helmanticensis (Probst et al., Scientific Reports 2023). Labels 0-5 correspond to Entomortierella galaxiae, Linnemannia exigua, L. hyalina, L. sclerotiella, L. gamsii and L. solitaria. Five strain-grouped outer folds test every; access: open; the paper's use: TabBioMed task #50: Five strain-grouped outer folds test every measurement once; primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: PTR-ToF-MS VOC peaks from fungal cultures (Probst et al. 2023), 593 x 383; strain-grouped.
