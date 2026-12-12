---
unique_name: acs_tb_progression_gse79362
name: Adolescent Cohort Study TB progression (GSE79362)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Many features
original_source: Other
year: '2016'
collection_period: Jul 2005 - Apr 2007 (enrolment)
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79362
- https://pubmed.ncbi.nlm.nih.gov/27017310/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: whole-blood RNA-seq of South African adolescents infected with M. tuberculosis, 110 samples of progressors and 245 of matched controls from the Adolescent Cohort Study; the best-known prospective progression cohort, but 46 progressors, a matched case-control design, and a processed table that is a spreadsheet of splice junctions; found as better data for `gse107995_tb_progression`.
- Source: Zak, Penn-Nicholson, Scriba et al. (ACS and Catalysis consortia), "A blood RNA signature for tuberculosis disease risk: a prospective cohort study", Lancet 387:2312-2322, 2016 (PMID 27017310); GEO GSE79362, public 2016-03-22, Illumina HiSeq (GPL11154). As published (series matrix read 2026-12-01): 355 samples; `group` control (non-progressor) 245, case (TB progressor) 110; age 12 to 18, gender (250 female), ethnicity (coloured 333, black 22), previous TB diagnosis (49 yes), QFT and TST results (mostly NA), `bin`; the only supplementary file is `GSE79362_primarySampleJunctions.xlsx`, the reads are at SRA (SRP071965). The summary: "Between July 6, 2005, and April 23, 2007, we enrolled 6363 from the ACS study ... 46 progressors and 107 matched controls were identified in the ACS cohort"; "We collected blood samples from study participants every 6 months and monitored the adolescents for progression to tuberculosis disease".
- Use case: a TB programme deciding which infected adolescents get preventive therapy, from a routine blood draw (the paper: "opening the possibility for targeted intervention to prevent the disease"); fit direct for the prognostic label. Collection: adolescents enrolled over 2005 to 2007, bled every 6 months, no date per row (`Samples: Over Time`, `Time: Within Entity`), progression read in the following up to two years (`Target: Varying Delay`), several samples per person (355 samples for about 153 people; `Entities: Recur`); type `Clinical Study`.
- Split: leaf [L-FORCED.groups] (Grouped · `ForcedGroupedFromTemporal`, the participant) because later adolescents at the same programme ([CLI.meets]), no date per row ([CLI.dated] no), no order to rebuild ([ORDER.order] no), nothing measurable ([FORCED.test]) and a recurring unit to group ([FORCED.groups] yes); open: whether the participant id is in the sample titles (they carry a code such as 0524) and whether `bin` is a batch or a time-to-disease bin.
- Siblings and duplicates: `gse107995_tb_progression` (found for; other cohorts), `gc6_tb_progression_gse94438` (same Scriba and Zak group, household contacts); no record holds GSE79362 apart from the mention in `gse107995_tb_progression` (grep; none in the draft PR records).
- Better data: found as better data for `gse107995_tb_progression`. Quick look for newer progression cohorts: none checked beyond `gc6_tb_progression_gse94438`.
- Papers and pages: Zak et al. 2016; the GEO page (read).
- Metric: the GEO summary quotes sensitivity 66.1% and specificity 80.6% of a 16-gene signature "in the 12 months preceding tuberculosis diagnosis" (and 53.7% and 82.8% in the other cohorts): threshold metrics of a signature with no fixed threshold or cost matrix (MET-6, MET-7), not a deliberate ranking; so the fallback `roc_auc` (MET-8); inputs the participant for grouping (not seen as a column).
- Risks for /add-dataset: only reads and a junction spreadsheet are deposited, so counts must be rebuilt or taken from the spreadsheet (EV-4, work); the time of each sample before disease is not a GEO column, so the label is "progressor within 2 years" whatever the draw (USE-3); matched controls make the case share artificial (a 31% case rate here, 0.5% in the cohort; USE-6); repeated samples per person (SPLIT-24); about 20k genes on about 153 people (TP-5, TP-8).
- Priority: gap 0, use case + (preventive-therapy decision), source + (Lancet, GEO), shape 0 (355 samples of about 153 people), risk - (matched case-control, junction-level data).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse107995_tb_progression`: 355 samples, 46 progressors and 107 matched controls, enrolled 2005-2007 (Zak et al. 2016).
