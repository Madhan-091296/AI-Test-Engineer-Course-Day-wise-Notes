# Day 18: Waits, Frames, Alerts, Windows and Dropdowns

AI Test Engineer Course · Phase 3: Python, Selenium and Pytest Essentials

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Modern pages load content late, open new tabs, show pop-ups and embed other pages. Today you learn to handle all of these, and above all to wait correctly, which is the number one cause of flaky tests.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Implicit, explicit and fluent waits; dropdowns; alerts; frames; windows and tabs; actions |
| Hands-on lab | 90 min | Exercises on the-internet.herokuapp.com, then a multi-window flow |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Explain implicit, explicit and fluent waits, and choose explicit waits.
2. Handle dropdowns with the `Select` class.
3. Accept, dismiss and type into JavaScript alerts.
4. Switch into and out of frames.
5. Switch between windows and tabs.

**Before you start.** Day 17 done. Practice site: https://the-internet.herokuapp.com.

## At work: where today's skill is used

> 🏢 **At work.** Your automated test passes on your laptop but fails on the build server every few runs. The reason: the server is slower, and the test clicks a button before it has appeared. Most "random" automation failures in real teams are timing problems. Today you learn how to wait properly.

## 1. Why waits matter

![Sleep vs explicit wait](../images/d20-sleep-vs-wait.svg)

> 💡 **In plain words:** a web page loads like food arriving at a restaurant table: not all at once. Clicking too early is like trying to eat before the plate arrives.

Your script runs faster than the page. If it looks for an element before JavaScript has added it, it fails with `NoSuchElementException`, even though the element appears a moment later. The test is then **flaky**: it passes sometimes and fails sometimes.

**Never use `time.sleep(5)` as a fix.** It wastes time when the page is fast and still fails when the page is slower than 5 seconds.

## 2. The three waits

### Implicit wait

```python
driver.implicitly_wait(10)
```

Applies to every `find_element` call: keep retrying for up to 10 seconds. Simple, but it only waits for *presence*, not for *visible* or *clickable*, and it slows down checks that expect an element to be absent.

### Explicit wait (recommended)

> 💡 **In plain words:** an explicit wait is "wait until the bus arrives, but give up after 10 minutes": you wait only as long as needed. `time.sleep(10)` is waiting 10 minutes at the stop even if the bus came after one.

Wait for a specific condition on a specific element:

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

wait = WebDriverWait(driver, 10)
button = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))
button.click()

message = wait.until(EC.visibility_of_element_located((By.ID, "finish"))).text
wait.until(EC.url_contains("/inventory.html"))
wait.until(EC.invisibility_of_element_located((By.ID, "loading")))
```

Common expected conditions:

| Condition | Waits until |
| --- | --- |
| `presence_of_element_located` | Element is in the DOM (may be hidden) |
| `visibility_of_element_located` | Element is in the DOM and visible |
| `element_to_be_clickable` | Visible and enabled |
| `invisibility_of_element_located` | Element is hidden or gone (spinners) |
| `text_to_be_present_in_element` | Element contains the given text |
| `url_contains` / `title_is` | URL or title matches |
| `alert_is_present` | A JavaScript alert is open |
| `frame_to_be_available_and_switch_to_it` | Frame is ready, then switches into it |
| `number_of_windows_to_be` | Number of windows or tabs equals n |

### Fluent wait

An explicit wait with a custom polling interval and ignored exceptions:

```python
from selenium.common.exceptions import NoSuchElementException

wait = WebDriverWait(driver, timeout=15, poll_frequency=0.5,
                     ignored_exceptions=[NoSuchElementException])
element = wait.until(lambda d: d.find_element(By.ID, "finish"))
```

**Rule:** do not mix implicit and explicit waits in one framework; the timeouts can add up unpredictably. Use explicit waits everywhere.

## 3. Dropdowns

For a native `<select>` element:

```python
from selenium.webdriver.support.ui import Select

dropdown = Select(driver.find_element(By.ID, "dropdown"))
dropdown.select_by_visible_text("Option 1")
dropdown.select_by_value("2")
dropdown.select_by_index(1)
print(dropdown.first_selected_option.text)
print([o.text for o in dropdown.options])
```

Custom dropdowns built from `<div>` and `<li>` elements are not `<select>`: click to open, then click the option.

## 4. JavaScript alerts

```python
driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
print(alert.text)
alert.accept()            # OK
# alert.dismiss()         # Cancel (confirm boxes)
# alert.send_keys("hi")   # type into a prompt box, then accept()
```

While an alert is open, the page cannot be used. Handle it before anything else.

## 5. Frames (iframes)

> 💡 **In plain words:** an iframe is a window inside a page showing another page, like a TV on a wall. Your script must "look into the TV" (switch to the frame) before it can see what is inside.

A frame is a page inside a page. Selenium cannot see inside it until you switch into it.

```python
driver.switch_to.frame("mce_0_ifr")                  # by id or name
# or: driver.switch_to.frame(driver.find_element(By.TAG_NAME, "iframe"))
body = driver.find_element(By.ID, "tinymce")
print(body.text)
driver.switch_to.default_content()                   # back to the main page
```

Nested frames: switch into the outer one, then the inner one. `driver.switch_to.parent_frame()` goes up one level.

## 6. Windows and tabs

Each window or tab has a **handle** (an id).

```python
original = driver.current_window_handle
driver.find_element(By.LINK_TEXT, "Click Here").click()

