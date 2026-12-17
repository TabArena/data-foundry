---
unique_name: cms_hospital_hrrp_penalty
name: CMS Hospital Care Compare provider data (general info, readmissions, HAC, HVBP, HCAHPS, complications, HAI, MSPB, timely care)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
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
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://data.cms.gov/provider-data/topics/hospitals
- https://data.cms.gov/provider-data/dataset/9n3s-kdb3
- https://data.cms.gov/provider-data/dataset/yq43-i98g
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: CMS's hospital provider data are many tables (77 in the Hospitals theme), but each hospital table is one row per fixed measure (a pivot, not a history), and the penalties are formulas of the measures: the HAC table ships `payment_reduction` with the `total_hac_score` that decides it (worst quartile), and the HRRP penalty is a function of the excess readmission ratios over 3-year windows that overlap 2 of 3 years from one program year to the next, so "next year's penalty" is close to this year's ratios.
- Source: Centers for Medicare & Medicaid Services, Provider Data Catalog, Hospitals theme (metastore read 2026-12-17): 77 datasets, among them Hospital General Information (xubh-q36u; 5,435 rows), Hospital Readmissions Reduction Program (9n3s-kdb3; 18,330 rows: hospital x 6 measures, discharges, `excess_readmission_ratio`, predicted and expected rates, window 07/2021-06/2024; no payment adjustment column, which sits in the IPPS final-rule supplemental file), HAC Reduction Program (yq43-i98g; 3,055 rows; fiscal year 2026; PSI-90, CLABSI, CAUTI, SSI, CDI, MRSA SIRs and Winsorized z-scores, `total_hac_score`, `payment_reduction`), HVBP domain and total scores (5), Complications and Deaths, Healthcare Associated Infections, HCAHPS, Unplanned Hospital Visits, Medicare Spending per Beneficiary, Timely and Effective Care, Measure Dates, Footnote Crosswalk. Tables the task needs: about 8 of 77 (general information; HRRP, HAC, HVBP, complications, HAI, HCAHPS, unplanned visits), each one-to-many per hospital by measure (fixed measure lists: pivots, lookups only); the history (earlier program years) needs the archived yearly releases. Merge: lookups and pivots, no child histories. Entity: the hospital-program year (about 3,000 HRRP hospitals).
- Use case: hospital finance and quality offices anticipate CMS penalties (the scout's, ours); CMS computes them by published formulas. Fit approximate. Collection: annual program years with stated performance windows; type `Panel Data` (hospital-years across archived releases).
- Split: leaf [L-ORDER.windows] (`[PAN.when]` after it, same units, shared calendar: windows on the program year); open: overlapping performance windows put the same discharges on both sides of a cut (SPLIT-9).
- Siblings and duplicates: `cms_hospital_general_information` (`TBD -> 2nd Tier`, priority 2: star rating from the one general table) and `hospital_ratings` (its 2019 Kaggle mirror): same source family, another target (PROV-7), no `Duplicate`. External collections: none found.
- Papers and pages: the catalog and its metastore. HRRP/HAC penalty methodology in the IPPS final rules (not read).
- Metric: none found; fallback `roc_auc` (MET-1).
- Risks for /add-dataset: SEL-5 / TP-4: this year's HAC penalty is the worst quartile of a shipped score, and next year's HRRP penalty shares two of three years of discharges with this year's ratios, so persistence may beat any model (`Trivial`); the penalty itself is not in the provider tables (IPPS supplemental file); measure definitions change between program years; peer-group stratification (dual-eligible share) for HRRP from FY2019. Licence/access: US government data (public); open CSV/API, no sign-in; archived releases on the catalog's archive page (renders by script, not read).
- Priority: gap 0 (medical not thin), use case 0 (none named), source + (CMS catalog), shape 0 (measure pivots, no histories, about 3,000 hospitals), risk - (penalty by formula on overlapping windows).
