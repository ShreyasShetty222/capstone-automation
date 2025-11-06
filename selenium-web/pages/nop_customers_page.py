from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from .base_page import BasePage

class NopCustomersPage(BasePage):
    LIST_URL = "/Admin/Customer/List"

    # Left menu
    MENU_ROOT_CUSTOMERS = (By.XPATH, "//p[normalize-space()='Customers']/ancestor::a[1]")
    SUBMENU_CUSTOMERS   = (By.XPATH, "//a[contains(@href, '/Admin/Customer/List')][.//p[normalize-space()='Customers'] or normalize-space()='Customers']")

    # Page essentials
    PAGE_HEADER = (By.CSS_SELECTOR, "div.content-header h1, h1")   # should contain "Customers"
    BTN_SEARCH  = (By.ID, "search-customers")

    def open_customers_list(self, base_admin_url):
        """
        Try: open via sidebar menu (more reliable), then fallback to direct URL.
        Consider the page 'ready' when header and Search button are present.
        """
        # attempt via menu
        try:
            # Ensure we are on dashboard first
            self.wait_dom_ready()
            # expand/open Customers root
            self.click(self.MENU_ROOT_CUSTOMERS)
            # click sub menu 'Customers'
            self.click(self.SUBMENU_CUSTOMERS)
            # wait for URL & essentials
            self.wait_url_contains("/Admin/Customer/List")
        except Exception:
            # fallback: direct URL
            self.go_to(base_admin_url.rstrip("/") + self.LIST_URL)
            self.wait_url_contains("/Admin/Customer/List")

        # minimal elements that mean the page is actually ready
        self.wait_visible(self.PAGE_HEADER)
        self.wait_visible(self.BTN_SEARCH)
        self.wait_ajax_idle()

    def page_is_ready(self):
        try:
            self.wait_visible(self.PAGE_HEADER)
            self.wait_visible(self.BTN_SEARCH)
            return True
        except Exception:
            return False
