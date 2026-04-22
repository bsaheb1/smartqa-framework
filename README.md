# SmartQA — AI-Augmented Test Automation Framework
### Python | Playwright | GitHub Actions CI/CD | Claude AI

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Playwright](https://img.shields.io/badge/Playwright-1.50-green)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-orange)
![AI](https://img.shields.io/badge/AI-Claude%20Sonnet-purple)

---

## 🎯 Overview

A production-grade test automation framework demonstrating modern QA engineering practices:
**Playwright Python** for E2E testing, **Page Object Model** design pattern, **GitHub Actions** CI/CD pipeline, and an **AI-powered test case generator** using the Claude API.

Built as a portfolio project to showcase skills relevant to Senior QA / SDET / Quality Engineering Manager roles in 2026.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| E2E Testing | Playwright (Python) |
| API Testing | Requests + Pytest |
| Design Pattern | Page Object Model (POM) |
| CI/CD | GitHub Actions |
| AI Test Generation | Anthropic Claude API |
| Reporting | pytest-html |
| Target App | SauceDemo (saucedemo.com) |

---

## 📁 Project Structure

```
smartqa-python/
│
├── tests/
│   ├── e2e/
│   │   ├── test_login.py        # 6 login test cases
│   │   └── test_checkout.py     # 6 checkout/cart test cases
│   └── api/
│       └── test_products_api.py # 8 REST API test cases
│
├── pages/                       # Page Object Model classes
│   ├── login_page.py
│   └── inventory_page.py        # InventoryPage, CartPage, CheckoutPage
│
├── ai_testgen/
│   └── generate_tests.py        # AI test case generator (Claude API)
│
├── .github/
│   └── workflows/
│       └── test-pipeline.yml    # CI/CD: API tests → E2E tests
│
├── conftest.py                  # Shared fixtures (page, logged_in_page)
├── pytest.ini                   # Pytest configuration
├── requirements.txt
└── README.md
```

---

## 🚀 Setup & Run

### Prerequisites
- Python 3.12+
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/smartqa-python.git
cd smartqa-python

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install Playwright browsers
playwright install chromium
```

### Running Tests

```bash
# Run all tests
pytest

# Run only E2E tests
pytest tests/e2e/ -v

# Run only API tests
pytest tests/api/ -v

# Run smoke tests
pytest -m smoke -v

# Run with HTML report
pytest --html=reports/report.html
```

---

## 🤖 AI Test Case Generator

Generate BDD or Pytest test cases from plain English using Claude AI.

```bash
# Set your API key (free at console.anthropic.com)
export ANTHROPIC_API_KEY=your_key_here

# Run the generator
python ai_testgen/generate_tests.py
```

**Example Input:**
```
Feature: User registration with email and password validation
```

**Example Output (Gherkin):**
```gherkin
Scenario: Successful registration with valid details
  Given a new user is on the registration page
  When they enter valid email "user@example.com" and password "SecurePass123!"
  Then they should be redirected to the welcome page
  And a confirmation email should be sent
```

---

## ✅ Test Coverage

| Suite | Tests | Coverage |
|---|---|---|
| Login (E2E) | 6 | Happy path, invalid creds, empty fields, locked user |
| Checkout (E2E) | 6 | Add/remove items, full purchase flow, form validation |
| API | 8 | GET/POST/PUT/DELETE, status codes, response time, content-type |
| **Total** | **20** | **Full functional coverage of core user journeys** |

---

## 🔄 CI/CD Pipeline

GitHub Actions runs automatically on every push and PR:

1. **API Tests** run first (fast feedback, ~30 seconds)
2. **E2E Tests** run after API tests pass (~2 minutes)
3. **HTML reports** saved as downloadable artifacts
4. **Playwright traces** captured on test failure for debugging
5. **Scheduled daily run** at 6 AM IST for regression monitoring

---

## 📐 Design Decisions

**Why Page Object Model?**
Separates test logic from UI interactions — when a locator changes, you update one place, not every test.

**Why Playwright over Selenium?**
Auto-waits, faster execution, built-in tracing, and modern browser support. Industry is moving away from Selenium.

**Why AI test generation?**
Accelerates test planning by 60–70%. The AI generates initial scenarios; the engineer reviews, refines, and automates them. It's augmentation, not replacement.

---

## 👤 Author

**[Your Name]** | Senior QA Engineer / Engineering Manager | 12+ Years Experience
- LinkedIn: linkedin.com/in/yourprofile
- GitHub: github.com/yourusername
