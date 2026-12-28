
from datetime import datetime


class Task:
    def __init__(self, task_id, title, description, category,
                 priority, due_date):
        self.id = task_id
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.due_date = due_date
        self.completed = False

    def display(self):
        status = "Completed" if self.completed else "Pending"

        print(f"\nTask ID: {self.id}")
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Category: {self.category}")
        print(f"Priority: {self.priority}")
        print(f"Due Date: {self.due_date}")
        print(f"Status: {status}")


class TodoApplication:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self):
        print("\n--- Add New Task ---")

        title = input("Title: ")
        description = input("Description: ")
        category = input("Category: ")

        priority = input("Priority (Low/Medium/High): ").capitalize()

        if priority not in ["Low", "Medium", "High"]:
            print("Invalid priority. Setting to Medium.")
            priority = "Medium"

        due_date = input("Due date (YYYY-MM-DD): ")

        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

        task = Task(
            self.next_id,
            title,
            description,
            category,
            priority,
            due_date
        )

        self.tasks.append(task)
        self.next_id += 1

        print("Task added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        print("\n--- All Tasks ---")

        for task in self.tasks:
            task.display()

    def search_task(self):
        keyword = input("Enter task title to search: ").lower()

        results = [
            task for task in self.tasks
            if keyword in task.title.lower()
        ]

        if not results:
            print("No matching tasks found.")
            return

        for task in results:
            task.display()

    def update_task(self):
        task_id = int(input("Enter task ID to update: "))

        for task in self.tasks:
            if task.id == task_id:
                print("Leave a field empty to keep its current value.")

                title = input("New title: ")
                description = input("New description: ")
                category = input("New category: ")
                priority = input("New priority (Low/Medium/High): ")
                due_date = input("New due date (YYYY-MM-DD): ")

                if title:
                    task.title = title

                if description:
                    task.description = description

                if category:
                    task.category = category

                if priority:
                    if priority.capitalize() in ["Low", "Medium", "High"]:
                        task.priority = priority.capitalize()
                    else:
                        print("Invalid priority. Keeping existing value.")

                if due_date:
                    try:
                        datetime.strptime(due_date, "%Y-%m-%d")
                        task.due_date = due_date
                    except ValueError:
                        print("Invalid date. Keeping existing value.")

                print("Task updated successfully.")
                return

        print("Task not found.")

    def complete_task(self):
        task_id = int(input("Enter task ID: "))

        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                print("Task marked as completed.")
                return

        print("Task not found.")

    def delete_task(self):
        task_id = int(input("Enter task ID to delete: "))

        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                print("Task deleted successfully.")
                return

        print("Task not found.")

    def filter_tasks(self):
        print("\n1. Pending Tasks")
        print("2. Completed Tasks")
        print("3. High Priority Tasks")

        choice = input("Choose filter: ")

        if choice == "1":
            filtered = [t for t in self.tasks if not t.completed]
        elif choice == "2":
            filtered = [t for t in self.tasks if t.completed]
        elif choice == "3":
            filtered = [t for t in self.tasks if t.priority == "High"]
        else:
            print("Invalid filter.")
            return

        if not filtered:
            print("No tasks found.")
            return

        for task in filtered:
            task.display()


def main():
    app = TodoApplication()

    while True:
        print("\n========== TODO APPLICATION ==========")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Search Task")
        print("4. Update Task")
        print("5. Complete Task")
        print("6. Delete Task")
        print("7. Filter Tasks")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            app.add_task()
        elif choice == "2":
            app.view_tasks()
        elif choice == "3":
            app.search_task()
        elif choice == "4":
            app.update_task()
        elif choice == "5":
            app.complete_task()
        elif choice == "6":
            app.delete_task()
        elif choice == "7":
            app.filter_tasks()
        elif choice == "8":
            print("Thank you for using Todo Application!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
