import json
import os

FILE_NAME = "tasks.json"

# --- Helper functions for saving & loading ---
def load_tasks():
    """Load tasks from file if exists, otherwise return empty list"""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Save tasks to file"""
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f)

# --- Task functions ---
def show_tasks(tasks):
    """Display all tasks"""
    if not tasks:
        print("No tasks yet!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✅" if task["done"] else "❌"
            print(f"{i}. {task['title']} [{status}]")

def add_task(tasks, title):
    """Add a new task"""
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    return f"Task '{title}' added!"

def edit_task(tasks, index, new_title):
    """Edit a task title"""
    if 0 <= index < len(tasks):
        old = tasks[index]["title"]
        tasks[index]["title"] = new_title
        save_tasks(tasks)
        return f"Task '{old}' changed to '{new_title}'"
    return "Invalid task number!"

def mark_done(tasks, index):
    """Mark a task as done"""
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
        return f"Task '{tasks[index]['title']}' marked as done!"
    return "Invalid task number!"

def remove_task(tasks, index):
    """Remove a task by index"""
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        return f"Task '{removed['title']}' removed!"
    return "Invalid task number!"

# --- Main program ---
def main():
    tasks = load_tasks()  # load tasks from file at start

    while True:
        try:
            print("\n=== TASK MANAGER ===")
            print("1. Show tasks")
            print("2. Add task")
            print("3. Edit task")
            print("4. Mark task as done")
            print("5. Remove task")
            print("6. Quit")

            choice = input("Choose an option: ")

            if choice == "1":
                show_tasks(tasks)
            elif choice == "2":
                title = input("Enter a new task: ")
                print(add_task(tasks, title))
            elif choice == "3":
                show_tasks(tasks)
                try:
                    index = int(input("Enter task number to edit: ")) - 1
                    new_title = input("Enter new task title: ")
                    print(edit_task(tasks, index, new_title))
                except ValueError:
                    print("Please enter a valid number!")
            elif choice == "4":
                show_tasks(tasks)
                try:
                    index = int(input("Enter task number to mark as done: ")) - 1
                    print(mark_done(tasks, index))
                except ValueError:
                    print("Please enter a valid number!")
            elif choice == "5":
                show_tasks(tasks)
                try:
                    index = int(input("Enter task number to remove: ")) - 1
                    print(remove_task(tasks, index))
                except ValueError:
                    print("Please enter a valid number!")
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, try again.")

        except KeyboardInterrupt:
            print("\nProgram stopped by user.")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")

# Run program
main()