WebDriverWait(driver, 5).until(EC.number_of_windows_to_be(2))
for handle in driver.window_handles:
    if handle != original:
        driver.switch_to.window(handle)
        break

print(driver.title)          # "New Window"
driver.close()               # close the new tab
driver.switch_to.window(original)
```

Open a new tab yourself: `driver.switch_to.new_window("tab")`.

## 7. Mouse and keyboard actions

```python
from selenium.webdriver.common.action_chains import ActionChains

actions = ActionChains(driver)
actions.move_to_element(menu).perform()                 # hover
actions.double_click(element).perform()
actions.context_click(element).perform()                # right-click
actions.drag_and_drop(source, target).perform()
```

Scroll an element into view with JavaScript:

```python
driver.execute_script("arguments[0].scrollIntoView();", element)
```

## 8. Hands-on lab (90 min)

Use https://the-internet.herokuapp.com. Start every script with an explicit `WebDriverWait`.

### Exercise 1: Dynamic loading (15 min)

Page: `/dynamic_loading/1`. Click Start, wait for "Hello World!" to be visible, assert the text. Try it first without a wait and see it fail.

```python
driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
driver.find_element(By.CSS_SELECTOR, "#start button").click()
text = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "finish"))).text
assert text == "Hello World!", text
```

### Exercise 2: Dropdown (10 min)

Page: `/dropdown`. Select "Option 2" and assert it is selected.

### Exercise 3: Alerts (15 min)

Page: `/javascript_alerts`. Handle all three buttons (alert, confirm with Cancel, prompt with your name). After each, assert the result text in `#result`, for example "You entered: Asha".

### Exercise 4: Frames (15 min)

Page: `/iframe`. Switch into the editor frame and read the text. (The editor may be read-only; reading is enough.) Then `/nested_frames`: read the text "MIDDLE" from the middle frame (switch to `frame-top`, then `frame-middle`).

### Exercise 5: Multi-window flow (35 min)

Page: `/windows`.

1. Click "Click Here".
2. Wait for 2 windows and switch to the new one.
3. Assert its heading is "New Window".
4. Close it, switch back, and assert the original heading "Opening a new window".
5. Open a new tab with `driver.switch_to.new_window("tab")`, go to Sauce Demo, log in, then switch back and confirm both tabs are still open.

## 9. Assignment (due before Day 19)

1. Rewrite your Day 17 checkout script to use only explicit waits (remove `implicitly_wait`).
2. Automate `/hovers` (hover each user image and assert the name caption) and `/checkboxes` (tick both and assert).
3. Ask AI to "add waits" to a script without waits; check whether it used `time.sleep` and fix it if so.

## 10. Quiz

<details><summary>1. Why is `time.sleep()` a bad way to wait?</summary>

It always waits the full time (slow) and still fails if the page takes longer (flaky).

</details>

<details><summary>2. What is the difference between presence and visibility?</summary>

Presence means the element is in the DOM; visibility means it is in the DOM and displayed on screen.

</details>

<details><summary>3. Why should you not mix implicit and explicit waits?</summary>

Their timeouts can combine unpredictably and make waits much longer than expected.

</details>

<details><summary>4. How do you return from a frame to the main page?</summary>

`driver.switch_to.default_content()`

</details>

<details><summary>5. Which class handles `<select>` dropdowns?</summary>

`Select` from `selenium.webdriver.support.ui`.

</details>

<details><summary>6. How do you switch to a newly opened tab?</summary>

Wait for the number of windows to increase, loop through `driver.window_handles`, and `driver.switch_to.window(handle)` for the handle that is not the original.

</details>

## 11. Interview questions with model answers

<details><summary>1. Explain implicit, explicit and fluent waits.</summary>

Implicit: a global timeout for finding elements. Explicit: wait for a specific condition on a specific element, such as clickable or visible. Fluent: an explicit wait with custom polling and ignored exceptions. I use explicit waits everywhere and avoid mixing them with implicit waits.

</details>

<details><summary>2. How do you handle an element inside an iframe?</summary>

Switch into the frame by name, id, index or element (or wait with `frame_to_be_available_and_switch_to_it`), interact with it, then switch back with `default_content()`.

</details>

<details><summary>3. How do you handle a new window opened by a click?</summary>

Store the original handle, click, wait for the number of windows to be 2, switch to the handle that is different, do the checks, close it, then switch back to the original.

</details>

<details><summary>4. What causes `StaleElementReferenceException`, and how do you fix it?</summary>

The element was found, then the page re-rendered, so the reference points to an old element. Find it again just before using it, or wait for the new element, instead of keeping references across page changes.

</details>

## 12. Recap

1. Pages load late: wait for conditions, never sleep.
2. Use explicit waits with expected conditions; avoid mixing wait types.
3. `Select` for dropdowns, `switch_to.alert` for alerts.
4. Switch into frames and back out with `default_content()`.
5. Windows are switched by handle; always return to the original.
