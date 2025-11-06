from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import BASE_TIMEOUT

class BasePage:
    def __init__(self, driver, timeout=BASE_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def go_to(self, url):
        self.driver.get(url)
        self.wait_dom_ready()

    def wait_dom_ready(self):
        # wait for document complete
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def wait_ajax_idle(self):
        # wait until jQuery ajax queue is empty (or jQuery absent)
        def _idle(d):
            try:
                return d.execute_script("return (window.jQuery ? jQuery.active === 0 : true)") is True
            except Exception:
                return True
        self.wait.until(_idle)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        self.wait_clickable(locator).click()

    def type(self, locator, text, clear_first=True):
        el = self.wait_visible(locator)
        if clear_first:
            el.clear()
        el.send_keys(text)

    def wait_url_contains(self, fragment):
        return self.wait.until(EC.url_contains(fragment))
