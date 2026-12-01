---
unique_name: protein_solubility_proteinea
name: proteinea_solubility
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '? (2018)'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/proteinea/solubility
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: E. coli solubility from an amino-acid sequence (71,421 sequences); the sibling `peptides_soluble` is `TBD -> 2nd Tier`, so the two stay aligned.
- Source: Hugging Face `proteinea/solubility` (MIT, doi 10.57967/hf/1103; README empty, no source stated): `sequences` (19 to 1,690 characters), `labels`; train 62.5k, validation 6.94k, test 2k. The counts match DeepSol (Khurana et al., Bioinformatics 2018, 62,478 / 6,942 / 2,001, from PSI:Biology expression records; not confirmed on the card). TabBioMed task #8 turns the sequences into 8,000 3-mer frequency features.
- Use case: choosing constructs for E. coli expression from sequence alone; fit direct for the task, but the input is a sequence (SEL-12).
- Split: leaf L-FAMILY.key (a sequence catalogue with train, validation and test sets); open: homology across the splits.
- Siblings and duplicates: `peptides_soluble` (PROSO II labels, `TBD -> 2nd Tier`, AI screened, marker Wrong Domain / Source Modality: this reject differs from it and the main session should align the two); sequence-only precedents `antigen_avida_hil6` and `protein_location_prediction_challenge` (`No`).
- Better data: none needed; the PROSO II set (82,000 proteins) is the larger source of the sibling.
- Metric: not needed for a reject; TabBioMed uses ROC-AUC.
- Fast reject refuted: a fast reject was proposed under `Wrong Domain / Source Modality`, SEL-12, a likely No and refuted by the reject check, because: Solubility from sequence has a fixed-rule descriptor tradition (composition, physico-chemical features, PROSO II, SOLpro); no measured gap is cited; the sibling peptides_soluble (solubility from sequence) is TBD -> 2nd Tier, so the two should agree (https://huggingface.co/datasets/proteinea/solubility).
- Risks for /add-dataset: confirm the source (DeepSol, PSI:Biology; the card is empty); build only CLEAN-6-allowed fixed-rule features (not TabBioMed's 3-mers); homology across splits (LEAK-17), duplicates (LEAK-19) and overlap with `peptides_soluble` (PROSO II); DeepSol's CNN against classical features; move to `No` if the gap is large.
- Priority: gap +, use case +, source 0, shape 0, risk - (SEL-12, overlap with the sibling).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- proteinea_solubility: binary; 71421 x 8000; domain Proteomics. Sample-level binary classification task predicting protein solubility. Labels: 1 = soluble, 0 = insoluble. Features are k-mer (k=3) frequency vectors computed from single amino-acid sequences. Missing feature values are not imputed; access: open (MIT); the paper's use: TabBioMed task #8: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); related records: `peptides_soluble` (TBD -> 2nd Tier); remarks: Sequence task as 3-mer frequency vectors (8,000 features); original source of the HF copy not stated (likely the DeepSol / PSI:Biology set, Khurana et al. 2018) - screener to confirm.
