# Day 17: Web Fundamentals and Selenium WebDriver Basics

AI Test Engineer Course · Phase 3: Python, Selenium and Pytest Essentials

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Automation tools find elements on a page and act on them. Today you learn both halves in one go: how web pages are built (HTML, the DOM, CSS selectors, XPath, choosing stable locators) and how **Selenium WebDriver** uses those locators from Python to open a browser, click, type, read text and check results. By the end you will have a login script that checks its own result.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 60 min | Part A: HTML, DOM, DevTools, CSS selectors, XPath, locator strategy, AI and locators. Part B: Selenium architecture, setup, browser commands, finding elements, actions, assertions |
| Hands-on lab | 105 min | Find and test locators on Sauce Demo, compare with AI; first login, invalid login and add-to-cart scripts |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Read HTML, explain the DOM, and test locators in Chrome DevTools.
2. Write CSS selectors and XPath expressions, and choose the most stable locator.
3. Judge AI-suggested locators critically.
4. Explain how Selenium WebDriver talks to the browser, and install and run it.
5. Navigate, find elements, act on them, read text and attributes, and check results with `assert`.

**Before you start.** Days 15 and 16 done. Chrome installed. `pip install selenium`.

## At work: where today's skill is used

> 🏢 **At work.** The team runs the same 50 checks on the shopping site before every release: two people, one full day. You will automate them so a computer clicks, types and checks, in minutes, every night. Everything starts with telling the computer exactly which button to press, which is what locators are.

## Part A: Web fundamentals and locators

## 1. HTML and the DOM

> 💡 **In plain words:** a web page is like a building. **HTML** is the list of rooms and furniture (a heading here, a button there); the **DOM** is the live floor plan the browser keeps in memory, which can change while you are looking at it.

HTML describes the page structure with **elements** (tags) that have **attributes**:

```html
<form id="login-form">
  <input id="user-name" name="user-name" type="text" placeholder="Username" data-test="username">
  <input id="password" type="password" placeholder="Password" data-test="password">
  <input id="login-button" type="submit" value="Login" class="submit-button btn_action">
</form>
```

- Tag: `input`, `form`, `div`, `button`, `a` (link), `span`, `select` (dropdown), `table`.
- Attributes: `id`, `name`, `class`, `type`, `placeholder`, `href`, and custom ones like `data-test`.
- Text: the visible words between opening and closing tags: `<button>Add to cart</button>`.

The **DOM (Document Object Model)** is the browser's live tree of these elements. JavaScript can change it after the page loads, which is why elements sometimes appear late (Day 18).

## 2. CSS in one minute

CSS styles the page using **selectors**. Automation reuses the same selector syntax to find elements, so you do not need to know styling, only selectors.

## 3. Chrome DevTools

- Open: F12, or right-click an element > **Inspect**.
- **Elements** tab: the DOM. Hover to highlight elements.
- **Test a locator:** in the Elements tab press Ctrl+F and type a CSS selector or XPath. It shows "1 of 1" if it matches exactly one element.
- **Console** tab: `document.querySelectorAll("css")` or `$x("xpath")` lists matches.
- **Network** tab: requests the page makes (useful for API testing on Day 26).

## 4. CSS selectors

> 💡 **In plain words:** a locator is a postal address for one element on the page. `#login-button` is like "house number login-button"; good addresses are short, unique and do not change when the page is redecorated.

| Selector | Matches | Example |
| --- | --- | --- |
| `#id` | Element with that id | `#login-button` |
| `.class` | Elements with that class | `.inventory_item` |
| `tag` | All elements of a tag | `input` |
| `[attr='value']` | Attribute equals | `[data-test='username']` |
| `[attr*='part']` | Attribute contains | `[id*='add-to-cart']` |
| `[attr^='start']` | Attribute starts with | `[id^='add-to-cart']` |
| `parent child` | Descendant | `.inventory_item .inventory_item_price` |
| `parent > child` | Direct child | `.cart_list > .cart_item` |
| `tag.class` | Tag with class | `div.inventory_item_name` |
| `:nth-child(n)` | The nth child | `.inventory_item:nth-child(2)` |

CSS cannot select by visible text. Use XPath for that.

## 5. XPath

> 💡 **In plain words:** XPath is giving directions through the building: "in the form, find the third input". It is powerful, but long directions break easily when furniture moves, so prefer short, stable addresses.

| XPath | Matches |
| --- | --- |
| `//input[@id='user-name']` | input with id user-name |
| `//button[text()='Add to cart']` | button whose text is exactly "Add to cart" |
| `//div[contains(@class,'inventory_item_name')]` | div whose class contains the value |
| `//div[contains(text(),'Backpack')]` | div whose text contains "Backpack" |
| `//div[text()='Sauce Labs Backpack']/ancestor::div[@class='inventory_item']//button` | The add button in the same product card as "Sauce Labs Backpack" |
| `(//div[@class='inventory_item'])[1]` | The first product card |

