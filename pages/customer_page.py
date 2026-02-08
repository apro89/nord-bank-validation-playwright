"""
Customer selection and login page (after clicking "Customer Login" on the main login).
"""

from playwright.sync_api import Page

from pages.base_page import BasePage


class CustomerPage(BasePage):
    """Page where user selects their name and logs in as customer."""

    def __init__(self, page: Page) -> None:
        super().__init__(page, path="customer")

    def _your_name_select(self):
        # Prefer label; fallback to combobox (select) for resilience
        return self.page.get_by_label("Your Name", exact=False).or_(
            self.page.get_by_role("combobox")
        )

    def _login_button(self):
        return self.page.get_by_role("button", name="Login", exact=True)

    def select_customer(self, customer_name: str) -> None:
        """Select a customer from the 'Your Name' dropdown."""
        self._your_name_select().select_option(label=customer_name)

    def click_login(self) -> None:
        """Click Login to enter the customer account."""
        self._login_button().click()

    def login_as_customer(self, customer_name: str) -> None:
        """Select customer and click Login."""
        self.select_customer(customer_name)
        self.click_login()

    def get_customer_options(self) -> list[str]:
        """Return list of available customer names (for assertions)."""
        opts = self._your_name_select().locator("option")
        return [o.inner_text() for o in opts.all() if o.get_attribute("value")]
