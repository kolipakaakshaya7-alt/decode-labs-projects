my_tasks = []

def add_task():
    task = input("Enter task: ")
    my_tasks.append(task)
    print("Task added!")

def view_tasks():
    if len(my_tasks) == 0:
        print("No tasks yet!")
    else:
        for i, task in enumerate(my_tasks):
            print(f"{i+1}. {task}")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    choice = input("Choose: ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        break