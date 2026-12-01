---
unique_name: mp_space_group_from_composition
name: SG_predict cubic subset (Li et al. 2021, Materials Project-derived)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.33195
original_source: Other
year: '2021'
domain: chemistry & material science
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.1016/j.commatsci.2021.110686
- https://arxiv.org/abs/2105.07303
- https://github.com/Yuxinya/SG_predict
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the space groups are those of Materials Project entries (all kinds, hypothetical structures included), one polymorph per composition chosen by a DFT energy above the hull; the labels are computed structures, as `materials_project_properties` and `mp_formation_energies` (`No`, AHDS) decided for the same database.
- Source: Li, Dong, Yang and Hu, "Composition based crystal materials symmetry prediction using machine learning with enhanced descriptors", Comput. Mater. Sci. 198:110686, 2021 (doi 10.1016/j.commatsci.2021.110686; arXiv 2105.07303, read through ar5iv); code and trained models at GitHub Yuxinya/SG_predict; no processed table released ("openly available in Materials Project database"). As used: 125,276 MP entries (September 2020), 102,528 after keeping one structure per composition "with the highest score" of abundance and energy above the hull; the cubic space-group subset 18,325 (text) or 18,324 / 17,367 (Tables 1 and 4); inputs the formula (Magpie and the authors' descriptors).
- Use case: a chemist with a new composition predicts its crystal symmetry before solving the structure; the label it would need is a measured symmetry (ICSD, COD), not a relaxed DFT structure or a hypothetical one.
- Siblings and duplicates: `materials_project_properties` (`No`, AHDS: space group and density of MP entries from the CIF), `mp_formation_energies` (`No`, AHDS: composition input, MP labels); no other SG_predict record. External collections: MatRecall (arXiv 2611.33195), the paper that brought the record in.
- Better data: https://www.crystallography.net/cod/ (Crystallography Open Database, Gražulis et al., since 2009; 535,108 entries on 2026-12-01, CC0; published crystal structures of organic, inorganic and metal-organic compounds and minerals, each with its space group): the same task with measured symmetries; its inorganic share and duplicates not checked.
- Papers and pages: Li et al. 2021 (dataset, metric and availability sections read); Jain et al. 2013 (the Materials Project).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- SG_predict cubic subset (Li et al. 2021, Materials Project-derived): crystal space group from composition; multiclass (accuracy); access: open per publication (data location not checked); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); related records: `materials_project_properties` (No (related: Materials Project)); remarks: Labels from Materials Project (mostly computed/ICSD-derived structures); composition-only inputs.
