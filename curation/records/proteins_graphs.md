---
unique_name: proteins_graphs
name: PROTEINS
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.14900
original_source: Other
year: '2005'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://chrsmrrs.github.io/datasets/docs/datasets/ (TUDataset collection)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): PROTEINS is a graph classification set of the TUDataset collection (1,113 graphs, 2 classes, 39.06 nodes and 72.82 edges on average, node labels and one node attribute); each sample is a graph with no table of its own, and the only tabular form is a vectorisation a paper builds (here persistence-diagram features), so graph models are the tool.
- Source: Borgwardt et al., Protein function prediction via graph kernels, Bioinformatics 2005, from the Dobson and Doig 2003 protein set; as published in TUDataset (Morris et al., ICML 2020 GRL+ workshop): 1,113 graphs, 2 classes, 39.06 nodes and 72.82 edges on average, node labels and one node attribute, adjacency, graph-indicator and graph-label files; no feature table.
- Use case: tell enzyme from non-enzyme from a protein's secondary-structure graph; no tabular prediction point.
- Siblings and duplicates: the other TUDataset records of this Zotero item (`imdb_binary_graphs`, `imdb_multi_graphs`, `proteins_graphs`, `reddit_binary_graphs`), all proposed `No` on the same ground; `nci_aids_antiviral_screen` (`Yes`) names TUDataset `AIDS` only as an external copy of a compound screen whose source is a table; external collections: TUDataset, PyTorch Geometric, OGB-style loaders.
- Papers and pages: https://chrsmrrs.github.io/datasets/docs/datasets/; Borgwardt et al. 2005 (doi 10.1093/bioinformatics/bti1007); Dobson and Doig 2003 (doi 10.1016/S0022-2836(03)00628-4); found through arXiv 2611.14900 (nested ensembles on topological features, 75/25 split, accuracy).
- Metric: accuracy in the graph-kernel literature and in arXiv 2611.14900; not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 31: "Nested Ensemble Learning with Topological Data Analysis for Graph Classification and Regression" (https://arxiv.org/abs/2611.14900).
- PROTEINS: binary enzyme vs non-enzyme; 1,113 graphs, avg 39.3 nodes / 72.8 edges; access: open; the paper's use: 75/25 train-test split, ROSE oversampling; persistence-diagram features (closeness/betweenness/degree2 filtrations) into a nested stacking ensemble; accuracy 78.0 (PS) vs baseline GIN-0 76.2; remarks: Graph data, not a table: each row is a graph; the tabular features are the authors' TDA vectorisations. Small (1-2k graphs).
