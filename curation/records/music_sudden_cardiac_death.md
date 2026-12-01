---
unique_name: music_sudden_cardiac_death
name: MUSIC
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2024'
collection_period: Apr 2003 - Nov 2008
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://physionet.org/content/music-sudden-cardiac-death/1.0.1/
- https://doi.org/10.22489/CinC.2024.355
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: mode of death (alive, sudden cardiac death, pump failure, non-cardiac) of 961 outpatients with chronic heart failure from baseline clinical, echo, laboratory and medication data, a prospective cohort with a real risk-stratification question; censoring and the cause codes need care.
- Source: Martin-Yebra, Martinez, Laguna, "MUSIC (Sudden Cardiac Death in Chronic Heart Failure)", PhysioNet v1.0.0 2024-09-11, v1.0.1 2025-01-24, ODbL 1.0, open; companion paper Martin-Yebra et al., "The MUSIC Database: Sudden Cardiac Death in Heart Failure Patients", Computing in Cardiology 51 (2024, doi 10.22489/CinC.2024.355). As published: 992 patients enrolled consecutively in specialised heart failure clinics of eight Spanish university hospitals, April 2003 to December 2004, median follow-up 44 months to November 2008; `subject-info.csv` (clinical, demographic, radiographic, echocardiographic, laboratory and medication data, enrolment and exit dates, mortality codes, with `subject-info_codes.csv`), 936 Holter ECGs and 687 high-resolution ECGs (about 90 GB with the signals); outcomes: 94 sudden cardiac deaths, 111 pump failure deaths, 20 transplantations, 61 non-cardiac deaths, 695 survivors, 11 lost to follow-up. TabBioMed: 961 x 65, only the tabular file, lost patients and transplants excluded.
- Use case: the heart failure cardiologist at the enrolment visit weighs the risk of sudden death against pump failure (the study's stated aim: "risk predictors for cardiac mortality and sudden cardiac death"), which steers an implantable defibrillator against closer follow-up; fit approximate (a four-way outcome recast from a survival follow-up). Collection: patients enrolled over 20 months with dated enrolment, features at enrolment, the outcome years later (`Samples: Over Time`, `Time: Dated`, `Target: Varying Delay`); one row per patient; type Dated Event Log (enrolment and exit dates are in the raw file, so [CLI.dated] answers yes).
- Split: leaf L-ORDER.windows (Temporal on the enrolment date) if the windows check passes, because [LOG.meets] reads later patients and [ORDER.order] has the enrolment date; open: 20 months of enrolment with outcomes up to five years later leave no usable gap, so the likely leaf is L-FORCED.* (reasons and the stationary-relation test to be read), and the use case may be another hospital (eight sites, the site column to check).
- Siblings and duplicates: `heart_failure_followup_survival`, `heart_failure`, `zigong_heart_failure_mortality`, `sidama_ethiopia_heart_failure` (other cohorts, other outcomes); no MUSIC record before this one (grep on MUSIC, music-sudden). External collections: TabBioMed task #82.
- Better data: none found (the MUSIC release is the first and only public one with cause-specific heart failure deaths I know of; looked at the PhysioNet page and the sibling records).
- Papers and pages: PhysioNet page (read); CinC 2024 paper (not read); TabBioMed.
- Metric: none found (the PhysioNet page and abstract read; the paper not); TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression); inputs none.
- Risks for /add-dataset: the exit date, follow-up length and exit code columns carry the label (LEAK-10); class 0 is "alive at the end of follow-up" with enrolment-dependent follow-up (censoring, USE-5); transplants and lost patients dropped (selection); the four cause codes map by TabBioMed (1, 3, 6 and 7), to check against `subject-info_codes.csv`; the ECG signals are out of scope (SEL-12) and only the table is used.
- Priority: gap + (multiclass is thin), use case 0 (approximate), source + (PhysioNet, CinC), shape + (961 patients, 65 mixed features), risk - (censoring, outcome-bearing date columns).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- MUSIC: multiclass (4 classes); 961 x 65; domain clinical & healthcare. MUSIC cause-of-death classification. Eleven patients lost to follow-up (exit code 1) and twenty heart-transplant patients (exit code 2) are excluded because no cause of death was observed. Class 0 is alive at the end of follow-up. Cause codes 1, 3, and 6/7 map to classes 1, 2, and 3; access: open (ODbL-1.0); the paper's use: TabBioMed task #82: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: MUSIC heart-failure cohort (Spain), 961 patients; cause-of-death classes from a survival follow-up, censoring handled by exclusion (survival task recast as classification).
