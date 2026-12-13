import importlib.util
from pathlib import Path

_validation_path = Path(__file__).resolve().with_name("validation.py")
_validation_spec = importlib.util.spec_from_file_location("_validation", _validation_path)
if _validation_spec is None or _validation_spec.loader is None:
    raise ImportError("Could not load validation.py")
_validation = importlib.util.module_from_spec(_validation_spec)
_validation_spec.loader.exec_module(_validation)

validate_task_due_date = _validation.validate_task_due_date
validate_task_description = _validation.validate_task_description
validate_task_title = _validation.validate_task_title


# Define tasks list
tasks = [{"title": "Groceries",
          "description": "Shop at Market Basket for food",
          "due_date": "2024-06-26",
          "completed": True
         }]

# Implement add_task function
def add_task(title, description, due_date, tasks=None):
    validate_task_title(title)
    validate_task_description(description)
    validate_task_due_date(due_date)
    if tasks is None:
        tasks = globals()["tasks"]
    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    })
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=None):
    if tasks is None:
        tasks = globals()["tasks"]
    if index < 0 or index >= len(tasks):
        raise IndexError("Invalid task index.")
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=None):
    if tasks is None:
        tasks = globals()["tasks"]
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
    return pending_tasks

# Implement calculate_progress function
def calculate_progress(tasks=None) -> float:
    if tasks is None:
        tasks = globals()["tasks"]
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    progress = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    return progress
#check number of tasks 
def check_number_of_tasks(tasks=None):
    if tasks is None:
        tasks = globals()["tasks"]
    total_tasks = len(tasks)
    return total_tasks