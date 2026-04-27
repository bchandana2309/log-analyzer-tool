import pytest
from analyzer import parse_logs, analyze_errors
from collections import Counter
import os

def test_parse_logs_finds_errors(tmp_path):
    log_file = tmp_path / "test.log"
    log_file.write_text(
        "[2024-01-01 14:00:01] ERROR: Database connection failed\n"
        "[2024-01-01 14:05:23] INFO: Service started\n"
        "[2024-01-01 14:10:45] ERROR: Timeout exceeded\n"
    )
    errors = parse_logs(str(log_file))
    assert len(errors) == 2

def test_parse_logs_ignores_info(tmp_path):
    log_file = tmp_path / "test.log"
    log_file.write_text(
        "[2024-01-01 14:00:01] INFO: All good\n"
        "[2024-01-01 14:05:23] INFO: Service started\n"
    )
    errors = parse_logs(str(log_file))
    assert len(errors) == 0

def test_most_repeated_error(tmp_path):
    log_file = tmp_path / "test.log"
    log_file.write_text(
        "[2024-01-01 14:00:01] ERROR: Database connection failed\n"
        "[2024-01-01 14:05:23] ERROR: Database connection failed\n"
        "[2024-01-01 14:10:45] ERROR: Timeout exceeded\n"
    )
    errors = parse_logs(str(log_file))
    counts = Counter(errors)
    most_repeated = counts.most_common(1)[0]
    assert most_repeated[0] == "Database connection failed"
    assert most_repeated[1] == 2

def test_empty_log_file(tmp_path):
    log_file = tmp_path / "test.log"
    log_file.write_text("")
    errors = parse_logs(str(log_file))
    assert len(errors) == 0
    