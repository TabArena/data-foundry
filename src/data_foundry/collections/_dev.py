"""Development collections of TabArena v0.2: small sets of format-2 containers that cover its edge cases.

``TabArena-v0.2-dev-tiny`` (16 datasets) is for CI; ``TabArena-v0.2-dev`` (193) holds every dataset of the dev
registry. Each covers split regimes, metrics, weights, special features and row budgets (the catalog of the hub repo,
``catalog/datasets.parquet``, says which dataset has which). Every dataset is read from the private hub repo
:data:`TABARENA_V0PT2_DEV_REPO` at the commit :data:`TABARENA_V0PT2_DEV_REVISION`, or from the mirror that
``$DATA_FOUNDRY_DEV_REPO`` names (:func:`dev_hub_source`). A dataset named in
:data:`TABARENA_V0PT2_DEV_LOCAL_ONLY` would load from the local warehouse ``$DATA_FOUNDRY_WAREHOUSE`` names instead
(no default: an unset variable is an error, so a dev run never reads a working copy's warehouse by accident), and
``get_dev_collection(name, hub_only=True)`` leaves such datasets out, for a run without that warehouse. The set is
empty: the repo is a private backup of the dev registry and holds every dataset.

They are not official collections: :func:`get_dev_collection` returns them, :func:`get_collection` does not.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from data_foundry.collections._core import CollectionEntry, DatasetCollection
from data_foundry.collections._registry import TABARENA_V0PT2_ROW_BUDGET
from data_foundry.collections._sources import DataSource, EntryRoutedSource, HubLayoutSource, LocalWarehouseSource
from data_foundry.schema import DATA_FOUNDRY_WAREHOUSE_ENV

TABARENA_V0PT2_DEV_REPO = "LennartPurucker/TabArena-v0.2-dev"
"""The private Hub dataset repo of the dev registry, in the v0.2 layout (``data/<name>/``)."""

DEV_REPO_ENV = "DATA_FOUNDRY_DEV_REPO"
"""The environment variable that names another Hub repo to read the dev registry from, a mirror, as ``<org>/<name>``
(at :data:`TABARENA_V0PT2_DEV_REVISION`) or ``<org>/<name>@<commit>`` (a mirror whose history differs). Every file is
still checked against the sha256 in its ``container.json`` and every container against the pinned uuid, so a mirror
can only serve the pinned builds."""

TABARENA_V0PT2_DEV_TAG = "2026.12.0-rc8"
"""The release tag of the hub repo at :data:`TABARENA_V0PT2_DEV_REVISION`, for people; the code reads the commit."""

TABARENA_V0PT2_DEV_REVISION = "753a07858b07587c12601e3c724ec833d79f7ef4"
"""The commit the hub entries are read from (the one :data:`TABARENA_V0PT2_DEV_TAG` names); update it together with
the tag and the entries."""

TABARENA_V0PT2_DEV_TINY_PATHS = (
    "credit_g/01a2727e-0d53-7cca-8bd0-a741625d6c4c",
    "qsar_aquatic_toxicity/01a27285-425f-7b2d-a9c3-5200532ff431",
    "musk/01a27284-090f-721c-92ea-f9ad8e3e936b",
    "micro_mass/01a27283-eb81-76ea-864f-b9c5af46d60b",
    "fremtpl2/01a272b4-6f1c-7cc2-8ffa-91cafca51756",
    "boreal_postfire_lichen_biomass/01a2727d-d559-7cad-8aa7-1312a10bd067",
    "sat11_hand_algo_runtime/01a27285-fc5e-7a05-a526-90f667feaac4",
    "wine_world_cost/01a27286-93a5-70f9-98e7-cf94a6d29438",
    "predict_students_dropout_and_academic_success/01a27284-cd53-7d59-961a-d46334f5a7ce",
    "5g_energy_consumption/01a2727d-a396-7b2a-a602-0adb0536e72e",
    "pkdd_15_taxi_trip_time_prediction_ii_1m/01a27284-e293-7cf9-86e9-d212afb6d3f8",
    "heart_disease/01a2727f-dd37-7a92-b6f5-ca4cdd1f1a98",
    "coffee_rating_prediction/01a2727d-e484-7ff5-9c99-0c3d5d556b1d",
    "house_sales/01a27280-68ba-752a-b746-8e495cbff833",
    "garments_worker_productivity/01a2727f-bee5-711c-85d3-fc14b1ab85a5",
    "mercedes_benz_greener_manufacturing/01a27283-bea3-718f-af98-f82c4085893c",
)
"""The CI subset, as ``<name>/<uuid>``."""

TABARENA_V0PT2_DEV_PATHS = (
    *TABARENA_V0PT2_DEV_TINY_PATHS,
    "2024_lusaka_mobility_prediction_hackathon/01a2727d-93da-748b-b46b-b21595e5d368",
    "2_month_survival_rate_prediction/01a2727d-9491-7b80-8a5e-5db7cfd2708e",
    "account_debt_south_africa/01a2727d-9bcb-701d-9dd9-7e982f9a0f7b",
    "acquire_valued_shoppers_challenge/01a2727d-94c8-7fd4-a073-14c5329e2e98",
    "aeolus_rebuilt_1m/01a2727e-8d6e-71a8-8bd3-4b3dddf51fdd",
    "african_credit_scoring_challenge/01a2727d-9362-727a-9820-e795e314efd9",
    "airfoil_self_noise/01a2727d-9b38-7617-89e0-2df74d970a39",
    "airqo_low_cost_air_quality_monitor_calibration_challenge/01a2727d-9325-7610-92ca-d4ec19168e64",
    "alfa_battle_2_0_task_2/01a2727d-c950-7f90-938a-b436f5718240",
    "allstate_claim_prediction_challenge_1m/01a2727e-8958-7fad-b27b-401200aeee7d",
    "allstate_claims_severity/01a2727d-a385-7990-8bb8-eae4d711135f",
    "amazon_employee_access/01a2727d-9b58-71e3-984b-e6849698ad46",
    "american_companies_bankruptcy/01a272c1-13a1-7f47-b75b-d0baf9eec32d",
    "ames_housing/01a2727d-92ec-7195-8067-0390f3cd73c3",
    "amex_non_iid_1m/01a2727e-5ba1-7fa1-a3e4-cce69d12508b",
    "anes_voting_2026/01a2727d-d2fa-7a83-868a-544a3616e688",
    "apistox/01a2727d-a635-702e-a33e-033a550a2dcf",
    "aps_failure/01a2727d-b5b3-7e8b-900a-c1cb275f3b3d",
    "aquatic_toxicity_lunghini_consensus/01a2727d-b071-740b-94f3-489696b645dc",
    "ashrae_great_energy_predictor_iii_1m/01a27280-b17c-76fb-bf48-a6778bc4a185",
    "asp_potassco_classification/01a2727d-abb1-7504-b29e-ec31eb1a3dc3",
    "astrazeneca_chembl_logd74/01a2727d-b779-7101-bd1b-2a073a560059",
    "australian_vehicle_insurance_2004_2005/01a2727d-aeb5-7927-89e9-02e9ae9c2408",
    "bad_customer_detection/01a2727d-b493-7086-aea1-f375b230627a",
    "bank_marketing/01a2727d-b31b-7293-a0f7-062a384e170a",
    "bcsc_risk_estimation/01a27692-fa64-7e5d-9f83-21ce4a147b03",
    "bemtpl97/01a2727d-c06f-77d0-85c1-6e8a65a7dda5",
    "bias_correction_r_bias_correction_r_2/01a2727d-ba29-7fc5-b4e0-50f460dbc386",
    "biogeographical_ancestry_prediction/01a2727d-d7fc-7d18-b719-e199f2bf5bc4",
    "bioresponse/01a2727d-c2b8-7dd8-afb1-2f37145d1832",
    "blood_transfusion/01a2727d-c0d8-7c8c-9afb-acc17c217f60",
    "brazilian_ecommerce/01a2727d-cce9-7793-b4e1-4b83220d1153",
    "california_house_prices_2020/01a2727d-e3dc-7d3a-a92a-7b1d9343f3e7",
    "caracas_cervical_cancer/01a2727d-cc10-7618-b1b7-48e33263abf7",
    "cardiotocography/01a2727d-cc9e-7b6f-b74d-793c2432b510",
    "chicago_traffic_crashes/01a2727f-604a-77a5-8d03-bfaeeb1063dc",
    "chromophore_optical_properties_db/01a272dc-5c9b-7eee-b2b1-756f68fda373",
    "churn_telco_south_asia/01a2727d-e0f0-7819-9a5e-dc185226b4b8",
    "cirrhosis_patient_survival_prediction/01a2727d-e2c8-7fad-a6ff-39e9d99091c5",
    "climate_model_weather_forecasting_1m/01a2727e-fbfb-7163-baff-33b7fecf01a6",
    "coil_2000/01a2727d-eaf3-79ca-86a8-836b40607bf0",
    "college_scorecard/01a2727e-2233-7f62-ae7e-882d8c2a2e3a",
    "concrete_compressive_strength/01a2727d-efd8-70ca-9082-0ac8c4011f93",
    "consumer_complaints_1m/01a2727f-b242-725f-8a9a-725c92e93a85",
    "cooking_time_1m/01a2727f-dc93-736e-afa5-50fa51c9810c",
    "covertype/01a2727e-0abe-7c6e-b283-5316c01b73c5",
    "craigslist_used_vehicles_f150/01a2727e-0f60-78b2-882c-b65a71394c6a",
    "credit_approval/01a2727d-ffd1-7f15-9311-5a664809c0e8",
    "credit_card_clients_default/01a2727e-070c-724b-957c-6a1197f9c26f",
    "danish_ed_triage_30day_mortality/01a27692-e3bc-74cf-92f2-19d66a5ec6a0",
    "deafness_gene_carrier_hearing_loss/01a2727e-20b7-7f3e-9c46-2cd513e79516",
    "delivery_eta_1m/01a27281-56dd-7e61-9b54-ff89fefc104e",
    "dementia_prediction/01a2727e-258c-7621-8374-78e47e788fce",
    "diabetes_130_us/01a2727e-27d8-7883-acdb-b5f461394ad8",
    "diabetes_3/01a2727e-2f36-7caf-b70e-169cc650991c",
    "diamonds/01a2727f-a8e6-75a8-ab94-45db84df4b8f",
    "differentiated_thyroid_cancer_recurrence/01a2727e-3bf8-7c50-83d2-3b858123b2e4",
    "distribution_transformers_at_cauca_department/01a2727e-43f8-7f3f-b048-01094fab29dd",
    "drug_induced_autoimmunity_prediction/01a2727e-4c0e-7bde-a39c-430f3060ab63",
    "duolingo_spaced_repetition_recall_1m/01a272c1-af6e-7f13-9752-3629fcf542dc",
    "early_learning_predictors/01a2727e-5cbf-7f81-a8e0-f651ef4f40d9",
    "ecoli_proteins/01a2727e-50a6-7662-aca1-47f2b73f29b4",
    "economic_well_being_prediction_challenge/01a2742e-fbf3-707f-a8bc-40ff7e7f7ea6",
    "ed_uti_urine_culture_prediction/01a272c1-1ecd-7a1c-8ee7-43f2b2d7e5a3",
    "electric_motor_temperature_prediction/01a2727e-8c70-75b1-abe9-2dda95863715",
    "emscad/01a2727e-6976-7072-9a24-6e04219b47b1",
    "eryhemato_squamous_disease/01a2727e-7edb-76e1-96f2-46d19aea8dcc",
    "expresso_churn_prediction_1m/01a2727e-a1f0-709c-941d-caaca505bf43",
    "fiat_500/01a2727e-8b88-777d-a511-288420660dc5",
    "force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition/"
    "01a2727e-b86e-7cef-a1b0-8e5ebfb0d52b",
    "forensic_glass_identification/01a2727f-3b59-793f-b54f-4b2bca2c6ad9",
    "framingham_heart_study_fhs/01a2727f-4771-7a0c-9e8d-11dcebd70cd0",
    "fraud_detection_in_electricity_and_gas_consumption_1m/01a2727f-b948-7cfe-80e2-d410a1fdeaf3",
    "frempl_french_motor_personal_line/01a2727f-9aba-7aaf-aafe-7353ca500147",
    "fugaku_hpc_job_failure_1m/01a2728f-7762-7cb7-a934-e35aee6d4319",
    "g_research_crypto_forecasting_1m/01a27281-4cbf-7741-be02-ecb388030153",
    "ga_merchandise_store_sessions/01a27692-f6d8-7a98-823f-5360ce71b7d9",
    "gallstone_disease/01a2727f-a9b8-7792-9449-f453608c82e3",
    "genomic_prediction_soy_yield/01a272c1-27e3-70ca-9b5d-424bb31f0114",
    "geoai_ground_level_no2_estimation_challenge/01a27693-2031-71b2-b7d6-c19b9054fccf",
    "give_me_some_credit/01a2727f-ca2d-7a23-a5df-5c46979e512c",
    "gossis_icu_hospital_mortality/01a2727f-d43c-7b2c-836b-d29c99d616c8",
    "gse40279_methylation_age/01a2742f-09e3-732a-8843-cfd624d000f5",
    "gusto_i_mi_mortality/01a272c1-27cb-713c-9129-2308ae441750",
    "heart_failure_followup_survival/01a2727f-e511-7a6a-b171-6ff909e6e03b",
    "heloc/01a2727f-ec5e-7d20-8693-a08f7839b6c1",
    "hepatitis_c_prediction/01a2727f-f255-776f-a6f1-45379193f6c9",
    "hepatitis_survival_prediction/01a2727f-f8cc-75aa-8e04-d6eb5f065ff1",
    "home_credit_default_risk/01a27282-5c6d-722b-bff3-6c494909ab06",
    "home_credit_default_stability_1m/01a27281-6a2f-796b-93d8-091aff95f587",
    "homesite_quote_conversion/01a27280-2910-78ed-bb7c-acad8272be38",
    "horse_colic_survival/01a27280-3d53-7d91-a7e6-243ab7716532",
    "hotel_booking_demand/01a27280-4c64-723c-8bf9-ba0b5baa839f",
    "houses/01a27280-9947-7fe5-a0ee-b55988a5ae04",
    "hr_analytics/01a27280-9922-72ee-bc45-d95b4b001c33",
    "huesken_sirna_efficacy/01a27280-ac3b-7da1-ac1a-1590b5459cd0",
    "huntprohibited_1m/01a27281-fc48-72d9-a346-330c2cc50c4b",
    "ieee_fraud_detection/01a27280-eced-79dd-bc61-bad4430eed07",
    "immoscout_german_house_prices/01a27281-9086-7822-9b0f-967e366e16bf",
    "in_vehicle_coupon_recommendation/01a27281-9f19-7432-987d-8b9c52d2276d",
    "indian_liver_patient_dataset/01a27281-acec-734b-86b9-3091f75fc10f",
    "infrared_thermography_temperature/01a27281-b402-73cf-8bc7-787fd24306a2",
    "international_stroke_trial_outcome/01a272c1-2819-7e64-add9-a7083489399c",
    "jm1/01a27281-cc32-7f5c-9b1d-7c132391fefa",
    "kdd_cup_09_appetency/01a27283-35b8-7995-ae13-e79a24eea3b1",
    "kick/01a27281-e3c6-7c1c-be0f-fed12649977a",
    "kickstarter/01a27282-8511-77e7-b5c9-16d99740d403",
    "labour_inspection_compliance/01a27282-3b68-7daf-ae20-33eb954642c2",
    "lending_club/01a27282-9b1f-7e27-ae9e-979d89f444ce",
    "liberty_mutual_fire_peril_loss_cost/01a27283-50e4-72ed-969c-05b4bbc26357",
    "ljubljana_primary_tumor/01a27282-b9c1-72d1-aba9-e4799ec88103",
    "loan_default_prediction_imperial_college/01a27283-5511-777d-b02a-9f4406254026",
    "lt_vehicle_loan_default_prediction/01a27282-d821-7894-8e68-160b48868a97",
    "lung_adenocarcinoma_metastasis/01a27283-05f7-7274-86ee-f0213a9142f5",
    "lung_cancer_epithelial_genexp/01a27282-ff32-7ec0-811e-cd1c201300f9",
    "maize_nam_flowering_time/01a27283-1d2a-73b1-99a3-762f59351006",
    "maps_router_eta_1m/01a2728b-2c6d-76c4-b851-1bf784570aac",
    "medical_facility_operational_data/01a27283-7b9a-746a-94c6-85bfeedf6160",
    "meituan_food_delivery_time/01a27283-88be-7b2a-8600-3388d30d863c",
    "melbourne_housing_market/01a27283-a24d-70fa-a2ed-331c46fee700",
    "mercari_price_suggestion/01a27283-f239-76d0-84f7-68ae5c33cc28",
    "miami_housing/01a27283-d36b-73ac-bf51-cdef02a0e30c",
    "mobile_churn/01a27284-2ba7-70ef-95d9-94727e092eae",
    "mortgage/01a27284-090e-72c4-8d4f-c9c0772f42e3",
    "nci_aids_antiviral_screen/01a27284-546c-7e14-bc05-5b4a36611a50",
    "nhamcs_ed_death_after_triage/01a272c1-247d-7d0a-a53d-6df3fc66db81",
    "nhanes_dxa_body_fat/01a27284-25fc-7588-8e00-5daf476953b0",
    "noaa_afsc_bottom_trawl_survey_cpue/01a27284-3edc-7f51-a1df-a2d51405f7f8",
    "noaa_storm_events_damage/01a27284-8cf8-77dc-b5e9-0190021b986f",
    "numerai28_6/01a27284-3fe3-7513-968b-286b78681ec8",
    "numerai_v5_2_1m/01a27289-db12-7b84-a8ef-a29246c22614",
    "nyc_taxi_trip_duration_1m/01a272fd-9d81-7377-8c2a-97cb007ba9c1",
    "onlinenewspopularity/01a27284-4bb2-70ed-9149-e09ff55e7740",
    "open_soil_spectral_library/01a27284-d2e1-74ce-8497-c5eb80e0c641",
    "otto_group_product_classification_challenge/01a27284-8190-7c69-afba-513f49c0b41c",
    "pancreatic_cancer_mouse_detection/01a27284-beaf-7acc-9514-4c027c8ef3c2",
    "papyrus_bioactivity/01a27284-daf0-7d8e-872a-0b0ead96e069",
    "perth_house_prices/01a27284-b04a-7d4c-8a81-a1a5e06a7e6a",
    "pheochromocytoma_paraganglioma_metastasis/01a27284-c61e-7ae5-b775-9123e9b78c23",
    "phreshphish_phishing_pages/01a272cd-231a-74b0-9283-0efbef6894b2",
    "pips2_clinician_survival_predictions/01a272c1-2782-7350-ba56-be16c7bff725",
    "porto_seguro/01a27284-f4bd-7b55-8189-ac956b03fb4b",
    "pricing_game_2016_french_fleet/01a27284-f322-747e-b971-ace1fcbed99f",
    "pricing_game_2017_french_mtpl/01a27289-b3a7-7fe3-a596-35971019f95b",
    "protein_model_quality_rf_pcp/01a27285-1dc4-701e-8d3b-0254d1d247e1",
    "pva_revenue_prediction_kddcup98/01a27285-7a19-78ff-8cb9-f285e35bf151",
    "qsar_bioconcentration/01a27285-450f-7317-a399-c6eb3b236fe8",
    "qsar_oral_toxicity/01a27285-66b0-7512-85c1-aa400f3d9d3b",
    "qsar_tid_11/01a27285-58f9-7210-913b-1392c3b3025a",
    "rain_in_australia/01a27285-62b3-7d93-8c88-cce343630053",
    "ready_biodegradability_huang_zhang/01a272c1-4429-7d28-8a64-6fe8a76664d8",
    "regensburg_pediatric_appendicitis/01a27285-7ff0-7380-a983-a33c127aa4af",
    "rosbank1/01a27286-5a1f-7ab0-be24-4a95189958b6",
    "rossmann_store_sales/01a27285-9bf2-7dd2-97ea-bbdef805a01f",
    "santander_customer_satisfaction/01a27285-d01a-7981-90c6-4f63cfd12be6",
    "santander_transaction_value/01a27286-3baa-752e-9ec7-c33947e62914",
    "sarcoma/01a27285-f4c3-7a38-95f8-897368f45be3",
    "sberbank_housing_market_forecasting/01a27286-0186-7607-8bea-e4122d0f450c",
    "sdss_dr17_star_galaxy_quasar_1m/01a2743c-94e1-717e-8a4a-093ceab5b66e",
    "seismic_bumps/01a27286-05d3-7fa7-ac96-10c2c1743b3e",
    "sendy_logistics_challenge/01a27286-0ce2-7363-b73a-0b3e844a4660",
    "sepsis_prediction_1m/01a27286-6c37-763a-abdf-66be283d7da2",
    "sf_permit_time/01a27286-6578-79ce-9296-53a5a1dd55b9",
    "spanish_homeowners_motor_insurance_2010_2014/01a27286-544c-701e-9e31-b0898e7c1e29",
    "spanish_motor_insurance_2015_2018/01a27286-4b1b-74c1-8d13-02c344ffc491",
    "spanish_motor_insurance_coverage_level_2022_2024/01a27286-691b-76cd-a538-35ed8126fe06",
    "splice/01a27286-7049-77ab-99a2-b7ee2bcaa3b8",
    "student_portuguese_performance/01a27286-7bd7-731b-af44-881334ae1453",
    "superconductivity/01a27286-993d-7c8d-9857-b7d5b58138ac",
    "taiwanese_bankruptcy_prediction/01a27286-84ee-743e-8698-82ba1cfe34e2",
    "thyroid_discordant_archive/01a27286-82d4-78dd-85f8-97b7b2a6dcda",
    "tunisian_fraud_detection_challenge/01a27286-8578-7d0a-983f-5b0966104df5",
    "video_transcoding_time_prediction/01a27286-909b-7290-8727-d07920d848fb",
    "wadden_sea_sibes_macoma_abundance/01a27287-0feb-7bad-a27d-00256d141cd0",
    "wine_quality/01a27286-8f48-7421-890f-bc7b0966f83c",
    "wisconsin_local_government_property_insurance_fund/01a27286-958f-7671-8bcb-e10b0eb3a2a5",
    "zillow_prize/01a27286-a296-70ce-a19e-db4d18e1dfc1",
)
"""Every dataset of the dev registry, as ``<name>/<uuid>``."""

TABARENA_V0PT2_DEV_LOCAL_ONLY: frozenset[str] = frozenset()
"""The datasets that are not on the hub. None: the repo is a private backup and holds every dataset."""


@dataclass(frozen=True)
class _EnvWarehouseSource(DataSource):
    """A :class:`LocalWarehouseSource` whose base directory is read from :attr:`env_var` at fetch time."""

    env_var: str

    def fetch(self, entry: CollectionEntry, cache_dir: Path, *, force_download: bool = False) -> Path:
        """Return the entry's folder under the warehouse the variable names.

        Raises:
            RuntimeError: The variable is unset or empty.
        """
        base_dir = os.environ.get(self.env_var)
        if not base_dir:
            msg = (
                f"{entry.dataset_name} is a local-only dataset: set {self.env_var} to a local Data Foundry warehouse "
                "(the folder holding <name>/<uuid>/) to load it."
            )
            raise RuntimeError(msg)
        return LocalWarehouseSource(Path(base_dir)).fetch(entry, cache_dir, force_download=force_download)


def dev_hub_source() -> HubLayoutSource:
    """The Hub repo and commit the dev registry is read from: the mirror :data:`DEV_REPO_ENV` names, else
    :data:`TABARENA_V0PT2_DEV_REPO` at :data:`TABARENA_V0PT2_DEV_REVISION`.

    Raises:
        ValueError: The variable names no repo, or a commit that is not a full sha.
    """
    named = os.environ.get(DEV_REPO_ENV, "").strip()
    if not named:
        return HubLayoutSource(TABARENA_V0PT2_DEV_REPO, TABARENA_V0PT2_DEV_REVISION)
    repo_id, _, revision = named.partition("@")
    revision = revision or TABARENA_V0PT2_DEV_REVISION
    if repo_id.count("/") != 1 or len(revision) != 40:
        msg = f"{DEV_REPO_ENV}={named!r}: name a Hub repo as <org>/<name> or <org>/<name>@<full commit sha>."
        raise ValueError(msg)
    return HubLayoutSource(repo_id, revision)


@dataclass(frozen=True)
class _DevHubSource(DataSource):
    """The dev registry's Hub repo, resolved by :func:`dev_hub_source` at fetch time.

    A mirror named in the environment after import is therefore used.
    """

    def fetch(self, entry: CollectionEntry, cache_dir: Path, *, force_download: bool = False) -> Path:
        """Return the entry's rebuilt container folder from the repo :func:`dev_hub_source` names."""
        return dev_hub_source().fetch(entry, cache_dir, force_download=force_download)


