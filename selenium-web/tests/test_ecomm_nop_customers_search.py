import pytest
from pages.nop_admin_login_page import NopAdminLoginPage
from pages.nop_customers_page import NopCustomersPage
from utils.config import ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD

@pytest.mark.xfail(reason="Demo grid/AJAX is flaky; revisit with stable selectors or a different demo.")
def test_nop_search_customer_by_email(driver):
    NopAdminLoginPage(driver).login(ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD)
    page = NopCustomersPage(driver)
    page.open_customers_list(ECOM_BASE_URL)
    rows = page.load_all_customers()
    assert len(rows) >= 1, "No rows in customers grid."
    email = page.first_row_email()
    assert email, "Could not extract an email from the grid."
    page.search_by_email(email)
    filtered_rows = page._rows()
    assert any(email in r.text for r in filtered_rows), f"Email {email} not found after filtering."
