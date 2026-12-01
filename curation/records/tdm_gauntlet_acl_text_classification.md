---
unique_name: tdm_gauntlet_acl_text_classification
name: TDM-Gauntlet (24 ACL-venue text classification tasks)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- NLP (Text)
tags:
- AI-Filled (Verify)
collections:
- https://arxiv.org/abs/2611.20191
original_source: Github
year: '2026'
collection_period: Unknown
domain: Multimedia (from non-tabular modalities)
problem_type: Other
original_data_state: Other
source_links:
- https://github.com/NaiveNeuron/TDM-Gauntlet
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`NLP (Text)`, SEL-12): a bundle of 46 English text-classification and ranking test sets from 24 ACL-venue papers (rhetorical roles, intent, stance, essay scoring, relation classification, legal segmentation), assembled to test LLM decision models; raw text where language models are the tool, no table.
- Source: Šuppa and Kopčan, "Do We Still Need Fine-Tuned Classifiers? Swapping Typed Decision Models into 24 ACL-Venue Papers", arXiv 2611.20191 (2026): "The resulting 46 English test sets, with their questions and published scores, form the TDM-Gauntlet benchmark" (abstract); "We will release TDM-Gauntlet with the code, prompts, test manifests and responses" (sec. 1). The repository https://github.com/NaiveNeuron/TDM-Gauntlet "does not contain the test data or the model responses": scripts rebuild each test set from its source, some gated (consent form, LDC licence).
- Use case: none tabular; each component is a text task of its source paper (e.g. DREsS essay scoring, EZ-STANCE tweet stance, LegalSeg).
- Siblings and duplicates: no other record (grep on TDM-Gauntlet, NaiveNeuron); none of the 24 component datasets has a record. External collections: none.
- Papers and pages: arXiv 2611.20191 (the Zotero item, item 38); the GitHub repository.
- Metric: each test set keeps its paper's own metric (micro-F1, QWK, Kendall tau, nDCG, macro-F1); not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 38: "Do We Still Need Fine-Tuned Classifiers? Swapping Typed Decision Models into 24 ACL-Venue Papers" (https://arxiv.org/abs/2611.20191).
- TDM-Gauntlet (24 ACL-venue text classification tasks): text classification and ranking tasks of 24 ACL-venue papers (46 test sets), e.g. BIORC800 (Lan et al. 2024); CICC (den Hengst et al. 2024); ConTempo (Niu et al. 2024); DREsS (Yoo et al. 2025); Entity or Relation Embeddings; Explanation ranking (Bailleux et al. 2026); EZ-STANCE; FactPICO (Joseph et al. 2024); FENICE (Scire et al. 2024); INLI (Havaldar et al. 2025); LegalSeg (Nigam et al. 2025); LifeTox (Kim et al. 2024); MADE (Agarwal et al. 2026); MedReadMe; MISMATCHED (Shaik et al. 2025); Navigating the Unknown; PiNose (Zhang et al. 2024b); PRP-Graph (Luo et al. 2024); Re3-Sci edit intent (Ruan et al. 2024); Scalar Constructs (Licht et al. 2025); SciPrompt (You et al. 2024); SMARTER (Nghiem et al. 2026); TTP mapping (Nguyen et al. 2024); XSTest (Rottger et al. 2024); access: announced as a release bundle by the paper; the paper's use: each paper's own splits and metrics, predictors swapped for a typed decision model; remarks: NLP text classification, not tabular; one record for the bundle.
