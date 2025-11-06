from pages.nop_admin_login_page import NopAdminLoginPage
from utils.config import ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD

def test_nop_admin_login(driver):
    page = NopAdminLoginPage(driver)
    page.login(ECOM_BASE_URL, ECOM_ADMIN_EMAIL, ECOM_ADMIN_PASSWORD)
    # Basic sanity: Dashboard should be in title or header text
    assert "Dashboard" in driver.page_source or "dashboard" in driver.title.lower()
