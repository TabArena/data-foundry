---
unique_name: risk_pediatric_crohns_progression
name: 'GSE93624: 3-year complicated progression in paediatric Crohn''s (RISK, ileal biopsy)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2017'
collection_period: 2008-2012
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE93624
- https://doi.org/10.1038/ng.3936
- https://www.ncbi.nlm.nih.gov/sra?term=SRP096757
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: ileal RNA-seq at diagnosis of 210 treatment-naive children with Crohn's disease from the RISK inception cohort, 27 of whom progressed to stricturing or penetrating disease (B2/B3) within three years; a real decision at diagnosis, but about five positives per test fold, and GeneICL's n = 245 counts the 35 non-IBD controls as negatives.
- Source: GEO GSE93624, "Profiling of Ileal Transcriptome in Pediatric Crohn Disease" (Marigorta, Gibson, Kugathasan, Denson; submitted 2017-01-13, public 2017-06-20; Illumina HiSeq 2000, GPL11154; raw reads in SRA SRP096757). Paper: Marigorta et al., "Transcriptional risk scores link GWAS to eQTLs and predict complications in Crohn's disease", Nat Genet 49:1517-1521, 2017 (doi 10.1038/ng.3936, PMC5745037, read through Europe PMC). As published (GEO sample records read 2026-12-01): 245 samples, one per child, 210 "Crohn's disease" and 35 "Non-IBD control"; characteristics `gender`, `age at diagnosis`, `paris age` (A1a/A1b), `ancestry`, `progression to complication` ("yes" 27, "-" 218, which includes the 35 controls), `tissue`; one per-sample file of "normalized read counts at the gene level", 13,769 genes kept "with RPKM>1 and >6 read counts in at least 10 individuals", then "TMM normalization with edgeR" over the samples.
- Use case: the paediatric gastroenterologist at diagnosis decides on early intensive therapy (for example early anti-TNF) for a child likely to progress; the RISK study "aims to develop risk models for predicting complicated course in children with Crohn's disease" (Online Methods), and the paper ends "with implications for therapeutic treatment"; fit approximate (a research RNA-seq profile of a biopsy stands in for a clinical test). Collection: `Samples: Over Time` ("From 2008 to 2012, the RISK study recruited more than 1,800 treatment-naive patients ... at 28 pediatric gastroenterology centers"), `Time: Lost` (no date, centre or order ships), `Target: Fixed Delay` (B2/B3 by three years of follow-up; the patients "remained in complication-free B1 status at least through 90 days from initial diagnosis"); one sample per patient; type `Clinical Study`.
- Split: leaf `L-FORCED.random` (Random, `ForcedIIDFromTemporal`) because `CLI.meets` is later patients at the same centres (no centre column for the place step), `CLI.dated` no, `ORDER.order` no (the GSM order is unverified as an enrolment order), nothing measurable at `FORCED.test`, no reason given at `FORCED.reason`, and no units or periods to group at `FORCED.groups`; open: whether the sample order (Sample1 to Sample245) tracks enrolment and can be checked, and whether a person gives an `AssumedStationaryRelation` reason.
- Siblings and duplicates: no other record holds GSE93624 (grep for the accession, RISK, Crohn); `prism_stool_metabolomics_cd_vs_uc` (IBD diagnosis from stool metabolomics, another task) and `protect_pediatric_uc_remission` (PROTECT, paediatric UC, same lab group and GeneICL suite, another disease and target, PROV-7). Larger RISK ileal RNA-seq series without an outcome label: GSE57945 (359 samples, Haberman et al. 2014) and GSE101794 (304 samples, age-of-onset study; characteristics: diagnosis, sex, location, Paris age, age, no progression). External collections: GeneICL (arXiv 2610.08694; task `GSE93624::complicated_progression`, n = 245 in its `eval/data/benchmark/index.json`).
- Better data: none found (GEO searches for RISK ileal series: GSE57945 and GSE101794 carry no progression label; the full RISK cohort of Kugathasan et al., Lancet 2017, 913 patients with clinical, serological and ileal expression data, has no public table found).
- Papers and pages: Marigorta et al. 2017 (above); Kugathasan et al., Lancet 389:1710-1718, 2017 (doi 10.1016/S0140-6736(17)30317-3, the RISK risk model, not read); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694).
- Metric: none deliberate found. Marigorta et al. report group differences of a transcriptional risk score in SD units with two-sided t-tests ("ΔSD=0.63; P=5×10^-5" for B1 against B2/B3), not a prediction metric; GeneICL reports AUROC, AUPRC and balanced accuracy together; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: drop the 35 non-IBD controls, which GeneICL's 245 keep as negatives (USE-5: the task is progression among Crohn's patients); 27 positives over 210 patients, about 5 per test fold of five (`Too Small` risk, TP-5); the shipped counts are TMM-normalised over all 245 samples after a filter fit on all samples (LEAK-30, weak; repair from the SRA reads or the per-sample counts before TMM if the curator wants it, PROV-13); 13,769 gene columns on 210 rows (width is no reason to drop, CLEAN-22); `paris age` is a coding of age at diagnosis (redundant).
- Priority: gap 0 (medical & healthcare and binary are not thin), use case + (the study's stated aim, a decision at diagnosis), source + (Nature Genetics paper, GEO, raw reads), shape 0 (210 patients), risk - (about five positives per test fold, controls in the published label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE93624: 3-year complicated progression in paediatric Crohn's (RISK, ileal biopsy): 3-year complicated progression in paediatric Crohn's (RISK, ileal biopsy); binary; n=245 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
