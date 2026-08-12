def todo_app():
    tasks = []

    while True:
        print("\n=== TO-DO LIST APP ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Select an option (1-4): ")

        if choice == '1':
            if not tasks:
                print("\nYour list is empty!")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == '2':
            new_task = input("Enter new task: ").strip()
            if new_task:
                tasks.append(new_task)
                print(f"Added: '{new_task}'")
            else:
                print("Task cannot be empty.")

        elif choice == '3':
            if not tasks:
                print("\nNo tasks to delete.")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
                try:
                    task_num = int(input("Enter task number to delete: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"Successfully removed: '{removed}'")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a numeric choice.")

        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")

# Run the app
if __name__ == "__main__":
    todo_app()