- `//` searches anywhere below; `/` means a direct child.
- **Absolute XPath** (`/html/body/div[2]/div/div[1]/input`) breaks whenever the layout changes. Never use it.
- **Relative XPath** (`//input[@id='user-name']`) is the only kind to use.
- Axes such as `ancestor::`, `following-sibling::` and `parent::` let you move from a known element to the one you need.

## 6. Locator strategy: which locator to choose

![Locator preference ladder](../images/d18-locator-ladder.svg)

In order of preference:

1. **Test IDs:** `data-test`, `data-testid` or `data-qa` attributes added for testing. Most stable; ask developers to add them.
2. **Unique `id`**, if it is not auto-generated (avoid ids like `input-7f3a9`).
3. **`name`** attribute for form fields.
4. **CSS selector** with stable classes or attributes.
5. **XPath with visible text**, when the text is stable and meaningful (button labels).
6. **Never:** absolute XPath, auto-generated ids or classes, long chains of indexes.

A good locator is **unique** (matches one element), **stable** (survives layout changes) and **readable**.

## 7. AI and locators

AI can suggest locators if you paste HTML. Its usual mistakes:

- It cannot see the live page, so it may suggest attributes that do not exist.
- It often suggests long, brittle XPaths or index-based locators.
- It may not know an id is auto-generated.

Prompt:

```
Here is the HTML of a product card. Suggest the most stable locator (CSS preferred)
for the "Add to cart" button of the product named "Sauce Labs Backpack".
Prefer data-test attributes, then ids. Explain why each is stable. No absolute XPath.
<html> ... </html>
```

Always test AI's locator in DevTools (Ctrl+F): it must show "1 of 1".

## Part B: Selenium WebDriver

## 8. How Selenium works

![Selenium architecture](../images/d19-selenium-architecture.svg)

> 💡 **In plain words:** Selenium is a remote control for the browser. Your script presses the buttons on the remote; a driver program (the receiver) makes Chrome actually do it.

```
Your Python test  →  Selenium library  →  W3C WebDriver protocol  →  ChromeDriver  →  Chrome
```

- **Selenium library:** the Python package you call (`webdriver.Chrome()`).
- **Browser driver:** a small program (ChromeDriver, GeckoDriver for Firefox, EdgeDriver) that receives commands and controls the browser.
- **Selenium Manager** (built in since Selenium 4.6) downloads the right driver automatically. You no longer download drivers by hand.

Selenium suite components: **WebDriver** (browser automation, what we use), **Grid** (run tests on many machines and browsers in parallel), **IDE** (record-and-playback browser extension).

## 9. Setup

```bash
mkdir day19 && cd day19
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install selenium
```

First script, `first.py`:

```python
from selenium import webdriver

driver = webdriver.Chrome()          # Selenium Manager finds ChromeDriver for you
driver.get("https://www.saucedemo.com")
print(driver.title)                  # Swag Labs
driver.quit()
```

## 10. Browser commands

```python
driver.get(url)                 # open a URL
driver.title                    # page title
driver.current_url              # current URL
driver.back(); driver.forward(); driver.refresh()
driver.maximize_window()
driver.set_window_size(375, 812)     # mobile-sized window
driver.save_screenshot("page.png")
driver.page_source              # full HTML
driver.quit()                   # close the browser and end the session (always do this)
driver.close()                  # close only the current tab
```

## 11. Finding elements

```python
from selenium.webdriver.common.by import By

driver.find_element(By.ID, "user-name")
driver.find_element(By.NAME, "user-name")
driver.find_element(By.CLASS_NAME, "title")
driver.find_element(By.CSS_SELECTOR, "[data-test='password']")
driver.find_element(By.XPATH, "//input[@id='login-button']")
driver.find_element(By.LINK_TEXT, "Logout")           # <a> exact text
driver.find_element(By.PARTIAL_LINK_TEXT, "Log")
driver.find_element(By.TAG_NAME, "h3")

names = driver.find_elements(By.CLASS_NAME, "inventory_item_name")   # list of all matches
```

- `find_element` returns the first match, or raises `NoSuchElementException`.
- `find_elements` returns a list, which is empty if nothing matches (no exception).
- Old methods like `find_element_by_id` were **removed** in Selenium 4. If AI gives you them, its knowledge is outdated.

## 12. Element actions and properties

```python
field = driver.find_element(By.ID, "user-name")
field.clear()
field.send_keys("standard_user")
driver.find_element(By.ID, "login-button").click()

title = driver.find_element(By.CLASS_NAME, "title")
title.text                         # visible text: "Products"
title.is_displayed()               # True if visible
button.is_enabled()                # False if disabled
checkbox.is_selected()             # for checkboxes and radio buttons
field.get_attribute("placeholder") # "Username"
field.get_attribute("value")       # what is typed in the field
```

