#Tests for directory scanning and baseline verification.

import json

import pytest

from baseline import compare_baseline, create_baseline, scan_directory


def test_recursive_scan(tmp_path):
    subdirectory = tmp_path / "logs"
    subdirectory.mkdir()
    (subdirectory / "system.log").write_text("System data")

    results = scan_directory(tmp_path)

    assert "logs/system.log" in results


def test_create_baseline(tmp_path):
    (tmp_path / "evidence.txt").write_text("Original evidence")
    output = tmp_path / "baseline.json"

    baseline = create_baseline(tmp_path, output)

    assert output.exists()
    assert baseline["algorithm"] == "sha256"
    assert "evidence.txt" in baseline["files"]
    assert json.loads(output.read_text()) == baseline


def test_detect_changes(tmp_path):
    (tmp_path / "unchanged.txt").write_text("Original")
    (tmp_path / "modified.txt").write_text("Original")
    (tmp_path / "deleted.txt").write_text("Original")

    output = tmp_path / "baseline.json"
    create_baseline(tmp_path, output)

    (tmp_path / "modified.txt").write_text("Modified")
    (tmp_path / "deleted.txt").unlink()
    (tmp_path / "new.txt").write_text("New file")

    results = compare_baseline(tmp_path, output)

    assert results["new"] == ["new.txt"]
    assert results["deleted"] == ["deleted.txt"]
    assert results["modified"] == ["modified.txt"]
    assert results["unchanged"] == ["unchanged.txt"]


def test_baseline_overwrite_protection(tmp_path):
    output = tmp_path / "baseline.json"
    create_baseline(tmp_path, output)
    original = output.read_bytes()

    with pytest.raises(FileExistsError):
        create_baseline(tmp_path, output)

    assert output.read_bytes() == original


def test_invalid_directory(tmp_path):
    with pytest.raises(NotADirectoryError):
        scan_directory(tmp_path / "missing")


def test_symbolic_link_exclusion(tmp_path):
    original = tmp_path / "evidence.txt"
    original.write_text("Original evidence")

    link = tmp_path / "link.txt"
    link.symlink_to(original)

    results = scan_directory(tmp_path)

    assert "evidence.txt" in results
    assert "link.txt" not in results