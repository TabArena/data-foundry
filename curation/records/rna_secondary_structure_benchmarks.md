---
unique_name: rna_secondary_structure_benchmarks
name: RNAStrAlign + bpRNA-1m (TR0/TS0) + ArchiveII
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2018'
domain: biology & life sciences
problem_type: Other
original_data_state: Other
source_links:
- https://doi.org/10.5281/zenodo.16989562
- https://github.com/KIT-MBS/NucleicBERT
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/upadhyay_nucleicbert_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): RNA secondary-structure prediction, a nucleotide sequence in and a base-pair map out (bpRNA-1m, RNAStrAlign, ArchiveII with the SPOT-RNA TR0/TS0 split); no table and no scalar target, a sequence-to-structure task for sequence models.
- Source: bpRNA-1m (Danaee et al., Nucleic Acids Res. 2018, over 100,000 known secondary structures), RNAStrAlign (Tan et al., Bioinformatics 2017, TurboFold II), ArchiveII (Sloma and Mathews, RNA 2016); as published: sequences with dot-bracket or base-pair files; the Zotero paper counts 37,149 + 10,814 training structures.
- Use case: a structural biologist predicts which bases pair in an RNA from its sequence; the output is a structure, not a tabular target.
- Siblings and duplicates: none (grep bpRNA, RNAStrAlign, ArchiveII); `huesken_sirna_efficacy` is an siRNA efficacy table, unrelated; external collections: the automatic-baselines suite of arXiv 2610.40700, NucleicBERT and SPOT-RNA benchmarks.
- Papers and pages: doi 10.1093/nar/gky285; the record's Zenodo link 10.5281/zenodo.16989562 holds NucleicBERT model weights, not the data; found through arXiv 2610.40700 (per-structure F1).
- Metric: per-structure F1 of predicted base pairs in the source; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- RNAStrAlign + bpRNA-1m (TR0/TS0) + ArchiveII: Base-pair map from an RNA sequence; structured output; 37,149 + 10,814 training structures; access: open; the paper's use: upadhyay_nucleicbert_2026: test on ArchiveII600 and TS0; per-structure F1; DL 0.872; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder. Structured (pairing) output.
