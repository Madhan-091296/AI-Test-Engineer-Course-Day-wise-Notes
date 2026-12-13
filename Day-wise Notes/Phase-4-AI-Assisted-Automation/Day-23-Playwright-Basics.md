# Day 23: Playwright Basics (Python)

AI Test Engineer Course · Phase 4: AI-Assisted Automation

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Playwright is a modern browser automation tool from Microsoft. It waits automatically, runs fast, works across Chromium, Firefox and WebKit, and comes with excellent tools for recording and debugging. Many new projects choose it over Selenium, so you should know both. Today you write your first Playwright suite on Sauce Demo.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Why Playwright, setup, locators, auto-waiting, web-first assertions, codegen, Selenium comparison |
| Hands-on lab | 90 min | First Playwright suite on Sauce Demo |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Explain Playwright's advantages and trade-offs compared with Selenium.
2. Install Playwright with Pytest and run tests in different browsers.
3. Use role, text, label, placeholder and test-id locators.
4. Use `expect` assertions that wait automatically.
5. Record a test with codegen and clean it up.

**Before you start.** Day 19 done.

## At work: where today's skill is used

> 🏢 **At work.** A new project starts and the team picks Playwright over Selenium: it waits for elements automatically, records tests for you and runs fast in many browsers. Many teams are moving to it, so it is one of the most requested skills in job adverts for automation testers.

## 1. Why Playwright

![Selenium vs Playwright](../images/d25-selenium-vs-playwright.svg)

| | Selenium | Playwright |
| --- | --- | --- |
| Waiting | You add explicit waits | Auto-waits for elements to be ready before acting |
| Assertions | Plain `assert`, no retry | `expect()` retries until true or timeout |
| Browsers | Chrome, Firefox, Edge, Safari | Chromium, Firefox, WebKit (Safari engine), plus Chrome and Edge |
| Speed | Good | Very fast; parallel by default in its own runner |
| Tooling | Grid, IDE | Codegen recorder, trace viewer, UI mode, HTML report |
| Network control | Limited (CDP) | Built in: intercept, mock and wait for requests |
| Languages | Java, Python, C#, JS, Ruby | TypeScript/JavaScript, Python, Java, C# |
| Mobile | Appium | Mobile browser emulation only (no native apps) |
| Maturity | Since 2004, huge community | Since 2020, growing fast |

Neither is "better" in every case. Large existing Selenium suites usually stay on Selenium; new web projects often pick Playwright.

## 2. Setup

```bash
mkdir day25 && cd day25
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install pytest-playwright
playwright install          # downloads the browsers
```

`pytest-playwright` gives Pytest fixtures such as `page`, `context` and `browser`.

```python
# test_first.py
from playwright.sync_api import Page, expect


def test_title(page: Page):
    page.goto("https://www.saucedemo.com")
    expect(page).to_have_title("Swag Labs")
```

```bash
pytest                         # headless Chromium by default
pytest --headed                # watch the browser
pytest --browser firefox       # or webkit
pytest --browser chromium --browser webkit   # both
pytest --slowmo 500            # slow each action by 500 ms, to watch
```

## 3. Locators

Playwright recommends **user-facing locators**: find elements the way a user or screen reader would.

| Locator | Example |
| --- | --- |
| By role (preferred) | `page.get_by_role("button", name="Login")` |
| By text | `page.get_by_text("Sauce Labs Backpack")` |
| By label | `page.get_by_label("Email")` |
| By placeholder | `page.get_by_placeholder("Username")` |
| By test id | `page.get_by_test_id("username")` |
| CSS or XPath | `page.locator("#user-name")`, `page.locator("//div[@class='title']")` |

Test ids: Playwright looks for `data-testid` by default. Sauce Demo uses `data-test`, so set it once in `conftest.py`:

```python
import pytest

@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright):
    playwright.selectors.set_test_id_attribute("data-test")
```

Chaining and filtering:

```python
card = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
card.get_by_role("button", name="Add to cart").click()

page.locator(".inventory_item").nth(2)      # third card
page.locator(".inventory_item_price").all_inner_texts()   # list of texts
```

