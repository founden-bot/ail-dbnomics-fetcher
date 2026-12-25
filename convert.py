#!/usr/bin/env python3

from dbnomics_toolbox.fetcher_utils import ConvertCLI, create_base_converter_init_kwargs

import ail_fetcher
from ail_fetcher.converter import AilConverter

__all__ = ["main"]


def main() -> None:
    cli = ConvertCLI(
        create_converter=lambda args: AilConverter(
            **create_base_converter_init_kwargs(
                args,
                provider_code=AilConverter.get_provider_metadata().code,
            )
        ),
        package_name=ail_fetcher.__name__,
    )
    cli.run()


if __name__ == "__main__":
    main()
