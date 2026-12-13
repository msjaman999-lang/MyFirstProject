
update
update
update
github update


# Main function
def main():
    tasks = []

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Display Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            task = input("Enter task to add: ")
            add_task(tasks, task)

        elif choice == '2':
            display_tasks(tasks)

            if tasks:
                try:
                    task = int(input("Enter task number to remove: "))
                    remove_task(tasks, task)
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == '3':
            display_tasks(tasks)

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please choose again.")


# Call the main function
if _name_ == "_main_":
    main()