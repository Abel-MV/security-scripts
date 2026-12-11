#Nmap scan execution and error handling.

import logging
import subprocess

logger = logging.getLogger(__name__)


class ScanError(Exception):
    """Represent an error during Nmap execution."""


def run_scan(
    target: str,
    ports: list[int],
    timeout: int = 60,
) -> str:
    #Execute an authorised TCP scan and return XML results.

    command = [
        "nmap",
        "-sT",
        "-sV",
        "-Pn",
        "-p", ",".join(str(port) for port in ports),
        "--reason",
        "-oX", "-",
        target,
    ]

    logger.info("Starting Nmap scan against %s", target)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=timeout,
        )

    except FileNotFoundError as error:
        raise ScanError("Nmap is not installed.") from error

    except subprocess.TimeoutExpired as error:
        raise ScanError("Scan timed out.") from error

    except subprocess.CalledProcessError as error:
        raise ScanError(
            f"Nmap execution failed: {error.stderr.strip()}"
        ) from error

    except OSError as error:
        raise ScanError(f"Unable to execute Nmap: {error}") from error

    logger.info("Nmap scan completed successfully.")

    return result.stdout
