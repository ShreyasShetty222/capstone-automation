from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

class NopAdminLoginPage(BasePage):
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    DASHBOARD_H1 = (By.CSS_SELECTOR, "div.content-header h1, h1")

    def login(self, url, email, password):
        self.go_to(url)
        # Ensure fields get the exact creds (overrides any prefill)
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

        # Wait for either dashboard or admin URL
        try:
            self.wait.until(
                lambda d: "/admin" in d.current_url.lower()
                or d.find_elements(*self.DASHBOARD_H1)
            )
        except TimeoutException:
            raise TimeoutException("Login did not reach Dashboard or /admin URL in time")
