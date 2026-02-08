"""
Login page of the XYZ Bank (GlobalSQA Banking Project).
Encapsulates locators and actions for the login landing page.
"""

from playwright.sync_api import Page

from config.ui_labels import BANK_MANAGER_LOGIN, CUSTOMER_LOGIN, HOME
from config.urls import URL_CUSTOMER
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for the banking app login/landing page."""

    def __init__(self, page: Page) -> None:
        super().__init__(page, path="login")

    # --- Locators (kept in one place for maintainability) ---

    def _customer_login_button(self):
        return self.page.get_by_role("button", name=CUSTOMER_LOGIN)

    def _manager_login_button(self):
        return self.page.get_by_role("button", name=BANK_MANAGER_LOGIN)

    def _home_link(self):
        return self.page.get_by_role("link", name=HOME)

    def _heading(self):
        # Site may render "XYZ Bank" in a div/strong, not a semantic heading
        return self.page.get_by_text("XYZ Bank", exact=True).first

    # --- Actions ---

    def click_customer_login(self) -> None:
        """Click 'Customer Login' to go to customer selection."""
        self._customer_login_button().click()
        # Wait for Angular to navigate to customer selection (#/customer)
        self.page.wait_for_url(URL_CUSTOMER)

    def click_bank_manager_login(self) -> None:
        """Click 'Bank Manager Login' to go to manager dashboard."""
        self._manager_login_button().click()

    def is_customer_login_visible(self) -> bool:
        return self._customer_login_button().is_visible()

    def is_bank_manager_login_visible(self) -> bool:
        return self._manager_login_button().is_visible()

    def is_heading_visible(self) -> bool:
        return self._heading().is_visible()

    def get_current_hash_path(self) -> str:
        """Return the current hash route (e.g. 'login', 'customer')."""
        return self.page.evaluate("() => window.location.hash.slice(2) || 'login'")
