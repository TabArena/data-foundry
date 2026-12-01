---
unique_name: avgfp_fluorescence_landscape
name: true_fluorescence
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2016'
collection_period: Unknown
domain: biology & life sciences
required_split:
- Grouped (NON-IID)
problem_type: Regression
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/InstaDeepAI/true-cds-protein-tasks
- https://doi.org/10.1038/nature17995
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: brightness of avGFP mutants from the Sarkisyan et al. (2016) library, trained on mutants with 3 or fewer mutations and tested on 4 or more; a real measured landscape with a deliberate extrapolation split, but the table the benchmark ships is a built encoding of one sequence string, so the open question is whether this is a tabular task or the sequence task PEER treats it as.
- Source: Sarkisyan et al., "Local fitness landscape of the green fluorescent protein", Nature 533:397-401 (2016, https://doi.org/10.1038/nature17995): random mutagenesis of avGFP, the brightness of each genotype read by sorting and sequencing. The rows reached TabBioMed through TAPE and PEER (Xu et al. 2022, arXiv 2206.02096, Sec. 3.1: "The target y is the logarithm of fluorescence intensity annotated by Sarkisyan et al.", "the training and validation sets consist of mutants with three or less mutations, and the test set is composed of mutants with four or more") and InstaDeep's HuggingFace re-upload `true-cds-protein-tasks` (CC BY-NC-SA 4.0; columns `sequence` (coding DNA) and `label`; 21,464 / 5,366 / 27,217 rows). As built by TabBioMed: 51,738 x 3,068, the DNA translated (sequences with internal stop codons dropped) and encoded as TF-IDF of amino-acid 3-mers (Appendix A.3.7), a benchmark-built encoding. The original table (authors' release) was not previewed; its columns are not checked here.
- Use case: a protein engineer predicting the brightness of a higher-order mutant before synthesising it (the PEER framing: "the transferability of the model from training on lower-order mutants to evaluating on higher-order mutants"); fit approximate. Collection: one designed library measured in one experiment, no row is dated (`Samples: No Time Dimension`); the brightness exists with the genotype; type `Experimental Results`.
- Split: leaf L-EXP.kind (Grouped · `UnseenGroup`, the mutation count) because [EXP.meets] a kind the data does not contain (mutants with more mutations than trained on) and [EXP.kind-key] yes (the mutation count is computed from the sequence, not the label); open: the enough-groups check, whether the source's 3-or-fewer / 4-or-more cut is the one to keep, and whether genotypes with several barcodes repeat (`Entities` not tagged: the page does not say).
- Siblings and duplicates: no other GFP record (grep avgfp, GFP, Sarkisyan over curation/records/). Sequence-only precedents: `peer_tem1_beta_lactamase_esm2` (`No`, SEL-12: PEER shows sequence models far ahead there, 0.781 and 0.839 against 0.528 Spearman for a frozen language model) and `antigen_avida_hil6` (`No`). Here the gap in PEER Table 3 is small: Spearman 0.682 (CNN) and 0.679 (fine-tuned ESM-1b) against 0.638 for DDE (dipeptide-composition features) and 0.430 for frozen ESM-1b, so SEL-12 ("clearly better") is not shown on this task; consistency with the TEM-1 reject is the curator's question. External collections: TAPE, PEER, FLIP-style protein suites; TabBioMed (task #5).
- Better data: the same landscape on four orthologs, Gonzalez Somermeyer et al., eLife 11:e75842 (2022, https://elifesciences.org/articles/75842; data at github.com/aequorea238/Orthologous_GFP_Fitness_Peaks), same task (brightness of mutants) on more proteins; variant counts not checked, no record yet. avGFP itself stays the one most used.
- Papers and pages: Sarkisyan 2016; TAPE (Rao et al. 2019); PEER (arXiv 2206.02096); the HuggingFace card https://huggingface.co/datasets/InstaDeepAI/true-cds-protein-tasks; TabBioMed (arXiv 2611.23779).
- Metric: PEER, Table 1 lists Spearman's rho for fluorescence (the benchmark's one criterion per task, MET-5, https://arxiv.org/abs/2206.02096); TabBioMed's primary metric is MSE, its own default for regression, so one of several; inputs none (no group, time or weight).
- Risks for /add-dataset: the features are the benchmark's own encoding (CLEAN-6: no learned embedding as a feature; a position-wise mutation table from the original release is the tabular reading); SEL-12 doubt above; rows per genotype and duplicate protein sequences after translation (LEAK-19); the 3-or-fewer / 4-or-more cut makes the test targets a different distribution (a shifted test, SPLIT-5).
- Priority: gap + (protein regression, grouped), use case 0 (approximate), source + (Nature 2016, TAPE/PEER), shape 0 (sequence-derived columns), risk - (SEL-12 doubt, built features).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- true_fluorescence: regression; 51738 x 3068; domain Proteomics. Sequence-level regression task predicting the log-fluorescence of higher-order mutant green fluorescent protein (avGFP) sequences. The library was generated via random mutagenesis of the wildtype sequence. Training is restricted to sequences with three or fewer mutations from parent GFP sequences; the test set contains sequences with four or more mutations, following the TAPE and PEER benchmarks; access: open (CC-BY-NC-SA-4.0); the paper's use: TabBioMed task #5: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Sarkisyan et al. 2016 avGFP mutant library; deep-mutational-scan style data, sequence task (TAPE/PEER split by mutation count); 3,068 features (encoding of the translated sequence).
