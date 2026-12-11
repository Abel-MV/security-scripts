# Nmap Reconnaissance Tool

**Version:** 2.0.0  
**Language:** Python 3  
**Test environment:** Kali Linux, VMware Workstation Pro, Python 3.14  
**Status:** Completed — locally tested  
**Last updated:** 11 December 2026

## Overview

A modular Python command-line tool designed to automate IPv4 network reconnaissance using Nmap. The tool validates user input, executes TCP Connect scans, processes structured XML results and generates reports in TXT, JSON and CSV formats.

Version 2.0 introduces a modular architecture, improved error handling, structured reporting, logging, automated testing and continuous integration.

The tool wraps Nmap rather than implementing its own port scanner or vulnerability assessment engine.

## Features

- IPv4 address validation.
- TCP port validation, sorting and duplicate removal.
- TCP Connect scanning and service version detection.
- Configurable scan timeout.
- Structured Nmap XML processing.
- Grouped port result processing.
- Compact terminal output with dynamically aligned columns.
- Port state summaries.
- TXT, JSON and CSV report generation.
- Report overwrite protection.
- Output filename validation before scanning.
- Verbose logging.
- Exception handling and exit codes.
- Automated unit and CLI integration tests.
- Code coverage and Ruff validation.
- GitHub Actions continuous integration.

## Architecture

```mermaid
flowchart TD
    A[Command-line input] --> B[network-recon.py]
    B --> C[validation.py]
    C --> D[scanner.py]
    D --> E[Nmap]
    E --> F[XML results]
    F --> G[reporting.py]
    G --> H[Terminal output]
    G --> I[TXT report]
    G --> J[JSON report]
    G --> K[CSV report]

    classDef cli fill:#164e63,stroke:#22d3ee,color:#fff
    classDef module fill:#14532d,stroke:#4ade80,color:#fff
    classDef scan fill:#4c1d95,stroke:#c084fc,color:#fff
    classDef output fill:#78350f,stroke:#fbbf24,color:#fff

    class A,B cli
    class C,D,G module
    class E,F scan
    class H,I,J,K output
```

### Project Structure

```text
nmap-reconnaissance-tool/
├── network-recon.py
├── validation.py
├── scanner.py
├── reporting.py
├── requirements-dev.txt
├── .gitignore
├── README.md
├── evidence/
└── tests/
    ├── test_validation.py
    ├── test_scanner.py
    ├── test_reporting.py
    └── test_cli.py
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `network-recon.py` | CLI and execution flow |
| `validation.py` | IPv4, port and timeout validation |
| `scanner.py` | Nmap execution and error handling |
| `reporting.py` | XML processing and report generation |
| `tests/` | Automated unit and integration tests |

## Requirements

- Python 3.10 or later.
- Nmap available in `PATH`.
- Permission to scan the selected target.

No third-party Python packages are required for normal operation.

On Kali Linux, Nmap can be installed using:

```bash
sudo apt update
sudo apt install nmap
```

## Usage

Run the following commands from the tool's directory.

### Display Help

```bash
python3 network-recon.py --help
```

### Display Version

```bash
python3 network-recon.py --version
```

### Scan Default Ports

```bash
python3 network-recon.py 127.0.0.1
```

### Scan Selected Ports

```bash
python3 network-recon.py 127.0.0.1 -p 22,80,443,8080
```

### Enable Verbose Logging

```bash
python3 network-recon.py 127.0.0.1 -p 8080 -v
```

### Configure Scan Timeout

```bash
python3 network-recon.py 127.0.0.1 -p 8080 -t 120
```

### Export Reports

TXT:

```bash
python3 network-recon.py 127.0.0.1 -p 8080 -o local-scan -f txt
```

JSON:

```bash
python3 network-recon.py 127.0.0.1 -p 8080 -o local-scan -f json
```

CSV:

```bash
python3 network-recon.py 127.0.0.1 -p 8080 -o local-scan -f csv
```

Reports are stored in the local `reports/` directory, which is excluded from version control. Existing reports cannot be overwritten.

## Command-Line Arguments

| Argument | Description | Default |
|---|---|---|
| `target` | Target IPv4 address | Required |
| `-p`, `--ports` | Comma-separated TCP ports | 22,80,443 |
| `-o`, `--output` | Output report filename | None |
| `-f`, `--format` | TXT, JSON or CSV | txt |
| `-t`, `--timeout` | Scan timeout in seconds | 60 |
| `-v`, `--verbose` | Enable informational logging | Disabled |
| `--version` | Display tool version | |
| `-h`, `--help` | Display help | |

## Implementation

The tool executes Nmap using Python's `subprocess` module and processes XML output using `xml.etree.ElementTree`.

The generated Nmap command follows this pattern:

```bash
nmap -sT -sV -Pn -p 22,80,443 --reason -oX - 127.0.0.1
```

Grouped port results are expanded when Nmap provides explicit port numbers and ranges. If grouped port details are incomplete, report generation is rejected rather than producing inaccurate results.

## Evidence and Observed Results

All live scans documented below were performed against an authorised local virtual machine.

### E05 — Command-Line Interface

Validation of the updated CLI and available arguments.

![E05 — CLI help](evidence/E05-nmap-reconnaissance-tool-v2-cli-help.png)

### E06 — Input Validation

Rejection of invalid IPv4 addresses, port numbers and timeout values.

![E06 — Input validation](evidence/E06-nmap-reconnaissance-tool-v2-input-validation.png)

### E07 — Local Scan

Successful TCP Connect scan with logging and a compact port state summary.

![E07 — Local scan](evidence/E07-nmap-reconnaissance-tool-v2-local-scan.png)

### E08 — Service Detection

Detection of an active HTTP service on TCP port 8080, identified as SimpleHTTPServer 0.6.

![E08 — Service detection](evidence/E08-nmap-reconnaissance-tool-v2-service-detection.png)

### E09 — TXT Export

Successful generation of a human-readable text report.

![E09 — TXT export](evidence/E09-nmap-reconnaissance-tool-v2-txt-export.png)

### E10 — JSON Export

Structured JSON output containing port and service information.

![E10 — JSON export](evidence/E10-nmap-reconnaissance-tool-v2-json-export.png)

### E11 — CSV Export

Successful export of structured scan results in CSV format.

![E11 — CSV export](evidence/E11-nmap-reconnaissance-tool-v2-csv-export.png)

### E12 — Overwrite Protection

Rejection of an attempt to overwrite an existing report.

![E12 — Overwrite protection](evidence/E12-nmap-reconnaissance-tool-v2-overwrite-protection.png)

### E13 — Path Validation

Rejection of an output filename containing a relative directory path.

![E13 — Path validation](evidence/E13-nmap-reconnaissance-tool-v2-path-validation.png)

## Automated Testing

The automated test suite uses Pytest, mock objects and temporary directories to validate the tool without requiring live network scans.

### Recorded Local Results

| Metric | Result |
|---|---:|
| Automated tests | 68 |
| Passed | 68 |
| Failed | 0 |
| Statements covered | 150/150 |
| Statement coverage | 100% |
| Ruff validation | Passed |

### Coverage by Module

| Module | Statements | Coverage |
|---|---:|---:|
| `validation.py` | 18 | 100% |
| `scanner.py` | 19 | 100% |
| `reporting.py` | 113 | 100% |
| **Total** | **150** | **100%** |

The coverage measurement applies to the three listed modules. The CLI is tested separately but is not included in the coverage calculation.

### E14 — Pytest and Coverage

![E14 — Pytest and coverage](evidence/E14-nmap-reconnaissance-tool-v2-pytest-coverage.png)

### E15 — Ruff Validation

![E15 — Ruff validation](evidence/E15-nmap-reconnaissance-tool-v2-ruff-validation.png)

### Reproduce the Tests

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the automated tests and coverage measurement:

```bash
python -m pytest tests/ -q \
  --cov=validation \
  --cov=scanner \
  --cov=reporting \
  --cov-report=term-missing
