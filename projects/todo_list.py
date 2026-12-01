"""Mini Project 3: To-Do List (saved to a file)

Add, complete, delete and list tasks. Tasks are saved in todo.json,
so they are still there the next time you run the program.
Concepts: lists of dictionaries, JSON files, functions, menus, error handling.

Run:  python projects/todo_list.py
"""

import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).parent / "todo.json"


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠️ The task file was damaged, starting with an empty list.")
        return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("\n📭 No tasks yet. Add one!")
        return
    print("\n📋 Your tasks:")
    for i, task in enumerate(tasks, start=1):
        mark = "✅" if task["done"] else "⬜"
        print(f"  {i}. {mark} {task['title']}  (added {task['added']})")
    done = sum(task["done"] for task in tasks)
    print(f"  → {done} of {len(tasks)} completed")


def add_task(tasks):
    title = input("Task description: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    tasks.append({"title": title, "done": False, "added": date.today().isoformat()})
    save_tasks(tasks)
    print(f"Added: {title}")


def pick_task(tasks, action):
    show_tasks(tasks)
    if not tasks:
        return None
    try:
        number = int(input(f"Number of the task to {action}: "))
        if 1 <= number <= len(tasks):
            return number - 1
    except ValueError:
        pass
    print("Invalid task number.")
    return None


def complete_task(tasks):
    index = pick_task(tasks, "mark as done")
    if index is not None:
        tasks[index]["done"] = True
        save_tasks(tasks)
        print(f"Well done! ✅ {tasks[index]['title']}")


def delete_task(tasks):
    index = pick_task(tasks, "delete")
    if index is not None:
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")


def clear_completed(tasks):
    remaining = [t for t in tasks if not t["done"]]
    removed = len(tasks) - len(remaining)
    tasks[:] = remaining            # change the list in place
    save_tasks(tasks)
    print(f"Removed {removed} completed task(s).")


def main():
    tasks = load_tasks()
    actions = {
        "1": ("Show tasks", show_tasks),
        "2": ("Add a task", add_task),
        "3": ("Mark a task as done", complete_task),
        "4": ("Delete a task", delete_task),
        "5": ("Clear completed tasks", clear_completed),
    }
    print("📝 Welcome to your To-Do List!")
    while True:
        print("\n--- MENU ---")
        for key, (label, _) in actions.items():
            print(f"  {key}. {label}")
        print("  q. Quit")
        choice = input("Choose: ").strip().lower()
        if choice == "q":
            print("Your tasks are saved. Bye! 👋")
            break
        if choice in actions:
            actions[choice][1](tasks)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
