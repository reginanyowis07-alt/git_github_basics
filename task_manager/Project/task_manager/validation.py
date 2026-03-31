from datetime import datetime

def validate_task_title(title):
    if not title or not isinstance(title, str):
        return False
    if 1 <= len(title.strip()) <= 50:
        return True
    else:
        return False

def validate_task_description(description):
    if not description or not isinstance(description, str):
        return False
    if description.strip():
        return True
    else:
        return False

def validate_due_date(due_date):
    if not due_date or not isinstance(due_date, str):
        return False
    try:
        
        datetime.strptime(due_date.strip(), '%Y-%m-%d')
        return True
    except ValueError:
        return False