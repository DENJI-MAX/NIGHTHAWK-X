<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=270&color=0%3A070B14%2C50%3A14283D%2C100%3A00B7A8&text=NIGHTHAWK%20X&fontColor=ffffff&fontSize=68&fontAlignY=42&desc=CROSS-PLATFORM%20WEB%20SECURITY%20ASSESSMENT%20TOOLKIT&descAlignY=66&descSize=17&animation=fadeIn&font=Orbitron" width="100%" alt="NIGHTHAWK X project title banner" />

<h1 align="center"><strong>🦅 NIGHTHAWK X</strong></h1>

<p align="center"><strong>CROSS-PLATFORM WEB SECURITY ASSESSMENT TOOLKIT</strong></p>

![Subsection](https://img.shields.io/badge/◆-CROSS-PLATFORM%20WEB%20SECURITY%20ASSESSMENT%20TOOLKIT-007F79?style=flat-square&labelColor=1B2430)

### Cross-Platform Web Security Assessment Toolkit

**Inspect. Understand. Improve.**

A Python-powered security assessment tool with a modern web dashboard and command-line interface.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge&logo=linux&logoColor=white)](https://github.com/DENJI-MAX/NIGHTHAWK-X)
[![License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.0.0-00a99a?style=for-the-badge)](https://github.com/DENJI-MAX/NIGHTHAWK-X)

</div>

<div align="center">

<img src="docs/banner.png" width="94%" alt="NIGHTHAWK X visual identity banner">

<table>
<tr>
<td align="center"><strong>01 · INSPECT</strong><br><sub>Review observable web security signals</sub></td>
<td align="center"><strong>02 · UNDERSTAND</strong><br><sub>Read evidence and severity context</sub></td>
<td align="center"><strong>03 · IMPROVE</strong><br><sub>Apply practical defensive fixes</sub></td>
</tr>
</table>

<a href="#installation">GET STARTED</a> · <a href="#key-features">EXPLORE FEATURES</a> · <a href="#safety-scope-and-responsible-use">RESPONSIBLE USE</a>

</div>

---

![Section 1](https://img.shields.io/badge/SECTION%2001%20%E2%80%A2%20%E2%9C%A6%20PROJECT%20NAVIGATION-00A99A?style=for-the-badge&labelColor=111827)

## ✦ Project navigation

[Overview](#overview) · [Features](#key-features) · [Interface](#interface) · [Installation](#installation) · [Dashboard](#launch-the-web-dashboard) · [CLI](#command-line-usage) · [Architecture](#project-architecture) · [Safety](#safety-scope-and-responsible-use)

---

![Section 2](https://img.shields.io/badge/SECTION%2002%20%E2%80%A2%20OVERVIEW-00A99A?style=for-the-badge&labelColor=111827)

## Overview

**NIGHTHAWK X** is a cross-platform web security assessment toolkit built with Python. It helps developers, system administrators, and authorized security testers review common website security configurations and identify potentially risky exposures.

The project provides two ways to work:

- **Web Dashboard:** A browser-based interface for launching assessments and reviewing findings.
- **Command-Line Interface (CLI):** A terminal-based workflow for running assessments and exporting JSON reports.

NIGHTHAWK X focuses on low-impact checks, readable evidence, and practical remediation guidance. It is designed to make basic web security reviews easier to understand and repeat.

> **Project scope:** NIGHTHAWK X is a configuration and exposure review tool. It is not a full penetration-testing framework and does not prove that a target is exploitable.

---

![Section 3](https://img.shields.io/badge/SECTION%2003%20%E2%80%A2%20KEY%20FEATURES-00A99A?style=for-the-badge&labelColor=111827)

## Key Features

![Subsection](https://img.shields.io/badge/◆-WEB%20SECURITY%20ASSESSMENT-007F79?style=flat-square&labelColor=1B2430)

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

![Subsection](https://img.shields.io/badge/◆-SECURITY%20FINDINGS-007F79?style=flat-square&labelColor=1B2430)

### Security Findings

Each reported finding can include:

- Severity level.
- Confidence level.
- Potential impact.
- Supporting evidence.
- Recommended remediation.

The goal is not simply to display warnings, but to help users understand what was observed and what they can do about it.

![Subsection](https://img.shields.io/badge/◆-DASHBOARD%20AND%20REPORTING-007F79?style=flat-square&labelColor=1B2430)

### Dashboard and Reporting

- Browser-based Flask dashboard.
- English, Persian, and Russian interface.
- Persian right-to-left layout support.
- Local SQLite scan history.
- JSON report export.
- Browser-based print-to-PDF workflow.

![Subsection](https://img.shields.io/badge/◆-COMMAND-LINE%20INTERFACE-007F79?style=flat-square&labelColor=1B2430)

### Command-Line Interface

- Run assessments from a terminal.
- Choose between available assessment profiles.
- Export results as JSON.
- Use the same project on Windows and Linux.

---

![Section 4](https://img.shields.io/badge/SECTION%2004%20%E2%80%A2%20INTERFACE-00A99A?style=for-the-badge&labelColor=111827)

## Interface

NIGHTHAWK X includes a web dashboard for interacting with the assessment engine and reviewing results.

The dashboard keeps scan information, findings, and supporting evidence organized in one place.

<div align="center">
  <img src="docs/scan-results.png" width="94%" alt="NIGHTHAWK X scan results dashboard">
  <br>
  <sub>ASSESSMENT VIEW · FINDINGS · EVIDENCE</sub>
</div>

---

![Section 5](https://img.shields.io/badge/SECTION%2005%20%E2%80%A2%20ASSESSMENT%20PROFILES-00A99A?style=for-the-badge&labelColor=111827)

## Assessment Profiles

NIGHTHAWK X currently provides two assessment profiles.

| Profile | Description |
|---|---|
| `passive` | Performs the standard low-impact review checks. |
| `safe-active` | Performs the standard checks and adds a harmless HTTP OPTIONS request. |

The `safe-active` profile does not perform exploitation or submit application forms.

---

![Section 6](https://img.shields.io/badge/SECTION%2006%20%E2%80%A2%20INSTALLATION-00A99A?style=for-the-badge&labelColor=111827)

## Installation

![Subsection](https://img.shields.io/badge/◆-REQUIREMENTS-007F79?style=flat-square&labelColor=1B2430)

### Requirements

- Python 3.10 or newer.
- Windows 10/11 or a modern Linux distribution.
- Internet connection for installing Python dependencies.
- Permission to assess the selected target.

![Subsection](https://img.shields.io/badge/◆-1.%20CLONE%20THE%20REPOSITORY-007F79?style=flat-square&labelColor=1B2430)

### 1. Clone the Repository

```bash
git clone https://github.com/DENJI-MAX/NIGHTHAWK-X.git
cd NIGHTHAWK-X
```

![Subsection](https://img.shields.io/badge/◆-2.%20CREATE%20A%20VIRTUAL%20ENVIRONMENT-007F79?style=flat-square&labelColor=1B2430)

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

![Subsection](https://img.shields.io/badge/◆-3.%20INSTALL%20DEPENDENCIES-007F79?style=flat-square&labelColor=1B2430)

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

![Section 7](https://img.shields.io/badge/SECTION%2007%20%E2%80%A2%20LAUNCH%20THE%20WEB%20DASHBOARD-00A99A?style=for-the-badge&labelColor=111827)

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

![Section 8](https://img.shields.io/badge/SECTION%2008%20%E2%80%A2%20COMMAND-LINE%20USAGE-00A99A?style=for-the-badge&labelColor=111827)

## Command-Line Usage

NIGHTHAWK X can also be used without opening the web dashboard.

![Subsection](https://img.shields.io/badge/◆-PASSIVE%20ASSESSMENT-007F79?style=flat-square&labelColor=1B2430)

### Passive Assessment

```bash
python cli.py https://example.com --profile passive --confirm-authorized --json report.json
```

![Subsection](https://img.shields.io/badge/◆-SAFE-ACTIVE%20ASSESSMENT-007F79?style=flat-square&labelColor=1B2430)

### Safe-Active Assessment

```bash
python cli.py https://example.com --profile safe-active --confirm-authorized --json report.json
```

Replace `example.com` with a target you own or have explicit permission to assess.

The `--json` option exports the assessment results to the specified JSON file.

---

![Section 9](https://img.shields.io/badge/SECTION%2009%20%E2%80%A2%20PROJECT%20ARCHITECTURE-00A99A?style=for-the-badge&labelColor=111827)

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

![Section 10](https://img.shields.io/badge/SECTION%2010%20%E2%80%A2%20SAFETY%2C%20SCOPE%20AND%20RESPONSIBLE%20USE-00A99A?style=for-the-badge&labelColor=111827)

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

![Section 11](https://img.shields.io/badge/SECTION%2011%20%E2%80%A2%20TECHNOLOGY%20STACK-00A99A?style=for-the-badge&labelColor=111827)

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

![Section 12](https://img.shields.io/badge/SECTION%2012%20%E2%80%A2%20DEVELOPMENT%20AND%20TESTING-00A99A?style=for-the-badge&labelColor=111827)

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

![Section 13](https://img.shields.io/badge/SECTION%2013%20%E2%80%A2%20ROADMAP-00A99A?style=for-the-badge&labelColor=111827)

## Roadmap

The following items represent possible future development directions. They are not claims about features already available.

- [ ] More detailed assessment reports.
- [ ] Improved dashboard visualization.
- [ ] Additional defensive configuration checks.
- [ ] Expanded automated test coverage.
- [ ] Improved documentation and usage examples.
- [ ] Additional interface refinements.

---

![Section 14](https://img.shields.io/badge/SECTION%2014%20%E2%80%A2%20DISCLAIMER-00A99A?style=for-the-badge&labelColor=111827)

## Disclaimer

NIGHTHAWK X is provided for educational, defensive, and authorized security assessment purposes.

The author is not responsible for misuse, unauthorized scanning, service disruption, or damage resulting from improper use of this software.

Users are responsible for obtaining permission and complying with applicable laws, policies, and service agreements before assessing any target.

---

![Section 15](https://img.shields.io/badge/SECTION%2015%20%E2%80%A2%20LICENSE-00A99A?style=for-the-badge&labelColor=111827)

## License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

<div align="center">

![Subsection](https://img.shields.io/badge/◆-NIGHTHAWK%20X-007F79?style=flat-square&labelColor=1B2430)

### NIGHTHAWK X

**Built for visibility. Designed for responsible assessment.**

If you find this project useful, consider giving it a ⭐ on GitHub.

[View Repository](https://github.com/DENJI-MAX/NIGHTHAWK-X)

</div>

---

![Persian](https://img.shields.io/badge/🇮🇷-نسخه%20فارسی-00A99A?style=for-the-badge&labelColor=111827)

<div dir="rtl" align="right">

## 🇮🇷 راهنمای فارسی NIGHTHAWK X

**ابزار چندسکویی ارزیابی امنیت وب**

NIGHTHAWK X یک ابزار متن‌باز مبتنی بر پایتون برای بررسی تنظیمات امنیتی قابل مشاهده وب‌سایت‌هاست. این پروژه از طریق داشبورد تحت وب و رابط خط فرمان (CLI)، به مدیران وب‌سایت و ارزیابان مجاز کمک می‌کند نشانه‌های پیکربندی ناامن را شناسایی و برای رفع آن‌ها اقدام کنند.

> **محدوده پروژه:** این ابزار برای بررسی تنظیمات و میزان در معرض دید بودن اطلاعات طراحی شده است؛ یک چارچوب کامل تست نفوذ نیست و وجود آسیب‌پذیری قابل بهره‌برداری را اثبات نمی‌کند.

### ✨ قابلیت‌های اصلی

- بررسی اعتبار گواهی TLS، نسخه پروتکل و اطلاعات رمزنگاری.
- بررسی رفتار HTTP و HTTPS و هدرهای امنیتی.
- ارزیابی ویژگی‌های امنیتی کوکی‌ها.
- شناسایی فرم‌های HTML و لینک‌های هم‌میزبان صفحه اصلی.
- تشخیص محتوای ترکیبی (Mixed Content) و فرم‌هایی که به HTTP ارسال می‌شوند.
- مشاهده بنر سرور و نشانه‌های فناوری‌های استفاده‌شده.
- بررسی در دسترس بودن فایل‌های `robots.txt` و `security.txt`.
- نمایش یافته‌ها همراه با شدت، میزان اطمینان، شواهد، اثر احتمالی و راهکار اصلاح.
- داشبورد چندزبانه با پشتیبانی از فارسی و چیدمان راست‌به‌چپ.
- ذخیره تاریخچه محلی با SQLite و خروجی JSON و چاپ گزارش به PDF از مرورگر.

### 🧭 پروفایل‌های ارزیابی

| پروفایل | توضیح |
|---|---|
| `passive` | بررسی‌های استاندارد و کم‌اثر، بدون ارسال درخواست تغییردهنده وضعیت |
| `safe-active` | بررسی‌های استاندارد به‌همراه یک درخواست بی‌خطر HTTP OPTIONS |

پروفایل Safe Active عملیات بهره‌برداری انجام نمی‌دهد و فرم‌های وب‌سایت را ارسال نمی‌کند.

### 🖥️ پیش‌نیازها

- Python نسخه 3.10 یا جدیدتر
- ویندوز 10/11 یا توزیع جدید لینوکس
- اینترنت برای نصب وابستگی‌ها
- اجازه صریح برای ارزیابی هدف انتخاب‌شده

### ⚙️ نصب و راه‌اندازی

ابتدا مخزن را دریافت کنید:

```bash
git clone https://github.com/DENJI-MAX/NIGHTHAWK-X.git
cd NIGHTHAWK-X
```

محیط مجازی بسازید و فعال کنید.

**ویندوز:**

```powershell
py -m venv .venv
.venv\Scripts\activate
```

**لینوکس:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

وابستگی‌ها را نصب کنید:

```bash
python -m pip install -r requirements.txt
```

### 🚀 اجرای داشبورد

```bash
python app.py
```

سپس نشانی زیر را در مرورگر باز کنید:

```text
http://127.0.0.1:5000
```

### ⌨️ استفاده از خط فرمان

نمونه بررسی غیرفعال:

```bash
python cli.py https://example.com --profile passive --confirm-authorized --json report.json
```

نمونه پروفایل Safe Active:

```bash
python cli.py https://example.com --profile safe-active --confirm-authorized --json report.json
```

به‌جای `example.com` فقط دامنه‌ای را قرار دهید که مالک آن هستید یا مجوز روشن و معتبر برای بررسی آن دارید.

### 🧱 ساختار کلی پروژه

| بخش | وظیفه |
|---|---|
| `app.py` | داشبورد تحت وب Flask |
| `cli.py` | رابط خط فرمان |
| `scanner/engine.py` | اجرای ارزیابی‌ها |
| `scanner/checks.py` | بررسی تنظیمات امنیتی |
| `scanner/scope.py` | اعتبارسنجی محدوده و مقصد |
| `scanner/storage.py` | ذخیره‌سازی محلی SQLite |
| `templates/` | قالب داشبورد |
| `tests/` | آزمون‌های پروژه |

### 🛡️ ایمنی و استفاده مسئولانه

این ابزار فقط برای ارزیابی دفاعی و مجاز ساخته شده است. قابلیت‌های آن شامل بهره‌برداری از SQL Injection یا XSS، حملات brute-force، دور زدن احراز هویت، ارسال فرم، fuzzing مخرب یا تغییر داده‌های هدف نیست.

اسکنر مقصدهای IP غیرعمومی را مسدود می‌کند و تغییرمسیرها را دنبال نمی‌کند. با این حال، این محافظت‌ها جایگزین مجوز رسمی و بررسی محدوده مجاز نیستند. نتیجه هر بررسی باید با شواهد و در صورت نیاز به‌صورت دستی اعتبارسنجی شود.

### 🧪 توسعه و مشارکت

برای مشارکت، محدوده استفاده مجاز را حفظ کنید، بررسی‌های مخرب اضافه نکنید، یافته‌ها را بر پایه شواهد نگه دارید و هنگام تغییر رفتار برنامه، مستندات و آزمون‌ها را نیز به‌روزرسانی کنید.

### 🗺️ برنامه توسعه آینده

- گزارش‌های ارزیابی دقیق‌تر
- بهبود نمایش داده‌ها در داشبورد
- بررسی‌های دفاعی بیشتر
- پوشش آزمون گسترده‌تر
- مستندات و نمونه‌های استفاده بهتر

### 📄 مجوز

این پروژه تحت مجوز **MIT** منتشر شده است. برای جزئیات فایل [LICENSE](LICENSE) را ببینید.

</div>

