"""
Customer account page (after customer login).
Route: #/account
Shows balance, account selector, or message "Please open an account with us."
"""

from playwright.sync_api import Page

from config.ui_labels import (
    ACCOUNT_NUMBER_LABEL,
    BALANCE_LABEL,
    CURRENCY_DOLLAR,
    CURRENCY_LABEL,
    LOGOUT,
)
from pages.base_page import BasePage


class AccountPage(BasePage):
    """Page object for the customer account view."""

    def __init__(self, page: Page) -> None:
        super().__init__(page, path="account")

    def _logout_button(self):
        return self.page.get_by_role("button", name=LOGOUT)

    def has_logout_button(self) -> bool:
        return self._logout_button().is_visible()

    def get_page_content_text(self) -> str:
        """Return main content area text (for assertions on messages)."""
        body = self.page.locator("body")
        return body.inner_text()

    def has_message(self, text: str) -> bool:
        """Check if page contains the given text (e.g. 'Please open an account with us.')."""
        return self.page.get_by_text(text).first.is_visible()

    def has_account_info(self, account_number: str | None = None) -> bool:
        """Check for account info: Account Number, Balance, Currency Dollar."""
        content = self.get_page_content_text()
        if (
            ACCOUNT_NUMBER_LABEL not in content
            or BALANCE_LABEL not in content
            or CURRENCY_LABEL not in content
        ):
            return False
        if CURRENCY_DOLLAR not in content:
            return False
        if account_number and account_number not in content:
            return False
        return True

    def select_account_by_number(self, account_number: str) -> None:
        """Select account from dropdown by option value or label containing number."""
        selector = self.page.get_by_role("combobox").or_(
            self.page.get_by_label("Account", exact=False)
        )
        selector.select_option(label=account_number)
