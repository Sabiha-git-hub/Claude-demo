import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks, description):
    task = {
        "id": len(tasks) + 1,
        "task": description,
        "complete": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added: {description}")


def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for t in tasks:
        status = "✓" if t["complete"] else "✗"
        print(f"  [{status}] {t['id']}. {t['task']}")


def complete_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["complete"] = True
            save_tasks(tasks)
            print(f"Marked complete: {t['task']}")
            return
    print("Task not found.")


def delete_task(tasks, task_id):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"Deleted: {removed['task']}")
            return
    print("Task not found.")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task complete")
        print("4. Delete task")
        print("5. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            desc = input("Enter task: ").strip()
            if desc:
                add_task(tasks, desc)
        elif choice == "3":
            view_tasks(tasks)
            try:
                task_id = int(input("Enter task number to complete: "))
                complete_task(tasks, task_id)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            view_tasks(tasks)
            try:
                task_id = int(input("Enter task number to delete: "))
                delete_task(tasks, task_id)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
