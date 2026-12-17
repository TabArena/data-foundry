---
unique_name: assistments_2017_stem_career
name: ASSISTments Data Mining Competition 2017 (STEM career)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
original_source: Website
year: '2017'
collection_period: 2004-2006
domain: education
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://sites.google.com/view/assistmentsdatamining/data-mining-competition-2017
- https://jedm.educationaldatamining.org/index.php/JEDM/article/view/486
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the ASSISTments Longitudinal Data Mining Competition 2017: middle-school maths tutor logs of 2004-2006 (1,709 students, 942,816 actions) and whether the student later took a STEM job; a real long-horizon label with a deliberate competition metric, but only 591 labelled students, a student table plus one wide action log (fewer than 3 tables), and a researcher's question rather than a decision.
- Source: ASSISTments (Worcester Polytechnic Institute), competition page (read): "predict whether students, who have since finished college, pursue a STEM career (1) or not (0)", run June to 3 December 2017, results at EDM 2018; Patikorn, Heffernan and Baker, preface of the JEDM special issue on the competition (link above). As reported (search snippets, not the files): 1,709 students, 942,816 actions, isSTEM known for 591. Tables: a student label file (isSTEM, with school and test-score fields) 1:N the action log (one wide table per action: problem, skill, correctness, time, and the tutor's affect and knowledge estimates); 2 tables. Entity: student, 591 labelled. Merge non-trivial (a student's actions to aggregate), but one child table.
- Use case: none with a decision; researchers ask whether middle-school learning behaviour predicts a STEM career (an early-guidance reading); fit approximate. Collection: actions dated in 2004-2006; the label came years later (varying delay). Type Dated Event Log.
- Split: [LOG.meets] → [ORDER.order] students of two or three school years: too few windows → Forced step; open: whether schools give a key ([L-PLACE.groups]); the competition used its own train, validation and test students.
- Siblings and duplicates: `assistments` (`TBD -> 2nd Tier`, TableShift's next-answer task on another ASSISTments release), `riiid_answer_correctness`, `duolingo_spaced_repetition_recall` (other tasks); no record of this release. External collections: none known.
- Better data: none found (the competition's career label is unique to it; quick look).
- Papers and pages: competition page; JEDM special issue (preface and competitor papers); arXiv 1806.03256 (a competitor's paper).
- Metric: "(1 - RMSE) + AUC" on the test set (competition page), the competition's deliberate metric (MET-4; a research-run competition of lesser standing); inputs none.
- Risks for /add-dataset: small (591 labelled); the action log carries model-made estimates (knowledge, carelessness, affect) from the tutor's detectors, fitted on these data (LEAK-27 check); access by a sign-up form and "Terms of Use", so `blocked on data` until the form is filled in.
- Priority: gap + (education is thin), use case 0 (a research question), source + (competition and journal issue), shape 0 (591 labelled students, 2 tables), risk - (small, long-delay label).
