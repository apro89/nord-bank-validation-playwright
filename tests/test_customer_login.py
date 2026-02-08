"""
Tests for the customer login flow (select customer and log in).
"""

from config.ui_labels import ALERT_KEYWORD_ACCOUNT, AT_LEAST_ONE_CUSTOMER_MESSAGE, LOGOUT
from pages.customer_page import CustomerPage
from pages.login_page import LoginPage


class TestCustomerLoginFlow:
    """Customer login and account view."""

    def test_customer_can_log_in_and_see_account(
        self, login_page: LoginPage, page
    ) -> None:
        """Select a customer, log in, and verify account page is shown."""
        login_page.click_customer_login()
        customer_page = CustomerPage(page)
        # Wait for dropdown to be populated (Angular may load options async)
        customer_page._your_name_select().wait_for(state="visible")
        options = customer_page.get_customer_options()
        assert len(options) > 0, AT_LEAST_ONE_CUSTOMER_MESSAGE
        # Log in as first available customer (skip empty placeholder if any)
        customer_name = next((o for o in options if o.strip()), options[0])
        customer_page.login_as_customer(customer_name)
        # Account page shows "Logout" and welcome/account content
        page.get_by_role("button", name=LOGOUT).wait_for(state="visible")
        assert ALERT_KEYWORD_ACCOUNT in page.evaluate(
            "() => window.location.hash.slice(2)"
        )
