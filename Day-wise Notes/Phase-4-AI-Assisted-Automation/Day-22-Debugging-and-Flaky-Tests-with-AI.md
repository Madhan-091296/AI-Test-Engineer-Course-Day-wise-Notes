# Day 22: Debugging and Flaky Tests with AI

AI Test Engineer Course · Phase 4: AI-Assisted Automation

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

A failing test is either a real bug, a broken test, or a flaky test. Telling these apart quickly is one of the most valuable automation skills. Today you learn a debugging method, the common causes of flakiness, and how to feed stack traces, DOM snippets and logs to AI to find root causes faster.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Failure triage, reading stack traces, common Selenium exceptions, flaky test causes and fixes, AI-assisted debugging |
| Hands-on lab | 90 min | Fix 5 intentionally broken tests |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Classify a failure as product bug, test bug, environment problem or flaky test.
2. Read a Python stack trace and find the line that matters.
3. Explain the common Selenium exceptions and their usual causes.
4. Identify and fix the main causes of flaky tests.
5. Give AI the right evidence to suggest a root cause, and verify its suggestion.

**Before you start.** Days 18 to 21 done.

## At work: where today's skill is used

> 🏢 **At work.** The overnight run shows 12 red tests. Are they real bugs, broken tests, or a slow test server? Developers will not look until you tell them which. Reading error messages quickly and spotting "flaky" tests is one of the most useful everyday skills in an automation job.

## 1. Failure triage

![Failure triage](../images/d24-triage.svg)

When a test fails, ask in this order:

1. **Does it fail when I run it alone, locally?** If not, suspect order dependence or shared data.
2. **Does the feature work when I do it by hand?** If not, it is probably a **product bug**: report it.
3. **Did the UI change** (locator, text, flow)? Then it is a **test bug**: update the test or page object.
4. **Is the environment healthy** (site up, test data present, correct build)? If not, it is an **environment problem**.
5. **Does it pass and fail randomly** with no code change? It is **flaky**: find the cause, do not just re-run.

## 2. Reading a stack trace

> 💡 **In plain words:** a stack trace is a trail of footprints leading to the crash. Read it from the bottom for the error message, then find the first line that points to your own code: that is where to look.

Read from the **bottom up**: the last line is the error; the lines above show where it happened. Find the deepest line in **your** code.

```
tests/test_checkout.py:14: in test_complete_checkout
    checkout = cart.checkout().fill_details("Asha", "Rao", "560001")
pages/checkout_page.py:18: in fill_details
    self.type(self._FIRST_NAME, first)
pages/base_page.py:21: in type
    element = self.find(locator)
pages/base_page.py:13: in find
    return self.wait.until(EC.visibility_of_element_located(locator))
E   selenium.common.exceptions.TimeoutException: Message:
```

Reading: the wait for `_FIRST_NAME` timed out inside `fill_details`. Either the locator is wrong, or the page did not open (did the checkout click work?). The failure screenshot from Day 19 answers which.

## 3. Common Selenium exceptions

| Exception | Usual cause | Fix |
| --- | --- | --- |
| `NoSuchElementException` | Wrong locator, or element not loaded yet | Check locator in DevTools; use explicit wait |
| `TimeoutException` | Wait condition never became true | Check locator, page state, preceding step; raise timeout only if the app is truly slow |
| `ElementClickInterceptedException` | Something covers the element (pop-up, banner, spinner) | Wait for the overlay to disappear; close the pop-up; scroll into view |
| `ElementNotInteractableException` | Element is hidden or disabled | Wait for visible/clickable; check you have the right element (duplicates) |
| `StaleElementReferenceException` | Page re-rendered after you found the element | Find the element again right before using it |
| `NoSuchFrameException` / `NoSuchWindowException` | Wrong frame or window, or not switched back | Check `switch_to` calls |
| `AssertionError` | Actual result differs from expected | Product bug or outdated expectation: compare with manual behaviour |

## 4. Flaky tests

> 💡 **In plain words:** a flaky test is a smoke alarm that sometimes goes off for burnt toast: people start ignoring it, and then they ignore the real fire too. Fix or quarantine flaky tests quickly.

A **flaky test** passes and fails on the same code. Flaky tests destroy trust: teams start ignoring red builds.

| Cause | Example | Fix |
| --- | --- | --- |
| Timing | Clicking before the button is enabled | Explicit waits for the right condition |
| Shared or leftover data | Test expects an empty cart but a previous test filled it | Each test creates and cleans its own data; fresh browser per test |
| Order dependence | Test B only passes after Test A | Make tests independent; run in random order (`pytest-randomly`) to expose it |
| Animations and overlays | Click lands during a slide-in animation | Wait for the animation's end state |
| Environment | Slow test server at peak time, third-party scripts | Stable test environment; mock third parties; reasonable timeouts |
| Non-deterministic data | Sorting ties, dates, random products | Control the data; avoid "today" without fixing the date |
| Resolution and browser | Element off-screen at small window size | Set a fixed window size |
| Parallel runs | Two tests use the same user account at once | Separate test data per worker |

**Re-running failed tests automatically** (`pytest-rerunfailures`, `--reruns 2`) hides flakiness. Use it only as a short-term measure, and track which tests needed reruns.

