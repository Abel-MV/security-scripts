#Directory scanning and integrity baseline management.

import json
from datetime import UTC, datetime
from pathlib import Path

from hashing import DEFAULT_ALGORITHM, calculate_hash


def scan_directory(
    directory: Path,
    algorithm: str = DEFAULT_ALGORITHM,
    exclude: Path | None = None,
) -> dict[str, str]:
    """Recursively calculate hashes for files in a directory."""
    if not directory.is_dir():
        raise NotADirectoryError(f"Invalid directory: {directory}")

    files = {}

    for file_path in sorted(directory.rglob("*")):
        if file_path.is_symlink():
            continue

        if not file_path.is_file():
            continue

        if exclude and file_path.resolve() == exclude.resolve():
            continue

        relative_path = file_path.relative_to(directory).as_posix()
        files[relative_path] = calculate_hash(file_path, algorithm)

    return files


def create_baseline(
    directory: Path,
    output: Path,
    algorithm: str = DEFAULT_ALGORITHM,
) -> dict:
    """Create and save a directory integrity baseline."""
    if output.exists():
        raise FileExistsError(
            f"Baseline already exists: {output}"
        )

    baseline = {
        "version": 1,
        "created_at": datetime.now(UTC).isoformat(),
        "algorithm": algorithm,
        "files": scan_directory(directory, algorithm, exclude=output),
    }

    with output.open("x", encoding="utf-8") as file:
        json.dump(baseline, file, indent=4)

    return baseline


def compare_baseline(
    directory: Path,
    baseline_path: Path,
) -> dict[str, list[str]]:
    """Compare current files against a saved integrity baseline."""
    baseline = json.loads(
        baseline_path.read_text(encoding="utf-8")
    )

    original = baseline["files"]
    current = scan_directory(
        directory,
        baseline["algorithm"],
        exclude=baseline_path,
    )

    original_paths = set(original)
    current_paths = set(current)

    shared_paths = original_paths & current_paths

    return {
        "new": sorted(current_paths - original_paths),
        "deleted": sorted(original_paths - current_paths),
        "modified": sorted(
            path for path in shared_paths
            if original[path] != current[path]
        ),
        "unchanged": sorted(
            path for path in shared_paths
            if original[path] == current[path]
        ),
    }