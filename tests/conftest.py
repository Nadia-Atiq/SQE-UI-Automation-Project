import os
import sys
import threading
import time
import urllib.request
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "http://127.0.0.1:5000"
PROJECT_ROOT = Path(__file__).resolve().parent.parent
TARGET_APP_DIR = PROJECT_ROOT / "target_app"

if str(TARGET_APP_DIR) not in sys.path:
    sys.path.insert(0, str(TARGET_APP_DIR))


def _wait_for_server(url: str, timeout: int = 15) -> bool:
    start = time.time()
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(url) as response:
                if response.status < 500:
                    return True
        except Exception:
            time.sleep(0.3)
    return False


@pytest.fixture(scope="session", autouse=True)
def flask_server():
    """Run target_app Flask server in a background daemon thread."""
    from app import create_app, db

    os.makedirs(TARGET_APP_DIR / "instance", exist_ok=True)
    flask_app = create_app()
    flask_app.config["TESTING"] = True

    with flask_app.app_context():
        db.create_all()

    server_thread = threading.Thread(
        target=lambda: flask_app.run(
            host="127.0.0.1", port=5000, debug=False, use_reloader=False
        ),
        daemon=True,
    )
    server_thread.start()

    if not _wait_for_server(BASE_URL):
        pytest.fail(f"Flask server failed to start on {BASE_URL}")

    yield BASE_URL


@pytest.fixture(scope="function")
def base_url(flask_server):
    return flask_server


@pytest.fixture(scope="function")
def driver(flask_server):
    """Provide an isolated Chrome WebDriver instance per UI test."""
    options = Options()
    if os.getenv("CI") == "true" or os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    web_driver = webdriver.Chrome(options=options)
    yield web_driver
    web_driver.quit()