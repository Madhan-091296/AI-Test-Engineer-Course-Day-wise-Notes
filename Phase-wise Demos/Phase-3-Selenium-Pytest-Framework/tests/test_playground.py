"""Day 18 on the-internet.herokuapp.com: waits, dropdowns, alerts, frames, windows, hovers."""
import pytest
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

pytestmark = pytest.mark.playground


@pytest.fixture
def site(driver, config):
    def open_page(path):
        driver.get(config["playground_url"] + path)
        return driver
    return open_page


def test_explicit_wait_for_dynamic_content(site):
    driver = site("/dynamic_loading/1")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    text = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "finish"))).text
    assert text == "Hello World!"


def test_dropdown(site):
    driver = site("/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_visible_text("Option 2")
    assert dropdown.first_selected_option.text == "Option 2"


@pytest.mark.parametrize("button, action, expected", [
    ("Click for JS Alert", "accept", "You successfully clicked an alert"),
    ("Click for JS Confirm", "dismiss", "You clicked: Cancel"),
    ("Click for JS Prompt", "type", "You entered: Asha"),
])
def test_alerts(site, button, action, expected):
    driver = site("/javascript_alerts")
    driver.find_element(By.XPATH, f"//button[text()='{button}']").click()
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    if action == "accept":
        alert.accept()
    elif action == "dismiss":
        alert.dismiss()
    else:
        alert.send_keys("Asha")
        alert.accept()
    assert driver.find_element(By.ID, "result").text == expected


def test_nested_frames(site):
    driver = site("/nested_frames")
    driver.switch_to.frame("frame-top")
    driver.switch_to.frame("frame-middle")
    assert driver.find_element(By.ID, "content").text == "MIDDLE"
    driver.switch_to.default_content()          # always come back out


def test_new_window(site):
    driver = site("/windows")
    original = driver.current_window_handle
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    WebDriverWait(driver, 5).until(EC.number_of_windows_to_be(2))
    new = next(h for h in driver.window_handles if h != original)
    driver.switch_to.window(new)
    assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"
    driver.close()
    driver.switch_to.window(original)
    assert driver.find_element(By.TAG_NAME, "h3").text == "Opening a new window"


def test_hover_shows_caption(site):
    driver = site("/hovers")
    first = driver.find_elements(By.CLASS_NAME, "figure")[0]
    ActionChains(driver).move_to_element(first).perform()
    caption = first.find_element(By.TAG_NAME, "h5")
    WebDriverWait(driver, 5).until(EC.visibility_of(caption))
    assert caption.text == "name: user1"
