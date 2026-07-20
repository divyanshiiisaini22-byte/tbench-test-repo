import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_schema():
    """Success criterion 1: report.json has exactly the required keys and value types."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"

    report = load_report()

    assert type(report) is dict
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


def test_total_requests():
    """Success criterion 2: total_requests equals the six nonempty access-log records."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the three distinct client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested target."""
    report = load_report()
    assert report["top_path"] == "/index.html"