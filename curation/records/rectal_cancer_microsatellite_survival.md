---
unique_name: rectal_cancer_microsatellite_survival
name: micro.censure
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
collection_period: Unknown
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=plsRcox
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/plsRcox/man/micro.censure.html
- https://doi.org/10.1186/1471-2407-10-561
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 117 colorectal tumours with 33 microsatellite allelic-imbalance markers, TNM stage, age, sex and site, with survival in years; the row count does not match the source paper's 57 rectal tumours, so what the rows are is open.
- Source: Romain et al., "Allelotyping identification of genomic alterations in rectal chromosomally unstable tumors without preoperative treatment", BMC Cancer 10:561 (2010, Strasbourg), abstract: "Genomic alterations of 57 rectal tumors assessed by allelotyping targeting 33 chromosomal loci, were clusterised and compared to those of 151 left colon tumors"; released as `micro.censure` in the R package plsRcox (Bertrand and Maumy-Bertrand): "A data frame with 117 observations on the following 43 variables" (numpat, 33 markers such as D18S61 and TP53, sexe, Agediag, Siege, T, N, M, STADE, survyear, DC). 117 is neither 57 nor 57 + 151, and the package page does not explain it.
- Use case: after surgery, prognosis of a tumour from its marker status and stage, for adjuvant treatment or surveillance; the paper proposes "potential prognostic genomic molecular markers"; fit approximate. Target: death within a fixed horizon from `survyear` and `DC`. Collection `Samples: Over Time` (patients operated over years), `Time: Lost`, `Target: Varying Delay`; one row per patient (`numpat`); type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per row) → ORDER.order no (no date, no id issued in sequence) → Forced step: FORCED.test nothing measurable, FORCED.reason and FORCED.risk answered no by the agent (a person's questions) → FORCED.groups: one row per patient, no periods → leaf [L-FORCED.random] `ForcedIIDFromTemporal`; open: none beyond the forced step's questions for a person.
- Siblings and duplicates: `gse39582_colon_cancer_mmr_cin` (colon cancer expression, another cohort and task); none other (grep on micro.censure, plsRcox, microsatellite). External collections: SurvSet; plsRcox.
- Better data: none found in a quick look (TCGA rectal and colon cohorts hold copy number with clinical follow-up at a larger scale; not checked).
- Papers and pages: https://rdrr.io/cran/plsRcox/man/micro.censure.html; Romain et al. 2010 (PubMed abstract; the full text redirected to a login); SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Metric: none from the source (survival analysis of single markers in the paper); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL side by side, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: which tumours the 117 rows are (PROV-1, PROV-2); the marker coding is undocumented ("a numeric vector"); 117 patients and about 26 events (78% censored per Dening), fewer within a horizon (TP-5 to count); `M` and `STADE` are known at surgery, fine for a post-surgery use case.
- Priority: gap 0, use case 0, source + (BMC Cancer and the package), shape - (117 tumours), risk - (rows of unclear origin).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- micro.censure: survival (right-censored time-to-event); paper N=117, P=80 after one-hot/filters, 78% censored; domain Omics; original: plsRcox::micro.censure, Romain et al. 2010 allelotyping (microsatellite) of rectal tumours; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny n, 80 genetic markers.
