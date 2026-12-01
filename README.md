# SQE-UI-Automation-Project

Automated UI and unit testing framework for **Flask-TODO-APP** (`target_app/`) built with **pytest**, **Selenium WebDriver**, the **Page Object Model (POM)** pattern, and **GitHub Actions** CI.

## Project Structure

```text
SQE-UI-Automation-Project/
├── .github/workflows/   # GitHub Actions CI workflows
├── pages/               # Page Object Model classes (BasePage, LoginPage, RegisterPage, TasksPage)
├── target_app/          # Target Flask-TODO-APP application under test
├── tests/
│   ├── ui/              # Selenium browser UI tests (auth and task workflows)
│   ├── conftest.py      # Shared pytest fixtures
│   └── test_unit_logic.py
├── pytest.ini           # pytest configuration
└── requirements.txt     # Python dependencies
```

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   *(If PowerShell blocks script execution, run `Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process` first or use `venv\Scripts\activate.bat` in Command Prompt.)*

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Running Tests

Run unit tests:
```powershell
pytest tests/test_unit_logic.py -v
```

Run Selenium UI tests:
```powershell
pytest tests/ui -v
```

Run the full test suite:
```powershell
pytest -v
```

## Team Responsibilities

- **Nadia Atiq:** Repository setup and structure, `BasePage` & `LoginPage` POM classes, and unit test logic (`tests/test_unit_logic.py`).
- **Yusra Malik:** Additional POM classes, pytest fixtures (`conftest.py`), Selenium UI test suites, and CI integration.
