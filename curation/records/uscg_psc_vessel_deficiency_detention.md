---
unique_name: uscg_psc_vessel_deficiency_detention
name: 'US Coast Guard CGMIX/PSIX: vessel particulars, inspections, deficiencies, operational controls, incident investigation reports'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cgmix.uscg.mil/XML/
- https://cgmix.uscg.mil/XML/PSIXExportSearch.aspx
- https://cgmix.uscg.mil/XML/PSIXData.asmx
- https://cgmix.uscg.mil/PSIX/PSIXHelp.aspx
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the US Coast Guard's public MISLE extract (PSIX) of vessel inspections, port State control exams, deficiencies and operational controls (detentions), open without an account; whether a foreign vessel is detained at a PSC exam, from its particulars and earlier exams, is the decision the Coast Guard's own targeting matrix serves; the US twin of `eu_paris_mou_ship_inspections`, with rare detentions (about 0.85% of exams).
- Source: US Coast Guard, CGMIX XML web services and the PSIX export page (read 2026-12-17): PSIX is "a weekly snapshot of FOIA data" from MISLE, vessel information since 21 December 2001; open cases are withheld. The export (XLSX) offers three linked worksheets, Vessel Inspection, Vessel Operational Control and Vessel Deficiency, joined on `Activity Id`, filterable by flag, vessel type, "Port State Control related exam", detention and IMO-reportable flags and contact dates. The PSIXData service (18 operations) adds per-vessel particulars (flag, service, build year, status), dimensions, tonnage, documents (certificates with issue and expiry dates), cases and inspection types, keyed by vessel id; the IIR service adds closed marine casualty investigations (since October 2002). Tables the task needs: exams (entity) 1:n deficiencies, 1:n operational controls (the label and earlier detentions), n:1 vessel particulars, tonnage and dimensions (lookups), 1:n documents, the vessel's earlier exams and casualties (IIR) as histories: 4 to 7 tables, 3 of them one-to-many histories; merge non-trivial. Entity: a PSC exam of a foreign vessel, 8,278 in 2023 and 8,999 in 2025 per the USCG annual reports (news posts; reports not opened); detentions 101 (2023), 82 (2024), rate 0.85% (2025). Fewer than 10 tables, which this run does not count against it.
- Use case: the Coast Guard boards foreign ships by a published targeting matrix (owner, flag, recognised organisation, class, detention history) and decides at the exam whether to detain; a model of detention from pre-exam data sharpens which arrivals to board. Fit approximate (exams are selected by the matrix). Collection `Samples: Over Time`, `Time: Dated` (contact dates), `Entities: Recur` (vessels by id and IMO number); detention is decided at the exam (no target tag); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] the use case meets later exams; windows on the exam date; open: how far back the public export reaches per year (MISLE since 2001-12) and whether detentions are flagged consistently over the years.
- Siblings and duplicates: `eu_paris_mou_ship_inspections` (`TBD -> Yes`, priority 3): same task at the Paris MoU, other authority and ships, account-gated; a sibling (PROV-7), not a `Duplicate`; the curator may keep one or both. `fmcsa_carrier_compliance_review_rating` is the road analogue. External collections: none found.
- Papers and pages: CGMIX and PSIX pages; USCG Port State Control annual reports (CG-CVC-2); PSC detention prediction papers exist for Tokyo and Paris MoU data (not read).
- Metric: none found (CGMIX and PSIX pages, annual-report news posts), so the fallback `roc_auc`, or a precision-recall metric for the rare detentions (MET-1); inputs none.
- Risks for /add-dataset: deficiencies, detention flags and the operational control of the exam itself are the outcome (LEAK-10); vessel particulars and documents are current values of the weekly snapshot, not as of the exam (`Features: Read Later` to check); only about 80-100 detentions a year, so the label may be "detainable deficiency" or deficiency count instead (a curator's choice); exams selected by the targeting matrix (a rule baseline to test, TP-4); open cases are left out. Licence/access: US government work, public domain, no sign-in; **how the data is fetched**: XLSX exports from a search form (bulk by date range appears possible, size limits unstated) and per-vessel SOAP web services, so a scripted fetch needs form posts or many service calls.
- Priority: gap 0, use case + (the Coast Guard's own targeting and detention decision), source + (USCG's MISLE extract with documented services), shape + (about 8,000-9,000 exams a year since 2002, 3 one-to-many histories), risk - (rare detentions, current-value particulars).