def _dev_source(relative_paths: tuple[str, ...]) -> EntryRoutedSource:
    """Hub entries through :class:`_DevHubSource`, local-only entries through the environment's warehouse."""
    hub = _DevHubSource()
    local = _EnvWarehouseSource(DATA_FOUNDRY_WAREHOUSE_ENV)
    names = [p.split("/")[0] for p in relative_paths]
    return EntryRoutedSource({n: local if n in TABARENA_V0PT2_DEV_LOCAL_ONLY else hub for n in names})


TABARENA_V0PT2_DEV_TINY = DatasetCollection.from_relative_paths(
    name="TabArena-v0.2-dev-tiny",
    description="TabArena v0.2 dev registry, CI subset (16 datasets covering the v0.2 edge cases).",
    relative_paths=TABARENA_V0PT2_DEV_TINY_PATHS,
    source=_dev_source(TABARENA_V0PT2_DEV_TINY_PATHS),
    row_budget=TABARENA_V0PT2_ROW_BUDGET,
)

TABARENA_V0PT2_DEV = DatasetCollection.from_relative_paths(
    name="TabArena-v0.2-dev",
    description="TabArena v0.2 dev registry, every dataset (193).",
    relative_paths=TABARENA_V0PT2_DEV_PATHS,
    source=_dev_source(TABARENA_V0PT2_DEV_PATHS),
    row_budget=TABARENA_V0PT2_ROW_BUDGET,
)


