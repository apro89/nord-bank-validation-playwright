"""
E2E tests for XYZ Bank test cases TC1–TC6 (docs/XYZ_BANK_TEST_CASES.md).
Uses page objects and Playwright auto-waiting (no explicit timeouts).
"""

import pytest

from config.ui_labels import (
    ALERT_KEYWORD_ACCOUNT,
    ALERT_KEYWORD_ADDED,
    ALERT_KEYWORD_CUSTOMER,
    ALERT_KEYWORD_CUSTOMER_ID,
    ALERT_KEYWORD_SUCCESS,
    BALANCE_LABEL,
    CURRENCY_DOLLAR,
    PLEASE_OPEN_ACCOUNT_MESSAGE,
    TC1_FIRST_NAME, TC1_LAST_NAME, TC1_POST_CODE,
    TC2_FIRST_NAME, TC2_LAST_NAME, TC2_POST_CODE,
    TC3_FIRST_NAME, TC3_LAST_NAME, TC3_POST_CODE,
    TC4_FIRST_NAME, TC4_LAST_NAME, TC4_POST_CODE,
    TC5_FIRST_NAME, TC5_LAST_NAME, TC5_POST_CODE,
    TC6_FIRST_NAME, TC6_LAST_NAME, TC6_POST_CODE,
    TC6_SECOND_FIRST_NAME, TC6_SECOND_LAST_NAME, TC6_SECOND_POST_CODE,
)
from config.urls import URL_ACCOUNT
from helpers import (
    go_to_manager_add_customer,
    manager_navigate_to_open_account,
    open_account,
    parse_account_number_from_alert,
    parse_customer_id_from_alert,
)
from pages.account_page import AccountPage
from pages.customer_page import CustomerPage
from pages.login_page import LoginPage
from pages.manager_customers_page import ManagerCustomersPage


# --- TC1: Add customer on Manager Add Customer page (Positive) ---


class TestTC1AddCustomer:
    """TC1 – Add customer on Manager Add Customer page (Positive)."""

    def test_add_customer_success_and_alert(
        self, page, login_page: LoginPage, accept_dialogs
    ) -> None:
        "Create customer, success alert is displayed, no error."
        add_page = go_to_manager_add_customer(page, login_page)
        add_page.add_customer(
            TC1_FIRST_NAME, TC1_LAST_NAME, TC1_POST_CODE
        )
        assert len(accept_dialogs.messages) >= 1
        alert_text = accept_dialogs.messages[-1]
        assert ALERT_KEYWORD_CUSTOMER in alert_text.lower() and ALERT_KEYWORD_SUCCESS in alert_text.lower()
        assert ALERT_KEYWORD_CUSTOMER_ID in alert_text.lower() or ALERT_KEYWORD_ADDED in alert_text.lower()


# --- TC2: Create customer → Find on list → Delete customer ---


class TestTC2CreateSearchDeleteCustomer:
    """TC2 – Create customer, find on Manager list, view info, delete."""

    def test_create_then_search_then_delete_customer(
        self, page, login_page: LoginPage, accept_dialogs
    ) -> None:
        """Create customer, verify on list, delete, verify removed."""
        first_name, last_name, post_code = TC2_FIRST_NAME, TC2_LAST_NAME, TC2_POST_CODE
        add_page = go_to_manager_add_customer(page, login_page)
        add_page.add_customer(first_name, last_name, post_code)
        assert len(accept_dialogs.messages) >= 1

        customers_page = ManagerCustomersPage(page)
        customers_page.navigate()
        customers_page.search(first_name)
        row = customers_page.get_row_by_text(first_name).first
        row.wait_for(state="visible")
        assert row.is_visible()
        customers_page.delete_customer_in_row(row)

        customers_page.search(first_name)
        assert customers_page.get_row_by_text(first_name).count() == 0


# --- TC3: Open account – Create customer → Open Dollar account ---


