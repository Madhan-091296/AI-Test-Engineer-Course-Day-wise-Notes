# Day 25: Hybrid Framework with AI Help

AI Test Engineer Course · Phase 4: AI-Assisted Automation

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Today you bring everything together into **Framework v1**: a hybrid framework (Page Object Model + Pytest + data-driven tests + keyword-style reusable actions) with reporting, logging and an AI code review step. This is the Phase 4 mini project, and it is the base of your capstone.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 30 min | What "hybrid" means, framework checklist, Allure reporting, AI code review for naming, duplication and security |
| Mini project | 105 min | Build Framework v1 for Sauce Demo |
| Assessment | 15 min | Present your framework (in the next session if needed) |

**Learning objectives.** After today you can:

1. Explain the types of frameworks and what makes one hybrid.
2. Build a POM + Pytest framework with data-driven tests, logging and reports.
3. Generate Allure or HTML reports with failure evidence.
4. Use AI to review framework code for naming, duplication and security.
5. Present and defend your framework design.

**Before you start.** Days 19, 20, 23 and 24 done. Choose Selenium (Day 20 skeleton) or Playwright (Days 23 and 24) as your engine; the structure is the same.

## At work: where today's skill is used

> 🏢 **At work.** Your manager asks you to present the automation framework to a new team that will start using it next month. They will ask: how is it organised, how do I add a test, where are the reports, how does it run in CI? A good framework answers these questions on its own, and that is what you finish today.

## 1. Framework types

![Hybrid framework](../images/d27-hybrid.svg)

> 💡 **In plain words:** framework types are like ways to organise a library: by step-by-step instructions (scripts), by data tables (data-driven), by keywords anyone can read (keyword-driven), or a sensible mix (hybrid).

| Type | Idea | Example |
| --- | --- | --- |
| Linear (record and playback) | Scripts in a straight line | Codegen output, Day 17 scripts |
| Modular | Reusable functions per module | `login()` helper |
| Data-driven | Same test, many data rows from files | Parametrised tests from CSV |
| Keyword-driven | Steps written as keywords (`Login`, `AddToCart`) in tables | Robot Framework |
| BDD | Tests in Gherkin (Given-When-Then) | pytest-bdd, Behave |
| **Hybrid** | A mix: POM + data-driven + reusable actions (+ optional BDD) | Today's framework |

Most real company frameworks are hybrid.

## 2. Framework v1 checklist

| Area | Must have |
| --- | --- |
| Structure | `pages/`, `tests/`, `data/`, `config/`, `utils/`, `reports/` |
| Pages | BasePage with common actions; one class per page; no assertions in pages |
| Tests | Readable names; independent; smoke and regression markers |
| Data | External CSV/JSON/Excel; parametrised tests |
| Config | Base URL, browser, timeouts in config; environment variable overrides; no secrets in code |
| Waits | Explicit (Selenium) or auto-wait and `expect` (Playwright); no `sleep` |
| Logging | Log file per run |
| Reporting | HTML or Allure report with screenshots on failure |
| Run options | Headless mode; parallel run; browser choice |
| Docs | `README.md`: how to install, run and add a test |
| Quality | AI code review done; findings fixed or explained |

## 3. Playwright page objects (if you chose Playwright)

```python
# pages/login_page.py
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error = page.get_by_test_id("error")

    def open(self, base_url: str) -> "LoginPage":
        self.page.goto(base_url)
        return self

    def login(self, username: str, password: str) -> InventoryPage:
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        return InventoryPage(self.page)
```

```python
# pages/inventory_page.py
from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.sort = page.locator(".product_sort_container")
        self.prices = page.locator(".inventory_item_price")

    def add_to_cart(self, product: str) -> "InventoryPage":
        card = self.page.locator(".inventory_item").filter(has_text=product)
        card.get_by_role("button", name="Add to cart").click()
        return self

    def sort_by(self, value: str) -> "InventoryPage":
        self.sort.select_option(value)          # "az", "za", "lohi", "hilo"
        return self

    def price_values(self) -> list[float]:
        return [float(t.replace("$", "")) for t in self.prices.all_inner_texts()]
```

Tests then assert with `expect(inventory.title).to_have_text("Products")`. Because Playwright locators are lazy, they can be created in `__init__` safely.

## 4. Allure reporting

> 💡 **In plain words:** an Allure report is the dashboard of a car: at a glance you see what passed, what failed, how long it took, with screenshots and steps, instead of reading raw logs.

Allure produces a rich, interactive report: steps, attachments, history, categories.

```bash
pip install allure-pytest
pytest --alluredir=reports/allure-results
allure serve reports/allure-results     # needs the Allure command-line tool (Java required)
```

Install the Allure command line from https://allurereport.org/docs/install/ (for example with Scoop on Windows or Homebrew on macOS). If installing it is a problem, use pytest-html (Day 19) instead.

