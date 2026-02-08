"""
Open Account page (Bank Manager): open account for a customer.
Route: #/manager/openAccount
"""

from playwright.sync_api import Page

from config.ui_labels import CURRENCY_LABEL
from pages.base_page import BasePage


class ManagerOpenAccountPage(BasePage):
    """Page object for Manager → Open Account form."""

    def __init__(self, page: Page) -> None:
        super().__init__(page, path="manager/openAccount")

    def _customer_select(self):
        return self.page.get_by_label("Customer", exact=False).or_(
            self.page.get_by_role("combobox").first
        )

    def _currency_select(self):
        return self.page.get_by_label(CURRENCY_LABEL, exact=False).or_(
            self.page.get_by_role("combobox").nth(1)
        )

    def _process_button(self):
        return self.page.get_by_role("button", name="Process")

    def select_customer(self, customer_name: str) -> None:
        self._customer_select().select_option(label=customer_name)

    def select_currency(self, currency: str) -> None:
        self._currency_select().select_option(label=currency)

    def click_process(self) -> None:
        self._process_button().click()
