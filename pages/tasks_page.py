from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class TasksPage(BasePage):
    TASKS_CONTAINER = (By.CSS_SELECTOR, "div.tasks-box")
    TASK_TITLE_INPUT = (By.CSS_SELECTOR, "form.task-form input[name='title']")
    ADD_TASK_BUTTON = (By.CSS_SELECTOR, "form.task-form button[type='submit']")
    CLEAR_ALL_BUTTON = (By.CSS_SELECTOR, "button.btn-clear")
    NEXT_STATUS_BUTTON = (By.CSS_SELECTOR, "table.task-table button.btn-small")
    DELETE_TASK_BUTTON = (By.CSS_SELECTOR, "table.task-table button.btn-del")
    STATUS_BADGE = (By.CSS_SELECTOR, "table.task-table span.badge")
    PROFILE_LINK = (By.CSS_SELECTOR, "nav a.profile-link")
    LOGOUT_LINK = (By.CSS_SELECTOR, "nav a[href*='logout']")
    FLASH_MESSAGE = (By.CSS_SELECTOR, ".flash")
    WELCOME_MESSAGE = (By.CSS_SELECTOR, ".welcome-message")
    EMPTY_STATE_TEXT = (
        By.XPATH,
        "//div[@class='tasks-box']//p[contains(text(), 'No tasks available.')]",
    )

    def open_tasks_page(self, base_url):
        self.open_url(f"{base_url}/")

    def add_task(self, title):
        self.type_text(self.TASK_TITLE_INPUT, title)
        self.click_element(self.ADD_TASK_BUTTON)

    def toggle_first_task(self):
        self.click_element(self.NEXT_STATUS_BUTTON)

    def wait_for_status(self, expected_status):
        return self.wait.until(
            EC.text_to_be_present_in_element(self.STATUS_BADGE, expected_status)
        )

    def wait_for_task_text(self, text):
        return self.wait.until(
            EC.text_to_be_present_in_element(self.TASKS_CONTAINER, text)
        )

    def delete_first_task(self):
        self.click_element(self.DELETE_TASK_BUTTON)
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()

    def clear_all_tasks(self):
        self.click_element(self.CLEAR_ALL_BUTTON)

    def go_to_profile(self):
        self.click_element(self.PROFILE_LINK)

    def logout(self):
        self.click_element(self.LOGOUT_LINK)

    def get_flash_message(self):
        return self.get_text(self.FLASH_MESSAGE)

    def get_welcome_message(self):
        return self.get_text(self.WELCOME_MESSAGE)

    def is_empty_state_visible(self):
        return self.find_visible(self.EMPTY_STATE_TEXT).is_displayed()

    def has_text(self, text):
        return text in self.get_page_source()