Steps and attachments:

```python
import allure


@allure.feature("Checkout")
@allure.story("Complete purchase")
def test_complete_checkout(logged_in):
    with allure.step("Add the backpack to the cart"):
        ...
    with allure.step("Fill checkout details"):
        ...
```

Attach a screenshot on failure in `conftest.py` (Playwright example):

```python
import allure
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(page.screenshot(full_page=True), name="failure",
                          attachment_type=allure.attachment_type.PNG)
```

## 5. AI code review

Before you present, ask AI to review the framework. Review one area at a time and ask for findings, not rewrites:

```
You are a senior SDET doing a code review of a Pytest + Playwright framework.
Review the files below for:
1. Naming: unclear names for tests, methods, variables.
2. Duplication: repeated code that should be a fixture, page method or helper.
3. Reliability: sleeps, weak assertions, tests that depend on each other, brittle locators.
4. Security: credentials or tokens in code, secrets in logs, auth files committed to Git.
5. Structure: assertions inside page objects, locators inside tests.
List findings as: file, line or function, issue, why it matters, suggested fix.
Do not rewrite whole files.
<files> ... </files>
```

Then for each finding decide: fix, or explain why not. Record this in a table; it is part of your assessment.

Security points AI should catch, and you must fix:

- Passwords in code: move to environment variables or a `.env` file excluded from Git (use `python-dotenv`).
- `auth/*.json` storage state files and `.env` files: add to `.gitignore`.
- Logging that prints passwords or tokens.

## 6. Mini project: Framework v1 (105 min)

Build Framework v1 for Sauce Demo with at least:

- 4 page objects (login, inventory, cart, checkout).
- 15 tests: login (data-driven from CSV), sorting (4 orders), cart, checkout (positive and the 3 required-field errors), logout.
- Smoke and regression markers; headless option; parallel run.
- HTML or Allure report with failure screenshots.
- Log file.
- `README.md`.
- AI review table (at least 8 findings with your decision).

Suggested order: structure and config (15 min), pages (30 min), tests (35 min), reporting and logging (15 min), AI review and fixes (10 min).

### Phase 4 assessment: present your framework (5 minutes each)

1. Folder structure and design choices (1 min).
2. Run the smoke suite live (1 min).
3. Show the report with one failure and its screenshot (1 min).
4. Show 2 AI review findings you fixed and 1 you rejected, with reasons (1 min).
5. Questions (1 min).

| Area | Points (of 10, counted in the 20% mini project weight) |
| --- | --- |
| Structure and POM quality | 3 |
| Test coverage and data-driven tests | 2 |
| Reliability (no sleeps, independent tests, passes 5 runs in a row) | 2 |
| Reporting and logging | 1 |
| AI review and security | 1 |
| Presentation | 1 |

## 7. Quiz

<details><summary>1. What makes a framework "hybrid"?</summary>

It combines several approaches, typically POM, data-driven tests and reusable keyword-style actions, sometimes with BDD.

</details>

<details><summary>2. Where should credentials live?</summary>

In environment variables or a secrets store (or a `.env` file excluded from Git), never in code or config committed to the repository.

</details>

<details><summary>3. Why ask AI for findings instead of a rewrite?</summary>

Findings are easy to review and decide on one by one; a full rewrite hides changes and can introduce new bugs.

</details>

<details><summary>4. What does Allure add over a basic HTML report?</summary>

Steps, attachments, features and stories, history and trends between runs, and failure categories.

</details>

## 8. Interview questions with model answers

<details><summary>1. Walk me through the framework you built.</summary>

"It is a hybrid Pytest framework using Playwright and the Page Object Model. Pages hold locators and actions; tests read like test cases and use fixtures from conftest. Test data is in CSV and parametrised; config comes from JSON with environment overrides; secrets come from environment variables. It has smoke and regression markers, runs headless and in parallel, logs each run and produces Allure reports with screenshots and traces on failure. It runs in GitHub Actions on every push." Keep it to about one minute, then offer details.

</details>

<details><summary>2. How did you use AI while building it?</summary>

To generate page objects and tests from my manual cases with my framework as context, to debug failures, and to review code for naming, duplication, reliability and security. Every suggestion was reviewed; I fixed the valid findings and rejected others with reasons.

</details>

<details><summary>3. How do you keep secrets out of a test framework?</summary>

Environment variables or CI secrets, `.env` files in `.gitignore`, no secrets in logs or reports, and secret scanning in the repository.

</details>

## 9. Phase 4 recap

1. AI generates, debugs and reviews test code; you run, read and own it.
2. Flaky tests are fixed at the root, not re-run.
3. Playwright auto-waits, mocks networks and records traces.
4. A hybrid framework combines POM, data-driven tests, config, logging and reports.
5. Present your framework clearly: it is your strongest interview story.
