import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "network-recon.py"


# Execute the CLI without generating network traffic
def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )


# CLI information tests
def test_help():
    result = run_cli("--help")

    assert result.returncode == 0
    assert "Network Reconnaissance Tool" in result.stdout
    assert "--ports" in result.stdout
    assert "--format" in result.stdout
    assert "--timeout" in result.stdout
    assert "--verbose" in result.stdout


def test_version():
    result = run_cli("--version")

    assert result.returncode == 0
    assert "2.0.0" in result.stdout


# Invalid argument tests
@pytest.mark.parametrize(
    ("args", "message"),
    [
        (
            ["999.999.999.999"],
            "Invalid IPv4 address",
        ),
        (
            ["127.0.0.1", "-p", "70000"],
            "Ports must be between",
        ),
        (
            ["127.0.0.1", "-p", "http"],
            "Ports must be comma-separated integers",
        ),
        (
            ["127.0.0.1", "-t", "0"],
            "Timeout must be between",
        ),
        (
            ["127.0.0.1", "-o", "../scan"],
            "Provide a filename without a directory path",
        ),
        (
            ["127.0.0.1", "-f", "pdf"],
            "invalid choice",
        ),
    ],
)
def test_invalid_arguments(args, message):
    result = run_cli(*args)

    assert result.returncode == 2
    assert message in result.stderr


def test_missing_target():
    result = run_cli()

    assert result.returncode == 2
    assert "required" in result.stderr
