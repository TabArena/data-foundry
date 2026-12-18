---
unique_name: ctu_genes_localization
name: 'KDD Cup 2001: Genes (protein localization)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: No Time Dimension'
original_source: Website
year: '2001'
collection_period: Unknown
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://relational.fel.cvut.cz/dataset/Genes
- https://pages.cs.wisc.edu/~dpage/kddcup2001/
- https://huggingface.co/datasets/stanford-star/redelex
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: KDD Cup 2001 task 3, the subcellular localisation of yeast genes from annotation attributes and a gene-gene interaction table (862 training genes, 15 classes); a classic relational task with a published key and metric, but small, outdated (localisation is now predicted from sequence) and with a `Localization` column in the gene table that copies the target.
- Source: KDD Cup 2001 (chairs Hatzis and Page; pages.cs.wisc.edu/~dpage/kddcup2001, read): dataset 2 "Prediction of Gene/Protein Function and Localization", "quite relational in nature", training and test files with READMEs and the answer keys; 45 localisation submissions, winners Hayashi, Sese and Morishita. CTU `Genes` (by Jan Motl), mirrored as ReDeLEx `ctu-genes` (files read): Classification (862 genes, Localization) 1:N Genes (4,346 rows: Essential, Class, Complex, Phenotype, Motif, Chromosome, Function, Localization; one row per motif-function combination) and N:N Interactions (910 gene pairs: Type, Expression_Corr); 3 tables. Entity: gene, 862 rows (nucleus 367, cytoplasm 191, mitochondria 69, ...; 5 classes with 1-4 genes); the Cup's test set adds 381 genes. Merge non-trivial (multi-valued attributes and the neighbours' attributes through Interactions).
- Use case: a biologist annotates the localisation of genes not yet localised; fit approximate, and outdated (sequence models and imaging took over; `seq2loc_protein_localization` and `deeploc2_fungi_membrane_esm2` were `No` on modality, this one is annotation features, tabular). Collection: one genome's annotations; gene ids anonymised, so no parent dates them. Type Expanding Science Catalogue (a cut of the yeast genome database).
- Split: [CAT.next-items] no (genes of the same genome) → Family-key step; open: whether `Complex` serves as a family key ([L-FAMILY.key]) or the split is random ([L-FAMILY.random]); the Cup's own held-out 381 genes interact with training genes (transductive).
- Siblings and duplicates: `ecoli_proteins` (`Yes`, `Outdated`, E. coli localisation from sequence-derived scores), `yeast` (`No`, `Data Quality Issue`, UCI yeast localisation); no record of KDD Cup 2001. External collections: CTU repository, ReDeLEx (genes-original, macro F1).
- Better data: none found for annotation-based localisation (quick look; newer data is sequence-based, another modality).
- Papers and pages: KDD Cup 2001 page; Cheng et al., "KDD Cup 2001 report", SIGKDD Explorations 3(2), 2002; MRDTL (accuracy 0.76), RELAGGS, RPT on the CTU page.
- Metric: accuracy against the answer key (the Cup scored correct predictions, with one test gene counted correct for either of two localisations; KDD Cup page, "Answers"), a competition's deliberate metric of lesser standing (MET-4); fallback `log_loss` for the curator.
- Risks for /add-dataset: `Genes.Localization` equals the target for 861 of 862 genes (drop); `Function` values such as "CELLULAR ORGANIZATION (proteins are localized to the corresponding organelle)" may encode it; rare classes (1-4 genes: `Too Small` per class, merge or drop); `Outdated` (SEL-18). Licence: none stated on the KDD Cup page; open download (zip files), scriptable.
- Priority: gap + (multiclass is thin), use case 0 (a reading, outdated), source + (KDD Cup page with keys), shape 0 (862 genes), risk - (target copy in the gene table, rare classes).
