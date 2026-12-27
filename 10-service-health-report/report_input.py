import json
import math
from pathlib import Path


type Service = tuple[str, float, bool]


def load_services(path: Path) -> list[Service]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("Expected a JSON array")

    names: set[str] = set()
    services: list[Service] = []
    for index, row in enumerate(raw, start=1):
        if not isinstance(row, dict):
            raise ValueError(f"Service {index}: expected an object")

        name, delay, healthy = row.get("name"), row.get("delay"), row.get("healthy")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"Service {index}: expected a non-empty name")
        name = name.strip()
        if name in names:
            raise ValueError(f"Service {index}: duplicate name {name!r}")
        if type(delay) not in (int, float):
            raise ValueError(f"Service {index}: delay must be a number")
        try:
            seconds = float(delay)
        except OverflowError as error:
            raise ValueError(f"Service {index}: delay is too large") from error
        if not math.isfinite(seconds) or seconds < 0:
            raise ValueError(f"Service {index}: delay must be finite and non-negative")
        if type(healthy) is not bool:
            raise ValueError(f"Service {index}: healthy must be a boolean")

        names.add(name)
        services.append((name, seconds, healthy))

    return services
