---
unique_name: pcmsp_synthesis_action_graphs
name: PcMSP (Yang et al., EMNLP Findings 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- NLP (Text)
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
year: '2022'
domain: chemistry & material science
original_data_state: Other
source_links:
- https://github.com/Xianjun-Yang/PcMSP
- https://arxiv.org/abs/2210.12401
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`NLP (Text)`, SEL-12): an annotated text corpus of synthesis paragraphs from 305 articles, for sentence classification, named-entity recognition and relation extraction; a raw-text task where language models are the tool, with no table.
- Source: Yang et al., "PcMSP: A Dataset for Scientific Action Graphs Extraction from Polycrystalline Materials Synthesis Procedure Text", Findings of EMNLP 2022 (arXiv 2210.12401); GitHub Xianjun-Yang/PcMSP (MIT for the repository): "Original folder contains annotated raw data; json files are processed data", 242 training and 30 test files in the public release.
- Use case: information extraction from papers (building synthesis databases); no prediction on tabular rows.
- Siblings and duplicates: none (grep PcMSP); the text-mined synthesis records `kononova_solid_state_synthesis_recipes`, `solid_state_synthesis_impurity_phases` are tables an extraction like this produces. External collections: MatRecall (arXiv 2611.33195).
- Papers and pages: the README and the arXiv abstract.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- PcMSP (Yang et al., EMNLP Findings 2022): action-graph extraction from synthesis text; structured extraction; access: open (link not checked); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Text / NLP task, not tabular.
