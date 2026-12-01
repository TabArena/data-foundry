---
unique_name: bacterial_genome_phenotype_traits
name: Bacformer genome-phenotype dataset (phenotype labels + NCBI RefSeq/GenBank assemblies), 14-task subset
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- Multi-target
collections:
- https://www.biorxiv.org/content/10.64898/2026.11.24.768817v1
original_source: Other
year: '2025'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/macwiatrak/bacformer-genome-embeddings-with-phenotypic-traits-labels
- https://github.com/YJinling/VenusPheno
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the inputs are whole bacterial genomes (their protein sequences), and the only table published for the task is a 480-dimension Bacformer embedding per genome, a learned embedding that cannot be our features (CLEAN-6); what is left is genome sequence to phenotype, where genome and protein language models are the field's tool (the paper in `collections` compares exactly those), as for `deeploc2_fungi_membrane_esm2`.
- Source: Hugging Face dataset `macwiatrak/bacformer-genome-embeddings-with-phenotypic-traits-labels` (Wiatrak et al., the Bacformer authors; created 2025-05-28, Apache-2.0): about 24.5k GenBank genomes, one parquet file with `genome_name`, `taxid`, `bacformer_genome_embedding` (480 floats, mean of Bacformer's contextual protein embeddings) and 139 trait labels with many gaps, compiled from Madin et al. 2020 (Sci Data 7:170), Weimann et al. 2016 (Traitar, mSystems) and Brbic et al. 2016 (NAR); same or similar traits from two sources kept as separate labels. The genomes themselves are in NCBI, not in the release.
- Use case: inferring the phenotype (Gram stain, motility, sporulation, oxygen use, carbon sources) of a newly sequenced, uncultured or uncharacterised bacterium from its genome; real, but the input is a sequence collection; collection: genomes from GenBank with trait labels from literature-derived trait databases; type `Expanding Science Catalogue` (a cut of a sequence database); dates per genome open (an assembly accession would date it in NCBI).
- Split: not walked (rejected); the paper's is genus-disjoint (8,409/1,257/2,512 genomes), an `UnseenGroup` on the genus.
- Siblings and duplicates: none (grep bacformer, madin, traitar, bacdive, gram stain over `curation/records/` and the draft-PR records, 2026-12-01).
- Better data: not searched (out of scope by modality); a gene-family presence table (Traitar's Pfam profiles, Brbic et al.'s gene families) would be a table we derive, not one published for the task.
- Papers and pages: Bacformer (github.com/macwiatrak/Bacformer); VenusPheno, bioRxiv 10.64898/2026.11.24.768817 (14 binary traits, 12,178 genomes from 2,061 genera, macro balanced accuracy; its GitHub, github.com/YJinling/VenusPheno, releases no genomes, labels or embeddings).
- Metric: the paper's macro balanced accuracy over 14 tasks; the card's tutorial uses ROC AUC per trait. Not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 53: "VenusPheno: Transfer-Guided Task Grouping for Multi-Task Bacterial Phenotype Prediction | bioRxiv" (https://www.biorxiv.org/content/10.64898/2026.11.24.768817v1).
- Bacformer genome-phenotype dataset (phenotype labels + NCBI RefSeq/GenBank assemblies), 14-task subset: 14 binary phenotypes: motility, sporulation, Gram stain, cell shape (bacillus, coccus), aerobic, anaerobic, facultative, utilization of citrate, glucose, glycerol, lactose, maltose, sucrose; 12,178 genomes from 2,061 genera; labels sparse per task; access: open (HF dataset; licence not checked); the paper's use: genus-disjoint train/val/test 8,409/1,257/2,512 genomes; balanced accuracy, macro over 14 tasks; VenusPheno (ProtT5 protein embeddings + Set Transformer MIL) best macro BAcc vs Traitar (73.9), PhenoTrex, BacML, Bacformer, Evo 2; remarks: Inputs are genomes (protein sequences / embeddings), not a native table; a table would be an embedding or gene-family presence matrix we derive. The HF dataset (~25k genomes, 139 traits, from Bacformer, traits from Brbic et al. 2016 and others) is my identification from a web search, not checked; the paper only says 'publicly available Bacformer dataset'. Multi-label with missing labels; grouped by genus. No record (grep bacformer, bacdive, sporulation, gram stain).
