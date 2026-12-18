---
unique_name: censo_escolar_school_closure
name: 'Censo Escolar (INEP, Brazil): school paralysation / closure'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: education
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: fewer than 3 tables: since INEP's LGPD change (2022) the Censo Escolar microdata are one school table per year (enrolment, class and teacher counts folded in), so the task is a school-year panel of one table, not a relational merge; school closure next year is our target and the network that closes the school is the one that would predict it.
- Source: INEP, Censo Escolar da Educação Básica microdata page (read 2026-12-17): one zip per year 1995-2025, editions 2007-2021 marked "Atualizado em 8/3/2023", 2025 updated July 2026. Senate hearing material and press (Folha PE; Portal IEDE analysis) report that from the 2021 edition, and in the earlier editions re-released after INEP removed them, only the school table remains ("apenas uma tabela de escolas" with counts of classes and students by level); the former matrículas, docentes, turmas and gestores files are gone. Zip contents not checked (download host timed out on a range request). Tables the task needs: 1 table type (escolas) across years, joined on the school code (`CO_ENTIDADE`) year to year: a panel, no one-to-many child history; fewer than 3 tables (shape point off). Entity: school-year; about 180,000 schools a year (scout's figure, unverified).
- Use case: a state or municipal secretariat, or the Ministério Público monitoring closures of rural, indigenous and quilombola schools (Lei 12.960/2014 requires a consultation before such a closure), flags schools likely to be paralysed or closed next year; no source names this prediction (fit approximate); the closure is the secretariat's own decision, so the actor partly predicts itself (a doubt, not a reject). Collection: one census per year with reference date in May; the target is next year's operating status (em atividade / paralisada / extinta, `TP_SITUACAO_FUNCIONAMENTO`, column name unverified); type `Panel Data`.
- Split: leaf [L-ORDER.windows] (later years of the same schools, shared calendar, years as windows); open: none beyond the windows check.
- Siblings and duplicates: `enem_entrance_exam_scores` (`TBD -> Yes`, priority 3): same publisher (INEP), other survey and task; `chile_school_dropout_mineduc` (student-level dropout, Chile). External collections: Base dos Dados mirrors the Censo Escolar (not checked).
- Papers and pages: the INEP microdata page and the INEP data dictionary in each zip (not opened); no ML paper on school closure from these data found.
- Metric: none found (INEP page, quick search); fallback `roc_auc` for closure or paralysis next year (MET-1).
- Risks for /add-dataset: the status codes and closure dates need the dictionary (a school "extinta" may vanish from later files instead of carrying the code); rare positives (count unverified); "paralisada" mixes temporary and final stops (unclear target). Licence/access: INEP open data, no sign-in; terms on the gov.br "Termo de Uso" page (not read); no AI/ML clause seen. Fetching is a plain download, but the INEP host timed out from here.
- Priority: gap + (education thin), use case 0 (no actor named; the deciding network predicts itself), source + (INEP census and dictionary), shape 0 (one table per year, fewer than 3 tables), risk - (target ours, rare and mixed).
