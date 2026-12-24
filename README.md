# NIGHTHAWK X v2.0
Cross-platform authorized Web Application Security Assessment platform with a Flask dashboard and CLI.

## Included capabilities
- TLS certificate validation and negotiated protocol/cipher reporting.
- DNS resolution with blocking of private, loopback, link-local and reserved IP destinations.
- HTTP response and redirect observation (redirects are not followed).
- Defensive header checks: CSP, HSTS, X-Content-Type-Options, Referrer-Policy, Permissions-Policy and COOP.
- Cookie attribute review (based on visible Set-Cookie response).
- HTML form inventory (forms are never submitted).
- Same-host link inventory from the landing page.
- Mixed-content resource and HTTP form-action detection.
- Server/X-Powered-By banner observation.
- robots.txt and security.txt status checks (contents are not harvested).
- Optional safe-active profile performs a harmless HTTP OPTIONS request only.
- Severity, confidence, impact, evidence and remediation for each finding.
- SQLite scan history, JSON reports and browser print-to-PDF.
- English, Persian RTL and Russian dashboard.
- CLI interface for Windows and Linux.
- GitHub Actions syntax checks on Ubuntu and Windows.

## Safety and scope
Use only on systems you own or have explicit written permission to assess. This is a low-impact configuration and exposure review, not a full penetration-testing suite. It does not execute exploit payloads, SQLi/XSS probes, brute force, fuzzing, authentication bypass, credential attacks, destructive checks, form submissions, or state-changing requests. No finding should be interpreted as proof of successful compromise. Some vulnerabilities require manual validation in a controlled authorized environment.

The scanner blocks non-public IP destinations and does not follow redirects. DNS rebinding and complex proxy/network topologies are outside the guarantees of this starter release; run it locally and only against explicitly authorized targets.

## Requirements
Python 3.10+; Windows 10/11 or modern Linux.

## Windows dashboard
```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Linux dashboard
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## CLI
Windows:
```powershell
python cli.py https://example.com --profile passive --confirm-authorized --json report.json
```
Linux:
```bash
python3 cli.py https://example.com --profile safe-active --confirm-authorized --json report.json
```
The safe-active profile adds only an HTTP OPTIONS request. Use `--confirm-authorized` only when you own the target or have written permission.

## Layout
```text
NIGHTHAWK_X_v2/
├── app.py
├── cli.py
├── scanner/
│   ├── engine.py
│   ├── checks.py
│   ├── scope.py
│   └── storage.py
├── templates/index.html
├── tests/
├── requirements.txt
└── .github/workflows/python.yml
```
License: MIT.
