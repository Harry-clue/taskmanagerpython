import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    from .task_utils import (
        add_task,
        mark_task_as_complete,
        view_pending_tasks,
        calculate_progress,
        check_number_of_tasks
    )
except ImportError:
    from task_utils import (
        add_task,
        mark_task_as_complete,
        view_pending_tasks,
        calculate_progress,
        check_number_of_tasks
    )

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
