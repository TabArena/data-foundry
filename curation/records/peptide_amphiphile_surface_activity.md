---
unique_name: peptide_amphiphile_surface_activity
name: Peptide amphiphile surface activity library (Houx et al., ChemRxiv 2026)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Target: Unknown'
- 'Entities: Recur'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.09994
original_source: Other
year: '2026'
domain: chemistry & material science
original_data_state: One Table
source_links:
- https://doi.org/10.26434/chemrxiv.15010226.v1
- https://www.github.com/BigChemistry-RobotLab/icl-benchmark
- https://doi.org/10.5281/zenodo.23834634
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: a real measured library (4,233 surface-tension measurements of 154 tripeptide-headgroup C16 amphiphiles at three pH values), more tabular than the sequence-only sets because pH and concentration are numeric inputs; but the data location is unconfirmed and the 409-row binary table is the Zotero paper's own derivation.
- Source: Houx, Kong, Tao, Dankloff, Martens, Hoeksel, Robinson, Huck and Mabesoone, "Data-Driven Discovery of pH-Dependent Surfactant Behavior in a Peptide Amphiphile Library", ChemRxiv 2026 (doi 10.26434/chemrxiv.15010226.v1; Radboud University; I could not open the preprint, the abstract and data-availability statement are unread). As the Zotero paper (Zhao, Voinea, Mabesoone, arXiv 2611.09994, SI S1.1) describes it: 4,233 measurements from 154 sequences, C16 tail, pH 3, 7 and 11, with concentration, solvent, purity, instrument metadata and experiment ids; the "published Houx et al. dataset includes 16 additional PA sequences". The paper's binary table keeps the lowest surface tension per sequence and pH (409 rows), label surface-active when below 50 mN/m, inputs sequence, pH and tail length.
- Use case: a formulation chemist choosing which peptide amphiphiles to synthesise as pH-responsive surfactants; fit direct for a regression of surface tension on sequence, pH and concentration (the raw measurements), approximate for the binary cut. Collection: one laboratory campaign, no time column (`Samples: No Time Dimension`), the target a measurement at once (`Target: Unknown`, the page was not read), several rows per sequence (`Entities: Recur`); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped, whole sequences held out with all their pH and concentration rows) because the use case is a new peptide of a kind the data contains and a sequence has repeated rows; open: whether the designer meets new sequence families (EXP.meets "a kind not contained", the headgroup composition as kind key), and the Zotero paper's own split is a stratified group split by sequence (matches).
- Siblings and duplicates: none for surfactants or amphiphiles in `curation/records/`. Same lab and paper as `peptide_beta_sheet_formation_ir`, `peptide_self_assembly_njirjak`, `acp_lung_cancer`, `acp_breast_cancer` (other data).
- Better data: none found (the preprint is the primary; searched ChemRxiv and the paper citations).
- Papers and pages: the Zotero paper (macro-F1: GPT-6.1 Sol 0.762, XGBoost 0.714, TabFM 0.700, TabPFN v2 0.682 on 81 test rows); the data location (a repository named by the preprint, the paper's GitHub BigChemistry-RobotLab/icl-benchmark or Zenodo 10.5281/zenodo.23834634) not checked.
- Metric: none from the source found (preprint unread); the Zotero paper's macro-F1 is its habit; so the fallback (a regression on surface tension would take `rmse`-type fallback); inputs none.
- Risks for /add-dataset: confirm where the raw 4,233-row table is published and its licence; the sequence is three residues (three categorical columns, tabular-friendly) but only 154-170 distinct sequences, so grouped folds are small (TP-5); concentration is part of each measurement, so the task needs a fixed rule (minimum over concentration is the paper's; the use case could instead fix a concentration); pH, concentration and tail length are design factors; target leakage via purity or experiment id columns (exclude, as the paper does).
- Priority: gap +, use case +, source -, shape - (preprint, about 150 sequences), minus for the unconfirmed data location.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 17: "A Systematic Comparison of In-Context Learning Strategies for Peptide Property Prediction in Low-Data Regimes" (https://arxiv.org/abs/2611.09994).
- Peptide amphiphile surface activity library (Houx et al., ChemRxiv 2026): surface-active yes/no (min surface tension < 50 mN/m) from tripeptide headgroup sequence and pH; binary; 409 sequence-pH rows after the paper kept the minimum of 4,233 measurements on 154 sequences (pH 3/7/11, C16 tail); access: open per the preprint (data location not checked; the published set has 16 more sequences than the paper used); the paper's use: stratified group split by sequence (328/81); macro-F1; GPT-6.1 Sol 0.762, XGBoost 0.714, TabFM 0.700, TabPFN v2 0.682; remarks: Raw data are 4,233 measurements with concentration, solvent, purity; the 409-row binary table is the paper's own derivation (a regression on surface tension vs concentration may be the richer task). Sequence-only inputs (3-mer) plus pH; tiny. Same group as the paper's authors (Mabesoone lab).
