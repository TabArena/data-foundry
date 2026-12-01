---
unique_name: encode_re2g_enhancer_gene_crispri
name: ENCODE-rE2G CRISPRi enhancer-gene training set (ENCSR998YDI)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
original_source: Other
year: '2023'
collection_period: Unknown
domain: biology & life sciences
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.encodeproject.org/annotations/ENCSR998YDI/
- https://github.com/EngreitzLab/CRISPR_comparison
- https://www.encodeproject.org/files/ENCFF968BZL/@@download/ENCFF968BZL.tsv
- https://doi.org/10.1101/2023.11.09.563812
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 10,412 CRISPRi-tested element-gene pairs in K562 with a significant-effect label, a real benchmark of enhancer-gene linking models, but the release holds only the screen results; the features (DNase, H3K27ac, Hi-C contact, distance) must be built from genome-wide tracks.
- Source: ENCODE annotation ENCSR998YDI (Engreitz lab, Stanford; released 2023-09-12), "Combined CRISPR dataset created from harmonizing data from Nasser et al., 2021, Gasperini et al., 2019 and Schraivogel et al., 2020"; one file, ENCFF968BZL.tsv (3.3 MB, downloaded as a preview): 10,412 rows x 28 columns (element and TSS coordinates, gene, `EffectSize`, `Significant`, p-values, power at several effect sizes, `ValidConnection`, the source dataset). Used to train and benchmark ENCODE-rE2G: Gschwind et al., "An encyclopedia of enhancer-gene regulatory interactions in the human genome" (bioRxiv 2023, https://doi.org/10.1101/2023.11.09.563812; Nature 2026 per a search result, not read).
- Use case: a geneticist prioritises which gene a non-coding element or GWAS variant regulates before an experiment; the target is the outcome of a CRISPRi screen (an experimental measurement). Fit approximate (research prioritisation, no single decision named); collection: designed perturbation screens, no time; elements and genes recur across pairs; type Experimental Results.
- Split: leaf L-EXP.kind (Grouped · `UnseenGroup`, the chromosome) because the model meets elements of a genome region it has not seen [EXP.meets] and the data computes the chromosome [EXP.kind-key]; open: whether the use case is rather another cell type (the held-out screens in five cell types: Place step), and whether element or gene should key the groups instead.
- Siblings and duplicates: none for CRISPRi enhancer screens (`coda_mpra_k562_hepg2_sknsh`, `promoter_fragment_mpra_activity` are reporter-assay activity tasks, different targets). External collections: the CRISPR_comparison benchmark (GitHub) and the ENCODE-rE2G paper.
- Better data: none found beyond the 4,378 held-out pairs the extraction names (eight screens, five cell types, from the same group); quick look at the ENCODE portal and the paper's abstract.
- Papers and pages: Fulco et al. 2019 / Nasser et al. 2021 (ABC model), Gasperini et al. 2019, Schraivogel et al. 2020 (the screens); the ENCODE-rE2G preprint.
- Metric: the CRISPR_comparison workflow scores predictors by precision-recall curves (README); the extraction quotes AUPRC (ENCODE-rE2G 0.66 to 0.74, ABC 0.56 to 0.61) and the paper's precision at 70% recall, not read here; whether one is the deliberate criterion is open (MET-5); AUPRC needs no extra inputs.
- Risks for /add-dataset: the features are not in the release: building them means the ABC/ENCODE-rE2G pipeline over K562 DNase, H3K27ac and Hi-C (heavy joins, `Needs extensive data wrangling`); `Significant` depends on the screen's power (`PowerAtEffectSize25`), so underpowered negatives are uncertain labels (USE-5); distance to the TSS alone is a strong baseline (TP-4 to check); the ENCODE-rE2G feature table may be published elsewhere (IGVF or Synapse; not checked).
- Priority: gap 0 (biology, binary not thin), use case 0 (approximate), source + (ENCODE, papers), shape + (10,412 pairs, grouped by element and gene), risk - (features to build).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- ENCODE-rE2G CRISPRi enhancer-gene training set (ENCSR998YDI): Task CH1: CRISPRi-confirmed regulatory effect per element-gene pair from DNase/ATAC, H3K27ac, Hi-C contact, distance; binary, 4.5% positives; 10,356 pairs (471 pos, K562) + 4,378 held-out pairs (190 pos, 8 screens, 5 cell types); tens of features; access: open (ENCODE, unrestricted); the paper's use: Proposal only, no experiments: proposed first-release task; hold-one-chromosome-out in K562 then other cell types; AUPRC (ENCODE-rE2G LR 0.66, extended 0.74, ABC 0.56-0.61); remarks: Rows share elements and genes (grouped); distance confounding. Features already built.
