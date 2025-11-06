from pathlib import Path
from selenium.webdriver.common.by import By
from .base_page import BasePage

class MockCustomersPage(BasePage):
    H1 = (By.TAG_NAME, "h1")
    SEARCH_EMAIL = (By.ID, "search_email")
    BTN_SEARCH = (By.ID, "btn_search")
    BTN_RESET = (By.ID, "btn_reset")
    GRID_ROWS = (By.CSS_SELECTOR, "#grid tbody tr")
    BTN_ADD = (By.ID, "btn_add")
    INPUT_FIRST = (By.ID, "first_name")
    INPUT_LAST = (By.ID, "last_name")
    INPUT_EMAIL = (By.ID, "email")
    INPUT_CITY = (By.ID, "city")
    TOAST = (By.ID, "toast")

    def open(self, project_root: Path):
        file_url = (project_root / "selenium-web" / "mock" / "customers.html").resolve().as_uri()
        self.go_to(file_url)
        self.wait_visible(self.H1)

    def rows(self):
        return self.driver.find_elements(*self.GRID_ROWS)

    def search_by_email(self, email):
        self.type(self.SEARCH_EMAIL, email)
        self.click(self.BTN_SEARCH)
        return self.rows()

    def reset(self):
        self.click(self.BTN_RESET)

    def add_customer(self, first, last, email, city):
        self.type(self.INPUT_FIRST, first)
        self.type(self.INPUT_LAST, last)
        self.type(self.INPUT_EMAIL, email)
        self.type(self.INPUT_CITY, city)
        self.click(self.BTN_ADD)
        # toast briefly appears
        self.wait_visible(self.TOAST)
