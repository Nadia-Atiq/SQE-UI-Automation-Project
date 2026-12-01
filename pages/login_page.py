from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
    FLASH_MESSAGE = (By.CSS_SELECTOR, ".flash, .alert, [class*='flash']")

    def open_login_page(self, base_url):
        self.open_url(f"{base_url}/login")

    def login(self, username, password):
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click_element(self.SUBMIT_BUTTON)
        self.find_visible(self.FLASH_MESSAGE)