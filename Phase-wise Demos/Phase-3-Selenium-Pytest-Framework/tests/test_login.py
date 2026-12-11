"""Login tests: smoke, data-driven negatives from CSV, logout security check."""
import pytest

from utils.data_reader import read_data

LOGIN_ERRORS = read_data("login_errors.csv")


@pytest.mark.smoke
def test_valid_login_opens_products_page(login_page):
    inventory = login_page.login("standard_user", "secret_sauce")
    assert inventory.title() == "Products"
    assert inventory.driver.current_url.endswith("/inventory.html")


@pytest.mark.regression
@pytest.mark.parametrize("row", LOGIN_ERRORS, ids=[r["case"] for r in LOGIN_ERRORS])
def test_login_errors(login_page, row):
    login_page.login(row["username"], row["password"])
    assert login_page.error_message() == row["expected_error"]


@pytest.mark.regression
def test_inventory_not_reachable_after_logout(inventory, config):
    login = inventory.logout()
    assert login.is_displayed()
    inventory.driver.get(config["base_url"] + "/inventory.html")
    # Sauce Demo sends you back to login with an error instead of showing products
    assert "You can only access '/inventory.html' when you are logged in" in login.error_message()
