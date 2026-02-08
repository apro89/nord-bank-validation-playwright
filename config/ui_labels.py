"""
UI labels and text used in tests. Single place to keep and reuse across tests.
"""

from typing import Final

# Login / landing page
CUSTOMER_LOGIN: Final[str] = "Customer Login"
BANK_MANAGER_LOGIN: Final[str] = "Bank Manager Login"
HOME: Final[str] = "Home"

# Customer selection (Your Name dropdown)
YOUR_NAME: Final[str] = "Your Name"
AT_LEAST_ONE_CUSTOMER_MESSAGE: Final[str] = "At least one customer should be available"

# Alert message keywords (substrings checked in success alerts)
ALERT_KEYWORD_ACCOUNT: Final[str] = "account"
ALERT_KEYWORD_ADDED: Final[str] = "added"
ALERT_KEYWORD_CUSTOMER: Final[str] = "customer"
ALERT_KEYWORD_CUSTOMER_ID: Final[str] = "customer id"
ALERT_KEYWORD_SUCCESS: Final[str] = "success"

# Account page (customer view)
LOGOUT: Final[str] = "Logout"
PLEASE_OPEN_ACCOUNT_MESSAGE: Final[str] = "Please open an account with us."
ACCOUNT_NUMBER_LABEL: Final[str] = "Account Number"
BALANCE_LABEL: Final[str] = "Balance"
CURRENCY_LABEL: Final[str] = "Currency"

# Manager dashboard buttons (after Bank Manager Login)
ADD_CUSTOMER: Final[str] = "Add Customer"
OPEN_ACCOUNT: Final[str] = "Open Account"
CUSTOMERS: Final[str] = "Customers"

# Open Account / Account page (currency option)
CURRENCY_DOLLAR: Final[str] = "Dollar"
MANAGER_BUTTON_LABELS: Final[tuple[str, ...]] = (
    ADD_CUSTOMER,
    OPEN_ACCOUNT,
    CUSTOMERS,
)

# Add Customer form (TC1 sample data)
TC1_FIRST_NAME: Final[str] = "Oleksii"
TC1_LAST_NAME: Final[str] = "Prohorec"
TC1_POST_CODE: Final[str] = "E1 7854"

# Add Customer form (TC2 – search/delete test data)
TC2_FIRST_NAME: Final[str] = "SearchDelete"
TC2_LAST_NAME: Final[str] = "Test"
TC2_POST_CODE: Final[str] = "SD123"

# Add Customer form (TC3 – Dollar account test data)
TC3_FIRST_NAME: Final[str] = "Dollar"
TC3_LAST_NAME: Final[str] = "Account"
TC3_POST_CODE: Final[str] = "DA456"

# Add Customer form (TC4 – customer without account test data)
TC4_FIRST_NAME: Final[str] = "NoAccount"
TC4_LAST_NAME: Final[str] = "User"
TC4_POST_CODE: Final[str] = "NA789"

# Add Customer form (TC5 – customer with account test data)
TC5_FIRST_NAME: Final[str] = "WithAccount"
TC5_LAST_NAME: Final[str] = "User"
TC5_POST_CODE: Final[str] = "WA321"

# Add Customer form (TC6 – sequential customer ID test data)
TC6_FIRST_NAME: Final[str] = "Seq1"
TC6_LAST_NAME: Final[str] = "User"
TC6_POST_CODE: Final[str] = "SQ001"
TC6_SECOND_FIRST_NAME: Final[str] = "Seq2"
TC6_SECOND_LAST_NAME: Final[str] = "User"
TC6_SECOND_POST_CODE: Final[str] = "SQ002"
