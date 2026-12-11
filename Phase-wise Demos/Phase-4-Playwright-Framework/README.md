# Phase 4 Demo: AI-Assisted Automation with Playwright (Days 21-25)

A runnable Playwright + Pytest framework for Sauce Demo, plus an AI-assisted coding exercise, five deliberately broken tests for debugging, and network mocking. Compare it with the Phase 3 Selenium framework: same tests, fewer lines, no explicit waits.

## Concept → code map

| Day | Concept | Where to show it |
| --- | --- | --- |
| 21 | AI code generation with framework context, reviewing AI code, flaws | [ai_assisted/README.md](ai_assisted/README.md), [ai_assisted/ai_generated_draft.py](ai_assisted/ai_generated_draft.py) |
| 22 | Failure triage, flaky causes, traces, repeat runs | [broken_examples/test_broken.py](broken_examples/test_broken.py) |
| 23 | Role/placeholder/test-id locators, auto-wait, `expect`, codegen, browsers | [pages/pages.py](pages/pages.py), [tests/test_login.py](tests/test_login.py) |
| 24 | Contexts, saved login, mobile emulation, tabs, network block/mock, tracing, parallel | [conftest.py](conftest.py), [tests/test_advanced.py](tests/test_advanced.py) |
| 25 | Hybrid framework: POM + data-driven + fixtures + reports; AI code review | whole project, [ai_assisted/README.md](ai_assisted/README.md) section 5 |

## Setup

```bash
cd "Phase-4-Playwright-Framework"
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium firefox webkit
```

## Live demo steps

### 1. Record a test with codegen (Day 23, 10 min)

```bash
playwright codegen https://www.saucedemo.com
```

Log in and add an item. Show the generated code: good role-based locators, but no assertions and everything hard-coded. That is why we move it into page objects.

### 2. Run the suite and watch it (Day 23, 10 min)

```bash
pytest -m smoke --headed --slowmo 500
pytest                                   # everything, headless
pytest --browser webkit -m smoke         # Safari's engine, even on Windows
```

Open [pages/pages.py](pages/pages.py): `get_by_role`, `get_by_placeholder`, `get_by_test_id` (configured for `data-test` in `conftest.py`). No `WebDriverWait` anywhere: Playwright waits before every action, and `expect` retries.

### 3. Saved login and contexts (Day 24, 10 min)

In `conftest.py`, `auth_state` logs in once per run and saves the cookies; `inventory` reuses them, so most tests skip the login page. Then run:

```bash
pytest tests/test_advanced.py -k "two_users or mobile or new_tab" --headed
```

Two users in the same browser with separate carts; an iPhone 13 emulation; a new tab.

### 4. Network control (Day 24, 10 min)

```bash
pytest -m network --headed
```

Images blocked, yet shopping works. An API response replaced with "Strawberry". Change the mock to `route.fulfill(status=500)` and watch what the page shows (a real tester question: is there an error message?).

### 5. Debug five broken tests (Day 22, 28 min)

```bash
pytest broken_examples
```

Five tests fail. For each, students classify it (product bug, test bug, timing, order dependence) before looking at the code. Then open the trace of the checkout test:

```bash
playwright show-trace test-results/broken-examples-test-broken-py-test-5-checkout-total-chromium/trace.zip
```

Step through the actions, see the overview page, and find the cause: the test expects the Backpack-only total, but it added the Bolt T-Shirt as well (test bug, not product bug).

<details><summary>Answers</summary>

1. Test bug: the id is `user-name`, not `username`.
2. Timing: `inner_text()` reads once; use `expect(page.locator("#finish")).to_have_text("Hello World!")`.
3. Test bug: Z to A needs `sorted(names, reverse=True)`.
4. Order dependence: every test gets a new context; `test_4b` must log in and add its own item.
5. Test bug: Backpack ($29.99) + Bolt T-Shirt ($15.99) total is $49.66, not $32.39.

</details>

Prove a fix is stable: `pytest tests/test_shopping.py -k checkout --count=10` (uses pytest-repeat).

### 6. AI-assisted coding and review (Days 21 and 25, 23 min)

Follow [ai_assisted/README.md](ai_assisted/README.md): run the prompt with and without framework context, review the flawed draft line by line, keep only the reviewed test, break it on purpose. Finish with the AI code review prompt on the whole project and decide on each finding.

### 7. Speed (Day 24, 5 min)

```bash
pytest -n 4                              # parallel
pytest --durations=5                     # slowest tests
```

## Break it on purpose

| Break | What students learn |
| --- | --- |
| Remove `set_test_id_attribute` from `conftest.py` | `get_by_test_id("error")` stops matching: why the test-id attribute must be configured |
| Change `expect(...).to_have_text("2")` to `"3"` in the cart test | `expect` retries for 5 s, then shows expected vs actual |
| Run `pytest -n 4` with a test that shares data | Parallel-only failures (Day 22) |

## Student exercises (make it your own)

1. Add a `ProductPage` and test the product detail page for every product (parametrised).
2. Add a visual check of the inventory page (Phase 5 shows how).
3. Convert three Phase 3 Selenium tests to Playwright with AI, review them, and compare lines of code and run time.
