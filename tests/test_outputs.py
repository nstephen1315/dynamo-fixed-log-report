import json
from pathlib import Path


def test_total_requests():
    """Criterion 2: total_requests must be 6."""
    report = Path("/app/report.json")
    with open(report) as f:
        data = json.load(f)
    assert data["total_requests"] == 6, "total_requests should be 6"


def test_unique_ips():
    """Criterion 3: unique_ips must be 3."""
    report = Path("/app/report.json")
    with open(report) as f:
        data = json.load(f)
    assert data["unique_ips"] == 3, "unique_ips should be 3"


def test_top_path():
    """Criterion 4: top_path must be '/index.html'."""
    report = Path("/app/report.json")
    with open(report) as f:
        data = json.load(f)
    assert data["top_path"] == "/index.html", "top_path should be /index.html"


def test_report_structure():
    """Criterion 5: report.json is valid JSON with required fields."""
    report = Path("/app/report.json")
    assert report.exists(), "report.json not found"
    with open(report) as f:
        data = json.load(f)
    for field in ("total_requests", "unique_ips", "top_path"):
        assert field in data, f"missing field: {field}"
    assert isinstance(data["total_requests"], int), "total_requests must be integer"
    assert isinstance(data["unique_ips"], int), "unique_ips must be integer"
    assert isinstance(data["top_path"], str), "top_path must be string"