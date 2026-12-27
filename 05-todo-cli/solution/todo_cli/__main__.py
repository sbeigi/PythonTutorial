import argparse
import sys
from pathlib import Path

from .storage import load, save


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="todo_cli")
    parser.add_argument("--file", type=Path, default=Path("tasks.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("add").add_argument("title")
    commands.add_parser("list")
    commands.add_parser("done").add_argument("id", type=int)
    args = parser.parse_args(argv)

    try:
        tasks = load(args.file)
        if args.command == "add":
            title = args.title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            task_id = max((task["id"] for task in tasks), default=0) + 1
            tasks.append({"id": task_id, "title": title, "done": False})
            save(args.file, tasks)
            print(task_id)
        elif args.command == "list":
            if not tasks:
                print("No tasks")
            for task in sorted(tasks, key=lambda item: item["id"]):
                mark = "x" if task["done"] else " "
                print(f"{task['id']} [{mark}] {task['title']}")
        elif args.command == "done":
            for task in tasks:
                if task["id"] == args.id:
                    if not task["done"]:
                        task["done"] = True
                        save(args.file, tasks)
                    break
            else:
                raise ValueError(f"Task {args.id} not found")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
