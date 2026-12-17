---
unique_name: clinvar_variant_reclassification
name: ClinVar submissions (variant_summary, submission_summary, var_citations, gene_specific_summary, cross_references, hgvs4variation)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Revised Later'
original_source: GOV Website
domain: biology & life sciences
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1093/nar/gkx1153
- https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/
- https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/archive/
- https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/README
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: whether a variant of uncertain significance (or with conflicting classifications) in one monthly ClinVar release is resolved to (likely) pathogenic or benign within N months, from its submission history, submitters, citations and gene; NCBI keeps monthly archives of every tab-delimited table since 2014 (verified), so the label is read from two dated releases, not built from a snapshot.
- Source: NCBI ClinVar (Landrum et al., "ClinVar: improving access to variant interpretations and supporting evidence", NAR 46:D1062, 2018); FTP `pub/clinvar/tab_delimited/` listed 2026-12-17: 11 tables (`variant_summary`, `submission_summary`, `var_citations`, `cross_references`, `gene_specific_summary`, `hgvs4variation`, `allele_gene`, `variation_allele`, `organization_summary`, `summary_of_conflicting_interpretations`, plus README), and `archive/` with monthly copies per year from 2014 (2025-2026 at the top level: `variant_summary_YYYY-MM`, `submission_summary_YYYY-MM`, `gene_specific_summary_YYYY-MM`, `summary_of_conflicting_interpretations_YYYY-MM`). README: `ClinicalSignificance` is the aggregate germline classification, `LastEvaluated` the latest date last evaluated over submissions. Tables the task needs: `variant_summary` (entity: variation per assembly, ~3M variants as the scout says, not counted; VUS/conflicting a subset) 1:n `submission_summary` (one row per SCV: submitter, classification, date last evaluated, review status, collection method, origin), 1:n `var_citations`, 1:n `summary_of_conflicting_interpretations`, n:1 `gene_specific_summary`, n:1 `organization_summary` (submitter type), 1:n `cross_references`/`hgvs4variation`: 5-7 of 11 used, 3-4 one-to-many children. Merge non-trivial (submission histories per variant, submitter track records).
- Use case: a clinical genetics lab or ClinGen expert panel deciding which VUS to re-review first (periodic reanalysis is recommended practice; no source names a model); a reading, fit approximate. Collection `Samples: Over Time` (monthly releases), `Time: Dated` (release month, `DateCreated`/`DateLastEvaluated` per SCV), `Target: Fixed Delay` (the classification N months after the reference release), `Entities: Recur` (a variant in every release, genes, submitters), `Features: Revised Later` (submissions are updated in place, older SCV versions drop out of the current file); type `Database Snapshot` with monthly archives.
- Split: leaf [L-ORDER.windows] because [DB.meets] a whole population scored at a date (all VUS in release t, for what happens by t+N), time key the archived release dates; open: whether to hold out genes (a gene's VUS resolve together after a new expert panel or a functional assay), and N (12 or 24 months).
- Siblings and duplicates: `clinvar_coding_variant_pathogenicity` (`No`, `Wrong Domain / Source Modality`: DNA windows, pathogenic vs common gnomAD), another task and input; `atm_missense_function_scores`, `brca1_variant_effect_evo2`, `dyna_cardiomyopathy_variants` are variant-effect tasks. Not a duplicate.
- Better data: quick look only: none found (LOVD and ClinGen are smaller or feed ClinVar).
- Papers and pages: the NAR paper and README; VUS reclassification rates are studied (e.g. Mersch et al., JAMA 2018; not read); no prediction benchmark found.
- Metric: none found (README, NAR paper), so the fallback `roc_auc` (MET-1); multiclass (to P/LP, to B/LB, still VUS) is a curator's option.
- Risks for /add-dataset: resolution happens by a new submission, so every child row must be cut at the reference release (only SCVs dated before it, read from that release's archive, not today's); expert-panel reviews (review status) jump whole genes; in-silico scores and population frequencies are not in ClinVar (the task uses submission and citation features only; adding gnomAD is a curator's call, SEL-12 not triggered by these tables); somatic and germline mixed (germline only). Public domain NCBI data, open FTP; a script can fetch the archived releases.
- Priority: gap 0, use case 0 (a reading), source + (NCBI README, NAR), shape + (hundreds of thousands of VUS, submission children), risk - (child rows cut by release).
