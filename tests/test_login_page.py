"""
Tests for the XYZ Bank login/landing page.
"""

from playwright.sync_api import Page

from config.hash_paths import HASH_PATH_CUSTOMER
from config.ui_labels import MANAGER_BUTTON_LABELS, YOUR_NAME
from pages.login_page import LoginPage
from helpers import assert_button_visible


class TestLoginPageLoad:
    """Verify login page loads and shows expected elements."""

    def test_login_page_displays_both_login_options(self, login_page: LoginPage) -> None:
        """Customer Login and Bank Manager Login buttons are visible."""
        assert login_page.is_customer_login_visible()
        assert login_page.is_bank_manager_login_visible()

    def test_login_page_displays_heading(self, login_page: LoginPage) -> None:
        """XYZ Bank heading is visible."""
        assert login_page.is_heading_visible()

    def test_customer_login_navigates_to_customer_selection(
        self, login_page: LoginPage, page
    ) -> None:
        """Clicking Customer Login goes to customer selection screen."""
        login_page.click_customer_login()
        # Customer selection screen has "Your Name" dropdown (Login may be disabled until selection)
        page.get_by_text(YOUR_NAME).first.wait_for(state="visible")
        assert login_page.get_current_hash_path() == HASH_PATH_CUSTOMER

    def test_bank_manager_login_navigates_to_manager_section(
        self, login_page: LoginPage, page: Page
    ) -> None:
        """Clicking Bank Manager Login shows manager options."""
        login_page.click_bank_manager_login()
        for label in MANAGER_BUTTON_LABELS:
            assert_button_visible(page, label)