Keyboard keys:

```python
from selenium.webdriver.common.keys import Keys
field.send_keys(Keys.ENTER)
field.send_keys(Keys.CONTROL, "a")   # select all
```

## 13. Checking results

A script that does not check anything is not a test. Use `assert`:

```python
assert driver.current_url.endswith("/inventory.html"), "Login did not reach the inventory page"
assert driver.find_element(By.CLASS_NAME, "title").text == "Products"
```

If the condition is false, Python raises `AssertionError` with your message. On Day 19, Pytest turns these into proper test reports.

## 14. A tip for Sauce Demo on Chrome

Chrome may show a "Change your password" pop-up after logging in with `secret_sauce`, because the password appears in a known data breach. The pop-up blocks clicks. Turn off the password manager in your test browser:

```python
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
})
driver = webdriver.Chrome(options=options)
```

## 15. Hands-on lab (105 min)

### Part A: Locate elements on Sauce Demo (30 min)

App: https://www.saucedemo.com. Find, write and test in DevTools (Ctrl+F, "1 of 1") a locator for at least 12 of these elements:

For each element, write the best locator, test it in DevTools, and note the match count.

| # | Page | Element |
| --- | --- | --- |
| 1 | Login | Username field |
| 2 | Login | Password field |
| 3 | Login | Login button |
| 4 | Login | Error message (after a failed login) |
| 5 | Inventory | Page title "Products" |
| 6 | Inventory | Sort dropdown |
| 7 | Inventory | All product names (one locator, many matches) |
| 8 | Inventory | All product prices |
| 9 | Inventory | Add to cart button for Sauce Labs Backpack |
| 10 | Inventory | Add to cart button for the third product (by position) |
| 11 | Inventory | Cart icon |
| 12 | Inventory | Cart badge (count) |
| 13 | Inventory | Menu (hamburger) button |
| 14 | Menu | Logout link |
| 15 | Cart | All cart item names |
| 16 | Cart | Checkout button |
| 17 | Checkout | First name field |
| 18 | Checkout | Postal code field |
| 19 | Overview | Total price label |
| 20 | Complete | "Thank you for your order!" header |

Hints: many elements have `data-test` attributes. Product buttons have ids such as `add-to-cart-sauce-labs-backpack`.

### Part B: Compare with AI (15 min)

Copy the HTML of the inventory page (Elements tab > right-click `<html>` > Copy > Copy outerHTML) and ask AI for locators for elements 5 to 14. Test each in DevTools.

| # | My locator | AI locator | AI's works? (match count) | Which is more stable, and why |
| --- | --- | --- | --- | --- |

<details><summary>Sample answers for some elements</summary>

1 `#user-name` or `[data-test='username']` · 3 `#login-button` · 4 `[data-test='error']` · 5 `.title` (or `[data-test='title']` if present) · 6 `.product_sort_container` or `[data-test='product-sort-container']` · 7 `.inventory_item_name` · 8 `.inventory_item_price` · 9 `#add-to-cart-sauce-labs-backpack` · 10 `(//div[@class='inventory_item'])[3]//button` · 11 `.shopping_cart_link` · 12 `.shopping_cart_badge` · 13 `#react-burger-menu-btn` · 14 `#logout_sidebar_link` · 16 `#checkout` · 17 `#first-name` · 18 `#postal-code` · 19 `.summary_total_label` · 20 `.complete-header`

Attributes on demo sites change occasionally; always confirm in DevTools.

</details>

### Part C: First login test (`login_test.py`) (25 min)

```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
})

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(5)   # wait up to 5 s for elements to appear (explained on Day 18)

try:
    driver.get("https://www.saucedemo.com")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert driver.current_url.endswith("/inventory.html"), "Did not reach the inventory page"
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products", f"Expected title 'Products', got {title!r}"
    print("PASS: valid login")
finally:
    driver.quit()   # runs even if an assert fails
```

### Part D: Invalid login (10 min)

Copy Script 1, use password `wrong`, and assert the error:

```python
error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
assert error == "Epic sadface: Username and password do not match any user in this service", error
```

Then do the same for `locked_out_user`. Read the exact error text from the page first.

### Part E: Add to cart (25 min)

After logging in:

```python
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()

badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
assert badge == "2", f"Expected 2 items in cart, got {badge}"

driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
names = [e.text for e in driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
assert names == ["Sauce Labs Backpack", "Sauce Labs Bike Light"], names
print("PASS: add to cart")
```

## 16. Assignment (due before Day 18)

