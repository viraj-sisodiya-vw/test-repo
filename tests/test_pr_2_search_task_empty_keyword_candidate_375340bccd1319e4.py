from src.todo import TodoApplication
import builtins

def test_search_task_empty_keyword(monkeypatch, capsys):
    app = TodoApplication()
    # Add tasks manually to avoid input complexity for setup
    from src.todo import Task
    app.tasks.append(Task(1, "Alpha", "Desc", "Work", "High", "2023-12-31"))
    app.tasks.append(Task(2, "Beta", "Desc", "Work", "High", "2023-12-31"))
    
    inputs = iter([""])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    
    app.search_task()
    
    captured = capsys.readouterr().out
    assert "Task ID: 1" in captured
    assert "Task ID: 2" in captured
    assert "No matching tasks found." not in captured