Locators are **lazy**: they find the element each time they are used, so stale element errors (Day 22) do not happen.

## 4. Actions and auto-waiting

> 💡 **In plain words:** auto-waiting is a polite assistant who, when you say "click Pay", waits until the button is visible and enabled before clicking, so you do not have to write the waiting yourself.

```python
page.goto(url)
page.get_by_placeholder("Username").fill("standard_user")   # clears, then types
page.get_by_role("button", name="Login").click()
page.locator(".product_sort_container").select_option("lohi")   # by value
page.select_option("select", label="Price (low to high)")       # by visible text
page.get_by_role("checkbox").check()
page.keyboard.press("Enter")
page.screenshot(path="page.png", full_page=True)
```

Before each action, Playwright waits until the element is attached, visible, stable (not animating), enabled and not covered. No `WebDriverWait`, no `time.sleep`.

## 5. Web-first assertions

> 💡 **In plain words:** a web-first assertion keeps checking for a few seconds, like looking at a kettle until it boils, instead of looking once and declaring "it's not boiling".

`expect` retries until the condition is true or the timeout (5 s by default) passes:

```python
import re
from playwright.sync_api import expect

expect(page).to_have_url(re.compile(r".*/inventory\.html"))
expect(page.locator(".title")).to_have_text("Products")
expect(page.locator(".shopping_cart_badge")).to_have_text("2")
expect(page.locator(".shopping_cart_badge")).to_be_hidden()
expect(page.get_by_test_id("error")).to_contain_text("locked out")
expect(page.locator(".inventory_item")).to_have_count(6)
expect(page.get_by_role("button", name="Login")).to_be_enabled()
```

Prefer `expect(...)` over `assert locator.inner_text() == ...`: the plain assert reads the text once and does not wait.

## 6. Codegen: record a test

> 💡 **In plain words:** codegen is a voice recorder for clicks: you use the site normally and it writes the test code. Treat it as a first draft, then tidy it.

```bash
playwright codegen https://www.saucedemo.com
```

A browser and an inspector window open. Every click and fill is turned into Python code. Set the target to "Pytest" in the inspector. Codegen picks good role-based locators.

Recorded code is a **starting point**: it has no assertions except those you add with the inspector's assert tools, repeats setup steps, and hard-codes data. Clean it into functions or page objects (Day 24 and 25).

## 7. Optional: the same suite in TypeScript, and Cypress

- **Playwright with TypeScript** (`npm init playwright@latest`) is the most common Playwright setup in industry. The concepts are identical: `await page.getByRole('button', { name: 'Login' }).click();` and `await expect(page.locator('.title')).toHaveText('Products');`.
- **Cypress** is another JavaScript tool for web testing. It runs inside the browser, has a great interactive runner, and also auto-waits. Limits: JavaScript/TypeScript only, and multi-tab and multi-domain flows are harder than in Playwright.

## 8. Hands-on lab: first Playwright suite (90 min)

Create `conftest.py` (with the test-id fixture above plus a login fixture) and `tests/test_saucedemo.py`.

```python
# conftest.py
import pytest
from playwright.sync_api import Page

BASE_URL = "https://www.saucedemo.com"


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def logged_in(page: Page) -> Page:
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    return page
```

