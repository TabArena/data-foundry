---
unique_name: ctu_hepatitis_biopsy_type
name: 'PKDD discovery challenge: Hepatitis (Chiba University hospital)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
original_source: Website
year: '2002'
collection_period: 1982-2001
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://relational.fel.cvut.cz/dataset/Hepatitis
- https://www.cs.sfu.ca/~oschulte/jbn/dataset.html
- https://cs.helsinki.fi/events/ecmlpkdd/challenge.html
- https://huggingface.co/datasets/stanford-star/redelex
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: the ECML/PKDD 2002 Discovery Challenge hepatitis data of Chiba University Hospital in Schulte's discretised 7-table copy (500 patients), target hepatitis B against C; the virus type is settled by serology, so the target has no decision, and the challenge posed discovery questions; the real use case of the same data, fibrosis stage from blood tests instead of a biopsy, needs the original dated release, which is unreachable.
- Source: ECML/PKDD 2002 Discovery Challenge (Helsinki; organisers Berka, Rauch, Tsumoto), "data about chronic hepatitis" from Chiba University Hospital, patients of 1982-2001 (challenge page lisp.vse.cz/challenge/ecmlpkdd2002, only archived frames); Crémilleux and Durand's challenge paper: six tables, `patient` 771 rows, `biopsy` 960 rows with 833 missing fibrosis values, in- and out-hospital examinations; the challenge ran again in 2003-2005. CTU `Hepatitis_std` (by Oliver Schulte; "It is unknown why only 500 samples are present (instead of 690). Numerical atributes were discretized"), mirrored as ReDeLEx `ctu-hepatitis` (files read): dispat (patient: sex, age class, Type; 500 rows, 206 B / 294 C) 1:N rel11 N:1 Bio (32 fibrosis-activity combinations), 1:N rel12 N:1 indis (5,691 exams of 10 binned liver tests, no dates), 1:N rel13 N:1 inf (interferon duration, 196); 7 tables, of which 3 are link tables. Entity: patient, 500 rows. Merge non-trivial in form (exam histories), but every value is a bin and dates are gone.
- Use case: B against C is no decision (an HBsAg or anti-HCV test gives it); the challenge asked to discover "differences in temporal patterns between hepatitis B and C" (SEL-3 doubt, not a reject: the brief's rule for a target with no use case). The challenge papers' own aim, "to substitute laboratory examinations for biopsy because biopsy is invasive" (Crémilleux and Durand, Section 1), is a real use case with fibrosis stage as the target; fit for the shipped target none. Collection: patients arrived over 1982-2001; the original rows carried exam and biopsy dates, the CTU copy none. Type Clinical Study.
- Split: [CLI.meets] later patients at the same clinic, [CLI.dated] no in the CTU copy → Order and windows step with no order → Forced step; open: whether the original dated release can be found (then a dated event log, [L-ORDER.windows]).
- Siblings and duplicates: `hepatitis_c_prediction`, `hepatitis_c_egypt`, `hepatitis_survival_prediction` are other data; no record of the Chiba data. External collections: CTU repository, ReDeLEx (hepatitis-original, binary), Schulte's Bayes-net benchmarks.
- Better data: the original challenge release (771 patients, dated exams and biopsies) if a copy survives; not found online (lisp.vse.cz and sorry.vse.cz unreachable, archive.org holds only frames).
- Papers and pages: CTU page; Schulte et al. (multi-relational Bayes-net classifiers, accuracy 0.78, AUC 0.83 on Type); ReDeLEx (AUC ROC); Crémilleux and Durand, PKDD 2002 Discovery Challenge.
- Metric: none from the source (a discovery challenge); later papers report accuracy and AUC; fallback `log_loss`.
- Risks for /add-dataset: the target (see above); discretised copy with an unexplained subset (500 of 690); tiny if re-targeted to fibrosis (127 biopsies with a stage in the original). Licence: none stated; ReDeLEx lists "Research use (CTU Prague Relational Learning Repository)"; open from the ReDeLEx Hugging Face copy; the original only through the challenge organisers.
- Priority: gap 0 (medical not thin), use case 0 (none for the target), source + (hospital data of a named challenge), shape 0 (500 patients, binned), risk - (target without a decision, unexplained subset).
