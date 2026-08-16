# import the task manager module
from task_manager import search_task, add_a_task, view_task, edit_task, exit_application, tasks, mark_task_complete, delete_task

while True:
    print("*****WELCOME TO MY TO-DO APP!*****")
    try:
        choice = int(input("     SELECT\n"
            " 1. to add a new task\n" \
            " 2. to view all tasks\n" \
            " 3. to edit a task\n" \
            " 4. to delete a task\n" \
            " 5. to mark a task as complete\n" \
            " 6. to exit the application\n" \
            " 7. search for a task\n" \
            "Enter your choice(1 - 6): "))
    except ValueError:
        print("Invalid Entry. Choice should only be in numbers.")
    try:    
        if choice == 1:
            # prompt user to enter task name
            print("You have selected '1' to add a new task")
            task = input("Enter task name: ")
            # call the add task function and pass the user's entry as argument
            add_a_task(task)
            continue_choice = input("Do you want to add another task? (y/n): ")
            while continue_choice.lower() == 'y':
                task = input("Enter task name: ")
                add_a_task(task)
                continue_choice = input("Do you want to add another task? (y/n): ")
                continue
        elif choice == 2:
            print("\nThese are your tasks")
            view_task()
            input("\nPress enter to return to the main menu.")
        elif choice == 3:
            try:
                task_id = int(input("Enter task id: "))
                new_task = input("Enter new task name: ")
                edit_task(task_id, new_task)
            except ValueError:
                print("Invalid Entry. Please enter numbers only")
        elif choice == 4:
            try:
                task_id = int(input("Enter task id: "))
                delete_task(task_id)
                print(f"Task '{tasks[task_id]}' has been deleted successfully.")
            except ValueError:
                print("Invalid Entry. Please enter numbers only")
            except IndexError:
                print("Invalid task id. Please try again.")
                
        elif choice == 5:
            try:
                task_id = int(input("Enter task id: "))
                mark_task_complete(task_id)
                print(f"Task '{tasks[task_id]}' has been marked as complete.")
            except ValueError:
                print("Invalid Entry. Task id should be numbers only.")
        elif choice == 6:
            exit_application()
        elif choice == 7:
            task_name = input("Enter the task name to search: ")
            search_task(task_name)
        else:
            print("Invalid Choice. Please choose from 1 to 6")
    except NameError:
        print("Invalid Entry. Please enter numbers only.")


print(tasks)