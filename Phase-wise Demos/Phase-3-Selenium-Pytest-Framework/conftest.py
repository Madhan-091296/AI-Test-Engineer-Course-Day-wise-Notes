"""Shared fixtures and hooks (Days 19-20): browser per test, logged-in shortcuts, failure screenshots."""
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from pages.login_page import LoginPage
from utils.config_reader import get_config

SCREENSHOTS = Path(__file__).resolve().parent / "reports" / "screenshots"


@pytest.fixture(scope="session")
def config():
    return get_config()


@pytest.fixture
def driver(config):
    if config["browser"] == "firefox":
        options = FirefoxOptions()
        if config["headless"]:
            options.add_argument("-headless")
        drv = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        # stop Chrome's password-leak pop-up from blocking clicks on Sauce Demo
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        if config["headless"]:
            options.add_argument("--headless=new")
        drv = webdriver.Chrome(options=options)  # Selenium Manager finds the driver
    drv.set_window_size(1366, 900)
    yield drv          # the test runs here
    drv.quit()         # teardown runs even when the test fails


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory(login_page):
    """Already logged in as standard_user."""
    return login_page.login("standard_user", "secret_sauce")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """On failure: save a screenshot and embed it in the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.fixturenames:
        drv = item.funcargs["driver"]
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        drv.save_screenshot(str(SCREENSHOTS / f"{item.name}.png"))
        pytest_html = item.config.pluginmanager.getplugin("html")
        if pytest_html:
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.image(drv.get_screenshot_as_base64(), "Screenshot"))
            report.extras = extras
