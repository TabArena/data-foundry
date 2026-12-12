---
unique_name: tox_171_radiation_toxicity_expression
name: TOX_171
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Too Small
tags:
- AI-Filled (Verify)
- Tiny Data
- Many features
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.15329
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2004'
collection_period: Unknown
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
source_links:
- https://jundongl.github.io/scikit-feature/datasets.html
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE1725
- https://doi.org/10.1073/pnas.0307761101
- https://www.ncbi.nlm.nih.gov/sites/GDSbrowser?acc=GDS968
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 3: lymphoblastoid cells of 57 donors (14 with acute radiation toxicity, 13 radiotherapy controls, 15 early skin-cancer patients, 15 healthy) profiled under mock, UV and ionising radiation, 171 arrays; the source names the decision (predict toxicity to tailor radiotherapy), but 14 positive donors make it `Too Small` almost surely.
- Source: Rieger et al., "Toxicity from radiation therapy associated with abnormal transcriptional responses to DNA damage", PNAS 101:6635-6640 (2004); GEO GSE1725 (submitted 2004-09-02) and DataSet GDS968. GEO: "Peripheral blood lymphocytes from a total of 57 patients were immortalized with Epstein-Barr virus. Fourteen radiation-therapy patients suffered unusual levels of radiation toxicity (RadS). Thirteen radiation-therapy patients with limited toxicity (RadC) were enrolled as controls. Fifteen patients diagnosed with skin cancer before age 40 (SkCa) ... Fifteen healthy subjects"; "Cells were exposed to mock treatment (Mock), ultra-violet radiation (UV), or ionizing radiation (IR)". As published: 171 HG-U95Av2 arrays (12,625 probes, MAS4, each array scaled to the mean of all arrays); GDS968 subsets by disease state (4), agent (3) and individual (57). scikit-feature's TOX_171 (171 x 5,748, 4 classes) is the disease state over all three conditions as separate rows.
- Use case: "These results may enable physicians to predict toxicity and tailor treatment for individual patients" (abstract): a radiation oncologist, before radiotherapy, decides the dose or protocol from a blood-derived assay. Fit approximate: the samples were "taken 2 months after the completion of radiation therapy" (GDS968), after the toxicity; the cell lines stand in for a germline trait; the four-class target mixes the toxicity question with skin-cancer and healthy controls, and the paper's task is toxicity against the 43 controls. Collection: a case-control set of donors measured once in the lab (`Samples: No Time Dimension`), three treatments per donor (`Entities: Recur`); type Experimental Results.
- Split: leaf L-EXP.item (Grouped · `Timeless`, the donor) because [EXP.meets] is a new patient and [EXP.repeated] is yes (three arrays per donor); TabBioMed already used donor-grouped folds. Open: one row per donor with the three conditions side by side (the paper's design: the response to damage is the feature) instead of three rows.
- Siblings and duplicates: no other record of GSE1725 (grep over curation/records/ by GSE1725, Rieger, radiation toxicity); `radcure_head_neck_survival` is a radiotherapy outcome set of another kind. External collections: scikit-feature; TabOmics (arXiv 2611.15329); TabBioMed (arXiv 2611.23779, task #18, log loss, donor-grouped).
- Better data: none found (a quick look for public expression or genotype sets of radiotherapy toxicity; the large radiogenomics cohorts, REQUITE and RAPPER, are genotypes under access committees and were not checked further).
- Papers and pages: the PNAS paper (PMC404097); https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE1725.
- Metric: Rieger et al. report hits at no false positives ("predicted radiation toxicity in 9 of 14 patients with no false positives among 43 controls"), a nearest-shrunken-centroid call with no cost or threshold the clinic fixed (MET-6), so the fallback `log_loss` for the four classes, or `roc_auc` if the binary toxicity task is shipped (MET-8). Inputs: the donor id for the groups, shipped in GDS968's "individual" subsets.
- Risks for /add-dataset: `Too Small` (14 toxicity donors, about 3 per test fold; TP-5, TP-8); the target's timing (samples taken after the toxicity; SEL-7 applies only if the label could shape the cells, the paper argues not); the array normalisation to the mean of all arrays is across samples (LEAK-30, rebuild from the CEL files); the four classes vs the binary task (USE-8); the treatment rows of a donor kept together (LEAK-17).
- Priority: gap + (multiclass thin), use case + (the source names physicians and the treatment decision), source + (PNAS, GEO), shape 0 (57 donors), risk - (`Too Small`, label timing).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 29: "TabOmics: A Small, Open Tabular Foundation Model for Wide Omics Data" (https://arxiv.org/abs/2611.15329); item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- TOX_171: toxicology class; multiclass (4); 171 x 5,748; access: open; the paper's use: HDLSS (TabPFN-Wide selection of scikit-feature): stratified 3-fold CV x10, AUROC; TabOmics v2.5 x8 mean AUROC 0.943 over all 46 tasks (HDLSS: 6 wins / 5 losses vs TabPFN-3.5 x8); remarks: Provenance unclear in scikit-feature.
- TOX_171: multiclass (4 classes); 171 x 5748; domain transcriptomics. Retrospective four-group classification of healthy controls, skin-cancer controls, limited-radiation-toxicity controls, and acute-radiation-toxicity cases. The 171 gene-expression profiles represent 57 donors, each measured in donor-derived lymphoblastoid cells under mock, ultraviolet, and ionizing-radiation conditions (GEO GDS968/GSE1725; Rieger et al., PNAS 2004). Five donor-grouped outer folds; access: open; the paper's use: TabBioMed task #18: Five donor-grouped outer folds test every profile once; three donor-grouped inner folds select hyperparameters; primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Rieger et al. 2004 (GDS968/GSE1725): 171 profiles from 57 donors (3 conditions each); grouped by donor.
