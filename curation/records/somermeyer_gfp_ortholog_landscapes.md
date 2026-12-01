---
unique_name: somermeyer_gfp_ortholog_landscapes
name: Orthologous GFP fitness landscapes (Gonzalez Somermeyer et al. 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
original_source: Github
year: '2022'
domain: biology & life sciences
problem_type: Regression
source_links:
- https://elifesciences.org/articles/75842
- https://github.com/aequorea238/Orthologous_GFP_Fitness_Peaks
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: measured brightness of mutants of three more GFP orthologs (amacGFP, cgreGFP, ppluGFP2) beside the avGFP library, each genotype a list of substitutions; a real fitness landscape with a clean source, but a sequence-only task, so 2nd Tier as for `avgfp_fluorescence_landscape`, with no measured gap showing sequence models clearly better (SEL-12); found as better data for `avgfp_fluorescence_landscape`.
- Source: Gonzalez Somermeyer, Fleiss, Mishin, ..., Sarkisyan and Kondrashov, "Heterogeneity of the GFP fitness landscape and data-driven protein design", eLife 11:e75842, 2022 (published 2022-05-05, CC BY, PMC9119679): "We characterized the fitness peaks of four orthologous fluorescent proteins with a broad range of sequence divergence". Data: GitHub `aequorea238/Orthologous_GFP_Fitness_Peaks` (GPL-3.0), `data/final_datasets/`: `amacGFP_cgreGFP_ppluGFP2__final_aminoacid_genotypes_to_brightness.csv` (8.1 MB) with columns `aa_genotype_pseudo` (substitution list such as `I13F:Q210L`), `aa_genotype_native`, `gene`, `total_cell_count`, `n_replicates`, `replicates_mean_brightness` (preview of the first rows, 2026-12-01); a nucleotide version (16.9 MB); `avGFP__rf_aminoacid_genotypes_to_brightness.csv` (3.2 MB, the Sarkisyan 2016 data re-indexed). Row counts per ortholog were not counted.
- Use case: a protein engineer predicting the brightness of a variant before making it (the paper's own use: data-driven design of functional variants); fit approximate. Collection: four libraries each measured in one experiment, a barcoded library sorted by fluorescence and sequenced, no date per row (`Samples: No Time Dimension`); the brightness exists with the genotype; the final table has one row per genotype (replicates merged in `n_replicates`), so `Entities` is not tagged; type `Experimental Results`.
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the mutation count or the ortholog) if the use case is variants further from the wild type than those trained on ([EXP.meets] a kind the data does not contain; [EXP.kind-key] yes, the count is computed from the genotype string), as for `avgfp_fluorescence_landscape`; else [L-EXP.random] (one row per genotype); open: which one, and whether the three orthologs form one table with `gene` as group (the paper's point is that landscapes differ, which asks for a held-out ortholog).
- Siblings and duplicates: `avgfp_fluorescence_landscape` (found for; the same lab's avGFP library through PEER and TabBioMed; the avGFP rows here repeat Sarkisyan's, so do not enter both); sequence-only precedents `peer_tem1_beta_lactamase_esm2` (`No`, SEL-12) and `antigen_avida_hil6` (`No`); no draft PR record. External collections: the avGFP part is in TAPE and PEER.
- Better data: found as better data for `avgfp_fluorescence_landscape`.
- Papers and pages: the eLife paper (full text searched for a model score) and its GitHub readme; Sarkisyan et al. 2016 for avGFP.
- Metric: none for a prediction task: the paper's model check is the share of designed sequences that fluoresce (Figure 7) and Spearman correlations only compare predicted stability change with observed effect (Figure 4 supplements), so no ranked criterion; the fallback `rmse` (MET-8); inputs none.
- Risks for /add-dataset: the table is a genotype string, so the features must be built (a position-by-substitution table; a learned embedding would be no feature, CLEAN-6); the SEL-12 doubt as for avGFP; the unfiltered files hold raw barcodes (use `final_datasets`); a threshold below which genotypes are "dark" leaves a two-mode target (check `Two-Regime Zeros`-like mass at the floor); genotypes with many mutations are mostly non-fluorescent.
- Priority: gap 0, use case 0 (approximate), source + (eLife, open data), shape 0 (a string, built encoding), risk - (SEL-12 doubt, built features).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `avgfp_fluorescence_landscape`: four orthologous GFP fitness landscapes, brightness of mutants.
