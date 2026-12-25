import csv
from datetime import date
from typing import TYPE_CHECKING, Any, Final, override

from dbnomics_toolbox.fetcher_utils import BaseDatasetConverter
from dbnomics_toolbox.model import (
    Attribute,
    AttributeValue,
    DatasetMetadata,
    Dimension,
    DimensionValue,
    Observation,
    Series,
)

from .constants import DATASET_DOC_URL

if TYPE_CHECKING:
    from collections.abc import Iterator
    from pathlib import Path

    from dbnomics_toolbox.storage import DatasetWriter

    from .source_data_dir_manager import AilSourceDataDirManager

__all__ = ["WeeklyNoticesDatasetConverter"]

type Row = dict[str, str]

# Column of the source file, indicator code, label. Ordered alphabetically by code: the validator requires it.
INDICATORS: Final = [
    ("notices_filed", "NOTICES_FILED", "Layoff and closing notices filed in the week"),
    ("workers_in_notices_filed", "WORKERS_IN_NOTICES", "Workers in the notices filed in the week"),
    (
        "workers_scheduled_next_8_weeks",
        "WORKERS_SCHEDULED_8W",
        "Workers in layoffs on file that start in the next eight weeks",
    ),
    ("workers_whose_layoff_starts", "WORKERS_STARTING", "Workers whose layoff starts in the week"),
]

DESCRIPTION: Final = (
    "US layoff and closing notices (WARN notices) by week since 2016. The WARN Act asks employers with 100 or more "
    "workers to tell their state about 60 days before a mass layoff or a site closing, so a part of the layoffs of the "
    "coming weeks is on file before the workers can claim unemployment benefits. Counted from the notices each state "
    "publishes; a notice a state lists twice is counted once. Not seasonally adjusted."
)

NOTES: Final = [
    "TOTAL holds only the states whose lists give both dates in every year since 2016: not the whole country.",
    "The source counts weeks from Sunday to Saturday. Each is filed under the ISO week that holds its Saturday.",
    "States publish some notices late: weeks younger than 60 days are provisional and usually still rise a little.",
    "A state that does not publish a date has no series for the figures that need it.",
]


def _iso_week(saturday: str) -> str:
    iso = date.fromisoformat(saturday).isocalendar()
    return f"{iso.year}-W{iso.week:02}"


class WeeklyNoticesDatasetConverter(BaseDatasetConverter):
    """One series per area and figure, from the total file and the file by state."""

    def __init__(self, *, source_data_dir_manager: AilSourceDataDirManager, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._source_data_dir_manager = source_data_dir_manager
        self._rows_by_area: dict[str, list[Row]] = {}

    @override
    def start(self, *, dataset_writer: DatasetWriter) -> None:
        manager = self._source_data_dir_manager
        rows_by_area: dict[str, list[Row]] = {}
        for file in (manager.total_file, manager.states_file):
            for row in self._load_rows(file):
                rows_by_area.setdefault(row["area"], []).append(row)
        self._rows_by_area = dict(sorted(rows_by_area.items()))
        return super().start(dataset_writer=dataset_writer)

    @override
    def _create_dataset_metadata(self) -> DatasetMetadata:
        return DatasetMetadata.create(
            self.dataset_code,
            attributes=[
                Attribute.create(
                    "OBS_STATUS",
                    label="Observation status",
                    values=[AttributeValue.create("P", label="Provisional: the week is younger than 60 days")],
                ),
            ],
            description=DESCRIPTION,
            dimensions=[
                Dimension.create(
                    "AREA",
                    label="Area",
                    values=[
                        DimensionValue.create(area, label=rows[0]["area_name"])
                        for area, rows in self._rows_by_area.items()
                    ],
                ),
                Dimension.create(
                    "INDICATOR",
                    label="Indicator",
                    values=[DimensionValue.create(code, label=label) for _, code, label in INDICATORS],
                ),
            ],
            doc_href=DATASET_DOC_URL,
            name="US layoff notices (WARN) by week and state",
            notes=NOTES,
        )

    @override
    def _iter_dataset_series(self, *, dataset_metadata: DatasetMetadata) -> Iterator[Series]:
        for area, rows in self._rows_by_area.items():
            for column, code, _ in INDICATORS:
                observations = [
                    Observation.create(
                        attributes={"OBS_STATUS": "P"} if row["status"] == "recent" else {},
                        period=_iso_week(row["week_ending"]),
                        value=int(row[column]),
                    )
                    for row in rows
                    if row[column] != ""
                ]
                if not observations:
                    continue
                yield Series.create(
                    add_missing_dataset_dimensions=True,
                    dataset_dimensions=dataset_metadata.dimensions,
                    dimensions={"AREA": area, "FREQ": "W", "INDICATOR": code},
                    observations=observations,
                )

    @staticmethod
    def _load_rows(file: Path) -> list[Row]:
        """Read the weeks that have ended or are under way; weeks to come hold only the layoffs on file so far."""
        with file.open(encoding="utf-8-sig", newline="") as fh:
            rows = [row for row in csv.DictReader(fh) if row["status"] != "scheduled"]
        return sorted(rows, key=lambda row: (row["area"], row["week_ending"]))
