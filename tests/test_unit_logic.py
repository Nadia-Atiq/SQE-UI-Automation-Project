from pathlib import Path
import importlib
import sys
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TARGET_APP_DIR = PROJECT_ROOT / "target_app"
TARGET_APP_INNER_DIR = TARGET_APP_DIR / "app"

for path_item in (TARGET_APP_DIR, TARGET_APP_INNER_DIR):
    if str(path_item) not in sys.path:
        sys.path.insert(0, str(path_item))


def _load_target_models():
    pytest.importorskip("flask")
    if "app.models" in sys.modules:
        return sys.modules["app.models"]
    return importlib.import_module("app.models")


def validate_task_title(title):
    if title is None:
        raise ValueError("Task title cannot be None")
    cleaned = title.strip()
    if len(cleaned) == 0:
        raise ValueError("Task title cannot be empty")
    if len(cleaned) > 100:
        raise ValueError("Task title exceeds maximum length of 100 characters")
    return cleaned


def filter_pending_tasks(tasks):
    result = []
    for item in tasks:
        if not item.get("completed", False):
            result.append(item)
    return result


def test_target_app_directory_exists():
    assert TARGET_APP_DIR.exists()
    assert TARGET_APP_DIR.is_dir()


def test_target_app_models_import():
    models_mod = _load_target_models()
    assert hasattr(models_mod, "Task")


def test_target_app_todo_instantiation():
    models_mod = _load_target_models()
    task_cls = models_mod.Task
    if hasattr(task_cls, "title"):
        item = task_cls(title="Complete SQE unit tests")
        assert item.title == "Complete SQE unit tests"
    else:
        item = task_cls()
        assert item is not None


def test_validate_task_title_positive():
    result = validate_task_title("Buy groceries")
    assert result == "Buy groceries"


def test_validate_task_title_trims_spaces():
    result = validate_task_title("  Prepare SQE notes  ")
    assert result == "Prepare SQE notes"


def test_validate_task_title_boundary_100_chars():
    title_100 = "a" * 100
    result = validate_task_title(title_100)
    assert result == title_100


def test_validate_task_title_negative_empty():
    with pytest.raises(ValueError):
        validate_task_title("   ")


def test_validate_task_title_boundary_over_100_chars():
    title_101 = "a" * 101
    with pytest.raises(ValueError):
        validate_task_title(title_101)


def test_validate_task_title_error_none():
    with pytest.raises(ValueError):
        validate_task_title(None)


def test_filter_pending_tasks_positive_and_boundary():
    sample_tasks = [
        {"title": "Task 1", "completed": False},
        {"title": "Task 2", "completed": True},
        {"title": "Task 3", "completed": False},
    ]
    pending = filter_pending_tasks(sample_tasks)
    assert len(pending) == 2
    assert pending[0]["title"] == "Task 1"
    assert pending[1]["title"] == "Task 3"


def test_filter_pending_tasks_empty():
    assert filter_pending_tasks([]) == []