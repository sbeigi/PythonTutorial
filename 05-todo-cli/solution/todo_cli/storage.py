import json
from pathlib import Path
from typing import TypedDict


class Task(TypedDict):
    id: int
    title: str
    done: bool


def load(path: Path) -> list[Task]:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []

    records = json.loads(text)
    if not isinstance(records, list):
        raise ValueError("Task file must contain a list")

    tasks: list[Task] = []
    seen_ids: set[int] = set()
    for row in records:
        if not isinstance(row, dict):
            raise ValueError("Invalid task record")
        task_id, title, done = row.get("id"), row.get("title"), row.get("done")
        if (
            type(task_id) is not int or task_id < 1 or task_id in seen_ids
            or not isinstance(title, str) or not title.strip()
            or type(done) is not bool
        ):
            raise ValueError("Invalid task record")
        tasks.append({"id": task_id, "title": title, "done": done})
        seen_ids.add(task_id)
    return tasks


def save(path: Path, tasks: list[Task]) -> None:
    path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
