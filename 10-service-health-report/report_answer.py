import argparse
import asyncio
import json
import math
import sys
from pathlib import Path

from report_checks import build_report, check_services
from report_input import load_services


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a simulated service health report")
    parser.add_argument("source", type=Path)
    parser.add_argument("--timeout", type=float, default=0.1)
    parser.add_argument("--limit", type=int, default=2)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)

    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    if args.limit < 1:
        parser.error("--limit must be at least 1")

    try:
        services = load_services(args.source)
        results = asyncio.run(check_services(services, timeout=args.timeout, limit=args.limit))
        report = build_report(results)
        args.output.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2

    counts = report["counts"]
    return 1 if counts["unhealthy"] or counts["timeout"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
