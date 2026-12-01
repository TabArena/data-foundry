---
unique_name: llpsense_protein_phase_separation
name: LLPSense condition-dependent phase separation
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
- 'Target: Unknown'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://github.com/NearNiah/LLPSense
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/bae_machine_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 3,080 literature-curated protein x condition observations (phase separates yes or no) with 13 numeric condition columns beside the protein sequence; a real, measured binary task with a grouped split, but the main input is a sequence (a sequence encoder or hand-made sequence features needed), and the 50,557-row table the paper trains on is an interval expansion of the 3,080.
- Source: Bae, Kang, Lee, Yoon and Jung, "A machine learning framework for predicting and modulating condition-dependent protein phase separation", Nature Communications 2026 (doi 10.1038/s41467-026-76248-2; the article page needs a login, so the Methods were not read; facts from the repository README and the author workbook previewed 2026-12-01); data https://github.com/NearNiah/LLPSense (GPL-3.0; `data/raw/Dataset_LLPSense.xlsx`). As published: the workbook has 3,081 rows, 17 columns: `Protein name` (397 names), `Sequence` (922 distinct FASTA texts whose header carries the LLPSDB entry id, e.g. `>LLPS000879`), `Conc` (µM), `pH`, `temp`, `MgCl2`, `NaCl`, `KCl`, three PEG ranges, `Ficoll`, two dextrans, `Glycerol`, `label` (1,687 positive, 1,394 negative) and `cluster/group` (234 groups). Several condition cells are ranges or text ("20-25", "5-10", "0-200", "RT"). The processed release (`Dataset_LLPSense.npz`) holds 50,557 rows, 22,000 positives, 854 sequences, from "interval sampling" of the ranges (task README of arXiv 2610.40700).
- Use case: a biologist asks, for a protein and a set of buffer conditions, whether it forms condensates, to pick conditions before an experiment or to screen engineered variants; fit approximate (sequence features have to be derived; the conditions are the tabular part). Collection: the entries are literature curated from LLPSDB, with no date, no order and no per-row time published (`Samples: Unknown`); the label is each paper's observation (`Target: Unknown`); the same protein recurs under many conditions (`Entities: Recur`, 922 sequences in 3,080 rows); where time lives: none in the workbook; a parent source (LLPSDB) dates an entry by its LLPS id or its source paper's year, not shipped; type `Expanding Science Catalogue` (a cut of LLPSDB).
- Split: leaf [L-FAMILY.key] (Grouped · `UnseenGroup`, sequence cluster) because [CAT.next-items] is yes (new proteins), [CAT.entry-date] has no date in the workbook (LLPSDB ids are issued in sequence but are not the date of entry into this catalogue), and the data computes a family key (the 234 `cluster/group` ids, or clusters computed from the sequence); open: whether the LLPSDB entry or paper year can be rebuilt for [CAT.entry-date], and whether the author's group ids ship stable (the task README of arXiv 2610.40700 says the publication-time cluster assignment arrays are not released).
- Siblings and duplicates: no record of LLPS or condensate data in `curation/records/` or the draft PR records (grep llps, phase separation); `block_copolymer_phase` and `high_entropy_alloy_phase` are materials phases, unrelated. External collections: none known; the parent LLPSDB is its own database.
- Better data: none found in a quick look; LLPSDB (the parent database, later releases) and PhaSepDB hold the same task as raw entries, but the curated, condition-explicit table is this one; the notes of the Zotero extraction name no better table.
- Papers and pages: the Nature Communications paper (above), the repository README; the benchmark reuse is task `bae_machine_2026` of arXiv 2610.40700 (GroupKFold(5) on the group ids, AUROC; a deep model 0.774 against 0.5 for the constant).
- Metric: AUROC is the primary metric (that task's README, Figure 1f of the paper), with average precision and accuracy secondary; the repository README reports accuracy, AUROC and AUPRC side by side (68, 77, 74); one of several, with AUROC the paper's lead (MET-5); inputs: none (the groups only fix the split).
- Risks for /add-dataset: range and text condition cells ("20-25", "RT", "5-10", "0-200") that need an exact rule (CLEAN); the 50,557-row expansion is generated (PROV-3), so build from the 3,080 curated rows and never score on sampled rows; negatives are curated from the same papers (class-dependent recording: a missing condition may mean "not tested"); a sequence column of up to thousands of residues (a sequence feature set such as length and composition, or a `special` feature); duplicate sequences with different names; the `cluster/group` ids are the author's and its clustering threshold is unstated (SPLIT-24, SPLIT-25).
- Priority: gap +, use case +, source +, shape - (3,080 rows, sequence input, text ranges), known risk - (generated expansion, class-dependent recording).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- LLPSense condition-dependent phase separation: Protein phase separation (yes/no) under 13 condition values (temperature, concentration, pH, crowders, salts, glycerol); binary; 3,080 curated entries expanded to 50,557 rows, 854 sequences; access: open; the paper's use: bae_machine_2026: GroupKFold(5) by sequence cluster; AUROC; DL 0.774 vs 0.5; remarks: Protein sequence plus tabular conditions; the expanded rows come from interval sampling of condition ranges (check how real each row is).
