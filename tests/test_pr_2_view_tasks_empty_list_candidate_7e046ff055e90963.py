from src.todo import TodoApplication, Task
import pytest

def test_view_tasks_empty_list(capsys):
    app = TodoApplication()
    # Ensure the task list is empty
    assert app.tasks == []
    app.view_tasks()
    captured = capsys.readouterr().out
    # Expected message for empty list
    assert "No tasks available." in captured
    # Header for non‑empty list should not appear
    assert "--- All Tasks ---" not in captured
    # The tasks list should remain unchanged
    assert app.tasks == []
