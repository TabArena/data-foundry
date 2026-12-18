---
unique_name: fmcsa_carrier_compliance_review_rating
name: 'FMCSA MCMIS: census, inspections, violations, crashes, insurance, authority, compliance reviews'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Read Later'
original_source: GOV Website
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program
- https://data.transportation.gov/d/az4n-8mr2
- https://data.transportation.gov/d/fx4q-ay7w
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: FMCSA's own investigation outcome, the safety rating (Satisfactory, Conditional, Unsatisfactory) of a compliance review, predicted from the carrier's census profile and its inspection, violation and crash history before the review date; the target is the regulator's, not ours, but the open census keeps only each carrier's latest review and the open inspection file only three years.
- Source: US DOT FMCSA open data on data.transportation.gov (read 2026-12-17): Company Census File (az4n-8mr2; "active, inactive, and pending entities", one row per USDOT number, with "carrier review data": `review_id`, `review_type`, `review_date`, `safety_rating`, `safety_rating_date`, `recordable_crash_rate`, plus fleet, drivers, cargo, operation type); counts by rating: S 150,472, C 70,407, U 15,912, about 4.31M without a rating. Vehicle Inspection File (fx4q-ay7w; "only three years of historical inspection data", `INSPECTION_ID` links the violation and unit files); Crash File (aayw-vxb3); authority, insurance and revocation histories ("All With History" files: AuthHist, InsHist, Revocation, BOC3); SMS input files; a "Motor Carrier Compliance Reviews and Safety Audits" entry (psah-4yqx) that only links out to FMCSA's A&I site (no bulk file seen). Tables the task needs: about 7 of 15+ used: census (one row per carrier, the label), inspections 1-N violations, crashes, authority history, insurance history, revocations (5 dated one-to-many histories), cut at the review date: a non-trivial merge. Entity: the carrier at its latest rated review; 236,791 rated carriers in the census, of which only those reviewed within the inspection file's 3 years have a full pre-review history (count unverified).
- Use case: FMCSA chooses carriers for investigation (SMS prioritisation) and the investigation sets the rating; an Unsatisfactory rating puts a carrier out of service. A model of the rating from pre-review data sharpens that choice (GAO-14-114 and FMCSA/Volpe tested SMS against later outcomes). Fit approximate (FMCSA ranks by BASIC percentiles, not a rating probability). Collection: dated inspections, crashes and reviews; census values current only (`Features: Read Later`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` reviews after the data, windows on `review_date`); open: whether the open files reach back far enough (3 years of inspections, one review per carrier) or archived snapshots are needed.
- Siblings and duplicates: `fmcsa_carrier_crash_involvement` (`TBD -> Yes`, priority 4): same source and entity, another target (crash in the next 12 months, ours); distinct task (PROV-7), no `Duplicate`; the curator may pick one FMCSA task or keep both. External collections: none found.
- Papers and pages: the data.transportation.gov entries; GAO-14-114 (named, not read).
- Metric: none found; fallback `log_loss` for the three ratings, or `roc_auc` for Unsatisfactory/Conditional vs Satisfactory (MET-1, MET-8).
- Risks for /add-dataset: `recordable_crash_rate` and the census review fields are outputs of the review itself (LEAK-10); SMS percentiles and alerts current, not as of the review (rebuild from raw inspections); only the latest review kept per carrier (earlier ratings overwritten: the label is the latest rating, selection on carriers still in the census); only investigated carriers have a label, which is how the label exists (no `Selection Bias` marker, selection.md); compliance reviews before the 3-year inspection window lack history. Licence/access: US government work, public domain; open Socrata CSV/API, no sign-in (rate-limited); review history beyond the census needs FMCSA's A&I site or a request.
- Priority: gap + (social science and multiclass thin), use case + (FMCSA investigation targeting, the regulator's own outcome), source + (FMCSA catalog with field lists), shape + (236,791 rated carriers, 5 dated histories), risk - (3-year inspection depth, review fields of the census leak).
