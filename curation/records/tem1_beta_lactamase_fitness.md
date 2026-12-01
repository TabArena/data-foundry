---
unique_name: tem1_beta_lactamase_fitness
name: true_betalactamase_unique
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/InstaDeepAI/true-cds-protein-tasks
- https://doi.org/10.1093/molbev/msu081
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the source publishes coding DNA sequences, and TabBioMed's 480 columns are a protein language model's embedding of them, which cannot be our feature (CLEAN-6); on this same TEM-1 task PEER measures sequence models clearly ahead of a frozen language model with a head, and the sibling `peer_tem1_beta_lactamase_esm2` was rejected on that ground.
- Source: Firnberg et al., "A Comprehensive, High-Resolution Map of a Gene's Fitness Landscape", Mol Biol Evol 31:1581-1592 (2014, doi 10.1093/molbev/msu081), the deep mutational scan of TEM-1 beta-lactamase (ampicillin resistance of all single codon substitutions); the table is InstaDeep's cut, https://huggingface.co/datasets/InstaDeepAI/true-cds-protein-tasks (Garau-Luis et al., "Exploring Genomic Language Models on Protein Downstream Tasks", 2024; CC-BY-NC-SA-4.0). As published: columns `sequence` (an 858-character CDS string) and `label` (a float, fitness 0 to 3.11 in the preview); the Unique subset 5.4k rows (3,457 / 865 / 1,080), Complete 12.6k; TabBioMed's table: 5,128 x 480, ESM-2 embeddings (extraction note), MSE.
- Why out: once the embeddings leave as features (CLEAN-6), the input is a mutant's DNA or amino-acid sequence, where modality-specific sequence models are measured clearly better (PEER, Table 3, on the same task: fine-tuned ESM-1b 0.839, CNN 0.781 Spearman, frozen language model with a head 0.528; SEL-12). The InstaDeep release exists to test genomic language models on the CDS (its card: "protein tasks ... coding sequences") and carries no tabular columns.
- Siblings and duplicates: `peer_tem1_beta_lactamase_esm2` (`No`, `Wrong Domain / Source Modality`, the PEER cut of the same scan with 1,280 ESM-2 columns; same experiment, so not a second chance, PROV-6); `deeploc2_fungi_membrane_esm2`, `brca1_variant_effect_evo2` (TabBench-Bio's embedding tables). External: TabBioMed task #10, PEER, TRUE.
- Better data: none found (the same scan is the source).
- Metric: none found for the CDS table beyond the paper's own test scores (not read); PEER scores Spearman's rho on the PEER cut; TabBioMed MSE.
- Reject check: pending (main session).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- true_betalactamase_unique: regression; 5128 x 480; domain Proteomics. Sequence-level regression task predicting the fitness of all single codon substitutions in the TEM-1 Beta-lactamase gene. Labels measure the ability to confer ampicillin resistance. The Unique dataset contains a random maximal subset of non-degenerate coding sequences (one CDS per protein), using raw CDS fitness values. The source provides coding DNA sequences (CDS); they were translated with the; access: open (CC-BY-NC-SA-4.0); the paper's use: TabBioMed task #10: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `peer_tem1_beta_lactamase_esm2` ('No'); remarks: Mutational scan, sequence task; ESM-2 embeddings.
