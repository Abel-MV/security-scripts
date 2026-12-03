#Integration tests for the command-line interface.

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "file-integrity.py"


def run_cli(*args):
    """Execute the CLI and capture its output."""
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


def test_cli_help():
    result = run_cli("--help")

    assert result.returncode == 0
    assert "hash" in result.stdout
    assert "baseline" in result.stdout
    assert "verify" in result.stdout


def test_cli_version():
    result = run_cli("--version")

    assert result.returncode == 0
    assert "2.0.0" in result.stdout


def test_cli_hash(tmp_path):
    evidence = tmp_path / "evidence.txt"
    evidence.write_text("Test evidence")

    result = run_cli("hash", evidence)

    assert result.returncode == 0
    assert "SHA256" in result.stdout


def test_cli_hash_mismatch(tmp_path):
    evidence = tmp_path / "evidence.txt"
    evidence.write_text("Test evidence")

    result = run_cli("hash", evidence, "--verify", "0" * 64)

    assert result.returncode == 1
    assert "Integrity: FAIL" in result.stdout


def test_cli_missing_file(tmp_path):
    result = run_cli("hash", tmp_path / "missing.txt")

    assert result.returncode == 2
    assert "ERROR" in result.stderr


def test_cli_baseline_and_verification(tmp_path):
    directory = tmp_path / "evidence"
    directory.mkdir()

    evidence = directory / "evidence.txt"
    evidence.write_text("Original evidence")

    baseline = tmp_path / "baseline.json"

    result = run_cli("baseline", directory, "--output", baseline)

    assert result.returncode == 0
    assert baseline.exists()

    result = run_cli("verify", directory, "--baseline", baseline)

    assert result.returncode == 0
    assert "Integrity: PASS" in result.stdout

    evidence.write_text("Modified evidence")

    result = run_cli("verify", directory, "--baseline", baseline)

    assert result.returncode == 1
    assert "Integrity: FAIL" in result.stdout