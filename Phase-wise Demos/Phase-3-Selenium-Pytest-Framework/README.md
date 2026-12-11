# Phase 3 Demo: Python, Selenium and Pytest Framework (Days 15-20)

A complete, runnable Selenium + Pytest framework for Sauce Demo, built with the Page Object Model, plus practice tests for waits, frames, alerts and windows. Run it live, break it live, and let students copy it as the base of their own framework.

## Concept → code map

| Day | Concept | Where to show it |
| --- | --- | --- |
| 15 | Variables, strings, lists, dicts, conditions, loops | [python_basics/day15_basics.py](python_basics/day15_basics.py); list sorting check in [tests/test_inventory.py](tests/test_inventory.py) |
| 16 | Functions, classes, inheritance, exceptions, CSV/JSON/Excel | [python_basics/day16_oop_and_files.py](python_basics/day16_oop_and_files.py), [utils/data_reader.py](utils/data_reader.py) |
| 17 | Locators: id, class, CSS, data-test, XPath | locator tuples at the top of each class in [pages/](pages/) |
| 17 | WebDriver setup, actions, reading text, assertions | [conftest.py](conftest.py) `driver` fixture, [pages/base_page.py](pages/base_page.py) |
| 18 | Explicit waits, dropdowns, alerts, frames, windows, hover | [pages/base_page.py](pages/base_page.py), [tests/test_playground.py](tests/test_playground.py) |
| 19 | Fixtures, conftest, parametrize, markers, reports, screenshots | [conftest.py](conftest.py), [pytest.ini](pytest.ini), all tests |
| 20 | POM, BasePage, config, logging, data-driven tests | [pages/](pages/), [utils/](utils/), [config/config.json](config/config.json), [data/](data/) |

## Project layout

```
Phase-3-Selenium-Pytest-Framework/
├── config/config.json          base URL, browser, timeout (env vars override)
├── data/                       login_errors.csv, checkout_errors.json
├── pages/                      BasePage + Login, Inventory, Cart, Checkout pages
├── utils/                      config reader, data reader, logger
├── tests/                      login, inventory, cart, checkout, playground (Day 18)
├── python_basics/              Day 15 and 16 scripts
├── conftest.py                 driver fixture, logged-in fixtures, screenshot on failure
├── pytest.ini                  markers: smoke, regression, playground
└── requirements.txt
```

## Setup

```bash
cd "Phase-3-Selenium-Pytest-Framework"
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Chrome must be installed; Selenium Manager downloads the matching driver automatically.

## Live demo steps

### 1. Python basics (Days 15-16, 14 min)

```bash
python python_basics/day15_basics.py
python python_basics/day16_oop_and_files.py
```

Walk through the output: page text to number, sorted-list check, boundary loop, mobile validation, classes with inheritance, exception handling, and the same `read_data` used by the framework.

### 2. Locators (Day 17, 10 min)

Open https://www.saucedemo.com, press F12, Ctrl+F in the Elements tab, and paste locators from `pages/inventory_page.py` (`#add-to-cart-sauce-labs-backpack`, `.shopping_cart_badge`). Show "1 of 1". Then show why `/html/body/div/...` is fragile.

### 3. First run: smoke tests with the browser visible (Days 17, 19, 10 min)

```bash
pytest -m smoke
```

Students watch Chrome open, log in, add to cart and check out. Point at the fixture: one fresh browser per test, closed even when a test fails.

### 4. The full suite with a report (Day 19, 10 min)

```bash
pytest -m "smoke or regression" --html=reports/report.html --self-contained-html
```

Open `reports/report.html`. Show the parametrised tests: `test_login_errors[locked_user]`, `[wrong_password]`... each row of `data/login_errors.csv` is a separate test. Open `reports/test_run.log` to show the logger.

### 5. Waits, alerts, frames, windows (Day 18, 14 min)

```bash
pytest -m playground
```

Walk through `tests/test_playground.py`. Then delete the `WebDriverWait` line in `test_explicit_wait_for_dynamic_content`, replace it with `driver.find_element(By.ID, "finish").text`, run it, and watch it fail: the reason we always wait for a condition.

### 6. The Page Object Model (Day 20, 14 min)

Open `tests/test_checkout.py` next to `pages/checkout_page.py`. Tests read like test cases; locators live only in pages. Change one locator in `checkout_page.py` and show that one fix repairs every checkout test.

### 7. Speed and configuration (Day 20, 5 min)

```bash
# headless and parallel (4 browsers at once)
HEADLESS=1 pytest -n 4                     # PowerShell: $env:HEADLESS="1"; pytest -n 4
BROWSER=firefox pytest -m smoke            # PowerShell: $env:BROWSER="firefox"; pytest -m smoke
```

## Break it on purpose

| Break | Command / change | What students see |
| --- | --- | --- |
| Wrong expected text | In `test_login_errors`, add an `x` to one expected message in the CSV | Failure with a clear diff + screenshot in the report |
| Wrong locator | Change `_CART_BADGE` to `shopping_cart_badges` | `test_add_one_item_updates_badge` fails: badge count 0 |
| Missing wait | Step 5 above | `NoSuchElementException` |
| Wrong sort expectation | Change `reverse=True` to `False` for "Name (Z to A)" | Assertion shows the actual list |

After each break, open the HTML report and the screenshot: that is how you investigate in real life.

## Student exercises (make it your own)

1. Add `ProductPage` (product detail) and test that its price matches the inventory price.
2. Add a test for "Reset App State" in the menu.
3. Read the checkout data from an Excel file (`read_data("checkout.xlsx", sheet="Errors")`).
4. Point the framework at another site (https://automationexercise.com): new pages, same structure.
