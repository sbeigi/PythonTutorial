import argparse
from collections.abc import Iterable, Iterator
from itertools import islice
from pathlib import Path


def iter_errors(lines: Iterable[str]) -> Iterator[tuple[int, str]]:
    for number, line in enumerate(lines, start=1):
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2 and parts[0] == "ERROR":
            yield number, parts[1]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path, help="UTF-8 log file")
    args = parser.parse_args()

    with args.path.open(encoding="utf-8") as stream:
        for number, message in islice(iter_errors(stream), 2):
            print(f"{number}: {message}")


if __name__ == "__main__":
    main()
