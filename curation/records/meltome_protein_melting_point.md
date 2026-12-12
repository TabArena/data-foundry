---
unique_name: meltome_protein_melting_point
name: true_melting_point
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2020'
collection_period: Unknown
domain: biology & life sciences
required_split:
- Grouped (NON-IID)
problem_type: Regression
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/InstaDeepAI/true-cds-protein-tasks
- https://benchmark.protein.properties/ (FLIP meltome)
- https://doi.org/10.1038/s41592-020-0801-4
- https://www.ebi.ac.uk/pride/archive/projects/PXD011929
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: melting temperatures of proteins from the Meltome Atlas (Jarzab et al. 2020) as the FLIP and PEER task, 12,144 sequences; the only input in the benchmark's table is a protein-language-model embedding of the sequence, so it is the sequence task `peer_tem1_beta_lactamase_esm2` was rejected for, unless the atlas's own columns (species, growth temperature) are used.
- Source: Jarzab et al., "Meltome atlas - thermal proteome stability across the tree of life", Nature Methods 17(5):495-503 (2020, https://doi.org/10.1038/s41592-020-0801-4): "about 48,000 proteins" of 13 species from bacteria to human, melting temperatures from mass-spectrometry thermal proteome profiling (PRIDE PXD011929; the search result's reading of the abstract, full text not read). The task as published by FLIP (Dallago et al. 2021, NeurIPS Datasets and Benchmarks, https://benchmark.protein.properties/) and InstaDeep's `true-cds-protein-tasks` (CC BY-NC-SA 4.0; columns `sequence` (coding DNA) and `label`; 9,432 / 1,064 / 1,648 rows): "mixed" split, sequences clustered at 20 percent identity, 80 percent of clusters to train and 20 percent to test. As built by TabBioMed: 12,144 x 480, mean-pooled ESM-2 (35M) embeddings of the translated sequence, the published splits kept.
- Use case: a protein engineer or enzyme developer ranks candidate sequences by expected thermostability before expression; fit approximate (cell-lysate Tm of natural proteins, not a design task). Collection: one atlas, no date per protein (`Samples: No Time Dimension`); the Tm exists with the measurement; type `Experimental Results`.
- Split: leaf L-EXP.kind (Grouped · `UnseenGroup`, the sequence cluster) because [EXP.meets] a kind the data does not contain (a protein family) and [EXP.kind-key] yes (identity clusters computed from the sequences, as FLIP's); open: the enough-groups check on clusters and whether the species of the protein is shipped (the atlas has it; the TabBioMed cut does not).
- Siblings and duplicates: no other melting-temperature protein record; `melting_point`, `bradley_open_melting_point` and `mtp2` are melting points of compounds (other task). Sequence-only precedents as for `avgfp_fluorescence_landscape`: `peer_tem1_beta_lactamase_esm2` (`No`, SEL-12), `antigen_avida_hil6` (`No`). PEER does not carry this task; FLIP's results for it were not found, so "clearly better" is not shown here. External collections: FLIP, TabBioMed (task #4, MSE).
- Better data: the Meltome Atlas itself (Jarzab 2020; about 48,000 proteins of 13 species with species and Tm, against 12,144 sequences here; PRIDE PXD011929, Meltome Atlas site and ProteomicsDB), which gives a table with a species column; FLIP uses its human part (10,093 sequences in the 2025 FLIP study). No record yet.
- Papers and pages: Jarzab 2020; FLIP; HuggingFace card https://huggingface.co/datasets/InstaDeepAI/true-cds-protein-tasks; TabBioMed (arXiv 2611.23779).
- Metric: FLIP's metric for this task was not found here (the benchmark site was not re-read); TabBioMed's primary metric is MSE, one of several; inputs none.
- Risks for /add-dataset: SEL-12 doubt (sequence only), the ESM-2 embedding is a model-derived feature (CLEAN-6), the 20-percent-identity clusters must stay whole across folds (LEAK-17), duplicate sequences from several species (LEAK-19), one Tm per protein but the atlas has several experiments (lysate, cell, intact) which must not be mixed.
- Priority: gap + (protein regression), use case 0 (approximate), source + (Nature Methods, FLIP), shape 0 (sequence-derived), risk - (SEL-12 doubt, built features, better data on the same task).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- true_melting_point: regression; 12144 x 480; domain Proteomics. Sequence-level regression task predicting the melting temperature of proteins. Data originates from the Thermostability Atlas, compiled via a mass spectrometry-based proteomic approach. Splits follow the 'mixed' strategy from FLIP: sequences are clustered at 20% identity, with 80% of clusters assigned to train and 20% to test, avoiding over-emphasis of large clusters. The source provides coding DN; access: open (CC-BY-NC-SA-4.0); the paper's use: TabBioMed task #4: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Protein sequences (from CDS) as ESM-2 embeddings; the original data is the Meltome / Thermostability Atlas (Jarzab et al. 2020), split per FLIP mixed. Embedding features are model-derived.
