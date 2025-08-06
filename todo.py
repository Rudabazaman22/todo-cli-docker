import sys

tasks = []

def show_tasks():
    if not tasks:
        print("No tasks.")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def add_task(task):
    tasks.append(task)
    print(f"Added task: {task}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python todo.py add <task> OR python todo.py list")
        sys.exit(1)

    command = sys.argv[1]

    if command == "add" and len(sys.argv) >= 3:
        task = " ".join(sys.argv[2:])
        add_task(task)
    elif command == "list":
        show_tasks()
    else:
        print("Unknown command.")
