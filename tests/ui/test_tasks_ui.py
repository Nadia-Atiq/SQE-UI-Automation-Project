import time
import pytest
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.tasks_page import TasksPage


@pytest.fixture
def logged_in_session(driver, base_url):
    ts = int(time.time() * 1000)
    username = f"todo_user_{ts}"
    password = "Pass12345!"

    register_page = RegisterPage(driver)
    register_page.open_register_page(base_url)
    register_page.register(username, password)

    login_page = LoginPage(driver)
    login_page.open_login_page(base_url)
    login_page.login(username, password)

    return TasksPage(driver), username


class TestTasksWorkflowUI:
    def test_unauthenticated_user_redirected_to_login(self, driver, base_url):
        tasks_page = TasksPage(driver)
        tasks_page.open_tasks_page(base_url)
        assert "/login" in driver.current_url

    def test_new_user_sees_empty_tasks_message(self, logged_in_session):
        tasks_page, _ = logged_in_session
        assert tasks_page.is_empty_state_visible()

    def test_add_new_task_displays_on_dashboard(self, logged_in_session):
        tasks_page, _ = logged_in_session
        task_title = "Finish SQE Selenium UI Automation"
        tasks_page.add_task(task_title)

        assert "Task added successfully!" in tasks_page.get_flash_message()
        assert tasks_page.wait_for_task_text(task_title)
        assert tasks_page.wait_for_status("Pending")

    def test_toggle_task_status_cycles_states(self, logged_in_session):
        tasks_page, _ = logged_in_session
        tasks_page.add_task("Status Cycle Verification Task")
        assert tasks_page.wait_for_status("Pending")

        tasks_page.toggle_first_task()
        assert tasks_page.wait_for_status("Working")

        tasks_page.toggle_first_task()
        assert tasks_page.wait_for_status("Done")

    def test_delete_single_task_removes_item(self, logged_in_session):
        tasks_page, _ = logged_in_session
        task_title = "Temporary Task For Deletion"
        tasks_page.add_task(task_title)
        assert tasks_page.wait_for_task_text(task_title)

        tasks_page.delete_first_task()
        assert "Task deleted." in tasks_page.get_flash_message()
        assert tasks_page.is_empty_state_visible()

    def test_clear_all_tasks_empties_list(self, logged_in_session):
        tasks_page, _ = logged_in_session
        tasks_page.add_task("Batch Task One")
        assert tasks_page.wait_for_task_text("Batch Task One")
        tasks_page.add_task("Batch Task Two")
        assert tasks_page.wait_for_task_text("Batch Task Two")

        tasks_page.clear_all_tasks()
        tasks_page.wait.until(
            lambda d: "All tasks cleared!" in tasks_page.get_flash_message()
        )
        assert "All tasks cleared!" in tasks_page.get_flash_message()
        assert tasks_page.is_empty_state_visible()

    def test_profile_page_displays_logged_in_username(self, logged_in_session, driver):
        tasks_page, username = logged_in_session
        tasks_page.go_to_profile()

        assert "/profile" in driver.current_url
        assert tasks_page.has_text(username)