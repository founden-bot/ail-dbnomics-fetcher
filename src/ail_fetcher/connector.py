from typing import TYPE_CHECKING, override

from dbnomics_toolbox.fetcher_utils import BaseConnector
from dbnomics_toolbox.model import DatasetCode, parse_dataset_code

from .constants import WEEKLY_NOTICES

if TYPE_CHECKING:
    from collections.abc import Iterator

__all__ = ["AilConnector"]


class AilConnector(BaseConnector):
    @override
    def fetch_dataset(self, dataset_code: DatasetCode) -> None:
        if dataset_code not in self.iter_dataset_codes():
            msg = f"Unknown dataset code: {dataset_code!r}"
            raise ValueError(msg)

        self._downloader.start()
        self._converter.start()

    @override
    def iter_dataset_codes(self) -> Iterator[DatasetCode]:
        yield parse_dataset_code(WEEKLY_NOTICES)
