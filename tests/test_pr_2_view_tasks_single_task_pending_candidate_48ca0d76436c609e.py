from src.todo import TodoApplication, Task
import pytest

def test_view_tasks_single_task_pending(capsys):
    app = TodoApplication()
    task = Task(1, "Task A", "Desc A", "Work", "High", "2023-12-31")
    # task.completed defaults to False (Pending)
    app.tasks.append(task)
    app.view_tasks()
    out = capsys.readouterr().out
    # Header should be printed
    assert "--- All Tasks ---" in out
    # Verify the single task's details and pending status
    assert "Task ID: 1" in out
    assert "Title: Task A" in out
    assert "Status: Pending" in out
    # No completed status should appear
    assert "Status: Completed" not in out
    # Ensure the task list remains unchanged
    assert len(app.tasks) == 1
