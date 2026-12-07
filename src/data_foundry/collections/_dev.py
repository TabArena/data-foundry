"""Development collections of TabArena v0.2: small sets of format-2 containers that cover its edge cases.

``TabArena-v0.2-dev-tiny`` (16 datasets) is for CI; ``TabArena-v0.2-dev`` (45) holds every dataset of the dev
registry. Each covers split regimes, metrics, weights, special features and row budgets (the catalog of the hub repo,
``catalog/datasets.parquet``, says which dataset has which). Every dataset is read from the private hub repo
:data:`TABARENA_V0PT2_DEV_REPO` at the commit :data:`TABARENA_V0PT2_DEV_REVISION`. A dataset named in
:data:`TABARENA_V0PT2_DEV_LOCAL_ONLY` would load from the local warehouse ``$DATA_FOUNDRY_WAREHOUSE`` names instead
(no default: an unset variable is an error, so a dev run never reads a working copy's warehouse by accident), and
``get_dev_collection(name, hub_only=True)`` leaves such datasets out, for a run without that warehouse. The set is
empty while the repo is private; a public repo cannot host the datasets whose licence restricts redistribution.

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

TABARENA_V0PT2_DEV_REPO = "TabArena/TabArena-v0.2-dev"
"""The private Hub dataset repo of the dev registry, in the v0.2 layout (``data/<name>/``)."""

TABARENA_V0PT2_DEV_TAG = "2026.12.0-rc5"
"""The release tag of the hub repo at :data:`TABARENA_V0PT2_DEV_REVISION`, for people; the code reads the commit."""

TABARENA_V0PT2_DEV_REVISION = "39f1de002198f84bbfa4cea674036e4b7b42e50b"
"""The commit the hub entries are read from (the one :data:`TABARENA_V0PT2_DEV_TAG` names); update it together with
the tag and the entries."""

TABARENA_V0PT2_DEV_TINY_PATHS = (
    "credit_g/01a21800-c626-70de-a7b1-e0c9ba2df788",
    "qsar_aquatic_toxicity/01a21800-ed3b-74ff-858b-2e05a2fc8290",
    "musk/01a21800-e0ef-7c63-a201-84f1f28a7690",
    "micro_mass/01a21800-7c41-79fe-97c6-799b7666cbf8",
    "fremtpl2/01a217ff-2459-7f5a-826b-f258d60038dc",
    "boreal_postfire_lichen_biomass/01a21800-9030-7cab-880c-13e8641965f8",
    "sat11_hand_algo_runtime/01a21800-ef6b-7fa6-a5ed-0093507e2570",
    "wine_world_cost/01a21800-aaeb-7f45-87b0-57df5a67d53d",
    "predict_students_dropout_and_academic_success/01a24b30-39b5-7d74-9c37-5f3ed9ad7211",
    "5g_energy_consumption/01a21800-6858-78b2-ae83-ea8ab1d9ba0b",
    "pkdd_15_taxi_trip_time_prediction_ii_1m/01a217fc-2c03-74d9-baff-ea7cc624d41c",
    "heart_disease/01a21800-f8e2-707f-80e4-68d67fbe16ca",
    "coffee_rating_prediction/01a21800-bfc1-7d8e-8e8d-68f0b61349d9",
    "house_sales/01a217fa-3e0b-71e4-8f48-4a3c328c8f55",
    "garments_worker_productivity/01a21800-cb66-789b-8669-127e16d7544b",
    "mercedes_benz_greener_manufacturing/01a21800-41be-73a4-9ad1-3eab14ef72b3",
)
"""The CI subset, as ``<name>/<uuid>``."""

TABARENA_V0PT2_DEV_PATHS = (
    *TABARENA_V0PT2_DEV_TINY_PATHS,
    "covertype/01a21800-48ff-700b-93ca-dc8611913139",
    "superconductivity/01a21800-1b4e-730f-b5f2-a42c1fcf509f",
    "hotel_booking_demand/01a21800-2df6-7792-a9da-1dce6793979d",
    "force_2020_well_well_log_and_lithofacies_dataset_for_machine_learning_competition/"
    "01a217fd-6088-7be3-a8e7-353ab211807e",
    "emscad/01a21800-69a2-7009-b456-2e25fa8db005",
    "aeolus_rebuilt_1m/01a21832-1223-7ee0-a649-3f665841eff6",
    "wine_quality/01a21800-a710-7e27-bc91-39a7e00b63c8",
    "coil_2000/01a21800-c52a-7d20-af99-6bb16292d184",
    "australian_vehicle_insurance_2004_2005/01a21800-b7e2-7cd9-a96e-8b58a5c433fb",
    "spanish_motor_insurance_2015_2018/01a21800-9f2e-76ff-a5f8-3f9f9d1f227d",
    "houses/01a21800-d45f-72d2-a058-0ec815c48170",
    "pricing_game_2017_french_mtpl/01a217f9-9cde-7e96-a316-52a98398e916",
    "wadden_sea_sibes_macoma_abundance/01a217fe-e595-7625-9faa-4f709ac556af",
    "sepsis_prediction_1m/01a217fe-97c2-7216-8b6a-666ce30f7c99",
    "pva_revenue_prediction_kddcup98/01a217ff-1f6c-72ce-9ef7-3b99b92a096d",
    "wisconsin_local_government_property_insurance_fund/01a21800-ed00-7f7b-bf24-f45fe45a06f1",
    "huesken_sirna_efficacy/01a21800-7fb7-71ec-9b3c-90404560e2cf",
    "pricing_game_2016_french_fleet/01a21800-9b46-78fa-9d68-310df124bbe6",
    "tunisian_fraud_detection_challenge/01a21800-a3cc-75dc-9a59-e533cd889f79",
    "perth_house_prices/01a21800-9370-745e-8bc0-e63dd1b3b55b",
    "college_scorecard/01a218c5-f4b9-7f8d-96b9-0976d690ac28",
    "brazilian_ecommerce/01a218c5-cbe6-79b2-9ceb-919987cd2b8f",
    "noaa_afsc_bottom_trawl_survey_cpue/01a21835-3add-7186-961b-e9686c1d730e",
    "rossmann_store_sales/01a217ff-7973-708e-8684-b139a5343503",
    "mortgage/01a217ff-af52-78b5-aed6-5bd778747d58",
    "noaa_storm_events_damage/01a217fe-b6f1-79fb-86bc-bc159766aac2",
    "expresso_churn_prediction_1m/01a217fd-69b8-7849-a5a5-06db78b4ab3c",
    "fraud_detection_in_electricity_and_gas_consumption_1m/01a217fc-80cd-7034-8db0-51bcf73e5920",
    "lending_club/01a217fd-07e9-7fc8-b8de-4db9313eff79",
)
"""Every dataset of the dev registry, as ``<name>/<uuid>``."""

TABARENA_V0PT2_DEV_LOCAL_ONLY: frozenset[str] = frozenset()
"""The datasets that are not on the hub. None while the repo is private. Before the repo goes public, the datasets
without a licence, with a non-commercial one or with one the uploader could not grant go back here (``houses``,
``sepsis_prediction_1m``, ``pva_revenue_prediction_kddcup98``, ``wisconsin_local_government_property_insurance_fund``,
``huesken_sirna_efficacy``, ``pricing_game_2016_french_fleet``, ``wine_world_cost`` and ``5g_energy_consumption``
were held back until 2026.12.0-rc5, and the licences of the datasets added with that tag were not reviewed)."""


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


def _dev_source(relative_paths: tuple[str, ...]) -> EntryRoutedSource:
    """Hub entries through :class:`HubLayoutSource`, local-only entries through the environment's warehouse."""
    hub = HubLayoutSource(TABARENA_V0PT2_DEV_REPO, TABARENA_V0PT2_DEV_REVISION)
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
    description="TabArena v0.2 dev registry, representative set (45 datasets covering the v0.2 edge cases).",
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
