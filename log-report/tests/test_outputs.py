import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not generated"

    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists():
    """Success Criterion 4: The report is written to /app/report.json."""
    assert REPORT_PATH.exists(), "report.json was not generated"


def test_report_is_valid_json():
    """Success Criterion 4: The report is valid JSON."""
    load_report()


def test_report_contains_required_keys():
    """Success Criterion 5: The report contains the required keys."""
    report = load_report()

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Success Criterion 1: Total request count is correct."""
    report = load_report()

    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 2: Unique IP count is correct."""
    report = load_report()

    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 3: Most requested path is correct."""
    report = load_report()

    assert report["top_path"] == "/index.html"