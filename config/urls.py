"""
URL patterns for the app (Playwright wait_for_url globs).
Single place to keep and reuse across tests and page objects.
"""

from typing import Final

# Playwright URL glob patterns (** matches base URL)
URL_MANAGER_ADD_CUSTOMER: Final[str] = "**/#/manager/addCust**"
URL_MANAGER_CUSTOMERS_LIST: Final[str] = "**/#/manager/list**"
URL_MANAGER_OPEN_ACCOUNT: Final[str] = "**/#/manager/openAccount**"
URL_ACCOUNT: Final[str] = "**/#/account**"
URL_CUSTOMER: Final[str] = "**/#/customer**"
