from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        try:
            clickable = self.wait.until(EC.element_to_be_clickable(locator))
            clickable.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text: str):
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        element = self.find_visible(locator)
        return element.text.strip()

    def get_page_source(self) -> str:
        return self.driver.page_source