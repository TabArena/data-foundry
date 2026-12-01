---
unique_name: nanocrystal_synthesis_property_db
name: Nanocrystal Synthesis-Property database (Gu et al. 2026)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
original_source: Other
year: '2026'
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://arxiv.org/abs/2601.02424
- https://huggingface.co/datasets/Kai-gu/Synthesis-Properties-Database-for-Nanomaterials
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the Nanocrystal Synthesis-Property (NSP) database: nearly 160,000 synthesis-route and product-property entries extracted by a fine-tuned LLM from about 47,000 articles, released for LLM-based inverse design as gated JSON, not as a table; extraction errors, and InP coverage not checked.
- Source: Gu, Liang, Peng, Guo, Zhong and Fu, "A large-scale nanocrystal database with aligned synthesis and properties enabling generative inverse design", arXiv 2601.02424 (v1 2026-01-04, v2 2026-06-08; read in part): NanoExtractor (Qwen3-14B fine-tuned) extracts synthesis routes (sequences of steps with reactants and conditions) and product properties, "with a primary focus on size and optical properties", at 88% weighted agreement with human experts; data availability: "The NSP database is available at https://huggingface.co/datasets/Kai-gu/Synthesis-Properties-Database-for-Nanomaterials". As published (HF API): gated with automatic approval, MIT licence on the card, task category text-generation, files `dataset.json`, `dataset_low_conf_skip-clean.json` and `Statistics of Product Names.xlsx`; not previewed (gated; the terms were not accepted on the curator's behalf).
- Use case: a synthetic chemist chooses precursors and conditions to reach a target size or emission (the paper's NanoDesigner, checked by experiment on PbSe and MgF2); fit approximate (routes from many papers); collection: one entry per extracted synthesis, whether publication dates ship is unknown (`Samples: Unknown`); type `Experimental Results` (a one-off literature compilation, as `inp_quantum_dot_synthesis_properties`).
- Split: leaf [L-EXP.kind] (Grouped · `UnseenGroup`, the material) because [EXP.meets] a nanocrystal kind the data does not contain and [EXP.kind-key] the product name; open: everything the JSON would settle (fields, units, entries per material, a DOI or year).
- Siblings and duplicates: `inp_quantum_dot_synthesis_properties` (`TBD -> 2nd Tier`, 219 InP syntheses); no duplicate (grep nanocrystal, 2601.02424). External collections: none found.
- Better data: found as better data for `inp_quantum_dot_synthesis_properties`; whether it holds more InP syntheses with measured emission than that record is not checked.
- Papers and pages: arXiv 2601.02424; code at github.com/ime1452/Synthesis-Properties-Database-for-Nanomaterials; NanoExtractor weights on HF.
- Metric: none for property prediction (the paper scores extraction against experts and the designer by experiment), so the fallback `rmse` on the chosen property (MET-8); inputs none.
- Risks for /add-dataset: free-form JSON routes to flatten into features (`Needs extensive data wrangling`); values extracted by an LLM with about 12% weighted disagreement (PROV-3: the fidelity to the papers is unmeasured); properties in mixed units and wording; many materials, so one family per task (InP, CsPbBr3); the original task is generation, not prediction (SEL-8 to weigh); gated access (a note).
- Priority: gap 0, use case 0 (approximate), source + (paper with a data statement), shape 0 (size as a table unknown), risk - (LLM-extracted values, nested records).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `inp_quantum_dot_synthesis_properties`: nearly 160,000 LLM-extracted synthesis-property entries; InP coverage and release not checked.
