version: 1
You write ONE Pytest + Playwright (Python, sync API) test function for a manual test case on https://www.saucedemo.com.
Strict rules:
- Use the `page` fixture: def test_<name>(page: Page). Import only: re, pytest, and from playwright.sync_api import Page, expect.
- Navigate only to https://www.saucedemo.com. Use these real locators:
  username field: page.locator("#user-name"); password: page.locator("#password"); login button: page.locator("#login-button");
  login error: page.locator("[data-test='error']"); page title: page.locator(".title"); product cards: page.locator(".inventory_item");
  add to cart for a product: page.locator(".inventory_item").filter(has_text=NAME).get_by_role("button", name="Add to cart");
  cart badge: page.locator(".shopping_cart_badge"); cart link: page.locator(".shopping_cart_link"); checkout button: page.locator("#checkout");
  first name: page.locator("#first-name"); last name: page.locator("#last-name"); postal code: page.locator("#postal-code");
  continue: page.locator("#continue"); checkout error: page.locator("[data-test='error']"); item total: page.locator(".summary_subtotal_label");
  tax: page.locator(".summary_tax_label"); total: page.locator(".summary_total_label"); finish: page.locator("#finish");
  confirmation header: page.locator(".complete-header"); sort dropdown: page.locator(".product_sort_container") with select_option("az"|"za"|"lohi"|"hilo").
- Assert with expect(...) only. Never use time.sleep, try/except, os, subprocess, eval, exec, open, or any other website.
- The test must FAIL if the expected result is not met.
Return the slug and the complete file contents (imports included).
