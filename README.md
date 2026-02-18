# Python Automation Framework

Production-style UI & API automation framework built using Python, Selenium, and pytest.

This project demonstrates scalable test automation architecture suitable for real-world enterprise environments.

---

## Features Implemented

### Configuration
- Multi-environment support (dev / qa / prod) using YAML
- Centralized Config loader
- Environment selection via pytest CLI (`--env`)

### UI Automation
- Selenium 4 with Selenium Manager (no driver download required)
- Multi-browser support (Chrome, Firefox, Edge)
- Headless execution support
- DriverFactory for centralized driver management
- Pytest fixtures for driver lifecycle

### Framework Architecture
- Page Object Model base structure
- BasePage class with reusable actions
- Explicit wait utilities (WebDriverWait based)
- No implicit waits (best practice)

### Project Structure
- Clean separation of:
  - UI tests
  - API tests
  - Core framework logic
  - Utilities
  - Configuration

---

## Tech Stack

- Python 3.11+
- Selenium 4
- pytest
- PyYAML

---

## Upcoming Features

- OrangeHRM Page Objects (Login, Dashboard)
- API Automation (Restful Booker)
- Logging
- Screenshot on failure
- HTML/Allure Reporting
- Parallel execution (pytest-xdist)
- GitHub Actions CI

---

## How to Run

Install dependencies:

