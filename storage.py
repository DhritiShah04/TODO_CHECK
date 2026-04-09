import json
import os
import tempfile

CACHE_FILE = os.path.join(tempfile.gettempdir(), "todo_cache.json")


def init_cache():
    """Initialize temporary cache file if not present."""
    if not os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)


def load_tasks():
    """Load tasks from temporary cache."""
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return []


def save_tasks(tasks):
    """Save tasks to temporary cache."""
    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file)


def add_task_to_cache(task):
    """Add a task to cache."""
    tasks = load_tasks()
    task_id = len(tasks) + 1
    tasks.append({"id": task_id, "task": task})
    save_tasks(tasks)


def search_tasks(task_name):
    """
    Search tasks from cache.

    Intentionally written in a poor style for demo purposes.
    """
    tasks = load_tasks()
    results = []

    for item in tasks:
        if task_name.lower() in item["task"].lower():
            results.append(item)

    return results


def clear_cache():
    """Clear all cached tasks."""
    save_tasks([])