Quarantine: move a known-flaky test into a separate marker (`@pytest.mark.flaky_quarantine`) so it does not block builds, with a ticket to fix it.

## 5. AI-assisted debugging

AI is good at matching a symptom with known causes. Give it evidence, not just "my test fails":

```
My Selenium + Pytest test fails intermittently (about 1 run in 5). Classify the most likely cause
(timing, data, order dependence, overlay, environment, locator) and suggest a fix that fits
my framework (explicit waits in BasePage; no time.sleep).

Test code: <paste>
Page object method: <paste>
Stack trace: <paste>
HTML around the element at failure time: <paste the outerHTML snippet>
What I already checked: works manually; fails more often in headless mode.
```

Then verify: apply the fix and **run the test 20 times** to prove it is stable:

```bash
pip install pytest-repeat
pytest tests/test_checkout.py::test_complete_checkout --count=20 -x
```

## 6. Hands-on lab: fix 5 broken tests (90 min)

Each test below fails for a different reason. For each: run it, classify the failure, ask AI with proper evidence, fix it, and prove the fix (20 green runs for the flaky ones).

### Broken test 1: wrong locator

```python
def test_login_title(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "username").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"
```

### Broken test 2: timing

```python
def test_dynamic_loading(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    assert driver.find_element(By.ID, "finish").text == "Hello World!"
```

### Broken test 3: wrong expectation

```python
def test_sort_z_to_a(inventory):
    names = inventory.sort_by("Name (Z to A)").product_names()
    assert names == sorted(names)
```

### Broken test 4: stale element

```python
def test_remove_items(inventory):
    inventory.add_to_cart("Sauce Labs Backpack").add_to_cart("Sauce Labs Bike Light")
    buttons = inventory.driver.find_elements(By.CSS_SELECTOR, "button[id^='remove']")
    inventory.driver.get(inventory.driver.current_url)   # page reloads
    for button in buttons:
        button.click()
    assert inventory.cart_count() == 0
```

### Broken test 5: order dependence

```python
def test_add_backpack(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 1

def test_cart_has_one_item(driver):
    # assumes test_add_backpack ran first in the same browser
    driver.get("https://www.saucedemo.com/cart.html")
    assert len(driver.find_elements(By.CLASS_NAME, "cart_item")) == 1
```

<details><summary>Answers</summary>

1. Test bug: the username id is `user-name`, not `username`.
2. Timing: no wait for the loaded text. Use `WebDriverWait(...).until(EC.visibility_of_element_located((By.ID, "finish")))`.
3. Wrong expectation: Z to A must be compared with `sorted(names, reverse=True)`.
4. Stale elements: the page reloaded after the buttons were found. Find the remove buttons after the reload (note: Sauce Demo keeps the cart in browser storage, so the items survive the reload).
5. Order dependence: the second test gets a new browser and is not logged in, and the cart is empty. It must log in and add its own item.

</details>

## 7. Assignment (due before Day 23)

1. Run your whole Day 21 suite 10 times (`--count=10`) and in random order (`pip install pytest-randomly`). Report any flaky test, its cause and your fix.
2. Write a one-page "failure triage guide" for your team based on sections 1 and 3.
3. Collect one real stack trace from your suite and the AI conversation that helped (or failed to help) fix it.

## 8. Quiz

<details><summary>1. Which line of a stack trace do you read first?</summary>

The last line (the exception), then the deepest line that is in your own code.

</details>

<details><summary>2. What usually causes `ElementClickInterceptedException`?</summary>

Another element (pop-up, banner, overlay, spinner) is covering the target at the moment of the click.

</details>

<details><summary>3. Why is automatic rerunning of failed tests risky?</summary>

It hides flaky tests and sometimes real intermittent product bugs, so problems are never fixed.

</details>

<details><summary>4. How do you prove a flaky test is fixed?</summary>

Run it many times (for example 20 to 50) in a row and in random order, in the same conditions where it used to fail, with no failures.

</details>

<details><summary>5. What evidence should you give AI to debug a failure?</summary>

The test code, the relevant page object, the full stack trace, the HTML around the element, how often it fails and what you already checked.

</details>

## 9. Interview questions with model answers

<details><summary>1. How do you handle flaky tests?</summary>

Find the root cause instead of re-running: usually timing, shared data, order dependence, overlays or environment. Fix with explicit waits, independent data and fresh browsers, stable environments. Prove stability by repeated runs. Quarantine with a ticket if it cannot be fixed immediately, and track flakiness over time.

</details>

<details><summary>2. A test passes locally but fails in CI. What do you check?</summary>

Headless mode and window size, timing (CI machines are slower), environment URLs and test data, browser and driver versions, parallel runs sharing data, and missing environment variables or secrets. Screenshots, logs and videos from CI show the state at failure.

</details>

<details><summary>3. What is a StaleElementReferenceException?</summary>

The element reference is no longer attached to the DOM because the page or part of it re-rendered. Fix by finding the element again just before using it.

</details>

## 10. Recap

1. Triage first: product bug, test bug, environment or flaky.
2. Read stack traces bottom-up; find your deepest line.
3. Each Selenium exception points to a typical cause.
4. Fix flakiness at the root; reruns only hide it.
5. Give AI full evidence, then prove its fix with repeated runs.
