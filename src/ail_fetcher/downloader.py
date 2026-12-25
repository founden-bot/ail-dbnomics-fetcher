from functools import cached_property
from typing import TYPE_CHECKING, override

from dbnomics_toolbox.fetcher_utils import BaseDownloader
from dbnomics_toolbox.fetcher_utils.resources import BaseResource, HttpResource

from .constants import STATES_CSV_URL, TOTAL_CSV_URL, WEEKLY_NOTICES
from .source_data_dir_manager import AilSourceDataDirManager

if TYPE_CHECKING:
    from collections.abc import Generator

__all__ = ["AilDownloader"]


class AilDownloader(BaseDownloader):
    """Download the two weekly files AI Layoffs publishes: the total and every state."""

    @override
    def _iter_resources(self) -> Generator[BaseResource]:
        manager = self._source_data_dir_manager

        yield HttpResource(
            id="total",
            request=TOTAL_CSV_URL,
            target_file=manager.total_file,
            dataset_ids={WEEKLY_NOTICES},
        )
        yield HttpResource(
            id="states",
            request=STATES_CSV_URL,
            target_file=manager.states_file,
            dataset_ids={WEEKLY_NOTICES},
        )

    @cached_property
    def _source_data_dir_manager(self) -> AilSourceDataDirManager:
        return AilSourceDataDirManager(source_data_dir=self._source_data_dir)
