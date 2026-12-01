---
unique_name: nt_enhancer_type_classification
name: 'Nucleotide Transformer downstream task: enhancer types (revised)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/InstaDeepAI/nucleotide_transformer_downstream_tasks_revised
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/dallatorre_nucleotide_2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): every row is a 400-base human DNA window and nothing else; the benchmark is built to test pretrained genomic language models, and the only feature a tabular model would get is the sequence itself.
- Source: Dalla-Torre et al., "Nucleotide Transformer: building and evaluating robust foundation models for human genomics", Nature Methods 2024 (doi 10.1038/s41592-024-02523-z); revised downstream tasks https://huggingface.co/datasets/InstaDeepAI/nucleotide_transformer_downstream_tasks_revised (the card recommends it over the first version). As published: 30,000 training and 3,000 test windows of 400 bp, class 0, 1, 2 (tissue-specific enhancer, tissue-invariant enhancer, none; class counts 14,994 / 13,922 / 1,084 in the pool, per the task README), enhancers from ENCODE's SCREEN registry labelled with the Meuleman et al. vocabulary, negatives non-overlapping genome chunks; the test set holds out chromosomes 20 and 21.
- Why out: the input is nucleotides, "one unchanged 400-base human DNA window"; sequence data where modality-specific models are the reference is out (SEL-12). The negatives are genome chunks chosen not to contain enhancers (a construction, not an observed class; SEL-16 as a second reading).
- Siblings and duplicates: `fusionai_gene_fusion_ntv2` (`No`, `Wrong Domain / Source Modality`, `AHDS`) is the sibling decision for Nucleotide Transformer inputs; no enhancer-sequence record otherwise (`encode_re2g_enhancer_gene_crispri` is a different table of enhancer-gene pairs).
- Better data: none sought (a sequence task).
- Metric: multiclass MCC (the task README, "Primary Metric: multiclass MCC"; Figure 2a and Supplementary Table 7 of the paper); not needed for the verdict.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Nucleotide Transformer downstream task: enhancer types (revised): Enhancer class (3 codes) from a 400-bp human DNA window; multiclass; 30,000 train / 3,000 test; access: open; the paper's use: dallatorre_nucleotide_2024 (compute-comparison cohort only): chr20/21 test; MCC; related records: `fusionai_gene_fusion_ntv2` ('No'); remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
