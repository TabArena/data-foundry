---
unique_name: atm_missense_function_scores
name: DeepATM ATM saturation-editing function scores
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2025'
domain: biology & life sciences
problem_type: Regression
source_links:
- https://github.com/yumin-c/DeepATM
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/lee_functional_2025
- https://doi.org/10.1016/j.cell.2025.05.046
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: measured olaparib-fitness function scores of ATM single-nucleotide variants from a saturation prime-editing screen (Lee et al., Cell 2025), with 16 published variant-effect scores per variant in the authors' release: a real meta-predictor regression on one gene; whether the table beats the best single score (AlphaMissense) or a sequence model is the open SEL-12 and TP-4 question that retired `brca1_variant_effect_evo2`.
- Source: Lee et al., "Functional assessment of all ATM SNVs using prime editing and deep learning", Cell 188(18):5081-5099 (2025; online 2025-06-27; doi 10.1016/j.cell.2025.05.046): 23,092 of the 27,513 possible ATM SNVs measured for cell fitness under olaparib, and DeepATM trained to score the other 4,421 (PubMed 40580951). The authors' public release github.com/yumin-c/DeepATM (created 2025-05-03, no licence file) holds data/train_strict_240918.csv (3.4 MB), train_strict_syn_240918.csv and train_non_240918.csv with aa_position, mutated_amino_acid, HGVSc/HGVSp, Exon, 16 scores (SIFT, FATHMM, MutationTaster, LRT, DANN, PolyPhen2 HVAR, PROVEAN, REVEL, CADD phred, GERP++, ESM1b, EVE, AlphaMissense, phyloP100way, BoostDM, SpliceAI) and the targets FC_m_ola (the function score), tanh_score and asinh_score (header previewed). The automatic-baselines build counts 22,646 observations: 16,275 missense, 5,188 in the synonymous class, 1,183 nonsense.
- Use case: the paper's: score the ATM variants the screen could not measure (4,421 by DeepATM) and use the scores for cancer risk and prognosis (abstract); a clinical-genetics lab or variant database scoring an unmeasured ATM variant; fit direct for unmeasured variants of this gene. Collection: one designed screen, no time dimension; the target measured for the variant the features describe; type `Experimental Results`.
- Split: leaf [L-EXP.random] (Random · `Timeless`) or [L-EXP.item] (grouped by variant): [EXP.meets] a new variant of the gene the data contains → [EXP.repeated]: the automatic-baselines audit finds 1,300-1,390 training rows per fold in duplicate-input groups and one identical input pair with different labels across folds; open: repeat measurements of one variant (group them) or distinct SNVs with the same protein change (group by protein change, LEAK-17), and whether the use case's unmeasured variants sit at positions with measured neighbours (else a position group).
- Siblings and duplicates: `brca1_variant_effect_evo2` (`No`, `Wrong Domain / Source Modality`, SEL-12: an Evo 2 model never trained on Findlay's BRCA1 table beat the best honest tabular model on it); this record ships 16 published predictor scores as inputs, sequence-model outputs among them, so the comparison may come out differently; no other ATM record. External collections: automatic-baselines (task lee_functional_2025, arXiv 2610.40700).
- Better data: none found (a quick look only: the paper and its release; MaveDB and ProteinGym hold screens of other genes, each its own task).
- Papers and pages: Lee et al. 2025 (the data); Lee's 2025 Yonsei PhD thesis on the same screen; automatic-baselines (DeepATM 0.61, random forest 0.55).
- Metric: Pearson r between predicted and measured raw function score on the missense variants, the median over the authors' five folds (STAR Methods, "Performance evaluation", as the automatic-baselines README reads it; Figure S7A ranks DeepATM 0.61, a Transformer about 0.56 and random forest 0.55): the paper's one ranking criterion (MET-5), Spearman secondary; to confirm in the paper; inputs none.
- Risks for /add-dataset: (1) SEL-12 and TP-4: the table against AlphaMissense (or EVE, ESM1b) alone and against a zero-shot sequence model, as measured for brca1; (2) predictor scores trained on labels that may include this gene's ClinVar classes or functional data (REVEL, MutationTaster, BoostDM; LEAK-10): check each score's training set and date; (3) tanh_score and asinh_score are transforms of the target (drop); HGVS strings and Exon are identifiers (keep the position); (4) whether the synonymous and nonsense rows are training controls or scored rows (USE-5); (5) no licence file in the release (a note, not a reject).
- Priority: gap 0 (biology & life sciences and regression are not thin), use case + (the paper scores the unmeasured variants of this gene for variant interpretation), source + (Cell paper and the authors' release), shape + (about 16,000 missense rows, 18 numeric and categorical inputs), risk - (the sequence-model question that retired brca1, and predictor scores whose training labels may overlap).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- DeepATM ATM saturation-editing function scores: Experimental function score of ATM variants from position, amino acid and 16 precomputed variant-effect scores (SIFT, PolyPhen2, CADD, REVEL, ESM1b, EVE, AlphaMissense, ...); regression; 22,646 variants (16,275 missense); access: open; the paper's use: lee_functional_2025: author 5-fold CV (seed 42); Pearson on missense; DL 0.61; related records: `brca1_variant_effect_evo2` ('No'); remarks: Genuinely tabular (score columns); one gene; check that predictor scores were not trained on these labels.
