---
unique_name: promoter_fragment_mpra_activity
name: MPRA promoter fragments in 7 cell lines (GSE301246)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Multi-target
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE301246
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/barbadillamartinez_regulatory_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the input is a 600-nucleotide DNA fragment and the paper's use needs a sequence model whose predictions for substitutions are compared, not a row-wise table.
- Source: Barbadilla-Martinez et al., "Regulatory grammar in human promoters uncovered by MPRA-based deep learning", Nature 2026 (doi 10.1038/s41586-025-10093-z); data GEO GSE301246. As published: 3,861,949 promoter fragments with Log2RPM activity in seven cell lines (K562, HepG2, LNCaP, HCT116, MCF7, HEK293, U2OS), five development folds; the scored test is the predicted effect of 16,457 observed single-base substitutions, not the activity labels themselves.
- Why out: the README: the features are a 600-character DNA string; the scored endpoint compares a sequence model's predictions for paired reference and mutated sequences. Sequence-to-activity data of this kind are a sequence-model task (SEL-12).
- Use case: a regulatory geneticist reads which promoter variants change activity in a cell line; fit approximate (the training target is activity, the scored target a derived effect); collection: a pooled MPRA experiment, no time dimension; type Experimental Results.
- Siblings and duplicates: `coda_mpra_k562_hepg2_sknsh` (the Malinois MPRA, another record of this run, the same sequence-to-activity modality); no duplicate (other cell lines, fragments and loci). External collections: none.
- Better data: not searched (the modality, not the size, is the issue).
- Papers and pages: Barbadilla-Martinez et al. 2026; the benchmark task `barbadillamartinez_regulatory_2026` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: mean Pearson over 30 promoter and cell contexts between predicted and observed substitution effects (Figure 2d); the target of the training data is a different quantity.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- MPRA promoter fragments in 7 cell lines (GSE301246): Log2RPM activity in 7 cell lines from a 600-nt DNA fragment; multi-output regression; 3,861,949 fragments; access: open; the paper's use: barbadillamartinez_regulatory_2026: train on activity, score predicted substitution effects; mean Pearson over 30 promoter/cell contexts; DL 0.52; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
