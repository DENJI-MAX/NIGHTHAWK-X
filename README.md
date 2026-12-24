<div align="center">
  <img src="docs/banner.png" width="100%" alt="NIGHTHAWK X Banner">
</div>

<br>

<div align="center">

# NIGHTHAWK X

### Cross-Platform Web Security Assessment Toolkit

**A modern Python-powered security assessment tool with a clean web dashboard and powerful CLI.**

<br>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/DENJI-MAX/NIGHTHAWK-X)
[![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.0.0-FF6D00?style=for-the-badge)](https://github.com/DENJI-MAX/NIGHTHAWK-X)
[![Stars](https://img.shields.io/github/stars/DENJI-MAX/NIGHTHAWK-X?style=for-the-badge&logo=github)](https://github.com/DENJI-MAX/NIGHTHAWK-X)

<br>

**Inspect. Understand. Improve.**

</div>

---

## Overview

**NIGHTHAWK X** is a cross-platform web security assessment toolkit built with Python.  
It helps developers, system administrators, and authorized security testers review common website security configurations and identify potentially risky exposures.

Two ways to work:

| Interface | Description |
|-----------|-------------|
| **Web Dashboard** | Browser-based interface for launching assessments and reviewing findings |
| **CLI** | Terminal-based workflow for running assessments and exporting JSON reports |

NIGHTHAWK X focuses on **low-impact checks**, readable evidence, and practical remediation guidance.

> **Project Scope**  
> NIGHTHAWK X is a configuration and exposure review tool.  
> It is **not** a full penetration-testing framework and does not prove that a target is exploitable.

---

## Key Features

### Web Security Assessment

- TLS certificate validation
- TLS protocol & cipher information reporting
- HTTP / HTTPS behavior review
- HTTP security header inspection
- Cookie security attribute review
- HTML form inventory
- Same-host link discovery from the landing page
- Mixed-content detection
- HTTP form-action detection
- Server & technology banner observation
- `robots.txt` and `security.txt` availability checks

### Security Findings

Each finding includes:

- Severity level
- Confidence level
- Potential impact
- Supporting evidence
- Recommended remediation

### Dashboard & Reporting

- Browser-based Flask dashboard
- English, Persian (RTL), and Russian interface
- Local SQLite scan history
- JSON report export
- Browser print-to-PDF workflow

### Command-Line Interface

- Run assessments directly from terminal
- Multiple assessment profiles
- JSON export
- Fully cross-platform (Windows & Linux)

---

## Assessment Profiles

| Profile        | Description                                      |
|----------------|--------------------------------------------------|
| `passive`      | Standard low-impact review checks                |
| `safe-active`  | Standard checks + harmless HTTP OPTIONS request  |

> The `safe-active` profile does **not** perform exploitation or submit application forms.

---

## Installation

### Requirements

- Python **3.10+**
- Windows 10/11 or modern Linux
- Internet connection (for dependencies)
- Permission to assess the target

### 1. Clone the Repository

```bash
git clone https://github.com/DENJI-MAX/NIGHTHAWK-X.git
cd NIGHTHAWK-X
