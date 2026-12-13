# Day 29: Visual, Accessibility and Security Basics with AI

AI Test Engineer Course · Phase 5: API, Performance, Mobile and Visual Testing

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Functional tests miss three kinds of problems: things that look wrong, things some users cannot use, and things attackers can abuse. Today you get a working introduction to visual regression, accessibility (WCAG with axe-core), security awareness (OWASP Top 10) and SQL for testers. Then the Phase 5 review.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Visual testing, AI visual validation, WCAG and axe-core, OWASP Top 10, SQL for testers |
| Hands-on lab | 75 min | Visual regression check, accessibility scan, one database check |
| Phase 5 review | 30 min | Review quiz |

**Learning objectives.** After today you can:

1. Explain visual regression testing and how AI visual tools reduce false alarms.
2. Write a simple screenshot comparison test.
3. Explain WCAG basics and run an automated accessibility scan.
4. Name the OWASP Top 10 categories and test for a few basic issues.
5. Write SQL queries to verify data behind the UI.

**Before you start.** Days 23 and 27 done. `pip install pillow axe-playwright-python`.

## At work: where today's skill is used

> 🏢 **At work.** Three bugs reach production in one month: a button hidden behind an image on small screens, a form a blind user cannot complete with a screen reader, and a search box that leaks other customers' data when you type a special code. Visual, accessibility and security testing catch exactly these.

## 1. Visual testing

> 💡 **In plain words:** visual testing is a "spot the difference" game played by a computer: it compares today's screenshot with an approved one and highlights every changed pixel.

Functional tests check that a button exists; they do not notice that it is white on white, overlapping another element, or pushed off screen.

**Visual regression testing:** take screenshots, compare them with approved baselines, and flag differences.

| Approach | How | Problem |
| --- | --- | --- |
| Pixel comparison | Compare every pixel | False alarms from fonts, anti-aliasing, dynamic content (dates, ads) |
| Pixel comparison with tolerance and masking | Allow a small % difference; hide dynamic areas | Needs tuning |
| AI visual comparison (Applitools Eyes, Percy) | A model compares like a human: ignores rendering noise, flags meaningful layout and content changes | Paid tools; still needs human approval of changes |
| AI vision models (Claude, Gemini, GPT) | Ask "does this screenshot show any layout problems?" | Useful for exploratory checks; not deterministic enough to be the only gate |

Rules: fixed viewport size, same browser and OS for baselines, mask dynamic regions, review every flagged diff, and update baselines deliberately.

## 2. Accessibility (a11y)

![POUR principles](../images/d31-pour.svg)

> 💡 **In plain words:** accessibility means everyone can use the product, including people who are blind, deaf, colour-blind or cannot use a mouse, the way ramps and lifts make a building usable by everyone.

About one in six people has a disability. Accessibility is also a legal requirement in many countries and for government sites (in India, the GIGW guidelines and the Rights of Persons with Disabilities Act).

**WCAG (Web Content Accessibility Guidelines)** is the standard. Version 2.1 or 2.2, level **AA** is the usual target. Four principles, **POUR**:

| Principle | Meaning | Examples |
| --- | --- | --- |
| Perceivable | Users can perceive the content | Alt text on images; enough colour contrast (4.5:1 for normal text); captions |
| Operable | Users can operate it | Everything works with the keyboard; visible focus; no keyboard traps; enough time |
| Understandable | Users can understand it | Labels on form fields; clear error messages; predictable navigation |
| Robust | Works with assistive technology | Valid HTML; correct roles and names for custom controls |

**Testing approach:**

- **Automated scan** (axe-core, Lighthouse, WAVE): finds about a third of issues (missing alt text, contrast, missing labels).
- **Keyboard test:** Tab through the whole page. Can you reach and use everything? Is focus visible?
- **Screen reader test:** NVDA (Windows, free), VoiceOver (Mac/iPhone), TalkBack (Android).
- **Zoom to 200%:** content still usable?

## 3. Security basics: OWASP Top 10

![OWASP Top 10](../images/d31-owasp.svg)

> 💡 **In plain words:** security testing is checking the locks, windows and alarm of a house the way a burglar would, before a real burglar does.

