---
unique_name: cms_openpayments_physician
name: CMS Open Payments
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
- 'Entities: Recur'
- 'Target: Fixed Delay'
- 'Features: Revised Later'
original_source: GOV Website
year: '2014'
collection_period: 2013-2025
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.cms.gov/OpenPayments/Data/Data-Explorer
- https://openpaymentsdata.cms.gov/
- https://www.cms.gov/files/document/open-payments-methodology-and-data-dictionary-document-june-2025.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: CMS Open Payments, the Sunshine Act register of industry payments to physicians and teaching hospitals (general, research and ownership files, 16.16 million records for program year 2024); the proposed target (a physician's payments next year) is our own rule on the same series, with no decision the source names, so it is a doubt on use case and close to forecasting (SEL-10/TP-10).
- Source: US CMS, Open Payments, first publication 2014 (program year 2013); per program year: General Payments (one row per payment: covered recipient profile id/NPI, specialty, state, manufacturer, product, amount, date, nature of payment), Research Payments, Ownership and Investment Interests, plus the Covered Recipient Profile Supplement; methodology and data dictionary (June 2025) linked. Tables the task needs and joins: profile supplement (one row per physician) 1-N general payments, 1-N research payments, 1-N ownership interests, over earlier program years: 4 tables on the profile id, a sum/count aggregation by manufacturer, nature and year (one-to-many, but the history is of the target's own quantity). Entity the physician, about a million covered recipients (scout figure, not counted).
- Use case: none stated; the scouts' reading is compliance or industry analytics on payment concentration. The payer (the manufacturer) decides payments, so predicting them from the same payments a year earlier is a forecast of each physician's series; no actor whose decision the prediction informs is named; fit: a reading. Collection: payments dated by date of payment and program year; physicians recur across years; records are disputed and corrected after publication (refreshes); type Panel Data.
- Split: leaf [L-ORDER.windows] (Temporal, whole program years) because the use case predicts the next year of the same physicians [PAN.when] → [PAN.units] the same units → [PAN.calendar] shared years; open: the use case itself, and whether TP-10 (beating each physician's own last-year profile) can pass.
- Siblings and duplicates: none (grep open payments; `nrgi_extractive_payments_*` are unrelated); `medicare_provider_leie_exclusion` (`TBD -> Yes`, 2) uses the same NPI-level physician universe for a fraud-exclusion label, a richer target that Open Payments could feed as features.
- Better data: none searched beyond the source.
- Papers and pages: CMS Open Payments data overview and methodology; academic use is descriptive (payments vs prescribing), not a prediction task (not searched deeply).
- Metric: none found (CMS pages), so the fallback.
- Risks for /add-dataset: target from the same tables a year later (forecasting-like, SEL-10/TP-10; no target of its own, SEL-3 doubt); physician features beyond specialty and state need NPPES or Part D (more tables); payments are a per-physician identified register (public by law; no ethics issue, but check SEL-1 wording); disputes and refreshes change past years. Licence/access: US government, public; open large CSV downloads per program year, scripted.
- Priority: gap 0, use case 0 (none named), source + (CMS methodology), shape + (4 tables, a million physicians), risk - (target is the series' own future).
