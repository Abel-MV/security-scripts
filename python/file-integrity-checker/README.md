# File Integrity Checker

[![File Integrity Checker CI](https://github.com/Abel-MV/security-scripts/actions/workflows/file-integrity-tests.yml/badge.svg?branch=main)](https://github.com/Abel-MV/security-scripts/actions/workflows/file-integrity-tests.yml)
![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![Tests](https://img.shields.io/badge/tests-24%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/module%20coverage-100%25-brightgreen)

## Overview

**Status:** Completed — v2.0  
**Release date:** 3 December 2026  
**Language:** Python 3  
**Tested environment:** Kali Linux, Python 3.14.10, VMware Workstation Pro  
**CI environment:** GitHub Actions — Ubuntu Linux  
**Runtime dependencies:** Python standard library only  
**Development tools:** Pytest, pytest-cov, Ruff, GitHub Actions  
**Category:** Digital Forensics / Security Automation  

File Integrity Checker is a modular Python command-line tool designed to calculate cryptographic hashes, verify file integrity and detect changes across directories using reference baselines.

Originally developed as a single-file SHA-256 verification script, version 2.0 introduces multiple hashing algorithms, recursive directory scanning, structured reporting, automated testing and continuous integration.

The tool performs on-demand integrity checks. It does not continuously monitor files or determine whether their contents are safe.

## Objectives

- Calculate and verify cryptographic file hashes.
- Establish reference baselines for directories.
- Detect newly created, modified and deleted files.
- Generate structured integrity reports.
- Handle execution and file access errors.
- Apply modular Python development practices.
- Implement automated testing and continuous integration.

## Version History

| Version | Description |
| --- | --- |
| v1.0 | Individual SHA-256 hash calculation and verification. |
| v2.0 | Modular architecture, multiple algorithms, directory baselines, change detection, structured reporting, logging, automated testing and CI. |

## Features

- SHA-256, SHA-512, SHA-1 and MD5 hashing.
- Individual file integrity verification.
- Recursive directory scanning.
- JSON integrity baselines with UTC timestamps.
- Detection of new, deleted, modified and unchanged files.
- JSON and CSV report generation.
- Command-line interface with dedicated subcommands.
- Verbose logging and controlled error handling.
- Protection against accidental baseline and report overwriting.
- Automated unit and integration tests.
- Automated validation through GitHub Actions.

## Architecture

```mermaid
%%{init: {'theme':'dark', 'flowchart': {'curve':'linear'}}}%%
flowchart TD
    A["File Integrity Checker v2.0"]
    B["CLI - file-integrity.py"]

    A --> B

    B --> C["Hashing"]
    B --> D["Baseline Management"]
    B --> E["Reporting"]

    C --> F["SHA-256 / SHA-512 / SHA-1 / MD5"]
    D --> G["Directory Integrity Verification"]
    E --> H["JSON / CSV"]

    B --> L["Logging"]

    A --> I["GitHub Repository"]
    I --> J["GitHub Actions"]

    J --> K["Pytest - 24 Tests"]
    J --> M["Ruff - Code Quality"]

    K --> N["Validation Results"]
    M --> N

    classDef main fill:#0891b2,stroke:#67e8f9,color:#ffffff
    classDef cli fill:#2563eb,stroke:#60a5fa,color:#ffffff
    classDef modules fill:#7c3aed,stroke:#a78bfa,color:#ffffff
    classDef output fill:#047857,stroke:#34d399,color:#ffffff
    classDef github fill:#374151,stroke:#9ca3af,color:#ffffff
    classDef validation fill:#b45309,stroke:#fbbf24,color:#ffffff

    class A main
    class B cli
    class C,D,E,L modules
    class F,G,H,N output
    class I github
    class J,K,M validation
```

## Requirements

- Python **3.11 or later**.
- Read permission for files and directories being analysed.
- Write permission for baseline and report destinations.

No third-party packages are required to run the application.

The application was validated using Python 3.14.10.

## Installation

Clone the repository:

```bash
git clone https://github.com/Abel-MV/security-scripts.git
```

Navigate to the project directory:

```bash
cd security-scripts/python/file-integrity-checker
```

### Development Environment

Install the optional testing and code quality dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Usage

Run the following commands from the project directory.

### Command-line Help

```bash
python3 file-integrity.py --help
```

### Display Version

```bash
python3 file-integrity.py --version
```

### Calculate a SHA-256 Hash

```bash
python3 file-integrity.py hash test.txt
```

SHA-256 is the default hashing algorithm.

### Select a Hashing Algorithm

```bash
python3 file-integrity.py hash test.txt --algorithm sha512
```

| Algorithm | Intended use |
| --- | --- |
| SHA-256 | Default integrity verification. |
| SHA-512 | Alternative SHA-2 integrity verification. |
| SHA-1 | Legacy compatibility only. |
| MD5 | Legacy compatibility only. |

### Verify a File Against a Reference Hash

```bash
python3 file-integrity.py hash test.txt --verify EXPECTED_HASH
```

Replace `EXPECTED_HASH` with a trusted reference digest calculated using the selected algorithm.

A matching digest indicates that the calculated and supplied values are identical. A mismatch may indicate changed file contents or an incorrect reference hash.

### Create a Directory Baseline

```bash
python3 file-integrity.py baseline ./target-directory --output baseline.json
```

The baseline stores:

- Baseline format version.
- UTC creation timestamp.
- Selected hashing algorithm.
- Relative file paths and corresponding hashes.

The target directory must exist before execution.

### Verify Directory Integrity

```bash
python3 file-integrity.py verify ./target-directory --baseline baseline.json
```

The tool compares the current directory contents against the reference baseline.

| Status | Description |
| --- | --- |
| NEW | File added since baseline creation. |
| DELETED | Previously recorded file no longer present. |
| MODIFIED | File digest differs from the reference. |
| UNCHANGED | File digest matches the reference. |

### Export Integrity Reports

```bash
python3 file-integrity.py verify ./target-directory --baseline baseline.json --json report.json --csv report.csv
```

JSON reports provide structured results, timestamps and summary counts. CSV reports provide file paths and their corresponding integrity status.

Baseline and report destinations should be located outside the monitored directory.

Existing output files are not overwritten.

### Enable Verbose Logging

```bash
python3 file-integrity.py --verbose hash test.txt --algorithm sha512
```

### Exit Codes

| Code | Meaning |
| --- | --- |
| `0` | Successful operation or matching integrity state. |
| `1` | Integrity mismatch or directory changes detected. |
| `2` | Execution error or invalid command-line arguments. |

## Implementation

| Component | Purpose |
| --- | --- |
| [`file-integrity.py`](file-integrity.py) | CLI, logging and execution control. |
| [`hashing.py`](hashing.py) | Cryptographic hash calculation and comparison. |
| [`baseline.py`](baseline.py) | Recursive directory scanning and baseline comparison. |
| [`reporting.py`](reporting.py) | JSON and CSV report generation. |
| [`tests/`](tests/) | Automated unit and integration tests. |
| [`requirements-dev.txt`](requirements-dev.txt) | Optional development dependencies. |
| [`.gitignore`](.gitignore) | Excludes local environments and temporary artefacts. |

Files are read in binary mode using `hashlib.file_digest()`. Hash comparisons use `hmac.compare_digest()`.

The modular architecture separates command-line processing, hashing, baseline management and reporting.

## Validation and Evidence

### Version 1.0

The following evidence documents the original single-file implementation.

#### E01 — SHA-256 Hash Generation

Successful SHA-256 digest calculation.

![E01 - SHA-256 hash generation](evidence/E01-sha256-hash-generation.png)

#### E02 — File Modification Detection

A change in file contents produced a different digest.

![E02 - File modification detection](evidence/E02-file-modification-detection.png)

#### E03 — File Integrity Verification

Successful comparison against a matching reference digest.

![E03 - File integrity verification](evidence/E03-file-integrity-verification.png)

#### E04 — Invalid File Handling

Controlled error handling when attempting to read a non-existent file.

![E04 - Invalid file handling](evidence/E04-invalid-file-handling.png)

### Version 2.0

#### E05 — Multiple Hash Algorithms

Successful calculation of SHA-256, SHA-512, SHA-1 and MD5 digests.

![E05 - Multiple hash algorithms](evidence/E05-file-integrity-checker-multiple-hash-algorithms.png)

#### E06 — Baseline Generation

Creation of a JSON baseline containing three test files, their digests and a UTC timestamp.

![E06 - Baseline generation](evidence/E06-file-integrity-checker-baseline-generation.png)

#### E07 — Baseline Change Detection

Successful detection of new, deleted, modified and unchanged files within a controlled test directory.

![E07 - Baseline change detection](evidence/E07-file-integrity-checker-baseline-change-detection.png)

#### E08 — JSON and CSV Reporting

Generation and inspection of structured integrity reports.

![E08 - JSON and CSV reporting](evidence/E08-file-integrity-checker-json-csv-reporting.png)

#### E09 — Command-line Interface

Validation of the available command-line subcommands and options.

![E09 - CLI interface](evidence/E09-file-integrity-checker-cli-interface.png)

#### E10 — Baseline Overwrite Protection

Successful prevention of accidental baseline overwriting.

![E10 - Baseline overwrite protection](evidence/E10-file-integrity-checker-baseline-overwrite-protection.png)

#### E11 — CLI Hashing and Logging

Successful SHA-512 calculation with verbose logging enabled.

![E11 - CLI hashing and logging](evidence/E11-file-integrity-checker-cli-hashing-logging.png)

#### E12 — Automated Tests and Coverage

All 24 automated tests passed, with 100% statement coverage across the three measured functional modules.

![E12 - Automated tests and coverage](evidence/E12-file-integrity-checker-automated-tests-coverage.png)

#### E13 — Ruff Validation

Static code analysis completed without reported violations.

![E13 - Ruff validation](evidence/E13-file-integrity-checker-ruff-validation.png)

#### E14 — GitHub Actions Validation

Successful remote CI execution on Ubuntu Linux, reproducing the local automated testing and statement coverage results.

![E14 - GitHub Actions validation](evidence/E14-file-integrity-checker-github-actions-validation.png)

## Automated Testing

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

Measure statement coverage:

```bash
python -m pytest tests/ -q \
  --cov=hashing \
  --cov=baseline \
  --cov=reporting \
  --cov-report=term-missing
```

Run static code analysis:

```bash
ruff check .
```

### Test Results

| Component | Tests passed | Statement coverage |
| --- | ---: | ---: |
| Hashing | 8/8 | 100% |
| Baseline | 6/6 | 100% |
| Reporting | 4/4 | 100% |
| CLI | 6/6 | Not measured |
| **Total** | **24/24** | **100% of measured modules** |

### Statement Coverage

| Module | Statements | Missed | Coverage |
| --- | ---: | ---: | ---: |
| baseline.py | 33 | 0 | 100% |
| hashing.py | 14 | 0 | 100% |
| reporting.py | 15 | 0 | 100% |
| **Total** | **62** | **0** | **100%** |

The reported coverage applies to `hashing.py`, `baseline.py` and `reporting.py`. The CLI is tested through integration tests but is excluded from the coverage measurement.

### Validation Summary

| Validation | Result |
| --- | --- |
| Local automated tests | 24 passed |
| Remote automated tests | 24 passed |
| Failed tests in final validation | 0 |
| Measured statements | 62/62 covered |
| Ruff static analysis | Passed |
| Baseline overwrite protection | Passed |
| Report overwrite protection | Passed |
| JSON and CSV generation | Passed |
| GitHub Actions | Passed |

## Continuous Integration

The project uses GitHub Actions to automate code quality checks, testing and statement coverage reporting.

**Workflow:** [file-integrity-tests.yml](../../.github/workflows/file-integrity-tests.yml)

| Component | Configuration |
| --- | --- |
| Runner | Ubuntu Linux |
| Python | 3.14 |
| Checkout action | actions/checkout@v5 |
| Python setup action | actions/setup-python@v6 |
| Static analysis | Ruff |
| Automated testing | Pytest |
| Coverage | pytest-cov |
| Permissions | Read-only repository access |
| Triggers | Push, pull request, manual execution |

Path filters restrict automatic execution to changes affecting the File Integrity Checker project or its workflow.

### CI Validation Results

**Validation date:** 3 December 2026  
**Final execution:** Workflow run #3  
**Status:** Success  
**Job duration:** 14 seconds  
**Automated tests:** 24 passed in 0.63 seconds  
**Measured statement coverage:** 100%  

[View successful workflow execution](https://github.com/Abel-MV/security-scripts/actions/runs/47071367669)

### Troubleshooting

During the initial CI execution, Ruff reported an EXE001 error because the CLI script contained a shebang but did not retain its executable permission after being uploaded through the browser.

The unnecessary shebang was removed, preserving execution through the Python interpreter and resolving the validation failure.

The checkout and Python setup actions were subsequently updated to address a Node.js 20 deprecation warning.

The final workflow execution completed successfully, reproducing the local testing and coverage results.

## Security Considerations and Limitations

- Reference hashes and baselines must originate from trusted sources and be protected against unauthorised modification.
- SHA-256 is the recommended default algorithm.
- MD5 and SHA-1 are retained for legacy compatibility and are unsuitable for collision-resistant security applications.
- Matching hashes support content integrity verification but do not establish authenticity or prove that a file is malware-free.
- Symbolic links are excluded during recursive directory scanning.
- File metadata, permissions and ownership are not included in integrity comparisons.
- Directory scanning is not atomic; files may change during an operation.
- Inaccessible directories may be omitted during recursive scanning.
- Reference digest and baseline format validation remain limited.
- Logging does not provide a tamper-resistant audit trail.
- CSV reports containing untrusted filenames should be handled carefully when opened in spreadsheet applications.
- The application provides on-demand checks rather than continuous file integrity monitoring.
- Full statement coverage does not guarantee the absence of software defects.
- The application is an educational security tool, not a certified forensic solution.

## Lessons Learned

This project provided practical experience in:

- Modular Python application development.
- Cryptographic hashing and integrity verification.
- Recursive filesystem operations.
- Reference baseline management.
- Structured JSON and CSV reporting.
- CLI development, logging and exception handling.
- Automated unit and integration testing.
- Statement coverage and static code analysis.
- Continuous integration workflows.
- CI troubleshooting and dependency maintenance.

These capabilities are relevant to digital forensics, incident response, defensive security and security automation.

## Future Improvements

- Graphical user interface (GUI).
- Cryptographically signed integrity baselines.
- Stricter digest and baseline schema validation.
- Improved handling of inaccessible directories.
- Periodic integrity monitoring.
- Extended CLI coverage measurement.

## References

- [Python hashlib documentation](https://docs.python.org/3/library/hashlib.html)
- [Python hmac documentation](https://docs.python.org/3/library/hmac.html)
- [Python argparse documentation](https://docs.python.org/3/library/argparse.html)
- [Python pathlib documentation](https://docs.python.org/3/library/pathlib.html)
- [Pytest documentation](https://docs.pytest.org/)
- [Coverage.py documentation](https://coverage.readthedocs.io/)
- [Ruff documentation](https://docs.astral.sh/ruff/)
- [GitHub Actions documentation](https://docs.github.com/en/actions)

---

*Part of the [Security Scripts & Automation](../../README.md) repository.*
