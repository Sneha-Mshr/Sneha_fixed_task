import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_LINE_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected_report():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = REQUEST_LINE_RE.search(line)
            if m:
                paths[m.group(1)] += 1
    top_count = paths.most_common(1)[0][1]
    top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_paths


def test_report_exists_and_is_valid_json():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    try:
        json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}")


def test_report_has_correct_values():
    report = json.loads(REPORT_PATH.read_text())
    expected_total, expected_unique_ips, expected_top_paths = _expected_report()

    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"report.json is missing required key '{key}'"

    assert report["total_requests"] == expected_total, (
        f"total_requests: expected {expected_total}, got {report['total_requests']}"
    )
    assert report["unique_ips"] == expected_unique_ips, (
        f"unique_ips: expected {expected_unique_ips}, got {report['unique_ips']}"
    )
    assert report["top_path"] in expected_top_paths, (
        f"top_path: expected one of {sorted(expected_top_paths)}, got {report['top_path']!r}"
    )