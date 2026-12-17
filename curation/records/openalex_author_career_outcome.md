---
unique_name: openalex_author_career_outcome
name: OpenAlex scholarly graph snapshot (works, authorships, authors, institutions, sources, funders, topics)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Revised Later'
original_source: Other
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://arxiv.org/abs/2205.01833
- https://openalex.s3.amazonaws.com/browse.html
- https://doi.org/10.1038/489201a
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 3: an early-career author's survival in publishing (still publishing in year 5 after the first paper, or an h-index at T+5) from the first three years of works, venues, co-authors and institutions in OpenAlex (CC0, 21 entity folders); science-of-science has predicted careers (Acuna et al. 2012), but the target is our rule, author disambiguation is revised between snapshots, and it profiles named people.
- Source: OpenAlex by OurResearch (Priem, Piwowar and Orr, arXiv 2205.01833, 2022); monthly snapshot on S3, CC0, no account. Listed 2026-12-17 (`s3://openalex/data/parquet/`): 21 entity folders (authors, awards, concepts, continents, countries, domains, fields, funders, institution-types, institutions, keywords, languages, licenses, publishers, sdgs, source-types, sources, subfields, topics, work-types, works). Tables the task needs: authors (entity) 1:n authorships (nested in works: work-author-institution, author position) n:1 works (date, type, venue, topics, references, funders/awards) n:1 sources n:1 publishers, n:1 institutions, n:1 topics/fields: 6-8 of 21 used; one-to-many children: authorships and the author's works history, co-author histories; the rest lookups. Entity: author; tens of millions of author ids (a cohort sample needed, e.g. first paper in 2010-2015). Merge non-trivial (works per year, co-authors' and venues' earlier output, as of T).
- Use case: a funder or hiring committee judging an early-career researcher's trajectory (Acuna, Allesina and Kording, "Future impact: Predicting scientific success", Nature 489, 2012, predict h-index 5 years ahead for neuroscientists, with an online predictor); fit approximate (their target is h-index; "still publishing" is ours). Collection `Samples: Over Time` (cohorts by first-publication year), `Time: Dated` (publication dates), `Target: Fixed Delay` (5 years after the first paper or after T), `Entities: Recur` (authors co-author with each other, institutions), `Features: Revised Later` (author ids are re-disambiguated, affiliations and topics recomputed in each snapshot); type `Dated Event Log` (works dated, authors built from them).
- Split: leaf [L-ORDER.windows] because the model meets later cohorts (time key: the first-publication year, label only where T+5 lies before the snapshot); open: whether co-author overlap between train and test cohorts needs a group (a lab's members in both), and the snapshot date against which the label is read.
- Siblings and duplicates: `openalex_paper_citation_outcome` (`TBD -> 2nd Tier`, 2: work-level citations), `openalex_journal_citedness`, `retraction_watch_openalex_retraction` (retraction), `journal_score_jcr`/`journal_score_sjr`: same source, other entities and targets; not a duplicate.
- Better data: quick look only: none found (Microsoft Academic Graph is retired; Dimensions and Scopus are licensed).
- Papers and pages: the OpenAlex paper; Acuna et al. 2012; Sinatra et al. 2016 (Science, random impact rule); Milojević, Radicchi and Walsh 2018 (PNAS, career length) (not read).
- Metric: Acuna et al. report R² for h-index (one of several); for the binary target none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: disambiguation errors split and merge careers (the label "stops publishing" is partly an artefact of a split id); the snapshot has no point-in-time author record, so build every feature from works dated before T and read affiliations from authorships, not from the author entity; `counts_by_year` covers the last ten years only; personal data (names, ORCID) dropped, and profiling individual researchers is a curator's call (SEL-1 not triggered by the source; note it); field differences in publishing rates (stratify or include field). Open S3 snapshot (~hundreds of GB), no account; a script can fetch a sample by works partition.
- Priority: gap + (social science thin), use case 0 (Acuna's actor, our target), source + (paper, documented schema), shape + (millions of authors, works histories), risk - (disambiguation and read-later author fields).
