---
unique_name: cod_organic_crystal_density
name: Crystallography Open Database crystal densities (COD)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Website
domain: chemistry & material science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.crystallography.net/cod/
- https://doi.org/10.1107/S0021889809016690
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: crystal density of organic molecules from the Crystallography Open Database, the open, CC0, growing collection of published crystal structures (535,108 entries on 2026-12-01, SMILES for about 260,000), a real structure-to-property regression at large scale; the table has to be built from the database (CIF parsing, theoretical and duplicate entries, measurement temperature).
- Source: Crystallography Open Database (Grazulis et al., "Crystallography Open Database - an open-access collection of crystal structures", J Appl Cryst 42:726-729, 2009, doi 10.1107/S0021889809016690; site https://www.crystallography.net/cod/): published crystal structures of organic, metal-organic and inorganic compounds and minerals, by Subversion, rsync, HTTP archives or a read-only SQL server; CC0. The search page (read 2026-12-01) offers per entry the journal, year, volume, DOI, space group, Z, Z', cell parameters, volume and formula, a SMILES search over "a subset of 260012 structures", and filters to "include duplicate entries", "include entries with errors" and "include theoretical structures". The cut that brought it here: 13,351 COD entries of organic compounds compiled by Wespiser and Mathieu (Propellants Explos Pyrotech 2023, doi 10.1002/prep.202200264), averaged to 12,792 to 12,805 compounds by Pandey and Roy (Energy Adv 2024), about 9% energetic; their file is not a separate public release (per the parent record). Target: the density computed from the measured cell volume, Z and formula (g/cm3); inputs the molecule (SMILES).
- Use case: a chemist predicts the crystal density of a molecule not yet crystallised, a screening step in the design of energetic materials (where density drives performance, Wespiser and Mathieu) and of other molecular crystals; COD itself names no use; fit approximate (density depends on the polymorph and the measurement temperature, which the molecule does not fix); collection: structures published over a century and deposited since 2003, each entry with its journal year, `Samples: Over Time`, `Time: Dated`; the same compound in several entries (polymorphs, temperatures, re-determinations), `Entities: Recur`; type Expanding Science Catalogue. Identifier a parent source could date the items by: the COD id and the publication's DOI and year (in the release).
- Split: [CAT.next-items] yes (molecules not yet crystallised) → [CAT.entry-date] likely yes (journal year per entry, a compound keyed on its first entry) → [CAT.arrival] a measurement, open → leaf [L-CAT.entry-date] (Temporal · entry date) if arrival changes the target or the neighbours, else [L-FAMILY.key] (Grouped · `UnseenGroup`, the scaffold); open: the measurement, and the entry date against the deposition date.
- Siblings and duplicates: `energetic_materials_decomposition_temperature` (split out of it; the 12,792-compound COD cut it bundled is this record's subject, its decomposition-temperature task stays there), `mp_space_group_from_composition` (`No`; COD named there as better data for measured space groups, another target from the same database, PROV-7). No other COD record (grep crystallography, COD). External collections: none of our vocabulary.
- Better data: split out of `energetic_materials_decomposition_temperature` (no further search round). The Cambridge Structural Database is larger for organic crystals but licensed, not open.
- Papers and pages: Grazulis et al. 2009 and 2012 (NAR, PMC3253730); Wespiser and Mathieu 2023; Pandey and Roy 2024 (doi 10.1039/d4ya00215f); arXiv 2611.14462 (TabPFN on the 12,792 set, RMSE 0.0314 g/cm3, per the parent record).
- Metric: none found for the database (COD pages); the papers on the 12,792 cut report RMSE and R2 (per the parent record; not read), so the fallback `rmse` (MET-1); inputs none.
- Risks for /add-dataset: density is a deterministic function of cell volume, Z and formula, so no cell parameter may be an input (SEL-5, LEAK); theoretical (computed) structures must be filtered out (SEL-16); duplicate and re-determined entries of one compound, and the measurement temperature (an input or a filter); SMILES cover about half the entries; organic subset and size to define; build from SQL or the archives (heavy wrangling).
- Priority: gap 0 (chemistry not thin), use case 0 (no actor named by COD), source + (an institution's documented database, CC0), shape + (hundreds of thousands of entries, dated), risk - (heavy build, the target's temperature and polymorph dependence).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Split out of `energetic_materials_decomposition_temperature`: the energetic-materials record bundled 12,792 crystal densities from COD (about 91% not energetic); the full COD (535k CC0 entries) is the parent and also holds space groups (better data named for the rejected mp_space_group_from_composition).
