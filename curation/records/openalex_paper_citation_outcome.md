---
unique_name: openalex_paper_citation_outcome
name: OpenAlex works (5-year citations)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Features: Read Later'
- 'Features: Revised Later'
original_source: Other
year: '2022'
collection_period: Unknown
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://arxiv.org/abs/2205.01833
- https://openalex.org/
- https://docs.openalex.org/download-all-data/openalex-snapshot
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: citations within five years of publication, built by our rule from OpenAlex's works, authorships, authors, institutions and venues (CC0); the same shape as `patentsview_patent_forward_citations`: a standard impact proxy with a non-trivial author and venue history, but no source states the task, and the snapshot's author and venue fields are read later.
- Source: OpenAlex by OurResearch (Priem, Piwowar and Orr, "OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts", arXiv 2205.01833, 2022); monthly snapshot on S3, CC0, no account. Tables the task needs: works (publication date, type, venue, topics, references) 1:N authorships N:1 authors, N:1 institutions; works N:1 sources; works N:N referenced works; 5 tables. Entity: paper; millions of works, a sample needed. Target: citations in the first five years, from `counts_by_year` (OpenAlex keeps per-year counts for the last ten years only, so works of about 2013-2020). Merge non-trivial (authors' and venues' earlier output and citations, as of the publication date).
- Use case: a funder, publisher or library judges early impact; the science-of-science literature predicts citations at publication; a reading here; fit approximate. Collection: works dated; the label accrues over a fixed 5-year window (fixed delay); author and venue aggregates are snapshot values and disambiguation is revised. Type Dated Event Log.
- Split: [LOG.meets] → [L-ORDER.windows] on the publication date, the gap the 5-year window (SPLIT-10); open: none.
- Siblings and duplicates: `patentsview_patent_forward_citations` (`TBD -> 2nd Tier`, priority 2, the patent analogue), `openalex_journal_citedness` (`TBD -> 2nd Tier`, `No Good Target (yet)`, venue level), `journal_score_jcr`, `journal_score_sjr` (`No Good Target (yet)`); `retraction_watch_openalex_retraction` (this run) shares the tables. External collections: none for this task (RelBench v2's rel-arxiv has a paper-citation task on arXiv data).
- Better data: none (OpenAlex is the largest open index; Semantic Scholar and Dimensions are alternatives, not larger for this use; quick look).
- Papers and pages: OpenAlex paper and documentation; citation-prediction literature (not read).
- Metric: none from a source; fallback `rmse` on a heavy-tailed count (log target or Poisson deviance for the curator).
- Risks for /add-dataset: every author, venue and institution aggregate must be rebuilt from works dated before the paper (LEAK-10, `Features: Read Later`); `cited_by_count`, `counts_by_year` beyond year 5 and the snapshot's h-index are leaks; size (snapshot about 300 GB, subsample by field and year); heavy tail and many zeros. Licence: CC0, open, scriptable.
- Priority: gap 0, use case 0 (a reading), source + (OpenAlex paper, CC0 documented snapshot), shape + (5 tables, non-trivial histories), risk - (target built by us, snapshot features to rebuild as of the date).
