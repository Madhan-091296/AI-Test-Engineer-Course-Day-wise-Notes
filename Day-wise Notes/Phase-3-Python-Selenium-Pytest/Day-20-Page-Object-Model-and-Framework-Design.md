# Day 20: Page Object Model and Framework Design

AI Test Engineer Course · Phase 3: Python, Selenium and Pytest Essentials

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

When the login page changes, you want to fix one file, not fifty tests. The Page Object Model (POM) makes that possible. Today you restructure your Day 17 to 19 work into a proper framework skeleton with page objects, a base class, configuration, logging and data-driven tests. This skeleton grows into your Day 25 framework and capstone.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | POM, base page, framework layers, config, logging, data-driven tests, design rules |
| Hands-on lab | 90 min | Build the framework skeleton; Phase 3 review |
| Recap | 15 min | Phase 3 recap |

**Learning objectives.** After today you can:

1. Explain the Page Object Model and why it reduces maintenance.
2. Write a BasePage with reusable, waiting actions.
3. Write page classes that expose business actions, not locators.
4. Organise a framework into clear folders with config, utilities and logging.
5. Write clean, data-driven tests on top of page objects.

**Before you start.** Days 16 to 19 done. `pip install selenium pytest pytest-html openpyxl`.

## At work: where today's skill is used

> 🏢 **At work.** The shop's designers rename the login button's id. In a badly organised suite, 80 tests fail and someone spends a day fixing them. In a suite built with the Page Object Model, you change one line in one file. That is the difference between automation that lasts years and automation that gets abandoned.

## 1. The Page Object Model

> 💡 **In plain words:** a page object is a TV remote for one page: the test presses "login(user, password)", and only the remote knows which wires (locators) are inside. If the wiring changes, you fix the remote, not every test.

**Without POM**, every test contains locators:

```python
driver.find_element(By.ID, "user-name").send_keys("standard_user")   # in 40 tests
```

If the id changes, 40 tests break.

**With POM**, each page is a class that owns its locators and offers actions:

```python
LoginPage(driver).login("standard_user", "secret_sauce")
```

If the id changes, you fix one line in `LoginPage`.

Rules for page objects:

1. Locators are private to the page class.
2. Methods describe user actions (`login`, `add_to_cart`, `sort_by`), not clicks.
3. Methods that move to another page return that page's object (fluent navigation).
4. Page objects do **not** contain assertions; tests do. (Pages may expose values for tests to check.)
5. Common waiting and actions live in a `BasePage`.

## 2. Framework layers

![Framework layers](../images/d22-framework-layers.svg)

> 💡 **In plain words:** a framework is a well-organised kitchen: ingredients in one place (test data), tools in another (utilities), recipes (tests) separate from the appliances (page objects). Anyone can find anything.

```
saucedemo-framework/
├── config/
│   └── config.json          # base URL, browser, timeouts
├── data/
│   └── login_errors.csv     # test data
├── pages/                   # page objects
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── utils/
│   ├── config_reader.py
│   ├── data_reader.py       # from Day 16
│   └── logger.py
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── conftest.py              # driver fixture, screenshots (Day 19)
├── pytest.ini
├── requirements.txt
└── reports/
```

| Layer | Responsibility |
| --- | --- |
| Tests | What to check (business scenarios and assertions) |
| Pages | How to interact with each screen |
| Base page | How to wait, click, type, read safely |
| Utilities | Config, data, logging |
| Fixtures | Browser setup and teardown, reporting hooks |

## 3. The code

### `config/config.json`

```json
{
  "base_url": "https://www.saucedemo.com",
  "browser": "chrome",
  "timeout": 10
}
```

### `utils/config_reader.py`

```python
import json
import os
from pathlib import Path

_CONFIG_FILE = Path(__file__).resolve().parent.parent / "config" / "config.json"


def get_config():
    with open(_CONFIG_FILE, encoding="utf-8") as f:
        config = json.load(f)
    # environment variables override the file, e.g. BASE_URL for another environment
    config["base_url"] = os.getenv("BASE_URL", config["base_url"])
    config["browser"] = os.getenv("BROWSER", config["browser"])
    return config
```

### `utils/logger.py`