The **OWASP Top 10** lists the most critical web application security risks (2021 edition):

| # | Risk | Tester-level check |
| --- | --- | --- |
| A01 | Broken access control | Change an id in the URL or API (`/orders/1002`) to view another user's data |
| A02 | Cryptographic failures | Is the site HTTPS everywhere? Are passwords or card numbers visible in responses or logs? |
| A03 | Injection (SQL, command, XSS) | Enter `' OR '1'='1` and `<script>alert(1)</script>` in fields; check they are handled safely |
| A04 | Insecure design | Missing rate limits, e.g. unlimited OTP attempts |
| A05 | Security misconfiguration | Default passwords, detailed error pages with stack traces, directory listing |
| A06 | Vulnerable and outdated components | Old library versions (scanners such as Dependabot, OWASP Dependency-Check) |
| A07 | Identification and authentication failures | Weak passwords allowed, no lockout, session not ending at logout |
| A08 | Software and data integrity failures | Unsigned updates, untrusted plugins |
| A09 | Security logging and monitoring failures | Failed logins not logged or alerted |
| A10 | Server-side request forgery (SSRF) | A URL input that makes the server fetch internal addresses |

Testers are not penetration testers, but they should run these basic checks and report findings. **Only test applications you are authorised to test.** Tools for deeper work: OWASP ZAP and Burp Suite.

## 4. SQL for testers

> 💡 **In plain words:** SQL is asking the database questions in a strict language: "show me every order from yesterday that has no payment". Testers use it to check data behind the screen.

Testers use SQL to check that the UI or API stored the right data, to find test data, and to set up data.

```sql
SELECT * FROM orders WHERE customer_id = 42;
SELECT id, status, total FROM orders WHERE status = 'PAID' ORDER BY created_at DESC LIMIT 10;
SELECT COUNT(*) FROM orders WHERE created_at >= '2026-12-01';
SELECT status, COUNT(*) FROM orders GROUP BY status;
SELECT o.id, c.email, o.total
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE o.total > 1000;
UPDATE customers SET is_locked = 0 WHERE email = 'test1@example.com';   -- test environments only
```

Typical checks: after placing an order, one row exists with the right total and status; after cancelling, the status changed and stock was restored; no duplicates after a double click.

## 5. Hands-on lab (75 min)

### Part A: Visual regression with Playwright and Pillow (25 min)

```python
# tests/test_visual.py
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import Page

BASELINE_DIR = Path("visual/baseline")
ACTUAL_DIR = Path("visual/actual")


def diff_ratio(baseline_path, actual_path):
    """Fraction of pixels that differ between two screenshots of the same size."""
    a = Image.open(baseline_path).convert("RGB")
    b = Image.open(actual_path).convert("RGB")
    if a.size != b.size:
        return 1.0
    diff = ImageChops.difference(a, b).convert("L")
    changed = sum(1 for pixel in diff.getdata() if pixel > 30)   # ignore tiny colour noise
    return changed / (a.size[0] * a.size[1])


def check_visual(page: Page, name: str, tolerance=0.01):
    BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    ACTUAL_DIR.mkdir(parents=True, exist_ok=True)
    baseline, actual = BASELINE_DIR / f"{name}.png", ACTUAL_DIR / f"{name}.png"
    page.screenshot(path=str(actual), full_page=True)
    if not baseline.exists():
        actual.replace(baseline)          # first run: save as baseline
        return
    ratio = diff_ratio(baseline, actual)
    assert ratio <= tolerance, f"{name}: {ratio:.2%} of pixels changed (limit {tolerance:.0%})"


def login(page: Page, username: str):
    page.set_viewport_size({"width": 1280, "height": 800})
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/inventory.html")


def test_inventory_visual(page: Page):
    login(page, "standard_user")
    check_visual(page, "inventory")
```

1. Run once to create the baseline. Run again: it passes.
2. Change the login to `visual_user` (a Sauce Demo user with deliberate visual bugs) but keep the name `inventory`. Run: it should fail. Open both images and find the differences.
3. Ask an AI chat tool with vision: upload both screenshots and ask "List the visual differences between these two pages." Compare with what you found.

### Part B: Accessibility scan with axe-core (25 min)

