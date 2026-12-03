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
| [Nmap Reconnaissance Tool](python/nmap-reconnaissance-tool/) | Automates TCP port scanning, service detection and TXT report generation using Nmap. | Completed — v1.0 |
| [File Integrity Checker](python/file-integrity-checker/) | Modular integrity verification tool supporting multiple hash algorithms, directory baselines, change detection and JSON/CSV reporting. | Completed — v2.0 |

Both tools are publicly available with source code, technical documentation and supporting validation evidence.

Additional programming languages will be introduced as new tools are developed, tested and documented.

## Project Details

### 1. Nmap Reconnaissance Tool

A Python command-line application designed to automate basic network reconnaissance using Nmap.

**Features**

- IPv4 address validation.
- Configurable TCP port selection.
- TCP Connect scanning (`-sT`).
- Service version detection (`-sV`).
- Optional TXT report generation.
- Protection against overwriting existing reports.
- Error handling for invalid input, unavailable executables and scan timeouts.

**Technologies:** Python 3, Nmap, `argparse`, `ipaddress`, `subprocess` and `pathlib`.

The tool executes Nmap through Python rather than implementing its own network scanning engine.

**Status:** Completed — v1.0.

**Validation:** Source code, documentation and four supporting evidence screenshots published.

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
│       └── file-integrity-tests.yml
├── python/
│   ├── nmap-reconnaissance-tool/
│   └── file-integrity-checker/
└── README.md
