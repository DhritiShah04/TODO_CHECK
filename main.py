import tkinter as tk

from storage import init_cache
from ui import TodoApp


def main():
    """Start application."""
    init_cache()
    root = tk.Tk()
    TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()