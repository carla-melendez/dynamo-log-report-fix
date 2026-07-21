import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "Success criterion 1: /app/report.json was not created"
    with REPORT_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: report.json contains total_requests equal to 6."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: report.json contains unique_ips equal to 3."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: report.json contains top_path equal to /index.html."""
    report = load_report()
    assert report["top_path"] == "/index.html"