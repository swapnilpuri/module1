class Task:
    def __init__(self, name, priority):
        if not name.strip():
            raise ValueError("Task name cannot be empty")
        self.name = name
        try:
            self.priority = int(priority)
            if not 1 <= self.priority <= 5:
                raise ValueError("Priority must be between 1 and 5")
        except ValueError:
            raise ValueError("Priority must be a valid integer between 1 and 5")  

    def __str__(self):
        return f"[Priority {self.priority}] {self.name}"

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, priority):
        task = Task(name, priority)
        self.tasks.append(task)
        self.tasks.sort(key=lambda x: x.priority, reverse=True)

    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
        for i, task in enumerate(self.tasks):
            print(f"{i + 1}. {task}")

    def remove_task(self, index):
        try:
            self.tasks.pop(index)
        except IndexError:
            raise IndexError("Invalid task number.")

def print_menu():
    print("\nTask Tracker")
    print("1. Add task")
    print("2. List tasks")
    print("3. Remove task")
    print("4. Exit")

def handle_add_task(manager):
    name = input("Enter task name: ")
    priority = input("Enter priority (1-5): ")
    try:
        manager.add_task(name, priority)
        print("Task added.")
    except ValueError as e:
        print(f"Error: {e}")

def handle_remove_task(manager):
    manager.list_tasks()
    try:
        index = int(input("Enter task number to remove: ")) - 1
        manager.remove_task(index)
        print("Task removed.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    except IndexError:
        print("Invalid task number.")

def main():
    manager = TaskManager()
    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            handle_add_task(manager)
        elif choice == "2":
            manager.list_tasks()
        elif choice == "3":
            handle_remove_task(manager)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()