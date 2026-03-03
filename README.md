# Python Automation Framework

Production-style UI & API automation framework built using Python, Selenium, pytest, and requests.

This project demonstrates scalable test automation architecture suitable for real-world enterprise environments and automation roles.

---

## Features Implemented

### Configuration

* Multi-environment support (dev / qa / prod) using YAML
* Centralized Config loader
* Environment selection via pytest CLI (`--env`)

---

### UI Automation

* Selenium 4 with Selenium Manager (no driver download required)
* Multi-browser support (Chrome, Firefox, Edge)
* DriverFactory for centralized browser management
* Headless execution support (configurable)
* Pytest fixtures for driver lifecycle (setup/teardown)

---

### Page Object Model (OrangeHRM)

* Login Page Object
* Business action method: `login(username, password)`
* Dashboard verification after login
* BasePage with reusable actions:

  * click
  * type
  * find
  * visibility checks
  * screenshot support
* Explicit wait utilities using WebDriverWait
* No implicit waits (industry best practice)

---

### API Automation (Restful Booker)

* BaseAPIClient built using `requests.Session`
* Environment-based API execution
* Service-level client (`RestfulBookerClient`)
* GET `/booking` validation
* POST `/booking` creation validation
* End-to-end API workflow testing

---
### Framework Stability

* Session-level logging configured in conftest.py
* Centralized log file generation (logs/test.log)
* Module-level logging using logging.getLogger(__name__)
* Automatic screenshot capture on UI test failure
* Pytest hook (pytest_runtest_makereport) to detect failures
* Screenshot saved with test name and timestamp
* UI and API tests handled separately (screenshots only for UI)
* Retry mechanism using pytest-rerunfailures (1 retry configured in pytest.ini)

---
### Project Architecture

Clean separation of layers:

* `tests/ui` – UI tests
* `tests/api` – API tests
* `core` – Driver and base framework logic
* `pages` – Page Object Models
* `api` – Service-level API clients
* `utils` – Helpers (waits, config)
* `config` – Environment settings

---

## Tech Stack

* Python 3.11+
* Selenium 4
* pytest
* requests
* PyYAML
* pytest-rerunfailures

---

## How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run all tests (default: dev environment)

```
pytest
```

### 3. Run tests for specific environment

```
pytest --env=qa
```

### 4. Run UI tests only

```
pytest -m ui
```

### 5. Run API tests only

```
pytest -m api
```

---

## Upcoming Features

* HTML / Allure reporting
* Parallel execution (pytest-xdist)
* GitHub Actions CI

---

## Purpose

This framework is built as an automation portfolio project to demonstrate:

* Clean architecture
* Scalable design
* Real-world automation practices
