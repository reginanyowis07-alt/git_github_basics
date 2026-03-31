from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks
from datetime import datetime

def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            # Validate title
            while True:
                title = input('Enter title of your task: ')
                if 0 < len(title) <= 50:
                    break
                print('Error. Title must be between 1 to 50 characters.')

            # Validate description
            while True:
                description = input('Enter description: ')
                if description.strip():
                    break
                print('Error. Description cannot be empty.')

            
            # Validate due date
            while True:
                due_date = input('Enter due date (YYYY-MM-DD): ')
                if not due_date:
                    print('Error. Date cannot be empty.')
                    continue
                try:
                    datetime.strptime(due_date, '%Y-%m-%d')
                    break
                except ValueError:
                    print('Error. Invalid format. Please use YYYY-MM-DD.')

            
            add_task(title, description, due_date)

        elif choice == "2":
            
            if tasks:
                try:
                    index = int(input('Enter the task number to mark as complete: '))
                    if 0 <= index < len(tasks):
                        mark_task_as_complete(index, tasks)
                    else:
                        print(f'Invalid task number. Please enter a number between 0 and {len(tasks) - 1}.')
                except ValueError:
                    print('Enter a valid number.')
            else:
                print('No tasks available to mark as complete.')

        elif choice == "3":
            view_pending_tasks(tasks)

        elif choice == "4":
            total = len(tasks)
            completed = sum(1 for task in tasks if task['complete'])
            pending = total - completed

            
            if total > 0:
                progress = (completed / total) * 100
            else:
                progress = 0

            print(f'Total tasks: {total}')
            print(f'Completed tasks: {completed}')
            print(f'Pending tasks: {pending}')
            print(f'Progress: {progress:.2f}%')

        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
