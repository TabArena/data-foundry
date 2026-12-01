---
unique_name: sea_ad_neuropathology_donor_level
name: SEA-AD (Seattle Alzheimer's Disease Brain Cell Atlas), DREAM challenge data
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
- Many features
original_source: Website
year: '2024'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://portal.brain-map.org/explore/seattle-alzheimers-disease
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, USE-1, USE-2, SEL-3): Alzheimer's neuropathology of aged brain donors predicted from single-nucleus RNA-seq of the same post-mortem brains; the label is read at autopsy from the tissue the features come from, so no actor decides anything with the prediction, and the source's stated aim is understanding pathogenesis.
- Source: the Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD; Allen Institute, Kaiser Permanente ACT study, UW ADRC), Gabitto et al. 2024, "Integrated multimodal cell atlas of Alzheimer's disease", Nature Neuroscience (doi 10.1038/s41593-024-01774-5): middle temporal gyrus of "84 donors with varying AD pathologies" (33 male, 51 female, mean age at death 88), more than 1.2 million nuclei per region; the portal (brain-map.org/consortia/sea-ad/our-data) offers processed snRNA-seq of eleven regions and snATAC of ten (open on AWS; raw data controlled at the AD Knowledge Portal), MERFISH and Xenium, neuropathology images, post-mortem MRI volumetrics, Luminex Abeta and tau, quantitative neuropathology (Abeta, pTau, pTDP-43, alpha-synuclein, NeuN, IBA1, GFAP) and donor CERAD, ADNC, Braak and Thal. The SEA-AD DREAM Challenge (Sage Bionetworks, posted 28 Jul 2025, Synapse syn66496696) asks to "predict Alzheimer's neuropathological burden from single-cell transcriptomic data"; Lai et al. 2026 (bioRxiv) report 17 teams.
- Use case: none. The portal: the consortium "strives to gain a deep molecular and cellular understanding of the early pathogenesis of Alzheimer's disease"; the challenge page: "directly linking these insights to the disease's physical hallmarks remains a challenge". The neuropathology (ADNC, Braak, Thal, CERAD) is the autopsy reading of the donor's brain, and the snRNA-seq comes from that brain after death, so the prediction can only cross-check a label already settled (USE-1: "A label read from the same specimen the features measure, and settled before they are taken, leaves only a cross-check of a known label and fits no decision"). Collection: brain donors of a longitudinal community cohort; each donor sampled once, at death (dates not released); type Experimental Results (banked post-mortem tissue).
- Siblings and duplicates: none among `curation/records/` (searched SEA-AD, Seattle Alzheimer). Other dementia records (`dementia_prediction`, `adni_mci_to_alzheimers_conversion`) predict from living patients.
- Papers and pages: Gabitto et al. 2024; the DREAM challenge page; a Synapse thread on the challenge reports donor overlap ("even though perfect predictions were possible due to donor overlap") and top QWK scores of 1.0.
- Also against it, not decisive: 84 donors in the main cohort (`Too Small` territory, TP-5); the donor table would be ours to build from per-cell data.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- SEA-AD (Seattle Alzheimer's Disease Brain Cell Atlas), DREAM challenge data: SC2: neuropathology grade from donor single-cell summaries; ordinal; access: registration / challenge terms (unverified); the paper's use: Proposal only, no experiments: SC2 cohort used by the SEA-AD DREAM Challenge (model-to-data); remarks: Link from memory, not in proposal. Challenge found donor metadata shortcuts.