1. Write locators for 10 elements on https://the-internet.herokuapp.com/login and https://the-internet.herokuapp.com/tables, including the email of the person in row 2 of table 1 (XPath).
2. Automate a full checkout: login, add 2 items, cart, checkout, fill the details, continue, finish, and assert "Thank you for your order!".
3. Automate the "postal code required" error and sorting by price (assert the prices are sorted).
4. Ask AI to write a Selenium script that sorts products by price and checks the order. Run it, fix anything outdated or wrong, and note what you changed.

## 17. Quiz

<details><summary>1. What is the DOM?</summary>

The browser's live tree of the page's elements, which scripts can change after the page loads.

</details>

<details><summary>2. Write a CSS selector for an element with id "checkout".</summary>

`#checkout`

</details>

<details><summary>3. Write an XPath for a button whose text is "Login".</summary>

`//button[text()='Login']` (or `//input[@value='Login']` if it is an input of type submit).

</details>

<details><summary>4. Why avoid absolute XPath?</summary>

Any change to the page layout breaks it; it is long, unreadable and brittle.

</details>

<details><summary>5. Can CSS select an element by its visible text?</summary>

No. Use XPath (`text()` or `contains(text(), ...)`) or the automation tool's text locators.

</details>

<details><summary>6. How do you check a locator is unique?</summary>

In DevTools Elements tab, press Ctrl+F, type the locator, and confirm it shows "1 of 1".

</details>

<details><summary>7. What does Selenium Manager do?</summary>

Downloads and sets up the correct browser driver automatically.

</details>

<details><summary>8. What is the difference between `find_element` and `find_elements` when nothing matches?</summary>

`find_element` raises `NoSuchElementException`; `find_elements` returns an empty list.

</details>

<details><summary>9. What is the difference between `quit()` and `close()`?</summary>

`quit()` closes all windows and ends the WebDriver session. `close()` closes only the current window or tab.

</details>

<details><summary>10. How do you read what is typed in an input field?</summary>

`element.get_attribute("value")`

</details>

<details><summary>11. Why put `driver.quit()` in a `finally` block?</summary>

So the browser closes even when an assertion fails or an error happens.

</details>

<details><summary>12. AI gives you `driver.find_element_by_id("x")`. What is wrong?</summary>

It is Selenium 3 syntax, removed in Selenium 4. Use `driver.find_element(By.ID, "x")`.

</details>

## 18. Interview questions with model answers

<details><summary>1. What locator strategy do you follow?</summary>

Test IDs first (data-test), then stable unique ids, name, CSS selectors with stable attributes, then relative XPath, using text only when stable. Never absolute XPath or generated ids. Each locator must be unique, stable and readable, and I keep them in page objects so they are fixed in one place.

</details>

<details><summary>2. CSS selector or XPath: which is better?</summary>

CSS is shorter, readable and slightly faster, so I prefer it. XPath is needed to select by text or to move up the tree (ancestor, parent). I use whichever gives the most stable locator.

</details>

<details><summary>3. How do you handle dynamic ids like "button-7f3a9"?</summary>

Use a stable part with `starts-with` or `contains`, use a different attribute or nearby stable text, or ask developers for a data-test attribute.

</details>

<details><summary>4. Write an XPath to find the price of a product named "Sauce Labs Backpack".</summary>

`//div[text()='Sauce Labs Backpack']/ancestor::div[@class='inventory_item']//div[contains(@class,'inventory_item_price')]`

`contains(@class, ...)` is safer than `@class='...'` because elements often have several classes or trailing spaces in the class attribute.

</details>

<details><summary>5. Explain Selenium WebDriver architecture.</summary>

The test code uses the Selenium client library, which sends commands over the W3C WebDriver protocol to a browser-specific driver such as ChromeDriver, which controls the real browser and returns responses. Selenium Manager handles driver setup. Grid distributes these sessions across machines.

</details>

<details><summary>6. What are the locator types in Selenium?</summary>

ID, name, class name, tag name, link text, partial link text, CSS selector and XPath.

</details>

<details><summary>7. What are the limitations of Selenium?</summary>

Web only (mobile needs Appium), no built-in reporting or test runner (use Pytest), cannot test images or CAPTCHAs directly, needs explicit waits for dynamic pages, and has no built-in API testing.

</details>

<details><summary>8. What is new in Selenium 4?</summary>

W3C WebDriver standard by default, Selenium Manager for drivers, relative locators (`above`, `below`, `near`), Chrome DevTools Protocol access, new window and tab APIs, and removal of the old `find_element_by_*` methods.

</details>

## 19. Recap

1. Pages are HTML elements in a DOM tree; DevTools is where you find and test every locator.
2. Prefer data-test attributes and unique ids; use XPath for text and moving up the tree; never absolute XPath.
3. Selenium sends commands through a browser driver; Selenium Manager sets the driver up.
4. Use `find_element(By.X, "...")`, act with `click`, `send_keys`, `clear`, read with `text` and `get_attribute`.
5. A test must assert something, and must always `quit()` the browser in a `finally` block.
