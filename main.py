# Import functions from task_manager.task_utils package
from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks,calculate_progress, tasks
from datetime import datetime

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            # Validate the title
            while True:
                title = input('Enter title of your task:')
                if 0 < len(title) <= 50:
                    break
                print('Error. Title must be between 1 to 50 characters.')
            # Validate the description
            while True:
                description = input('Enter description:')
                if description.strip():
                    break
                print('Error. Description cannot be empty.')
                # Validate the due date
                while True:
                    due_date = input('Enter due date (YYYY-MM-DD):')
                    if not due_date:
                        print('Error. Date cannot be empty.')
                        continue
                    try:
                        datetime.strptime(due_date, '%Y-%m-%d')
                        break
                    except ValueError:
                        print('Error. Invalid format. Please use YYYY-MM-DD')
            # Call the functions with valid variables
            add_task(title,description,due_date)
                        
        elif choice == "2":
            # Check if their are tasks to be marked as complete
            if tasks :
                try:
                    # Input from the user
                    index = int(input('Enter the task number to mark as complete:'))
                    
                    # Check if index is valid
                    if 0 <= index < len(tasks):
                        mark_task_as_complete(index, tasks)
                    else:
                        print(f'Invalid task number. Please enter a number between 0 and {len(tasks) - 1}.')
                except ValueError:
                        # Handles cases where the user enters text instead of a number
                    print('Enter a valid number.') 
                else:
                    # Handles cases where the task list is empty
                    print('No tasks available to mark as complete.')
                    
        elif choice == "3":
            view_pending_tasks(tasks)
            
        elif choice == "4":
            total = len(tasks)
            completed = 0
            index = 0
            
            while index < total:
                if tasks[index]['complete']:
                    completed += 1
                index += 1
                
            pending = total - completed
                 
                # Calculate percentage to avoid dividing by zero
            if total > 0:
                    progress = (completed / total) * 100
            else:
                    progress = 0
                       
                # Display the results
            print(f'Total tasks: {total}')
            print(f'Completed tasks: {completed}')
            print(f'Pending task: {pending}')
            print(f'Progress: {progress:.2f}%')
            
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()
