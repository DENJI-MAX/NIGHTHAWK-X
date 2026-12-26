<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=250&color=0%3A080D16%2C52%3A12304A%2C100%3A00B7A8&text=NIGHTHAWK%20X&fontColor=ffffff&fontSize=58&fontAlignY=42&desc=CROSS-PLATFORM%20WEB%20SECURITY%20ASSESSMENT&descAlignY=65&descSize=15&animation=fadeIn&font=Rajdhani" width="100%" alt="Animated NIGHTHAWK X banner" />

# NIGHTHAWK X

### Cross-Platform Web Security Assessment Toolkit

**Inspect. Understand. Improve.**

A Python-powered security assessment tool with a modern web dashboard and command-line interface.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge&logo=linux&logoColor=white)](https://github.com/DENJI-MAX/NIGHTHAWK-X)
[![License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.0.0-00a99a?style=for-the-badge)](https://github.com/DENJI-MAX/NIGHTHAWK-X)

</div>

---

## ✦ Project navigation

[Overview](#overview) · [Features](#key-features) · [Interface](#interface) · [Installation](#installation) · [Dashboard](#launch-the-web-dashboard) · [CLI](#command-line-usage) · [Architecture](#project-architecture) · [Safety](#safety-scope-and-responsible-use)

---

## Overview

**NIGHTHAWK X** is a cross-platform web security assessment toolkit built with Python. It helps developers, system administrators, and authorized security testers review common website security configurations and identify potentially risky exposures.

The project provides two ways to work:

- **Web Dashboard:** A browser-based interface for launching assessments and reviewing findings.
- **Command-Line Interface (CLI):** A terminal-based workflow for running assessments and exporting JSON reports.

NIGHTHAWK X focuses on low-impact checks, readable evidence, and practical remediation guidance. It is designed to make basic web security reviews easier to understand and repeat.

> **Project scope:** NIGHTHAWK X is a configuration and exposure review tool. It is not a full penetration-testing framework and does not prove that a target is exploitable.

---

## Key Features

### Web Security Assessment

- TLS certificate validation.
- TLS protocol and cipher information reporting.
- HTTP and HTTPS behavior review.
- HTTP security header inspection.
- Cookie security attribute review.
- HTML form inventory.
- Same-host link discovery from the landing page.
- Mixed-content detection.
- HTTP form-action detection.
- Server and technology banner observation.
- `robots.txt` and `security.txt` availability checks.

### Security Findings

Each reported finding can include:

- Severity level.
- Confidence level.
- Potential impact.
- Supporting evidence.
- Recommended remediation.

The goal is not simply to display warnings, but to help users understand what was observed and what they can do about it.

### Dashboard and Reporting

- Browser-based Flask dashboard.
- English, Persian, and Russian interface.
- Persian right-to-left layout support.
- Local SQLite scan history.
- JSON report export.
- Browser-based print-to-PDF workflow.

### Command-Line Interface

- Run assessments from a terminal.
- Choose between available assessment profiles.
- Export results as JSON.
- Use the same project on Windows and Linux.

---

## Interface

NIGHTHAWK X includes a web dashboard for interacting with the assessment engine and reviewing results.

The dashboard is designed to keep scan information, findings, and supporting evidence organized in one place.

*Screenshots can be added to this section as the project interface evolves.*

---

## Assessment Profiles

NIGHTHAWK X currently provides two assessment profiles.

| Profile | Description |
|---|---|
| `passive` | Performs the standard low-impact review checks. |
| `safe-active` | Performs the standard checks and adds a harmless HTTP OPTIONS request. |

The `safe-active` profile does not perform exploitation or submit application forms.

---

## Installation

### Requirements

- Python 3.10 or newer.
- Windows 10/11 or a modern Linux distribution.
- Internet connection for installing Python dependencies.
- Permission to assess the selected target.

### 1. Clone the Repository

```bash
git clone https://github.com/DENJI-MAX/NIGHTHAWK-X.git
cd NIGHTHAWK-X
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
py -m venv .venv
.venv\Scripts\activate
```

**Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Launch the Web Dashboard

<div align="center">
  <img src="docs/scan-results.png"
       width="100%"
       alt="NIGHTHAWK X Banner">
</div>

After installing the dependencies, start the application:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The dashboard runs locally on your machine.

---

## Command-Line Usage

NIGHTHAWK X can also be used without opening the web dashboard.

### Passive Assessment

```bash
python cli.py https://example.com --profile passive --confirm-authorized --json report.json
```

### Safe-Active Assessment

```bash
python cli.py https://example.com --profile safe-active --confirm-authorized --json report.json
```

Replace `example.com` with a target you own or have explicit permission to assess.

The `--json` option exports the assessment results to the specified JSON file.

---

## Project Architecture

The project is organized into separate modules to keep the application interface, assessment logic, and local data storage distinct.

```text
NIGHTHAWK-X/
│
├── app.py
│   └── Flask web dashboard
│
├── cli.py
│   └── Command-line interface
│
├── scanner/
│   ├── engine.py
│   │   └── Assessment execution engine
│   │
│   ├── checks.py
│   │   └── Security configuration checks
│   │
│   ├── scope.py
│   │   └── Target scope and address validation
│   │
│   └── storage.py
│       └── Local SQLite storage
│
├── templates/
│   └── index.html
│       └── Dashboard interface
│
├── tests/
│   └── test_scope.py
│
├── .github/
│   └── workflows/
│       └── python.yml
│
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Safety, Scope and Responsible Use

NIGHTHAWK X is intended for authorized security assessment and defensive review.

**Only use this tool on websites and systems you own or are explicitly authorized to assess.**

The current implementation is deliberately limited to low-impact checks.

It does **not** perform:

- SQL injection exploitation or payload testing.
- Cross-site scripting (XSS) exploitation.
- Brute-force or credential attacks.
- Authentication bypass attempts.
- Fuzzing or destructive testing.
- Form submissions.
- State-changing application requests.
- Automated exploitation.

The scanner blocks non-public IP destinations and does not follow redirects.

These protections reduce risk, but they are not a guarantee against every possible network configuration or DNS-related edge case. Run assessments locally and only within an explicitly authorized scope.

A reported issue is an observation that may need manual validation. It should not automatically be interpreted as proof of a vulnerability or successful compromise.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web dashboard |
| SQLite | Local assessment history |
| HTML | Dashboard structure |
| CSS | Interface styling |
| JavaScript | Dashboard interactions |
| Requests / HTTP libraries | HTTP communication |
| GitHub Actions | Automated workflow checks |

---

## Development and Testing

Contributions and improvements are welcome.

To run the project locally, follow the installation instructions above.

The repository also includes a GitHub Actions workflow for Python syntax checks on Ubuntu and Windows.

Before submitting changes, please keep the following in mind:

- Preserve the authorized-use scope.
- Avoid introducing destructive or intrusive checks.
- Keep findings evidence-based.
- Update documentation when behavior changes.
- Add or update tests when appropriate.

---

## Roadmap

The following items represent possible future development directions. They are not claims about features already available.

- [ ] More detailed assessment reports.
- [ ] Improved dashboard visualization.
- [ ] Additional defensive configuration checks.
- [ ] Expanded automated test coverage.
- [ ] Improved documentation and usage examples.
- [ ] Additional interface refinements.

---

## Disclaimer

NIGHTHAWK X is provided for educational, defensive, and authorized security assessment purposes.

The author is not responsible for misuse, unauthorized scanning, service disruption, or damage resulting from improper use of this software.

Users are responsible for obtaining permission and complying with applicable laws, policies, and service agreements before assessing any target.

---

## License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

<div align="center">

### NIGHTHAWK X

**Built for visibility. Designed for responsible assessment.**

If you find this project useful, consider giving it a ⭐ on GitHub.

[View Repository](https://github.com/DENJI-MAX/NIGHTHAWK-X)

</div>
 
