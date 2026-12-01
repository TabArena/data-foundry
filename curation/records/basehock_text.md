---
unique_name: basehock_text
name: BASEHOCK (20 Newsgroups baseball vs hockey)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- NLP (Text)
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.15329
original_source: Website
year: '? (1995)'
collection_period: Unknown
domain: technology & internet
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://jundongl.github.io/scikit-feature/datasets.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`NLP (Text)`, SEL-12): word counts of 20 Newsgroups posts, a topic classification of documents (rec.sport.baseball vs rec.sport.hockey) where text models are the established method; the columns are a vectorised vocabulary, not attributes of an entity.
- Source: the 20 Newsgroups collection (Ken Lang, about 1995; http://qwone.com/~jason/20Newsgroups/: "a collection of approximately 20,000 newsgroup documents", "a popular data set for experiments in text applications of machine learning techniques, such as text classification and text clustering"). As published in scikit-feature (https://jundongl.github.io/scikit-feature/datasets.html): 1,993 posts x 4,862 binary-discrete word features, two classes (rec.sport.baseball vs rec.sport.hockey), a feature-selection benchmark.
- Use case: none beyond routing a post to its newsgroup, a text task; type Database Snapshot (posts read once, dates dropped by the cut).
- Siblings and duplicates: `pcmac_text` is the other 20 Newsgroups pair from the same scikit-feature page (the same verdict); no other 20 Newsgroups record (grep over curation/records/). External collections: scikit-feature; TabOmics (arXiv 2611.15329) HDLSS suite.
- Papers and pages: Lang, "NewsWeeder: Learning to filter netnews", ICML 1995; Li et al., "Feature Selection: A Data Perspective", ACM CSUR 2017 (scikit-feature).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329).
- BASEHOCK (20 Newsgroups baseball vs hockey): binary; 1,993 x 4,862 word counts; access: open; the paper's use: HDLSS (TabPFN-Wide selection of scikit-feature): stratified 3-fold CV x10, AUROC; TabOmics v2.5 x8 mean AUROC 0.943 over all 46 tasks (HDLSS: 6 wins / 5 losses vs TabPFN-3.5 x8); remarks: Text (bag of words), not a native table.
