from dataclasses import dataclass
from typing import TYPE_CHECKING

from .connector import AilConnector
from .converter import AilConverter
from .downloader import AilDownloader

if TYPE_CHECKING:
    from pathlib import Path

    from dbnomics_toolbox.fetcher_utils import Connector, Converter, Downloader
    from dbnomics_toolbox.fetcher_utils.processors.base_processor import ProcessorModes
    from dbnomics_toolbox.model import ProviderCode
    from dbnomics_toolbox.storage import ProviderWriter

__all__ = ["AilFetcherDefinition"]


@dataclass(frozen=True, kw_only=True, slots=True)
class AilFetcherDefinition:
    def create_connector(self, *, converter: Converter, downloader: Downloader) -> Connector:
        return AilConnector(converter=converter, downloader=downloader)

    def create_converter(
        self,
        *,
        converted_data_writer: ProviderWriter,
        modes: ProcessorModes,
        provider_code: ProviderCode,  # noqa: ARG002
        source_data_dir: Path,
    ) -> Converter:
        return AilConverter(
            converted_data_writer=converted_data_writer,
            modes=modes,
            source_data_dir=source_data_dir,
        )

    def create_downloader(self, *, modes: ProcessorModes, source_data_dir: Path) -> Downloader:
        return AilDownloader(modes=modes, source_data_dir=source_data_dir)
