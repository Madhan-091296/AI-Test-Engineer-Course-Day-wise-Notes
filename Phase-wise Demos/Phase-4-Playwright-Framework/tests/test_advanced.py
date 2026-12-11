"""Day 24: two users at once, mobile emulation, new tabs, network blocking and mocking."""
import pytest
from playwright.sync_api import Browser, Page, expect

from pages.pages import LoginPage


def test_two_users_have_separate_carts(browser: Browser):
    contexts = [browser.new_context(), browser.new_context()]
    user_a, user_b = (c.new_page() for c in contexts)
    for page in (user_a, user_b):
        LoginPage(page).open().login("standard_user", "secret_sauce")
    user_a.locator("#add-to-cart-sauce-labs-backpack").click()
    expect(user_a.locator(".shopping_cart_badge")).to_have_text("1")
    expect(user_b.locator(".shopping_cart_badge")).to_be_hidden()
    for c in contexts:
        c.close()


def test_mobile_login(playwright, browser: Browser):
    context = browser.new_context(**playwright.devices["iPhone 13"])
    page = context.new_page()
    LoginPage(page).open().login("standard_user", "secret_sauce")
    expect(page.locator("#react-burger-menu-btn")).to_be_visible()
    context.close()


def test_new_tab(page: Page):
    page.goto("https://the-internet.herokuapp.com/windows")
    with page.context.expect_page() as new_page_info:
        page.get_by_text("Click Here").click()
    expect(new_page_info.value.locator("h3")).to_have_text("New Window")


@pytest.mark.network
def test_block_images_still_lets_user_shop(page: Page):
    page.route("**/*.{png,jpg,jpeg,svg}", lambda route: route.abort())
    LoginPage(page).open().login("standard_user", "secret_sauce")
    expect(page.locator(".inventory_item")).to_have_count(6)


@pytest.mark.network
def test_mocked_api_response(page: Page):
    page.route("*/**/api/v1/fruits", lambda route: route.fulfill(json=[{"name": "Strawberry", "id": 21}]))
    page.goto("https://demo.playwright.dev/api-mocking")
    expect(page.get_by_text("Strawberry")).to_be_visible()


@pytest.mark.network
def test_wait_for_real_response(page: Page):
    with page.expect_response("**/api/v1/fruits") as response_info:
        page.goto("https://demo.playwright.dev/api-mocking")
    assert response_info.value.status == 200
