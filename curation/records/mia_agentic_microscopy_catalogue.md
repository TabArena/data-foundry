---
unique_name: mia_agentic_microscopy_catalogue
name: 'mia-agentic-search (AI-HHMI): agentic catalogue of open microscopy datasets'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Image
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- Expanding Science Catalogue
original_source: Github
collection_period: Unknown
domain: biology & life sciences
original_data_state: Other
source_links:
- https://github.com/AI-HHMI/mia-agentic-search
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Image`, `Wrong Domain / Source Modality`, SEL-12): the repository is an agent-harvested catalogue of microscopy image datasets (one YAML record per image dataset), not a dataset; the data it points to are images, where vision models are the tool.
- Source: AI-HHMI, GitHub AI-HHMI/mia-agentic-search ("Agentic Harvesting of Open-Source Microscopy Data"), with a dashboard at ai-hhmi.github.io/mia-agentic-search; no paper, no licence file seen. As published: YAML records per dataset (`datasets/<dimensionality>/<modality>/<id>.yaml`) with size, shapes, dtypes, labels, voxel size and download links; the files are converted to OME-Zarr.
- Why out: README: "AI agents find usable microscopy training datasets, inspect their files, and propose each one as a pull request. The repo is the catalog". The records describe image datasets (EMPIAR, BioImage Archive, IDR, Zenodo), and the catalogue itself has no target (SEL-12, SEL-3). The curator's note filed it under "SEM labelling"; no single SEM dataset is named on the landing page, so a tabular SEM set, if one was meant, would be its own record.
- Siblings and duplicates: none (grep microscopy, HHMI, SEM). External collections: none.
- Metric: none (a catalogue).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- mia-agentic-search (AI-HHMI): agentic catalogue of open microscopy datasets: note group: 'SEM labelling'; the repository is a catalogue of microscopy datasets (YAML records), not a dataset itself; no SEM set visible on the landing page; access: open (catalogue; licences per dataset); the paper's use: listed in the curator's note (no paper use); remarks: Images, not tables; a catalogue of image datasets. Which SEM dataset the note means is unclear.
