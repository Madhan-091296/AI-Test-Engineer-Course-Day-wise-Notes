# Day 19: Pytest

AI Test Engineer Course · Phase 3: Python, Selenium and Pytest Essentials

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Your scripts from Days 17 and 18 work, but they repeat setup code, stop at the first failure and give no report. Pytest fixes all three. It is the most popular Python test framework and the base of everything you build from here: UI tests, API tests and AI evals.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Test discovery, assertions, fixtures, conftest.py, parametrisation, markers, reports |
| Hands-on lab | 90 min | Convert your Selenium scripts into a Pytest suite with an HTML report |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Write and run Pytest tests, and understand test discovery.
2. Use fixtures for setup and teardown, shared through `conftest.py`.
3. Run one test with many data sets using `parametrize`.
4. Group and select tests with markers.
5. Produce an HTML report with screenshots of failures.

**Before you start.** Day 18 done. `pip install pytest pytest-html selenium`.

## At work: where today's skill is used

> 🏢 **At work.** You have 300 automated checks in loose scripts. Some need a logged-in user, some need a clean cart, some must run with 20 sets of data. Pytest organises all of it: shared setup in one place, data-driven tests in a single line, smoke tests run in 2 minutes, and a report your manager can open.

## 1. First tests and discovery

Pytest finds tests automatically:

- Files named `test_*.py` or `*_test.py`.
- Functions starting with `test_`.
- Classes starting with `Test` (no `__init__` method), with `test_` methods.

```python
# test_basics.py
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5

def test_price_sorted():
    prices = [7.99, 9.99, 15.99]
    assert prices == sorted(prices)
```

Run:

```bash
pytest                      # all tests
pytest -v                   # verbose: one line per test
pytest test_basics.py       # one file
pytest -k "sorted"          # tests whose name contains "sorted"
pytest -x                   # stop at the first failure
pytest --lf                 # re-run only the last failures
```

Pytest rewrites plain `assert` to show the values on failure:

```
>       assert prices == sorted(prices)
E       assert [15.99, 7.99] == [7.99, 15.99]
```

## 2. Fixtures

![Fixture lifecycle](../images/d21-fixture.svg)

> 💡 **In plain words:** a fixture is the stage crew in a theatre: it sets up the stage before each scene (open the browser, log in) and clears it afterwards, so the actors (tests) only act.

A fixture provides something a test needs (a browser, a logged-in user, test data) and cleans it up afterwards.

```python
import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com")
    yield driver              # the test runs here
    driver.quit()             # teardown, runs even if the test fails

def test_title(driver):       # ask for the fixture by naming it as a parameter
    assert driver.title == "Swag Labs"
```

### Fixture scope

| Scope | Created once per |
| --- | --- |
| `function` (default) | Test |
| `class` | Test class |
| `module` | File |
| `session` | Whole test run |

A new browser per test (function scope) is slower but keeps tests independent. Use wider scopes for expensive things that tests do not change, such as configuration.

### `conftest.py`

Fixtures in a file named `conftest.py` are available to all tests in that folder and below, without importing. This is where the `driver` fixture lives in a framework.

## 3. Parametrisation: data-driven tests

> 💡 **In plain words:** parametrisation is one recipe cooked with different ingredients: the same login test run with 20 username and password pairs, each reported separately.

```python
import pytest

@pytest.mark.parametrize("username, password, expected_error", [
    ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
    ("standard_user", "wrong", "Epic sadface: Username and password do not match any user in this service"),
    ("", "secret_sauce", "Epic sadface: Username is required"),
    ("standard_user", "", "Epic sadface: Password is required"),
])
def test_login_errors(driver, username, password, expected_error):
    ...
```

One function, four test runs, four results in the report. Combine with Day 16's `DataReader` to load the rows from a CSV file.

## 4. Markers

> 💡 **In plain words:** markers are coloured stickers on tests ("smoke", "slow", "payments"), so you can say "run only the red-sticker tests".

```python
@pytest.mark.smoke
def test_valid_login(driver): ...

@pytest.mark.regression
def test_sort_by_price(driver): ...

@pytest.mark.skip(reason="Feature not released yet")
def test_save_for_later(driver): ...

@pytest.mark.xfail(reason="Known bug BUG-112")
def test_problem_user_cart(driver): ...
```

Register custom markers in `pytest.ini` (otherwise Pytest warns):

```ini
[pytest]
markers =
    smoke: quick checks run on every build
    regression: full regression suite
addopts = -v
```

Run a group: `pytest -m smoke`, or `pytest -m "regression and not smoke"`.

## 5. Reports

HTML report with pytest-html:

```bash
pytest --html=reports/report.html --self-contained-html
```

JUnit XML (read by Jenkins and GitHub Actions on Day 42): `pytest --junitxml=reports/junit.xml`.

