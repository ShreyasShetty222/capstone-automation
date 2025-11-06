from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class HerokuLoginPage(BasePage):
    USER = (By.ID, "username")
    PASS = (By.ID, "password")
    BTN  = (By.CSS_SELECTOR, "button[type=submit]")
    FLASH = (By.ID, "flash")

    def open_and_login(self, url, username, password):
        self.go_to(url)
        self.type(self.USER, username)
        self.type(self.PASS, password)
        self.click(self.BTN)
        # return flash message text
        alert = self.wait.until(EC.visibility_of_element_located(self.FLASH))
        return alert.text
