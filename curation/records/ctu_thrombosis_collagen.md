---
unique_name: ctu_thrombosis_collagen
name: 'PKDD''99 discovery challenge: Thrombosis (collagen disease)'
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
- 'Entities: Recur'
original_source: Website
year: '1999'
collection_period: 1981-1999
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://relational.fel.cvut.cz/dataset/Thrombosis
- https://huggingface.co/datasets/stanford-star/redelex
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the PKDD'99 Discovery Challenge collagen-disease data of Chiba University Hospital (patients, special examinations, dated laboratory history), target the degree of thrombosis at a special examination; a real clinical question, but 75 positive exams of 796, a `Symptoms` column that is filled exactly for the positives, and a join that in the CTU copy reaches the patient table for 69 exams and the laboratory table for 20.
- Source: PKDD'99 Discovery Challenge (Prague, 1999), medical data provided by S. Tsumoto, Chiba University Hospital (three files: patient information, special laboratory examinations with the thrombosis grade, general laboratory examinations); challenge site lisp.vse.cz unreachable. CTU `medical` (by Jan Motl; "describes 41 patients with Thrombosis"; target table Examination, column Thrombosis), mirrored as ReDeLEx `ctu-thrombosis` (files read): Patient (1,238: sex, birthday, first date, admission, diagnosis) 1:N Examination (796 exams of 756 IDs, 1989-04 to 1998-04: aCL IgG/IgM/IgA, ANA and pattern, KCT, RVVT, LAC, diagnosis, symptoms, Thrombosis 0-3) and 1:N Laboratory (13,908 dated rows of 302 patients, 1981-1999, 43 tests); 3 tables. Entity: examination, 796 rows (Thrombosis 0: 721, 1: 53, 2: 17, 3: 5). Merge non-trivial in design (lab history before the exam date), but in this copy 69 exams link to a Patient row and 20 to Laboratory rows.
- Use case: a rheumatologist assesses thrombosis risk of a collagen-disease patient from antibody tests and lab history (the challenge asked for patterns that predict thrombosis; wording not read); fit approximate: the grade looks recorded at the exam, so it may describe a present state (SEL-7 doubt). Collection: exams and labs dated; patients recur. Type Dated Event Log (dated clinical rows, SPLIT-34 rule 3).
- Split: [LOG.meets] "cases after the data" → [ORDER.windows] on the exam date: 75 positives over nine years likely give no three windows → Forced step; open: whether the original files join better.
- Siblings and duplicates: none (grep thrombosis, collagen, Tsumoto). External collections: CTU repository, ReDeLEx (thrombosis-original, multiclass).
- Better data: the original PKDD'99 files (TSUMOTO A, B, C) if their patient keys join fully; not found online. Quick look only.
- Papers and pages: CTU page (results of 0.90-1.00 accuracy by RELAGGS, FOIL, MVC on a binary target, a sign of the leak); PKDD'99 challenge proceedings (not read).
- Metric: none from the source; fallback `log_loss`.
- Risks for /add-dataset: `Symptoms` is non-null in all 75 positive exams and in none of the 721 negatives (a leak, LEAK checks: drop); `Diagnosis` may name thrombosis-related conditions (APS); the broken join (LEAK-free but useless children); class 3 has 5 rows (`Too Small` risk per class; binary any-thrombosis keeps 75 positives). Licence: none stated; ReDeLEx lists "Research use"; open from Hugging Face.
- Priority: gap + (multiclass is thin), use case 0 (the challenge's question, not a decision stated), source + (hospital data of a named challenge), shape 0 (796 exams, join reaches few rows), risk - (symptom leak, small positive class).
