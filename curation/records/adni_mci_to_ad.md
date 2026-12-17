---
unique_name: adni_mci_to_ad
name: ADNI (MCI to Alzheimer's conversion)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- AI-Filled (Verify)
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://adni.loni.usc.edu/data-samples/access-data/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `No` (`Duplicate`, PROV-6): MCI-to-AD conversion on ADNI is a cut of the task `tadpole` already holds on the same cohort.
- Source: Alzheimer's Disease Neuroimaging Initiative (ADNI-1/GO/2/3, LONI IDA, data use agreement and application, no redistribution); ADNIMERGE already ships the visits as one merged table.
- Siblings and duplicates: `tadpole` (TBD -> 2nd Tier) trains on "historical data from the Alzheimer's Disease Neuroimaging Initiative (ADNI) study" and forecasts each participant's future "clinical diagnosis" (CN, MCI, AD) (https://arxiv.org/abs/1805.03909); MCI-to-AD conversion is the MCI slice of that target. Precedent: `nacc_mci_progression` was rejected the same way as a cut of `nacc_uds_dementia_conversion`, which is also the better data for this task.
- For the curator: the binary MCI-to-AD framing and ADNI3/4's raw tables as a newer release of `tadpole`'s source belong in `tadpole`'s notes.
- Reject check (2026-12-17): stands; the ADNI access page returned 404 and the TADPOLE data page 403 to an automated read.
