from src.todo import TodoApplication
import builtins

def test_add_task_invalid_date_format(monkeypatch, capsys):
    inputs = iter([
        "Test Title",
        "Test Description",
        "Work",
        "Low",
        "31-12-2023"
    ])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    app = TodoApplication()
    app.add_task()
    captured = capsys.readouterr().out
    assert "Invalid date format." in captured
    assert len(app.tasks) == 0
    assert app.next_id == 1
