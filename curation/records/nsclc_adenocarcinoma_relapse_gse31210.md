---
unique_name: nsclc_adenocarcinoma_relapse_gse31210
name: Stage I-II lung adenocarcinoma relapse (GSE31210)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- Tiny Data
- Clinical Study
- 'Samples: Unknown'
- 'Target: Varying Delay'
original_source: Other
year: '2011'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE31210
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 226 stage I-II lung adenocarcinomas on one array with relapse and days to relapse or censoring, about three times the patients of the Taiwanese cohort it was found for, but still small.
- Source: Okayama, ..., Yokota, "Identification of genes upregulated in ALK-positive and EGFR/KRAS/ALK-negative lung adenocarcinomas", Cancer Research 72:100-111, 2012 (PMIDs 22080568, 23028479 on the series); GEO GSE31210 (submitted 2011-08-04, last update 2019-03-25; Affymetrix HG-U133 Plus 2.0, GPL570). As published (GEO text and a sample read): 246 samples, of which 226 primary tumours "(127 with EGFR mutation, 20 with KRAS mutation, 11 with EML4-ALK fusion and 68 triple negative cases)" (the rest are normal lung); per-sample `age`, `gender`, `smoking status`, `pathological stage` (I or II), `gene alteration status`, `relapse`, `days before relapse/censor`, `death`, `days before death/censor`, and "exclude for prognosis analysis due to incomplete resection or adjuvant therapy".
- Use case: after resection of an early adenocarcinoma the oncologist decides on adjuvant treatment from the relapse risk; fit approximate (censoring, the prognosis-exclusion flag). Collection: frozen primary tumours of one Japanese cohort resected over several years; no date per sample (`Samples: Unknown`); relapse after a varying delay (`Target: Varying Delay`). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no, [FORCED.groups] one row per patient; open: the small size ([ORDER.small] is moot, no order).
- Siblings and duplicates: `gse120622_nsclc_relapse` (Taiwanese cohort, found for it; PROV-4, different source); no GSE31210 record before this one.
- Better data: found as better data for `gse120622_nsclc_relapse`.
- Papers and pages: Okayama et al. 2012 (Cancer Res); the full text not read.
- Metric: none found on the GEO page, so the fallback `roc_auc` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: censoring (fix a horizon, USE-5); `days before relapse/censor` and `death` columns carry the label (LEAK-10); the exclusion flag (incomplete resection or adjuvant therapy) is a row filter; 226 patients, the relapse count in the prognosis set is not read.
- Priority: gap 0, use case + , source + (Cancer Research), shape 0 (226), risk - (censoring, small).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse120622_nsclc_relapse`: 226 stage I-II lung adenocarcinomas with relapse and days to relapse or censoring (Okayama et al. 2012).
