from src.todo import TodoApplication
import builtins

def test_add_task_invalid_priority_defaults_to_medium(monkeypatch, capsys):
    inputs = iter([
        "Test Title",
        "Test Description",
        "Work",
        "Urgent",
        "2023-12-31"
    ])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    app = TodoApplication()
    app.add_task()
    captured = capsys.readouterr().out
    assert "Invalid priority. Setting to Medium." in captured
    assert "Task added successfully." in captured
    assert len(app.tasks) == 1
    task = app.tasks[0]
    assert task.priority == "Medium"
    assert app.next_id == 2
