import json


def load_tasks(path):
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []

    tasks = json.loads(text)
    if not isinstance(tasks, list):
        raise ValueError("Expected a JSON array of tasks")

    ids = set()
    for task in tasks:
        if (
            not isinstance(task, dict)
            or type(task.get("id")) is not int
            or task["id"] < 1
            or not isinstance(task.get("title"), str)
            or not task["title"].strip()
            or type(task.get("done")) is not bool
        ):
            raise ValueError("Invalid task in storage file")
        if task["id"] in ids:
            raise ValueError("Duplicate task ID in storage file")
        ids.add(task["id"])

    return tasks


def save_tasks(path, tasks):
    text = json.dumps(tasks, ensure_ascii=False, indent=2)
    path.write_text(text + "\n", encoding="utf-8")
