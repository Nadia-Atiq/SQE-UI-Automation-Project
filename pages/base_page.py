from selenium.common.exceptions import StaleElementReferenceException, WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        self.driver.get(url)

    def find_visible(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element

    def click_element(self, locator):
        for attempt in range(2):
            try:
                element = self.find_visible(locator)
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", element
                )
                clickable = self.wait.until(EC.element_to_be_clickable(locator))
                clickable.click()
                return
            except (StaleElementReferenceException, WebDriverException):
                if attempt == 1:
                    element = self.find_visible(locator)
                    self.driver.execute_script("arguments[0].click();", element)

    def type_text(self, locator, text):
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        element = self.find_visible(locator)
        return element.text

    def get_page_source(self):
        return self.driver.page_source