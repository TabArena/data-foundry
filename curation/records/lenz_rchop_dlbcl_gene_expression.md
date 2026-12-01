---
unique_name: lenz_rchop_dlbcl_gene_expression
name: chop
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Many features
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2008'
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cran.r-project.org/package=bujar
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE10846
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/bujar/man/chop.html
- https://doi.org/10.1056/NEJMoa0802885
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the LLMPP diffuse large B-cell lymphoma series of Lenz et al. 2008 (GEO GSE10846), 414 patients treated with CHOP or R-CHOP, HG-U133 Plus 2 expression with the IPI components and overall survival in GEO; the largest open DLBCL expression cohort with survival we found, but p >> n, and the CHOP-only arm is a treatment of the past.
- Source: Lenz, Wright, Dave et al. (Lymphoma/Leukemia Molecular Profiling Project), "Stromal gene signatures in large-B-cell lymphomas", NEJM 359(22):2313-2323 (2008); GEO GSE10846 "Prediction of survival in diffuse large B cell lymphoma treated with chemotherapy plus Rituximab" (public 2008-11-28, 420 samples, GPL570, PMIDs 19038878, 21546504). GEO's characteristics (series matrix header, previewed): gender, age, tissue, individual, submitting diagnosis, final microarray diagnosis (GCB/ABC call), follow-up status (alive/dead) and years, chemotherapy (CHOP-like or R-CHOP-like), ECOG status, stage, LDH ratio, number of extranodal sites. The R package bujar ships `chop` ("Microarray data of DLBCL of 181 patients treated with ... CHOP", 3,833 genes left after a variance filter of 54,675 probe sets, survival time and status in the first two columns) and `rchop`; SurvSet's `chop` has n = 414 and 3,833 numeric columns, so it appears to stack both arms without an arm column (to check).
- Use case: at diagnosis the haematologist estimates the patient's survival under R-CHOP, to select high-risk patients for trials or intensified therapy (the paper's "prediction of survival"); fit approximate (the source builds a prognostic signature, no decision named). Collection `Samples: Over Time` (biopsies of several LLMPP centres over years), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" (or "another hospital" for an LLMPP centre: no centre column in GEO) → CLI.dated no → ORDER.order no → Forced step → FORCED.reason open → L-FORCED.random; open: FORCED.reason, the treatment arm as a stratum (the CHOP arm may be older patients of the pre-rituximab era: an order the arm reveals, SPLIT-22).
- Siblings and duplicates: `rosenwald_dlbcl_chemotherapy_gene_expression` (this run, the earlier LLMPP DLBCL series of Rosenwald et al. 2002 on Lymphochip, 240 patients; other arrays, not the same patients as far as read); `mantle_cell_lymphoma_gene_expression` (this run, LLMPP, another lymphoma); `rsctc2010_burkitt_lymphoma` (another task). No other GSE10846 record. External collections: SurvSet, bujar.
- Better data: none found (a quick look: GSE117556, REMoDL-B, 928 DLBCL, and GSE31312, 498 R-CHOP DLBCL, ship no survival columns in their series matrices (previewed); Reddy et al. 2017, about 1,000 DLBCL, is on controlled EGA access).
- Papers and pages: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE10846; https://rdrr.io/cran/bujar/man/chop.html; Lenz et al. 2008; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found as a deliberate choice (Lenz et al. fit Cox models and report survival by signature quartiles, abstract and GEO summary); Dening et al. score several measures (MET-5); so the fallback `roc_auc` on death within a fixed horizon (e.g. 3-year overall survival, the GEO summary's horizon) (MET-1, MET-8); inputs none.
- Risks for /add-dataset: build from GEO, not from the filtered package copy (the arm and the IPI columns); the final microarray diagnosis (GCB/ABC) is an expression-derived call (SEL-4 as a target; as an input a summary of the profile); follow-up status and years are the outcome (LEAK-10); chemotherapy is the treatment given (USE-4: an input for a prognosis under treatment); 54,675 probes on 414 rows (`Many features`); the CHOP arm is `Outdated` for today's patients (SEL-18).
- Priority: gap 0, use case 0 (approximate; no decision named), source + (NEJM paper and GEO), shape 0 (414 patients, IPI and expression), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- chop: survival (right-censored time-to-event); paper N=412, P=3833 after one-hot/filters, 60% censored; domain Omics; original: bujar::chop, Lenz et al. 2008 NEJM large-B-cell lymphoma (CHOP/R-CHOP) gene expression (GEO GSE10846 is the study's accession, not checked against the package); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n gene expression.
