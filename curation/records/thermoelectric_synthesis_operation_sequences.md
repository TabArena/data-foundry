---
unique_name: thermoelectric_synthesis_operation_sequences
name: TMSR / SPENDE thermoelectric synthesis processes (Na, Chem Mater 2023)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Tiny Data
- 'Samples: Over Time'
- 'Time: Dated'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
domain: chemistry & material science
original_data_state: Other
source_links:
- https://github.com/ngs00/spende
- https://raw.githubusercontent.com/ngs00/spende/main/dataset/tmsr.json
- https://doi.org/10.1021/acs.chemmater.3c01834
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 771 synthesis recipes of thermoelectric materials from the literature (precursors, product, operation sequence with temperatures and times); the source's task is a graph-to-sequence prediction of the operations, and the only tabular task, the firing conditions, has far larger data in the general solid-state corpora.
- Source: Na and Chang, "Artificial Intelligence for Learning Material Synthesis Processes of Thermoelectric Materials", ACS (doi 10.1021/acs.chemmater.3c01834; Chemistry of Materials by the DOI prefix, year not read: the page was not opened); data on GitHub ngs00/spende, `dataset/tmsr.json` (no licence shown). README: "we constructed a benchmark dataset containing precursor materials, product materials, and synthesis processes of 771 unique thermoelectric materials"; the model "predicts necessary synthesis operations and their engineering conditions from chemical compositions of precursor and desired product materials"; "greater than 0.85 in Jaccard similarity and R2-score". As published (file read, 2026-12-01): a JSON list of 771 records, each with `doi`, `target` (formula, elements), `material property` (temperature, Seebeck coefficient, electrical and thermal conductivity, power factor, ZT), `precursors` and `operations` (mixing, heating "1173 5" as kelvin and hours, cooling, grinding, sintering "SPS 40 ...").
- Use case: a thermoelectrics chemist plans the route to a target composition; the tabular part is the heating temperature or time from target and precursors. Fit approximate. Collection: recipes reported in papers, each dated by its DOI (`Samples: Over Time`, `Time: Dated`); 771 unique materials. Type Experimental Results (a closed compilation of one study).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] is a new material of the kinds the data contains and [EXP.repeated] no (one row per material); open: whether the use case holds out a material family ([EXP.kind-key], the element set, then L-EXP.kind).
- Siblings and duplicates: `kononova_solid_state_synthesis_recipes` (31,782 solid-state reactions, the same kind of record); `solid_state_synthesis_impurity_phases` (80,806, LLM-mined); `systematically_verified_thermoelectric_zt` (`TBD -> Yes`, 2): its sysTEm table merges ESTM (Na and Chang, npj Comput. Mater. 2022), whose measured properties are the `material property` block here, so ZT from this file would be a cut of that record's data (PROV-6). External collections: MatRecall (arXiv 2611.33195).
- Better data: https://doi.org/10.6084/m9.figshare.30423274 (Lee et al., Sci Data 2025, 80,806 solid-state reactions with heating temperature and time), record `solid_state_synthesis_impurity_phases`; and the Ceder group corpus (31,782 reactions, 2020), record `kononova_solid_state_synthesis_recipes`: the same condition task over all solid-state chemistry, 40 to 100 times larger, though not thermoelectrics only.
- Papers and pages: the spende README (the paper itself not read); Na and Chang 2022 (ESTM); MatRecall (arXiv 2611.33195), which samples at most 48 cases per task in an online stream and scores each task against a specialised model.
- Metric: Jaccard similarity of the operation set and R2 of the conditions (README); the regression part is one of two, so the fallback `rmse` (MET-1, MET-5); inputs none.
- Risks for /add-dataset: the conditions are free strings ("SPS 40 NaN NaN") to parse into a target; nested JSON; composition features to build (PROV-11); 771 rows (`Tiny Data`); the property block is ESTM's data (PROV-6 against `systematically_verified_thermoelectric_zt`).
- Priority: gap 0, use case 0 (approximate, ours), source + (a journal paper and the data on GitHub), shape 0 (771 rows, the target to build), risk - (better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- TMSR / SPENDE thermoelectric synthesis processes (Na, Chem Mater 2023): operation sequence for synthesising a thermoelectric material; set/sequence prediction (Jaccard); access: unknown (no link found); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Sequence output, not a tabular target.
