# XYZ Bank (GlobalSQA) E2E Tests

Automated end-to-end tests for the [GlobalSQA AngularJS Banking Project](https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login) using **Python**, **pytest**, and **Playwright**.

## Approach

- **Page Object Model (POM)**: UI structure and actions live in `pages/` (e.g. `LoginPage`, `CustomerPage`). Tests stay short and readable; changes to the app require updates in one place.
- **Central config**: `config/settings.py` holds base URL and timeouts. Override via env vars (`BANKING_BASE_URL`, `PLAYWRIGHT_TIMEOUT_MS`) for different environments.
- **Fixtures**: `conftest.py` provides a ready-to-use `login_page` and configures Playwright (viewport, base URL). New tests can reuse these without repeating setup.
- **Stable selectors**: Prefer `get_by_role()` and `get_by_label()` so tests are resilient to class and DOM changes.
- **Scalability**: Add new pages under `pages/`, new tests under `tests/`, and optional markers (e.g. `@pytest.mark.slow`) in `pytest.ini`.

## Requirements

- Python 3.10+
- pip

## Setup

```bash
# Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers (one-time)
playwright install chromium
```

## Running tests

```bash
# Run all tests (headless)
pytest

# Run with visible browser
pytest --headed

# Run a specific file or test
pytest tests/test_login_page.py
pytest tests/test_login_page.py::TestLoginPageLoad::test_login_page_displays_heading

# Generate HTML report (optional)
pytest --html=report.html --self-contained-html

# HTML report with video for each test (pass and fail)
pytest --html=report.html --video=on
# Custom artifacts directory (default is test-results/)
pytest --html=report.html --video=on --output=my-results

# All tests with HTML report and video
pytest tests/  --html=report.html --video=on
# Open in browser (macOS):  open report.html
# Videos/screenshots live in the output dir only; the HTML report links to them (does not embed).
```

## Project structure

```
.
├── config/
│   └── settings.py      # Base URL, timeouts, env overrides
├── pages/
│   ├── base_page.py     # Shared navigation and helpers
│   ├── login_page.py    # Login landing (Customer / Manager)
│   └── customer_page.py # Customer selection and login
├── tests/
│   ├── test_login_page.py    # Login page load and navigation
│   └── test_customer_login.py# Full customer login flow
├── conftest.py          # Pytest and Playwright fixtures
├── pytest.ini           # Pytest config and markers
├── requirements.txt
└── README.md
```

## Tests included

| Test | Description |
|------|-------------|
| `test_login_page_displays_both_login_options` | Login page shows Customer Login and Bank Manager Login |
| `test_login_page_displays_heading` | XYZ Bank heading is visible |
| `test_customer_login_navigates_to_customer_selection` | Customer Login opens customer selection screen |
| `test_bank_manager_login_navigates_to_manager_section` | Bank Manager Login shows Add Customer, Open Account, Customers |
| `test_customer_can_log_in_and_see_account` | Select customer → Login → account page with Logout visible |
| `test_add_customer_success_and_alert` | TC1: Add customer on Manager; success alert with customer id |
| `test_create_then_search_then_delete_customer` | TC2: Create customer, find on Manager list, delete, verify removed |
| `test_create_customer_and_open_dollar_account` | TC3: Create customer, open Dollar account; success alert |
| `test_customer_without_account_sees_message` | TC4: Customer without account sees "Please open an account with us." |
| `test_customer_with_account_sees_balance_and_currency` | TC5: Customer with Dollar account sees Account Number, Balance 0, Currency Dollar |
| `test_second_customer_id_equals_first_plus_one` | TC6: Two customers created; second customer ID = first + 1 |

## Environment variables

| Variable | Default | Description |
|----------|--------|-------------|
| `BANKING_BASE_URL` | GlobalSQA Banking Project URL | Base URL of the app |
| `PLAYWRIGHT_TIMEOUT_MS` | 10000 | Default action timeout (ms) |
| `PLAYWRIGHT_NAV_TIMEOUT_MS` | 15000 | Navigation timeout (ms) |

## Troubleshooting

- **Browser fails to launch**: Ensure Playwright browsers are installed: `playwright install chromium`. In restricted environments (e.g. some CI/sandboxes), run with full permissions or use a Docker image that includes Playwright.
- **Import errors**: Run pytest from the project root so `pythonpath = .` in `pytest.ini` resolves `config` and `pages` correctly.
