import os

TASKS_FILE = 'tasks.txt'


def load_tasks():
    """Load tasks from file into a list"""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as file:
        tasks = file.read().splitlines()
    return tasks


def save_tasks(tasks):
    """Save tasks from list into file"""
    with open(TASKS_FILE, 'w') as file:
        for task in tasks:
            file.write(task + '\n')


def view_tasks(tasks):
    """Display all current tasks"""
    if not tasks:
        print("📭 No tasks yet!")
    else:
        print("\n📝 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    print()


def add_task(tasks):
    """Add a new task"""
    task = input("Enter the new task: ").strip()
    if task:
        tasks.append(task)
        print(f"✅ Task '{task}' added!\n")
    else:
        print("⚠️ Empty task not added.\n")


def remove_task(tasks):
    """Remove a task by index"""
    view_tasks(tasks)
    try:
        index = int(input("Enter the task number to remove: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            print(f"❌ Task '{removed}' removed.\n")
        else:
            print("⚠️ Invalid task number.\n")
    except ValueError:
        print("⚠️ Please enter a valid number.\n")


def main():
    tasks = load_tasks()

    while True:
        print("===== TO-DO LIST MENU =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            remove_task(tasks)
        elif choice == '4':
            save_tasks(tasks)
            print("📦 Tasks saved. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.\n")


if __name__ == '__main__':
    main()
