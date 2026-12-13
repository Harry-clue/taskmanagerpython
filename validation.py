from datetime import datetime
#validate task title
def validate_task_title(title):
    if not title:
        raise ValueError("Task title cannot be empty.")
    if len(title) > 100:
        raise ValueError("Task title cannot exceed 100 characters.")
    return True
#validate task description
def validate_task_description(description):
    if not description:
        raise ValueError("Task description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Task description cannot exceed 500 characters.")
    return True
#validate task due date
def validate_task_due_date(due_date):
    if not due_date:
        raise ValueError("Task due date cannot be empty.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD.")
    return True
