import pytest, time, uuid
from pages.nop_admin_login_page import NopAdminLoginPage
from pages.nop_customers_page import NopCustomersPage
from utils.config import ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD

@pytest.mark.skip(reason="Enable after confirming locators on the current demo build")
def test_nop_search_customer_by_email(driver):
    # login
    NopAdminLoginPage(driver).login(ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD)
    # search
    page = NopCustomersPage(driver)
    page.open_customers_list(ECOM_BASE_URL)
    rows = page.search_by_email("admin@yourstore.com")
    assert any("admin@yourstore.com" in r.text for r in rows)

@pytest.mark.skip(reason="Enable after confirming locators on the current demo build")
def test_nop_add_customer_then_search(driver):
    NopAdminLoginPage(driver).login(ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD)
    page = NopCustomersPage(driver)
    page.open_customers_list(ECOM_BASE_URL)

    new_email = f"auto_{uuid.uuid4().hex[:8]}@example.com"
    page.add_customer_basic(new_email, "P@ssw0rd!", "Auto", "User")
    time.sleep(1)  # small grace; grid reloads
    rows = page.search_by_email(new_email)
    assert any(new_email in r.text for r in rows)
