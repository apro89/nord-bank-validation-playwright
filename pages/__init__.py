# Page Object Model package

from pages.account_page import AccountPage
from pages.base_page import BasePage
from pages.customer_page import CustomerPage
from pages.login_page import LoginPage
from pages.manager_add_customer_page import ManagerAddCustomerPage
from pages.manager_customers_page import ManagerCustomersPage
from pages.manager_open_account_page import ManagerOpenAccountPage

__all__ = [
    "AccountPage",
    "BasePage",
    "CustomerPage",
    "LoginPage",
    "ManagerAddCustomerPage",
    "ManagerCustomersPage",
    "ManagerOpenAccountPage",
]
