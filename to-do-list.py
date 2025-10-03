tasks = []
def show_menu():
    print("\n-------To-Do List-------\n1. View tasks\n2. Add task\n3. Remove task\n4. Exit")
    print("Choose an option:")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        print("\nTasks:")
        i = 0
        while i < len(tasks):
            print(str(i+1) + ". " + tasks[i])
            i += 1

def add_task():
    task = input("Enter task: ")
    if task.strip() != "":
        tasks.append(task)
        print("Task added.")
    else:
        print("Task cannot be empty!")

def remove_task():
    view_tasks()
    if len(tasks) > 0:
        num = input("Enter task number to remove: ")
        if num.isdigit():   
            num = int(num)
            if num >= 1 and num <= len(tasks):
                removed = tasks[num-1]
                del tasks[num-1]
                print("Removed:", removed)
            else:
                print("Invalid task number.")
        else:
            print("Please enter a valid number.")

def main():
    while True:
        show_menu()
        choice = input("Choose (1-4): ")
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            print("End!")
            break
        else:
            print("Invalid choice, try again.")

main()
