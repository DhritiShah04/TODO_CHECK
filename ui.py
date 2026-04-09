import tkinter as tk
from tkinter import messagebox

from storage import add_task_to_cache, clear_cache, load_tasks, search_tasks
from utils import calculate, hash_task, run_backup_command


class TodoApp:
    """Tkinter frontend for the To-Do desktop app."""

    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Desktop App")
        self.root.geometry("500x600")

        self.title_label = tk.Label(
            root,
            text="To-Do List",
            font=("Arial", 20, "bold")
        )
        self.title_label.pack(pady=10)

        self.task_entry = tk.Entry(root, width=40)
        self.task_entry.pack(pady=10)

        self.add_button = tk.Button(
            root,
            text="Add Task",
            width=20,
            command=self.add_task
        )
        self.add_button.pack(pady=5)

        self.search_button = tk.Button(
            root,
            text="Search Task",
            width=20,
            command=self.search_task
        )
        self.search_button.pack(pady=5)

        self.load_button = tk.Button(
            root,
            text="Load All Tasks",
            width=20,
            command=self.load_all_tasks
        )
        self.load_button.pack(pady=5)

        self.hash_button = tk.Button(
            root,
            text="Hash Task",
            width=20,
            command=self.show_hash
        )
        self.hash_button.pack(pady=5)

        self.calc_button = tk.Button(
            root,
            text="Run Calculation",
            width=20,
            command=self.show_calc
        )
        self.calc_button.pack(pady=5)

        self.backup_button = tk.Button(
            root,
            text="Run Backup",
            width=20,
            command=self.run_backup
        )
        self.backup_button.pack(pady=5)

        self.clear_button = tk.Button(
            root,
            text="Clear All Tasks",
            width=20,
            command=self.clear_tasks
        )
        self.clear_button.pack(pady=5)

        self.task_listbox = tk.Listbox(root, width=55, height=18)
        self.task_listbox.pack(pady=20)

        self.load_all_tasks()

    def add_task(self):
        """Add task from entry box to temporary cache."""
        task = self.task_entry.get()

        if task.strip() == "":
            messagebox.showwarning("Warning", "Task cannot be empty")
            return

        add_task_to_cache(task)
        self.task_entry.delete(0, tk.END)
        self.load_all_tasks()
        messagebox.showinfo("Success", "Task added successfully")

    def load_all_tasks(self):
        """Load all tasks into listbox."""
        self.task_listbox.delete(0, tk.END)
        tasks = load_tasks()

        for item in tasks:
            self.task_listbox.insert(
                tk.END,
                f"{item['id']}. {item['task']}"
            )

    def search_task(self):
        """Search task from entry field."""
        task_name = self.task_entry.get()
        self.task_listbox.delete(0, tk.END)

        results = search_tasks(task_name)

        if not results:
            self.task_listbox.insert(tk.END, "No matching tasks found")
            return

        for item in results:
            self.task_listbox.insert(
                tk.END,
                f"{item['id']}. {item['task']}"
            )

    def show_hash(self):
        """Show hash of current task."""
        task = self.task_entry.get()

        if task.strip() == "":
            messagebox.showwarning("Warning", "Enter a task first")
            return

        result = hash_task(task)
        messagebox.showinfo("MD5 Hash", result)

    def show_calc(self):
        """Run sample calculation."""
        result = calculate("10", "5", "+")
        messagebox.showinfo("Calculation Result", str(result))

    def run_backup(self):
        """Run demo backup command."""
        result = run_backup_command("todo_cache.json")
        messagebox.showinfo("Backup Status", result)

    def clear_tasks(self):
        """Clear all tasks from cache."""
        clear_cache()
        self.load_all_tasks()
        messagebox.showinfo("Success", "All tasks cleared")