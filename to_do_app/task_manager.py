import sys
# create a list container for your tasks
tasks = []
# create a function for adding a task 
def add_a_task(task):
    tasks.append(task)
    print(f"Task '{task}' has been added successfully.")

# create another function for viewing a task
def view_task():
    if not tasks:
        print("No tasks available")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    return tasks

# create a function to edit tasks with two parameters
def edit_task(task_id, new_task):
    if not new_task.strip():
        print("Task name cannot be empty.")
        return

    index = task_id - 1
    if 0 <= index < len(tasks):
        tasks[index] = new_task.strip()
        print(f"Task '{new_task.strip()}' has been updated successfully.")
        return

    print("Invalid task id. Please try again.")
    return
    

# create a function to delete task
def delete_task(task_id):
    index = task_id - 1
    if 0 <= index < len(tasks):
        tasks.pop(task_id)
    return

def mark_task_complete(task_id):
    tasks[task_id] = f"{tasks[task_id]} ✅"
    return
# create a function to exit application

def search_task(task_name):
    for i, task in enumerate(tasks):
        if task_name in task:
            print(f"Task found: {task} (ID: {i})")
            return
    print("Task not found.")
def exit_application():
    sys.exit()