```python
import logging
import os


def get_logger(name):
    os.makedirs("reports", exist_ok=True)
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = logging.FileHandler("reports/test_run.log", encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
        logger.addHandler(handler)
    return logger
```

### `pages/base_page.py`

```python
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config_reader import get_config
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, get_config()["timeout"])
        self.log = get_logger(self.__class__.__name__)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.log.info("Click %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        self.log.info("Type into %s", locator)
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text

    def is_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0
```

### `pages/login_page.py`

```python
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    _USERNAME = (By.ID, "user-name")
    _PASSWORD = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self, base_url):
        self.driver.get(base_url)
        return self

    def login(self, username, password):
        self.type(self._USERNAME, username)
        self.type(self._PASSWORD, password)
        self.click(self._LOGIN_BUTTON)
        return InventoryPage(self.driver)

    def error_message(self):
        return self.text_of(self._ERROR)
```

### `pages/inventory_page.py`

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    _TITLE = (By.CLASS_NAME, "title")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    _SORT = (By.CLASS_NAME, "product_sort_container")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def title(self):
        return self.text_of(self._TITLE)

    def add_to_cart(self, product_name):
        # Sauce Demo button ids follow the product name, e.g. add-to-cart-sauce-labs-backpack
        button_id = "add-to-cart-" + product_name.lower().replace(" ", "-")
        self.click((By.ID, button_id))
        return self

    def cart_count(self):
        return int(self.text_of(self._CART_BADGE)) if self.is_present(self._CART_BADGE) else 0

    def sort_by(self, visible_text):
        Select(self.find(self._SORT)).select_by_visible_text(visible_text)
        return self

    def product_names(self):
        return [e.text for e in self.find_all(self._ITEM_NAMES)]

    def product_prices(self):
        return [float(e.text.replace("$", "")) for e in self.find_all(self._ITEM_PRICES)]

    def open_cart(self):
        from pages.cart_page import CartPage   # imported here to avoid a circular import
        self.click(self._CART_LINK)
        return CartPage(self.driver)
```

### `pages/cart_page.py` and `pages/checkout_page.py`

```python
# pages/cart_page.py
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _CHECKOUT = (By.ID, "checkout")

    def item_names(self):
        self.find(self._CHECKOUT)   # wait until the cart page has loaded (works for an empty cart too)
        return [e.text for e in self.driver.find_elements(*self._ITEM_NAMES)]

    def checkout(self):
        self.click(self._CHECKOUT)
        return CheckoutPage(self.driver)
```

```python
# pages/checkout_page.py
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE = (By.ID, "continue")
    _ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    _TOTAL = (By.CLASS_NAME, "summary_total_label")
    _FINISH = (By.ID, "finish")
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_details(self, first, last, postal):
        self.type(self._FIRST_NAME, first)
        self.type(self._LAST_NAME, last)
        self.type(self._POSTAL_CODE, postal)
        self.click(self._CONTINUE)
        return self

    def error_message(self):
        return self.text_of(self._ERROR)

    def total(self):
        return self.text_of(self._TOTAL)          # e.g. "Total: $32.39"

    def finish(self):
        self.click(self._FINISH)
        return self

    def confirmation(self):
        return self.text_of(self._COMPLETE_HEADER)
```

### `conftest.py`

```python
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage
from utils.config_reader import get_config


@pytest.fixture
def config():
    return get_config()


@pytest.fixture
def driver(config):
    if config["browser"] == "firefox":
        driver = webdriver.Firefox()
    else:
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
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver, config):
    return LoginPage(driver).open(config["base_url"])


@pytest.fixture
def inventory(login_page):
    return login_page.login("standard_user", "secret_sauce")
```

Add the screenshot hook from Day 19 to this file.

### `tests/test_login.py` (data-driven from CSV)

`data/login_errors.csv`:

```
username,password,expected_error
locked_out_user,secret_sauce,"Epic sadface: Sorry, this user has been locked out."
standard_user,wrong,Epic sadface: Username and password do not match any user in this service
,secret_sauce,Epic sadface: Username is required
```

```python
import pytest

from utils.data_reader import DataReader

LOGIN_ERRORS = DataReader("data").read("login_errors.csv")


@pytest.mark.smoke
def test_valid_login(login_page):
    inventory = login_page.login("standard_user", "secret_sauce")
    assert inventory.title() == "Products"


