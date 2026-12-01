---
unique_name: seqc_neuroblastoma_gse49710
name: SEQC neuroblastoma cohort (GSE49710 / GSE62564)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- Clinical Study
- 'Samples: Unknown'
- 'Target: Varying Delay'
original_source: Other
year: '2013'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE49710
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE62564
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 498 primary neuroblastomas with INSS stage, MYCN, risk group, progression and death on both an array and RNA-seq, three times the TARGET-NBL cases with expression; a clean small cohort, but the stage target is a staging fact known with the tumour.
- Source: the SEQC/MAQC-III consortium neuroblastoma cohort, Zhang et al., "Comparison of RNA-seq and microarray-based models for clinical endpoint prediction", Genome Biology 16:133, 2015 (PMIDs listed on the series: 25150839, 25150838, 25254650, 25633159); GEO GSE49710 (array, Agilent GPL16876, submitted 2013-08-09, last update 2015-10-15), GSE49711 and GSE62564 (RNA-seq reanalysis, log2 RPM file, GPL11154). As published (GEO text read): "gene expression profiles from 498 primary neuroblastomas using RNA-Seq and microarrays", per-sample `dataset` (training 1 or validation 2, a random split), `Sex`, `age at diagnosis` (days), `mycn status`, `high risk`, `INSS stage` (1, 2, 3, 4, 4S), `class label` (unfavourable: died despite chemotherapy; favourable: survived at least 1000 days without it), `progression`, `death from disease`; GSE62564 adds EFS and OS days and bins.
- Use case: at diagnosis the paediatric oncologist assigns a risk group (and so the intensity of treatment) from the tumour profile; fit approximate (INSS stage and MYCN are clinical inputs, expression is a research add-on). Collection: tumours of one cohort (centre not stated on the pages read); no date per sample; `Samples: Unknown`; progression and death follow after a varying delay (`Target: Varying Delay`). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no, [FORCED.groups] one row per patient; open: the source's own random 249/249 split is the paper's, not a use-case split; whether the cohort comes from several hospitals.
- Siblings and duplicates: `target_nbl_inss_stage` (TARGET-NBL, found for it; its own screening already names this cohort as better data); the array and the RNA-seq series are one cohort, so one record. No other neuroblastoma record.
- Better data: found as better data for `target_nbl_inss_stage`.
- Papers and pages: Zhang et al. 2015; Wang et al. 2014 (SEQC main papers, PMIDs on the series); the full texts not read.
- Metric: none found on the GEO page ("360 predictive models on six clinical endpoints", the endpoints' measure not read), so the fallback `roc_auc` for risk group or `log_loss` for stage (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the target choice (INSS stage defines the risk group, and `high risk`, `class label`, `death from disease` columns carry other targets, LEAK-10); `age at diagnosis` and `mycn status` are known before; 498 rows for 5 stage classes, stage 4S small (TP-8); two platforms of the same samples.
- Priority: gap + (multiclass), use case 0 (approximate), source + (SEQC consortium), shape 0 (498), risk - (target circularity, size).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `target_nbl_inss_stage`: 498 primary neuroblastomas with INSS stage, MYCN, high risk, progression and death (Zhang et al. 2015).
