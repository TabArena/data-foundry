---
unique_name: ferc_form1_utility_plant_fuel_cost_outlier
name: 'FERC Form 1 via PUDL: steam plants, fuel, purchased power, plant in service, expenses'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://docs.catalyst.coop/pudl/en/latest/data_dictionaries/pudl_db.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: Catalyst Cooperative's PUDL cleans FERC Form 1 into 27 `core_ferc1__*` tables (steam plants, plant fuel, purchased power, plant in service, operating expenses, balance sheet, transmission lines); the proposed target, a plant's fuel cost per MMBtu or its gap to a peer median, is a reported accounting value on the same row as the cost per unit and heat content it is computed from, and "above the peer median" is our rule with no actor named.
- Source: FERC Form 1, Annual Report of Major Electric Utilities (first publication, FERC; DBF 1994-2020, XBRL 2021 on), cleaned by Catalyst Cooperative's PUDL (data dictionary read 2026-12-17): 27 core and 31 output ferc1 tables. `core_ferc1__yearly_steam_plants_fuel_sched402`: "Annual time series of fuel cost and quantity for steam plants with a capacity of 25+ MW, internal combustion and gas-turbine plants of 10+ MW, and all nuclear plants", most recent 2025, "This table has no primary key", columns `fuel_consumed_units`, `fuel_cost_per_mmbtu`, `fuel_cost_per_unit_burned`, `fuel_cost_per_unit_delivered`, `fuel_mmbtu_per_unit`, `fuel_type_code_pudl` ("inferred from a free-form string field"), `plant_name_ferc1` ("a freeform string, not guaranteed to be consistent across references to the same plant"). Tables the task needs: steam plants (entity per plant-year, sched402) 1:n fuel rows, n:1 utility (identification), utility-level plant in service (sched204), purchased power (sched326), operating expenses (sched320), plus the plant's earlier years (PUDL's inferred `plant_id_ferc1`): about 5 of 27 tables, the fuel rows and plant history one-to-many, the utility schedules lookups at utility level. Entity: plant-year of about 200 investor-owned utilities (plant count unverified).
- Use case: state utility commissions review the prudence of fuel costs passed to ratepayers (the scout's reading); no commission or FERC page names a prediction. Fit: a reading. Collection: annual reports per utility, plants matched across years by PUDL's own inference; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same plants, [PAN.calendar] shared report years; open: the use case, and whether year-wide fuel price shocks leave windows informative.
- Siblings and duplicates: `eia860_923_generator_retirement` (`TBD -> 2nd Tier`, 2) and `pudl_eia861_utility_saidi_up` (`TBD -> 2nd Tier`, 2) are other PUDL/EIA tasks; EIA-923 `fuel_receipts_costs` carries delivered fuel cost per MMBtu by plant and supplier with far wider coverage (all plants, monthly), which is the better data for a fuel-cost task if one is wanted. No other FERC Form 1 record.
- Papers and pages: PUDL data dictionary and its FERC Form 1 notes; FERC Form 1 page.
- Metric: none found, so the fallback (`rmse` on the regression target, or `roc_auc` on the outlier flag) (MET-1).
- Risks for /add-dataset: `fuel_cost_per_mmbtu` = `fuel_cost_per_unit_burned` / `fuel_mmbtu_per_unit` on the same row (circular, TP-2): those must go, leaving fuel type, year and region, which largely set the market price; the outlier flag is ours; plant identity across years is inferred by PUDL (state it); free-form plant names and unlabelled total rows. Licence/access: FERC data public domain; PUDL data CC-BY 4.0, open Parquet on a public S3 bucket, scripted.
- Priority: gap 0, use case 0 (a reading), source + (PUDL's documented tables from FERC filings), shape + (decades of plant-years, mixed types), risk - (circular target, rule-made outlier label).
