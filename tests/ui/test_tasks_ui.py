import uuid
import pytest
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.tasks_page import TasksPage


class TestTasksWorkflowUI:
    @pytest.fixture
    def logged_in_tasks_page(self, driver, base_url):
        username = f"taskuser_{uuid.uuid4().hex[:8]}"
        password = "Password123!"

        register_page = RegisterPage(driver)
        register_page.open_register(base_url)
        register_page.register(username, password)

        login_page = LoginPage(driver)
        login_page.open_login(base_url)
        login_page.login(username, password)

        tasks_page = TasksPage(driver)
        tasks_page.wait.until(lambda d: "Login successful!" in tasks_page.get_flash_message())
        return tasks_page, username

    def test_unauthenticated_user_redirected_to_login(self, driver, base_url):
        tasks_page = TasksPage(driver)
        tasks_page.open_dashboard(base_url)
        assert "/login" in driver.current_url

    def test_new_user_sees_empty_tasks_message(self, logged_in_tasks_page):
        tasks_page, _ = logged_in_tasks_page
        assert tasks_page.is_empty_message_displayed()

    def test_add_new_task_displays_on_dashboard(self, logged_in_tasks_page):
        tasks_page, _ = logged_in_tasks_page
        task_title = "Complete SQE Selenium Suite"
        tasks_page.add_task(task_title)

        tasks_page.wait.until(
            lambda d: "Task added successfully!" in tasks_page.get_flash_message()
        )
        assert "Task added successfully!" in tasks_page.get_flash_message()
        assert task_title in tasks_page.get_page_source()

    def test_toggle_task_status_cycles_states(self, logged_in_tasks_page):
        tasks_page, _ = logged_in_tasks_page
        tasks_page.add_task("Status Cycle Task")
        tasks_page.wait.until(
            lambda d: "Task added successfully!" in tasks_page.get_flash_message()
        )

        assert tasks_page.get_first_task_status() == "Pending"
        tasks_page.toggle_first_task_status()
        assert tasks_page.get_first_task_status() == "Working"
        tasks_page.toggle_first_task_status()
        assert tasks_page.get_first_task_status() == "Done"

    def test_delete_single_task_removes_item(self, logged_in_tasks_page):
        tasks_page, _ = logged_in_tasks_page
        task_title = "Task To Delete"
        tasks_page.add_task(task_title)
        tasks_page.wait.until(
            lambda d: "Task added successfully!" in tasks_page.get_flash_message()
        )

        tasks_page.delete_first_task()
        tasks_page.wait.until(
            lambda d: "Task deleted!" in tasks_page.get_flash_message()
        )
        assert task_title not in tasks_page.get_page_source()

    def test_clear_all_tasks_empties_list(self, logged_in_tasks_page):
        tasks_page, _ = logged_in_tasks_page
        tasks_page.add_task("Task One")
        tasks_page.wait.until(
            lambda d: "Task added successfully!" in tasks_page.get_flash_message()
        )
        tasks_page.add_task("Task Two")
        tasks_page.wait.until(
            lambda d: "Task Two" in tasks_page.get_page_source()
        )

        tasks_page.clear_all_tasks()
        tasks_page.wait.until(
            lambda d: "All tasks cleared!" in tasks_page.get_flash_message()
        )
        assert tasks_page.is_empty_message_displayed()

    def test_profile_page_displays_logged_in_username(self, logged_in_tasks_page):
        tasks_page, username = logged_in_tasks_page
        tasks_page.go_to_profile()
        assert "/profile" in tasks_page.driver.current_url
        assert username in tasks_page.get_page_source()