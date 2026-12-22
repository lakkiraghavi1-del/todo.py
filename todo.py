import json
import os
import re
from dataclasses import asdict, dataclass
from datetime import date
from typing import Optional

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


@dataclass
class Task:
    id: int
    title: str
    due: Optional[str] = None  # YYYY-MM-DD
    done: bool = False


def valid_date(text):
    """True only for a real date written as YYYY-MM-DD."""
    if not isinstance(text, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return False
    try:
        date.fromisoformat(text)
        return True
    except ValueError:
        return False


def parse_task(item):
    task = Task(**item)
    if (type(task.id) is not int or not isinstance(task.title, str)
            or type(task.done) is not bool
            or (task.due is not None and not valid_date(task.due))):
        raise ValueError("invalid task")
    return task


def load_tasks(path=DATA_FILE):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("expected a list")
        tasks = [parse_task(item) for item in data]
        if len({t.id for t in tasks}) != len(tasks):
            raise ValueError("duplicate ids")
        return tasks
    except FileNotFoundError:
        print("Warning: no task file found. Starting with an empty list.")
    except (ValueError, TypeError, RecursionError):
        backup = path + ".bak"
        os.replace(path, backup)  # keep the old data instead of overwriting it
        print(f"Warning: task file is damaged. Saved a copy as {backup}.")
        print("Starting with an empty list.")
    except OSError as e:
        print(f"Warning: could not read the task file ({e}).")
        print("Starting with an empty list.")
    return []


def save_tasks(tasks, path=DATA_FILE):
    temp = path + ".tmp"
    try:
        with open(temp, "w", encoding="utf-8") as f:
            json.dump([asdict(t) for t in tasks], f, indent=2)
        os.replace(temp, path)
    except OSError as e:
        print(f"Error: could not save tasks ({e}).")


def add_task(tasks):
    title = input("Title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    while True:
        due = input("Due date (YYYY-MM-DD, Enter to skip): ").strip()
        if not due or valid_date(due):
            break
        print("Invalid date. Example: 2026-12-31")
    task = Task(max((t.id for t in tasks), default=0) + 1, title, due or None)
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task {task.id}.")


def list_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    # Pending first, then earliest due date; tasks without a date go last.
    ordered = sorted(tasks, key=lambda t: (t.done, t.due is None, t.due or "", t.id))
    for t in ordered:
        mark = "x" if t.done else " "
        print(f"[{mark}] {t.id}. {t.title} (due: {t.due or 'none'})")


def find_task(tasks, arg):
    try:
        task_id = int(arg)
    except ValueError:
        print("Please give a number, for example: done 2")
        return None
    for task in tasks:
        if task.id == task_id:
            return task
    print(f"No task with id {task_id}.")
    return None


def mark_done(tasks, arg):
    task = find_task(tasks, arg)
    if task:
        task.done = True
        save_tasks(tasks)
        print(f"Task {task.id} marked as done.")


def delete_task(tasks, arg):
    task = find_task(tasks, arg)
    if task:
        tasks.remove(task)
        save_tasks(tasks)
        print(f"Task {task.id} deleted.")


def main():
    tasks = load_tasks()
    print("Commands: add, list, done <id>, delete <id>, quit")
    while True:
        try:
            parts = input("> ").split()
            if not parts:
                continue
            command, args = parts[0].lower(), parts[1:]
            if command == "add" and not args:
                add_task(tasks)
            elif command == "list" and not args:
                list_tasks(tasks)
            elif command == "done" and len(args) == 1:
                mark_done(tasks, args[0])
            elif command == "delete" and len(args) == 1:
                delete_task(tasks, args[0])
            elif command == "quit" and not args:
                break
            else:
                print("Unknown command. Use: add, list, done <id>, delete <id>, quit")
        except (EOFError, KeyboardInterrupt):
            print()
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()
