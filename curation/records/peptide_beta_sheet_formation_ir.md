---
unique_name: peptide_beta_sheet_formation_ir
name: Beta-sheet formation of self-assembling peptides (Talluri et al., Sci Adv 2025)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- 'Target: Unknown'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.09994
original_source: Other
year: '2025'
domain: chemistry & material science
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1126/sciadv.adt9466
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 268 synthesised pentapeptides labelled by the IR beta-sheet signature, a real experiment, but sequence-only, tiny and chosen by an active-learning loop; the data file is unlocated.
- Source: Talluri, Sankaranarayanan, Fry and Batra, "Discovery of Unconventional and Nonintuitive Self-Assembling Peptide Materials Using Experiment-Driven Machine Learning", Science Advances 11(24):eadt9466, 2025 (doi 10.1126/sciadv.adt9466; Argonne Center for Nanoscale Materials and the University of Illinois Chicago). Per Argonne's summary and an author-page abstract: more than 250 in-house synthesised and spectroscopically characterised peptides, 268 pentapeptides tested, 96 forming beta-sheet assemblies, and a web interface to the models. As used by the Zotero paper (arXiv 2611.09994): 268 sequences, classes 0/1, no repeated sequences, a stratified 80:20 split (214/54). The article page and its data statement could not be opened (HTTP 403).
- Use case: a materials scientist deciding which pentapeptide to synthesise next for self-assembling beta-sheet materials; fit approximate (the rows are the loop's own picks, not a random draw of sequence space). Collection: rounds of an active-learning campaign, the round of each peptide not known to us (`Samples: Unknown`, `Target: Unknown`); type `Experimental Results` (the rounds are one team's closed campaign).
- Split: leaf [L-EXP.random] (Random, one row per item) because the use case is a new item of the kinds contained and no sequence repeats; open: the campaign rounds if shipped (EXP.meets "later samples, one after another" would send it to the Order and windows step), and the sequence similarity as a family key.
- Siblings and duplicates: none for this experiment in `curation/records/` (grep beta-sheet, pentapeptide, Talluri). Sequence-only peptide records: `peptides_hemolytic` (2nd Tier), `acp_breast_cancer`, `acp_lung_cancer`.
- Better data: none found; the paper's own curated 250+ peptide database is the source.
- Papers and pages: the Science Advances paper; the Zotero paper (macro-F1 XGBoost 0.800 best, TabFM 0.733, TabPFN v2 0.653 on 54 test peptides).
- Metric: none found (the article page was not readable); the Zotero paper's macro-F1 is its habit; so the fallback; inputs none.
- Risks for /add-dataset: locate the data file and licence (not checked); sequence-only input of five residues (SEL-12 weak: five categorical positions can be tabular, but there is no other column; Wrong Domain marker kept as a flag for the curator); 268 rows, 54 test, about 96 positives (TP-5 borderline); selection bias from the active-learning rounds (PROV-3 does not apply, the data are measured; the sample is not a random draw, SEL-16 to read).
- Priority: gap +, use case +, source +, shape - (268 rows, five categorical positions), minus for the tiny sequence-only shape.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 17: "A Systematic Comparison of In-Context Learning Strategies for Peptide Property Prediction in Low-Data Regimes" (https://arxiv.org/abs/2611.09994).
- Beta-sheet formation of self-assembling peptides (Talluri et al., Sci Adv 2025): beta-sheet signature in IR (0/1); binary; 268 peptides (5-mers); access: open per the publication (data file location not checked); the paper's use: stratified 80:20 split (214/54); macro-F1; XGBoost 0.800 best, TabFM 0.733, TabPFN v2 0.653; remarks: Sequence-only input; experiment-driven ML campaign data (active-learning selected peptides, so selection bias).