```python
# tests/test_saucedemo.py
import re

import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"


def test_valid_login(logged_in: Page):
    expect(logged_in).to_have_url(re.compile(r".*/inventory\.html"))
    expect(logged_in.locator(".title")).to_have_text("Products")


@pytest.mark.parametrize("username, password, message", [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("standard_user", "wrong", "Username and password do not match any user in this service"),
    ("", "secret_sauce", "Username is required"),
])
def test_login_errors(page: Page, username, password, message):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_test_id("error")).to_contain_text(message)


def test_add_two_items(logged_in: Page):
    for product in ["Sauce Labs Backpack", "Sauce Labs Bike Light"]:
        card = logged_in.locator(".inventory_item").filter(has_text=product)
        card.get_by_role("button", name="Add to cart").click()
    expect(logged_in.locator(".shopping_cart_badge")).to_have_text("2")


def test_sort_price_low_to_high(logged_in: Page):
    logged_in.locator(".product_sort_container").select_option("lohi")
    prices = [float(p.replace("$", ""))
              for p in logged_in.locator(".inventory_item_price").all_inner_texts()]
    assert prices == sorted(prices)


def test_complete_checkout(logged_in: Page):
    logged_in.locator(".inventory_item").filter(has_text="Sauce Labs Backpack") \
        .get_by_role("button", name="Add to cart").click()
    logged_in.locator(".shopping_cart_link").click()
    logged_in.get_by_role("button", name="Checkout").click()
    logged_in.get_by_placeholder("First Name").fill("Asha")
    logged_in.get_by_placeholder("Last Name").fill("Rao")
    logged_in.get_by_placeholder("Zip/Postal Code").fill("560001")
    logged_in.get_by_role("button", name="Continue").click()
    expect(logged_in.locator(".summary_total_label")).to_have_text("Total: $32.39")
    logged_in.get_by_role("button", name="Finish").click()
    expect(logged_in.locator(".complete-header")).to_have_text("Thank you for your order!")
```

Steps:

1. Run the suite in Chromium, then in WebKit (20 min).
2. Record the "remove item from cart" flow with codegen and turn it into a clean test with assertions (25 min).
3. Ask AI to convert your Day 21 Selenium test TC-CHK-04 into Playwright; review the result with the Day 21 checklist (25 min).
4. Compare: lines of code, waits needed and run time for the same tests in Selenium and Playwright (20 min).

## 9. Assignment (due before Day 24)

1. Add 6 more tests: remove from cart, sort Z to A, the three checkout required-field errors (parametrised), and cancel from the overview page.
2. Run the suite on all three browsers and attach the results.
3. Write half a page: when would you choose Playwright over Selenium for a new project, and when not?

## 10. Quiz

<details><summary>1. What does auto-waiting check before a click?</summary>

That the element is attached, visible, stable, enabled and able to receive the click (not covered).

</details>

<details><summary>2. Why prefer `expect(locator).to_have_text(...)` over `assert locator.inner_text() == ...`?</summary>

`expect` retries until the text matches or times out; a plain assert reads once and can fail on a page that is still updating.

</details>

<details><summary>3. Which locator does Playwright recommend first?</summary>

Role-based: `get_by_role` with an accessible name.

</details>

<details><summary>4. How do you make `get_by_test_id` use the `data-test` attribute?</summary>

`playwright.selectors.set_test_id_attribute("data-test")`, once per session.

</details>

<details><summary>5. What does `playwright codegen` do?</summary>

Opens a browser and records your actions as test code with suggested locators.

</details>

<details><summary>6. Why do stale element errors not happen with Playwright locators?</summary>

Locators are lazy: they find the element again every time they are used.

</details>

## 11. Interview questions with model answers

<details><summary>1. Selenium vs Playwright: which do you prefer and why?</summary>

For new web projects, Playwright: auto-waiting, retrying assertions, built-in tracing, network control and speed reduce flakiness. Selenium is better for existing large suites, wider language and browser support, Grid-based infrastructure and mobile through Appium. I can work with both.

</details>

<details><summary>2. How does Playwright handle waits?</summary>

Actions auto-wait for actionability checks, and `expect` assertions retry until a timeout. Explicit waits are needed only for special cases such as waiting for a network response or a custom state.

</details>

<details><summary>3. What browsers does Playwright support?</summary>

Chromium, Firefox and WebKit engines, plus branded Chrome and Edge channels. WebKit lets you test Safari behaviour on Windows and Linux.

</details>

## 12. Recap

1. Playwright auto-waits and retries assertions; far fewer explicit waits.
2. Prefer role, label, placeholder, text and test-id locators.
3. `expect` is the assertion to use for anything on the page.
4. Codegen records a draft; you add assertions and structure.
5. Know both tools and when each fits.
