---
unique_name: kononova_solid_state_synthesis_recipes
name: Solid-state synthesis product prediction (Kononova et al. text-mined corpus; Malik et al. 2021)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
year: '2019'
domain: chemistry & material science
original_data_state: Other
source_links:
- https://doi.org/10.1038/s41597-019-0224-1
- https://doi.org/10.1021/acs.chemmater.0c03885
- https://github.com/CederGroupHub/text-mined-synthesis_public
- https://raw.githubusercontent.com/CederGroupHub/text-mined-synthesis_public/master/solid-state_dataset_20200713.json.xz
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 31,782 solid-state synthesis reactions text-mined from 23,434 papers (Ceder group); the product-prediction task of Malik et al. outputs a formula and is out of scope, but the recipes carry heating temperatures and times, a regression from target and precursors that Huo et al. 2022 ran; text-mined labels and a larger LLM-mined successor.
- Source: Kononova, Huo, He, Rong, Botari, Sun, Tshitoyan and Ceder, "Text-mined dataset of inorganic materials synthesis recipes", Scientific Data 6:203, 2019 (doi 10.1038/s41597-019-0224-1; the page asked for a login, so only the repository was read); data on GitHub CederGroupHub/text-mined-synthesis_public, files `solid-state_dataset_2019-12-03.json.xz` and `solid-state_dataset_20200713.json.xz` (README: "[2020-07-13] Updated dataset", "31782 solid state reactions and 9518 sol-gel precursor synthesis reactions"). As published (2020 file read, 2026-12-01): one nested JSON, 31,782 reactions, each with `doi`, `target` (formula, composition), `precursors`, the balanced `reaction_string`, `operations` (type, token, `conditions`: `heating_temperature`, `heating_time`, `heating_atmosphere`, mixing device and media) and the source `paragraph_string`; 23,434 DOIs, 17,797 target formulas; 61,037 heating operations, 49,400 with a temperature.
- Use case: a solid-state chemist planning the synthesis of a new compound from chosen precursors predicts the firing (calcination or sintering) temperature before the first trial; Huo et al. 2022 frame it as predicting synthesis conditions from precursor stability. Fit approximate (the label is what a paper reported, as text-mined, not the optimum). Collection: recipes published over decades, each dated by its DOI through the publisher's metadata (`Samples: Over Time`, `Time: Dated`); one target in several papers (`Entities: Recur`). Type Expanding Science Catalogue (a literature-mined database with two releases, its items entering as papers appear).
- Split: no leaf yet: [CAT.next-items] yes (materials not yet made), [CAT.entry-date] yes through the DOI's publication date (to rebuild), [CAT.arrival] needs the measurement; so L-CAT.entry-date or the family-key step (L-FAMILY.key on the target's element set). Prein et al. define year-based, distinct-reaction and novel-material-system splits on this corpus (SyntMTE paper), a claim to read (SPLIT-5).
- Siblings and duplicates: `syntmte_inorganic_synthesis_conditions` (SyntMTE fine-tunes on this corpus: the same data and the temperature task); `inorganic_precursor_recommendation` (He et al. 2023, precursor sets mined from the same group's recipes; not screened yet); `solid_state_synthesis_impurity_phases` (`TBD -> 2nd Tier`, 2, Lee et al. 2025, an independent LLM extraction); `thermoelectric_synthesis_operation_sequences` (771 thermoelectric recipes). External collections: MatRecall (arXiv 2611.33195), as product prediction.
- Better data: https://doi.org/10.6084/m9.figshare.30423274 (Lee, Cruse, Baibakova, Ceder, Jain, Sci Data 2025): 80,806 solid-state reactions extracted with GPT-4o, each with heating temperature, time and atmosphere and the impurity phases, against 31,782 here; the same task (firing conditions from target and precursors), larger and newer; record `solid_state_synthesis_impurity_phases`.
- Papers and pages: Kononova et al. 2019; Malik, Goodall and Lee, "Predicting the outcomes of material syntheses with deep learning", Chem. Mater. 33:616, 2021 (doi 10.1021/acs.chemmater.0c03885: the product formula, not a tabular label); Huo et al., "Machine-learning rationalization and prediction of solid-state synthesis conditions", Chem. Mater. 34:7323, 2022 (arXiv 2204.08151, data and code at CederGroupHub/s4); Prein et al., SyntMTE, ACS AMI 2025 (arXiv 2506.12557); MatRecall (arXiv 2611.33195), which samples at most 48 cases per task in an online stream and scores each task against a specialised model.
- Metric: Huo et al. report the mean absolute error of the heating temperature (about 140 °C in the preprint, not checked in the journal version); SyntMTE reports MAE, RMSE and R2; none deliberate, so the fallback `rmse` (MET-1, MET-5); inputs none.
- Risks for /add-dataset: the target has to be built (which heating step counts: the highest, the last, calcination against sintering) and the JSON flattened, compositions featurised as ours (PROV-11; `Needs extensive data wrangling`); `paragraph_string` holds the answer and goes (LEAK-10); text-mining errors in temperatures and units (PROV-2); the same reaction in several papers (group by target, SPLIT-24); publication bias toward syntheses that worked.
- Priority: gap 0 (chemistry and regression not thin), use case 0 (approximate, framed by later papers), source + (Sci Data paper and an open release), shape + (about 30,000 reactions with conditions), risk - (better data found: the 2025 LLM-mined set; a target to build).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- Solid-state synthesis product prediction (Kononova et al. text-mined corpus; Malik et al. 2021): reaction product from precursors and conditions; classification / formula prediction; access: open; the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); related records: `solid_state_synthesis_impurity_phases` (TBD -> 2nd Tier (related: a newer LLM-mined solid-state corpus)); remarks: Text-mined; output is a formula, not a tabular label.