```

Run Ruff:

```bash
ruff check .
```

## Continuous Integration

A dedicated GitHub Actions workflow is configured to run Ruff, Pytest and code coverage using Python 3.14 on an Ubuntu runner.

Workflow:

`.github/workflows/nmap-recon-tests.yml`

### GitHub Actions Validation

The workflow was successfully validated on 11 December 2026.

| Metric | Result |
|---|---:|
| Workflow status | Success |
| Automated tests | 68/68 passed |
| Statements covered | 150/150 |
| Statement coverage (three core modules) | 100% |
| Ruff validation | Passed |
| Workflow duration | 18 seconds |

### E16 — GitHub Actions Validation

![E16 — GitHub Actions validation](evidence/E16-nmap-reconnaissance-tool-v2-github-actions.png)


## Security Considerations and Limitations

- **Authorisation:** Use only against systems you own or are explicitly authorised to scan.
- **Input validation:** IPv4 syntax validation does not establish authorisation.
- **Command execution:** Nmap arguments are passed as a list without `shell=True`.
- **Report protection:** Existing reports cannot be overwritten, and output filenames cannot contain directory paths.
- **Data privacy:** Scan reports may contain sensitive infrastructure information and should not be published without review.
- **Scan scope:** The tool supports individual IPv4 targets and explicitly selected TCP ports.
- **Service identification:** Detected service versions do not establish the existence of vulnerabilities.
- **Grouped results:** Complete grouped port details are required to reconstruct individual port records.
- **Testing:** Full statement coverage does not guarantee the absence of defects.

## Version History

### Version 2.0.0 — 11 December 2026

- Modular architecture.
- Improved CLI and validation.
- Structured XML processing.
- Grouped port handling.
- TXT, JSON and CSV reporting.
- Compact terminal presentation.
- Logging and improved exception handling.
- Automated testing and code coverage.
- Ruff and GitHub Actions integration.

### Version 1.0

Initial implementation supporting IPv4 validation, TCP Connect scanning, service version detection and TXT report generation.

Original development evidence:

- [E01 — Python and Nmap integration](evidence/E01-python-nmap-integration.png)
- [E02 — Localhost scan](evidence/E02-localhost-scan-results.png)
- [E03 — Service version detection](evidence/E03-service-version-detection.png)
- [E04 — TXT report generation](evidence/E04-scan-report-generation.png)

## Future Improvements

- IPv6 support.
- TCP port-range input.
- Historical scan comparison.
- HTML reporting.
- Graphical user interface.

## References

- [Nmap Reference Guide](https://nmap.org/book/man.html)
- [Nmap XML Output](https://nmap.org/book/output-formats-xml-output.html)
- [Python argparse](https://docs.python.org/3/library/argparse.html)
- [Python subprocess](https://docs.python.org/3/library/subprocess.html)
- [Python ipaddress](https://docs.python.org/3/library/ipaddress.html)
- [Python ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html)
- [Pytest](https://docs.pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)
- [GitHub Actions](https://docs.github.com/en/actions)
