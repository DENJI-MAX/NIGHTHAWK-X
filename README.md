<div align="center">
  <img src="docs/banner.png" width="100%" alt="NIGHTHAWK X Banner">
</div>

<br>

<div align="center">

# NIGHTHAWK X

### Cross-Platform Web Security Assessment Toolkit

**A modern Python-powered security assessment tool with a clean web dashboard and powerful CLI.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/DENJI-MAX/NIGHTHAWK-X)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.0.0-orange?style=for-the-badge)](https://github.com/DENJI-MAX/NIGHTHAWK-X)
[![Stars](https://img.shields.io/github/stars/DENJI-MAX/NIGHTHAWK-X?style=for-the-badge)](https://github.com/DENJI-MAX/NIGHTHAWK-X/stargazers)

**Inspect. Understand. Improve.**

</div>

---

## Overview

**NIGHTHAWK X** is a cross-platform web security assessment toolkit written in pure Python.  
It helps developers, system administrators, and authorized security testers review common website security configurations and identify potentially risky exposures — quickly and safely.

The project offers two clean ways to work:

- **Web Dashboard** — A modern browser-based interface for launching assessments and reviewing findings
- **Command-Line Interface (CLI)** — A terminal-based workflow for automation and JSON report export

NIGHTHAWK X focuses on **low-impact checks**, readable evidence, and practical remediation guidance.  
It is designed to make basic web security reviews easier to understand and repeat.

> **Project Scope**  
> NIGHTHAWK X is a configuration and exposure review tool.  
> It is **not** a full penetration-testing framework and does **not** prove that a target is exploitable.

---

## Key Features

### Web Security Assessment

- TLS certificate validation
- TLS protocol & cipher suite reporting
- HTTP / HTTPS behavior analysis
- HTTP security headers inspection
- Cookie security attributes review
- HTML form inventory
- Same-host link discovery from landing page
- Mixed-content detection
- HTTP form-action detection
- Server & technology banner observation
- `robots.txt` and `security.txt` availability checks

### Security Findings

Every finding includes:

| Field              | Description                          |
|--------------------|--------------------------------------|
| Severity           | Critical / High / Medium / Low / Info |
| Confidence         | How reliable the observation is      |
| Potential Impact   | What could go wrong                  |
| Evidence           | Raw supporting data                  |
| Remediation        | Clear, actionable recommendations    |

The goal is not just to show warnings — but to help you understand **what was observed** and **what you can do about it**.

### Dashboard & Reporting

- Beautiful Flask-based web dashboard
- Multi-language support (English, Persian, Russian)
- Full RTL support for Persian
- Local SQLite scan history
- JSON report export
- Browser print-to-PDF workflow

### Command-Line Interface

- Run assessments directly from terminal
- Multiple assessment profiles
- Clean JSON output
- Fully cross-platform (Windows + Linux)

---

## Interface Preview

<div align="center">
  <img src="docs/scan-results.png" width="100%" alt="NIGHTHAWK X Dashboard">
  <br>
  <em>Clean and modern dashboard interface</em>
</div>

---

## Assessment Profiles

| Profile       | Description                                              |
|---------------|----------------------------------------------------------|
| `passive`     | Standard low-impact review checks                        |
| `safe-active` | Standard checks + a harmless HTTP OPTIONS request        |

> The `safe-active` profile **never** performs exploitation or submits application forms.

---

## Installation

### Requirements

- Python **3.10** or newer
- Windows 10/11 or modern Linux
- Internet connection (for installing dependencies)
- Explicit permission to assess the target

### 1. Clone the Repository

```bash
git clone https://github.com/DENJI-MAX/NIGHTHAWK-X.git
cd NIGHTHAWK-X2. Create Virtual EnvironmentWindowsPowerShellpy -m venv .venv
.venv\Scripts\activateLinux / macOSBashpython3 -m venv .venv
source .venv/bin/activate3. Install DependenciesBashpython -m pip install -r requirements.txtLaunch the Web DashboardBashpython app.pyThen open in your browser:Texthttp://127.0.0.1:5000The dashboard runs locally on your machine.Command-Line UsagePassive AssessmentBashpython cli.py https://example.com --profile passive --confirm-authorized --json report.jsonSafe-Active AssessmentBashpython cli.py https://example.com --profile safe-active --confirm-authorized --json report.jsonReplace example.com with a target you own or have explicit permission to assess.Project ArchitectureTextNIGHTHAWK-X/
│
├── app.py                  # Flask web dashboard
├── cli.py                  # Command-line interface
│
├── scanner/
│   ├── engine.py           # Assessment execution engine
│   ├── checks.py           # Security configuration checks
│   ├── scope.py            # Target scope & validation
│   └── storage.py          # Local SQLite storage
│
├── templates/
│   └── index.html          # Dashboard interface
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
└── README.mdSafety, Scope & Responsible UseNIGHTHAWK X is intended only for authorized security assessment and defensive review.Only use this tool on websites and systems you own or are explicitly authorized to assess.What it does NOT do:
SQL Injection exploitation
XSS payload testing
Brute-force / credential attacks
Authentication bypass attempts
Fuzzing or destructive testing
Form submissions
State-changing requests
Automated exploitation
The scanner also:
Blocks non-public IP destinations
Does not follow redirects
A reported finding is an observation that may need manual validation.

It should not automatically be treated as proof of a vulnerability.Technology Stack
































TechnologyPurposePythonCore languageFlaskWeb dashboardSQLiteLocal scan historyHTML / CSS / JSDashboard UIRequestsHTTP communicationGitHub ActionsCI checksDevelopment & ContributingContributions are welcome!Before submitting changes, please:
Preserve the authorized-use scope
Avoid introducing destructive or intrusive checks
Keep findings evidence-based
Update documentation when behavior changes
Add or update tests when appropriate
The repository includes a GitHub Actions workflow that runs Python syntax checks on both Ubuntu and Windows.Roadmap
 More detailed assessment reports
 Improved dashboard visualization
 Additional defensive configuration checks
 Expanded automated test coverage
 Better documentation & usage examples
 Further UI/UX refinements
DisclaimerNIGHTHAWK X is provided for educational, defensive, and authorized security assessment purposes only.The author is not responsible for any misuse, unauthorized scanning, service disruption, or damage resulting from improper use of this software.Users are solely responsible for obtaining proper permission and complying with all applicable laws, policies, and service agreements.LicenseThis project is licensed under the MIT License.

See the LICENSE [blocked] file for full details.
NIGHTHAWK X
Built for visibility. Designed for responsible assessment.
If you find this project useful, please consider giving it a ⭐




```
