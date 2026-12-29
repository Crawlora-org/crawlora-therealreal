"""Typed The RealReal client for the Crawlora hosted API."""

from .platform import TheRealRealClient, AsyncTheRealRealClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TheRealRealClient
AsyncClient = AsyncTheRealRealClient
__version__ = '0.1.0'
DISPLAY_NAME = 'The RealReal'
PLATFORM = 'therealreal'
CONTRACT_REVISION = 'sha256:eb1fd9f59923637d7bc999444695132ec251289c0a1731ec209c871f8de73564'

__all__ = [
    "TheRealRealClient", "AsyncTheRealRealClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
