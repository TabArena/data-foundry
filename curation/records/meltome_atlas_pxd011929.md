---
unique_name: meltome_atlas_pxd011929
name: Meltome Atlas protein thermal stability (Jarzab et al. 2020)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
original_source: Other
year: '2020'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
source_links:
- https://doi.org/10.1038/s41592-020-0801-4
- https://www.ebi.ac.uk/pride/archive/projects/PXD011929
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: melting temperatures of about 48,000 proteins of 13 species from the Meltome Atlas itself, with species and the experiment type; a measured target at scale from a strong source, but the one input a protein has is its sequence (or what is computed from it), so 2nd Tier as for `meltome_protein_melting_point` until a measured gap shows sequence models clearly better (SEL-12); found as better data for `meltome_protein_melting_point`.
- Source: Jarzab, ..., Kuster and Wilhelm (Technical University of Munich), "Meltome atlas - thermal proteome stability across the tree of life", Nature Methods 17:495-503, 2020 (published 2020-04-13, abstract read via Europe PMC): "a mass spectrometry-based proteomic approach to compile an atlas of the thermal stability of 48,000 proteins across 13 species ranging from archaea to humans and covering melting temperatures of 30-90 °C"; raw data PRIDE PXD011929, explorable at meltomeatlas.proteomics.wzw.tum.de and ProteomicsDB. As published: per protein and species a melting point from a thermal proteome profiling curve (relative abundance over about ten temperatures), measured in cell lysate, intact cells and tissue; the downloadable table's columns and the per-experiment counts were not opened (the Nature page needed a login redirect).
- Use case: an enzyme developer or biologist ranking proteins by expected thermostability; fit approximate (cell-lysate Tm of natural proteins, not a design task). Collection: one atlas assembled from many runs, no date per protein (`Samples: No Time Dimension`); the Tm exists with the measurement; type `Experimental Results` (an assembled atlas, not an open-ended catalogue).
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the protein family or sequence cluster) because the use meets a protein family the data does not contain ([EXP.meets]) and clusters are computable from sequences ([EXP.kind-key] yes), as FLIP's 20-percent-identity "mixed" split does; open: the enough-groups check, and whether the species is the group (the 13 species are few and unequal).
- Siblings and duplicates: `meltome_protein_melting_point` (found for; the 12,144-sequence FLIP and TabBioMed cut of the same atlas, so the rows overlap, PROV-4 and PROV-6 for the curator); `melting_point`, `bradley_open_melting_point` and `mtp2` are compounds (another task); sequence-only precedents `peer_tem1_beta_lactamase_esm2` (`No`, SEL-12) and `antigen_avida_hil6` (`No`); no draft PR record. External collections: FLIP, TabBioMed.
- Better data: found as better data for `meltome_protein_melting_point`.
- Papers and pages: Jarzab et al. 2020; FLIP (Dallago et al. 2021), which scores the human part.
- Metric: none in the atlas paper (descriptive); FLIP's score for this task is Spearman's rho by memory, not verified here, and it is a benchmark's habit, not the source's; so the fallback `rmse` (MET-8); inputs none.
- Risks for /add-dataset: sequences are not in the atlas table, so features come from UniProt or are model embeddings (CLEAN-6); several experiment types per protein (lysate, cell, tissue) must not be mixed, and the same protein recurs across species and experiments (LEAK-19, LEAK-17); if the melting curves ship as columns, the Tm is computed from them (a deterministic target, SEL-14); Tm values near the 30 and 90 degree limits are censored (USE-5).
- Priority: gap 0, use case 0 (approximate), source + (Nature Methods), shape 0 (about 48,000 rows, sequence-only features), risk - (SEL-12 doubt, built features, overlap with the sibling).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `meltome_protein_melting_point`: about 48,000 proteins of 13 species (PRIDE PXD011929).
