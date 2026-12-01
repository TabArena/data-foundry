---
unique_name: optn_kidney_transplant_star
name: OPTN/UNOS kidney transplant STAR files
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://optn.transplant.hrsa.gov/data/view-data-reports/request-data/
- https://hrsa.unos.org/data/request-data
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: the US national transplant registry's kidney records (every US kidney transplant since 1987 with recipient, donor and match variables and follow-up of graft failure and death), the source of the field's graft-survival models; a strong source and decision, but the files come by request under a data use agreement and need extensive building.
- Source: the OPTN registry (HRSA; contractor UNOS), served as the OPTN Standard Transplant Analysis and Research (STAR) files and as the SRTR Standard Analysis Files. The record's start link now redirects to hrsa.gov/optn (2026-12-01); the request pages (search summaries of hrsa.unos.org/data/request-data and the data request instructions, read 2026-12-01): every STAR request needs "a signed data use agreement (DUA)", files sent electronically within 30 days, the standard file at no fee and updated quarterly, custom datasets with fees; patient-identifiable data need a security plan, research plan and IRB approval. A STAR File Data Dictionary describes the datasets. Organs, years and follow-up as the sibling `optn_liver_waitlist_90day_mortality` reads them for the liver: "from 1987 to the present".
- Use case: a transplant surgeon decides whether to accept a deceased-donor kidney offer for a candidate, weighing the graft's expected survival (the kidney donor risk index behind the KDPI of US allocation policy was fitted on these registry data); fit direct for graft failure within a horizon from transplant-time variables; collection: one row per transplant with its date, `Samples: Over Time`, `Time: Dated`; graft failure or death reported on follow-up forms after a varying delay, `Target: Varying Delay`; re-transplants of one recipient and the two kidneys of one donor, `Entities: Recur`; type Dated Event Log.
- Split: [LOG.meets] cases after the data → Order and windows step on the transplant date → [ORDER.order] yes → [ORDER.windows] yes (decades of transplants) → leaf [L-ORDER.windows] (Temporal · windows on the transplant date), the gap the outcome horizon (training only on transplants whose horizon has closed, SPLIT-10); open: the horizon (one-year graft failure, as is common, or death-censored failure), and the two kidneys of a donor kept on one side.
- Siblings and duplicates: `divat_kidney_transplant_1` (2nd Tier, 1; the record this was found for, French DIVAT samples): another registry, not a duplicate (PROV-4); `optn_liver_waitlist_90day_mortality` (`TBD -> Yes`, 3): the same registry, another organ and task (PROV-7); `optn_kidney_delayed_graft_function` (QUOD biopsies, names the OPTN/SRTR files only as a note), `gse112927_kidney_allograft_loss` (expression): other data. No kidney STAR record before.
- Better data: found as better data for `divat_kidney_transplant_1` (no further search round).
- Papers and pages: Rao et al. 2009, the kidney donor risk index (Transplantation 88:231; not read); the OPTN/SRTR Annual Data Report: Kidney (srtr.hrsa.gov/adr).
- Metric: none read (the request pages; the KDRI paper not read), so the fallback for the target the definition picks (a fixed-horizon flag: `roc_auc`, `log_loss`; MET-1); inputs none.
- Risks for /add-dataset: access by DUA, a request of weeks, and terms on redistribution (`sources_access.md`; restricted access is no reject, as `mimic_iv`); heavy joins (recipient, donor, follow-up files) and SAS format; variables recorded after transplant (follow-up, discharge) to drop (LEAK); censoring by loss to follow-up; policy changes (the 2014 kidney allocation system, the 2021 removal of DSA and region) shift the population over time.
- Priority: gap 0 (medical not thin), use case + (the allocation and offer decision), source + (the national registry with a data dictionary), shape + (hundreds of thousands of dated transplants), risk - (access by DUA, heavy build).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `divat_kidney_transplant_1`: every US kidney transplant since 1987 with recipient, donor and match variables and graft and patient follow-up; by data request.
