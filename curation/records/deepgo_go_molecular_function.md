---
unique_name: deepgo_go_molecular_function
name: DeepGO-SE molecular-function data (Swiss-Prot 2021_04)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2023'
collection_period: Unknown
domain: biology & life sciences
problem_type: Other
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5281/zenodo.10369249
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/kulmanov_protein_2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): protein function (6,851 GO terms at once) from the protein's sequence, its ESM2 embedding and a PPI graph; a sequence and graph task, not a table.
- Source: Kulmanov et al., 'Protein function prediction as approximate semantic entailment', Nature Machine Intelligence 2024 (DeepGO-SE); data on Zenodo, 10.5281/zenodo.10369249 (Dec 2023, CC BY 4.0), Swiss-Prot 2021_04 proteins with GO annotations; as used: 43,279 proteins, 6,851 molecular-function terms, 2,845 test proteins.
- Why out: the inputs are the amino-acid sequence (through a protein language model), domains and an interaction graph (SEL-12, as `instadeep_enzyme_classification_challenge`); the target is a 6,851-label multilabel output scored by Fmax over the GO hierarchy, outside our classification and regression types.
- Siblings and duplicates: `protein_location_prediction_challenge` (`No`), another protein-sequence annotation task; no duplicate.
- Papers and pages: the DeepGO-SE paper; reused in https://arxiv.org/abs/2610.40700, task kulmanov_protein_2024.
- Metric: Fmax (CAFA's protein-centric maximum F-measure), the paper's and the task README's.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- DeepGO-SE molecular-function data (Swiss-Prot 2021_04): 6,851 GO molecular-function terms from protein sequence, ESM2 vector, InterPro domains and PPI graph; multilabel; 43,279 proteins; access: open (7 GB archive); the paper's use: kulmanov_protein_2024: author split (2,845 test); Fmax; DL 0.554; related records: `protein_location_prediction_challenge` ('No'); remarks: Protein sequences, 6,851 outputs; not a table.
