---
unique_name: gse198520_ra_antitnf_response
name: 'GSE198520: EULAR response to anti-TNF from RA synovium'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- Panel Data
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Entities: Recur'
- 'Target: Fixed Delay'
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2022'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE198520
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE198nnn/GSE198520/suppl/GSE198520_Raw_gene_count_matrix.txt.gz
- https://pubmed.ncbi.nlm.nih.gov/35854416/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: synovial RNA-seq of 46 rheumatoid arthritis patients before anti-TNF therapy (certolizumab or etanercept) with the EULAR response at 12 weeks (good, moderate, none) and a rich baseline clinical table; a real treatment choice and a thin problem type, but 46 patients in three classes, and the STRAP trial holds the question with more patients.
- Source: Wang, Conlon, Rivellese, Nerviani, Lewis, Housley et al. (AbbVie with Queen Mary University of London), "Synovial Inflammatory Pathways Characterize Anti-TNF-Responsive Rheumatoid Arthritis Patients", Arthritis & Rheumatology 2022 (PMID 35854416); GEO GSE198520, public 2022-06-06. As published: "Synovial tissue from 46 RA patients was profiled with RNA sequencing before and 12 weeks after treatment with anti-TNF therapies ... patients with a good response, a moderate response, or no response, according to the American College of Rheumatology (ACR)/EULAR response criteria" (abstract); 92 samples (pre and post per patient), one raw count matrix; characteristics: timepoint, pathotype, biologic (certolizumab 27 patients, etanercept 19), status (responder 19, moderate 13, non-responder 14 patients), RNA QC values, ethnicity, age, sex, smoking, disease duration, steroids, biopsy joint, histology scores, swollen and tender joint counts, DAS28, delta DAS28, VAS scores, HAQ-DI, CRP, ESR, RF, ACPA, erosion.
- Use case: the rheumatologist choosing the next biologic after csDMARD failure; the paper: "Gene signatures predicted which patients would have good responses"; fit approximate (two anti-TNF agents, a research biopsy). Collection: patients enrolled over time at one centre, a pre and a post sample per patient (Time: Within Entity); response at 12 weeks (Target: Fixed Delay); type Panel Data (two visits per patient, SPLIT-34 rule 1).
- Split: leaf L-PAN.new-units (Grouped · `UnseenGroup`, new units) because the model predicts for new patients ([PAN.when] after it, [PAN.units] only new units); only the pre-treatment row per patient enters, so the grouping is trivial; open: none.
- Siblings and duplicates: `gse42861_rheumatoid_arthritis_methylation` (RA diagnosis from blood methylation, another task); no other record holds GSE198520 (grep). External collections: GeneICL (task GSE198520, n = 46, 3-class).
- Better data: https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-13733 (STRAP randomised trial, Lewis et al., Nature Communications 2025, doi 10.1038/s41467-025-60987-9; ArrayExpress released 2025-04-28: baseline synovial RNA-seq of 210 patients randomised to etanercept, tocilizumab or rituximab, 67 on etanercept, response at 16 weeks per the paper) against 46 here; no record yet (grep E-MTAB-13733, STRAP trial). Same team (Queen Mary University of London); the clinical response labels' access not checked.
- Papers and pages: Wang et al. 2022; GeneICL 2026 (Table 3).
- Metric: none deliberate: GeneICL reports AUROC, AUPRC and balanced accuracy side by side (Section 4, "Evaluation protocol") and the GEO page names none; fallback `log_loss` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: drop the 46 post-treatment samples and `delta das28` (outcome, LEAK-10, USE-3); the EULAR response is a rule on baseline and 12-week DAS28, and baseline DAS28 is an input (SEL-5 in part: the rest must carry the task); about 3 patients per class per test fold (TP-5, TP-8); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026; Zotero item 21) kept a GEO cohort only when TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap + (multiclass classification is thin), use case 0 (approximate), source + (peer-reviewed paper, GEO), shape 0 (46 patients), risk - (better data found, tiny).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE198520: EULAR response to anti-TNF from RA synovium: EULAR response to anti-TNF from RA synovium; multiclass (3); n=46 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
