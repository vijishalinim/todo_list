import json

# -------------------- TASK CLASS --------------------

class Task:
    def __init__(self, title, description, category):
        self.title = title
        self.description = description
        self.category = category
        self.completed = False

    def mark_completed(self):
        self.completed = True


# -------------------- FILE HANDLING --------------------

def save_tasks(tasks):
    """Save task list to tasks.json"""
    with open("tasks.json", "w") as f:
        json.dump([task._dict_ for task in tasks], f, indent=4)


def load_tasks():
    """Load tasks from tasks.json"""
    try:
        with open("tasks.json", "r") as f:
            data = json.load(f)
            return [Task(**item) for item in data]
    except FileNotFoundError:
        return []


# -------------------- USER INTERACTION --------------------

def add_task(tasks):
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    category = input("Enter task category (Work/Personal/Urgent): ")

    new_task = Task(title, description, category)
    tasks.append(new_task)
    print("\n✔ Task added successfully!\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.\n")
        return

    print("\n------ Your Tasks ------")
    for i, task in enumerate(tasks, start=1):
        status = "Completed ✔" if task.completed else "Pending ❗"
        print(f"{i}. {task.title}  ({task.category}) - {status}")
        print(f"   Description: {task.description}")
    print("------------------------\n")


def mark_task_completed(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("Enter task number to mark completed: "))
        tasks[task_num - 1].mark_completed()
        print("\n✔ Task marked as completed!\n")
    except:
        print("Invalid task number!")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("Enter task number to delete: "))
        deleted = tasks.pop(task_num - 1)
        print(f"\n🗑 Deleted task: {deleted.title}\n")
    except:
        print("Invalid task number!")


# -------------------- MAIN FUNCTION --------------------

def main():
    tasks = load_tasks()

    while True:
        print("===== PERSONAL TO-DO LIST =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        print("===============================")

        choice = input("Choose an option: ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_task_completed(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("\nTasks saved successfully. Exiting program...\n")
            break
        else:
            print("Invalid option! Please try again.\n")

if __name__ == "__main__":
    main()