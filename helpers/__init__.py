"""
Shared test helpers. Reusable across tests in any folder.
"""

import re

from playwright.sync_api import Page

from config.ui_labels import ADD_CUSTOMER, OPEN_ACCOUNT
from config.urls import URL_MANAGER_ADD_CUSTOMER, URL_MANAGER_OPEN_ACCOUNT
from pages.login_page import LoginPage
from pages.manager_add_customer_page import ManagerAddCustomerPage
from pages.manager_open_account_page import ManagerOpenAccountPage


def parse_customer_id_from_alert(message: str) -> int | None:
    """Extract customer id from alert e.g. 'Customer added successfully with customer id :1019'."""
    match = re.search(r"customer id\s*:\s*(\d+)", message, re.IGNORECASE)
    return int(match.group(1)) if match else None


def parse_account_number_from_alert(message: str) -> str | None:
    """Extract account number from alert e.g. 'Account created successfully with account Number :1024'."""
    match = re.search(r"account\s*Number\s*:\s*(\d+)", message, re.IGNORECASE)
    return match.group(1) if match else None


def go_to_manager_add_customer(page: Page, login_page: LoginPage) -> ManagerAddCustomerPage:
    """Login as manager and navigate to Add Customer page."""
    login_page.click_bank_manager_login()
    page.get_by_role("button", name=ADD_CUSTOMER).wait_for(state="visible")
    page.get_by_role("button", name=ADD_CUSTOMER).click()
    page.wait_for_url(URL_MANAGER_ADD_CUSTOMER)
    return ManagerAddCustomerPage(page)


def manager_navigate_to_open_account(page: Page) -> ManagerOpenAccountPage:
    """From current manager page (e.g. after Add Customer), click Open Account."""
    page.get_by_role("button", name=OPEN_ACCOUNT).wait_for(state="visible")
    page.get_by_role("button", name=OPEN_ACCOUNT).click()
    page.wait_for_url(URL_MANAGER_OPEN_ACCOUNT)
    return ManagerOpenAccountPage(page)


def assert_button_visible(page: Page, button_label: str, *, exact: bool = True) -> None:
    """Wait for a button to be visible and assert it. Use for any role=button with given name."""
    btn = page.get_by_role("button", name=button_label, exact=exact)
    btn.wait_for(state="visible")
    assert btn.is_visible()


def open_account(
    open_account_page: ManagerOpenAccountPage,
    customer_name: str,
    currency: str,
) -> None:
    """Select customer and currency on Open Account page, then Process."""
    open_account_page.select_customer(customer_name)
    open_account_page.select_currency(currency)
    open_account_page.click_process()