```python
# tests/test_accessibility.py
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page

axe = Axe()


def test_login_page_accessibility(page: Page):
    page.goto("https://www.saucedemo.com")
    results = axe.run(page)
    print(results.generate_report())
    assert results.violations_count == 0, f"{results.violations_count} accessibility violations"
```

The test will likely fail: demo sites often have issues. Read the report: which WCAG rules are broken, on which elements? Then ask AI to explain each violation in plain words and suggest the fix a developer should make. Also do a 5-minute manual keyboard test of the login and inventory pages.

### Part C: One database check (25 min)

Use SQLite (built into Python) to practise verifying data:

```python
# db_check.py
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT, total REAL, status TEXT);
INSERT INTO orders (customer, total, status) VALUES
  ('asha@example.com', 32.39, 'PAID'),
  ('ravi@example.com', 49.66, 'PAID'),
  ('asha@example.com', 32.39, 'PAID'),
  ('meera@example.com', 0, 'PAID');
""")

# Check 1: no order should have a zero or negative total
bad = db.execute("SELECT id, total FROM orders WHERE total <= 0").fetchall()
print("Orders with invalid totals:", bad)

# Check 2: possible duplicate orders (same customer, same total)
dupes = db.execute("""
    SELECT customer, total, COUNT(*) FROM orders
    GROUP BY customer, total HAVING COUNT(*) > 1
""").fetchall()
print("Possible duplicate orders:", dupes)
```

Write 3 more queries: total revenue, number of orders per customer, and the most expensive order.

## 6. Assignment (due before Day 30)

1. Add the visual and accessibility checks for the cart and checkout pages to your framework.
2. Write 10 basic security test cases for Sauce Demo or a login form (at least 5 OWASP categories).
3. Write 5 SQL queries you would use to verify an e-commerce order flow.

## 7. Phase 5 review quiz

<details><summary>1. Why do pixel comparison tests give false alarms?</summary>

Small rendering differences (fonts, anti-aliasing) and dynamic content (dates, ads) change pixels without a real visual bug.

</details>

<details><summary>2. What does POUR stand for?</summary>

Perceivable, Operable, Understandable, Robust.

</details>

<details><summary>3. What share of accessibility issues do automated scanners find?</summary>

Only some, often estimated at about a third; keyboard and screen reader testing are still needed.

</details>

<details><summary>4. Changing `/orders/1001` to `/orders/1002` shows another user's order. Which OWASP risk is this?</summary>

A01 Broken access control (also called IDOR, insecure direct object reference).

</details>

<details><summary>5. Write SQL to count orders by status.</summary>

`SELECT status, COUNT(*) FROM orders GROUP BY status;`

</details>

<details><summary>6. Which HTTP status should a POST with a missing required field return?</summary>

400 (or 422), with a clear error message. Never 500.

</details>

<details><summary>7. Which percentile shows the response time 99% of requests beat?</summary>

P99.

</details>

## 8. Interview questions with model answers

<details><summary>1. How do you test accessibility?</summary>

Automated scans with axe-core or Lighthouse in the pipeline, plus manual checks: keyboard-only navigation, visible focus, screen reader testing with NVDA or VoiceOver, zoom to 200%, and colour contrast, all against WCAG 2.1 or 2.2 AA.

</details>

<details><summary>2. What security testing do you do as a QA engineer?</summary>

Basic checks aligned with the OWASP Top 10: access control (changing ids), input injection, authentication rules, session handling at logout, HTTPS, error messages that leak details, and rate limiting. Deeper testing goes to security specialists with tools such as ZAP or Burp.

</details>

<details><summary>3. How do you use SQL in testing?</summary>

To verify that UI and API actions stored correct data, find and prepare test data, check for duplicates or orphan records, and investigate bugs. I use SELECT with WHERE, JOIN, GROUP BY and aggregates; updates only in test environments.

</details>

## 9. Phase 5 recap

1. API tests are fast and stable; automate them with Requests, Pytest and schemas.
2. Performance is judged by percentiles, throughput and errors under realistic load.
3. Mobile testing adds devices, interruptions and networks; Appium automates it.
4. Visual and accessibility checks catch what functional tests miss.
5. Basic security checks and SQL are expected of every modern tester.
