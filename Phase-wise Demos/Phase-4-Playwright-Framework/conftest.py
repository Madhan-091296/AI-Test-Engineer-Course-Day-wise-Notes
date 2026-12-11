"""Fixtures (Days 23-24): data-test ids, context options, saved login state, page-object shortcuts."""
import json
from pathlib import Path

import pytest
from playwright.sync_api import Browser

from pages.pages import InventoryPage, LoginPage

AUTH_FILE = Path(__file__).resolve().parent / "auth" / "standard_user.json"


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright):
    """Sauce Demo uses data-test, not Playwright's default data-testid."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 900},
            "locale": "en-IN", "timezone_id": "Asia/Kolkata"}


@pytest.fixture(scope="session")
def auth_state(browser: Browser) -> str:
    """Log in once per test run through the UI and save cookies + storage (Day 24)."""
    AUTH_FILE.parent.mkdir(exist_ok=True)
    context = browser.new_context()
    page = context.new_page()
    LoginPage(page).open().login("standard_user", "secret_sauce")
    page.wait_for_url("**/inventory.html")
    context.storage_state(path=str(AUTH_FILE))
    context.close()
    return str(AUTH_FILE)


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page).open()


@pytest.fixture
def inventory(page, auth_state) -> InventoryPage:
    """Starts already logged in (saved cookies), without a UI login per test.
    Uses pytest-playwright's own page, so tracing, screenshots and video still work."""
    cookies = json.loads(Path(auth_state).read_text(encoding="utf-8"))["cookies"]
    page.context.add_cookies(cookies)
    return InventoryPage(page).open()

