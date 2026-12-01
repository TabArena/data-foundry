---
unique_name: inorganic_precursor_recommendation
name: SynthesisSimilarity precursor sets (He et al., Sci Adv 2023; Dryad)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Out-of-scope Task (CTR/RecSys/Ranking)
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.33195
original_source: Other
year: '2023'
collection_period: Unknown
domain: chemistry & material science
problem_type: Other
original_data_state: Other
source_links:
- https://doi.org/10.6078/D1XD96
- https://doi.org/10.1126/sciadv.adg8180
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Out-of-scope Task (CTR/RecSys/Ranking)`, SEL-9): a recommendation task by the source's own words: rank candidate precursor sets for a target material and score the top five by exact match, from 29,900 recipes text-mined from the literature; the target is a set of compounds, not a class or a value.
- Source: He, Huo, Bartel, Wang, Cruse and Ceder, "Precursor recommendation for inorganic synthesis by machine learning materials similarity from scientific literature", Sci Adv 9 (2023-06-09), doi 10.1126/sciadv.adg8180; data on Dryad (doi 10.6078/D1XD96). Abstract: "automatically learn which precursors to recommend for the synthesis of a novel target material"; "When proposing five precursor sets for each of 2654 unseen test target materials, the recommendation strategy achieves a success rate of at least 82%".
- Use case: a synthesis planner or autonomous lab picks precursors for a new target; a ranking of sets, not a prediction a tabular model makes.
- Siblings and duplicates: `kononova_solid_state_synthesis_recipes` (unscreened, the same text-mined corpus with a product-prediction task) and `solid_state_synthesis_impurity_phases` (`TBD -> 2nd Tier`) are related; neither is this task.
- Papers and pages: He et al. 2023 (PMC10256153); MatRecall (arXiv 2611.33195, item 52) as a user.
- Metric: top-5 exact-match success rate; not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- SynthesisSimilarity precursor sets (He et al., Sci Adv 2023; Dryad): precursor set for a target material; set prediction (exact match); access: open; the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Set-valued target from text-mined recipes (Kononova corpus); not a standard tabular task.
