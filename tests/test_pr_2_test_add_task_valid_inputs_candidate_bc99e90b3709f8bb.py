from src.todo import TodoApplication
import builtins

def test_add_task_valid_inputs(monkeypatch, capsys):
    inputs = iter([
        "Test Title",
        "Test Description",
        "Work",
        "High",
        "2023-12-31"
    ])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    app = TodoApplication()
    app.add_task()
    captured = capsys.readouterr().out
    assert "Task added successfully." in captured
    assert len(app.tasks) == 1
    task = app.tasks[0]
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.category == "Work"
    assert task.priority == "High"
    assert task.due_date == "2023-12-31"
    assert task.completed is False
    assert app.next_id == 2
