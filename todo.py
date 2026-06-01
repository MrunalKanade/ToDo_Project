# ==========================================
# SMART CLI TO-DO LIST MANAGER
# ==========================================

TASK_FILE = "tasks.txt"


# -------------------------
# Load Tasks From File
# -------------------------
def load_tasks():
    try:
        with open(TASK_FILE, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        return []


# -------------------------
# Save Tasks To File
# -------------------------
def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")


# -------------------------
# View Tasks
# -------------------------
def view_tasks(tasks):

    print("\n" + "=" * 40)
    print("           YOUR TASKS")
    print("=" * 40)

    if not tasks:
        print("No tasks found.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

    print("=" * 40)


# -------------------------
# Add Task
# -------------------------
def add_task(tasks):

    task = input("\nEnter new task: ")

    tasks.append(f"[Pending] {task}")

    save_tasks(tasks)

    print("✅ Task added successfully!")


# -------------------------
# Remove Task
# -------------------------
def remove_task(tasks):

    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_no = int(input("Enter task number to remove: "))

        removed = tasks.pop(task_no - 1)

        save_tasks(tasks)

        print(f"❌ Removed: {removed}")

    except (ValueError, IndexError):
        print("Invalid task number.")


# -------------------------
# Mark Task Completed
# -------------------------
def complete_task(tasks):

    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_no = int(input("Enter task number completed: "))

        task = tasks[task_no - 1]

        if "[Completed]" in task:
            print("Task already completed.")
        else:
            task = task.replace("[Pending]", "[Completed]")
            tasks[task_no - 1] = task

            save_tasks(tasks)

            print("🎉 Task marked as completed!")

    except (ValueError, IndexError):
        print("Invalid task number.")


# -------------------------
# Main Program
# -------------------------
def main():

    tasks = load_tasks()

    while True:

        print("\n")
        print("=" * 50)
        print("      SMART TO-DO LIST MANAGER")
        print("=" * 50)
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Mark Task Completed")
        print("5. Exit")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            complete_task(tasks)

        elif choice == "5":
            print("\nSaving tasks...")
            print("Thank you for using Smart To-Do Manager!")
            break

        else:
            print("Please enter a valid option.")


if __name__ == "__main__":
    main()