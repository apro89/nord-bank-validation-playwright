"""
Base Page Object: shared behavior and locator helpers.
All page objects inherit from this for consistency and DRY.
"""

from typing import Optional

from playwright.sync_api import Page

from config.settings import SETTINGS


class BasePage:
    """Base class for all page objects."""

    def __init__(self, page: Page, path: str = "") -> None:
        self._page = page
        self._path = path.strip("/")
        self._base_url = SETTINGS.base_url.rstrip("/")
        self._timeout = SETTINGS.default_timeout_ms

    @property
    def page(self) -> Page:
        return self._page

    @property
    def url(self) -> str:
        if self._path:
            return f"{self._base_url}/#/{self._path}"
        return f"{self._base_url}/"

    def navigate(self) -> "BasePage":
        """Navigate to this page's URL. Fluent interface."""
        self._page.goto(self.url, timeout=SETTINGS.navigation_timeout_ms)
        self._page.wait_for_load_state("domcontentloaded")
        return self

    def wait_for_load(self, timeout_ms: Optional[int] = None) -> None:
        """Wait for the page to be in a stable state (Angular/SPA)."""
        timeout = timeout_ms or self._timeout
        self._page.wait_for_load_state("networkidle", timeout=timeout)
