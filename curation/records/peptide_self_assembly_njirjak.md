---
unique_name: peptide_self_assembly_njirjak
name: Self-assembling peptides (Njirjak et al., Nat Mach Intell 2024)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- 'Target: Unknown'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.09994
original_source: Other
year: '2024'
domain: chemistry & material science
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1038/s42256-024-00928-1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 368 literature-compiled peptides labelled self-assembling or not; sequence-only with variable length (up to 24 residues, some modified residues), tiny, and the label sources pooled from many papers.
- Source: Njirjak, Zuzic, Babic, Jankovic, Otovic, Kalafatovic and Mausa, "Reshaping the discovery of self-assembling peptides with generative AI guided by hybrid deep learning", Nature Machine Intelligence 6(12):1487-1500, 2024 (doi 10.1038/s42256-024-00928-1; University of Rijeka); a follow-up preprint describes the curated set as 368 peptides used to train a recurrent classifier that acts as the fitness oracle of a genetic algorithm. As used by the Zotero paper: 368 sequences, classes 0/1, four sequences with the notation P' for a modified residue and no dictionary, a stratified 80:20 split (294/74). The article and its data statement could not be opened in this run, so the origin of the labels (compiled from the literature, possibly with simulation-derived scores) is not confirmed.
- Use case: a peptide chemist screening designed sequences for the ability to self-assemble before synthesis; fit approximate (labels of mixed origin, conditions not part of the row). Collection: a one-off compilation over many papers, dates not recorded (`Samples: Unknown`, `Target: Unknown`); type `Expanding Science Catalogue` is the nearest (a cut of the literature on self-assembly) but it is a one-off deposit of one paper, so `Experimental Results` may fit better; the curator decides.
- Split: leaf [L-FAMILY.random] (Family-key step, via CAT.next-items "no") because no family key can be computed from a sequence; open: sequence clusters as a family key, and whether the type is a catalogue (then CAT.entry-date, no date shipped).
- Siblings and duplicates: none for self-assembly in `curation/records/`; the same group's other sets are not in the records. Sequence-only peptides: `peptides_hemolytic` and its siblings, `acp_*`. Possible overlap of the 368 with the Zotero paper's other sets: none expected.
- Better data: none found; a later dataset from the same field (data mining of the literature with language models, arXiv 2411.05421) exists but is a text-mining set, not a checked table.
- Papers and pages: the Nature Machine Intelligence article; the Zotero paper (macro-F1 GPT-6.1 Sol 0.857, TabFM 0.808, TabPFN v2 and XGBoost 0.750 on 74 test peptides).
- Metric: none found; the Zotero paper's macro-F1 is its habit; so the fallback; inputs none.
- Risks for /add-dataset: locate the table and licence (not checked); sequence-only, variable-length input needing a feature encoding (SEL-12 as the hemolytic precedent); modified-residue notation; label pooled across conditions; 368 rows, 74 test (TP-5 borderline); possible near-duplicate sequences (the paper's check says no repeats, not near repeats; LEAK).
- Priority: gap +, use case +, source -, shape - (368 sequences, one text column), minus for the tiny sequence-only shape.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 17: "A Systematic Comparison of In-Context Learning Strategies for Peptide Property Prediction in Low-Data Regimes" (https://arxiv.org/abs/2611.09994).
- Self-assembling peptides (Njirjak et al., Nat Mach Intell 2024): self-assembles yes/no; binary; 368 peptides (up to 24 residues); access: open per the publication (data location not checked); the paper's use: stratified 80:20 split (294/74); macro-F1; GPT-6.1 Sol 0.857, TabFM 0.808, TabPFN v2 0.750, XGBoost 0.750; remarks: Sequence-only input; literature-compiled labels; some sequences with modified residues (P').
