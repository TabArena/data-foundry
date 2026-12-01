---
unique_name: binnd_dna_hybridization
name: BINND DNA hybridization dataset
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://zenodo.org/records/19500646
- https://github.com/dna-storage/BINND
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/matange_deep_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): 144.6 million measured bound/unbound labels of pairs of 20-base DNA strands whose only inputs are the two sequences; the source's model is a CNN on the raw sequences and beats the thermodynamic tools by a wide margin, so it is a sequence task, not a table.
- Source: Matange et al., "Deep Learning Predicts Dissimilar DNA-DNA Binding and Engineers Hyperconnected Networks", Nature Communications 2026 (doi 10.1038/s41467-026-75395-w); data Zenodo 10.5281/zenodo.19500646 ("BINND Dataset", 2026-04-10, 2.5 GB zip, three CSVs of 9.6 GB): seq1, seq2, label, with read frequencies, experiment ids and precomputed Primer3, NUPACK and distance comparators; an ultra-high-throughput wet-lab assay against 26 baits.
- Use case: predicting hybridisation of designed strands (DNA data storage, diagnostics probes); real, measured, but the inputs are sequences.
- Siblings and duplicates: none in `curation/records/`.
- Better data: not searched (out of scope by modality).
- Papers and pages: Matange et al. 2026; arXiv 2610.40700 (automatic-baselines, accuracy on the authors' random 8:1:1 split).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- BINND DNA hybridization dataset: Whether two DNA strands hybridize; binary; 144.6 million pairs; access: open (2.5 GB zip); the paper's use: matange_deep_2026: random 8:1:1; accuracy; DL 0.835; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder. Very large.
