from functools import cached_property
from typing import TYPE_CHECKING, override

from dbnomics_toolbox.fetcher_utils import BaseConverter

from .constants import PROVIDER_METADATA, WEEKLY_NOTICES
from .dataset_converters import WeeklyNoticesDatasetConverter
from .source_data_dir_manager import AilSourceDataDirManager

if TYPE_CHECKING:
    from collections.abc import Iterator

    from dbnomics_toolbox.fetcher_utils import DatasetConverter
    from dbnomics_toolbox.model import ProviderMetadata

__all__ = ["AilConverter"]


class AilConverter(BaseConverter):
    """Convert the weekly layoff notices to the DBnomics data model."""

    @classmethod
    @override
    def get_provider_metadata(cls) -> ProviderMetadata:
        return PROVIDER_METADATA

    @override
    def _iter_dataset_converters(self) -> Iterator[DatasetConverter]:
        yield WeeklyNoticesDatasetConverter(
            provider_code=self.provider_code,
            source_data_dir_manager=self._source_data_dir_manager,
            source_dataset_id=WEEKLY_NOTICES,
        )

    @cached_property
    def _source_data_dir_manager(self) -> AilSourceDataDirManager:
        return AilSourceDataDirManager(source_data_dir=self._source_data_dir)
