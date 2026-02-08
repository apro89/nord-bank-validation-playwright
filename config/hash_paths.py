"""
Hash path segments for the app (window.location.hash after #).
Single place to keep and reuse across tests and page objects.
"""

from typing import Final

# Hash paths (without leading #/)
HASH_PATH_LOGIN: Final[str] = "login"
HASH_PATH_CUSTOMER: Final[str] = "customer"
