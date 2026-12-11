
#Unit tests for Nmap execution and error handling.

import subprocess
from unittest.mock import patch

import pytest

from scanner import ScanError, run_scan


def test_successful_scan():
    xml_output = "<nmaprun></nmaprun>"

    with patch("scanner.subprocess.run") as mock_run:
        mock_run.return_value.stdout = xml_output

        result = run_scan("127.0.0.1", [22, 80], 60)

        assert result == xml_output

        mock_run.assert_called_once_with(
            [
                "nmap",
                "-sT",
                "-sV",
                "-Pn",
                "-p", "22,80",
                "--reason",
                "-oX", "-",
                "127.0.0.1",
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
        )


def test_nmap_not_installed():
    with (
        patch(
            "scanner.subprocess.run",
            side_effect=FileNotFoundError,
        ),
        pytest.raises(ScanError, match="Nmap is not installed"),
    ):
        run_scan("127.0.0.1", [80])


def test_scan_timeout():
    with (
        patch(
            "scanner.subprocess.run",
            side_effect=subprocess.TimeoutExpired("nmap", 60),
        ),
        pytest.raises(ScanError, match="Scan timed out"),
    ):
        run_scan("127.0.0.1", [80])


def test_nmap_execution_failure():
    error = subprocess.CalledProcessError(
        returncode=1,
        cmd="nmap",
        stderr="Test execution error",
    )

    with (
        patch("scanner.subprocess.run", side_effect=error),
        pytest.raises(ScanError, match="Nmap execution failed"),
    ):
        run_scan("127.0.0.1", [80])


def test_operating_system_error():
    with (
        patch(
            "scanner.subprocess.run",
            side_effect=OSError("Permission denied"),
        ),
        pytest.raises(ScanError, match="Unable to execute Nmap"),
    ):
        run_scan("127.0.0.1", [80])
