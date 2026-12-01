---
unique_name: clinvar_coding_variant_pathogenicity
name: vep_pathogenic_coding
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://huggingface.co/datasets/InstaDeepAI/genomics-long-range-benchmark
- https://www.ncbi.nlm.nih.gov/clinvar/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the only input is a window of DNA bases (reference positions -32 to +32 and the alternative allele) and the label contrasts ClinVar pathogenic variants with common gnomAD variants (MAF above 5 percent), a task of DNA language models (the GPN-MSA paper that produced the files); the label is defined by allele frequency and submission source, not by an observed outcome, which TabBioMed itself says ("Allele-frequency, consequence-annotation, and genomic-position fields are excluded because they define or reveal the label").
- Source: InstaDeep, Genomics Long-Range Benchmark, task `variant_effect_pathogenic_clinvar`, built from files of the GPN-MSA paper (Benegas et al., bioRxiv 2023.10.10.561776), original data ClinVar and gnomAD, GRCh38; 38,634 train and 1,018 test sequences, train on chromosomes 1-7, 9-22, X and Y, test on chromosome 8 (the card; CC BY-NC-SA 4.0); the metric is not stated on the card. TabBioMed's cut: 37,166 x 98 (64 reference bases as categories, the alternative allele, 3-mer counts), chromosomes 1, 4 and 21 for test and 5, 6 and 11 for validation.
- Why out: sequence in, label from a database contrast: the input is not a table of measured attributes and the pathogenic-versus-common contrast is a known ascertainment-biased proxy for pathogenicity (the two classes come from different databases with different frequency regimes, an easy contrast flagged by the extraction). The "modality-specific models are clearly better" part of SEL-12 was not measured here (no sequence-model score read), so the reject-checker should weigh the second ground, the label's definition, more than the modality.
- Siblings and duplicates: `atm_missense_function_scores` (`TBD -> Yes`, priority 3: measured function scores with 16 published variant-effect scores as features, a different label) and `brca1_variant_effect_evo2` (`No`, retired on SEL-12 and TP-4); `deafness_gene_carrier_hearing_loss`, `combat_covid_donor_level_scrna` only mention ClinVar. External collections: Genomics Long-Range Benchmark (InstaDeep), GPN-MSA, TabBioMed (task #60, ROC-AUC).
- Better data: none sought (rejected); the ClinVar table with its annotation columns (consequence, conservation scores) is the table version of the task, as `atm_missense_function_scores` does with a measured label.
- Metric: none on the card; TabBioMed uses ROC-AUC.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- vep_pathogenic_coding: binary; 37166 x 98; domain genomics. Classify coding single-nucleotide variants as pathogenic (ClinVar, label 1) or common (gnomAD MAF > 5%, label 0) from DNA sequence context only. Variants are strand-canonicalised (reverse-complemented when the reference allele is a purine, so it is always C or T). Features: GRCh38 reference bases at offsets -32..+32 around the variant (the central base is the reference allele) and the alternative; access: open (CC-BY-NC-SA-4.0); the paper's use: TabBioMed task #60: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: DNA sequence context as categorical bases plus 3-mer counts (built by the benchmark); pathogenic (ClinVar) vs common (gnomAD) is a known easy/ascertainment-biased contrast.