def _hub_only(collection: DatasetCollection) -> DatasetCollection:
    """``collection`` without its local-only entries, under the same name (so both share one cache folder)."""
    paths = [p.as_posix() for p in collection.relative_paths if p.parts[0] not in TABARENA_V0PT2_DEV_LOCAL_ONLY]
    return DatasetCollection.from_relative_paths(
        name=collection.name,
        description=f"{collection.description} Hub datasets only.",
        relative_paths=paths,
        source=_dev_source(tuple(paths)),
        row_budget=collection.row_budget,
    )


_DEV_COLLECTIONS: dict[str, DatasetCollection] = {c.name: c for c in (TABARENA_V0PT2_DEV_TINY, TABARENA_V0PT2_DEV)}
_HUB_ONLY_DEV_COLLECTIONS: dict[str, DatasetCollection] = {n: _hub_only(c) for n, c in _DEV_COLLECTIONS.items()}


def get_dev_collection(name: str, *, hub_only: bool = False) -> DatasetCollection:
    """Look up a TabArena v0.2 development collection (``TabArena-v0.2-dev-tiny`` or ``TabArena-v0.2-dev``).

    Args:
        name: The collection's name.
        hub_only: Leave out the local-only datasets (:data:`TABARENA_V0PT2_DEV_LOCAL_ONLY`), so a run needs no local
            warehouse.
    """
    collections = _HUB_ONLY_DEV_COLLECTIONS if hub_only else _DEV_COLLECTIONS
    try:
        return collections[name]
    except KeyError as exc:
        raise KeyError(f"Unknown dev collection {name!r}. Available: {sorted(collections)}") from exc
