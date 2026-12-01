import time
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.tasks_page import TasksPage


def _unique_credentials():
    ts = int(time.time() * 1000)
    return f"yusra_{ts}", "Pass12345!"


class TestAuthenticationUI:
    def test_register_and_login_success(self, driver, base_url):
        username, password = _unique_credentials()
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)

        register_page.open_register_page(base_url)
        register_page.register(username, password)

        assert (
            f"Welcome, {username}! Registration successful. Please log in."
            in register_page.get_flash_message()
        )
        assert "/login" in driver.current_url

        login_page.open_login_page(base_url)
        login_page.login(username, password)

        assert "Login successful!" in tasks_page.get_flash_message()
        assert f"Welcome, {username}!" in tasks_page.get_welcome_message()

    def test_duplicate_username_registration_rejected(self, driver, base_url):
        username, password = _unique_credentials()
        register_page = RegisterPage(driver)

        register_page.open_register_page(base_url)
        register_page.register(username, password)

        register_page.open_register_page(base_url)
        register_page.register(username, password)

        assert (
            "Username already taken, choose another."
            in register_page.get_flash_message()
        )

    def test_invalid_login_displays_error(self, driver, base_url):
        login_page = LoginPage(driver)
        login_page.open_login_page(base_url)
        login_page.login("unknown_user_99999", "WrongPass!")

        assert "Invalid credentials, please try again." in login_page.get_page_source()

    def test_logout_redirects_to_login(self, driver, base_url):
        username, password = _unique_credentials()
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)
        tasks_page = TasksPage(driver)

        register_page.open_register_page(base_url)
        register_page.register(username, password)

        login_page.open_login_page(base_url)
        login_page.login(username, password)

        tasks_page.logout()
        assert "/login" in driver.current_url
        assert "You have been logged out." in register_page.get_flash_message()