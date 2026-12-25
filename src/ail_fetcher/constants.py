from typing import Final

from dbnomics_toolbox.model import ProviderMetadata
from yarl import URL

__all__ = [
    "DATASET_DOC_URL",
    "PROVIDER_METADATA",
    "STATES_CSV_URL",
    "TOTAL_CSV_URL",
    "WEBSITE_BASE_URL",
    "WEEKLY_NOTICES",
]

WEBSITE_BASE_URL: Final = URL("https://ailayoffs.org")

DATASET_DOC_URL: Final = "https://huggingface.co/datasets/ailayoffs/us-weekly-layoff-notices"

_DATA_BASE_URL: Final = "https://raw.githubusercontent.com/founden-bot/us-warn-layoffs-api/main/data"
STATES_CSV_URL: Final = f"{_DATA_BASE_URL}/us-weekly-layoff-notices-by-state.csv"
TOTAL_CSV_URL: Final = f"{_DATA_BASE_URL}/us-weekly-layoff-notices-total.csv"

WEEKLY_NOTICES: Final = "weekly-layoff-notices"

PROVIDER_METADATA: Final = ProviderMetadata.create(
    code="AIL",
    name="AI Layoffs",
    attribution="AI Layoffs, ailayoffs.org (CC BY 4.0)",
    # Cf https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2
    region="US",
    terms_of_use=DATASET_DOC_URL,
    website=WEBSITE_BASE_URL,
)
