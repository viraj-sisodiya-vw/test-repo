from src.todo import TodoApplication
import builtins

def test_search_task_no_match(monkeypatch, capsys):
    app = TodoApplication()
    from src.todo import Task
    app.tasks.append(Task(1, "Test Title", "Desc", "Work", "High", "2023-12-31"))
    
    inputs = iter(["Nonexistent"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    
    app.search_task()
    
    captured = capsys.readouterr().out
    assert "No matching tasks found." in captured
