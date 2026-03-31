from datetime import datetime
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

tasks = []

def add_task(title, description, due_date):
    task = {
        'title': title,
        'description': description,  
        'due_date': due_date,
        'complete': False
    }
    tasks.append(task)
    print("Task added successfully!")

def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]['complete'] = True
        print("Task marked as complete!")
    else:
        print('Invalid task index!')

def view_pending_tasks(tasks=tasks):
    if not tasks:
        print('No tasks available!')
        return
    has_pending = False
    for t, task in enumerate(tasks):
        if not task['complete']:
            print(f"\nTask {t}:")
            print(f"  Title: {task['title']}")
            print(f"  Description: {task['description']}")
            print(f"  Due Date: {task['due_date']}")
            print(f"  Status: Pending")
            has_pending = True
    
    if not has_pending:
        print('No pending tasks! All tasks are complete.')

def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0
    total = len(tasks)
    completed = sum(1 for task in tasks if task['complete'])
    return (completed / total) * 100
