import json
from pathlib import Path

TASK_FILE = Path(__file__).with_name("test_task.json")


def load_tasks():
    if not TASK_FILE.exists():
        default_tasks = [
            {"id": 1, "title": "Set up API router", "status": "done"},
            {"id": 2, "title": "connect database", "status": "pending"},
        ]
        save_tasks(default_tasks)
        return default_tasks

    with TASK_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    with TASK_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def parse_task_id(raw_id):
    if not str(raw_id).isdigit():
        return None
    task_id = int(raw_id)
    if task_id <= 0:
        return None
    return task_id


def list_tasks(status=None):
    tasks = load_tasks()
    if status:
        return [task for task in tasks if task["status"] == status]
    return tasks

def get_task(task_id):
    tasks = load_tasks()
    return next((task for task in tasks if task["id"] == task_id), None)

def create_task(title, status="pending", task_id=None):
    tasks = load_tasks()
    clean_title = title.strip()
    clean_status = (status or "pending").strip()

    if not clean_title:
        return None, "Title is required"
    if not clean_status:
        return None, "Status is required"

    if task_id is not None:
        if any(task["id"] == task_id for task in tasks):
            return None, "Task id already exist"
        new_id = task_id
    else:
        new_id = max((task["id"] for task in tasks), default=0) + 1

    new_task = {
        "id": new_id,
        "title": clean_title,
        "status": clean_status,
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return new_task, None

def toggle_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "done":
                task["status"] = "pending"
            else:
                task["status"] = "done"
            save_tasks(tasks)
            return task
    return None


def delete_task(task_id):
    tasks = load_tasks()
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(index)
            save_tasks(tasks)
            return removed
    return None