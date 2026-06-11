import json
import os

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Loads tasks from a JSON file if it exists, otherwise starts empty."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    return json.load(file)
            except json.JSONDecodeError:
                print("⚠️ Storage file corrupted. Starting with an empty task list.")
                return []
        return []

    def save_tasks(self):
        """Saves current tasks locally to a JSON file."""
        with open(self.filename, 'w') as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self, title, description=""):
        """Adds a new task to the tracker."""
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "completed": False
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task '{title}' added successfully!")

    def list_tasks(self):
        """Displays all tasks organized in a clear readable layout."""
        if not self.tasks:
            print("\n📭 No tasks found! Your schedule is clear.")
            return
        
        print("\n=== YOUR TASK LIST ===")
        for task in self.tasks:
            status = "🟢 Done" if task["completed"] else "🔴 Pending"
            print(f"ID: {task['id']} | [{status}] {task['title']}")
            if task["description"]:
                print(f"   Description: {task['description']}")
        print("======================\n")

    def complete_task(self, task_id):
        """Marks a target task as completed using its unique identifier."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                print(f"🎉 Task ID {task_id} marked as complete!")
                return
        print("❌ Task ID not found.")

    def delete_task(self, task_id):
        """Removes a specific task from storage completely."""
        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)
                # Re-index remaining tasks to maintain ID consistency
                for index, remaining_task in enumerate(self.tasks):
                    remaining_task["id"] = index + 1
                self.save_tasks()
                print(f"🗑️ Task ID {task_id} deleted successfully.")
                return
        print("❌ Task ID not found.")

def main():
    manager = TaskManager()
    
    while True:
        print("\n--- Task Manager Menu ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Complete")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == "1":
            manager.list_tasks()
        elif choice == "2":
            title = input("Enter task title: ").strip()
            if not title:
                print("❌ Title cannot be empty.")
                continue
            desc = input("Enter description (optional): ").strip()
            manager.add_task(title, desc)
        elif choice == "3":
            try:
                task_id = int(input("Enter Task ID to complete: "))
                manager.complete_task(task_id)
            except ValueError:
                print("❌ Please enter a valid numerical ID.")
        elif choice == "4":
            try:
                task_id = int(input("Enter Task ID to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("❌ Please enter a valid numerical ID.")
        elif choice == "5":
            print("Goodbye! Stay productive. 👋")
            break
        else:
            print("❌ Invalid selection. Please choose a number between 1 and 5.")

if __name__ == "__main__":
    main()