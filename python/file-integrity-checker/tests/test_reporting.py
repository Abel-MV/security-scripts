#Tests for JSON and CSV report generation.

import csv
import json

import pytest

from reporting import export_csv, export_json


@pytest.fixture
def results():
    return {
        "new": ["system.log"],
        "deleted": ["backup.txt"],
        "modified": ["security.log"],
        "unchanged": ["evidence.txt"],
    }


def test_export_json(tmp_path, results):
    output = tmp_path / "report.json"

    export_json(results, output)

    report = json.loads(output.read_text())

    assert "generated_at" in report
    assert report["results"] == results
    assert report["summary"] == {
        "new": 1,
        "deleted": 1,
        "modified": 1,
        "unchanged": 1,
    }


def test_export_csv(tmp_path, results):
    output = tmp_path / "report.csv"

    export_csv(results, output)

    with output.open(newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    assert rows == [
        ["Status", "File"],
        ["NEW", "system.log"],
        ["DELETED", "backup.txt"],
        ["MODIFIED", "security.log"],
        ["UNCHANGED", "evidence.txt"],
    ]


@pytest.mark.parametrize("exporter", [export_json, export_csv])
def test_report_overwrite_protection(tmp_path, results, exporter):
    output = tmp_path / "existing_report.txt"
    output.write_text("Original content")

    with pytest.raises(FileExistsError):
        exporter(results, output)

    assert output.read_text() == "Original content"