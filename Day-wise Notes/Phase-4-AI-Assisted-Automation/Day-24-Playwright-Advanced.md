# Day 24: Playwright Advanced

AI Test Engineer Course · Phase 4: AI-Assisted Automation

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Today you use the Playwright features that make it so strong for real projects: custom fixtures, multiple browser contexts, network interception and mocking, saved login state, tracing, screenshots and video, and parallel runs. The highlight is the trace viewer, which lets you replay a failed test step by step.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Browser, context and page; fixtures; storage state; network interception; tracing; artifacts; parallel runs |
| Hands-on lab | 90 min | Mock an API, reuse a login, and investigate a failure in the trace viewer |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Explain browser, context and page, and use several contexts in one test.
2. Save and reuse login state to speed up tests.
3. Intercept, block and mock network requests.
4. Record traces, screenshots and videos, and debug with the trace viewer.
5. Run tests in parallel.

**Before you start.** Day 23 done. `pip install pytest-xdist`.

## At work: where today's skill is used

> 🏢 **At work.** You need to test a chat feature where two users message each other, a payment page when the payment provider is down, and 400 tests that must finish in 10 minutes. Playwright's advanced features (several browsers in one test, fake network replies, parallel runs) make these possible.

## 1. Browser, context and page

![Browser, context, page](../images/d26-browser-context-page.svg)

> 💡 **In plain words:** the **browser** is the building, a **context** is a private flat inside it with its own keys and cookies, and a **page** is a room (a tab). Two contexts are two people who do not share logins.

```
Browser (one Chromium process)
 ├── Context A (like a fresh incognito profile: own cookies, storage)
 │    ├── Page 1 (tab)
 │    └── Page 2 (tab)
 └── Context B (another isolated user)
      └── Page 1
```

pytest-playwright gives every test a **new context and page**, so tests are isolated without starting a new browser each time. That is a big reason Playwright is fast.

### Two users in one test

```python
from playwright.sync_api import Browser, expect


def test_two_users_have_separate_carts(browser: Browser):
    user_a = browser.new_context().new_page()
    user_b = browser.new_context().new_page()
    for page in (user_a, user_b):
        page.goto("https://www.saucedemo.com")
        page.get_by_placeholder("Username").fill("standard_user")
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.get_by_role("button", name="Login").click()

    user_a.locator("#add-to-cart-sauce-labs-backpack").click()
    expect(user_a.locator(".shopping_cart_badge")).to_have_text("1")
    expect(user_b.locator(".shopping_cart_badge")).to_be_hidden()
```

### Multiple tabs in one context

```python
with page.context.expect_page() as new_page_info:
    page.get_by_text("Click Here").click()       # on the-internet.herokuapp.com/windows
new_page = new_page_info.value
expect(new_page.locator("h3")).to_have_text("New Window")
```

## 2. Custom fixtures and context options

Override pytest-playwright's built-in `browser_context_args` fixture to set options for every context:

```python
# conftest.py
import pytest

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1366, "height": 900},
        "locale": "en-IN",
        "timezone_id": "Asia/Kolkata",
    }
```

Emulate a phone:

```python
@pytest.fixture
def mobile_page(playwright, browser):
    context = browser.new_context(**playwright.devices["iPhone 13"])
    page = context.new_page()
    yield page
    context.close()
```

## 3. Saving login state

Logging in through the UI in every test is slow. Log in once, save the cookies and storage, and start each test already logged in:

```python
# conftest.py
import os

import pytest

AUTH_FILE = "auth/standard_user.json"


@pytest.fixture(scope="session")
def auth_state(browser):
    os.makedirs("auth", exist_ok=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/inventory.html")
    context.storage_state(path=AUTH_FILE)
    context.close()
    return AUTH_FILE


@pytest.fixture
def logged_in_page(browser, auth_state):
    context = browser.new_context(storage_state=auth_state)
    page = context.new_page()
    page.goto("https://www.saucedemo.com/inventory.html")
    yield page
    context.close()
```

Keep auth files out of Git (add `auth/` to `.gitignore`); they contain session data.

## 4. Network interception and mocking

> 💡 **In plain words:** mocking the network is like a film studio's fake phone call: you script exactly what the "other side" says ("payment failed"), so you can test situations that are hard to create for real.

`page.route(pattern, handler)` intercepts matching requests.

**Block images to speed up tests:**

```python
page.route("**/*.{png,jpg,jpeg,svg}", lambda route: route.abort())
```

**Mock an API response** (test the UI without depending on the backend, or force an edge case):

```python
from playwright.sync_api import Page, expect


def test_mocked_fruit_list(page: Page):
    def handle(route):
        route.fulfill(json=[{"name": "Strawberry", "id": 21}])

    page.route("*/**/api/v1/fruits", handle)
    page.goto("https://demo.playwright.dev/api-mocking")
    expect(page.get_by_text("Strawberry")).to_be_visible()
```

**Simulate a server error:**

```python
page.route("*/**/api/v1/fruits", lambda route: route.fulfill(status=500, body="Server error"))
```

**Wait for and inspect a real response:**

```python
with page.expect_response("**/api/v1/fruits") as response_info:
    page.goto("https://demo.playwright.dev/api-mocking")
response = response_info.value
assert response.status == 200
```

