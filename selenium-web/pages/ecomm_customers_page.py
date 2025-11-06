from selenium.webdriver.common.by import By
from .base_page import BasePage

class EcommCustomersPage(BasePage):
    # TODO: replace these with your real app locators
    MENU_CUSTOMERS = (By.ID, "menu_customers")         # placeholder
    SEARCH_EMAIL   = (By.ID, "search_email")           # placeholder
    BTN_SEARCH     = (By.ID, "btn_search")             # placeholder
    GRID_ROWS      = (By.CSS_SELECTOR, "table#grid tbody tr")
    BTN_ADD        = (By.ID, "btn_add")                # placeholder
    INPUT_FIRST    = (By.ID, "first_name")             # placeholder
    INPUT_LAST     = (By.ID, "last_name")              # placeholder
    INPUT_EMAIL    = (By.ID, "email")                  # placeholder
    INPUT_CITY     = (By.ID, "city")                   # placeholder
    BTN_SAVE       = (By.ID, "btn_save")               # placeholder
    TOAST          = (By.CLASS_NAME, "toast-message")  # placeholder

    def open_customers(self, url):
        self.go_to(url)
        # self.click(self.MENU_CUSTOMERS)   # if your app needs a menu click

    def search_by_email(self, email):
        self.type(self.SEARCH_EMAIL, email)
        self.click(self.BTN_SEARCH)
        return self.driver.find_elements(*self.GRID_ROWS)

    def add_customer(self, first, last, email, city):
        self.click(self.BTN_ADD)
        self.type(self.INPUT_FIRST, first)
        self.type(self.INPUT_LAST, last)
        self.type(self.INPUT_EMAIL, email)
        self.type(self.INPUT_CITY, city)
        self.click(self.BTN_SAVE)
