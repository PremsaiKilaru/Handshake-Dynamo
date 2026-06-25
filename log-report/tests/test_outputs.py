import json
import re
from collections import Counter
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _ground_truth():
    paths = Counter()
    ips = set()
    total = 0
    with LOG_PATH.open() as fh:
        for raw in fh:
            line = raw.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top = paths.most_common(1)[0][0] if paths else ""
    return total, len(ips), top


EXPECTED_TOTAL, EXPECTED_UNIQUE_IPS, EXPECTED_TOP_PATH = _ground_truth()


def test_report_exists():
    """criterion 1 — /app/report.json exists"""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"


def test_report_is_valid_json():
    """criterion 1 — report.json is valid JSON"""
    try:
        json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        pytest.fail(f"report.json is not valid JSON: {exc}")


@pytest.fixture
def report():
    return json.loads(REPORT_PATH.read_text())


def test_total_requests(report):
    """criterion 2 — total_requests equals the exact count of non-empty log lines"""
    assert "total_requests" in report, "total_requests key is missing"
    assert report["total_requests"] == EXPECTED_TOTAL, (
        f"expected {EXPECTED_TOTAL}, got {report['total_requests']}"
    )


def test_unique_ips(report):
    """criterion 3 — unique_ips equals the exact count of distinct IP addresses"""
    assert "unique_ips" in report, "unique_ips key is missing"
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected {EXPECTED_UNIQUE_IPS}, got {report['unique_ips']}"
    )


def test_top_path(report):
    """criterion 4 — top_path is the path with the highest request count"""
    assert "top_path" in report, "top_path key is missing"
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"expected {EXPECTED_TOP_PATH!r}, got {report['top_path']!r}"
    )