Mocking lets you test error messages, empty states and slow responses that are hard to produce on a real server.

## 5. Tracing, screenshots and video

pytest-playwright has command-line options for artifacts:

```bash
pytest --tracing retain-on-failure --screenshot only-on-failure --video retain-on-failure
```

Artifacts go to `test-results/`. Open a trace:

```bash
playwright show-trace test-results/<test-folder>/trace.zip
```

The **trace viewer** shows, for every step: the action, a DOM snapshot before and after, the console log, network requests, and the source line. You can see exactly what the page looked like when the test failed. You can also drop a trace file on https://trace.playwright.dev.

Debug interactively: `PWDEBUG=1 pytest -k checkout` (PowerShell: `$env:PWDEBUG="1"; pytest -k checkout`) opens the inspector and pauses; or put `page.pause()` in a test.

## 6. Parallel runs

> 💡 **In plain words:** parallel testing is opening more checkout counters in a supermarket: the same queue of tests finishes much sooner, as long as the tests don't fight over the same trolley (data).

```bash
pytest -n 4          # 4 workers with pytest-xdist
pytest -n auto       # one worker per CPU core
```

Each test already has its own context, so Playwright tests parallelise well, as long as they do not share data (for example, the same account changing the same order).

**Coming in Day 33:** Playwright also ships AI agents (planner, generator and healer) that turn a user story into a test plan, generate tests from it and repair failing tests. You will use them once you have learned how AI agents and MCP work (Days 31 and 32).

## 7. Hands-on lab (90 min)

### Part A: Mocking (25 min)

1. Write the mocked fruit test from section 4.
2. Add a test that returns an empty list `[]` and check what the page shows.
3. Add a test that returns status 500. What does the UI do? Is there an error message? (If not, that is a finding to discuss.)

### Part B: Saved login (20 min)

Add `auth_state` and `logged_in_page` fixtures. Convert three Day 23 tests to use `logged_in_page`. Compare run times with `pytest --durations=10`.

### Part C: Investigate a failure in the trace viewer (30 min)

Your instructor gives you a failing test, or use this one (it fails on purpose):

```python
def test_checkout_overview_total(logged_in_page):
    page = logged_in_page
    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator("#add-to-cart-sauce-labs-bolt-t-shirt").click()
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button", name="Checkout").click()
    page.get_by_placeholder("First Name").fill("Asha")
    page.get_by_placeholder("Last Name").fill("Rao")
    page.get_by_placeholder("Zip/Postal Code").fill("560001")
    page.get_by_role("button", name="Continue").click()
    expect(page.locator(".summary_total_label")).to_have_text("Total: $32.39")
```

Run with `--tracing retain-on-failure`, open the trace, and answer: which step failed, what was on the page, and is it a product bug or a test bug? (Hint: what is the price of the bolt t-shirt, and what should the total be?)

### Part D: Parallel (15 min)

Run your full suite with `-n 4` and with no `-n`. Record both durations. Did any test fail only in parallel? Why?

## 8. Assignment (due before Day 25)

1. Add trace, screenshot and video options to `pytest.ini` (`addopts = --tracing retain-on-failure --screenshot only-on-failure`).
2. Write a test using two contexts with different users (`standard_user` and `problem_user`) and compare what they see on the inventory page.
3. Write a mobile emulation test (iPhone 13) that checks the menu button is visible and the login works.

## 9. Quiz

<details><summary>1. What is a browser context?</summary>

An isolated browser session, like a new incognito profile, with its own cookies and storage, inside one browser process.

</details>

<details><summary>2. How do you start tests already logged in?</summary>

Log in once, save `context.storage_state(path=...)`, and create new contexts with `storage_state=` that file.

</details>

<details><summary>3. How do you mock an API response?</summary>

`page.route(pattern, handler)` with `route.fulfill(json=..., status=...)` in the handler.

</details>

<details><summary>4. What does the trace viewer show?</summary>

Each action with DOM snapshots before and after, console logs, network requests and the source line, so you can replay a failed test step by step.

</details>

<details><summary>5. Why do Playwright tests parallelise well?</summary>

Each test gets its own isolated context, so tests do not share cookies or storage.

</details>

## 10. Interview questions with model answers

<details><summary>1. How do you debug a failing Playwright test in CI?</summary>

Record traces, screenshots and videos on failure, upload them as CI artifacts, and open the trace in the trace viewer to see the DOM, network and console at the failing step.

</details>

<details><summary>2. When would you mock network calls in UI tests?</summary>

To test UI handling of errors, empty data, slow responses or edge cases that are hard to create on a real backend, and to isolate UI tests from unstable dependencies. Keep some end-to-end tests unmocked to catch integration problems.

</details>

<details><summary>3. How do you speed up a slow UI suite?</summary>

Reuse login state instead of logging in through the UI, run in parallel, block unneeded resources, create test data through APIs instead of the UI, move checks down the pyramid to API or unit level, and remove duplicate tests.

</details>

## 11. Recap

1. Browser > context > page; contexts isolate users cheaply.
2. Save login state once and reuse it.
3. Route requests to block, mock or simulate errors.
4. Traces show exactly what happened at each step.
5. Parallel runs are easy when tests share no data.
