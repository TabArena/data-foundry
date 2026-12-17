---
unique_name: ctn0094_oud_treatment_outcome
name: NIDA CTN-0094 harmonized opioid use disorder trials
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Time: Within Entity'
- 'Target: Fixed Delay'
original_source: Other
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cran.r-project.org/web/packages/public.ctn0094data/vignettes/harmonization.html
- https://cran.r-project.org/package=public.ctn0094data
- https://doi.org/10.32614/CRAN.package.public.ctn0094data
- https://nida.nih.gov/about-nida/organization/cctn/ctn/research-studies/individual-level-predictive-modeling-opioid-use-disorder-treatment-outcome-nih-heal-initiative
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: three NIDA CTN trials of medication for opioid use disorder (CTN-0027 START, CTN-0030 POATS, CTN-0051 X:BOT) harmonised by CTN-0094 into an openly licensed R package of 20 participant-keyed tables, behind a NIDA project whose stated aim is predicting each patient's risk of return to use or dropout on methadone, buprenorphine or XR-naltrexone; the target is built by the project's rule from weekly urine screens.
- Source: Balise, Odom, Calderon, Grealis, Ackerman, `public.ctn0094data` on CRAN (v1.1.0 of 2026-02-01, MIT licence, doi 10.32614/CRAN.package.public.ctn0094data), "harmonized datasets produced as part of the Clinical Trials Network (CTN) protocol number 0094"; harmonisation paper Balise, Hu, Odom et al., PLOS One (cited by the README as in submission, not checked). As published: tables all_drugs, asi, demographics, detox, everybody, fagerstrom, first_survey, pain, psychiatric, randomization, rbs, rbs_iv, screening_date, sex, tlfb, treatment, uds, visit, withdrawal, withdrawal_pre_post, keyed by participant `who` (key named in the scout's lead; the vignette does not list keys); asi has 3,560 rows; the outcome rules are in the companion package CTNote (Odom et al.). Task tables: demographics, randomization, asi, psychiatric (1:1 on `who`), tlfb (1:N daily self-reported use before consent) and uds (1:N weekly urine screens, for the label): 5-6; entity the randomised participant (2,478 in the JSAT 2026 ML paper; 3,560 in asi); the merge is non-trivial (drug-use histories to aggregate).
- Use case: NIDA's HEAL project, "Individual Level Predictive Modeling of Opioid Use Disorder Treatment Outcome": models "to predict individual patient's risk for relapse (or dropout from treatment)" for each of the three medications, so a clinician at treatment start chooses the medication; fit direct. Collection: three trials of different years (calendar dates removed, days relative to consent), so each participant's own sequence; the label (return to use: four consecutive weeks of urine screens positive or missing by week 12, the risk-score paper's definition) arrives at a fixed 12-week delay; type Clinical Study.
- Split: leaf [L-PLACE.groups] because the use case meets patients of other clinics ([CLI.meets] another site) and the data holds three trials (and their sites, not checked) ([PLACE.several] yes). Open: trial as group gives only three groups and confounds the medication (XR-naltrexone only in CTN-0051); site within trial may be the better key.
- Siblings and duplicates: none in `curation/records/` (searched ctn, opioid, buprenorphine, methadone). External collections: none found.
- Better data: none needed; the raw trials on NIDA Data Share hold the same participants (registration); the CRAN package is the open harmonised form.
- Papers and pages: the CRAN vignette ; NIDA project page ; return-to-use risk score (PMC10551817: AUROC 0.67 baseline-only, 0.82 with early urine screens; read from a search snippet); a JSAT 2026 ML paper on 2,478 participants (BART) and its technical reference at ctn-0094.github.io/ml_paper_2025 (not read).
- Metric: AUROC in the risk-score paper (one of several, not read in full); none fixed for a leaderboard, so check the JSAT paper (MET-1, MET-5).
- Risks for /add-dataset: the outcome is our rule over `uds` (CTNote lists dozens of definitions; pick the project's and cite it); post-randomisation tables (treatment, visit, uds, withdrawal) must not feed baseline features; the medication arm is an input. **How the data is fetched:** a script can install the CRAN package (MIT) and export its tables; no sign-in.
- Priority: gap 0 (medical, binary not thin), use case + (NIDA names the actor and the medication decision), source + (NIDA project, CRAN package, papers), shape + (about 2,500 participants, 5-6 joined tables, histories), risk - (a target built by rule; the trial confounds the arm): 3.