class TestTC3OpenDollarAccount:
    """TC3 – Create customer, open Dollar account."""

    def test_create_customer_and_open_dollar_account(
        self, page, login_page: LoginPage, accept_dialogs
    ) -> None:
        """Create customer, go to Open Account, select customer and Dollar, Process."""
        first_name, last_name, post_code = TC3_FIRST_NAME, TC3_LAST_NAME, TC3_POST_CODE
        add_page = go_to_manager_add_customer(page, login_page)
        add_page.add_customer(first_name, last_name, post_code)
        assert len(accept_dialogs.messages) >= 1

        open_page = manager_navigate_to_open_account(page)
        customer_label = f"{first_name} {last_name}"
        open_account(open_page, customer_label, CURRENCY_DOLLAR)
        assert len(accept_dialogs.messages) >= 2
        last_alert = accept_dialogs.messages[-1]
        assert ALERT_KEYWORD_ACCOUNT in last_alert.lower() and ALERT_KEYWORD_SUCCESS in last_alert.lower()


# --- TC4: Customer without account → Login → Message 'Please open an account with us.' ---


class TestTC4CustomerWithoutAccountMessage:
    """TC4 – Customer without account sees message after login."""

    def test_customer_without_account_sees_message(
        self, page, login_page: LoginPage, accept_dialogs
    ) -> None:
        """Create customer (no account), login as customer, verify message."""
        first_name, last_name, post_code = TC4_FIRST_NAME, TC4_LAST_NAME, TC4_POST_CODE
        add_page = go_to_manager_add_customer(page, login_page)
        add_page.add_customer(first_name, last_name, post_code)
        assert len(accept_dialogs.messages) >= 1

        login_page.navigate()
        login_page.click_customer_login()
        customer_page = CustomerPage(page)
        customer_page._your_name_select().wait_for(state="visible")
        customer_name = f"{first_name} {last_name}"
        customer_page.login_as_customer(customer_name)

        account_page = AccountPage(page)
        account_page.page.wait_for_url(URL_ACCOUNT)
        assert account_page.has_message(PLEASE_OPEN_ACCOUNT_MESSAGE)


# --- TC5: Customer with account → Login → Account Number, Balance : 0, Currency : Dollar ---


class TestTC5CustomerWithAccountBalance:
    """TC5 – Customer with Dollar account sees correct account info."""

    def test_customer_with_account_sees_balance_and_currency(
        self, page, login_page: LoginPage, accept_dialogs
    ) -> None:
        """Create customer, open Dollar account, login as customer, verify account info."""
        first_name, last_name, post_code = TC5_FIRST_NAME, TC5_LAST_NAME, TC5_POST_CODE
        add_page = go_to_manager_add_customer(page, login_page)
        add_page.add_customer(first_name, last_name, post_code)
        assert len(accept_dialogs.messages) >= 1

        open_page = manager_navigate_to_open_account(page)
        customer_label = f"{first_name} {last_name}"
        open_account(open_page, customer_label, CURRENCY_DOLLAR)
        assert len(accept_dialogs.messages) >= 2
        account_number = parse_account_number_from_alert(accept_dialogs.messages[-1])

        login_page.navigate()
        login_page.click_customer_login()
        customer_page = CustomerPage(page)
        customer_page._your_name_select().wait_for(state="visible")
        customer_page.login_as_customer(customer_label)

        account_page = AccountPage(page)
        account_page.page.wait_for_url(URL_ACCOUNT)
        assert account_page.has_logout_button()
        assert account_page.has_account_info(account_number=account_number or None)
        content = account_page.get_page_content_text()
        assert BALANCE_LABEL in content and "0" in content
        assert CURRENCY_DOLLAR in content


# --- TC6: Each next customer has Customer ID = previous + 1 ---


class TestTC6CustomerIdSequential:
    """TC6 – Sequential customer IDs."""

    def test_second_customer_id_equals_first_plus_one(
        self, page, login_page: LoginPage, accept_dialogs
    ) -> None:
        """Create two customers; second customer id = first + 1."""
        add_page = go_to_manager_add_customer(page, login_page)
        add_page.add_customer(TC6_FIRST_NAME, TC6_LAST_NAME, TC6_POST_CODE)
        assert len(accept_dialogs.messages) >= 1
        first_id = parse_customer_id_from_alert(accept_dialogs.messages[-1])
        assert first_id is not None

        add_page.navigate()
        add_page.add_customer(TC6_SECOND_FIRST_NAME, TC6_SECOND_LAST_NAME, TC6_SECOND_POST_CODE)
        assert len(accept_dialogs.messages) >= 2
        second_id = parse_customer_id_from_alert(accept_dialogs.messages[-1])
        assert second_id is not None
        assert second_id == first_id + 1
