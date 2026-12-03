#Export file integrity results to JSON and CSV.

import csv
import json
from datetime import UTC, datetime
from pathlib import Path


def export_json(
    results: dict[str, list[str]],
    output: Path,
) -> None:
    """Export integrity verification results to JSON."""
    report = {
        "generated_at": datetime.now(UTC).isoformat(),
        "summary": {
            status: len(files)
            for status, files in results.items()
        },
        "results": results,
    }

    with output.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=4)


def export_csv(
    results: dict[str, list[str]],
    output: Path,
) -> None:
    """Export integrity verification results to CSV."""
    with output.open(
        "x", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Status", "File"])

        for status, files in results.items():
            for file_path in files:
                writer.writerow([status.upper(), file_path])