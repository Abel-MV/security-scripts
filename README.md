
# Security Scripts & Automation

A collection of cybersecurity scripts and automation tools developed to practise programming, network reconnaissance, file integrity verification and system administration.

This repository contains practical, documented tools written in Python and is structured to accommodate additional programming languages as future projects are developed.

Each published tool includes its source code, usage instructions, technical documentation and supporting validation evidence. More advanced projects incorporate modular architecture, automated testing, static analysis and continuous integration.

## Objectives

- Develop practical programming and automation skills.
- Build reusable command-line tools for cybersecurity tasks.
- Strengthen knowledge of networking, operating systems and security utilities.
- Apply input validation, error handling and secure coding practices.
- Implement modular and maintainable software architecture.
- Apply automated testing and continuous integration.
- Document implementation, testing and observed results.
- Maintain clear and reproducible technical projects.

## Tools

### Python

| Tool | Description | Status |
|---|---|---|
| [Nmap Reconnaissance Tool](python/nmap-reconnaissance-tool/) | Modular network reconnaissance tool supporting TCP scanning, service detection, XML processing and TXT/JSON/CSV reporting. | Completed — v2.0 |
| [File Integrity Checker](python/file-integrity-checker/) | Modular integrity verification tool supporting multiple hash algorithms, directory baselines, change detection and JSON/CSV reporting. | Completed — v2.0 |

Both tools are publicly available with source code, automated tests, technical documentation and supporting validation evidence.

Additional programming languages will be introduced as new tools are developed, tested and documented.

## Project Details

### 1. Nmap Reconnaissance Tool

[![Nmap Reconnaissance Tool CI](https://github.com/Abel-MV/security-scripts/actions/workflows/nmap-recon-tests.yml/badge.svg?branch=main)](https://github.com/Abel-MV/security-scripts/actions/workflows/nmap-recon-tests.yml)
![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Tests](https://img.shields.io/badge/tests-68%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/module%20coverage-100%25-brightgreen)

A modular Python command-line application designed to automate IPv4 network reconnaissance using Nmap, process structured XML results and generate reports for network security analysis.

**Features**

- IPv4 address validation.
- TCP port validation, sorting and duplicate removal.
- TCP Connect scanning (`-sT`).
- Service version detection (`-sV`).
- Configurable scan timeout.
- Structured XML processing.
- Grouped port result processing.
- Compact terminal output and port state summaries.
- TXT, JSON and CSV report generation.
- Protection against overwriting existing reports.
- Output filename validation before scanning.
- Verbose logging and controlled error handling.
- Automated unit and CLI integration testing.
- Continuous integration through GitHub Actions.

**Technologies:** Python 3, Nmap, `argparse`, `ipaddress`, `subprocess`, `pathlib`, `xml.etree.ElementTree`, `json`, `csv`, `logging`, Pytest, pytest-cov, Ruff and GitHub Actions.

**Technical Validation**

| Validation | Result |
|---|---|
| Local automated tests | 68/68 passed |
| Remote automated tests | 68/68 passed |
| Measured statement coverage | 100% |
| Statements covered | 150/150 |
| Ruff static analysis | Passed |
| GitHub Actions | Passed |
| Supporting evidence | 16 screenshots |

Coverage applies to the validation, scanner and reporting modules. The CLI is validated through integration tests but is excluded from the coverage measurement.

The tool executes Nmap through Python rather than implementing its own network scanning engine.

It demonstrates how network reconnaissance, service enumeration and structured reporting can be integrated into reusable security automation workflows.

The tool is intended exclusively for authorised environments. Service version detection does not independently establish the existence of vulnerabilities.

**Status:** Completed — v2.0.

**Validation:** Source code, automated tests, documentation, sixteen supporting evidence screenshots and successful CI validation.

[View Nmap Reconnaissance Tool](python/nmap-reconnaissance-tool/)

### 2. File Integrity Checker

[![File Integrity Checker CI](https://github.com/Abel-MV/security-scripts/actions/workflows/file-integrity-tests.yml/badge.svg?branch=main)](https://github.com/Abel-MV/security-scripts/actions/workflows/file-integrity-tests.yml)
![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Tests](https://img.shields.io/badge/tests-24%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/module%20coverage-100%25-brightgreen)

A modular Python command-line application designed to calculate cryptographic hashes, verify file integrity and detect changes across directories using reference baselines.

**Features**

- SHA-256, SHA-512, SHA-1 and MD5 hashing.
- Individual file integrity verification.
- Recursive directory scanning.
- JSON integrity baseline generation.
- Detection of new, deleted, modified and unchanged files.
- Structured JSON and CSV reporting.
- Dedicated CLI subcommands.
- Verbose logging and controlled error handling.
- Protection against accidental output overwriting.
- Automated unit and integration testing.
- Continuous integration through GitHub Actions.

**Technologies:** Python 3, `hashlib`, `hmac`, `pathlib`, `argparse`, `json`, `csv`, `logging`, Pytest, pytest-cov, Ruff and GitHub Actions.

**Technical Validation**

| Validation | Result |
|---|---|
| Local automated tests | 24/24 passed |
| Remote automated tests | 24/24 passed |
| Measured statement coverage | 100% |
| Statements covered | 62/62 |
| Ruff static analysis | Passed |
| GitHub Actions | Passed |
| Supporting evidence | 14 screenshots |

Coverage applies to the hashing, baseline and reporting modules. The CLI is validated through integration tests but is excluded from the coverage measurement.

The tool demonstrates how cryptographic hashes and reference baselines can support digital forensics, integrity verification and defensive security workflows.

A matching hash does not independently establish authenticity or prove that a file is free from malware. The application performs on-demand checks rather than continuous monitoring.

**Status:** Completed — v2.0.

**Validation:** Source code, automated tests, documentation, fourteen supporting evidence screenshots and successful CI validation.

[View File Integrity Checker](python/file-integrity-checker/)

## Repository Organisation

Projects are organised by programming language, with each tool maintained in its own directory.

```text
security-scripts/
├── .github/
│   └── workflows/
│       ├── file-integrity-tests.yml
│       └── nmap-recon-tests.yml
├── python/
│   ├── nmap-reconnaissance-tool/
│   └── file-integrity-checker/
└── README.md
```
