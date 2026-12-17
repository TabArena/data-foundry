---
unique_name: retraction_watch_openalex_retraction
name: Retraction Watch + OpenAlex (paper retraction)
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
- 'Target: Varying Delay'
- 'Features: Read Later'
- 'Features: Revised Later'
original_source: Other
collection_period: Unknown
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/
- https://gitlab.com/crossref/retraction-watch-data
- https://arxiv.org/abs/2205.01833
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: a paper-retraction task built by our own rule, joining Crossref's Retraction Watch database (retracted papers by DOI) to OpenAlex works, authors, institutions and venues; a rich relational history (authors' earlier papers and retractions), but no source published the task, the negatives are ours to sample, and retraction arrives years later.
- Source: Retraction Watch database (Center for Scientific Integrity), acquired and opened by Crossref in 2023: a CSV in gitlab.com/crossref/retraction-watch-data, "updated once per working day", columns Record ID, Title, Subject, Institution, Journal, Publisher, Country, Author, ArticleType, RetractionDate, RetractionDOI, OriginalPaperDate, OriginalPaperDOI, RetractionNature, Reason, Paywalled, Notes (Crossref documentation, read); OpenAlex (Priem, Piwowar and Orr, arXiv 2205.01833, CC0 snapshot). Tables the task needs: works 1:N authorships N:1 authors, N:1 institutions; works N:1 sources (venues); label by DOI from the RW CSV; 4-5 tables. Entity: published paper; positives tens of thousands of retractions (count not checked), negatives sampled from about 250M works. Merge non-trivial (each author's earlier works and retractions, the venue's history).
- Use case: a publisher's research-integrity team screens submissions or published papers for likely retraction (paper mills); tools exist, but no source states this task here; fit approximate, and the label is our construction (SEL-3/SEL-8 doubt, not a reject per the run's brief). Collection: works dated by publication; the retraction arrives after a delay of months to decades (varying delay, censored for recent papers); OpenAlex fields are a snapshot and are revised (author disambiguation, citation counts, `is_retracted`). Type Dated Event Log.
- Split: [LOG.meets] → [L-ORDER.windows] on the publication date, with a gap for the retraction delay (SPLIT-10); open: the delay is long, so recent windows are unlabelled; author groups (SPLIT-24).
- Siblings and duplicates: none (grep retraction); `openalex_paper_citation_outcome` (this run) shares the OpenAlex tables; `openalex_journal_citedness` (`TBD -> 2nd Tier`, `No Good Target (yet)`). External collections: none.
- Better data: none (Retraction Watch is the reference database; quick look).
- Papers and pages: Crossref Retraction Watch documentation; OpenAlex paper; studies of retraction predictors (not read).
- Metric: none from a source; fallback `log_loss` (a rare positive; PR AUC would be the habit).
- Risks for /add-dataset: OpenAlex's `is_retracted` and any post-publication count are leaks (as-of rebuild from dated works, LEAK-10); the negative sample decides the base rate; retraction delay censors recent papers (SPLIT-9); author names are personal data (no names as features). Licence: OpenAlex CC0, open S3 snapshot; Retraction Watch CSV free via Crossref, terms beyond the site's CC BY 4.0 not stated; scriptable.
- Priority: gap 0, use case 0 (our framing), source + (Crossref, OpenAlex paper), shape + (5 tables, non-trivial author histories, large), risk - (label and negatives built by us, long varying delay).
