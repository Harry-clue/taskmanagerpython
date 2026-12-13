import importlib.util
from pathlib import Path
from datetime import datetime

_task_utils_path = Path(__file__).resolve().with_name("task_utils.py")

if _task_utils_path.is_file():
    _task_utils_spec = importlib.util.spec_from_file_location("_task_utils", _task_utils_path)
    if _task_utils_spec is None or _task_utils_spec.loader is None:
        raise ImportError("Could not load task_utils.py")
    _task_utils = importlib.util.module_from_spec(_task_utils_spec)
    _task_utils_spec.loader.exec_module(_task_utils)

    add_task = _task_utils.add_task
    mark_task_as_complete = _task_utils.mark_task_as_complete
    view_pending_tasks = _task_utils.view_pending_tasks
    calculate_progress = _task_utils.calculate_progress
    check_number_of_tasks = _task_utils.check_number_of_tasks
else:
    tasks = [{
        "title": "Groceries",
        "description": "Shop at Market Basket for food",
        "due_date": "2024-06-26",
        "completed": True
    }]

    def validate_task_title(title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be empty.")
        if len(title) > 100:
            raise ValueError("Task title cannot exceed 100 characters.")
        return True

    def validate_task_description(description):
        if not isinstance(description, str) or not description.strip():
            raise ValueError("Task description cannot be empty.")
        if len(description) > 500:
            raise ValueError("Task description cannot exceed 500 characters.")
        return True

    def validate_task_due_date(due_date):
        if not isinstance(due_date, str) or not due_date.strip():
            raise ValueError("Task due date cannot be empty.")
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date format. Please use YYYY-MM-DD.")
        return True

    def add_task(title, description, due_date):
        validate_task_title(title)
        validate_task_description(description)
        validate_task_due_date(due_date)
        tasks.append({
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        })
        print("Task added successfully!")

    def mark_task_as_complete(index):
        if index < 0 or index >= len(tasks):
            raise IndexError("Invalid task index.")
        tasks[index]["completed"] = True
        print("Task marked as complete!")

    def view_pending_tasks():
        pending_tasks = [task for task in tasks if not task["completed"]]
        if not pending_tasks:
            print("No pending tasks.")
        return pending_tasks

    def calculate_progress():
        total_tasks = len(tasks)
        completed_tasks = sum(1 for task in tasks if task["completed"])
        return (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0

    def check_number_of_tasks():
        return len(tasks)

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Check Number of Tasks")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter task due date (YYYY-MM-DD): ")
            try:
                add_task(title, description, due_date)
            except ValueError as error:
                print(error)
        elif choice == "2":
            index = input("Enter task ID: ")
            try:
                mark_task_as_complete(int(index))
            except (ValueError, IndexError) as error:
                print(error)
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            print(f"Progress: {calculate_progress():.2f}%")
        elif choice == "5":
            print(f"Number of tasks: {check_number_of_tasks()}")
        elif choice == "6":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
