"""
Add Customer page (Bank Manager): create new customer.
Route: #/manager/addCust
"""

from playwright.sync_api import Page

from pages.base_page import BasePage


class ManagerAddCustomerPage(BasePage):
    """Page object for Manager → Add Customer form."""

    def __init__(self, page: Page) -> None:
        super().__init__(page, path="manager/addCust")

    def _first_name_input(self):
        return self.page.get_by_placeholder("First Name")

    def _last_name_input(self):
        return self.page.get_by_placeholder("Last Name")

    def _post_code_input(self):
        return self.page.get_by_placeholder("Post Code")

    def _add_customer_button(self):
        return self.page.get_by_role("form").get_by_role("button", name="Add Customer")

    def fill_form(self, first_name: str, last_name: str, post_code: str) -> None:
        """Fill First Name, Last Name, Post Code."""
        self._first_name_input().fill(first_name)
        self._last_name_input().fill(last_name)
        self._post_code_input().fill(post_code)

    def click_add_customer(self) -> None:
        """Click Add Customer (caller should handle alert)."""
        self._add_customer_button().click()

    def add_customer(self, first_name: str, last_name: str, post_code: str) -> None:
        """Fill form and click Add Customer."""
        self.fill_form(first_name, last_name, post_code)
        self.click_add_customer()