## 6. Hands-on lab: a Pytest suite (90 min)

Project layout:

```
day21/
├── conftest.py
├── pytest.ini
├── tests/
│   ├── test_login.py
│   └── test_cart.py
└── reports/
```

### Step 1: `conftest.py` with a driver fixture and failure screenshots (25 min)

```python
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://www.saucedemo.com"


@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1366, 900)
    driver.get(BASE_URL)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot when a test fails, and attach it to the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.fixturenames:
        driver = item.funcargs["driver"]
        os.makedirs("reports/screenshots", exist_ok=True)
        driver.save_screenshot(f"reports/screenshots/{item.name}.png")
        pytest_html = item.config.pluginmanager.getplugin("html")
        if pytest_html:  # embed the image inside the HTML report
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.image(driver.get_screenshot_as_base64(), "Screenshot"))
            report.extras = extras
```

### Step 2: `tests/test_login.py` (25 min)

```python
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def login(driver, username, password):
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


@pytest.mark.smoke
def test_valid_login(driver):
    login(driver, "standard_user", "secret_sauce")
    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))
    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"


@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error", [
    ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
    ("standard_user", "wrong", "Epic sadface: Username and password do not match any user in this service"),
    ("", "secret_sauce", "Epic sadface: Username is required"),
    ("standard_user", "", "Epic sadface: Password is required"),
])
def test_login_errors(driver, username, password, expected_error):
    login(driver, username, password)
    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    assert error.text == expected_error
```

### Step 3: `tests/test_cart.py` (20 min)

Write it yourself using Day 17's add-to-cart script: a `logged_in` fixture (in `conftest.py`) that uses `driver` and logs in, then tests for adding one item, adding two items, and removing an item. Assert the badge count each time (when the cart is empty, the badge element disappears: assert `find_elements(...)` returns an empty list).

### Step 4: Run and report (20 min)

```bash
pytest -m smoke
pytest --html=reports/report.html --self-contained-html
```

Break one test on purpose (change an expected text) and check the report shows the failure with a screenshot. Then run headless (no browser window): `HEADLESS=1 pytest` on macOS/Linux, or `$env:HEADLESS="1"; pytest` in Windows PowerShell.

## 7. Assignment (due before Day 20)

1. Add a checkout test file with at least 4 tests, including a parametrised test for the 3 required-field errors on the checkout form.
2. Load the login error data from a CSV file using your Day 16 `DataReader` instead of hard-coding it.
3. Mark tests as smoke or regression and run each group separately.

## 8. Quiz

<details><summary>1. How does Pytest find tests?</summary>

Files named `test_*.py` or `*_test.py`, functions starting with `test_`, and classes starting with `Test`.

</details>

<details><summary>2. What does `yield` do in a fixture?</summary>

Code before `yield` is setup; the yielded value goes to the test; code after `yield` is teardown and runs after the test, even if it failed.

</details>

<details><summary>3. What is `conftest.py` for?</summary>

Sharing fixtures and hooks with all tests in its folder and subfolders, without imports.

</details>

<details><summary>4. How do you run only tests marked smoke?</summary>

`pytest -m smoke`

</details>

<details><summary>5. What is the difference between `skip` and `xfail`?</summary>

`skip` does not run the test. `xfail` runs it and expects it to fail (for a known bug); if it passes, Pytest reports it as XPASS.

</details>

<details><summary>6. What is the default fixture scope?</summary>

`function`: a new instance for every test.

</details>

## 9. Interview questions with model answers

<details><summary>1. Why Pytest over unittest?</summary>

Plain `assert` with detailed failure messages, powerful fixtures with scopes, simple parametrisation, markers, and a large plugin ecosystem (HTML reports, parallel runs with xdist, reruns, Allure). Less boilerplate than unittest's classes.

</details>

<details><summary>2. How do you implement data-driven testing in Pytest?</summary>

With `@pytest.mark.parametrize`, feeding rows from inline lists or external CSV, JSON or Excel files read by a data utility. Each row becomes a separate test in the report.

</details>

<details><summary>3. How do you take a screenshot on failure?</summary>

With a `pytest_runtest_makereport` hook in `conftest.py`: when the call phase fails, get the driver from the test's fixtures, save a screenshot and attach it to the report.

</details>

<details><summary>4. How do you run tests in parallel?</summary>

Install `pytest-xdist` and run `pytest -n 4`. Tests must be independent, each with its own browser and data.

</details>

## 10. Recap

1. Pytest finds `test_` files and functions; plain `assert` gives clear failures.
2. Fixtures handle setup and teardown; share them in `conftest.py`.
3. `parametrize` turns one test into many data-driven tests.
4. Markers group tests into smoke and regression suites.
5. HTML reports with failure screenshots make results easy to share.
