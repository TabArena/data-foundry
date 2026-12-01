---
unique_name: plant_mrna_translation_efficiency
name: PlantRNA-FM translation-efficiency classification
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
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2024'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://github.com/yangheng95/PlantRNA-FM
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/yu_interpretable_2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the only input is a 500-nucleotide 5' UTR string, a sequence task for RNA language models (the paper fine-tunes six foundation models), with no feature table.
- Source: Yu et al., "An interpretable RNA foundation model for exploring functional RNA motifs in plants" (PlantRNA-FM), Nature Machine Intelligence 2024 (doi 10.1038/s42256-024-00946-z); data in github.com/yangheng95/PlantRNA-FM (six TE_Classification text files, about 5 MB). As published: sequence and class pairs per species, Arabidopsis thaliana 3,399 train (1,539 low, 1,860 high; about 4,250 in all) and rice, label 1 = high translation efficiency by mean plus or minus one standard deviation of polysome-profiling TE.
- Why out: the README: one 5' UTR string per row and a fine-tuned encoder. A k-mer table is possible but is our own featurisation of a sequence task (SEL-12), on about 4,000 sequences per species.
- Use case: a plant biologist screens 5' UTR variants for translation efficiency before assaying them; fit approximate; collection: no time dimension, a polysome-profiling experiment per species; type Experimental Results.
- Siblings and duplicates: no translation-efficiency or plant-RNA record in curation/records/ (grep translation, plant, 5' UTR). External collections: the PlantRNA-FM benchmark itself.
- Better data: not searched (the modality, not the size, is the issue).
- Papers and pages: Yu et al. 2024; the benchmark task `yu_interpretable_2024` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: macro F1 per species (Table 1 and Figure 2c), one of several.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- PlantRNA-FM translation-efficiency classification: High vs low translation efficiency from a 500-nt sequence; binary; Arabidopsis ~4,250 and rice sequences; access: open; the paper's use: yu_interpretable_2024 (compute-comparison cohort only): author splits per species; macro F1; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
