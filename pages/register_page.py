from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, ".register-box button[type='submit']")
    FLASH_MESSAGE = (By.CSS_SELECTOR, ".flash")

    def open_register_page(self, base_url):
        self.open_url(f"{base_url}/register")

    def register(self, username: str, password: str):
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click_element(self.SUBMIT_BUTTON)
        self.find_visible(self.FLASH_MESSAGE)

    def get_flash_message(self):
        return self.get_text(self.FLASH_MESSAGE)