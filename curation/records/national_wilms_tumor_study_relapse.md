---
unique_name: national_wilms_tumor_study_relapse
name: nwtco
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Target: Varying Delay'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '1999'
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=survival
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survival/man/nwtco.html
- https://rdrr.io/cran/addhazard/man/nwtsco.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 4,028 children of the third and fourth National Wilms Tumor Studies with stage, age, local and central histology and relapse, published for a two-phase sampling paper; a large, real trial cohort, but four clinical inputs, and a fuller copy of the same source (`nwtsco`, 3,915 children with year of diagnosis, tumour diameter and specimen weight) exists.
- Source: Breslow and Chatterjee, "Design and analysis of two-phase studies with binary outcome applied to Wilms tumour prognosis", Applied Statistics 48:457-468 (1999); shipped as `nwtco` in the R package survival: "Measurement error example. Tumor histology predicts survival, but prediction is stronger with central lab histology than with the local institution determination"; 4,028 rows x 9 columns (seqno, instit, histol, stage, study, rel, edrel, age in months, in.subcohort). One table. Dening et al. count 86% censored (about 570 relapses).
- Use case: at diagnosis the paediatric oncologist assigns the treatment intensity by stage and histology, and a relapse-risk estimate informs it; the source's own point is that central-lab histology predicts relapse better than the local reading; fit approximate (the source is a sampling-design methods paper). Collection `Samples: Over Time` (enrolments of two successive trials), `Target: Varying Delay` (relapse or last follow-up); time lives only in `study` (3 or 4, two eras) in this copy, the calendar year in the `nwtsco` copy; one row per child; type `Clinical Study`.
- Split: CLI.meets "later patients" → CLI.dated: no in `nwtco` (two study eras only) → ORDER.order on `study` → ORDER.windows no (two periods) → ORDER.exception no → Forced step: FORCED.test reads the two studies → open; with `nwtsco`'s year of diagnosis the record becomes a `Dated Event Log` and L-ORDER.windows is likely (about 16 years of enrolment); open: which copy, and the horizon against the follow-up of the last years (SPLIT-9).
- Siblings and duplicates: no other Wilms record (grep on wilms, nwtco, nwtsco, NWTS); other paediatric oncology: `treehouse_pediatric_tumor_type` (another task). External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), the survival package.
- Better data: https://rdrr.io/cran/addhazard/man/nwtsco.html (R package addhazard, `nwtsco`, from Kulich and Lin, JASA 99:832-844, 2004): "A data frame with 3915 rows and 12 variables": relapse and death times and indicators, study, stage, central and institutional histology, age, "Year of diagnosis, calendar year", "Weight of tumor bearing specimen, in grams", "Diameter of tumor, in centimeters"; the same NWTS-3/4 source with fewer children but a date and two more tumour measures, a version of the same source (PROV-6), the curator's choice.
- Papers and pages: https://rdrr.io/cran/survival/man/nwtco.html; Breslow and Chatterjee 1999; Kulich and Lin 2004; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none (the paper compares estimators of two-phase designs; the help page names none); Dening et al. several (MET-5); so the fallback `roc_auc` on relapse within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `in.subcohort` is a design flag of the paper's example, not a feature (drop); `instit` and `histol` are two readings of one property, central histology known after review (Features: Read Later to check, USE-3); four inputs with stage and histology dominant (`Trivial`, TP-4); rel and edrel are the outcome (LEAK-10); a 1979-1994 trial era (`Outdated`, SEL-18, a note).
- Priority: gap 0, use case 0 (approximate), source + (paper and the survival package), shape + (4,028 children, mixed ordinal, binary and numeric), risk - (better data in a fuller copy; few inputs).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- nwtco: survival (right-censored time-to-event); paper N=4028, P=9 after one-hot/filters, 86% censored; domain Clinical; original: survival::nwtco, National Wilms Tumor Study (Breslow & Chatterjee 1999), relapse; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN).
