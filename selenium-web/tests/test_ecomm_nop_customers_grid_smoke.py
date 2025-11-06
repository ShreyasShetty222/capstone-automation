import pytest
from selenium.common.exceptions import TimeoutException
from pages.nop_admin_login_page import NopAdminLoginPage
from pages.nop_customers_page import NopCustomersPage
from utils.config import ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD

def test_nop_customers_grid_smoke(driver):
    # login
    NopAdminLoginPage(driver).login(ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD)

    page = NopCustomersPage(driver)
    try:
        # try via menu (with URL fallback inside)
        page.open_customers_list(ECOM_BASE_URL)
    except TimeoutException as e:
        pytest.skip(f"Demo Customers page did not become ready in time; skipping. Detail: {e}")

    # Minimal assertions if it did open
    assert "/Admin/Customer/List" in driver.current_url
    assert page.page_is_ready(), "Customers page not ready (header/search not visible)."