@pytest.mark.regression
@pytest.mark.parametrize("row", LOGIN_ERRORS, ids=lambda r: r["username"] or "empty-username")
def test_login_errors(login_page, row):
    login_page.login(row["username"], row["password"])
    assert login_page.error_message() == row["expected_error"]
```

### `tests/test_checkout.py`

```python
import pytest


@pytest.mark.smoke
def test_complete_checkout(inventory):
    cart = inventory.add_to_cart("Sauce Labs Backpack").open_cart()
    assert cart.item_names() == ["Sauce Labs Backpack"]
    checkout = cart.checkout().fill_details("Asha", "Rao", "560001")
    assert checkout.total().startswith("Total: $")
    assert checkout.finish().confirmation() == "Thank you for your order!"


@pytest.mark.regression
def test_sort_price_low_to_high(inventory):
    prices = inventory.sort_by("Price (low to high)").product_prices()
    assert prices == sorted(prices)
```

Notice how the tests read like the test cases from Day 10. That is the goal.

## 4. Design rules

- **DRY** (don't repeat yourself): shared code in BasePage, fixtures and utilities.
- **One reason to change** per file: locators change pages; rules change tests.
- **No hard-coded URLs, waits or credentials in tests.** Config and environment variables.
- **Independent tests:** each creates what it needs.
- **Readable names:** `test_checkout_fails_without_postal_code`.

## 5. Hands-on lab: build the skeleton (90 min)

1. Create the folder structure (10 min).
2. Add config, logger and your Day 16 data reader (15 min).
3. Write BasePage and the four page classes (30 min).
4. Move your Day 19 tests onto the page objects (25 min).
5. Run `pytest --html=reports/report.html --self-contained-html` and check `reports/test_run.log` (10 min).

Run from the project root so the imports work (`pytest` adds the root to the path when `conftest.py` sits there; add an empty `__init__.py` in `pages/`, `utils/` and `tests/` if you get import errors).

## 6. Phase 3 review

Short test (30 minutes, in the next session): Python basics, OOP, files, locators, Selenium commands, waits, frames and windows, Pytest fixtures and parametrisation, POM.

## 7. Quiz

<details><summary>1. What problem does POM solve?</summary>

Duplication of locators and actions across tests; with POM, a UI change is fixed in one page class.

</details>

<details><summary>2. Should page objects contain assertions?</summary>

No. Pages expose actions and values; tests decide what is correct and assert.

</details>

<details><summary>3. Why does `login()` return an `InventoryPage`?</summary>

Because a successful login moves to the inventory page; returning its object allows fluent, readable navigation.

</details>

<details><summary>4. Where should waits live?</summary>

In BasePage methods, so every action waits correctly without repeating wait code in pages or tests.

</details>

<details><summary>5. How do you run the same tests against a staging URL?</summary>

Override the config with an environment variable, for example `BASE_URL=https://staging.example.com pytest`.

</details>

## 8. Interview questions with model answers

<details><summary>1. Explain your automation framework.</summary>

A Pytest-based hybrid framework using the Page Object Model. Tests call page objects; pages extend a BasePage with explicit-wait actions; config and test data are external (JSON, CSV, Excel) with environment variable overrides; fixtures in conftest manage the browser; logging and HTML reports with failure screenshots; markers for smoke and regression; runs in CI. Describe the folder structure briefly.

</details>

<details><summary>2. What is the difference between POM and Page Factory?</summary>

POM is the design pattern of one class per page. Page Factory is a Java Selenium feature that initialises elements with annotations (`@FindBy`). In Python we use plain POM with locator tuples.

</details>

<details><summary>3. How do you make a framework easy to maintain?</summary>

Locators only in page objects, shared actions in a base class, no hard-coded data or waits, clear naming, independent tests, code reviews, and removing flaky or obsolete tests quickly.

</details>

## 9. Phase 3 recap

1. Python basics, OOP and files are the foundation of every framework.
2. Good locators prefer data-test attributes and avoid absolute XPath.
3. Explicit waits prevent most flaky failures.
4. Pytest gives fixtures, parametrisation, markers and reports.
5. POM puts locators in one place; tests read like test cases.
