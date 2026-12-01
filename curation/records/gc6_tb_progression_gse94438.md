---
unique_name: gc6_tb_progression_gse94438
name: GC6-74 household contacts TB progression (GSE94438)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Many features
original_source: Other
year: '2018'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE94438
- https://pubmed.ncbi.nlm.nih.gov/29624071/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: whole-blood RNA-seq of household contacts of a TB patient, sampled before anyone fell ill, with 101 samples of people who later developed TB against 327 of those who did not; a prospective prognostic task with a real preventive-therapy decision, larger and cleaner than the 23 progressor samples of `gse107995_tb_progression`; found as better data for `gse107995_tb_progression`.
- Source: Suliman, Thompson, ..., Scriba and Zak (Seattle Biomed, University of Cape Town and the GC6-74 consortium), Am J Respir Crit Care Med 2018 (PMID 29624071); GEO GSE94438, "A blood RNA signature for tuberculosis disease risk in household contact study - GC6 cohort", submitted 2017-02-02, public 2018-04-10, Illumina HiSeq (GPL11154). As published (series matrix read 2026-12-01): 434 samples of 335 distinct `subjectid`; `group` Control 327, case (TB) 101, NA 6; `site` SUN 210, MRC 173, AHRI 45, NA 6; age, gender, `code`, `time.from.exposure.months` (0: 279, 6: 79, 18: 70) and `time.to.tb.months` (filled for the 101 case samples only); supplementary `GSE94438_rawCounts_GeneNames_AllSamples.csv.gz` (raw counts by gene) and a junction-count file.
- Use case: a TB programme that follows the household contacts of a newly diagnosed patient decides who gets preventive therapy or closer follow-up, from the blood drawn at enrolment or a follow-up visit (the GEO design: "Samples are collected from subjects in a household contact study after a person comes back to the household, diagnosed with TB. Samples are collected every 6 months upto, 18 months"); fit direct for the prognostic label (cases are sampled before diagnosis). Collection: contacts enrolled over an undated period, visits ordered by months from exposure (`Samples: Over Time`, `Time: Within Entity`), the outcome arrives months later (`Target: Varying Delay`, `time.to.tb.months`), most people have one sample but some have up to three (`Entities: Recur`); type `Clinical Study` (no date per row).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the site) because the signature is meant for other sites ([CLI.meets] another site: the paper calls it a pan-African signature) and the data holds three sites ([PLACE.several] yes: SUN, MRC, AHRI); open: the enough-groups check on three sites, the countries behind the site codes (the page does not name them), and whether the use case is later contacts at one programme (then L-FORCED.groups on `subjectid`); a subject's samples stay together in any case (SPLIT-24).
- Siblings and duplicates: `gse107995_tb_progression` (the record this was found for; no overlap in samples), `acs_tb_progression_gse79362` and `tb_treatment_outcome_gse89403` (same run, same consortium family, other cohorts and task); no other record holds GSE94438 (grep; no draft PR record either). External collections: none found; GeneICL (arXiv 2610.08694) did not use it.
- Better data: found as better data for `gse107995_tb_progression`. Nothing larger on a quick look: the Adolescent Cohort Study (`acs_tb_progression_gse79362`) is its older sibling from the same group.
- Papers and pages: Suliman et al. 2018 (a four-gene pan-African signature; title and metrics from memory, paper not read); Zak et al., Lancet 2016 (the adolescent cohort, `acs_tb_progression_gse79362`).
- Metric: none found on the GEO page, which states no score; the paper's evaluation section was not read (it reports the signature's sensitivity and specificity, from memory), so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs the subject id for grouping (ships), the site (ships).
- Risks for /add-dataset: `time.to.tb.months` and `time.from.exposure.months` of case samples are known only with the outcome (LEAK-10; the later a case is sampled the closer to disease, so the label is easier at month 18 than at enrolment: choose the prediction moment, USE-3); six samples without group or site; repeated samples per contact (SPLIT-24); normalisation of counts over all samples (LEAK-30); about 20k genes on 335 people (TP-5, TP-8); sites differ in class mix (TP-4: a site-only baseline); the platform is public but the clinical metadata is what the GEO characteristics hold (no HIV or BCG fields seen).
- Priority: gap 0 (binary and medical are not thin), use case + (a preventive-therapy decision on a prospective cohort), source + (peer-reviewed, GEO), shape 0 (434 samples, 335 people, about 20k genes), risk - (case timing leak, repeated samples).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse107995_tb_progression`: 434 samples taken every 6 months from household contacts, progressors and controls (Suliman et al. 2018).
