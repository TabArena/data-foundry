---
unique_name: dark_reactions_vanadium_selenite_crystallization
name: 'Dark Reactions: vanadium selenite crystallization (Raccuglia et al., Nature 2016)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Varying Delay'
- Many features
collections:
- https://arxiv.org/abs/2611.33195
original_source: Other
year: '2016'
collection_period: Unknown
domain: chemistry & material science
original_data_state: One Table
source_links:
- https://doi.org/10.1038/nature17439
- https://darkreactions.haverford.edu/
- https://static-content.springer.com/esm/art%3A10.1038%2Fnature17439/MediaObjects/41586_2016_BFnature17439_MOESM231_ESM.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: 3,955 hydrothermal syntheses of templated vanadium selenites from one laboratory's archived notebooks, failed ones included, with about 290 reagent, condition and computed descriptor columns and a 1-4 crystallization outcome; a real decision (which reaction to run), published with the data in a Nature paper.
- Source: Raccuglia et al., "Machine-learning-assisted materials discovery using failed experiments", Nature 533:73-76 (May 2016), doi 10.1038/nature17439. As published (Supplementary Data CSV, previewed): one table, 3,955 reactions x 294 columns: the reaction id `XXXtitle` (notebook and entry, `57.1` to `YY92.9`), up to three inorganic, two organic and one oxalate-like reagent with mass and moles, `temp`, `time`, `slowCool`, `pH`, `leak`, component counts, descriptors of the organics (polarizability, projection areas, ASA, H-bond donors and acceptors; max, min and mean) and atomic-property aggregates of the inorganics, `purity` (0-2) and `outcome` (1: 659, 2: 514, 3: 1,504, 4: 1,278). A second CSV holds 276 validation reactions with the model's call and the chemists' intuition; a third file is a WEKA configuration.
- Use case: an exploratory-synthesis chemist chooses which hydrothermal reactions to run: "When carrying out hydrothermal synthesis experiments using previously untested, commercially available organic building blocks, our machine-learning model outperformed traditional human strategies" (abstract); fit direct. Collection: reactions run over years and taken from "archived laboratory notebooks from our laboratory" (abstract); no date per row, only the notebook number in the id (a rebuilt order, unchecked); the outcome is read after the run (18 to 120 hours); type Experimental Results (one laboratory's closed set of runs).
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the organic building block) because [EXP.meets] is a kind the data does not contain (the paper's prospective test used "previously untested" organics) and [EXP.kind-key] yes (`XXXorg1` and `XXXorg2` name the organics; the enough-groups check is open); open: whether later reactions in notebook order fit the use case better ([EXP.meets] later samples, then the Order and windows step on the notebook number), and how reactions with two organics are grouped.
- Siblings and duplicates: none (grep dark reaction, Raccuglia, nature17439); related only: `zeosyn_zeolite_synthesis` (`TBD -> Yes`, hydrothermal zeolite syntheses, another system). External collections: MatRecall (arXiv 2611.33195, the Zotero item, item 52) samples it as one of 22 tasks.
- Better data: none found for this chemistry (quick look: the Dark Reactions Project site, now archived, and its GitHub organisation; its later ESCALATE robot data are perovskite crystallizations, another system).
- Papers and pages: Raccuglia et al. 2016 with its Supplementary Data; darkreactions.haverford.edu (archived); arXiv 2611.33195 as a user.
- Metric: the paper reports the success rate of the reactions the model picked ("a success rate of 89 per cent", abstract), a hard-decision rate with no threshold or cost fixed for a benchmark, so the fallback on probabilities (`log_loss`, MET-6); the paper's binary framing of the four grades was not re-read; inputs none.
- Risks for /add-dataset: `purity` is graded on the product, known only after the reaction (LEAK-10: drop); the target to choose (the four grades, or crystals against none as the paper's model may have used; problem type left empty until read); raw reagent names and masses next to their descriptors; `slowCool` has `?` values; the notebook order as time is unchecked (SPLIT-22).
- Priority: gap 0 (chemistry is not thin; multiclass would be, if the four grades ship), use case + (the paper's own decision, direct), source + (Nature paper with its data), shape + (3,955 reactions, about 290 mixed columns), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- Dark Reactions: vanadium selenite crystallization (Raccuglia et al., Nature 2016): crystallization outcome of hydrothermal syntheses (incl. failed experiments); classification (macro-F1); about 4k reactions with reagent/condition descriptors; access: open (portal not checked); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Real lab notebook data incl. failures; tabular descriptors published with the paper.
