---
unique_name: kitchener_water_main_breaks
name: City of Kitchener water mains and breaks
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Read Later'
- Panel Data
original_source: GOV Website
year: '2024'
collection_period: 1985-2023
domain: industry & manufacturing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.mdpi.com/2673-4591/69/1/13/htm
- '# City of Kitchener GeoHub (Water Mains, 16,157 features; Water Main Breaks)'
- https://open-kitchenergis.opendata.arcgis.com
- https://app2.kitchener.ca/appdocs/GISImages/GIS_Web_External/GIS_Metadata_Open_Data//Water_Mains.html
- https://app2.kitchener.ca/appdocs/GISImages/GIS_Web_External/GIS_Metadata_Open_Data//Water_Main_Breaks.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the City of Kitchener's water-main inventory (16,157 mains) with its break history (1985-2023) and ECCC weather, used by Concordia University for an open repository of break-prediction models with a time-based test on 2018-2023; a utility's renewal decision with a per-pipe break history to aggregate, though the weather is a city-wide lookup and the repository link was not found.
- Source: City of Kitchener open data (GeoHub: "Water Mains", "Water Main Breaks"; Open Government Licence - City of Kitchener) and Environment and Climate Change Canada climate data; task paper Boloukasli ahmadgourabi and Dziedzic, "Developing an Open Repository of Water Main Break Prediction Models in Kitchener", Eng. Proc. 69(1):13, 2024 (WDSA/CCWI 2024), CC BY 4.0. As published: Water Mains 16,157 features (WATMAINID, INSTALLATION_DATE, MATERIAL, PIPE_SIZE, STATUS active/abandoned, PRESSURE_ZONE, LINED and LINED_DATE, CRITICALITY, CONDITION_SCORE, FROZEN_SERVICES and other flags); Water Main Breaks: an inventory of all breaks (the metadata page lists no fields or count); pipes installed 1889-2023, breaks 1985-2023, weather 1973-2023. Task tables: the pipe x 5-year interval (entity the main, 16,157 rows as published, times the intervals) from the inventory; the break table joins one-to-many on the asset id (past breaks to count, the next interval's break as target); weather (min/max/mean temperature, rainfall per interval) is a lookup by interval shared by all pipes. 3 tables, non-trivial merge for breaks only.
- Use case: the utility ranks mains for renewal by their chance of breaking in the next interval (the paper's motivation); fit direct. Collection: pipe-intervals over a shared calendar, dated, the break known after the interval (fixed delay), pipes recur; the inventory is today's state (CONDITION_SCORE, LINED, STATUS read later); type `Panel Data`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the utility predicts later intervals for the same mains on a shared calendar ([PAN.when] → [PAN.units] → [PAN.calendar]); open: 5-year intervals give few windows ([ORDER.windows]); yearly intervals would give more. The paper's time-based split tests 2018-2023 (its random 80/20 split scores AUC-PR 0.79 but 0.47 on 2018-2023).
- Siblings and duplicates: `water_main_condition_assessment` (`TBD -> Yes`, eight utilities' condition grades, one table, another target, PROV-7). External collections: none found.
- Better data: none found in a quick look (the scout's search covered the task).
- Papers and pages: the Eng. Proc. paper (LightGBM and XGBoost, random and time-based splits); Kitchener GeoHub metadata pages.
- Metric: F1 and AUC-PR reported side by side, chosen for imbalance: one of several; fallback roc_auc / log_loss, or average precision from context (MET-5, MET-11); inputs none.
- Risks for /add-dataset: the inventory is read today, so abandoned or replaced mains and their earlier breaks may be missing or carried with today's attributes (`Selection Bias`, LEAK-10 for CONDITION_SCORE, CRITICALITY, LINED); the break layer's fields and its key to WATMAINID are not documented on the metadata page; the paper's GitHub repository URL is not in the paper and was not found. Licence/access: Open Government Licence - City of Kitchener (data), Open Government Licence - Canada (ECCC); open download through the GeoHub (REST/GeoJSON).
- Priority: gap 0, use case +, source + (city portal and a paper), shape + (16,157 mains over decades, temporal), risk - (survivorship of the inventory, undocumented break layer).
