try:
    from .validation import (
        validate_due_date,
        validate_task_description,
        validate_task_title,
    )
except ImportError:
    try:
        from validation import (
            validate_due_date,
            validate_task_description,
            validate_task_title,
        )
    except ImportError:
        import importlib.util
        from pathlib import Path

        _validation_path = Path(__file__).resolve().with_name("validation.py")
        _validation_spec = importlib.util.spec_from_file_location("_task_manager_validation", _validation_path)
        if _validation_spec is None or _validation_spec.loader is None:
            raise ImportError("Could not load validation.py")
        _validation = importlib.util.module_from_spec(_validation_spec)
        _validation_spec.loader.exec_module(_validation)
        validate_due_date = _validation.validate_due_date
        validate_task_description = _validation.validate_task_description
        validate_task_title = _validation.validate_task_title


tasks = [{
    "title": "Groceries",
    "description": "Shop at Market Basket for food",
    "due_date": "2024-06-26",
    "completed": True
}]


def add_task(title, description, due_date, task_list=None):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    if task_list is None:
        task_list = tasks

    task_list.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    })
    print("Task added successfully!")


def mark_task_as_complete(index, task_list=None):
    if task_list is None:
        task_list = tasks
    if not isinstance(index, int) or index < 0 or index >= len(task_list):
        raise IndexError("Invalid task index.")

    task_list[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(task_list=None):
    if task_list is None:
        task_list = tasks

    pending_tasks = [task for task in task_list if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
    else:
        for index, task in enumerate(task_list):
            if not task["completed"]:
                print(f"{index}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending_tasks


def calculate_progress(task_list=None):
    if task_list is None:
        task_list = tasks

    total_tasks = len(task_list)
    if total_tasks == 0:
        return 0.0

    completed_tasks = sum(1 for task in task_list if task["completed"])
    return (completed_tasks / total_tasks) * 100
