"""
Customers list page (Bank Manager): search and delete customers.
Route: #/manager/list
"""

from playwright.sync_api import Page

from pages.base_page import BasePage


class ManagerCustomersPage(BasePage):
    """Page object for Manager → Customers list."""

    def __init__(self, page: Page) -> None:
        super().__init__(page, path="manager/list")

    def _search_input(self):
        return self.page.get_by_placeholder("Search Customer").or_(
            self.page.get_by_label("Search", exact=False)
        )

    def search(self, text: str) -> None:
        self._search_input().fill(text)

    def _table_rows(self):
        return self.page.locator("tbody tr")

    def get_row_count(self) -> int:
        return self._table_rows().count()

    def get_row_by_text(self, text: str):
        """Return the row locator that contains the given text."""
        return self._table_rows().filter(has_text=text)

    def delete_customer_in_row(self, row_locator) -> None:
        """Click Delete in the given row (e.g. from get_row_by_text)."""
        row_locator.get_by_role("button", name="Delete").click()

    def is_customer_visible(self, search_text: str) -> bool:
        """Search and check if at least one row contains the text."""
        self.search(search_text)
        return self.get_row_by_text(search_text).first.is_visible()
