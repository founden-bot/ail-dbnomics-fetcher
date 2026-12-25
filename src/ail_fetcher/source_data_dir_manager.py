from typing import TYPE_CHECKING

from dbnomics_toolbox.fetcher_utils import DefaultSourceDataDirManager

if TYPE_CHECKING:
    from pathlib import Path

__all__ = ["AilSourceDataDirManager"]


class AilSourceDataDirManager(DefaultSourceDataDirManager):
    """Load data from the `source-data` directory.

    Useful both to the AilDownloader (e.g. to know where to write the downloaded files)
    and to the AilConverter (e.g. to load those files).
    """

    @property
    def states_file(self) -> Path:
        return self._source_data_dir / "us-weekly-layoff-notices-by-state.csv"

    @property
    def total_file(self) -> Path:
        return self._source_data_dir / "us-weekly-layoff-notices-total.csv"
