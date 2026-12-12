---
unique_name: iupac_inorganic_precursor_solubility_nomad
name: Solubility of inorganic precursors from IUPAC Solubility Data Series (NOMAD Oasis project)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
domain: chemistry & material science
problem_type: Regression
source_links:
- https://nomad-lab.eu/oasis/projects/PwvbZwnyRW-FtUjwrwkUfQ/entries
- https://srdata.nist.gov/solubility/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the NOMAD Oasis project is a private upload (its API answers "You need to log in to access the specified upload.", 0 public entries), and its origin, the IUPAC-NIST Solubility Database, is a web database of per-system tables with no download; contents, size and target not verified.
- Source: the start link is a NOMAD Oasis project (nomad-lab.eu/oasis, FAIRmat's central deployment), id PwvbZwnyRW-FtUjwrwkUfQ; checked 2026-12-01 through its API (`/oasis/backend/api/v1/uploads/<id>`: "You need to log in to access the specified upload."; `entries?upload_id=<id>`: total 0 public). The values come from the IUPAC Solubility Data Series, searchable as NIST SRD 106 (IUPAC-NIST Solubility Database, doi 10.18434/T4QC79, about 67,500 measurements from 18 SDS volumes, about 1,800 substances and 5,200 systems, last content update 2012), served as web pages per system.
- Use case: a chemist choosing inorganic precursors and a solvent for solution synthesis predicts a salt's solubility at a temperature; fit approximate (the project page could not be read, so its stated aim is unknown); collection `Samples: Unknown`; type `Experimental Results` (a closed compilation of literature measurements, critically evaluated).
- Split: leaf [L-EXP.item] (tentative) because [EXP.meets] a new solute-solvent system of the kinds the data contains and [EXP.repeated] systems measured over temperatures; open: everything rests on the content, which could not be read (the system or the solute as the kind, [L-EXP.kind]).
- Siblings and duplicates: no inorganic solubility record (grep IUPAC, SRD 106, inorganic solubility); organic solubility records (`bigsoldb_organic_solubility`, `aqsoldbc_curated_aqueous_solubility`, `somas_aqueous_solubility`) are another solute class. External collections: none.
- Better data: none found (web search for ML-ready inorganic salt solubility sets from the SDS); SRD 106 is the origin, not a better set.
- Papers and pages: the IUPAC-NIST Solubility Data Series (J. Phys. Chem. Ref. Data volumes); no paper of the NOMAD project found.
- Metric: none found (project unreadable; SDS is a reference compilation), so the fallback `rmse` on (log) solubility.
- Risks for /add-dataset: access to the NOMAD upload (ask the curator who holds the link; restricted access is no reject, EV-4); otherwise scraping SRD 106 system pages and harmonising units (mass fraction, mole fraction, original units); the solid phase in equilibrium (hydrates) changes the target's meaning; a definition of the "precursor" subset.
- Priority: gap 0, use case 0, source + (IUPAC-NIST is a strong origin), shape 0 (size of the project unknown), risk - (no access, heavy extraction).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- Solubility of inorganic precursors from IUPAC Solubility Data Series (NOMAD Oasis project): note group: 'Solubility: inorganic precursors from IUPAC SDS'; solubility of inorganic salts/precursors vs solvent and temperature; regression; access: unknown: the NOMAD Oasis page is a JavaScript app that did not render for automated fetch; may need login; the paper's use: listed in the curator's note (no paper use); remarks: Contents, size and licence not verified; IUPAC-NIST Solubility Data Series is the original source of the values.
