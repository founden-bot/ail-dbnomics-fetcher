#!/usr/bin/env python3

from dbnomics_toolbox.fetcher_utils import DownloadCLI, create_base_downloader_init_kwargs

import ail_fetcher
from ail_fetcher.downloader import AilDownloader

__all__ = ["main"]


def main() -> None:
    cli = DownloadCLI(
        create_downloader=lambda args: AilDownloader(
            **create_base_downloader_init_kwargs(args),
        ),
        package_name=ail_fetcher.__name__,
    )
    cli.run()


if __name__ == "__main__":
    main()
