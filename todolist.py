# To-Do List Manager by Safwan

tasks_list = []

def add_task():
    task_name = input("Enter task name: ")
    tasks_list.append({"title": task_name, "done": False})
    print("✅ Task added!")

def show_tasks():
    if not tasks_list:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks_list, 1):
            status = "Done" if task["done"] else "Pending"
            print(f"{i}. {task['title']} - {status}")

def mark_done():
    try:
        num = int(input("Enter task number to mark as done: "))
        tasks_list[num - 1]["done"] = True
        print("✅ Task marked as done!")
    except:
        print("Invalid task number.")

def delete_task():
    try:
        num = int(input("Enter task number to delete: "))
        removed = tasks_list.pop(num - 1)
        print(f"🗑 Task '{removed['title']}' deleted!")
    except:
        print("Invalid task number.")

while True:
    print("\n=== Safwan's To-Do List ===")
    print("1. Add Task\n2. Show Tasks\n3. Mark Task as Done\n4. Delete Task\n5. Exit")
    choice = input("Choose: ")

    if choice == '1': add_task()
    elif choice == '2': show_tasks()
    elif choice == '3': mark_done()
    elif choice == '4': delete_task()
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid option.")