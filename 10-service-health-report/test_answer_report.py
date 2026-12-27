import json
import subprocess
import sys
from pathlib import Path

import pytest

from report_checks import build_report


SCRIPT = Path(__file__).with_name("report_answer.py")


def run_report(source, destination, *options):
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(source), "--output", str(destination), *options],
        capture_output=True,
        text=True,
        check=False,
    )


def test_report_keeps_all_counters_and_input_order():
    assert build_report([("db", "timeout"), ("api", "ok")]) == {
        "counts": {"ok": 1, "unhealthy": 0, "timeout": 1},
        "services": [
            {"name": "db", "status": "timeout"},
            {"name": "api", "status": "ok"},
        ],
    }


@pytest.mark.parametrize(
    ("payload", "options"),
    [
        ("{broken", ()),
        ('[{"name": "api", "delay": true, "healthy": true}]', ()),
        ('[{"name": "api", "delay": 0, "healthy": "true"}]', ()),
        ('[{"name": "api", "delay": 1e999, "healthy": true}]', ()),
        ('[{"name": "api", "delay": 0, "healthy": true},'
         '{"name": " api ", "delay": 0, "healthy": true}]', ()),
        ("[]", ("--limit", "0")),
        ("[]", ("--timeout", "nan")),
    ],
)
def test_invalid_input_preserves_existing_report(tmp_path, payload, options):
    source = tmp_path / "services.json"
    destination = tmp_path / "report.json"
    source.write_text(payload, encoding="utf-8")
    previous = b"previous report\n"
    destination.write_bytes(previous)

    completed = run_report(source, destination, *options)

    assert completed.returncode == 2
    assert completed.stderr
    assert destination.read_bytes() == previous


@pytest.mark.parametrize(("healthy", "status", "exit_code"), [
    (True, "ok", 0),
    (False, "unhealthy", 1),
])
def test_cli_writes_report_and_returns_health_exit_code(tmp_path, healthy, status, exit_code):
    source = tmp_path / "services.json"
    destination = tmp_path / "report.json"
    source.write_text(
        json.dumps([{"name": "api", "delay": 0, "healthy": healthy}]),
        encoding="utf-8",
    )

    completed = run_report(source, destination)

    assert completed.returncode == exit_code
    output = json.loads(destination.read_text(encoding="utf-8"))
    assert output["services"] == [{"name": "api", "status": status}]
    assert output["counts"][status] == 1
