#!/usr/bin/env bash
# Run single test: customer can log in and see account (with HTML report and video)
set -e
cd "$(dirname "$0")"
pytest tests/test_customer_login.py::TestCustomerLoginFlow::test_customer_can_log_in_and_see_account \
  --html=report.html \
  --video=on \
  -v
