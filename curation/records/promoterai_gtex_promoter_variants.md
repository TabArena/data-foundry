---
unique_name: promoterai_gtex_promoter_variants
name: PromoterAI GTEx promoter variants
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2025'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://github.com/Illumina/PromoterAI
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/jaganathan_predicting_2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): each row is a pair of 20,480-base reference and alternate genome windows, a long-sequence deep-learning task; no tabular feature set is published.
- Source: Jaganathan et al., "Predicting expression-altering promoter mutations with deep learning" (PromoterAI), Science 2025 (doi 10.1126/science.ads7373); data and code github.com/Illumina/PromoterAI (GTEx-derived outlier tables). As published: a fine-tuning table of 218,832 observations (57,795 after the authors' filters, 34,704 input pairs in the packaged task) with continuous expression z-scores, and a 588-variant under-expression versus null benchmark.
- Why out: the README: the input is two 20 kb DNA windows per variant, the model a sequence network. A tabular model has nothing but variant annotations to work with, which the paper does not use (SEL-12); the labelled benchmark is also only 588 variants.
- Use case: a clinical geneticist prioritises rare promoter variants likely to cut a gene's expression; fit approximate (GTEx outliers stand in for pathogenic effects); collection: variants of GTEx donors, no row date; type Expanding Science Catalogue (GTEx releases grow).
- Siblings and duplicates: no PromoterAI, GTEx outlier or promoter-variant record in curation/records/ (grep promoterai, gtex, outlier). External collections: none.
- Better data: not searched (the modality, not the size, is the issue).
- Papers and pages: Jaganathan et al. 2025; the benchmark task `jaganathan_predicting_2025` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: AUROC of under-expression against null outliers (Figure 1G), chromosome-wise split; the model 0.80.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- PromoterAI GTEx promoter variants: Under-expression vs null for promoter variants from 20,480-bp ref/alt sequences; binary; 588 test variants, 34,116 fine-tuning rows; access: open (GTEx-derived summary data); the paper's use: jaganathan_predicting_2025: chromosome split; AUROC; DL 0.80; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder.
